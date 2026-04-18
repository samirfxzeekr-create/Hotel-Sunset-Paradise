
from data.database import Database
from models.habitacion import Habitacion
from models.factura import Factura
from models.huesped import Huesped
from models.pago import Pago
from models.reserva import Reserva
import uuid
from datetime import datetime, timedelta
from config import logger
from typing import List, Dict, Optional, Tuple


class HotelService:
    """Servicio principal del sistema - Lógica de negocio centralizada."""

    def __init__(self):
        self.db = Database()
        self.habitaciones: Dict[int, Habitacion] = {}
        self._cargar_habitaciones_desde_bd()
        logger.info("HotelService inicializado correctamente")

    def _cargar_habitaciones_desde_bd(self):
        """Carga todas las habitaciones desde la base de datos."""
        self.habitaciones.clear()
        self.db.cursor.execute("""
            SELECT numero, tipo, precio, disponible 
            FROM habitaciones 
            ORDER BY numero
        """)
        for row in self.db.cursor.fetchall():
            hab = Habitacion(numero=row[0], tipo=row[1], precio=row[2])
            hab.disponible = bool(row[3])
            self.habitaciones[hab.numero] = hab

    # ====================== HABITACIONES ======================
    def agregar_habitacion(self, habitacion: Habitacion) -> bool:
        """Agrega una nueva habitación."""
        try:
            self.db.cursor.execute("SELECT numero FROM habitaciones WHERE numero=?", 
                                 (habitacion.numero,))
            if self.db.cursor.fetchone():
                logger.warning(f"Habitación {habitacion.numero} ya existe")
                return False

            self.db.cursor.execute("""
                INSERT INTO habitaciones (numero, tipo, precio, disponible)
                VALUES (?, ?, ?, 1)
            """, (habitacion.numero, habitacion.tipo, habitacion.precio))
            
            self.db.conn.commit()
            self._cargar_habitaciones_desde_bd()
            logger.info(f"Habitación {habitacion.numero} agregada exitosamente")
            return True
        except Exception as e:
            logger.error(f"Error agregando habitación: {e}")
            return False

    def obtener_habitaciones(self, solo_disponibles: bool = False) -> List[Habitacion]:
        """Obtiene lista de habitaciones (todas o solo disponibles)."""
        self._cargar_habitaciones_desde_bd()
        if solo_disponibles:
            return [h for h in self.habitaciones.values() if h.disponible]
        return list(self.habitaciones.values())

    # ====================== HUÉSPEDES ======================
    def registrar_huesped(self, huesped: Huesped) -> bool:
        """Registra un nuevo huésped en el sistema."""
        try:
            if not huesped.nombre:
                logger.warning("Intento de registrar huésped sin nombre")
                return False

            self.db.cursor.execute("SELECT id FROM huespedes WHERE id=?", (huesped.id_huesped,))
            if self.db.cursor.fetchone():
                logger.warning(f"ID de huésped duplicado: {huesped.id_huesped}")
                return False

            self.db.cursor.execute("""
                INSERT INTO huespedes 
                (id, nombre, apellido, documento, telefono, correo, nacionalidad)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (huesped.id_huesped, huesped.nombre, huesped.apellido,
                  huesped.documento, huesped.telefono, huesped.correo, huesped.nacionalidad))
            
            self.db.conn.commit()
            logger.info(f"Huésped registrado: {huesped.id_huesped} - {huesped.nombre} {huesped.apellido}")
            return True
        except Exception as e:
            logger.error(f"Error registrando huésped: {e}")
            return False

    def obtener_huesped_por_id(self, id_huesped: str) -> Optional[tuple]:
        """Busca un huésped por su ID."""
        self.db.cursor.execute("SELECT * FROM huespedes WHERE id=?", (id_huesped,))
        return self.db.cursor.fetchone()

    def obtener_huespedes_recientes(self, limite: int = 8) -> List[tuple]:
        """Obtiene los huéspedes registrados más recientes."""
        self.db.cursor.execute("""
            SELECT id, nombre, apellido, documento, fecha_registro 
            FROM huespedes 
            ORDER BY fecha_registro DESC, id DESC 
            LIMIT ?
        """, (limite,))
        return self.db.cursor.fetchall()

    # ====================== CHECK-IN ======================
    def checkin(self, id_huesped: str, numero_habitacion: int,
                fecha_entrada: str = None, fecha_salida: str = None) -> bool:
        """Realiza el Check-In de un huésped."""
        try:
            # Validaciones
            if not self.obtener_huesped_por_id(id_huesped):
                logger.warning(f"Check-in fallido: huésped {id_huesped} no existe")
                return False

            hab = self.habitaciones.get(numero_habitacion)
            if not hab or not hab.disponible:
                logger.warning(f"Check-in fallido: habitación {numero_habitacion} no disponible")
                return False

            # Fechas por defecto
            if not fecha_entrada:
                fecha_entrada = datetime.now().strftime("%Y-%m-%d")
            if not fecha_salida:
                fecha_salida = (datetime.now() + timedelta(days=3)).strftime("%Y-%m-%d")

            id_reserva = f"RES-{uuid.uuid4().hex[:8].upper()}"

            self.db.cursor.execute("""
                INSERT INTO reservas 
                (id, huesped_id, habitacion, entrada, salida)
                VALUES (?, ?, ?, ?, ?)
            """, (id_reserva, id_huesped, numero_habitacion, fecha_entrada, fecha_salida))

            # Marcar habitación como ocupada
            self.db.cursor.execute("UPDATE habitaciones SET disponible=0 WHERE numero=?", 
                                 (numero_habitacion,))

            self.db.conn.commit()
            self._cargar_habitaciones_desde_bd()

            logger.info(f"Check-in exitoso - Reserva: {id_reserva} | Hab: {numero_habitacion} | Huésped: {id_huesped}")
            return True

        except Exception as e:
            logger.error(f"Error en check-in: {e}")
            return False

    # ====================== CHECK-OUT ======================
    def checkout(self, numero_habitacion: int) -> Optional[Dict]:
        """Realiza el Check-Out y genera factura."""
        try:
            hab = self.habitaciones.get(numero_habitacion)
            if not hab or hab.disponible:
                logger.warning(f"Check-out fallido: habitación {numero_habitacion} no está ocupada")
                return None

            # Obtener datos de la reserva y huésped
            self.db.cursor.execute("""
                SELECT r.entrada, r.salida, h.nombre, h.apellido, r.id
                FROM reservas r
                JOIN huespedes h ON r.huesped_id = h.id
                WHERE r.habitacion = ? 
                ORDER BY r.id DESC LIMIT 1
            """, (numero_habitacion,))
            
            data = self.db.cursor.fetchone()

            if not data:
                logger.error(f"No se encontró reserva para habitación {numero_habitacion}")
                return None

            entrada, salida, nombre, apellido, id_reserva = data
            huesped_nombre = f"{nombre} {apellido}".strip()

            # Calcular días
            try:
                fecha_entrada = datetime.strptime(entrada, "%Y-%m-%d")
                fecha_salida = datetime.strptime(salida, "%Y-%m-%d")
                dias = max(1, (fecha_salida - fecha_entrada).days)
            except:
                dias = 3

            # Generar factura
            factura = Factura(
                id_factura=f"FAC-{uuid.uuid4().hex[:8].upper()}",
                huesped=huesped_nombre,
                habitacion=numero_habitacion,
                dias=dias,
                precio_noche=hab.precio
            )

            # Liberar habitación
            self.db.cursor.execute("UPDATE habitaciones SET disponible=1 WHERE numero=?", 
                                 (numero_habitacion,))
            self.db.conn.commit()
            self._cargar_habitaciones_desde_bd()

            logger.info(f"Check-out exitoso - Factura: {factura.id_factura} | Hab: {numero_habitacion}")
            return {
                "factura": factura,
                "reserva_id": id_reserva,
                "huesped": huesped_nombre
            }

        except Exception as e:
            logger.error(f"Error en check-out: {e}")
            return None

    # ====================== REPORTES ======================
    def obtener_reporte_ocupacion(self) -> Tuple[int, int, float]:
        """Retorna estadísticas de ocupación."""
        self._cargar_habitaciones_desde_bd()
        total = len(self.habitaciones)
        ocupadas = sum(1 for h in self.habitaciones.values() if not h.disponible)
        porcentaje = round((ocupadas / total * 100), 1) if total > 0 else 0.0
        return total, ocupadas, porcentaje

    def obtener_historial_reservas(self) -> List[tuple]:
        """Obtiene historial completo de reservas."""
        self.db.cursor.execute("""
            SELECT r.id, r.huesped_id, h.nombre, h.apellido, 
                   r.habitacion, r.entrada, r.salida, r.estado
            FROM reservas r
            JOIN huespedes h ON r.huesped_id = h.id
            ORDER BY r.entrada DESC
        """)
        return self.db.cursor.fetchall()

    # ====================== PAGOS ======================
    def registrar_pago(self, monto: float, metodo: str, factura_id: str = None) -> Pago:
        """Registra un pago real."""
        pago = Pago(
            id_pago=f"PAG-{uuid.uuid4().hex[:8].upper()}",
            monto=monto,
            metodo=metodo
        )
        logger.info(f"Pago registrado → {pago.id_pago} | ${monto:,.0f} | Método: {metodo} | Factura: {factura_id}")
        return pago

    def __str__(self):
        total, ocupadas, pct = self.obtener_reporte_ocupacion()
        return f"HotelService | Habitaciones: {total} | Ocupadas: {ocupadas} ({pct}%)"