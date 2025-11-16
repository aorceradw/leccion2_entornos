# Ejercicio 14: Convertir Fahrenheit a Celsius
# Pido grados Fahrenheit y muestro Celsius. Si interrumpe, aviso.

try:
    f = float(input("Fahrenheit: "))
    c = (f - 32) * 5 / 9
    print(f"{c:.2f}°C")
except ValueError:
    print("Error: introduce un número válido")
finally:
    print("Fin ejercicio 14")
