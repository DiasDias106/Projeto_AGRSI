# Appendix B. Calculations for recommendations A, B and C

## 1. Common formulas and financial inputs

| Item | Formula | Value | Cell |
|---|---|---|---|
| SLE | direct loss + production days × daily loss + other loss | per risk | Baseline!E |
| ALE | SLE × ARO | per risk | Baseline!G |
| Residual ARO | ARO before × frequency factor | per option | Options!H |
| ALE reduction | ALE before - ALE after | per option | Options!K |
| Net cash flow per year (years 1-5) | ALE reduction - annual cost | per option | Options!P |
| Annuity factor, 5 years, 8% | (1 - 1.08^-5) / 0.08 | 3.99271 | Inputs!B10 |
| NPV (T06, T07) | -initial + net cash flow × annuity factor | per option | Options!Q |
| ACS = EAC, annualised cost of the safeguard (T04) | annual cost + initial / annuity factor | per option | Options!R |
| CBA (T04, T06) | ALE before - ALE after - ACS (= NPV / annuity factor) | per option | Options!S |
| ROSI (T07) | (ALE before - ALE after - ACS) / ACS | per option | Options!T |
| IRR (T07) | rate where NPV = 0; RATE(5, net cash flow, -initial); compared with the 8% hurdle rate | per option | Options!U |
| Likelihood and impact levels | brief Section 7 scales, upper bound inclusive | | Inputs!A14:C18 |

Timing (brief Section 7): initial cost at t = 0, annual costs and benefits at the end of years 1 to 5. No inflation, tax or residual value. The sheet CashFlows recalculates the NPV of the three recommended controls year by year with the discount factors 1/1.08^t. The difference from the formula above is €0.00.

## 2. Baseline of the selected risks

| Risk | SLE | ARO | ALE | L × I = score |
|---|---|---|---|---|
| D1 | 17,000 + 10 × 1,487.50 = €31,875.00 | 0.20 | €6,375.00 | 3 × 4 = 12 High |
| F1 | 124,000 + 90 × 1,487.50 = €257,875.00 | 0.005 | €1,289.38 | 1 × 5 = 5 Moderate |
| D2 (side effect only) | 5,000 + 10 × 3,000 = €35,000.00 | 0.15 | €5,250.00 | 3 × 4 = 12 High |
| D3 | 1,500 + 2 × 1,487.50 + 170 × 10 = €6,175.00 | 0.25 | €1,543.75 | 3 × 2 = 6 Moderate |

## 3. Recommendation A (D1)

| Control | Calculation | ALE after | Net cash flow/yr | NPV | ACS (EAC) | CBA/yr | ROSI | IRR |
|---|---|---|---|---|---|---|---|---|
| C1 | 0.20 × 0.40 = 0.08; 0.08 × 31,875 | 2,550.00 | 3,825 - 6,000 = -2,175.00 | -4,000 - 2,175 × 3.99271 = -12,684.14 | 6,000 + 4,000 / 3.99271 = 7,001.83 | 3,825 - 7,001.83 = -3,176.83 | -45.4% | n/a |
| C7 | 0.20 × 0.60 = 0.12; 0.12 × 31,875 | 3,825.00 | 2,550 - 1,200 = 1,350.00 | -3,000 + 1,350 × 3.99271 = 2,390.16 | 1,951.37 | 598.63 | 30.7% | 34.9% |
| C8 | 0.20 × 0.80 = 0.16; 0.16 × 31,875 | 5,100.00 | 1,275 - 900 = 375.00 | -2,000 + 375 × 3.99271 = -502.73 | 1,400.91 | -125.91 | -9.0% | -2.1% |
| X1 | SLE = 17,000 + 4 × 1,487.50 = 22,950; 0.20 × 22,950 | 4,590.00 | 1,785 - 1,100 = 685.00 | -1,500 + 685 × 3.99271 = 1,235.01 | 1,475.68 | 309.32 | 21.0% | 35.8% |
| X2 | 0.20 × 0.90 = 0.18; 0.18 × 31,875 | 5,737.50 | 637.50 - 500 = 137.50 | -500 + 137.50 × 3.99271 = 49.00 | 625.23 | 12.27 | 2.0% | 11.7% |

Note on C8: its yearly net cash flow is positive (€375), but it does not pay back the initial €2,000 within 5 years at 8%. With the annualised ACS, CBA, NPV and ROSI all show this (negative). Using only the annual cost in the CBA would have shown a misleading +€375.

Residual levels: C1 ARO 0.08 → L2, SLE → I4, score 8. C7, C8, X2: ARO above 0.10 → L3, I4, score 12. X1: ARO 0.20 → L3, SLE €22,950 → I3, score 9.

Break-even checks (sheet BreakEven):
- X1, NPV ≥ 0 if recovery ≤ 10 - 1,475.68 / (0.20 × 1,487.50) = **5.04 days**.
- X1, impact stays at level 3 if recovery ≤ (30,000 - 17,000) / 1,487.50 = **8.74 days**.

## 4. Recommendation B (F1)

| Control | Calculation | ALE after | Net cash flow/yr | NPV | ACS (EAC) | CBA/yr | ROSI | IRR |
|---|---|---|---|---|---|---|---|---|
| C3 | 0.005 × 0.40 = 0.002; 0.002 × 257,875 | 515.75 | 773.63 - 1,200 = -426.38 | -18,000 - 426.38 × 3.99271 = -19,702.39 | 1,200 + 18,000 / 3.99271 = 5,708.22 | -4,934.59 | -86.5% | n/a |

Residual levels: ARO 0.002 → L1, SLE unchanged → I5, score 5.

Break-even checks:
- F1 ARO for NPV = 0: 5,708.22 / (0.60 × 257,875) = **0.0369/yr**, 7.4 times the supplied 0.005.
- Extra yearly benefit for NPV = 0: 5,708.22 - 773.63 = **€4,934.59/yr** (the CBA with a positive sign).
- Gordon-Loeb reference (T07): 37% of the F1 ALE = **€477.07/yr**, far below the C3 ACS of €5,708.22. For D1: 37% × 6,375 = €2,358.75/yr, above the X1 ACS of €1,475.68.

## 5. Recommendation C (D3)

Path split of D3 (group assumptions, sheet Assumptions):

| Label | Path | Share | Control acting on it | Share blocked |
|---|---|---|---|---|
| J-08 | Stolen partner credentials | 30% | C7 | 80% (J-12) |
| J-09 | Write outside the assigned project | 40% | C2 | 80% (J-11) |
| J-10 | Change inside the assigned project after approval | 30% | none of the candidates | 0% |

Frequency factors: C2 = 1 - 0.40 × 0.80 = **0.68**; C7 = 1 - 0.30 × 0.80 = **0.76**.

| Control | Calculation | ALE after | Net cash flow/yr | NPV | ACS (EAC) | CBA/yr | ROSI | IRR |
|---|---|---|---|---|---|---|---|---|
| C2 | 0.25 × 0.68 = 0.17; 0.17 × 6,175 | 1,049.75 | 494 - 1,200 = -706.00 | -4,000 - 706 × 3.99271 = -6,818.85 | 2,201.83 | -1,707.83 | -77.6% | n/a |
| C7 | 0.25 × 0.76 = 0.19; 0.19 × 6,175 | 1,173.25 | 370.50 - 1,200 = -829.50 | -3,000 - 829.50 × 3.99271 = -6,311.95 | 1,951.37 | -1,580.87 | -81.0% | n/a |

Residual levels for both: ARO in (0.10, 0.30] → L3, SLE €6,175 → I2, score 6.

Side effects, shown apart and not added to the D3 indicators:

| Control | Other risk | ALE before → after | Reduction | CBA/yr incl. side effect | NPV incl. side effect | ROSI incl. side effect |
|---|---|---|---|---|---|---|
| C2 | D2 (factor 0.20) | 5,250 → 1,050 | 4,200 | 494 + 4,200 - 2,201.83 = 2,492.17 | 9,950.53 | 113.2% |
| C7 | D1 (factor 0.60) | 6,375 → 3,825 | 2,550 | 370.50 + 2,550 - 1,951.37 = 969.13 | 3,869.46 | 49.7% |

Break-even check: C2 on D3 alone needs D3 ARO = 2,201.83 / (0.32 × 6,175) = **1.11/yr**.

## 6. Budget check (G06, €25,000)

| Control | Initial + annual | Fits |
|---|---|---|
| C1 | 10,000 | Yes |
| C2 | 5,200 | Yes |
| C3 | 19,200 | Yes |
| C7 | 4,200 | Yes |
| C8 | 2,900 | Yes |
| X1 | 2,600 | Yes |
| X2 | 1,000 | Yes |
