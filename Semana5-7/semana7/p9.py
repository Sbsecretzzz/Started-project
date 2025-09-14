#Implemente una función en Python que reciba como entrada un número de segundos inferior
#a un millón y calcule su equivalente considerando días, horas, minutos y segundos. Tome en
#cuenta que:
#1 minuto = 60 segundos.
#1 hora = 60 minutos = 3600 segundos.
#1 día = 24 horas = 1440 minutos = 86400 segundo

def convertir(segundos):
    if 0 < segundos < 1000000:
        dias = segundos //86400 #Doble // division para redondear
        horas = segundos //3600
        minutos = segundos //60
        return dias, horas, minutos, segundos
    else:
        return None

def main():
    numero = int(input("Ingrese el número de segundos: "))
    resultado = convertir(numero)
    if resultado:
        dias, horas, minutos, segundos = resultado
        print(f"{dias} días, {horas} horas, {minutos} minutos, {segundos} segundos")
    else:
        print("El número debe ser mayor que 0 y menor que 1,000,000.")

main()