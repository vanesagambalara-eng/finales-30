

contactos = {}

while True:
    
    nombre = input("Ingrese un nombre (o 'fin' para terminar): ")
    
    if nombre.lower() == "fin":
        break  
    
    
    telefono = input(f"Ingrese el teléfono de {nombre}: ")
    
    
    contactos[nombre] = telefono


print("Diccionario de contactos:", contactos)
