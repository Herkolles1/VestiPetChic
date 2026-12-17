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

