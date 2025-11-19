

listaA = input("Ingrese los números de la lista A separados por espacios: ")
listaB = input("Ingrese los números de la lista B separados por espacios: ")


A = [int(x) for x in listaA.split()]
B = [int(x) for x in listaB.split()]


if len(A) != len(B):
    print("Error: Las listas deben tener el mismo tamaño.")
else:
    
    producto_escalar = sum(A[i] * B[i] for i in range(len(A)))

    
    print("Producto escalar =", producto_escalar)
