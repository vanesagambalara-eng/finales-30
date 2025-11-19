

filas = int(input("Ingrese el número de filas: "))
columnas = int(input("Ingrese el número de columnas: "))


matriz = []
print("Ingrese la matriz fila por fila:")

for i in range(filas):
    fila = list(map(int, input(f"Fila {i+1}: ").split()))
    matriz.append(fila)


transpuesta = []
for j in range(columnas):
    nueva_fila = []
    for i in range(filas):
        nueva_fila.append(matriz[i][j])
    transpuesta.append(nueva_fila)


print("\nMatriz transpuesta:")
for fila in transpuesta:
    print(fila)
