# EJERCICIO 8: CONTROL DE ASISTENTES A UNA FIESTA

# Declaración de variables
sexo: str
respuesta: str

cantidad_personas: int
cantidad_hombres: int
cantidad_mujeres: int

edad: int
suma_edades_hombres: int
suma_edades_mujeres: int

promedio_hombres: float
promedio_mujeres: float

edad_mayor: int
edad_menor: int

# Inicialización de variables
cantidad_personas = 0
cantidad_hombres = 0
cantidad_mujeres = 0

suma_edades_hombres = 0
suma_edades_mujeres = 0

# Registro obligatorio de la primera persona
edad = int(input("Ingrese la edad de la persona: "))
sexo = input("Ingrese el sexo (H/M): ")

cantidad_personas = 1
edad_mayor = edad
edad_menor = edad

# Procesar primera persona
if sexo.upper() == "H":
    cantidad_hombres = 1
    suma_edades_hombres = edad

elif sexo.upper() == "M":
    cantidad_mujeres = 1
    suma_edades_mujeres = edad

# Preguntar si desea registrar otra persona
respuesta = input("¿Desea registrar otra persona? (S/N): ")

# Ingreso de las demás personas
while respuesta.upper() == "S":

    edad = int(input("Ingrese la edad de la persona: "))
    sexo = input("Ingrese el sexo (H/M): ")

    cantidad_personas = cantidad_personas + 1

    # Determinar edad mayor
    if edad > edad_mayor:
        edad_mayor = edad

    # Determinar edad menor
    if edad < edad_menor:
        edad_menor = edad

    # Acumular datos según sexo
    if sexo.upper() == "H":
        cantidad_hombres = cantidad_hombres + 1
        suma_edades_hombres = suma_edades_hombres + edad

    elif sexo.upper() == "M":
        cantidad_mujeres = cantidad_mujeres + 1
        suma_edades_mujeres = suma_edades_mujeres + edad

    respuesta = input("¿Desea registrar otra persona? (S/N): ")

# Cálculo de promedios
if cantidad_hombres > 0:
    promedio_hombres = suma_edades_hombres / cantidad_hombres
else:
    promedio_hombres = 0

if cantidad_mujeres > 0:
    promedio_mujeres = suma_edades_mujeres / cantidad_mujeres
else:
    promedio_mujeres = 0

# Mostrar resultados
print("\nRESULTADO")
print("Cantidad total de asistentes:", cantidad_personas)
print("Cantidad de hombres:", cantidad_hombres)
print("Cantidad de mujeres:", cantidad_mujeres)
print(f"Promedio de edad de hombres: {promedio_hombres:.2f}")
print(f"Promedio de edad de mujeres: {promedio_mujeres:.2f}")
print("Edad de la persona más joven:", edad_menor)
print("Edad de la persona de mayor edad:", edad_mayor)