from modelos.a_producto import Producto
from modelos.b_cliente import Cliente

class Restaurante:
    def __init__(self):
        self.menu: list[Producto] = []
        self.clientes: list[Cliente] = []

    def agregar_producto(self, producto: Producto) -> None:
        self.menu.append(producto)

    def agregar_cliente(self, cliente: Cliente) -> None:
        self.clientes.append(cliente)

    def mostrar_menu(self) -> None:
        print("\n--- MENÚ DEL RESTAURANTE ---")
        for producto in self.menu:
            print(producto)

    def mostrar_clientes(self) -> None:
        print("\n--- CLIENTES REGISTRADOS ---")
        for cliente in self.clientes:
            print(cliente)