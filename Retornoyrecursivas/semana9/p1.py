# Crea una función que reciba un número entero y muestre un conteo descendente hasta 0,
#imprimiendo cada número


def descendente(numero,final):
    if numero < final :  
        return "El numero debe ser mayor a 0"
    else:
        return [x for x in range(numero,final-1,-1)] #Genera una lista en forma descendente hasta el numero 0, 

def main():
    numero =int(input("Ingrese un numero entero:"))
    final=int(input("Ingrese el numero final:"))

    print("El conteo descendete es:", descendente(numero,final))

main()








