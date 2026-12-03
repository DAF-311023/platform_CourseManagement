import sqlite3
from sqlite3 import Error

### conexão com o banco de dados
def conectar():
    try:
        conn = sqlite3.connect("data.db")
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn
    except Error as e:
        print(e)
        return None


### criação das tabelas
#Aqui cada tabela é um objeto em uma lista
TABELAS = [
    """ CREATE TABLE IF NOT EXISTS usuarios (
            id_usuario      INTEGER PRIMARY KEY,
            nome            TEXT NOT NULL,
            email           TEXT NOT NULL UNIQUE,
            senha_hash      TEXT NOT NULL,
            perfil          TEXT NOT NULL,
            cpf             TEXT UNIQUE,
            telefone        TEXT UNIQUE,
            data_nascimento TEXT,
            data_cadastro   TEXT NOT NULL DEFAULT CURRENT_DATE
        ); """,

    """ CREATE TABLE IF NOT EXISTS alunos (
            id_usuario         INTEGER PRIMARY KEY
                               REFERENCES usuarios(id_usuario) ON DELETE CASCADE,
            registro_academico TEXT NOT NULL UNIQUE
        ); """,

    """ CREATE TABLE IF NOT EXISTS professores (
            id_usuario   INTEGER PRIMARY KEY
                         REFERENCES usuarios(id_usuario) ON DELETE CASCADE,
            area_atuacao TEXT
        ); """,

    """ CREATE TABLE IF NOT EXISTS cursos (
            id_curso      INTEGER PRIMARY KEY,
            nome          TEXT NOT NULL,
            descricao     TEXT,
            carga_horaria INTEGER NOT NULL,
            id_professor  INTEGER REFERENCES professores(id_usuario) ON DELETE RESTRICT
        ); """,

    """ CREATE TABLE IF NOT EXISTS horarios_cursos (
            id_horario_curso INTEGER PRIMARY KEY,
            id_curso         INTEGER NOT NULL
                             REFERENCES cursos(id_curso) ON DELETE CASCADE,
            dia_semana       TEXT NOT NULL,
            hora_inicio      TEXT NOT NULL,  -- formato 'HH:MM'
            hora_fim         TEXT NOT NULL,
            CHECK (hora_fim > hora_inicio)
        ); """,

    """ CREATE TABLE IF NOT EXISTS matriculas (
            id_matricula   INTEGER PRIMARY KEY,
            id_aluno       INTEGER NOT NULL REFERENCES alunos(id_usuario) ON DELETE RESTRICT,
            id_curso       INTEGER NOT NULL REFERENCES cursos(id_curso)   ON DELETE RESTRICT,
            data_matricula TEXT NOT NULL DEFAULT CURRENT_DATE,
            UNIQUE (id_aluno, id_curso)
        ); """,

    """ CREATE TABLE IF NOT EXISTS notas (
            id_nota      INTEGER PRIMARY KEY,
            id_matricula INTEGER NOT NULL
                         REFERENCES matriculas(id_matricula) ON DELETE CASCADE,
            avaliacao    TEXT NOT NULL,  -- ex.: 'Prova 1', 'Trabalho final'
            peso         INTEGER NOT NULL CHECK (peso > 0),
            valor        REAL NOT NULL,
            UNIQUE (id_matricula, avaliacao)
        ); """,
]


def criar_tabelas():
    """Cria todas as tabelas. Retorna True se o banco era novo (sem 'usuarios')."""
    conn = None #conexão sempre começa vazia e depoiis tenta fazer
    try:
        conn   = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'usuarios'")
        banco_novo = cursor.fetchone() is None

        for sql in TABELAS:
            cursor.execute(sql)

        conn.commit()
        return banco_novo
    except Error as e:
        print(e)
        if conn:
            conn.rollback()
    finally:
        if conn:
            conn.close()


if __name__ == "__main__": #teste de criação
    if criar_tabelas():
        print("Banco criado com sucesso.")
    else:
        print("Banco já existia; tabelas verificadas.")