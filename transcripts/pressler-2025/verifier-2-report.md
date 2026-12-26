**Round 2 verification: DANDI:001789, `pressler-2025-01.yaml`**

I checked the stored outputs, code, three trace figures, claims file, README and attempt record. I did not open any NWB file or re-run the notebook.

The attempt record has 62 claims: 23 reproduced, 6 partially reproduced, 1 not reproduced and 32 blocked. 15 outcomes have `assumed: true`. The Summary and README tables match the record on every outcome and assumption flag.

## 1. Outcomes and assumptions

**I agree with all 62 stated outcomes**, with a reservation on one.

- **fig4f-ccpa-prefers-landd (changed from reproduced to partially reproduced).** I accept this, but the record should explain two things.
  - The criterion (as fig4e) defines only "reproduced", at p < 0.05. It has no partial route, and p = 0.053 read strictly is "not reproduced". The case for partial is that LANDD is lower in 4 of 4 GCs and the five GCs filed under Figure 4f give p = 0.039 (cell 86).
  - The outcome turns on pooling the noise of both cell sets. The Figure 4d cells, the only ones this claim uses, have a noise ratio of 1.00. Their own threshold would be 0.25 mV (cell 51), where p = 0.034. The record discloses both numbers but does not connect them.

**Assumptions.** All 15 are stated.

| Claims | Assumption | Reasonable? |
|---|---|---|
| fig1f, fig1ef, fig9c, fig9d | All deposited sweeps | Yes. Cell 12 supports it. fig1ef would become not reproduced with the last half. |
| fig2c-apv | Control against CCPA + APV | Acceptable. It was chosen with the printed T known, which the record says, so the match in T is weak evidence. |
| fig2d | No leak subtraction | Yes. One of the leak-subtracted variants gives p = 0.028. |
| fig2e-apv | Return to baseline | Yes. |
| fig4b, fig4d, fig4e, fig4f | 0.30 mV threshold | Yes as a stand-in, and the history is disclosed. It decides fig4f. |
| fig5e | Any evoked EPSP counts | Yes, the only usable reading. The conclusion correctly says these are not LANDD EPSPs. |
| fig7c (three claims) | Last half of the CCPA sweep | Yes. The comparison with MCs is marginal. |

**Claims file.** Every quote in it matches the paper's text. I found no misreading of the paper.

## 2. Sentences the outputs do not support

**Notebook conclusions**
1. **Cell 62, and the fig3c notes:** "The cell with most sweeps, 15Aug16-F, shows the same split (1533 mV/s and 100%, or 1003 mV/s and 60.7%)."
   - The tolerance is 81.3 to 99.3% (cell 60), so 100% is outside it. On the first pulse this cell misses both values. The outcome does not change.
2. **Cell 28:** "In the last half of the sweeps both slopes differ (p = 0.038 and 0.046), and so does the regression slope on percent of control (p = 0.015)."
   - p = 0.015 is for all sweeps. The last-half value is 0.0016 (cell 27). The fig1ef notes have the same ambiguity.

**Other notebook text**

3. **Cell 14:** "Every condition of the evoked responses holds one to a few sweeps, close together."
   - Cell 12 shows this for Figures 1E and 9C only. Figure 5E has 5 to 9 trials per condition (cell 71), and one Figure 3C cell has 31 sweeps (cell 60).
4. **Cell 53** leaves out two printed results from cell 52.
   - Raw-trace SD in quiet windows is 36 uV in granule cells against 17 uV in the blocked cells.
   - With 20 or 40 EPSPs/s added, the detector at 0.30 mV counts 12.5 of 14.9 and 21.1 of 29.6. The text reports only the 5/s case, where 3.6 of 3.7 are counted. Control rates are 16 to 18/s, so control events are probably undercounted more than drug events.
5. **Cell 0:** "one file per cell or pair." **README:** "recordings from 149 cells or pairs."
   - Cell 8 shows one granule cell in two files. 149 is the number of files.

**Attempt record**

6. **fig6b notes:** "The only depolarizing current steps longer than 10 ms are nine 300 ms steps". **fig7d notes:** "no MC or eTC has a depolarizing current step longer than 10 ms."
   - Cell 13 also prints 68 Figure 3A sweeps with a waveform command whose longest depolarizing pulse is 12.3 ms. It does not say which cell of the pair received it. Both claims stay blocked.
7. **Finding 1:** the sweeps "show nothing at the stimulus."
   - In cell 5 the 502-sweep average has a 0.017 mV step within the window around 4 s, against an SD of 0.0009 mV. This is far too small to be a recording, but "nothing" is too strong. My round-1 wording had the same fault.
8. **Finding 6** names cell 4, which shows the stimulus times.
   - Cell 4 does not show that the descriptions name no blockers. Cell 10 does for DNQX and gabazine, but it prints `'apv' ... True`. The sentence should be limited to the Figure 7C files.
9. **Finding 5** names the cells "cell2_D2" and "GC_D2". Cell 8 prints neither "GC_D2" nor "cell2_D2", only the file names and the sweep names.

**Summary (cell 100).** The counts and statements are supported. It omits two dependences: fig4d would be partial at 0.1 mV, and fig9c would be partial with the last half and the whole-period baseline.

**README.** The table, the blocked counts (twelve and twenty) and the run time are supported.

**My round-1 reasons.** All 62 are stated faithfully, in my words or close to them. The labels "fragile", "marginal", "weak evidence", "low confidence" and "threshold-dependent" are kept. "See B2", "B3" and "B7" point to sections of my report, which the record names.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Threshold set on mitral and tufted cells | Resolved as far as the data allow. Granule cell noise is measured, known events are added and traces are shown. |
| 2. Leak scale | Resolved. It is 7.0 in four Figure 2C cells and 14.0 in two. The scaled variant still gives p = 0.028 from 2 ms. |
| 3. fig5e cells do not meet the selection | Resolved by disclosure. |
| 4. Last-half readings for fig5c and fig5e | Resolved. Both outcomes hold at the threshold used. |
| 5. fig1ef overstated | Resolved, apart from the p-value in item 2 above. |
| 6. `rise_slope` | Resolved in the code. |
| 7. Biased reading (b) in Figure 7C | Resolved. |
| 8. Peak without the spiking cell | Resolved. |
| 9. Impossible latency | Resolved. |
| 10. MC and mTC label | Reported as a finding. The files cannot settle it. |
| 11. Fixed text on sweep gap | Resolved. It is now computed, 9 to 11 sweeps. |
| Unchecked: other arrays, stimulus times, current steps | Resolved, apart from the 12.3 ms waveform pulses. |

**What remains that bears on a conclusion**
- **fig4f** depends on pooling noise across the two cell sets, and its criterion has no partial outcome.
- **fig4b and fig4d** depend on the stand-in for the visual check.
- **fig1ef** is not evidence that APV leaves the slope unchanged. The text says so.
- **fig7c-etc-larger-than-mc-mtc:** the like-for-like variant (lowest 1 s in both conditions) gives p = 0.051 against MCs (cell 91). The conclusion and notes do not mention this.

## 4. Critical findings

**No finding is rated `critical`.** None gives `fixed_in`, and all eight data findings name the only published version.

I would rate one part differently:

- **Finding 5 (duplicate sweeps, `major`; cell 8): split it.**
  - **Two-file part: `critical`.** Cell 8 shows 11 identical sweeps of 06Jun16 in two files, filed under Figures 3A and 3B. This is one recording deposited as two. The record itself says nothing states that they are the same cell. The only hint is the shared date and session letter in the file names.
  - **Within-file copies: `major` or lower.** The 188 other copies repeat within one file and can be found by comparing sweeps.
  - **Possible understatement.** Six of the seven Figure 3B files share date and session with the six Figure 3A pairs (cells 48 and 55), and the code in cell 55 matches them as the same recordings. Up to six granule cells may therefore be in two files. Only one is shown by identical sweeps, so the cell identifiers should be checked.

I agree with the other data ratings:

| Finding | Rating | Comment |
|---|---|---|
| 1. Command potential stored as the response (cell 5) | major | Blocks twelve claims, but flat traces make it evident. |
| 2. Missing experiments (cell 10) | major | Supported. |
| 3. Figure 2E cells labelled MC (cell 7) | major | Would be critical if the authors confirm the label is wrong, since the files do not reveal it. |
| 4. Slow EPSPs in Figure 5E (cell 72) | major | Supported: 29 EPSPs, 59 to 748 mV/s. |
| 6. Stimulus metadata (cell 4) | minor | See item 8 above. |
| 7. Placeholder metadata (cell 11) | minor | Supported. |
| 8. Two cells at 5 kHz (cell 9) | minor | Supported. The stored rate is correct. |
