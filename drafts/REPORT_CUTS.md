# Cortes do relatório (ramo `report-cuts`)

**Resultado:** o texto principal passou de 15 para **10 páginas** (páginas 2 a 11 do `Report_draft.docx`; a capa, as referências e os apêndices não contam). Está mesmo no limite, por isso não acrescentem texto sem cortar noutro sítio.

**Regras seguidas em todos os cortes:**
- Nenhum número, decisão, desempate ou conclusão foi alterado.
- Todas as tabelas de resultados ficaram iguais (a coluna "Prerequisites" da Tabela 5.1 chegou a sair, mas voltou: o enunciado pede-a explicitamente).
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
- Ficam iguais: a tabela do registo, a regra de ordenação e a incerteza (a marca `[CONFIRM AFTER GROUP REVIEW]` saiu a 9 dez, com a revisão do grupo confirmada).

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
- **Tabela 5.1:** igual à original, com a coluna "Prerequisites", que o enunciado pede na matriz.
- "Overlaps, dependencies and conflicts" passou de lista a parágrafo, com o mesmo conteúdo.
- A Tabela 5.2 ficou igual. "Why no objective rises" e "Limits" foram condensados.

## Revisão contra o enunciado (9 dez)

Depois de comparar o relatório com o enunciado, frase a frase:

- **Tabela 5.1 (Tiago):** voltou a coluna "Prerequisites". O enunciado pede na matriz "prerequisites, evidence and limitations".
- **Gordon-Loeb (João):** saiu do R4 (recomendações A e B), do Apêndice B e das referências. Não está na tabela de fórmulas do enunciado, e o enunciado pede "select suitable formulas, not all". As linhas continuam na folha BreakEven do Excel, só como verificação extra.
- **D3 (Francisco), R2, Apêndice A e Excel (A-D3.3):** acrescentada a justificação de a reimpressão ocupar 2 dias de produção, apesar da folga de capacidade (133,33 contra 85 peças/dia). Também se diz que, com a folga, o SLE seria cerca de €3 625 e que o nível de impacto, a pontuação e a escolha do D3 não mudam.
- O texto principal continua em 10 páginas (2 a 11) e sobram cerca de 6 cm na página 11.
