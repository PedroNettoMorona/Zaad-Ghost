import sqlite3
from rich import print
from src.models.jogador import Jogador

DB_PATH = "src/data/zaad_ghost.db"

def criar_db() -> bool:
    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.cursor()

            comando_sql = """
                CREATE TABLE IF NOT EXISTS tb_jogadores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nick TEXT UNIQUE NOT NULL,
                data_nascimento DATE NOT NULL,
                personagem TEXT NOT NULL,
                recorde_ondas INTEGER DEFAULT 0,
                senha TEXT NOT NULL
                );"""
            
            cursor.execute(comando_sql)
            db.commit()

            return True

    except sqlite3.Error as erro:
        print(f"[red]{erro}[/]")
        return False

def nick_existente(nick: str) -> bool:
    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.cursor()

            comando_sql = """
            SELECT 1 FROM tb_jogadores WHERE nick = ?;"""

            cursor.execute(comando_sql, (nick,))

            return cursor.fetchone() is not None
    except sqlite3.Error as erro:
        print(f"[red]{erro}[/]")
        return False

def salvar_jogador(jogador: Jogador) -> bool:
    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.cursor()

            comando_sql = """
            INSERT INTO tb_jogadores (nick, data_nascimento, personagem, senha) VALUES (?, ?, ?, ?);"""

            cursor.execute(comando_sql, (jogador.nick, jogador.data_nascimento, type(jogador.personagem).__name__, jogador.senha,))

            db.commit()

            return True
    except sqlite3.IntegrityError as erro:
        print("[red]Nick já cadastrado[/]")
        return False
    except sqlite3.Error as erro:
        print(f"[red]{erro}[/]")
        return False

def buscar_jogador(nick: str):
    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.cursor()

            comando_sql = """
            SELECT * FROM tb_jogadores WHERE nick = ?;"""

            cursor.execute(comando_sql, (nick,))

            return cursor.fetchone()
    except sqlite3.Error as erro:
        print(f"[red]{erro}[/]")
        return False

def update_recorde_ondas(jogador: Jogador, onda: int):
    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.cursor()

            comando_sql = """
            UPDATE tb_jogadores SET recorde_ondas = ? WHERE nick = ? AND recorde_ondas < ?;"""

            cursor.execute(comando_sql, (onda, jogador.nick, onda,))

            db.commit()

            return True
    except sqlite3.Error as erro:
        print(f"[red]{erro}[/]")
        return False

def ranking_ondas():
    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.cursor()

            comando_sql = """
            SELECT nick, personagem, recorde_ondas FROM tb_jogadores ORDER BY recorde_ondas DESC LIMIT 10;"""

            cursor.execute(comando_sql)

            return cursor.fetchall()
    except sqlite3.Error as erro:
        print(f"[red]{erro}[/]")
        return False