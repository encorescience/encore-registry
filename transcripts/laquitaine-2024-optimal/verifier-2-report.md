# Verifier report, round 2: Laquitaine et al. 2024, FIGSHARE:26363740 v1

**Counts, from the claims file and the attempt record:** 53 claims and 53 outcomes: 23 reproduced, 5 partially reproduced, 3 not reproduced and 22 blocked. The Summary and README tables are identical and agree with the record, including all nine `assumed: true` flags. Cell numbers are 0-based positions in the round-2 notebook.

## 1. Outcomes and assumptions

**I agree with all 53 outcomes.** No outcome needs to change. Three need comment.

- **fig4e-dmpfc-theta-model, not_reproduced (I said partial in round 1).**
  - I now accept it as an outcome on an assumption. The Methods normalize power "per subject and per trial type" and compute "the posterior of all parameters for the group only". That is the main reading, and high-gamma beats theta there under all five seeds (cell 86).
  - It remains fragile. Four of the eight readings are reproduced and two are partial. Power as deposited, with all parameters group-level, gives partial.
  - I cannot check the protocol rule the author cites, because `docs/protocol.md` is not in my materials.
- **fig2a-dmpfc-theta-rule, not_reproduced.** I agree, and "not firm" is the right description. One of four readings passes under the simulated label shuffle (cell 33, p = 0.032).
- **fig2a-3a-response-locked, partially_reproduced.**
  - I agree. The record says band averages would give not reproduced, but that holds only with sign flips.
  - Under the simulated label shuffle, the mean-T band reading also passes for dmPFC high-gamma (cell 33, p = 0.002). That makes two pairs, which is partial. This supports the outcome and is not mentioned.

**Assumptions (`assumed: true`)**

| Claims | Stated? | Reasonable? |
|---|---|---|
| fig2a-3a-response-locked (the map decides) | Yes | Yes |
| fig2c, fig2e and fig3c peak timing, fig2ce (search ends with the cluster) | Yes | Yes, but the interval comes from the paper's own result. The robustness statement for fig2c is wrong (section 2). |
| figs7-theta-peak (the M4 windows) | Yes, with the built-in lag | Yes |
| fig4e, fig4f, fig4h (per-type normalization, logistic link, all group-level) | Yes | Yes. The sentence on the link is wrong for fig4f and fig4h (section 2). |

No other outcome needs the flag. The counting assumption in figs8bc is stated and its variant agrees. fig4g is the same under all eight readings.

**Claims file.** I found one possible misreading, already raised in round 1. figs8a reads its window as response-locked, while the main text says "at stimuli onset" and "500 ms before the onset of the cue". The claim is blocked, so nothing changes.

## 2. Sentences the outputs do not support

**Main problem: the record quotes drift diffusion numbers from another run.** The attempt record must be regenerated from the deposited notebook. No outcome changes.

| Where in the record | Record | Notebook |
|---|---|---|
| fig4b notes | z -1813.3, v -1740.7, t -1570.5, a -1339.6 | -1814.4, -1741.4, -1570.1, -1338.7 (cell 72) |
| fig4b notes | "z ranges from -1816.0 to -1812.7" | -1827.4 to -1813.0 |
| fig4b notes | coefficient -0.220 (-0.265 to -0.177) | -0.219 (-0.266 to -0.175) |
| fig4b notes | group-only -1733.2, -1638.4, -1217.9, -1213.5; pairs -1989.7, -1905.0 | -1733.7, -1639.7, -1218.3, -1213.1; -1992.2, -1906.0 |
| fig4b notes | z against a: -758 (17 subjects), -474 (7 patients) | -751, -476 (cell 83) |
| fig4c notes | switch "0.223 … in each" seed | 0.221 to 0.224 (cell 75) |
| figs13 notes | -2285.8, -2228.5, -2158.1, -2001.0; range -2285.9 to -2282.4; group-only -2282.4, -2184.8 | -2286.1, -2228.4, -2160.0, -2001.4; -2288.5 to -2282.6; -2284.0, -2184.4 (cell 78) |
| figs14-s15 notes | 39.2 to 113.1 ms; -10.5 points; -65.0 to -145.7 ms; epi-1 and epi-2 at -65.0 and -79.0 | 39.7 to 113.0; -10.4; -65.9 to -144.6; -65.9 and -79.9 (cell 81) |
| fig4e notes, regression-only example | theta -19.9, high-gamma -13.6, sum -31.6 | -22.4, -13.9, -26.2 (cell 86) |
| fig4f notes | "99.4% or more", "55.7 to 99.9%" | 99.25%, 55.85% (cell 92) |
| Finding 8 | refits -4093, -3967, -3733, -3336 and -1813, -1741, -1571, -1340 | -4089, -3961, -3736, -3339 and -1814, -1741, -1570, -1339 (cell 83) |
| Finding 9 | drift 2.40, DIC -58 | 2.38, -56 (cell 94) |
| figs13 response | "largest R-hat of the controls is 1.022 (1.011 for v)" | 1.04 (z), 1.002 (v) (cell 69) |

**Notebook conclusions and text**

- **Cell 70:** "The largest R-hat is about 1.02, for the a model of the controls." Cell 69 prints 1.04 for the controls' **z** model and 1.017 for a. The z model is the one figs13 rests on. Its DIC lead of about 57 is stable over seeds, so the outcome holds.
- **Cell 70:** "with 12000 the v model of the controls reached 1.08 in one run". No output in this notebook shows it; it comes from the round-1 run.
- **Cell 38:** "under any reading with sign flips, the smallest p being 0.118". Cell 37 prints 0.113 at another seed. The record has the range right.
- **Cell 82:** "(-65 and -79 ms)". Cell 81 prints -65.9 and -79.9, so -66 and -80.
- **Cell 93:** "that share rises to between 97.2% and 100%". The minimum in cell 92 is 96.95%.
- **Cell 79:** "The same holds with the varied parameter group-level only." The variant prints the DICs and mean z, but not the share of samples, so "in every sample" is not shown for it.

**README**

- "about 13 minutes". Cell 97 prints 7.5 minutes at the last code cell.

**Record notes, deviations and responses: errors of substance**

- **fig2c-dmpfc-theta-peak-timing:** "The result holds for search starts from -1.0 to -0.5 s and search ends up to 0.8 s (p at most 0.011)." Only the t-test holds.
  - The criterion also needs the difference within 60 ms of -279 ms.
  - Cell 63 gives -201 ms for a start of -1.0 s, -204 ms for an end of 0.6 s and -201 ms for an end of 0.8 s. All three fail the criterion.
- **fig4f and fig4h deviations:** "the choice of link does not change the outcome". This holds only with power normalized per trial type. With power as deposited, the link decides fig4h under both group-level options, as its own notes say, and fig4f when all parameters are group-level.
- **fig3c-stn-theta-peak-timing deviation:** "some peaks at its edges, more than 0.8 s from the response". The furthest STN peak is at 777 ms (cell 63).
- **Finding 5, and the fig4e, fig4f and fig4h deviations:** power "is normalized per patient". Cell 13 supports centring per patient. The STN SDs of 0.72 to 0.98 show it is not scaled to unit variance; ocd-1 has 0.76 in both trial types.
- **Responses on peak timing:** "with the p-values at 0.8 and 1.0 s". Cell 64 gives p-values at 0.8 s only.

I found no other unsupported sentence in the "Result" conclusions, the Summary, the README or the notes. Finding 7's remark that the archive description is the paper's abstract is not printed anywhere, so I could not check it.

**My round-1 reasons.** The record gives them faithfully, with the right agree or disagree on all 53 claims. They are lightly condensed and in places put in the third person, for example "which the verifier thought likelier". No meaning is changed.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Cluster null | Resolved as far as the data allow (cell 33) |
| 2. fig4e split | Resolved. Printed per reading and stated in cell 87 |
| 3. Broadband clusters | Resolved (cells 49 and 50) |
| 4. Peak interval | Resolved in cell 64. The fig2c note needs correcting |
| 5. figs7 windows | Resolved (cell 67) |
| 6. dmPFC maps against courses | Resolved as disclosure, STN theta included (cells 9 and 10). The cause stays unknown |
| 7. Deposited neural model | Resolved as disclosure (cells 87, 90, 93 and 95) |
| 8. `BBG` | Resolved. The DIC table names it "Noise" and its values fit a standard normal (cell 5) |
| 9. `presstemporL` | Resolved. It behaves as the response time limit (cell 5) |
| 10. Convergence statement | **Not resolved.** It is wrong again (cell 70) |
| 11. Subject level in the behavioral fits | Resolved. The variant agrees (cells 72 and 78) |
| 12. 17 subjects and two-parameter models | Resolved. The figures in the record are stale |
| 13. Conservative band test | Resolved |
| 14. Count of non-switch trials | Resolved (cells 29 and 30) |
| 15. Power windows | Resolved (cell 68 and deviations) |
| 16. Claims-file points | Resolved. A question on figs8a is recorded as added; I cannot see that file |

**What remains that bears on a conclusion**

1. fig4e, fig4f and fig4h depend on settings the paper does not fully give, and no refit matches the deposited fits.
2. The dmPFC theta failure at rule onset depends on a null that needs single trials, and on maps that may not be the paper's.
3. The four peak-timing claims depend on the search interval. For fig2c the dependence is stronger than the record says.
4. The stale numbers and the R-hat sentence need correcting. They change no outcome.

## 4. Critical findings

One finding is rated `critical`.

**Finding 1 (columns headed `nswe` hold incorrect switch trials).**

- **Cell named:** `finding-condition-label`, which is cell 11.
- **Does it show the finding?** Yes. It prints 171.6 ± 51.2 ms for STN theta and 90.0 ± 39.6 ms for dmPFC high-gamma, against the paper's 172 ± 51 and 90 ± 40 for incorrect switches.
- **Limits.**
  - Cell 11 tests two of the eight files. Cell 7 shows the same header in all eight.
  - Cell 57 supports the relabeling for dmPFC theta: with it, the error-against-hit clusters fall within 20 ms of the printed windows in all three claims.
  - STN high-gamma is covered by the shared header only.
  - The identification is an inference from matching values, though a strong one.
- **"Nothing in the files says so":** consistent with the file and column lists in cells 1 and 7.
- **Rating:** `critical` is right. The data sit under the wrong condition label, the header reads naturally as non-switch errors, and the values alone do not reveal it. An analysis taking the label as given would test the wrong contrast.
- **Versions:** the finding gives no `versions` or `fixed_in`. Version 1 is the only version, so there is nothing to compare.
