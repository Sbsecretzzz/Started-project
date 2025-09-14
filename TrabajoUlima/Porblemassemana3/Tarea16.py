
l1=int(input("Ingrese el primer numero:"))
l2=int(input("Ingrese el segundo numero:"))
l3=int(input("Ingrese el tercer numero:"))

pita1=l1**2+l2**2==l3**2

if(pita1):
    print(f"Los lados forman un triangulo rectangulo y son: {l1} , {l2} y {l3} ")
else:
    print("Los lados no forman un triangulo rectangulo")


