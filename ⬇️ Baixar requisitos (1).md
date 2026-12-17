# Requisitos do Projeto VestiPetChic — Mini PDV

## 1. Visão geral

**Projeto:** VestiPetChic  
**Sistema:** Mini PDV (Ponto de Venda)  
**Repositório informado:** https://github.com/Herkolles1/VestiPetChic.git  
**Referência:** material *Projeto Final — Mini PDV*, da Escola da Nuvem, curso Tech para Todos (etapa 03).

O projeto propõe um sistema simples de ponto de venda para registrar compras, calcular os valores dos produtos, somar os itens, verificar descontos e apresentar o total a pagar. Será utilizado em um terminal, por meio de perguntas e respostas, sem necessidade de interface gráfica ou site.

> **Nota de escopo:** os requisitos abaixo foram extraídos do material da atividade. O conteúdo atual do repositório não pôde ser verificado; portanto, este documento descreve o **comportamento esperado**, não funcionalidades já implementadas. O nome VestiPetChic foi adotado a partir do repositório informado. O segmento e o catálogo específicos da empresa devem ser confirmados pela equipe.

## 2. Requisitos funcionais (RF)

| ID | Requisito | Descrição |
|---|---|---|
| RF01 | Exibir o nome da empresa | Apresentar VestiPetChic na abertura do programa. |
| RF02 | Solicitar o nome do cliente | Receber o nome uma vez, no início do atendimento. |
| RF03 | Solicitar o nome do produto | Receber a identificação de cada produto comprado. |
| RF04 | Solicitar o preço do produto | Receber o preço unitário do produto. |
| RF05 | Solicitar a quantidade | Receber a quantidade de unidades adquiridas. |
| RF06 | Calcular o subtotal do produto | Multiplicar o preço unitário pela quantidade. |
| RF07 | Permitir registrar vários produtos | Perguntar ao usuário se deseja adicionar outro produto e repetir o cadastro quando necessário. |
| RF08 | Calcular o total da compra | Somar os subtotais de todos os produtos registrados. |
| RF09 | Aplicar descontos automaticamente | Verificar o total e aplicar a promoção definida nas regras de negócio. |
| RF10 | Exibir o resumo da compra | Mostrar nome do cliente, total antes do desconto, desconto e total a pagar. |
| RF11 | Exibir uma mensagem de agradecimento | Encerrar o atendimento com uma mensagem ao cliente. |

## 3. Requisitos não funcionais (RNF)

| ID | Requisito | Descrição |
|---|---|---|
| RNF01 | Utilizar Python | Implementar o programa na linguagem Python. |
| RNF02 | Manter o código organizado | Estruturar o programa para facilitar a compreensão e a manutenção. |
| RNF03 | Utilizar comentários explicativos | Comentar os trechos relevantes do código. |
| RNF04 | Utilizar nomes de variáveis compreensíveis | Escolher nomes claros para identificar os dados. |
| RNF05 | Exibir valores com duas casas decimais | Formatar os valores monetários com duas casas decimais. |
| RNF06 | Utilizar o GitHub para versionamento | Armazenar e acompanhar as alterações do projeto no GitHub. |
| RNF07 | Executar no Online Python | Garantir que o programa possa ser executado no ambiente Online Python. |
| RNF08 | Possuir documentação técnica | Manter documentos de requisitos, fluxograma e testes do projeto. |

## 4. Regras de negócio (RN)

| ID | Regra | Detalhamento |
|---|---|---|
| RN01 | Desconto para compras acima de R$ 100,00 | Se o total **antes do desconto for maior que R$ 100,00**, aplicar desconto de **10% sobre o total**. |
| RN02 | Sem desconto até R$ 100,00 | Se o total for **menor ou igual a R$ 100,00**, o desconto será **R$ 0,00**. |
| RN03 | Cálculo do subtotal | **Subtotal = preço unitário × quantidade**. |
| RN04 | Cálculo do valor final | **Valor final = total da compra − desconto**. |
| RN05 | Momento do desconto | Calcular o desconto **somente depois de registrar todos os produtos**. |

**Atenção:** uma compra de exatamente **R$ 100,00 não recebe desconto**. O total precisa ultrapassar esse limite.

## 5. Fluxo básico de atendimento

1. Apresentar o nome da empresa e a mensagem de boas-vindas.
2. Inicializar o total da compra em zero e solicitar o nome do cliente uma única vez.
3. Solicitar nome, preço unitário e quantidade de um produto.
4. Calcular o subtotal do produto e adicioná-lo ao total acumulado.
5. Perguntar se deseja registrar mais um produto: **s/S** para continuar ou **n/N** para encerrar o registro.
6. Ao terminar os produtos, verificar se o total ultrapassa R$ 100,00 e calcular o desconto correspondente.
7. Calcular o valor final, exibir o resumo da compra e agradecer ao cliente.

**Dados esperados:** nome do cliente e nome do produto como texto; preço como número decimal; quantidade como número inteiro. Nos exemplos do Online Python, os preços são digitados com ponto decimal, como `25.50`.

## 6. Exemplos de aplicação das regras

| Total da compra | Desconto | Total a pagar |
|---:|---:|---:|
| R$ 50,00 | R$ 0,00 | R$ 50,00 |
| R$ 99,00 | R$ 0,00 | R$ 99,00 |
| R$ 100,00 | R$ 0,00 | R$ 100,00 |
| R$ 150,00 | R$ 15,00 | R$ 135,00 |
| R$ 200,00 | R$ 20,00 | R$ 180,00 |
| R$ 300,00 | R$ 30,00 | R$ 270,00 |

**Exemplo com múltiplos produtos:** dois produtos de R$ 25,00 e R$ 40,00, com duas unidades de cada, geram subtotais de R$ 50,00 e R$ 80,00. O total é R$ 130,00, o desconto é R$ 13,00 e o valor final é R$ 117,00.

## 7. Critérios básicos de aceitação

- O sistema exibe a empresa, identifica o cliente e recebe os dados de pelo menos um produto.
- Cada subtotal equivale à multiplicação do preço pela quantidade.
- O total mantém acumulados os valores dos diferentes produtos.
- Uma compra de R$ 100,00 não recebe desconto; uma compra superior a esse valor recebe 10%.
- O desconto é calculado após o término do registro de produtos.
- O resumo apresenta os valores monetários com duas casas decimais.
- O usuário consegue finalizar o registro e visualizar a mensagem de agradecimento.

A execução e os resultados obtidos devem ser documentados separadamente em `docs/testes.md`. Estes critérios **não significam que os testes já foram realizados**.

## 8. Funcionalidades opcionais

O material de referência apresenta como **desafios adicionais, não obrigatórios**: seleção de pagamento (Pix, cartão ou dinheiro), cálculo de troco, cupom detalhado da compra, validação dos dados de entrada, nova venda, menu, catálogo JSON, configuração YAML, desconto progressivo e controle de estoque.

Caso sejam implementadas regras extras de desconto, a equipe deve preservar uma versão que atenda às regras obrigatórias originais.

## 9. Organização recomendada da documentação

Conforme o roteiro da atividade, o arquivo deve ficar em **`docs/requisitos.md`**, acompanhado de `docs/fluxograma.png` e `docs/testes.md`. O código da aplicação deve ficar em `main.py` na raiz do projeto, com uma apresentação geral em `README.md`.

## 10. Fonte e observações

- Material fornecido pela equipe: *PROJETO FINAL TECH P/ TODOS (1)*, especialmente as páginas 8 a 11 (requisitos), 15 a 16 (estrutura de arquivos), 23 a 26 (lógica) e 35 (opcionais).
- Repositório indicado: https://github.com/Herkolles1/VestiPetChic.git
- Este documento especifica o escopo obrigatório da atividade e deve ser atualizado se a equipe confirmar requisitos próprios adicionais para o VestiPetChic.
