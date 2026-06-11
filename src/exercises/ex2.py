import matplotlib.pyplot as plt
import pandas as pd
import config


def total_matches(data: pd.DataFrame) -> pd.DataFrame:
    home_matches = data["HomeTeam"].value_counts()
    away_matches = data["AwayTeam"].value_counts()
    total = home_matches.add(away_matches, fill_value=0).reset_index()
    total.columns = ["Team", "TotalMatches"]
    return total.sort_values(by="TotalMatches", ascending=False)


def plot_matches_team_total(total_matches_df: pd.DataFrame) -> None:
    plt.figure(figsize=(12, 6))
    top_10 = total_matches_df.head(10)
    plt.bar(top_10["Team"], top_10["TotalMatches"], color="skyblue")
    plt.title("Top 10 Equipos con más partidos")
    plt.xticks(rotation=45)
    plt.tight_layout()
    nombre_grafica = (
        f"img/grafica_ex2_{config.nom_alumne}_{config.date_time}.png"
    )
    plt.savefig(nombre_grafica)
    plt.close()
