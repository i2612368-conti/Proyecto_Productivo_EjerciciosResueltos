# EJERCICIO 06: CALCULAR APROXIMADAMENTE CUÁNTOS MESES, SEMANAS, DÍAS Y HORAS HA VIVIDO UNA PERSONA

# Declaración de variables
edad_anios: int
meses_vividos: int
semanas_vividas: int
dias_vividos: int
horas_vividas: int

# Ingreso de datos
edad_anios = int(input("Ingrese la edad de la persona en años: "))

# Cálculos aproximados
meses_vividos = edad_anios * 12
semanas_vividas = edad_anios * 52
dias_vividos = edad_anios * 365
horas_vividas = dias_vividos * 24

# Mostrar resultados
print("\nRESULTADO")
print("Meses vividos aproximadamente:", meses_vividos)
print("Semanas vividas aproximadamente:", semanas_vividas)
print("Días vividos aproximadamente:", dias_vividos)
print("Horas vividas aproximadamente:", horas_vividas)
