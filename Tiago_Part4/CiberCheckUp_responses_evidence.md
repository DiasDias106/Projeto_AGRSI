# Appendix C. Initial CiberCheckUp responses, evidence and assumptions

Draft for the "CiberCheckUp evidence" appendix (brief Section 4: "Initial responses and actual results, plus the evidence/assumptions used"). Shortened on 9 Dec 2026: a reason per question only for the inferred and blank answers.

We completed the CNCS CiberCheckUp (questionnaire "Capacidades Mínimas", 79 questions) once, on 4 Dec 2026, for the company's initial state, with no control assumed. The export (CiberCheckUp_Resultados.pdf, in Portuguese, included in the submission) lists every answered question with its option and shows no version number; its result page closes this appendix. Framework: QNRCS version 1.0 (CNCS, English edition, April 2020). Result: level 1 in all five objectives.

All answers come from the brief's description of the company (Section 2, p. 2: the text, the architecture diagram and the table "Initial practice and evidence"). Each question has options 1 to 3, or blank, which the tool calls "not applicable" and we read as "no evidence". Most answers rest on the same few facts, so we justify the 38 stated answers by area (C.1) and give a reason per question only where we had to judge: the 21 inferred answers (C.2) and the 20 blanks (C.3). Question numbers are the tool's own; the export numbers only the answered questions.

**Table C.1. Answers per objective (no answer reached option 3; inferred answers are counted in the option columns)**

| Objective | Questions | Option 1 | Option 2 | Blank | Inferred |
|---|---|---|---|---|---|
| Identificar | 20 | 15 | 1 | 4 | 4 |
| Proteger | 30 | 18 | 2 | 10 | 7 |
| Detetar | 13 | 9 | 1 | 3 | 6 |
| Responder | 13 | 10 | 0 | 3 | 4 |
| Recuperar | 3 | 3 | 0 | 0 | 0 |
| **Total** | **79** | **55** | **4** | **20** | **21** |

## C.1 Stated answers (38)

The brief states each of these practices. The practice exists but is informal, partial or untested, which is what option 1 describes. Options 2 and 3 need documented, reviewed or tested processes, which the brief rules out.

**Table C.2. Facts behind the stated answers at option 1**

| Area of the brief | Facts used | Questions |
|---|---|---|
| Governance and people | Basic policy with no scheduled review; ad hoc risk management; onboarding guidance but no recurring training; inventories with gaps in owners, criticality and dependencies | Identificar 1, 8, 10, 16, 17; Proteger 6, 20 |
| Access, updates and detection | Individual accounts and untested project-level authorisation; no update deadlines by criticality, and an open CVSS 9.8 flaw (Section 6); basic alerts, without central monitoring | Identificar 12; Proteger 4, 12; Detetar 1, 4 |
| Architecture (text and diagram) | DMZ, segmented zones and an isolated guest network; HTTPS portal; partner VPN; customers, partner, payment provider and carriers named | Identificar 3, 4; Proteger 5, 10 |
| Recovery and facilities | Daily online backups at the same site, last restore test 18 months ago; one Internet connection; UPS for servers and network only; no generator; access cards and escorted visitors | Proteger 2, 18, 30 |
| Information and suppliers | Confidential projects can be flagged, but there is no classification policy; suppliers known by contract but never assessed; fixed retention periods; deletion requests reviewed one by one | Identificar 5, 18; Proteger 19 |
| Response and continuity | Generic, untested procedure: report to IT, preserve logs, isolate systems, inform management "when material"; no continuity plan | Identificar 20; Proteger 21, 26; Detetar 13; Responder 1, 2, 3, 8, 11, 12; Recuperar 1, 2, 3 |

Three stated answers reach option 2, because the brief describes more than an informal practice: **Identificar 19** (supplier contracts include security, as confidentiality clauses), **Proteger 29** (networks segmented by purpose, with a DMZ and an isolated guest network) and **Detetar 11** (the IT lead coordinates security and staff report incidents to IT). None reaches option 3: the brief rules out periodic supplier assessment, regular network review and an established detection process. Proteger 5 uses the same segmentation facts as Proteger 29 but stays at 1, because its option 2 needs approved network changes.

## C.2 Inferred answers (21)

The brief gives only partial facts here. We chose the lowest option these facts allow (option 1, except Proteger 3) and wrote down the assumption. These are the answers we are least sure of; Detetar 9 and 12 are the weakest.

- **Identificar 2** (software inventoried): assumed to be in the same asset inventories, with the same gaps.
- **Identificar 6** (supply chain identified): suppliers are known by contract, so we assume a basic supplier record.
- **Identificar 9** (resilience requirements): UPS and a cooled technical room show minimum requirements, assumed informal. With no continuity plan, options 2 and 3 do not fit.
- **Identificar 14** (threats identified): with ad hoc risk management, at most a generic list of threats exists.
- **Proteger 1** (identity lifecycle): access and offboarding depend on manual requests, so we assume new access copies past patterns, as option 1 says.
- **Proteger 3** (remote access), **option 2**: the partner's individual VPN accounts show that remote access is controlled, and we assume they use the ID01 identities. "No MFA" rules out option 3.
- **Proteger 8** (management roles): the IT lead reports to management, which approved the policy; the roles are assumed informal.
- **Proteger 9** (stored data protected): flagged confidential projects and fixed retention periods are basic rules, but there is no classification.
- **Proteger 14** (integrity checks): approved versions "should be protected", but authorisation was never tested, so checks are not systematic.
- **Proteger 15** (secure baseline): no baseline is described and updates have no deadlines, so settings are assumed informal.
- **Proteger 22** (security in HR): staff have individual accounts and onboarding, so they are recorded; no hiring rules are described.
- **Detetar 3** (event impact classified): management is informed "when material", an informal judgement of impact.
- **Detetar 5** (physical environment monitored): cards and escorts, but no intrusion detection or CCTV; incidents are assumed to be recorded ad hoc.
- **Detetar 7** (malicious code detected): no antivirus or EDR is described, so detection is assumed to be reactive.
- **Detetar 9** (service-provider activity): the partner's individual VPN accounts make its activity traceable, but with basic alerts any detection is manual. Weakest item: the brief does not say the partner is monitored.
- **Detetar 10** (vulnerabilities detected): the known CVSS 9.8 flaw shows some one-off search; updates have no deadlines.
- **Detetar 12** (detection processes tested): the basic alerts are at most checked ad hoc, and the response procedure is untested. Weak item: the brief describes no measurement.
- **Responder 5** (coordination with stakeholders): there is no response plan, so communication is assumed to be ad hoc.
- **Responder 7** (notifications investigated): incidents go to IT and logs are kept, but the record is assumed to be unstructured.
- **Responder 9** (forensic analysis): "preserve logs" keeps evidence, but there is no procedure or chain of custody.
- **Responder 13** (vulnerabilities mitigated or accepted): risk management is ad hoc, there is no register of accepted risks, and the CVSS 9.8 flaw is open.

## C.3 Blank answers (20)

**Not described (15).** The brief says nothing about these practices, so any option would invent a capability (brief, Section 4).

- Identificar 7 (mission and strategy), 11 (legal and regulatory requirements; the retention periods are business rules, not legal evidence) and 13 (sharing of threat information).
- Proteger 7 (duties of privileged users), 11 and 27 (removable media), 17 (change management), 24 (maintenance), 25 (remote maintenance; the partner VPN is for files, not maintenance) and 28 (only needed services run).
- Detetar 6 (staff monitoring) and 8 (mobile devices).
- Responder 4 (sharing under a response plan; there is no plan and no record of stakeholders), 6 (voluntary external sharing) and 10 (intake of vulnerability reports).

**No option fits (5).** The brief describes the practice, but even option 1 claims more than the company has.

- Identificar 15: option 1 needs a documented risk method, and risk management is "ad hoc".
- Proteger 13: every option claims some protection against data exfiltration; none is described, and D2 shows the gap.
- Proteger 16: option 1 claims minimum security requirements for development; the custom application has a CVSS 9.8 flaw and untested authorisation.
- Proteger 23: option 1 needs a vulnerability assessment plan, and updates have no deadlines.
- Detetar 2: option 1 needs central log collection, but the brief says "without central monitoring".

## C.4 Tool questions and QNRCS subcategories

The tool's questions follow the titles of the QNRCS v1.0 subcategories. This mapping is our reading of the wording; the tool does not print the codes.

- **Identificar:** ID.GA-1 to ID.GA-4 (Q1–Q4), ID.GA-5 (Q5), ID.AO-1 (Q6), ID.AO-3 (Q7), ID.AO-4 (Q8), ID.AO-5 (Q9), ID.GV-1 (Q10), ID.GV-2 (Q11), ID.AR-1 (Q12), ID.AR-2 (Q13), ID.AR-3 (Q14), ID.AR-4 (Q15), ID.GR-1 (Q16), ID.GR-3 (Q17), ID.GL-1/2 (Q18), ID.GL-3 (Q19), ID.GL-5 (Q20).
- **Proteger:** PR.GA-1 to PR.GA-5 (Q1–Q5), PR.FC-1 (Q6), PR.FC-2 (Q7), PR.FC-4 (Q8), PR.SD-1 to PR.SD-6 (Q9–Q14), PR.PI-1 to PR.PI-3 (Q15–Q17), PR.PI-4 (Q18), PR.PI-6 (Q19), PR.PI-7 (Q20), PR.PI-10 (Q21), PR.PI-11 (Q22), PR.PI-12 (Q23), PR.MA-1/2 (Q24–Q25), PR.TP-1 to PR.TP-5 (Q26–Q30).
- **Detetar:** DE.AE-2 to DE.AE-4 (Q1–Q3), DE.MC-1 to DE.MC-6 (Q4–Q9), DE.MC-8 (Q10), DE.PD-1 (Q11), DE.PD-3 (Q12), DE.PD-4 (Q13).
- **Responder:** RS.PR-1 (Q1), RS.CO-1 to RS.CO-5 (Q2–Q6), RS.AN-1 (Q7), RS.AN-2 (Q8), RS.AN-3 (Q9), RS.AN-5 (Q10), RS.MI-1 to RS.MI-3 (Q11–Q13).
- **Recuperar:** RC.PR-1 (Q1), RC.CO (Q2–Q3).

## Check notes (3 Dec 2026, not printed in the report)

- All 79 answers were compared with the full brief, including the architecture diagram on p. 2. **No answer contradicts the brief.**
- The diagram adds evidence that was not used before: a DMZ for WEB01, an isolated guest network and a BACK01 backup server. It supports Identificar 3 and Proteger 5, 18 and 29.
- **Detetar 12 kept at 1** (as submitted). It is a weak item: option 1 says detection is "measured ad hoc", and the brief describes no measurement. Be ready to defend it in the oral.
- **Detetar 9 kept at 1.** It is the weakest of the answered items: the brief does not say the partner is monitored. It is defended by the individual VPN accounts (activity can be attributed) and the basic alerts.
- The full per-question table (79 rows, with the evidence for every answer) is in the git history of this file (version before 9 Dec 2026), if a question in the oral needs it.
