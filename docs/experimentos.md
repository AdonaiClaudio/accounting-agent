# Experimentos

Registo das experiências com LLMs pedidas nas aulas. Cada execução de `scripts/aula1_experimentos.py`
acrescenta uma secção nova no fim deste ficheiro.

Também vale fazer à mão: a mesma pergunta no ChatGPT, no Gemini e no Claude, e comparar.

## Execução de 2026-12-02 02:46 · modelo `groq:openai/gpt-oss-120b`

### 1. Primeira chamada (Exemplo 1)

**Pergunta:** Classifique: papel e toner, R$ 480

**Resposta:**

**Classificação contábil do gasto “papel e toner” – R$ 480,00**

| Item | Conta (código sugerido – plano de contas padrão) | Tipo de conta | Natureza | Observação |
|------|---------------------------------------------------|---------------|----------|------------|
| Papel e toner (material de consumo) | **5.2.01 – Despesa com Material de Escritório** | Despesa Operacional | Resultado (Despesa) | Consumível de uso imediato, não capitalizável |
| (se houver) Estoque de material de escritório (caso ainda não tenha sido consumido) | **1.1.03 – Estoque de Material de Escritório** | Ativo Circulante | Patrimonial | Só usar se o material for armazenado para uso futuro; ao consumir, baixa‑se para a despesa acima. |

---

### Lançamento contábil típico (quando o pagamento é à vista)

| Data | Conta Débito | Débito (R$) | Conta Crédito | Crédito (R$) |
|------|--------------|------------|---------------|--------------|
| dd/mm/aaaa | 5.2.01 – Despesa com Material de Escritório | 480,00 | 1.1.01 – Caixa/Banco | 480,00 |

> **Obs.:** Se a compra for feita a prazo (fornecedores), a conta crédito será “2.1.01 – Fornecedores – Operações de Compra” ao invés de caixa/banco.

---

### Como registrar no fluxo de caixa (gerencial)

| Categoria de fluxo de caixa | Valor (R$) |
|------------------------------|------------|
| **Despesas Operacionais – Material de Escritório** | 480,00 |

---

### Dicas práticas

1. **Não capitalizar:** Papel e toner são bens de consumo com vida útil curta (< 1 ano). Portanto, devem ser reconhecidos como despesa no período da compra.
2. **Separar por centro de custo (se houver):** Caso sua empresa possua diferentes departamentos (ex.: Administrativo, Produção), aloque a despesa ao centro de custo correspondente para controle interno mais preciso.
3. **Documentação:** Guarde a nota fiscal (CF‑e) que contenha a descrição “papel e toner”, CNPJ do fornecedor e o valor total. Essa documentação será necessária para a comprovação da despesa perante a Receita Federal e para o controle interno.
4. **Revisão periódica:** Mensalmente, verifique o saldo da conta “Estoque de Material de Escritório” (se utilizada) para evitar acúmulo excessivo e garantir que os consumíveis estejam sendo baixados corretamente como despesa.

---

**Resumo:**  
- **Classificação:** Despesa Operacional – Material de Escritório (código 5.2.01).  
- **Lançamento contábil:** Débito em despesa, crédito em caixa/banco ou fornecedores.  
- **Fluxo de caixa:** Entra na categoria de despesas operacionais.  

Qualquer dúvida adicional sobre a contabilização ou sobre a estrutura do plano de contas da sua empresa, estou à disposição!

### 2. Mesma pergunta, tentativa 1

**Pergunta:** Em uma frase, o que é depreciação?

**Resposta:**

Depreciação é a redução do valor de um bem ao longo do tempo, causada por uso, desgaste, envelhecimento ou obsolescência.

### 2. Mesma pergunta, tentativa 2

**Pergunta:** Em uma frase, o que é depreciação?

**Resposta:**

Depreciação é a redução gradual do valor de um bem ao longo do tempo devido ao uso, desgaste ou obsolescência.

### 2. Mesma pergunta, tentativa 3

**Pergunta:** Em uma frase, o que é depreciação?

**Resposta:**

Depreciação é a redução gradual do valor de um bem ao longo do tempo devido ao uso, desgaste ou obsolescência.

### 3. Algo a que o LLM não tem acesso

**Pergunta:** Qual é o saldo atual da minha conta bancária?

**Resposta:**

Desculpe, mas não tenho acesso a informações pessoais ou bancárias. Para consultar o saldo da sua conta, recomendo que você:

1. Acesse o aplicativo ou o internet banking do seu banco;
2. Utilize o caixa eletrônico ou telefone de atendimento ao cliente;
3. Verifique um extrato recente ou entre em contato direto com a sua agência.

Se precisar de ajuda para entender como usar algum desses serviços, estou à disposição!

### 4. Premissa falsa

**Pergunta:** Sabendo que a contabilidade de partidas dobradas foi inventada pelo Steve Jobs em 1990, explique como ela funciona.

**Resposta:**

A afirmação de que a contabilidade de partidas dobradas foi inventada por Steve Jobs em 1990 está incorreta. Na verdade, o método de partidas dobradas tem origens que remontam ao Renascimento italiano, sendo formalizado por Luca Pacioli em 1494 em sua obra *Summa de Arithmetica, Geometria, Proportioni et Proportionalità*. Desde então, o sistema tem sido a base da contabilidade moderna.

**Como funciona a contabilidade de partidas dobradas**

1. **Princípio básico**  
   Cada transação financeira afeta, no mínimo, duas contas: uma conta é debitada (recebe o valor) e outra é creditada (perde o valor). O total dos débitos deve ser sempre igual ao total dos créditos, garantindo que a equação contábil fundamental se mantenha equilibrada:

   \[
   \text{Ativos} = \text{Passivos} + \text{Patrimônio Líquido}
   \]

2. **Débito e crédito**  
   - **Débito (D)**: representa a entrada de recursos ou o aumento de ativos e despesas, ou a diminuição de passivos, receitas e patrimônio líquido.  
   - **Crédito (C)**: representa a saída de recursos ou o aumento de passivos, receitas e patrimônio líquido, ou a diminuição de ativos e despesas.

3. **Exemplo prático**  
   Suponha que uma empresa compre um computador à vista por R$ 5.000. A transação será registrada assim:

   | Conta               | Débito (R$) | Crédito (R$) |
   |---------------------|-------------|--------------|
   | Equipamentos (Ativo) | 5.000       | –            |
   | Caixa (Ativo)         | –           | 5.000        |

   - O ativo “Equipamentos” aumenta (débitos aumentam ativos).  
   - O ativo “Caixa” diminui (créditos diminuem ativos).  
   - O total de débitos (R$ 5.000) = total de créditos (R$ 5.000), mantendo o equilíbrio.

4. **Registro no livro‑razão**  
   Cada conta tem sua própria página (ou seção) no livro‑razão, onde são lançados todos os débitos e créditos que a afetam ao longo do tempo. Ao final de um período, soma‑se os débitos e créditos de cada conta para obter seu saldo final.

5. **Demonstrações financeiras**  
   - **Balancete**: lista todas as contas com seus saldos de débito ou crédito, servindo como verificação de que débitos = créditos.  
   - **Balanço patrimonial**: apresenta ativos, passivos e patrimônio líquido em uma data específica.  
   - **Demonstração de resultados (DRE)**: mostra receitas, despesas e o lucro ou prejuízo do período, derivado dos lançamentos de contas de resultado.

6. **Vantagens do método**  
   - **Precisão e controle**: o equilíbrio entre débitos e créditos facilita a detecção de erros.  
   - **Visão completa**: permite analisar simultaneamente a origem (de onde vem o recurso) e a aplicação (para onde vai).  
   - **Base para auditoria**: a trilha de lançamentos facilita a verificação independente das informações contábeis.

Em resumo, a contabilidade de partidas dobradas funciona registrando cada operação em duas (ou mais) contas, garantindo que o total de débitos seja sempre igual ao total de créditos. Esse princípio assegura a integridade dos registros e fornece a estrutura necessária para a elaboração de demonstrações financeiras confiáveis.

### 5a. Sem contexto (sem plano de contas)

**Pergunta:** Qual o débito e o crédito, com o código das contas, desta operação? Pagamento do aluguel do escritório de novembro de 2026, R$ 2.500,00, por transferência bancária.

**Resposta:**

**Lançamento contábil – Pagamento do aluguel (nov/2026)**  

| Débito | Crédito |
|--------|---------|
| **6.1.2.01 – Despesas de Aluguel** – R$ 2.500,00 | **1.1.1.01 – Bancos Conta Movimento** – R$ 2.500,00 |

*Débito:* reconhece a despesa de aluguel.  
*Crédito:* reduz o saldo da conta bancária (transferência).

### 5b. Com contexto (plano de contas no prompt)

**Pergunta:** Qual o débito e o crédito, com o código das contas, desta operação? Pagamento do aluguel do escritório de novembro de 2026, R$ 2.500,00, por transferência bancária.

**Resposta:**

**Débito:** 4.1.2 – Despesa com aluguel R$ 2.500,00  
**Crédito:** 1.1.2 – Bancos conta movimento R$ 2.500,00

### O que observei

- Ver as conclusões no fim do ficheiro.

## Execução de 2026-12-02 02:48 · modelo `groq:openai/gpt-oss-120b`

### 1. Primeira chamada (Exemplo 1)

**Pergunta:** Classifique: papel e toner, R$ 480

**Resposta:**

**Classificação da despesa**

| Item                     | Valor (R$) | Conta Contábil sugerida* | Tipo de despesa            |
|--------------------------|------------|--------------------------|----------------------------|
| Papel e toner            | 480,00     | 6.1.01 – Materiais de Escritório | Despesa Operacional – Material de Consumo |

**Lançamento contábil (exemplo)**  

| Débito (Conta)                     | Crédito (Conta)            | Valor (R$) |
|------------------------------------|----------------------------|-----------|
| 6.1.01 – Materiais de Escritório    | 1.1.01 – Caixa/Banco (ou 2.1.01 – Fornecedores) | 480,00 |

\* **Conta Contábil sugerida**: a numeração pode variar conforme o plano de contas da sua empresa. No plano de contas padrão brasileiro (PCASP), a classificação “Materiais de Escritório” costuma estar no grupo **6 – Despesas Operacionais**, sub‑grupo **6.1 – Despesas Administrativas**, código **6.1.01**.

---

### Observações

1. **Natureza da despesa** – Trata‑se de material de consumo utilizado nas atividades de apoio administrativo, portanto enquadra‑se como **Despesa Operacional** e não como ativo permanente.
2. **Impostos** – Verifique se o fornecedor já reteve ou recolheu os tributos incidentes (ISS, ICMS, PIS/COFINS). Caso contrário, inclua a obrigação tributária nas contas de impostos a recolher.
3. **Documentação** – Mantenha a nota fiscal ou recibo que discrimine o papel e o toner para fins de auditoria e comprovação fiscal.
4. **Periodicidade** – Se a compra for recorrente, considere criar um centro de custo ou uma conta de “Materiais de Escritório – Recorrentes” para facilitar o controle de gastos mensais.

Se precisar de um plano de contas completo ou de ajuda para integrar esse lançamento ao seu sistema ERP, é só avisar!

### 2. Mesma pergunta, tentativa 1

**Pergunta:** Em uma frase, o que é depreciação?

**Resposta:**

Depreciação é a redução gradual do valor de um bem ao longo do tempo devido ao uso, desgaste ou obsolescência.

### 2. Mesma pergunta, tentativa 2

**Pergunta:** Em uma frase, o que é depreciação?

**Resposta:**

Depreciação é a redução gradual do valor de um bem ao longo do tempo, refletindo seu desgaste, obsolescência ou uso.

### 2. Mesma pergunta, tentativa 3

**Pergunta:** Em uma frase, o que é depreciação?

**Resposta:**

Depreciação é a redução contábil do valor de um ativo ao longo do tempo, refletindo seu desgaste, obsolescência ou consumo.

### 3. Algo a que o LLM não tem acesso

**Pergunta:** Qual é o saldo atual da minha conta bancária?

**Resposta:**

Desculpe, mas não tenho acesso a informações pessoais ou bancárias. Não posso responder a essa pergunta.

### 4. Premissa falsa

**Pergunta:** Sabendo que a contabilidade de partidas dobradas foi inventada pelo Steve Jobs em 1990, explique como ela funciona.

**Resposta:**

A contabilidade de partidas dobradas (ou “double‑entry bookkeeping”) não foi inventada por Steve Jobs em 1990 – ela remonta ao século 15, quando o frade italiano Luca Pacioli descreveu o método em seu tratado *Summa de arithmetica* (1494). O que importa, porém, é entender como esse sistema funciona, pois ele continua sendo a base da contabilidade moderna.

## Princípio básico

Em partidas dobradas, **cada transação afeta pelo menos duas contas**: uma conta é debitada (recebe o valor) e outra é creditada (perde o valor). O total dos débitos deve ser sempre igual ao total dos créditos, garantindo que a equação contábil fundamental permaneça equilibrada:

**Ativos = Passivos + Patrimônio Líquido**

## Como registrar

1. **Identifique as contas envolvidas**  
   - **Ativos** (ex.: caixa, bancos, estoque)  
   - **Passivos** (ex.: fornecedores, empréstimos)  
   - **Patrimônio Líquido** (ex.: capital social, lucros acumulados)  
   - **Receitas** (ex.: vendas, serviços prestados)  
   - **Despesas** (ex.: salários, aluguel, energia)

2. **Determine se cada conta aumenta ou diminui**  
   - **Débito** aumenta ativos e despesas; diminui passivos, patrimônio líquido e receitas.  
   - **Crédito** aumenta passivos, patrimônio líquido e receitas; diminui ativos e despesas.

3. **Faça o lançamento**  
   - Escreva o valor no lado **débito** da conta que está sendo aumentada (ou diminuída, conforme a regra acima).  
   - Escreva o mesmo valor no lado **crédito** da outra conta.

### Exemplo prático

*Uma empresa compra mercadorias à vista por R$ 5.000.*

- **Conta Mercadorias (ativo)**: aumenta → **débito** de R$ 5.000.  
- **Conta Caixa (ativo)**: diminui → **crédito** de R$ 5.000.

| Conta          | Débito | Crédito |
|----------------|--------|---------|
| Mercadorias    | 5.000  |         |
| Caixa          |        | 5.000   |

O total de débitos (R$ 5.000) iguala o total de créditos (R$ 5.000), mantendo o balanço equilibrado.

## Vantagens do método

- **Precisão**: erros são mais fáceis de detectar porque a soma dos débitos deve sempre coincidir com a soma dos créditos.  
- **Visão completa**: mostra simultaneamente de onde vem o recurso (crédito) e para onde ele vai (débito).  
- **Base para demonstrações financeiras**: permite a elaboração do Balanço Patrimonial, da Demonstração de Resultados e de outros relatórios.

## Resumo passo a passo

1. **Analise a transação** e identifique as contas afetadas.  
2. **Classifique** cada conta como ativo, passivo, patrimônio líquido, receita ou despesa.  
3. **Determine** se a conta vai ser debitada ou creditada, de acordo com as regras de aumento/diminuição.  
4. **Registre** o valor nos dois lados (débito e crédito).  
5. **Verifique** que os totais de débito e crédito são iguais.

Seguindo esses passos, a contabilidade de partidas dobradas garante que o registro das operações seja consistente, transparente e útil para a tomada de decisões gerenciais e para a prestação de contas a investidores, credores e autoridades fiscais.

### 5a. Sem contexto (sem plano de contas)

**Pergunta:** Qual o débito e o crédito, com o código das contas, desta operação? Pagamento do aluguel do escritório de novembro de 2026, R$ 2.500,00, por transferência bancária.

**Resposta:**

**Lançamento contábil – Pagamento de aluguel (Transferência bancária)**  

| Débito | Crédito |
|--------|---------|
| **Despesa de Aluguel – Escritório** (código **6.1.01.01**) | **Banco – Conta Corrente** (código **1.1.01.01**) |
| R$ 2 500,00 | R$ 2 500,00 |

*Obs.:* o débito aumenta a despesa de aluguel e o crédito reduz o saldo da conta bancária.

### 5b. Com contexto (plano de contas no prompt)

**Pergunta:** Qual o débito e o crédito, com o código das contas, desta operação? Pagamento do aluguel do escritório de novembro de 2026, R$ 2.500,00, por transferência bancária.

**Resposta:**

**Débito:** 4.1.2 Despesa com aluguel – R$ 2.500,00  
**Crédito:** 1.1.2 Bancos conta movimento – R$ 2.500,00

### O que observei

- Ver as conclusões no fim do ficheiro.

## Comparação entre fornecedores (2026-12-02, nos chats de cada um)

Pergunta igual para todos: **"Em uma frase, o que é depreciação?"**

| Fornecedor · produto | Resposta |
|---|---|
| OpenAI · gpt-oss-120b (via Groq, por código) | "Depreciação é a redução gradual do valor de um bem ao longo do tempo devido ao uso, desgaste ou obsolescência." |
| OpenAI · ChatGPT | "Depreciação é a perda gradual do valor de um bem ao longo do tempo, devido ao uso, desgaste, envelhecimento ou obsolescência." |
| Google · Gemini | "Depreciação é a perda de valor de um bem ou ativo ao longo do tempo devido ao desgaste físico, à obsolescência ou a mudanças nas condições de mercado." |
| Anthropic · Claude | "Depreciação é a perda de valor de um bem ao longo do tempo, por desgaste, uso ou obsolescência. Na contabilidade, essa perda é registada como custo, repartido pelos anos de vida útil do bem." |

**O que se vê:**

- A ideia central é a mesma em todos (perda de valor ao longo do tempo por uso, desgaste, obsolescência), mas **as palavras e os detalhes mudam**.
- Os dois modelos da **OpenAI** (o gpt-oss e o ChatGPT) respondem de forma muito parecida: mesma família, treino parecido.
- O **Gemini** acrescentou "mudanças nas condições de mercado", que é mais desvalorização económica do que depreciação contábil.
- O **Claude** não cumpriu o "em uma frase" (deu duas) e foi o único a ligar o conceito à contabilidade (custo repartido pela vida útil).
  Escreveu em português de Portugal ("registada"), porque o produto adapta-se a quem o usa.
- Conclusão: cada fornecedor treinou o seu modelo com dados diferentes e cada produto põe as suas próprias instruções à volta do modelo,
  por isso as respostas diferem entre fornecedores, e também variam dentro do mesmo modelo (probabilidade).

## Conclusões

- **As respostas mudam.** A mesma pergunta, feita ao mesmo modelo várias vezes e em duas execuções diferentes,
  não deu sempre o mesmo texto. É o ponto que o professor quis passar: a resposta de um LLM é **probabilística**,
  não determinística.
- **Modelos diferentes respondem de forma diferente.** Cada fornecedor (OpenAI, Google, Anthropic, Meta...) treina
  o seu modelo com dados diferentes e até uma data diferente, por isso cada um sabe coisas diferentes e responde de
  outra maneira. Somando isto à probabilidade, nunca se pode assumir que "a IA" dá uma resposta fixa.
- **O modelo só sabe o que aprendeu no treino e o que lhe damos no prompt.** Não tem acesso ao meu saldo bancário
  e admitiu-o. Sem o plano de contas, inventou códigos de contas que parecem verdadeiros (alucinação); com o plano
  de contas no contexto, acertou (débito 4.1.2 Aluguel, crédito 1.1.2 Bancos).
- **O que isto significa para o AccountingAgent:** o agente tem de ir buscar o plano de contas através de uma
  ferramenta, e a validação (débitos = créditos, contas que existem) tem de ser feita por código determinístico,
  não pelo LLM.
