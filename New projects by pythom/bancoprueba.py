
cajero = 1000

print("\t.Menu.")
print("1. Ingresar el dinero a la cuenta")
print("2. Retirar el dinero de la cuenta")
print("3. Mostrar el dinero de la cuenta")
print("4. Salir")
opcion = int(input("Digite una opcion:"))

if opcion == 1:
    extra = float(input("Cuanto dinero desea ingresar : "))
    cajero += extra
    print(f"El saldo de la cuenta ahora es {cajero}")
elif opcion == 2 :
    retirar = float(input("Cuanto dinero desea retirar :"))
    if retirar > cajero:
        print("No tiene suficiente dinero")
    else :
        cajero -= retirar
        print(f"El saldo de tu cuenta luego del retiro es {cajero}")
elif opcion == 3 :
    print(f"El saldo de tu cuenta es {cajero}")
elif opcion == 4:
    print("Gracias por elegir a este gran banco :) ")
else :
    print("opcion no valida")





