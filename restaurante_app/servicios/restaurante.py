# Clase de servicio: administra los productos y clientes del restaurante
class Restaurante:
    # Constructor: crea el restaurante con listas vacías
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def listar_productos(self):
        for producto in self.productos:
            print("-", producto)

    def listar_clientes(self):
        for cliente in self.clientes:
            print("-", cliente)

    def __str__(self):
        productos = len(self.productos)
        clientes = len(self.clientes)
        return f"{self.nombre} | Productos registrados: {productos} | Clientes: {clientes}"
