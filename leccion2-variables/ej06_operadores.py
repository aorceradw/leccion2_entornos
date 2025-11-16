# Ejercicio 6: Operadores en acción
# Pido dos números y muestro operaciones básicas. Si interrumpe, aviso.

try:
    a = int(input("a: "))
    b = int(input("b: "))

    print(f"{a} + {b} = {a + b}")
    print(f"{a} - {b} = {a - b}")
    print(f"{a} * {b} = {a * b}")
    print(f"{a} / {b} = {a / b}")

except ValueError:
    print("Error: introduce números válidos")
except ZeroDivisionError:
    print("Error: división por cero")
finally:
    print("Fin ejercicio 6")
