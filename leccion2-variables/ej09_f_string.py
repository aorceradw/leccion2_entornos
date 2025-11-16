# Ejercicio 9: Mi primera f-string
# Pido nombre y edad 

try:
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))

    print(f"{nombre} tiene {edad} años")
    print(f"En 5 años tendrá {edad + 5} años")

    pi = 3.14159265
    print(f"Pi ≈ {pi:.2f}")


except ValueError:
    print("Error: la edad debe ser un número")

except Exception as e:
    print(f"Algo falló: {e}")
finally:
    print("Fin ejercicio 9")
