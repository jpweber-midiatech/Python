from datetime import date
import mysql.connector

class Produto:
    def __init__(self, id, nome, descricao, quantidade, preco):
        self.id = id
        self.nome = nome
        self.descricao = descricao
        self.quantidade = quantidade
        self.preco = preco

class Venda:
    def __init__(self, id, produto_id, quantidade_vendida, data_venda):
        self.id = id
        self.produto_id = produto_id
        self.quantidade_vendida = quantidade_vendida
        self.data_venda = data_venda


def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="senha",
        database="LojaEstoque"
    )

def cadastrar_produto(produto):
    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    INSERT INTO Produtos (Nome, Descricao, Quantidade, Preco)
    VALUES (%s, %s, %s, %s)
    """
    valores = (produto.nome, produto.descricao, produto.quantidade, produto.preco)

    cursor.execute(sql, valores)
    conexao.commit()

    cursor.close()
    conexao.close()

def listar_produtos():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM Produtos")
    produtos = cursor.fetchall()

    for p in produtos:
        print(p)

    cursor.close()
    conexao.close()

def atualizar_quantidade(produto_id, nova_quantidade):
    conexao = conectar()
    cursor = conexao.cursor()

    sql = "UPDATE Produtos SET Quantidade = %s WHERE ID = %s"
    cursor.execute(sql, (nova_quantidade, produto_id))

    conexao.commit()
    cursor.close()
    conexao.close()

def remover_produto(produto_id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("DELETE FROM Produtos WHERE ID = %s", (produto_id,))

    conexao.commit()
    cursor.close()
    conexao.close()


def registrar_venda(produto_id, quantidade_vendida):
    conexao = conectar()
    cursor = conexao.cursor()

    # Registrar venda
    sql_venda = """
    INSERT INTO Vendas (ProdutoID, QuantidadeVendida, DataVenda)
    VALUES (%s, %s, %s)
    """
    cursor.execute(sql_venda, (produto_id, quantidade_vendida, date.today()))

    # Atualizar estoque
    sql_estoque = """
    UPDATE Produtos
    SET Quantidade = Quantidade - %s
    WHERE ID = %s
    """
    cursor.execute(sql_estoque, (quantidade_vendida, produto_id))

    conexao.commit()
    cursor.close()
    conexao.close()
