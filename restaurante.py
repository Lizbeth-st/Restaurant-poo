# Servicio Restaurante: administra los productos y clientes del sistema.

class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []  # Lista de objetos Producto
        self.clientes = []   # Lista de objetos Cliente

    def agregar_producto(self, producto):
        # Registra un producto en el restaurante
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        # Registra un cliente en el restaurante
        self.clientes.append(cliente)

    def buscar_producto(self, codigo):
        # Devuelve el producto con ese código o None si no existe
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def mostrar_productos(self):
        print(f"--- Productos de {self.nombre} ---")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print(f"--- Clientes de {self.nombre} ---")
        for cliente in self.clientes:
            print(cliente)

    def __str__(self):
        return (f"Restaurante {self.nombre}: {len(self.productos)} productos, "
                f"{len(self.clientes)} clientes")
