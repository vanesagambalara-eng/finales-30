def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: division por cero"
    return a / b

def calculadora():
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")

    opcion = int(input("Elija una opcion: "))
    a = float(input("Ingrese el primer numero: "))
    b = float(input("Ingrese el segundo numero: "))

    if opcion == 1:
        print(sumar(a, b))
    elif opcion == 2:
        print(restar(a, b))
    elif opcion == 3:
        print(multiplicar(a, b))
    elif opcion == 4:
        print(dividir(a, b))
    else:
        print("Opcion invalida")



