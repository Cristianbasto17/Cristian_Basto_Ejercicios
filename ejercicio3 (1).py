# Cálculo del área de una figura compuesta por un triángulo y un rectángulo

# Entradas
B = float(input("Ingrese la base (B): "))
A = float(input("Ingrese la altura total (A): "))
C = float(input("Ingrese la altura del rectángulo (C): "))

# Cálculos
AT = (B * (A - C)) / 2   # Área del triángulo
AR = B * C               # Área del rectángulo
area = AT + AR           # Área total

# Salidas (sin formato decimal)
print("\nÁrea del triángulo:", AT)
print("Área del rectángulo:", AR)
print("Área total de la figura:", area)
