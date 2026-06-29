class Producto:
    def __init__(self, nombre: str, precio: float, disponible: bool):
        self.nombre: str = nombre
        self.precio: float = precio
        self.disponible: bool = disponible

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"{self.nombre} - ${self.precio:.2f} - {estado}"