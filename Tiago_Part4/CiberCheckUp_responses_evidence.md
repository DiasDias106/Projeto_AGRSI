# Appendix: Initial CiberCheckUp responses, evidence and assumptions

Draft for the "CiberCheckUp evidence" appendix (brief §4: "Initial responses and actual results, plus the evidence/assumptions used"). Checked against the full brief on 3 Dec 2026.

## How the tool was answered

- The tool was answered **once**, for the company's **initial** state. None of the controls C1–C8, X1 or X2 is assumed. The group's own risk register is not counted as a company practice.
- **Source.** Unless noted, every answer uses brief §2, p. 2: the architecture text, the architecture diagram, and the table "Initial practice and evidence". Other pages are cited when used.
- **Options.** The tool offers three options for each question (1, 2, 3), plus blank, which the tool defines as "not applicable".
- **Basis codes** used in the tables:
  - **S (stated):** the brief states the practice directly.
  - **I (inferred):** the brief does not describe the practice. We chose the lowest option because it is the only one consistent with the stated facts. The assumption is written in the row.
  - **B-ND (blank, not described):** the brief gives no evidence for any option. Choosing an option would invent a capability (brief §4).
  - **B-NF (blank, no option fits):** the brief describes the practice, but even the lowest option claims more than the company has.
- **Meaning of blank.** In this assessment, blank means "no evidence in the case", not "not applicable". This matters when reading the tool's result. If the tool calculates a level only from the answered questions, the blanks may make some levels look higher than the evidence supports.
- **Tool version and date:** _to fill in from the result (Tiago)._

---

## 1. Identificar (20 questions)

| Q | Topic | Answer | Basis | Evidence or justification |
|---|---|---|---|---|
| 1 | Devices, networks and systems inventoried | 1 | S | "Asset inventories have gaps in owners, criticality and dependencies." Inventories exist but are incomplete. No asset tool is mentioned. |
| 2 | Software inventoried | 1 | I | The same sentence covers "asset inventories" in general. We assume software is in those inventories, with the same gaps. |
| 3 | Networks and data flows mapped | 1 | S | The diagram shows the zones (DMZ, internal segmented network, isolated guest network) and "selected service flows". No IP-level record is described. |
| 4 | External systems identified | 1 | S | The diagram names the customers, the modelling partner (VPN/SMB), the payment provider and the carriers. There are no complete identification data and no automatic mapping. |
| 5 | Assets classified | 1 | S | "Confidential projects can be flagged, without a complete classification policy." Criticality has gaps. |
| 6 | Supply chain identified | 1 | I | "Supplier confidentiality clauses exist", so the suppliers are known by contract. Section 5 (p. 4, O1) names one consumables supplier. We assume a basic supplier record exists. No supplier policy or audit ("without periodic security assessment"). |
| 7 | Mission, vision and strategy defined | blank | B-ND | The brief says nothing about mission, vision, values or strategic objectives. |
| 8 | Critical assets identified | 1 | S | Inventories have gaps in criticality and dependencies. Critical assets are recorded only partly. |
| 9 | Resilience requirements defined | 1 | I | "There is no formal continuity plan", which excludes options 2 and 3. UPS for servers and network and a cooled technical room show some minimum infrastructure requirements. We assume they are documented informally. |
| 10 | Security policy defined and communicated | 1 | S | "A basic security policy is approved, with no scheduled review." Staff get onboarding guidance (communication), but there is no recurring training (option 2) and no review (option 3). |
| 11 | Legal and regulatory requirements | blank | B-ND | The brief does not mention laws or regulations. The retention periods and the review of deletion requests are business rules, not evidence of legal knowledge. |
| 12 | Vulnerabilities identified | 1 | S | "Updates have no deadlines by criticality." The portal has a known CVSS 9.8 flaw (§6, p. 6). Detection exists, but there is no formal treatment process. |
| 13 | Threat information shared with interest groups | blank | B-ND | The brief says nothing about contacts or information sharing with external groups. |
| 14 | Threats identified and classified | 1 | I | "Risk management is ad hoc." We assume at most a generic list of threats exists. The six supplied risks are inputs to our assessment, not a company practice. |
| 15 | Risk management based on threats, vulnerabilities, probability and impact | blank | B-NF | "Risk management is ad hoc." The lowest option already needs a documented risk method, which the company does not have. |
| 16 | Risk management process defined | 1 | S | "Risk management is ad hoc." This matches option 1: strategies "not defined or not consistent". |
| 17 | Risk treatment strategy defined | 1 | S | Risk management is ad hoc, so treatment is decided case by case. The acceptance scales in §7 (p. 7) are rules for this exercise, not company practice. |
| 18 | Supply-chain risk managed | 1 | S | Suppliers are known (Q6), but there is no supplier security assessment, so no risk management is applied to them. |
| 19 | Supplier contracts follow supply-chain risk plan | 2 | S | "Supplier confidentiality clauses exist": security is in the contracts (option 2). Option 3 is excluded ("without periodic security assessment"). A formal contracting process (option 1) is not described. |
| 20 | Disaster plan exercised with suppliers | 1 | S | The critical suppliers are known (consumables, payment provider, modelling partner). There is no continuity plan and the response procedure is untested, which excludes options 2 and 3. |

## 2. Proteger (30 questions)

| Q   | Topic                                      | Answer | Basis | Evidence or justification                                                                                                                                                                                                                                                                                |
| --- | ------------------------------------------ | ------ | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1   | Identity lifecycle defined                 | 1      | I     | "Access reviews and offboarding depend on manual requests." There is no access policy or procedure (option 2). We assume new access is granted by copying past patterns, as option 1 says.                                                                                                               |
| 2   | Physical access controls                   | 1      | S     | "Cards restrict physical access and visitors are escorted." The brief describes no integration with identity management and no regular review.                                                                                                                                                           |
| 3   | Remote access managed                      | 2      | I     | The partner uses "individual VPN accounts", so remote access is controlled and option 1 does not fit. ID01 provides identities; we assume the VPN uses them (central and integrated). Option 3 is excluded: "no MFA".                                                                                    |
| 4   | Least privilege and segregation of duties  | 1      | S     | "Individual accounts." This matches option 1. Project-level authorization "has not been systematically tested".                                                                                                                                                                                          |
| 5   | Network integrity protected                | 1      | S     | "Segmentation limits communication between servers, production, staff and guests." The diagram shows a DMZ and an isolated guest network. The brief does not say whether changes are approved (2) or reviewed (3).                                                                                       |
| 6   | Staff security training                    | 1      | S     | "Staff receive onboarding guidance but no recurring security training." The onboarding guidance counts as an awareness action. There is no mandatory training plan.                                                                                                                                      |
| 7   | Privileged users understand their roles    | blank  | B-ND  | The brief names two IT staff and an IT lead, but says nothing about how privileged users learn their duties.                                                                                                                                                                                             |
| 8   | Top management roles                       | 1      | I     | "The IT lead coordinates security and reports to management", and management approved the policy. The roles of management are not recorded, so we assume they are informal.                                                                                                                              |
| 9   | Stored data protected                      | 1      | I     | "Approved versions should be protected." Confidential projects can be flagged and retention periods are fixed. We read these as basic protection rules. There is no classification (option 2).                                                                                                           |
| 10  | Data in transit protected                  | 1      | S     | "External portal access uses HTTPS"; the partner uses VPN. These are common encryption controls. No policy is described.                                                                                                                                                                                 |
| 11  | Assets managed during removal and transfer | blank  | B-ND  | The brief does not describe removable media or physical data transfer.                                                                                                                                                                                                                                   |
| 12  | Capacity for availability                  | 1      | S     | "Alerts are basic, without central monitoring"; "One Internet connection". This matches option 1: no formal process.                                                                                                                                                                                     |
| 13  | Exfiltration protection                    | blank  | B-NF  | No protection against data exfiltration is described, and risk D2 (copying of confidential projects) shows the gap. All three options claim an existing protection.                                                                                                                                      |
| 14  | Integrity verification                     | 1      | I     | "Approved versions should be protected, but project-level authorisation has not been systematically tested." We read this as non-systematic integrity checking.                                                                                                                                          |
| 15  | Secure baseline configuration              | 1      | I     | No baseline is described, and updates have no deadlines. We assume security settings are informal.                                                                                                                                                                                                       |
| 16  | Secure software development                | blank  | B-NF  | WEB01/APP01 run "a custom Linux application". The portal has a CVSS 9.8 remote code execution flaw (§6, p. 6), and authorization was not tested. Who develops the application and with what requirements is not described. Option 1 already claims minimum security requirements.                        |
| 17  | Change management                          | blank  | B-ND  | The brief does not describe change management.                                                                                                                                                                                                                                                           |
| 18  | Backups made, kept and tested              | 1      | S     | "Daily online backups at the same site." Option 3 is excluded: "No external, offline or immutable copy. Last restore test: 18 months ago." No formal backup rules (option 2) are described.                                                                                                              |
| 19  | Data destroyed per policy                  | 1      | S     | "Deletion requests are reviewed individually." Retention periods are fixed (90 or 30 days), but no destruction procedure is documented.                                                                                                                                                                  |
| 20  | Protection processes improved              | 1      | S     | The policy has "no scheduled review" and risk management is ad hoc.                                                                                                                                                                                                                                      |
| 21  | Response and recovery plans tested         | 1      | S     | The response procedure is "untested" and there is no continuity plan. The only exercise is the restore test 18 months ago, which is non-systematic.                                                                                                                                                      |
| 22  | Security in HR processes                   | 1      | I     | The company has 12 employees with individual accounts and onboarding guidance (§2), so staff are recorded. No hiring rules are described.                                                                                                                                                                |
| 23  | Vulnerabilities managed                    | blank  | B-NF  | "Updates have no deadlines by criticality" and the CVSS 9.8 flaw is open (§6, p. 6). The lowest option already needs a vulnerability assessment plan.                                                                                                                                                    |
| 24  | Maintenance planned and recorded           | blank  | B-ND  | The brief does not describe maintenance of assets.                                                                                                                                                                                                                                                       |
| 25  | Remote maintenance controlled              | blank  | B-ND  | The brief does not describe remote maintenance. The partner VPN is for editing files, not for maintenance.                                                                                                                                                                                               |
| 26  | Audit logs                                 | 1      | S     | The response procedure asks staff to "preserve logs". "Alerts are basic, without central monitoring." Logs exist with no formal management.                                                                                                                                                              |
| 27  | Removable media protected                  | blank  | B-ND  | The brief does not describe removable media (same reason as Q11).                                                                                                                                                                                                                                        |
| 28  | Systems run only needed services           | blank  | B-ND  | The brief does not describe system hardening.                                                                                                                                                                                                                                                            |
| 29  | Communication networks protected           | 2      | S     | "Segmentation limits communication between servers, production, staff and guests. Guests have Internet access only." The diagram shows a DMZ. This matches option 2: zones segmented by purpose. No regular review (option 3). The same fact gives 1 in Q5 because Q5's option 2 needs approved changes. |
| 30  | Resilience mechanisms                      | 1      | S     | UPS covers servers and network, not printers; "One Internet connection"; "No generator"; backups at the same site. Resilience is partial and not systematic.                                                                                                                                             |

## 3. Detetar (13 questions)

| Q | Topic | Answer | Basis | Evidence or justification |
|---|---|---|---|---|
| 1 | Events analysed for targets and methods | 1 | S | "Alerts are basic, without central monitoring"; the response procedure is "untested". Analysis is ad hoc. |
| 2 | Events collected and correlated centrally | blank | B-NF | Option 1 needs a central log system. The brief says the opposite: "without central monitoring". |
| 3 | Event impact classified | 1 | I | Management is informed "when material", which implies a judgement of perceived impact. No formal event process. |
| 4 | Networks and systems monitored | 1 | S | "Alerts are basic, without central monitoring or continuous coverage." There is no behaviour monitoring (EDR is only a candidate control, C1). |
| 5 | Physical environment monitored | 1 | I | Cards restrict access and visitors are escorted. There is no intrusion detection or CCTV (these are control C4). We assume physical incidents are recorded ad hoc. |
| 6 | Staff activity monitored | blank | B-ND | The brief does not describe staff monitoring. |
| 7 | Malicious code detected | 1 | I | No antivirus or EDR is described; EDR is a candidate (C1) and ransomware is risk D1. We assume detection is reactive. |
| 8 | Unauthorized mobile apps detected | blank | B-ND | The brief does not describe company mobile devices. |
| 9 | Service-provider activity monitored | 1 | I | The partner has individual VPN accounts, so its activity can be attributed. With basic alerts and no central monitoring, any detection is manual. **Weakest answered item:** the brief does not say the partner is monitored. |
| 10 | Vulnerabilities detected automatically | 1 | I | The CVSS 9.8 flaw is known (§6, p. 6), so some one-off search happens. Updates have no deadlines. |
| 11 | Detection roles defined | 2 | S | "The IT lead coordinates security"; staff "report incidents to IT". The people who handle events are identified. No established detection process (option 3). |
| 12 | Detection processes tested | 1 | I | The response procedure is "untested". Option 1 says detection is "measured ad hoc", but no measurement is described. **See the check notes below.** |
| 13 | Detections communicated | 1 | S | Staff report to IT and management is informed "when material". Reporting is informal. |

## 4. Responder (13 questions)

Main source: "A generic, untested procedure asks staff to report incidents to IT, preserve logs, isolate affected systems and inform management when material."

| Q | Topic | Answer | Basis | Evidence or justification |
|---|---|---|---|---|
| 1 | Response plans executed | 1 | S | Generic, untested procedure. It mentions isolation and escalation but is not systematic (option 2). |
| 2 | Staff know response duties | 1 | S | Staff know to report to IT. No playbooks; onboarding guidance only. |
| 3 | Reporting criteria | 1 | S | The only criterion is "when material". The reporting channel (IT) is known informally. |
| 4 | Information shared per response plan | blank | B-ND | There is no response or communication plan, and the brief does not say if stakeholders are recorded. |
| 5 | Coordination with stakeholders | 1 | I | No response plan, so we assume communication is ad hoc. |
| 6 | Voluntary sharing with external parties | blank | B-ND | The brief does not describe external information sharing (same reason as Identificar Q13). |
| 7 | Detection notifications investigated | 1 | I | Incidents are reported to IT and logs are preserved. We assume the record is unstructured. |
| 8 | Incident impact assessed | 1 | S | Management is informed "when material": informal impact judgement. |
| 9 | Forensic analysis | 1 | I | "Preserve logs" keeps evidence, but there is no procedure or chain of custody. |
| 10 | Process to receive and handle vulnerabilities | blank | B-ND | The brief describes no channel to receive vulnerability reports. |
| 11 | Incidents contained | 1 | S | "Isolate affected systems", in an untested procedure. |
| 12 | Incidents mitigated | 1 | S | Treatment is reactive; the procedure is generic. |
| 13 | Vulnerabilities mitigated or accepted | 1 | I | Risk management is ad hoc and there is no register of accepted risks. The CVSS 9.8 flaw is open. |

## 5. Recuperar (3 questions)

| Q | Topic | Answer | Basis | Evidence or justification |
|---|---|---|---|---|
| 1 | Recovery plan followed | 1 | S | Daily online backups at the same site; no offline copy; last restore test 18 months ago; "no formal continuity plan". Only two IT staff, so no dedicated team. |
| 2 | Communication plan | 1 | S | Management is informed "when material"; no plan. Communication is reactive. |
| 3 | Recovery activities communicated | 1 | S | Same evidence as Q2. |

---

## Summary of blank answers (20)

| Function | Questions | Reason |
|---|---|---|
| Identificar | 7, 11, 13 | Not described (mission and strategy, legal requirements, threat sharing). |
| Identificar | 15 | No option fits: risk management is ad hoc, but option 1 needs a documented method. |
| Proteger | 7, 11, 17, 24, 25, 27, 28 | Not described (privileged-user duties, removable media x2, change management, maintenance, remote maintenance, hardening). |
| Proteger | 13, 16, 23 | No option fits: no exfiltration protection, no described development requirements, no vulnerability plan. |
| Detetar | 6, 8 | Not described (staff monitoring, mobile devices). |
| Detetar | 2 | No option fits: option 1 needs central log collection, which the brief denies. |
| Responder | 4, 6, 10 | Not described (stakeholder record, external sharing, vulnerability intake). |

## Summary of inferred answers (not described, value chosen)

Identificar 2, 6, 9, 14; Proteger 1, 3, 8, 9, 14, 15, 22; Detetar 3, 5, 7, 9, 10, 12; Responder 5, 7, 9, 13 (21 answers). Each one takes the lowest option that the stated facts allow, except Proteger 3 (option 2, because the VPN shows that remote access is controlled). The assumption is in each row.

## Check notes (3 Dec 2026)

- All 79 answers were compared with the full brief, including the architecture diagram on p. 2. **No answer contradicts the brief.**
- The diagram adds evidence that was not used before: a DMZ for WEB01, an isolated guest network and a BACK01 backup server. It supports Identificar 3 and Proteger 5, 18 and 29.
- **Detetar 12 should be blank.** Option 1 says detection is "measured ad hoc", but the brief describes no measurement or test of detection. Choosing 1 credits a practice that is not in the case. This is the same reasoning as Proteger 24.
- **Detetar 9 is the weakest of the answered items.** Keeping 1 can be defended (partner accounts are individual and alerts exist), but the brief does not say the partner is monitored.
