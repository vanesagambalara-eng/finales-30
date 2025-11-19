def es_primo(n):
    if n <= 1:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

num = int(input("Ingrese un numero para verificar si es primo "))
print("¿Es primo?:", es_primo(num))

