from abc import ABC, abstractmethod
from typing import Callable
from random import random

class Personagem(ABC):
    def __init__(self, nome: str, ataque: int, hp_max: int, speed: int, defesa: int, taxa_crit: int):
        self.nome = nome
        self.ataque = ataque
        self._hp = hp_max
        self.hp_max = hp_max
        self.speed = speed
        self.defesa = defesa
        self.taxa_crit = taxa_crit

    def atacar(self, enemy: "Personagem") -> int:
        dano_bruto = self.calcular_dano()
        dano_real = int(max(1, dano_bruto - (enemy.defesa // 10)))
        enemy.hp -= dano_real
        return dano_real

    def heal(self, cura: int):
        self.hp += cura

    def aplicar_critico(self, dano: int) -> int:
        if random() * 100 < self.taxa_crit:
            return int(dano * 1.5)
        return dano

    @abstractmethod
    def acoes_disponiveis(self) -> dict:
        pass
    
    def escolha_ataque(self) -> Callable:
        pass

    def calcular_dano(self) -> int:
        pass

    def defender(self) -> int:
        pass

    @property
    def hp(self):
        return self._hp
    @hp.setter
    def hp(self, valor):
        self._hp = max(0, min(valor, self.hp_max))

    @property
    def esta_vivo(self) -> bool:
        return self._hp > 0


