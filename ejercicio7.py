# Algoritmo para calcular el presupuesto de un banquete

# Entrada de datos
personas = int(input("Ingrese el número de personas: "))

# Determinar el costo por persona
if personas <= 200:
    costo_por_persona = 95
elif personas <= 300:
    costo_por_persona = 85
else:
    costo_por_persona = 75

# Calcular presupuesto total
presupuesto = personas * costo_por_persona

# Mostrar resultados
print(f"\nCosto por persona: ${costo_por_persona:.2f}")
print(f"Presupuesto total: ${presupuesto:.2f}")
