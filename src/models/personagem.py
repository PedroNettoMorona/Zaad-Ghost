from abc import ABC, abstractmethod
from typing import Callable
from random import random
from math import ceil
from dataclasses import dataclass

@dataclass
class ResultadoAcao:
    valor: int
    mensagem: str

    def __str__(self):
        return self.mensagem

class Personagem(ABC):
    def __init__(self, nome: str, ataque: int, hp_max: int, speed: int, defesa: int, taxa_crit: int):
        self.nome = nome
        self.ataque = ataque
        self._hp = hp_max
        self.hp_max = hp_max
        self.speed = speed
        self.defesa = defesa
        self.taxa_crit = taxa_crit
        self.defendendo = False

    def aplicar_critico(self, dano: int) -> int:
        if random() * 100 < self.taxa_crit:
            return int(dano * 1.5)
        return int(dano)

    def calcular_dano(self, defesa_inimigo: float) -> int:
        dano_final = self.ataque * (1 - defesa_inimigo)

        return ceil(dano_final)

    def atacar(self, enemy: "Personagem") -> int:
        defesa_inimigo = enemy.defesa
        if enemy.defendendo:
            defesa_inimigo = enemy.defender().valor
            enemy.defendendo = False
        defesa_inimigo = min(80, defesa_inimigo)
        defesa_inimigo /= 100

        dano_final = self.calcular_dano_individual(defesa_inimigo)
        
        enemy.hp -= dano_final

        return ResultadoAcao(
            dano_final,
            f"[green]{self.nome}[/] [blue]usou ataque em[/] [orange1]{enemy.nome}[/] [blue]e causou[/] [green]{dano_final}[/] [blue]de dano.[/] "
            )

    def heal(self, cura: int):
        self.hp += cura

        return ResultadoAcao(
            cura,
            f"[green]{self.nome}[/] [blue]curou[/] [green]{cura}[/] [blue]de HP.[/]"
        )

    def defender(self) -> int:
        self.defendendo = True
        return ResultadoAcao(
            self.defender_individual(),
            f"[green]{self.nome}[/] [blue]se defendeu do ataque.[/]"
        )
    
    @abstractmethod
    def acoes_disponiveis(self) -> dict:
        pass
    
    def escolha_ataque(self) -> Callable:
        pass

    def calcular_dano_individual(self) -> int:
        pass

    def defender_individual(self) -> int:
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


