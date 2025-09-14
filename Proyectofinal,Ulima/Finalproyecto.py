#1. La empresa tiene como capacidad máxima 80 buses y 40 líneas, al inicio de
# cada mes, se tiene que indicar con cuantos de esos buses y líneas se va a
# trabajar. Pueden ser menos, pero como máximo, los indicados al inicio, para
# eso se necesita una funcionalidad que solicite con cuantas líneas y buses se va
# a trabajar en el mes.

import random
maximo_buses= 80
maximo_lineas= 40

def solicitar_buses_lineas():
    print("Bienvenido a la empresa EliteBus ")
    while True:
        buses=int(input("Por favor , ingrese la cantidad de buses deseada (maximo 80):"))
        if 1<= buses <= maximo_buses and buses>0 : # Verifica el numero de buses dentro del rango
            lineas= int(input("Por favor, ingrese la cantidad de lineas deseada (maximo 40):"))
            if 1 <= lineas <= maximo_lineas and lineas>0:
                return buses, lineas
            else:
                print("Valores fuera de rango.Digite nuevamente")
        else:
            print("Valores fuera de rango. Digite nuevamente")

def recaudaciones_buses_lineas(buses,lineas):
    monto = []
    for i in range(buses): # Recorre los buses
        fila = [] # Crea una fila para cada bus
        for j in range(lineas): # para cada linea del bus
            fila.append(random.randint(5000, 12000)) # Agrega un monto a la fila para cada linea
        monto.append(fila) # Se agrega fila al monto
    return monto

def mayor_recaudacion_por_linea(monto):
    print("Mayor recaudación por línea:")
    for j in range(len(monto[0])):  # Recorre las líneas, el 0 es para acceder a la primera fila
        mayor = monto[0][j]  # Inicia con la recaudación del primer bus en la línea actual
        buses = [0] # Lista de buses con mayor recaudacion actual
        totales= 0
        for i in range(1, len(monto)):  # Recorre los buses
            total += monto[i][j]
            if monto[i][j] > mayor:  # Si la recaudación del bus actual es mayor
                mayor = monto[i][j]  # Actualiza la mayor recaudación
                buses = [i]  # Tomara el valor de la nueva i que es la actual
            elif monto[i][j] == mayor:  # Si hay empate
                buses.append(i)  # Agrega el bus actual a la lista
        print(f"En la Línea {j + 1}, se recaudo (S/. {mayor}, Bus(es): ", end="")# El j+1 para no empezar en 0
        for k in range(len(buses)):  # Imprime los buses con mayor recaudación
            print(buses[k] + 1, end=" ")  # Ajusta el índice para que empiece desde 1
        print()  # Salto de línea


def linea_menor_recaudacion_para_cada_bus(monto):
    print("Línea con menor recaudación por bus:")
    for i in range(len(monto)):  # Recorre cada bus
        menor = monto[i][0]  # Inicia con la recaudación de la primera línea del bus actual
        lineas = [0]  # Lista de líneas con menor recaudación (inicia con la primera línea)
        for j in range(1, len(monto[i])):  # Recorre las líneas del bus
            if monto[i][j] < menor:  # Si la recaudación de la línea actual es menor
                menor = monto[i][j]  # Actualiza la menor recaudación
                lineas = [j]  # Reinicia la lista con la línea actual
            elif monto[i][j] == menor:  # Si hay empate
                lineas.append(j)  # Agrega la línea actual a la lista
        print(f"Para el Bus {i + 1} de linea(s):", end="")
        for k in range(len(lineas)):  # Imprime las líneas con menor recaudación
            print(lineas[k] + 1 , end=" ")  # Ajusta el índice para que empiece desde 1
        print(f",el monto es de S/. {menor}")  # Imprime la menor recaudación

def promedio(monto): # Promedio dereacaudacion bus por linea
    mayor1 =0
    busmayor=0
    for i in range(len(monto)):
        promedio= sum(monto[i])/ len(monto[0])
        if promedio > mayor1:
            mayor1= promedio
            busmayor = i+1
        #print(f"El promedio por bus {i+1} es de {promedio:.2f}")
        print(f"El mayor bus de {busmayor} tiene un promedio de {mayor1}")

def bus_linea_determinada(monto):
    while True:
       bus=int(input("Por favor , indique el bus que desea seleccionar:"))
       linea=int(input("Por favor , indique la linea que busca:"))
       if 1<= bus <= len(monto) and  1<= linea <= len(monto[0]):
          print(f"El bus {bus} y la linea {linea} que usted selecciono dio un monto de {monto[bus-1][linea-1]} soles") 
          break  #Se coloca menos 1 al bus y a la linea ya que las listas empiezan con 0 y si colocas el digito
       # 5 te dara el valor de la lista 5 , que terminaria siendo el valor si presionas 6 . Si colocas 1 el primer valor , te dara
       # inicial de la lista osea 0 si lo restas 
       # El usuario digite normalmente 1 en adelante, pero el programa lo toma como 0, de ahi el menos 1 para ir a ese valor incial    
       else:
          print("Numero fuera de rango o no digitalizado, intente nuevamente")

def mayor_menor_recaudacion_bus(monto): 
    busestotal=[(sum(fila),fila) for fila in monto]  # Suma de cada fila de buses
    busestotal.sort(reverse=True) # Ordena de mayor a menor los buses por recaudacion,el reverse es para que ordene de mayor a menor
    print("Buses ordenados de mayor a menor")
    for posicion,(total,fila)in enumerate(busestotal): # Enumerate permite recorrer la lista y obtener el indice y valor
        #el posicion es el indice del bus en la lista ordenada
        print(f"El bus {posicion+1} genero un total de {total} soles") # El posicion +1 es para que empiece desde 1 y no desde 0
            
def intercambio_recaudaciones_buses(monto):
    while True:
        bus1=int(input("Ingrese el primer bus que desee modificar:"))
        bus2=int(input("Ingrese el segundo bus que desee modificar:"))
        linea=int(input("Ingrese la linea:"))
        if 1 <= bus1 <= len(monto) and 1<= bus2 <= len(monto) and 1<= linea <= len(monto[0]):
            #  Condiciones
            print("Valores anteriores al intercambio:")
            print(f"Bus {bus1}, Línea {linea}: {monto[bus1-1][linea-1]}")
            print(f"Bus {bus2}, Línea {linea}: {monto[bus2-1][linea-1]}")
            monto[bus1-1][linea-1], monto[bus2-1][linea-1] = monto[bus2-1][linea-1], monto[bus1-1][linea-1] 
            #Esto permite intercambiar las recaudaciones de ambos buses, y el menos por lista ya que 0 es el primer valor
            print("Valores despues del intercambio:")
            print(f"Bus {bus1}, Línea {linea}: {monto[bus1-1][linea-1]}")
            print(f"Bus {bus2}, Línea {linea}: {monto[bus2-1][linea-1]}")
            break
        else:
            print("Bus o linea fuera de rango")
        
def mayor_recaudacion_empresa(monto):
    mayor = [] # Bus con mayor recaudacion
    mayor_recaudacion= 0 # La mayor recaudacion 
    for i in range(len(monto)): # Para cada bus, el len es para saber cuantos buses hay
        total_bus = sum(monto[i]) #Suma de los montos de cada bus
        if total_bus > mayor_recaudacion: # Si el toltal de bus es mayor a la recaudacion
            mayor_recaudacion = total_bus # Actualiza la mayor recaudacion
            mayor = [i +1] # Agrega el bus a la lista con mayor recaudacion, el i+1 es para que empiece desde 1
        elif total_bus == mayor_recaudacion:
            mayor.append(i +1) # Se agrega a la lista mayor el i+1
    print(f"El/Los bus(es) con mayor recaudacion es el {mayor} con un monto de {mayor_recaudacion} soles")

def suma_total_recursiva(monto): # Suma total de todas las recaudaciones
    total= 0
    for fila in monto: #Recprre cada fila del bus
        for monto in fila: #Recorre cada monto de la fila
            total += monto #Acumula la suma
    return total
    
   

def inicio_menu():
    print("Bienvenido al sistema de recaudacion de buses de EliteBus,elija cualquiera de opciones: ")
    print("1. Solicitar el bus con mayor recaudacion de la empresa")
    print("2. Solicitar el bus con mayor recaudacion por linea ")
    print("3. Solicitar la linea con menor recaudacion de cada bus")
    print("4. Solicitar la recaudacion de un bus de una linea determinada")
    print("5. Intercambiar la recaudacion de dos buses en una linea determinada")
    print("6. Solicitar los buses de mayor a menor recaudacion")
    print("7. Solicitar suma total de todas las recaudaciones ")
    print("9. solicitar el promedio")
    print("8. Salir del sistema")

def main():
    buses,lineas=solicitar_buses_lineas() # Solicita la cantidad de buses y lineas a trabajar
    monto = recaudaciones_buses_lineas(buses,lineas)# Genera la matriz de recaudaciones para luego colocarlas en las distintas opciones
    while True:
        inicio_menu()
        opcion=int(input("Ingrese una opcion del menu:"))
        if opcion == 1: #Mayor recaudacion de la 
            print("Ha seleccionado la opcion numero 1")
            mayor_recaudacion_empresa(monto)
            break
        elif opcion == 2:
            print("Ha seleccionado la opcion numero 2")
            mayor_recaudacion_por_linea(monto)
            break
        elif opcion == 3:
            print("Ha seleccionado la opcion numero 3")
            linea_menor_recaudacion_para_cada_bus(monto)
            break
        elif opcion == 4:
            print("Ha seleccionado la opcion numero 4")
            bus_linea_determinada(monto)
            break
        elif opcion == 5:
            print("Ha seleccionado la opcion numero 5")
            intercambio_recaudaciones_buses(monto)
            break
        elif opcion == 6:
            print("Ha seleccionado la opcion numero 6")
            mayor_menor_recaudacion_bus(monto)
            break
        elif opcion == 7:
            print("Ha seleccionado la opcion numero 7")
            total=suma_total_recursiva(monto)
            print(f"La suma total de todas las recudaciones de los buses es de {total} soles")
            break
        elif opcion == 8:
            promedio(monto)
            break
        elif opcion == 9:
            print("Saliendo del sistema.....")
            break
        else:
            print("Opcion no valida, por favor intente de nuevo.")
    
main()