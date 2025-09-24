class animal:
    def exibir_info(self, nome, especie):
        self.nome = nome
        self.especie = especie
        print(f'O nome do {self.especie} é {self.nome}')

    def comer(self, alimento):
        self.alimento = alimento
        print(f"O meu {self.especie} come bastante {self.alimento}")
