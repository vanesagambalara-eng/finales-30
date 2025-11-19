def invertir(cadena):
    if cadena == "":
        return ""
    return invertir(cadena[1:]) + cadena[0]

texto = input("Ingrese una cadena para invertir ")
print("Invertida ", invertir(texto))

