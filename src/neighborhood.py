import random

from solution import Solution

def select_tyre_compound(solution):
    """
        Função utilizada para selecionar aleatoriamente um stint e alterar o 
        composto de pneu utilizado.
    """

    new_stints = [stint.copy() for stint in solution.stints]

    # Verifica se não há stints para alterar o composto de pneu utilizado:
    if not new_stints:
        return Solution(new_stints)

    # Seleciona o índice aleatório de um stint:
    stint_index = random.randint(0, len(new_stints)-1)

    # Obtém o composto de pneu utilizado no stint:
    current_tyre_compound = new_stints[stint_index]["compound"]

    # Obtém os compostos de pneus disponíveis:
    available_tyre_compounds = list(Solution.VALID_COMPOUNDS - {current_tyre_compound})

    # Verifica se não há compostos de pneus disponíveis:
    if not available_tyre_compounds:
        return Solution(new_stints)

    # Seleciona um composto de pneu aleatoriamente:
    random_tyre_compound = random.choice(available_tyre_compounds)

    # Altera o composto de pneu do stint:
    new_stints[stint_index]["compound"] = random_tyre_compound

    return Solution(new_stints)

def select_pit_stop_lap(solution):
    """Função utilizada para alterar a volta que um pit stop foi realizado."""

    new_stints = [stint.copy() for stint in solution.stints]

    # Verifica se há um pit stop na solução:
    if len(new_stints) < 2:
        return Solution(new_stints)

    # Seleciona o índice aleatório de um pit stop:
    pit_stop_index = random.randint(0, len(new_stints)-2)

    # Obtém start_lap que o pit foi realizado:
    min_lap = new_stints[pit_stop_index]["start_lap"]

    # Obtém end_lap que o pit stop seguinte foi realizado:
    max_lap = new_stints[pit_stop_index+1]["end_lap"] - 1

    # Seleciona uma volta aleatoriamente:
    new_lap = random.randint(min_lap, max_lap)

    # Altera start_lap que o pit stop foi realizado:
    new_stints[pit_stop_index]["end_lap"] = new_lap

    # Altera end_lap que o pit stop seguinte foi realizado:
    new_stints[pit_stop_index+1]["start_lap"] = new_lap + 1

    return Solution(new_stints)

def add_pit_stop_count(solution):
    """Função utilizada para tentar adicionar um novo pit stop."""

    new_stints = [stint.copy() for stint in solution.stints]

    # Verifica se a solução atingiu o limite máximo de pit stops:
    if solution.get_pit() >= 5:
        return Solution(new_stints)

    available_stints = []
    for i, stint in enumerate(new_stints):
        # Verifica se o composto de pneu foi utilizado em mais de uma volta:
        if stint["end_lap"] - stint["start_lap"] >= 1:
            available_stints.append(i)

    # Verifica se não há stints disponíveis para adicionar pit stops:
    if not available_stints:
        return Solution(new_stints)

    # Seleciona o índice aleatório de um stint:
    stint_index = random.choice(available_stints)
    stint = new_stints[stint_index]

    # Seleciona aleatoriamente a volta que o novo pit stop vai ser adicionado:
    split_lap = random.randint(stint["start_lap"], stint["end_lap"]-1)

    # Obtém o primeiro stint:
    first_stint = {
        "compound": stint["compound"],
        "start_lap": stint["start_lap"],
        "end_lap": split_lap
    }

    # Obtém os compostos de pneus disponíveis:
    available_tyre_compounds = list(Solution.VALID_COMPOUNDS - {stint["compound"]})

    # Verifica se não há compostos de pneus disponíveis:
    if not available_tyre_compounds:
        return Solution(new_stints)

    # Seleciona um composto de pneu aleatoriamente:
    random_tyre_compound = random.choice(available_tyre_compounds)

    # Obtém o segundo stint:
    second_stint = {
        "compound": random_tyre_compound,
        "start_lap": split_lap + 1,
        "end_lap": stint["end_lap"]
    }

    # Altera o stint:
    new_stints[stint_index:stint_index+1] = [first_stint, second_stint]

    return Solution(new_stints)

def remove_pit_stop_count(solution):
    """Função utilizada para tentar remover um pit stop."""

    new_stints = [stint.copy() for stint in solution.stints]
    
    # Verifica se a solução não tem o limite mínimo de pit stops:
    if solution.get_pit() <= 1:
        return Solution(new_stints)

    # Seleciona o índice aleatório de um pit stop:
    pit_stop_index = random.randint(0, len(new_stints)-2)

    first_stint = new_stints[pit_stop_index] # obtém o primeiro stint
    second_stint = new_stints[pit_stop_index+1] # obtém o segundo stint

    # Seleciona um composto de pneu aleatoriamente dos stints:
    random_tyre_compound = random.choice([first_stint["compound"], second_stint["compound"]])

    # Faz o merge dos stints:
    merged_stint = {
        "compound": random_tyre_compound,
        "start_lap": first_stint["start_lap"],
        "end_lap": second_stint["end_lap"]
    }

    # Altera o stint:
    new_stints[pit_stop_index:pit_stop_index+2] = [merged_stint]

    return Solution(new_stints)

def select_pit_stop_count(solution):
    """"Função utilizada para adicionar ou remover um pit stop."""

    pit = solution.get_pit()

    # Verifica se a solução não tem o limite mínimo de pit stops e adiciona um
    # novo pit stop:
    if pit <= 1:
        return add_pit_stop_count(solution)

    # Verifica se a solução atingiu o limite máximo de pit stops e remove um
    # pit stop:
    if pit >= 5:
        return remove_pit_stop_count(solution)

    # Adiciona um novo pit stop ou remove um pit stop aleatoriamente:
    if random.random() < 0.5:
        return add_pit_stop_count(solution)

    return remove_pit_stop_count(solution)

def generate_neighbor(solution):
    """
        Função utilizada para gerar a vizinhança de uma solução, selecionando 
        aleatoriamente um dos operadores de vizinhança.
    """

    # Operadores de vizinhança definidos:
    operators = [select_tyre_compound, select_pit_stop_lap, select_pit_stop_count] 
 
    # Seleciona aleatoriamente um dos operadores de vizinhança:
    operator = random.choice(operators)

    return operator(solution)