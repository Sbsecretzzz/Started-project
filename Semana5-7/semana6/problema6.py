#6.	Pide al usuario el número de filas y columnas e imprime una matriz con esos valores. Cada celda debe tener el número de la fila. Ejemplo con filas=3, columnas=4:
#1 1 1 1  
# 2222 
# 3333

def main():
    filas= int(input("Introduce el numero de filas:"))
    columas=int(input("Introduce el numero de columnas:"))
    for i in range(1,filas+1): # el filas + 1 es para que el rango sea de 1 a x cantidadde filas
        for j in range(1,columas+1): #Lo mismo para las columnas
            print(i,end="")
        print()
main()








