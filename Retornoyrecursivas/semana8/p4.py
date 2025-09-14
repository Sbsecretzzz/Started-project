
#Crea una función mostrar_menu() que imprima un menú con 3 opciones y luego solicite al
#usuario ingresar una opción. Según la opción elegida, imprime un mensaje correspondiente.
#Usa solo funciones sin retorno

def menu(opcion):
    if opcion == 1:
        return "Usted elegio la opcion 1:Papas con ensalada"
    elif opcion == 2:
        return "Usted elegio la opcion 2 : Hamburguesa con papas"
    elif opcion == 3:
        return "Usted elegio la opcion 3:Pizza con gaseosa"
    else:
        return "Opcion no valida"

def main():
    print("\t.Menu.")
    print("Opcion 1:Papas fritas con ensalada")
    print("Opcion 2:Hamburguesa con papas")
    print("Opcion 3:Pizza con gaseosa")
    opcion=int(input("Ingrese una opcion:"))

    print(menu(opcion))

main()





