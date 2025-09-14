
#Notas
ev1=int(input("Ingrese su primera nota:"))
ev2=int(input("Ingrese su segunda nota:"))
ev3=int(input("Ingrese su tercera nota:"))
promedio=(ev1+ev2+ev3)/3

if(0<ev1,ev2,ev3<20):
    if(promedio<=10):
       print("Lamentablemente, ha desaprobado el curso")
    elif(11<=promedio<=13):
       print("Con trabajo y esfuerzo ha pasado la materia")
    elif(13<=promedio<=16):
       print( "Su nota ha mejorado con su esfuerzo ")
    elif(16<=promedio<=20):
       print("Felicitaciones, es candidato a la beca")
else:
   print("Digite corectamente los numeros")







