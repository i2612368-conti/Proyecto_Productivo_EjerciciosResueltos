# EJERCICIO 08: CALCULAR EL ÁREA DE UN TERRENO CON FORMA A

# Declaración de variables
lado_a: float
lado_b: float
lado_c: float
area_rectangulo: float
area_triangulo: float
area_total: float

# Ingreso de datos
lado_a = float(input("Ingrese el valor del lado A: "))
lado_b = float(input("Ingrese el valor del lado B: "))
lado_c = float(input("Ingrese el valor del lado C: "))

# Cálculo del área del rectángulo inferior
area_rectangulo = lado_b * lado_c

# Cálculo del área del triángulo superior
# La altura del triángulo es (A - C)
area_triangulo = (lado_b * (lado_a - lado_c)) / 2

# Cálculo del área total del terreno
area_total = area_rectangulo + area_triangulo

# Mostrar resultados
print("\nRESULTADO")
print(f"Área del rectángulo: {area_rectangulo}")
print(f"Área del triángulo: {area_triangulo}")
print(f"Área total del terreno: {area_total}")