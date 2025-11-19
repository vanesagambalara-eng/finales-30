

A = set(map(int, input("Ingrese los elementos del conjunto A separados por espacios: ").split()))


B = set(map(int, input("Ingrese los elementos del conjunto B separados por espacios: ").split()))


diferencia_simetrica = A ^ B  

print("Diferencia simétrica:", diferencia_simetrica)
