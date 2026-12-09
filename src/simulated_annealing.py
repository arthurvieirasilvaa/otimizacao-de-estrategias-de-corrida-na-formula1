import random
import math
import copy

from solution import Solution
from neighborhood import generate_neighbor
from evaluation import evaluate_solution

# Constantes utilizadas:
T0 = 1000.0
ALPHA = 0.95
SA_MAX = 10

def generate_initial_solution(N):
    N = int(N)

    # Seleciona aleatoriamente o número de pit stops realizados:
    pit = random.randint(1, 5)
    
    # Seleciona aleatoriamente as voltas que os pit stops serão realizados:
    pit_laps = sorted(random.sample(range(1, N), pit))

    # Define os limites de cada stint:
    stint_limits = [0] + pit_laps + [N]

    tyre_compounds = [
        random.choice(list(Solution.VALID_COMPOUNDS))
        for _ in range(pit + 1)
    ]

    dry_compounds = {"SOFT", "MEDIUM", "HARD"}
    wet_compounds = {"INTERMEDIATE", "WET"}

    if not (set(tyre_compounds) & wet_compounds):
        if len(set(tyre_compounds) & dry_compounds) < 2:
            index = random.randrange(len(tyre_compounds))
            available = dry_compounds - {tyre_compounds[index]}
            tyre_compounds[index] = random.choice(list(available))

    stints = []
    
    for i in range(pit+1):
        stint = {
            "compound": tyre_compounds[i],
            "start_lap": int(stint_limits[i] + 1),
            "end_lap": int(stint_limits[i+1])
        }

        stints.append(stint)
            
    return Solution(stints)

def simulated_annealing(N, lap_reference_dataset, pit_loss, lap_rainfall_map):
    T = T0 # temperatura inicial
    s = generate_initial_solution(N) # solução inicial aleatória

    for stint in s.stints:
        print(
            type(stint["start_lap"]),
            type(stint["end_lap"])
        )

    s_total_time = evaluate_solution(s, N, lap_reference_dataset, pit_loss, lap_rainfall_map)

    print("Solução inicial aleatória s0:")
    s.get_solution_info()

    s_best = copy.deepcopy(s)
    s_best_total_time = s_total_time

    i = 0

    while T > 0.0:
        while i < SA_MAX:
            i += 1
            neighbor = generate_neighbor(s)

            # Ignora soluções inválidas:
            if not neighbor.is_valid(N):
                continue

            neighbor_total_time = evaluate_solution(neighbor, N, lap_reference_dataset, pit_loss, lap_rainfall_map)

            if neighbor_total_time < s_total_time:
                s = neighbor
                s_total_time = neighbor_total_time

                if neighbor_total_time < s_best_total_time:
                    s_best = copy.deepcopy(neighbor) # melhor solução até agora
                    s_best_total_time = neighbor_total_time

            elif random.random() < math.exp((s_total_time - neighbor_total_time) / T):
                s = neighbor
                s_total_time = neighbor_total_time

        T *= ALPHA # atualiza temperatura

        # Verifica se T é suficientemente pequeno, uma vez que o seu tipo é
        # float, ele nunca será 0. Forçamos que T tenha o valor 0:
        if T < 0.0000000001:
            T = 0

        i = 0

    return s_best