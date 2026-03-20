import csv
import os

ARCHIVO = "agenda.csv"
CAMPOS = ["nombre1", "nombre2", "apellido1", "apellido2", "id", "nui", "promedio"]

def crear_archivo():
    if not os.path.exists(ARCHIVO):
        with open(ARCHIVO, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=CAMPOS)
            writer.writeheader()

def crear_usuario(data):
    crear_archivo()
    with open(ARCHIVO, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CAMPOS)
        writer.writerow(data)

def obtener_todos():
    crear_archivo()
    with open(ARCHIVO, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def buscar_por_id(user_id):
    for user in obtener_todos():
        if user["id"] == user_id:
            return user
    return None

def eliminar_usuario(user_id):
    rows = obtener_todos()
    nuevas_filas = [u for u in rows if u["id"] != user_id]
    with open(ARCHIVO, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CAMPOS)
        writer.writeheader()
        writer.writerows(nuevas_filas)
    return len(rows) != len(nuevas_filas)