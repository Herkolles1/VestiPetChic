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

| Campo | Descrição |
| :--- | :--- |
| **Problema** | Casos de teste reprovados por ausência de produtos com os valores esperados na base/catálogo |
| **Sintoma** | `CT05` falhou porque não foram adicionados produtos de R$ 30,00; `CT07` falhou porque não existem produtos de 20 e 30 reais; `CT09` falhou porque não existem produtos de 100 reais, nem com centavos |
| **Investigação** | Analisamos os resultados reprovados (`CT05`, `CT07` e `CT09`) e verificamos quais produtos/faixas de valores estavam cadastrados ou disponíveis no código fonte/dados |
| **Causa raiz** | Produtos com os valores necessários para os cenários de teste (como R$ 20, R$ 30 e R$ 100 / valores com centavos) não estavam cadastrados ou incluídos no código fonte |
| **Solução** | Atualizar o código fonte adicionando produtos com os valores equivalentes exigidos pelos cenários (`R$ 20,00`, `R$ 30,00`, `R$ 100,00` e valores com centavos), garantindo consistência nos tipos numéricos (ex.: `float` para centavos) e executando novamente os casos `CT05`, `CT07` e `CT09` para confirmar a correção |
| **Resultado** | Os cenários de teste passam a ter os produtos esperados disponíveis e validados na execução |
```[cite: 3]

