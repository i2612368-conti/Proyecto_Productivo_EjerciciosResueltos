# EJERCICIO 02: DETERMINAR EL NÚMERO MAYOR Y EL NÚMERO MENOR DE TRES NÚMEROS

# Declaración de variables
numero1: float
numero2: float
numero3: float
mayor: float
menor: float

# Ingreso de datos
numero1 = float(input("Ingrese el primer número: "))
numero2 = float(input("Ingrese el segundo número: "))
numero3 = float(input("Ingrese el tercer número: "))

# Determinar el número mayor
if numero1 >= numero2 and numero1 >= numero3:
    mayor = numero1
elif numero2 >= numero1 and numero2 >= numero3:
    mayor = numero2
else:
    mayor = numero3

# Determinar el número menor
if numero1 <= numero2 and numero1 <= numero3:
    menor = numero1
elif numero2 <= numero1 and numero2 <= numero3:
    menor = numero2
else:
    menor = numero3

# Mostrar resultados
print("\nRESULTADO")
print("Número mayor:", mayor)
print("Número menor:", menor)