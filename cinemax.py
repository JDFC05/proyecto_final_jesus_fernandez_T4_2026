# 🎬 CineMax - Sistema de Reservas

# ---------------------------------------------------
# PARTE 1: Datos iniciales
# ---------------------------------------------------
cartelera = {
    "Lunes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "2:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "4:30 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 3, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "5:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 5, "horario": "8:00 pm", "formato": "CXC"},
    ],
    "Martes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "5:00 pm", "formato": "4DX"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 1, "horario": "7:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 5, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "El Final", "sala": 4, "horario": "9:00 pm", "formato": "Normal"},
    ],
    "Miércoles": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "2:30 pm", "formato": "CXC"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "7:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 2, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "8:30 pm", "formato": "4DX"},
    ],
    "Jueves": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 2, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 3, "horario": "3:30 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 4, "horario": "8:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "2:00 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 5, "horario": "5:30 pm", "formato": "CXC"},
    ],
    "Viernes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 5, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 4, "horario": "7:00 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "5:30 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 3, "horario": "9:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 2, "horario": "2:30 pm", "formato": "4DX"},
    ],
    "Sábado": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 5, "horario": "8:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "4:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "7:30 pm", "formato": "CXC"},
    ],
    "Domingo": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "2:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "7:00 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "8:30 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
    ],
}

DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
FILAS = 5
COLUMNAS = 6
LETRAS = "ABCDE"  # una letra por fila


# ---------------------------------------------------
# PARTE 2: Crear los asientos de todas las funciones
# ---------------------------------------------------
def crear_sala():
    """Crea una matriz de 5 filas x 6 columnas con todos los asientos libres (.)"""
    matriz = []
    for i in range(FILAS):
        fila = []
        for j in range(COLUMNAS):
            fila.append(".")
        matriz.append(fila)
    return matriz


# asientos guarda UNA matriz por función. La clave es "Día-Sala", ej: "Lunes-1"
asientos = {}
# reservas guarda quién reservó cada asiento. Clave: "Día-Sala-Asiento", ej: "Lunes-1-B3"
reservas = {}

for dia in cartelera:
    for funcion in cartelera[dia]:
        clave = f"{dia}-{funcion['sala']}"
        asientos[clave] = crear_sala()


# ---------------------------------------------------
# PARTE 3: Funciones de apoyo (se usan en varias opciones)
# ---------------------------------------------------
def obtener_matriz(dia, funcion):
    """Devuelve la matriz de asientos de esa función."""
    return asientos[f"{dia}-{funcion['sala']}"]


def pedir_dia():
    """Muestra los días numerados y devuelve el día elegido (o None si es inválido)."""
    print("\nDías de la semana:")
    numero = 1
    for dia in DIAS:
        print(f"{numero}. {dia}")
        numero = numero + 1

    opcion = input("Elige el número del día: ")

    if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > len(DIAS):
        print("❌ Día inválido.")
        return None

    return DIAS[int(opcion) - 1]


def mostrar_cartelera(dia):
    """Imprime las 5 funciones del día, numeradas."""
    print(f"\n🎬 Cartelera del {dia}")
    numero = 1
    for f in cartelera[dia]:
        print(
            f"{numero}. {f['pelicula']} | Sala {f['sala']} | "
            f"{f['horario']} | {f['formato']}"
        )
        numero = numero + 1


def elegir_funcion(dia):
    """Muestra la cartelera del día y devuelve la función elegida (o None)."""
    mostrar_cartelera(dia)
    opcion = input("\nElige el número de la función: ")

    if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > len(cartelera[dia]):
        print("❌ Función inválida.")
        return None

    return cartelera[dia][int(opcion) - 1]


def mostrar_asientos(dia, funcion):
    """Dibuja la matriz de asientos con encabezados (A-E y 1-6)."""
    matriz = obtener_matriz(dia, funcion)

    print(
        f"\n🎬 {funcion['pelicula']} | Sala {funcion['sala']} | "
        f"{funcion['horario']} | {funcion['formato']}"
    )
    print("\n        PANTALLA\n")

    # Encabezado con los números de columna
    encabezado = "   "
    for j in range(COLUMNAS):
        encabezado = encabezado + f" {j + 1} "
    print(encabezado)

    # Una línea por cada fila, con su letra al inicio
    for i in range(FILAS):
        linea = f" {LETRAS[i]} "
        for j in range(COLUMNAS):
            linea = linea + f" {matriz[i][j]} "
        print(linea)

    print("\n.  = Libre     X = Ocupado")


def pedir_asiento():
    """Pide un asiento como 'C3' y devuelve (fila, columna). Si es inválido, (None, None)."""
    texto = input("\nAsiento (ejemplo C3): ").strip().upper()

    if len(texto) != 2:
        print("❌ Formato inválido. Usa una letra y un número, como C3.")
        return None, None

    letra = texto[0]
    numero = texto[1]

    if letra not in LETRAS or not numero.isdigit() or int(numero) < 1 or int(numero) > COLUMNAS:
        print(f"❌ Ese asiento no existe. Filas A-{LETRAS[-1]} y columnas 1-{COLUMNAS}.")
        return None, None

    fila = LETRAS.index(letra)   # A -> 0, B -> 1, ...
    columna = int(numero) - 1    # 1 -> 0, 2 -> 1, ...
    return fila, columna


# ---------------------------------------------------
# PARTE 4: Las 5 opciones del menú
# ---------------------------------------------------
def opcion_cartelera():
    dia = pedir_dia()
    if dia is None:
        return
    mostrar_cartelera(dia)


def opcion_asientos():
    dia = pedir_dia()
    if dia is None:
        return
    funcion = elegir_funcion(dia)
    if funcion is None:
        return
    mostrar_asientos(dia, funcion)


def opcion_reservar():
    dia = pedir_dia()
    if dia is None:
        return
    funcion = elegir_funcion(dia)
    if funcion is None:
        return

    mostrar_asientos(dia, funcion)
    fila, columna = pedir_asiento()
    if fila is None:
        return

    matriz = obtener_matriz(dia, funcion)

    if matriz[fila][columna] == "X":
        print("❌ Ese asiento ya está ocupado.")
        return

    nombre = input("Nombre de quien reserva: ").strip()
    if nombre == "":
        print("❌ El nombre no puede estar vacío.")
        return

    # Marcar el asiento y guardar el nombre
    matriz[fila][columna] = "X"
    codigo = LETRAS[fila] + str(columna + 1)
    reservas[f"{dia}-{funcion['sala']}-{codigo}"] = nombre

    print("\n✅ ¡Reserva confirmada!")
    print(f"   Cliente: {nombre}")
    print(f"   Película: {funcion['pelicula']} ({funcion['formato']})")
    print(f"   {dia} | Sala {funcion['sala']} | {funcion['horario']} | Asiento {codigo}")


def opcion_cancelar():
    dia = pedir_dia()
    if dia is None:
        return
    funcion = elegir_funcion(dia)
    if funcion is None:
        return

    mostrar_asientos(dia, funcion)
    fila, columna = pedir_asiento()
    if fila is None:
        return

    matriz = obtener_matriz(dia, funcion)

    if matriz[fila][columna] != "X":
        print("❌ Ese asiento no está reservado, no hay nada que cancelar.")
        return

    # Liberar el asiento y borrar el nombre
    matriz[fila][columna] = "."
    codigo = LETRAS[fila] + str(columna + 1)
    nombre = reservas.pop(f"{dia}-{funcion['sala']}-{codigo}")

    print(f"\n✅ Reserva cancelada. El asiento {codigo} quedó libre (era de {nombre}).")


def opcion_disponibilidad():
    dia = pedir_dia()
    if dia is None:
        return

    total = FILAS * COLUMNAS
    suma_libres = 0
    suma_ocupados = 0

    print(f"\n📊 Disponibilidad del {dia}")
    for f in cartelera[dia]:
        matriz = obtener_matriz(dia, f)

        ocupados = 0
        for fila in matriz:
            for asiento in fila:
                if asiento == "X":
                    ocupados = ocupados + 1

        libres = total - ocupados
        porcentaje = ocupados / total * 100

        suma_libres = suma_libres + libres
        suma_ocupados = suma_ocupados + ocupados

        print(
            f"- Sala {f['sala']} | {f['horario']} | {f['pelicula']} ({f['formato']})\n"
            f"    Libres: {libres} | Ocupados: {ocupados} | Ocupación: {porcentaje:.0f}%"
        )

    print(f"\nTotal del día -> Libres: {suma_libres} | Ocupados: {suma_ocupados}")


# ---------------------------------------------------
# PARTE 5: Menú principal
# ---------------------------------------------------
def mostrar_menu():
    print("\n===== CineMax - Sistema de Reservas =====")
    print("1. Ver cartelera de un día")
    print("2. Mostrar asientos de una función")
    print("3. Reservar asiento")
    print("4. Cancelar reserva")
    print("5. Ver disponibilidad")
    print("6. Salir")


def main():
    opcion = ""
    while opcion != "6":
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            opcion_cartelera()
        elif opcion == "2":
            opcion_asientos()
        elif opcion == "3":
            opcion_reservar()
        elif opcion == "4":
            opcion_cancelar()
        elif opcion == "5":
            opcion_disponibilidad()
        elif opcion == "6":
            print("\n¡Gracias por visitar CineMax! 🍿")
        else:
            print("❌ Opción inválida. Elige un número del 1 al 6.")


main()