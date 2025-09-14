
numero1 = int(input("Digite el primer numero:"))
numero2 = int(input("Digite el segundo numero:"))
numero3 = int(input("digite el tercer numero :"))

if numero1>numero2 and numero1 >numero3:
    print(f"El numero {numero1}es mayor a los otros")
elif numero2>numero1 and numero2 >numero3 :
    print(f"El numero {numero2} es mayor a otros")   
elif numero3>numero1 and numero3 >numero2:
    print(f"El numero {numero3} es mayor a los otros")
else:
    print("Los numero son iguales")    



