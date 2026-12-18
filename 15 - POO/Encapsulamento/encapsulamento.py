class Avaliacao_property:
    def __init__(self, nome, disciplina, nota = 0):
        self.nome = nome
        self.disciplina = disciplina
        self._nota = nota # Atributo protegido, indicado pelo underscore (_)

    def get_nota(self): # Método getter
        return self._nota

    def set_nota(self, nota): # Método setter
        if 0 <= nota <= 10:
            self._nota = nota
        else:
            print("A nota deve estar entre 0 e 10.")