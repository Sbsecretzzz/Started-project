
#Solicita al usuario números enteros. Guarda el número más grande ingresado. Finaliza cuando el usuario escriba -1 y muestra el número más grande

def main():
    numeros=[]
    while True:
        numero=int(input("Digite un numero entero:"))
        if numero == -1:
            break
        numeros.append(numero)
        list.sort(numeros)
        ultimo=numeros[-1]#Elije el ultimo numero de la lista
    print("El numero mayor de toda esta lista es:", ultimo)
main()

#list.sort -> ordena la lista de menor a mayor









