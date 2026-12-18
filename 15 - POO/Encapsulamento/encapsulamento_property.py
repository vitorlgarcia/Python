class Avaliacao:
    def __init__(self, nome, disciplina, nota = 0):
        self.nome = nome
        self.disciplina = disciplina
        self._nota = nota # Atributo protegido, indicado pelo underscore (_)

# Criando Atributo Validável
@property
def nota(self):
    return self._nota

@nota.setter
def nota(self, valor):
    if 0 <= valor <= 10:
        self._nota = valor
    else:
        print("A nota deve estar entre 0 e 10.")


# o atributo deleter permite que você defina um método para excluir o valor de um atributo. Isso é útil quando você deseja fornecer uma maneira controlada de remover ou limpar o valor de um atributo, em vez de simplesmente permitir que ele seja excluído diretamente.
@nota.deleter 
def nota(self):
    pass 