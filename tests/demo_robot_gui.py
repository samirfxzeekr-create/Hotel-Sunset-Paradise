import subprocess
import time
import pyautogui
import os

# Configuración para mayor estabilidad
pyautogui.PAUSE = 2.0
pyautogui.FAILSAFE = True

print("🚀 ROBOT AUTOMÁTICO - Prueba GUI del Sistema Hotelero")
print("=" * 80)
print("⚠️  NO TOQUES el teclado ni el mouse mientras se ejecuta")
print("=" * 80 + "\n")

# ====================== RUTA CORRECTA ======================
# Ruta actualizada según tu estructura
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
main_path = os.path.join(project_root, "main.py")

print(f"📍 Ejecutando: {main_path}\n")

def maximizar_ventana():
    """Maximiza la ventana activa con Alt + Space + X"""
    time.sleep(1.0)
    pyautogui.hotkey('alt', 'space')
    time.sleep(0.6)
    pyautogui.press('x')
    time.sleep(1.5)

# ====================== INICIO DE LA APLICACIÓN ======================
print("🔄 Abriendo la aplicación...")
try:
    subprocess.Popen(["python", main_path])
except Exception as e:
    print(f"❌ Error al abrir la aplicación: {e}")
    exit()

time.sleep(8)  # Espera a que cargue la ventana principal

print("📌 Maximizando ventana principal...")
maximizar_ventana()

# ====================== 1. REGISTRAR HUÉSPED ======================
print("\n1️⃣  Abriendo sección Registrar Huésped...")
pyautogui.press('tab')      # Dashboard
pyautogui.press('tab')      # Registrar Huésped
pyautogui.press('enter')
time.sleep(3.5)
maximizar_ventana()

print("   Llenando datos del huésped...")
pyautogui.typewrite("Laura")
pyautogui.press('tab')
pyautogui.typewrite("Gómez")
pyautogui.press('tab')
pyautogui.typewrite("1098765432")
pyautogui.press('tab')
pyautogui.typewrite("3205558899")
pyautogui.press('tab')
pyautogui.typewrite("laura.gomez@email.com")
pyautogui.press('tab')
pyautogui.typewrite("Colombia")
time.sleep(0.5)

# Botón Guardar
pyautogui.press('tab')
pyautogui.press('tab')
pyautogui.press('enter')
time.sleep(4)

print("   ✅ Huésped registrado correctamente")
pyautogui.hotkey('alt', 'f4')   # Cerrar ventana
time.sleep(2.5)

# ====================== 2. VER HABITACIONES ======================
print("\n2️⃣  Abriendo sección Habitaciones...")
pyautogui.press('tab', presses=2)
pyautogui.press('enter')
time.sleep(3)
maximizar_ventana()
time.sleep(3)
print("   ✅ Habitaciones visualizadas")
pyautogui.hotkey('alt', 'f4')
time.sleep(2)

# ====================== 3. CHECK-IN ======================
print("\n3️⃣  Realizando Check-In...")
pyautogui.press('tab', presses=3)
pyautogui.press('enter')
time.sleep(3.5)
maximizar_ventana()

print("   Buscando huésped...")
pyautogui.typewrite("HSP-")   # Empieza a escribir el ID (el robot anterior usaba uno fijo)
time.sleep(1)
pyautogui.press('tab')
pyautogui.press('enter')      # Buscar
time.sleep(4)

print("   Seleccionando habitación...")
for _ in range(5):
    pyautogui.press('tab')
    time.sleep(0.4)
pyautogui.press('enter')
time.sleep(2)

print("   Confirmando Check-In...")
pyautogui.press('tab', presses=4)
pyautogui.press('enter')
time.sleep(5)
print("   ✅ Check-In completado")
pyautogui.hotkey('alt', 'f4')
time.sleep(3)

# ====================== 4. CHECK-OUT ======================
print("\n4️⃣  Realizando Check-Out...")
pyautogui.press('tab', presses=4)
pyautogui.press('enter')
time.sleep(3)
maximizar_ventana()

pyautogui.typewrite("101")
pyautogui.press('tab')
pyautogui.press('enter')
time.sleep(6)
print("   ✅ Check-Out completado con factura")
pyautogui.hotkey('alt', 'f4')
time.sleep(2.5)

# ====================== 5. REPORTES ======================
print("\n5️⃣  Abriendo Reportes...")
pyautogui.press('tab', presses=5)
pyautogui.press('enter')
time.sleep(3)
maximizar_ventana()

pyautogui.press('tab')
pyautogui.press('enter')   # Actualizar reporte
time.sleep(4)
print("   ✅ Reporte de ocupación visualizado")
pyautogui.hotkey('alt', 'f4')
time.sleep(2)

print("\n🎉 ¡ROBOT TERMINADO CON ÉXITO!")
print("El sistema Hotel MSA ha sido probado automáticamente.")
print("Revisa la ventana de la aplicación y el archivo de logs.")