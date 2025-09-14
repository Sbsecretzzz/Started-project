#Se le pide que escriba un programa que calcule de forma recursiva los primeros
# términos de la siguiente serie



def suma(num):
    if num == 1:
        return 1
    else:
        return 1/num + suma(num-1) # Va retrocediendo desde el numero que se coloco hasta llegar a 1 , de esta manera
    #se forma la sucesion , y se van sumando cada uno 

def main():
    num=int(input("Ingrese el numero:"))

    print(suma(num))

main()








