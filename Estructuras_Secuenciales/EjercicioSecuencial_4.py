# EJERCICIO 04: CÁLCULO DE COMISIONES Y SUELDO TOTAL DE UN VENDEDOR

# Declaración de variables
sueldo_base: float
venta1: float
venta2: float
venta3: float
total_ventas: float
comision: float
sueldo_total: float

# Ingreso de datos, Soles(S/.)
sueldo_base = float(input("Ingrese el sueldo base del vendedor: "))
venta1 = float(input("Ingrese el monto de la primera venta: "))
venta2 = float(input("Ingrese el monto de la segunda venta: "))
venta3 = float(input("Ingrese el monto de la tercera venta: "))

# Cálculo del total de ventas realizadas
total_ventas = venta1 + venta2 + venta3

# Cálculo de la comisión (25% del total de ventas)
comision = total_ventas * 0.25

# Cálculo del sueldo total
sueldo_total = sueldo_base + comision

# Mostrar resultados
print("\nRESULTADO")
print(f"El sueldo Base es: {sueldo_base}")
print(f"Total de ventas realizadas es: {total_ventas:.2f}")
print(f"Monto ganado por comisiones (25%) es: {comision:.2f}")
print(f"Sueldo total a recibir en el mes: {sueldo_total:.2f}")


