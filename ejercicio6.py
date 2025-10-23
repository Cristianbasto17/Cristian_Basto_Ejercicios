# Algoritmo para calcular el precio final de un traje con descuento

# Entrada
precio = float(input("Ingrese el precio del traje: "))

# Proceso
if precio > 2500:
    descuento = precio * 0.15
else:
    descuento = precio * 0.08

precio_final = precio - descuento

# Salidas
print(f"\nDescuento aplicado: ${descuento:.2f}")
print(f"Precio final a pagar: ${precio_final:.2f}")
