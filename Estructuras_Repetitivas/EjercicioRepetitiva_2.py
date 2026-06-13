# EJERCICIO 2: DETERMINAR CUÁNTOS NÚMEROS SON PARES, IMPARES, POSITIVOS, NEGATIVOS Y NEUTROS

# Declaración de variables
numero: int
contador_pares: int
contador_impares: int
contador_positivos: int
contador_negativos: int
contador_neutros: int
i: int

# Inicialización de contadores
contador_pares = 0
contador_impares = 0
contador_positivos = 0
contador_negativos = 0
contador_neutros = 0

# Ingreso de 10 números
for i in range(1, 11):

    numero = int(input(f"Ingrese el número {i}: "))

    # Verificar si es positivo, negativo o neutro
    if numero > 0:
        contador_positivos = contador_positivos + 1

    elif numero < 0:
        contador_negativos = contador_negativos + 1

    else:
        contador_neutros = contador_neutros + 1

    # Verificar si es par o impar
    if numero != 0:

        if numero % 2 == 0:
            contador_pares = contador_pares + 1
        else:
            contador_impares = contador_impares + 1

# Mostrar resultados
print("\nRESULTADO")
print("Cantidad de números pares:", contador_pares)
print("Cantidad de números impares:", contador_impares)
print("Cantidad de números positivos:", contador_positivos)
print("Cantidad de números negativos:", contador_negativos)
print("Cantidad de números neutros:", contador_neutros)