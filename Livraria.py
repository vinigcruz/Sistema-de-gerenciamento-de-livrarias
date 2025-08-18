class Livraria:
    def __init__(self):
        self.livros = []

    def cadastrar_livro(self, titulo: str, autor: str, preco_str: str, estoque_str: str):
    
        try:
            preco = float(preco_str)
        except ValueError:
            raise ValueError("Preço inválido. Use número decimal (ex.: 10.50).")
        
        
        try:
            estoque = int(estoque_str)
        except ValueError:
            raise ValueError("Estoque inválido. Use número inteiro (ex.: 10).")
        
     
        livro = livro(titulo, autor, preco, estoque)
        self.livros.append(livro)
        return livro

    def listar_livros(self):
        if not self.livros:
            return "Sem livros cadastrados."
        linhas = []
        for i, livro in enumerate(self.livros):
            linhas.append(f"[{i}] {livro}")
        return "\n".join(linhas)

    def busca_livros_por_indice(self, indice_str: str) -> "livro":
        try:
            idx = int(indice_str)
        except ValueError:
            raise ValueError("Índice inválido. Use um número inteiro.")
        
        if idx < 0 or idx >= len(self.livros):
            raise IndexError("Índice fora do intervalo.")
        
        return self.livros[idx]
