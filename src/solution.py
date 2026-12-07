class Solution:
    """
        Classe utilizada para representar uma solução, que será uma estratégia
        completa de corrida, respeitando as restrições estabelecidas pelo
        regulamento da Fórmula 1.
    """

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

        print(f"Solução: {self.get_pit} pit stops.")
        for stint in self.stints:
            print(f"{stint["compound"]}: voltas {stint["start_lap"]}-{stint["end_lap"]}")