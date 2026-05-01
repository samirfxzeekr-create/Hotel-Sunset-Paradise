import customtkinter as ctk

class HabitacionesWindow:
    """Ventana de habitaciones - Muestra TODAS las habitaciones."""

    def __init__(self, service):
        self.service = service
        self.win = ctk.CTkToplevel()
        self.win.title("Estado de Habitaciones")
        self.win.geometry("900x580")

        ctk.CTkLabel(self.win, text="Estado de Todas las Habitaciones", 
                     font=ctk.CTkFont(size=22, weight="bold")).pack(pady=15)

        ctk.CTkButton(self.win, text="🔄 Actualizar Lista", 
                      command=self.actualizar_lista, fg_color="#00aaff").pack(pady=5)

        self.frame = ctk.CTkFrame(self.win)
        self.frame.pack(pady=10, padx=30, fill="both", expand=True)

        self.actualizar_lista()

    def actualizar_lista(self):
        for widget in self.frame.winfo_children():
            widget.destroy()

        headers = ["Número", "Tipo", "Precio por noche", "Estado"]
        for col, header in enumerate(headers):
            ctk.CTkLabel(self.frame, text=header, font=ctk.CTkFont(size=14, weight="bold"),
                         text_color="#00aaff").grid(row=0, column=col, padx=15, pady=8)

        habitaciones = self.service.obtener_habitaciones(solo_disponibles=False)
        for row_idx, hab in enumerate(habitaciones, start=1):
            ctk.CTkLabel(self.frame, text=str(hab.numero)).grid(row=row_idx, column=0, padx=15, pady=5)
            ctk.CTkLabel(self.frame, text=hab.tipo).grid(row=row_idx, column=1, padx=15, pady=5)
            ctk.CTkLabel(self.frame, text=f"${hab.precio:,.0f}").grid(row=row_idx, column=2, padx=15, pady=5)
            estado = "✅ Disponible" if hab.disponible else "❌ Ocupada"
            color = "#00cc66" if hab.disponible else "red"
            ctk.CTkLabel(self.frame, text=estado, text_color=color).grid(row=row_idx, column=3, padx=15, pady=5)

        if not habitaciones:
            ctk.CTkLabel(self.frame, text="No hay habitaciones registradas", 
                         text_color="gray", font=ctk.CTkFont(size=14)).grid(row=1, column=0, columnspan=4, pady=40)