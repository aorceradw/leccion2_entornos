# Ejercicio 12: Calcular la hipotenusa
# Pido los dos catetos y calculo la hipotenusa. Si interrumpe, aviso.

try:
    a = float(input("Cateto a: "))
    b = float(input("Cateto b: "))

    hip = (a**2 + b**2)**0.5
    print(f"Hipotenusa: {hip}")

except ValueError:
    print("Error: introduce números válidos")

finally:
    print("Fin ejercicio 12")
