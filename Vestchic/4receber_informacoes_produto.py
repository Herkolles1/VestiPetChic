produto = input("Nome do produto: ").title()
preco = float(input("Preco do produto: "))
quantidade = int(input("Quantidade: "))

#### Por que utilizamos tipos de dados diferentes?

# |    Informação   |   Exemplo  |    Tipo de dado |
# | --------------- | ---------- | --------------- |
# | Nome do produto |    blusa   |    string (str) |
# |     Preço       |   25.50    |        float    |
# |   Quantidade    |      2     |         int     |

# Utilizamos float() no preço porque ele pode possuir casas decimais.

# Utilizamos int() na quantidade porque estamos trabalhando com unidades inteiras.

# **Atenção:** ao informar preços no Online Python, utilizem ponto em vez de vírgula. Exemplo: 25.50.