"""
Unidad IV - Automatizacion
Proyecto: Optimizacion del uso de proyectores/aires acondicionados en aulas

Este script automatiza la generacion del reporte final: lee los resultados
que ya produjeron los scripts de Python (Unidad I) y de simulacion
(Unidad III), y los combina automaticamente en un solo PDF listo para
entregar o compartir, sin necesidad de copiar y pegar nada a mano.

Se debe ejecutar DESPUES de haber corrido:
  - python/analisis.py            (genera python/resumen_analisis.txt)
  - simulacion/simulacion_monte_carlo.py  (genera simulacion/resumen_simulacion.txt)
"""

import os
from datetime import datetime
from fpdf import FPDF

# ---------------------------------------------------------
# Rutas de los archivos de entrada (ajusta si tu estructura es distinta)
# ---------------------------------------------------------
RUTA_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESUMEN_ANALISIS = os.path.join(RUTA_BASE, "python", "resumen_analisis.txt")
RESUMEN_SIMULACION = os.path.join(RUTA_BASE, "simulacion", "resumen_simulacion.txt")
GRAFICOS_DIR = os.path.join(RUTA_BASE, "python")

SALIDA_PDF = os.path.join(os.path.dirname(os.path.abspath(__file__)), "reporte_final.pdf")


def leer_archivo(ruta):
    if not os.path.exists(ruta):
        return f"[No se encontro el archivo: {ruta}]\nEjecuta primero el script correspondiente."
    with open(ruta, "r", encoding="utf-8") as f:
        return f.read()


def limpiar_texto(texto):
    """fpdf basico no soporta todos los caracteres especiales; se reemplazan los problematicos."""
    reemplazos = {
        "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u",
        "Á": "A", "É": "E", "Í": "I", "Ó": "O", "Ú": "U",
        "ñ": "n", "Ñ": "N",
    }
    for original, nuevo in reemplazos.items():
        texto = texto.replace(original, nuevo)
    return texto


# ---------------------------------------------------------
# Construir el PDF
# ---------------------------------------------------------
pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

# Portada / encabezado
pdf.set_font("Helvetica", "B", 16)
pdf.cell(0, 10, "Reporte automatizado del proyecto integrador", ln=True, align="C")
pdf.set_font("Helvetica", "", 11)
pdf.cell(0, 8, "Optimizacion del uso de proyectores/aires acondicionados en aulas", ln=True, align="C")
pdf.cell(0, 8, f"Generado automaticamente el {datetime.now().strftime('%d/%m/%Y %H:%M')}", ln=True, align="C")
pdf.ln(8)

# Seccion 1: Analisis de datos (Unidad I)
pdf.set_font("Helvetica", "B", 13)
pdf.cell(0, 10, "1. Analisis de datos (Python)", ln=True)
pdf.set_font("Helvetica", "", 10)
texto_analisis = limpiar_texto(leer_archivo(RESUMEN_ANALISIS))
pdf.multi_cell(0, 6, texto_analisis)
pdf.ln(4)

# Seccion 2: Simulacion Monte Carlo (Unidad III)
pdf.set_font("Helvetica", "B", 13)
pdf.cell(0, 10, "2. Simulacion Monte Carlo", ln=True)
pdf.set_font("Helvetica", "", 10)
texto_simulacion = limpiar_texto(leer_archivo(RESUMEN_SIMULACION))
pdf.multi_cell(0, 6, texto_simulacion)
pdf.ln(4)

# Seccion 3: Graficos (si existen)
graficos = [
    "grafico_desperdicio_por_aula.png",
    "grafico_desperdicio_por_dia.png",
    "grafico_distribucion_desperdicio.png",
]
graficos_existentes = [g for g in graficos if os.path.exists(os.path.join(GRAFICOS_DIR, g))]

if graficos_existentes:
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 10, "3. Graficos del analisis exploratorio", ln=True)
    for g in graficos_existentes:
        pdf.image(os.path.join(GRAFICOS_DIR, g), w=170)
        pdf.ln(4)

# Seccion 4: Conclusion / recomendacion
pdf.add_page()
pdf.set_font("Helvetica", "B", 13)
pdf.cell(0, 10, "4. Conclusion y recomendacion", ln=True)
pdf.set_font("Helvetica", "", 10)
conclusion = limpiar_texto(
    "Con base en el analisis de datos y la simulacion Monte Carlo, se concluye que "
    "instalar un sensor de presencia que apague automaticamente los equipos (proyector "
    "o aire acondicionado) tras un breve periodo de inactividad reduciria el gasto "
    "energetico de forma significativa en las aulas evaluadas. El diseno fisico del "
    "soporte del sensor (modelado en CAD) acompana esta propuesta como una solucion "
    "instalable en la infraestructura actual de las aulas. A futuro, esta solucion "
    "podria integrarse con sensores IoT conectados a una plataforma de monitoreo en "
    "tiempo real, ampliando el alcance de la automatizacion."
)
pdf.multi_cell(0, 6, conclusion)

pdf.output(SALIDA_PDF)
print(f"Reporte generado automaticamente en: {SALIDA_PDF}")
