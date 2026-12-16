import sqlite3
from datetime import datetime


def conectar(caminho: str = "ship.db") -> sqlite3.Connection:
    con = sqlite3.connect(caminho)
    con.execute("""
        CREATE TABLE IF NOT EXISTS dispositivos (
            mac          TEXT PRIMARY KEY,
            ip           TEXT,
            fabricante   TEXT,
            apelido      TEXT,
            confiavel    INTEGER DEFAULT 0,
            primeira_vez TEXT,
            ultima_vez   TEXT
        )
    """)
    return con


def registrar(con: sqlite3.Connection, disp: dict) -> bool:
    """Salva o aparelho. Retorna True se é a PRIMEIRA vez que ele aparece."""
    agora = datetime.now().isoformat(timespec="seconds")
    ja_existe = con.execute(
        "SELECT 1 FROM dispositivos WHERE mac = ?", (disp["mac"],)
    ).fetchone()

    if ja_existe is None:
        con.execute(
            "INSERT INTO dispositivos (mac, ip, fabricante, primeira_vez, ultima_vez) "
            "VALUES (?, ?, ?, ?, ?)",
            (disp["mac"], disp["ip"], disp["fabricante"], agora, agora),
        )
        con.commit()
        return True

    con.execute(
        "UPDATE dispositivos SET ip = ?, ultima_vez = ? WHERE mac = ?",
        (disp["ip"], agora, disp["mac"]),
    )
    con.commit()
    return False

def banco_vazio(con):
    return con.execute("SELECT COUNT(*) FROM dispositivos").fetchone()[0] == 0


def marcar_todos_confiaveis(con):
    con.execute("UPDATE dispositivos SET confiavel = 1")
    con.commit()