from src.models.personagem import Personagem

class Jogador:
    def __init__(self, nick: str, data_nascimento: str, personagem: Personagem, senha: str):
        self.nick = nick
        self.data_nascimento = data_nascimento
        self._personagem = personagem
        self.senha = senha

    @property
    def personagem(self):
        return self._personagem
    @personagem.setter
    def personagem(self, novo_personagem: Personagem):
        self._personagem = novo_personagem

