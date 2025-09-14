#escriba un programa que calcule la suma de los primeros “n” números a través
#del empleo de una función recursiva. El programa debe solicitar primero el número “n”
#y después de los cálculos imprimir la suma.

def sumatoria(numeros):
    suma= 0
    for i in range(numeros,0,-1):# El 0 es el valor final , y el -1 es
        #el paso que va restando en cada interacion
        suma= suma + i
    return suma

def main():
    numeros=int(input("Dime hasta que numero quieres que sea tu :"))
    print("La suma es:",sumatoria(numeros))


main()