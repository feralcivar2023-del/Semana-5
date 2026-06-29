class Cliente:
    def __init__(self, nombre: str, cedula: str):
        self.nombre: str = nombre
        self.cedula: str = cedula

    def __str__(self) -> str:
        return f"Cliente: {self.nombre} (Cédula: {self.cedula})"