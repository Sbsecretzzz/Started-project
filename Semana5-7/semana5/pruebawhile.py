
palabra="sebastian"
advinar=""
conteo=0
limite=3 #limite de intentos
fuera= False # variable para saber si ha salido del buble

while palabra!= advinar and not fuera: #Mientrs la palabra no sea adivinada y mientras queden intentos
    if conteo<limite:   # mientras la palabra no sea ingual a la palabra no se repetira el blucle
        advinar=input("Adivina la palabra:")
        conteo+=1 # cada vez que se repita el bluca se suma 1 a la variable
    else:
        fuera= True # si ha llegado al limite sale del bucle
if fuera:
    print("Has llegado al limite de intentos")
else:
    print("Has adivinado la palabra")
 



