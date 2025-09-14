#Escribe El número de combinaciones de n elementos tomados de x en x es:
#diseñar una función que permita calcular el número combinatorio n,x. Utilice funciones
#para determinar el valor de la combinación y una función recursiva para encontrar la
#factorial de un número

def factorial(num):
    facto = 1 # Se inicia con 1 porque la multiplicaion es 0 por 0
    for i in range(1,num+1): # Se reccorre desde 1 hasta el numero ingresado
        facto *= i # Se multiplica el numero por cada numero hasta llegar al ingresado
    return facto # Se devuelve el resultado de la multiplicaion

def operacion(n,x):
    combinacion= factorial(n)//(factorial(x)*factorial(n-x)) #Con el factorial(num) la funcion ya esta hecha
    #ahora solo queda calcular la combinacion y luego devorverla al main
    return combinacion

def main():
    n= int(input("Ingreses el valor de n:"))
    x= int(input("Ingreses el valor de x:"))

    print("El numero de combinaciones de n elementos es :",operacion(n,x))


main()




