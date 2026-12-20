"""
Unidad III - Simulacion (Monte Carlo)
Proyecto: Optimizacion del uso de proyectores/aires acondicionados en aulas

Objetivo: estimar cuanto se ahorraria en electricidad si se instalara un
sensor de presencia que apague automaticamente el equipo X minutos despues
de que termine la clase (en vez de dejarlo encendido hasta que alguien lo
apague manualmente, como ocurre hoy).

Se usa el mismo patron de desperdicio observado en el analisis de Python
(Unidad I): media ~18 min, con variabilidad tipo campana (distribucion
normal truncada en 0), para generar escenarios aleatorios y comparar:

  Escenario actual   -> desperdicio tal como se observa hoy
  Escenario con sensor -> el sensor apaga el equipo a los N minutos
                          de inactividad (parametro configurable)
"""

import random
import statistics

random.seed(7)

# ---------------------------------------------------------
# Parametros basados en el analisis real (Unidad I)
# ---------------------------------------------------------
MEDIA_DESPERDICIO_ACTUAL = 18.0   # minutos (promedio hallado en analisis.py)
DESV_ESTANDAR = 12.0              # minutos

CLASES_POR_DIA = 22               # aprox. (5 aulas x ~4-5 bloques en promedio)
DIAS_HABILES_MES = 22

CONSUMO_KWH = 2.0                 # kWh del equipo (proyector + aire)
TARIFA_SOLES_KWH = 0.70           # S/ por kWh

MINUTOS_APAGADO_SENSOR = 5        # el sensor apaga el equipo a los 5 min sin gente

N_SIMULACIONES = 2000             # repeticiones Monte Carlo


def generar_desperdicio_actual():
    """Minutos que el equipo queda encendido sin uso, escenario ACTUAL."""
    valor = random.gauss(MEDIA_DESPERDICIO_ACTUAL, DESV_ESTANDAR)
    return max(0, valor)


def generar_desperdicio_con_sensor():
    """
    Con sensor de presencia: el equipo se apaga a los MINUTOS_APAGADO_SENSOR
    de que el aula queda vacia, sin importar cuanto hubiera durado el
    desperdicio en el escenario actual.
    """
    return min(generar_desperdicio_actual(), MINUTOS_APAGADO_SENSOR)


def costo_mensual_desde_minutos_promedio(minutos_promedio_por_clase):
    horas_desperdiciadas_mes = (
        minutos_promedio_por_clase * CLASES_POR_DIA * DIAS_HABILES_MES
    ) / 60
    return horas_desperdiciadas_mes * CONSUMO_KWH * TARIFA_SOLES_KWH


# ---------------------------------------------------------
# Simulacion Monte Carlo: repetimos el "mes completo" muchas veces
# ---------------------------------------------------------
costos_actual = []
costos_con_sensor = []

for _ in range(N_SIMULACIONES):
    total_clases_mes = CLASES_POR_DIA * DIAS_HABILES_MES

    minutos_actual = [generar_desperdicio_actual() for _ in range(total_clases_mes)]
    minutos_sensor = [generar_desperdicio_con_sensor() for _ in range(total_clases_mes)]

    promedio_actual = statistics.mean(minutos_actual)
    promedio_sensor = statistics.mean(minutos_sensor)

    costos_actual.append(costo_mensual_desde_minutos_promedio(promedio_actual))
    costos_con_sensor.append(costo_mensual_desde_minutos_promedio(promedio_sensor))

# ---------------------------------------------------------
# Resultados
# ---------------------------------------------------------
media_costo_actual = statistics.mean(costos_actual)
media_costo_sensor = statistics.mean(costos_con_sensor)
ahorro_promedio = media_costo_actual - media_costo_sensor
porcentaje_ahorro = (ahorro_promedio / media_costo_actual) * 100

print("=" * 60)
print("SIMULACION MONTE CARLO - AHORRO ENERGETICO CON SENSOR")
print("=" * 60)
print(f"Numero de simulaciones: {N_SIMULACIONES}")
print(f"Tiempo de apagado del sensor tras inactividad: {MINUTOS_APAGADO_SENSOR} min\n")

print(f"Costo mensual promedio ESCENARIO ACTUAL   : S/ {media_costo_actual:.2f}")
print(f"Costo mensual promedio CON SENSOR          : S/ {media_costo_sensor:.2f}")
print(f"Ahorro promedio mensual                    : S/ {ahorro_promedio:.2f}")
print(f"Porcentaje de ahorro                       : {porcentaje_ahorro:.1f}%")

print(f"\nRango de costo actual (min-max de las simulaciones): "
      f"S/ {min(costos_actual):.2f} - S/ {max(costos_actual):.2f}")
print(f"Rango de costo con sensor (min-max de las simulaciones): "
      f"S/ {min(costos_con_sensor):.2f} - S/ {max(costos_con_sensor):.2f}")

ahorro_anual = ahorro_promedio * 12
print(f"\nAhorro estimado proyectado a 1 anio: S/ {ahorro_anual:.2f}")

# Guardar resumen para el reporte automatizado (Unidad IV)
with open("resumen_simulacion.txt", "w", encoding="utf-8") as f:
    f.write("RESUMEN DE SIMULACION MONTE CARLO\n")
    f.write("=" * 40 + "\n\n")
    f.write(f"Simulaciones ejecutadas: {N_SIMULACIONES}\n")
    f.write(f"Sensor configurado a: {MINUTOS_APAGADO_SENSOR} min de inactividad\n\n")
    f.write(f"Costo mensual promedio actual: S/ {media_costo_actual:.2f}\n")
    f.write(f"Costo mensual promedio con sensor: S/ {media_costo_sensor:.2f}\n")
    f.write(f"Ahorro mensual promedio: S/ {ahorro_promedio:.2f}\n")
    f.write(f"Porcentaje de ahorro: {porcentaje_ahorro:.1f}%\n")
    f.write(f"Ahorro proyectado anual: S/ {ahorro_anual:.2f}\n")

print("\nResumen guardado en 'resumen_simulacion.txt'")