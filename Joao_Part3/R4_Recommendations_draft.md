# R4. Recommendations A, B and C

## 4.1 Method and decision rule

Each recommendation is a separate option with the full G06 budget of €25,000: the three are alternatives, not a package. Following ISO/IEC 27005:2022, we choose a treatment option (modify, share, avoid or retain), select a control on feasibility and cost-benefit, and check the residual risk against the acceptance criteria.

We use a few indicators from the brief's formula table (formulas and cells in Appendix B): ALE reduction; **ACS**, the annualised cost of the safeguard (annual cost + initial cost / 3.9927); **CBA** per year = ALE before − ALE after − ACS; **NPV** over 5 years at 8%; **ROSI** = CBA / ACS; and **IRR**, compared with the 8% hurdle rate and defined only when the yearly net cash flow is positive. With our ACS, CBA, NPV and ROSI always have the same sign. The "annual net cash flow" of Section 3 (€685 for X1) is the yearly flow used in the NPV; the CBA also spreads the initial cost, so for X1 it is €309.32. Both give the same NPV.

**Decision rule** (the same for A, B and C): (1) initial plus first annual cost within €25,000 (all candidates pass); (2) prefer a control that takes the risk out of the High band or lowers its score, because a High risk "requires further treatment or escalation"; (3) then NPV, with ROSI as a check; (4) then certainty: an effect supplied by the brief is more certain than a group assumption; (5) side effects and feasibility decide what is left.

## 4.2 Recommendation A: D1 ransomware (highest initial ALE)

D1 has the highest ALE of the supplied risks (€6,375/yr; SLE €31,875; ARO 0.20; score 3 × 4 = 12, High). C1, C7, C8 and X2 reduce its likelihood; X1 reduces its impact.

| Control | Effect on D1 | Year-1 cost | ALE after | CBA/yr | NPV 5 yr | ROSI | IRR | Residual score |
|---|---|---|---|---|---|---|---|---|
| C1 EDR | ARO × 0.40 → 0.08 | €10,000 | €2,550.00 | -€3,176.83 | -€12,684.14 | -45.4% | n/a | 2 × 4 = 8 Moderate |
| C7 MFA | ARO × 0.60 → 0.12 | €4,200 | €3,825.00 | €598.63 | €2,390.16 | 30.7% | 34.9% | 3 × 4 = 12 High |
| C8 Patch management | ARO × 0.80 → 0.16 | €2,900 | €5,100.00 | -€125.91 | -€502.73 | -9.0% | -2.1% | 3 × 4 = 12 High |
| **X1 Off-site immutable backup** | **Recovery 10 → 4 days, SLE €22,950** | **€2,600** | **€4,590.00** | **€309.32** | **€1,235.01** | **21.0%** | **35.8%** | **3 × 3 = 9 Moderate** |
| X2 Supplier review | ARO × 0.90 → 0.18 | €1,000 | €5,737.50 | €12.27 | €49.00 | 2.0% | 11.7% | 3 × 4 = 12 High |

**Choice: X1.** Only C1 and X1 take D1 out of High. C1 loses €12,684 in NPV terms because its annual cost (€6,000) is larger than the loss it removes (€3,825/yr). X1 has a positive NPV (€1,235), a ROSI of 21% and an IRR of 35.8%, well above the 8% hurdle rate, and uses only 10% of the budget. Its annualised cost (€1,476) is also below the Gordon-Loeb reference of 37% of the D1 ALE (€2,359). It treats the weakness that Section 2 found makes D1 worse (online, same-site, untested backups), and it works whatever the entry route, because it acts after the attack.

**Main alternative: C7.** C7 has the best NPV (€2,390) and ROSI (30.7%), and its effect is supplied by the brief, so it is more certain than X1. But its residual ARO of 0.12 is just above the 0.10 limit of level 2, so D1 stays High. C7 is a defensible choice only if D1 is then escalated. **Tie:** C7, C8 and X2 all leave a score of 12; the NPV breaks the tie in favour of C7.

**Residual risk and acceptance.** Frequency 0.20 (unchanged), loss €22,950, ALE €4,590/yr, score 3 × 3 = 9, Moderate. The general manager can accept it with justification: the score leaves High, the impact falls one level and the remaining entry routes are known. **Uncertainty:** the 4-day recovery is a group assumption (J-05), in effect a recovery time objective that must be tested. The impact stays at level 3 if recovery takes up to 8.7 days, but the NPV stays positive only up to 5.0 days, so the risk result is robust and the financial result depends on the restore tests.

**Feasibility and other effects.** X1 is within reach of the two IT staff; management approves the retention period. The restore depends on the single Internet link (F3), so the tests must measure the real restore time. X1 also keeps a copy of the data after a fire (F1), without changing the modelled F1 loss, but it does not lower the frequency of D1 or stop data theft before encryption.

**CVSS note.** The portal flaw (CVSS v3.1 9.8, `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`) measures **technical severity** (exploitable over the network, with low complexity, no privileges or user action, and high impact on confidentiality, integrity and availability), not **exposure** (WEB01 is in the DMZ, with segmentation limiting its flows to APP01) or **business loss** (the D1 SLE). "Critical" in CVSS is not "Critical" in our matrix: D1 is High. The flaw belongs to the patchable share of D1 (C8); X1 does not close it, so it should be fixed as normal operation.

## 4.3 Recommendation B: F1 destructive fire (highest initial SLE)

F1 has the highest SLE (€257,875, more than ten times the budget), but a frequency of 0.005 and a score of only 1 × 5 = 5. C3 is the only candidate that changes the modelled F1 loss, so we explain its limits instead of inventing a comparison.

| Control | Effect on F1 | Year-1 cost | ALE after | CBA/yr | NPV 5 yr | ROSI | Residual score |
|---|---|---|---|---|---|---|---|
| **C3 Fire detection and suppression** | **ARO × 0.40 → 0.002; SLE unchanged** | **€19,200** | **€515.75** | **-€4,934.59** | **-€19,702.39** | **-86.5%** | **1 × 5 = 5 Moderate** |

**Choice: C3, as a conditional recommendation.** C3 removes only €773.63/yr of expected loss but costs €18,000 at the start and €1,200/yr; its yearly net cash flow is negative (−€426.38), so the IRR is not defined. We still put it forward for three reasons: (1) F1 threatens staff safety, a material non-financial consequence; (2) the ALE hides the size of one event: a single fire costs €257,875 and stops production for 90 days, which may end a 12-person company, and a risk-averse organisation prefers the option with the lower maximum loss (by expected loss alone C3 is not justified: its annualised cost of €5,708 is far above the Gordon-Loeb reference of €477); (3) it has clear conditions: C3 breaks even if the real F1 frequency is 0.037/yr (7.4 times the supplied value), or if an extra benefit of about €4,935/yr appears, such as an insurance discount or a landlord requirement.

**Residual risk and acceptance.** Frequency 0.002, loss €257,875 (a fire that still spreads keeps its full loss), ALE €515.75/yr, score 1 × 5 = 5, Moderate; the score does not change because the likelihood was already at level 1. Because of the size of the loss, the general manager must decide explicitly, not by the score alone. **Alternatives and feasibility.** No other candidate changes the modelled F1 loss: X1 helps reopening, but not the 90 days needed to replace the printers. Insurance (risk sharing) is the usual option for such risks, but it is not a candidate and we have no premium data, so we only record it. C3 uses 77% of the budget, the landlord must approve the works, and yearly maintenance is in the €1,200.

## 4.4 Recommendation C: D3 approved-file tampering

**Why D3.** The three new risks tie at score 6. D3 has the highest ALE (€1,543.75 against €566.25 for F3 and €448.13 for O3), it is the only one with a material non-financial consequence (wrong functional parts can reach business customers), and it is the only one where candidate controls apply. No candidate addresses a second Internet link (F3) or an alternative carrier (O3), so F3 and O3 stay with justified acceptance.

**Applicability.** Instead of copying percentages, we split D3 into three paths (group assumptions J-08 to J-10): stolen partner credentials (30%), writes outside the assigned project (40%) and changes inside the assigned project after approval (30%). C2 enforces project-level access, so its 80% effect applies only to the second path (J-11). C7 adds MFA to remote access, including the partner VPN, so its 80% applies only to the first path (J-12). C1, C8 and X1 do not stop a wrong file from being printed, and the effect of X2 on D3 cannot be estimated, so we do not quantify it.

| Control | Effect on D3 | Year-1 cost | ALE after | CBA/yr | NPV 5 yr | ROSI | Residual score |
|---|---|---|---|---|---|---|---|
| **C2 Project authorisation and access reviews** | **ARO × 0.68 → 0.17** | **€5,200** | **€1,049.75** | **-€1,707.83** | **-€6,818.85** | **-77.6%** | **3 × 2 = 6 Moderate** |
| C7 MFA | ARO × 0.76 → 0.19 | €4,200 | €1,173.25 | -€1,580.87 | -€6,311.95 | -81.0% | 3 × 2 = 6 Moderate |

**Choice: C2.** Both controls have a negative NPV on D3 alone (so no IRR) and both leave the score at 6. **Tie:** C2 removes more D3 risk (32% against 24% of the frequency) and treats the root condition that D3 shares with D2, untested project-level authorisation. The €507 NPV difference in favour of C7 is small compared with the uncertainty in the path shares. On D3 alone, C2 would pay off only if D3 happened 1.11 times a year, which is not plausible. Its value is the protection of business customers and a side effect on D2, which is High and has low tolerance: as a side effect only, C2 lowers the D2 ALE from €5,250 to €1,050, and its NPV becomes €9,950.53 (C7 with its D1 side effect: €3,869.46). Neither A nor B treats D2.

**Residual risk and acceptance.** Frequency 0.17, loss €6,175, ALE €1,049.75/yr, score 3 × 2 = 6, Moderate: justified acceptance by the risk owners (IT lead and preparation/quality lead), with the general manager informed because of the non-financial flag. **Untreated concern:** changes inside the assigned project after approval (30%) stay open; they need a lock or integrity check of the approved version, which no candidate provides. **Feasibility:** C2 needs changes to WEB01/APP01 and to the SMB permissions on FS01, separation tests, a review owner scheduled within the two-person IT team, and the partner's acceptance of narrower access.

## 4.5 Summary and ties

| Rec | Risk | Control | Year-1 cost | ALE before → after | NPV 5 yr | ROSI | Score before → after | Decision |
|---|---|---|---|---|---|---|---|---|
| A | D1 | X1 | €2,600 | €6,375.00 → €4,590.00 | €1,235.01 | 21.0% | 12 High → 9 Moderate | Justified acceptance |
| B | F1 | C3 | €19,200 | €1,289.38 → €515.75 | -€19,702.39 | -86.5% | 5 → 5 Moderate | Conditional; explicit management decision |
| C | D3 | C2 | €5,200 | €1,543.75 → €1,049.75 | -€6,818.85 | -77.6% | 6 → 6 Moderate | Justified acceptance; D2 side effect |

A and B share no risk or control; C7 appears in A and C, but on different risks, so the calculations differ. The three ties (sections 4.2 and 4.4) are broken by NPV, by ALE and the non-financial flag, and by D3 risk reduction and the root cause shared with D2.
