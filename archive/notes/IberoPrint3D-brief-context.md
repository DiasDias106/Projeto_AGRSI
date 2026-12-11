# IberoPrint3D project: context file for assistants (Group 6)

This file summarizes the assignment PDF `AGRSI_IberoPrint3D_assignment.pdf` (7 pages, AGRSI 2026–2027, DI, Ciências ULisboa). It is meant for an assistant that helps one member of Group 6. Read all of it before you help. **If this file and the PDF ever disagree, the PDF wins.** Section numbers like "brief §5" point to the PDF.

---

## 0. How to help this group

1. **The "why" comes first.** The brief rewards "sound analysis and justified decisions, not only the highest financial return". For every number, choice or assumption, help the member state: the decision, the options considered, why this one (indicators, risk criteria, non-financial effects), whether it comes from the brief, a source or an assumption, and what could make it wrong.
2. **Never change the supplied data.** The six supplied risks (D1, D2, F1, F2, O1, O2) use the brief's numbers unchanged. General sources can support the discussion but must not replace supplied parameters.
3. **Label assumptions.** Separate brief data, cited evidence and the group's own assumptions (for example "Assumption A3").
4. **Never invent things:** no made-up references, frequencies, CiberCheckUp results or capability levels. Check every source you suggest against the original. A general threat report is not evidence of the exact frequency in this company.
5. **Every number must be traceable** to a cell in the editable workbook (formulas, not typed results). Watch units (per event vs per year) and avoid double counting.
6. **Explain, do not only produce.** The oral is individual and mostly about why the group made its choices. Help the member understand and state the reasoning behind every decision in their part, not only the result.
7. **Writing style:** English, simple vocabulary, short sentences. The readers are not native speakers. No filler.
8. Do not share or reuse work from other groups (academic integrity rule in the brief).

---

## 1. Group 6 facts

| Item | Value |
|---|---|
| Members | André Crispim (68022), Francisco Dias (68462), João Azevedo (68049), Tiago Candeias (67976) |
| Profile G06 | **85 pieces/day**, **€3,000 loss per disclosed confidential project**, **€25,000 budget** per recommendation |
| Submission | **Sun 13 Dec 2026, 23:59**, one ZIP on Moodle |
| Oral discussion | **Thu 17 Dec 2026**, 15–20 min per group, individual questions, no slides required |
| Report | English PDF, **max 10 main-text pages** (optional cover, references and appendices do not count) |

Note: the brief says "work in groups of three". This group has four members.

Other profiles exist (G01–G20) but only the G06 row applies. Groups differ only in operating volume, confidentiality loss and budget.

---

## 2. Deliverables and marking (brief §1, §4)

**One ZIP** with:
- **Report.pdf**: max 10 pages. Must contain the nine-risk findings, X1/X2, recommendations A/B/C, the capability matrix and the joint projection and gaps discussion. Tables may be short, with longer versions in appendices.
- **Calculations.xlsx or .ods**: editable inputs, formulas and results for the nine initial risks, the proposed control effects and the comparisons behind A/B/C. "A reader must be able to trace each reported number."
- **CiberCheckUp evidence**: initial responses and actual results, plus the evidence and assumptions used. No second completion is needed.
- **References and supporting appendices**: sources, calculation detail, longer evidence matrices, the full risk register if it is not in the report. Identify the group profile and all authors.
- **A short tools declaration**: which tools were used, for what, and how the results were checked.

The report holds the main findings and decisions. Appendices support it but must not hold arguments needed to understand a recommendation.

| Component | Points |
|---|---|
| Assessment of the nine risks (including the three new ones) | 1.50 |
| Two additional controls and recommendations A, B and C | 1.50 |
| CiberCheckUp and capability analysis | 1.00 |
| Individual performance in the oral | 1.00 |
| **Total** | **5.00** |

**Method:** ISO/IEC 27005:2022 risk management process and QNRCS concepts, with the course materials. Select suitable formulas from the reference table; do not use every indicator.

**Not required:** software implementation, network lab, separate stakeholder analysis, BIA, incident response plan, continuity plan, test exercise.

**What lowers quality (brief §4):** unsupported claims, inconsistent units, double counting, conclusions that contradict the calculations.

---

## 3. The company (brief §2)

- Small company making on-demand 3D-printed objects for customers in mainland Portugal and peninsular Spain. **One rented site** with production, consumables storage, offices and a technical room.
- **12 employees:** 1 manager, 2 IT, 2 commercial/administrative, 3 preparation/quality, 4 production/dispatch.
- Customers send ready-to-print files or use a predefined external **modelling partner**. Flow: preparation → customer approval → printing → quality control → dispatch.
- A third-party **payment provider** processes payments and returns status and reference. **Carriers** collect and deliver. The company sells printing services, not equipment or consumables.
- Priority: contracted business customers, then modelling partners, then individual customers. Dispatch commitments: **5, 7 and 10–15 calendar days** after file approval and order confirmation.
- Factory and portal may run every day. Daily production is given. No demand forecasting or scheduling is needed.

### Architecture (diagram, brief p. 2)

Internal systems sit on one site with a segmented network:

- **WEB01**: HTTPS portal in a DMZ. Customers reach it over HTTPS.
- **APP01**: orders and integration. Receives orders from WEB01, payment status from the payment provider, and access from the 12 staff workstations.
- **ID01 / FS01**: identities and SMB file services. Fed by APP01. The **modelling partner** connects here through **VPN / SMB** (individual VPN accounts, can edit assigned SMB folders during preparation).
- **PRINT01**: schedules the **20 local printers**. Fed from ID01/FS01. Carriers collect physical orders from production.
- **BACK01**: **local online backups**, daily backup from ID01/FS01.
- **Guest network**: Internet only, isolated.

```
Customers --HTTPS--> WEB01 (portal/DMZ) --> APP01 (orders) --> ID01/FS01 (identities, SMB) --> PRINT01 (20 printers) --collection--> Carriers
Payment provider --payment status--> APP01
Staff workstations (12) --> APP01
3D modelling partner --VPN/SMB--> ID01/FS01
ID01/FS01 --daily backup--> BACK01 (local online backups)
Guest network: Internet only
```

WEB01 and APP01 run a custom Linux application on locally hosted virtual machines. The diagram shows selected service flows, not unrestricted access. Approved file versions should be protected, but **project-level authorization has not been systematically tested**.

### Initial practices (used for the risks and for CiberCheckUp)

| Area | Initial practice and evidence |
|---|---|
| Governance and people | Basic security policy approved, no scheduled review. IT lead coordinates security and reports to management. Risk management is ad hoc. Onboarding guidance, no recurring security training. Asset inventories have gaps in owners, criticality and dependencies. |
| Access, updates and detection | Individual accounts, **no MFA**. Access reviews and offboarding depend on manual requests. Updates have no deadlines by criticality. Basic alerts, no central monitoring or continuous coverage. |
| Recovery and facilities | Daily online backups **at the same site**. No external, offline or immutable copy. Last restore test **18 months ago**. **One Internet connection**. UPS covers servers and network, **not printers**. Technical room is cooled. Cards restrict physical access, visitors escorted. **No generator or automatic fire suppression.** |
| Information and suppliers | Confidential projects can be flagged, no complete classification policy. Originals, approvals and production evidence kept **90 days after delivery** or **30 days after cancellation**. Deletion requests reviewed one by one. Supplier confidentiality clauses exist, **no periodic security assessment**. |
| Response and continuity | Generic, **untested** procedure: report to IT, keep logs, isolate systems, tell management when material. **No formal continuity plan.** (Response and continuity plans are not deliverables.) |

---

## 4. Supplied risks and loss model (brief §5)

ARO = expected number of events per year, **not** the probability of at least one event. Frequencies and durations are fixed for the exercise and common to all groups. "Day" = calendar day. Effects are for one event at the single site.

| ID | Scenario and consequences | ARO/year | Direct loss and operating effect |
|---|---|---|---|
| D1 | Ransomware through a direct or partner-related entry route. Local files and connected backups may be encrypted. Service recovery takes 10 days. Clients may need to resubmit unrecoverable projects. | 0.20 | €17,000 direct loss (incl. administrative reconstruction). 10 days of average production lost. |
| D2 | An account accesses and copies 10 confidential projects of other customers through an authorization weakness. Production continues. | 0.15 | €5,000 response cost + profile loss per disclosed project × 10. No production loss. |
| F1 | Destructive fire. All local printers and IT equipment lost. Replacement and reopening take 90 days. | 0.005 | €124,000 direct (€100,000 printers, €12,000 IT, €12,000 emergency/replacement overhead). 90 days of average production lost. |
| F2 | Five printers stolen, replaced after 15 days. Physical theft only, no disclosure of customer files. | 0.10 | €27,000 direct. 25% deficit in average daily production for 15 days. |
| O1 | Consumables supplier unavailable for 45 days. Initial stock covers 7 days. No alternative supplier. | 0.10 | €2,000 administrative. Production stops for the remaining 38 days. |
| O2 | Power fails for 48 hours. UPS allows safe shutdown of servers and network, not printers. | 0.50 | €800 direct. 2 days of average production lost. |

**Operating loss rules:**
- Each piece sells for €25, normal variable cost €10, **contribution margin €15** (not net profit).
- For D1, F1, F2, O1, O2: lost contribution + €5 compensation on 50% of affected pieces = **€17.50 per lost piece**. Add to the direct loss. Do not count variable costs again.
- F2 affects only the stated share (25%) of daily production.
- **Keep the same daily reference after a control is applied.**
- D2 uses the profile's loss per project (contractual and commercial consequences, not an automatic regulatory fine). **Do not add production loss to D2.**
- Installed capacity: 20 printers × 400 h/month ÷ 2 h/piece = **133.33 pieces/day** (30-day convention).
- No growth, expansion, outsourcing of printing or second site is assumed.
- The three new risks must follow this loss model and clearly explain any different consequence mechanism.

### G06 baseline (first check; confirm in the workbook)

Daily loss = 85 × €17.50 = **€1,487.50**.

| Risk | SLE calculation | SLE (€) | ARO | ALE (€) | Likelihood | Impact | Score |
|---|---|---|---|---|---|---|---|
| D1 | 17,000 + 10 × 1,487.50 | 31,875.00 | 0.20 | 6,375.00 | 3 | 4 | 12 High |
| D2 | 5,000 + 10 × 3,000 | 35,000.00 | 0.15 | 5,250.00 | 3 | 4 | 12 High |
| F1 | 124,000 + 90 × 1,487.50 | 257,875.00 | 0.005 | 1,289.38 | 1 | 5 | 5 Moderate |
| F2 | 27,000 + 15 × 0.25 × 1,487.50 | 32,578.13 | 0.10 | 3,257.81 | 2 | 4 | 8 Moderate |
| O1 | 2,000 + 38 × 1,487.50 | 58,525.00 | 0.10 | 5,852.50 | 2 | 4 | 8 Moderate |
| O2 | 800 + 2 × 1,487.50 | 3,775.00 | 0.50 | 1,887.50 | 4 | 2 | 8 Moderate |

- Highest ALE → **D1** (recommendation A). O1 is second (€5,852.50).
- Highest SLE → **F1** (recommendation B).
- F2 and O1 have an ARO of exactly 0.10, which is **level 2** ("over 0.01 to 0.10").
- D2: management has **low tolerance for confidential-project disclosure, whatever the score**.

---

## 5. Supplied control catalogue (brief §6)

Costs are fixed teaching assumptions. "Initial + annual" is the year-one budget test (must be ≤ €25,000 for G06; all eight fit).

| ID | Control and defined effect | Addresses | Initial | Annual | Initial + annual |
|---|---|---|---|---|---|
| C1 | EDR on servers and workstations. Prevents the generalized encryption outcome of D1 in 60% of cases: **D1 frequency × 0.40**. Does not repair project-level authorization. | D1 | €4,000 | €6,000 | €10,000 |
| C2 | Project authorization and access reviews (project-level access on app and file service, test customer separation, periodic review). **D2 frequency × 0.20**. Loss per event unchanged. | D2 | €4,000 | €1,200 | €5,200 |
| C3 | Automatic fire detection and suppression. **F1 frequency × 0.40**. Contained outbreaks have no extra loss. A destructive event that still happens keeps its full loss. | F1 | €18,000 | €1,200 | €19,200 |
| C4 | Physical intrusion detection and CCTV. In F2, **one printer** stolen instead of five: direct loss **€7,000**, **5%** production deficit for 15 days. Intrusion frequency unchanged. | F2 | €5,000 | €1,000 | €6,000 |
| C5 | Alternative consumables supplier and safety stock. Stock covers 30 days (incl. the initial 7); alternative supply arrives in 20 days. O1 **no longer stops production** but keeps the €2,000 administrative loss. Annual cost covers stock rotation and storage. | O1 | €8,000 | €3,000 | €11,000 |
| C6 | Generator for essential systems and partial production. In O2: 50% production for the first 24 h, none for the next 24 h = **1.5 days lost**. €800 and frequency unchanged. | O2 | €18,000 | €2,500 | €20,500 |
| C7 | MFA on remote and privileged access. Half of the D1 paths use stolen credentials; MFA blocks 80% of those: **D1 frequency × 0.60**. Does not fix authorization errors open to a legitimate account. | D1 | €3,000 | €1,200 | €4,200 |
| C8 | Centralized security patch management. A quarter of D1 paths exploit patchable flaws; blocks 80% of those: **D1 frequency × 0.80**. Does not fix custom project-authorization logic. | D1 | €2,000 | €900 | €2,900 |

**Scope notes:**
- The stolen-credential and patchable-vulnerability shares of D1 are distinct. Other routes, including partner-related ones, remain.
- Evaluate **one control per recommendation**. No combined D1 reduction or financial portfolio is needed.
- For the new risks, **justify applicability**; do not just copy an effectiveness percentage.
- **CVSS example:** the portal has a fictional RCE flaw, CVSS v3.1 **9.8** (`AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`). It is one technical route inside D1, not its full risk. Where relevant, separate **technical severity** from **exposure** and **business loss**. No need to choose metrics, recompute the score or research a real CVE.
- For the capability analysis, separate a control's defined scope from broader governance it does not create.

---

## 6. Tasks in detail (brief §3)

### 6.1 Nine-risk register
- Assess D1, D2, F1, F2, O1, O2 with the supplied data, and add **D3 (digital), F3 (physical/infrastructure), O3 (operational)**.
- A new risk must be distinct from the six supplied risks and from the other new ones. **A renamed scenario, a different entry route or a minor variant does not count.**
- For **every** risk: affected assets or processes, event, vulnerability or enabling condition, consequences, annual frequency, SLE, ALE, likelihood level, impact level, initial risk score, **owner or role responsible for the decision**, and a flag for **material non-financial consequences**. One concise register is enough.
- For the three new risks: explain how frequency and loss were estimated, **cite evidence for the mechanism or estimates**, label own assumptions, and acknowledge important uncertainty (no extensive sensitivity analysis).

### 6.2 Two additional controls (X1, X2)
- Each needs: mechanism, scope, responsible role, initial and annual costs, estimated effects, implementation conditions, limitations, and **the basis for the cost and effectiveness estimates**.
- Technical, physical, organizational or contractual measures are allowed.
- Must add a distinct mechanism, or a justified extension of a catalogue control (then count only the extra cost and benefit).
- Both must be evaluated as candidates and included in the capability matrix. Neither has to be selected.
- They may address gaps elsewhere in the case if mechanisms and assumptions are justified.

### 6.3 Three alternative recommendations (A, B, C)

| Rec | Risk to select | Recommend |
|---|---|---|
| A, annual exposure | The supplied risk with the highest initial ALE (G06: D1) | One control for that risk |
| B, consequence | The supplied risk with the highest initial SLE, **not weighted by frequency** (G06: F1) | One control for that risk |
| C, your new risks | One of D3, F3, O3, with a justification of why it deserves treatment (all three stay in the register) | One control for that risk |

- Choose from C1–C8 and X1–X2. Each recommendation is an **independent option with the full €25,000 budget**: initial cost + first-year recurring cost must fit. **Not a package.** Spending the whole budget is not a goal. Future benefits cannot fund the budget.
- For each: the selected risk and control, why, costs and benefits with suitable indicators, implementation feasibility, relevant alternatives. If only one catalogue control addresses the risk, explain its limits instead of inventing an extra proposal just to compare.
- Show the selected risk's **residual frequency, loss, ALE and score**, and explain **acceptance or escalation** against the risk criteria. Briefly record other material effects and untreated concerns.
- No need for three full copies of the register or calculations for every control and risk pair.
- If A and B share a risk or control, show the calculation once, cross-reference it and explain the coincidence. **Identify ties and give a defensible tiebreaker.**
- A **negative financial result is allowed**, but needs a concrete reason to still consider it, or the condition under which to implement it.

---

## 7. Capability analysis (brief §4)

Use the **CNCS CiberCheckUp** and its capability framework (https://cibercheckup.cncs.gov.pt/, resources at https://www.cncs.gov.pt/pt/ferramentas/). Goal: separate a control's **intended effect** from a **demonstrated organizational capability**.

| Part | Required output |
|---|---|
| Initial assessment | Answer the tool **once**, using the company's **initial** practices. Append the actual responses and results. Discuss the main weaknesses in the report. Record the version and date used. For missing information, state the assumption and uncertainty instead of inventing a capability. |
| Control-to-capability mapping | **One matrix, ten rows (C1–C8, X1, X2).** For each: objective(s) and specific aspects or capabilities it can influence, brief mechanism, prerequisites, evidence, limitations. A control need not improve every objective or change a level alone. |
| Joint projection and gaps | **One table, one row per objective** of the framework. From the initial result, discuss the level that could be supported if all ten controls were implemented and operated, and what is still missing for the next level (or what keeps the top level). |

- The all-controls projection is **outside the financial budget**. It is not a purchase plan and needs no financial analysis.
- Explain overlaps, dependencies and conflicts. **Credit only practices and evidence the controls provide.** A purchase alone does not create governance, coverage, training or tested operation.
- Use the objectives, level names and criteria of the framework version behind the assessment. If evidence does not support a projected level, explain why.
- Portuguese tool exports can be attached; the analysis is in English.
- **If the tool is unavailable:** document the attempt and build an equivalent initial evidence matrix from the published capability questions and criteria. **Do not fabricate an automatic result.**

---

## 8. Risk scales, acceptance and finance (brief §7)

| Level | Frequency (events/year) | Loss per event |
|---|---|---|
| 1 | up to 0.01 | up to €2,500 |
| 2 | over 0.01 to 0.10 | over €2,500 to €10,000 |
| 3 | over 0.10 to 0.30 | over €10,000 to €30,000 |
| 4 | over 0.30 to 0.70 | over €30,000 to €100,000 |
| 5 | over 0.70 | over €100,000 |

**Risk score = likelihood level × impact level.**
- Low (1–4): normally acceptable.
- Moderate (5–9): requires justified acceptance.
- High (10–15): requires further treatment or escalation.
- Critical (16–25): requires management review before acceptance.
- Assess non-financial consequences separately. Low tolerance for confidential-project disclosure, regardless of the monetary score.

**Financial assumptions:**
- Evaluate each investment over **5 years**, **8% discount rate**, constant prices.
- Controls work from the start of year 1. Initial investment at t = 0; recurring costs and expected benefits at each year-end.
- Ignore inflation, tax, borrowing and residual value.
- Initial investment + first annual cost must fit the budget; future benefits cannot fund it.
- Discount factors at 8%: year 1 = 0.9259, 2 = 0.8573, 3 = 0.7938, 4 = 0.7350, 5 = 0.6806. Five-year annuity factor = **3.9927**.

**Formula reference (choose suitable ones, not all):**
- SLE = AV × EF
- ALE = SLE × ARO
- CBA = ALE before − ALE after − ACS (annual cost of the safeguard)
- PV = FV_t / (1 + r)^t; FV_t = PV × (1 + r)^t
- NPV = −I₀ + Σ_{t=1..n} CF_t / (1 + r)^t
- IRR: 0 = −I₀ + Σ_{t=1..n} CF_t / (1 + IRR)^t
- ROI = (gain − cost) / cost
- ROSI = (ALE before − ALE after − control cost) / control cost, or (exposure × reduction − control cost) / control cost

---

## 9. Group 6 work split (from the group plan)

Each person owns **one full part**, from the analysis to the report text, and defends the decisions of that part in the oral. The professor said most oral questions will be about **why** the group did things. The parts meet only at the hand-offs below.

| Member | Part | Owns | Hand-offs | Report sections | Rough load |
|---|---|---|---|---|---|
| Francisco Dias | 1. Risk assessment | Nine-risk register: the six supplied risks with every field, and new risks D3, F3, O3 with evidence and estimates. Owner roles, non-financial flags, ranking, findings | Gives João D3, F3, O3 with SLE, ALE and score by Wed 2 Dec | R2 (about 2.5 pages), full register appendix | about 20 h |
| André Crispim | 2. Additional controls and integration | X1 and X2: mechanism, scope, role, costs, effects, evidence, limits. Workbook base used by all. Consistency check | Gives everyone the workbook base by Sun 29 Nov. Gives João and Tiago X1, X2 by Thu 3 Dec | R1, R3 (about 2.25 pages), tools declaration | about 18.5 h |
| João Azevedo | 3. Recommendations | A (D1), B (F1) and C (one new risk): control choice, alternatives, CBA, 5-year NPV, ROSI, residual risk, acceptance or escalation, ties, CVSS note | Needs D3, F3, O3 (2 Dec) and X1, X2 (3 Dec). Gives André the final numbers by Sun 6 Dec | R4, R6 (about 3 pages), calculation appendix | about 19 h |
| Tiago Candeias | 4. Capability analysis | Initial CiberCheckUp, ten-row matrix (C1 to C8, X1, X2), projection and gaps table for each objective | Starts at once, needs nobody. Needs X1, X2 (3 Dec) for two matrix rows | R5 (about 2.25 pages), CiberCheckUp appendix | about 21 h |

**Internal timeline (proposed):**

| Date | Milestone | Who |
|---|---|---|
| Sun 29 Nov | Workbook base ready (inputs, scales, register and finance templates). Ideas for D3, F3, O3 and X1, X2 shared in the group chat | André, Francisco |
| Wed 2 Dec | Nine-risk register done, with the D3, F3, O3 numbers | Francisco |
| Wed 2 Dec | CiberCheckUp completed and exported | Tiago |
| Thu 3 Dec | X1 and X2 defined: mechanism, scope, costs, effects | André |
| Sun 6 Dec | Recommendations A, B, C calculated | João |
| Sun 6 Dec | Ten-row matrix drafted | Tiago |
| Wed 9 Dec | All sections drafted. Projection and gaps table done | All |
| Fri 11 Dec | Consistency check: numbers in the text match the workbook | André |
| Sat 12 Dec | Freeze. Page check (max 10). ZIP built | All |
| **Sun 13 Dec, 23:59** | **Submit on Moodle** | All |
| 14–16 Dec | Oral practice: each person explains the why of their part | All |
| **Thu 17 Dec** | **Oral discussion** | All |

The full plan, with what each report section must justify and a shared decision log, is the Google Doc "IberoPrint3D – Group 6 Work Plan" (ask Tiago for access).
