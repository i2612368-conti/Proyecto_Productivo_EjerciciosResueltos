# EJERCICIO 02: PROMEDIO DE CUATRO EXÁMENES

# Declaración de variables
examen1: float
examen2: float
examen3: float
examen4: float
promedio: float

# Ingreso de datos
examen1 = float(input("Ingrese la nota del primer examen: "))
examen2 = float(input("Ingrese la nota del segundo examen: "))
examen3 = float(input("Ingrese la nota del tercer examen: "))
examen4 = float(input("Ingrese la nota del cuarto examen: "))

# Cálculo del promedio
promedio = (examen1 + examen2 + examen3 + examen4) / 4

# Mostrar resultado
print("\nRESULTADO")
print(f"El promedio final de las calificaciones es: {promedio:.2f}")