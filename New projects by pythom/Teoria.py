
# print(list. index) -> Te dice el lugar en el que se encuentra el elemento que buscas
# print(list.count) -> cuenta las veces que repite el elemento
# list.extend -> agrega elementos 
#list. insert -> inserta un elemento en la posicion que indicamos
#list . append -> añade el elemento al final de la lista
#list. pop ->Elimina el elemento, con solo el indice
#list.remove -> elemina el elemento solo dando el valor , sin saber el 
#list.reverse -> inverte la lista ,del primero al ultimo
#list.sort -> ordena la lista de menor a mayor
#list=[0] elije el primer elemento de la lista
#list=[-1] elije el ultimo elemento de la lista

#lA TUPLA ES PARA AHORRAR ENERGIA Y MEMORIA
#Los conjuntos no tienen orden y no se puede repetir elementos


#conjunto = set() -> 

#conjunto = {3,4,3,2,"hOLA"}

#conjunto.add(5)
#conjunto.add("Sebas")
#conjunto.discard(3) -> 
##conjunto.clear()
#print("Hola"  in conjunto)
 
#Union de 2 conuntos  = a | b
#Interseccion = a & b
#Diferencia = a - b
#Diferencia simetrica = son los terminos que no se intersecan = a ^ b
#subconjunto = b . inssubset(a) si los elementos de b estan es subconjunto de a
#superconjunto = a . issupeerset(b) si los elementos de a estan en b
#conjunto vacio = set()
# elementos en comun = a.indisjoint(b)

#frozense(a,s,v,d) = no se pueden modificar

#diccionario["Amarillo"] = "Yellow" -> Para agregar elementos
#del(diccionario["Azul"]) = Se elimina del diccionario
#print.get(9,"No existe el dorsal del equipo") = dejas una nota para comprobar si existe o no 
#print(equipo.items()) = te imprime los elementos en el diccionario


#COLAS
#ola = ["Sebas" , " JUAN", "Pedro"]
#cola.append("Maria")
#cola.append("Luis")
#print(cola)
#n = cola.pop(0) #Sale el primer elemento y n me da el valor de ese elemento
#print(f"Atendiendo a {n}")

# math.isqrt es para sacar la raiz cuadrada

#print(f"\n Su raiz cuadrada es {math.isqrt(numero):.2f}")

#Bucle while
i = 0

while i < 8:
    print("Capaz de grandes cosas , tal vez")
    i += 1
# El bucle while se ejecuta mientras la condicion sea verdadera , cuando es falsa se detiene
#Bucle for
coleccion = {"Numero" : 1232,"Nombre" : "Sebas"}

for clave, valor in coleccion.items():
    print(f"El elemento tiene el valor {valor} en la coleccion")

# clave es el numero y el valor es el nombre que se le da

#import math.- para cálculos matemáticos estándar.
#import cmath.- Para cálculos matemáticos con números complejos.
#import sys.-Para interactuar con el sistema operativo y el entorno del intérprete






