# EJERCICIO 10: COSTO DE UNA LLAMADA TELEFÓNICA INTERNACIONAL

# Declaración de variables
clave: int
minutos: float
costo_minuto: float
costo_total: float
zona: str

# Ingreso de datos
clave = int(input("Ingrese la clave de la zona geográfica: "))
minutos = float(input("Ingrese la cantidad de minutos hablados: "))

# Determinar la zona y el costo por minuto
if clave == 10:
    zona = "América del Norte"
    costo_minuto = 2.2

elif clave == 12:
    zona = "América del Centro"
    costo_minuto = 2.5

elif clave == 20:
    zona = "América del Sur"
    costo_minuto = 1.2

elif clave == 22:
    zona = "Asia"
    costo_minuto = 3.5

elif clave == 30:
    zona = "Europa"
    costo_minuto = 3.0

elif clave == 32:
    zona = "África"
    costo_minuto = 3.2

else:
    zona = "Zona no válida"
    costo_minuto = 0

# Calcular el costo total de la llamada
costo_total = minutos * costo_minuto

# Mostrar resultados
if costo_minuto > 0:

    print("\nRESULTADO")
    print("Zona geográfica:", zona)
    print(f"Costo por minuto: S/ {costo_minuto:.2f}")
    print("Minutos hablados:", minutos)
    print(f"Costo total de la llamada: S/ {costo_total:.2f}")

else:

    print("\nRESULTADO")
    print("La clave ingresada no existe.")