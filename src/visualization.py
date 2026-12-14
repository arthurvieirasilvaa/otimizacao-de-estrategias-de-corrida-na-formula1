import pandas as pd
import matplotlib.pyplot as plt
import ast

from matplotlib.patches import Patch
from matplotlib.ticker import MultipleLocator

def visualize_strategies(year, country, location):
    """"
        Função utilizada para gerar um gráfico para uma determinada corrida com
        todas as melhores estratégias de corrida obtidas.
    """

    # Carrega os resultados dos experimentos:
    df = pd.read_csv("data/resultados_experimentos.csv", sep=';')

    # Obtém a corrida desejada:
    df = df[(df["year"] == year) &
            (df["country"] == country) &
            (df["location"] == location)
            ]

    # Verifica se o DataFrame está vazio:
    if df.empty:
        raise ValueError(f"Nenhum resultado encontrado para a corrida {country}, {location}, {year}.")

    df = df.sort_values("seed").reset_index(drop=True)

    # Cores dos compostos de pneus:
    compound_colors = {
        "SOFT": "red",
        "MEDIUM": "yellow",
        "HARD": "white",
        "INTERMEDIATE": "green",
        "WET": "blue"
    }

    N = int(df["laps"].iloc[0]) # obtém o número de voltas da corrida

    fig, ax = plt.subplots(figsize=(10, 8))

    compounds = set()

    for i, (_, row) in enumerate(df.iterrows()):
        stints = ast.literal_eval(row["strategy"]) # obtém a lista de stints
    
        for stint in stints:
            compound = stint["compound"]
            start_lap = stint["start_lap"]
            end_lap = stint["end_lap"]

            compounds.add(compound)

            ax.barh(
                y=i,
                width=end_lap - start_lap + 1,
                left=start_lap,
                color=compound_colors.get(compound, "gray"),
                edgecolor="black",
                linewidth=0.8
            )

        total_time = row["s_best_total_time"]

        hours = int(total_time // 3600)
        minutes = int((total_time % 3600) // 60)
        seconds = total_time % 60

        total_time_label = f"{hours:02d}:{minutes:02d}:{seconds:06.3f}"

        ax.text(N + 1.5, 
                i, 
                total_time_label, 
                va="center", 
                ha="left", 
                fontsize=10, 
                fontweight="bold"
                )

    ax.set_yticks(range(len(df)))
    ax.set_yticklabels([f"Estratégia de corrida {seed + 1}" for seed in df["seed"]], fontsize=10)    

    ax.set_xlim(1, N + 1)
    ax.xaxis.set_major_locator(MultipleLocator(2))
    ax.xaxis.set_minor_locator(MultipleLocator(1))
    ax.set_xlabel("Número da volta", fontsize=12)
    ax.set_ylabel("Melhores soluções obtidas", fontsize=12)
    
    ax.set_title(f"{country}, {location}, {year}", fontsize=15, fontweight="bold", pad=15)

    legend = []
    for compound, color in compound_colors.items():
        if compound in compounds:
            legend.append(Patch(facecolor=color, edgecolor="black", label=compound))
    
    ax.legend(handles=legend, 
              title="Compostos de pneus", 
              loc="upper center",
              bbox_to_anchor=(0.5, -0.13),
              ncol=len(legend), 
              frameon=False,
              fontsize=10,
              title_fontsize=10
              )

    ax.grid(axis="x", which="major", linestyle="--", alpha=0.5)
    ax.grid(axis="x", which="minor", linestyle=":", alpha=0.25)

    ax.set_axisbelow(True)

    ax.invert_yaxis()

    plt.tight_layout()
    plt.savefig(f"data/estrategias_corrida_{country}_{location}_{year}.png", dpi=300)
    
    plt.show()