from src.models.personagem import Personagem
from src.models.heroi import *
from src.models.monstro import *
from src.ui.terminal import status_batalha
from random import choice
from typing import Callable
from rich.prompt import Prompt
from rich import print
from rich.panel import Panel

class Batalha:
    def __init__(self, heroi: Personagem, inimigo: Personagem = None):
        self.heroi = heroi
        self.inimigo = inimigo if inimigo is not None else choice(Monstro.__subclasses__())()
        self.onda = 0
        self.turno = 0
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
        resultado = acao()
        print(f"\n{resultado}")

    def iniciar_individual(self):
        while self.heroi.esta_vivo and self.inimigo.esta_vivo:
            self.turno += 1
            
            status_batalha(self.turno, self.heroi, self.inimigo)
            
            primeiro = self.definir_prioridade()[0]
            segundo = self.definir_prioridade()[1]

            acao_primeiro = primeiro.escolha_ataque(segundo)
            
            acao_segundo = segundo.escolha_ataque(primeiro)

            self.execucao_ataque(acao_primeiro)
            if segundo.esta_vivo:
                self.execucao_ataque(acao_segundo)       

        if self.heroi.esta_vivo:
            self.vencedor = self.heroi
        else:
            self.vencedor = self.inimigo

        print(f"\n[blue]Após o {self.turno}° turno [green]{self.vencedor.nome}[/] vence a batalha![/]")

    def iniciar_infinity(self):

        while self.heroi.esta_vivo:
            self.onda += 1

            proxima_batalha = Batalha(self.heroi)
            print(f"\n[blue]ONDA {self.onda}[/]")
            proxima_batalha.iniciar_individual()

            if self.heroi.esta_vivo:
                self.heroi.heal(5)

        print(f"\n[blue]Parabéns você chegou até a onda [green]{self.onda}[/].[/]")

            