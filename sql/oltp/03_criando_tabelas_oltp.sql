-- Criando tabelas oltp

CREATE TABLE oltp.Cliente(
	id_cliente INT IDENTITY(1,1),
	nome_cliente VARCHAR(100),
	email VARCHAR(100),
	data_cadastro DATE NOT NULL,

	CONSTRAINT cliente_id_cliente_pk PRIMARY KEY (id_cliente),
	CONSTRAINT Cliente_email_un UNIQUE(email)
)


CREATE TABLE oltp.Produto(
	id_produto INT IDENTITY(1,1),
	nome_produto VARCHAR(100) NOT NULL,
	preco FLOAT NOT NULL,
	status VARCHAR(3),

	CONSTRAINT Produto_id_pk PRIMARY KEY(id_produto),
	CONSTRAINT Produto_status_ck CHECK(status IN ('on','off')),
	CONSTRAINT Produto_preco_ck CHECK(preco >0)

)

-- Registra venda
CREATE TABLE oltp.Venda(
	id_venda INT IDENTITY(1,1),
	id_cliente INT NOT NULL,
	data_hora DATETIME NOT NULL,

	CONSTRAINT Venda_id_venda_pk PRIMARY KEY (id_venda),
	CONSTRAINT Venda_id_cliente_fk FOREIGN KEY (id_cliente) REFERENCES oltp.Cliente(id_cliente)
)


-- ItemVenda 
-- Uma venda pode conter vários produtos

CREATE TABLE oltp.ItemVenda(
	id_item INT IDENTITY(1,1),
	id_venda INT NOT NULL,
	id_produto INT NOT NULL,
	quantidade INT NOT NULL,
	preco FLOAT NOT NULL,

	CONSTRAINT ItemVenda_id_venda_fk FOREIGN KEY (id_venda) REFERENCES oltp.Venda(id_venda),
	CONSTRAINT ItemVenda_id_produto_fk FOREIGN KEY (id_produto) REFERENCES oltp.Produto(id_produto),
	CONSTRAINT ItemVenda_quantidade_ck CHECK(quantidade > 0),
	CONSTRAINT ItemVenda_preco_ck CHECK(preco >0),
	CONSTRAINT ItemVenda_id_venda_produto_un UNIQUE(id_venda,id_produto)

)



-- a coluna preço em ItemVenda guarda o preço do
-- produto no momomento da venda
-- ja o preco na tabela Produto guarda o preço do produto Hoje