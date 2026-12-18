# O encapsulamento no Python é uma das características da programação orientada a objetos (POO) que permite restringir o acesso direto aos atributos e métodos de uma classe. Isso ajuda a proteger os dados internos da classe e a controlar como eles são acessados e modificados.

# Basicamente, o encapsulamento é implementado utilizando convenções de nomenclatura para indicar a visibilidade dos atributos e métodos. Em Python, existem três níveis principais de encapsulamento:
# 1. Público (Public): Atributos e métodos públicos podem ser acessados de qualquer lugar, tanto dentro quanto fora da classe. Eles são definidos sem nenhum prefixo especial.
# 2. Protegido (Protected): Atributos e métodos protegidos são indicados com um único underscore (_) antes do nome. Eles podem ser acessados dentro da classe e em subclasses, mas não devem ser acessados diretamente fora dessas classes.
# 3. Privado (Private): Atributos e métodos privados são indicados com dois underscores (__) antes do nome. Eles não podem ser acessados diretamente fora da classe, e o Python realiza um name mangling para dificultar o acesso direto a esses atributos.

# O python tem a filosofia de que "somos todos adultos aqui", então ele não impede o acesso a atributos protegidos ou privados, mas sim desencoraja o acesso direto a eles. No entanto, é uma boa prática seguir essas convenções para manter a integridade dos dados e a clareza do código.

# Os métodos getter e setter são usados para acessar e modificar atributos protegidos ou privados de forma controlada. Um método getter retorna o valor do atributo, enquanto um método setter permite definir o valor do atributo, geralmente com validação.

# No python também existe o conceito de propriedades, que permite criar métodos getter e setter de forma mais elegante usando o decorador @property. Isso permite acessar os atributos como se fossem públicos, mas ainda assim mantendo o controle sobre o acesso e a modificação dos dados.

from encapsulamento import Avaliacao
from encapsulamento_property import Avaliacao
from rich import print, inspect

def main():
    av1 = Avaliacao("Pedro", "Matemática")
    av1.set_nota(8.0)  # Modificando a nota usando o setter
    print(f"{av1.nome} tirou {av1.get_nota()} em {av1.disciplina}")  # Acessando a nota usando o getter
    inspect(av1, methods=True, private=True)  # Inspecionando o objeto av1

if __name__ == "__main__":
    main()

