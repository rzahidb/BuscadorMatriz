def mostrar_matriz(matriz, filas, columnas):
    """Muestra la matriz formateada en consola."""
    ancho = max(len(str(matriz[i][j])) for i in range(filas) for j in range(columnas))

    separador = "---" + ("----" * columnas)
    print(f"\n--- Matriz {filas}x{columnas} ---")
    for fila in matriz:
        contenido = " | ".join(f"{val:>{ancho}}" for val in fila)
        print(f"   {contenido}")
    print(separador + "\n")


def crear_matriz():
    """Permite al usuario elegir el tamaño de la matriz y llenarla con valores."""
    print("=== CREADOR Y BUSCADOR DE MATRICES ===\n")

    # 1. Pedimos las dimensiones de la matriz
    while True:
        try:
            filas = int(input("¿Cuántas filas tendrá la matriz? "))
            columnas = int(input("¿Cuántas columnas tendrá la matriz? "))
            if filas <= 0 or columnas <= 0:
                print(" Error: Las dimensiones deben ser mayores a 0.\n")
                continue
            break
        except ValueError:
            print(" Error: Ingresa un número entero válido.\n")

    # 2. Pedimos los valores de cada posición
    print(f"\nIngresa los {filas * columnas} valores de la matriz ({filas}x{columnas}):\n")
    matriz = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            while True:
                try:
                    valor = int(input(f"  Valor para posición [{i + 1},{j + 1}]: "))
                    fila.append(valor)
                    break
                except ValueError:
                    print("  Error: Ingresa un número entero válido.")
        matriz.append(fila)

    return matriz, filas, columnas


def buscar_en_matriz(matriz, filas, columnas):
    """Busca un número dentro de la matriz y muestra su posición."""
    try:
        objetivo = int(input("Ingresa el número que deseas buscar en la matriz: "))
        encontrado = False

        for i in range(filas):
            for j in range(columnas):
                if matriz[i][j] == objetivo:
                    fila_prog = i
                    col_prog = j
                    fila_mat = i + 1
                    col_mat = j + 1

                    print("\n ¡Número encontrado!")
                    print(f" Posición Matemática  -> Fila: {fila_mat}, Columna: {col_mat}")
                    print(f" Posición Programador -> Fila: {fila_prog}, Columna: {col_prog}")

                    encontrado = True
                    break

            if encontrado:
                break

        if not encontrado:
            print("\n El número ingresado no se encuentra en la matriz.")

    except ValueError:
        print("\n Error: Por favor, ingresa un número entero válido.")


# Ejecutamos el programa
if __name__ == "__main__":
    matriz, filas, columnas = crear_matriz()
    mostrar_matriz(matriz, filas, columnas)

    # Permitimos buscar múltiples veces
    while True:
        buscar_en_matriz(matriz, filas, columnas)
        respuesta = input("\n¿Deseas buscar otro número? (s/n): ").strip().lower()
        if respuesta != "s":
            print("\n¡Hasta luego!")
            break
        print()
