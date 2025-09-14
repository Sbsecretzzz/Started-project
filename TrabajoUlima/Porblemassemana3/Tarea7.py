
año=int(input("Ingrese el año:"))

if (año % 4 == 0 and año % 100 !=0 or año % 400 ==0):
    print("El año es bisiesto")
else:
    print("El año no es bisiesto")
    
#Si el año es divisible por 100, también debe ser divisible por 400 para ser bisiesto.


