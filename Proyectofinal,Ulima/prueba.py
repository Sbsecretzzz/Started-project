#1. La empresa tiene como capacidad máxima 80 buses y 40 líneas, al inicio de
# cada mes, se tiene que indicar con cuantos de esos buses y líneas se va a
# trabajar. Pueden ser menos, pero como máximo, los indicados al inicio, para
# eso se necesita una funcionalidad que solicite con cuantas líneas y buses se va
# a trabajar en el mes.
# 2. Un bus tiene que trabajar todas las líneas habilitadas para un mes 
# 3. El monto recaudado por cada bus en cada línea, se genera en base a un aleatorio
# entre 5,000 y 12,000 soles.
# 4. Se necesita encontrar cuál es el bus con mayor recaudación en total de la
# empresa, cuál es el bus con mayor recaudación por línea y por cuál es la
#línea con menor recaudación de cada bus. Puede darse el caso de que haya
#empate en cuanto a la identificación de estos buses o líneas, por lo cual se debe
#identificar y mostrar todos los buses o líneas que cumplan con esa condición en
#caso de empate. No se puede utilizar la funcion max ni min.
#5. Ordenar y mostrar los buses de mayor a menor recaudación, por cada bus,
#usando algunos de los métodos de ordenamiento que se revisaron en clase.
#6. Al inicio, se tiene que mostrar un menú de opciones de las funcionalidades que
#se tiene y una opción que permita finalizar.
#7. Funcionalidad para buscar cuál es la recaudación de un bus en una línea
#determinada, usando el método de búsqueda lineal.
#8. Funcionalidad para intercambiar las recaudaciones de 2 buses en una línea
#determinada sin perder ninguno de los valores. Se solicita al usuario los datos
#de los buses y la línea para esta operación.
#9. Incluir una funcionalidad que sea propuesta del grupo, de cualquier tipo,
#usando funciones recursivas.



import random

MAX_BUSES = 80
MAX_LINEAS = 40

def solicitar_buses_lineas():
    while True:
        buses = int(input(f"Ingrese la cantidad de buses (1 a {MAX_BUSES}): "))
        lineas = int(input(f"Ingrese la cantidad de líneas (1 a {MAX_LINEAS}): "))
        if 1 <= buses <= MAX_BUSES and 1 <= lineas <= MAX_LINEAS:
            return buses, lineas
        print("Valores fuera de rango. Intente de nuevo.")

def generar_recaudaciones(buses, lineas):
    matriz = []
    for i in range(buses):
        fila = []
        for j in range(lineas):
            fila.append(random.randint(5000, 12000))
        matriz.append(fila)
    return matriz

def mostrar_menu():
    print("\n--- MENÚ DE OPCIONES ---")
    print("1. Mostrar recaudaciones")
    print("2. Bus con mayor recaudación total")
    print("3. Bus con mayor recaudación por línea")
    print("4. Línea con menor recaudación por bus")
    print("5. Ordenar buses de mayor a menor recaudación total")
    print("6. Buscar recaudación de un bus en una línea (búsqueda lineal)")
    print("7. Intercambiar recaudaciones de 2 buses en una línea")
    print("8. Funcionalidad recursiva propuesta")
    print("9. Salir")

def mostrar_recaudaciones(matriz):
    print("\nMatriz de recaudaciones (Buses x Líneas):")
    for i, fila in enumerate(matriz):
        print(f"Bus {i+1}: {fila}")

def bus_mayor_recaudacion(matriz):
    totales = [sum(fila) for fila in matriz]
    mayor = totales[0]
    indices = [0]
    for i in range(1, len(totales)):
        if totales[i] > mayor:
            mayor = totales[i]
            indices = [i]
        elif totales[i] == mayor:
            indices.append(i)
    print(f"Bus(es) con mayor recaudación total ({mayor} soles):", [i+1 for i in indices])

def bus_mayor_recaudacion_por_linea(matriz):
    lineas = len(matriz[0])
    for j in range(lineas):
        mayor = matriz[0][j]
        buses = [0]
        for i in range(1, len(matriz)):
            if matriz[i][j] > mayor:
                mayor = matriz[i][j]
                buses = [i]
            elif matriz[i][j] == mayor:
                buses.append(i)
        print(f"Línea {j+1}: Bus(es) { [b+1 for b in buses] } con {mayor} soles")

def linea_menor_recaudacion_por_bus(matriz):
    for i, fila in enumerate(matriz):
        menor = fila[0]
        lineas = [0]
        for j in range(1, len(fila)):
            if fila[j] < menor:
                menor = fila[j]
                lineas = [j]
            elif fila[j] == menor:
                lineas.append(j)
        print(f"Bus {i+1}: Línea(s) { [l+1 for l in lineas] } con {menor} soles")

def ordenar_buses_por_recaudacion(matriz):
    totales = [sum(fila) for fila in matriz]
    # Bubble sort
    for i in range(len(matriz)):
        for j in range(0, len(matriz)-i-1):
            if totales[j] < totales[j+1]:
                totales[j], totales[j+1] = totales[j+1], totales[j]
                matriz[j], matriz[j+1] = matriz[j+1], matriz[j]
    print("\nBuses ordenados de mayor a menor recaudación total:")
    for i, fila in enumerate(matriz):
        print(f"Bus {i+1}: Total = {sum(fila)} soles, Detalle: {fila}")

def buscar_recaudacion(matriz):
    bus = int(input("Ingrese el número de bus: ")) - 1
    linea = int(input("Ingrese el número de línea: ")) - 1
    if 0 <= bus < len(matriz) and 0 <= linea < len(matriz[0]):
        print(f"Recaudación del Bus {bus+1} en Línea {linea+1}: {matriz[bus][linea]} soles")
    else:
        print("Bus o línea fuera de rango.")

def intercambiar_recaudaciones(matriz):
    bus1 = int(input("Ingrese el primer bus: ")) - 1
    bus2 = int(input("Ingrese el segundo bus: ")) - 1
    linea = int(input("Ingrese la línea: ")) - 1
    if all(0 <= x < len(matriz) for x in [bus1, bus2]) and 0 <= linea < len(matriz[0]):
        matriz[bus1][linea], matriz[bus2][linea] = matriz[bus2][linea], matriz[bus1][linea]
        print("Intercambio realizado.")
    else:
        print("Datos fuera de rango.")

# Ejemplo de funcionalidad recursiva: suma total de recaudaciones de todos los buses
def suma_total_recursiva(matriz, i=0, j=0):
    if i == len(matriz):
        return 0
    if j == len(matriz[0]):
        return suma_total_recursiva(matriz, i+1, 0)
    return matriz[i][j] + suma_total_recursiva(matriz, i, j+1)

def main():
    buses, lineas = solicitar_buses_lineas()
    matriz = generar_recaudaciones(buses, lineas)
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            mostrar_recaudaciones(matriz)
            break
        elif opcion == "2":
            bus_mayor_recaudacion(matriz)
            break
        elif opcion == "3":
            bus_mayor_recaudacion_por_linea(matriz)
            break
        elif opcion == "4":
            linea_menor_recaudacion_por_bus(matriz)
            break
        elif opcion == "5":
            ordenar_buses_por_recaudacion(matriz)
            break
        elif opcion == "6":
            buscar_recaudacion(matriz)
            break
        elif opcion == "7":
            intercambiar_recaudaciones(matriz)
            break
        elif opcion == "8":
            total = suma_total_recursiva(matriz)
            print(f"Suma total de recaudaciones (recursivo): {total} soles")
            break
        elif opcion == "9":
            print("Fin del programa.")
            break
        else:
            print("Opción inválida.")

main()
#https://prod.liveshare.vsengsaas.visualstudio.com/join?15148678AD23D8CB919645D2DEC33985B286







#def recaudaciones_buses_lineas(buses,lineas):
    #monto = []
    #for i in range(buses): #Para cada bus
        #fila = []# Se genera una final de buses
        #for j in range(lineas): # Para cada linea 
            #fila.append(random.randint(5000,12000)) # Genera un monto en la fila de buses con montos aleatorios
        #monto.append(fila) # Agrega la fila de buses a la lista de montos
    #return monto





    #Este muestra el bus que recaudo menos en cada linea
    #def linea_menor_recaudacion_para_cada_bus(monto):
    #lineas = len(monto[0])
    #for j in range(lineas):
        #menor1 = monto [0][j] # Inicio con el primes bus , hasta j el indice de la linea actual
        #buses = [] # Lista de buses para menor recaudacion
        #for i in range(1, len(monto)):
            #if monto[i][j] < menor1 :
                #menor1 = monto[i][j] # Actualiza la menor recaudacion
                #buses = [i +1] # Agrega el bus a lista de buses con menor recaudacion
            #elif monto[i][j] == menor1:
                #buses.append(i+1)
        #print(f"El bus {[b+1 for b in buses]} en la linea {j +1} recaudo el monto mas bajo de {menor1} soles")

        # Si me piden en el intercambio que coloque la matriz con los cambios realizados
        #for i, fila in enumerate(monto):
                #print(f"Bus {i+1}: {fila}")


