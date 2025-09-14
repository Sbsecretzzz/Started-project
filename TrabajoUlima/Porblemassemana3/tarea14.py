
print("\t ¿Desea entrar por la puerta o por la ventana?")
print("1. Entrar por la puerta ")
print("2. Entrar por la ventana")
opcion= int(input("Digete una opcion:"))

if opcion ==1:
    print("\t.¿Desea usar llave (a) o tocar el timbre (b)?")
    print("a.Usar llave")
    print("b.Tocar el timbre")
    seleccion=input("Digite una opcion").lower()
    if seleccion == "a":
        print("Bienvenido, no olvide prender las luces")
    else:
        print("Esperemos que haya alguien en casa")
else:
    print("“Para la próxima no olvides llevar las llaves")










