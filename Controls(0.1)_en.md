# The Controls X1 and X2

> Shortened on the report-cuts branch (target about 1.5 pages) for the report. The Word file keeps the full text. The summary table was removed because the text gives the same numbers; the calculation is in Calculations.xlsx, sheet Controls.

In addition to the candidate controls, our team identified two additional controls, X1 and X2.

## X1 — Off-site backup (ISO/IEC 27002:2022, control 8.13)

**Why.** Backups are online, on the same site, and were last restored 18 months ago, so ransomware (D1) can encrypt them too. ISO/IEC 27002:2022 control 8.13 (Information backup) is "corrective" ("Recover", "Continuity") and recommends keeping copies in a protected location, physically separate from the main facilities, testing backups regularly and encrypting them in proportion to the risk. The control text, also in ISO/IEC 27001:2022 Annex A, requires that backup copies are "maintained and regularly tested in accordance with the agreed topic-specific policy on backup" (ISO/IEC 27001:2022, Annex A, control 8.13).

**Mechanism, scope and responsibility.** A daily backup of the data on ID01 and FS01, kept off-site, encrypted, protected by credentials separate from the domain and subject to two restore tests a year in an isolated environment. We add immutability, a team decision beyond what the standard requires, so that the copy survives if the backup location is compromised. The head of IT runs it; management approves the policy and the retention period. Unlike C1, C7 and C8, X1 does not change the frequency of D1: it acts after the attack, to reduce the operational impact.

**Effects, costs and limitations.** We assume that recovery drops from 10 to 4 days, since a clean copy only has to be restored and validated. The €17,000 direct loss stays unchanged, so as not to double count. The D1 SLE falls from €31,875 to €22,950 and the ALE from €6,375 to €4,590, an annual saving of €1,785. The cost is €1,500 initial (2 IT days and the €1,000 storage setup) and €1,100 per year (2 IT days for the restore tests and €600 of storage), €2,600 in the first year, well within the €25,000 budget. The annual net cash flow is about €685 and the five-year NPV (8%) about €1,235. X1 does not prevent intrusion or data exfiltration, and its effect depends on the restore tests being done and the credentials staying outside the domain; without the tests, the brief's 10-day recovery remains the reference.

**Basis of the estimates.** The costs and the 4-day recovery are group assumptions, checked against market prices below. The €250 IT day is above the market internal cost in Portugal (about €130–160), so it is cautious: X1 keeps a positive NPV up to about €374 per day. The €600 of storage per year matches public cloud prices (Backblaze B2, about 7–8 TB).

## X2 — Annual supplier security review (ISO/IEC 27002:2022, control 5.22)

**Why.** Suppliers have only confidentiality clauses and no periodic security assessment, while the modelling partner works through individual VPN accounts and edits SMB folders. ISO/IEC 27002:2022 control 5.22 (Monitoring, review and change management of supplier services) is preventive and belongs to the operational capability "Supplier relationships security": it recommends regularly monitoring, reviewing and evaluating suppliers' security practices and their changes (ISO/IEC 27002:2022).

**Mechanism, scope and responsibility.** An annual checklist review of the modelling partner and the critical suppliers (consumables and payments), which also covers the partner's accounts and SMB permissions. It does not replace technical access controls such as C2 or C7. It needs a written checklist, a formal list of critical suppliers, the supplier's cooperation and access to the SMB accounts and permissions. IT management runs it; management decides on any non-conformities.

**Effects, costs and limitations.** The brief assigns half of the D1 paths to stolen credentials (C7) and a quarter to patchable flaws (C8), and these shares are distinct. X2 acts only on the remaining quarter, which includes the partner routes, so it does not overlap with C7 or C8. We assume that the review closes the weaknesses behind 40% of these paths: 0.25 × 0.40 = 0.10, so the D1 frequency is multiplied by 0.90 and the ALE falls by €637.50 per year. The 40% is not measured but traceable, and the Verizon DBIR 2025 supports the mechanism (third-party involvement in breaches doubled to 30%); it changes no recommendation, because X2 is not selected in A, B or C. The costs are €500 initial (2 IT days for the checklist) and €500 per year (2 days for the review): net cash flow €137.50 per year and five-year NPV about €49. We keep X2 because it addresses supply-chain governance, which no catalogue control covers, but it depends on the partner's cooperation and is a yearly snapshot, not continuous monitoring.

## References

- ISO/IEC 27002:2022. *Information security, cybersecurity and privacy protection — Information security controls*. Geneva: ISO.
- ISO/IEC 27001:2022. *Information security, cybersecurity and privacy protection — Information security management systems — Requirements*, Annex A (controls 5.22 and 8.13). Geneva: ISO.
- Verizon (2025). *2025 Data Breach Investigations Report*, press release, 23 April 2025. https://www.verizon.com/about/news/2025-data-breach-investigations-report
