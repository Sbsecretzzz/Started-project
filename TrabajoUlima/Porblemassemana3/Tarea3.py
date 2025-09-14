
#Problema del banco

dinero=float(input("¿Cuanto es tu dinero en el banco?"))

if(dinero >= 1000):
    tasa=dinero*4/100
    print(f"Tu tasa de interes es {tasa} y el monto a pagar es {dinero + tasa}")
elif (dinero <= 5000):
    tasa2=dinero*5/100
    print(f"Tu nueva tasa es {tasa2} y el monto total sera {dinero + tasa2}")
else:
    tasa3=dinero*8/100
    print(f"Tu tasa sera {tasa3} y el total sera {dinero + tasa3}")

#No olvides que debes de colocar el f luego del print, de esta manera puedes colocar los nombres








