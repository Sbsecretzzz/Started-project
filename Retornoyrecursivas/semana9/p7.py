#Escriba un programa en Python que permita ingresar números aleatorios (entre 150 y 350) y
#contar aquellos que sean múltiplo de 5 y finalice cuando se hayan generado el número 170, al
#final el programa debe mostrar cuantos números se han generado. Utilice como mínimo una
#función

import random

def multiplo(numeros,contador):
    if numeros% 5 ==0 : #Numeros multiplos de 5
        contador = contador +1
    return contador

def main():
    numeros= random.randint(150,350)
    contador=0

    while numeros !=170:
        contador = multiplo(numeros,contador)
        numeros = random.randint(150,350)
    print("Los numeros multiplos de 5 son :",contador)

main()





