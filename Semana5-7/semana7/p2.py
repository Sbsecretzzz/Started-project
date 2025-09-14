#Escriba una función que tome un carácter y devuelva True si es una vocal, de lo contrario
#devuelva False. Verifique mayúsculas y minúsculas

def vocal(letra):
    if letra in ["a", "e", "i", "o", "u"]: #Si la letra esta en esta lista 
        return True
    else:
        return False


def main():
    letra=input("Ingrese un caracter:").lower() #Para minuscula
    print("Es una vocal?, En este caso ",vocal(letra))
        
main()









