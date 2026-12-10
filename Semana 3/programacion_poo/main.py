
# Programa principal para el registro de mascotas
# Aplicacion de Programacion Orientada a Objetos

# Importar la clase desde el archivo mascota.py
from mascota import Mascota


# Crear dos mascotas con caracteristicas diferentes
animal1 = Mascota("Rocky", "Perro", 4)
animal2 = Mascota("Luna", "Gato", 2)


# Presentar los datos de cada mascota
print("===== REGISTRO DE ANIMALES =====")

print("\nPRIMER REGISTRO")
animal1.mostrar_informacion()
animal1.emitir_sonido()


print("\nSEGUNDO REGISTRO")
animal2.mostrar_informacion()
animal2.emitir_sonido()
