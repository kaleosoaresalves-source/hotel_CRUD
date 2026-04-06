import sqlite3
import uuid

DB_NAME = "hotel.db"

def conectar():
    return sqlite3.connect(DB_NAME)


# --------- CRIAÇÃO DAS TABELAS ---------
conn = conectar()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id TEXT PRIMARY KEY,
    nome TEXT,
    telefone TEXT,
    email TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS quartos (
    numero INTEGER PRIMARY KEY,
    tipo TEXT,
    preco REAL,
    disponivel INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS reservas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id TEXT,
    quarto_numero INTEGER,
    checkin TEXT,
    checkout TEXT,
    status TEXT,
    FOREIGN KEY(cliente_id) REFERENCES clientes(id),
    FOREIGN KEY(quarto_numero) REFERENCES quartos(numero)
)
""")

conn.commit()
conn.close()

print("Banco criado com sucesso!")


# --------- CLASSES ---------
class Cliente:
    def __init__(self, nome, telefone, email, id=None):
        self.id = id if id else str(uuid.uuid4())
        self.nome = nome
        self.telefone = telefone
        self.email = email


class Quarto:
    def __init__(self, numero, tipo, preco, disponivel=1):
        self.numero = numero
        self.tipo = tipo
        self.preco = preco
        self.disponivel = disponivel


class Reserva:
    def __init__(self, cliente_id, quarto_numero, checkin, checkout, status="ativo"):
        self.cliente_id = cliente_id
        self.quarto_numero = quarto_numero
        self.checkin = checkin
        self.checkout = checkout
        self.status = status


# --------- GERENCIADOR ---------
class GerenciadorDeReservas:

    # --------- CLIENTES ---------
    def adicionar_cliente(self, cliente):
        conne = conectar()
        cursor = conne.cursor()

        cursor.execute("""
            INSERT INTO clientes VALUES (?, ?, ?, ?)
        """, (cliente.id, cliente.nome, cliente.telefone, cliente.email))

        conne.commit()
        conne.close()

    def listar_clientes(self):
        conne = conectar()
        cursor = conne.cursor()

        cursor.execute("SELECT * FROM clientes")
        dados = cursor.fetchall()

        conne.close()
        return dados

    # --------- QUARTOS ---------
    def adicionar_quarto(self, quarto):
        conne = conectar()
        cursor = conne.cursor()

        cursor.execute("""
            INSERT INTO quartos (numero, tipo, preco, disponivel)
            VALUES (?, ?, ?, ?)
        """, (quarto.numero, quarto.tipo, quarto.preco, quarto.disponivel))

        conne.commit()
        conne.close()

    def listar_quartos(self):
        conne = conectar()
        cursor = conne.cursor()

        cursor.execute("SELECT * FROM quartos")
        dados = cursor.fetchall()

        conne.close()
        return dados


#  -------------parte mysql-----------------


# CREATE DATABASE hotel;
# USE hotel;

# CREATE TABLE clientes (
#     id VARCHAR(36) PRIMARY KEY,
#     nome VARCHAR(100),
#     telefone VARCHAR(20),
#     email VARCHAR(100)
# );

# CREATE TABLE quartos (
#     numero INT PRIMARY KEY,
#     tipo VARCHAR(50),
#     preco DECIMAL(10,2),
#     disponivel BOOLEAN
# );

# CREATE TABLE reservas (
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     cliente_id VARCHAR(36),
#     quarto_numero INT,
#     checkin DATE,
#     checkout DATE,
#     status VARCHAR(20),
#     FOREIGN KEY (cliente_id) REFERENCES clientes(id),
#     FOREIGN KEY (quarto_numero) REFERENCES quartos(numero)
# );