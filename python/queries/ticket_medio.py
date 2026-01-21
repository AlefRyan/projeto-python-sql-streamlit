import pandas as pd



def TicketMedio(conexao):
    """
        lendo a view da receita por mes
        
    """
    query = """ 
        SELECT * FROM analytics.vwTicketMedioMensal
        """    

    return pd.read_sql(query, conexao)

