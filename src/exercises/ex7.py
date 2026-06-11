import matplotlib.pyplot as plt
import networkx as nx
import pandas as pd
import config


def graf(data: pd.DataFrame, selected_teams: list[str]) -> None:
    filtro = data["HomeTeam"].isin(selected_teams) & data["AwayTeam"].isin(
        selected_teams
    )
    conexiones = (
        data[filtro].groupby(["HomeTeam", "AwayTeam"]).size().reset_index(name="Partidos")
    )

    G = nx.Graph()
    G.add_nodes_from(selected_teams)
    for _, row in conexiones.iterrows():
        if G.has_edge(row["HomeTeam"], row["AwayTeam"]):
            G[row["HomeTeam"]][row["AwayTeam"]]["weight"] += row["Partidos"]
        else:
            G.add_edge(
                row["HomeTeam"], row["AwayTeam"], weight=row["Partidos"]
            )

    plt.figure(figsize=(10, 8))
    pos = nx.circular_layout(G)
    nx.draw_networkx_nodes(G, pos, node_size=3000, node_color="lightgreen")
    nx.draw_networkx_labels(G, pos, font_size=10, font_weight="bold")

    weights = [G[u][v]["weight"] / 10 for u, v in G.edges()]
    nx.draw_networkx_edges(G, pos, width=weights, edge_color="gray")

    edge_labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

    plt.axis("off")
    nombre_grafica = (
        f"img/grafica_ex7_{config.nom_alumne}_{config.date_time}.png"
    )
    plt.savefig(nombre_grafica)
    plt.close()
