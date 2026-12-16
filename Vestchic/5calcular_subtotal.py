produto = input("Nome do produto: ").title()
preco = float(input("Preço do produto: R$ "))
quantidade = int(input("Quantidade: "))

subtotal = preco * quantidade
print(f"Subtotal: R$ {subtotal:.2f}")
print(f"Nome do produto: {produto}")
print(f"Preco do produto: {preco:.2f}")
print(f"Quantidade: {quantidade}")
print(f"Subtotal: R$ {subtotal:.2f}")