
# Programa: Registro de productos de una tienda
# Aplicacion de Programacion Orientada a Objetos

# Definicion de la clase Producto
class Producto:

    # Constructor con los atributos del producto
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    # Metodo para mostrar los datos del producto
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Precio: $", self.precio)
        print("Cantidad disponible:", self.cantidad)

    # Metodo para calcular el valor total del inventario
    def calcular_valor(self):
        return self.precio * self.cantidad


# Creacion de dos objetos de la clase Producto
producto1 = Producto("Teclado", 25.50, 10)
producto2 = Producto("Mouse", 15.00, 8)


# Mostrar informacion del primer producto
print("===== REGISTRO DE PRODUCTOS =====")

print("\n--- Primer producto ---")
producto1.mostrar_informacion()
print("Valor del inventario: $", producto1.calcular_valor())


# Mostrar informacion del segundo producto
print("\n--- Segundo producto ---")
producto2.mostrar_informacion()
print("Valor del inventario: $", producto2.calcular_valor())
