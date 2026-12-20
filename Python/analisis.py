"""
Unidad I - Analisis exploratorio de datos
Proyecto: Optimizacion del uso de proyectores/aires acondicionados en aulas

Lee el CSV generado por generar_datos.py, calcula metricas clave de
desperdicio energetico y genera graficos para el informe.
"""

import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. Cargar datos
# ---------------------------------------------------------
df = pd.read_csv("datos_uso_aulas.csv")

print("=== Vista general de los datos ===")
print(df.head())
print(f"\nTotal de registros: {len(df)}")

# ---------------------------------------------------------
# 2. Metricas clave
# ---------------------------------------------------------
DIAS_HABILES = df["fecha"].nunique()

promedio_general = df["minutos_desperdicio"].mean()
total_horas_desperdiciadas = df["minutos_desperdicio"].sum() / 60

print(f"\nDias habiles analizados: {DIAS_HABILES}")
print(f"Promedio de minutos desperdiciados por clase: {promedio_general:.1f} min")
print(f"Total de horas desperdiciadas en el periodo: {total_horas_desperdiciadas:.1f} horas")

# Desperdicio promedio por aula
desperdicio_por_aula = (
    df.groupby("aula")["minutos_desperdicio"]
    .mean()
    .sort_values(ascending=False)
)
print("\n=== Desperdicio promedio por aula (minutos) ===")
print(desperdicio_por_aula.round(1))

# Desperdicio promedio por dia de la semana
orden_dias = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
nombres_es = {"Monday": "Lunes", "Tuesday": "Martes", "Wednesday": "Miercoles",
              "Thursday": "Jueves", "Friday": "Viernes"}
desperdicio_por_dia = (
    df.groupby("dia_semana")["minutos_desperdicio"]
    .mean()
    .reindex(orden_dias)
)
desperdicio_por_dia.index = [nombres_es[d] for d in desperdicio_por_dia.index]
print("\n=== Desperdicio promedio por dia de la semana (minutos) ===")
print(desperdicio_por_dia.round(1))

# ---------------------------------------------------------
# 3. Estimacion de costo economico
# ---------------------------------------------------------
# Supuesto: un aire acondicionado + proyector consumen en promedio 2.0 kWh
# Tarifa electrica referencial en Peru: ~S/ 0.70 por kWh
CONSUMO_KWH = 2.0
TARIFA_SOLES_KWH = 0.70

costo_total_periodo = (total_horas_desperdiciadas * CONSUMO_KWH) * TARIFA_SOLES_KWH
costo_diario_promedio = costo_total_periodo / DIAS_HABILES
costo_mensual_estimado = costo_diario_promedio * 22  # ~22 dias habiles al mes

print(f"\n=== Estimacion economica (supuesto: {CONSUMO_KWH} kWh por equipo, S/ {TARIFA_SOLES_KWH}/kWh) ===")
print(f"Costo desperdiciado en el periodo analizado ({DIAS_HABILES} dias): S/ {costo_total_periodo:.2f}")
print(f"Costo promedio diario: S/ {costo_diario_promedio:.2f}")
print(f"Costo mensual estimado (22 dias habiles): S/ {costo_mensual_estimado:.2f}")

# Guardar un resumen en texto para el informe / para el reporte automatizado
with open("resumen_analisis.txt", "w", encoding="utf-8") as f:
    f.write("RESUMEN DEL ANALISIS - USO DE PROYECTORES/AIRES EN AULAS\n")
    f.write("=" * 55 + "\n\n")
    f.write(f"Dias habiles analizados: {DIAS_HABILES}\n")
    f.write(f"Total de registros (clases): {len(df)}\n")
    f.write(f"Promedio de minutos desperdiciados por clase: {promedio_general:.1f} min\n")
    f.write(f"Total de horas desperdiciadas en el periodo: {total_horas_desperdiciadas:.1f} horas\n\n")
    f.write("Desperdicio promedio por aula (minutos):\n")
    f.write(desperdicio_por_aula.round(1).to_string() + "\n\n")
    f.write("Desperdicio promedio por dia de la semana (minutos):\n")
    f.write(desperdicio_por_dia.round(1).to_string() + "\n\n")
    f.write(f"Costo desperdiciado en el periodo: S/ {costo_total_periodo:.2f}\n")
    f.write(f"Costo mensual estimado: S/ {costo_mensual_estimado:.2f}\n")

print("\nResumen guardado en 'resumen_analisis.txt'")

# ---------------------------------------------------------
# 4. Graficos
# ---------------------------------------------------------
plt.style.use("seaborn-v0_8-whitegrid") if "seaborn-v0_8-whitegrid" in plt.style.available else None

# Grafico 1: desperdicio promedio por aula
fig1, ax1 = plt.subplots(figsize=(8, 5))
desperdicio_por_aula.sort_values().plot(kind="barh", ax=ax1, color="#D85A30")
ax1.set_xlabel("Minutos promedio desperdiciados por clase")
ax1.set_ylabel("")
ax1.set_title("Desperdicio promedio de energia por aula")
fig1.tight_layout()
fig1.savefig("grafico_desperdicio_por_aula.png", dpi=150)
print("Guardado: grafico_desperdicio_por_aula.png")

# Grafico 2: desperdicio promedio por dia de la semana
fig2, ax2 = plt.subplots(figsize=(8, 5))
desperdicio_por_dia.plot(kind="bar", ax=ax2, color="#378ADD")
ax2.set_ylabel("Minutos promedio desperdiciados")
ax2.set_xlabel("")
ax2.set_title("Desperdicio promedio de energia por dia de la semana")
plt.xticks(rotation=0)
fig2.tight_layout()
fig2.savefig("grafico_desperdicio_por_dia.png", dpi=150)
print("Guardado: grafico_desperdicio_por_dia.png")

# Grafico 3: distribucion de minutos desperdiciados (histograma)
fig3, ax3 = plt.subplots(figsize=(8, 5))
df["minutos_desperdicio"].plot(kind="hist", bins=20, ax=ax3, color="#1D9E75", edgecolor="white")
ax3.set_xlabel("Minutos desperdiciados por clase")
ax3.set_ylabel("Numero de clases")
ax3.set_title("Distribucion del tiempo de equipos encendidos sin uso")
fig3.tight_layout()
fig3.savefig("grafico_distribucion_desperdicio.png", dpi=150)
print("Guardado: grafico_distribucion_desperdicio.png")

print("\nListo. Analisis completo.")