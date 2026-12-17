# Requisitos do Projeto VestiPetChic — Mini PDV

## 1. Visão geral

*Projeto:* VestiPetChic  
*Sistema:* Mini PDV (Ponto de Venda)  
*Repositório:* https://github.com/Herkolles1/VestiPetChic.git

O VestiPetChic é um sistema simples de ponto de venda desenvolvido em Python para registrar compras, calcular os valores dos produtos, somar os itens, verificar descontos e apresentar o total a pagar. O sistema é executado via terminal, sem interface gráfica.

## 2. Requisitos funcionais (RF)

| ID | Requisito | Descrição |
|---|---|---|
| RF01 | Exibir o nome da empresa | Apresentar "VestiPetChic" na abertura do programa. |
| RF02 | Solicitar o nome do cliente | Receber o nome uma vez, no início do atendimento. |
| RF03 | Exibir catálogo de produtos | Carregar e mostrar a lista de produtos cadastrados no arquivo dados.json, contendo código, nome e preço. |
| RF04 | Solicitar o código do produto | Receber o código do produto desejado pelo usuário. |
| RF05 | Buscar produto no catálogo | Localizar o produto correspondente ao código digitado; avisar caso não seja encontrado. |
| RF06 | Solicitar a quantidade | Receber a quantidade de unidades adquiridas. |
| RF07 | Calcular o subtotal do produto | Multiplicar o preço unitário pela quantidade. |
| RF08 | Permitir registrar vários produtos | Perguntar ao usuário se deseja adicionar outro produto e repetir o ciclo. |
| RF09 | Calcular o total da compra | Somar os subtotais de todos os produtos registrados. |
| RF10 | Aplicar descontos automaticamente | Verificar o total e aplicar a promoção definida nas regras de negócio. |
| RF11 | Exibir o resumo da compra | Mostrar nome do cliente, lista de produtos, total antes do desconto, desconto e total a pagar. |
| RF12 | Exibir uma mensagem de agradecimento | Encerrar o atendimento com uma mensagem ao cliente. |

## 3. Requisitos não funcionais (RNF)

| ID | Requisito | Descrição |
|---|---|---|
| RNF01 | Utilizar Python | Implementar o programa na linguagem Python. |
| RNF02 | Manter o código organizado | Estruturar o programa para facilitar a compreensão e a manutenção. |
| RNF03 | Utilizar comentários explicativos | Comentar os trechos relevantes do código. |
| RNF04 | Utilizar nomes de variáveis compreensíveis | Escolher nomes claros para identificar os dados. |
| RNF05 | Exibir valores com duas casas decimais | Formatar os valores monetários com duas casas decimais. |
| RNF06 | Utilizar o GitHub para versionamento | Armazenar e acompanhar as alterações do projeto no GitHub. |
| RNF07 | Possuir documentação técnica | Manter documentos de requisitos, fluxograma e testes do projeto. |

## 4. Regras de negócio (RN)

| ID | Regra | Detalhamento |
|---|---|---|
| RN01 | Desconto progressivo | Se total > R$ 300,00 → 20% |
| | | Se total > R$ 200,00 → 15% |
| | | Se total > R$ 100,00 → 10% |
| | | Caso contrário → 0% |
| RN02 | Cálculo do subtotal | Subtotal = preço unitário × quantidade |
| RN03 | Cálculo do valor final | Valor final = total da compra − desconto |
| RN04 | Momento do desconto | Calcular o desconto somente depois de registrar todos os produtos |

> *Observação:* a regra original da atividade previa apenas 10% para compras acima de R$ 100,00. A equipe implementou o desconto progressivo como desafio adicional.

## 5. Fluxo básico de atendimento

1. Apresentar o nome da empresa e a mensagem de boas-vindas.
2. Carregar o catálogo de produtos do arquivo dados.json.
3. Inicializar o total da compra em zero e solicitar o nome do cliente uma única vez.
4. Exibir o catálogo e solicitar o código do produto.
5. Buscar o produto no catálogo e solicitar a quantidade.
6. Calcular o subtotal do produto e adicioná-lo ao total acumulado.
7. Perguntar se deseja registrar mais um produto: *s/S* para continuar ou *n/N* para encerrar.
8. Ao terminar os produtos, verificar o total e calcular o desconto correspondente.
9. Calcular o valor final, exibir o resumo da compra e agradecer ao cliente.

## 6. Exemplos de aplicação das regras

| Total da compra | Desconto | Total a pagar |
|---:|---:|---:|
| R$ 70,00 | R$ 0,00 | R$ 70,00 |
| R$ 150,00 | R$ 15,00 | R$ 135,00 |
| R$ 230,00 | R$ 34,50 | R$ 195,50 |
| R$ 360,00 | R$ 72,00 | R$ 288,00 |

## 7. Critérios básicos de aceitação

- O sistema exibe a empresa, identifica o cliente e recebe os dados de pelo menos um produto.
- Cada subtotal equivale à multiplicação do preço pela quantidade.
- O total mantém acumulados os valores dos diferentes produtos.
- O desconto é calculado após o término do registro de produtos.
- O resumo apresenta os valores monetários com duas casas decimais.
- O usuário consegue finalizar o registro e visualizar a mensagem de agradecimento.

## 8. Funcionalidades opcionais (desafios adicionais)

- Seleção de forma de pagamento (Pix, cartão ou dinheiro)
- Cálculo de troco
- Cupom detalhado da compra
- Validação dos dados de entrada
- Nova venda
- Menu interativo
- Controle de estoque
- Interface gráfica
