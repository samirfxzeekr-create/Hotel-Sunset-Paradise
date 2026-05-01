import customtkinter as ctk
from ui.registrar_huesped_window import RegistrarHuespedWindow
from ui.habitaciones_window import HabitacionesWindow
from ui.checkin_window import CheckinWindow
from ui.checkout_window import CheckoutWindow
from ui.reportes_window import ReportesWindow
from ui.historial_window import HistorialWindow

# Constantes del hotel
HOTEL_NAME = "Hotel MSA"
VERSION = "2.0"


class MainWindow:
    def __init__(self, service):
        self.service = service
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.root = ctk.CTk()
        self.root.title(f"{HOTEL_NAME} - Sistema de Gestión v{VERSION}")
        self.root.geometry("1280x760")
        self.root.minsize(1200, 700)

        # Sidebar
        sidebar = ctk.CTkFrame(self.root, width=280, corner_radius=0, fg_color="#1a2a44")
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        ctk.CTkLabel(
            sidebar,
            text=f"{HOTEL_NAME}\nMSA Enterprise",
            font=ctk.CTkFont(size=24, weight="bold"),
            text_color="white"
        ).pack(pady=(30, 40))

        # Botones del menú
        buttons = [
            ("📊 Dashboard", self.mostrar_dashboard),
            ("👤 Registrar Huésped", lambda: RegistrarHuespedWindow(self.service)),
            ("🛏️ Habitaciones", lambda: HabitacionesWindow(self.service)),
            ("✅ Check-In", lambda: CheckinWindow(self.service, self.refrescar_dashboard)),
            ("🚪 Check-Out", lambda: CheckoutWindow(self.service, self.refrescar_dashboard)),
            ("📋 Historial", lambda: HistorialWindow(self.service)),
            ("📈 Reportes", lambda: ReportesWindow(self.service)),
            ("ℹ️ Acerca de", self.mostrar_acerca),
            ("❌ Salir", self.root.quit)
        ]

        for text, cmd in buttons:
            ctk.CTkButton(
                sidebar,
                text=text,
                width=240,
                height=52,
                fg_color="#00aaff",
                hover_color="#0088cc",
                font=ctk.CTkFont(size=14),
                corner_radius=8,
                command=cmd
            ).pack(pady=6, padx=20)

        # Área principal
        self.main_area = ctk.CTkFrame(self.root, fg_color="#1e1e1e")
        self.main_area.pack(side="right", fill="both", expand=True)

        # Cargar dashboard al iniciar
        self.mostrar_dashboard()

    def refrescar_dashboard(self):
        """Actualiza el dashboard después de un Check-In/Check-Out."""
        self.mostrar_dashboard()

    def mostrar_dashboard(self):
        """Dashboard moderno y funcional"""
        for widget in self.main_area.winfo_children():
            widget.destroy()

        total, ocupadas, porcentaje = self.service.obtener_reporte_ocupacion()
        disponibles = total - ocupadas

        ctk.CTkLabel(
            self.main_area,
            text="Dashboard - Bienvenido",
            font=ctk.CTkFont(size=32, weight="bold")
        ).pack(pady=(30, 10))

        ctk.CTkLabel(
            self.main_area,
            text=f"{HOTEL_NAME} • Sistema de Gestión",
            font=ctk.CTkFont(size=14),
            text_color="gray"
        ).pack(pady=(0, 30))

        # Tarjetas
        cards_frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        cards_frame.pack(pady=10, padx=40, fill="x")

        self.crear_tarjeta(cards_frame, "Habitaciones Totales", str(total), "#00aaff", 0, 0)
        self.crear_tarjeta(cards_frame, "Habitaciones Ocupadas", str(ocupadas), "#ff5555", 0, 1)
        self.crear_tarjeta(cards_frame, "Habitaciones Disponibles", str(disponibles), "#00cc66", 0, 2)
        self.crear_tarjeta(cards_frame, "Ocupación", f"{porcentaje}%", "#ffaa00", 0, 3)

        # Barra de ocupación
        progress_frame = ctk.CTkFrame(self.main_area, fg_color="transparent")
        progress_frame.pack(pady=40, padx=60, fill="x")

        ctk.CTkLabel(
            progress_frame,
            text=f"Nivel de Ocupación: {porcentaje}%",
            font=ctk.CTkFont(size=16, weight="bold")
        ).pack(anchor="w", pady=(0, 8))

        progress = ctk.CTkProgressBar(progress_frame, width=800, height=28)
        progress.pack(pady=8)
        progress.set(ocupadas / total if total > 0 else 0)

    def crear_tarjeta(self, parent, title: str, value: str, color: str, row: int, column: int):
        card = ctk.CTkFrame(parent, fg_color="#2a2a2a", corner_radius=12, width=220, height=140)
        card.grid(row=row, column=column, padx=12, pady=12, sticky="nsew")
        card.grid_propagate(False)

        ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=14), text_color="gray").pack(pady=(20, 5))
        ctk.CTkLabel(card, text=value, font=ctk.CTkFont(size=42, weight="bold"), text_color=color).pack(pady=5)

    def mostrar_acerca(self):
        acerca = ctk.CTkToplevel(self.root)
        acerca.title("Acerca de")
        acerca.geometry("500x380")
        acerca.resizable(False, False)

        ctk.CTkLabel(acerca, text=f"{HOTEL_NAME}", font=ctk.CTkFont(size=28, weight="bold")).pack(pady=(40, 10))
        ctk.CTkLabel(acerca, text="Sistema de Gestión Hotelera\nVersión " + VERSION,
                     font=ctk.CTkFont(size=16), justify="center").pack(pady=10)
        ctk.CTkLabel(acerca, text="Desarrollado con CustomTkinter + SQLite",
                     font=ctk.CTkFont(size=13), justify="center").pack(pady=20)

        ctk.CTkButton(acerca, text="Cerrar", width=180, command=acerca.destroy).pack(pady=20)

    def run(self):
        self.root.mainloop()


# Para ejecutar directamente desde este archivo
if __name__ == "__main__":
    from services.hotel_service import HotelService
    service = HotelService()
    app = MainWindow(service)
    app.run()
