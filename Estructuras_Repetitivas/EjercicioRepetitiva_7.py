# EJERCICIO 7: CALCULAR EL FACTORIAL DE DOS NÚMEROS E INDICAR HASTA QUÉ VALOR SON IGUALES

# Declaración de variables
numero1: int
numero2: int
factorial1: int
factorial2: int
i: int
limite_comun: int
desarrollo1: str
desarrollo2: str

# Inicialización de variables
factorial1 = 1
factorial2 = 1
desarrollo1 = ""
desarrollo2 = ""

# Ingreso de datos
numero1 = int(input("Ingrese el primer número: "))
numero2 = int(input("Ingrese el segundo número: "))

# Cálculo del factorial del primer número
for i in range(1, numero1 + 1):

    factorial1 = factorial1 * i

    if i == 1:
        desarrollo1 = str(i)
    else:
        desarrollo1 = desarrollo1 + " x " + str(i)

# Cálculo del factorial del segundo número
for i in range(1, numero2 + 1):

    factorial2 = factorial2 * i

    if i == 1:
        desarrollo2 = str(i)
    else:
        desarrollo2 = desarrollo2 + " x " + str(i)

# Determinar hasta qué valor son iguales
if numero1 < numero2:
    limite_comun = numero1
else:
    limite_comun = numero2

# Mostrar resultados
print("\nRESULTADO")
print(f"{numero1}! = {desarrollo1}")
print(f"Factorial de {numero1}: {factorial1}")

print()

print(f"{numero2}! = {desarrollo2}")
print(f"Factorial de {numero2}: {factorial2}")

print()
print(f">> Son iguales hasta el múltiplo {limite_comun}")