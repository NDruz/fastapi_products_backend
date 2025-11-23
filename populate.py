from faker import Faker
import requests
import random

API_URL = "http://localhost:8000/products/"

fake = Faker()

def generar_producto():
    return {
        "name": fake.word(),
        "description": fake.sentence(),
        "price": random.randint(1000, 10000)
    }

def poblar(n=10000):
    for i in range(n):
        data = generar_producto()
        r = requests.post(API_URL, json=data)

        if r.status_code != 200:
            print(f"ERROR {r.status_code}: {r.text}")
            break

        if i % 500 == 0:
            print(f"Insertados: {i}")

    print(f"✔ Poblamiento completado ({n} registros)")

if _name_ == "_main_":
    poblar(10000)