import pytest
from carrinho import Carrinho
#teste 1
def test_adicionar_item():
    c = Carrinho()
    c.adicionar_item("Mouse", 50)
    assert len(c.itens) == 1
#teste 2
def test_remover_item():
    c = Carrinho()
    c.adicionar_item("Mouse", 50)
    assert c.remover_item("Mouse") == True
#teste 3
def test_total():
    c = Carrinho()
    c.adicionar_item("Mouse", 50)
    c.adicionar_item("Teclado", 100)
    assert c.total() == 150
#teste 4
def test_aplicar_desconto():
    c = Carrinho()
    c.adicionar_item("Produto", 200)
    assert c.aplicar_desconto(10) == 180
#teste 5
def test_total_errado():
    c = Carrinho()
    c.adicionar_item("Mouse", 50)
    c.adicionar_item("Teclado", 100)

    # errado de propósito
    assert c.total() == 200
#teste 6
def test_remover_item_errado():
    c = Carrinho()
    c.adicionar_item("Mouse", 50)

    # errado: deveria ser True
    assert c.remover_item("Mouse") == False
#teste 7
def test_desconto_errado():
    c = Carrinho()
    c.adicionar_item("Produto", 100)

    # errado: 10% deveria dar 90
    assert c.aplicar_desconto(10) == 95
#teste 8
def test_adicionar_item_preco_errado():
    c = Carrinho()

    # errado: deveria dar erro (ValueError)
    c.adicionar_item("Produto", 0)
    assert len(c.itens) == 1