from src.models.personagem import Personagem
from src.ui.prompts import MeuPrompt
from typing import Callable
from rich.prompt import Prompt
from random import random

class Heroi(Personagem):
    def __init__(self, nome: str, ataque: int, hp_max: int, speed: int, defesa: int, taxa_crit: int):
        super().__init__(nome, ataque, hp_max, speed, defesa, taxa_crit)

    def acoes_disponiveis(self, inimigo: "Personagem") -> dict:
        return {
            "atacar": lambda: self.atacar(inimigo),
            "defender": lambda: self.defender(),
            "curar": lambda: self.heal(3)
        }

    def escolha_ataque(self, inimigo: "Personagem") -> Callable:
        lista_acoes = self.acoes_disponiveis(inimigo)
        escolha = MeuPrompt.ask("Ação", choices=list(lista_acoes.keys()))

        return lista_acoes[escolha]

class Guerreiro(Heroi):
    def __init__(self, nome: str):
        super().__init__(nome=nome, ataque=10, hp_max=120, speed=35, defesa=60, taxa_crit=25)
        
    def calcular_dano_individual(self, defesa_inimigo: float) -> int:
        dano_final = super().calcular_dano(defesa_inimigo)
        dano_final = self.aplicar_critico(dano_final)

        return max(1, dano_final)

    def defender_individual(self) -> int:
        return self.defesa + 25

class Mago(Heroi):
    def __init__(self, nome: str):
        super().__init__(nome=nome, ataque=12, hp_max=80, speed=65, defesa=30, taxa_crit=10)

    def calcular_dano_individual(self, defesa_inimigo: float) -> int:
        dano_final = super().calcular_dano(defesa_inimigo)
        if self.hp == self.hp_max:
            dano_final *= 1.3
        dano_final = self.aplicar_critico(dano_final)
        return dano_final
        
    def defender_individual(self) -> int:
        return self.defesa + 10

class Druida(Heroi):
    def __init__(self, nome: str):
        super().__init__(nome=nome, ataque=9, hp_max=105, speed=55, defesa=40, taxa_crit=10)

    def calcular_dano_individual(self, defesa_inimigo: float) -> int:
        dano_final = super().calcular_dano(defesa_inimigo)
        return self.aplicar_critico(dano_final)

    def atacar(self, enemy) -> int:
        if random() * 100 < 20:
            super().heal(int(self.ataque * 0.75))
        return super().atacar(enemy)

    def defender_individual(self) -> int:
        return self.defesa + 20
