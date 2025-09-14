#Crea una función que reciba un número entero del 0 al 100 y muestre una barra de
#progreso en consola. Utilice 100 caracteres para representar el 100%

def progreso(numero):
    if 0 <= numero <= 100:
        barra ="*" * numero # La barra de progreso se compone de asteriscos de acuerdo al numero seleccionado
        return f"[{barra} {numero}%]"
    else:
        return "El numero debe estar entre 0 y 100"
  
def main():
    numero=int(input("Introduce un numero del 0 al 100:"))
    print("Los caracteres seleccionados son :",progreso(numero))

    



main()






