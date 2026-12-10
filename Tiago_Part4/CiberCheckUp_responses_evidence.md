# Appendix C. Initial CiberCheckUp: result and blank answers

Draft for the "CiberCheckUp evidence" appendix (brief Section 4: "Initial responses and actual results, plus the evidence/assumptions used"). Shortened on 10 Dec 2026: only the blank answers are listed here; every answered question is in the tool export.

We completed the CNCS CiberCheckUp (questionnaire "Capacidades Mínimas", 79 questions) once, on 4 Dec 2026, for the company's initial state. The framework is QNRCS version 1.0 (CNCS, English edition, April 2020); the export shows no version number. Result: level 1 in all five objectives (Figure C.1). Every answer is in the export CiberCheckUp_Resultados.pdf (in Portuguese), included in the submission: 55 answers at option 1, 4 at option 2, none at option 3 and 20 blank. Table C.1 gives the reason for each blank (answer rule in Section 5.1).

**Table C.1. Questions left blank and why**

| Question | Topic | Why we left it blank |
|---|---|---|
| Identificar 7 | Mission and strategy | Not described in the brief |
| Identificar 11 | Legal requirements | No laws or regulations are named in the brief |
| Identificar 13 | Sharing threat information | Not described in the brief |
| Identificar 15 | Risk method | Even option 1 needs a written method; it is "ad hoc" |
| Proteger 7 | Duties of privileged users | Not described for the IT staff |
| Proteger 11 | Asset removal and transfer | Not described in the brief |
| Proteger 13 | Data exfiltration | Every option claims protection; none exists (D2) |
| Proteger 16 | Secure development | Even option 1 claims security rules; none exist |
| Proteger 17 | Change management | Not described in the brief |
| Proteger 23 | Vulnerability management | Even option 1 needs a plan; no update deadlines |
| Proteger 24 | Maintenance records | Not described in the brief |
| Proteger 25 | Remote maintenance | Not described; the partner VPN is for files only |
| Proteger 27 | Removable media | Not described in the brief |
| Proteger 28 | Only needed services | Not described in the brief |
| Detetar 2 | Central event collection | Even option 1 needs central logs, which do not exist |
| Detetar 6 | Staff monitoring | Not described in the brief |
| Detetar 8 | Unauthorised mobile apps | No company mobile devices are described |
| Responder 4 | Sharing per response plan | There is no response plan |
| Responder 6 | Voluntary external sharing | Not described in the brief |
| Responder 10 | Vulnerability reports | No channel for such reports is described |

## Check notes (3 Dec 2026, not printed in the report)

- All 79 answers were compared with the full brief, including the architecture diagram on p. 2. **No answer contradicts the brief.**
- The diagram adds evidence that was not used before: a DMZ for WEB01, an isolated guest network and a BACK01 backup server. It supports Identificar 3 and Proteger 5, 18 and 29.
- **Detetar 12 kept at 1** (as submitted). It is a weak item: option 1 says detection is "measured ad hoc", and the brief describes no measurement. Be ready to defend it in the oral.
- **Detetar 9 kept at 1.** It is the weakest of the answered items: the brief does not say the partner is monitored. It is defended by the individual VPN accounts (activity can be attributed) and the basic alerts.
- The full per-question table (79 rows, with the evidence for every answer) is in the git history of this file (version before 9 Dec 2026), if a question in the oral needs it.
- The reasons for the 38 stated answers (by area of the brief) and the 21 inferred answers (one line each) are in the version of 9 Dec 2026 (commit e36323a on branch tiago). They are no longer printed, but they are the basis for oral answers.
