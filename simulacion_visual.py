"""
Ejecuta todo el proyecto y muestra los resultados en una ventana animada.
Guardar este archivo en la carpeta Proyecto_Aulas.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent

PASOS = [
    ("Generando datos", "Python", "generar_datos.py"),
    ("Analizando datos", "Python", "analisis.py"),
    ("Simulacion Monte Carlo", "simulacion", "simulacion_monte_carlo.py"),
    ("Generando reporte PDF", "automatizacion", "generar_reporte.py"),
]


def ejecutar(carpeta, archivo):
    entorno = dict(os.environ, MPLBACKEND="Agg", PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, archivo], cwd=BASE / carpeta, env=entorno,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout)
    if r.returncode != 0:
        print(r.stderr)
        sys.exit(f"ERROR en {archivo}")
    return r.stdout


def buscar(patron, texto):
    m = re.search(patron, texto)
    if not m:
        sys.exit("No se encontro un resultado de la simulacion: " + patron)
    return float(m.group(1))


# 1. Ejecutar todo el proyecto
salidas = {}
for i, (titulo, carpeta, archivo) in enumerate(PASOS, 1):
    print(f"\n[{i}/{len(PASOS)}] {titulo}...", flush=True)
    salidas[archivo] = ejecutar(carpeta, archivo)

# 2. Leer los resultados reales de la simulacion
s = salidas["simulacion_monte_carlo.py"]
actual = buscar(r"ESCENARIO ACTUAL\s*:\s*S/\s*([\d.]+)", s)
sensor = buscar(r"CON SENSOR\s*:\s*S/\s*([\d.]+)", s)
ahorro = buscar(r"Ahorro promedio mensual\s*:\s*S/\s*([\d.]+)", s)
porcentaje = buscar(r"Porcentaje de ahorro\s*:\s*([\d.]+)", s)
anual = buscar(r"1 anio\s*:\s*S/\s*([\d.]+)", s)

# 3. Mostrar la ventana animada
fig = plt.figure("Proyecto Integrador", figsize=(11, 6.5))


def abierta():
    return plt.fignum_exists(fig.number)


# Pantalla 1: comparacion de costos
for paso in range(1, 61):
    if not abierta():
        break
    f = paso / 60
    fig.clear()
    ax = fig.add_subplot()
    barras = ax.bar(["Actual", "Con sensor"], [actual * f, sensor * f],
                    color=["#D9534F", "#1D9E75"])
    ax.bar_label(barras, labels=[f"S/ {actual * f:.2f}", f"S/ {sensor * f:.2f}"], fontsize=14)
    ax.set_ylim(0, actual * 1.2)
    ax.set_ylabel("Costo mensual promedio (S/)")
    ax.set_title("Simulacion Monte Carlo: costo actual vs. con sensor", fontsize=16)
    plt.pause(0.05)
if abierta():
    plt.pause(4)

# Pantalla 2: graficos del analisis
for imagen in sorted((BASE / "Python").glob("grafico_*.png")):
    if not abierta():
        break
    fig.clear()
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(plt.imread(imagen))
    ax.axis("off")
    plt.pause(5)

# Pantalla 3: resumen final
if abierta():
    fig.clear()
    fig.text(0.5, 0.80, "RESULTADO DEL PROYECTO", ha="center", fontsize=22, weight="bold")
    fig.text(0.5, 0.58, f"Ahorro mensual: S/ {ahorro:.2f}", ha="center", fontsize=30, color="#1D9E75")
    fig.text(0.5, 0.42, f"Porcentaje de ahorro: {porcentaje:.1f} %", ha="center", fontsize=22)
    fig.text(0.5, 0.28, f"Ahorro proyectado a 1 anio: S/ {anual:.2f}", ha="center", fontsize=22)
    plt.show()

# 4. Abrir el plano y el reporte (solo en Windows)
for pdf in [BASE / "cad" / "plano_tecnico.pdf", BASE / "automatizacion" / "reporte_final.pdf"]:
    if pdf.exists() and hasattr(os, "startfile"):
        os.startfile(pdf)
