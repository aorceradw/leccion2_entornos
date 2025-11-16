# Ejercicio 5: Sumadora mínima

# Pido dos números y muestro la diferencia entre tratar los inputs
# como texto (concatenar) y como números (sumar). Si interrumpe, aviso.
try:
    a = input("Primer número: ")
    b = input("Segundo número: ")

    # Concateno ambos como texto
    print("Como texto:", a + b)

    # Convierto a enteros y suma real
    ai = int(a)
    bi = int(b)
    print("Como números:", ai + bi)

except ValueError:
    print("Error: escribe números válidos (ejemplo: 10 y 3)")

finally:
    print("Fin ejercicio 5")
