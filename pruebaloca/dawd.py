
#Crea un programa que imprima una pirámide de asteriscos centrada. Usa bucles anidados.
#Ejemplo para n = 3:
#*
#***
#****
def main():
    numero=int(input("Ingrese un numero para sus filas:"))
    for i in range(1,numero+1):
        for j in range(1,numero-i):
            print("", end="")
        for k in range(2*i-1):
            print("*",end="")
        print()
main()







