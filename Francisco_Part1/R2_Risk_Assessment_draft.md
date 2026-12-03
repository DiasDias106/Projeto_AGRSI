# R2. Risk assessment (draft, Francisco Dias)

> Draft for the report, about 2.5 pages. All numbers come from `Part1_Risk_Register.xlsx` (sheet Register). Labels A-xx point to the sheet "New-risk assumptions". Check the numbers again after André merges the sheet into the shared workbook.

## 2.1 Method

We follow the three steps of the ISO/IEC 27005:2022 risk assessment process (clause 7.1): identification, analysis and evaluation.

- **Identification (7.2.1).** We use an event-based approach: each risk is a scenario (event and consequences). For each scenario we also name the affected assets and the vulnerability, as in the asset-based approach. The standard says the two approaches can describe the same scenario and differ only in where identification starts.
- **Risk owners (7.2.2).** Each owner is a role with the authority and knowledge to decide the treatment. Risks that need budget or escalation belong to the general manager. The IT lead or a process lead runs the treatment.
- **Analysis (7.3).** We use a semi-quantitative technique (7.3.1 c). Consequence is a loss per event in euros (SLE). Likelihood is a frequency per year (ARO). Both are then placed on the brief's five-level scales. ARO is the expected number of events per year, not a probability. Expected annual loss is ALE = SLE × ARO.
- **Evaluation (7.4).** Score = likelihood level × impact level, compared with the brief's acceptance criteria. Non-financial consequences are flagged separately, because a single threshold is not always enough (7.4.1).

For production losses we use the brief's model for profile G06: 85 pieces/day × €17.50 (contribution €15 + €2.50 average compensation) = **€1,487.50 per lost day**. The six supplied risks use the brief's data unchanged.

## 2.2 The three new risks

Each new risk targets a different weakness from the case and has a different consequence mechanism from the six supplied risks. Each one also needs different controls. ISO/IEC 27005 (7.2.1) asks for risks that need different controls to be identified separately, even when they look related.

**D3. Unauthorised change to an approved print file (integrity).**
D1 is about availability (encryption) and D2 about confidentiality (copying). D3 is about integrity. The modelling partner has VPN accounts that can edit SMB folders, there is no MFA, project-level authorisation was never tested, and nothing locks or checks the approved version before printing. A compromised or misused partner account, or a write to the wrong folder, can change an approved file. The wrong pieces are printed and sent.
- Loss mechanism: pieces are made and then scrapped, so their material (€10 variable cost each) is lost. This is different from the supplied risks, where pieces are simply not made. The reprint takes two days of capacity, which costs 2 × €1,487.50. We do not count the margin of the scrapped pieces again, because the order is still sold after the reprint.
- SLE = €1,500 (investigation, recall, return shipping; A-D3.2) + 170 × €10 (A-D3.3) + 2 × €1,487.50 = **€6,175**.
- ARO = **0.25** (A-D3.4). Evidence for the mechanism: Broken Access Control is the first category of the OWASP Top 10:2021, and the Verizon DBIR 2025 reports third-party involvement in 30% of breaches. These sources support the mechanism, not the exact frequency in this company.

**F3. Loss of the single Internet connection (infrastructure).**
The site has one Internet connection, and the portal (WEB01) is hosted on site. A cut access fibre stops new orders, file uploads, partner work and payment confirmations. Power stays on, so this is not O2. Printers keep working on the approved queue.
- Assumptions: 3-day outage (A-F3.1), 50% production deficit during the outage (A-F3.2), €600 direct cost (A-F3.3).
- SLE = €600 + 3 × 0.5 × €1,487.50 = **€2,831.25**. ARO = **0.20** (A-F3.4). Evidence for the mechanism: ENISA's *Telecom Security Incidents 2024* reports cable cuts as the most common technical cause of reported incidents (23%).

**O3. Carrier disruption for 7 days (operational).**
O1 is about inbound supply and stops production. O3 is about outbound dispatch. Production continues, but finished pieces wait and dispatch commitments (5, 7 and 10–15 days) are missed.
- Loss mechanism: no lost contribution. Late pieces get the brief's average compensation of €2.50 (A-O3.2). We add €1,500 for an emergency courier for priority customers (A-O3.3).
- SLE = €1,500 + 7 × 85 × €2.50 = **€2,987.50**. ARO = **0.15** (A-O3.4). Evidence for the mechanism: an indefinite nationwide road-transport strike in Spain, which began on 14 March 2022, caused major disruptions across the supply chain.

**Uncertainty.** The frequencies of D3, F3 and O3 are group assumptions. The sources show that the mechanisms are real, not how often they happen at IberoPrint3D. ISO/IEC 27005 (7.3.3) says likelihood estimates are always uncertain. To make them more reliable, it suggests team rather than individual assessments and external sources such as breach reports. We did both: each mechanism is backed by an external report, and [CONFIRM AFTER GROUP REVIEW] the whole group reviewed the estimates. We tested a plausible frequency range for each new risk (workbook, sheet Uncertainty): D3 and F3 from 0.10 to 0.50, O3 from 0.05 to 0.30. The impact level stays at 2, so the score stays between 4 and 8. No new risk would become High.

## 2.3 Register summary

Full register with assets, vulnerabilities and owners: Appendix A.

| Rank | ID | SLE (€) | ARO | ALE (€/yr) | L | I | Score | Non-financial flag | Owner (decision) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | D1 Ransomware | 31,875.00 | 0.20 | 6,375.00 | 3 | 4 | 12 High | Yes | General manager |
| 2 | D2 Disclosure via authorisation flaw | 35,000.00 | 0.15 | 5,250.00 | 3 | 4 | 12 High | **Yes, low tolerance** | General manager |
| 3 | O1 Supplier unavailable | 58,525.00 | 0.10 | 5,852.50 | 2 | 4 | 8 Moderate | Limited | General manager |
| 4 | F2 Printer theft | 32,578.13 | 0.10 | 3,257.81 | 2 | 4 | 8 Moderate | No | General manager |
| 5 | O2 Power failure 48 h | 3,775.00 | 0.50 | 1,887.50 | 4 | 2 | 8 Moderate | No | General manager / IT lead |
| 6 | D3 Approved-file tampering | 6,175.00 | 0.25 | 1,543.75 | 3 | 2 | 6 Moderate | Yes | IT lead + preparation/quality lead |
| 7 | F3 Internet link loss | 2,831.25 | 0.20 | 566.25 | 3 | 2 | 6 Moderate | No | IT lead |
| 8 | O3 Carrier disruption | 2,987.50 | 0.15 | 448.13 | 3 | 2 | 6 Moderate | Limited | Commercial/administrative lead |
| 9 | F1 Destructive fire | 257,875.00 | 0.005 | 1,289.38 | 1 | 5 | 5 Moderate | Yes (safety) | General manager |

Ranking rule: score first, then ALE as a tiebreaker. D1 and D2 tie at 12; D1 ranks first because its ALE is higher.

## 2.4 Findings

1. **Two High risks need treatment or escalation: D1 and D2.** D1 has the highest ALE (€6,375), so it is the risk for recommendation A. D2 must be escalated whatever its score, because management has low tolerance for confidential-project disclosure.
2. **The score hides F1.** F1 has the lowest score (5) but by far the highest SLE (€257,875, more than ten times the €25,000 budget). It is the risk for recommendation B. Accepting F1 needs an explicit management decision, not only the score.
3. **O1 is second by ALE (€5,852.50) but only Moderate.** Its ARO of exactly 0.10 sits at the top of level 2. A small change in frequency would make it High.
4. **The digital risks share the same weaknesses.** No MFA enables D1, D2 and D3. Untested project-level authorisation enables D2 and D3. Partner VPN/SMB access is one route for D1 and the main route for D3. One control can affect more than one risk. For example, X2 (annual security review of the modelling partner, including its SMB accounts and permissions) targets part of the D1 path, but the same review of partner write access is also relevant to D3. Its applicability to D3 must be justified, not copied (R3, R4).
5. **Backups on the same site make D1 and F1 worse.** Ransomware can reach connected backups, and fire destroys them with the servers. X1 (encrypted, immutable off-site backup with restore tests) answers this weakness for D1. It would also keep a copy of the data after F1, although the brief's F1 loss does not price data loss.
6. **Recommendation C: D3 is the strongest candidate.** It has the highest ALE of the new risks (€1,543.75), it is the only new risk with a material non-financial flag, and it shares the enabling weakness with D2. F3 and O3 stay in the register as Moderate risks with justified acceptance.

## Sources (to add to the report references)

- OWASP Foundation. *OWASP Top 10:2021*, A01 Broken Access Control. https://owasp.org/Top10/A01_2021-Broken_Access_Control/
- Verizon. *2025 Data Breach Investigations Report*, press release, 23 Apr 2025. https://www.verizon.com/about/news/2025-data-breach-investigations-report ("third-party involvement in breaches has doubled to 30%")
- ENISA. *Telecom Security Incidents 2024* (July 2025), p. 5. https://www.enisa.europa.eu/publications/telecom-security-incidents-2024 ("41 incidents were marked as cable cuts (23%)")
- Anadolu Agency. "Spanish truck driver strike triggers supply chain chaos", March 2022. https://aa.com.tr/en/europe/spanish-truck-driver-strike-triggers-supply-chain-chaos/2542126
- ISO/IEC 27005:2022, *Information security, cybersecurity and privacy protection – Guidance on managing information security risks*, clauses 7.1–7.4.
- Course materials.
