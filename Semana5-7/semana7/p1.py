#Defina una función max() que tome como argumentos dos números y devuelva el mayor de
# ellos. Luego genere una nueva función que pueda recibir 3 números en vez de dos


def max(a,b):
    if a > b:
        return a
    else:
        return b
def max3(a,b,c):
    return max(max(a,b),c)# La funcion max 2 recibe el numero mayor de los primeros y luego compara con el tercero
#El a,b luego de dar el valor mayor toma el valor del nuevo a y se compara con el c para ver cual es mayor
def main():
    a = int(input("Ingrese el primer numero:"))
    b = int(input("Ingrese el segundo numero:"))
    c = int(input("Ingrese el tercer numero:"))
    mayor= max3(a,b,c)
    print("El mayor numero de los 3 es:",mayor)



main()



