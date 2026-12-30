from rich.panel import Panel
from rich.table import Table
from rich import print
from rich.prompt import Prompt
from datetime import datetime
from src.models.jogador import *
from src.models.heroi import Heroi
from src.services.validador import *
from src.services.criptografia import *
from src.data.database import *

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

        if Validador.validar_nick(nick) and not nick_existente(nick):
            break
        else:
            print(f"[red]Nick {nick} inválido ou já cadastrado![/]")

    while True:
        data_nascimento = Prompt.ask("[blue]Informe sua data de nascimento (DD/MM/AAA)[/]").strip()
        try:
            if Validador.validar_data(data_nascimento):
                break
        except ValueError as error:
            print(error)

    while True:
        senha = Prompt.ask("[blue]Informe sua senha[/]", password=True).strip()

        if Validador.validar_senha(senha):
            senha = criptografia_argon2(senha)
            break
        else:
            print(f"[red]A senha {senha} é inválida![/]")

    personagem = escolha_personagem()

    return Jogador(nick=nick, data_nascimento=data_nascimento, personagem=personagem, senha=senha)

def escolha_modo(batalha):
    modos = {
        "Single battle": lambda: batalha.iniciar_individual(),
        "Infinity battle": lambda: batalha.iniciar_infinity(),
        "Ranking": lambda: mostrar_ranking()
    }

    lista_modos = "\n".join(modos.keys())
    painel_modos = Panel(f"{lista_modos}", title=f"Modos disponíveis", expand=False, style="cyan")
    print(painel_modos)

    while True:
        modo_escolhido = Prompt.ask("[blue]Escolha o modo[/]").capitalize().strip()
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

def mostrar_ranking():
    ranking = ranking_ondas()

    ranking_table = Table(title="[bright_yellow]Ranking[/]", style="yellow2", expand=False)
    ranking_table.add_column("[bright_yellow]Nick[/]", justify="left")
    ranking_table.add_column("[bright_yellow]Personagem[/]", justify="left")
    ranking_table.add_column("[bright_yellow]Onda recorde[/]", justify="right")

    for user in ranking:
        ranking_table.add_row(user[0], user[1], str(user[2]))

    print(ranking_table)

def login_usuario() -> Jogador:
    while True:
        nick = Prompt.ask("Informe o seu nick").strip()
        dados = buscar_jogador(nick)
        if dados != None:
            break
        print("[red]Usuário não encontrado![/]")

    for i in range(5):
        senha = Prompt.ask("Informe sua senha", password=True)

        if verificar_senha_criptografada(dados[5], senha):
            classes = {cls.__name__: cls for cls in Heroi.__subclasses__()}
            personagem = classes[dados[3]](nome=dados[1])

            return Jogador(nick=dados[1], data_nascimento=dados[2], personagem=personagem, senha=dados[5])
        print("[red]Senha incorreta![/]")

    return menu_login()

def cadastro_usuario() -> Jogador:
    dados_usuario = entrada_dados_jogador()

    salvar_jogador(dados_usuario)

    return dados_usuario
    
def menu_login() -> Jogador:
    opcoes_login = {
        "Login": lambda: login_usuario(),
        "Cadastro": lambda: cadastro_usuario()
    }

    lista_opcoes_login = "\n".join(opcoes_login.keys())

    painel_opcoes_login = Panel(f"{lista_opcoes_login}", title="Opções de login", expand=False, style="cyan")
    print(painel_opcoes_login)

    while True:
        opcao_escolhida = Prompt.ask("[blue]Escolha uma opção[/]").capitalize().strip()

        if opcao_escolhida in opcoes_login.keys():
            return opcoes_login[opcao_escolhida]()

        print(f"[red]Opção inválida![/]")
