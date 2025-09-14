#Escribe una función clasificar_nota(nota) que reciba una calificación entre 0 y 20 y muestre
#un mensaje como:
#• "Aprobado" si es mayor o igual a 11
#• "Desaprobado" si es menor
#• "Nota inválida" si está fuera del rango


def calificacion(nota1):
    if nota1>=0 and nota1<=20:
        if nota1>=11 and nota1<=20:
            return "Aprobado"
        else:
            return ("Desaprobado")
    else:
        return ("Nota invalida")

def main():
    nota1=int(input("Digite la primera nota:"))

    print(calificacion(nota1))
    

main()











