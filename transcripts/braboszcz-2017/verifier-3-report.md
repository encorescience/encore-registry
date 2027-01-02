# Verifier report, round 3: Braboszcz et al. 2017, OPENNEURO:ds003969 v1.0.0

The attempt record holds one `proposed` entry among its 44 outcomes. I reviewed that one only. `docs/protocol.md` was not in my directory, so I applied the criterion as the claims file words it. I read code, outputs and plots, and did not re-run anything.

| Claim | Proposed | Agree | Your outcome if different | Reason |
|---|---|---|---|---|
| `fig4d-gamma-correlates-with-experience` (now partially_reproduced) | reproduced | **Yes** | – | With the 2 mV rule not applied to the meditators, r = 0.31, CI 0.04 to 0.53 (cell 126). That is within 0.2 of 0.33 and the CI excludes 0, in all five seeds. The reading is supported by the match to the authors' power (cell 8), not by the correlation. The result is fragile, so `assumed: true` must stay. |

## Checks

**1. The numbers derive from the data.**
- `full_054` takes the spectra without the 2 mV limit for every subject except sub-054, and weights the two conditions by the matching epoch counts (cell 4, `medit.py` `process`).
- sub-054 is a control and is not in this correlation. For this claim the reading therefore means no amplitude limit at all, and it gives the same result as "epochs over 2 mV kept" everywhere.
- Three meditator recordings in MED or IMW have such epochs: VIP7 IMW (36), VIP14 IMW (5) and VIP2 MED (1).
- VIP7's median gamma power rises by 1.39 dB. No other meditator changes by more than 0.01 dB (cell 126).
- The hours come from the authors' table, as in the main reading.

**2. The choice was not made to reach the result, with one reservation.**
- **For:**
  - The paper states no amplitude limit, so the proposed reading removes a deviation.
  - The epochs in question lie inside the time spans the authors kept, because `process` applies the limit only after the authors' own rejection.
  - For VIP7, the median difference from the authors' power over 64 electrodes is 0.22 dB with the epochs kept and 1.27 dB without. The parieto-occipital medians are 32.6 dB (authors), 32.7 (kept) and 31.3 (left out) (cell 8).
  - Cell 5 already says that where the text is silent, the best match to the authors' deposited power decides. The 2 mV rule was the exception to that. For sub-054 the same test favours leaving the epochs out (2.14 dB against 41.11), though neither reading matches.
- **Reservation:** the change was proposed after the correlation under both readings was known, and after my round 2 report pointed to it. The record should say so. I still accept it, because the evidence does not use the hours of meditation.

**3. The criterion is applied as written.**
- It uses the tolerance of 0.2, the 95% CI, the natural log of hours, and the skipped correlation with the toolbox's rule.
- Two outliers are removed, HYT7 and ISY6. The criterion asks for this number, and it agrees with the two red dots it mentions.
- The same two are removed from the authors' own table, which gives r = 0.33 with HYT26 and 0.34 without (cell 13).
- n is 47 rather than 48, which is disclosed.
- I found no misreading of the paper in this claim. The quote, r, CI and tolerance agree with the text.

**4. How firm it is (cell 126).**

| Variation of the proposed reading | r | 95% CI | Outcome |
|---|---|---|---|
| Electrodes (a), order (i), five seeds | 0.31 | lower bound 0.03 to 0.05 | reproduced |
| Electrodes (a), order (ii) | 0.32 | 0.04 to 0.54 | reproduced |
| Electrodes (b), orders (i) and (ii) | 0.32, 0.33 | 0.03 to 0.54, 0.05 to 0.55 | reproduced |
| Electrodes (c), orders (i) and (ii) | 0.20, 0.21 | −0.11 to 0.49, both | partially reproduced |
| Mean of the log, epochs kept, electrodes (a) | 0.18 | −0.14 to 0.47 | partially reproduced |

- Set (c) does not overturn the outcome. Set (a) was the main reading before this proposal and is the set taken from Figure 4A.
- The mean of the log fits the authors' combined power worst (0.472 dB against 0.066 for pooling, cell 8).
- The result depends on HYT7 and ISY6 being flagged, and a 1.39 dB change in one other subject decides that. Without removing outliers, r is 0.14 under the 2 mV rule, and 0.17 in the authors' table for the same 47 subjects.

## Corrections to make with the change

None of these alters my agreement.

1. **"No other outcome changes under this rule" is slightly too broad.**
   - Cell 153 compares 27 claims. `himalayan-lower-high-alpha` is missing from that count because its label starts with "(a)", but cell 150 does run it and it stays reproduced.
   - `fig3-bands-differ-in-meditation` was not run under this rule (cell 60). A change is unlikely, since in MED the rule differs only for CTR25 (2 epochs) and VIP2 (1 epoch). Run it, or say it was not run.
   - The two blocked claims are also outside the comparison.
2. **Use one rule throughout.** If only fig4d changes, the entry applies the 2 mV rule to meditators in every claim but this one. I recommend making "sub-054 alone" the main reading everywhere. On the evidence shown no other outcome changes, but some values would. For example, `gamma-experience-imw-only` goes from r = 0.18 to 0.27 (CI −0.04 to 0.51) and stays partially reproduced (cell 129).
3. **Update the record for this claim.**
   - Set `measured` to 0.31.
   - Rewrite the notes.
   - Remove "1 s epochs over 2 mV are left out" from its deviations.
   - In the `Assumed:` line, say that no amplitude limit is applied to the meditators, that applying one gives r = 0.14 and partially reproduced, and that electrode set (c) also gives partially reproduced.
4. **Update the texts that state the old result.** These are cells 5, 126, 127, 153 and 154, the README table and its paragraph on the correlation, and the docstring of `medit.py` if the rule changes everywhere. The README should keep the statement that the result turns on two outliers.
