import sqlite3

def conectar():
    return sqlite3.connect("vendas.db")

def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()
    
    # Tabela de Produtos (quem a gente vende)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        estoque INTEGER NOT NULL,
        preco REAL NOT NULL
    )
    """)
    
    # Tabela de Vendas (o registro da venda)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vendas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_produto INTEGER,
        qtd_vendida INTEGER,
        FOREIGN KEY(id_produto) REFERENCES produtos(id)
    )
    """)
    conn.commit()
    conn.close()