from data import get_race_session_key, get_race_data, save_files
from preprocessing import (build_race_dataset,
                           build_lap_reference_dataset, 
                           filter_nonstandard_laps,
                           estimate_pit_losses,
                           build_lap_rainfall_map
                           )
from solution import Solution
from evaluation import evaluate_solution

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
    solution = Solution([{"compound": "HARD", "start_lap": 1, "end_lap": 30}, 
                         {"compound": "SOFT", "start_lap": 31, "end_lap": 40},
                         {"compound": "MEDIUM", "start_lap": 41, "end_lap": 55}])

    print(evaluate_solution(solution, N, lap_reference_dataset, pit_summary["mean_pit_loss"], lap_rainfall_map))

    save_files(race_data, normal_race_dataset, lap_reference_dataset, df_pit_losses)

if __name__ == '__main__':
    run()