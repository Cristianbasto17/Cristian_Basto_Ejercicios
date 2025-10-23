import math

# Entrada de datos
H = float(input("Ingrese la hipotenusa (H): "))
R = float(input("Ingrese el radio (R): "))

# 1. Calcular el cateto faltante
cateto_faltante = math.sqrt(H**2 - R**2)

# 2. Área de un triángulo
area_triangulo = (R * cateto_faltante) / 2

# 3. Dos triángulos
area_triangulos = 2 * area_triangulo

# 4. Área de la semicircunferencia
area_semicirculo = (math.pi * R**2) / 2

# 5. Área total
area_total = area_triangulos + area_semicirculo

# Salidas
print("\n--- Resultados ---")
print(f"Cateto faltante: {cateto_faltante:.2f}")
print(f"Área total de los triángulos: {area_triangulos:.2f}")
print(f"Área de la parte semicircular: {area_semicirculo:.2f}")
print(f"Área total de la figura: {area_total:.2f}")
