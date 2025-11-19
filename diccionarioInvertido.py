

dic = {}

while True:
    entrada = input("Ingrese clave y valor separados por espacio (o 'fin' para terminar): ")
    if entrada.lower() == "fin":
        break
    try:
        clave, valor = entrada.split()
        dic[clave] = valor
    except ValueError:
        print("Ingrese correctamente la clave y el valor separados por un espacio.")


dic_invertido = {v: k for k, v in dic.items()}

print("Diccionario invertido:", dic_invertido)
