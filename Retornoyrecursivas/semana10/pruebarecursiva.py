
def cuentaatras(numero):
    numero -=1
    if numero >0:
        print(numero)
        cuentaatras(numero)
    else:
        print("hola")

cuentaatras(10)



