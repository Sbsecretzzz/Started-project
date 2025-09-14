#Pide un número secreto al programador (se guarda en una variable). Luego permite que otro usuario intente adivinarlo. Después de cada intento, indica si falló. Muestra la cantidad de intentos necesarios cuando acierte


numero1=int(input("Digite un numero secreto programador:"))
intento=0
print("Adivina el numero secreto")
while True:
        numero2=int(input("Digite un numero para adivinar el secreto:"))
        intento+=1
        if numero1!=numero2:
              print("El numero es incorrecto , digite nuevamente")
        else:
            print(f"Acertaste el numero secreto en {intento} intentos")
            break
        










