# EJERCICIO 09: CÁLCULO DEL TOTAL A PAGAR POR LA COMPRA DE CAMISAS

# Declaración de variables
cantidad_camisas: int
precio_camisa: float
compra_sin_descuento: float
porcentaje_descuento: float
monto_descuento: float
compra_con_descuento: float

# Ingreso de datos
cantidad_camisas = int(input("Ingrese la cantidad de camisas a comprar: "))
precio_camisa = float(input("Ingrese el precio de cada camisa: S/ "))

# Cálculo de la compra sin descuento
compra_sin_descuento = cantidad_camisas * precio_camisa

# Determinar el porcentaje de descuento
if cantidad_camisas >= 1 and cantidad_camisas <= 4:
    porcentaje_descuento = 12.5

elif cantidad_camisas >= 5 and cantidad_camisas <= 8:
    porcentaje_descuento = 20.0

else:
    porcentaje_descuento = 31.5

# Cálculo del monto de descuento
monto_descuento = compra_sin_descuento * (porcentaje_descuento / 100)

# Cálculo de la compra con descuento
compra_con_descuento = compra_sin_descuento - monto_descuento

# Mostrar resultados
print("\nRESULTADO")
print(f"Compra sin descuento: S/ {compra_sin_descuento:.2f}")
print(f"Porcentaje de descuento: {porcentaje_descuento}%")
print(f"Monto de descuento: S/ {monto_descuento:.2f}")
print(f"Compra con descuento: S/ {compra_con_descuento:.2f}")