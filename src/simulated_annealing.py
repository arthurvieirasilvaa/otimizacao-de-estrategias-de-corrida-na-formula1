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
    """Função utilizada para gerar a solução inicial aleatória."""

    N = int(N)
    
    valid_compounds = []
    for compound in Solution.VALID_COMPOUNDS:
        if compound in Solution.MAX_TYRE_AGES:
            valid_compounds.append(compound)

    # Verifica se não há compostos de pneus válidos:
    if not valid_compounds:
        raise ValueError("Nenhum há informação sobre a idade máxima do pneu dos compostos de pneus válidos!")

    while True:
        # Seleciona aleatoriamente o número de pit stops realizados:
        pit = random.randint(1, min(5, N - 1))

        tyre_compounds = [
            random.choice(valid_compounds)
            for _ in range(pit + 1)
        ]
    
        # Verifica se não foram utilizados compostos de pneus de pista molhada:
        if not (set(tyre_compounds) & Solution.WET_COMPOUNDS):
            available_dry_compounds = (Solution.VALID_COMPOUNDS & Solution.DRY_COMPOUNDS)

            # Verifica se foram utilizados pelo menos dois compostos de pneus 
            # diferentes de pista seca:
            if len(set(tyre_compounds) & available_dry_compounds) < 2:
                # Ignora se o número de compostos de pneus diferentes de pista
                # seca for menor do que dois:
                if len(available_dry_compounds) < 2:
                    continue

                index = random.randrange(len(tyre_compounds))            
                available = available_dry_compounds - {tyre_compounds[index]}
                tyre_compounds[index] = random.choice(list(available))

        max_stint_tyre_ages = []
        for compound in tyre_compounds:
            max_stint_tyre_ages.append(Solution.MAX_TYRE_AGES[compound] + 1)

        # Ignora se a estratégia não consegue realizar todas as voltas:
        if sum(max_stint_tyre_ages) < N:
            continue

        break
    
    stint_ages = [1] * (pit + 1)
    remaining_laps = N - (pit + 1)

    while remaining_laps > 0:
        available = []
        for i in range(pit + 1):
            if stint_ages[i] < max_stint_tyre_ages[i]:
                available.append(i)

        # Verifica se não foi possível distribuir as voltas:
        if not available:
            raise ValueError("Não foi possível distribuir as voltas!")

        index = random.choice(available)
        stint_ages[index] += 1
        remaining_laps -= 1

    stints = []
    start_lap = 1

    for i in range(pit+1):
        end_lap = start_lap + stint_ages[i] - 1

        stint = {
            "compound": tyre_compounds[i],
            "start_lap": start_lap,
            "end_lap": end_lap
        }

        stints.append(stint)
        start_lap = end_lap + 1
            
    return Solution(stints)

def simulated_annealing(N, lap_reference_dataset, pit_loss, lap_rainfall_map):
    """Função utilizada para executar a Metaheurística Simulated Annealing."""

    T = T0 # temperatura inicial

    while True:
        s = generate_initial_solution(N) # solução inicial aleatória

        # Ignora soluções inválidas:
        if not s.is_valid(N):
            continue

        s_total_time = evaluate_solution(s, N, lap_reference_dataset, pit_loss, lap_rainfall_map)

        # Verifica se o tempo total da corrida da solução é válido:
        if math.isfinite(s_total_time):
            break

    print("Solução inicial aleatória s0:")
    s.get_solution_info()
    print(f"Tempo total da corrida: {s_total_time}")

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

            # Ignora soluções sem tempo total da corrida válido: 
            if not math.isfinite(neighbor_total_time):
                continue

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

    return s_best, s_best_total_time