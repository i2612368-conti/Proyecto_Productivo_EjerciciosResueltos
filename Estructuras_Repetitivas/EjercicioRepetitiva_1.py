# EJERCICIO 1: CALCULAR LA SUMA Y EL PROMEDIO DE LOS NÚMEROS PARES E IMPARES DE 1 HASTA N

# Declaración de variables
n: int
numero: int
suma_pares: int
suma_impares: int
contador_pares: int
contador_impares: int
promedio_pares: float
promedio_impares: float

# Inicialización de variables
suma_pares = 0
suma_impares = 0
contador_pares = 0
contador_impares = 0

# Ingreso de datos
n = int(input("Ingrese el valor de N: "))

# Recorrido desde 1 hasta N
for numero in range(1, n + 1):

    # Verificar si el número es par
    if numero % 2 == 0:
        suma_pares = suma_pares + numero
        contador_pares = contador_pares + 1

    # Si no es par, es impar
    else:
        suma_impares = suma_impares + numero
        contador_impares = contador_impares + 1

# Cálculo de promedios
if contador_pares > 0:
    promedio_pares = suma_pares / contador_pares
else:
    promedio_pares = 0

if contador_impares > 0:
    promedio_impares = suma_impares / contador_impares
else:
    promedio_impares = 0

# Mostrar resultados
print("\nRESULTADO")
print("Suma de números pares:", suma_pares)
print(f"Promedio de números pares: {promedio_pares:.2f}")
print("Suma de números impares:", suma_impares)
print(f"Promedio de números impares: {promedio_impares:.2f}")