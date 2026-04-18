import pytest
import os
import sys
import tempfile
import shutil
from services.hotel_service import HotelService

# Configuración global de paths
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Proyectaplication')))

@pytest.fixture(scope="function")
def service():
    """Fixture que crea un servicio fresco para cada prueba con BD temporal."""
    # Crear una carpeta temporal para no contaminar la BD real
    temp_dir = tempfile.mkdtemp()
    original_cwd = os.getcwd()
    os.chdir(temp_dir)
    
    try:
        service = HotelService()
        yield service
    finally:
        os.chdir(original_cwd)
        shutil.rmtree(temp_dir, ignore_errors=True)