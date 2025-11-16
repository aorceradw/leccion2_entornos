# Ejercicio 4: Captura el error

# Pido el año de nacimiento y manejo errores si escriben mal. Si interrumpe, aviso.
try:
    año_nacimiento_texto = input("¿En qué año naciste? ")
    año_nacimiento = int(año_nacimiento_texto)

    año_actual = 2025
    edad = año_actual - año_nacimiento
    print(f"Tu edad es: {edad} años")

except ValueError:
    # Si int() falla muestro un mensaje claro
    print("Introduce un año válido (ejemplo: 2005)")
except KeyboardInterrupt:
    print("Entrada interrumpida por el usuario")
finally:
    print("Fin ejercicio 4\n")


