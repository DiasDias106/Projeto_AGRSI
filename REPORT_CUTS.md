# Cortes do relatório (ramo `report-cuts`)

**Resultado:** o texto principal passou de 15 para **10 páginas** (páginas 2 a 11 do `Report_draft.docx`; a capa, as referências e os apêndices não contam). Está mesmo no limite, por isso não acrescentem texto sem cortar noutro sítio.

**Regras seguidas em todos os cortes:**
- Nenhum número, decisão, desempate ou conclusão foi alterado.
- Todas as tabelas de resultados ficaram iguais, exceto uma coluna da Tabela 5.1 (ver Tiago).
- O que saiu é repetição (o método da ISO aparece no R1; as fórmulas estão no Apêndice B) ou prosa que dizia o mesmo por mais palavras.
- No Word, as tabelas passaram a ter colunas com largura ajustada ao conteúdo, o que poupa espaço sem mudar o texto.

Cada um vê as diferenças da sua parte no GitHub: *Compare* `main...report-cuts`, ou `git diff main report-cuts -- <ficheiro>`. Se alguma coisa não puder sair, digam o quê e volta a entrar; nesse caso corta-se noutro sítio.

| Secção | Autor | Palavras antes → depois | Páginas no Word |
|---|---|---|---|
| 1. Introduction and method | André | 610 → ~450 | ~0,7 |
| 2. Risk assessment | Francisco | 1 570 → ~1 250 | ~2 |
| 3. Controls X1 and X2 | André | 1 670 → ~830 | ~1,3 |
| 4. Recommendations | João | 2 630 → ~1 970 | ~3 |
| 5. Capability analysis | Tiago | 1 755 → ~1 340 | ~3 |
| 6. Conclusion | João | 539 → ~370 | ~0,7 |

## André: R1 e R3 (Controls)

**R1**
- A tabela do método (passos da ISO/IEC 27005) passou a um parágrafo com os mesmos passos e cláusulas.
- A introdução ficou mais curta: sai a lista de parceiros externos, que já aparece no R2 e no Apêndice A.

**R3 (`Controls(0.1)_en.md`)**
- Os subtítulos "Why / Mechanism / Effects" passaram a parágrafos com título a negrito.
- A tabela de resumo saiu, porque o texto dá os mesmos números. O cálculo está no Excel, folha Controls.
- A "Basis of the estimates" ficou em duas frases, mantendo os €250 (prudente, acima de €130–160), o limite de €374 e o Backblaze.
- No X2 juntei frases repetidas; mantêm-se o 0,25 × 0,40, o Verizon, os custos, o VAL e as limitações.
- **O Word (`Controls(0.1)_en.docx`) não foi alterado** e continua com o texto completo. O relatório é gerado a partir do md.

## Francisco: R2

- O método ISO geral saiu, porque já está no R1. Fica só o específico: abordagem por eventos e ativos, donos dos riscos e sinalização não financeira.
- Em cada risco novo, o mecanismo e o cálculo passaram a um parágrafo. Todos os valores e etiquetas A-xx ficam.
- Nas conclusões 4 e 5, a explicação do X2 e do X1 saiu, porque está no R3. Ficam as fraquezas partilhadas.
- Ficam iguais: a tabela do registo, a regra de ordenação e a incerteza (com a marca `[CONFIRM AFTER GROUP REVIEW]`, que continua por decidir).

## João: R4 e R6

**R4**
- A lista de indicadores do 4.1 passou a um parágrafo, com referência ao Apêndice B, onde estão as fórmulas e as células.
- A regra de decisão ficou numa só frase numerada.
- Encurtei as escolhas, alternativas, risco residual, viabilidade e nota CVSS, mantendo todos os valores, limites (5,0 e 8,7 dias; 0,037; €4 935; 1,11) e efeitos secundários.
- O parágrafo final dos desempates ficou mais curto. Os três desempates continuam explicados nas secções 4.2 e 4.4.
- As quatro tabelas ficaram iguais.

**R6**
- Mesma estrutura, frases mais curtas. As preocupações residuais e os limites juntaram-se num parágrafo.

## Tiago: R5

- As linhas de nota interna no início ("Target…", "Framework…") não aparecem no relatório.
- O método (5.1) e os pontos fracos (5.2) foram condensados, mantendo os números: 79 questões, 21 inferidas, 20 em branco, 59 respondidas, 4 na opção 2, 55 na opção 1.
- **Tabela 5.1:** saiu a coluna "Prerequisites". Continua completa no Apêndice D, e o texto da 5.3 diz isso.
- "Overlaps, dependencies and conflicts" passou de lista a parágrafo, com o mesmo conteúdo.
- A Tabela 5.2 ficou igual. "Why no objective rises" e "Limits" foram condensados.
