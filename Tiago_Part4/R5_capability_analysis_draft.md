# R5. Capability analysis (draft v2, Tiago, 4 Dec 2026)

Target: about 2.25 pages in the report. Detailed tables go to the CiberCheckUp appendix.
Open item marked **[TODO]**: the framework's level names and criteria (the QNRCS document linked by the tool is not in the project folder yet). X1 and X2 come from `Controls(0.1)_en.md` (André) and still carry his `[ANDRÉ TO CONFIRM]` marks on costs, not on scope.

---

## 5.1 Purpose and method

A control can have an effect on risk without giving the company a capability. A capability needs people, a process and evidence that it works. We use the CNCS CiberCheckUp to keep these two ideas apart.

We completed the tool once, for the initial company context, on 4 Dec 2026 (questionnaire "Capacidades Mínimas", 79 questions in five objectives: Identificar, Proteger, Detetar, Responder, Recuperar). The export shows no version number. **[TODO: framework document and version linked by the tool.]** The full answers, the export and the evidence for each answer are in Appendix X.

We answered only from the facts in the brief, mainly the "Initial practice and evidence" text (p. 2). We used three rules:

- **Stated (S):** the brief describes the practice, so we chose the option that matches it.
- **Inferred (I):** the brief gives partial facts, so we chose the lowest option those facts allow (21 answers).
- **Blank (B):** the brief says nothing, or no option fits the facts (20 answers). The tool reads a blank as "not applicable". For us it means "no evidence". We did not credit a capability we could not show.

Why the lowest option: choosing a higher option would invent a practice. A blank is more honest than a guess, and it did not raise any level (see 5.2).

## 5.2 Initial result and main weaknesses

The tool placed the company at **level 1 in all five objectives**. Only four of the 59 answered questions reached option 2: supplier contracts (Identificar 19), remote access (Proteger 3), network zones (Proteger 29) and detection roles (Detetar 11). No question reached option 3.

The main weaknesses are:

1. **Governance is informal.** Risk management is ad hoc, and the security policy has no scheduled review. Inventories lack owners, criticality and dependencies. This is why most Identificar answers stay at 1.
2. **Access is weak.** There is no MFA, and access reviews and offboarding depend on manual requests.
3. **Patching has no deadlines.** A CVSS 9.8 flaw on the portal shows the result (p. 6).
4. **Detection is basic.** There are only basic alerts, with no central monitoring.
5. **Response and recovery are untested.** The response procedure was never tested. Backups are online and on the same site, and the last restore test was 18 months ago. There is no continuity plan.

Uncertainty: the export does not explain how the tool turns answers into a level. The 20 blanks could hide gaps or strengths, but with 59 answers mostly at 1, a different choice is unlikely to change any level.

## 5.3 Control-to-capability matrix

Table 5.1 shows what each control can change. "Q" is the question number in the tool. A control often moves one question, but it rarely moves a whole objective on its own. The full version, with mechanism and prerequisites, is in Appendix X.

**Table 5.1. Control-to-capability matrix (short version)**

| Control | Objective and questions it can move | Prerequisites | Evidence | Main limitation |
|---|---|---|---|---|
| C1 EDR | Detetar Q4, Q7; Responder Q11 | Agents on all devices; staff who triage alerts | Coverage report; handled alerts; a tested containment | Without triage it is a tool, not monitoring. No 24/7 coverage |
| C2 Project authorization and access reviews | Proteger Q1, Q4 | Owner per project; review schedule | Review records; separation tests | Project data only. No MFA, no classification |
| C3 Fire detection and suppression | Proteger Q30 | Maintenance contract; alarm procedure | Inspection and test records | No off-site copy, no continuity plan |
| C4 Intrusion detection and CCTV | Detetar Q5; Proteger Q2 | Someone who answers alarms; footage retention | Alarm logs; response times | Does not lower intrusion frequency |
| C5 Second supplier and safety stock | Identificar Q18 (partly); Proteger Q30 | Contract; stock monitoring | Signed contract; stock records | Consumables only. Not a supplier security assessment |
| C6 Generator | Proteger Q30, Q12 (partly) | Fuel; test runs | Test-run log | No continuity plan. Single Internet link remains |
| C7 MFA (remote and privileged) | Proteger Q3 | Enrolment of all remote and admin users; factor recovery | Enrolment report; exceptions list | Other accounts stay without MFA |
| C8 Central patch management | Identificar Q12, Q1–Q2 (partly); Proteger Q15, Q23; Detetar Q10 | Inventory; deadlines by criticality; owners | Patch-compliance reports | Does not fix custom application logic |
| X1 Off-site immutable backup | Proteger Q18, Q21 (partly), Q30; Recuperar Q1 | Separate credentials; approved retention; two restore tests a year | Restore-test reports; approved retention policy | Without tests it is only storage. No recovery or communication plan |
| X2 Annual supplier security review | Identificar Q18, Q19, Q6 (partly); Detetar Q9 (partly) | Checklist; list of critical suppliers; supplier cooperation | Completed checklists; actions on findings | Once a year, not monitoring. Needs the supplier's help |

**Overlaps, dependencies and conflicts**

- C7 and C8 both reduce D1, but through different entry routes (stolen credentials and patchable flaws). Their capability effects do not overlap.
- C2 and C7 complement each other. C7 checks who the user is, and C2 checks what the user may open.
- C1 depends on people. Its detection value needs staff who read and act on alerts. The brief does not show those staff.
- C3, C4 and C6 protect the site and the power supply, but not the data. X1 fills this gap: after a fire or ransomware, a clean copy exists off site.
- C1 and X1 act on D1 at different times. C1 stops encryption early, and X1 shortens recovery when encryption still happens.
- X2 completes C2 and C7 for the partner. C7 adds MFA to its VPN, C2 limits what it opens, and X2 checks once a year that this still holds.
- X1 and X2 depend on people most of all. X1 without restore tests and X2 without a checklist and follow-up are purchases, not capabilities.
- We found no conflict between the ten controls.

## 5.4 Joint projection and gaps

Table 5.2 assumes that all ten controls are implemented **and operated with their prerequisites**. We projected per question: in the tool, option n of a question describes level n. We credited a question only when a control gives the practice and the evidence it asks for.

**Table 5.2. Projected level per objective with all ten controls**

| Objective | Initial | Projected | What the controls add | Still missing for level 2 |
|---|---|---|---|---|
| Identificar | 1 | 1 | Vulnerabilities handled by a process (C8); supplier risk assessed and reviewed (X2, C5); better inventory for patching (C8, partly) | Risk method and criteria; classification and critical-asset list; continuity requirements; policy awareness |
| Proteger | 1 | 1 | Access procedures and reviews (C2); MFA (C7); physical monitoring (C4); patch process (C8); site resilience (C3, C6); off-site copy with restore tests (X1) | Recurring training; change management; data classification; policy review; tested response plans |
| Detetar | 1 | 1 (close to 2) | Endpoint and malware detection (C1); physical monitoring (C4); automatic vulnerability scans (C8) | Central collection and correlation of events; an event process with impact criteria; staff who triage alerts; detection tests |
| Responder | 1 | 1 | Automatic isolation of an endpoint (C1, partly) | A response plan with roles and escalation; playbooks; reporting criteria; a communication plan; a forensic procedure |
| Recuperar | 1 | 1 (close to 2) | Recovery from a tested off-site copy (X1); smaller losses from fire, power cuts and supply stops (C3, C5, C6) | A written recovery plan; a communication plan for staff, customers and management (Q2, Q3) |

**[TODO: replace "level 1/2" with the framework's level names.]**

**Why no objective rises.** Most of the ten controls are technical purchases. They raise single questions in each objective. X1 and X2 bring the only process elements (restore tests and a supplier review), and they raise questions in Proteger, Recuperar and Identificar. But level 2 in every objective needs documented processes, plans, training and tests. No control in the catalogue gives those. As the brief says, a purchase does not by itself establish governance, coverage, training or tested operation.

**Why Recuperar is close to 2.** X1 can move Q1 (recovery using backups), but Q2 and Q3 ask for a communication plan, and no control gives one.

**Why Detetar is close to 2.** Four of its ten answered questions could move to option 2 (Q4, Q5, Q7, Q10). We kept it at 1 because the central-collection gap (Q2) and the lack of detection tests remain, and because C1 only gives monitoring if staff handle its alerts.

**Limits of the projection.**

- The tool does not publish how it turns answers into a level. We assumed that a level needs most questions of the objective at that option.
- The projection credits controls that are operated well. If C1 has no one to triage alerts, or C8 has no deadlines, the projected gains in Detetar and Proteger disappear.
- We did not run the tool a second time, as the brief allows.

**What would move the levels.** The cheapest path to level 2 is not more technology. It is the practices the controls assume: a reviewed policy, a simple risk method, recurring training, an offline backup with tested restores, and a tested response plan. X1 gives the offline backup with tested restores, so the other four practices remain as the gaps.
