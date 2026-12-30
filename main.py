from src.ui.terminal import  menu_login, escolha_modo
from src.engine.batalha import Batalha
from src.models.monstro import *
from src.data.database import *

criar_db()

player1 = menu_login()
# print(f"{player1.nick} usa o personagem {player1.personagem} cujo nome é {player1.personagem.nome}")

battle = Batalha(player1.personagem)

escolha_modo(battle)

if battle.onda > 0:
    update_recorde_ondas(player1, battle.onda)