import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Proyectaplication')))

from models.factura import Factura
from models.habitacion import Habitacion

def test_factura_calculo_total():
    """Validación matemática de la factura"""
    # Arrange
    factura = Factura(
        id_factura="FAC-TEST",
        huesped="Juan Pérez",
        habitacion=101,
        dias=5,
        precio_noche=120000
    )
    
    # Act + Assert
    assert factura.total == 600000, f"Total incorrecto. Esperado 600000, obtenido {factura.total}"


def test_habitacion_creacion():
    """Prueba básica del modelo Habitacion"""
    hab = Habitacion(105, "Junior", 250000)
    assert hab.numero == 105
    assert hab.tipo == "Junior"
    assert hab.precio == 250000
    assert hab.disponible is True