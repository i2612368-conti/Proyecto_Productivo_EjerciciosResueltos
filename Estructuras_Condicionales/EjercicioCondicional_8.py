# EJERCICIO 08: ORDENAR TRES NÚMEROS DE FORMA ASCENDENTE O DESCENDENTE

# Declaración de variables
numero1: int
numero2: int
numero3: int
orden: str

# Ingreso de datos
numero1 = int(input("Ingrese el primer número entero: "))
numero2 = int(input("Ingrese el segundo número entero: "))
numero3 = int(input("Ingrese el tercer número entero: "))

# Validar que los números sean diferentes
if numero1 == numero2 or numero1 == numero3 or numero2 == numero3:

    print("\nERROR")
    print("Los tres números deben ser diferentes.")

else:

    # Solicitar el tipo de ordenamiento
    orden = input("Ingrese el orden (ascendente/descendente): ")

    # Ordenamiento ascendente
    if orden.lower() == "ascendente":

        numeros = [numero1, numero2, numero3]
        numeros.sort()

        print("\nRESULTADO")
        print("Números ordenados de forma ascendente:")
        print(numeros)

    # Ordenamiento descendente
    elif orden.lower() == "descendente":

        numeros = [numero1, numero2, numero3]
        numeros.sort(reverse=True)

        print("\nRESULTADO")
        print("Números ordenados de forma descendente:")
        print(numeros)

    else:

        print("\nERROR")
        print("Debe ingresar 'ascendente' o 'descendente'.")