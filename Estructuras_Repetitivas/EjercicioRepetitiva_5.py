# EJERCICIO 05: CALCULAR EL AHORRO ACUMULADO DURANTE 12 MESES
import time

# Declaración de variables
deposito: float
ahorro_acumulado: float
mes: int

# Inicialización del ahorro acumulado
ahorro_acumulado = 0.0

# Ingreso de depósitos mensuales
for mes in range(1, 13):
    deposito = float(input(f"Ingrese el depósito del mes {mes}: S/ "))
    # Acumular el ahorro
    ahorro_acumulado = ahorro_acumulado + deposito

    # Mostrar el ahorro acumulado hasta el mes actual
    print(f"Ahorro acumulado al finalizar el mes {mes}: S/ {ahorro_acumulado:.2f}")

# Mostrar el ahorro total del año
print("\nRESULTADO")
print(f"Ahorro total acumulado en los 12 meses: S/ {ahorro_acumulado:.2f}")