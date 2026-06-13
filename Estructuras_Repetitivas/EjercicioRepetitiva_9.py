# EJERCICIO 9: CALCULAR EL PRODUCTO 100 x 98 x 96 x 94 x ... x 2
# UTILIZANDO ARRAYS

# Declaración de variables
numeros: list
numero: int
producto: int

# Inicialización de variables
numeros = []
producto = 1

# Almacenar los números pares descendentes desde 100 hasta 2
for numero in range(100, 0, -2):
    numeros.append(numero)

# Calcular el producto de todos los elementos del array
for numero in numeros:
    producto = producto * numero

# Mostrar el contenido del array
print("Elementos del array:")
print(numeros)

# Mostrar resultado
print("\nRESULTADO")
print("Producto total:", producto)