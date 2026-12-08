# R6. Conclusion

IberoPrint3D faces two High risks, ransomware (D1) and disclosure of confidential projects (D2), which share weaknesses with the new risk D3: no MFA, untested project-level authorisation and partner write access to SMB folders. Fire (F1) has a low score but a loss of €257,875 per event, more than ten times the budget. The CiberCheckUp places the company at level 1 in all five QNRCS objectives.

We compared the three recommendations as alternatives, each with the full €25,000 budget:

- **A (D1, X1 off-site immutable backup)** is the only option with a positive NPV (€1,235) that also takes its risk out of the High band (12 → 9). Restore tests are a condition, not an extra.
- **B (F1, C3 fire detection and suppression)** has a negative NPV (−€19,702) and leaves the score at 5. It is a safety and survival decision: management should approve it if it has low tolerance for a business-ending event, or if insurance or the landlord adds about €4,935 per year of benefit.
- **C (D3, C2 project authorisation and access reviews)** has a negative NPV on D3 alone (−€6,819) but treats the root cause that D3 shares with D2, whose ALE falls from €5,250 to €1,050 as a side effect.

The financial indicators alone would favour C7 (MFA) for D1, with the best NPV (€2,390), but it leaves D1 High. This is our main judgement: the risk criteria and non-financial consequences come first, and the NPV decides between options that treat the risk equally well.

**Residual concerns and limits.** D2 stays High under A and B and must be escalated if C is not chosen. No option lowers the frequency of D1, and the CVSS 9.8 portal flaw stays open until patched. Approved files can still be changed inside an assigned project, and insurance for F1 was not evaluated. No QNRCS objective is projected above level 1, because level 2 needs a reviewed policy, a risk method, training and tested plans. The X1 and X2 effects and costs, the new-risk frequencies and the D3 path shares are assumptions; the break-even checks show which could change a decision (X1 holds while recovery takes up to 5 days for the NPV and 8.7 days for the score).
