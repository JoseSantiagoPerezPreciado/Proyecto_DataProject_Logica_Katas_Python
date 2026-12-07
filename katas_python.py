# =============================================================================
# PROYECTO LÓGICA: KATAS DE PYTHON
# Módulo 6 - Python
# =============================================================================
# Todos los ejercicios están en este archivo. Cada uno va precedido de su
# enunciado. Al final hay un bloque `if __name__ == "__main__":` que ejecuta
# los ejemplos de prueba. Los ejercicios que piden datos por teclado
# (8, 11, 31, 38, 39 y 41) solo se lanzan si se indica al arrancar.
# =============================================================================

from functools import reduce
import math


# -----------------------------------------------------------------------------
# 1. Escribe una función que reciba una cadena de texto como parámetro y
# devuelva un diccionario con las frecuencias de cada letra en la cadena.
# Los espacios no deben ser considerados.
# -----------------------------------------------------------------------------
def frecuencia_letras(texto):
    frecuencias = {}
    for caracter in texto:
        if caracter == " ":
            continue  # los espacios no cuentan
        # get() devuelve 0 si la letra todavía no está en el diccionario
        frecuencias[caracter] = frecuencias.get(caracter, 0) + 1
    return frecuencias


# -----------------------------------------------------------------------------
# 2. Dada una lista de números, obtén una nueva lista con el doble de cada
# valor. Usa la función map()
# -----------------------------------------------------------------------------
def doble_lista(numeros):
    # map devuelve un iterador, por eso lo convierto a lista
    return list(map(lambda x: x * 2, numeros))


# -----------------------------------------------------------------------------
# 3. Escribe una función que tome una lista de palabras y una palabra objetivo
# como parámetros. La función debe devolver una lista con todas las palabras
# de la lista original que contengan la palabra objetivo.
# -----------------------------------------------------------------------------
def palabras_que_contienen(lista_palabras, objetivo):
    resultado = []
    for palabra in lista_palabras:
        if objetivo in palabra:
            resultado.append(palabra)
    return resultado


# -----------------------------------------------------------------------------
# 4. Genera una función que calcule la diferencia entre los valores de dos
# listas. Usa la función map()
# -----------------------------------------------------------------------------
def diferencia_listas(lista1, lista2):
    # map puede recibir varias listas: va cogiendo un elemento de cada una
    # a la vez. Si tienen distinta longitud, se para en la más corta.
    return list(map(lambda a, b: a - b, lista1, lista2))


# -----------------------------------------------------------------------------
# 5. Escribe una función que tome una lista de números como parámetro y un
# valor opcional nota_aprobado, que por defecto es 5. La función debe calcular
# la media de los números en la lista y determinar si la media es mayor o igual
# que nota aprobado. Si es así, el estado será "aprobado", de lo contrario,
# será "suspenso". La función debe devolver una tupla que contenga la media y
# el estado.
# -----------------------------------------------------------------------------
def evaluar_notas(notas, nota_aprobado=5):
    media = sum(notas) / len(notas)
    if media >= nota_aprobado:
        estado = "aprobado"
    else:
        estado = "suspenso"
    return (media, estado)


# -----------------------------------------------------------------------------
# 6. Escribe una función que calcule el factorial de un número de manera
# recursiva.
# -----------------------------------------------------------------------------
def factorial(n):
    # Caso base: 0! y 1! valen 1. Sin esto la recursión no terminaría nunca.
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# -----------------------------------------------------------------------------
# 7. Genera una función que convierta una lista de tuplas a una lista de
# strings. Usa la función map()
# -----------------------------------------------------------------------------
def tuplas_a_strings(lista_tuplas):
    # Cada tupla se convierte en un texto con sus elementos separados por espacio.
    # Uso str(e) porque la tupla puede tener números y join solo acepta strings.
    return list(map(lambda t: " ".join(str(e) for e in t), lista_tuplas))


# -----------------------------------------------------------------------------
# 8. Escribe un programa que pida al usuario dos números e intente dividirlos.
# Si el usuario ingresa un valor no numérico o intenta dividir por cero, maneja
# esas excepciones de manera adecuada. Asegúrate de mostrar un mensaje
# indicando si la división fue exitosa o no.
# -----------------------------------------------------------------------------
def dividir_numeros_usuario():
    try:
        num1 = float(input("Introduce el dividendo: "))
        num2 = float(input("Introduce el divisor: "))
        resultado = num1 / num2
    except ValueError:
        print("Error: tienes que introducir valores numéricos.")
        print("La división no se ha podido realizar.")
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")
        print("La división no se ha podido realizar.")
    else:
        # el bloque else solo se ejecuta si no ha saltado ninguna excepción
        print(f"División realizada con éxito: {num1} / {num2} = {resultado}")


# -----------------------------------------------------------------------------
# 9. Escribe una función que tome una lista de nombres de mascotas como
# parámetro y devuelva una nueva lista excluyendo ciertas mascotas prohibidas
# en España. La lista de mascotas a excluir es ["Mapache", "Tigre",
# "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función filter()
# -----------------------------------------------------------------------------
MASCOTAS_PROHIBIDAS = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]


def filtrar_mascotas(mascotas):
    return list(filter(lambda m: m not in MASCOTAS_PROHIBIDAS, mascotas))


# -----------------------------------------------------------------------------
# 10. Escribe una función que reciba una lista de números y calcule su
# promedio. Si la lista está vacía, lanza una excepción personalizada y maneja
# el error adecuadamente.
# -----------------------------------------------------------------------------
class ListaVaciaError(Exception):
    """Excepción propia para cuando se recibe una lista sin elementos."""
    pass


def promedio_con_excepcion(numeros):
    if len(numeros) == 0:
        raise ListaVaciaError("La lista está vacía, no se puede calcular el promedio")
    return sum(numeros) / len(numeros)


def probar_promedio(numeros):
    # Aquí es donde se maneja la excepción que lanza la función anterior
    try:
        resultado = promedio_con_excepcion(numeros)
        print(f"El promedio de {numeros} es {resultado}")
    except ListaVaciaError as e:
        print(f"Error: {e}")


# -----------------------------------------------------------------------------
# 11. Escribe un programa que pida al usuario que introduzca su edad. Si el
# usuario ingresa un valor no numérico o un valor fuera del rango esperado
# (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones
# adecuadamente.
# -----------------------------------------------------------------------------
def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            # Lanzo yo la excepción para tratarla igual que un valor incorrecto
            raise ValueError("fuera de rango")
    except ValueError as e:
        if str(e) == "fuera de rango":
            print("Error: la edad tiene que estar entre 0 y 120 años.")
        else:
            print("Error: tienes que introducir un número entero.")
    else:
        print(f"Edad registrada: {edad} años.")


# -----------------------------------------------------------------------------
# 12. Genera una función que al recibir una frase devuelva una lista con la
# longitud de cada palabra. Usa la función map()
# -----------------------------------------------------------------------------
def longitud_palabras(frase):
    return list(map(len, frase.split()))


# -----------------------------------------------------------------------------
# 13. Genera una función la cual, para un conjunto de caracteres, devuelva una
# lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no
# pueden estar repetidas. Usa la función map()
# -----------------------------------------------------------------------------
def mayus_minus(caracteres):
    # Primero quito repetidos. Paso todo a minúscula antes del set para que
    # "A" y "a" cuenten como la misma letra, y ordeno para que el resultado
    # salga siempre igual (un set no tiene orden).
    letras_unicas = sorted(set(c.lower() for c in caracteres if c.isalpha()))
    return list(map(lambda c: (c.upper(), c.lower()), letras_unicas))


# -----------------------------------------------------------------------------
# 14. Crea una función que retorne las palabras de una lista de palabras que
# comience con una letra en especifico. Usa la función filter()
# -----------------------------------------------------------------------------
def palabras_empiezan_por(palabras, letra):
    return list(filter(lambda p: p.lower().startswith(letra.lower()), palabras))


# -----------------------------------------------------------------------------
# 15. Crea una función lambda que sume 3 a cada número de una lista dada.
# -----------------------------------------------------------------------------
sumar_tres = lambda lista: [n + 3 for n in lista]


# -----------------------------------------------------------------------------
# 16. Escribe una función que tome una cadena de texto y un número entero n
# como parámetros y devuelva una lista de todas las palabras que sean más
# largas que n. Usa la función filter()
# -----------------------------------------------------------------------------
def palabras_mas_largas(texto, n):
    return list(filter(lambda p: len(p) > n, texto.split()))


# -----------------------------------------------------------------------------
# 17. Crea una función que tome una lista de dígitos y devuelva el número
# correspondiente. Por ejemplo, [5,7,2] corresponde al número quinientos
# setenta y dos (572). Usa la función reduce()
# -----------------------------------------------------------------------------
def digitos_a_numero(digitos):
    # Este me costó un poco. La idea es que en cada paso el número acumulado
    # se multiplica por 10 (se "desplaza" una posición) y se suma el dígito:
    # [5, 7, 2] -> 5 -> 5*10+7 = 57 -> 57*10+2 = 572
    return reduce(lambda acumulado, d: acumulado * 10 + d, digitos)


# -----------------------------------------------------------------------------
# 18. Escribe un programa en Python que cree una lista de diccionarios que
# contenga información de estudiantes (nombre, edad, calificación) y use la
# función filter para extraer a los estudiantes con una calificación mayor o
# igual a 90. Usa la función filter()
# -----------------------------------------------------------------------------
estudiantes = [
    {"nombre": "Lucía", "edad": 22, "calificacion": 95},
    {"nombre": "Marcos", "edad": 25, "calificacion": 78},
    {"nombre": "Andrea", "edad": 21, "calificacion": 90},
    {"nombre": "Pablo", "edad": 23, "calificacion": 84},
    {"nombre": "Sara", "edad": 24, "calificacion": 99},
]


def mejores_estudiantes(lista_estudiantes):
    return list(filter(lambda e: e["calificacion"] >= 90, lista_estudiantes))


# -----------------------------------------------------------------------------
# 19. Crea una función lambda que filtre los números impares de una lista dada.
# -----------------------------------------------------------------------------
filtrar_impares = lambda lista: list(filter(lambda n: n % 2 != 0, lista))


# -----------------------------------------------------------------------------
# 20. Para una lista con elementos tipo integer y string obtén una nueva lista
# sólo con los valores int. Usa la función filter()
# -----------------------------------------------------------------------------
def solo_enteros(lista):
    # Uso type() == int en vez de isinstance porque isinstance(True, int)
    # devuelve True y no quiero que se cuelen booleanos.
    return list(filter(lambda x: type(x) == int, lista))


# -----------------------------------------------------------------------------
# 21. Crea una función que calcule el cubo de un número dado mediante una
# función lambda
# -----------------------------------------------------------------------------
cubo = lambda x: x ** 3


# -----------------------------------------------------------------------------
# 22. Dada una lista numérica, obtén el producto total de los valores de dicha
# lista. Usa la función reduce().
# -----------------------------------------------------------------------------
def producto_total(numeros):
    return reduce(lambda a, b: a * b, numeros)


# -----------------------------------------------------------------------------
# 23. Concatena una lista de palabras. Usa la función reduce().
# -----------------------------------------------------------------------------
def concatenar_palabras(palabras):
    # Las uno con un espacio para que el resultado sea legible
    return reduce(lambda a, b: a + " " + b, palabras)


# -----------------------------------------------------------------------------
# 24. Calcula la diferencia total en los valores de una lista. Usa la función
# reduce().
# -----------------------------------------------------------------------------
def diferencia_total(numeros):
    # Resta de izquierda a derecha: [100, 20, 5] -> 100 - 20 - 5 = 75
    return reduce(lambda a, b: a - b, numeros)


# -----------------------------------------------------------------------------
# 25. Crea una función que cuente el número de caracteres en una cadena de
# texto dada.
# -----------------------------------------------------------------------------
def contar_caracteres(texto):
    return len(texto)


# -----------------------------------------------------------------------------
# 26. Crea una función lambda que calcule el resto de la división entre dos
# números dados.
# -----------------------------------------------------------------------------
resto = lambda a, b: a % b


# -----------------------------------------------------------------------------
# 27. Crea una función que calcule el promedio de una lista de números.
# -----------------------------------------------------------------------------
def promedio(numeros):
    if not numeros:
        return 0
    return sum(numeros) / len(numeros)


# -----------------------------------------------------------------------------
# 28. Crea una función que busque y devuelva el primer elemento duplicado en
# una lista dada.
# -----------------------------------------------------------------------------
def primer_duplicado(lista):
    # Voy guardando lo que ya he visto en un set. En cuanto aparece un
    # elemento que ya estaba, ese es el primer duplicado.
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None  # no hay ningún duplicado


# -----------------------------------------------------------------------------
# 29. Crea una función que convierta una variable en una cadena de texto y
# enmascare todos los caracteres con el carácter '#', excepto los últimos
# cuatro.
# -----------------------------------------------------------------------------
def enmascarar(valor):
    texto = str(valor)
    if len(texto) <= 4:
        return texto
    return "#" * (len(texto) - 4) + texto[-4:]


# -----------------------------------------------------------------------------
# 30. Crea una función que determine si dos palabras son anagramas, es decir,
# si están formadas por las mismas letras pero en diferente orden.
# -----------------------------------------------------------------------------
def son_anagramas(palabra1, palabra2):
    p1 = palabra1.lower().replace(" ", "")
    p2 = palabra2.lower().replace(" ", "")
    # Si al ordenar las letras quedan iguales, tienen exactamente las mismas
    # letras. Además compruebo que no sean la misma palabra.
    return sorted(p1) == sorted(p2) and p1 != p2


# -----------------------------------------------------------------------------
# 31. Crea una función que solicite al usuario ingresar una lista de nombres y
# luego solicite un nombre para buscar en esa lista. Si el nombre está en la
# lista, se imprime un mensaje indicando que fue encontrado, de lo contrario,
# se lanza una excepción.
# -----------------------------------------------------------------------------
class NombreNoEncontradoError(Exception):
    pass


def buscar_nombre_usuario():
    entrada = input("Introduce una lista de nombres separados por comas: ")
    # strip() para quitar los espacios que quedan después de cada coma
    nombres = [n.strip() for n in entrada.split(",") if n.strip()]
    buscado = input("¿Qué nombre quieres buscar?: ").strip()

    if buscado in nombres:
        print(f"'{buscado}' se ha encontrado en la lista.")
    else:
        raise NombreNoEncontradoError(f"'{buscado}' no está en la lista")


# -----------------------------------------------------------------------------
# 32. Crea una función que tome un nombre completo y una lista de empleados,
# busque el nombre completo en la lista y devuelve el puesto del empleado si
# está en la lista, de lo contrario, devuelve un mensaje indicando que la
# persona no trabaja aquí.
# -----------------------------------------------------------------------------
empleados = [
    {"nombre": "Ana García López", "puesto": "Analista de datos"},
    {"nombre": "Carlos Pérez Ruiz", "puesto": "Jefe de producción"},
    {"nombre": "Elena Martín Sanz", "puesto": "Responsable de calidad"},
]


def buscar_puesto(nombre_completo, lista_empleados):
    for empleado in lista_empleados:
        if empleado["nombre"].lower() == nombre_completo.lower():
            return empleado["puesto"]
    return f"{nombre_completo} no trabaja aquí."


# -----------------------------------------------------------------------------
# 33. Crea una función lambda que sume elementos correspondientes de dos
# listas dadas.
# -----------------------------------------------------------------------------
sumar_listas = lambda l1, l2: list(map(lambda a, b: a + b, l1, l2))


# -----------------------------------------------------------------------------
# 34. Crea la clase Arbol, define un árbol genérico con un tronco y ramas como
# atributos. Los métodos disponibles son: crecer_tronco, nueva_rama,
# crecer_ramas, quitar_rama e info_arbol. El objetivo es implementar estos
# métodos para manipular la estructura del árbol.
# Código a seguir:
#   1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
#   2. Implementar el método crecer_tronco para aumentar la longitud del tronco
#      en una unidad.
#   3. Implementar el método nueva_rama para agregar una nueva rama de
#      longitud 1 a la lista de ramas.
#   4. Implementar el método crecer_ramas para aumentar en una unidad la
#      longitud de todas las ramas existentes.
#   5. Implementar el método quitar_rama para eliminar una rama en una
#      posición específica.
#   6. Implementar el método info_arbol para devolver información sobre la
#      longitud del tronco, el número de ramas y las longitudes de las mismas.
# Caso de uso:
#   1. Crear un árbol.
#   2. Hacer crecer el tronco del árbol una unidad.
#   3. Añadir una nueva rama al árbol.
#   4. Hacer crecer todas las ramas del árbol una unidad.
#   5. Añadir dos nuevas ramas al árbol.
#   6. Retirar la rama situada en la posición 2.
#   7. Obtener información sobre el árbol.
# -----------------------------------------------------------------------------
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []  # cada elemento es la longitud de una rama

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion):
        # Entiendo "posición 2" como la segunda rama (contando desde 1),
        # así que resto 1 para pasar al índice de la lista.
        indice = posicion - 1
        if 0 <= indice < len(self.ramas):
            self.ramas.pop(indice)
        else:
            print(f"No existe ninguna rama en la posición {posicion}")

    def info_arbol(self):
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas,
        }


def caso_uso_arbol():
    arbol = Arbol()            # 1. crear árbol -> tronco 1, ramas []
    arbol.crecer_tronco()      # 2. tronco 2
    arbol.nueva_rama()         # 3. ramas [1]
    arbol.crecer_ramas()       # 4. ramas [2]
    arbol.nueva_rama()         # 5. ramas [2, 1]
    arbol.nueva_rama()         #    ramas [2, 1, 1]
    arbol.quitar_rama(2)       # 6. ramas [2, 1]
    return arbol.info_arbol()  # 7.


# -----------------------------------------------------------------------------
# 35. (El enunciado salta del 34 al 36, no hay ejercicio 35)
# -----------------------------------------------------------------------------


# -----------------------------------------------------------------------------
# 36. Crea la clase UsuarioBanco, representa a un usuario de un banco con su
# nombre, saldo y si tiene o no cuenta corriente. Proporciona métodos para
# realizar operaciones como retirar dinero, transferir dinero desde otro
# usuario y agregar dinero al saldo.
# Código a seguir:
#   1. Inicializar un usuario con su nombre, saldo y si tiene o no cuenta
#      corriente mediante True y False.
#   2. Implementar el método retirar_dinero para retirar dinero del saldo del
#      usuario. Lanzará un error en caso de no poder hacerse.
#   3. Implementar el método transferir_dinero para realizar una transferencia
#      desde otro usuario al usuario actual. Lanzará un error en caso de no
#      poder hacerse.
#   4. Implementar el método agregar_dinero para agregar dinero al saldo del
#      usuario.
# Caso de uso:
#   1. Crear dos usuarios: "Alicia" con saldo inicial de 100 y "Bob" con saldo
#      inicial de 50, ambos con cuenta corriente.
#   2. Agregar 20 unidades de saldo de "Bob".
#   3. Hacer una transferencia de 80 unidades desde "Bob" a "Alicia".
#   4. Retirar 50 unidades de saldo a "Alicia".
# -----------------------------------------------------------------------------
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente  # True / False

    def retirar_dinero(self, cantidad):
        if not self.cuenta_corriente:
            raise ValueError(f"{self.nombre} no tiene cuenta corriente")
        if cantidad <= 0:
            raise ValueError("La cantidad a retirar tiene que ser positiva")
        if cantidad > self.saldo:
            raise ValueError(f"Saldo insuficiente: {self.nombre} tiene {self.saldo}")
        self.saldo -= cantidad

    def transferir_dinero(self, otro_usuario, cantidad):
        # La transferencia va DESDE otro_usuario HACIA self.
        # Reutilizo retirar_dinero del otro usuario: si no tiene saldo o
        # cuenta, ya lanza él el error y no se llega a sumar nada aquí.
        if not self.cuenta_corriente:
            raise ValueError(f"{self.nombre} no tiene cuenta corriente para recibir")
        otro_usuario.retirar_dinero(cantidad)
        self.agregar_dinero(cantidad)

    def agregar_dinero(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad a ingresar tiene que ser positiva")
        self.saldo += cantidad

    def __str__(self):
        return f"{self.nombre}: saldo {self.saldo}"


def caso_uso_banco():
    alicia = UsuarioBanco("Alicia", 100, True)
    bob = UsuarioBanco("Bob", 50, True)

    try:
        bob.agregar_dinero(20)               # Bob: 70
        alicia.transferir_dinero(bob, 80)    # Bob solo tiene 70 -> error
    except ValueError as e:
        print(f"  Operación no realizada: {e}")

    try:
        alicia.retirar_dinero(50)            # Alicia: 50
    except ValueError as e:
        print(f"  Operación no realizada: {e}")

    print(f"  {alicia}")
    print(f"  {bob}")


# -----------------------------------------------------------------------------
# 37. Crea una función llamada procesar_texto que procesa un texto según la
# opción especificada: contar_palabras, reemplazar_palabras, eliminar_palabra.
# Estas opciones son otras funciones que tenemos que definir primero y llamar
# dentro de la función procesar_texto.
# Código a seguir:
#   1. Crear una función contar_palabras para contar el número de veces que
#      aparece cada palabra en el texto. Tiene que devolver un diccionario.
#   2. Crear una función reemplazar_palabras para remplazar una
#      palabra_original del texto por una palabra_nueva. Tiene que devolver el
#      texto con el remplazo de palabras.
#   3. Crear una función eliminar_palabra para eliminar una palabra del texto.
#      Tiene que devolver el texto con la palabra eliminada.
#   4. Crear la función procesar_texto que tome un texto, una opción (entre
#      "contar", "reemplazar", "eliminar") y un número de argumentos variable
#      según la opción indicada.
# Caso de uso:
#   Comprueba el funcionamiento completo de la función procesar_texto
# -----------------------------------------------------------------------------
def contar_palabras(texto):
    conteo = {}
    for palabra in texto.lower().split():
        palabra = palabra.strip(".,;:!?¡¿")  # quito signos de puntuación
        if palabra:
            conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo


def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    # Trabajo palabra a palabra para no reemplazar trozos de otras palabras
    # (con replace() directo, "sol" cambiaría también dentro de "soldado")
    palabras = texto.split()
    resultado = [palabra_nueva if p == palabra_original else p for p in palabras]
    return " ".join(resultado)


def eliminar_palabra(texto, palabra):
    palabras = texto.split()
    resultado = [p for p in palabras if p != palabra]
    return " ".join(resultado)


def procesar_texto(texto, opcion, *args):
    # *args recoge los argumentos extra, que cambian según la opción:
    #  - contar      -> ninguno
    #  - reemplazar  -> palabra_original, palabra_nueva
    #  - eliminar    -> palabra
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        if len(args) != 2:
            raise ValueError("'reemplazar' necesita palabra_original y palabra_nueva")
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        if len(args) != 1:
            raise ValueError("'eliminar' necesita la palabra a eliminar")
        return eliminar_palabra(texto, args[0])
    else:
        raise ValueError(f"Opción '{opcion}' no válida. Usa contar, reemplazar o eliminar")


# -----------------------------------------------------------------------------
# 38. Genera un programa que nos diga si es de noche, de día o tarde según la
# hora proporcionada por el usuario.
# -----------------------------------------------------------------------------
def momento_del_dia(hora):
    # Criterio que he usado:
    #   día   -> de 6 a 13
    #   tarde -> de 14 a 20
    #   noche -> de 21 a 5
    if hora < 0 or hora > 23:
        return "Hora no válida"
    if 6 <= hora <= 13:
        return "Es de día"
    elif 14 <= hora <= 20:
        return "Es por la tarde"
    else:
        return "Es de noche"


def pedir_hora():
    try:
        hora = int(input("Introduce la hora (0-23): "))
        print(momento_del_dia(hora))
    except ValueError:
        print("Error: introduce una hora en número entero.")


# -----------------------------------------------------------------------------
# 39. Escribe un programa que determine qué calificación en texto tiene un
# alumno en base a su calificación numérica. Las reglas de calificación son:
#   - 0 - 69 insuficiente
#   - 70 - 79 bien
#   - 80 - 89 muy bien
#   - 90 - 100 excelente
# -----------------------------------------------------------------------------
def calificacion_texto(nota):
    if nota < 0 or nota > 100:
        return "Nota fuera de rango"
    elif nota < 70:
        return "insuficiente"
    elif nota < 80:
        return "bien"
    elif nota < 90:
        return "muy bien"
    else:
        return "excelente"


def pedir_calificacion():
    try:
        nota = float(input("Introduce la calificación (0-100): "))
        print(f"Calificación: {calificacion_texto(nota)}")
    except ValueError:
        print("Error: la calificación tiene que ser un número.")


# -----------------------------------------------------------------------------
# 40. Escribe una función que tome dos parámetros: figura (una cadena que puede
# ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos
# necesarios para calcular el área de la figura).
# -----------------------------------------------------------------------------
def calcular_area(figura, datos):
    # datos según la figura:
    #   rectangulo -> (base, altura)
    #   circulo    -> (radio,)   <- ojo, tupla de un elemento lleva coma
    #   triangulo  -> (base, altura)
    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    elif figura == "circulo":
        radio = datos[0]
        return math.pi * radio ** 2
    elif figura == "triangulo":
        base, altura = datos
        return base * altura / 2
    else:
        raise ValueError("Figura no reconocida")


# -----------------------------------------------------------------------------
# 41. En este ejercicio, se te pedirá que escribas un programa en Python que
# utilice condicionales para determinar el monto final de una compra en una
# tienda en línea, después de aplicar un descuento. El programa debe hacer lo
# siguiente:
#   1. Solicita al usuario que ingrese el precio original de un artículo.
#   2. Pregunta al usuario si tiene un cupón de descuento (respuesta sí o no).
#   3. Si el usuario responde que sí, solicita que ingrese el valor del cupón
#      de descuento.
#   4. Aplica el descuento al precio original del artículo, siempre y cuando el
#      valor del cupón sea válido (es decir, mayor a cero). Por ejemplo,
#      descuento de 15€.
#   5. Muestra el precio final de la compra, teniendo en cuenta el descuento
#      aplicado o sin él.
#   6. Recuerda utilizar estructuras de control de flujo como if, elif y else
#      para llevar a cabo estas acciones en tu programa de Python.
# -----------------------------------------------------------------------------
def compra_con_descuento():
    try:
        precio = float(input("Precio original del artículo (€): "))
    except ValueError:
        print("Error: el precio tiene que ser un número.")
        return

    tiene_cupon = input("¿Tienes cupón de descuento? (si/no): ").strip().lower()

    if tiene_cupon in ("si", "sí", "s"):
        try:
            cupon = float(input("Valor del cupón (€): "))
        except ValueError:
            cupon = 0
            print("Valor de cupón no válido, no se aplica descuento.")

        if cupon > 0:
            # El precio final no puede quedar en negativo
            precio_final = max(precio - cupon, 0)
            print(f"Descuento aplicado: {cupon:.2f} €")
        else:
            precio_final = precio
            print("El cupón tiene que ser mayor que cero. No se aplica descuento.")
    elif tiene_cupon in ("no", "n"):
        precio_final = precio
    else:
        print("Respuesta no reconocida, se entiende que no tienes cupón.")
        precio_final = precio

    print(f"Precio final: {precio_final:.2f} €")


# =============================================================================
# PRUEBAS
# =============================================================================
if __name__ == "__main__":
    print("1.", frecuencia_letras("hola mundo"))
    print("2.", doble_lista([1, 2, 3, 4]))
    print("3.", palabras_que_contienen(["casa", "casero", "perro", "cascada"], "cas"))
    print("4.", diferencia_listas([10, 20, 30], [1, 2, 3]))
    print("5.", evaluar_notas([4, 6, 7, 5]), evaluar_notas([6, 7], nota_aprobado=7))
    print("6.", factorial(5))
    print("7.", tuplas_a_strings([("a", 1), ("b", 2), ("c", 3)]))
    print("9.", filtrar_mascotas(["Perro", "Tigre", "Gato", "Oso", "Loro"]))
    print("10.", end=" ")
    probar_promedio([2, 4, 6])
    print("    ", end="")
    probar_promedio([])
    print("12.", longitud_palabras("me gusta programar en Python"))
    print("13.", mayus_minus("hola Hola"))
    print("14.", palabras_empiezan_por(["Python", "pandas", "SQL", "PowerBI"], "p"))
    print("15.", sumar_tres([1, 2, 3]))
    print("16.", palabras_mas_largas("el análisis de datos es muy interesante", 4))
    print("17.", digitos_a_numero([5, 7, 2]))
    print("18.", [e["nombre"] for e in mejores_estudiantes(estudiantes)])
    print("19.", filtrar_impares([1, 2, 3, 4, 5, 6, 7]))
    print("20.", solo_enteros([1, "dos", 3, "cuatro", 5, True]))
    print("21.", cubo(3))
    print("22.", producto_total([1, 2, 3, 4]))
    print("23.", concatenar_palabras(["Hola", "a", "todos"]))
    print("24.", diferencia_total([100, 20, 5]))
    print("25.", contar_caracteres("Data Analyst"))
    print("26.", resto(17, 5))
    print("27.", promedio([3, 5, 7, 9]))
    print("28.", primer_duplicado([3, 1, 4, 1, 5, 3]))
    print("29.", enmascarar(1234567890123456))
    print("30.", son_anagramas("amor", "Roma"), son_anagramas("hola", "adios"))
    print("32.", buscar_puesto("Ana García López", empleados))
    print("    ", buscar_puesto("Juan Nadie", empleados))
    print("33.", sumar_listas([1, 2, 3], [4, 5, 6]))
    print("34.", caso_uso_arbol())
    print("36.")
    caso_uso_banco()

    texto = "el gato come y el perro come"
    print("37. contar     ->", procesar_texto(texto, "contar"))
    print("    reemplazar ->", procesar_texto(texto, "reemplazar", "come", "duerme"))
    print("    eliminar   ->", procesar_texto(texto, "eliminar", "el"))
    try:
        procesar_texto(texto, "invertir")
    except ValueError as e:
        print("    opción mala->", e)

    print("38.", momento_del_dia(9), "|", momento_del_dia(17), "|", momento_del_dia(23))
    print("39.", calificacion_texto(65), "|", calificacion_texto(85), "|", calificacion_texto(95))
    print("40.", calcular_area("rectangulo", (4, 5)),
          round(calcular_area("circulo", (2,)), 2),
          calcular_area("triangulo", (6, 3)))

    # Ejercicios que piden datos por teclado
    respuesta = input("\n¿Quieres probar los ejercicios interactivos (8, 11, 31, 38, 39, 41)? (s/n): ")
    if respuesta.strip().lower() in ("s", "si", "sí"):
        print("\n--- Ejercicio 8 ---")
        dividir_numeros_usuario()
        print("\n--- Ejercicio 11 ---")
        pedir_edad()
        print("\n--- Ejercicio 31 ---")
        try:
            buscar_nombre_usuario()
        except NombreNoEncontradoError as e:
            print(f"Excepción: {e}")
        print("\n--- Ejercicio 38 ---")
        pedir_hora()
        print("\n--- Ejercicio 39 ---")
        pedir_calificacion()
        print("\n--- Ejercicio 41 ---")
        compra_con_descuento()
