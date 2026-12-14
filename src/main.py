import pandas as pd

from experiments import run_experiment
from visualization import visualize_strategies

def run():
    """
        Função utilizada para realizar os experimentos, salvar os arquivos CSV
        e fazer os gráficos.
    """

    # Base de testes das corridas históricas:
    races = [
        (2026, "Bahrain", "Kuala Lumpur"),
        (2026, "Brazil", "São Paulo"),
        (2026, "Italy", "Monza")
    ]

    results = []

    for year, country, location in races:
        print(f"\nGrande Prêmio: {country}, {location}, {year}:")

        for i in range(10):
            print(f"\nExecução {i+1}/10:")

            save_data = i == 0
            result = run_experiment(year, country, location, i, save_data)
            results.append(result)

    df_results = pd.DataFrame(results)

    df_results.to_csv("data/resultados_experimentos.csv", sep=';', index=False)

    df_summary = df_results.groupby(["year", "country", "location"]).agg(
        best_total_time=("s_best_total_time", "min"),
        worst_total_time=("s_best_total_time", "max"),
        mean_total_time=("s_best_total_time", "mean"),
        mean_execution_time=("execution_time", "mean")
    ).reset_index()

    df_summary.to_csv("data/resumo_experimentos.csv", sep=';', index=False)
    
    for year, country, location in races:
        visualize_strategies(year, country, location)

if __name__ == '__main__':
    run()