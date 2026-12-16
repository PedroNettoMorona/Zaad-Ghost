from abc import ABC, abstractmethod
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

class Guerreiro(Personagem):
    def __init__(self, nome: str):
        super().__init__(nome=nome, ataque=10, hp_max=120, speed=35, defesa=60, taxa_crit=25)
        
    def calcular_dano(self) -> int:
        return self.aplicar_critico(self.ataque)

    def defender(self) -> int:
        return self.defesa + 25


class Mago(Personagem):
    def __init__(self, nome: str):
        super().__init__(nome=nome, ataque=12, hp_max=80, speed=65, defesa=30, taxa_crit=10)

    def calcular_dano(self) -> int:
        forca = self.aplicar_critico(self.ataque)
        if self.hp == self.hp_max:
            forca *= 1.3
        return int(forca)
        
    def defender(self) -> int:
        return self.defesa + 10


class Druida(Personagem):
    def __init__(self, nome: str):
        super().__init__(nome=nome, ataque=9, hp_max=105, speed=55, defesa=40, taxa_crit=10)

    def calcular_dano(self) -> int:
        return self.aplicar_critico(self.ataque)

    def atacar(self, enemy) -> int:
        if random() * 100 < 20:
            super().heal(int(self.ataque * 0.75))
        return super().atacar(enemy)

    def defender(self) -> int:
        return self.defesa + 20

