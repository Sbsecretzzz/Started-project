#Escriba un programa que calcule la potencia de un número a través del empleo
#de una función recursiva. El programa debe solicitar primero el número que representa
#la base y luego el número que representa al exponente. Al finalizar el programa, se debe
#imprimir la potencia solicitada

def potencia(base,exponente):
    if exponente == 0:
        return 1
    else:
        return base**exponente


def main():
    base=int(input("Ingrese la base:"))
    exponente=int(input("Ingrese el exponente:"))

    print("El resultado final es:",potencia(base,exponente))

main()