while continuar.lower() == "s":

    produto = input("Nome do produto: ").title()
    preco = float(input("Preco do produto: "))
    quantidade = int(input("Quantidade: "))

    subtotal = preco * quantidade

    total = total + subtotal

    continuar = input("Adicionar outro produto? (s/n): ")