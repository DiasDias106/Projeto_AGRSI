# Appendix B. Calculations for recommendations A, B and C

The results are in Sections 4.2 to 4.4; the cells and sheets named below are in `Calculations.xlsx`.

## B.1 Formulas and financial inputs

Cells in brackets.

- **SLE** = direct loss + production days × daily loss + other loss (Baseline!E)
- **ALE** = SLE × ARO (Baseline!G)
- **Residual ARO** = ARO before × frequency factor (Options!H)
- **ALE reduction** = ALE before - ALE after (Options!K)
- **Net cash flow per year** = ALE reduction - annual cost (Options!P)
- **Annuity factor** = (1 - 1.08^-5) / 0.08 = 3.99271 (5 years, 8%) (Inputs!B30)
- **NPV (T06, T07)** = -initial + net cash flow × annuity factor (Options!Q)
- **ACS (= EAC) (T04)** = annual cost + initial / annuity factor (Options!R)
- **CBA (T04, T06)** = ALE before - ALE after - ACS (= NPV / annuity factor) (Options!S)
- **ROSI (T07)** = (ALE before - ALE after - ACS) / ACS (Options!T)
- **IRR (T07)** = rate where NPV = 0: RATE(5, net cash flow, -initial) (Options!U)
- **Levels** = brief Section 7 scales, upper bound inclusive (Scales!A2:E7)

Timing (brief Section 7): initial cost at t = 0, yearly flows at the end of years 1 to 5, no inflation, tax or residual value. Sheet CashFlows rechecks the NPVs (difference €0.00).

## B.2 Intermediate steps for each candidate

| Candidate | Residual ARO (or SLE) | Net cash flow/yr (€) | ACS (€) |
|---|---|---|---|
| A: C1 | 0.20 × 0.40 = 0.08 | 3,825 - 6,000 = -2,175.00 | 6,000 + 4,000 / 3.99271 = 7,001.83 |
| A: C7 | 0.20 × 0.60 = 0.12 | 2,550 - 1,200 = 1,350.00 | 1,200 + 3,000 / 3.99271 = 1,951.37 |
| A: C8 | 0.20 × 0.80 = 0.16 | 1,275 - 900 = 375.00 | 900 + 2,000 / 3.99271 = 1,400.91 |
| A: X1 | SLE 17,000 + 4 × 1,487.50 = 22,950 | 1,785 - 1,100 = 685.00 | 1,100 + 1,500 / 3.99271 = 1,475.68 |
| A: X2 | 0.20 × 0.90 = 0.18 | 637.50 - 500 = 137.50 | 500 + 500 / 3.99271 = 625.23 |
| B: C3 | 0.005 × 0.40 = 0.002 | 773.63 - 1,200 = -426.38 | 1,200 + 18,000 / 3.99271 = 5,708.22 |
| C: C2 | 0.25 × 0.68 = 0.17 | 494 - 1,200 = -706.00 | 1,200 + 4,000 / 3.99271 = 2,201.83 |
| C: C7 | 0.25 × 0.76 = 0.19 | 370.50 - 1,200 = -829.50 | 1,200 + 3,000 / 3.99271 = 1,951.37 |

C8: positive net cash flow (€375), but its €2,000 is not repaid in 5 years (CBA, NPV, ROSI < 0).

D3 frequency factors (J-08 to J-12): C2 = 1 - 0.40 × 0.80 = **0.68**; C7 = 1 - 0.30 × 0.80 = **0.76**.

**Break-even checks** (sheet BreakEven):

- X1, NPV ≥ 0 if recovery ≤ 10 - 1,475.68 / (0.20 × 1,487.50) = **5.04 days**.
- X1, impact stays at level 3 if recovery ≤ (30,000 - 17,000) / 1,487.50 = **8.74 days**.
- C3, F1 ARO for NPV = 0: 5,708.22 / (0.60 × 257,875) = **0.0369/yr**, 7.4 times the supplied 0.005.
- C3, extra yearly benefit for NPV = 0: 5,708.22 - 773.63 = **€4,934.59/yr**.
- C2 on D3 alone needs D3 ARO = 2,201.83 / (0.32 × 6,175) = **1.11/yr**.

**Side effects** (not added to the D3 indicators; NPVs in Section 4.4): C2 on D2 (frequency × 0.20), CBA 494 + 4,200 - 2,201.83 = 2,492.17/yr, ROSI 113.2%; C7 on D1 (× 0.60), CBA 969.13/yr, ROSI 49.7%.
