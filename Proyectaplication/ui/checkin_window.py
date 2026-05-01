import customtkinter as ctk
from tkinter import messagebox

class CheckinWindow:
    """Check-In mejorado: puedes elegir la habitación disponible."""

    def __init__(self, service, after_success_callback=None):
        self.service = service
        self.after_success = after_success_callback      # Callback para actualizar el dashboard
        self.win = ctk.CTkToplevel()
        self.win.title("Reservar / Check-In")
        self.win.geometry("1000x650")

        ctk.CTkLabel(self.win, text="Reservar Habitación - Check-In",
                     font=ctk.CTkFont(size=24, weight="bold")).pack(pady=15)

        frame = ctk.CTkFrame(self.win)
        frame.pack(pady=10, padx=30, fill="both", expand=True)

        # Izquierda: Datos del huésped
        left = ctk.CTkFrame(frame)
        left.pack(side="left", fill="y", padx=20)

        ctk.CTkLabel(left, text="ID del Huésped", font=ctk.CTkFont(size=16)).pack(pady=10)
        self.id_entry = ctk.CTkEntry(left, width=300, placeholder_text="HSP-XXXX")
        self.id_entry.pack(pady=5)

        ctk.CTkButton(left, text="Buscar Huésped", width=300, fg_color="#00aaff",
                      command=self.buscar_huesped).pack(pady=15)

        self.info_label = ctk.CTkLabel(left, text="", font=ctk.CTkFont(size=14))
        self.info_label.pack(pady=10)

        # Derecha: Seleccionar habitación disponible
        right = ctk.CTkFrame(frame)
        right.pack(side="right", fill="both", expand=True, padx=20)

        ctk.CTkLabel(right, text="Habitaciones Disponibles",
                     font=ctk.CTkFont(size=18, weight="bold")).pack(pady=10)

        self.lista_habs = ctk.CTkScrollableFrame(right, width=400, height=400)
        self.lista_habs.pack(pady=10, padx=10, fill="both", expand=True)

        self.habitacion_seleccionada = None
        self.id_huesped = None

        self.cargar_habitaciones_disponibles()

        ctk.CTkButton(right, text="Confirmar Reserva / Check-In", width=300, height=50,
                      fg_color="#00cc66", command=self.confirmar_reserva).pack(pady=20)

    def cargar_habitaciones_disponibles(self):
        for widget in self.lista_habs.winfo_children():
            widget.destroy()

        habitaciones = self.service.obtener_habitaciones(solo_disponibles=True)

        if not habitaciones:
            ctk.CTkLabel(self.lista_habs, text="No hay habitaciones disponibles",
                         text_color="red").pack(pady=20)
            return

        for hab in habitaciones:
            btn = ctk.CTkButton(
                self.lista_habs,
                text=str(hab),
                width=380,
                height=50,
                fg_color="#1a2a44",
                command=lambda h=hab.numero: self.seleccionar_habitacion(h)
            )
            btn.pack(pady=4, padx=10)

    def seleccionar_habitacion(self, numero):
        self.habitacion_seleccionada = numero
        messagebox.showinfo("Seleccionada", f"Habitación {numero} seleccionada para la reserva")

    def buscar_huesped(self):
        id_h = self.id_entry.get().strip()
        if not id_h:
            messagebox.showwarning("Atención", "Ingresa un ID de huésped")
            return

        huesped = self.service.obtener_huesped_por_id(id_h)
        if not huesped:
            messagebox.showerror("Error", "Huésped no encontrado")
            return

        self.id_huesped = id_h
        self.info_label.configure(
            text=f"Huésped encontrado:\n{huesped[1]} {huesped[2]}\nDocumento: {huesped[3]}",
            text_color="#00cc66"
        )

    def confirmar_reserva(self):
        if not self.id_huesped:
            messagebox.showwarning("Atención", "Primero busca un huésped")
            return
        if not self.habitacion_seleccionada:
            messagebox.showwarning("Atención", "Selecciona una habitación")
            return

        ok = self.service.checkin(self.id_huesped, self.habitacion_seleccionada)
        if ok:
            messagebox.showinfo("Éxito",
                f"Check-In realizado correctamente\n"
                f"Habitación {self.habitacion_seleccionada} asignada")
            if self.after_success:
                self.after_success()        # Actualiza el dashboard
            self.win.destroy()
        else:
            messagebox.showerror("Error", "No se pudo realizar el Check-In")
