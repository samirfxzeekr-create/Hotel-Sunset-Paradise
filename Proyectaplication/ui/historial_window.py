import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime

class HistorialWindow:
    """Ventana de Historial Completo de Reservas y Check-ins/Check-outs."""

    def __init__(self, service):
        self.service = service
        self.win = ctk.CTkToplevel()
        self.win.title("Historial de Reservas y Operaciones")
        self.win.geometry("1250x720")

        # Título
        ctk.CTkLabel(
            self.win,
            text="📋 Historial Completo del Hotel",
            font=ctk.CTkFont(size=24, weight="bold")
        ).pack(pady=15)

        # Botones de control
        btn_frame = ctk.CTkFrame(self.win)
        btn_frame.pack(pady=10, padx=30, fill="x")

        ctk.CTkButton(
            btn_frame,
            text="🔄 Actualizar Historial",
            width=180,
            fg_color="#00aaff",
            command=self.actualizar_historial
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            btn_frame,
            text="🧹 Limpiar Filtros",
            width=140,
            fg_color="#666666",
            command=self.limpiar_filtros
        ).pack(side="left", padx=10)

        # Frame principal con Treeview-like (usando CTk)
        self.frame_principal = ctk.CTkFrame(self.win)
        self.frame_principal.pack(pady=10, padx=30, fill="both", expand=True)

        # Cabeceras
        self.crear_encabezados()

        # Área de datos (scrollable)
        self.scroll_frame = ctk.CTkScrollableFrame(
            self.frame_principal,
            width=1180,
            height=520,
            fg_color="transparent"
        )
        self.scroll_frame.pack(pady=5, padx=10, fill="both", expand=True)

        # Cargar datos inicialmente
        self.actualizar_historial()

    def crear_encabezados(self):
        """Crea los encabezados de las columnas."""
        headers = [
            "ID Reserva", "ID Huésped", "Huésped", "Habitación",
            "Entrada", "Salida", "Estado"
        ]
        widths = [140, 110, 240, 90, 110, 110, 100]

        header_frame = ctk.CTkFrame(self.frame_principal, fg_color="#1a2a44", height=40)
        header_frame.pack(fill="x", padx=10, pady=(0, 5))
        header_frame.pack_propagate(False)

        for i, (header, width) in enumerate(zip(headers, widths)):
            lbl = ctk.CTkLabel(
                header_frame,
                text=header,
                font=ctk.CTkFont(size=14, weight="bold"),
                text_color="#00aaff",
                width=width,
                anchor="w"
            )
            lbl.grid(row=0, column=i, padx=8, pady=8, sticky="w")

    def actualizar_historial(self):
        """Carga y muestra el historial completo de reservas."""
        # Limpiar contenido anterior
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        historial = self.service.obtener_historial_reservas()

        if not historial:
            ctk.CTkLabel(
                self.scroll_frame,
                text="No hay registros en el historial todavía.",
                font=ctk.CTkFont(size=16),
                text_color="gray"
            ).pack(pady=80)
            return

        for reserva in historial:
            (
                id_reserva, id_huesped, nombre, apellido,
                habitacion, entrada, salida, estado
            ) = reserva

            huesped_nombre = f"{nombre} {apellido}".strip()

            # Frame por cada fila
            fila = ctk.CTkFrame(self.scroll_frame, fg_color="#2a2a2a", corner_radius=8)
            fila.pack(fill="x", pady=4, padx=8)

            # Datos
            datos = [
                id_reserva,
                id_huesped,
                huesped_nombre,
                str(habitacion),
                entrada,
                salida,
                estado
            ]

            colores = {
                "Confirmada": "#00cc66",
                "Cancelada": "#ff5555",
                "Completada": "#00aaff"
            }

            for i, dato in enumerate(datos):
                color = colores.get(estado, "white") if i == 6 else "white"
                
                lbl = ctk.CTkLabel(
                    fila,
                    text=dato,
                    font=ctk.CTkFont(size=13),
                    text_color=color,
                    anchor="w"
                )
                lbl.grid(row=0, column=i, padx=10, pady=12, sticky="w")

            # Añadir botón de detalle (opcional)
            btn_detalle = ctk.CTkButton(
                fila,
                text="Ver Detalle",
                width=90,
                height=28,
                fg_color="#444444",
                hover_color="#555555",
                font=ctk.CTkFont(size=11),
                command=lambda r=id_reserva: self.mostrar_detalle_reserva(r)
            )
            btn_detalle.grid(row=0, column=7, padx=15, pady=8, sticky="e")

    def mostrar_detalle_reserva(self, id_reserva: str):
        """Muestra un mensaje con más detalles de la reserva."""
        # Aquí podrías expandirlo en el futuro con más información de la BD
        messagebox.showinfo(
            "Detalle de Reserva",
            f"Reserva: {id_reserva}\n\n"
            "Esta funcionalidad se puede ampliar para mostrar\n"
            "facturas, pagos y comentarios adicionales."
        )

    def limpiar_filtros(self):
        """Actualiza el historial (útil si se añaden filtros en el futuro)."""
        self.actualizar_historial()
        messagebox.showinfo("Filtros", "Historial actualizado completamente.")

    def __del__(self):
        if hasattr(self, 'win') and self.win.winfo_exists():
            self.win.destroy()