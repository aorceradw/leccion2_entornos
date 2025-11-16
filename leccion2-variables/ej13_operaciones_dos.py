#Ejercicio 13: Operaciones entre dos números
 #Pido dos números y muestro suma, resta, multiplicación y división.
try:
    x = float(input("Número 1: "))
    y = float(input("Número 2: "))

    print(f"Suma: {x + y}")
    print(f"Resta: {x - y}")
    print(f"Multiplicación: {x * y}")
    print(f"División: {x / y}")

except ValueError:
    print("Error: introduce números válidos")
except ZeroDivisionError:
    print("Error: división por cero")
finally:
    print("Fin ejercicio 13")
