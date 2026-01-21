import sys
from pathlib import Path
import streamlit as st
from python.app.carregar_dados import carregador_dados_dash
import plotly.express as px


ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))


#from python.app.carregar_dados import carregador_dados_dash


st.set_page_config('Dashboard', layout='wide')

st.title('Dashboard')


st.text( 
    """
    Bem vindo, logo abaixo você poderá ver os resultados do meu projeto 
    que envolve Python + SQL. No final exponho um breve resumo da metodologia
    """
        )

st.divider()

# carregando dados
dados = carregador_dados_dash()



#-------------------------------------------------------------
with st.container():
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
        label= "Faturamento Total",
        value= f'{dados["faturamento_mensal"]['Faturamento'].sum():,.2f}'.replace(',','x').replace('.',',').replace('x','.')
        )
        


    with col2:
        ultimo_valor_fat = dados["faturamento_mensal"]["Faturamento"].iloc[-1]
        penultimo_valor_fat = dados["faturamento_mensal"]["Faturamento"].iloc[-2]

        st.metric(label = 'Faturamento Ultimo Mês', 
                value= f'{ultimo_valor_fat:,.2f}'.replace(',','x').replace('.',',').replace('x','.'),
                delta= f"{(ultimo_valor_fat/ penultimo_valor_fat)-1 :.2%}"
                )

    with col3:
        st.metric(
            label='Ticket Médio',
            value = f'{dados['ticket_medio_mensal']['Ticket Médio'].mean():,.2f}'.replace(',','x').replace('.',',').replace('x','.')
        )

    qtd_ven_ul_mes = dados['vendas_por_mes']['Quantidade Vendida'].iloc[-1]
    qtd_ven_penul_mes = dados['vendas_por_mes']['Quantidade Vendida'].iloc[-2]

    with col4:
        st.metric(
            label='Qtd de Vendas Ultimo Mês',
            value = dados['vendas_por_mes']['Quantidade Vendida'].iloc[-1],
            delta = f'{((qtd_ven_ul_mes/qtd_ven_penul_mes) -1):.2%}'
            
        )
    
#---------------------------------------------------------------------------

#-------------------------------------------------------------------

with st.container():

    grafico = st.radio(
        "Selecione o gráfico",
        ['Faturamento Mensal', 'Vendas Mensais', 'Vendas Diárias'],
        horizontal=True
    )

    if grafico == 'Faturamento Mensal':

        fig = px.bar(
            dados["faturamento_mensal"],
            x='Data',
            y='Faturamento',
            title='Faturamento Mensal',
            height=350
        )

        fig.update_layout(
            title = {
                'text':"Faturamento Mensal",
                'x':0.45,
                'y':0.8
            }
            
        )
        st.plotly_chart(fig)

    elif grafico == 'Vendas Mensais':
        fig = px.bar(
            dados["vendas_por_mes"],
            x='Data',
            y='Quantidade Vendida',
            title='Vendas',
            height=350
        )

        fig.update_layout(
            title = {
                'text':"Vendas",
                'x':0.45,
                'y':0.8
            }
            
        )
        st.plotly_chart(fig)

    elif grafico == 'Vendas Diárias':
        fig = px.bar(
            dados["vendas_por_dia"],
            x='Data',
            y='Quantidade Vendida',
            title='Vendas',
            height=350
        )

        fig.update_layout(
            title = {
                'text':"Vendas",
                'x':0.45,
                'y':0.8
            }
            
        )
        st.plotly_chart(fig)





with st.container():
    col1, col2, col3 = st.columns(3)
    with col1:
        st.write('##### Top 3 Produtos com maior receita')
        tabela = dados['receita_por_produto'].sort_values(by='Receita', ascending = False).head(3)
        tabela = tabela.rename(columns={'nome_produto':'Produto'})
        styler = tabela.style.hide().format(decimal=',',precision=2)
        st.write(styler.to_html(), unsafe_allow_html=True)
    


    with col2:
        st.write('##### Top 3 Clientes Com Maior Gasto')
        
        tabela = dados['total_gasto_por_cliente'].sort_values(by='Total Gasto', ascending = False).head(3)
        tabela = tabela.rename(columns={'nome_cliente':'Cliente',
                                        'id_cliente':'ID'})
        
        tabela = tabela.drop(columns='ID')
        styler = tabela.style.hide().format(decimal=',',precision=2)
        st.write(styler.to_html(), unsafe_allow_html=True)
    

    with col3:
        st.write('##### Top 3 Produtos mais vendidos')
        
        tabela = dados['quantidade_por_produto'].sort_values(by='Qtd Total Vendida', ascending = False).head(3)
        tabela = tabela.rename(columns={'nome_produto':'Produto'
                                        })
       
        styler = tabela.style.hide().format(decimal=',',precision=0)
        st.write(styler.to_html(), unsafe_allow_html=True)
    

# styler = df.style.hide_index().format(subset=['mean'], decimal=',', precision=2).bar(subset=['mean'], align="mid")

# st.write(styler.to_html(), unsafe_allow_html=True)
    
    
with st.expander("Metodologia"):
    st.write("""
             
             O projeto foi desenvolvido com base em uma arquitetura em camadas.
             Os dados são simulados e inseridos em um modelo transacional (OLTP) 
             no SQL Server. As métricas analíticas são calculadas diretamente no 
             banco por meio de views. O Python é utilizado exclusivamente como camada de
             consumo e orquestração dos dados, enquanto o Streamlit é responsável 
             apenas pela visualização.
             """)