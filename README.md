# Optimización del uso de proyectores/aires acondicionados en aulas

Proyecto integrador final — Herramientas Tecnológicas para Ingeniería
Universidad Nacional de Huancavelica — Ingeniería de Sistemas

## Problema

En las aulas de la universidad, los proyectores y aires acondicionados
suelen quedar encendidos varios minutos después de terminada la clase,
generando un desperdicio de energía eléctrica evitable.

Este proyecto integra análisis de datos, simulación y diseño físico para
proponer una solución: un **sensor de presencia** que apague
automáticamente los equipos cuando el aula queda vacía.

## Cadena de integración

```
Python (datos reales)  →  Simulación (predice el ahorro)  →  CAD (diseña el soporte físico)
         └──────────────────────┬──────────────────────────────────┘
                                 ↓
                 GitHub + automatización (documenta e integra todo)
```

1. **`python/`** — Se generan y analizan datos de uso de los equipos en 5
   aulas durante 15 días hábiles. Se identifica que, en promedio, un
   equipo queda encendido **18 minutos** después de terminar la clase,
   lo que representa un costo estimado de **S/ 207.87 al mes**.

2. **`simulacion/`** — Usando el promedio hallado en el análisis de
   Python como parámetro de entrada, se corre una simulación Monte Carlo
   (2000 repeticiones) comparando el escenario actual contra uno con
   sensor de presencia (apagado a los 5 min de inactividad). Resultado:
   **75.5% de ahorro**, equivalente a S/ 156.35 al mes.

3. **`cad/`** — Se diseña el soporte físico ("Sensor Mount") donde se
   instalaría el sensor de presencia que justifica el ahorro calculado
   en la simulación. Incluye boceto acotado, modelo 3D y plano técnico.

4. **`automatizacion/`** — Un script en Python (`generar_reporte.py`) lee
   automáticamente los resultados de las carpetas `python/` y
   `simulacion/`, y genera un reporte PDF consolidado
   (`reporte_final.pdf`), sin necesidad de copiar y pegar nada a mano.

## Tecnología emergente (mirando a futuro)

Esta solución podría escalar integrando **sensores IoT de presencia**
(PIR o por cámara) conectados a una plataforma de monitoreo en tiempo
real, permitiendo apagar los equipos automáticamente en todas las aulas
de la universidad y generar reportes de consumo en vivo — una base
sencilla para lo que hoy se conoce como un "gemelo digital" del consumo
energético del campus.

## Cómo reproducir los resultados

```bash
# 1. Generar los datos y el análisis (Unidad I)
cd python
pip install pandas matplotlib
python generar_datos.py
python analisis.py

# 2. Correr la simulación (Unidad III)
cd ../simulacion
python simulacion_monte_carlo.py

# 3. Generar el reporte automatizado (Unidad IV)
cd ../automatizacion
pip install fpdf2
python generar_reporte.py
```

## Estructura del repositorio

```
proyecto_integrador/
├── README.md
├── python/
│   ├── generar_datos.py
│   ├── analisis.py
│   ├── datos_uso_aulas.csv
│   ├── resumen_analisis.txt
│   └── grafico_*.png
├── simulacion/
│   ├── simulacion_monte_carlo.py
│   └── resumen_simulacion.txt
├── cad/
│   ├── sensor_mount.dwg
│   └── plano_tecnico.pdf
└── automatizacion/
    ├── generar_reporte.py
    └── reporte_final.pdf
```
## Autor: Miranda Paypay Jozsel Lenin

Miranda Paypay Jozsel Lenin — Ingeniería de Sistemas, UNH
