# Projeto Python + SQL

Este projeto tem como objetivo de integrar meus conhecimentos em SQL com o python.

## Tecnologias utilizadas

- SQL Server

- python

- Streamlit

## Como utilizei as tecnologias

Com o **SQL Server** criei as tabelas OLTP (Online Transaction Processing),
foram elas: Cliente, Produto, Venda, ItemVenda.
Já criei essas tabelas com _constraints_ e montei a relação delas com
o uso de Primary Keys e Foreign Keys.
E partir delas, criei as métricas e armazenei em _Views_.

Com o **Pyhton**, integrei ao SQL Server, organizei a ingestão de dados
fictícios e importei as métricas armazenadas em views do SQL Server.

Com o **Streamlit** montei um dashboard simples com as métricas criadas.
