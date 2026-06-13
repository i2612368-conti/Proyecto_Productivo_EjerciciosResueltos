# EJERCICIO 01: CALCULAR EL TOTAL A PAGAR POR LA COMPRA DE LLANTAS

# Declaración de variables
cantidad_llantas: int
precio_llanta: float
total_pagar: float

# Ingreso de datos
cantidad_llantas = int(input("Ingrese la cantidad de llantas a comprar: "))

# Determinar el precio por llanta
if cantidad_llantas < 5:
    precio_llanta = 150.0
else:
    precio_llanta = 120.0

# Cálculo del total a pagar
total_pagar = cantidad_llantas * precio_llanta

# Mostrar resultados
print("\nRESULTADO")
print("Cantidad de llantas:", cantidad_llantas)
print(f"Precio por llanta: S/ {precio_llanta}")
print(f"Total a pagar: S/ {total_pagar}")
