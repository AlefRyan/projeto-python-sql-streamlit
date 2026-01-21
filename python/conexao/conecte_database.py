import pyodbc


def conecte_database():
    """ Essa função serve para conectar com a base de dados 
    """
    server = 'localhost'         
    database = 'ProjetoSQL'      
    username = r'SEU_USUARIO'             
    password = 'SENHA'              
    driver = '{ODBC Driver 17 for SQL Server}' 

    # -------------------------------------------------------------------
    # 2. Criar a string de conexão
    # -------------------------------------------------------------------
    conn_str = f'''
        DRIVER={driver};
        SERVER={server};
        DATABASE={database};
        Trusted_Connection=yes;
    '''

    # -------------------------------------------------------------------
    # 3. Tentar conectar
    # -------------------------------------------------------------------
    try:
        conn = pyodbc.connect(conn_str)

       
                        
    except:
        print("❌ Erro na conexão ou execução SQL:")

    return conn 
    
    


