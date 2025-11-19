

numeros = tuple(map(int, input("Ingrese los números de la tupla separados por espacios: ").split()))

suma = sum(numeros)


promedio = suma / len(numeros)


print("Suma =", suma)
print("Promedio =", promedio)
