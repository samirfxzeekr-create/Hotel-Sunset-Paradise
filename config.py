import logging
import os
from datetime import datetime

# ==================== CONFIGURACIÓN DE LOGGER ====================

# Crear carpeta de logs si no existe
os.makedirs("logs", exist_ok=True)

# Configuración del logger
logger = logging.getLogger("HotelMSA")
logger.setLevel(logging.INFO)

# Formato detallado
formatter = logging.Formatter(
    '%(asctime)s | %(levelname)s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# Handler para consola (lo que ves en terminal)
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

# Handler para archivo (guarda todo en logs/hotel.log)
file_handler = logging.FileHandler(f"logs/hotel_{datetime.now().strftime('%Y%m%d')}.log", encoding='utf-8')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

# Evitar propagación duplicada
logger.propagate = False

logger.info("Logger configurado correctamente - Sistema Hotel MSA iniciado")