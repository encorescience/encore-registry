I wrote `claims/bender-2026.yaml` with 20 claims. The quote checker reports 0 problems.

**Text read**
- I read the open access full text from Europe PMC (PMC13021142), including the Methods and figure legends. The paper cites no supplement.
- No PDF was supplied, so I did not see the figures. Claims rest on the text and legends.
- The paper links no analysis code. Its analysis was done in Spike2 and JMP, and its controller in LabVIEW. COSMIIC's public GitHub repositories, checked by name and description only, list hardware and firmware but nothing described as this controller or analysis.
- The SPARC record names a protocols.io protocol that the paper does not cite. I noted it in the file but did not read it.

**Counts**

| Field | Claims |
|---|---|
| Quote | 20 |
| Criterion | 20 |
| Expected values | 13 |
| Statistics | 3 (6 p-values) |

Tolerances are 10% of the reported value, not the printed SDs, because one SD is nearly as large as its mean. The exceptions are trial counts (exact) and the R² means (distance to the nearer end of the reported range).

**Details left open, with the readings named**
- **Heart rate signal:** the controller's 2 s rolling R-R mean, or a Spike2 rate from the ECG.
- **100% resting heart rate:** the value at controller on, the mean from 2 min after the test stimulation, or the value implied by the setpoint.
- **"Above and below this range 5 times":** five high-low pairs, or five alternating excursions, with or without the start at 100%.
- **Trials that are both oscillating and slow:** either category is tried first.
- **Rank-sum p-value:** normal approximation with or without continuity correction, or exact. The printed Figure 8 p-values support the version with correction.
- **Calibration sample and fit:** nine sets or six rats, with a free or fixed intercept, and two ways to read heart rate at each step.
- **Block starting amplitude:** the smallest that blocks (Results), or the largest that does not (Methods).
- **Qualitative wording:** "decrease and increase" and "typically" have named readings. The "slight spike" has a single reading, stated as mine.

The Methods and the Figure 3 legend disagree on which electrode gave the test stimulation. The file follows the Methods and names the other as a variant.

**Missing from the paper**
- **Two Discussion claims:** the slow block-to-stimulation transitions and the lack of impact from the onset response have no measure, test or figure. Their criteria say they may be blocked as `methods_underspecified`.
- **Equations:** the displayed equations are absent from the extracted text, but no criterion needs them.
