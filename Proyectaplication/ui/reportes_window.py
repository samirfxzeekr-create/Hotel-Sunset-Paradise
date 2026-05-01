import customtkinter as ctk

class ReportesWindow:
    """Reporte de ocupación - Siempre muestra datos ACTUALIZADOS."""

    def __init__(self, service):
        self.service = service
        self.win = ctk.CTkToplevel()
        self.win.title("Reportes")
        self.win.geometry("700x500")

        ctk.CTkLabel(self.win, text="Reporte de Ocupación Hotelera", 
                     font=ctk.CTkFont(size=22, weight="bold")).pack(pady=20)

        # Botón de actualización
        ctk.CTkButton(self.win, text="🔄 Actualizar Reporte", 
                      command=self.mostrar_reporte, fg_color="#00aaff").pack(pady=10)

        self.frame = ctk.CTkFrame(self.win)
        self.frame.pack(pady=20, padx=40, fill="both", expand=True)

        self.mostrar_reporte()

    def mostrar_reporte(self):
        """Limpia y muestra los datos más recientes."""
        for widget in self.frame.winfo_children():
            widget.destroy()

        total, ocupadas, porcentaje = self.service.obtener_reporte_ocupacion()

        ctk.CTkLabel(self.frame, text=f"Habitaciones totales: {total}", 
                     font=ctk.CTkFont(size=16)).pack(pady=8)
        ctk.CTkLabel(self.frame, text=f"Habitaciones ocupadas: {ocupadas}", 
                     font=ctk.CTkFont(size=16)).pack(pady=8)
        ctk.CTkLabel(self.frame, text=f"Ocupación actual: {porcentaje}%", 
                     font=ctk.CTkFont(size=18, weight="bold"), text_color="#00aaff").pack(pady=15)

        barra = ctk.CTkProgressBar(self.frame, width=400, height=25)
        barra.pack(pady=10)
        barra.set(ocupadas / total if total > 0 else 0)