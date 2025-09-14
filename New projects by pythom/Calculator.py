
choose = input("Digite el caracter que quieres en tu calculadora").strip()

if choose =="+":
    numero1= int(input("Digite el primer numero:"))
    numero2= int(input("Digite el segundo numero:"))
    suma = numero1 + numero2
    print(f"La suma de ambos numeros es {suma}")
elif choose == "-":
   n1 = int(input("Digite el 1er numero:"))
   n2 = int(input("Digite el 2do numero:"))
   resta= n1 - n2
   print(f"La resta de estos numeros es {resta}")
elif choose == "*":
    nun1 = int(input("Digite el numero"))
    nun2 = int(input("Digite el numero"))
    multi= nun1 * nun2
    print(f"La multiplicacion de ambos numeros es {multi}")
elif choose == "/":
    numb1 = int(input("Digite el numero:"))
    numb2 = int(input("Digite el otro numero: "))
    div = numb1 / numb2
    print(f"La division de ambos numeros es {div}")
else:
    print("EL signo que mostraste no es valido")       






