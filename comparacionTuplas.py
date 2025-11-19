

tupla1 = tuple(map(int, input("Ingrese los elementos de la primera tupla separados por espacios: ").split()))
tupla2 = tuple(map(int, input("Ingrese los elementos de la segunda tupla separados por espacios: ").split()))


if tupla1 > tupla2:
    print("La primera tupla es mayor.")
elif tupla1 < tupla2:
    print("La segunda tupla es mayor.")
else:
    print("Las dos tuplas son iguales.")
