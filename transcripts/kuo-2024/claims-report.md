I wrote `claims/kuo-2024.yaml` with 22 claims. All 21 quotes are found word for word and the file passes the schema.

The checker still exits non-zero with 13 "VALUE NOT FOUND (confirm by reading)" lines. All 13 are values printed only in the supplementary tables, which exist only as a PDF. I confirmed each one by reading those pages.

**Text read**
- I read the published article from PubMed Central (PMC10914777), with full Methods and figure legends.
- I also read the Supplementary Information PDF (23 pages, Tables S1 to S20).
- The paper links no analysis code; it only names GAMLj/Jamovi. I did not look at the dataset's files.

**Counts**

| Item | Claims |
|---|---|
| Quotes | 21 (the other has an `inferred` note, as its result is only in tables) |
| Statistics | 18 |
| Expected values | 15 |
| Criteria | 22 |

**Settled from the paper's printed numbers**
- **Observations:** there is one amplitude per participant, condition and electrode.
- **Coding:** the two-level factors are coded ±0.5.
- **Signs:** the ERP models use anomalous minus not anomalous; the acceptability model uses the reverse.
- **BIC:** the values for the main models match the REML form.

**Left open, with the readings named**
- **O1, the 65 µV "voltage step":** absolute threshold, or a step function in a 200 ms window.
- **O2, "any electrode":** with or without the eye electrodes. The printed rejection rates are the evidence for O1 and O2.
- **O3, the amplitude measure:** window mean (best supported) or peak.
- **O4, the acceptability denominator:** all trials, or only answered trials.
- **O5, artifact-rejected trials in the behavioural data:** included (best supported) or excluded.
- **BIC claim:** REML is the main result, with maximum likelihood as a variant. The scale of Expertise in the models with English is also a variant.
- **"Approached significance":** the paper gives no definition. I set 0.05 ≤ p < 0.10, and the file marks this as my standard choice.

**Inconsistencies in the paper, recorded in the file**
- **P600 electrode order:** the text says frontal > central > parietal, but Table S8 gives the reverse. The claim accepts either order, and the report must say which one holds.
- **Central against parietal contrast (P600):** the text prints t = 1.71, while Table S8 has 6.10. The file records the table value.
- **Confidence intervals:** two printed in the text do not match the tables. The file uses the table values.
- **Expertise in the ERP models with English:** its estimates do not look z-transformed, although the table notes say they are.

**Missing from the paper**
- Nothing that stopped a claim.
- The main figures were not supplied, only their legends. The doubly anomalous waveform (Figure 3C) and the expert and novice waveforms (Figure 5) have no stated result, so they are not claims.
