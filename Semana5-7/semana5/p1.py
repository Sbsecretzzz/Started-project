#Solicita al usuario que ingrese números enteros. Suma todos los números ingresados hasta que el usuario escriba 0. Luego muestre la suma total

numero=0
suma=0

while True: # bucle infinito que se detiene cuando digite 0
    numero=int(input("Adivine el numero:"))
    if numero ==0: #Doble igual para comparar
        break
    suma += numero

print(f"La suma total es {suma}")










