
# Programa principal del sistema de restaurante

# Importar las clases de los otros archivos
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear un objeto restaurante
mi_restaurante = Restaurante("El Buen Sabor")

# Crear dos productos
producto1 = Producto("Arroz con pollo", 3.50, "Plato principal")
producto2 = Producto("Jugo de naranja", 1.50, "Bebida")

# Crear dos clientes
cliente1 = Cliente("Kevin Olivo", "1234567890")
cliente2 = Cliente("Julissa Cardenas", "0987654321")

# Agregar productos y clientes al restaurante
mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)

mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)

# Mostrar la informacion registrada
mi_restaurante.mostrar_informacion()
