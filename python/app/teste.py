from python.conexao.conecte_database import conecte_database
from python.queries.produtos import QtdVendidaPorProd,ReceitaPorProduto
from python.queries.clientes import NumComprasPorCliente,TotalGastoPorCliente
from python.queries.faturamento  import FaturamentoMes
from python.queries.ticket_medio  import TicketMedio
from python.queries.vendas import VendasPorDia, VendasPorMes

# conectando com  a database do SQL SEVER
conn = conecte_database()

# lendo VIEWS do SQLSEVER


print('-----------------')
a = FaturamentoMes(conn)

print(a)

print(a.info())

print('-----------------')
b = TicketMedio(conn)

print(b)
print(b.info())
print('-----------------')
c = VendasPorDia(conn)

print(c)
print(c.info())
print('-----------------')
d = VendasPorMes(conn)

print(d)
print(d.info())
print('-----------------')
e =  ReceitaPorProduto(conn)
print(e)

print(e.info())
print('-----------------')
f = QtdVendidaPorProd(conn)
print(f)
print(f.info())


print('------------')
from python.app.carregar_dados import carregador_dados_dash
dados = carregador_dados_dash()
ultimo_valor_fat = dados["faturamento_mensal"]["Faturamento"].iloc[-1]
penultimo_valor_fat = dados["faturamento_mensal"]["Faturamento"].iloc[-2]

print(ultimo_valor_fat)

print(penultimo_valor_fat)
conn.close()

