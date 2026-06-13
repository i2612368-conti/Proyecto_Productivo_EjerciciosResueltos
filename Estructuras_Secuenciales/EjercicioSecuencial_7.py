# EJERCICIO 07: COBRO DE UN ESTACIONAMIENTO

# Declaración de variables
horas: int
minutos: int
costo_horas: float
costo_minutos: float
cobro_total: float

# Ingreso de datos
horas = int(input("Ingrese la cantidad de horas utilizadas: "))
minutos = int(input("Ingrese los minutos adicionales: "))

# Cálculo del costo por horas
costo_horas = horas * 5.00

# Cálculo del costo por minutos restantes
costo_minutos = minutos * 0.10

# Cálculo del cobro total
cobro_total = costo_horas + costo_minutos

# Mostrar resultados
print("\nRESULTADO")
print(f"Costo por horas: S/ {costo_horas}")
print(f"Costo por minutos: S/ {costo_minutos}")
print(f"Cobro total: S/ {cobro_total}")