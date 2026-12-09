# R2. Risk assessment (draft, Francisco Dias)

> Shortened on the report-cuts branch (target about 2 pages). The general ISO/IEC 27005 process is now only in Section 1.2; this section keeps what is specific to the nine risks.

## 2.1 Method

Following ISO/IEC 27005:2022 (7.2.1), each risk is an event-based scenario, and for each one we also name the affected assets and the vulnerability, as in the asset-based approach. Each risk owner (7.2.2) is a role with the authority and knowledge to decide the treatment: risks that need budget or escalation belong to the general manager, and the IT lead or a process lead runs the treatment. Analysis is semi-quantitative (7.3.1 c), and non-financial consequences are flagged separately, because a single threshold is not always enough (7.4.1).

## 2.2 The three new risks

Each new risk targets a different weakness from the case, has a different loss mechanism from the six supplied risks and needs different controls. ISO/IEC 27005 (7.2.1) asks for such risks to be identified separately, even when they look related.

**D3. Unauthorised change to an approved print file (integrity).** D1 is about availability and D2 about confidentiality; D3 is about integrity. The modelling partner's VPN accounts can edit SMB folders, there is no MFA, project-level authorisation was never tested, and nothing locks or checks the approved version before printing. A misused partner account or a write to the wrong folder can change an approved file, and the wrong pieces are printed and sent. Unlike in the supplied risks, the pieces are made and then scrapped, so their material is lost, and the reprint takes two days of capacity. Business customers have priority and a five-day dispatch commitment, so we assume the reprint goes ahead of other work and displaces two days of output. If the spare installed capacity (133.33 − 85 ≈ 48 pieces/day) absorbed it instead, the SLE would be about €3,625 (material plus €2.50 compensation per late piece), and the impact level, the score and the choice of D3 for recommendation C would not change. We do not count the margin again, because the order is still sold after the reprint. SLE = €1,500 for investigation, recall and returns (A-D3.2) + 170 × €10 of material (A-D3.3) + 2 × €1,487.50 = **€6,175**; ARO = **0.25** (A-D3.4). Evidence for the mechanism: Broken Access Control is the first category of the OWASP Top 10:2021, and the Verizon DBIR 2025 reports third-party involvement in 30% of breaches.

**F3. Loss of the single Internet connection (infrastructure).** The portal is hosted on site behind one Internet connection. A cut access fibre stops new orders, file uploads, partner work and payment confirmations. Power stays on, so this is not O2, and the printers keep working on the approved queue. SLE = €600 direct cost (A-F3.3) + 3 days (A-F3.1) × 50% production deficit (A-F3.2) × €1,487.50 = **€2,831.25**; ARO = **0.20** (A-F3.4). Evidence: ENISA's *Telecom Security Incidents 2024* reports cable cuts as the most common technical cause of reported incidents (23%).

**O3. Carrier disruption for 7 days (operational).** O1 stops inbound supply; O3 stops outbound dispatch. Production continues, but the dispatch commitments (5, 7 and 10–15 days) are missed. There is no lost contribution: late pieces get the brief's average compensation of €2.50 (A-O3.2), plus €1,500 for an emergency courier for priority customers (A-O3.3). SLE = €1,500 + 7 × 85 × €2.50 = **€2,987.50**; ARO = **0.15** (A-O3.4). Evidence: the nationwide road-transport strike in Spain that began on 14 March 2022 caused major supply-chain disruption.

**Uncertainty.** The sources show that the mechanisms are real, not how often they happen at IberoPrint3D. ISO/IEC 27005 (7.3.3) suggests team assessments and external sources to make likelihood estimates more reliable: each mechanism is backed by an external report, and [CONFIRM AFTER GROUP REVIEW] the whole group reviewed the estimates. With the frequencies varied over a plausible range (D3 and F3 from 0.10 to 0.50, O3 from 0.05 to 0.30; workbook, sheet Uncertainty), the impact stays at level 2 and the score between 4 and 8. No new risk would become High.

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
2. **The score hides F1.** F1 has the lowest score (5) but by far the highest SLE (€257,875, more than ten times the budget). It is the risk for recommendation B, and accepting it needs an explicit management decision, not only the score.
3. **O1 is second by ALE (€5,852.50) but only Moderate.** Its ARO of exactly 0.10 sits at the top of level 2, so a small rise in frequency would make it High.
4. **The digital risks share the same weaknesses.** No MFA enables D1, D2 and D3; untested project-level authorisation enables D2 and D3; partner VPN/SMB access is one route into D1 and the main route into D3. One control can therefore affect more than one risk.
5. **Backups on the same site make D1 and F1 worse.** Ransomware can reach connected backups, and fire destroys them with the servers. X1 answers this weakness (Section 3).
6. **Recommendation C: D3 is the strongest candidate.** It has the highest ALE of the new risks (€1,543.75), it is the only new risk with a material non-financial flag, and it shares its enabling weakness with D2. F3 and O3 stay in the register as Moderate risks with justified acceptance.

## Sources (to add to the report references)

- OWASP Foundation. *OWASP Top 10:2021*, A01 Broken Access Control. https://owasp.org/Top10/A01_2021-Broken_Access_Control/
- Verizon. *2025 Data Breach Investigations Report*, press release, 23 Apr 2025. https://www.verizon.com/about/news/2025-data-breach-investigations-report ("third-party involvement in breaches has doubled to 30%")
- ENISA. *Telecom Security Incidents 2024* (July 2025), p. 5. https://www.enisa.europa.eu/publications/telecom-security-incidents-2024 ("41 incidents were marked as cable cuts (23%)")
- Anadolu Agency. "Spanish truck driver strike triggers supply chain chaos", March 2022. https://aa.com.tr/en/europe/spanish-truck-driver-strike-triggers-supply-chain-chaos/2542126
- ISO/IEC 27005:2022, *Information security, cybersecurity and privacy protection – Guidance on managing information security risks*, clauses 7.1–7.4.
- Course materials.
