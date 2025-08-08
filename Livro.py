DESCONTO = 0.15 

class Livro:
    def __init__(self, titulo: str, autor: str, preco: float, estoque: int):
        if not isinstance(titulo, str):
            raise TypeError("O título deve ser um texto.")
        if not isinstance(autor, str):
            raise TypeError("O autor deve ser um texto.")
        if not isinstance(preco, float):
            raise TypeError("O preço deve ser um número decimal (float).")
        if not isinstance(estoque, int):
            raise TypeError("O estoque deve ser um número inteiro.")

        if preco < 0:
            raise ValueError("Preço inválido: não pode ser negativo.")
        if estoque < 0:
            raise ValueError("Estoque inválido: não pode ser negativo.")

        self.titulo = titulo
        self.autor = autor
        self.preco = preco
        self.estoque = estoque

    def __str__(self):
        return (f"Título: {self.titulo} | Autor: {self.autor} | "
                f"Preço: R$ {self.preco:.2f} | Estoque: {self.estoque}")
