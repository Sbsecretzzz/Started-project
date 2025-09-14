#La multa por exceso de velocidad es de S/50 más S/5 por cada kilómetro sobre el límite de
#velocidad MAS una penalidad de S/200 si es que la velocidad está por encima de los 120km/h.
#Escriba un programa usando funciones donde se ingrese velocidades a evaluar hasta que se
#ingrese una velocidad 0, muestre un mensaje indicando si la velocidad es legal o muestre el total
#de la multa. Tome en cuenta que el límite de velocidad es 90km/h.

# En este caso solo se pide una vez nomas
def multa(velocidad):
    penalidad = 50 + 5*(velocidad - 90)
    if velocidad > 120:
        paro=penalidad + 200
        print("La penalidad ahora sera de :",paro)
    else:
        print("La penalidad sera de :",penalidad)

def main():
    velocidad=int(input("Ingrese la velocidad en KM:"))
    if velocidad >90:
        multa(velocidad)
    else:
        print("La velocidad es legal")
    print("Fin del programa")

main()






