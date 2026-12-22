from src.ui.terminal import entrada_dados_jogador, escolha_modo
from src.engine.batalha import Batalha
from src.models.monstro import *

player1 = entrada_dados_jogador()
# print(f"{player1.nick} usa o personagem {player1.personagem} cujo nome é {player1.personagem.nome}")

battle = Batalha(player1.personagem)

escolha_modo(battle)