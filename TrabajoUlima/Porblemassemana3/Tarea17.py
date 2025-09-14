

print("\t calculadora simple")
print("a.Suma")
print("b.Resta")
print("c.Multipliacion")
print("d.Division")
codigo=input("Ingrese el digito que desea").lower()

num1=int(input("Ingrese el primer numero:"))
num2=int(input("Ingrese el segundo numero:"))

if(codigo=="a"):
    suma=num1 + num2
    print(f"La suma es {suma}")
elif (codigo=="b"):
    resta=num1 - num2
    print(f"La resta es {resta}")
elif codigo=="c" :
    multi= num1 * num2
    print(f"La multiplacion es {multi}")
elif codigo=="d":
    divi=num1/num2
    print(f"La division es {divi}")
else:
    print("No digite ninguna de las letras establecidas")













