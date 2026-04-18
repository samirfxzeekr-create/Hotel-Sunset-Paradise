import uuid
import re
from config import logger

class Huesped:
    def __init__(self, nombre: str, apellido: str = "", documento: str = "",
                 telefono: str = "", correo: str = "", nacionalidad: str = ""):
        self.id_huesped = f"HSP-{uuid.uuid4().hex[:8].upper()}"
        self.nombre = nombre.strip()
        self.apellido = apellido.strip()
        self.documento = documento.strip()
        self.telefono = telefono.strip()
        self.correo = correo.strip()
        self.nacionalidad = nacionalidad.strip()

    @staticmethod
    def validar_email(correo: str) -> bool:
        return bool(re.match(r"[^@]+@[^@]+\.[^@]+", correo))

    @staticmethod
    def validar_telefono(telefono: str) -> bool:
        return bool(re.match(r"^\+?[\d\s-]{8,15}$", telefono))