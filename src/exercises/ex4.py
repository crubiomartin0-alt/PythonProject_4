import matplotlib.pyplot as plt
import pandas as pd
import config


def FTR(data: pd.DataFrame) -> pd.DataFrame:
    ftr_df = data["FTR"].value_counts().reset_index()
    ftr_df.columns = ["Resultado", "Partidos"]
    return ftr_df


def plot_FTR(ftr: pd.DataFrame) -> None:
    plt.figure(figsize=(8, 5))
    plt.bar(ftr["Resultado"], ftr["Partidos"], color=["green", "orange", "blue"])
    plt.title("Distribución de Resultados Finales (FTR)")
    nombre_grafica = (
        f"img/grafica_ex4_{config.nom_alumne}_{config.date_time}.png"
    )
    plt.savefig(nombre_grafica)
    plt.close()
