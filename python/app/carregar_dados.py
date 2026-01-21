from python.conexao.conecte_database import conecte_database
from python.queries.produtos import QtdVendidaPorProd,ReceitaPorProduto
from python.queries.clientes import NumComprasPorCliente,TotalGastoPorCliente
from python.queries.faturamento  import FaturamentoMes
from python.queries.ticket_medio  import TicketMedio
from python.queries.vendas import VendasPorDia, VendasPorMes



def carregador_dados_dash():
    """Essa função retorna todos os dataframes que serão utilizados no Dasboard

    Returns:
        tupla de pandas.DataFrame: views do SQL
    """
    
    conn = conecte_database()
    
    d = {
    "faturamento_mensal": FaturamentoMes(conn),
    "ticket_medio_mensal": TicketMedio(conn),
    "vendas_por_mes": VendasPorMes(conn),
    "vendas_por_dia": VendasPorDia(conn),
    "receita_por_produto":ReceitaPorProduto(conn),
    "quantidade_por_produto": QtdVendidaPorProd(conn),
    "num_compras_por_cliente": NumComprasPorCliente(conn),
    "total_gasto_por_cliente": TotalGastoPorCliente(conn)
     }
    
    return  d



   

    


    

   

    
