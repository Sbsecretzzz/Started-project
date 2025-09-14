#Crea una matriz de 5x5 donde se alternen ceros y unos por fila.
#0 1 0 1 0  
#0 1 0 1 0  
#0 1 0 1 0  
#0 1 0 1 0  
#0 1 0 1 0

def main():
    for i in range(5):
        for j in range(5):
            if j %2 ==0: #Si la columna es par entonces, se imprime 0
                print(0, end="")
            else:
                print(1,end="") 
        print()




main()



