I wrote `claims/moeinzadeh-2020.yaml`, and the quote checker passes it with no problems. Nothing is committed.

**Text read:** the version of record, open access, from Europe PMC (PMC7308848, at `paper/10.3390-s20113275.txt`). The paper has no supplement and no separate Methods section; its methods are in Sections 2 to 4. It links no code. No PDF was supplied, so I saw only the figure legends, not the figures. The flattened text also drops the numbered equations:
- Equations (1) to (4) are restated in words in the Introduction and Glossary, so the reconstruction method is still fixed.
- The Sprague and Geers equations are only in the missing equations. I used the standard metric from the paper's references 15 and 16.

**Claims:** 16 findings. 15 have quotes; the Table 4 Sprague and Geers values are marked `inferred` because only the table gives them. None has statistics, since the paper reports no tests or intervals. 13 have expected values with tolerances and all 16 have criteria. The claims cover:
- **The dataset itself:** its makeup, the signals in each segment (Table 1), the diagnoses (Table 2) and the reconstructed precordial leads (Table 3).
- **Lead reconstruction (Table 4):** correlations above 0.99 between recorded and reconstructed leads, and the Sprague and Geers errors.
- **Amplitudes relative to lead II:** the ranges and means for WCT, RA, LA and LL (Figure 7a to 7d), and the LA > RA > LL order of the means.
- **Other results:** RA larger than LA in 29 patients (Figure 6), the patient 13 example (Figure 5), the patient 32 example (Figure 3), WCT polarity (Figure 4), and the WCT's P and T waves.

Counts describing the deposited records must match exactly; the file states the reason for this and the other tolerances that depart from 10%.

**Details the paper leaves open, and the readings named:**
- **Table 4 inputs:** cleaned or raw signals. Averaging over all 540 segments, per patient then over patients, or the first segment only. The 8 segments in Table 3 kept or left out.
- **Correlation:** the paper does not name the measure; Pearson over the whole segment is a standard choice the outcome rests on.
- **Sprague and Geers:** magnitude error M read as signed or absolute. Under the standard formula the phase error cannot be 0 when the correlation is below 1 (0.992 gives about 0.04), yet Table 4 prints 0 for every lead. The criterion records this disagreement rather than resolving it.
- **Peak to peak "for three beats":** which segment (first, or every segment averaged per patient). Which beat window (full cardiac cycle, or QRS only). How the ratio is formed (ratio of means, or mean of per-beat ratios). Using the first three beats is a standard choice the outcome rests on.
- **Neutral WCT polarity:** "approximately equal" has no threshold; I named 80% and 50% as readings.
- **"Large" WCT (patient 32):** read as above 1, or above the 0.78 mean.
- **Patient 13 example:** which segment and beat is not given; three readings are named.
- **Age SD:** sample or population.
- **P and T waves:** the paper gives no measure. The criterion uses a 3×SD-of-baseline threshold, which is an assumption.
- **Units:** the text gives the LL/lead II values in mV; they are read as unitless ratios, as the Figure 7 legend gives them.

**Missing from the paper:** the Sprague and Geers equations and the figures themselves (no PDF). Neither stopped any claim.
