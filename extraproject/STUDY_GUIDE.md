# Guía de estudio · Exportaciones de Colombia en 2025

## 1. Qué investigué y qué encontré

**Pregunta principal.** ¿Qué tan concentradas estuvieron las exportaciones de Colombia al mundo en 2025 y cómo cambia la concentración al excluir los combustibles y aceites minerales del capítulo 27?

La **Parte A** compara grupos amplios del Sistema Armonizado (HS2). La **Parte B** compara productos específicos (HS6). Los primeros dos dígitos de un código HS6 identifican su capítulo. Por ejemplo, el petróleo crudo (`270900`) pertenece al capítulo `27`. El café sin tostar (`090111`) pertenece al capítulo `09`. Por eso guardamos los códigos como texto y conservamos sus ceros iniciales.

El capítulo 27 quedó primero. Tres productos de ese capítulo aparecieron en el Top 5: petróleo crudo (1.º), carbón bituminoso (4.º) y otros aceites de petróleo (5.º). Los otros dos fueron café y oro. Con un solo año podemos describir la concentración en 2025. La comparación al excluir el capítulo 27 se refiere a ese capítulo y a los valores observados en ese año.

## 2. De dónde vienen los datos

| Fuente | Qué contiene | Cómo la uso |
|---|---|---|
| API de UN Comtrade | Registros de comercio con códigos y valores en dólares. | La consulta selecciona Colombia como país declarante, exportaciones al mundo y el año 2025. La Parte A pide capítulos y la Parte B pide productos. |
| `H5.json` | Un catálogo de códigos HS con descripciones. | Los dos scripts cruzan el código comercial con el catálogo para imprimir un nombre. |
| CSV descargado de UN Comtrade | 3.947 filas de productos antes de excluir el código especial. | El CSV ya venía con los totales de transporte y segundo socio y con códigos de seis dígitos. Al quitar `999999`, quedaron 3.946 códigos únicos. |
| `results_2025.json` | Los 3.946 registros seleccionados del CSV, el catálogo de capítulos para la interfaz y resultados de referencia. | La GUI carga esta copia guardada y recalcula las vistas. Puede funcionar sin consultar la API. |

La consulta original de la **Parte B** devolvió **25.850 filas** antes de los filtros y conservó **3.946**. El CSV descargado era otra extracción de los datos. En ese CSV solo se descartó la fila `999999`. Las 25.850 filas de la consulta original ya estaban limitadas a las exportaciones de Colombia al mundo en 2025. Para saber cuántas filas originales descartó cada condición necesitaríamos revisar aquella respuesta completa. Agrupar los registros del CSV por sus dos primeros dígitos reproduce los cinco primeros capítulos y sus valores de la Parte A.

## 3. Parte A · Código paso a paso

1. **Abrir el catálogo.** `open("H5.json", "r")` abre el archivo y `json.load(file)` lee su contenido en `hs_data`. El catálogo tiene una clave llamada `results` que contiene una lista de entradas. Cada entrada tiene un identificador y una descripción.
2. **Pedir los datos.** `requests.get(url)` envía la consulta de capítulos con `cmdCode=AG2`. También pide `period=2025`, `reporterCode=170`, `partnerCode=0` y `flowCode=X`. El script imprime el estado HTTP y `response.json()` convierte la respuesta a objetos de Python.
3. **Buscar el capítulo ganador.** En cada vuelta de `for i in range(5)`, el script reinicia `most_exported` a cero y recorre las filas de `data["data"]`. Si el código ya figura en `top_5`, lo salta. Si el valor `primaryValue` supera al candidato actual, guarda el nuevo valor y su código.
4. **Traducir el código.** Recorre `hs_data["results"]` y busca la entrada cuyo `id` coincide con el código ganador. Usa el campo `text` como descripción.
5. **Imprimir y repetir.** Agrega el código ganador a `top_5` y muestra el puesto, el código, la descripción y el valor en dólares. La siguiente vuelta busca el mayor valor entre los capítulos que quedan.

La Parte A consulta valores ya agrupados por capítulo. En la GUI, los totales de capítulo se reconstruyen a partir de los productos del CSV para poder cambiar el alcance de ambas gráficas al mismo tiempo.

## 4. Parte B · Código paso a paso

1. **Abrir y explorar el catálogo.** El script también carga `H5.json`. Las llamadas a `type()` y `.keys()` te permiten identificar qué estructura tienes y cómo entrar en ella.
2. **Consultar productos.** La URL usa `cmdCode=AG6` y conserva el país, el año, el destino y el flujo de la Parte A. `os.environ["API_KEY"]` obtiene la clave del entorno para enviarla en el encabezado de la consulta. `response.status_code` informa el estado de la solicitud y `response.json()` lee el cuerpo.
3. **Entrar en la estructura anidada.** La variable `data` contiene la respuesta completa. Dentro está `data["data"]`, una lista. Cada elemento es un diccionario. Por ejemplo, `data["data"][0]["cmdCode"]` lee el código de producto de la primera fila. `len(data["data"])` cuenta las filas recibidas.
4. **Filtrar antes de ordenar.** El ciclo recorre cada fila. Las cuatro condiciones están unidas con `and`, así que la fila entra a `products` con `append()` solo cuando cumple todas.

   | Condición | Por qué se aplica |
   |---|---|
   | `motCode == 0` | Usa el total de todos los medios de transporte. Si el total fuera 100 millones y sus desgloses fueran 80 y 20 millones, sumar los tres daría 200 millones. |
   | `partner2Code == 0` | Conserva la fila sin un socio comercial secundario específico. |
   | `len(cmdCode) == 6` | Compara productos al mismo nivel HS6. |
   | `cmdCode != "999999"` | Excluye mercancías sin especificar del ranking de productos. |

5. **Buscar cinco ganadores.** En cada vuelta, `highest = None` indica que todavía no hay candidato. El ciclo interior compara `primaryValue` en las filas que aún no están en `top5`. Cuando termina el recorrido, guarda la fila ganadora y vuelve a buscar para el siguiente puesto. `product not in top5` compara el diccionario de la fila completa. Para confirmar que cinco filas representan cinco productos distintos, conviene verificar los códigos. En el CSV usado por la GUI, todos los códigos retenidos son únicos.
6. **Mostrar los resultados.** Para cada ganador, compara `cmdCode` con `id` en el catálogo. Al encontrar la descripción, `break` termina la búsqueda. El contador `number` aumenta después de imprimir cada producto.

**Idea para explicar en clase:** “Al abrir la respuesta descubrí cómo acceder a cada registro. Al comparar los campos entendí qué debía filtrar para comparar valores equivalentes”.

## 5. GUI · Del archivo guardado a las gráficas

1. **Abrir la página.** `app.py` inicia Streamlit, carga `results_2025.json` y presenta los controles de alcance y unidades. Si el archivo falta, aparece un mensaje que indica dónde colocarlo.
2. **Seleccionar los productos.** Si eliges **Exclude Chapter 27**, el programa quita todos los códigos que empiezan por `27` antes de calcular totales. El mismo conjunto de registros alimenta ambas gráficas.
3. **Agrupar y ordenar.** `code[:2]` obtiene el capítulo. `defaultdict(list)` reúne los valores de los productos por capítulo y `fsum()` los suma. `sorted(..., reverse=True)[:5]` toma los cinco valores más altos en cada nivel. `enumerate(..., start=1)` les asigna puestos.
4. **Calcular porcentajes.** El denominador depende de la pregunta.

   | Indicador | Cálculo |
   |---|---|
   | Participación en la vista | Valor de la fila ÷ total de las exportaciones analizadas en esa vista × 100 |
   | Participación dentro de un capítulo | Valor del producto ÷ total de sus productos en el capítulo × 100 |
   | Participación del Top 5 | Suma de los cinco valores principales ÷ total de la vista × 100 |

5. **Mostrar los resultados.** `show_chart()` hace las gráficas de Plotly en dólares o porcentajes. `show_table()` presenta los códigos y las cifras. `show_images()` carga una ilustración local según el código HS. La interfaz abre directamente con las dos gráficas. Puedes explicar el código aparte desde tu editor.

| Participación en el valor de la vista | Todas las exportaciones analizadas | Sin el capítulo 27 |
|---|---:|---:|
| Top 5 capítulos | 65,73 % | 52,67 % |
| Top 5 productos | 53,16 % | 42,25 % |

Por ejemplo, el capítulo 27 suma **US$17.522.319.451,18** sobre **US$50.190.297.598,05** en la vista completa: aproximadamente **34,91 %**. Al excluirlo, el denominador baja a **US$32.667.978.146,87** y se vuelven a elegir los cinco primeros. Los porcentajes describen concentración por valor en cada vista.

## 6. Archivos y cómo ejecutar el proyecto

| Archivo o carpeta | Para qué sirve |
|---|---|
| `partA.py` | Consulta y muestra el Top 5 de capítulos. |
| `partB.py` | Consulta, filtra y muestra el Top 5 de productos. |
| `H5.json` | Da los nombres de códigos HS a los dos scripts. |
| `results_2025.json` | Guarda los datos locales que lee la interfaz. |
| `app.py` | Calcula y muestra las dos vistas, las gráficas y las tablas. |
| `images/` | Guarda las ilustraciones generadas con IA, identificadas por código HS. |
| `requirements.txt` | Enumera Streamlit, Plotly y Requests para instalar las dependencias. |
| `STUDY_GUIDE.md` | Reúne el método, el código explicado y el guion de práctica. |

Desde la carpeta del proyecto, ejecuta:

```sh
./.venv/bin/python -m streamlit run app.py
```

Si necesitas configurar el entorno por primera vez:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

La instalación y las consultas originales usan internet. La interfaz utiliza los datos e imágenes locales después de instalar sus dependencias. La Parte B requiere la variable de entorno `API_KEY` para repetir la consulta.

## 7. Guion breve para practicar

1. **Pregunta.** “Quería saber qué tan concentradas estuvieron las exportaciones colombianas de 2025”.
2. **Método.** “Primero estudié los grupos con dos dígitos y luego los productos con seis. Al revisar los diccionarios entendí qué filas eran comparables y filtré antes de ordenar”.
3. **Hallazgo.** “Tres de los cinco productos principales pertenecen al capítulo 27. Al quitar ese capítulo, recalculo los rankings y sus porcentajes sobre el valor restante”.
4. **Código.** En tu editor, muestra cómo llegas a `data["data"]`, cómo el filtro decide si guarda una fila y cómo `highest` conserva el candidato ganador. Después señala en la GUI la diferencia entre la participación en el total y dentro del capítulo.

**Preguntas para comprobar que lo puedes explicar:** ¿Qué diferencia hay entre un código HS2 y uno HS6? ¿Qué representa una fila de la API? ¿Por qué el CSV pasó de 3.947 a 3.946 filas? ¿Qué valor va en el denominador cuando excluyes el capítulo 27?
