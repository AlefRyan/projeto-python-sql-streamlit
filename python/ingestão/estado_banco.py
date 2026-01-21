from pandas import read_sql


def df_id_venda(conn):
    """
    esta função serve para puxat os ID's vendas já cadastrados
    """
    
    query = """
    SELECT 
        id_venda
    FROM oltp.Venda
    """

    return read_sql(query, conn)


def df_id_produto(conn):
    """
    esta função serve para puxat os ID's produtos já cadastrados
    """
    
    query1 = """

        SELECT 
            id_produto
        FROM oltp.Produto
        """
        
    return read_sql(query1, conn)


def df_id_item_venda(conn):
    """
    esta função serve para puxat os ID's vendas e produtos, que por definição é o próprio identificidaro do tem venda
    não deverá haver um conjunto de ID's de venda e produto iguais em diferentes linhas
    """
    query2 = """

        SELECT 
            id_venda,
            id_produto
        FROM oltp.ItemVenda
        """
        
    return read_sql(query2, conn)


# clientes cadastrados

def df_id_cliente(conn):
    query = """

    SELECT 
        id_cliente
    FROM oltp.Cliente
    """

    return read_sql(query, conn)
