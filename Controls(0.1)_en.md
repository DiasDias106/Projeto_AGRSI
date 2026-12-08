# The Controls X1 and X2

> Markdown version of `Controls(0.1)_en.docx` (André Crispim). The text matches the Word file (last updated by André on 8 Dec 2026: candidate controls, AI support stated, cost assumptions confirmed). The Word file was corrected on 3 Dec 2026: grammar, the G06 budget (€25,000), NPV instead of VAL, the X2 figures (€137.50, about €49), the basis of the cost and effect estimates, and the references (the old citation pointed to an unofficial 2013 copy of NBR ISO 27002). Headings were added, and the summary table at the end was built from the numbers in the text. Citations show as "(ISO/IEC, 2022)", as in the Word file.

In addition to the candidate controls, our team identified two additional controls, called X1 and X2.

## X1 — Off-site backup (ISO/IEC 27002:2022, control 8.13)

### Why

Starting with X1 control and taking into account ISO/IEC 27002:2022, one of the points we consider to be fragile involves recovery because, as revealed, the backups are in the same location, connected to the network, and the last restoration test was 18 months ago, which means that, in a scenario of ransomware (D1), the backup copies themselves may be compromised or encrypted. To mitigate this existing problem, we rely on ISO/IEC 27002:2022 control 8.13 (Information backup). This control is "corrective" in nature and focused on the capabilities of "Recover" and "Continuity" and it recommends keeping copies in a protected location, physically separate from the main facilities, testing backups regularly and encrypting them in proportion to the risk. The control text, also in ISO/IEC 27001:2022 Annex A, requires that backup copies are "maintained and regularly tested in accordance with the agreed topic-specific policy on backup". (ISO/IEC, 2022)

### Mechanism, scope and responsibility

In this way, X1 control translates these guidelines into the reality of IberoPrint3D through a daily backup of the data stored on the ID01 and FS01 servers, kept off-site, encrypted, protected by credentials separate from those of the domain and subject to two annual restoration tests. As far as operational responsibility is concerned, this falls on the head of IT, with management being responsible for approving the policy and the retention period. Additionally, we chose to include immutability, a team decision that goes beyond what the standard requires, to ensure data integrity if the backup location is compromised. This implementation assumes storage contracting/configuration off-site isolated from the domain, formal approval of retention, strict separation of credentials, and an isolated environment for restoration testing. Unlike controls C1, C7 and C8, X1 does not change the frequency of occurrence of scenario D1, acting exclusively in the post-attack phase to reduce operational impact.

### Effects, costs and limitations

On the quantitative level, we assume that recovery time drops from 10 to 4 days, since it is enough to replace and validate a clean copy. Considering an average production of 85 pieces per day and a daily loss of €1,487.50, the SLE is reduced from €31,875 to €22,950 and the ALE is reduced from €6,375 to €4,590, generating an annual saving of €1,785, keeping the €17,000 direct loss unchanged so as not to double count the administrative reconstruction. The estimated cost is €1,500 initial (two days of IT work and storage setup) and €1,100 annually (storage and two IT days for testing), totaling €2,600 in the first year, well within the €25,000 budget per recommendation (profile G06). This results in an annual net cash flow of about €685 and a five-year NPV (8%) of approximately €1,235. As main limitations, this control does not prevent initial intrusion or data exfiltration, and its effectiveness depends strictly on the effective execution of restoration tests and the isolation of credentials outside the domain.

**Basis of the X1 estimates.** The costs are assumptions (created with AI support) built from an internal IT day cost of €250. Initial cost: 2 IT days (€500) plus the off-site storage setup (€1,000) = €1,500. Annual cost: 2 IT days for the two restore tests (€500) plus off-site storage (€600 per year, €50 per month) = €1,100. The effect (recovery in 4 days instead of 10) is also an assumption created with AI support: with a clean, tested copy outside the attacker's reach, recovery means rebuilding the servers and restoring the data, not reconstructing it. The effect depends on the restore tests being done; without them, the brief's 10-day recovery remains the reference. The calculation is in the workbook, sheet Controls. Sensitivity: €250 is above the market cost of an internal IT day in Portugal (about €130–160, from an average systems administrator salary of €27,900 plus employer charges), so it is a cautious figure; X1 keeps a positive NPV up to about €374 per IT day, so the recommendation does not depend on it. The storage cost is in line with public cloud prices (Backblaze B2, $6.95 per TB per month, so €600 per year buys roughly 7–8 TB).

## X2 — Annual supplier security review (ISO/IEC 27002:2022, control 5.22)

### Why

Turning to control X2, the brief states that suppliers have only confidentiality clauses, without any periodic security assessment, and that the modeling partner accesses through individual VPN and edits assigned SMB folders. This scenario corresponds directly to ISO/IEC 27002:2022 control 5.22 (Monitoring, review and change management of supplier services). This control is preventive and belongs to the operational capability "Supplier relationships security", which recommends regularly monitoring, reviewing and evaluating suppliers' security practices and changes thereto. The gap identified in the diagnosis thus coincides with what this control aims to address. (ISO/IEC, 2022)

### Mechanism, scope and responsibility

With this, X2 control is strictly limited to this review, consisting of an annual security assessment of the modeling partner and critical suppliers such as the consumables supplier and the payments supplier, not replacing technical access/authorisation controls such as C2 or C7. This check is supported by a simple checklist and also covers the review of the accounts and the partner's access to SMB folders. Implementation presupposes the definition of the checklist, the formal identification of critical suppliers covered, supplier collaboration/response and access to SMB accounts/permissions. Therefore, the execution is the responsibility of the IT management, while management assumes the decision on the treatment of any non-conformities.

### Effects, costs and limitations

Regarding the effect on scenario D1, the control applies only to the residual fraction of the attack path that remains after considering stolen credentials and unpatched vulnerabilities, avoiding overlaps with controls C7 and C8. We assumed a 10% reduction in the frequency of D1 (factor of 0.90; basis below), which decreases the ALE by approximately €637.50 per year under the premise that detecting partner weaknesses before they are exploited reduces part of this residual exposure. The estimated costs are €500 initial (two days of work to draw up the checklist) and €500 annual (two days for the periodic review), adding up to €1,000 in the first year. This gives an annual net cash flow of €137.50 and a five-year NPV (8%) close to zero (about €49). We maintain X2 as a candidate because it addresses supply chain governance (a dimension that none of the eight controls in the catalogue cover), although it has relevant limitations: it depends on the collaboration of the partner, provides only a specific snapshot at the time of the review and is based on a factor of 0.90 that is difficult to measure empirically.

**Basis of the X2 estimates.** The brief states that stolen credentials are half of the D1 paths (C7) and patchable flaws a quarter (C8), and that these shares are distinct. The remaining quarter (0.25) includes the partner-related routes. We assume that an annual review finds and closes the weaknesses behind 40% of these remaining paths: 0.25 × 0.40 = 0.10, so the D1 frequency is multiplied by 0.90. The 40% is not measured; it makes the assumption traceable. The Verizon 2025 Data Breach Investigations Report supports the mechanism: third-party involvement in breaches doubled to 30%. The costs use the same IT day cost of €250: 2 days to build the checklist (€500) and 2 days per year for the review (€500). The calculation is in the workbook, sheet Controls. The 40% does not change any recommendation, because X2 is not selected in A, B or C.

## References

- ISO/IEC 27002:2022. *Information security, cybersecurity and privacy protection — Information security controls*. Geneva: ISO.
- ISO/IEC 27001:2022. *Information security, cybersecurity and privacy protection — Information security management systems — Requirements*, Annex A (controls 5.22 and 8.13). Geneva: ISO.
- Verizon (2025). *2025 Data Breach Investigations Report*, press release, 23 April 2025. https://www.verizon.com/about/news/2025-data-breach-investigations-report

## Summary (built from the text above)

| | X1 Off-site backup | X2 Supplier security review |
|---|---|---|
| ISO/IEC 27002:2022 control | 8.13 Information backup | 5.22 Monitoring, review and change management of supplier services |
| Type | Corrective | Preventive |
| Risk addressed | D1 | D1 (residual partner route) |
| Effect | Recovery 10 → 4 days; frequency unchanged | D1 frequency × 0.90 (0.25 residual paths × 0.40 closed); loss unchanged |
| SLE of D1 after | €22,950 (from €31,875) | €31,875 (unchanged) |
| ALE of D1 after | €4,590 (from €6,375) | €5,737.50 (from €6,375) |
| Annual saving | €1,785 | €637.50 |
| Initial cost | €1,500 (2 IT days × €250 + €1,000 storage setup) | €500 (2 IT days × €250) |
| Annual cost | €1,100 (2 IT days × €250 + €600 storage) | €500 (2 IT days × €250) |
| First-year cost (budget test) | €2,600 | €1,000 |
| Annual net cash flow | €685 | €137.50 |
| Five-year NPV (8%) | ≈ €1,235 | ≈ €49 (−500 + 137.50 × 3.9927) |
| Responsible | Head of IT (operation); management (policy, retention) | IT management (execution); management (non-conformities) |
| Main limitations | Does not prevent intrusion or exfiltration; depends on restore tests and separate credentials | Depends on partner collaboration; snapshot only; 0.90 factor hard to measure |
