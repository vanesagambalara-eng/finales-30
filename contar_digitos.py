def contar_digitos(n):
    n = abs(n)
    if n == 0:
        return 1
    contador = 0
    while n > 0:
        n //= 10
        contador += 1
    return contador

n = int(input("Ingrese un numero para contar sus digitos: "))
print("Cantidad de digitos:", contar_digitos(n))
