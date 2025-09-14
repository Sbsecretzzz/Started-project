
#8.	Genere una matriz de n x n, donde n es ingresada por el usuario y muestre la suma de cada fila 

def main():
    sumafila=0
    numero=int(input("Introduce el numero de filas y columnas:"))
    for i in range(numero):
        for j in range(numero):
            print(i,end="")
            sumafila+=i
        print()
        print("La suma de cada fila es:",sumafila)
main()



