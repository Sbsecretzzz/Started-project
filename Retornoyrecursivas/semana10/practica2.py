
def mostrar(texto):
    ancho=len(texto) +4
    print("*"*ancho)
    print(f"*{texto}*")
    print("*"* ancho)  

def main():
    texto=input("Ingrese su texto")
    mostrar(texto)


main()



