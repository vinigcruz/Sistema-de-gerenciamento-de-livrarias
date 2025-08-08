DESCONTO_PADRAO = 0.1025

class Livro:
    def __init__(self, titulo: str, autor: str, preco: float, estoque: int):
        if not isinstance(preco, float):
            raise TypeError("Preço deve ser float.")
        if not isinstance(estoque, int):
            raise TypeError("Estoque deve ser int.")
        self.titulo = titulo
        self.autor = autor
        self.preco = preco
        self.estoque = estoque

    def __str__(self):
        return f"Título: {self.titulo} | Autor: {self.autor} | Preço: R$ {self.preco:.2f} | Estoque: {self.estoque}"


class Livraria:
    def __init__(self):
        self.livros = []

    def cadastrar_livro(self, titulo, autor, preco_str, estoque_str):
        preco = float(preco_str)
        estoque = int(estoque_str)
        livro = Livro(titulo, autor, preco, estoque)
        self.livros.append(livro)
        return livro

    def listar_livros(self):
        if not self.livros:
            return "Nenhum livro cadastrado."
        return "\n".join(f"[{i}] {livro}" for i, livro in enumerate(self.livros))

    def obter_livro_por_indice(self, indice_str):
        indice = int(indice_str)
        if indice < 0 or indice >= len(self.livros):
            raise IndexError("Índice inválido.")
        return self.livros[indice]


class Venda:
    def __init__(self, livro: Livro, quantidade_str: str, desconto: float):
        try:
            quantidade = int(quantidade_str)
        except ValueError:
            raise ValueError("Quantidade inválida")

        if quantidade <= 0:
            raise ValueError("Quantidade deve ser maior que 0")

        if quantidade > livro.estoque:
            raise ValueError("Quantidade desejada é maior do que o estoque")

        self.livro = livro
        self.quantidade = quantidade
        self.desconto = desconto

        self.total_bruto = 0.0
        self.valor_desconto = 0.0
        self.total_liquido = 0.0

    def processar(self):
        self.total_bruto = self.livro.preco * self.quantidade

        if self.total_bruto > 100.00:
            self.valor_desconto = self.total_bruto * self.desconto
        else:
            self.valor_desconto = 0.0

        self.total_liquido = self.total_bruto - self.valor_desconto
        self.livro.estoque -= self.quantidade

    def resumo(self) -> str:
        return (
            "===== RESUMO DA VENDA =====\n"
            f"Livro: {self.livro.titulo} (Autor: {self.livro.autor})\n"
            f"Preço unit.: R$ {self.livro.preco:.2f}\n"
            f"Quantidade: {self.quantidade}\n"
            f"Total bruto: R$ {self.total_bruto:.2f}\n"
            f"Desconto aplicado ({self.desconto*100:.2f}%): R$ {self.valor_desconto:.2f}\n"
            f"Total a pagar: R$ {self.total_liquido:.2f}\n"
            "===========================\n"
            "Estoque após a venda:"
        )


def menu():
    print("\n---BEM VINDO A LIVRARIA---")
    print("\n Escolha uma opção")
    print("1) Cadastrar livro")
    print("2) Listar livros")
    print("3) Realizar venda")
    print("4) Sair")


def main():
    livraria = Livraria()
    desconto = DESCONTO_PADRAO

    while True:
        menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            print("\n-- Cadastro de Livro --")
            titulo = input("Título: ").strip()
            autor = input("Autor: ").strip()
            preco = input("Preço (use ponto): ").strip()
            estoque = input("Estoque (inteiro): ").strip()

            try:
                livro = livraria.cadastrar_livro(titulo, autor, preco, estoque)
                print(f"Livro cadastrado com sucesso!\n{livro}")
            except (TypeError, ValueError) as e:
                print(f"Erro: {e}")

        elif opcao == "2":
            print("\n-- Lista de Livros --")
            print(livraria.listar_livros())

        elif opcao == "3":
            print("\n-- Venda --")
            if not livraria.livros:
                print("Não há livros cadastrados para vender.")
                continue

            print(livraria.listar_livros())
            idx = input("Informe o índice do livro: ").strip()
            qtd = input("Quantidade: ").strip()

            try:
                livro = livraria.obter_livro_por_indice(idx)
                venda = Venda(livro, qtd, desconto)
                venda.processar()
                print(venda.resumo())
                print(livraria.listar_livros())
            except (ValueError, IndexError, TypeError) as e:
                print(f"Erro: {e}")

        elif opcao == "4":
            print("Saindo... Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
