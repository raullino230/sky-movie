import sqlite3


def conectar():
    return sqlite3.connect("tutorial.db")


def criar_tabela():

    con = conectar()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS login(
        id INTEGER PRIMARY KEY,
        email TEXT UNIQUE,
        password TEXT
    )
    """)

    con.commit()
    con.close()



def cadastrar(email, senha):

    con = conectar()
    cur = con.cursor()

    try:

        cur.execute(
            """
            INSERT INTO login(email,password)
            VALUES(?,?)
            """,
            (email, senha)
        )

        con.commit()

        print("Usuário cadastrado!")

    except sqlite3.Error as erro:

        print("Erro:", erro)
        con.rollback()

    finally:
        con.close()



def login(email, senha):

    con = conectar()
    cur = con.cursor()


    cur.execute(
        """
        SELECT *
        FROM login
        WHERE email=? AND password=?
        """,
        (email, senha)
    )


    usuario = cur.fetchone()

    con.close()


    if usuario:
        print("Login realizado!")
        print(usuario)

    else:
        print("Email ou senha incorretos")



def mudar_senha(email, nova_senha):

    con = conectar()
    cur = con.cursor()

    try:

        cur.execute(
            """
            UPDATE login
            SET password=?
            WHERE email=?
            """,
            (nova_senha, email)
        )

        con.commit()

        print("Senha alterada!")

    except sqlite3.Error as erro:

        print(erro)
        con.rollback()

    finally:
        con.close()



def deletar_usuario(email):

    con = conectar()
    cur = con.cursor()

    try:

        cur.execute(
            """
            DELETE FROM login
            WHERE email=?
            """,
            (email,)
        )

        con.commit()

        print("Usuário removido")

    except sqlite3.Error as erro:

        print(erro)
        con.rollback()

    finally:
        con.close()



def mostrar_usuarios():

    con = conectar()
    cur = con.cursor()

    cur.execute(
        "SELECT email,password FROM login ORDER BY email"
    )


    usuarios = cur.fetchall()


    for usuario in usuarios:
        print(usuario)


    con.close()