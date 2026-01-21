from python.conexao.conecte_database import conecte_database
import pandas as pd


def inserir_venda(df, conexao):
    """Inserir venda

    Args:
        df (Dataframe): dataframe com as vendas 
        conexao (pyodbc.Connection): Conexão com o banco de dados
    """
    
    cursor = conexao.cursor()
    for i, row in df.iterrows():
        cursor.execute(
            "INSERT INTO oltp.Venda (id_cliente, data_hora) VALUES (?, ?)",
            (row.id_cliente, row.data_hora),
        )
    conexao.commit()
    cursor.close()
    


def inserir_item_venda(df, conexao):
    """Inserir item venda na tabela oltp.ItemVenda

    Args:
        df (Dataframe): dataframe com os item venda
        conexao (pyodbc.Connection): Conexão com o banco de dados
    """
    cursor = conexao.cursor()
    for i, row in df.iterrows():
        cursor.execute(
            "INSERT INTO oltp.ItemVenda (id_venda, id_produto, quantidade, preco) VALUES (?,?,?,?)",
            (int(row.id_venda), int(row.id_produto), int(row.quantidade), float(row.preco)),
        )
    conexao.commit()
    cursor.close()




