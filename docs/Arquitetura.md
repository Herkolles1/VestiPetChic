# Arquitetura do VestiPetChic

## 📁 Estrutura de Arquivos
- main.py — Módulo principal de execução
- dados.json — Banco de dados simples (catálogo de produtos)
- Requisitos.md — Requisitos funcionais e não funcionais
- docs/testes.md — Casos de teste
- docs/fluxograma.md — Fluxo visual do sistema

## 🔄 Fluxo de Dados
1. main.py carrega os produtos de dados.json
2. O usuário interage via terminal
3. Os cálculos (subtotal, total, desconto) são feitos no próprio main.py
4. O resultado é exibido no terminal

## 💾 Armazenamento
- Atualmente: *JSON* (simples, para o catálogo de produtos)
- Futuro: poderia ser um banco de dados (SQLite, etc.)
