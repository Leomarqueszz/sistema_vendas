import sqlite3
import banco_vendas
import datetime

# Prepara o banco
banco_vendas.criar_tabelas()

def registrar_log(mensagem):
    # Cria/abre um arquivo de texto para registrar as vendas (Auditoria)
    agora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    with open("historico_vendas.txt", "a") as arquivo:
        arquivo.write(f"[{agora}] {mensagem}\n")

def cadastrar_produto():
    nome = input("Nome do produto: ").strip()
    
    # Validação: Nome não pode ser vazio
    if not nome:
        print("Erro: O nome do produto não pode ficar em branco!")
        return

    try:
        estoque = int(input("Quantidade em estoque: "))
        preco = float(input("Preço unitário: "))
    except ValueError:
        print("Erro: Quantidade e preço devem ser números.")
        return
    
    conn = banco_vendas.conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO produtos (nome, estoque, preco) VALUES (?, ?, ?)", (nome, estoque, preco))
    conn.commit()
    conn.close()
    print("Produto cadastrado!")

def registrar_venda():
    conn = banco_vendas.conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()
    
    if not produtos:
        print("Nenhum produto cadastrado.")
        conn.close()
        return

    print("\n--- PRODUTOS DISPONÍVEIS ---")
    for p in produtos:
        print(f"ID: {p[0]} | Nome: {p[1]} | Estoque: {p[2]} | Preço: R${p[3]:.2f}")
    
    try:
        id_prod = int(input("\nID do produto que deseja vender: "))
        qtd = int(input("Quantidade a vender: "))
    except ValueError:
        print("Erro: Entrada inválida.")
        conn.close()
        return
    
    cursor.execute("SELECT estoque FROM produtos WHERE id = ?", (id_prod,))
    resultado = cursor.fetchone()
    
    if resultado and resultado[0] >= qtd:
        cursor.execute("UPDATE produtos SET estoque = estoque - ? WHERE id = ?", (qtd, id_prod))
        cursor.execute("INSERT INTO vendas (id_produto, qtd_vendida) VALUES (?, ?)", (id_prod, qtd))
        conn.commit()
        
        # Chamada do Log que criamos
        registrar_log(f"Venda efetuada: ID Produto {id_prod} | Qtd: {qtd}")
        print("Venda realizada com sucesso!")
    else:
        print("Erro: Produto não encontrado ou estoque insuficiente.")
    conn.close()

# Menu principal
while True:
    print("\n--- SISTEMA DE VENDAS ---")
    print("1. Cadastrar Produto")
    print("2. Realizar Venda")
    print("3. Sair")
    op = input("Escolha uma opção: ")
    
    if op == "1": cadastrar_produto()
    elif op == "2": registrar_venda()
    elif op == "3": 
        print("Sistema encerrado.")
        break