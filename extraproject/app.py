import json
from collections import defaultdict
from math import fsum
from pathlib import Path

import plotly.express as px
import streamlit as st


TITLE = "Analysis of Colombia’s Export Performance in 2025"
st.set_page_config(page_title=TITLE, layout="wide")
st.title(TITLE)

project_folder = Path(__file__).parent
try:
    with (project_folder / "results_2025.json").open(encoding="utf-8") as file:
        results = json.load(file)
except FileNotFoundError:
    st.error("Place results_2025.json next to app.py to load the saved analysis.")
    st.stop()

controls, units = st.columns(2)
scope = controls.radio("Exports to include", ["All analyzed exports", "Exclude Chapter 27"], horizontal=True)
unit = units.radio("Chart display", ["Share (%)", "Export value (USD)"], horizontal=True)

records = results["product_records"]
if scope == "Exclude Chapter 27":
    records = [record for record in records if not record["code"].startswith("27")]

# A product belongs to the chapter named by the first two digits of its code.
chapter_values = defaultdict(list)
for record in records:
    chapter_values[record["code"][:2]].append(record["export_value_usd"])

chapter_totals = {code: fsum(values) for code, values in chapter_values.items()}
export_total = fsum(chapter_totals.values())
top_chapters = sorted(chapter_totals, key=chapter_totals.get, reverse=True)[:5]
top_products = sorted(records, key=lambda record: record["export_value_usd"], reverse=True)[:5]

short_names = {
    "27": "Mineral fuels and oils",
    "09": "Coffee, tea and spices",
    "71": "Precious stones and metals",
    "06": "Live plants and flowers",
    "08": "Fruit and nuts",
    "39": "Plastics",
    "090111": "Unroasted coffee",
    "710812": "Unwrought gold",
    "060319": "Other cut flowers",
    "080390": "Bananas",
    "151110": "Crude palm oil",
}

chapters = []
for rank, code in enumerate(top_chapters, start=1):
    value = chapter_totals[code]
    description = results["chapter_descriptions"][code]
    chapters.append({
        "Rank": rank,
        "HS2 code": code,
        "Name": short_names.get(code, description),
        "Description": description,
        "Export value (USD)": value,
        "Share (%)": 100 * value / export_total,
        "Chapter": code,
    })

products = []
for rank, record in enumerate(top_products, start=1):
    code = record["code"]
    chapter = code[:2]
    value = record["export_value_usd"]
    products.append({
        "Rank": rank,
        "HS6 code": code,
        "Name": short_names.get(code, record["description"]),
        "Description": record["description"],
        "Export value (USD)": value,
        "Share (%)": 100 * value / export_total,
        "Share within chapter (%)": 100 * value / chapter_totals[chapter],
        "Chapter": chapter,
    })


def show_chart(rows):
    names = [row["Name"] for row in rows]
    chart = px.bar(
        rows,
        x=unit,
        y="Name",
        color="Chapter",
        orientation="h",
        color_discrete_map={
            "27": "#087969", "09": "#557caa", "71": "#846393",
            "06": "#b37044", "08": "#68813c", "39": "#667085", "15": "#a14f6c",
        },
        hover_data={"Export value (USD)": ":$,.2f", "Share (%)": ":.2f"},
    )
    chart.update_yaxes(title=None, categoryorder="array", categoryarray=names[::-1])
    chart.update_xaxes(ticksuffix="%" if unit == "Share (%)" else "", tickprefix="$" if unit != "Share (%)" else "")
    chart.update_layout(showlegend=False, height=320, margin=dict(l=0, r=15, t=10, b=0))
    st.plotly_chart(chart)


def show_table(rows, code_key):
    table = []
    for row in rows:
        entry = {
            "Rank": row["Rank"],
            code_key: row[code_key],
            "Description": row["Description"],
            "Export value (USD)": f"${row['Export value (USD)']:,.2f}",
            "Share of selected exports": f"{row['Share (%)']:.2f}%",
        }
        if code_key == "HS6 code":
            entry["Share within chapter"] = f"{row['Share within chapter (%)']:.2f}%"
        table.append(entry)
    st.table(table)


def show_images(rows, code_key):
    for column, row in zip(st.columns(len(rows)), rows):
        photo = project_folder / "images" / f"{row[code_key]}.jpg"
        if photo.is_file():
            column.image(str(photo), caption=row["Name"], width="stretch")


st.header("Top 5 Export Groups · 2025")
show_chart(chapters)
st.header("Top 5 Export Products · 2025")
show_chart(products)

chapter_share = fsum(row["Share (%)"] for row in chapters)
product_share = fsum(row["Share (%)"] for row in products)
st.caption(
    f"Selected exports totaled ${export_total:,.2f}. The top five groups accounted for "
    f"{chapter_share:.2f}% of that value, and the top five products accounted for {product_share:.2f}%."
)

st.header("How HS2 and HS6 relate")
st.write(
    "The Harmonized System (HS) uses two digits for a broad export group and six digits for "
    "a specific product. For example, crude petroleum (270900) belongs to the mineral fuels "
    "and oils group (27) because its first two digits are 27."
)

st.subheader("Export Groups by HS2 Code")
show_table(chapters, "HS2 code")
show_images(chapters, "HS2 code")

st.subheader("Export Products by HS6 Code")
show_table(products, "HS6 code")
show_images(products, "HS6 code")

st.caption(
    "Source: UN Comtrade. Shares use the total in the selected view. "
    "The analysis excludes unspecified commodities (HS 999999). "
    "Images are AI-generated illustrations."
)
