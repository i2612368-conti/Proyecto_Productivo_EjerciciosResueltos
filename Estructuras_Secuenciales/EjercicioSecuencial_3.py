# EJERCICIO 03: PORCENTAJE DE INVERSIÓN DE TRES PERSONAS

# Declaración de variables, enversión en soles(S/.)
inversion_persona1: float
inversion_persona2: float
inversion_persona3: float
inversion_total: float
porcentaje_persona1: float
porcentaje_persona2: float
porcentaje_persona3: float

# Ingreso de datos
inversion_persona1 = float(input("Ingrese la inversión de la primera persona: "))
inversion_persona2 = float(input("Ingrese la inversión de la segunda persona: "))
inversion_persona3 = float(input("Ingrese la inversión de la tercera persona: "))

# Cálculo de la inversión total
inversion_total = inversion_persona1 + inversion_persona2 + inversion_persona3

# Cálculo de los porcentajes de participación
porcentaje_persona1 = (inversion_persona1 / inversion_total) * 100
porcentaje_persona2 = (inversion_persona2 / inversion_total) * 100
porcentaje_persona3 = (inversion_persona3 / inversion_total) * 100

# Mostrar resultados
print("\nRESULTADO")
print("Inversión total:", inversion_total)
print(f"Porcentaje de la primera persona: {porcentaje_persona1:.2f}", "%")
print(f"Porcentaje de la segunda persona: {porcentaje_persona2:.2f}", "%")
print(f"Porcentaje de la tercera persona: {porcentaje_persona3:.2f}", "%") 
