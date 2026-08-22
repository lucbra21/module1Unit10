# Proyecto PCFA -- Tema 10: Mini flujo integrador

## Objetivo
Responder que jugadores generaron mas xG en la muestra de eventos, e
identificar las limitaciones de esa conclusion.

## Estructura
- data/raw/ -- eventos.csv, jugadores.csv, partidos.csv
- src/metrics.py -- funciones reutilizables
- scripts/run_m1u10_pipeline.py -- script automatizable
- outputs/ -- ranking_xg_tema10.csv

## Como ejecutar
1. Crear y activar el entorno virtual.
2. Instalar requirements.txt.
3. Ejecutar notebooks/M1U10.ipynb.
4. Ejecutar scripts/run_m1u10_pipeline.py si se desea probar el flujo automatizable.

## Salidas
outputs/ranking_xg_tema10.csv -- ranking de jugadores por xG total y xG por 90.

## Limitaciones
Datos y minutos simulados. Penaltis incluidos en el total. Muestra muy pequena para generalizar.
