# R4. Recommendations A, B and C

## 4.1 Method and decision rule

Each recommendation is a separate option with the full G06 budget of €25,000. They are three alternatives, not a package. Following ISO/IEC 27005:2022, risk treatment means choosing a treatment option (**modify** the risk by reducing its likelihood or its impact, **share** it, **avoid** it, or **retain** it), selecting a control based on feasibility and cost-benefit, and then checking the residual risk against the risk acceptance criteria. Retaining a risk is valid only after feasibility and cost-benefit analysis, and needs a management decision.

We use a small set of indicators from the brief's formula table. Each one answers a different question:

- **ALE reduction**: how much expected loss per year the control removes.
- **ACS** (annualised cost of the safeguard) = annual cost + initial cost / 3.9927. This is the equivalent annual cost: the initial cost spread over the 5 years at 8%.
- **CBA per year** = ALE before - ALE after - ACS. A control is economically justified if CBA > 0.
- **NPV** over 5 years at 8% = -initial cost + (ALE reduction - annual cost) × 3.9927. It adds the time value of money. With our ACS, NPV = CBA × 3.9927, so CBA and NPV always have the same sign.
- **ROSI** = (ALE before - ALE after - ACS) / ACS. Same sign as CBA and NPV, so the indicators never contradict each other.
- **IRR**: the discount rate at which the NPV is zero. We compare it with our 8% rate (the hurdle rate). It is only defined when the yearly net cash flow is positive.
- **Residual risk**: frequency, SLE, ALE and score after the control, with the brief's scales.

The workbook uses the exact annuity factor (3.99271). The difference from the rounded 3.9927 is below €0.10. Note on terms: the "annual net benefit" in Section 3 (for X1, €1,785 - €1,100 = €685) is the yearly net cash flow used in the NPV. Our CBA also spreads the initial cost (ACS), as in the course (T04), so for X1 it is €309.32. Both lead to the same NPV.

**Decision rule** (the same for A, B and C):

1. Initial cost + first annual cost must be at most €25,000. All candidates pass.
2. Effect on the risk criteria: prefer a control that takes the risk out of the High band or lowers its score.
3. Then the financial result: NPV first, ROSI as a check.
4. Then certainty: an effect supplied by the brief is more certain than a group assumption.
5. Side effects on other risks and feasibility decide what is left.

We put the risk criteria before the NPV because the brief says a High risk "requires further treatment or escalation", and because the assessment rewards justified decisions, not only the highest return.

## 4.2 Recommendation A: D1 ransomware (highest initial ALE)

D1 has the highest ALE of the supplied risks (€6,375/yr; SLE €31,875; ARO 0.20; score 3 × 4 = 12, High). Five candidates address it, all as risk modification. C1, C7, C8 and X2 reduce the **likelihood** (defense: they try to stop the attack). X1 reduces the **impact** (mitigation: it acts after the incident).

| Control | Effect on D1 | Year-1 cost | ALE after | CBA/yr | NPV 5 yr | ROSI | IRR | Residual score |
|---|---|---|---|---|---|---|---|---|
| C1 EDR | ARO × 0.40 > 0.08 | €10,000 | €2,550.00 | -€3,176.83 | -€12,684.14 | -45.4% | n/a | 2 × 4 = 8 Moderate |
| C7 MFA | ARO × 0.60 > 0.12 | €4,200 | €3,825.00 | €598.63 | €2,390.16 | 30.7% | 34.9% | 3 × 4 = 12 High |
| C8 Patch management | ARO × 0.80 > 0.16 | €2,900 | €5,100.00 | -€125.91 | -€502.73 | -9.0% | -2.1% | 3 × 4 = 12 High |
| **X1 Off-site immutable backup** | **Recovery 10 > 4 days, SLE €22,950** | **€2,600** | **€4,590.00** | **€309.32** | **€1,235.01** | **21.0%** | **35.8%** | **3 × 3 = 9 Moderate** |
| X2 Supplier review | ARO × 0.90 > 0.18 | €1,000 | €5,737.50 | €12.27 | €49.00 | 2.0% | 11.7% | 3 × 4 = 12 High |

**Choice: X1.** Only two controls take D1 out of High: C1 and X1. C1 loses €12,684 in NPV terms because its annual cost (€6,000) is larger than the loss it removes (€3,825/yr). X1 has a positive NPV (€1,235), a ROSI of 21% and an IRR of 35.8% (well above the 8% hurdle rate), and uses only 10% of the budget. Its annualised cost (€1,476) is also below the Gordon-Loeb benchmark of 37% of the D1 ALE (€2,359), used here only as a reference. X1 also treats the weakness that Part 1 found makes D1 worse: backups are online, on the same site and not tested for 18 months. It works whatever the entry route (stolen credentials, patchable flaw or partner route), because it acts after the attack.

**Main alternative: C7.** C7 has the best NPV (€2,390) and ROSI (30.7%), and its effect is supplied by the brief, so it is more certain than X1. Its IRR (34.9%) is close to that of X1 (35.8%): the two are financially similar, C7 is just larger. But it leaves D1 High: the residual ARO is 0.12, just above the 0.10 limit of level 2. If management prefers a supplied effect, C7 is a defensible choice, but D1 must then be escalated. **Tie:** C7, C8 and X2 all leave a score of 12. Our tiebreaker is the NPV, so C7 is the best of the three.

**Residual risk with X1.** Frequency 0.20 (unchanged), loss €22,950, ALE €4,590/yr, score 3 × 3 = 9, Moderate. **Acceptance:** Moderate requires justified acceptance. The general manager (risk owner) can accept it because the score drops from High, the impact falls by one level, and the remaining entry routes are known (see below).

**Uncertainty.** The 4-day recovery is a group assumption (J-05). In continuity terms it is a recovery time objective (RTO), which must be realistic and tested. The impact stays at level 3 if recovery takes up to 8.7 days (17,000 + days × 1,487.50 ≤ 30,000). The NPV stays positive only if recovery takes up to 5.0 days. So the risk result is robust, but the financial result depends on the restore tests.

**Feasibility and conditions.** Technical: off-site storage separated from the domain and separate credentials, within reach of the two IT staff. Organisational: management approves the retention period. Operational: two restore tests per year in an isolated environment (IT lead). The off-site copy depends on the single Internet link (risk F3): the restore tests must measure the real restore time.

**Other effects and untreated concerns.** Fewer customers must resubmit lost projects. X1 also keeps a copy of the data if a fire happens (F1), but it does not change the modelled F1 loss. X1 does not lower the frequency of D1 and does not stop data theft before encryption. The entry routes stay open, including the portal flaw below.

**CVSS note.** The portal flaw (CVSS v3.1 9.8, `AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H`) is one technical route inside D1. Its 9.8 measures **technical severity**: it can be exploited over the network, with low complexity, no privileges and no user action, with high effect on confidentiality, integrity and availability. It does not measure **exposure** (WEB01 is in the DMZ and reachable from the Internet, but segmentation limits the flows to APP01) or **business loss** (that is the D1 SLE of €31,875 and its ALE). "Critical" in CVSS (9.0 to 10.0) is not the same as "Critical" in our risk matrix (score 16 to 25): D1 is High. This route belongs to the patchable share of D1, which C8 addresses. X1 does not close it, so the flaw should be fixed as normal operation in any case.

## 4.3 Recommendation B: F1 destructive fire (highest initial SLE)

F1 has the highest SLE (€257,875, more than ten times the budget), but a very low frequency (0.005) and a score of only 1 × 5 = 5. C3 is the only candidate that changes the modelled F1 loss, so we explain its limits instead of inventing a comparison.

| Control | Effect on F1 | Year-1 cost | ALE after | CBA/yr | NPV 5 yr | ROSI | Residual score |
|---|---|---|---|---|---|---|---|
| **C3 Fire detection and suppression** | **ARO × 0.40 > 0.002; SLE unchanged** | **€19,200** | **€515.75** | **-€4,934.59** | **-€19,702.39** | **-86.5%** | **1 × 5 = 5 Moderate** |

The yearly net cash flow is negative (-€426.38), so the IRR is not defined.

**Choice: C3, as a conditional recommendation.** The financial result is negative: C3 removes only €773.63/yr of expected loss but costs €1,200/yr plus €18,000 at the start. We still put it forward for three concrete reasons:

1. **Safety of people.** Part 1 flags F1 with a material non-financial consequence: staff safety. Early detection and suppression protect people, not only equipment.
2. **The ALE hides the size of one event.** A single fire costs €257,875 and stops production for 90 days. For a 12-person company this may end the business. The ALE is an average: two risks with the same ALE can have very different maximum losses, and a risk-averse organisation prefers the option with the lower maximum loss. By expected loss alone, C3 is not justified: its annualised cost (€5,708) is far above the Gordon-Loeb reference of 37% of the F1 ALE (€477).
3. **Clear conditions.** C3 breaks even if the real F1 frequency is 0.037/yr (7.4 times the supplied value), or if an extra benefit of about €4,935/yr appears, for example an insurance discount or a landlord requirement. We recommend it if management has low tolerance for a business-ending event, or if one of these conditions holds.

**Residual risk.** Frequency 0.002, loss €257,875 (a fire that still destroys the site keeps its full loss), ALE €515.75/yr, score 1 × 5 = 5, Moderate. The score does not change, because the likelihood was already at level 1. **Acceptance:** Moderate requires justified acceptance. Because of the size of the loss, the general manager must decide explicitly, not by the score alone.

**Alternatives.** No other candidate changes the modelled F1 loss. X1 keeps an off-site copy of the data, which helps reopening but not the 90 days needed to replace printers. Risk sharing through insurance (ISO/IEC 27005 "sharing") is the usual option for low-frequency, high-loss risks, but it is not in the candidate list and we have no premium data, so we only record it.

**Feasibility.** Economic: C3 uses 77% of the budget. Political and organisational: the site is rented, so the landlord must approve the works. Operational: the system needs yearly maintenance (included in the €1,200).

## 4.4 Recommendation C: D3 approved-file tampering

**Why D3.** The three new risks tie at score 6 (Moderate). We break the tie with three criteria: D3 has the highest ALE (€1,543.75 vs €566.25 for F3 and €448.13 for O3), it is the only one with a material non-financial consequence (wrong functional parts can reach business customers), and it is the only one where candidate controls apply. No candidate addresses a second Internet link (F3) or an alternative carrier (O3). F3 and O3 stay in the register with justified acceptance.

**Applicability.** The brief asks us to justify effects on new risks instead of copying percentages. We split D3 into three paths (group assumptions J-08 to J-10, from the case facts): stolen partner credentials (30%), writes outside the assigned project (40%), and changes inside the assigned project after approval (30%). C2 enforces project-level access, so it acts on the second path. We reuse its 80% effect only on that path (J-11). C7 is MFA on remote access, including the partner VPN, so it acts on the first path. We reuse its 80% effect only there (J-12). C1, C8 and X1 do not stop a wrong file from being printed. X2 reviews partner access once a year: it overlaps with the periodic review in C2 and its effect on D3 cannot be estimated, so we do not quantify it.

| Control | Effect on D3 | Year-1 cost | ALE after | CBA/yr | NPV 5 yr | ROSI | Residual score |
|---|---|---|---|---|---|---|---|
| **C2 Project authorisation and access reviews** | **ARO × 0.68 > 0.17** | **€5,200** | **€1,049.75** | **-€1,707.83** | **-€6,818.85** | **-77.6%** | **3 × 2 = 6 Moderate** |
| C7 MFA | ARO × 0.76 > 0.19 | €4,200 | €1,173.25 | -€1,580.87 | -€6,311.95 | -81.0% | 3 × 2 = 6 Moderate |

Both have a negative yearly net cash flow on D3 alone, so the IRR is not defined.

**Choice: C2.** Both controls have a negative NPV on D3 alone and both leave the score at 6. **Tie:** we break it in this order: (1) C2 removes more D3 risk (32% vs 24% of the frequency), and (2) C2 treats the root condition that D3 shares with D2: untested project-level authorisation. The NPV difference on D3 alone (€507 in favour of C7) is small compared with the uncertainty in the path shares.

**Why still recommend it with a negative result.** On D3 alone, C2 would pay off only if D3 happened 1.11 times a year, which is not plausible. Its value is (a) the non-financial protection of business customers and (b) a side effect on D2, which is High and where management has low tolerance whatever the score. As a side effect only (not added to the D3 figures above), C2 lowers the D2 ALE from €5,250 to €1,050. With this side effect the NPV of C2 becomes €9,950.53 (C7 with its D1 side effect: €3,869.46). Neither A nor B treats D2, so this matters for management.

**Residual risk.** Frequency 0.17, loss €6,175, ALE €1,049.75/yr, score 3 × 2 = 6, Moderate. **Acceptance:** justified acceptance by the risk owners (IT lead and preparation/quality lead), with the general manager informed because of the non-financial flag. **Untreated concern:** the path "change inside the assigned project after approval" (30%) stays open. It needs a lock or integrity check of the approved version before printing, which is not in the candidate list.

**Feasibility.** Technical: C2 needs changes to the custom application (WEB01/APP01) and to the SMB permissions on FS01, plus tests of separation between customers. Operational: a periodic review owner. The IT team has two people, so the review must be scheduled. Political: the modelling partner must accept narrower access.

## 4.5 Summary and ties

| Rec | Risk | Control | Year-1 cost | ALE before > after | NPV 5 yr | ROSI | Score before > after | Decision |
|---|---|---|---|---|---|---|---|---|
| A | D1 | X1 | €2,600 | €6,375.00 > €4,590.00 | €1,235.01 | 21.0% | 12 High > 9 Moderate | Justified acceptance |
| B | F1 | C3 | €19,200 | €1,289.38 > €515.75 | -€19,702.39 | -86.5% | 5 > 5 Moderate | Conditional; explicit management decision |
| C | D3 | C2 | €5,200 | €1,543.75 > €1,049.75 | -€6,818.85 | -77.6% | 6 > 6 Moderate | Justified acceptance; D2 side effect |

A and B do not share a risk or a control. C7 appears as an alternative in A and in C, but on different risks, so the calculations are different. **Ties found:** (1) residual score 12 for C7, C8 and X2 in A, broken by NPV; (2) initial score 6 for D3, F3 and O3, broken by ALE, non-financial flag and control availability; (3) residual score 6 for C2 and C7 in C, broken by D3 risk reduction and the shared root cause with D2.
