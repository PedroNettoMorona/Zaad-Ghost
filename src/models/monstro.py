from src.models.personagem import Personagem

class Aranha(Personagem):
    def __init__(self):
        super().__init__(nome="Spinne", ataque=5, hp_max=30, speed=70, defesa=30, taxa_crit=5)

    def slow_enemy(self, value: int, enemy: Personagem):
        enemy.speed = max(1, enemy.speed - value)

    def calcular_dano(self) -> int:
        return self.aplicar_critico(self.ataque)

    def atacar(self, enemy):
        self.slow_enemy(5, enemy)

        return super().atacar(enemy)

    def defender(self) -> int:
        return self.defesa + 10

class Zumbi(Personagem):
    def __init__(self):
        super().__init__(nome="Untoter", ataque=8, hp_max=65, speed=20, defesa=40, taxa_crit=5)

    def calcular_dano(self) -> int:
        return self.aplicar_critico(self.ataque)

    def defender(self) -> int:
        return self.defesa + 20