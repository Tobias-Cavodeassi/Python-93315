import json

cliente = {
    "nombre": "Juan",
    "edad": 30
}

with open("cliente.json", "w") as archivo:

    json.dump(cliente, archivo)

print("Archivo JSON creado exitosamente.")

with open("cliente.json", "r") as archivo:
    datos = json.load(archivo)

print(datos)