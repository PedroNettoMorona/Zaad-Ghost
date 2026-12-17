from src.models.personagem import Personagem
from src.models.heroi import *
from src.models.monstro import *
from rich.prompt import Prompt
from random import choice
from typing import Callable
from rich import print

class Batalha:
    def __init__(self, heroi: Personagem, inimigo: Personagem):
        self.heroi = heroi
        self.inimigo = inimigo
        self.turno = 1
        self.vencedor = None

    def definir_prioridade(self) -> list:
        lista_prioridade = []
        
        if self.heroi.speed >= self.inimigo.speed:
            lista_prioridade.append(self.heroi)
            lista_prioridade.append(self.inimigo)
        else:
            lista_prioridade.append(self.inimigo)
            lista_prioridade.append(self.heroi)
        
        return lista_prioridade

    def execucao_ataque(self, acao: Callable):
        acao()

    def iniciar(self):
        while self.heroi.esta_vivo and self.inimigo.esta_vivo:
            primeiro = self.definir_prioridade()[0]
            segundo = self.definir_prioridade()[1]

            acao_primeiro = primeiro.escolha_ataque(segundo)
            self.execucao_ataque(acao_primeiro)
            if segundo.esta_vivo:
                acao_segundo = segundo.escolha_ataque(primeiro)
                self.execucao_ataque(acao_segundo)

            print(f"[green]{self.heroi.nome}: {self.heroi.hp} hp[/] | [orange1]{self.inimigo.nome}: {self.inimigo.hp} hp[/]")