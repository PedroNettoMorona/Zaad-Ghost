from rich.panel import Panel
from rich import print
from rich.prompt import Prompt
from src.models.jogador import *
from src.models.heroi import Heroi

def escolha_personagem() -> Personagem:
    classes = {cls.__name__: cls for cls in Heroi.__subclasses__()}

    lista_personagens = "\n".join(classes.keys())
    painel_personagens = Panel(f"{lista_personagens}", title=f"Personagens disponíveis", expand=False, style="dark_blue")
    print(painel_personagens)

    nome_personagem = Prompt.ask("[blue]Nome do seu personagem[/]")
    while(True):
        escolha = Prompt.ask("[blue]Escolha seu personagem[/]").capitalize()
        if escolha in classes:
            return classes[escolha](nome=nome_personagem)
        print("[red]Opção inválida![/]")

def entrada_dados_jogador() -> Jogador:
    nick = Prompt.ask("[blue]Informe o seu nick[/]")
    data_nascimento = Prompt.ask("[blue]Informe sua data de nascimento (DD/MM/AAA)[/]")
    senha = Prompt.ask("[blue]Informe sua senha[/]", password=True)
    personagem = escolha_personagem()

    return Jogador(nick=nick, data_nascimento=data_nascimento, personagem=personagem, senha=senha)

def barra_hp(hp: int, hp_max: int, largura: int =20) -> str:
    if hp_max != 0:
        proporcao = hp / hp_max
        vida_restante = int(largura * proporcao)
        vida_perdida = int(largura - vida_restante)
        cor = ""
        if proporcao >= 0.5:
            cor = "[green]"
        elif 0.5 > proporcao > 0.2:
            cor = "[yellow]"
        else:
            cor = "[red]"

        barra_de_hp = (f"{cor}█[/]" * vida_restante) + (f"[gray]░[/]" * vida_perdida)
        return barra_de_hp

def status_batalha(turno: int, heroi: Personagem, inimigo: Personagem):
    print(f"[blue]{turno}° turno[/]")
                
    heroi_panel = Panel(f"hp {heroi.hp}/{heroi.hp_max}\n{barra_hp(heroi.hp, heroi.hp_max)}", title=f"{heroi.nome}", style="dark_blue", expand=False)

    inimigo_panel = Panel(f"hp {inimigo.hp}/{inimigo.hp_max}\n{barra_hp(inimigo.hp, inimigo.hp_max)}", title=f"{inimigo.nome}", style="dark_red", expand=False)

    print(heroi_panel)
    print(inimigo_panel)
    