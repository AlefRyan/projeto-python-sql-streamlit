from python.ingestão.inserir_vendas import inserir_venda, inserir_item_venda
from python.ingestão.inserir_clientes import inserir_cliente
from python.ingestão.inserir_produtos import inserir_produto
from python.ingestão.gerar_dados import gerar_venda, gerar_cliente, gerar_item_venda, gerar_df_produto
from python.conexao.conecte_database import conecte_database
import python.ingestão.estado_banco as eb


# conectando base de dados 
conn =conecte_database()


# bucando vendas, produtos e item venda cadastrados
# finalidade: evitar duplicação de ID's
id_venda_df = eb.df_id_venda(conn= conn)
id_produto_df = eb.df_id_produto(conn=conn)
id_item_venda = eb.df_id_item_venda(conn=conn)
id_cliente_df = eb.df_id_cliente(conn=conn)


# inserindo catálogo de produtos (apenas usar uma vez)
inserir_produto(gerar_df_produto(), conexao=conn)

# inserindo clientes
inserir_cliente(gerar_cliente(3), conexao=conn)

# iserindo vendas
inserir_venda(gerar_venda(id_cliente_df,8), conexao=conn)

# inserindo item vendas
inserir_item_venda(gerar_item_venda(id_venda_df,
                                    id_produto_df,
                                    id_item_venda,
                                    5),
                                    conexao=conn)
