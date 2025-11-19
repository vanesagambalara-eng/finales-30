
nombre = input("Ingrese el nombre: ")
edad = int(input("Ingrese la edad: "))
pais = input("Ingrese el país: ")


datos = (nombre, edad, pais)


nombre, edad, pais = datos


print("\nDatos ingresados:")
print("Nombre:", nombre)
print("Edad:", edad)
print("País:", pais)
