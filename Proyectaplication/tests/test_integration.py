import pytest
from models.huesped import Huesped

@pytest.mark.integration
class TestIntegracion:
    def test_flujo_completo_servicio_y_gui(self, app, service):
        """
        Prueba un flujo completo: registrar huésped -> check-in -> check-out.
        Esta prueba combina la lógica de negocio (servicio) con la GUI.
        """
        # 1. Registrar huésped
        huesped = Huesped("Integra", "Test", "123456789")
        service.registrar_huesped(huesped)
        id_huesped = huesped.id_huesped

        # 2. Check-in (usando el servicio directamente)
        assert service.checkin(id_huesped, 101) is True

        # 3. Verificar estado de la habitación
        habitaciones = service.obtener_habitaciones()
        habitacion_101 = next((h for h in habitaciones if h.numero == 101), None)
        assert habitacion_101 is not None
        assert habitacion_101.disponible is False

        # 4. Check-out
        resultado_checkout = service.checkout(101)
        assert resultado_checkout is not None
        assert resultado_checkout["factura"].habitacion == 101
        assert resultado_checkout["factura"].total == 3 * 120000  # Precio de habitación 101

        # 5. Verificar que la habitación quedó disponible
        habitaciones = service.obtener_habitaciones()
        habitacion_101 = next((h for h in habitaciones if h.numero == 101), None)
        assert habitacion_101.disponible is True
