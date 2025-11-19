

entrada = input("Ingrese los elementos separados por espacios: ")


lista = entrada.split()


tupla_sin_repetidos = tuple(set(lista))


print("Tupla sin elementos repetidos:")
print(tupla_sin_repetidos)
