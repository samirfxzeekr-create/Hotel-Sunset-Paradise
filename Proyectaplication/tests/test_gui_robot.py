"""
Pruebas robot de la interfaz gráfica (GUI) para el Sistema Hotel MSA.
Ejecutar con: pytest tests/test_gui_robot.py -v -s

Incluye:
- Escritura lenta (letra por letra) para visualizar el ingreso de datos.
- Manejo automático de messageboxes mediante el fixture mock_messagebox.
- Pausas visuales entre acciones (1-2.5 segundos para observar ventanas).
- Pruebas para todas las opciones del panel: Dashboard, Registrar Huésped,
  Habitaciones, Check-In/Check-Out, Historial, Reportes, Acerca de, Salir.
- Las ventanas de Habitaciones, Historial, Reportes y Acerca de permanecen visibles al menos 4 segundos.
"""

import pytest
import customtkinter as ctk
import time
from models.huesped import Huesped


# ====================== FUNCIÓN AUXILIAR ======================

def slow_type(entry, text, delay=0.12):
    """
    Escribe texto letra por letra en un CTkEntry, con pausa visual.
    Útil para que se vea cómo se ingresan los datos durante la prueba.
    """
    entry.delete(0, "end")
    entry.focus_set()
    for char in text:
        entry.insert("end", char)
        entry.update()  # Forzar actualización visual
        time.sleep(delay)


# ====================== CLASE DE PRUEBAS ======================

@pytest.mark.functional
class TestGUIRobot:

    # ------------------------------------------------------------
    # Prueba del Dashboard (implícita al abrir la ventana)
    # ------------------------------------------------------------
    def test_abrir_ventana_principal(self, app, mock_messagebox):
        """Verifica que la ventana principal se abre y muestra el Dashboard."""
        print("\n=== Verificando ventana principal ===")
        assert app.root.winfo_exists()
        # El dashboard tiene un título "Dashboard - Bienvenido"
        dashboard_label = app.main_area.winfo_children()[0]
        assert "Dashboard" in dashboard_label.cget("text")
        print("✅ Ventana principal y Dashboard OK")

    # ------------------------------------------------------------
    # Prueba de Registrar Huésped (escritura lenta)
    # ------------------------------------------------------------
    def test_registrar_huesped_desde_ui(self, app, service, mock_messagebox):
        """
        Prueba el flujo de registro de un huésped desde la interfaz.
        Se abre la ventana, se escriben los datos lentamente y se guarda.
        """
        print("\n=== Iniciando prueba de registro de huésped (cámara lenta) ===")

        # 1. Buscar y hacer clic en botón "Registrar Huésped"
        registrar_btn = None
        for child in app.root.winfo_children():
            if isinstance(child, ctk.CTkFrame):
                for btn in child.winfo_children():
                    if isinstance(btn, ctk.CTkButton) and "Registrar" in btn.cget("text"):
                        registrar_btn = btn
                        break
        assert registrar_btn is not None, "Botón 'Registrar Huésped' no encontrado"
        print("✅ Botón 'Registrar Huésped' encontrado. Haciendo clic...")
        registrar_btn.invoke()
        app.root.update()
        time.sleep(0.8)

        # 2. Obtener la ventana emergente de registro
        registrar_win = None
        for w in app.root.winfo_children():
            if isinstance(w, ctk.CTkToplevel) and ("Registrar" in w.title() or hasattr(w, 'entries')):
                registrar_win = w
                break
        if registrar_win is None:
            def find_toplevel(w):
                nonlocal registrar_win
                if isinstance(w, ctk.CTkToplevel) and registrar_win is None:
                    registrar_win = w
                for child in w.winfo_children():
                    find_toplevel(child)
            find_toplevel(app.root)

        assert registrar_win is not None, "Ventana de registro no se abrió"
        print("✅ Ventana de registro abierta")

        # 3. Localizar los campos de entrada
        if hasattr(registrar_win, 'entries'):
            entries_dict = registrar_win.entries
            print("📝 Usando diccionario de entries")
            slow_type(entries_dict["Nombre"], "Robot", delay=0.1)
            slow_type(entries_dict["Apellido"], "Test", delay=0.1)
            slow_type(entries_dict["Documento"], "999888777", delay=0.1)
            slow_type(entries_dict["Teléfono"], "123456789", delay=0.1)
            slow_type(entries_dict["Correo"], "robot@test.com", delay=0.1)
            slow_type(entries_dict["Nacionalidad"], "Prueba", delay=0.1)
        else:
            entries = []
            def collect_entries(w):
                if isinstance(w, ctk.CTkEntry):
                    entries.append(w)
                for child in w.winfo_children():
                    collect_entries(child)
            collect_entries(registrar_win)
            if len(entries) >= 6:
                print("📝 Usando búsqueda por orden (primeros 6 entries)")
                slow_type(entries[0], "Robot", delay=0.1)
                slow_type(entries[1], "Test", delay=0.1)
                slow_type(entries[2], "999888777", delay=0.1)
                slow_type(entries[3], "123456789", delay=0.1)
                slow_type(entries[4], "robot@test.com", delay=0.1)
                slow_type(entries[5], "Prueba", delay=0.1)
            else:
                raise AssertionError(f"No hay suficientes campos de entrada: {len(entries)}")

        app.root.update()
        time.sleep(0.5)

        # 4. Buscar y hacer clic en botón "Guardar"
        guardar_btn = None
        for child in registrar_win.winfo_children():
            if isinstance(child, ctk.CTkButton) and ("Guardar" in child.cget("text") or "Guardar Huésped" in child.cget("text")):
                guardar_btn = child
                break
        if guardar_btn is None:
            def find_guardar(w):
                nonlocal guardar_btn
                if isinstance(w, ctk.CTkButton) and ("Guardar" in w.cget("text") or "Guardar Huésped" in w.cget("text")):
                    guardar_btn = w
                for child in w.winfo_children():
                    find_guardar(child)
            find_guardar(registrar_win)

        if guardar_btn is None and hasattr(registrar_win, 'registrar'):
            print("⚠️ Botón Guardar no encontrado, usando método registrar()")
            registrar_win.registrar()
        else:
            assert guardar_btn is not None, "Botón Guardar no encontrado"
            print("✅ Botón Guardar encontrado. Haciendo clic...")
            guardar_btn.invoke()

        app.root.update()
        time.sleep(1.0)

        # 5. Verificar que el huésped se guardó
        huespedes = service.obtener_huespedes_recientes()
        encontrado = any(h[3] == "999888777" for h in huespedes)
        if encontrado:
            print("✅ Huésped registrado correctamente en la base de datos")
        else:
            print("❌ No se encontró el huésped en la base de datos")
            print("Huéspedes recientes:", huespedes)
        assert encontrado, "El huésped no fue registrado"

        if registrar_win.winfo_exists():
            registrar_win.destroy()
        app.root.update()
        print("=== Prueba de registro completada ===\n")

    # ------------------------------------------------------------
    # Prueba de flujo completo Check-In / Check-Out (MUY LENTO)
    # ------------------------------------------------------------
    def test_flujo_completo_checkin_checkout(self, app, service, mock_messagebox):
        """
        Prueba de flujo completo: registrar huésped → check-in → check-out.
        Con escritura MUY LENTA y pausas largas para observar cada paso.
        """
        print("\n=== Iniciando prueba de flujo completo (check-in / check-out) ===")

        # Registrar huésped (directamente al servicio para simplificar)
        huesped = Huesped("Flujo", "Completo", "555666777", "111222333", "flujo@test.com", "Testlandia")
        service.registrar_huesped(huesped)
        id_huesped = huesped.id_huesped
        print(f"✅ Huésped registrado (ID: {id_huesped})")
        time.sleep(1)   # Pausa extra para leer

        # Abrir Check-In
        checkin_btn = None
        for child in app.root.winfo_children():
            if isinstance(child, ctk.CTkFrame):
                for btn in child.winfo_children():
                    if isinstance(btn, ctk.CTkButton) and "Check-In" in btn.cget("text"):
                        checkin_btn = btn
                        break
        assert checkin_btn is not None
        print("✅ Botón Check-In encontrado. Abriendo ventana...")
        checkin_btn.invoke()
        app.root.update()
        time.sleep(1.5)   # Más tiempo para ver la ventana abrir

        checkin_win = None
        for w in app.root.winfo_children():
            if isinstance(w, ctk.CTkToplevel) and ("Check-In" in w.title() or "Reservar" in w.title()):
                checkin_win = w
                break
        if checkin_win is None:
            def find_checkin(w):
                nonlocal checkin_win
                if isinstance(w, ctk.CTkToplevel) and checkin_win is None:
                    checkin_win = w
                for child in w.winfo_children():
                    find_checkin(child)
            find_checkin(app.root)
        assert checkin_win is not None, "Ventana de Check-In no abierta"
        print("✅ Ventana de Check-In abierta")

        # Buscar campo ID y botón Buscar
        id_entry = None
        buscar_btn = None
        def find_widgets(w):
            nonlocal id_entry, buscar_btn
            if isinstance(w, ctk.CTkEntry) and id_entry is None:
                id_entry = w
            if isinstance(w, ctk.CTkButton) and "Buscar" in w.cget("text") and buscar_btn is None:
                buscar_btn = w
            for child in w.winfo_children():
                find_widgets(child)
        find_widgets(checkin_win)
        assert id_entry is not None
        assert buscar_btn is not None

        # Escritura MUY LENTA del ID (delay 0.2 segundos por letra)
        print("✍️ Escribiendo ID del huésped letra por letra (muy lento)...")
        slow_type(id_entry, id_huesped, delay=0.2)
        app.root.update()
        time.sleep(1)   # Pausa antes de buscar
        print("🔍 Haciendo clic en Buscar...")
        buscar_btn.invoke()
        app.root.update()
        time.sleep(2)   # Pausa larga para ver los resultados de búsqueda

        # Seleccionar primera habitación disponible
        lista_frame = None
        for child in checkin_win.winfo_children():
            if isinstance(child, ctk.CTkScrollableFrame):
                lista_frame = child
                break
        if lista_frame is None:
            def find_scroll(w):
                nonlocal lista_frame
                if isinstance(w, ctk.CTkScrollableFrame):
                    lista_frame = w
                for child in w.winfo_children():
                    find_scroll(child)
            find_scroll(checkin_win)
        assert lista_frame is not None
        botones_hab = [c for c in lista_frame.winfo_children() if isinstance(c, ctk.CTkButton)]
        assert len(botones_hab) > 0
        print(f"🛏️ Seleccionando habitación: {botones_hab[0].cget('text')}")
        botones_hab[0].invoke()
        app.root.update()
        time.sleep(1.5)   # Pausa para ver la selección

        # Confirmar reserva
        confirmar_btn = None
        for child in checkin_win.winfo_children():
            if isinstance(child, ctk.CTkButton) and "Confirmar" in child.cget("text"):
                confirmar_btn = child
                break
        if confirmar_btn is None:
            def find_confirm(w):
                nonlocal confirmar_btn
                if isinstance(w, ctk.CTkButton) and "Confirmar" in w.cget("text"):
                    confirmar_btn = w
                for child in w.winfo_children():
                    find_confirm(child)
            find_confirm(checkin_win)
        assert confirmar_btn is not None
        print("✅ Confirmando reserva...")
        confirmar_btn.invoke()
        app.root.update()
        time.sleep(2.5)   # Pausa larga para ver el mensaje de éxito

        if checkin_win.winfo_exists():
            checkin_win.destroy()
        app.root.update()

        # Verificar ocupación
        habitaciones = service.obtener_habitaciones()
        ocupadas = [h for h in habitaciones if not h.disponible]
        assert len(ocupadas) == 1
        num_hab = ocupadas[0].numero
        print(f"✅ Check-In exitoso. Habitación {num_hab} ocupada.")
        time.sleep(1)

        # Check-Out
        checkout_btn = None
        for child in app.root.winfo_children():
            if isinstance(child, ctk.CTkFrame):
                for btn in child.winfo_children():
                    if isinstance(btn, ctk.CTkButton) and "Check-Out" in btn.cget("text"):
                        checkout_btn = btn
                        break
        assert checkout_btn is not None
        print("🚪 Abriendo ventana de Check-Out...")
        checkout_btn.invoke()
        app.root.update()
        time.sleep(1.5)

        checkout_win = None
        for w in app.root.winfo_children():
            if isinstance(w, ctk.CTkToplevel) and "Check-Out" in w.title():
                checkout_win = w
                break
        if checkout_win is None:
            def find_checkout(w):
                nonlocal checkout_win
                if isinstance(w, ctk.CTkToplevel) and checkout_win is None:
                    checkout_win = w
                for child in w.winfo_children():
                    find_checkout(child)
            find_checkout(app.root)
        assert checkout_win is not None

        hab_entry = None
        realizar_btn = None
        def find_checkout_widgets(w):
            nonlocal hab_entry, realizar_btn
            if isinstance(w, ctk.CTkEntry) and hab_entry is None:
                hab_entry = w
            if isinstance(w, ctk.CTkButton) and "Realizar" in w.cget("text") and realizar_btn is None:
                realizar_btn = w
            for child in w.winfo_children():
                find_checkout_widgets(child)
        find_checkout_widgets(checkout_win)
        assert hab_entry is not None
        assert realizar_btn is not None

        # Escritura lenta del número de habitación
        print(f"✍️ Escribiendo número de habitación {num_hab} lentamente...")
        slow_type(hab_entry, str(num_hab), delay=0.2)
        app.root.update()
        time.sleep(1)
        print("💵 Realizando Check-Out...")
        realizar_btn.invoke()
        app.root.update()
        time.sleep(2)   # Pausa para ver la factura

        # Verificar disponibilidad
        habitaciones = service.obtener_habitaciones()
        for h in habitaciones:
            if h.numero == num_hab:
                assert h.disponible is True
                print(f"✅ Check-Out exitoso. Habitación {num_hab} ahora está disponible.")
                break

        if checkout_win.winfo_exists():
            checkout_win.destroy()
        app.root.update()
        print("=== Prueba de flujo completo finalizada ===\n")

    # ------------------------------------------------------------
    # Prueba de Habitaciones (con pausa larga y verificación, visible 4 segundos)
    # ------------------------------------------------------------
    def test_abrir_habitaciones(self, app, service, mock_messagebox):
        """Prueba que la ventana de Habitaciones se abre y muestra las 3 habitaciones."""
        print("\n=== Probando ventana de Habitaciones ===")
        hab_btn = None
        for child in app.root.winfo_children():
            if isinstance(child, ctk.CTkFrame):
                for btn in child.winfo_children():
                    if isinstance(btn, ctk.CTkButton) and "Habitaciones" in btn.cget("text"):
                        hab_btn = btn
                        break
        assert hab_btn is not None
        print("✅ Botón 'Habitaciones' encontrado. Haciendo clic...")
        hab_btn.invoke()
        app.root.update()
        time.sleep(2.0)  # Pausa para que la ventana se abra completamente

        hab_win = None
        for w in app.root.winfo_children():
            if isinstance(w, ctk.CTkToplevel) and "Habitaciones" in w.title():
                hab_win = w
                break
        assert hab_win is not None, "No se abrió la ventana de Habitaciones"
        print("✅ Ventana de Habitaciones abierta (visible por 4 segundos)")

        # Verificar que contiene números de habitación 101, 102, 103
        found_numbers = []
        def find_room_number(w):
            if isinstance(w, ctk.CTkLabel):
                text = w.cget("text")
                if text in ["101", "102", "103"]:
                    found_numbers.append(text)
            for child in w.winfo_children():
                find_room_number(child)
        find_room_number(hab_win)
        assert len(found_numbers) >= 3, f"No se encontraron las habitaciones 101,102,103. Encontrados: {found_numbers}"
        print("✅ Contenido verificado: habitaciones 101, 102, 103 presentes")

        # Mantener la ventana abierta 4 segundos para observación
        time.sleep(4.0)
        hab_win.destroy()
        app.root.update()
        print("✅ Ventana de Habitaciones cerrada")

    # ------------------------------------------------------------
    # Prueba de Historial (con pausa y verificación, visible 4 segundos)
    # ------------------------------------------------------------
    def test_abrir_historial(self, app, service, mock_messagebox):
        """Prueba que la ventana de Historial se abre y muestra al menos un mensaje."""
        print("\n=== Probando ventana de Historial ===")
        hist_btn = None
        for child in app.root.winfo_children():
            if isinstance(child, ctk.CTkFrame):
                for btn in child.winfo_children():
                    if isinstance(btn, ctk.CTkButton) and "Historial" in btn.cget("text"):
                        hist_btn = btn
                        break
        assert hist_btn is not None
        print("✅ Botón 'Historial' encontrado. Haciendo clic...")
        hist_btn.invoke()
        app.root.update()
        time.sleep(2.0)

        hist_win = None
        for w in app.root.winfo_children():
            if isinstance(w, ctk.CTkToplevel) and "Historial" in w.title():
                hist_win = w
                break
        assert hist_win is not None, "No se abrió la ventana de Historial"
        print("✅ Ventana de Historial abierta (visible por 4 segundos)")

        # Verificar que hay texto (puede ser "No hay registros" o datos)
        has_text = False
        def find_text(w):
            nonlocal has_text
            if isinstance(w, ctk.CTkLabel) and w.cget("text") and len(w.cget("text")) > 5:
                has_text = True
            for child in w.winfo_children():
                find_text(child)
        find_text(hist_win)
        assert has_text, "La ventana de Historial parece vacía (sin etiquetas de texto)"
        print("✅ Contenido verificado: existe información en la ventana")

        # Mantener la ventana abierta 4 segundos
        time.sleep(4.0)
        hist_win.destroy()
        app.root.update()
        print("✅ Ventana de Historial cerrada")

    # ------------------------------------------------------------
    # Prueba de Reportes (con pausa y verificación de porcentaje, visible 4 segundos)
    # ------------------------------------------------------------
    def test_abrir_reportes(self, app, service, mock_messagebox):
        """Prueba que la ventana de Reportes se abre y muestra el porcentaje de ocupación."""
        print("\n=== Probando ventana de Reportes ===")
        rep_btn = None
        for child in app.root.winfo_children():
            if isinstance(child, ctk.CTkFrame):
                for btn in child.winfo_children():
                    if isinstance(btn, ctk.CTkButton) and "Reportes" in btn.cget("text"):
                        rep_btn = btn
                        break
        assert rep_btn is not None
        print("✅ Botón 'Reportes' encontrado. Haciendo clic...")
        rep_btn.invoke()
        app.root.update()
        time.sleep(2.0)

        rep_win = None
        for w in app.root.winfo_children():
            if isinstance(w, ctk.CTkToplevel) and "Reportes" in w.title():
                rep_win = w
                break
        assert rep_win is not None, "No se abrió la ventana de Reportes"
        print("✅ Ventana de Reportes abierta (visible por 4 segundos)")

        # Verificar que contiene información de ocupación (porcentaje o palabra "ocupación")
        found_ocupacion = False
        def find_ocupacion(w):
            nonlocal found_ocupacion
            if isinstance(w, ctk.CTkLabel):
                text = w.cget("text").lower()
                if "ocupación" in text or "%" in text:
                    found_ocupacion = True
            for child in w.winfo_children():
                find_ocupacion(child)
        find_ocupacion(rep_win)
        assert found_ocupacion, "No se encontró información de ocupación en Reportes"
        print("✅ Contenido verificado: se muestra información de ocupación")

        # Mantener la ventana abierta 4 segundos
        time.sleep(4.0)
        rep_win.destroy()
        app.root.update()
        print("✅ Ventana de Reportes cerrada")

    # ------------------------------------------------------------
    # Prueba de Acerca de (con pausa y verificación de texto, visible 4 segundos)
    # ------------------------------------------------------------
    def test_acerca_de(self, app, service, mock_messagebox):
        """Prueba que la ventana 'Acerca de' se abre y contiene texto del hotel."""
        print("\n=== Probando ventana Acerca de ===")
        acerca_btn = None
        for child in app.root.winfo_children():
            if isinstance(child, ctk.CTkFrame):
                for btn in child.winfo_children():
                    if isinstance(btn, ctk.CTkButton) and "Acerca de" in btn.cget("text"):
                        acerca_btn = btn
                        break
        assert acerca_btn is not None
        print("✅ Botón 'Acerca de' encontrado. Haciendo clic...")
        acerca_btn.invoke()
        app.root.update()
        time.sleep(2.0)

        acerca_win = None
        for w in app.root.winfo_children():
            if isinstance(w, ctk.CTkToplevel) and ("Acerca de" in w.title() or "Acerca" in w.title()):
                acerca_win = w
                break
        assert acerca_win is not None, "No se abrió la ventana Acerca de"
        print("✅ Ventana Acerca de abierta (visible por 4 segundos)")

        # Verificar que contiene "Hotel" o "MSA"
        found = False
        def find_text(w):
            nonlocal found
            if isinstance(w, ctk.CTkLabel):
                text = w.cget("text")
                if "Hotel" in text or "MSA" in text:
                    found = True
            for child in w.winfo_children():
                find_text(child)
        find_text(acerca_win)
        assert found, "No se encontró el texto esperado ('Hotel' o 'MSA') en Acerca de"
        print("✅ Contenido verificado: texto del hotel presente")

        # Buscar botón "Cerrar" y hacer clic (si existe)
        close_btn = None
        for child in acerca_win.winfo_children():
            if isinstance(child, ctk.CTkButton) and "Cerrar" in child.cget("text"):
                close_btn = child
                break
        if close_btn:
            print("🔘 Haciendo clic en botón Cerrar...")
            # Esperar unos segundos antes de cerrar para que se vea
            time.sleep(4.0)
            close_btn.invoke()
        else:
            print("⚠️ No se encontró botón Cerrar, se destruirá la ventana manualmente después de 4 segundos")
            time.sleep(4.0)
            acerca_win.destroy()
        app.root.update()
        time.sleep(0.5)
        print("✅ Ventana Acerca de cerrada")

    # ------------------------------------------------------------
    # Prueba de Salir (simplificada: solo verificar existencia)
    # ------------------------------------------------------------
    def test_salir(self, app, service, mock_messagebox):
        """Prueba que el botón Salir existe (sin cerrar la app para no afectar otras pruebas)."""
        print("\n=== Probando botón Salir ===")
        salir_btn = None
        for child in app.root.winfo_children():
            if isinstance(child, ctk.CTkFrame):
                for btn in child.winfo_children():
                    if isinstance(btn, ctk.CTkButton) and "Salir" in btn.cget("text"):
                        salir_btn = btn
                        break
        assert salir_btn is not None, "Botón Salir no encontrado"
        print("✅ Botón Salir encontrado (no se invoca para no cerrar la aplicación)")
        # No invocamos el botón para evitar conflictos con el fixture.
        # La correcta finalización de la app la maneja el fixture 'app' al destruir la ventana.
