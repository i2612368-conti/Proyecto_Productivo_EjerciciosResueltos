# EJERCICIO 3: PORCENTAJES DE NÚMEROS RESPECTO A UN VALOR X

# Declaración de variables
n: int
x: int
numero: int
i: int

contador_menores: int
contador_mayores: int
contador_iguales: int
contador_entre_1_y_x: int
contador_sin_condicion: int

porcentaje_menores: float
porcentaje_mayores: float
porcentaje_iguales: float
porcentaje_entre_1_y_x: float
porcentaje_sin_condicion: float

# Inicialización de contadores
contador_menores = 0
contador_mayores = 0
contador_iguales = 0
contador_entre_1_y_x = 0

# Ingreso de datos
n = int(input("Ingrese la cantidad de números a evaluar: "))
x = int(input("Ingrese el valor de X: "))

# Lectura de los N números
for i in range(1, n + 1):

    numero = int(input(f"Ingrese el número {i}: "))

    # Menores que X
    if numero < x:
        contador_menores = contador_menores + 1

    # Mayores que X
    if numero > x:
        contador_mayores = contador_mayores + 1

    # Iguales a X
    if numero == x:
        contador_iguales = contador_iguales + 1

    # Comprendidos entre 1 y X
    if numero >= 1 and numero <= x:
        contador_entre_1_y_x = contador_entre_1_y_x + 1

# Cálculo de números que no cumplen la condición de estar entre 1 y X
contador_sin_condicion = n - contador_entre_1_y_x

# Cálculo de porcentajes
porcentaje_menores = (contador_menores * 100) / n
porcentaje_mayores = (contador_mayores * 100) / n
porcentaje_iguales = (contador_iguales * 100) / n
porcentaje_entre_1_y_x = (contador_entre_1_y_x * 100) / n
porcentaje_sin_condicion = (contador_sin_condicion * 100) / n

# Mostrar resultados
print("\nRESULTADO")
print(f"Porcentaje de números menores que X: {porcentaje_menores:.2f}%")
print(f"Porcentaje de números mayores que X: {porcentaje_mayores:.2f}%")
print(f"Porcentaje de números iguales a X: {porcentaje_iguales:.2f}%")
print(f"Porcentaje de números comprendidos entre 1 y X: {porcentaje_entre_1_y_x:.2f}%")
print(f"Porcentaje de números que no cumplen ninguna condición: {porcentaje_sin_condicion:.2f}%")