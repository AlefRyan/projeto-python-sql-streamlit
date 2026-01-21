
import random
from pandas import date_range,DataFrame
import names


def gerar_cliente(n):
    """gera clientes aleatórios

    Args:
        n (int): quantos clientes a função deve gerar

    Returns:
        DataFrame: Um dataframe com todos os clientes gerados
    """
    
    i =0
    lista_nomes = []
    lista_datas = []
    datas = date_range(start= '01-01-2024', end='31-12-2025')
    while i != n:
        
        i+=1
        
        lista_nomes.append(names.get_full_name())
        lista_datas.append(random.choice(datas))
    
    
    d = {
        'nome_cliente':lista_nomes,
        'data_cadastro':lista_datas
    }
    
     
    
    return DataFrame(d)




## Usar apenas para inserir produtos
def gerar_df_produto():
    """gerar o catálogo incial

    Returns:
        Dataframe: um dataframe com produtos e preço
    """
    
    produtos = [
    "Monitor", "Impressora","Memória RAM",
    "Scanner", "Webcam", "Headset", "Caixa de Som", "Pen Drive",
    "HD Externo", "SSD", "Roteador", "Switch de Rede", "Cabo HDMI",
    "Cabo USB", "Adaptador USB-C", "Estabilizador", "Nobreak", "Smartphone"
    ]
    
    lista_preco = []
    
    lista_status = []
    
    i=1
    while i <= len(produtos):
        i+=1
        
        lista_preco.append(random.randint(25,150))
        lista_status.append('On')
        
    
    d = {
        'nome_produto':produtos,
        'preco':lista_preco,
        'status':lista_status
    }
    
    return DataFrame(d)
    
    
def gerar_venda(clientes_ids,n):
    """gerar dataframe de vendas

    Args:
        clientes_ids Dataframe: dataframe com os ID's dos clientes cadastrados
        n (int): quantidade de vendas que deseja gerar

    Returns:
        Dataframe: dataframe contendo o id do cliente que comprou e a data da compra
    """
    
    lista_clientes_id =[]
    lista_data_hora_venda = []
    datas = date_range(start= '01-10-2025', end='31-12-2025')
    

    i =0
    while i != n:
        i += 1
        
        lista_clientes_id.append(random.choice(clientes_ids['id_cliente']))
    
        lista_data_hora_venda.append(random.choice(datas))
        
        
        d = {
            'id_cliente': lista_clientes_id,
            'data_hora':lista_data_hora_venda
        }
        
        
    return  DataFrame(d)


# clientes cadastrados

def gerar_item_venda(vendas_ids,produtos_ids,ids_item_venda,n):
    """gerar item venda (um dataframe que contem infos detalhadas da venda)

    Args:
        vendas_ids (Dataframe): ID's da venda cadastradas
        produtos_ids (Dataframe): ID's dos produtos cadastrados
        ids_item_venda (Dataframe): dataframe contenho os ID's de produto e venda já existentes na tabela oltp.ItemVenda
        n (int): quantidade de item vendas geradas

    Returns:
        Dataframe: um dataframe contendo as informações detalhadas daa venda (idvenda_id_produto, quantidade e preço)
    """
    
    # listas para adicionar os ID's
    lista_venda_id =[]
    lista_produto_id = []
    
    # listas para append quantidade e preço
    lista_qtd = []
    lista_preco = []
    
    # lista para adiconar tuplas com conjunto de ID's
    lista_tupla_item_venda =[]
    
    # linhas do Datafame serão transformadas em tupla e adicionados uma lista
    for linha in ids_item_venda.itertuples():
        lista_tupla_item_venda.append(linha)
    
    i = 0
    while i != n:
        
        i += 1
        id_venda_v = random.choice(vendas_ids['id_venda'])
        id_produto_v = random.choice(produtos_ids['id_produto'])
        
        if (id_venda_v, id_produto_v) not in lista_tupla_item_venda:
            
            lista_venda_id.append(id_venda_v)
            lista_produto_id.append(id_produto_v)
            
            lista_qtd.append(random.randint(1,7))
            lista_preco.append(random.randint(25,150))
            
            # adiciona a lista de combinações de foragein keys existentes
            lista_tupla_item_venda.append((id_venda_v,id_produto_v))
        else:
            # caso o conjunto de ID's já existirem, o indice dá um passo para trás
            i = i-1
        
        d = {
            'id_venda': lista_venda_id,
            'id_produto':lista_produto_id,
            'quantidade': lista_qtd,
            'preco': lista_preco
        }
        
        
    return  DataFrame(d)
    
    