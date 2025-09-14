

def max(a,b):
    if a > b:
        return a
    else:
        return b
def max2(a,b,c):
    return max(max(a,b),c)


def main():
    a=int(input("Digite el primer numero:"))
    b=int(input("Digite el segundo numero:"))
    c=int(input("Digite el tercer numero:"))

    print("El numero mayor de todos es:",max2(a,b,c))

main()













