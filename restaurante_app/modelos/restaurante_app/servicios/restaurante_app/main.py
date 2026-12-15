# Punto de arranque del programa.
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear el restaurante (servicio principal)
restaurante = Restaurante("Sabor Andino")

# Crear productos y agregarlos al servicio
restaurante.agregar_producto(Producto("P01", "Encebollado", "Plato fuerte", 4.50))
restaurante.agregar_producto(Producto("P02", "Hamburguesa", "Plato fuerte", 5.75))
restaurante.agregar_producto(Producto("P03", "Jugo de naranja", "Bebida", 1.50))
restaurante.agregar_producto(Producto("P04", "Brownie", "Postre", 2.25))

# Crear clientes y registrarlos
cliente1 = Cliente("1100110011", "María López", "0991234567")
cliente2 = Cliente("1200120012", "Carlos Pérez", "0987654321")
restaurante.registrar_cliente(cliente1)
restaurante.registrar_cliente(cliente2)

# Aplicar un descuento a un producto
restaurante.buscar_producto("P04").aplicar_descuento(10)

# Armar pedidos buscando productos por código
cliente1.agregar_al_pedido(restaurante.buscar_producto("P01"), 2)
cliente1.agregar_al_pedido(restaurante.buscar_producto("P03"), 2)
cliente2.agregar_al_pedido(restaurante.buscar_producto("P02"), 1)
cliente2.agregar_al_pedido(restaurante.buscar_producto("P04"), 1)

# Mostrar la información de forma organizada
print(restaurante)
print()
restaurante.mostrar_productos()
print()
restaurante.mostrar_clientes()
print()
cliente1.mostrar_pedido()
print()
cliente2.mostrar_pedido()
