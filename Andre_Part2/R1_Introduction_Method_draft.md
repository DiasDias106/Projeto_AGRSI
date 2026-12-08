# R1. Introduction and method (draft for André Crispim)

> Shortened on the report-cuts branch (target about 0.75 page). The method table is now prose; nothing was removed from the method itself.

## 1.1 Introduction

IberoPrint3D is a 12-person company that makes on-demand 3D-printed objects for customers in mainland Portugal and peninsular Spain, from one rented site. Orders arrive through a web portal (WEB01), are processed by an order system (APP01) and are printed on 20 local printers. As the company's risk assessment team, we answer three questions for management: which risks matter most (Section 2), which controls should be considered, at what cost and with what effect (Sections 3 and 4), and what capability the company would show with those controls (Section 5). We use group profile **G06**: 85 pieces per day, €3,000 per disclosed confidential project and a budget of €25,000 per recommendation (initial cost plus first-year cost).

## 1.2 Method

We follow the risk management process of **ISO/IEC 27005:2022**, with the course materials: context and criteria (clause 6: the brief's scales, acceptance criteria and loss model), risk identification (7.2: nine scenarios, six supplied and three new), semi-quantitative analysis (7.3: SLE in euros and ARO in events per year, placed on the five-level scales), evaluation (7.4: score = likelihood × impact against the acceptance criteria, with non-financial consequences flagged separately) and treatment (clause 8: two additional controls and three independent recommendations, each evaluated with CBA and a 5-year NPV). For the capability analysis we use the **CNCS CiberCheckUp** and its framework, QNRCS (Section 5).

## 1.3 Data, assumptions and conventions

- **Data.** Every number is brief data, cited evidence or a labelled group assumption (for example A-D3.4). The six supplied risks use the brief's data unchanged.
- **Loss model.** A lost piece costs €17.50 (€15 contribution margin plus €2.50 average compensation), so a lost day of production costs 85 × €17.50 = €1,487.50. D2 uses the profile loss per disclosed project and has no production loss.
- **Units.** ARO is the expected number of events per year, not a probability. SLE is the loss per event (€) and ALE = SLE × ARO (€ per year). A day is a calendar day.
- **Finance.** Five years at 8%, constant prices, initial cost at t = 0 and annual costs and benefits at the end of each year (annuity factor 3.9927). No inflation, tax or residual value.
- **Traceability.** Every number comes from a formula cell in Calculations.xlsx. The Checks sheet confirms the main results.

## References (to merge into the report references)

- ISO/IEC 27005:2022. *Information security, cybersecurity and privacy protection — Guidance on managing information security risks*. Geneva: ISO.
- CNCS. CiberCheckUp and supporting resources. https://cibercheckup.cncs.gov.pt/ and https://www.cncs.gov.pt/pt/ferramentas/
