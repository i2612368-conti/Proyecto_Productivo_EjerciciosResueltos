# EJERCICIO 6: MOSTRAR UN CRONÓMETRO (HH:MM:SS)

# Importar la librería para controlar el tiempo
import time

# Declaración de variables
horas: int
minutos: int
segundos: int

# Inicialización de variables
horas = 0
minutos = 0
segundos = 0

# Cronómetro referencial
while True:

    # Mostrar el tiempo en formato HH:MM:SS
    print(f"{horas:02d}:{minutos:02d}:{segundos:02d}")

    # Esperar 1 segundo
    time.sleep(1)

    # Incrementar segundos
    segundos = segundos + 1

    # Control de segundos
    if segundos == 60:
        segundos = 0
        minutos = minutos + 1

    # Control de minutos
    if minutos == 60:
        minutos = 0
        horas = horas + 1

    # Control de horas
    if horas == 24:
        horas = 0