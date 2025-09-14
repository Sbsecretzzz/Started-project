#Pide al usuario un número n y dibuja un cuadrado de n x n usando asteriscos (*). Ejemplo con n=3 

def main():
    n =int(input("Digite un numero para su cuadrado"))
    for i in range(n):
        for j in range(n):
            print("*", end="") # el end evita que te saltes una linea , es decir ira de izquierda a derecha por toda la fila
        print()
main()







