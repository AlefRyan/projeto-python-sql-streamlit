import pyodbc
import pandas as pd

def FaturamentoMes(conexao):
    """
        lendo a view faturamento por mes
        
    """

    query = """ 
        SELECT * FROM analytics.vwFaturamento
        """    
  

    return pd.read_sql(query, conexao)

