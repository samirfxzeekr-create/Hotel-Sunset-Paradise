class Factura:
    """Representa la factura generada en el check-out."""

    def __init__(self, id_factura: str, huesped: str, habitacion: int, dias: int, precio_noche: float):
        self.id_factura = id_factura
        self.huesped = huesped
        self.habitacion = habitacion
        self.dias = dias
        self.precio_noche = precio_noche
        self.total = dias * precio_noche

    def __str__(self):
        return (f"FACTURA {self.id_factura}\n"
                f"Huésped: {self.huesped}\n"
                f"Habitación: {self.habitacion}\n"
                f"Días: {self.dias}\n"
                f"Precio/noche: ${self.precio_noche:,.0f}\n"
                f"TOTAL: ${self.total:,.0f}")