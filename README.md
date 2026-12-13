!Esto fue para un laboratorio Universitario! 

# Programa Personal Evolutivo – Acumulador de Dinero

**Autor:** Tairon A. Jaime Martinez  
**Curso:** TESI 2105 – Programación Orientada a Objetos  
**Versión final:** 5.0  
**Lenguaje:** Python

## 1. Descripción del programa

El Acumulador de Dinero es un programa interactivo desarrollado en Python que permite al usuario acumular puntos mediante sesiones de juego. Las ganancias dependen del tiempo insertado jugado, la clase del personaje y el nivel de dificultad seleccionado.

También incluye una tienda donde el jugador puede comprar un multiplicador x2 por $50 para aumentar sus ganancias.

## 2. Características principales

- Selección de dificultad: Fácil, Normal y Difícil.
- Selección de personaje: Guerrero o Mago.
- Acumulación de dinero según el tiempo jugado.
- Sistema de tienda con multiplicador x2.
- Validación de entradas del usuario.
- Manejo de excepciones mediante try-except.
- Programación Orientada a Objetos (POO).
- Demostración de arreglos y cadenas de caracteres del Laboratorio 5.

## 3. Requisitos

- Python 3.10 o superior.
- No requiere librerías externas.
- Funciona mediante la consola o terminal.

## 4. Cómo ejecutar el programa

1. Descargar o clonar el repositorio.
2. Abrir la carpeta del proyecto.
3. Abrir una terminal en esa ubicación.
4. Ejecutar el siguiente comando:

```bash
python programa_personal.py
```

## 5. Organización de las clases

El programa utiliza tres clases principales:

- **Jugador:** administra el nombre, la clase del personaje y el dinero acumulado.
- **Tienda:** administra las compras y el multiplicador de ganancias.
- **Juego:** controla la dificultad, los cálculos de puntos y el menú principal.

## 6. Conceptos de POO aplicados

- Clases y objetos.
- Atributos y métodos.
- Encapsulamiento mediante el atributo `_dinero` y la propiedad `dinero`.
- Organización del código en componentes independientes.

## 7. Seguridad y validaciones

El programa incorpora validaciones para evitar entradas incorrectas, incluyendo:

- Nombres vacíos.
- Clases de personaje no permitidas.
- Dificultades fuera del rango establecido.
- Segundos negativos o valores no numéricos.
- Opciones incorrectas en la tienda.
- Compras cuando no existen fondos suficientes.

También utiliza manejo de excepciones para evitar interrupciones inesperadas.

## 8. Ejemplo de uso

Un jugador selecciona la dificultad Normal y el personaje Mago. Después juega durante 10 segundos.

El cálculo de puntos es:

10 segundos × 2 puntos × 1.0 de dificultad = 20 puntos.

El jugador recibe $20. Si posteriormente compra el multiplicador x2, sus próximas ganancias se duplican.

## 9. Historial de versiones

- **v4.0:** versión original desarrollada mediante funciones y estructuras de control.
- **v5.0:** versión reorganizada utilizando Programación Orientada a Objetos, encapsulamiento, validaciones y manejo de excepciones.

## 10. Estado del proyecto

**Versión final propuesta: 5.0**

Proyecto académico desarrollado como parte del curso TESI 2105 – Programación Orientada a Objetos.
