
#Genera un número aleatorio entre 1 y 10. Haz que el usuario adivine el número, indicando si su intento es mayor o menor que el número secreto, hasta que lo adivine

import random # Para importar cualquier numero aleatorio

secreto=random.randint(1,10)
print("Adivina el numero entre 1 y 10")

while True:
    numero=int(input("Advina el numero:"))
    if numero < secreto:
        print("El numero es mayor, intente nuevamente")
    elif numero > secreto:
        print("El numero es menor , digite nuevamente ")
    else:
        print("Has adivinado el numero")
        break # se detiene el blucle






