

A = [[1, 2], 
     [3, 4]]

B = [[5, 6], 
     [7, 8]]


filas_A = len(A)
columnas_A = len(A[0])
filas_B = len(B)
columnas_B = len(B[0])

if filas_A != filas_B or columnas_A != columnas_B:
    print("Error: Las matrices deben tener el mismo tamaño.")
else:
    
    suma = []

    for i in range(filas_A):
        fila = []
        for j in range(columnas_A):
            fila.append(A[i][j] + B[i][j])
        suma.append(fila)

    
    print("Matriz suma:")
    for fila in suma:
        print(fila)

