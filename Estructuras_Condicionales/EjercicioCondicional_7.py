# EJERCICIO 07: CALCULAR EL PAGO DE UNA LLAMADA TELEFÓNICA

# Declaración de variables
duracion_llamada: int
costo_llamada: float
impuesto: float
total_pagar: float
dia: str
turno: str

# Ingreso de datos
duracion_llamada = int(input("Ingrese la duración de la llamada en minutos: "))
dia = input("Ingrese el día de la llamada: ")
turno = input("Ingrese el turno (diurno/nocturno): ")

# Inicializar el costo de la llamada
costo_llamada = 0.0

# Cálculo del costo según la duración
if duracion_llamada <= 5:
    costo_llamada = duracion_llamada * 1.00

elif duracion_llamada <= 8:
    costo_llamada = (5 * 1.00) + ((duracion_llamada - 5) * 0.80)

elif duracion_llamada <= 10:
    costo_llamada = (5 * 1.00) + (3 * 0.80) + ((duracion_llamada - 8) * 0.70)

else:
    costo_llamada = (5 * 1.00) + (3 * 0.80) + (2 * 0.70) + ((duracion_llamada - 10) * 0.50)

# Cálculo del impuesto
if dia.lower() == "domingo":

    if turno.lower() == "nocturno":
        impuesto = costo_llamada * 0.05
    else:
        impuesto = costo_llamada * 0.03

else:
    impuesto = 0.0

# Cálculo del total a pagar
total_pagar = costo_llamada + impuesto

# Mostrar resultados
print("\nRESULTADO")
print(f"Costo de la llamada: S/ {costo_llamada:.2f}")
print(f"Impuesto aplicado: S/ {impuesto:.2f}")
print(f"Total a pagar: S/ {total_pagar:.2f}")