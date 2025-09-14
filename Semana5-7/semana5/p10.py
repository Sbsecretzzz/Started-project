#Pide al usuario cuánto dinero quiere ahorrar. Luego, simula depósitos (pidiendo valores positivos) hasta alcanzar o superar el monto objetivo. Muestra cuántos depósitos fueron necesarios.

def main():
    objetivo=float(input("Cuanto dinero desea ahorrar?"))
    totalahorro=0
    depositos=0
    while True:
        deposito=float(input("Cuanto dinero va a depositar?"))
        if deposito>=0:
            totalahorro += deposito
            depositos +=1
            if totalahorro >= objetivo:
                print("Su dinero depositado es  :", totalahorro)
                print("El total de depositos es:", depositos)
                break
        else:
            print("El deposito es negativo, ingrese un valor positivo")

main()





