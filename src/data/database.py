import sqlite3
from rich import print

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
        print(f"[red]erro[/]")
        return False

def nick_existente(nick: str) -> bool:
    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.cursor()

            comando_sql = """
            SELECT 1 FROM tb_jogadores WHERE nick = ?"""

            cursor.execute(comando_sql, (nick,))

            return cursor.fetchone() is not None
    except sqlite3.Error as erro:
        print(f"[red]erro[/]")
        return False

def salvar_jogador(nick: str, data_nascimento: str, personagem: str, senha: str) -> bool:
    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.cursor()

            comando_sql = """
            INSERT INTO tb_jogadores (nick, data_nascimento, personagem, senha) VALUES (?, ?, ?, ?)"""

            cursor.execute(comando_sql, (nick, data_nascimento, personagem, senha,))
    except sqlite3.IntegrityError as erro:
        print("[red]Nick já cadastrado[/]")
        return False
    except sqlite3.Error as erro:
        print(f"[red]erro[/]")
        return False

def buscar_jogador(nick: str):
    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.cursor()

            comando_sql = """
            SELECT * FROM tb_jogadores WHERE nick = ?"""

            return cursor.fetchone(comando_sql, (nick,))
    except sqlite3.Error as erro:
        print(f"[red]erro[/]")
        return False

def update_recorde_ondas(nick: str, onda: int):
    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.cursor()

            comando_sql = """
            UPDATE tb_jogadores SET recorde_ondas = ? WHERE nick = ? AND recorde_ondas < ?"""

            cursor.execute(comando_sql, (onda, nick, onda,))
    except sqlite3.Error as erro:
        print(f"[red]erro[/]")
        return False

def ranking_ondas():
    try:
        with sqlite3.connect(DB_PATH) as db:
            cursor = db.cursor()

            comando_sql = """
            """
    except sqlite3.Error as erro:
        print(f"[red]erro[/]")
        return False