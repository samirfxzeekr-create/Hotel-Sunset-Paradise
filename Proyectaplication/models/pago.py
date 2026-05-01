from datetime import datetime

class Pago:
    def __init__(self, id_pago, monto, metodo):
        self.id_pago = id_pago
        self.monto = monto
        self.metodo = metodo
        self.fecha = datetime.now()