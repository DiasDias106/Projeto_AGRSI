# R1. Introduction and method (draft for André Crispim)

> Draft, about 1 page. Prepared from the brief and the group's files so that André can review and finish it. Check the section numbers against the final report.

## 1.1 Introduction

IberoPrint3D is a small company that makes on-demand 3D-printed objects for customers in mainland Portugal and peninsular Spain. It has 12 employees and one rented site with production, storage, offices and a technical room. Orders arrive through a web portal (WEB01), are processed by an order system (APP01) and are printed on 20 local printers (PRINT01). A modelling partner, a payment provider and carriers are the main external parties.

As the company's risk assessment team, we answer three questions for management:

1. Which risks matter most, and why? (Section 2)
2. Which controls should be considered, at what cost and with what effect? (Sections 3 and 4)
3. What capability would the company show if the controls were in place, and what would still be missing? (Section 5)

We use the group profile **G06**: 85 pieces per day, a loss of €3,000 per disclosed confidential project, and a budget of €25,000 for each recommendation (initial cost plus first-year cost).

## 1.2 Method

We follow the information security risk management process of **ISO/IEC 27005:2022**, supported by the course materials:

| Step | ISO/IEC 27005:2022 | What we do | Section |
|---|---|---|---|
| Context and criteria | Clause 6 | Use the brief's scales, acceptance criteria, loss model and financial assumptions | 1.3 |
| Risk identification | 7.2 | Nine risk scenarios: six supplied and three new (D3, F3, O3), each with assets, event, vulnerability, consequences and owner | 2 |
| Risk analysis | 7.3 | Semi-quantitative: SLE in euros and ARO in events per year, then placed on the five-level scales | 2 |
| Risk evaluation | 7.4 | Score = likelihood × impact, compared with the acceptance criteria; non-financial consequences assessed separately | 2 |
| Risk treatment | Clause 8 | Two additional controls (X1, X2) and three independent recommendations (A, B, C), each evaluated with CBA and a 5-year NPV | 3, 4 |

For the capability analysis we use the **CNCS CiberCheckUp** and its framework (QNRCS). This separates the intended effect of a control from a capability that the company can show (Section 5).

## 1.3 Data, assumptions and conventions

- **Three kinds of data.** Every number is either brief data, cited evidence or a labelled group assumption (for example A-D3.4). The six supplied risks use the brief's data unchanged.
- **Loss model.** A lost piece costs €17.50: the €15 contribution margin plus the average compensation of €2.50 (€5 on 50% of pieces). One lost day of production costs 85 × €17.50 = €1,487.50. D2 uses the profile loss per disclosed project and has no production loss.
- **Units.** ARO is the expected number of events per year, not a probability. SLE is the loss per event (€). ALE = SLE × ARO (€ per year). A day is a calendar day.
- **Finance.** Five years, 8% discount rate, constant prices. The initial investment is at t = 0; annual costs and benefits are at the end of each year. The annuity factor is 3.9927. No inflation, tax, borrowing or residual value.
- **Traceability.** Every number in this report comes from a cell in the workbook (Calculations.xlsx), built with formulas. A Checks sheet confirms the main results.

## References (to merge into the report references)

- ISO/IEC 27005:2022. *Information security, cybersecurity and privacy protection — Guidance on managing information security risks*. Geneva: ISO.
- CNCS. CiberCheckUp and supporting resources. https://cibercheckup.cncs.gov.pt/ and https://www.cncs.gov.pt/pt/ferramentas/
