## lendo views 
import pyodbc
import pandas as pd


def ReceitaPorProduto(conexao):
    """
        lendo a view de compras pro produto
        
    """
    query = """ 
        SELECT * FROM analytics.vwReceitaPorProduto
        """    

    return pd.read_sql(query, conexao)



def QtdVendidaPorProd(conexao):
    """
        lendo a view da qtd vendida por produto
        
    """
    
    query = """ 
        SELECT * FROM analytics.vwQtdVendidaPorProd
        """    
   
    return pd.read_sql(query, conexao)