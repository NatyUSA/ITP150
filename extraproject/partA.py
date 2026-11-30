#-----------------------------------------------PART A---------------------------------------
#Identify the five groups with the highest export value for Colombia in 2025___________

import json
file = open("H5.json", "r")
hs_data = json.load(file)
file.close()

# print(type(hs_data))
#print(hs_data.keys())


import requests #requests is a library
url = "https://comtradeapi.un.org/public/v1/preview/C/A/HS?period=2025&reporterCode=170&cmdCode=AG2&flowCode=X&partnerCode=0"
response = requests.get(url)  #servicio API
print(response.status_code)  # 200 significa que protocolo http respondio ok 
data = response.json()

# print("Harmonized System List")
# for product in data["data"]:
#     print(product["cmdCode"])


top_5 =[]

for i in range (5):
    most_exported = 0
    most_exported_code = ""
    most_exported_description = ""


    for product in data["data"]:
        already_selected = False

        for code in top_5:
            if product ["cmdCode"] == code:
                already_selected = True

        if already_selected == False:
            if product["primaryValue"] > most_exported:
                most_exported = product["primaryValue"]
                most_exported_code =  product["cmdCode"]

    for hs in hs_data["results"]:
        if hs["id"] == most_exported_code:
            most_exported_description = hs["text"]

    top_5.append(most_exported_code)
        
    print("Position:", i + 1)
    print("HS Code:", most_exported_code)
    print("Description:", most_exported_description)
    print("Export Value (USD):", most_exported)
    print("-----------------------------")   


# print(data["data"][1]["cmdCode"])
# print(data["data"][1]["primaryValue"])
# print("valor comercial de las exportaciones:","$" , data["data"][0]["primaryValue"], "USD") output del VC de 04
#print(data["data"][0]["cmdCode"]) #"cmdCode" output 04, es decir, nos dice que grupo de produto es
#print(data["data"][0]) output primer elemento de la lista HS 89
# print(type(data["data"])) output   <class 'list'>
#print(data ["count"]) output 97 indica cuantos registros tenemos