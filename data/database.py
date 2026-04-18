import sqlite3
from config import logger

class Database:
    """Capa de persistencia profesional con SQLite."""

    def __init__(self):
        self.conn = sqlite3.connect("hotel.db", check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.crear_tablas()
        logger.info("Base de datos conectada correctamente")

    def crear_tablas(self):
        self.cursor.executescript("""
            CREATE TABLE IF NOT EXISTS huespedes(
                id TEXT PRIMARY KEY,
                nombre TEXT NOT NULL,
                apellido TEXT,
                documento TEXT UNIQUE,
                telefono TEXT,
                correo TEXT,
                nacionalidad TEXT,
                fecha_registro TEXT DEFAULT CURRENT_DATE
            );

            CREATE TABLE IF NOT EXISTS habitaciones(
                numero INTEGER PRIMARY KEY,
                tipo TEXT NOT NULL,
                precio REAL NOT NULL,
                disponible INTEGER DEFAULT 1
            );

            CREATE TABLE IF NOT EXISTS reservas(
                id TEXT PRIMARY KEY,
                huesped_id TEXT NOT NULL,
                habitacion INTEGER NOT NULL,
                entrada TEXT NOT NULL,
                salida TEXT NOT NULL,
                estado TEXT DEFAULT 'Confirmada',
                FOREIGN KEY(huesped_id) REFERENCES huespedes(id)
            );
        """)
        self.conn.commit()