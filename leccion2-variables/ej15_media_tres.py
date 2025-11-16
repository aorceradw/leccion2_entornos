#Ejercicio 15: Calcular la media de tres números
#Pido tres números y calculo su media .

try:
    a = float(input("Número 1: "))
    b = float(input("Número 2: "))
    c = float(input("Número 3: "))

    media = (a + b + c) / 3
    print(f"Media: {media}")

except ValueError:
    print("Error: introduce números válidos")

finally:
    print("Fin ejercicio 15")
