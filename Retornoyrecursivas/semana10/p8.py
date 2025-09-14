#Se le pide que escriba un programa que calcule de forma recursiva los primeros
#“m” términos de la siguiente serie:


def sucesion(num):
    if num == 1:
        return 1/2
    else:
        return 1/num**2 + sucesion(num-1) #El num menos 1 , retrocede los valores desde el numero que se coloco, hasa el 1

def main():
    num=int(input("Ingrese el numero:"))

    print(sucesion(num))


main()
