from rich.panel import Panel
from rich import print
from rich.prompt import Prompt
from datetime import datetime
from src.models.jogador import *
from src.models.heroi import Heroi

def escolha_personagem() -> Personagem:
    classes = {cls.__name__: cls for cls in Heroi.__subclasses__()}

    lista_personagens = "\n".join(classes.keys())
    painel_personagens = Panel(f"{lista_personagens}", title=f"Personagens disponíveis", expand=False, style="cyan")
    print(painel_personagens)

    nome_personagem = Prompt.ask("[blue]Nome do seu personagem[/]")
    while(True):
        personagem_escolhido = Prompt.ask("[blue]Escolha seu personagem[/]").capitalize()
        if personagem_escolhido in classes:
            return classes[personagem_escolhido](nome=nome_personagem)
        print("[red]Opção inválida![/]")

def entrada_dados_jogador() -> Jogador:
    while True:
        nick = Prompt.ask("[blue]Informe o seu nick[/]").strip()
        if len(nick) >= 3:
            break
    while True:
        data_nascimento = Prompt.ask("[blue]Informe sua data de nascimento (DD/MM/AAA)[/]")
        try: 
            data_nascimento = datetime.strptime(data_nascimento, "%d/%m/%Y")
            data_atual = datetime.today()

            idade = data_atual.year - data_nascimento.year - ((data_atual.month, data_atual.day) < (data_nascimento.month, data_nascimento.day))
    
            if idade >= 6:
                break
        except ValueError as error:
            print(error)


    senha = Prompt.ask("[blue]Informe sua senha[/]", password=True)
    personagem = escolha_personagem()

    return Jogador(nick=nick, data_nascimento=data_nascimento, personagem=personagem, senha=senha)

def escolha_modo(batalha):
    modos = {
        "Single battle": lambda: batalha.iniciar_individual(),
        "Infinity battle": lambda: batalha.iniciar_infinity()
    }

    lista_modos = "\n".join(modos.keys())
    painel_modos = Panel(f"{lista_modos}", title=f"Modos disponíveis", expand=False, style="cyan")
    print(painel_modos)

    while(True):
        modo_escolhido = Prompt.ask("[blue]Escolha o modo[/]").capitalize()
        if modo_escolhido in modos:
            return modos[modo_escolhido]()
        print("[red]Opção inválida![/]")

def barra_hp(hp: int, hp_max: int, largura: int = 20) -> str:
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
    print(f"\n[blue]{turno}° turno[/]")
                
    heroi_panel = Panel(f"hp {heroi.hp}/{heroi.hp_max}\n{barra_hp(heroi.hp, heroi.hp_max)}", title=f"{heroi.nome}", style="dark_blue", expand=False)

    inimigo_panel = Panel(f"hp {inimigo.hp}/{inimigo.hp_max}\n{barra_hp(inimigo.hp, inimigo.hp_max)}", title=f"{inimigo.nome}", style="dark_red", expand=False)

    print(heroi_panel)
    print(inimigo_panel)
    