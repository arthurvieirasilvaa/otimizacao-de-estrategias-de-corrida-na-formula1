import random
import time

from data import get_race_session_key, get_race_data, load_race_data, save_files
from preprocessing import (build_race_dataset,
                           build_lap_reference_dataset, 
                           filter_nonstandard_laps,
                           estimate_pit_losses,
                           estimate_max_tyre_ages,
                           build_lap_rainfall_map
                           )

from simulated_annealing import simulated_annealing
from solution import Solution

def run_experiment(year, country, location, seed, save_data=True):
    """"
        Função utilizada para executar os experimentos da corrida, retornando
        os resultados obtidos.
    """

    output_dir = f"{country}_{location}_{year}"

    # Tenta carregar os dados dos arquivos CSV:
    race_data = load_race_data(output_dir)

    # Verifica se os arquivos existem:
    if race_data is None:
        print("Obtendo os dados da OpenF1 API...")
        session_key = get_race_session_key(year, country, location)

        race_data = get_race_data(session_key)

    else:
        print("Obtendo os dados dos arquivos CSV...")
        session_key = int(race_data["df_laps"]["session_key"].iloc[0])
    
    race_dataset = build_race_dataset(race_data)
    normal_race_dataset = filter_nonstandard_laps(race_dataset, race_data["df_race_control"])

    lap_reference_dataset = build_lap_reference_dataset(normal_race_dataset)

    df_pit_losses, pit_summary = estimate_pit_losses(normal_race_dataset, lap_reference_dataset, race_data["df_pit"])

    # Verifica se há informações sobre os pit stops: 
    if pit_summary is None:
        pit_loss = None

    else:
        pit_loss = pit_summary["mean_pit_loss"]

    max_tyre_ages = estimate_max_tyre_ages(race_dataset)

    N = race_data["df_laps"]["lap_number"].max() # número de voltas da corrida
    lap_rainfall_map = build_lap_rainfall_map(race_dataset)

    Solution.VALID_COMPOUNDS = set(race_data["df_stints"]["compound"].dropna().unique())    
    Solution.MAX_TYRE_AGES = max_tyre_ages
    
    random.seed(seed)

    print("Número de voltas:", N)
    print("Compostos disponíveis:", Solution.VALID_COMPOUNDS)
    print("Idades máximas:", Solution.MAX_TYRE_AGES)
    print("Soma das idades:", sum(Solution.MAX_TYRE_AGES.values()))

    start = time.perf_counter()
    s_best, s_best_total_time = simulated_annealing(N, lap_reference_dataset, pit_loss, lap_rainfall_map)
    end = time.perf_counter()
    execution_time = end - start
    
    s_best.get_solution_info()
    print(f"Tempo total da corrida: {s_best_total_time}")
    print(f"Tempo total de execução do Simulated Annealing: {execution_time} segundos.")

    # Verifica se os dados serão salvos:
    if save_data:
        save_files(output_dir, race_data, normal_race_dataset, lap_reference_dataset, df_pit_losses)
    
    return {
        "year": year,
        "country": country,
        "location": location,
        "session_key": session_key,
        "seed": seed,
        "laps": N,
        "pit_loss": pit_loss,
        "pit": s_best.get_pit(),
        "s_best_total_time": s_best_total_time,
        "strategy": str(s_best.stints),
        "execution_time": execution_time
    }