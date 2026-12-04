# Part 4: Capability analysis (draft, Tiago)

Status, 4 Dec 2026: result received (level 1 in all objectives); table B mapped to tool questions; table C drafted. Earlier note (3 Dec): The CiberCheckUp site and the CNCS framework could not be read from here (the site blocks automated access). The framework objectives, level names and criteria are therefore **not filled in yet**. They must come from the tool's final report and the framework version it uses. The "CSF function" column is only a working hint (the QNRCS follows the NIST CSF functions). Replace it with the framework's own objective names.

---

## A. Answer sheet for the CiberCheckUp (initial company context)

Use this when you fill in the tool. Answer **once**, with the **initial** practices only (no control C1 to C8, X1 or X2 is in place yet). When a question asks about something the brief does not say, pick the lower answer and write the assumption in the last column. Do not credit a capability the case does not show.

| Area | What the brief says (initial state) | How to answer | Assumption or uncertainty to record |
|---|---|---|---|
| Policy and governance | Basic security policy approved, no scheduled review. IT lead coordinates security and reports to management. | Policy exists, but it is not reviewed or maintained. | None. The brief states it. |
| Risk management | Ad hoc. | Not formal. No method, no register, no review cycle. | This project's register is not the company's initial state. |
| Asset inventory | Inventories exist but have gaps in owners, criticality and dependencies. | Partial. | We assume the inventory covers devices but is not complete. |
| Training and awareness | Onboarding guidance, no recurring training. | Initial only. No recurring programme. | None. |
| Identity and access | Individual accounts. **No MFA.** Access reviews and offboarding depend on manual requests. | Individual accounts only. No MFA, no periodic review. | We assume no privileged-access management, because the brief does not mention it. |
| Vulnerability and patch management | Updates have no deadlines by criticality. | Updates happen, but with no process or deadlines. | The brief does not say how often updates happen. Answer "informal". |
| Detection and monitoring | Basic alerts. No central monitoring or continuous coverage. | Basic, not centralised, not 24/7. | None. |
| Backups and recovery | Daily online backups at the same site. No external, offline or immutable copy. Last restore test 18 months ago. | Backups exist, but there is no separated copy and no recent test. | None. |
| Network and suppliers of service | One Internet connection. | No redundancy. | None. |
| Power and facilities | UPS covers servers and network, not printers. Cooled technical room. Card access, escorted visitors. No generator, no automatic fire suppression. | Physical access control exists. Fire and power resilience are partial. | None. |
| Information classification and retention | Confidential projects can be flagged. No complete classification policy. Retention 90 days after delivery or 30 days after cancellation. Deletion requests reviewed one by one. | Partial. Labels exist, policy does not. | None. |
| Suppliers | Confidentiality clauses exist. No periodic security assessment. | Contract clauses only. | None. |
| Incident response | Generic procedure, never tested: report to IT, keep logs, isolate systems, tell management when material. | A procedure exists, but it is not tested. | None. |
| Business continuity | No formal continuity plan. | None. | None. |

After the tool finishes, save: the final report (PDF), the tool version and the date. The brief requires the actual answers and results as an appendix.

---

## B. Control-to-capability matrix (rows C1 to C8; X1 and X2 after 3 Dec)

"Credit only practices and evidence that the controls provide" (brief, Section 4). Each row separates what the control **does by design** from the capability the company must still **show** (people, process, evidence).

| Control | CiberCheckUp objective(s) and questions it can move (Q = question number in the tool) | Specific aspects it can influence | Mechanism (short) | Prerequisites | Evidence that would show the capability | Limitations (what it does not give) |
|---|---|---|---|---|---|---|
| **C1** EDR on servers and workstations | Detetar Q4 (anomalous behaviour), Q7 (malicious code); Responder Q11 (containment) | Endpoint detection, continuous monitoring of endpoints, containment of malware | Detects and blocks attacker behaviour after entry, which prevents generalised encryption in 60% of D1 cases | Agents on every server and workstation; someone who reads and acts on alerts; a defined response path | Coverage report (share of devices with an active agent); alert-handling records; a tested containment | Without people who triage alerts, it is a tool, not a monitoring capability. No 24/7 coverage is stated. Does not fix project-level authorisation (D2). Does not create backups or a tested response plan. |
| **C2** Project authorisation and access reviews | Proteger Q1 (access lifecycle), Q4 (least privilege, periodic review) | Access control by project, separation between customers, periodic access review | Enforces project-level access in the application and file service, tests separation, and reviews permissions | Ownership of each project's access; a list of who needs what; a review schedule | Records of periodic reviews; separation test results; removed permissions | Covers access to project data only. Does not add MFA, does not fix offboarding in other systems, does not classify information. |
| **C3** Automatic fire detection and suppression | Proteger Q30 (resilience); no Recuperar question moves | Physical protection of the production site and the technical room | Detects and suppresses fire early, so the destructive F1 scenario is 60% less frequent | Installation; maintenance contract; staff who know the alarm procedure | Maintenance and inspection records; test reports | Does not provide off-site backups or a continuity plan. A fire that still spreads keeps its full loss. |
| **C4** Physical intrusion detection and CCTV | Detetar Q5 (physical monitoring); Proteger Q2 (external persons monitored) | Monitoring of physical access, detection of intrusion | Detects intrusion early, so one printer is stolen instead of five | Alarm monitoring and a response route (who comes, how fast); retention of footage | Alarm logs; response times; footage retention records | Does not lower the frequency of intrusion. Does not by itself create an incident-response capability. |
| **C5** Alternative consumables supplier and safety stock | Identificar Q18 (supply-chain risk managed, partly); Proteger Q30 | Supply-chain dependency, operational resilience | 30 days of stock and a second supplier stop production halts in O1 | Contract with the second supplier; stock rotation; someone who watches stock levels | Signed supply contract; stock records | Covers consumables only. It is not a supplier **security** assessment, so the supplier gap stays. |
| **C6** Generator for essential systems and partial production | Proteger Q30 (critical systems resilient), Q12 (availability, partly) | Power resilience, continuity of essential systems | Keeps 50% of production for 24 h during a power cut (O2 loss falls to 1.5 days) | Fuel supply; regular test runs; a list of what the generator feeds | Test-run records; maintenance log | No continuity plan comes with it. It does not cover the single Internet link. |
| **C7** MFA on remote and privileged access | Proteger Q3 (option 3 names two-factor remote access) | Strong authentication for remote and privileged accounts | Blocks 80% of the stolen-credential paths into D1 (D1 frequency × 0.60) | Enrolment of all remote and admin users; a recovery process for lost factors | Enrolment report; list of exceptions; sign-in logs | Does not cover all accounts (only remote and privileged). Does not fix authorisation errors or access reviews (C2). |
| **C8** Centralised security patch management | Identificar Q12 (vulnerabilities treated by a process), Q1–Q2 (inventory, partly); Proteger Q23 (vulnerability plan), Q15; Detetar Q10 | Patch process, deadlines by criticality, asset visibility for patching | Blocks 80% of the patchable-vulnerability paths into D1 (D1 frequency × 0.80) | An inventory of the systems to patch; deadlines by criticality; owners | Patch-compliance reports; deadline records | Does not fix custom application logic (e.g. project authorisation). A tool without deadlines and owners is not a vulnerability-management process. |
| **X1** Off-site, encrypted, immutable backup of ID01 and FS01, with two restore tests a year (ISO/IEC 27002:2022, 8.13) | Proteger Q18 (backups kept and tested), Q21 (partly: restore tests only), Q30; Recuperar Q1 (recovery using backups) | Separated backup copy, tested restore, recovery of data after D1 or F1 | A daily copy outside the domain and the site, which ransomware cannot encrypt; recovery in 4 days instead of 10 (D1 impact only, no change in frequency) | Off-site storage contract; credentials separate from the domain; retention approved by management; an isolated place for restore tests; the IT lead runs the tests | Restore-test reports (two a year); retention policy approved by management; storage contract; backup logs | Without the restore tests it is only storage, and the 10-day recovery stays. Covers ID01 and FS01 data, not a full recovery plan or a communication plan. Does not prevent the attack |
| **X2** Annual security review of the modelling partner and critical suppliers (ISO/IEC 27002:2022, 5.22) | Identificar Q18 (supply-chain risk managed), Q19 (option 3 names periodic assessment), Q6 (partly); Detetar Q9 (partly); Proteger Q1, Q4 (partner accounts only) | Supplier security assessment, review of the partner's VPN and SMB access | A yearly checklist review finds and closes partner weaknesses before use; assumed to remove 40% of the residual D1 paths (D1 frequency × 0.90) | A written checklist; a formal list of critical suppliers; supplier cooperation; access to the partner's accounts and SMB permissions; management decides on findings | Completed checklists; list of critical suppliers; findings and the actions taken; removed partner permissions | A snapshot once a year, not continuous monitoring. Depends on the supplier's cooperation. Does not replace C2 or C7. No exercise of continuity with suppliers (Identificar Q20) |

### Overlaps, dependencies and conflicts (for the R5 text)
- **C7 and C8 overlap on D1** but act on different entry routes (stolen credentials versus patchable flaws). Their effects are distinct, so they do not double-count.
- **C1 depends on people.** EDR raises detection only if someone handles alerts. Without that, the projected level for detection should stay low.
- **C2 and C7 complement each other.** C7 checks who you are; C2 checks what you may open.
- **C3, C4 and C6** improve physical and power resilience, but none of them creates a continuity plan, tested backups or an off-site copy. X1 covers the off-site copy and the restore tests for ID01 and FS01 data.
- **X1 closes the gap left by C3, C4 and C6** for data: after a fire or ransomware, a clean copy exists off site. It does not create a continuity or communication plan.
- **X1 and C1 act on D1 at different times.** C1 stops encryption early; X1 shortens recovery when encryption happens. No double counting, because X1 changes impact and C1 changes the share of severe cases.
- **X2 complements C2 and C7** for the partner: C7 adds MFA to its VPN, C2 limits what it opens, and X2 checks once a year that this is still true. X2 covers only the D1 paths left after C7 and C8, so it does not double-count them.
- **No control covers** recurring training, a scheduled policy review, formal risk management, or a tested incident-response plan (X2 covers supplier security assessment). These gaps will limit the projected levels for governance and response.

---

## C. Joint projection and gaps (one row per framework objective) — DRAFT 4 Dec

Initial result (CiberCheckUp export, 4 Dec 2026): level 1 in all five objectives. The tool does not show how it turns answers into a level. So the projection below works per question: in each question, option n describes level n. "Raised" means the control, **if implemented and operated with its prerequisites**, would support the next option for that question. X1 and X2 are in table B; table C in R5_capability_analysis_draft.md includes them.

| Objective | Initial | Projected with C1–C8 | Questions the controls can raise | Still missing for level 2 (not provided by any control) |
|---|---|---|---|---|
| Identificar | 1 | 1 | Q12 by C8 (vulnerabilities handled by a process); Q1–Q2 partly by C8 (patching needs an inventory); Q18 partly by C5 (one supply risk treated) | Documented risk method and criteria (Q14–Q17); classification policy and critical-asset list (Q5, Q8); policy awareness (Q10); supplier policies (Q6); continuity plan (Q9) |
| Proteger | 1 | 1 | Q1, Q4 by C2 (procedures and periodic review); Q3 by C7 (MFA; option 3 also needs proactive blocking); Q2 by C4; Q23, Q15 by C8; Q30, Q12 by C3, C6 | Recurring training (Q6); backup rules, offline copy and regular restore tests (Q18); change management (Q17); data classification (Q9); policy review and continuous improvement (Q20); tested response plans (Q21); HR rules (Q22) |
| Detetar | 1 | 1 (borderline 2) | Q4 and Q7 by C1; Q5 by C4; Q10 by C8 | Central collection and correlation of events (Q2); a formal event process with impact criteria (Q3); people who triage EDR alerts; tests of detection (Q12); formal reporting channels (Q13) |
| Responder | 1 | 1 | Q11 partly by C1 (automatic isolation of an endpoint) | A response plan with containment, eradication, roles and escalation (Q1); playbooks and staff duties (Q2); reporting criteria (Q3); communication plan (Q4–Q6); forensic procedure (Q9) |
| Recuperar | 1 | 1 | None directly. C3, C5 and C6 lower the size of losses, but they create no recovery plan | Formal recovery rules using backups and a backup-management process (Q1); communication plan (Q2–Q3) |

Main message for R5: the eight catalogue controls are mostly technical. They raise single questions in Proteger and Detetar, but no objective reaches level 2, because each level 2 needs documented processes, plans, training and tests that no control provides ("a purchase does not necessarily establish governance, coverage, training or tested operation", brief §4). X1 and X2 should be checked against these gaps (for example, offline backups with tested restores, or a tested response plan).

Caveats: the projected levels assume the tool's level follows most of the objective's questions; this rule is not published in the export. Detetar is "borderline" because four of its ten answered questions could move, but the central-collection and testing gaps remain.

---

## D. Proposed CiberCheckUp answers, questions 1 to 16 (3 Dec 2026)

Options are 1, 2 or 3 as shown in the tool. Blank in the tool means "not applicable", so where the company lacks the practice the lowest option is chosen and recorded as an assumption. Sources are the brief, Section 2, p. 2 ("Initial practice and evidence"), unless noted.

| Q | Answer | Basis | Confidence |
|---|---|---|---|
| 1 Physical devices inventoried | 1 | Inventories have gaps in owners, criticality, dependencies | Medium |
| 2 Software inventoried | 1 | Same sentence; software not separated (assumption) | Medium |
| 3 Networks and data flows mapped | 1 | Segmentation zones; diagram shows selected flows | High |
| 4 External systems identified | 1 | Partner VPN, payment provider, carriers known; no catalogue | Medium |
| 5 Assets classified | 1 | Projects can be flagged; no classification policy | High |
| 6 Supply chain identified | 1 | Confidentiality clauses; single consumables supplier (O1, p. 4); no assessment | Medium |
| 7 Mission and strategy defined | 1 | Not in the brief; assumes company statutes | Low (assumption) |
| 8 Critical assets identified | 1 | Gaps in criticality and dependencies | High |
| 9 Resilience requirements | 1 | No continuity plan; UPS and cooled room only | Medium |
| 10 Security policy | 1 | Basic policy, no review; onboarding only | High |
| 11 Legal requirements | 1 | Not in the brief; retention and deletion handling suggest informal knowledge | Low (assumption) |
| 12 Vulnerabilities identified | 1 | No update deadlines; CVSS 9.8 portal flaw (p. 6) | High |
| 13 Threat information sharing | 1 | Not in the brief | Low (assumption) |
| 14 Threats identified | 1 | Risk management ad hoc | Medium |
| 15 Risk analysis basis | 1 (overstates) | Ad hoc; lowest option already needs a method document | Low; state the overstatement |
| 16 Risk process defined | 1 | Matches "not defined or not consistent" | High |
| 17 Risk treatment strategy | 1 | Risk management ad hoc; Section 7 acceptance scales are exercise rules, not company practice | High |
| 18 Supply-chain risk managed | 1 | Suppliers known (p. 2; O1 p. 4); no supplier security assessment | Medium-high |
| 19 Supplier contracts and security | 2 | Confidentiality clauses exist (p. 2); no periodic assessment; formal contracting process not described | Medium |
| 20 DR plan exercised with suppliers | 1 | Critical suppliers known; no continuity plan; response procedure untested | Medium-high |

## E. Proposed CiberCheckUp answers, "Proteger", questions 1 to 16 (3 Dec 2026)

Sources: brief Section 2, p. 2 (architecture text and "Initial practice and evidence"), unless noted.

| Q | Answer | Basis | Confidence |
|---|---|---|---|
| 1 Identity lifecycle | 1 | Access reviews and offboarding on manual request; no formal policy | Medium |
| 2 Physical access controls | 1 | Card access; visitors escorted; no integration or regular review | High |
| 3 Remote access | 2 | Partner on individual VPN accounts; HTTPS portal; ID01 identities (integration assumed); no MFA | Medium |
| 4 Least privilege | 1 | Individual accounts; project authorisation untested | High |
| 5 Network integrity | 1 | Segmentation of servers, production, staff, guests | High |
| 6 Staff training | 1 | Onboarding guidance only | Medium |
| 7 Privileged users' roles | 1 | IT lead + 2 IT staff; informal (assumption) | Low |
| 8 Top management roles | 1 | IT lead reports to management; roles not recorded | Medium |
| 9 Stored data protection | 1 | Approved versions protected; flags and retention rules; no classification | Medium |
| 10 Data in transit | 1 | HTTPS and VPN; no policy | High |
| 11 Removable media | 1 | Not in the brief; deletion reviewed individually (assumption) | Low |
| 12 Capacity and availability | 1 | Basic alerts; one Internet link | High |
| 13 Exfiltration protection | 1 (overstates) | No protection described; D2 exists | Low; state it |
| 14 Integrity verification | 1 | Approved versions protected; not systematic | Medium |
| 15 Baseline configuration | 1 | No baseline; no update deadlines | Medium |
| 16 Secure development | 1 (note) | Custom app; CVSS 9.8 RCE (p. 6); no tests | Low |
| 17 Change management | 1 | Not in the brief; informal assumed | Low |
| 18 Backups | 1 | Daily online backups same site; no offline copy; restore test 18 months ago | High |
| 19 Data destruction | 1 | Retention 90/30 days; deletions reviewed individually; no documented procedure | Medium |
| 20 Continuous improvement | 1 | No scheduled policy review; ad hoc risk management | High |
| 21 Response plans tested | 1 | Untested generic procedure; one restore test 18 months ago | Medium |
| 22 HR processes | 1 | 12 staff, onboarding guidance; no hiring rules described | Medium |
| 23 Vulnerability management | 1 (overstates) | No update deadlines; CVSS 9.8 open (p. 6); no assessment plan | Low; state it |
| 24 Maintenance | 1 | Not in the brief (assumption) | Low |
| 25 Remote maintenance | 1 or blank | Not in the brief; partner VPN is not maintenance | Low |
| 26 Audit logs | 1 | Procedure preserves logs; no central monitoring | High |
| 27 Removable media | 1 | Not in the brief (assumption) | Low |
| 28 Minimal services | 1 | Not in the brief; no update deadlines | Medium-low |
| 29 Network zones | 2 | Segmentation by purpose (servers, production, staff, guests) | Medium-high |
| 30 Resilience | 1 | UPS partial; one Internet link; no generator; backups same site | High |

## F. Proposed CiberCheckUp answers, "Detetar", questions 1 to 13 (3 Dec 2026)

| Q | Answer | Basis | Confidence |
|---|---|---|---|
| 1 Event analysis | 1 | Basic alerts; no central monitoring; untested procedure | High |
| 2 Central collection and correlation | blank (recommended) | Option 1 needs a central system; brief says "without central monitoring" | Low; explain in report |
| 3 Impact classification | 1 | Management informed "when material" | Medium |
| 4 Network/system monitoring | 1 | Basic alerts; EDR (C1) not yet in place | High |
| 5 Physical monitoring | 1 | Cards, escorted visitors; no intrusion detection/CCTV (C4) | Medium-high |
| 6 Staff activity monitoring | 1 | Not in the brief (assumption) | Low |
| 7 Malicious code detection | 1 | No antivirus or EDR described; reactive | Medium-high |
| 8 Mobile apps | 1 or blank | No mobile devices described | Low |
| 9 Service providers monitored | 1 | Partner VPN; no supplier assessment; manual reviews | Medium |
| 10 Automatic vulnerability detection | 1 | No update deadlines; CVSS 9.8 open | Medium |
| 11 Detection roles | 2 | IT lead coordinates; incidents reported to IT | Medium |
| 12 Detection tested | 1 | Procedure untested | Medium |
| 13 Detection communicated | 1 | Report to IT; management "when material"; informal | Medium |

Rule proposed 3 Dec: where no option fits (Identificar 15, Proteger 13 and 23, Detetar 2), leave blank and explain in the report, instead of choosing 1. Pending Tiago's decision.

## G. Proposed CiberCheckUp answers, "Responder", questions 1 to 13 (3 Dec 2026)

Main source: brief p. 2, Response and continuity ("generic, untested procedure ... report incidents to IT, preserve logs, isolate affected systems and inform management when material").

| Q | Answer | Basis | Confidence |
|---|---|---|---|
| 1 Response plans executed | 1 | Generic, untested procedure | Medium-high |
| 2 Staff know responsibilities | 1 | Report to IT; no playbooks; onboarding only | Medium-high |
| 3 Reporting criteria | 1 | Only "when material" | Medium |
| 4 Information sharing per plan | 1 | No communication plan (assumption) | Low |
| 5 Stakeholder coordination | 1 | No response plan; ad hoc | Medium-high |
| 6 Voluntary external sharing | 1 | Not in the brief (assumption) | Low |
| 7 Detection notifications investigated | 1 | Basic alerts; logs preserved, unstructured | Medium |
| 8 Incident impact assessed | 1 | "When material"; informal | High |
| 9 Forensics | 1 | Logs preserved; no procedure or chain of custody | Medium |
| 10 Vulnerability intake | 1 | No update deadlines; no intake channel | Medium-low |
| 11 Containment | 1 | "Isolate affected systems"; untested | High |
| 12 Mitigation | 1 | Reactive; generic procedure | High |
| 13 Vulnerabilities mitigated or accepted | 1 | Ad hoc risk management; CVSS 9.8 open | Medium |

## H. Proposed CiberCheckUp answers, "Recuperar", questions 1 to 3 (3 Dec 2026)

| Q | Answer | Basis | Confidence |
|---|---|---|---|
| 1 Recovery plan followed | 1 | Daily online backups same site; no offline copy; restore test 18 months ago; no continuity plan; 2 IT staff | High |
| 2 Communication plan | 1 | Management informed "when material"; generic untested procedure | High |
| 3 Recovery activities communicated | 1 | Same; no plan | High |

Questionnaire structure observed: Identificar 20, Proteger 30, Detetar 13, Responder 13, Recuperar 3 (79 questions; options 1 to 3 or blank = not applicable).

## I. Final choice (Tiago, 3 Dec 2026)

All questions rated Low or Medium-low were left **blank** in the tool (20 in total):
- Identificar: 7, 11, 13, 15
- Proteger: 7, 11, 13, 16, 17, 23, 24, 25, 27, 28
- Detetar: 2, 6, 8
- Responder: 4, 6, 10
- Recuperar: none

For the report: the tool reads blank as "not applicable". Here it means "the brief gives no evidence", so state it as missing information with its assumption and uncertainty (brief §4). Check in the result whether blanks change how a level is calculated.
