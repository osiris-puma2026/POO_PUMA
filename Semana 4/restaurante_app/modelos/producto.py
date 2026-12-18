
# Clase que representa un producto del restaurante

class Producto:

    # Constructor de la clase
    def __init__(self, nombre, precio, tipo):
        self.nombre = nombre
        self.precio = precio
        self.tipo = tipo

    # Metodo para mostrar la informacion del producto
    def __str__(self):
        return f"Producto: {self.nombre} | Tipo: {self.tipo} | Precio: ${self.precio:.2f}"
