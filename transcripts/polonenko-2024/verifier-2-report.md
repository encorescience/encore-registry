# Round-2 verification: polonenko-2024-01

Counts from the claims file and the attempt record: 23 claims and 23 outcomes, with matching ids. The outcomes are 17 reproduced, 3 partially reproduced, 1 not reproduced and 2 blocked. The README and Summary tables agree with the record.

## 1. Outcomes and assumptions

**I agree with all 23 outcomes.**

I recomputed these results from the tables now printed in cells 18, 29 and 32:
- **Mixed models:** the narrator, click and slope estimates and p-values match for both filter orders and for B2 and B3.
- **Ratios:** the B2 and B3 natural-f0 ratios and the matched amplitude differences match.
- **Correlations:** all medians and Wilcoxon W values match (Methods 12, 50, 34; code 10, 28, 44).
- **Adjusted p-values:** all match except Methods reading (a) at 183 Hz, where I get 0.21 against 0.227. W is the same, so I attribute this to ties created by rounding the table. It has no effect on the outcome.

| Claim | Outcome | Agree | Deciding point (cell) |
|---|---|---|---|
| fig1b-natural-ratio | reproduced | yes | 1.786, 1.797 and 1.778 against 1.80 ± 0.14 (23) |
| fig1b-natural-male-earlier | reproduced | yes | 0.5 ms on the grand average, 0.46 ms on participant means (26) |
| fig1b-ratio-as-in-previous-work | blocked | yes | `dataset_missing` is a fair label: the data exist but need an account (93) |
| fig3a-correlation-male-female | reproduced | yes | Reading (a) is within tolerance at all three f0s, narrowly at 183 Hz (29) |
| fig3a-correlation-split-half | partially reproduced | yes | Test pattern holds; the 183 Hz median of 0.939 is outside (32) |
| matched-f0-reduces-talker-difference | reproduced | yes | Smaller at all f0s in nV, ratio and ms (36) |
| fig3b-male-larger | reproduced | yes | 11.97 nV, p = 0.0094 (39) |
| fig3b-male-earlier | reproduced | yes | −0.145 ms (42) |
| fig3b-talker-difference-largest-at-150 | reproduced | yes | 20.8 nV at 150 Hz (45) |
| fig3b-amplitude-falls-with-f0 | reproduced | yes | Both slopes negative, both tests significant (48) |
| fig3b-latency-rises-with-f0 | reproduced | yes | Both slopes positive, both tests significant (51) |
| fig3b-narrator-slopes-similar | reproduced | yes | p = 0.41 and 0.14 (54) |
| fig3b-female-smallest-latest | reproduced | yes | True at every rate (57) |
| fig3b-clicks-larger | reproduced | yes | 36.91 nV under reading (a) (60) |
| fig3b-clicks-earlier | partially reproduced | yes | −0.424 and −0.496 ms, both outside tolerance (63) |
| fig3b-click-slopes-similar | partially reproduced | yes | Latency slope difference of −0.00135 is outside (66) |
| fig3a-clicks-distinct-early-waves | not reproduced | yes | Both readings fail at every rate (69) |
| click-speech-gap-smaller-than-before | blocked | yes | No outside amplitudes on one scale (94, 95) |
| fig2-isi-distributions | reproduced | yes | Click checks and speech reading (a) hold (74) |
| fig4-model-speech-f0-trend | reproduced | yes | Holds with the one allowed tie (82) |
| fig4-model-clicks-larger-earlier | reproduced | yes | Holds at every rate (85) |
| fig4-model-click-latency-flat | reproduced | yes | Range of one sample (88) |
| fig4-model-no-talker-difference | reproduced | yes | Both readings hold (91) |

**Assumptions.** No outcome carries `assumed: true`, and none needs it. Where readings disagree (fig3a-correlation-male-female, fig3b-clicks-larger, fig2-isi-distributions), the criterion asks for only one.

**Claims file.** I found no place where it misreads the paper's text. Header A(1) is wrong about the code: it says "only the trial weights change" between the two filter orders. Cell 0 now reports this without correcting the file.

## 2. Sentences against the outputs

The numbers in the "Result" conclusions agree with the outputs apart from rounding. These sentences are not fully supported. None changes an outcome.

1. **Cell 83:** "the best point lies on edges of the paper's grid (m5 = 4.9, shift 1 = 0 and shift 5 = 0.3 ms)".
   - The list is incomplete. By the arrays in cell 79, m3 = 2.2 and shift 3 = 0.6 are also the last values of their grids, so five of six parameters are on an edge.
   - I missed this in round 1. The wider grid covers it.
2. **Cell 72:** "every speech waveform has at least three local maxima".
   - This holds for the Methods order only. In the code's order, male speech at 183 Hz has two (cell 69). The record's note has the same wording.
   - "with a minimum size of 1, 2 or 4 nV it still fails at every rate" is true from 0 ms. The conclusion and note omit that, from 2 ms with a 2 nV minimum, reading (a) holds at 123 and 150 Hz (cell 70). They do report the matching check for reading (b).
3. **Cell 96, Summary:** "The paper's numbers follow the code's".
   - This is too broad. It is shown for the W values, five of six medians and the natural ratio.
   - The code's order still misses the click latency difference (−0.386 against −0.35, cell 63), the click latency slope difference (−0.00039 against 0.003, cell 66) and the 183 Hz split-half median (0.863 against 0.83, cell 32).
   - Finding 1's "The published numbers come from the code's order" needs the same limit.
4. **Cell 96:** "the code's extra filter only delays the waves by about 0.07 ms".
   - Cell 33 shows wave V delays of 0.05 to 0.07 ms and an amplitude loss of about 1 to 2 nV.
5. **Cell 96:** "It is complete for every measured result of the paper".
   - The authors' wave V picks are absent, and so are the 2021 ABRs behind the 1.98 ratio.
6. **Cell 34 and the split-half note:** the exact match, and "would be reproduced", hold for reading (a).
   - Under reading (b) the code's order gives adjusted p = 0.077 at 123 Hz, so the pattern fails (cell 32). This should be stated.
7. **README:** "takes about seven minutes".
   - The notebook's execution timestamps run from 21:00:51 to 21:05:41, just under five minutes. The "about 20 GB" is not printed anywhere.
8. **Finding 2:** "the click latencies differ from the paper's".
   - The text of the paper gives no click latencies, only the click minus speech difference. That difference is what departs.
9. **Finding 7:** gives `versions: [1.0.2, 1.0.4]`, but part of it concerns the README.
   - README differs between the versions (cell 5), and only the 1.0.4 README is read (cell 8). The 8-sample shift is supported in both versions; the README part is not shown for 1.0.2.
10. **Finding 10:** "sub-13 and sub-14 (0.1 s or less)".
    - Sub-13 has 0.11 s (cells 10 and 11). The weight it cites is in cell 11, not in the cell it names.
11. **Finding 11:** "The sidecars give the EEG reference as FCz".
    - Cell 13 reads only the sub-01 sidecar.
12. **Cell 86 and its note:** "at least 57 nV" and "57 nV or more".
    - The smallest margin is 56.8 nV (cell 85).

Finding 6 (`create_model.py`) names no cell, and I cannot check it from my materials.

**My round-1 reasons.** The record states them faithfully. Some join a table entry to text from my problem list, and the fig4-model-speech-f0-trend reason is condensed without changing its meaning. `agrees: false` for fig3a-clicks-distinct-early-waves fits the outcome change its response describes.

## 3. Round-1 points

| Round-1 point | Status |
|---|---|
| B1, filter orders | Resolved. Cell 33 separates the weights from the extra filter. |
| B2, wording of the early-waves negative | Resolved in the conclusion, Summary, README and note. |
| B3, cause of the split-half shortfall | Resolved. The conclusion says both things I asked for. |
| B4, model fit | Resolved. The wide grid has no edge and gives the same trends; the edge list is incomplete (section 2, item 1). |
| B5, stored `anm` | Resolved for the trials run. New runs correlate at 0.9999 on one click and one male trial (cell 77). |
| B6, narrow interval margins | Resolved. They are stated in cell 75. |
| B7, saturation | Resolved. All recordings were checked, and only one sub-02 trial is affected, at a weight of 1.8e-4 (cell 11). |
| C, wave V tables, correlation coefficients, picks, interpolated latencies | Resolved (cells 18, 19, 29, 32, 79). |

**What remains that bears on a conclusion:**
- **Authors' picks and supplement.** They are still unavailable, so the two partial outcomes on click latency and click slopes cannot be traced to a cause. The record says the picks cannot be checked.
- **The B3 trough.** Cell 19 checks the peak but not the trough. For some speech waveforms the marked trough lies near 11 to 12 ms (sub-02, for example), well after the first one. B3 then gives much larger amplitudes than B2: 192.6 against 134.4 nV for sub-02, female, 123 Hz. B2 gives the same outcomes, so none changes, but cell 20 should mention it.
- **Limits of my check.** I did not download the data or re-run the notebook, so the ABRs themselves rest on the printed outputs and on my round-1 checks of the code.

## 4. Critical findings

No finding is rated `critical`. The record has 11 findings. The five about the data (7 to 11) are all rated `minor`, and the other six carry no severity.

I agree with `minor` for all five, and I would raise none to `critical`. Cells 3 to 5 show no duplicated recordings or stimuli, trigger codes that agree with the trial table for all 810 trials of each participant, and ABRs above their null in all 135 conditions. The saturated trial (finding 10) is unmarked, but it is evident from the raw values and has negligible weight here.
