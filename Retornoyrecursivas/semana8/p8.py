# Crea una función mostrar_primo(numero) que reciba un número entero mayor que 1 y
# muestre si es primo o no (sin retornar nada).
# Recuerda: un número primo solo tiene 2 divisores (1 y él mismo)

def mostrarprimo(numero):
    for i in range(2,numero):
        if numero % i ==0: #Desde el numero 2 si el numero es divido entre los valores de i da 0 , el numero no es primo
            return f"El numero {numero} no es primo"
    else:
        return f"El numero {numero} es primo"
    
def main():
    numero =int(input("Ingrese un numero:"))
    print(mostrarprimo(numero))

main()










