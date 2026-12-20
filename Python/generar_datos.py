"""
Genera datos sinteticos (pero realistas) de uso de equipos (proyector/aire
acondicionado) en aulas universitarias, durante 15 dias habiles.
"""

import random
import csv
from datetime import datetime, timedelta

random.seed(42)  # para que los resultados sean reproducibles

AULAS = ["Aula 101", "Aula 102", "Aula 203", "Aula 204", "Lab Computo 1"]

# Bloques de horario tipicos de clase (hora de inicio, duracion en minutos)
BLOQUES_HORARIO = [
    (7, 0, 110),
    (9, 0, 110),
    (11, 0, 110),
    (14, 0, 110),
    (16, 0, 110),
    (18, 0, 110),
]

FECHA_INICIO = datetime(2026, 11, 2)  # un lunes
DIAS_HABILES = 15

filas = []

fecha = FECHA_INICIO
dias_generados = 0
while dias_generados < DIAS_HABILES:
    if fecha.weekday() < 5:  # 0=lunes ... 4=viernes
        for aula in AULAS:
            for (hora, minuto, duracion) in BLOQUES_HORARIO:
                if random.random() < 0.75:
                    hora_inicio_clase = fecha.replace(hour=hora, minute=minuto)
                    variacion_min = random.randint(-10, 15)
                    hora_fin_clase = hora_inicio_clase + timedelta(minutes=duracion + variacion_min)
                    minutos_desperdicio = max(0, int(random.gauss(18, 12)))
                    hora_apagado = hora_fin_clase + timedelta(minutes=minutos_desperdicio)

                    filas.append({
                        "aula": aula,
                        "fecha": fecha.strftime("%Y-%m-%d"),
                        "dia_semana": fecha.strftime("%A"),
                        "hora_inicio_clase": hora_inicio_clase.strftime("%H:%M"),
                        "hora_fin_clase": hora_fin_clase.strftime("%H:%M"),
                        "hora_apagado": hora_apagado.strftime("%H:%M"),
                        "minutos_desperdicio": minutos_desperdicio,
                    })
        dias_generados += 1
    fecha += timedelta(days=1)

output_path = "datos_uso_aulas.csv"
with open(output_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=filas[0].keys())
    writer.writeheader()
    writer.writerows(filas)

print(f"Se generaron {len(filas)} registros en '{output_path}'")