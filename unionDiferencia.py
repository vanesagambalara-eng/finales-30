

A = set(map(int, input("Ingrese los elementos del conjunto A separados por espacios: ").split()))


B = set(map(int, input("Ingrese los elementos del conjunto B separados por espacios: ").split()))


union = A | B


diferencia = A - B

print("Unión:", union)
print("Diferencia:", diferencia)
 