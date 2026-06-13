# EJERCICIO 03: DETERMINAR SI UNA PERSONA DEBE TRIBUTAR Y CALCULAR EL IMPUESTO

# Declaración de variables
edad: int
ingreso_mensual: float
impuesto: float

# Ingreso de datos
edad = int(input("Ingrese su edad: "))
ingreso_mensual = float(input("Ingrese su ingreso mensual (S/): "))

# Evaluar si debe tributar
if edad > 18 and ingreso_mensual >= 3000:
    impuesto = ingreso_mensual * 0.05

    print("\nRESULTADO")
    print("El usuario debe tributar.")
    print("Monto a tributar (5%): S/", impuesto)
else:
    print("\nRESULTADO")
    print("El usuario no debe tributar.")