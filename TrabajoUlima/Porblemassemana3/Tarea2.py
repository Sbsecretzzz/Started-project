
subtotal=int(input("Dime el subtotal:"))
tasagratitud=float(input("Dime el porcentaje de gratitud:"))

gratitud=float((subtotal*tasagratitud)/100)

total=(gratitud+subtotal)
print("La gratitud es :", gratitud)
print("El total es:", total)
#Con float me permitira hacer los calculos en decimales a diferencia del int que estan en enteros