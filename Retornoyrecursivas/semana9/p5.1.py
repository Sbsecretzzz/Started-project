# Crea una función mostrar_conversion_temperatura(celsius) que reciba una temperatura en
#grados Celsius y muestre su equivalente en grados Fahrenheit utilizando la fórmula 


def temperatura(celsius):
    conver=(celsius * 9/5) +3

def main():
    celsius= float(input("Ingrese su temperatura en celsius:"))
    contador=0
    suma=0
    while celsius != 0:
        temperatura(celsius)# Significa que se evaluara lo que coloquemos y lo devolvera hasta aca
        contador +=1 #El contador aumenta cada vez que ingresemos
        suma= suma + celsius
        promedio = suma / contador
        celsius= float(input("Ingrese su temperatura en celsius:"))#Se coloca nuevamente para que luego de colocar 
        #la primera, le salga este y de esta manera repetir el bucle , a no ser que coloquemos 0
    if contador == 1:
        print("Se ingreso una sola temperatura")
    else:
        print("Se ingresaron",contador,"temperaturas")

    print("El promedio de temperaturas son:",contador)

main()
    






