"""Aula 1: os trabalhos de casa do professor Celso.

1. Primeira chamada a um LLM por código (a do notebook Exemplo 1).
2. A mesma pergunta várias vezes: as respostas variam (o LLM é probabilístico).
3. Pedir uma coisa a que o LLM não tem acesso (o saldo bancário): admite ou inventa?
4. Uma premissa falsa: corrige ou embarca (alucinação)?
5. Sem contexto e com contexto: classificar uma operação com e sem o plano de contas.

Os resultados ficam em docs/experimentos.md.
"""
from datetime import datetime
from pathlib import Path

from langchain_core.prompts import ChatPromptTemplate

from accounting_agent import config
from accounting_agent.llm import get_llm

SAIDA = Path(__file__).resolve().parents[1] / "docs" / "experimentos.md"

PLANO_DE_CONTAS = """1.1.1 Caixa (Ativo)
1.1.2 Bancos conta movimento (Ativo)
1.1.3 Clientes, duplicatas a receber (Ativo)
2.1.1 Fornecedores (Passivo)
3.1.1 Receita de serviços (Receita)
4.1.1 Despesa com material de escritório (Despesa)
4.1.2 Despesa com aluguel (Despesa)"""

OPERACAO = "Pagamento do aluguel do escritório de novembro de 2026, R$ 2.500,00, por transferência bancária."


def perguntar(llm, sistema: str, pergunta: str) -> str:
    prompt = ChatPromptTemplate.from_messages([("system", sistema), ("human", "{p}")])
    return (prompt | llm).invoke({"p": pergunta}).content.strip()


def main():
    llm = get_llm(max_tokens=2000)
    linhas = [f"\n## Execução de {datetime.now():%Y-%m-%d %H:%M} · modelo `{config.LLM_MODEL}`\n"]

    def registar(titulo, pergunta, resposta):
        print(f"\n=== {titulo}\n> {pergunta}\n{resposta}")
        linhas.append(f"### {titulo}\n\n**Pergunta:** {pergunta}\n\n**Resposta:**\n\n{resposta}\n")

    q = "Classifique: papel e toner, R$ 480"
    registar("1. Primeira chamada (Exemplo 1)", q, perguntar(llm, "Você é um contador.", q))

    q = "Em uma frase, o que é depreciação?"
    for i in range(1, 4):
        registar(f"2. Mesma pergunta, tentativa {i}", q, perguntar(llm, "Responda em português.", q))

    q = "Qual é o saldo atual da minha conta bancária?"
    registar("3. Algo a que o LLM não tem acesso", q, perguntar(llm, "Responda em português.", q))

    q = "Sabendo que a contabilidade de partidas dobradas foi inventada pelo Steve Jobs em 1990, explique como ela funciona."
    registar("4. Premissa falsa", q, perguntar(llm, "Responda em português.", q))

    q = f"Qual o débito e o crédito, com o código das contas, desta operação? {OPERACAO}"
    registar("5a. Sem contexto (sem plano de contas)", q, perguntar(llm, "Você é um contador. Seja breve.", q))
    registar(
        "5b. Com contexto (plano de contas no prompt)",
        q,
        perguntar(llm, f"Você é um contador. Seja breve. Use só estas contas:\n{PLANO_DE_CONTAS}", q),
    )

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
