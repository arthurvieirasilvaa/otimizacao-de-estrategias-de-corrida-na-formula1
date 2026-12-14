import pandas as pd
import math

from preprocessing import estimate_normal_lap_time

def build_solution_laps(solution, lap_rainfall_map):
    """"
        Função utilizada para construir uma solução da voltas da corrida com o
        composto de pneu, a idade do pneu e a ocorrência de chuva.
    """

    lap_details = {}
    
    for stint in solution.stints:
        compound = stint["compound"]
        start_lap = stint["start_lap"]
        end_lap = stint["end_lap"]

        for i in range(start_lap, end_lap+1):
            lap_details[i] = {
                "compound": compound,
                "tyre_age": i - start_lap,
                "rainfall": lap_rainfall_map.get(i, pd.NA)
            }

    return lap_details

def evaluate_solution(solution, N, lap_reference_dataset, pit_loss, lap_rainfall_map):
    """
        Função utilizada para avaliar uma solução, retornando o tempo total da
        corrida.
    """

    # Verifica se a solução não é válida:
    if not solution.is_valid(N):
        raise ValueError("A solução não é válida!")

    # Verifica se o número de pit stops realizados e a perda de tempo médio ao
    # realizar um pit stop não são válidos:
    if solution.get_pit() > 0 and pit_loss is None:
        raise ValueError("O número de pit stops realizados ou a perda de tempo médio ao realizar um pit stop não são válidos!")

    lap_details = build_solution_laps(solution, lap_rainfall_map)

    total_time = 0
    for i in range(1, N+1):
        lap = pd.Series(lap_details.get(i))
        
        estimated_normal_lap_time = estimate_normal_lap_time(lap, lap_reference_dataset)

        # Verifica se o valor do tempo de volta normal estimado é válido: 
        if estimated_normal_lap_time is None or pd.isna(estimated_normal_lap_time) or not math.isfinite(estimated_normal_lap_time):
            return float("inf")
            
        total_time += estimated_normal_lap_time

    pit = solution.get_pit()
    total_time += pit * pit_loss

    return total_time