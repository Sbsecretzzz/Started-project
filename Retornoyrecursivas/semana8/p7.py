
#Escribe una función mostrar_hora(hora, minuto) que reciba una hora en formato 24 horas
#(por ejemplo, 14, 30) y muestre la hora en formato 12 horas con AM/PM.
#Ejemplo: mostrar_hora(14, 30) debería imprimir "2:30 PM


def tiempo(hora,minutos):
    if hora >=0 and hora <12 and minutos >=0 and minutos <60:
        return "La hora es",hora,"y", minutos,"AM"
    elif hora>=12 and hora <24 and minutos >=0 and minutos <60:
        return "La hora es",hora,"y",minutos,"PM"
    else:
        return "Hora invalida"
    
def main():
    hora=int(input("Digite la hora:"))
    minutos=int(input("Digite los minutos:"))

    print(tiempo(hora,minutos))

main()






#Luego intenta con el float , para los minutos