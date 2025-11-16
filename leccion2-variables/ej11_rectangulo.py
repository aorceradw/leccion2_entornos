
#Ejercicio 11: Perímetro y área de un rectángulo
#Pido la base y la altura, muestro perímetro y área.
try:
    base = float(input("Base: "))
    altura = float(input("Altura: "))

    perimetro = 2 * (base + altura)
    area = base * altura

    print(f"Perímetro: {perimetro}")
    print(f"Área: {area}")

except ValueError:
    print("Error: introduce números válidos")
finally:
    print("Fin ejercicio 11")
