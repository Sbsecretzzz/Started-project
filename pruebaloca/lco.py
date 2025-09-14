
#Crea un programa donde el usuario debe adivinar un número entre 1 y 20. Solo tiene 5 intentos. Usa un bucle while.

import random
secreto=random.randint(1,20)
intento=0
maximo=5
while intento<maximo:
    numero=int(input("Digite un numero del 1 al 20:"))
    intento+=1
    if secreto== numero : 
        print("Felicidades , adivino el numero")
        break
    else:
        print("Lo siento, no adivino el numero , le quedan",maximo-intento,"intentos")
    








