# André: o que falta na Parte 2

Entrega: domingo, 13 dez 2026, 23:59. Oral: 17 dez.

**Estado a 8 dez:** pontos 1 e 2 resolvidos (verificação escrita; o André confirmou "mantém" para todos os valores). Falta o ponto 3 (preparar a oral) e as decisões de grupo do ponto 4.
Já corrigi no teu `Andre_Part2/Sources_and_References.md` o orçamento (€22,000 → €25,000, perfil G06), "existing controls C1–C8" (são controlos candidatos do catálogo, não existentes) e as datas. Também acrescentei a ISO/IEC 27001 e o relatório Verizon, que o texto dos Controls cita. O que está abaixo só tu podes fazer.

## 1. Escrever como verificaste os números do X1 e do X2 (obrigatório)

O enunciado pede: *"Include a short declaration naming the tools, their uses and your verification."*

Preenche a marca `[ANDRÉ: how the values were checked]` em dois sítios:

- [ ] `Andre_Part2/Tools_Declaration_draft.md`, na tua linha (última coluna)
- [ ] `Andre_Part2/Sources_and_References.md`, secção 3, "Verification"

Uma frase chega, desde que seja verdade. Exemplo: *"Values recalculated in the workbook (sheet Controls); cost basis compared with real prices; effects checked against the brief's D1 data."*

## 2. Confirmar os pressupostos de custo

Estão marcados com `[ANDRÉ TO CONFIRM]` em `Controls(0.1)_en.docx`, em `Controls(0.1)_en.md` e no Excel (`Part1_Risk_Register.xlsx`, folha Controls). Responde "mantém" ou "muda para X" em cada um. O Francisco atualiza os ficheiros todos e tira as marcas.

| Pressuposto | Valor atual | O que se sabe | Decisão |
|---|---|---|---|
| Custo de um dia de trabalho de TI | €250 | A evidência aponta para cerca de €130: €1 652 × 14 × 1,2375 / 220 dias. Com qualquer dos dois, nenhuma recomendação muda. Com €130, o VAL do X1 sobe para ≈ €2 433, fica acima do C7 (€2 390) e muda uma frase do R6. | [ ] mantém €250 / [ ] muda para ___ |
| Armazenamento externo do X1 | €600/ano (€50/mês) | Dá cerca de 7 TB num serviço tipo Backblaze B2. É plausível. | [ ] mantém / [ ] muda para ___ |
| Setup do armazenamento do X1 | €1 000 | Pressuposto do grupo. | [ ] mantém / [ ] muda para ___ |
| Quota dos caminhos residuais do D1 fechados pelo X2 | 40% (fator 0,90) | Não há fonte que a confirme. O X2 não é escolhido em nenhuma recomendação, por isso não muda nada. | [ ] mantém / [ ] muda para ___ |

## 3. Preparar a oral (perguntas individuais)

O enunciado diz: *"Every author must understand and defend the calculations and decisions."* Como os números foram gerados com IA, convém saberes explicar sem apontamentos:

- [ ] **X1, efeito:** a recuperação passa de 10 para 4 dias, porque há uma cópia limpa fora do alcance do atacante. A perda direta de €17 000 mantém-se.
- [ ] **X1, contas:**
  - Perda por evento (SLE) = 17 000 + 4 × 1 487,50 = €22 950.
  - Perda anual esperada (ALE) = 0,20 × 22 950 = €4 590. A poupança é €1 785 por ano.
  - VAL a 5 anos = −1 500 + (1 785 − 1 100) × 3,9927 ≈ €1 235.
  - A pontuação passa de 12 (High) para 9 (Moderate).
- [ ] **X1, condição:** sem os dois testes de restauro por ano, os 4 dias não se justificam.
- [ ] **X2, efeito:**
  - Os caminhos de entrada do D1 dividem-se em credenciais roubadas (0,50, tratadas pelo C7), falhas por corrigir (0,25, tratadas pelo C8) e o resto (0,25).
  - O X2 fecha 40% desse resto: 0,25 × 0,40 = 0,10, por isso a frequência fica × 0,90.
  - Não há dupla contagem com o C7 e o C8.
- [ ] **X2, contas:** ALE = 0,18 × 31 875 = €5 737,50. A poupança é €637,50 por ano. VAL = −500 + 137,50 × 3,9927 ≈ €49.
- [ ] **Porque ficámos com o X2 apesar de o VAL ser quase zero:** é o único controlo que trata a governação de fornecedores, e nenhum dos oito do catálogo o faz.
- [ ] **Diferença entre "net cash flow" e CBA:**
  - Os €685 do X1 são a poupança menos o custo anual.
  - O CBA de €309,32 (R4) também desconta o custo inicial, repartido pelos 5 anos.
  - Os dois dão o mesmo VAL.

## 4. Decidir com o grupo

- [ ] **Onde fica a menção ao Claude.** Hoje está na lista de referências como fonte dos números do X1 e do X2. Recomendação: deixá-la só na declaração de ferramentas, porque uma ferramenta de IA não é fonte de dados e o enunciado penaliza "unsupported claims". Os números ficam suportados pela base que está no texto dos Controls: dias de TI, preço do armazenamento e Verizon DBIR.
- [ ] **Regra do enunciado sobre trabalho de colegas.** O enunciado diz: *"Do not submit personal data or classmates' work to external tools."* O teu docx foi revisto com uma ferramenta externa, por isso o grupo tem de decidir como declarar isto.

## 5. Já está feito e verificado (não é preciso mexer)

- O texto do X1 e do X2 está em `Controls(0.1)_en.docx` e `.md`, com a base das estimativas e as referências.
- Os números do X1 e do X2 são iguais nos Controls, no Excel da Parte 1 e no Excel da Parte 3.
- O R1 está em `Andre_Part2/R1_Introduction_Method_draft.md`.
