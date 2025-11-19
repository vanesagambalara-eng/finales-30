

n = int(input("Ingrese el valor de n: "))


matriz_identidad = []

for i in range(n):
    fila = []
    for j in range(n):
        if i == j:
            fila.append(1)
        else:
            fila.append(0)
    matriz_identidad.append(fila)


for fila in matriz_identidad:
    print(fila)
