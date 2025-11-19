
# Solicitar los elementos de la primera lista
A = list(map(int, input("Ingrese los números de la lista A separados por espacios: ").split()))

# Solicitar los elementos de la segunda lista
B = list(map(int, input("Ingrese los números de la lista B separados por espacios: ").split()))

# Filtrar solo los números pares
pares_A = set(x for x in A if x % 2 == 0)
pares_B = set(x for x in B if x % 2 == 0)

# Calcular la intersección de los pares
pares_comunes = pares_A & pares_B

# Mostrar resultado
print("Pares comunes:", pares_comunes)
