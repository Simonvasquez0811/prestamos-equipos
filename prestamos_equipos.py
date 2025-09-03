
from datetime import date


# Funciones auxiliares


def obtener_fecha_hoy():
    """Devuelve la fecha actual en formato YYYY-MM-DD"""
    return str(date.today())


def mostrar_equipos(equipos, solo_disponibles=False):
    """Muestra la lista de equipos con su disponibilidad"""
    print("\n=== LISTA DE EQUIPOS ===")
    for nombre, datos in equipos.items():
        if solo_disponibles and not datos["disponible"]:
            continue  # omite los que ya están prestados
        estado = "DISPONIBLE ✅" if datos["disponible"] else "PRESTADO ❌"
        print(f"- {nombre}: {estado}")
    print()


# Funciones principales


def registrar_prestamo(equipos):
    """Registra un préstamo de equipo"""
    mostrar_equipos(equipos, solo_disponibles=True)
    nombre_equipo = input("\nEscribe el NOMBRE EXACTO del equipo a prestar: ").strip()

    if nombre_equipo not in equipos:
        print(f"⚠️  El equipo '{nombre_equipo}' no existe en el sistema.")
        return

    if not equipos[nombre_equipo]["disponible"]:
        print(f"⚠️  El equipo '{nombre_equipo}' ya está prestado.")
        return

    usuario = input("Nombre de la persona que realiza el préstamo: ").strip()
    if not usuario:
        print("⚠️  Debes ingresar un nombre válido.")
        return

    # Guardamos el préstamo en una tupla (usuario, fecha)
    prestamo = (usuario, obtener_fecha_hoy())
    equipos[nombre_equipo]["historial"].append(prestamo)
    equipos[nombre_equipo]["disponible"] = False

    print(f"✅ Préstamo registrado: '{nombre_equipo}' para '{usuario}' en {prestamo[1]}.")


def devolver_equipo(equipos):
    """Registra la devolución de un equipo"""
    nombre_equipo = input("\nEscribe el NOMBRE EXACTO del equipo a devolver: ").strip()

    if nombre_equipo not in equipos:
        print(f"⚠️  El equipo '{nombre_equipo}' no existe...")
        return

    if equipos[nombre_equipo]["disponible"]:
        print(f"⚠️  El equipo '{nombre_equipo}' no está prestado actualmente.")
        return

    equipos[nombre_equipo]["disponible"] = True
    print(f"✅ Devolución registrada: '{nombre_equipo}' ahora está DISPONIBLE.")


def ver_historial(equipos):
    """Muestra el historial de préstamos de todos los equipos"""
    print("\n=== HISTORIAL DE PRÉSTAMOS ===")
    if not equipos:
        print("⚠️  No hay equipos registrados todavía.")
        return

    for nombre, datos in equipos.items():
        print(f"\n📌 Equipo: {nombre}")
        if not datos["historial"]:
            print("   (Sin préstamos registrados)")
        else:
            for usuario, fecha in datos["historial"]:
                print(f"   - Prestado por {usuario} en {fecha}")


# Programa principal (menú)


def menu():
    # Diccionario principal de equipos
    equipos = {
        "Portátil HP": {"disponible": True, "historial": []},
        "Proyector Epson": {"disponible": True, "historial": []},
        "Cámara Canon": {"disponible": True, "historial": []},
    }

    while True:
        print("\n====== SISTEMA DE PRÉSTAMOS ======")
        print("1. Ver equipos")
        print("2. Registrar préstamo")
        print("3. Registrar devolución")
        print("4. Ver historial")
        print("5. Salir")

        opcion = input("Selecciona una opción (1-5): ").strip()

        if opcion == "1":
            mostrar_equipos(equipos)
        elif opcion == "2":
            registrar_prestamo(equipos)
        elif opcion == "3":
            devolver_equipo(equipos)
        elif opcion == "4":
            ver_historial(equipos)
        elif opcion == "5":
            print("👋 Saliendo del sistema... ¡Hasta luego!")
            break
        else:
            print("⚠️  Opción no válida. Intenta de nuevo.")



# Ejecución
if __name__ == "__main__":
    menu()
