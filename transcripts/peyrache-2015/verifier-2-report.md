**Verifier report, round 2: doi:10.1038/nn.3968**

I decided from the printed outputs and did not re-run the notebook. Cell numbers are the notebook's own, counted from 0.

## 1. Outcomes and assumptions

**I agree with all 35 stated outcomes:** 21 reproduced, 8 partially reproduced, 6 not reproduced, none blocked. These counts are from the attempt record. The README and Summary tables match it claim by claim, in outcome and in the assumption mark. I also agree with the two changed outcomes:
- **`ensemble-sizes`, not reproduced:** the PoS mean is 5.57 (hd-b) and 4.19 (hd-a), against 4.5–5.5 (cell 36).
- **`fig5b-adn-decoded-tuning`, partially reproduced:** waking passes under both readings, SWS under hd-a only, and REM under neither (cell 102).

**Seven claims are marked `assumed: true`.** Each assumption is stated.

| Claim | Assumption | Reasonable? |
|---|---|---|
| `supptable1-per-animal`, `hd-cell-fraction` | The 29 selected thalamic sessions | Yes. Its circularity is disclosed. |
| `fig3a-adn-stronger-than-pos` | rate-a | Yes. The mixed evidence is stated. |
| `fig4d-ole-near-bayesian`, `fig4e-ole-covariance` | Form of the linear estimator | Yes. |
| `fig7e-driven-pos-hd-information` | Whole-recording spikes and the wavelet | Yes. The dependence on both is stated. |
| `fig7e-interneurons-no-difference` | hd-a and the wavelet | Acceptable, but the weakest. |

- **`fig7e-interneurons-no-difference`:** hd-b, the set shown first everywhere else, gives p = 0.109, which would be "reproduced". hd-a is chosen because it agrees with the lab's flags. This is disclosed, and it is defensible because those flags are the paper's own classification.

**Two outcomes rest on the session selection and are not marked as assumed (cell 141):**
- **`adn-pos-peak-rate`:** with all sessions the ratio of medians is 3.74 (hd-a), 3.44 (hd-b) and 3.43 (lab), all above 3.3. On medians the claim would be partially reproduced. The ratio of means is not printed for that sample.
- **`supfig2a-unimodality`:** with all sessions the ADn fraction is 0.126 under hd-b, inside 0.108–0.132. That would be partially reproduced. With Mouse24's other pair it is 0.132, at the limit.

Both should be marked `assumed: true`, as `hd-cell-fraction` is, and their conclusions should give these values.

## 2. Sentences checked against the outputs

The notes in the attempt record are identical to the "**Result:" conclusions, so each point below applies to both.

**Not supported, or incomplete in a way that bears on a conclusion**

1. **Summary (cell 142):** "With all sessions the claim on the fraction of HD cells fails." This is true but incomplete. Cell 141 shows that `adn-pos-peak-rate` and `supfig2a-unimodality` also change.
2. **Summary (cell 142):** "The two readings of the HD cell fit named in the claims file decide the outcomes. The lab's flags in the files are shown beside them." This is not true of `fig7e-interneurons-no-difference`, where the lab's flags decide between the two readings (cells 134, 136). Cell 3 says the same and has the same problem.
3. **`fig4d-ole-near-bayesian` (cell 74):** "It comes within 25% of the Bayesian decoder in ADn (13.2 against 10.8 degrees, ratio 1.222)". This holds for the ratio of medians only. The median per-ensemble ratio is 1.307, outside 25% (cell 73). The mean-subtracted form gives 1.319 and 1.329. The outcome does not change, but the choice should be stated.

**Not supported as worded, no effect on an outcome**

4. **Finding 10 and Summary (cell 142):** "The counts of Supplementary Table 1 single out 29 sessions". The counts alone leave three subsets for Mouse25. The three-day rule is needed to reach one (cell 22).
5. **`fig3a-adn-stronger-than-pos` (cell 83):** "Under (rate-b) every p is at most 1.9e-06". This holds with all shanks. For pairs on different shanks p reaches 0.0037 (hd-a) and 1.9e-05 (hd-b) (cell 82).
6. **`fig7e-driven-pos-hd-information` (cell 133):** "(hd-a) and (hd-b) name the same driven cells." This fits the whole recording. With scored states and rate-b they give 6 and 7 driven cells (cell 132).
7. **`fig7e-driven-pos-hd-information` and `fig7e-interneurons-no-difference` (cells 133, 136):** "the 160 others 0.574" and "0.0154 against 0.0063 … 41 and 117 cells". The printed medians 0.574 and 0.00629 belong to the 156 and 113 cells that pass the rate rule. The medians of the 160 and 117 cells paired with p = 0.0311 and 0.0316 are not printed (cells 132, 135).
8. **README:** "The HD flags stored in the files give the 242 thalamic and 111 post-subicular HD cells of the paper once its sessions are selected." This is listed as a check that passed. The sessions were partly selected on the flagged-cell counts, so the 242 is not an independent check (cell 22).

**Omissions worth a clause**
- **`fig2f-sws-tenfold-faster` (cell 60):** the signed PoS ratio is within 9–11 in one variant (9.85, hd-b, rate-a, different shanks; cell 59). The outcome stays partial.
- **`fig5e-adn-predicts-pos` (cell 114):** with all cells as targets, ADn cells are significantly better predicted in REM, the reverse of the paper. In cell 113 that row's REM gap of 1.2e+02, its count of 1 in `holds` and its "largest gap REM" are artefacts of dividing by a negative median. The conclusion's text is correct.
- **`fig6a-fast-oscillation` (cell 119):** SWS also has a trough at 1.5 periods (p = 7.8e-06) and a small peak at two periods (+0.07, p = 1.9e-04; cell 118). The conclusion mentions neither.

All other sentences I checked agree with the outputs.

**My round-1 reasons** are reproduced in my own words for all 35 claims. Five qualifiers from my outcome column (lab flags only, marginal, fragile, conditional, weak) were moved into the reason text, without changing the meaning.

I found no place where the claims file misreads the paper.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 lab flags as first reading | Resolved, except as the tie-break in `fig7e-interneurons-no-difference` |
| B2 fitted session selection | Partly resolved. Disclosed, and the alternatives were run, but two dependent outcomes are not marked |
| B3 evidence for rate-a | Resolved (count table, cell 82) |
| B4 0.5 Hz rule in the fine correlograms | Resolved (cells 116–126) |
| B5 `fig6a` exclusion and oscillation | Resolved. The peak no longer depends on the exclusion under rate-a, and the weak evidence for oscillation is stated |
| B6 waveform classes | Resolved as disclosure. The mismatch remains (158 interneurons against 92) |
| B7 skipped reading in `fig5e` | Resolved |
| B8 linear estimator descriptions | Resolved. The text now matches the helper code |
| B9 speed fits at the grid limit | Resolved |
| B10 lenient coherence test | Resolved |
| B11 LFP coverage | Resolved (waking spikes in all 20 sessions) |
| B12 claims run on lab flags only | Resolved |

**What remains that bears on a conclusion**
1. Mark `adn-pos-peak-rate` and `supfig2a-unimodality` as assumed, give the all-session values, and correct the Summary sentence.
2. Correct the Summary and cell 3 on the role of the lab's flags in `fig7e-interneurons-no-difference`.
3. State in `fig4d-ole-near-bayesian` that the ADn margin holds for the ratio of medians and not for the median ratio.

These change no outcome. The figure-only values (Fig. 2a,b insets, Fig. 4d errors, Fig. 6c band) still cannot be compared, and the record says so.

## 4. Critical findings

One finding is rated `critical`: **number 3, units that are copies of another unit.**

**Does the named cell show it?** The finding names `finding-split-units`, which is cell 16. That cell shows the core of it:
- Mouse17-130129: 91% of unit 20's spikes coincide with unit 18's.
- Mouse17-130131: 83% of unit 14's coincide with unit 12's.
- Mouse25-140123: 77% of unit 17's coincide with unit 13's.
- Each pair is on adjacent shank numbers, and units 18 and 20 are both flagged as HD cells.

**Parts shown in other cells, which the finding does not name**
- The SWS peak of 174–250 Hz with the pair, and 158–162 Hz without it, is in cell 118.
- Unit 20's waking rate of 0.32 Hz, which fails rate-a, is in cell 116.
- The total of 1,212 units is the sum of 855 and 357 in cell 6.

**Part not shown:** "Nothing in the files marks them" is not printed anywhere.

**Is `critical` right?** Yes. One cell deposited as two units, with one train holding another unit's spikes and no visible sign, is what the definition describes. It also gives a wrong result when the data are taken as given: with the lab's flags and rate-b, the SWS peak moves from 162 to 250 Hz in all five seeds. The reach is narrow, at three units, with no effect on `fig6a` under rate-a and no changed conclusion in `fig6b`. The finding says most population results change little.

**Versions:** the finding gives no `versions` or `fixed_in`, so there is nothing to check. It lists only DANDI:000056, and the outputs do not test whether CRCNS:th-1 has the same copies.
