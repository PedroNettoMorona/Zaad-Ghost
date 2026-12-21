from src.ui.terminal import entrada_dados_jogador
from src.engine.batalha import Batalha
from src.models.monstro import *

player1 = entrada_dados_jogador()
# print(f"{player1.nick} usa o personagem {player1.personagem} cujo nome é {player1.personagem.nome}")

inimigo1 = Aranha()

b1 = Batalha(player1.personagem, inimigo1)

b1.iniciar_infinity()