import argparse
import os
import pandas as pd

# Importación de los módulos de ejercicios dinámicamente
from exercises import ex1, ex2, ex3, ex4, ex5, ex6, ex7

if __name__ == "__main__":
    # Configuración de rutas robustas
    ruta_raiz = os.path.abspath(
        os.path.join(os.path.dirname(__file__), os.path.pardir)
    )
    os.chdir(ruta_raiz)
    ruta_csv = os.path.join(ruta_raiz, "data", "LaLiga_Matches.csv")

    # Configuración de argparse para admitir -ex y -h/--help
    parser = argparse.ArgumentParser(
        description="Script principal para la ejecución modular de la PAC."
    )
    parser.add_argument(
        "-ex",
        type=int,
        choices=range(1, 8),
        required=True,
        help="Número del ejercicio hasta el cual se desea ejecutar de forma incremental (1 a 7).",
    )
    args = parser.parse_args()

    print(f"\n🚀 Iniciando ejecución incremental hasta el Ejercicio {args.ex}...")

    # --- EJERCICIO 1 ---
    if args.ex >= 1:
        df_liga = ex1.load_and_eda(ruta_csv)
        ex1.plot_home_away_goals(df_liga)

    # --- EJERCICIO 2 ---
    if args.ex >= 2:
        print("\n" + "═" * 60)
        print(" " * 18 + "EJERCICIO 2: PARTIDOS TOTALES")
        print("═" * 60)
        df_partidos = ex2.total_matches(df_liga)
        print("\n--- 10 PRIMEROS EQUIPOS CON MÁS PARTIDOS ---")
        print(df_partidos.head(10).to_string(index=False))

        max_p = df_partidos["TotalMatches"].max()
        equipos_p = df_partidos[df_partidos["TotalMatches"] == max_p]["Team"]
        print(
            f"\n--- EQUIPOS QUE SIEMPRE HAN ESTADO EN PRIMERA ({max_p} part.) ---"
        )
        for eq in equipos_p:
            print(f"• {eq}")
        ex2.plot_matches_team_total(df_partidos)

    # --- EJERCICIO 3 ---
    if args.ex >= 3:
        print("\n" + "═" * 60)
        print(" " * 17 + "EJERCICIO 3: DISTRIBUCIÓN DE GOLES")
        print("═" * 60)
        df_g_casa, df_g_fuera = ex3.goals_distribution(df_liga)
        print("\n--- DISTRIBUCIÓN GOLES EN CASA (FTHG) ---")
        print(df_g_casa)
        print("\n--- DISTRIBUCIÓN GOLES FUERA (FTAG) ---")
        print(df_g_fuera if "df_gues_fuera" in locals() else df_g_fuera)
        ex3.plot_goals_distribution(df_g_casa, df_g_fuera)

    # --- EJERCICIO 4 ---
    if args.ex >= 4:
        print("\n" + "═" * 60)
        print(" " * 16 + "EJERCICIO 4: PARTIDOS GANADOS (FTR)")
        print("═" * 60)
        df_ftr = ex4.FTR(df_liga)
        print("\n--- NÚMERO DE PARTIDOS POR RESULTADO FINAL ---")
        print(df_ftr.to_string(index=False))

        tot = df_ftr["Partidos"].sum()
        loc = df_ftr[df_ftr["Resultado"] == "H"]["Partidos"].values[0]
        print(
            f"\n👉 RESPUESTA: Los equipos locales ganan un {(loc / tot) * 100:.2f}%."
        )
        ex4.plot_FTR(df_ftr)

    # --- EJERCICIO 5 ---
    if args.ex >= 5:
        print("\n" + "═" * 60)
        print(" " * 15 + "EJERCICIO 5: CLASIFICACIÓN GLOBAL 1995-2025")
        print("═" * 60)
        df_liga = ex5.add_points(df_liga)
        print("\n--- 10 PRIMEROS PARTIDOS CON COLUMNAS DE PUNTOS ---")
        print(
            df_liga[
                [
                    "Season",
                    "HomeTeam",
                    "AwayTeam",
                    "FTR",
                    "points_home",
                    "points_away",
                ]
            ]
            .head(10)
            .to_string(index=False)
        )
        series_pts, df_total_points_by_team = ex5.fun_total_points(df_liga)
        print("\n--- TOP 10 CLASIFICACIÓN HISTÓRICA (DATAFRAME) ---")
        print(df_total_points_by_team.head(10).to_string(index=False))
        print(f"\n🏆 GANADOR HISTÓRICO: {ex5.alltime_winner(df_total_points_by_team)}")

    # --- EJERCICIO 6 ---
    if args.ex >= 6:
        print("\n" + "═" * 60)
        print(" " * 12 + "EJERCICIO 6: RESUMEN GLOBAL Y GRÁFICO DE PODIO")
        print("═" * 60)
        g_c, g_f, g_t = ex6.fun_total_goals(df_liga)
        print(
            f"\n⚽ Locales: {g_c} | Visitors: {g_f} | 🔥 TOTAL ABSOLUTO: {g_t}"
        )

        df_h_g, df_a_g, df_t_g = ex6.fun_total_goals_by_team(df_liga)
        df_summary_1996_2025 = ex6.fun_summary_1996_2025(
            df_total_points_by_team, df_h_g, df_a_g, df_t_g
        )
        print("\n--- DATAFRAME FINAL 'summary_1996_2025' ---")
        print(df_summary_1996_2025.head(10).to_string(index=False))
        ex6.podium(df_summary_1996_2025)

    # --- EJERCICIO 7 ---
    if args.ex >= 7:
        print("\n" + "═" * 60)
        print(" " * 18 + "EJERCICIO 7: GRAFO DE CONEXIONES")
        print("═" * 60)
        top5_list = df_summary_1996_2025.head(5)["Team"].tolist()
        ex7.graf(df_liga, top5_list)

    print("\n" + "═" * 60)
    print(f"✅ ¡Ejecución incremental hasta Ejercicio {args.ex} completada!")
    print("═" * 60)
