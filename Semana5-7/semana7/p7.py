#Escriba una función con la siguiente definición:
#imprimirMatriz(n)
#Lo que hará esta función será imprimir una matriz cuadrada de dimensiones n x n. Considere
#que cada elemento de la matriz será el carácter asterisco (*)

def matriz(n):
    for i in range (n):
        for j in range(n):
             print("*", end="")
        print() # El print se usa para que cada fila se imprima una nueva linea
def main():
    n= int(input("Ingrese el tamaño de la matriz"))
    matriz(n)

main()















