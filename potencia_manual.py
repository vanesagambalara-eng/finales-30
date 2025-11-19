def potencia(base, exponente):
    resultado = 1
    for _ in range(exponente):
        resultado *= base
    return resultado

base = int(input("Ingrese la base "))
exponente = int(input("Ingrese el exponente "))
print("Resultado ", potencia(base, exponente))
