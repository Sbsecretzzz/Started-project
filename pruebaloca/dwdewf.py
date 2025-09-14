#Dado un número n, imprime una matriz n x n con números secuenciales (usando for anidados). Ejemplo para n=3

def main():
    n=int(input("Introduce el tamaño de la matriz:"))
    contador=1
    for i in range(n):
        for j in range(n):
            print(contador,end="")
            contador +=1
        print()
main()






