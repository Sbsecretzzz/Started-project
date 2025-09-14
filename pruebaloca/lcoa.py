
#Pide al usuario un número del 1 al 9 e imprime su tabla de multiplicar del 1 al 10 usando un
# bucle for.

def main():
    numero=int(input("Digite un numero del 1 al 9:"))
    for i in range(1,11):
        print(numero,"*",i,"=",numero*1)
    print()
main()





