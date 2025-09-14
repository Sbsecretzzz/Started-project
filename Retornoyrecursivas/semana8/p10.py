#Escribe una función mostrar_bisiesto(anio) que reciba un año como número entero y
#muestre si es bisiesto o no.
#Regla: un año es bisiesto si es divisible por 4, pero no por 100, salvo que también sea divisible
#por 400

def biniesto(año):
    if año % 4 == 0 and año % 100 !=0 or año % 400 ==0: # Si el año es divisible por 4 o divisible por 400 y no es 
        # divisible por 100 , entonces en bisiesto
        return f"El año {año} es bisiesto"
    else:
        return "El año no es bisiesto"

def main():
    año=int(input("Ingrese un año:"))
    print(biniesto(año))

main()









