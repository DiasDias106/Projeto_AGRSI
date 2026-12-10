# Dicas para a apresentação (discussão oral)

**Quando:** 17 dez 2026, 15 a 20 minutos por grupo, com perguntas individuais. Não há slides.
**Peso:** 1,00 dos 5,00 valores, avaliado por pessoa (enunciado, "Marking").
**O que o professor quer ver:** a maneira de pensar. Porque é que escolhemos aquele risco, aquele controlo, aquele número. O enunciado diz: *"Every author must understand and defend the calculations and decisions"* e *"Assessment rewards sound analysis and justified decisions, not only the highest financial return."*

As perguntas podem ser sobre qualquer parte, não só a vossa. Cada um deve saber explicar o trabalho todo em linhas gerais e a sua parte ao pormenor.

---

## 1. Como responder a um "porquê"

Usem sempre a mesma ordem, em quatro passos curtos:

1. **A decisão:** "Escolhemos o X1 para o D1."
2. **O critério:** "Porque a nossa regra põe primeiro tirar o risco da zona High, e só depois o NPV."
3. **O número que o prova:** "O X1 baixa o D1 de 12 para 9; o C7 tem melhor NPV, mas o D1 fica nos 12."
4. **O limite ou a alternativa:** "Se a recuperação demorar mais de 5 dias, o NPV fica negativo, por isso os testes de restauro são uma condição."

Isto mostra que a decisão seguiu uma regra e que conhecem o ponto em que ela muda.

**Outras regras:**
- Quando é um pressuposto, digam que é um pressuposto, com o rótulo (A-D3.4, J-05) e a forma como o testámos. Isso conta a favor. O enunciado diz *"Reasoned differences in assumptions for additional risks and controls are expected."*
- Não digam "pusemos sempre o pior caso". Não é verdade em todos os valores (o €250 do dia de IT é cauteloso, mas o ARO do D3 não é o pior caso). A frase certa é: **"usámos estimativas justificadas e testámos um intervalo plausível; a decisão não muda dentro desse intervalo."**
- Se não souberem, digam onde está ("está no Apêndice B / na folha Recommendations") e raciocinem em voz alta a partir da regra. Não inventem números.
- Respostas curtas (30 a 60 segundos). Se ele quiser mais, pergunta.

---

## 2. A história do trabalho em 1 minuto (todos devem saber)

> A IberoPrint3D tem dois riscos High: ransomware (D1) e divulgação de projetos confidenciais (D2). Ambos partilham fraquezas com o nosso risco novo D3: não há MFA, a autorização por projeto nunca foi testada e o parceiro pode escrever nas pastas SMB. O incêndio (F1) tem a pontuação mais baixa, mas um só evento custa €257,875, mais de dez vezes o orçamento. Recomendamos o X1 (backup off-site imutável) para o D1, porque é a única opção com NPV positivo que tira o D1 da zona High. Recomendamos o C3 para o F1 como decisão condicional de segurança e sobrevivência, com NPV negativo. Recomendamos o C2 para o D3, porque trata a causa que o D3 partilha com o D2. No CiberCheckUp a empresa está no nível 1 nos cinco objetivos, e nem com os dez controlos sobe, porque falta governação: política revista, método de risco, formação e planos testados.

---

## 3. Números que todos devem saber de cor

| O quê | Valor | Onde está |
|---|---|---|
| Perfil G06 | 85 peças/dia, €3,000 por projeto divulgado, €25,000 por recomendação | Enunciado, secção 7 |
| Perda por peça / por dia | €17.50 (€15 margem + €2.50 compensação) / €1,487.50 | Excel, *Inputs* B15 |
| D1 | SLE €31,875, ARO 0.20, ALE €6,375, 3 × 4 = 12 High | *Risks* |
| D2 | SLE €35,000, ARO 0.15, ALE €5,250, 12 High, baixa tolerância | *Risks* |
| F1 | SLE €257,875, ARO 0.005, ALE €1,289.38, 1 × 5 = 5 | *Risks* |
| D3 / F3 / O3 | ALE €1,543.75 / €566.25 / €448.13, todos com pontuação 6 | *Risks*, *Inputs* |
| X1 no D1 | recuperação de 10 para 4 dias, SLE €22,950, ALE €4,590, NPV €1,235, 12 → 9 | *Inputs*, *Recommendations* |
| C7 no D1 | NPV €2,390 (o melhor), ARO 0.12, continua 12 High | *Recommendations* |
| C3 no F1 | custo €18,000 + €1,200/ano, NPV −€19,702, pontuação continua 5 | *Recommendations* |
| C2 no D3 | ARO × 0.68, NPV −€6,819; com o efeito no D2, NPV €9,950.53 | *Recommendations*, *Inputs* |
| CiberCheckUp | nível 1 nos 5 objetivos; 55 das 59 respostas na opção 1; 20 em branco | Apêndice C |

Fórmulas: ALE = SLE × ARO. ACS = custo anual + custo inicial / 3.9927. CBA = ALE antes − ALE depois − ACS. ROSI = CBA / ACS. NPV a 5 anos, 8%.

---

## 4. Perguntas prováveis, por parte

### Parte 1: riscos (Francisco)

**Porque é que escolheram D3, F3 e O3?**
O enunciado pede um risco novo por categoria: digital, físico/infraestrutura e operacional. Cada um ataca uma fraqueza diferente do caso, tem um mecanismo de perda diferente dos seis riscos dados e precisa de controlos diferentes. A ISO/IEC 27005 (7.2.1) pede que riscos assim sejam identificados em separado, mesmo quando parecem relacionados.

**O D3 não é o mesmo que o D2?**
Não. O D2 é **confidencialidade**: o projeto sai da empresa e a perda é a do perfil (€3,000 por projeto). O D3 é **integridade**: um ficheiro aprovado é alterado e as peças erradas são impressas, enviadas e depois deitadas fora. A fraqueza é parecida (acesso do parceiro, autorização não testada), mas a consequência e o controlo que falta são diferentes: o D3 precisa de bloquear ou verificar a versão aprovada antes de imprimir, coisa que nenhum controlo do catálogo faz.

**E o O3 não é o O1? E o F3 não é o O2?**
O O1 pára a entrada de consumíveis e com isso a produção. O O3 pára a saída: produz-se na mesma, mas falham os prazos de envio, por isso só há compensação (€2.50 por peça), sem margem perdida. No F3 a eletricidade continua (por isso não é o O2): as impressoras trabalham com a fila já aprovada, mas param as encomendas novas, os uploads e os pagamentos. Daí o défice de 50% e não de 100%.

**Como estimaram as frequências dos riscos novos?**
As fontes (OWASP, Verizon DBIR, ENISA, a greve em Espanha) mostram que o mecanismo é real, não a frequência na IberoPrint3D. Por isso o ARO é um pressuposto com rótulo (A-D3.4, A-F3.4, A-O3.4). Testámos um intervalo plausível (D3 e F3 de 0.10 a 0.50, O3 de 0.05 a 0.30; folha *Risks*): o impacto fica no nível 2 e a pontuação entre 4 e 8. Nenhum passa a High, por isso a conclusão não depende do valor exato.

**Porque é que a reimpressão do D3 custa 2 dias de produção, se há capacidade livre (133 contra 85 peças/dia)?**
Os clientes empresariais têm prioridade e um compromisso de 5 dias, por isso assumimos que a reimpressão passa à frente e desloca produção. Testámos a alternativa: se a folga absorvesse a reimpressão, o SLE seria cerca de €3,625. O nível de impacto, a pontuação e a escolha do D3 para a recomendação C não mudam.

**Porque é que o D1 está à frente do D2, se ambos têm 12?**
A regra de ordenação é: pontuação primeiro, ALE como desempate. O D1 tem ALE de €6,375 e o D2 de €5,250. Mas o D2 tem de ser escalado na mesma, porque a gestão tem baixa tolerância à divulgação de projetos confidenciais.

**Porque usam a pontuação e não só o ALE?**
Porque o ALE esconde o tamanho de um evento. O F1 tem a pontuação mais baixa (5) mas uma perda de €257,875 por evento. Por isso marcamos as consequências não financeiras em separado (ISO/IEC 27005, 7.4.1) e o F1 precisa de uma decisão explícita da gestão.

**Um ARO de 0.005 é uma probabilidade?**
Não. É o número esperado de eventos por ano: uma vez em 200 anos, em média.

**Porque é que esses são os donos dos riscos?**
ISO/IEC 27005 (7.2.2): o dono é quem tem autoridade e conhecimento para decidir o tratamento. Riscos que pedem orçamento ou escalonamento ficam com o gerente; o responsável de IT ou o responsável do processo executa o tratamento.

**O O1 tem o segundo maior ALE. Porque é só Moderate?**
O ARO é exatamente 0.10, o limite superior do nível 2. Um pequeno aumento de frequência põe-no em High. É um dos riscos a vigiar.

### Parte 2: controlos X1 e X2 (André)

**Porque o X1? O catálogo não chegava?**
Os backups estão online, no mesmo sítio, e foram restaurados pela última vez há 18 meses. O ransomware cifra-os também e um incêndio destrói-os com os servidores. Nenhum controlo do catálogo trata isto. O enunciado pede um mecanismo distinto, e o X1 atua depois do ataque, no impacto, enquanto o C1, o C7 e o C8 atuam na frequência. Base: ISO/IEC 27002:2022, controlo 8.13.

**Porque imutável? A norma pede isso?**
Não, é uma decisão nossa para além da norma: se o local do backup for comprometido, a cópia sobrevive. Digam isto assim, sem atribuir à norma.

**Porque 4 dias de recuperação?**
Basta restaurar e validar uma cópia limpa, em vez de reconstruir os dados. É um pressuposto (J-05), na prática um objetivo de tempo de recuperação que os testes têm de confirmar. Limites: o NPV continua positivo até 5 dias e a pontuação continua em 9 até 8,7 dias (folha *Recommendations*).

**Porque é que a perda direta de €17,000 não desce com o X1?**
Para não contar a mesma coisa duas vezes. O X1 só reduz os dias parados; a perda direta do enunciado fica igual.

**O dia de IT a €250 não é inventado?**
É um pressuposto cauteloso: o custo interno de mercado em Portugal anda pelos €130–160 por dia (Payscale). O X1 continua com NPV positivo até cerca de €374 por dia. Os €600 por ano de armazenamento batem com preços públicos (Backblaze B2).

**O X2 tem um NPV de só €49. Porque o mantêm?**
Porque trata a governação da cadeia de fornecimento, que nenhum controlo do catálogo cobre, e dá capacidade no QNRCS (Identificar Q18 e Q19). O valor financeiro é pequeno e dissemos isso. O X2 não foi escolhido para A, B ou C.

**De onde vem o fator 0.90 do X2? Não se sobrepõe ao C7 e ao C8?**
O enunciado divide os caminhos do D1: metade credenciais roubadas (C7), um quarto falhas corrigíveis (C8). O X2 só atua no quarto que sobra, onde estão as rotas do parceiro, por isso não se sobrepõe. Assumimos que fecha 40% desse quarto: 0.25 × 0.40 = 0.10, ou seja, a frequência × 0.90. Os 40% não são medidos, mas estão identificados e não mudam nenhuma recomendação.

### Parte 3: recomendações A, B e C (João)

**Porque não escolheram sempre a opção com melhor NPV?**
A nossa regra, igual para A, B e C, é: (1) caber no orçamento; (2) tirar o risco da zona High ou baixar a pontuação, porque um risco High *"requires further treatment or escalation"*; (3) só depois o NPV, com o ROSI como verificação; (4) a certeza do efeito; (5) os efeitos secundários e a viabilidade. O enunciado avalia decisões justificadas, *"not only the highest financial return"*.

**Porque é que o A é o X1 e não o C7, que tem melhor NPV?**
Com o C7 o ARO do D1 fica em 0.12, logo acima do limite de 0.10 do nível 2, e o D1 continua 12, High. O X1 baixa para 9, Moderate, com NPV positivo (€1,235) e uma TIR de 35.8%. O C7 só é defensável se o D1 for escalado a seguir. O C7 é mais certo (o efeito vem do enunciado), e dizemos isso.

**E o C1, que também tira o D1 de High?**
Custa €6,000 por ano e só tira €3,825 por ano de perda esperada: o NPV é −€12,684.

**Porque recomendam o C3 com NPV negativo?**
Por três razões. (1) O F1 põe em risco a segurança das pessoas, uma consequência não financeira. (2) O ALE esconde o tamanho de um evento: um incêndio custa €257,875 e pára 90 dias, o que pode fechar uma empresa de 12 pessoas. Uma organização avessa ao risco prefere a perda máxima mais baixa. (3) Tem condições claras: compensa se a frequência real for 0.037 por ano (7,4 vezes a do enunciado) ou se aparecer um benefício de cerca de €4,935 por ano (desconto no seguro, exigência do senhorio). O enunciado permite resultado financeiro negativo se for explicado.

**E o seguro?**
Partilhar o risco é a opção normal para um risco assim, mas o seguro não é um controlo candidato e não temos dados de prémios. Por isso só o registámos.

**Porque escolheram o D3 para a recomendação C?**
Os três riscos novos empatam em 6. O D3 tem o maior ALE (€1,543.75), é o único com consequência não financeira material (peças funcionais erradas chegam a clientes empresariais) e é o único onde se aplicam controlos candidatos. Nenhum candidato dá uma segunda ligação à Internet (F3) nem uma transportadora alternativa (O3), por isso esses dois ficam com aceitação justificada.

**Porque o C2 e não o C7 no D3?**
Dividimos o D3 em três caminhos (pressupostos J-08 a J-10): credenciais roubadas do parceiro (30%), escrita fora do projeto atribuído (40%) e alterações dentro do projeto depois da aprovação (30%). O C2 atua nos 40% e o C7 nos 30%. O C2 tira mais risco (32% contra 24% da frequência) e trata a causa que o D3 partilha com o D2. Com o efeito no D2, o NPV do C2 passa a €9,950.53. A diferença de €507 a favor do C7 é pequena face à incerteza das percentagens.

**Qual a diferença entre CBA e "annual net cash flow"?**
O fluxo anual (€685 no X1) é o que entra no NPV. A CBA (€309.32) também reparte o custo inicial pelos 5 anos, através do ACS. As duas dão o mesmo NPV.

**Porque é que algumas TIR dizem "n/a"?**
A TIR só está definida quando o fluxo anual é positivo. No C3 e no C2 (só com o D3) é negativo.

**O CVSS 9.8 não torna o D1 crítico?**
O CVSS mede a gravidade técnica da falha, não a exposição (o WEB01 está na DMZ) nem a perda para o negócio. "Critical" no CVSS não é "Critical" na nossa matriz: o D1 é High. A falha pertence à parte corrigível do D1 (C8) e deve ser corrigida como operação normal.

**Porque é que as três recomendações não são um pacote?**
O enunciado diz que cada recomendação é independente, com o orçamento completo de €25,000. São alternativas.

### Parte 4: CiberCheckUp e capacidades (Tiago)

**Porque deixaram 20 respostas em branco?**
Quando o enunciado não diz nada, ou nenhuma opção encaixa, não temos evidência. A ferramenta lê o branco como "não aplicável"; para nós significa "sem evidência", e assim não demos capacidades que não conseguimos mostrar. Com 55 das 59 respostas na opção 1, outras escolhas dificilmente mudariam um nível.

**Porque é que nenhum objetivo sobe de nível com os dez controlos?**
A maioria dos controlos são compras técnicas que mexem em perguntas isoladas. O nível 2 pede processos documentados, planos, formação e testes, e as listas de evidência do QNRCS começam quase sempre por uma política ou procedimento escrito. O enunciado diz que uma compra não estabelece por si só governação, cobertura, formação ou operação testada.

**Qual o objetivo mais perto do nível 2?**
O Detetar: quatro das dez perguntas respondidas podiam subir (Q4, Q5, Q7, Q10), mas falta a recolha central de eventos (Q2) e testes de deteção. E o C1 só monitoriza se alguém tratar os alertas.

**Como passaram de respostas para um nível?**
Nem a ferramenta nem o QNRCS o dizem. Assumimos que um nível precisa da maioria das perguntas nessa opção. A projeção é a nossa leitura, não uma segunda passagem pela ferramenta.

**Os controlos sobrepõem-se ou entram em conflito?**
O C7, o C8 e o X2 atuam em caminhos de entrada diferentes do D1. O C1 e o X1 atuam mais tarde (o C1 pára a cifra, o X1 encurta a recuperação). Não encontrámos conflitos. O C1, o X1 e o X2 dependem de pessoas: sem elas, são uma compra e não uma capacidade.

**Que versão usaram?**
O QNRCS v1.0 (CNCS, edição inglesa de abril de 2020). O CiberCheckUp, questionário "Capacidades Mínimas", foi preenchido e exportado a 4 dez 2026. A exportação não mostra número de versão, e registámos isso.

**Qual seria o próximo passo para a empresa?**
Não é mais tecnologia. São as práticas que os controlos pressupõem: uma política revista, um método de risco simples, formação recorrente e um plano de resposta testado.

### Perguntas gerais (qualquer pessoa)

**Qual é o ponto mais fraco da vossa análise?**
Os pressupostos: as frequências dos riscos novos, o efeito e os custos do X1 e do X2, e as percentagens dos caminhos do D3. Fizemos verificações de equilíbrio (folha *Recommendations*) para mostrar quais é que mudariam uma decisão: o X1 aguenta até 5 dias de recuperação no NPV e 8,7 dias na pontuação.

**Porque não usaram valores pesquisados em vez dos do enunciado?**
O enunciado manda não substituir os parâmetros base fornecidos. Usámos fontes só para justificar os riscos novos e os nossos controlos.

**O que fica por tratar?**
O D2 continua High com as recomendações A e B e tem de ser escalado se a C não for escolhida. Nenhuma opção baixa a frequência do D1. A falha CVSS 9.8 fica aberta até ser corrigida. As alterações a ficheiros aprovados dentro do projeto atribuído continuam possíveis. O seguro do F1 não foi avaliado.

**Como usaram ferramentas de IA?**
Está na declaração (Apêndice E): que ferramenta, para quê e como verificámos. Cada um deve saber explicar como verificou os números da sua parte.

---

## 5. Antes do dia 17

- [ ] Cada um lê o relatório inteiro (10 páginas), não só a sua parte.
- [ ] Cada um treina a história de 1 minuto (secção 2) em voz alta.
- [ ] Cada um treina as perguntas da sua parte e pelo menos três de outra parte.
- [ ] Fazer um ensaio em grupo: um faz de professor e escolhe perguntas ao acaso desta lista.
- [ ] Saber abrir o Calculations.xlsx e mostrar onde está cada número (só 3 folhas: *Inputs*, *Risks*, *Recommendations*).
- [ ] Rever os pressupostos com rótulo (A-D3.x, A-F3.x, A-O3.x, J-05, J-08 a J-12) e saber explicar de onde vem cada um.
