def mostrar_menu():
    print("Seleccione una opcion:")
    print("1. Crear usuario")
    print("2. Borrar usuario")
    print("3. Buscar usuario")
    print("0. Salir")

def pedir_datos_usuario():
    return {
        "nombre1": input("Ingrese su primer nombre\n"),
        "nombre2": input("Ingrese su segundo nombre\n"),
        "apellido1": input("Ingrese su primer apellido\n"),
        "apellido2": input("Ingrese su segundo apellido\n"),
        "id": input("Ingrese su Id\n"),
        "nui": input("Ingrese su nui\n"),
        "promedio": input("Ingrese su promedio\n"),
    }

def pedir_id(mensaje):
    return input(mensaje + "\n")

def mostrar_usuario(user):
    print(
        "Nombre completo: " + user["nombre1"] + " " + user["nombre2"] + " " +
        user["apellido1"] + " " + user["apellido2"] +
        "\nId: " + user["id"] +
        "\nNui: " + str(user["nui"]) +
        "\nPromedio: " + user["promedio"]
    )

def mostrar_mensaje(msg):
    print(msg)