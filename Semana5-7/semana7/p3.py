
#Escriba una función sum() y una función multip() que sumen y multipliquen respectivamente
# todos los números que el usuario ingrese hasta que se digite cero. Luego de leer dicho valor,
# mustre en pantalla el resultado fina

def suma(numero):
    if numero ==0 :
        return 0
    else:
        return numero + suma(int(input("Ingrese un numero para su suma:")))
    
def multiplicacion(numero):
    if numero ==0 :
        return 0
    else:
        return numero + multiplicacion(int(input("Ingrese un numero para multiplicarlo:")))

def main():
    numero= int(input("Ingrese un numero para su suma y multiplicacion:"))

    print("La suma de los numeros es:",suma(numero))
    print("La multiplicacion de numeros :",multiplicacion(numero))

main()







