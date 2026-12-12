import pandas as pd

from experiments import run_experiment

def run():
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
    
if __name__ == '__main__':
    run()
