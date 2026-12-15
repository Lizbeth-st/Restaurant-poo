# Modelo Cliente: representa a una persona que realiza un pedido.

class Cliente:
    def __init__(self, cedula, nombre, telefono):
        # Constructor: datos del cliente y su pedido (lista vacía al inicio)
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.pedido = []  # Cada elemento es una tupla (producto, cantidad)

    def agregar_al_pedido(self, producto, cantidad):
        # Añade un producto con su cantidad al pedido del cliente
        self.pedido.append((producto, cantidad))

    def calcular_total(self):
        # Suma el subtotal de cada producto del pedido
        total = 0
        for producto, cantidad in self.pedido:
            total += producto.precio * cantidad
        return total

    def mostrar_pedido(self):
        # Muestra el detalle del pedido en consola
        print(f"Pedido de {self.nombre}:")
        if not self.pedido:
            print("  (sin productos)")
        for producto, cantidad in self.pedido:
            subtotal = producto.precio * cantidad
            print(f"  {cantidad} x {producto.nombre} = ${subtotal:.2f}")
        print(f"  TOTAL: ${self.calcular_total():.2f}")

    def __str__(self):
        return f"Cliente: {self.nombre} | CI: {self.cedula} | Tel: {self.telefono}"
