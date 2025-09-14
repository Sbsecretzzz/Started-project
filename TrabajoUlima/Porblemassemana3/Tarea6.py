
#Ecuacion cuadratica
import math#Para cálculos matemáticos estándar.
import cmath #Para cálculos matemáticos con números complejos.

a=float(input("Ingrese el numero para la ecuacion de segundo grado:"))
b=float(input("Ingrese el numero para la ecuacion de primer grado:"))
c=float(input("Ingrese el numero para el termino independiente:"))

discriminante1= (b**2-4*a*c)

if discriminante1>0:
    raiz1 = (-b + math.sqrt(discriminante1)) / (2 * a)
    raiz2 = (-b - math.sqrt(discriminante1)) / (2 * a)
    print(f"Las raices 2 raices reales son la raiz uno:{raiz1} y la raiz dos: {raiz2}")
elif discriminante1==0:
    raiz1 = (-b + math.sqrt(discriminante1)) / (2 * a)
    print(f"Las raices son iguales y son :{raiz1}")  
else:
    raiz4 = (-b + cmath.sqrt(discriminante1)) / (2 * a)
    raiz3 = (-b - cmath.sqrt(discriminante1)) / (2 * a)
    print("Las raices no tiene solucion reales y son complejas")





