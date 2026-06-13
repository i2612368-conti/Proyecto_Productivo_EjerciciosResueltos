# EJERCICIO 09: CÁLCULO DEL MONTO A PAGAR CON DESCUENTO Y EL CAMBIO

# Declaración de variables
monto_base: float
porcentaje_descuento: float
monto_pagado: float
descuento: float
monto_final: float
cambio: float

# Ingreso de datos
monto_base = float(input("Ingrese el monto base de la compra: "))
porcentaje_descuento = float(input("Ingrese el porcentaje de descuento (%): "))
monto_pagado = float(input("Ingrese el monto con el que paga el cliente: "))

# Cálculo del descuento
descuento = monto_base * (porcentaje_descuento / 100)

# Cálculo del monto final a pagar
monto_final = monto_base - descuento

# Cálculo del cambio
cambio = monto_pagado - monto_final

# Mostrar resultados
print("\nRESULTADO")
print(f"Monto base de la compra: S/ {monto_base}")
print(f"Descuento aplicado: S/ {descuento}")
print(f"Monto final a pagar: S/ {monto_final:.2f}")
print(f"Cambio a devolver: S/ {cambio:.2f}")