from src.models.personagem import Personagem
from typing import Callable
from random import random, choice

class Monstro(Personagem):
    def __init__(self, nome: str, ataque: int, hp_max: int, speed: int, defesa: int, taxa_crit: int):
        super().__init__(nome, ataque, hp_max, speed, defesa, taxa_crit)

    def acoes_disponiveis(self, inimigo: "Personagem") -> dict:
        return {
            "atacar": lambda: self.atacar(inimigo),
            "defender": lambda: self.defender(),
        }

    def escolha_ataque(self, inimigo: "Personagem") -> Callable:
        lista_acoes = self.acoes_disponiveis(inimigo)

        escolha = choice(list(lista_acoes.values()))

        return escolha
    
class Aranha(Monstro):
    def __init__(self):
        super().__init__(nome="Spinne", ataque=5, hp_max=30, speed=70, defesa=30, taxa_crit=5)

    def slow_enemy(self, value: int, enemy: Personagem):
        enemy.speed = max(1, enemy.speed - value)

    def calcular_dano_individual(self, defesa_inimigo: float) -> int:
        dano_final = super().calcular_dano(defesa_inimigo)
        return self.aplicar_critico(dano_final)

    def atacar(self, enemy):
        self.slow_enemy(5, enemy)

        return super().atacar(enemy)

    def defender_individual(self) -> int:
        return self.defesa + 10

class Zumbi(Monstro):
    def __init__(self):
        super().__init__(nome="Untoter", ataque=8, hp_max=65, speed=20, defesa=40, taxa_crit=5)

    def calcular_dano_individual(self, defesa_inimigo: float) -> int:
        dano_final = super().calcular_dano(defesa_inimigo)
        return self.aplicar_critico(dano_final)

    def defender_individual(self) -> int:
        return self.defesa + 20