# EJERCICIO 10: ANÁLISIS DE NOTAS DE UN SALÓN

# Declaración de variables
cantidad_estudiantes: int
nota: int
i: int

notas: list

mayor_nota: int
menor_nota: int

cantidad_mayor: int
cantidad_menor: int

suma_notas: int
promedio_notas: float

cantidad_pares: int
cantidad_impares: int

cantidad_aprobados: int
cantidad_desaprobados: int

porcentaje_aprobados: float
porcentaje_desaprobados: float

# Inicialización de variables
notas = []
suma_notas = 0

cantidad_pares = 0
cantidad_impares = 0

cantidad_aprobados = 0
cantidad_desaprobados = 0

# Ingreso y validación de la cantidad de estudiantes
cantidad_estudiantes = int(input("Ingrese la cantidad de estudiantes (entre 5 y 20): "))

while cantidad_estudiantes < 5 or cantidad_estudiantes > 20:
    print("Error. La cantidad debe estar entre 5 y 20.")
    cantidad_estudiantes = int(input("Ingrese nuevamente la cantidad de estudiantes: "))

# Lectura y validación de notas
for i in range(1, cantidad_estudiantes + 1):

    nota = int(input(f"Ingrese la nota del estudiante {i}: "))

    while nota < 0 or nota > 20:
        print("Error. La nota debe estar entre 0 y 20.")
        nota = int(input(f"Ingrese nuevamente la nota del estudiante {i}: "))

    notas.append(nota)

    suma_notas = suma_notas + nota

    # Contar notas pares e impares
    if nota % 2 == 0:
        cantidad_pares = cantidad_pares + 1
    else:
        cantidad_impares = cantidad_impares + 1

    # Contar aprobados y desaprobados
    if nota >= 13:
        cantidad_aprobados = cantidad_aprobados + 1
    else:
        cantidad_desaprobados = cantidad_desaprobados + 1

# Obtener mayor y menor nota
mayor_nota = max(notas)
menor_nota = min(notas)

# Contar cuántas veces aparecen la mayor y menor nota
cantidad_mayor = notas.count(mayor_nota)
cantidad_menor = notas.count(menor_nota)

# Calcular promedio
promedio_notas = suma_notas / cantidad_estudiantes

# Calcular porcentajes
porcentaje_aprobados = (cantidad_aprobados * 100) / cantidad_estudiantes
porcentaje_desaprobados = (cantidad_desaprobados * 100) / cantidad_estudiantes

# Mostrar resultados
print("\nRESULTADO")
print("a) La mayor nota es:", mayor_nota)
print("b) La menor nota es:", menor_nota)
print("c) Cantidad de alumnos con la mayor nota:", cantidad_mayor)
print("d) Cantidad de alumnos con la menor nota:", cantidad_menor)
print(f"e) Promedio de notas del salón: {promedio_notas:.2f}")
print("f) Cantidad de notas pares:", cantidad_pares)
print("g) Cantidad de notas impares:", cantidad_impares)
print("h) Cantidad de alumnos aprobados:", cantidad_aprobados)
print("i) Cantidad de alumnos desaprobados:", cantidad_desaprobados)
print(f"j) Porcentaje de alumnos aprobados: {porcentaje_aprobados:.2f}%")
print(f"k) Porcentaje de alumnos desaprobados: {porcentaje_desaprobados:.2f}%")