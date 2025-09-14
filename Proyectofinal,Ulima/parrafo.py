
def mayor_recaudacion_empresa(monto):
    mayor = [] # Bus con mayor recaudacion
    mayor_recaudacion= 0 # La mayor recaudacion de la empresa
    for i in range(len(monto)): # Para cada bus, el len es para saber cuantos buses hay
        total_bus = sum(monto[i]) #Suma de los montos de cada bus
        if total_bus > mayor_recaudacion: # Si el toltal de bus es mayor a la recaudacion
            mayor_recaudacion = total_bus # Actualiza la mayor recaudacion
            mayor = [i +1] # Agrega el bus a la lista con mayor recaudacion , el i+1 es para que empiece desde 1
        elif total_bus == mayor_recaudacion: # Si hay un empate
            mayor.append(i +1) # Se agrega a la lista de buses con mayor recaudacin
    print(f"El/Los bus(es) con mayor recaudacion es el {mayor} con un monto de {mayor_recaudacion} soles")

def mayor_recaudacion_por_linea(monto):
    lineas = len( monto[0]) # Cantidad de  , el len(monto[0]) es para saber cuantas lineas hay
    for j in range(lineas): # Recorre las lineas
        mayor1= monto [0][j] # Inicia con el primer bus , la j es el indice de la linea actual, 0 es el primer bus
        buses = [] # La lista de buses con mayor recaudacion por linea
        for i in range(1, len(monto)): # Recorre los buses
            if monto[i][j] > mayor1 : #Si el monto del bus i en la linea j es mayor a la recaudacion actual 
                mayor1 = monto[i][j] # Se actualiza la recaudacion mayor
                buses = [i +1] #Se agrega el bus a la lista de buses con mayor recaudacion
            elif monto[i][j]== mayor1 : # Si el monto de tal bus i con linea j es igual a la recaudacion mayor linea
                buses.append(i +1) # Se agrega a la lista de buses como empate
        print(f"En la linea {j+1} ,eL bus{buses} recaudo un monto de {mayor1} soles")
        # El j + 1 es para que la linea no empieza en 0 , sino en 1
        #El b +1 , lo de que dice arriba , para cada bus que se encuetrae en la lista
        # RECORDAR SI PUEDES AGREGALE PARA QUE COLOCA EN CASO UN EMPATE , CON EL IF 
        # La linea que recaudo menos por bus





def linea_menor_recaudacion_para_cada_bus(monto):
    for i in range(len(monto)): # Recorre cada bus
        menor = monto[i][0] # i es el indice del bus , y 0 es donde inicia la linea de buses
        lineas = [] # La lista de lineas con menor recaudacion
        for j in range(1, len(monto[i])): # Recorre cada linea del bus , el len(monto[i]) es el numero total de lineas de ese bus
            #Esto permite encontrar la linea con menor recaudacion
            if monto[i][j] < menor:
                menor = monto [i][j] # Actualiza la menor recaudacion
                lineas = [j +1] # Agre la linea con menor recaudacion
            elif monto[i][j] == menor: #Si hay empate
                lineas.append(j+1) # Se agrega a la lista de lineas menor recaudacion
        print(f"El bus {i+1} tuvo una baja recaudacion en la linea {lineas} con {menor} soles")





