import json

# 1. Carrega o arquivo JSON para dentro do Python
with open("dados.json", "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

produtos_cadastrados = dados["produtos"]

print("==============================")
print("      VestPet Chic  PDV    ")
print("==============================")
print("Seja bem-vindo!")

total = 0.0
desconto = 0.0
continuar = "s"
lista_produtos = ""

cliente = input("Nome do cliente: ").title()

# Mostra um catálogo rápido para facilitar a digitação no caixa
print("\n--- CATÁLOGO ---")
for item in produtos_cadastrados:
    print(f"[{item['codigo']}] {item['nome']} - R$ {item['preco']:.2f}")
print("----------------\n")

while continuar == "s":
    codigo_digitado = int(input("Código do produto: "))
    
    # 2. Procura o produto na lista pelo código
    produto_encontrado = None
    for item in produtos_cadastrados:
        if item["codigo"] == codigo_digitado:
            produto_encontrado = item
            break  # Para a busca assim que achar o produto

    # 3. Se achou, pede apenas a quantidade; se não achou, avisa
    if produto_encontrado is not None:
        nome = produto_encontrado["nome"]
        preco = produto_encontrado["preco"]
        print(f"Produto: {nome} | Preço: R$ {preco:.2f}")
        
        quantidade = int(input("Quantidade: "))
        subtotal = preco * quantidade
        total += subtotal
        lista_produtos += f"{nome} ({quantidade}x) (R$ {preco:.2f}) - R$ {subtotal:.2f}\n"

        print(f"Subtotal: R$ {subtotal:.2f}")
    else:
        print("Código não encontrado! Tente novamente.")

    continuar = input("Adicionar outro produto? (s/n): ").strip().lower()
    print("-" * 30)

if total > 300:
    percentual = 0.20
elif total > 200:
    percentual = 0.15
elif total > 100:
    percentual = 0.10
else:
    percentual = 0.0

desconto = total * percentual
valor_final = total - desconto

print("\n==============================")
print("      RESUMO DA COMPRA   ")
print("==============================")
print(f"Cliente: {cliente}")
print("\nRESUMO DOS PRODUTOS:")
print(lista_produtos, end="")
print("-" * 30)
print(f"Total da compra: R$ {total:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
print(f"TOTAL A PAGAR: R$ {valor_final:.2f}")
print("==============================")
print(f"Obrigado pela preferencia, {cliente}!")
print("Volte sempre!")
