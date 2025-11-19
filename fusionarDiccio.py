

def ingresar_diccionario(nombre):
    dic = {}
    print(f"Ingrese los elementos del diccionario {nombre} (clave y valor separados por espacio, 'fin' para terminar):")
    while True:
        entrada = input()
        if entrada.lower() == "fin":
            break
        try:
            clave, valor = entrada.split()
            dic[clave] = int(valor)  
        except ValueError:
            print("Ingrese correctamente clave y valor separados por espacio.")
    return dic


A = ingresar_diccionario("A")
B = ingresar_diccionario("B")

fusionado = A.copy()  
fusionado.update(B)  

print("Diccionario fusionado:", fusionado)
