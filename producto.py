# Modelo Producto: representa un plato o bebida del restaurante.

class Producto:
    def __init__(self, codigo, nombre, categoria, precio):
        # Constructor: guarda los datos del producto
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def aplicar_descuento(self, porcentaje):
        # Reduce el precio según el porcentaje indicado
        self.precio = self.precio - (self.precio * porcentaje / 100)

    def __str__(self):
        # Representación del objeto como texto
        return f"[{self.codigo}] {self.nombre} ({self.categoria}) - ${self.precio:.2f}"
