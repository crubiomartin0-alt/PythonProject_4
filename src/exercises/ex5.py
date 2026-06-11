import pandas as pd


def add_points(data: pd.DataFrame) -> pd.DataFrame:
    data["points_home"] = 0
    data["points_away"] = 0
    data.loc[data["FTR"] == "H", "points_home"] = 3
    data.loc[data["FTR"] == "A", "points_away"] = 3
    data.loc[data["FTR"] == "D", ["points_home", "points_away"]] = 1
    return data


def fun_total_points(data: pd.DataFrame) -> tuple[pd.Series, pd.DataFrame]:
    puntos_casa = data.groupby("HomeTeam")["points_home"].sum()
    puntos_fuera = data.groupby("AwayTeam")["points_away"].sum()
    total_series = puntos_casa.add(puntos_fuera, fill_value=0).sort_values(
        ascending=False
    )
    total_df = total_series.reset_index()
    total_df.columns = ["Team", "TotalPoints"]
    return total_series, total_df


def alltime_winner(df_total_points: pd.DataFrame) -> str:
    ganador = df_total_points.iloc[0]["Team"]
    puntos = df_total_points.iloc[0]["TotalPoints"]
    return f"{ganador} ({puntos} puntos)"
