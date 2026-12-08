class Solution:
    """
        Classe utilizada para representar uma solução, que será uma estratégia
        completa de corrida, respeitando as restrições estabelecidas pelo
        regulamento da Fórmula 1.
    """

    VALID_COMPOUNDS = {"SOFT", "MEDIUM", "HARD", "INTERMEDIATE", "WET"}

    def __init__(self, stints):
        self.stints = stints

    def get_pit(self):
        """Função utilizada para obter o número de pit stops da solução."""

        return len(self.stints) - 1

    def get_compounds(self):
        """
            Função utilizada para retornar quais os compostos de pneus da
            solução.
        """

        compounds = []

        for stint in self.stints:
            compounds.append(stint["compound"])

        return compounds

    def get_solution_info(self):
        """"Função utilizada para imprimir as informações sobre a solução."""

        print(f"Solução: {self.get_pit()} pit stops.")
        for stint in self.stints:
            print(f"{stint['compound']}: voltas {stint['start_lap']}-{stint['end_lap']}")

    def is_valid(self, N):
        """Função utilizada para verificar se a solução é válida."""

        # Verifica se stints está vazio:
        if not self.stints:
            return False

        required_fields = {"compound", "start_lap", "end_lap"}

        for stint in self.stints:
            # Verifica se as chaves do dicionário são válidas:
            if not required_fields.issubset(stint.keys()):
                return False

            # Verifica se o composto de pneu é válidos:
            if stint["compound"] not in self.VALID_COMPOUNDS:
                return False

            # Verifca se os valores de start_lap e end_lap são inteiros:
            if not isinstance(stint["start_lap"], int) or not isinstance(stint["end_lap"], int):
                return False

            # Verifica se a primeira e a última volta são válidas:
            if stint["start_lap"] < 1 or stint["start_lap"] > stint["end_lap"] or stint["end_lap"] > N:
                return False
            
        # O primeiro stint deve começar na volta 1:
        if self.stints[0]["start_lap"] != 1:
            return False

        # O último stint deve terminar na última volta:
        if self.stints[-1]["end_lap"] != N:
            return False

        compounds = set(self.get_compounds())
        dry_compounds = {"SOFT", "MEDIUM", "HARD"}
        wet_compounds = {"INTERMEDIATE", "WET"}

        # A menos que algum composto de pneu para pista molhada tenha sido
        # utilizado, pelo menos dois compostos de pneus diferentes para pista
        # seca devem ser utilizados:
        if not (wet_compounds & compounds):
            if len(compounds & dry_compounds) < 2:
                return False

        # Verifica se as voltas dos stints são válidas:
        for i in range(len(self.stints) - 1):
            if self.stints[i]["end_lap"] + 1 != self.stints[i+1]["start_lap"]:
                return False

        return True