# No python também existe o conceito de propriedades, que permite criar métodos getter e setter de forma mais elegante usando o decorador @property. Isso permite acessar os atributos como se fossem públicos, mas ainda assim mantendo o controle sobre o acesso e a modificação dos dados.

from encapsulamento_property import Avaliacao
from rich import print, inspect

def main():
    av1 = Avaliacao("Pedro", "Matemática")
    av1.nota = 8.0 # Modificando a nota usando o Property setter. Repare que não é necessário usar parênteses para acessar a nota, pois ela é tratada como um atributo público.
    print(f"{av1.nome} tirou {av1.nota} em {av1.disciplina}")  # Acessando a nota usando o Property getter. Observe que não é necessário usar parênteses para acessar a nota, pois ela é tratada como um atributo público.
    inspect(av1, methods=True, private=True)  # Inspecionando o objeto av1

if __name__ == "__main__":
    main()
