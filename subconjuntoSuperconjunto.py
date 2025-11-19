

A = set(map(int, input("Ingrese los elementos del conjunto A separados por espacios: ").split()))

B = set(map(int, input("Ingrese los elementos del conjunto B separados por espacios: ").split()))

if A.issubset(B):
    print("A es subconjunto de B")
else:
    print("A no es subconjunto de B")


if B.issuperset(A):
    print("B es superconjunto de A")
else:
    print("B no es superconjunto de A")
