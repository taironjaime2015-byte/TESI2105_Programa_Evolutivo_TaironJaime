
# programa_personal.py - v5.0 - TESI2105
# Programa Personal Evolutivo - Acumulador de Dinero

PUNTOS_POR_SEGUNDO = 1


def ejecutar_ejercicios_lab5():
    """Demuestra los ejercicios del Laboratorio 5."""

    print("\n--- INICIO DEMOSTRACIÓN LABORATORIO 5 ---")

    # 2. Arreglo unidimensional
    niveles_dificultad = ["Facil", "Normal", "Dificil"]
    print(f"2. Arreglo Unidimensional: {niveles_dificultad}")

    niveles_dificultad[0] = "Principiante"

    print("   Recorrido del arreglo (modificado):")
    for nivel in niveles_dificultad:
        print(f"   - {nivel}")

    # 3. Arreglo multidimensional
    inventario = [
        ["Poción", "Consumible", 5],
        ["Espada", "Arma", 1]
    ]

    print("\n3. Arreglo Multidimensional (Inventario):")
    for fila in inventario:
        print(
            f"   Ítem: {fila[0]} | "
            f"Tipo: {fila[1]} | Cantidad: {fila[2]}"
        )

    # 4. Cadenas de caracteres
    mi_cadena = "Tyrone, my hot cup"

    print(f"\n4. Cadenas de Caracteres (Texto: '{mi_cadena}'):")
    print(f"   Longitud: {len(mi_cadena)}")
    print(f"   Primer carácter: {mi_cadena[0]}")
    print(f"   Búsqueda de 'y': {'y' in mi_cadena}")
    print(f"   MAYÚSCULAS: {mi_cadena.upper()}")

    print("--- FIN DEMOSTRACIÓN LABORATORIO 5 ---\n")


class Jugador:
    """Representa al jugador y administra su dinero."""

    def __init__(self, nombre, clase_personaje):
        self.nombre = nombre
        self.clase_personaje = clase_personaje
        self._dinero = 0

    @property
    def dinero(self):
        """Permite consultar el dinero sin modificarlo directamente."""
        return self._dinero

    def agregar_dinero(self, cantidad):
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")

        self._dinero += cantidad

    def gastar_dinero(self, cantidad):
        if cantidad <= 0:
            raise ValueError("El gasto debe ser mayor a cero.")

        if self._dinero >= cantidad:
            self._dinero -= cantidad
            return True

        return False


class Tienda:
    """Administra las compras disponibles en la tienda."""

    def __init__(self):
        self.costo = 50
        self.multiplicador = 1

    def comprar_multiplicador(self, jugador):
        print(f"\n--- TIENDA (Dinero: ${jugador.dinero}) ---")

        opcion = input(
            "¿Comprar multiplicador x2 por $50? (s/n): "
        ).strip().lower()

        while opcion not in ("s", "n"):
            print("Error: selecciona solamente S o N.")
            opcion = input("¿Deseas comprar? (s/n): ").strip().lower()

        if opcion == "s":
            if jugador.gastar_dinero(self.costo):
                self.multiplicador = 2
                print("¡Compra exitosa! Multiplicador activo.")
            else:
                print("Fondos insuficientes.")

        return self.multiplicador


class Juego:
    """Controla el funcionamiento principal del juego."""

    def __init__(self):
        self.niveles = ["Facil", "Normal", "Dificil"]
        self.factores = {
            "Facil": 0.5,
            "Normal": 1.0,
            "Dificil": 1.5
        }

        self.jugador = None
        self.tienda = Tienda()
        self.dificultad = None

    def seleccionar_dificultad(self):
        print("--- Configuración de Dificultad ---")

        for i, nivel in enumerate(self.niveles):
            print(f"{i + 1}. {nivel}")

        while True:
            try:
                seleccion = int(input("Selecciona una dificultad (1-3): "))

                if 1 <= seleccion <= len(self.niveles):
                    self.dificultad = self.niveles[seleccion - 1]
                    return

                print("Error: número fuera de rango.")

            except ValueError:
                print("Error: debes ingresar un número entero.")

    def crear_jugador(self):
        while True:
            nombre = input("Introduce tu nombre de jugador: ").strip()

            if nombre:
                break

            print("Error: el nombre no puede estar vacío.")

        while True:
            clase = input(
                "Introduce tu clase (Guerrero/Mago): "
            ).strip().capitalize()

            if clase in ("Guerrero", "Mago"):
                break

            print("Error: selecciona Guerrero o Mago.")

        self.jugador = Jugador(nombre, clase)

    def validar_tiempo(self):
        while True:
            try:
                segundos = int(input("Introduce los segundos jugados: "))

                if segundos < 1:
                    print("Error: el número debe ser mayor a 0.")
                else:
                    return segundos

            except ValueError:
                print("Error: debes ingresar un número entero válido.")

    def calcular_puntos(self, segundos):
        base_clase = (
            2 if self.jugador.clase_personaje == "Mago" else 1
        )

        factor_dificultad = self.factores[self.dificultad]

        total = (
            segundos
            * PUNTOS_POR_SEGUNDO
            * base_clase
            * self.tienda.multiplicador
            * factor_dificultad
        )

        return int(max(0, total))

    def jugar(self):
        segundos = self.validar_tiempo()
        ganancia = self.calcular_puntos(segundos)

        self.jugador.agregar_dinero(ganancia)

        print(f"¡Ganaste ${ganancia} puntos!")

    def ejecutar(self):
        ejecutar_ejercicios_lab5()

        self.seleccionar_dificultad()
        self.crear_jugador()

        print(f"\n¡Has elegido dificultad: {self.dificultad}!")

        while True:
            print(
                f"\n[Sesión] {self.jugador.nombre} | "
                f"Dif: {self.dificultad} | "
                f"$:{self.jugador.dinero} | "
                f"Mult: x{self.tienda.multiplicador}"
            )

            print("1. Jugar | 2. Tienda | 3. Salir")
            eleccion = input("Selecciona una opción: ").strip()

            if eleccion == "1":
                self.jugar()

            elif eleccion == "2":
                self.tienda.comprar_multiplicador(self.jugador)

            elif eleccion == "3":
                print(f"¡Gracias por jugar, {self.jugador.nombre}!")
                break

            else:
                print("Opción no válida.")


def main():
    try:
        juego = Juego()
        juego.ejecutar()

    except (EOFError, KeyboardInterrupt):
        print("\nPrograma finalizado por el usuario.")


if __name__ == "__main__":
    main()
