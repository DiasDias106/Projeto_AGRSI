# O que falta validar (por membro)

Estado a 3 dez 2026, atualizado a 8 dez 2026. Cada membro marca `[x]` quando validar o ponto e faz commit. Antes de mexer em qualquer ficheiro, façam `git pull` do `main`.

Marcas que **têm de sair antes da entrega** (procurar nos ficheiros):

- `[CONFIRM AFTER GROUP REVIEW]`: R2 do Francisco
- ~~`[ANDRÉ TO CONFIRM]`~~: tiradas a 8 dez (o André confirmou "mantém")

---

## Todos (decisões de grupo)

- [ ] **Rever em grupo os pressupostos dos riscos novos** D3, F3 e O3 (Excel, folha *New-risk assumptions*; R2, secção 2.2). Depois disso, o Francisco tira a marca `[CONFIRM AFTER GROUP REVIEW]`.
- [ ] **Integridade académica.** O enunciado (secção 4) diz: *"Do not submit personal data or classmates' work to external tools."* O Francisco usou um assistente de IA, e esse assistente leu o trabalho do André e os nomes do grupo. Decidir como declarar isto na declaração de ferramentas.
- [ ] **Repo público.** O enunciado proíbe partilhar soluções entre grupos e o repo está público. Decidir se passa a privado (GitHub → Settings → Danger Zone → Change visibility).
- [ ] **Workbook único.** Decidir se o `Francisco_Part1/Part1_Risk_Register.xlsx` passa a ser o `Calculations.xlsx` do grupo. Já tem as folhas Inputs, Scales, Register, Controls, Uncertainty e Checks, todas com fórmulas.
- [x] Cada membro preenche a sua linha em `Andre_Part2/Tools_Declaration_draft.md` (8 dez: as quatro linhas estão preenchidas).

---

## Francisco: Parte 1 (avaliação dos riscos)

- [ ] Confirmar que o João recebeu D3, F3 e O3, com SLE, ALE e score (prazo do plano: 2 dez).
- [ ] Depois da revisão em grupo, tirar `[CONFIRM AFTER GROUP REVIEW]` do R2, secção 2.2 ("Uncertainty").
- [ ] Passar o R2 para o relatório e confirmar que ocupa cerca de 2,5 páginas.
- [ ] Passar o `Appendix_A_Risk_Register.md` para os apêndices do relatório.
- [ ] Preparar a oral: porque é que D3, F3 e O3 são riscos distintos (ISO/IEC 27005, 7.2.1) e porque se escolheram estes donos dos riscos (7.2.2).

---

## André: Parte 2 (X1, X2 e integração)

O ficheiro `Controls(0.1)_en.docx` foi corrigido e completado no `main`. **Fazer pull antes de o editar**, para não voltar a enviar a versão antiga.

O que foi alterado no ficheiro do André:

- orçamento de €22.000 → **€25.000** (perfil G06);
- "VAL" → **NPV**;
- números do X2 corrigidos para €137,50 e cerca de €49;
- erros de inglês;
- a citação "ISO22" apontava para uma **cópia não oficial de 2013 da NBR ISO 27002** num blog. Foi trocada pela ISO/IEC 27002:2022 oficial e pelo Anexo A da ISO/IEC 27001:2022;
- acrescentados os parágrafos "Basis of the X1/X2 estimates" e uma secção de referências.

Para validar:

- [x] (8 dez: André mantém €250; acrescentada a frase de sensibilidade com fontes) **Custo de um dia de IT (€250).** As fontes apontam para cerca de **€130/dia** para um técnico interno: €1.652/mês × 14 meses × 1,2375 (contribuição da entidade empregadora de 23,75%) ÷ cerca de 220 dias úteis. Fontes: [Jooble, administrador de sistemas](https://pt.jooble.org/salary/system-administrator) e [PwC Tax Summaries](https://taxsummaries.pwc.com/portugal/individual/other-taxes). Decidir:
  - **manter €250**, e então justificar porquê (por exemplo, um técnico externo); ou
  - **passar para €130**. Nesse caso:
    - X1 passa a €1.260 inicial / €860 anual, com NPV ≈ €2.433;
    - X2 passa a €260 / €260, com NPV ≈ €1.247.
- [x] (8 dez: André mantém) **Armazenamento off-site (€600/ano).** A Backblaze B2 cobra $6,95 por TB por mês ([preços](https://www.backblaze.com/cloud-storage/pricing)), por isso €600/ano dá para cerca de 7 TB.
  - Confirmar se o volume de dados é plausível (o enunciado não o indica).
  - Confirmar se a imutabilidade (Object Lock) tem custo extra: a página de preços não o diz.
- [x] (8 dez: André mantém; não muda nenhuma recomendação) **40% dos caminhos restantes fechados pelo X2.** Não há fonte que o possa confirmar. Fica como pressuposto identificado, defendido pelo limite a partir do qual compensa:
  - com €250/dia, o X2 só tem NPV positivo a partir de **39%**;
  - com €130/dia, basta cerca de **20%**.
- [x] (8 dez: André mantém) **Recuperação em 4 dias com o X1.** Confirmar o raciocínio: restaurar uma cópia limpa em vez de reconstruir os dados.
- [ ] **ISO/IEC 27002:2022.** O texto atribui à norma orientações (cópia em local remoto, cifra, testes) e atributos ("Corrective", "Recover", "Continuity", "Supplier relationships security"). O grupo só tem o PDF da 27001, que traz o texto do controlo mas não estas orientações. Confirmar na 27002 ou suavizar o texto.
- [x] Depois de decidir, tirar todas as marcas `[ANDRÉ TO CONFIRM]` (Word, MD e Excel, folha Controls).
- [ ] Rever e completar o rascunho do R1: `Andre_Part2/R1_Introduction_Method_draft.md`.
- [x] Rever a declaração de ferramentas: `Andre_Part2/Tools_Declaration_draft.md`.
- [ ] **11 dez:** verificação final de que cada número do relatório bate com uma célula do workbook. A folha *Checks* tem de mostrar "ALL OK".

---

## João: Parte 3 (recomendações A, B e C)

Atenção: se o André mudar o custo do dia de IT, os NPV do X1 e do X2 mudam. Esperar pela decisão dele antes de fechar os números.

- [ ] **Rec. A (D1).** O X1 baixa o D1 de **12 (High) para 9 (Moderate)**, porque o SLE desce para €22.950 e o impacto passa de nível 4 para 3 (Excel, folha Controls). Comparar com C1, C7, C8 e X2: o X2 mantém o D1 em 12.
- [ ] **Rec. B (F1).** Só o C3 trata o F1, por isso explicar os limites dele. O X1 guarda uma cópia dos dados depois de um incêndio, mas o modelo de perdas do F1 não dá valor à perda de dados.
- [ ] **Rec. C.** A sugestão da Parte 1 é o **D3**: maior ALE dos riscos novos, único com consequências não financeiras e partilha a fraqueza com o D2. Candidatos: C2 e X2, mas a aplicabilidade ao D3 tem de ser justificada, não copiada.
- [ ] Desempates com critério defensável, risco residual, aceitação ou escalonamento, e a nota CVSS 9.8.
- [ ] Pôr os cálculos de A, B e C no workbook (folha própria, com fórmulas).

---

## Tiago: Parte 4 (análise de capacidades)

- [ ] Confirmar que o CiberCheckUp está feito e exportado, com versão e data (prazo do plano: 2 dez).
- [ ] Pôr na pasta do projeto o material do QNRCS/CiberCheckUp: é o framework que o enunciado exige, e a pasta só tem documentos do NIST.
- [ ] **Matriz, linhas X1 e X2.** A informação está em `Controls(0.1)_en.md`:
  - X1: controlo 8.13, corretivo, Recover/Continuity;
  - X2: controlo 5.22, preventivo, Supplier relationships security.
  - Só creditar o que os controlos realmente dão: comprar não cria governação nem operação testada.
- [ ] A projeção e a tabela de lacunas, com uma linha por objetivo do QNRCS (prazo do plano: 9 dez).

---

## Datas que faltam

| Data | O quê | Quem |
|---|---|---|
| Dom, 6 dez | Recomendações A, B e C calculadas; matriz de dez linhas | João, Tiago |
| Qua, 9 dez | Todas as secções em rascunho; projeção e lacunas | Todos |
| Sex, 11 dez | Verificação de consistência (folha *Checks* em ALL OK) | André |
| Sáb, 12 dez | Fecho; máximo de 10 páginas; ZIP construído; todas as marcas `[...]` retiradas | Todos |
| **Dom, 13 dez, 23:59** | **Submissão no Moodle** | Todos |
| Qui, 17 dez | Oral | Todos |
