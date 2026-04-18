class Habitacion:
    """Representa una habitación del hotel."""

    def __init__(self, numero: int, tipo: str, precio: float):
        self.numero = numero
        self.tipo = tipo
        self.precio = precio
        self.disponible = True

    def __str__(self):
        estado = "✅ Disponible" if self.disponible else "❌ Ocupada"
        return f"Hab {self.numero} - {self.tipo} - ${self.precio:,.0f} ({estado})"