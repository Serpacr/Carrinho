class Carrinho:
    def __init__(self):
        self.itens = []

    def adicionar_item(self, nome, preco):
        if preco <= 0:
            raise ValueError("Preço inválido")
        self.itens.append({"nome": nome, "preco": preco})

    def remover_item(self, nome):
        for item in self.itens:
            if item["nome"] == nome:
                self.itens.remove(item)
                return True
        return False

    def total(self):
        return sum(item["preco"] for item in self.itens)

    def aplicar_desconto(self, porcentagem):
        if porcentagem < 0 or porcentagem > 100:
            raise ValueError("Desconto inválido")
        return self.total() * (1 - porcentagem / 100)