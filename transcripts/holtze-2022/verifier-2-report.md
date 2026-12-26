**Basis.** The claims file has 22 claims and the attempt record has 22 outcomes, in the same order: 20 reproduced, 1 partially reproduced, 1 not reproduced. Cell numbers are 0-based positions in the re-executed notebook. D1 is the open delay detail: (a) markers already corrected, (b) 54 and 70 ms shift applied. I did not download data or re-run the notebook. `docs/protocol.md` was not in the directory.

## 1. Outcomes and assumptions

I agree with all 22 outcomes.

| Claim | Outcome | Cell and deciding output |
|---|---|---|
| fig2a-decoding-above-chance | agree, reproduced | 17: 72.41%, above 64.1% |
| fig2a-asr-no-effect | agree, reproduced | 20: Z = 0.79, p = 0.43 |
| fig2b-group-hyperparameters | agree, partially reproduced (assumed) | 23: 95 to 140 ms, lambda 0.001; paper's pair one segment lower |
| figs1-asr-power-change | agree, reproduced | 26: 73.03 and 5.67% |
| fig2c-individual-hyperparameters-better | agree, reproduced | 29: 82.87 against 72.41%, p = 3.1e-07 |
| fig2d-nested-cv-group-better | agree, reproduced | 32: p ≤ 0.0051 in five seeds |
| fig3a-isc-same-higher | agree, reproduced | 37: t = 7.70 |
| fig3a-isc-same-higher-33-of-36 | agree, reproduced | 40: 32 of 36 |
| fig3c-components-1-2-higher | agree, reproduced | 43: t = 7.78 and 5.22 |
| fig3c-component-3-no-difference | agree, reproduced, fragile | 46: p = 0.07; one variant p = 0.021 |
| fig3c-components-above-chance | agree, reproduced under (a) and (c) | 49: both filter orders, five seeds |
| fig3b-classify-left | agree, reproduced | 52: 92.26% |
| fig3b-classify-right | agree, reproduced | 55: 78.64% |
| figs2-patterns-similar | agree, reproduced (assumed), with less margin than stated | 58: see section 2 |
| disc-isc-less-above-chance-than-cap | agree, reproduced | 61: 32/36 and 2 of 3, against 41/41 and 3 of 3 |
| fig4b-entropy-decreases | agree, reproduced | 67: rho = -0.826 |
| figs3-entropy-individual | agree, reproduced under reading (b), the figure's counts | 70: 13, 3, 20 |
| fig4c-alpha-increases | agree, reproduced | 73: rho = 0.818 |
| fig5-gain-isc-correlate | agree, not reproduced | 76: rho = 0.077, one-sided p = 0.33 |
| figs4a-gain-entropy-none | agree, reproduced, near threshold | 79: p = 0.070 |
| results-gain-entropy-none-within | agree, reproduced (assumed) | 82: 0 of 36 under (a); 1 or 2 under (b) |
| figs4b-isc-entropy-none | agree, reproduced | 85: p = 0.77 |

**Assumptions**
- **fig2b and results-gain-entropy-none-within (D1 (a)).** The assumption is stated and reasonable.
  - Cell 6 shows nine markers exactly 54.0 ms after the last sample in four Jaeger recordings.
  - Cell 7 shows the N1 trough at 106 ms in both studies.
  - For the Holtze study only the N1 supports it, and the record says so.
- **figs2 (judgement by eye).** The assumption is stated and reasonable, because the paper gives no measure.
- No other outcome needs the `assumed` mark. The main D1 (b) runs leave the other D1 claims unchanged.

**Claims file.** I found no place where it misreads the paper.

## 2. Sentences against the outputs

**Not supported**
1. **Cell 59:** "each component's best match has its own rank". The fig2 patterns note in the attempt record (figs2) says the same: "each component's best match in another set has its own rank".
   - Cell 58 prints, for all against left, component 2: [-0.82, 0.7, 0.22]. The component 2 of all participants matches the left group's component 1 (0.82) better than its component 2 (0.70).
   - The statement holds only for the one-to-one assignment that the code computes. With the code's filter order the two values tie at 0.74.
   - Suggested wording: "the best one-to-one assignment pairs components of the same rank; component 2 of all participants correlates more strongly with component 1 of the left group (0.82) than with its component 2 (0.70)".
   - My round-1 report said the maps agree rank by rank and missed this.
2. **Cell 59:** "component 2 sets the left ear against the front of the right ear". The cell 58 maps are labelled "front inwards". The strongest positive electrodes of component 2 on the right ear are at the top and outer side, which is the upper back.
3. **README:** "It takes about 51 minutes on four CPUs". Cell 85 prints 47.6 min. The 32 minutes for the nested cross-validation is correct (cell 32).

**Loosely worded**
- **README:** "two stored envelopes equal those computed from the audio". Cell 9 shows r = 1.000000 with differences up to 0.0006, so "agree" is the better word.
- **README:** "beep markers and block markers line up with the EEG response and the envelopes". Cell 14 supports this for the group, and 14 participants do not pass individually. The notebook says so and the README does not.
- **Cells 12 and 87:** agreement with the MATLAB sources "to rounding error" has no printed output. The text discloses that the comparison is not run there.

Every other number in the "**Result:" conclusions, Summary, README and outcome notes matches the outputs.

**Round-1 reasons in the attempt record.** They are accurate, mostly word for word, and all are marked as agreeing, which is correct. Two small points:
- The cell numbers quoted are those of the round-1 notebook and no longer match (for example, fig2a-asr is now cell 20, not 19). The record should say this.
- For fig5, the record omits my remark that the one significant version relies on the less supported D1 reading and a non-default memory setting. The outcome notes do name that combination.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, D1 decides two claims | Resolved. Cells 24 and 83, the Summary and the README state it. |
| B2, fig5 varies with preprocessing | Resolved. Cell 77 calls it a failure to recover the correlation and gives the interval. |
| B3, artifactual channels differ from the paper | Resolved. Cells 64 and 65 print the shares and state the mismatch. |
| B4, chance levels for the main variant only | Resolved. Cells 49 and 61 add the code's filter order, with the same result. |
| B5, cap EEG component count | Resolved. Cell 62 states the interpretation. |
| B6, Octave comparison without output | Partly resolved. The scope is now stated and cell 76 checks the decoder internally (largest difference 9.2e-13). The ASR port still has no printed comparison. |
| B7, alignment control | Unchanged and disclosed in cell 15. |
| C2 to C5, requested outputs | Resolved in cells 64, 7, 76 and 61. |
| C6, main figures of the paper | Still not available to me. |

**What remains that bears on a conclusion**
1. D1 is still an inference. It decides fig2b and results-gain-entropy-none-within, and only the authors can settle it.
2. The figs2 text needs the correction in section 2, items 1 and 2. The outcome can stand as a judgement by eye, but the all-against-left match for component 2 is weaker than the text says.
3. fig5 depends on filter order, ASR memory and D1 (rho from -0.013 to 0.327). fig3c-component-3 depends on ASR memory. Both are disclosed.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to `critical`. The four findings that carry a severity are supported by the cells they name:

| No. | Finding | Rating | Cell | Check |
|---|---|---|---|---|
| 1 | Delay undocumented | major | 7 | Supported. The window change is shown in cell 23. Major is right: applying the shift again changes a main analysis, and the paper's Methods alert the user to the delay. |
| 2 | Audio removed | minor | 9 | Supported. Ten audio files in 1.0.1 and none in 1.0.2, the version it names. |
| 3 | Markers after the recording ends | minor | 6 | Supported. One to three markers in each of four recordings, all at 54.0 ms. Cell 4 shows the selected blocks fit. |
| 4 | Event metadata | minor | 11 | Supported. `Calib_End` is undescribed, durations are in samples, and BIDSVersion is "v5.2". |

The other 12 findings concern the paper, the code or questions for the authors, and carry no severity.
