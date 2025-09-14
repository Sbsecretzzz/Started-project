#Los pedidos de una tienda se encuentran representados utilizando 2 listas: P y C. La
#primera contiene el precio unitario en soles de cada uno de los productos y la segunda la
#cantidad de unidades que se solicitó. Implemente una función en Python que reciba ambas
#listas, muestre el subtotal por cada producto y retorne el monto total del pedido. Considere
#que los precios tienen incluido el impuesto.
#Ejemplo:
#P = [2.55, 8, 10.5]
#C = [3, 2, 2]
#Tendremos entonces, por ejemplo, que se adquirieron 3 unidades Producto 1 a 2.55 soles
#cada una.
#El subtotal se obtendrá multiplicando los valores correspondientes en las listas P y C.
#La función mostrará:
#Subtotal producto 1: 5.1 soles
#Subtotal producto 2: 16 soles
#Subtotal producto 3: 21 soles
#Adicionalmente, la función retornará 42.1


def subtotal(lista,lista1):
    return [lista[i]* lista1[i] for i in range(len(lista))]# Se devuelve el valor de cada subtotal multiplicado
# El valor de len significa que recorre la lista hasta el final


def main():
    precio=input("Ingrese el precio de la lista:")
    lista = [ float(x) for x in precio.split()]
    cantidad=input("Ingrese la cantidad de productos:")
    lista1=[int(b)for b in cantidad.split()]

    print("Los subtotales son:", subtotal(lista,lista1))
    print("La suma de los subtotales es:",subtotal)


main()
