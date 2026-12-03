# The Controls X1 and X2

> Markdown version of `Controls(0.1)_en.docx` (André Crispim). The text matches the Word file, which was corrected on 3 Dec 2026: grammar, the G06 budget (€25,000), NPV instead of VAL, and the X2 figures (€137.50, about €49). Headings were added, and the summary table at the end was built from the numbers in the text. Citations show as "(ISO/IEC, 2022)", as in the Word file.

In addition to the existing controls, our team identified two additional controls, called X1 and X2.

## X1 — Off-site backup (ISO/IEC 27002:2022, control 8.13)

### Why

Starting with X1 control and taking into account ISO/IEC 27002:2022, one of the points we consider to be fragile involves recovery because, as revealed, the backups are in the same location, connected to the network, and the last restoration test was 18 months ago, which means that, in a scenario of ransomware (D1), the backup copies themselves may be compromised or encrypted. To mitigate this existing problem, we rely on ISO/IEC 27002:2022 control 8.13 (Information backup). This control is "corrective" in nature and focused on the capabilities of "Recover" and "Continuity" and it recommends keeping copies in a remote and safe place, away from any disaster in the main facilities, as well as carrying out regular restoration tests in an isolated environment and applying encryption in proportion to the risk. (ISO/IEC, 2022)

### Mechanism, scope and responsibility

In this way, X1 control translates these guidelines into the reality of IberoPrint3D through a daily backup of the data stored on the ID01 and FS01 servers, kept off-site, encrypted, protected by credentials separate from those of the domain and subject to two annual restoration tests. As far as operational responsibility is concerned, this falls on the head of IT, with management being responsible for approving the policy and the retention period. Additionally, we chose to include immutability, a team decision that goes beyond what the standard requires, to ensure data integrity if the backup location is compromised. This implementation assumes storage contracting/configuration off-site isolated from the domain, formal approval of retention, strict separation of credentials, and an isolated environment for restoration testing. Unlike controls C1, C7 and C8, X1 does not change the frequency of occurrence of scenario D1, acting exclusively in the post-attack phase to reduce operational impact.

### Effects, costs and limitations

On the quantitative level, we assume that recovery time drops from 10 to 4 days, since it is enough to replace and validate a clean copy. Considering an average production of 85 pieces per day and a daily loss of €1,487.50, the SLE is reduced from €31,875 to €22,950 and the ALE is reduced from €6,375 to €4,590, generating an annual saving of €1,785, keeping the €17,000 direct loss unchanged so as not to double count the administrative reconstruction. The estimated cost is €1,500 initial (two days of IT work and storage setup) and €1,100 annually (storage and two IT days for testing), totaling €2,600 in the first year, well within the €25,000 budget per recommendation (profile G06). This results in an annual net benefit of about €685 and a five-year NPV (8%) of approximately €1,235. As main limitations, this control does not prevent initial intrusion or data exfiltration, and its effectiveness depends strictly on the effective execution of restoration tests and the isolation of credentials outside the domain.

## X2 — Annual supplier security review (ISO/IEC 27002:2022, control 5.22)

### Why

Turning to control X2, the brief states that suppliers have only confidentiality clauses, without any periodic security assessment, and that the modeling partner accesses through individual VPN and edits assigned SMB folders. This scenario corresponds directly to ISO/IEC 27002:2022 control 5.22 (Monitoring, review and change management of supplier services). This control is preventive and belongs to the operational capability "Supplier relationships security", which recommends regularly monitoring, reviewing and evaluating suppliers' security practices and changes thereto. The gap identified in the diagnosis thus coincides with what this control aims to address. (ISO/IEC, 2022)

### Mechanism, scope and responsibility

With this, X2 control is strictly limited to this review, consisting of an annual security assessment of the modeling partner and critical suppliers such as the consumables supplier and the payments supplier, not replacing technical access/authorization controls such as C2 or C7. This check is supported by a simple checklist and also covers the review of the accounts and the partner's access to SMB folders. Implementation presupposes the definition of the checklist, the formal identification of critical suppliers covered, supplier collaboration/response and access to SMB accounts/permissions. Therefore, the execution is the responsibility of the IT management, while management assumes the decision on the treatment of any non-conformities.

### Effects, costs and limitations

Regarding the effect on scenario D1, the control applies only to the residual fraction of the attack path that remains after considering stolen credentials and unpatched vulnerabilities, avoiding overlaps with controls C7 and C8. We assumed, without a specific external source, a 10% reduction in the frequency of D1 (factor of 0.90), which decreases the ALE by approximately €637.50 per year under the premise that detecting partner weaknesses before they are exploited reduces part of this residual exposure. The estimated costs are €500 initial (two days of work to draw up the checklist) and €500 annual (two days for the periodic review), adding up to €1,000 in the first year. This gives an annual net benefit of €137.50 and a five-year NPV (8%) close to zero (about €49). We maintain X2 as a candidate because it addresses supply chain governance (a dimension that none of the eight controls in the catalog cover), although it has relevant limitations: it depends on the collaboration of the partner, provides only a specific snapshot at the time of the review and is based on a factor of 0.90 that is difficult to measure empirically.

## Summary (built from the text above)

| | X1 Off-site backup | X2 Supplier security review |
|---|---|---|
| ISO/IEC 27002:2022 control | 8.13 Information backup | 5.22 Monitoring, review and change management of supplier services |
| Type | Corrective | Preventive |
| Risk addressed | D1 | D1 (residual partner route) |
| Effect | Recovery 10 → 4 days; frequency unchanged | D1 frequency × 0.90; loss unchanged |
| SLE of D1 after | €22,950 (from €31,875) | €31,875 (unchanged) |
| ALE of D1 after | €4,590 (from €6,375) | €5,737.50 (from €6,375) |
| Annual saving | €1,785 | €637.50 |
| Initial cost | €1,500 | €500 |
| Annual cost | €1,100 | €500 |
| First-year cost (budget test) | €2,600 | €1,000 |
| Annual net benefit | €685 | €137.50 |
| Five-year NPV (8%) | ≈ €1,235 | ≈ €49 (−500 + 137.50 × 3.9927) |
| Responsible | Head of IT (operation); management (policy, retention) | IT management (execution); management (non-conformities) |
| Main limitations | Does not prevent intrusion or exfiltration; depends on restore tests and separate credentials | Depends on partner collaboration; snapshot only; 0.90 factor hard to measure |
