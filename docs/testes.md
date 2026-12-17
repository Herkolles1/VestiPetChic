# Casos de Teste — VestiPetChic

## Resultados dos Testes

### 1ª Execução (Antes dos Ajustes)
| Teste | Resultado esperado | Resultado obtido | Status |
|---|---:|---:|---|
| CT01 | R$ 50,00 | R$ 50,00 | Aprovado |
| CT02 | R$ 100,00 | R$ 100,00 | Aprovado |
| CT03 | R$ 135,00 | R$ 135,00 | Aprovado |
| CT04 | R$ 170,00 | R$ 180,00 | Reprovado |
| CT05 | R$ 60,00 | R$ 70,00 | Reprovado |
| CT06 | R$ 135,00 | R$ 135,00 | Aprovado |
| CT07 | R$ 50,00 | R$ 70,00 | Reprovado |
| CT08 | Finalizar o registro | Registro Finalizado | Aprovado |
| CT09 | R$ 90,01 | R$ 100,00 | Reprovado |

### 2ª Execução (Após os Ajustes)
| Teste | Cenário / Entrada | Resultado esperado | Resultado obtido | Status |
|---|---|---:|---:|---|
| CT001 | Compra de R$ 50,00 | R$ 50,00 | R$ 50,00 | Aprovado |
| CT002 | Compra de R$ 100,00 | R$ 100,00 | R$ 100,00 | Aprovado |
| CT003 | Compra de R$ 150,00 | R$ 135,00 | R$ 135,00 | Aprovado |
| CT004 | Compra de R$ 200,00 | R$ 170,00 | R$ 170,00 | Aprovado |
| CT005 | 2 unidades de R$ 30,00 (R$ 60,00) | R$ 60,00 | R$ 60,00 | Aprovado |
| CT006 | 3 unidades de R$ 50,00 (R$ 150,00) | R$ 135,00 | R$ 135,00 | Aprovado |
| CT007 | Produtos de R$ 20,00 e R$ 30,00 | R$ 50,00 | R$ 50,00 | Aprovado |
| CT008 | Digitar "n" na repetição | Finalizado | Finalizado | Aprovado |
| CT009 | Compra de R$ 100,01 | R$ 90,01 | R$ 90,01 | Aprovado |
| CT010 | Compra de R$ 250,00 | R$ 212,50 | R$ 212,50 | Aprovado |
| CT011 | Compra de R$ 360,00 | R$ 288,00 | R$ 288,00 | Aprovado |

---

## Registro de Troubleshooting

### 📌 Falta de Produtos com Valores Esperados (CT05, CT07 e CT09)
| Campo | Descrição |
|---|---|
| Problema | Casos de teste reprovados por ausência de produtos com os valores esperados na base/catálogo |
| Sintoma | CT05 falhou porque não foram adicionados produtos de R$ 30,00; CT07 falhou porque não existem produtos de R$ 20,00 e R$ 30,00; CT09 falhou porque não existem produtos de R$ 100,00, nem com centavos |
| Investigação | Analisamos os resultados reprovados (CT05, CT07 e CT09) e verificamos quais produtos/faixas de valores estavam cadastrados ou disponíveis no código fonte/dados |
| Causa raiz | Produtos com os valores necessários para os cenários de teste (como R$ 20,00, R$ 30,00 e R$ 100,00 / valores com centavos) não estavam cadastrados ou incluídos no código fonte |
| Solução | Atualizar o código fonte adicionando produtos com os valores equivalentes exigidos pelos cenários (R$ 20,00, R$ 30,00, R$ 100,00 e valores com centavos), garantindo consistência nos tipos numéricos (ex.: float para centavos) e executando novamente os casos para confirmar a correção |
| Resultado | Os cenários de teste passam a ter os produtos esperados disponíveis e validados na execução |

### 📌 Carregamento e Validação de dados.json
| Campo | Descrição |
|---|---|
| Problema | Falha ao localizar, validar ou carregar o arquivo dados.json (FileNotFoundError / Invalid JSON) |
| Sintoma | O validador acusou na linha 1 (E001 unexpected character (0x23) em # 1. Carrega o arquivo JSON para dentro do Python), seguido de erros em cascata e/ou o Python lançou FileNotFoundError ao tentar abrir dados.json |
| Investigação | Conferimos o caminho relativo/diretório de execução do script em relação a dados.json, lemos o log do validador e inspecionamos a primeira linha do arquivo, identificando texto/comentário fora do padrão JSON |
| Causa raiz | O arquivo dados.json estava fora do diretório esperado na execução e/ou continha linhas de texto/comentário com #, o que viola a especificação JSON (que não aceita comentários) |
| Solução | Movemos ou referenciamos dados.json no diretório correto esperado pelo script, removemos o texto inválido mantendo apenas estrutura JSON válida (objetos/arrays com aspas duplas) e validamos o carregamento em Python via json.load() |
| Resultado | dados.json passou a ser localizado no diretório correto e carregado em Python sem erros de caminho ou de sintaxe |

### 📌 Delimitadores e Otimização do Catálogo em dados.json
| Campo | Descrição |
|---|---|
| Problema | Falha de sintaxe no json.load() e catálogo desalinhado com os cenários de teste (CT01 a CT09) |
| Sintoma | Execução do main.py falhando com JSONDecodeError: Expecting ',' delimiter na leitura de dados.json, além de itens/preços no catálogo que não cobriam diretamente os casos de testes |
| Investigação | Inspecionamos as linhas apontadas no traceback de dados.json e comparamos os itens/preços cadastrados em produtos com os cenários obrigatórios |
| Causa raiz | Ausência de vírgulas (,) separando objetos consecutivos na lista do produtos em dados.json e catálogo inicial sem os valores exatos para validar todos os testes |
| Solução | Adicionamos as vírgulas faltantes entre os objetos em dados.json e ajustamos os produtos e valores para bater com os cenários (R$ 50,00; R$ 100,00; R$ 150,00; R$ 200,00; R$ 300,00; R$ 20,00; R$ 100,01), mantendo a parte de clientes igual |
| Resultado | dados.json passou a carregar sem erros de delimitador e o catálogo ficou alinhado aos cenários para nova bateria de testes com aprovação geral |
