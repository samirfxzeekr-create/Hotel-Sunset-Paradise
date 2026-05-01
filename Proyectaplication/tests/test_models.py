import pytest
from models.habitacion import Habitacion
from models.huesped import Huesped
from models.factura import Factura

@pytest.mark.unit
class TestHabitacion:
    def test_creacion(self):
        hab = Habitacion(101, "Doble", 150000)
        assert hab.numero == 101
        assert hab.tipo == "Doble"
        assert hab.precio == 150000
        assert hab.disponible is True

    def test_str_disponible(self):
        hab = Habitacion(102, "Simple", 120000)
        assert "Disponible" in str(hab)
        hab.disponible = False
        assert "Ocupada" in str(hab)

@pytest.mark.unit
class TestHuesped:
    def test_creacion(self):
        h = Huesped("Ana", "Lopez", "87654321")
        assert h.id_huesped.startswith("HSP-")
        assert h.nombre == "Ana"

    def test_validar_email(self):
        assert Huesped.validar_email("test@example.com") is True
        assert Huesped.validar_email("invalido") is False

@pytest.mark.unit
class TestFactura:
    def test_calculo_total(self):
        fact = Factura("FAC-001", "Juan Perez", 101, 3, 100000)
        assert fact.total == 300000
