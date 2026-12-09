# Appendix A. Full risk register (profile G06)

All values come from `Part1_Risk_Register.xlsx`, sheet *Register* (formulas). Daily production loss = 85 pieces × €17.50 = €1,487.50 (sheet *Inputs*, cell B12). Labels A-xx refer to sheet *New-risk assumptions* and to Table A.10. Levels follow the brief's scales (brief, Section 7; workbook, sheet *Scales*). Score = likelihood × impact. The frequency range of the new risks is in sheet *Uncertainty*, and sheet *Checks* confirms the calculations.

## A.1 D1. Ransomware (supplied)

| Field | Value |
|---|---|
| Category | Digital |
| Affected assets / processes | WEB01, APP01, ID01/FS01, BACK01, staff workstations; whole order-to-print process |
| Event | Ransomware enters through a direct or partner-related route and encrypts local files and connected backups |
| Vulnerability / enabling condition | No MFA; no patch deadlines by criticality; partner VPN/SMB access; backups online on the same site, no offline or immutable copy; last restore test 18 months ago |
| Consequences | 10 days of service recovery; production stops; clients may need to resubmit unrecoverable projects |
| SLE | €17,000 + 10 × €1,487.50 = **€31,875.00** |
| ARO | 0.20 (brief) |
| ALE | **€6,375.00** |
| Likelihood / impact / score | 3 / 4 / **12 High** |
| Risk owner (decision) | General manager; IT lead runs the treatment |
| Material non-financial consequences | **Yes.** Customer projects lost and resubmitted; reputation with contracted business customers |

## A.2 D2. Disclosure through an authorisation weakness (supplied)

| Field | Value |
|---|---|
| Category | Digital |
| Affected assets / processes | Confidential customer projects on APP01 and FS01 |
| Event | An account accesses and copies 10 confidential projects of other customers through an authorisation weakness |
| Vulnerability / enabling condition | Project-level authorisation never systematically tested; manual access reviews; no MFA |
| Consequences | Response cost and contractual/commercial loss per disclosed project; production continues |
| SLE | €5,000 + 10 × €3,000 = **€35,000.00** (no production loss, as the brief requires) |
| ARO | 0.15 (brief) |
| ALE | **€5,250.00** |
| Likelihood / impact / score | 3 / 4 / **12 High** |
| Risk owner (decision) | General manager; IT lead runs the treatment |
| Material non-financial consequences | **Yes.** Confidentiality breach; management has low tolerance whatever the score; trust and possible personal data |

## A.3 F1. Destructive fire (supplied)

| Field | Value |
|---|---|
| Category | Physical |
| Affected assets / processes | Whole site: 20 printers, IT equipment, BACK01, stock |
| Event | Destructive fire |
| Vulnerability / enabling condition | No automatic detection or suppression; backups on the same site; single site |
| Consequences | All printers and IT lost; 90 days to replace and reopen |
| SLE | €124,000 + 90 × €1,487.50 = **€257,875.00** |
| ARO | 0.005 (brief) |
| ALE | **€1,289.38** |
| Likelihood / impact / score | 1 / 5 / **5 Moderate** |
| Risk owner (decision) | General manager (facilities, insurance) |
| Material non-financial consequences | **Yes.** Safety of staff; possible loss of all local data; long loss of customers |

## A.4 F2. Printer theft (supplied)

| Field | Value |
|---|---|
| Category | Physical |
| Affected assets / processes | Printers in the production area |
| Event | Five printers stolen, replaced after 15 days |
| Vulnerability / enabling condition | Card access and escorted visitors, but no intrusion detection or CCTV |
| Consequences | 25% production deficit for 15 days; no disclosure of customer files |
| SLE | €27,000 + 15 × 0.25 × €1,487.50 = **€32,578.13** |
| ARO | 0.10 (brief) |
| ALE | **€3,257.81** |
| Likelihood / impact / score | 2 / 4 / **8 Moderate** |
| Risk owner (decision) | General manager; production/dispatch lead |
| Material non-financial consequences | No |

## A.5 O1. Consumables supplier unavailable (supplied)

| Field | Value |
|---|---|
| Category | Operational |
| Affected assets / processes | Consumables supply; all production |
| Event | The consumables supplier is unavailable for 45 days |
| Vulnerability / enabling condition | Single supplier; stock covers only 7 days |
| Consequences | Production stops for the remaining 38 days |
| SLE | €2,000 + 38 × €1,487.50 = **€58,525.00** |
| ARO | 0.10 (brief) |
| ALE | **€5,852.50** |
| Likelihood / impact / score | 2 / 4 / **8 Moderate** |
| Risk owner (decision) | General manager; commercial/administrative lead (procurement) |
| Material non-financial consequences | Limited: missed dispatch commitments to priority customers |

## A.6 O2. Power failure for 48 hours (supplied)

| Field | Value |
|---|---|
| Category | Operational |
| Affected assets / processes | Printers; servers and network (on UPS) |
| Event | Power fails at the site for 48 hours |
| Vulnerability / enabling condition | UPS covers servers and network only; no generator |
| Consequences | Safe shutdown of IT; 2 days of production lost |
| SLE | €800 + 2 × €1,487.50 = **€3,775.00** |
| ARO | 0.50 (brief) |
| ALE | **€1,887.50** |
| Likelihood / impact / score | 4 / 2 / **8 Moderate** |
| Risk owner (decision) | General manager; IT lead |
| Material non-financial consequences | No |

## A.7 D3. Unauthorised change to an approved print file (new)

| Field | Value |
|---|---|
| Category | Digital (integrity) |
| Why it is a new risk | D1 affects availability and D2 confidentiality. D3 affects integrity, and its loss comes from scrapped production, not lost production or disclosure |
| Affected assets / processes | Approved print files on FS01; PRINT01 queue; business-customer orders |
| Event | An approved file is changed after customer approval (compromised or misused partner account with write access, or a write to the wrong project folder). The changed file is printed and dispatched |
| Vulnerability / enabling condition | Partner can edit SMB folders; project-level authorisation not tested; no MFA; no lock or hash check of the approved version before printing |
| Consequences | One business batch (2 days of output, 170 pieces) printed wrong and recalled; material wasted; reprint uses 2 days of capacity |
| SLE | €1,500 (A-D3.2) + 170 × €10 (A-D3.3) + 2 × €1,487.50 = **€6,175.00** |
| ARO | 0.25 (A-D3.4, group assumption) |
| ALE | **€1,543.75** |
| Likelihood / impact / score | 3 / 2 / **6 Moderate** |
| Risk owner (decision) | IT lead (access); preparation/quality lead (approval process) |
| Material non-financial consequences | **Yes.** Faulty functional parts may reach customers; trust of contracted business customers |

## A.8 F3. Loss of the single Internet connection (new)

| Field | Value |
|---|---|
| Category | Physical / infrastructure |
| Why it is a new risk | Power stays on (not O2) and no equipment is destroyed or stolen (not F1, F2). Only external connectivity is lost, so printing continues in part |
| Affected assets / processes | Single Internet link; WEB01 portal hosted on site; payment status to APP01; partner VPN; e-mail |
| Event | The only Internet access link is cut (for example a fibre cut by civil works) for 3 days (A-F3.1) |
| Vulnerability / enabling condition | One Internet connection, no backup link; portal and partner access hosted on site |
| Consequences | No new orders, uploads, partner work or payment confirmations; printers continue on the approved queue, so 50% of production is lost for 3 days (A-F3.2) |
| SLE | €600 (A-F3.3) + 3 × 0.5 × €1,487.50 = **€2,831.25** |
| ARO | 0.20 (A-F3.4, group assumption) |
| ALE | **€566.25** |
| Likelihood / impact / score | 3 / 2 / **6 Moderate** |
| Risk owner (decision) | IT lead; general manager (contract with the operator) |
| Material non-financial consequences | No (no data loss; visible service outage) |

## A.9 O3. Carrier disruption for 7 days (new)

| Field | Value |
|---|---|
| Category | Operational |
| Why it is a new risk | O1 is inbound supply and stops production. O3 is outbound dispatch: production continues and the loss is late-delivery compensation |
| Affected assets / processes | Outbound dispatch; carriers; dispatch commitments of 5, 7 and 10–15 days |
| Event | Carriers stop collections for 7 days, for example during a road-transport strike (A-O3.1) |
| Vulnerability / enabling condition | Dependence on contracted carriers; no alternative dispatch arrangement |
| Consequences | 7 days of output (595 pieces) delivered late; compensation on late pieces; emergency courier for priority orders |
| SLE | €1,500 (A-O3.3) + 7 × 85 × €2.50 (A-O3.2) = **€2,987.50** |
| ARO | 0.15 (A-O3.4, group assumption) |
| ALE | **€448.13** |
| Likelihood / impact / score | 3 / 2 / **6 Moderate** |
| Risk owner (decision) | Commercial/administrative lead; general manager |
| Material non-financial consequences | Limited: missed commitments to contracted business customers |

## A.10 Assumptions and evidence for the new risks

The sources support each **mechanism**. They are not evidence of the exact frequency at IberoPrint3D, so every frequency is a group assumption.

| ID | Assumption | Value | Basis | Main uncertainty |
|---|---|---|---|---|
| A-D3.1 | Batch affected by one event | 2 days (170 pieces) | Group assumption: one business order | Order size not in the brief; a smaller order lowers the operating loss |
| A-D3.2 | Investigation, recall, return shipping, customer handling | €1,500 | Group assumption | No company cost data |
| A-D3.3 | Scrapped pieces lose their €10 variable cost. The reprint takes 2 days of capacity at €17.50 per piece. The margin of the scrapped pieces is not counted again, because the order is still sold | €10/piece + 2 × €1,487.50 | Group modelling choice, from the brief's loss model. Business customers have priority (five-day commitment), so the reprint displaces other output. If the spare installed capacity (≈ 48 pieces/day) absorbed it, the SLE would be about €3,625, with the same impact level and score | Different mechanism from the supplied risks: pieces are made and scrapped |
| A-D3.4 | Frequency of an undetected wrong-version print | 0.25/yr | Broken Access Control is A01, the first category of OWASP Top 10:2021; 94% of tested applications had some form of it. Verizon DBIR 2025: third-party involvement in breaches doubled to 30% | Plausible range 0.10–0.50; impact level stays 2, likelihood level 2–4 |
| A-F3.1 | Outage duration | 3 days | Group assumption: repair of a cut access fibre | No operator SLA in the brief |
| A-F3.2 | Production deficit during the outage | 50% | Group assumption: the approved queue keeps printers busy about half the time | Depends on queue length at the time |
| A-F3.3 | Mobile data, overtime to call customers and partner | €600 | Group assumption | No company cost data |
| A-F3.4 | Frequency of a multi-day link loss | 0.20/yr | ENISA, *Telecom Security Incidents 2024*: "41 incidents were marked as cable cuts (23%)", the most frequent technical cause | Single-site frequency unknown |
| A-O3.1 | Duration of the carrier stop | 7 days | Group assumption | A real stop can be shorter or longer; the 2022 Spanish strike was indefinite |
| A-O3.2 | Late pieces get the brief's average compensation (€5 on 50%); no lost contribution because production continues | €2.50/piece | Brief, Section 5 loss model | Some customers might cancel (not modelled) |
| A-O3.3 | Emergency courier and administration for priority orders | €1,500 | Group assumption | No company cost data |
| A-O3.4 | Frequency of a carrier stop | 0.15/yr | Anadolu Agency (22 Mar 2022): an indefinite nationwide strike from 14 March 2022 "is causing major disruptions across the supply chain" in Spain | Strikes are rare and irregular |

## Sources

- OWASP Foundation. *OWASP Top 10:2021 – A01 Broken Access Control*. https://owasp.org/Top10/A01_2021-Broken_Access_Control/ (accessed 2 Dec 2026)
- Verizon. *2025 Data Breach Investigations Report*, press release, 23 Apr 2025. https://www.verizon.com/about/news/2025-data-breach-investigations-report (accessed 2 Dec 2026)
- ENISA. *Telecom Security Incidents 2024*, Jul 2025, p. 5. https://www.enisa.europa.eu/publications/telecom-security-incidents-2024 (accessed 2 Dec 2026)
- McMurtry, A. "Spanish truck driver strike triggers supply chain chaos". Anadolu Agency, 22 Mar 2022. https://aa.com.tr/en/europe/spanish-truck-driver-strike-triggers-supply-chain-chaos/2542126 (accessed 2 Dec 2026)
