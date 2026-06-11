import pandas as pd
import matplotlib.pyplot as plt
import config


def load_and_eda(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    print("============================================================")
    print("--- PRIMEROS VALORES DEL DATASET (HEAD) ---")
    print(df.head())
    print("\n============================================================")
    print("--- ÚLTIMOS VALORES DEL DATASET (TAIL) ---")
    print(df.tail())
    print("\n============================================================")
    print("--- INFORMACIÓN GENERAL DEL DATASET (INFO) ---")
    df.info()
    print("============================================================")
    return df


def plot_home_away_goals(data: pd.DataFrame) -> None:
    plt.figure(figsize=(8, 5))
    plt.style.use('seaborn-v0_8-whitegrid')
    plt.boxplot([data['FTHG'], data['FTAG']], labels=['Goles Casa', 'Goles Fuera'])
    plt.title('Distribución de Goles (Locales vs Visitantes)')
    nombre_grafica = f"img/grafica_ex1_{config.nom_alumne}_{config.date_time}.png"
    plt.savefig(nombre_grafica)
    plt.close()
