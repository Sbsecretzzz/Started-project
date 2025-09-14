
#Pide al usuario que ingrese números. Sigue sumándolos hasta que la suma supere 100. Al final, muestra la suma total
suma = 0
while True:
    numero=int(input("Digite un numero"))
    if suma <=100 and numero<100: #el and compara si ambas son verdaderas sino no se ejecuta, el or si una es verdadera se ejecuta
        suma += numero
    else:
        print("Su numero debe ser menor de 100 para realizar la suma")
        break
print(f"La suma total de los numeros es {suma}")






