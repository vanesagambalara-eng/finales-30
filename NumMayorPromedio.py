

numeros = input("Ingrese una lista de números separados por espacios: ")


lista = [int(x) for x in numeros.split()]


promedio = sum(lista) / len(lista)

mayores = [num for num in lista if num > promedio]

print(f"Promedio: {promedio}")
print(f"Mayores que el promedio: {mayores}")
