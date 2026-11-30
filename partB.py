#-----------------------------------------------PART B---------------------------------------
#Identify the five Products with the highest export value for Colombia in 2025___________

import json
file = open("H5.json", "r")
hs_data = json.load(file)
file.close()
print(type(hs_data))
print(hs_data.keys())
print(type(hs_data["results"]))



import requests
import os

url = "https://comtradeapi.un.org/data/v1/get/C/A/HS?reporterCode=170&period=2025&partnerCode=0&cmdCode=AG6&flowCode=X"

api_key = os.environ["API_KEY"]
password = {"Ocp-Apim-Subscription-Key": api_key}
response = requests.get(url, headers=password)
print("STATUS CODE:", response.status_code)
data = response.json()
print("TOTAL RECORDS:", len(data["data"]) if "data" in data else "No data")


#Cleaning & filtering the data basae
products = []

for product in data["data"]:
    if (product["motCode"] == 0 and
        product["partner2Code"] == 0 and
        len(product["cmdCode"]) == 6 and
        product["cmdCode"] != "999999"):
        products.append(product)

print("Filtered records:", len(products))


top5 = []

for i in range(5):
    highest = None

    for product in products:
        if product not in top5:
            if highest is None or product["primaryValue"] > highest["primaryValue"]:
                highest = product

    if highest is not None:
        top5.append(highest)

number = 1
for product in top5:
    product_description = ""

    for hs in hs_data["results"]:
        if hs["id"] == product["cmdCode"]:
            product_description = hs["text"]
            break

    print("Product", number)
    print("HS Code:", product["cmdCode"])
    print("Description:", product_description)
    print("Export Value:", product["primaryValue"])
    print("-----")

    number += 1