# EJERCICIO 4: DETERMINAR EL NÚMERO MÁXIMO Y EL NÚMERO MÍNIMO DE UNA LISTA DE N NÚMEROS

# Declaración de variables
n: int
numero: float
maximo: float
minimo: float
i: int

# Ingreso de datos
n = int(input("Ingrese la cantidad de números: "))

# Lectura del primer número
numero = float(input("Ingrese el número 1: "))

# Inicializar máximo y mínimo con el primer número
maximo = numero
minimo = numero

# Lectura de los números restantes
for i in range(2, n + 1):

    numero = float(input(f"Ingrese el número {i}: "))

    # Determinar el máximo
    if numero > maximo:
        maximo = numero

    # Determinar el mínimo
    if numero < minimo:
        minimo = numero

# Mostrar resultados
print("\nRESULTADO")
print(f"Número máximo: {maximo:.2f}")
print(f"Número mínimo: {minimo:.2f}")