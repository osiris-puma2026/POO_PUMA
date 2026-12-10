
# Modelo de una mascota utilizando Programacion Orientada a Objetos

class Mascota:

    # Inicializacion de las caracteristicas de cada mascota
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Funcion para presentar los datos de la mascota
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    # Funcion que representa el sonido de la mascota
    def emitir_sonido(self):
        especie = self.especie.lower()

        if especie == "perro":
            print("Sonido: Guau, guau")
        elif especie == "gato":
            print("Sonido: Miau, miau")
        elif especie == "vaca":
            print("Sonido: Muuu")
        else:
            print("Sonido: La mascota emite un sonido propio")
