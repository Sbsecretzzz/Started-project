
#salariodelpago
semanalh=float(input("Cuantas horas trabajaste en la semana?"))
pago=float(input("Cuanto es tu pago por hora?"))

if (semanalh<=40):
    salario=semanalh*pago
    print(f"Tu salario es {salario}")
elif(41<=semanalh<=50):
    extras=(pago*2)* semanalh
    print(f"Tu pago semanal sera {extras}")
elif(51<=semanalh<=60):
    extras2=(pago*3)*semanalh
    print(f"Tu pago semanal sera {extras2}")
elif(semanalh>60):
    extra3=3000 +(semanalh*pago)
    print(f"Tu pago por horas extras es {extra3}")






