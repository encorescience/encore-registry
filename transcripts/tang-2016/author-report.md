The attempt on `tang-2016` is finished and the notebook runs cleanly, but **`python tools/entry.py check` fails with one error, and CI probably will too.** The check rejects the staged Dryad path that the docs tell notebooks to read (point 1 in section 3). Of 43 claims, 15 are reproduced, 11 partially reproduced, 11 not reproduced and 6 blocked.

## 1. Outcomes

An asterisk marks an outcome that rests on a stated assumption.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| unit-yield | partial | 185 units; the 4 excluded are not in the file |
| on-off-proportions | reproduced | 87 ON, 98 OFF (90, 95) |
| fig1d-rf-centres | reproduced | 73% and 66% per axis; 48.1% with both at once |
| fig1e-circular-fields | partial | 66.5% (75.1%) |
| rf-radius | partial | median 6.4 deg, max 11.4, 4 above 10 deg (6.5, 11.5, 5) |
| spontaneous-below-5 | reproduced | 80.5%, median 1.98 (80.5%, 2.0) |
| fig2a-evoked-rate | not reproduced | median 12.1, max 43.8 (7.3, 35) |
| evoked-above-spontaneous | reproduced | 185 of 185 (183) |
| fig2b-evoked-slope | not reproduced | 3.27 (2.25) |
| sf-well-fitted* | reproduced | 85 (92) |
| sf-low-pass-half* | reproduced | 47.1% (51.1%) |
| fig3b-preferred-sf* | reproduced | 0.034 (0.035) |
| fig3c-cutoff-sf* | reproduced | 0.149 (0.16) |
| tf-well-fitted | reproduced | 61 (58) |
| tf-tuning-types | not reproduced | 57 band-pass, 3 low-pass, 1 high-pass of 61 (49, 4, 5 of 58) |
| fig4-bandpass-cutoffs | partial | high50 5.8, bandwidth 5.1, low50 0.55 (6.0, 4.7, 1.4) |
| fig4e-preferred-tf* | partial | median 3.03 Hz (3.2), wider range |
| fig5-low-high-pass-values | partial | 5 of 9 values paired; cell counts differ |
| fig6c-mostly-linear | not reproduced | 41% (95.6%) |
| table2-linearity-index | partial | 0.86 all, 1.37 DS/OS (13.66, 45.6) |
| dsos-linear | not reproduced | 5 of 9 (8) |
| contrast-well-fitted | partial | 131 tested, 104 well fitted (131, 128) |
| fig7ad-contrast-response-types | blocked | methods underspecified |
| contrast-all-increase | reproduced | 104 of 104 |
| fig7e-contrast-gain | not reproduced | 38.5 per unit contrast (0.98) |
| fig7f-c50 | not reproduced | 0.36 or 0.41 (0.51) |
| fig8-selective-cells | partial | 9 cells, 6.6%; 8 DS, 3 OS, 2 of them both (7, 2) |
| fig8cd-median-indices | reproduced | 0.0717, 0.1332 (identical) |
| dsos-noncircular | partial | 4 of 9 (3) |
| fig9c-mostly-transient* | reproduced | 98.5% (95.3%) |
| fig10a-on-higher-gain | not reproduced | no difference |
| fig10b-on-lower-c50 | partial | 0.33 against 0.39, p = 0.044 (0.47, 0.56) |
| fig10c, fig10d, fig10f | not reproduced | no significant difference |
| fig10e-high50-comparable* | reproduced | p = 0.73 |
| on-off-overlap-size-rates* | reproduced | 0 of 3 measures differ |
| on-off-other-properties-comparable* | reproduced | 0 of 6 measures differ |
| fig11 claims (5) | blocked | data missing |

## 2. Findings, assumptions and questions

**Dataset**
- **Shared spikes (critical):** in six pairs of units from the same session, 45% to 78% of the smaller unit's spikes coincide with the other's within 0.5 ms. Chance would give about 1%. This is consistent with one neuron's spikes being split across two units.
- **Mislabelled contrast fields (major):** `c_gain` and `c_c50` hold raw fit parameters, not the contrast gain and C50 the Methods define.
- **Missing data (major):** there are no unit locations, ON/OFF labels or temporal frequency fits.
- **Minor:**
  - 42 units had 1.0 s flicker, not 0.6 s.
  - 11 stored receptive field fits are degenerate.
  - 137 units have direction indices (paper 129), and the names hold 17 mouse numbers (paper 20).

**Paper**
- **Fit rule:** the printed 92 and 128 well-fitted units are not those explaining 95% of the variance. They match exactly the stored curves whose squared error on peak-normalised rates is below 0.05.
- **Contrast gain and C50:** the printed means match the raw parameters over 87 of the 128 units.

**Assumptions**
- The spatial frequency fit has no sign bounds on `kc` and `ks`.
- Band-pass means the fitted peak lies inside the tested band (used for fig4e).
- The flicker response starts at the 50 ms bin with the largest rise.
- ON or OFF is the sign of the largest deviation in the receptive field map.
- For fig10e, the reading closest to the other printed means is used; for ON/OFF overlap, no significant difference counts as overlap. Both come from the claims file.

**Questions for the authors:**
- How was F1/F0 scaled?
- How was the evoked rate computed?
- Were the fits bounded?
- What rules defined the tuning and contrast types, and how was the 50% amplitude measured?
- How was flicker onset found?
- Which units enter Figure 10C to 10F, and how was polarity read?

I asked a reader nothing.

## 3. Protocol points

1. **Staged path rejected.** `docs/archives/dryad.md` says notebooks read `/tmp/dryad/...`, but the check forbids any quoted `/tmp/` path. I left the path visible in `lgn.py` and did not disguise it. With `ENCORE_LOCAL_DATA` set to the staged folder, the check gives 0 errors. The tool needs an exception for staged archives.
2. **"Do not read local paths"** (step 3) also conflicts with staged archives. I followed the Dryad page.
3. **Digest type.** The Dryad page says staging checks SHA-256, but this file list has only MD5. I recorded both.
4. **Readings that disagree.** Reader step 3 says a match under any listed reading of a reported number counts as reproduced; author step 1.6 says to adopt one as an assumption. I used the first for fig1d and the second where a method choice decided the result.
5. **No rule for a partial match** in some criteria (dsos-noncircular, contrast-well-fitted, fig1e). I used partial when part of the finding held, and gave the reason in the notes.
6. **The authors' apparent rule differs from the paper's wording**, and the protocol doesn't cover this. I kept the criterion and showed their rule as a variant.
7. **Partly shared units.** The protocol covers whole duplicate recordings only. I kept all units and repeated some of the results without five of them; those moved little.

## 4. Runtime and failures

- The notebook takes about 55 s from a clean environment, and the whole run took about 35 minutes.
- The path check above is the only failure left.
- The handover files are in `executed/tang-2016/handover/`. Nothing is committed.
