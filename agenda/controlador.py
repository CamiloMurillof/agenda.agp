import modelo
import vista

def ejecutar():
    opcion = 1
    while opcion != 0:
        vista.mostrar_menu()
        opcion = int(input())
        if opcion == 1:
            data = vista.pedir_datos_usuario()
            modelo.crear_usuario(data)
            vista.mostrar_mensaje("Usuario creado.")
        elif opcion == 2:
            user_id = vista.pedir_id("Ingrese el id del usuario a eliminar")
            eliminado = modelo.eliminar_usuario(user_id)
            if eliminado:
                vista.mostrar_mensaje("Usuario eliminado.")
            else:
                vista.mostrar_mensaje("No existe un usuario con ese id.")
        elif opcion == 3:
            user_id = vista.pedir_id("Ingrese el id del usuario para buscar")
            user = modelo.buscar_por_id(user_id)
            if user:
                vista.mostrar_usuario(user)
            else:
                vista.mostrar_mensaje("No existe un usuario con este id!")
        elif opcion == 0:
            vista.mostrar_mensaje("Saliendo...")
        else:
            vista.mostrar_mensaje("Opcion no valida, intente de nuevo!")