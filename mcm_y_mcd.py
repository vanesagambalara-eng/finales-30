def mcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def mcm(a, b):
    return abs(a * b) // mcd(a, b)

a = int(input("Ingrese el primer numero "))
b = int(input("Ingrese el segundo numero "))

print("El mcm es ", mcm(a, b))



