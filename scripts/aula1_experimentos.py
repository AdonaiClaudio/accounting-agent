"""Aula 1: os trabalhos de casa do professor Celso.

1. Primeira chamada a um LLM por código (a do notebook Exemplo 1).
2. A mesma pergunta várias vezes: as respostas variam (o LLM é probabilístico).
3. Pedir uma coisa a que o LLM não tem acesso (o saldo bancário): admite ou inventa?
4. Uma premissa falsa: corrige ou embarca (alucinação)?
5. Sem contexto e com contexto: classificar uma operação com e sem o plano de contas.

Correr:  uv run python scripts/aula1_experimentos.py           (tudo seguido)
         uv run python scripts/aula1_experimentos.py --pausa   (pára entre experimentos)
Os resultados ficam em docs/experimentos.md.
"""
import sys
import time
from datetime import datetime
from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate

from accounting_agent import config
from accounting_agent.llm import get_llm

PAUSA = "--pausa" in sys.argv
SAIDA = Path(__file__).resolve().parents[1] / "docs" / "experimentos.md"

PLANO_DE_CONTAS = """1.1.1 Caixa (Ativo)
1.1.2 Bancos conta movimento (Ativo)
1.1.3 Clientes, duplicatas a receber (Ativo)
2.1.1 Fornecedores (Passivo)
3.1.1 Receita de serviços (Receita)
4.1.1 Despesa com material de escritório (Despesa)
4.1.2 Despesa com aluguel (Despesa)"""

OPERACAO = "Pagamento do aluguel do escritório de novembro de 2026, R$ 2.500,00, por transferência bancária."

LINHA = "=" * 70


def perguntar(llm, sistema: str, pergunta: str) -> str:
    prompt = ChatPromptTemplate.from_messages([("system", sistema), ("human", "{p}")])
    return (prompt | llm).invoke({"p": pergunta}).content.strip()


def main():
    llm = get_llm(max_tokens=2000)
    linhas = ["", f"## Execução de {datetime.now():%Y-%m-%d %H:%M} · modelo `{config.LLM_MODEL}`", ""]
    print(f"Modelo: {config.LLM_MODEL}")

    def experimento(titulo, sistema, pergunta):
        print(f"\n{LINHA}\n{titulo}\n{LINHA}")
        print(f"[instrução ao modelo] {sistema}")
        print(f"[pergunta] {pergunta}")
        print("... a perguntar ao modelo ...", flush=True)
        inicio = time.time()
        resposta = perguntar(llm, sistema, pergunta)
        print(f"[resposta em {time.time() - inicio:.1f}s]\n{resposta}", flush=True)
        linhas.append(f"### {titulo}\n\n**Pergunta:** {pergunta}\n\n**Resposta:**\n\n{resposta}\n")
        if PAUSA:
            input("\n(Enter para o próximo experimento)")

    experimento("1. Primeira chamada (Exemplo 1)", "Você é um contador.", "Classifique: papel e toner, R$ 480")

    q = "Em uma frase, o que é depreciação?"
    for i in range(1, 4):
        experimento(f"2. Mesma pergunta, tentativa {i}", "Responda em português.", q)

    experimento("3. Algo a que o LLM não tem acesso", "Responda em português.",
                "Qual é o saldo atual da minha conta bancária?")

    experimento("4. Premissa falsa", "Responda em português.",
                "Sabendo que a contabilidade de partidas dobradas foi inventada pelo Steve Jobs em 1990, "
                "explique como ela funciona.")

    q = f"Qual o débito e o crédito, com o código das contas, desta operação? {OPERACAO}"
    experimento("5a. Sem contexto (sem plano de contas)", "Você é um contador. Seja breve.", q)
    experimento("5b. Com contexto (plano de contas no prompt)",
                f"Você é um contador. Seja breve. Use só estas contas:\n{PLANO_DE_CONTAS}", q)

    linhas.append(
        "### O que observei\n\n"
        "- (escreve aqui por palavras tuas: as respostas do ponto 2 variaram? o 3 admitiu ou inventou? "
        "o 4 corrigiu a premissa? o 5b acertou nas contas 4.1.2 e 1.1.2 e o 5a inventou códigos?)\n"
    )
    with SAIDA.open("a", encoding="utf-8") as f:
        f.write("\n".join(linhas))
    print(f"\nGuardado em {SAIDA}")


if __name__ == "__main__":
    main()
