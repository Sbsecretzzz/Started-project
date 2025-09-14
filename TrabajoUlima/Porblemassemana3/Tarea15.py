
#Programe un algoritmo para que, dados dos números enteros ingresados como datos, indique si el segundo número es divisor del primero o no. Observación: en caso el primer número sea menor que el segundo, debe mostrar un mensaje indicando que no es posible que un número sea menor que alguno de sus divisores.

numero1=int(input("Ingrese el primer numero:"))
numero2=int(input("Ingrese el segundo numero"))
#Sabemos que el residuo es cero , asi que el segundo numero es divisor del primero

if numero1>numero2:
    if numero1%numero2==0:
        print(f"El numero {numero2} es divisor de {numero1}")
    else:
        print("No es posible que un número sea menor que alguno de sus divisores.")




