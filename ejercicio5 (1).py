# Conversión de litros a galones y cálculo del pago

# Entrada de datos
litros = float(input("Ingrese la cantidad de litros producidos: "))
precio_galon = float(input("Ingrese el precio por galón: "))

# Cálculos
galones = litros / 3.785
total = galones * precio_galon

# Salidas
print(f"\nCantidad en galones: {galones:.2f}")
print(f"Total a recibir: ${total:.2f}")
