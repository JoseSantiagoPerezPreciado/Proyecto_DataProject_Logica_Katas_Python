[README.md](https://github.com/user-attachments/files/35989461/README.md)
# Proyecto Lógica: Katas de Python

Proyecto del Módulo 6 (Python) del máster de Data Analyst. Consiste en resolver 40 ejercicios cortos (katas) para practicar lo visto en el módulo: tipos de datos, estructuras, condicionales, bucles, funciones, programación orientada a objetos, excepciones y módulos.

## Estructura del repositorio

```
├── README.md           -> este archivo
└── katas_python.py     -> todos los ejercicios resueltos
```

## Cómo ejecutarlo

Solo hace falta Python 3 (no se usan librerías externas, únicamente `functools` y `math`, que vienen con Python).

```bash
python katas_python.py
```

Al ejecutarlo se muestran los resultados de todos los ejercicios con datos de prueba. Al final el programa pregunta si se quieren probar los ejercicios que piden datos por teclado (8, 11, 31, 38, 39 y 41).

## Pasos seguidos

1. **Lectura del enunciado y organización.** Leí los ejercicios y decidí ponerlos todos en un único archivo `.py`, cada uno con su enunciado copiado como comentario encima. Cada kata está en una función (o clase) independiente para poder probarla por separado.

2. **Ejercicios de funciones básicas y estructuras de datos (1, 3, 5, 6, 25, 27, 28, 29, 30, 32).** Recorrido de cadenas y listas con bucles `for`, uso de diccionarios con `get()` para contar, `set` para detectar duplicados, slicing para enmascarar y `sorted()` para comparar anagramas. El factorial (6) lo hice recursivo con su caso base.

3. **Ejercicios con `map`, `filter` y `reduce` (2, 4, 7, 9, 12, 13, 14, 16, 17, 18, 20, 22, 23, 24).** Cada uno usa la función que indica el enunciado, normalmente con una `lambda`. Lo que más me costó fue el 17 (lista de dígitos a número con `reduce`): la clave es multiplicar el acumulado por 10 en cada paso antes de sumar el siguiente dígito.

4. **Funciones lambda (15, 19, 21, 26, 33).** Lambdas guardadas en variables, combinadas con `map` o `filter` cuando tenía sentido.

5. **Excepciones (8, 10, 11, 31).** Uso de `try / except / else`. En el 10 y el 31 creé excepciones propias (`ListaVaciaError` y `NombreNoEncontradoError`) heredando de `Exception`.

6. **Clases (34 y 36).**
   - `Arbol`: el tronco es un entero y las ramas una lista con la longitud de cada una. Para `quitar_rama` interpreté la "posición 2" como la segunda rama (índice 1 de la lista).
   - `UsuarioBanco`: los métodos lanzan `ValueError` cuando la operación no se puede hacer. En el caso de uso, Bob tiene 70 tras el ingreso, así que la transferencia de 80 a Alicia falla y se captura el error. Después Alicia retira 50 y se queda con 50.

7. **Procesar texto (37).** Primero definí `contar_palabras`, `reemplazar_palabras` y `eliminar_palabra`, y después `procesar_texto` usando `*args` para recibir un número variable de argumentos según la opción.

8. **Condicionales (38, 39, 40, 41).** Estructuras `if / elif / else`. Para el 38 usé el criterio: día de 6 a 13 h, tarde de 14 a 20 h y noche de 21 a 5 h. En el 40 el área del círculo usa `math.pi`.

9. **Pruebas.** Añadí un bloque `if __name__ == "__main__":` con ejemplos de cada ejercicio y comprobé que los resultados eran los esperados.

## Notas

- El enunciado pasa del ejercicio 34 al 36, así que no hay ejercicio 35.
- En el ejercicio 13 se pasa todo a minúscula antes de quitar repetidos, para que "A" y "a" cuenten como la misma letra.
- En el ejercicio 20 se usa `type(x) == int` en lugar de `isinstance` para que no se cuelen valores booleanos (`True` es técnicamente un `int` en Python).
