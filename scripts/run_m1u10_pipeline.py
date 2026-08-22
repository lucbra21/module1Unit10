from pathlib import Path
import sys

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.metrics import calculate_per_90, classify_shot_xg


def run_pipeline():
    data_dir = PROJECT_ROOT / "data" / "raw"
    output_dir = PROJECT_ROOT / "outputs"
    output_dir.mkdir(parents=True, exist_ok=True)

    events = pd.read_csv(data_dir / "eventos.csv")
    players = pd.read_csv(data_dir / "jugadores.csv")

    valid_xg = events["xg"].dropna().between(0, 1).all()
    if not valid_xg:
        raise ValueError("Hay valores de xG fuera del rango esperado [0, 1].")

    clean_events = (
        events
        .drop_duplicates()
        .assign(equipo=lambda df: df["equipo"].str.strip().str.title())
    )

    shots = clean_events[clean_events["tipo_evento"] == "shot"].dropna(subset=["xg"]).copy()
    shots["shot_category"] = shots.apply(
        lambda row: classify_shot_xg(row["xg"], row["penalti"]), axis=1
    )

    if "posicion" in shots.columns:
        shots_with_position = shots.copy()
    elif "posicion" in players.columns:
        shots_with_position = shots.merge(players[["jugador", "posicion"]], on="jugador", how="left")
    else:
        shots_with_position = shots.copy()
        shots_with_position["posicion"] = "ND"

    agg_spec = {
        "shots": ("xg", "count"),
        "total_xg": ("xg", "sum"),
        "penalties": ("penalti", "sum"),
    }
    if "minutes_played" in shots_with_position.columns:
        agg_spec["minutes"] = ("minutes_played", "max")

    ranking = (
        shots_with_position
        .groupby(["jugador", "equipo", "posicion"], as_index=False)
        .agg(**agg_spec)
        .sort_values("total_xg", ascending=False)
    )

    if "minutes" not in ranking.columns:
        minutes_by_player = {"Martín Vega": 180, "Lucas Duarte": 90, "Iker Paredes": 90}
        ranking["minutes"] = ranking["jugador"].map(minutes_by_player).fillna(90)
    ranking["xg_per_90"] = ranking.apply(
        lambda row: calculate_per_90(row["total_xg"], row["minutes"]), axis=1
    )
    ranking = ranking.sort_values("total_xg", ascending=False)

    output_file = output_dir / "ranking_xg_tema10.csv"
    ranking.to_csv(output_file, index=False)

    print(f"Pipeline ejecutado correctamente / Pipeline completed successfully: {output_file}")
    print(ranking)
    return ranking


if __name__ == "__main__":
    run_pipeline()
