# Sources and References

## 1. Standards and Technical Frameworks

* **ISO/IEC 27002:2022** — *Information security, cybersecurity and privacy protection — Information security controls*. Geneva: International Organization for Standardization (ISO) / International Electrotechnical Commission (IEC).
  * Accessed on 29 Nov 2026.
  * **Referenced controls:**
    * `5.22` — *Monitoring, review and change management of supplier services*
    * `8.13` — *Information backup*
* **ISO/IEC 27001:2022** — *Information security, cybersecurity and privacy protection — Information security management systems — Requirements*, Annex A (controls 5.22 and 8.13). Geneva: ISO/IEC.

## 2. Reports

* **Verizon** (2025). *2025 Data Breach Investigations Report*, press release, 23 Apr 2025. <https://www.verizon.com/about/news/2025-data-breach-investigations-report>
  * Used for X2: third-party involvement in breaches doubled to 30%.
* **Payscale.** *Average Systems Administrator Salary in Portugal*. <https://www.payscale.com/research/PT/Job=Systems_Administrator/Salary/644833b0/Lisbon-System-Administration> (accessed 8 Dec 2026).
  * Used for the sensitivity check of the €250 IT day cost (average salary €27,900 per year).
* **Backblaze.** *B2 Cloud Storage Pricing*. <https://www.backblaze.com/cloud-storage/pricing> (accessed 8 Dec 2026).
  * Used for the X1 storage cost check ($6.95 per TB per month).

## 3. Generative AI Tools

* **Anthropic** (2026). *Claude* (Model: **Sonnet 5.5**, Effort/Level: **Medium**) [Large language model]. Available at: <https://claude.ai>
  * Accessed on 30 Nov 2026, 4 Dec 2026 and 8 Dec 2026.
  * **Usage:** Generation and structuring of the quantitative data and estimates for controls X1 and X2 (recovery time reduction from 10 to 4 days, frequency reduction factor of 0.90 for X2, implementation and annual operating costs, annual savings, and 5-year NPV calculations at an 8% discount rate).
  * **Verification:** All SLE, ALE, net cash flow and 5-year NPV (8%) formulas and figures recalculated and verified against the brief's D1 data and the Excel workbook (Controls sheet); ISO/IEC 27002:2022, ISO/IEC 27001:2022 and Verizon DBIR 2025 sources confirmed; all assumptions reviewed and owned by the author.

## 4. Case Study Context (IberoPrint3D)

* **IberoPrint3D Case Scenario (Scenario D1 — Ransomware):** Internal case parameters provided in the project documentation (direct loss of €17,000, daily loss of €1,487.50, average production of 85 units/day, baseline downtime of 10 days, baseline SLE of €31,875, baseline ALE of €6,375, budget of €25,000 per recommendation for profile G06, and the candidate controls C1–C8 from the brief's catalogue, Section 6).
