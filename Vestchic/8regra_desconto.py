if total > 100:
    desconto = total * 0.10
else:
    desconto = 0.0

# Entendendo o código

# |         Comando | Significado |
# |         ------- | ----------- |
# | if total > 100  | Se o total for maior que 100 |
# | total * 0.10    | Calcular 10% do total |
# | else            | Caso contrário |
# | desconto = 0.0  | Não aplicar desconto |

# Essa verificação deverá ficar fora do while, pois o desconto será calculado somente quando todos os produtos forem registrados.