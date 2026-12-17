# Resultados dos Testes

| Teste | Resultado esperado | Resultado obtido | Status |
| :--- | :--- | :--- | :--- |
| CT01 | R$ 50 | R$ 50 | Aprovado |
| CT02 | R$ 100 | R$ 100 | Aprovado |
| CT03 | R$ 135 | R$ 135 | Aprovado |
| CT04 | R$ 180 | R$ 180 | Aprovado |
| CT05 | R$ 60 | R$ 70 | Reprovado |
| CT06 | R$ 135 | R$ 135 | Aprovado |
| CT07 | R$ 50 | R$ 70 | Reprovado |
| CT08 | Finalizar o registro | Registro Finalizado | Aprovado |
| CT09 | R$ 90,01 | R$ 100 | Reprovado |

## Troubleshooting — Falta de Produtos com Valores Esperados (CT05, CT07 e CT09)
## Registro de Troubleshooting

| Campo | Descrição |
| :--- | :--- |
| **Problema** | Falha ao carregar ou validar o arquivo JSON (`Invalid JSON` / `FileNotFoundError`) |
| **Sintoma** | O validador apontou `Invalid JSON` com erros na linha 1 (`E001 unexpected character (0x23)` em `# 1. Carrega o arquivo JSON para dentro do Python`) ou o Python não localizou `dados.json` no diretório esperado |
| **Investigação** | Verificamos a mensagem de erro, a localização do arquivo no diretório do projeto e o conteúdo da linha 1 do JSON, notando que havia texto/comentário fora da sintaxe JSON (começando com `# 1. ...`) |
| **Causa raiz** | O arquivo JSON continha texto/comentário não válido em JSON (o formato JSON padrão não suporta comentários com `#`) e/ou o arquivo `dados.json` estava fora do caminho esperado durante a execução |
| **Solução** | Posicionamos `dados.json` no diretório correto esperado pelo código e removemos/ajustamos o texto inválido para manter apenas estrutura JSON válida, carregando-o corretamente em Python com `json.load()` |
| **Resultado** | O arquivo passou a ser lido e validado sem erros de sintaxe ou de caminho durante a execução |
```[cite: 1, 2]

## Registro de Troubleshooting — Carregamento e Validação de `dados.json`

| Campo | Descrição |
| :--- | :--- |
| **Problema** | Falha ao localizar, validar ou carregar o arquivo `dados.json` (`FileNotFoundError` / `Invalid JSON`) |
| **Sintoma** | O validador acusou `Invalid JSON` na linha 1 (`E001 unexpected character (0x23)` em `# 1. Carrega o arquivo JSON para dentro do Python`, seguido de erros em cascata) e/ou o Python lançou `FileNotFoundError` ao tentar abrir `dados.json` |
| **Investigação** | Conferimos o caminho relativo/diretório de execução do script em relação a `dados.json`, lemos o log do validador e inspecionamos a primeira linha do arquivo, identificando texto/comentário fora do padrão JSON |
| **Causa raiz** | O arquivo `dados.json` estava fora do diretório esperado na execução e/ou continha linhas de texto/comentário com `#`, o que viola a especificação JSON (que não aceita comentários) |
| **Solução** | Movemos ou referenciamos `dados.json` no diretório correto esperado pelo script, removemos o texto inválido mantendo apenas estrutura JSON válida (objetos/arrays com aspas duplas) e validamos o carregamento em Python via `json.load()` |
| **Resultado** | `dados.json` passou a ser localizado no diretório correto e carregado em Python sem erros de caminho ou de sintaxe |
```[cite: 2]

Se quiser juntar tudo em um único `testes.md` (tabela de testes + os dois registros de troubleshooting), é só pedir que eu já deixo pronto!

