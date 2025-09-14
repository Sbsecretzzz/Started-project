
lista1 = ["sebas" , 232 ,"Son goku", 69 ,242, "Gohan"]
lista2 = ["krillin",567 , "Gohan" , 45643 , "Locura"]

print("\tmenu.")
print("1.Palabras que aparecen en ambas listas")
print("2.Palabras que aparecen en al primera y no en la segunda")
print("3.Palabras que aparecen en la segundo y no en la primera")
print("4.Lista de elementos que aparecen en ambas listas")
opcion = input("Digite una opcion :")

a = set(lista1) # Para eliminar los elemenntos repetidos de la lista
b = set(lista2)
if opcion == "1":
     solucion = list(a | b) 
     print(f"Estan son las palabras que aparecen en ambas lista : {solucion}")
elif opcion == "2":
     solucion = list(a - b)  #EL no colocar list , me da un conjunto donde no se elimina la palabra que fue repetida en otro conjunto
     print(f"Estas son las palabras que aparecen en la primera lista y no en la segunda  : {solucion}")
elif opcion == "3":
       solucion = list(b - a)
       print(f"Estas son las palabras que aparecen en la segunda lista y no en la primera : {solucion}")
elif opcion == "4":
      solucion = list(a & b)
      print(f"Estas son las que aparecen en ambas listas : {solucion}")
else :
      print("Opcion que no es valida")







