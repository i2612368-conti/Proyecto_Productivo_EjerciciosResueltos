# EJERCICIO 10: DENOMINACIONES DE DINERO EN UN CAJERO AUTOMÁTICO

# Declaración de variables
monto_retirar: int
billetes_200: int
billetes_100: int
billetes_50: int
billetes_20: int
billetes_10: int
moneda_5: int
moneda_1: int
residuo: int

# Ingreso de datos
monto_retirar = int(input("Ingrese la cantidad de dinero a retirar: "))

# Cálculo de billetes de S/200
billetes_200 = monto_retirar // 200
residuo = monto_retirar % 200

# Cálculo de billetes de S/100
billetes_100 = residuo // 100
residuo = residuo % 100

# Cálculo de billetes de S/50
billetes_50 = residuo // 50
residuo = residuo % 50

# Cálculo de billetes de S/20
billetes_20 = residuo // 20
residuo = residuo % 20

# Cálculo de billetes de S/10
billetes_10 = residuo // 10
residuo = residuo % 10

# Cálculo de monedas de S/5
monedas_5 = residuo // 5
residuo = residuo % 5

# Cálculo de monedas de S/1
monedas_1 = residuo

# Mostrar resultados
print("\nRESULTADO")
print("Billetes de S/200:", billetes_200)
print("Billetes de S/100:", billetes_100)
print("Billetes de S/50 :", billetes_50)
print("Billetes de S/20 :", billetes_20)
print("Billetes de S/10 :", billetes_10)
print("Monedas de S/5   :", monedas_5)
print("Monedas de S/1   :", monedas_1)