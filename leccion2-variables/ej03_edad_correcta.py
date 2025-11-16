# Ejercicio 3: Edad correcta

# Pregunto el año de nacimiento y calculo la edad. Si interrumpe, aviso.
try:
    año_nacimiento = input("¿En qué año has nacido? ")
    año_nacimiento = int(año_nacimiento)

    año_actual = 2025
    edad = año_actual - año_nacimiento
    print(f"Tu edad es: {edad} años")

except ValueError:
    print("Error: eso no parece un número")

finally:
    print("Fin ejercicio 3\n")


