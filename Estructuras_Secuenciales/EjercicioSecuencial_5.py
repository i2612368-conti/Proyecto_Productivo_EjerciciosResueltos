# EJERCICIO 05: GANANCIA DE UNA INVERSIÓN EN UN BANCO

# Declaración de variables
capital_inicial: float
tasa_interes_mensual: float
interes_mensual: float
ganancia_anual: float
monto_final: float

# Ingreso de datos, Soles(S/.)
capital_inicial = float(input("Ingrese el capital a invertir: "))

# Asignación de la tasa de interés mensual (2%)
tasa_interes_mensual = 0.02

# Cálculo del interés ganado en un mes
interes_mensual = capital_inicial * tasa_interes_mensual

# Cálculo de la ganancia obtenida en un año (12 meses)
ganancia_anual = interes_mensual * 12

# Cálculo del monto final después de un año
monto_final = capital_inicial + ganancia_anual

# Mostrar resultados
print("\nRESULTADO")
print(f"Capital inicial: {capital_inicial}")
print(f"Ganancia obtenida en un año: {ganancia_anual:.2f}")
print(f"Monto final después de un año: {monto_final:.2f}")