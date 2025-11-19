

notas = {}

while True:
    
    nombre = input("Ingrese el nombre del estudiante (o 'fin' para terminar): ")
    
    if nombre.lower() == "fin":
        break 
    
    
    try:
        nota = float(input(f"Ingrese la nota de {nombre}: "))
    except ValueError:
        print("Por favor ingrese un número válido para la nota.")
        continue
    
    
    notas[nombre] = nota


if notas:
    promedio = sum(notas.values()) / len(notas)
    print(f"Promedio general: {promedio:.2f}")
else:
    print("No se ingresaron notas.")
