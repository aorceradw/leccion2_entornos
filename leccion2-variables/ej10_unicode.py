# Ejercicio 10: Caracteres Unicode
# Pruebo `chr()` para mostrar algunos emojis y símbolos. Si interrumpe, aviso.

try:
	perro = chr(0x1F415)
	gato = chr(0x1F408)
	pizza = chr(0x1F355)

	print(f"{perro} {gato} {pizza}")
	print("Corazón:", chr(0x2764), "Cohete:", chr(0x1F680))

	print("Flechas:", chr(0x2190), chr(0x2191), chr(0x2192), chr(0x2193))

except ValueError:
	print("Error mostrando caracteres Unicode")
finally:
	print("Fin ejercicio 10")
