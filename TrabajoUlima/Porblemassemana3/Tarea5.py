
numero1=int(input("Ingrese el primer numero:"))
numero2=int(input("Ingrese el segundo numero:"))
numero3=int(input("Ingrese el tercer numero:"))

if numero1==numero2 and numero1==numero3: #Se usa para compara si los 3 numeros son igaules
        print("Los tres numeros son iguales")
elif numero1==numero2 or numero1==numero3:
        print("Dos numeros son iguales") #El "or" indica evalua si uno de las condiciones es verdadera :
else:
        print(f"Los tres numeros son diferentes, a continuacion se mostrara los 3 numeros: {numero1},{numero2} y {numero3}")






