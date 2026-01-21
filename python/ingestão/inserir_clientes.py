
def inserir_cliente(df, conexao):
    """inserir dados na tabela oltp.Cliente 

    Args:
        df (Dataframe): dataframe com os clientes gerados
        conexao (pyodbc.Connection): conexão com a base de dados 
    """
    cursor = conexao.cursor()
    for i, row in df.iterrows():
        cursor.execute(
             "INSERT INTO oltp.Cliente (nome_cliente, data_cadastro) VALUES (?, ?)",
             (row.nome_cliente,  row.data_cadastro),
        )
    conexao.commit()
    cursor.close()


