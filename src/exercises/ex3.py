import matplotlib.pyplot as plt
import pandas as pd
import config


def goals_distribution(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    home_counts = data["FTHG"].value_counts().sort_index()
    away_counts = data["FTAG"].value_counts().sort_index()

    distr_goals_home = home_counts.to_frame()
    distr_goals_home.columns = ["Partidos_Casa"]
    distr_goals_home.index.name = "FTHG"

    distr_goals_away = away_counts.to_frame()
    distr_goals_away.columns = ["Partidos_Fuera"]
    distr_goals_away.index.name = "FTAG"

    return distr_goals_home, distr_goals_away


def plot_goals_distribution(
        distr_goals_home: pd.DataFrame, distr_goals_away: pd.DataFrame
) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5), sharey=True)
    ax1.bar(distr_goals_home.index, distr_goals_home["Partidos_Casa"], color="teal")
    ax1.set_title("Distribución Goles en Casa")
    ax2.bar(distr_goals_away.index, distr_goals_away["Partidos_Fuera"], color="coral")
    ax2.set_title("Distribución Goles Fuera")
    plt.tight_layout()
    nombre_grafica = (
        f"img/grafica_ex3_{config.nom_alumne}_{config.date_time}.png"
    )
    plt.savefig(nombre_grafica)
    plt.close()
