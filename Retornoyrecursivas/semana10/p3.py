#Escriba un programa que solicite un número y que calcule su factorial mediante
#el uso de una función recursiva.
#Considere que n! = n * (n-1)! , y que 0! = 

def factorial(num):
    facto=1
    for i in range(1,num+1):
        facto *=i
    return facto

def main():
    num=int(input("Ingrese el numero para su factorial: "))

    print("El factorial del numero es:",factorial(num))


main()

