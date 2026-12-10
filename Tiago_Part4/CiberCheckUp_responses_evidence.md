# Appendix C. Initial CiberCheckUp: result and blank answers

Draft for the "CiberCheckUp evidence" appendix (brief Section 4: "Initial responses and actual results, plus the evidence/assumptions used"). Shortened on 10 Dec 2026: only the blank answers are listed here; every answered question is in the tool export.

We completed the CNCS CiberCheckUp (questionnaire "Capacidades Mínimas", 79 questions) once, on 4 Dec 2026, for the company's initial state. The framework is QNRCS version 1.0 (CNCS, English edition, April 2020); the export shows no version number. Result: level 1 in all five objectives (Figure C.1). Every answer is in the export CiberCheckUp_Resultados.pdf (in Portuguese), included in the submission: 55 answers at option 1, 4 at option 2, none at option 3 and 20 blank. The list below gives the reason for each blank (answer rule in Section 5.1).

**Questions left blank and why**

- **Not described in the brief** (no evidence either way): Identificar 7 (mission and strategy), 11 (legal requirements: no laws or regulations are named), 13 (sharing threat information); Proteger 7 (duties of privileged users, not described for the IT staff), 11 (asset removal and transfer), 17 (change management), 24 (maintenance records), 25 (remote maintenance: the partner VPN is for files only), 27 (removable media), 28 (only needed services); Detetar 6 (staff monitoring), 8 (unauthorised mobile apps: no company mobile devices are described); Responder 4 (sharing per response plan: there is no response plan), 6 (voluntary external sharing), 10 (vulnerability reports: no channel is described).
- **Even the lowest option claims too much**: Identificar 15 (risk method: option 1 needs a written method, but risk management is "ad hoc"); Proteger 13 (data exfiltration: every option claims protection; none exists, see D2), 16 (secure development: option 1 claims security rules; none exist), 23 (vulnerability management: option 1 needs a plan; updates have no deadlines); Detetar 2 (central event collection: option 1 needs central logs, which do not exist).

## Check notes (3 Dec 2026, not printed in the report)

- All 79 answers were compared with the full brief, including the architecture diagram on p. 2. **No answer contradicts the brief.**
- The diagram adds evidence that was not used before: a DMZ for WEB01, an isolated guest network and a BACK01 backup server. It supports Identificar 3 and Proteger 5, 18 and 29.
- **Detetar 12 kept at 1** (as submitted). It is a weak item: option 1 says detection is "measured ad hoc", and the brief describes no measurement. Be ready to defend it in the oral.
- **Detetar 9 kept at 1.** It is the weakest of the answered items: the brief does not say the partner is monitored. It is defended by the individual VPN accounts (activity can be attributed) and the basic alerts.
- The full per-question table (79 rows, with the evidence for every answer) is in the git history of this file (version before 9 Dec 2026), if a question in the oral needs it.
- The reasons for the 38 stated answers (by area of the brief) and the 21 inferred answers (one line each) are in the version of 9 Dec 2026 (commit e36323a on branch tiago). They are no longer printed, but they are the basis for oral answers.
