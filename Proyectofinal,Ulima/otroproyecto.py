import random

MAX_BUSES = 80
MAX_LINEAS = 40

def configurar_buses_y_lineas():
    while True:
        buses = int(input(f"Ingrese cuántos buses trabajarán este mes (máximo {MAX_BUSES}): "))
        if 1 <= buses <= MAX_BUSES:
            break
        print("Número inválido. Intente nuevamente.")
    
    while True:
        lineas = int(input(f"Ingrese cuántas líneas trabajarán este mes (máximo {MAX_LINEAS}): "))
        if 1 <= lineas <= MAX_LINEAS:
            break
        print("Número inválido. Intente nuevamente.")
    
    return buses, lineas

def mostrar_relacion(buses, lineas):
    print(f"Este mes se trabajará con {buses} bus(es) y {lineas} línea(s).")
    print("Cada bus debe operar en todas las líneas habilitadas:")
    for bus in range(1, buses + 1):
        print(f"Bus {bus} → líneas:", end=" ")
        for linea in range(1, lineas + 1):
            print(f"[{linea}]", end=" ")
        print()

def generar_recaudaciones(buses, lineas):
    matriz = []
    for i in range(buses):
        fila = []
        for j in range(lineas):
            ingreso = random.randint(5000, 12000)
            fila.append(ingreso)
        matriz.append(fila)
    return matriz

def mostrar_matriz(matriz):
    print("Matriz de recaudación (Soles por bus y línea):")
    for i in range(len(matriz)):
        print(f"Bus {i + 1}:", end=" ")
        for j in range(len(matriz[0])):
            print(f"[S/.{matriz[i][j]}]", end="  ")
        print()

def recaudacion_total_por_bus(matriz):
    totales = []
    for i in range(len(matriz)):
        suma = 0
        for j in range(len(matriz[i])):
            suma = suma + matriz[i][j]
        totales.append(suma)
    return totales

def bus_mayor_recaudacion_total(totales):
    print("Buses con mayor recaudación total:")
    mayor = totales[0]
    for i in range(len(totales)):
        if totales[i] > mayor:
            mayor = totales[i]
    for i in range(len(totales)):
        if totales[i] == mayor:
            print(f"- Bus {i + 1} con S/. {mayor}")

def mayor_por_linea(matriz):
    print("Mayor recaudación por línea:")
    for j in range(len(matriz[0])):
        mayor = matriz[0][j]
        buses = [0]
        for i in range(1, len(matriz)):
            if matriz[i][j] > mayor:
                mayor = matriz[i][j]
                buses = [i]
            elif matriz[i][j] == mayor:
                buses.append(i)
        print(f"- Línea {j + 1}: S/. {mayor}, Bus(es): ", end="")
        for k in range(len(buses)):
            print(buses[k] + 1, end=" ")
        print()

def menor_linea_por_bus(matriz):
    print("Línea con menor recaudación por bus:")
    for i in range(len(matriz)):
        menor = matriz[i][0]
        lineas = [0]
        for j in range(1, len(matriz[i])):
            if matriz[i][j] < menor:
                menor = matriz[i][j]
                lineas = [j]
            elif matriz[i][j] == menor:
                lineas.append(j)
        print(f"- Bus {i + 1}: Línea(s) ", end="")
        for k in range(len(lineas)):
            print(lineas[k] + 1, end=" ")
        print(f"con S/. {menor}")

def buses_mayor_a_menor(totales_original):
    totales = []
    for i in range(len(totales_original)):
        totales.append(totales_original[i])
    
    posiciones = []
    for i in range(len(totales_original)):
        posiciones.append(totales_original[i])

    ordenados = []
    indices = []

    for i in range(len(totales)):
        mayor = totales[i]
        pos = i
        for j in range(i, len(totales)):
            if totales[j] >= mayor:
                mayor = totales[j]
                pos = j
        ordenados.append(mayor)
        totales[pos] = totales[i]
        for k in range(len(posiciones)):
            if mayor == posiciones[k]:
                posiciones[k] = -1
                indices.append(k + 1)
                break
    
    print("Buses ordenados de mayor a menor recaudación:")
    for i in range(len(ordenados)):
        print(f"- Bus {indices[i]}: S/. {ordenados[i]}")

def buscar_recaudacion_especifica(matriz):
    bus = int(input("Ingrese número de bus: "))
    while bus < 1 or bus > len(matriz):
        print("Número de bus inválido.")
        bus = int(input("Ingrese número de bus: "))

    linea = int(input("Ingrese número de línea: "))
    while linea < 1 or linea > len(matriz[0]):
        print("Número de línea inválido.")
        linea = int(input("Ingrese número de línea: "))

    recaudacion = matriz[bus - 1][linea - 1]
    print(f"Recaudación del Bus {bus} en Línea {linea}: S/. {recaudacion}")

def suma_total_recursiva(matriz, fila=0, columna=0):
    if fila == len(matriz):
        return 0
    if columna == len(matriz[0]):
        return suma_total_recursiva(matriz, fila + 1, 0)
    return matriz[fila][columna] + suma_total_recursiva(matriz, fila, columna + 1)

def menu_opciones():
    print("\n--- MENÚ DE OPCIONES ---")
    print("1. Mostrar asociación buses-líneas")
    print("2. Mostrar matriz de ingresos")
    print("3. Bus con mayor recaudación total")
    print("4. Mayor recaudación por línea")
    print("5. Menor recaudación por bus")
    print("6. Ordenar buses por total recaudado")
    print("7. Buscar recaudación específica")
    print("8. Mostrar suma total recursiva")
    print("0. Finalizar")

def main():
    buses, lineas = configurar_buses_y_lineas()
    matriz = generar_recaudaciones(buses, lineas)
    totales = recaudacion_total_por_bus(matriz)

    while True:
        menu_opciones()
        opcion = int(input("Seleccione una opción: "))

        if opcion == 1:
            mostrar_relacion(buses, lineas)
        elif opcion == 2:
            mostrar_matriz(matriz)
        elif opcion == 3:
            bus_mayor_recaudacion_total(totales)
        elif opcion == 4:
            mayor_por_linea(matriz)
        elif opcion == 5:
            menor_linea_por_bus(matriz)
        elif opcion == 6:
            buses_mayor_a_menor(totales)
        elif opcion == 7:
            buscar_recaudacion_especifica(matriz)
        elif opcion == 8:
            total = suma_total_recursiva(matriz)
            print(f"Recaudación total (usando recursividad): S/. {total}")
        elif opcion == 0:
            print("------ ACTIVIDAD FINALIZADA ------")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

main()