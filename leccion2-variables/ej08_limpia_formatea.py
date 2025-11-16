# Ejercicio 8: Limpia y formatea
# Pido una frase y muestro limpiezas básicas.

frase = input("Escribe una frase: ")
print("Original:", repr(frase))
print("Con strip():", repr(frase.strip()))
print("En minúsculas:", frase.lower())
print("En mayúsculas:", frase.upper())

print("Fin ejercicio 8")
