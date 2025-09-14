#Escriba un programa que solicite dos números, y que convierta el primer número
#a la base representada por el segundo número. (La base podría ser hasta 10)


def colocacion(numero,base):
    if not (2 <= base <=10):
        return "La base debe estar entre 2 y 10"
    if numero ==0:
        return "0"
    resultado= ""
    while numero >0:
        resultado=str(numero % base ) + resultado
        numero //=base # El numero 
    return resultado


def main():
    numero=int(input("Ingrese el numero "))
    base =int(input("Ingrese la base"))

    print("El numero final de base y el exponente es:",colocacion(numero,base))

main()







