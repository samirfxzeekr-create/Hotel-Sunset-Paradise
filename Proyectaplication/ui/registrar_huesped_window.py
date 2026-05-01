import customtkinter as ctk
from tkinter import messagebox
from models.huesped import Huesped

class RegistrarHuespedWindow:
    """Ventana de registro de huésped - Exacta al maquetado."""

    def __init__(self, service):
        self.service = service
        self.win = ctk.CTkToplevel()
        self.win.title("Registrar Nuevo Huésped")
        self.win.geometry("920x620")

        ctk.CTkLabel(self.win, text="Registrar Nuevo Huésped", 
                     font=ctk.CTkFont(size=22, weight="bold")).pack(pady=15)

        frame = ctk.CTkFrame(self.win)
        frame.pack(pady=10, padx=30, fill="both", expand=True)

        left = ctk.CTkFrame(frame)
        left.pack(side="left", fill="both", expand=True, padx=20)

        campos = ["Nombre", "Apellido", "Documento", "Teléfono", "Correo", "Nacionalidad"]
        self.entries = {}
        for i, campo in enumerate(campos):
            ctk.CTkLabel(left, text=campo + ":").grid(row=i, column=0, sticky="w", pady=8)
            self.entries[campo] = ctk.CTkEntry(left, width=280)
            self.entries[campo].grid(row=i, column=1, pady=8, padx=10)

        ctk.CTkButton(left, text="Limpiar", width=130, fg_color="gray", command=self.limpiar).grid(row=6, column=0, pady=25)
        ctk.CTkButton(left, text="Guardar Huésped", width=130, fg_color="#00cc66", command=self.registrar).grid(row=6, column=1, pady=25)

        right = ctk.CTkFrame(frame)
        right.pack(side="right", fill="both", expand=True, padx=20)
        ctk.CTkLabel(right, text="Lista de Huéspedes Recientes", font=ctk.CTkFont(size=16)).pack(pady=10)

        self.lista = ctk.CTkTextbox(right, width=400, height=420)
        self.lista.pack()
        self.cargar_recientes()

    def cargar_recientes(self):
        self.lista.delete("0.0", "end")
        for h in self.service.obtener_huespedes_recientes():
            self.lista.insert("end", f"ID: {h[0]} | {h[1]} {h[2]} | Doc: {h[3]}\n")

    def limpiar(self):
        for e in self.entries.values():
            e.delete(0, "end")

    def registrar(self):
        nombre = self.entries["Nombre"].get().strip()
        if not nombre:
            messagebox.showwarning("Atención", "El nombre es obligatorio")
            return

        huesped = Huesped(
            nombre=nombre,
            apellido=self.entries["Apellido"].get(),
            documento=self.entries["Documento"].get(),
            telefono=self.entries["Teléfono"].get(),
            correo=self.entries["Correo"].get(),
            nacionalidad=self.entries["Nacionalidad"].get()
        )

        if self.service.registrar_huesped(huesped):
            messagebox.showinfo("Éxito", f"¡Huésped registrado exitosamente!\nID: {huesped.id_huesped}")
            self.cargar_recientes()
            self.limpiar()
        else:
            messagebox.showerror("Error", "No se pudo registrar (ID ya existe)")