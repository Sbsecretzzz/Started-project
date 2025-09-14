
#Escriba una tabla de multiplicar del 1 al 10 con for


while True:
    n=int(input("Escriba el numero de la tabla que desea:"))

    if  n>0:
        for i in range(1,11):
          print(n,"por",i,"=",n*i)
        break
    else:
          print("El numero no es positivo")



