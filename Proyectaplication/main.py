from services.hotel_service import HotelService
from models.habitacion import Habitacion
from ui.main_window import MainWindow

def main():
    """Punto de entrada de la aplicación."""
    service = HotelService()

    # Habitaciones iniciales
    service.agregar_habitacion(Habitacion(101, "Simple", 120000))
    service.agregar_habitacion(Habitacion(102, "Doble", 180000))
    service.agregar_habitacion(Habitacion(103, "Suite", 300000))

    app = MainWindow(service)
    app.run()

if __name__ == "__main__":
    main()
