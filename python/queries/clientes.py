import pyodbc
import pandas as pd


def NumComprasPorCliente(conexao):
    """
        lendo a view faturamento por mes
        
    """
    query = """ 
        SELECT * FROM analytics.vwNumComprasPorCliente
        """    
   

    return pd.read_sql(query, conexao)


def TotalGastoPorCliente(conexao):
    """
        lendo a view faturamento por mes
        
    """
    
    query = """ 
        SELECT * FROM analytics.vwTotalGastoPorCliente
        """    
    
    return  pd.read_sql(query, conexao)