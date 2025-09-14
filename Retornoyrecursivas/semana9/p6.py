#La multa por exceso de velocidad es de S/50 más S/5 por cada kilómetro sobre el límite de
# velocidad MAS una penalidad de S/200 si es que la velocidad está por encima de los 120km/h.
# Escriba un programa usando funciones donde se ingrese velocidades a evaluar hasta que se 
# ingrese una velocidad 0, muestre un mensaje indicando si la velocidad es legal o muestre el total
# de la multa. Tome en cuenta que el límite de velocidad es 90km/h

def multa_por_velocidad(velocidad):
    penalidad= 50 + 5*(velocidad -90)
    if velocidad <= 120:
        print("La multa es de S/",penalidad)
    else:
        print("La multa es de S/", penalidad +200)


def main():
    velocidad=int(input("Ingrese la velocidad del vehiculo:"))

    while velocidad !=0 :
        if velocidad <=90:
            print("La velocidad es legal")
        else:
            multa_por_velocidad(velocidad)
        velocidad=int(input("Ingrese la velocidad del vehiculo:"))
    print("Fin del programa")



main()



