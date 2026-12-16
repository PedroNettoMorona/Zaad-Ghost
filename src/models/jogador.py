from src.models.personagem import Personagem

class Jogador:
    def __init__(self, nick: str, personagem: Personagem):
        self.nick = nick
        self._personagem = personagem

    @property
    def personagem(self):
        return self._personagem
    @personagem.setter
    def personagem(self, novo_personagem: Personagem):
        self._personagem = novo_personagem

