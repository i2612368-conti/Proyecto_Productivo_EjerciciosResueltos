# EJERCICIO 04: CÁLCULO DE COLEGIATURA SEGÚN PROMEDIO DEL ALUMNO

# Declaración de variables
numero_materias: int
promedio: float
costo_materia: float
colegiatura_completa: float
descuento: float
monto_pagar: float

# Ingreso de datos
numero_materias = int(input("Ingrese la cantidad de materias que cursa el alumno: "))
promedio = float(input("Ingrese el promedio del último periodo: "))

# Asignación del costo por materia
costo_materia = 100.0

# Cálculo de la colegiatura completa
colegiatura_completa = numero_materias * costo_materia

# Evaluar si corresponde descuento
if promedio >= 18:
    # Se aplica un descuento del 50% sobre la mitad de los cursos
    descuento = (numero_materias / 2) * costo_materia * 0.50
    monto_pagar = colegiatura_completa - descuento

    print("\nRESULTADO")
    print("El alumno obtiene el beneficio del descuento.")
    print("Descuento aplicado: S/", descuento)
    print("Monto a pagar: S/", monto_pagar)
else:
    monto_pagar = colegiatura_completa

    print("\nRESULTADO")
    print("El alumno no obtiene descuento.")
    print("Monto a pagar: S/", monto_pagar)