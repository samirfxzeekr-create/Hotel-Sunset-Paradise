import customtkinter as ctk
from tkinter import messagebox

class CheckoutWindow:
    """Ventana de Check-Out con factura visible."""

    def __init__(self, service, after_success_callback=None):
        self.service = service
        self.after_success = after_success_callback      # Callback para actualizar el dashboard
        self.win = ctk.CTkToplevel()
        self.win.title("Realizar Check-Out")
        self.win.geometry("700x500")

        ctk.CTkLabel(self.win, text="Realizar Check-Out",
                     font=ctk.CTkFont(size=22, weight="bold")).pack(pady=20)

        ctk.CTkLabel(self.win, text="Número de habitación:").pack(pady=10)
        self.hab_entry = ctk.CTkEntry(self.win, width=300, placeholder_text="101")
        self.hab_entry.pack(pady=10)

        ctk.CTkButton(self.win, text="Realizar Check-Out", width=300, height=50,
                      fg_color="#00cc66", command=self.realizar).pack(pady=30)

    def realizar(self):
        try:
            num = int(self.hab_entry.get())
            resultado = self.service.checkout(num)
            if resultado:
                factura = resultado["factura"]
                messagebox.showinfo("Check-Out Exitoso", str(factura))
                if self.after_success:
                    self.after_success()    # Actualiza el dashboard
                self.win.destroy()
            else:
                messagebox.showerror("Error", "Habitación no ocupada o no encontrada")
        except ValueError:
            messagebox.showerror("Error", "Ingresa un número válido de habitación")
