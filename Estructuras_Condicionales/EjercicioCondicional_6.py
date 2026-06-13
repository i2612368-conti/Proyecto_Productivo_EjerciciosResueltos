# EJERCICIO 06: MOSTRAR LA HORA N SEGUNDOS DESPUÉS

# Declaración de variables
hora: int
minuto: int
segundo: int
n_segundos: int
total_segundos: int
nueva_hora: int
nuevo_minuto: int
nuevo_segundo: int

# Ingreso de datos
hora = int(input("Ingrese la hora (0-23): "))
minuto = int(input("Ingrese los minutos (0-59): "))
segundo = int(input("Ingrese los segundos (0-59): "))
n_segundos = int(input("Ingrese la cantidad de segundos a sumar: "))

# Convertir la hora ingresada a segundos
total_segundos = (hora * 3600) + (minuto * 60) + segundo

# Sumar los segundos indicados
total_segundos = total_segundos + n_segundos

# Ajustar en caso de superar las 24 horas
total_segundos = total_segundos % 86400

# Convertir nuevamente a horas, minutos y segundos
nueva_hora = total_segundos // 3600
total_segundos = total_segundos % 3600

nuevo_minuto = total_segundos // 60
nuevo_segundo = total_segundos % 60

# Mostrar resultado
print("\nRESULTADO")
print("La nueva hora es:",
      f"{nueva_hora:02d}:{nuevo_minuto:02d}:{nuevo_segundo:02d}")