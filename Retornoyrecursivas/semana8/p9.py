#Escribe una función mostrar_mayor(a, b) que reciba dos números enteros y muestre cuál es
#el mayor. Si son iguales, debe indicarlo también

def mayor(a,b):
    if a >b :
        return f"El numero mayor es {a}"
    elif a <b :
        return f"El numero mayor es {b}"
    else:
        return "Los numeros son iguales"
    
def main():
    a =int(input("Ingrese el primer numero:"))
    b =int(input("Ingrese el segundo numero:"))
    print(mayor(a,b))


main()








