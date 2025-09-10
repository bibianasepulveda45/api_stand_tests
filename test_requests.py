import requests

# Hacemos una petición de prueba
r = requests.get("https://httpbin.org/get")

print("Código de estado:", r.status_code)  # debe mostrar 200
print("Respuesta en JSON:", r.json())
# imprime un diccionario con datos

