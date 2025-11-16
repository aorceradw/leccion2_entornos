# Lección 2: Variables y Tipos Simples en Python

Ángela Orcera Ruiz (1º DAW - Entornos de Desarrollo)

---

## Cómo He Hecho los Ejercicios

Nos pediste incluir el "algoritmo de diseño" en el README.md, y esta es la lógica que he seguido para hacer los 17 ejercicios.

### El Patrón que He Seguido

Para que todos los ejercicios fueran razonables, he seguido siempre el mismo esquema:

1. **Pido los Datos (Entrada):** Si el ejercicio lo necesitaba, he usado input() para que el usuario metiera algo.

2. **Proceso:** Aquí es donde he hecho los cálculos, matemáticas o he transformado el texto.

3. **Printeo (Salida):** El resultado final siempre lo enseño con un print().

4. **"Me Cubro las Espaldas" (Manejo de errores):** Solo he puesto try/except cuando sé que algo puede salir mal.

### ¿Cuándo las he puesto y cuándo no?


| ¿Hay Riesgo? | ¿Pongo try/except? | ¿Por qué? |
|---|---|---|
| Pido algo al usuario | SÍ | Si le pido un número y me escribe "croquetilla", el programa se vuelve loco. |
| Convierto un tipo de dato | SÍ | Al usar int() o float(), si la entrada es mala, salta un ValueError. |
| Voy a dividir | SÍ | Si el usuario pone un cero como divisor, salta un ZeroDivisionError. |
| El código ya tiene los datos | NO | Si yo ya he definido la variable en el código, no hay forma de que falle. |

---

## Los 17 Ejercicios: 

Los ejercicios están pensados para ir subiendo el nivel poco a poco. Aquí te explico cómo los he agrupado y qué se supone que estoy practicando en cada bloque.

| Grupo | Ejercicios | El Foco Principal |
|---|---|---|
| 1 al 5 | Variables, Entrada/Salida | Lo más básico: declarar variables, usar input() y print(), y mis primeros intentos de try/except para que no me falle la conversión a número. |
| 6 al 10 | Operadores y Strings | Me centré en las operaciones matemáticas raras (//, %) y en usar las funciones de texto como len(), upper(), replace(), y sobre todo, a usar las f-strings que son mucho más limpias. |
| 11 al 15 | Aplicación Matemática | Aquí ya he aplicado lo aprendido para resolver problemas reales: calcular áreas, la hipotenusa, conversiones de temperatura y sacar promedios. Todos con su respectivo manejo de errores. |
| 16 y 17 | Métodos Encadenados | Son los más sencillos porque no tienen entrada de usuario. Solo para practicar cómo se pueden encadenar varios métodos de texto seguidos. |

---

## La Plantilla que He Usado para el Manejo de Errores

Para que se vea que sé cómo proteger el código, esta es la estructura que he usado en los ejercicios que tienen excepciones:

```python
# Ejercicio N: Descripción
try:
    # 1. Pido el dato
    dato = input("Dime algo: ")
    
    # 2. Intento convertirlo y hacer la operación
    convertido = int(dato)  # O float(), si toca
    resultado = convertido * 2
    
    # 3. Muestro el resultado
    print(f"El resultado es: {resultado}")
    
except ValueError:
    print("Eso no es un número válido. Error de conversión.")
except ZeroDivisionError:
    print("No se puede dividir por cero.")
finally:
    print("Fin del ejercicio N.")
```

---

## Resumen de Ejercicios

| # | Nombre del Ejercicio | Concepto Clave | ¿Pido Datos? | ¿Uso Excepciones? |
|---|---|---|---|---|
| 1 | Hola Variable | Variables básicas | No | No |
| 2 | Tu Primer Input | Función input() | Sí | No |
| 3 | Edad Correcta | Conversión int() | Sí | Sí |
| 4 | Captura el Error | Uso de try/except | Sí | Sí |
| 5 | Sumadora Mínima | Tipos de dato | Sí | Sí |
| 6 | Operadores en Acción | Operaciones básicas | Sí | Sí |
| 7 | Longitud Palabra | Función len() | Sí | No |
| 8 | Limpia y Formatea | Métodos de string | Sí | No |
| 9 | F-string | Formateo con f-string | Sí | Sí |
| 10 | Unicode | Función chr() | No | Sí |
| 11 | Perímetro y Área | Fórmulas geométricas | Sí | Sí |
| 12 | Hipotenusa | Teorema de Pitágoras | Sí | Sí |
| 13 | Operaciones Dos Números | Operaciones con float | Sí | Sí |
| 14 | Fahrenheit a Celsius | Conversión de unidades | Sí | Sí |
| 15 | Media de Tres Números | Cálculo de promedio | Sí | Sí |
| 16 | String Upper+Replace | Métodos encadenados | No | No |
| 17 | String Title+Replace | Métodos encadenados | No | No |

---

## Conclusión Rápida

En resumen, la clave de esta práctica es entender cuándo el código es vulnerable (cuando pido datos o hago conversiones) y cuándo no lo es (cuando los datos ya están fijos). Las excepciones no son un adorno, son la forma de proteger el programa de los errores que el usuario o las operaciones matemáticas pueden causar. Creo que con esto queda claro el "algoritmo de diseño" que he seguido.
