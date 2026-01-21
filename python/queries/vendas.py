import pyodbc
import pandas as pd


def VendasPorDia(conexao):
    """
        lendo a view da receita por mes
        
    """
    query = """ 
        SELECT * FROM analytics.vwVendasPorDia
        """    
    
    return pd.read_sql(query, conexao)


def VendasPorMes(conexao):
    """
        lendo a view das vendas por mes
        
    """

    query = """ 
        SELECT * FROM analytics.vwVendasPorMes
        """    
    
    

    return pd.read_sql(query, conexao)