

x = int(input("Ingrese la coordenada x: "))
y = int(input("Ingrese la coordenada y: "))


limite_inferior = int(input("Ingrese el límite inferior del rango: "))
limite_superior = int(input("Ingrese el límite superior del rango: "))


coordenada = (x, y)


if limite_inferior <= coordenada[0] <= limite_superior and \
   limite_inferior <= coordenada[1] <= limite_superior:
    print("Dentro del rango")
else:
    print("Fuera del rango")
