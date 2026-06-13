# EJERCICIO 01: CÁLCULO DE VELOCIDAD FINAL (MRUV) ---")

# Definicion de las variables 
velocidad_inicial: float
aceleracion: float
tiempo: float
velocidad_final: float

# Definición de los datos de entrada
velocidad_inicial = 0  # m/s
aceleracion = 0.8      # m/s^2
tiempo = 30            # segundos

# Aplicación directa de la fórmula: Vf = Vi + a * t
velocidad_final_ms = velocidad_inicial + (aceleracion * tiempo)

# Conversión opcional a km/h (multiplicando por 3.6)
velocidad_final_kmh = velocidad_final_ms * 3.6

# Mostrar los resultados en pantalla
print("\nRESULTADO")
print(f"La velocidad final en m/s es: {velocidad_final_ms:.2f} m/s")
print(f"La velocidad final en km/h es: {velocidad_final_kmh:.2f} km/h")