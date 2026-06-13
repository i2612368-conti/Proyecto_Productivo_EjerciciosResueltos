# EJERCICIO 05: DETERMINAR EL TIPO DE TRIÁNGULO A PARTIR DE SUS TRES LADOS

# Declaración de variables
lado1: float
lado2: float
lado3: float
perimetro: float
semiperimetro: float
area: float

# Ingreso de datos
lado1 = float(input("Ingrese el primer lado del triángulo: "))
lado2 = float(input("Ingrese el segundo lado del triángulo: "))
lado3 = float(input("Ingrese el tercer lado del triángulo: "))

# Determinar el tipo de triángulo
if lado1 == lado2 and lado2 == lado3:

    # Cálculo del perímetro para un triángulo equilátero
    perimetro = lado1 + lado2 + lado3

    print("\nRESULTADO")
    print("El triángulo es EQUILÁTERO.")
    print("Perímetro del triángulo:", perimetro)

elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:

    print("\nRESULTADO")
    print("El triángulo es ISÓSCELES.")

    # Indicar cuáles lados son iguales
    if lado1 == lado2:
        print("Los lados iguales son:", lado1, "y", lado2)

    elif lado1 == lado3:
        print("Los lados iguales son:", lado1, "y", lado3)

    else:
        print("Los lados iguales son:", lado2, "y", lado3)

else:

    # Cálculo del área mediante la fórmula de Herón
    semiperimetro = (lado1 + lado2 + lado3) / 2
    area = (semiperimetro * (semiperimetro - lado1) * (semiperimetro - lado2) * (semiperimetro - lado3)) ** 0.5

    print("\nRESULTADO")
    print("El triángulo es ESCALENO.")
    print(f"Área del triángulo: {area:.2f}")