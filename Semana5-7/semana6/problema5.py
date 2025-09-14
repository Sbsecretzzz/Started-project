#5.	Imprime los números del 1 al 100 en una tabla de 10 filas por 10 columnas, marcando con un * los que son pares.Ejemplo: 1 *3 *5 7 *9 ...

def main():
    for i in range(1, 101):  # Iterar del 1 al 100
        if i % 2 == 0:  # Si el número es par
            print("*", end="")  # Reemplazar el número por un 
        else:
            print(i, end="")
        if i %10==0: # salto de linea cada de 10 numeros
            print()
main()









