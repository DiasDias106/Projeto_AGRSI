# R5. Capability analysis (draft v4, Tiago, 5 Dec 2026)

Target: about 2.25 pages in the report. Detailed tables go to the CiberCheckUp appendix. British spelling, as in the brief and R2.
Framework: QNRCS version 1.0 (CNCS; English edition April 2020), files `QNRCS.pdf` and `QNRCS-eng.pdf` in this folder. Appendices: A = risk register (R2), B = calculations (R4), C = CiberCheckUp responses and evidence, D = full control-to-capability matrix. X1 and X2 come from `Controls(0.1)_en.md` (André); his cost assumptions were confirmed on 8 Dec and do not change this section.

---

## 5.1 Purpose and method

A control can lower a risk without giving the company a capability, which needs people, a process and evidence that it works. We completed the CNCS CiberCheckUp once, for the initial company context, on 4 Dec 2026 (questionnaire "Capacidades Mínimas", 79 questions in five objectives: Identificar, Proteger, Detetar, Responder and Recuperar, i.e. Identify, Protect, Detect, Respond and Recover). The export shows no version number, so we record the date and the framework (QNRCS version 1.0). The QNRCS has no named maturity levels, so we use the tool's three options per question (levels 1 to 3) as the level criteria, and the QNRCS evidence lists to decide what a control can prove.

We answered only from the brief's initial practices: the option the brief states (S), the lowest option the facts allow when they are partial (I, 21 answers), and blank when the brief says nothing or no option fits (B, 20 answers). The tool reads a blank as "not applicable"; for us it means "no evidence", so we credited no capability we could not show. The answers, the export and the evidence are in Appendix C.

## 5.2 Initial result and main weaknesses

The tool placed the company at **level 1 in all five objectives**. Only four of the 59 answered questions reached option 2 (supplier contracts, remote access, network zones and detection roles), and none reached option 3. The main weaknesses are: (1) **informal governance**: ad hoc risk management, a policy with no scheduled review, and inventories without owners, criticality and dependencies; (2) **weak access and patching**: no MFA, access reviews on manual request, and no update deadlines by criticality; (3) **basic detection**: alerts, but no central monitoring; (4) **untested response and recovery**: an untested procedure, online same-site backups last restored 18 months ago, and no continuity plan. The 20 blanks could hide gaps or strengths, but with 55 of the 59 answers at option 1, another choice is unlikely to change a level.

## 5.3 Control-to-capability matrix

Table 5.1 shows what each control can change (Q = question number in the tool). Appendix D adds the mechanism and the specific aspects of each control.

**Table 5.1. Control-to-capability matrix (short version)**

| Control | Objective and questions it can move | Prerequisites | Evidence | Main limitation |
|---|---|---|---|---|
| C1 EDR | Detetar Q4, Q7; Responder Q11 | Agents on all devices; staff who triage alerts | Coverage report; handled alerts; a tested containment | Without triage it is a tool, not monitoring. No 24/7 coverage |
| C2 Project authorisation and access reviews | Proteger Q1, Q4 | Owner per project; review schedule | Review records; separation tests | Project data only. No MFA, no classification |
| C3 Fire detection and suppression | Proteger Q30 | Maintenance contract; alarm procedure | Inspection and test records | No off-site copy, no continuity plan |
| C4 Intrusion detection and CCTV | Detetar Q5; Proteger Q2 | Someone who answers alarms; footage retention | Alarm logs; response times | Does not lower intrusion frequency |
| C5 Second supplier and safety stock | Identificar Q18 (partly); Proteger Q30 | Contract; stock monitoring | Signed contract; stock records | Consumables only. Not a supplier security assessment |
| C6 Generator | Proteger Q30, Q12 (partly) | Fuel; test runs | Test-run log | No continuity plan. Single Internet link remains |
| C7 MFA (remote and privileged) | Proteger Q3 | Enrolment of all remote and admin users; factor recovery | Enrolment report; exceptions list | Other accounts stay without MFA |
| C8 Central patch management | Identificar Q12, Q1–Q2 (partly); Proteger Q15, Q23; Detetar Q10 | Inventory; deadlines by criticality; owners | Patch-compliance reports | Does not fix custom application logic |
| X1 Off-site immutable backup | Proteger Q18, Q21 (partly), Q30; Recuperar Q1 | Separate credentials; approved retention; two restore tests a year | Restore-test reports; approved retention policy | Without tests it is only storage. No recovery or communication plan |
| X2 Annual supplier security review | Identificar Q18, Q19, Q6 (partly); Detetar Q9 (partly) | Checklist; list of critical suppliers; supplier cooperation | Completed checklists; actions on findings | Once a year, not monitoring. Needs the supplier's help |

**Overlaps, dependencies and conflicts.** C7, C8 and X2 act on separate D1 entry routes (stolen credentials, patchable flaws, partner routes), and C1 and X1 act later (C1 stops encryption, X1 shortens recovery), so none double counts. C7 checks who the user is, C2 what the user may open, and X2 yearly that partner access still fits. C3, C4 and C6 protect the site and power but not the data; X1 fills this gap and gives two of the three QNRCS evidence items for PR.PI-4, but a backup policy document is still needed. C1, X1 and X2 depend on staff to triage alerts, run restore tests and follow up findings: without them, each is a purchase, not a capability. We found no conflict between the ten controls.

## 5.4 Joint projection and gaps

Table 5.2 assumes that all ten controls are implemented **and operated with their prerequisites**. We projected per question, crediting a question only when a control gives both the practice and the QNRCS evidence for it. Most QNRCS evidence lists start with a written policy or procedure, which most controls do not provide.

**Table 5.2. Projected level per objective with all ten controls**

| Objective | Initial | Projected | What the controls add | Still missing for level 2 (QNRCS subcategory) |
|---|---|---|---|---|
| Identificar | 1 | 1 | Vulnerabilities handled by a process (C8); supplier risk assessed and reviewed (X2, C5); better inventory for patching (C8, partly) | Risk method and criteria (ID.AR-4, ID.GR-1); classification and critical-asset list (ID.GA-5, ID.AO-4); resilience requirements (ID.AO-5); policy communicated (ID.GV-1) |
| Proteger | 1 | 1 | Access procedures and reviews (C2); MFA (C7); physical monitoring (C4); patch process (C8); site resilience (C3, C6); off-site copy with restore tests (X1) | Recurring training (PR.FC-1); change control (PR.PI-3); data protection rules (PR.SD-1); improvement of protection processes (PR.PI-7); tested response and recovery plans (PR.PI-10) |
| Detetar | 1 | 1 (close to 2) | Endpoint and malware detection (C1); physical monitoring (C4); automatic vulnerability scans (C8); partner checks (X2, partly) | Central collection and correlation of events (DE.AE-3); impact of events determined (DE.AE-4); detection processes tested (DE.PD-3); staff who triage alerts |
| Responder | 1 | 1 | Automatic isolation of an endpoint (C1, partly) | A response plan (RS.PR-1); known roles (RS.CO-1); reporting criteria (RS.CO-2); sharing by plan (RS.CO-3); forensics (RS.AN-3) |
| Recuperar | 1 | 1 | Recovery from a tested off-site copy (X1); smaller losses from fire, power cuts and supply stops (C3, C5, C6) | A recovery plan (RC.PR-1, beyond the backup step); communication of recovery activities (RC.CO) |

**Why no objective rises.** Most of the ten controls are technical purchases that raise single questions; only C2, X1 and X2 bring a routine. Level 2 in every objective also needs documented processes, plans, training and tests, and a purchase does not by itself establish governance, coverage, training or tested operation (brief, Section 4). Detetar comes closest: four of its ten answered questions could move (Q4, Q5, Q7, Q10), but central collection (Q2) and detection tests are missing, and C1 only monitors if staff handle its alerts. Recuperar stays at 1 because X1 can move Q1, but Q2 and Q3 need a communication plan.

**Limits.** Neither the tool nor the QNRCS says how answers become a level; we assumed that a level needs most questions at that option. The projection assumes the controls are operated well and is our reading, not a second run of the tool. The next step is not more technology but the practices the controls assume: a reviewed policy, a simple risk method, recurring training and a tested response plan.
