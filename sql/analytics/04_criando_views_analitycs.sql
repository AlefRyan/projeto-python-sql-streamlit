INSERT INTO oltp.Cliente (nome_cliente, email, data_cadastro)
VALUES
('João Silva', 'joao@email.com', '2024-01-10'),
('Maria Souza', 'maria@email.com', '2024-01-15'),
('Carlos Lima', 'carlos@email.com', '2024-02-01');


INSERT INTO oltp.Produto (nome_produto, preco, status)
VALUES
('Notebook', 3500.00, 'on'),
('Mouse', 80.00, 'on'),
('Teclado', 150.00, 'on');


INSERT INTO oltp.Venda (id_cliente, data_hora)
VALUES
(1, '2024-02-10 10:30:00'),
(2, '2024-02-12 15:45:00'),
(1, '2024-03-05 09:20:00');


INSERT INTO oltp.ItemVenda (id_venda, id_produto, quantidade, preco)
VALUES

(1, 1, 1, 3500.00),  
(1, 2, 2, 80.00),  
(2, 3, 1, 150.00),   
(3, 2, 1, 90.00);   


SELECT* FROM oltp.Cliente
SELECT * FROM oltp.Venda
SELECT * FROM oltp.Produto
SELECT * FROM oltp.ItemVenda




--- Construindo Views



-- Vendas Por dia

CREATE OR ALTER VIEW analytics.vwVendasPorDia AS 
SELECT
	CONVERT(date,data_hora)AS 'Data',
	COUNT(*) AS 'Quantidade Vendida'
FROM oltp.Venda
GROUP BY CONVERT(date,data_hora)

SELECT * FROM analytics.vwVendasPorDia

-- Vendas por Mes 
GO

CREATE OR ALTER VIEW analytics.vwVendasPorMes AS 
SELECT
	DATEADD(DAY,1-(DAY(data_hora)),CONVERT(date,data_hora)) AS 'Data' , -- DATEADD necessário para o agrupamento
	COUNT(*) AS 'Quantidade Vendida'
FROM oltp.Venda
GROUP BY DATEADD(DAY,1-(DAY(data_hora)),CONVERT(date,data_hora))


-- Faturamento Mensal

GO

CREATE OR ALTER VIEW analytics.vwFaturamento AS
SELECT 
	DATEADD(DAY,1-(DAY(data_hora)),CONVERT(date,data_hora)) AS 'Data' ,
	SUM(quantidade * preco) AS 'Faturamento'
FROM oltp.ItemVenda a
INNER JOIN oltp.Venda b
	ON a.id_venda = b.id_venda
GROUP BY DATEADD(DAY,1-(DAY(data_hora)),CONVERT(date,data_hora)) 

--Resumo por CLIENTE

--total gasto por cliente

GO

CREATE OR ALTER VIEW analytics.vwTotalGastoPorCliente AS
SELECT 
	a.id_cliente,
	nome_cliente,
	SUM(preco*quantidade)  AS 'Total Gasto'
FROM oltp.Cliente a 
LEFT JOIN oltp.Venda b
	ON a.id_cliente = b.id_cliente
INNER JOIN oltp.ItemVenda c
	ON b.id_venda = c.id_venda
GROUP BY a.id_cliente, nome_cliente


--número de compras por cliente


GO

CREATE OR ALTER VIEW analytics.NumComprasPorCliente AS
SELECT 
	a.id_cliente,
	nome_cliente,
	COUNT(b.id_venda) AS 'Número de Compras'
FROM oltp.Cliente a
LEFT JOIN oltp.Venda b
	ON a.id_cliente = b.id_cliente
GROUP BY a.id_cliente, nome_cliente

--Resumo por PRODUTO


--quantidade vendida por produto

GO

CREATE VIEW analytics.vwQtdVendidaPorProd AS 
SELECT
	a.nome_produto,
	SUM(quantidade) AS 'Qtd Total Vendida'
FROM oltp.Produto a
LEFT JOIN oltp.ItemVenda b
	ON a.id_produto = b.id_produto
GROUP BY a.id_produto, a.nome_produto

GO

--receita por produto


SELECT * FROM oltp.Cliente
SELECT * FROM oltp.ItemVenda
SELECT * FROM oltp.Produto
SELECT * FROM oltp.Venda

GO 
CREATE OR ALTER VIEW analytics.vwReceitaPorProduto AS
SELECT
	nome_produto,
	SUM(a.preco * quantidade) AS 'Receita'
FROM oltp.ItemVenda a
RIGHT JOIN oltp.Produto b
	ON a.id_produto = b.id_produto
GROUP BY a.id_produto, nome_produto
	
GO

-- Ticket Medio


CREATE VIEW analytics.vwTicketMedioMensal AS
SELECT 
	DATEADD(DAY,1-(DAY(data_hora)),CONVERT(date,data_hora)) AS 'Data',
	SUM(preco*quantidade)/COUNT( DISTINCT a.id_venda) AS 'Ticket Médio'
FROM oltp.Venda a
LEFT JOIN oltp.ItemVenda b
	ON a.id_venda = b.id_venda
GROUP BY  DATEADD(DAY,1-(DAY(data_hora)),CONVERT(date,data_hora))

