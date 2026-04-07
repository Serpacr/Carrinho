Sobre:

Este projeto consiste na implementação de uma aplicação de carrinho de compras em python, seguida de uma sequência de testes unitários utilizando o pytest.

	Nesse projeto, é possível adicionar itens e retirar-los, além de determinar valores para os produtos e até mesmo dar descontos.

	 O intuito deste projeto é aprender a utilizar e masterizar a biblioteca da pytest.

=================================

Testes:

Na classe test_carrinho.py, foram realizadas 8 testes, no intuito de 4 darem certo e 4 darem errado.

Teste #1
(adicionar items ao carrinho)
def test_adicionar_item():
    c = Carrinho()
    c.adicionar_item("Mouse", 50)
    assert len(c.itens) == 1

		===

Teste #2
(retirar items ao carrinho)
def test_remover_item():
    c = Carrinho()
    c.adicionar_item("Mouse", 50)
    assert c.remover_item("Mouse") == True

		===

Teste #3
(Adicionar 2 itens ao carrinho e depois mostrar a soma deles)
def test_total():
    c = Carrinho()
    c.adicionar_item("Mouse", 50)
    c.adicionar_item("Teclado", 100)
    assert c.total() == 150

		===

Teste #4
(Aplicação de desconto no valor do item adicionado)
def test_aplicar_desconto():
    c = Carrinho()
    c.adicionar_item("Produto", 200)
    assert c.aplicar_desconto(10) == 180

		===

Teste #5
(Teste para erro da soma de 2 produtos)
def test_total_errado():
        c = Carrinho()
        c.adicionar_item("Mouse", 50)
        c.adicionar_item("Teclado", 100)
>       assert c.total() == 200
E       assert 150 == 200
E        +  where 150 = total()
E        +    where total = <carrinho.Carrinho object at 0x000001D539253950>.total

test_carrinho.py:31: AssertionError 

		===

Teste #6
(Teste para erro na retirada de um item, trocando "True" por "False")

def test_remover_item_errado():
        c = Carrinho()
        c.adicionar_item("Mouse", 50)

       
>       assert c.remover_item("Mouse") == False
E       AssertionError: assert True == False
E        +  where True = remover_item('Mouse')
E        +    where remover_item = <carrinho.Carrinho object at 0x000001D539EFF410>.remover_item 

test_carrinho.py:38: AssertionError

		===

Teste #7
(Teste para erro no valor do produto após um desconto)

def test_desconto_errado():
        c = Carrinho()
        c.adicionar_item("Produto", 100)

        
>       assert c.aplicar_desconto(10) == 95
E       assert 90.0 == 95
E        +  where 90.0 = aplicar_desconto(10)
E        +    where aplicar_desconto = <carrinho.Carrinho object at 0x000001D53B51FBD0>.aplicar_desconto

test_carrinho.py:45: AssertionError

		===

Teste #8
(Teste para erro na adição de um item com valor alterado; Valor 200 para 0)

def test_adicionar_item_preco_errado():
        c = Carrinho()

      (ValueError)
>       c.adicionar_item("Produto", 0)

test_carrinho.py:51:

=================================

Regras de Negócio:

1. Adicionar item:
	Item é adicionado com nome e preço;
	O preço deve ser maior do que 0(zero).
	Caso o preço seja menor ou igual a 0, é lançado uma exceção ValueError

2. Remover item:

	Um item pode ser removido pelo nome;
	Retorna True se o item foi removido com sucesso
	Retorna False caso o item não exista no carrinho.

3. Cálculo do Total:
	
	O total do carrinho deve ser a soma dos preços de todos os itens adicionados.

4. Aplicação de Descontos:
	O desconto deve ser um valor entre 0 e 100.
	O valor final deve ser calculado corretamente com base na porcentagem.
	Caso o desconto seja inválido (menor que 0 ou maior que 100), deve ser lançada uma exceção ValueError.

=================================

Como executar o projeto de testes:

1° Instale o pytest:

	pip install pytest

Caso não funcione, utilize:
	python -m pip install pytest

2° Execute o Teste:

	python -m pytest

=================================

Estrutura do Projeto:

carrinho.py
test_carrinho.py
README.md

=================================

Objetivo:



Testes unitários em Python;
Uso do pytest;
Definição e validação de regras de negócio;
Boas práticas de organização de código;
