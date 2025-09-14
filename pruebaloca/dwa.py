
# un número entero positivo n, imprime un triángulo rectángulo de asteriscos con n
#filas. Ejemplo para n = 4:
#*
#**
#***
#***

def main():
    n=int(input("Ingrese un numero para las filas:"))
    for i in range(1,n+1):
        for j in range(1,i+1):
            print("*",end="")
        print()
main()


