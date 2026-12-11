# Auditoria de entrega: AGRSI IberoPrint3D (Grupo 6, G06)

Data: 5 dez 2026. Entrega: 13 dez 2026, 23:59 (faltam 8 dias). Oral: 17 dez.
Enunciado: `AGRSI_IberoPrint3D_assignment.pdf` (resumo em `IberoPrint3D-brief-context.md`).

## 1. Resumo

**Veredicto: NÃO PRONTO.** O conteúdo das quatro partes está feito e bate certo entre si. O que falta é sobretudo juntar, cortar e fechar decisões.

| Severidade | N.º |
|---|---|
| Crítico | 1 |
| Alto | 6 |
| Médio | 9 |
| Baixo | 3 |

Requisitos: 4 de 10 cumpridos, 5 parciais, 1 em falta.

**O mais urgente:**
1. **F01**: ainda não existe o Report.pdf. As partes R1–R6 estão em ficheiros soltos.
2. **F02**: o texto é demasiado longo. Os rascunhos somam cerca de 8 600 palavras, e 10 páginas com tabelas comportam umas 5 000–5 500.
3. **F04**: falta a decisão do André sobre os €250/dia. Com €130/dia, o VAL do X1 (≈ €2 433) passa a ser maior do que o do C7 (€2 390), e isso muda um argumento central do R4/R6.
4. **F03**: o enunciado pede um único Calculations.xlsx e há dois workbooks com Inputs duplicados.
5. **F05/F06**: a declaração de ferramentas está incompleta, e falta decidir como declarar que trabalho de colegas passou por uma ferramenta externa.

## 2. Requisitos

| R# | Requisito (enunciado §1, §3, §4) | Estado | Evidência |
|---|---|---|---|
| R1 | Avaliação dos 9 riscos (6 dados + 3 novos), ISO 27005 | cumprido | R2 + Apêndice A + Part1_Risk_Register.xlsx (Checks: ALL OK) |
| R2 | Dois controlos adicionais X1/X2 com efeito, custo e limitações | cumprido (valores por confirmar) | Controls(0.1)_en.docx/.md; marcas `[ANDRÉ TO CONFIRM]` |
| R3 | Recomendações A, B, C com fórmulas de custo-benefício | cumprido | R4, Apêndice B, Part3_Recommendations.xlsx (0 erros, 301 fórmulas) |
| R4 | CiberCheckUp feito uma vez, com respostas reais, resultados e evidência | cumprido | ChiberCheckUp_Resultados.pdf, CiberCheckUp_responses_evidence.md |
| R5 | Matriz controlo-capacidade e projeção conjunta com lacunas | cumprido | R5, tabelas 5.1 e 5.2 |
| R6 | Report.pdf com no máximo 10 páginas | **em falta** | não existe; o texto atual é demasiado longo (F02) |
| R7 | Calculations.xlsx único e rastreável | parcial | dois workbooks (F03) |
| R8 | Referências e apêndices, com perfil e todos os autores identificados | parcial | referências espalhadas; sem capa/autores (F07, F08) |
| R9 | Declaração curta de ferramentas | parcial | faltam as linhas do André e do Tiago (F05) |
| R10 | Um único ZIP | parcial | por montar; há ficheiros que não devem ir (F14) |

## 3. Inventário para o ZIP

**Entram (depois de juntar):** Report.pdf, Calculations.xlsx, apêndice CiberCheckUp (evidence.md + PDF/PNG do resultado), apêndices A/B e referências, declaração de ferramentas.

**Não entram:** `Part4_capability_draft.md` (desatualizado), `VALIDACAO_PENDENTE.md`, `useful_links.md`, `IberoPrint3D-brief-context.md`, `CSF 2.0-Implementation_Examples.xlsx`, PDFs NIST/QNRCS, o enunciado, `delivery-audit/`.

**A renomear:** `ChiberCheckUp_Resultados.pdf` → `CiberCheckUp_Resultados.pdf` (gralha "Chiber").

## 4. Achados

### Crítico

**F01 · D · R6. Não existe Report.pdf.** As secções estão em 6 ficheiros: R1 (André), R2 (Francisco), R3 = Controls (André), R4 e R6 (João), R5 (Tiago).
Correção:
1. Criar um documento Word único com capa, R1–R6, referências e apêndices.
2. Uniformizar a numeração das tabelas.
3. Exportar para PDF.
Esforço: alto. Auto-corrigível: não (precisa de um template e de um responsável). Contexto: os seis rascunhos e a secção 2 do brief-context.

### Alto

**F02 · D · R6. O relatório passa as 10 páginas.** Contagem de palavras: R1 610, R2 1 570, R3 1 536, R4 2 630, R5 1 752, R6 539, total ≈ 8 640, sem contar tabelas.
Correção: cortar para ≈ 5 000. Proposta: R1 0,75 p., R2 2 p., R3 1,5 p., R4 3 p., R5 2 p., R6 0,75 p. Mover para os apêndices as tabelas longas: a matriz completa, as alternativas rejeitadas do R4 e o detalhe do X1/X2. O enunciado diz que os apêndices não podem conter argumentos necessários, por isso as decisões ficam no corpo.
Esforço: alto. Auto-corrigível: parcial (cada autor deve aprovar os cortes).

**F03 · G · R7. Há dois workbooks, e o enunciado pede um Calculations.xlsx.**
- `Francisco_Part1/Part1_Risk_Register.xlsx`: README, Inputs, Scales, Register, New-risk assumptions, Uncertainty, Checks, Controls.
- `Joao_Part3/Part3_Recommendations.xlsx`: Inputs, Baseline, Controls, Assumptions, Options, CashFlows, BreakEven.

Os Inputs e a folha Controls estão duplicados. Uma alteração aos €250 tem de ser feita nos dois sítios.
Correção: juntar num único ficheiro com uma só folha Inputs e as folhas do João a ler dela. Depois, recalcular e confirmar que os Checks continuam OK e que os valores do R4 não mudam.
Esforço: médio. Auto-corrigível: sim, mas só depois de F04.

**F04 · A · R2/R3. A decisão dos pressupostos do André está em aberto e mexe na Rec. A.** As marcas `[ANDRÉ TO CONFIRM]` estão em Controls(0.1)_en.md:21 e :37 (e no docx). Os valores em causa são o dia de TI a €250 (a evidência aponta para ≈ €130), o armazenamento a €600 e a quota de 40%.
- Com €130, o VAL do X1 sobe de €1 235 para ≈ €2 433, acima do C7 (€2 390).
- R6:11 diz "The financial indicators alone would favour C7 (MFA) for D1, because it has the best NPV". Com €130, esta frase deixa de ser verdade.

Correção: o André decide. Depois, propagar para o docx, o md, as folhas Controls dos dois workbooks, R4, R6 e Apêndice B (linhas X1/X2 e break-even), e tirar as marcas.
Esforço: médio. Auto-corrigível: não (decisão do André).

**F05 · D · R9. A declaração de ferramentas está incompleta.** Andre_Part2/Tools_Declaration_draft.md:11 e :13 ainda têm `[tool] | [what for] | [how checked]`, e a nota de rascunho (linha 3) continua lá.
Correção: o André e o Tiago preenchem as suas linhas (o Tiago pode pôr pelo menos CiberCheckUp e QNRCS). Apagar a nota.
Esforço: baixo. Auto-corrigível: não.

**F06 · D · R9. Integridade académica.** O enunciado diz: "Do not submit personal data or classmates' work to external tools". O docx do André foi corrigido com uma ferramenta de IA. O assunto já está registado no VALIDACAO_PENDENTE.md, mas não está resolvido.
Correção: o grupo decide como declarar, por exemplo com uma linha na declaração que diga que o autor autorizou e reviu. Se houver dúvidas, confirmar com o docente antes de 13 dez.
Esforço: baixo. Auto-corrigível: não.

**F07 · D · R8. Não há uma lista de referências consolidada.**
- R1 tem "References (to merge into the report references)".
- Controls tem uma secção References própria.
- R2, R4 e R5 citam no texto (ISO 27005, QNRCS, Verizon DBIR, slides, Gordon-Loeb).

Correção: uma única secção de referências num só estilo, com todas as fontes citadas, incluindo a versão e a data da CiberCheckUp.
Esforço: médio. Auto-corrigível: sim.

### Médio

**F08 · D · R8. Falta capa e identificação.** O enunciado pede "Identify the group profile and all authors". Correção: capa com Grupo 6, perfil G06, os nomes e números dos quatro autores e a UC/ano. A matrícula dos colegas tem de vir deles.

**F09 · D. Letras de apêndice por definir.** R5:4, :16 e :41 têm `[APPENDIX]`, e R5:4 diz que "R2 already uses Appendix A". Proposta: A = registo, B = cálculos (João), C = CiberCheckUp, D = matriz completa, depois as Referências. Substituir as três ocorrências.

**F10 · A · R1. Marca por resolver no R2.** Francisco_Part1/R2_Risk_Assessment_draft.md:36 tem `[CONFIRM AFTER GROUP REVIEW]`. Fazer a revisão em grupo de D3/F3/O3 e tirar a marca. Auto-corrigível: não.

**F11 · D. O mesmo número tem nomes diferentes.** Controls:19 e :59 chamam "annual net benefit" aos €685 (redução da ALE − custo anual). O Apêndice B chama-lhes "Net cash flow" e usa "CBA" para €309,32 (subtrai o ACS). Um leitor pode pensar que o "benefício" do X1 é €685 numa parte e €309 noutra. Correção: no R3 usar "net cash flow" (€685 e €137,50) e deixar "CBA" só para o valor com ACS.

**F12 · D. Ainda há a notação §.** Joao_Part3/Appendix_Calculations_Part3.md:18 e :20. Part3_Recommendations.xlsx, cerca de 30 células (Inputs D3–D9, A12; Baseline L3–L5; Controls A1, G3–G10; Assumptions A1, D3–D9). Tiago_Part4/CiberCheckUp_responses_evidence.md, cerca de 10 linhas. Substituir por "Section n", como já se fez na Parte 1.

**F13 · D. O sinal ">" é usado como seta.** R6:7 tem "(12 > 9)". No Apêndice B há "ARO 0.08 > L2" e "5,250 > 1,050". Lê-se como "maior que". Trocar por "→".

**F14 · G · R10. Há ficheiros de trabalho que não devem ir no ZIP.** O caso principal é `Tiago_Part4/Part4_capability_draft.md`, que está desatualizado: a tabela C diz "Projected with C1–C8" e "X1 and X2 should be checked". O R5 e o apêndice de evidência substituem-no. Ver a lista no inventário.

**F15 · G. Há 5 commits locais por enviar.** `main...origin/main [ahead 5]`, com o merge do Tiago e a Parte 3 do João. Decidir se se faz push ou se o Tiago faz o merge.

**F16 · E. O repositório público tem o enunciado e os rascunhos.** Outros grupos podem ver o trabalho antes de 13 dez. Considerar torná-lo privado até à entrega. Decisão tua.

### Baixo

**F17 · D. Ortografia americana.** Controls(0.1)_en.md:35 tem "catalog", e :31 tem uma forma "authoriz-". No docx é igual. Trocar por "catalogue" e "authoris-" (British, como no resto).

**F18 · G. Gralha no nome do ficheiro.** `ChiberCheckUp_Resultados.pdf`. O mesmo nome aparece em CiberCheckUp_responses_evidence.md:16. Atualizar as duas coisas ao mesmo tempo.

**F19 · D. Restos de rascunho nos títulos.** "(draft for André Crispim)", "(draft v4, Tiago, 5 Dec 2026)", "Target: about 2.25 pages…", "Delete this note before submission". Remover na montagem do relatório.

## 5. Verificações sem problemas

- Números entre partes: as SLE/ARO/ALE do D1, D2, D3 e F1 no Apêndice B são iguais às do Part1_Risk_Register.xlsx. O X1 (22 950 / 4 590 / VAL 1 235,01) e o X2 (5 737,50 / VAL 49,00) são iguais nos Controls, na Parte 1 e na Parte 3.
- Part3_Recommendations.xlsx: 7 folhas, 301 fórmulas, 0 erros, todas com valor em cache.
- O R5 é coerente com o apêndice de evidência: 79 questões, 59 respondidas, 20 em branco, 21 inferidas, 4 na opção 2, nível 1 em todos os objetivos. O R6 cita a mesma conclusão.
- Commits: nenhum menciona Claude/Anthropic/Co-Authored-By. Nos ficheiros, a única menção está na declaração de ferramentas, e é intencional porque o enunciado obriga a declarar.
- Sem segredos nem `.env`. O `.gitignore` exclui os temporários do Office e os PDFs ISO.

## 6. Comandos executados

- `git status -sb; git log`: ahead 5; sem referências proibidas.
- `grep` às marcas `[...]` e ao §: resultados listados acima.
- `wc -w` aos rascunhos: total ≈ 8 640 palavras.
- openpyxl sobre Part3_Recommendations.xlsx: 0 erros, 0 fórmulas sem cache.

## 7. Não verificado

- O número real de páginas, porque o Report.pdf não existe. A estimativa usa as palavras.
- As matrículas dos autores.
- Se o docente aceita dois workbooks: o texto do enunciado diz "Calculations.xlsx", no singular.
- O conteúdo do PNG/PDF da CiberCheckUp para além do que o Tiago transcreveu.

## 8. Correções aplicadas (5 dez 2026)

| ID | Estado | O que mudou | Verificação |
|---|---|---|---|
| F07 | corrigido | Novo `References.md`: lista única que junta R1, R2, R3, Apêndice A e as fontes citadas no R4 e no R5 | todas as fontes citadas nas partes estão na lista |
| F09 | corrigido | R5:4, :16 e :41 com os apêndices C e D; evidence.md com o título "Appendix C"; novo `Tiago_Part4/Appendix_D_Capability_Matrix.md` (tabela B do Tiago, conteúdo inalterado) | `grep [APPENDIX]` = 0 |
| F11 | corrigido | Controls md e docx: "annual net cash flow"; nota do R4:17 alinhada | `grep "net benefit"` = 0 |
| F12 | corrigido | § trocado por "Section n" no Apêndice B, no evidence.md, no Part4 draft e no Part3_Recommendations.xlsx (via Excel, recalculado) | 0 §, 0 erros; VAL do X1 1 235,01 e do C3 −19 702,39 inalterados |
| F13 | corrigido | 29 setas "→" no R4, R6 e Apêndice B; "CBA > 0" mantido | revisão palavra a palavra com `git diff` |
| F17 | corrigido | catalogue, authorisation (md e docx) | grep = 0 |
| F18 | corrigido | `CiberCheckUp_Resultados.pdf` (git mv) e a referência atualizada | grep "Chiber" = 0 |
| F15 | corrigido | push para origin/main | `git status` |
| F14, F19 | pendente | tratar ao montar o ZIP e o Report | — |
| F01–F06, F08, F10, F16 | pendente | precisam do grupo ou de decisões (ver acima) | — |

Veredicto mantém-se **NÃO PRONTO** até existir o Report.pdf (F01), o texto ser cortado (F02) e o André decidir os custos (F04).
