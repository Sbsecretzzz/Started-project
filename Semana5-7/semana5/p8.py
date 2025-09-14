#Pide al usuario que ingrese nombres uno por uno. Detén el proceso cuando el usuario escriba "fin". Luego muestra cantidad de nombres ingresados.


def main():
    nombres=[]
    cantidad=0

    while True:
        real=input("Digite el nombre correcto:")
        if real.lower() == "fin" :
            break
        nombres.append(real)
        cantidad +=1
    print("Los intentos registrados es :",cantidad)
    print("Los nombres colocados son : ", nombres)


main()


            




    









