# AccountingAgent

Assistente contábil agêntico, construído ao longo do curso **Engenharia de Agentes de IA em Produção**
(I2A2 Brasil, turma piloto 2026/2027). Licença MIT.

## Como correr

```bash
pip install uv          # uma vez
uv sync                 # cria o .venv e instala as dependências
cp .env.example .env    # e põe a tua chave de API no .env
uv run python scripts/aula1_experimentos.py
uv run pytest
```

## Estrutura

```
src/accounting_agent/
  llm/      # ligação ao modelo (qualquer fornecedor, escolhido no .env)
  agents/   # os agentes
  tools/    # as ferramentas (function calling)
  skills/
  config.py
tests/
docs/       # experimentos e relatórios dos desafios
scripts/    # experiências de cada aula
```

## Versões

- v0.1: estrutura do projecto e primeiras chamadas a um LLM (Aula 1)
- v0.4: Desafio do Ciclo 1, Planning e Execução (prazo 05/01/2027)
