#3.	Imprime un triángulo de números creciente.Ejemplo con n=4:
#1
#1 2
#1 2 3
#1 2 3 4

def main():
    n= int(input("Digite un numero para su triangulo"))
    for i in range(1,n+1): # i es la fila y el n+1 es para que la fila sea de 1 a n
        for j in range(1,i+1): # j es la columna
            print(j, end="")
        print()
main()





