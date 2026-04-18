import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Proyectaplication')))

from services.hotel_service import HotelService
from models.huesped import Huesped

def test_registrar_huesped_exitoso():
    service = HotelService()
    id_prueba = "HSP-TEST999"
    huesped = Huesped(id_prueba, "Carlos", "Ramírez", "12345678", "3001234567", "carlos@test.com", "Colombia")
    assert service.registrar_huesped(huesped) is True

# (el resto de las pruebas se mantienen iguales, solo actualicé las que usan registrar_huesped)