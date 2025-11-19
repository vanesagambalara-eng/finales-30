def es_palindromo(cadena):
    return cadena == invertir(cadena)

cadena = input("Ingrese una cadena para verificar si es palindroma ")
print("¿Es palíndromo? ", es_palindromo(cadena))

