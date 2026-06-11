import matplotlib.pyplot as plt
import pandas as pd
import config


def fun_total_goals(data: pd.DataFrame) -> tuple[int, int, int]:
    home = int(data["FTHG"].sum())
    away = int(data["FTAG"].sum())
    return home, away, home + away


def fun_total_goals_by_team(
        data: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    h_goals = data.groupby("HomeTeam")["FTHG"].sum().reset_index(name="HomeGoals")
    a_goals = data.groupby("AwayTeam")["FTAG"].sum().reset_index(name="AwayGoals")
    h_goals.columns = ["Team", "HomeGoals"]
    a_goals.columns = ["Team", "AwayGoals"]

    total = pd.merge(h_goals, a_goals, on="Team")
    total["TotalGoals"] = total["HomeGoals"] + total["AwayGoals"]
    return h_goals, a_goals, total.sort_values(by="TotalGoals", ascending=False)


def fun_summary_1996_2025(
        total_points_by_team: pd.DataFrame,
        home_goals_by_team: pd.DataFrame,
        away_goals_by_team: pd.DataFrame,
        total_goals_by_team: pd.DataFrame,
) -> pd.DataFrame:
    summary = pd.merge(total_points_by_team, home_goals_by_team, on="Team")
    summary = pd.merge(summary, away_goals_by_team, on="Team")
    summary = pd.merge(
        summary, total_goals_by_team[["Team", "TotalGoals"]], on="Team"
    )
    return summary.sort_values(by="TotalPoints", ascending=False)


def podium(summary_1996_2025: pd.DataFrame) -> None:
    top3 = summary_1996_2025.head(3)
    valores_y = [
        top3.iloc[1]["TotalPoints"],
        top3.iloc[0]["TotalPoints"],
        top3.iloc[2]["TotalPoints"],
    ]
    nombres = [top3.iloc[1]["Team"], top3.iloc[0]["Team"], top3.iloc[2]["Team"]]

    plt.figure(figsize=(8, 6))
    bars = plt.bar([0, 1, 2], valores_y, color=["silver", "gold", "peru"])
    for bar, name, pts in zip(bars, nombres, valores_y):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 50,
            f"{name}\n({pts} pts)",
            ha="center",
            va="bottom",
            weight="bold",
        )
    plt.axis("off")
    plt.ylim(0, max(valores_y) + 400)
    nombre_grafica = (
        f"img/grafica_ex6_{config.nom_alumne}_{config.date_time}.png"
    )
    plt.savefig(nombre_grafica)
    plt.close()
