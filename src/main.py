from data import get_race_session_key, get_race_data, save_files
from preprocessing import (build_race_dataset,
                           build_lap_reference_dataset, 
                           filter_nonstandard_laps,
                           estimate_pit_losses,
                           build_lap_rainfall_map
                           )    
from simulated_annealing import simulated_annealing


def run():
    session_key = get_race_session_key(2026, "Bahrain", "Kuala Lumpur")

    race_data = get_race_data(session_key)

    race_dataset = build_race_dataset(race_data)
    normal_race_dataset = filter_nonstandard_laps(race_dataset, race_data["df_race_control"])

    lap_reference_dataset = build_lap_reference_dataset(normal_race_dataset)

    df_pit_losses, pit_summary = estimate_pit_losses(normal_race_dataset, lap_reference_dataset, race_data["df_pit"])
    print(pit_summary)

    N = race_data["df_laps"]["lap_number"].max() # número de voltas da corrida
    lap_rainfall_map = build_lap_rainfall_map(race_dataset)

    s_best = simulated_annealing(N, lap_reference_dataset, pit_summary["mean_pit_loss"], lap_rainfall_map)
    s_best.get_solution_info()

    save_files(race_data, normal_race_dataset, lap_reference_dataset, df_pit_losses)

if __name__ == '__main__':
    run()
