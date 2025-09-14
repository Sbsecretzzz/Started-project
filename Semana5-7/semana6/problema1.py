
#Escribe un programa que imprima la tabla de multiplicar del 1 al 10, usando bucles anidados. Ejemplo de salida:1 x 1 = 1, 1 x 2 = 2, ..., 10 x 10 = 100

def main():
    for i in range(1,11):
        for j in range(1,11):
            print("Las tabla de multiplicar son:", i, "x", j, "=",i*j)

main()



