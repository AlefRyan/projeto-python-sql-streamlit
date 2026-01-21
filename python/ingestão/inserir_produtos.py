
def inserir_produto(df, conexao):
    """inserir produtos na tabela oltp.Produto

    Args:
        df (Dataframe): um dataframe do catálogo
        conexao (pyodbc.Connection): conexão criada com a de dadps
    """
 
    cursor = conexao.cursor()
    for i, row in df.iterrows():
        cursor.execute(
            "INSERT INTO oltp.Produto (nome_produto, preco, status) VALUES (?,?,?)",
            (row.nome_produto, float(row.preco), row.status),
        )
    conexao.commit()
    cursor.close()
