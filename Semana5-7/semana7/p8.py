#Un número es capicúa si se lee igual de izquierda a derecha y de derecha a izquierda. Por
#ejemplo: 232 es capicúa, pero 123 no lo es. Desarrolle un programa que imprima un mensaje
#diciendo si un número es capicúa o no. Para ello programe dos funciones con las siguientes
#definiciones:
#• invertir(n)
#• es_palindromo(n)
#La función es_palindromo recibirá como argumento un número entero n y luego lo enviará
#a la función inversa(n), la cual retornará el número invertido. Luego comparará ambos
#números, el original y el invertido, e imprimirá un mensaje diciendo si el número cumple o
#no con ser capicúa.


def invertir(n):
    invertido = 0
    while n > 0:
        digito = n % 10 # obtiene el utlimo digito del numero
        invertido = invertido * 10 + digito # multiplica el numero invertido por 10 y suma el digito
        n = n // 10 # elimina el utlimo digito del numero original
    return invertido

def es_palindromo(n):
    return n == invertir(n)

def main():
    numero = int(input("Ingrese un numero: "))
    if es_palindromo(numero):
        print("El número es capicúa.")
    else:
        print("El número no es capicúa.")

main()





