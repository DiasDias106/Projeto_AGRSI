# Appendix D. Control-to-capability matrix: specific aspects and mechanism

This table adds to Table 5.1 the topic of each question, the specific aspects each control can influence and its mechanism.

| Control | Questions it can move (topic) | Specific aspects | Mechanism |
|---|---|---|---|
| **C1** EDR | Detetar Q4 (anomalous behaviour), Q7 (malicious code); Responder Q11 (containment) | Endpoint detection and monitoring; containment of malware | Detects and blocks attacker behaviour after entry, which prevents generalised encryption in 60% of D1 cases |
| **C2** Project authorisation and access reviews | Proteger Q1 (access lifecycle), Q4 (least privilege, periodic review) | Access by project; separation of customers; access review | Enforces access by project in the application and file service, and reviews permissions |
| **C3** Fire detection and suppression | Proteger Q30 (resilience); no Recuperar question moves | Physical protection of the production site and the technical room | Detects and suppresses fire early, so the destructive F1 scenario is 60% less frequent |
| **C4** Intrusion detection and CCTV | Detetar Q5 (physical monitoring); Proteger Q2 (physical access) | Monitoring of physical access; detection of intrusion | Detects intrusion early, so one printer is stolen instead of five |
| **C5** Second supplier and safety stock | Identificar Q18 (supply-chain risk managed, partly); Proteger Q30 (resilience) | Supply-chain dependency; operational resilience | 30 days of stock and a second supplier keep production running in O1 |
| **C6** Generator | Proteger Q30 (resilience), Q12 (availability, partly) | Power resilience; continuity of essential systems | Keeps 50% of production for 24 h during a power cut (O2 loss falls to 1.5 days) |
| **C7** MFA (remote and privileged) | Proteger Q3 (remote access; option 3 names two-factor access) | Strong authentication for remote and privileged accounts | Blocks 80% of the stolen-credential paths into D1 (D1 frequency × 0.60) |
| **C8** Central patch management | Identificar Q12 (vulnerabilities), Q1–Q2 (inventories, partly); Proteger Q15 (baseline), Q23 (vulnerability plan); Detetar Q10 (scans) | Patch process; deadlines by criticality; asset visibility for patching | Blocks 80% of the patchable-vulnerability paths into D1 (D1 frequency × 0.80) |
| **X1** Off-site immutable backup | Proteger Q18 (backups), Q21 (plans tested; restore tests only), Q30 (resilience); Recuperar Q1 (recovery plan) | Separate backup copy; tested restore; recovery of data after D1 or F1 | Daily copy of ID01 and FS01, off-domain and off-site, that ransomware cannot encrypt; recovery in 4 days, not 10 (impact only) |
| **X2** Annual supplier security review | Identificar Q18 (supply-chain risk), Q19 (supplier contracts), Q6 (supply chain, partly); Detetar Q9 (provider activity, partly); Proteger Q1, Q4 (partner accounts only) | Supplier security assessment; review of the partner's VPN and SMB access | A yearly checklist review finds and closes partner weaknesses: 40% of the remaining D1 paths (D1 frequency × 0.90) |
