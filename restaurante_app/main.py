from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

restaurante = Restaurante("Restaurante Sabor Amazónico")

producto1 = Producto("Hamburguesa", 5.50, "Comida")
producto2 = Producto("Jugo Natural", 2.00, "Bebida")
producto3 = Producto("Pizza Personal", 7.25, "Comida")

cliente1 = Cliente("Carlos Pérez", 22)
cliente2 = Cliente("María López", 19)

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

print(f"\n=== {restaurante.nombre} ===")

restaurante.mostrar_productos()
restaurante.mostrar_clientes()