# Proyecto PCFA -- Unidad 10: Mini flujo integrador
# PCFA Project -- Unit 10: Integrative Mini Flow

## Objetivo / Objective

**ES:** Responder qué jugadores generaron más xG en la muestra de eventos, e identificar las limitaciones de esa conclusión.

**EN:** Determine which players generated the most xG in the events sample, and identify the limitations of that conclusion.

## Estructura / Structure

- `data/raw/` -- eventos.csv, jugadores.csv, partidos.csv
- `src/metrics.py` -- **ES:** funciones reutilizables / **EN:** reusable functions
- `scripts/run_m1u10_pipeline.py` -- **ES:** script automatizable / **EN:** automatable script
- `outputs/` -- ranking_xg_tema10.csv
- `bkp/` -- M1U10.zip **ES:** Copia de Respaldo del Proyecto / **EN:** Backups the Project

## Cómo ejecutar / How to run

**ES:**
1. Crear y activar el entorno virtual.
2. Instalar `requirements.txt`.
3. Ejecutar `notebooks/M1U10.ipynb`.
4. Ejecutar `scripts/run_m1u10_pipeline.py` si se desea probar el flujo automatizable.

**EN:**
1. Create and activate the virtual environment.
2. Install `requirements.txt`.
3. Run `notebooks/M1U10.ipynb`.
4. Run `scripts/run_m1u10_pipeline.py` to try the automated flow.

## Salidas / Outputs

**ES:** `outputs/ranking_xg_tema10.csv` -- ranking de jugadores por xG total y xG por 90.

**EN:** `outputs/ranking_xg_tema10.csv` -- player ranking by total xG and xG per 90.

## Limitaciones / Limitations

**ES:** Datos y minutos simulados. Penaltis incluidos en el total. Muestra muy pequeña para generalizar.

**EN:** Simulated data and minutes. Penalties included in the total. Sample too small to generalize.
