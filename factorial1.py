def factorial(n):
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado

num = int(input("Ingrese un numero para calcular su factorial "))
print("El factorial es ", factorial(num))

