#Escribe un programa que muestre la cantidad de múltiplos de 3 entre 100 y 300 (inclusive).Usa un bucle for.

def main():
    contador=0
    for i in range(100,301):
        if i%3==0: #Son multiplos de 3 , lo que son caen al contador
            contador += 1
                
    print("La cantidad de multiplos de 3 es:",contador)

main()











