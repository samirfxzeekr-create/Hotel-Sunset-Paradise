class Reserva:
    """Representa una reserva del hotel."""

    def __init__(self, id_reserva: str, huesped: str, habitacion: int,
                 fecha_entrada: str, fecha_salida: str):
        self.id_reserva = id_reserva
        self.huesped = huesped
        self.habitacion = habitacion
        self.fecha_entrada = fecha_entrada
        self.fecha_salida = fecha_salida
        self.estado = "Confirmada"