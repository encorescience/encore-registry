# Verification report, round 2: doi:10.7554/elife.70068 against ds004010 v1.0.0

The record holds 39 claims: 24 reproduced, 6 partially reproduced, 5 not reproduced and 4 blocked. I agree with all 39 outcomes under their criteria, some only with the reservations below. The main round-1 problem, unused author data, is resolved.

Points that still need correcting:
- "The difference comes from the EEG side" is wrong for two claims.
- The PLS notes omit that the toolbox version read is not the one the authors used.
- The two response-speed measures are opposite in sign by construction.
- The authors' own fits fail the alpha/exponent claim when the script's alpha range is used. This is not said.

I read the code and printed outputs and re-ran nothing. `docs/protocol.md` was not supplied, so I could not check statements that cite it, such as "protocol, step 3".

## 1. Outcomes and assumptions

**Agree without reservation**
- **Reproduced:**
  - link-osf-trials
  - fig2c-visual-more-accurate
  - all four fig3b claims
  - both fig4a electrode claims
  - supp1 and supp2
  - both single-subject claims
  - fig4b-interaction-topographies
  - fig4b-visual-attention-no-improvement
  - fig4s7
  - methods-am-exponents-uncorrelated
  - both fig3s1 claims
  - alpha-attention-main-effect and alpha-attention-roi-interaction
- **Blocked:** the four anaesthesia claims.

**Agree, with a reservation**

| Claim | Outcome | Reservation |
|---|---|---|
| link-osf-epochs | reproduced | Cell 24: 24 of 24 pass, by a wide margin. The thresholds were written after the fit was seen, which the notes say. |
| fig3a-attention-clusters | not_reproduced | Main p = 0.073 and 0.202 (cell 47). Fragile: reading b gives both clusters below 0.05 in `fixed` (0.043, 0.041) and with the script's 7 to 13 Hz alpha range (0.031, 0.040). The conclusion names only voltage. |
| fig4s1-erps-do-not-track-exponents | not_reproduced | I drop my round-1 disagreement. The claim's seed gives 0.049 and current density is clear (0.002, 0.008). For voltage it is a coin-flip: three of five seeds are above 0.05. Cell 129 prints that p-values are per tail; the conclusion does not. |
| fig4s6-exponent-models-fit-better | partially_reproduced | On the authors' own fits, reading (a) holds for visual against low-frequency power and fails for both auditory comparisons (cell 90). The main reading shows a different pattern. This is not mentioned. |
| alpha-and-exponent-attention-effects-uncorrelated | not_reproduced | See section 2, item 3. |
| fig4s3-trf-shapes | partially_reproduced | Lags and scaling remain guesses, and are stated as such. |
| fig4s4-backward-model-visual-only | reproduced | Auditory p = 0.076 at ridge 1000. At 1e5 both modalities are significant, which would be partial. |
| fig4s5-canonical-trf-predicts-exponents | reproduced | Holds under one of the two readings, as the criterion allows. Only one ridge value and one lag range were run. |

**Outcomes with `assumed: true`**
- **fig4s2 and fig4b-auditory (0.5 Hz):** stated, and defensible as "Methods first".
  - The notebook largely answers its own question to the authors. The deposited fits give the printed 9940 observations, t = 4.24 and 4.10, and d = 1.03, 0.79 and 0.49. The `quarter` reading matches those fits with a median difference of 0.000 (cell 27).
  - The reported results therefore almost certainly use 0.25 Hz. The two outcomes should not be read as evidence against the paper.
- **fig4s1 and fig3s1-Cz (voltage, 0 to 600 ms):** stated and reasonable; the claims file sets it.
- **fig4s6, both claims (chi-squared with one degree of freedom, choice of reading):** stated and reasonable.
- **fig5a-pls-latent-variable (Methods behaviour, rotated permutations):** I agree in the formal sense only.
  - The rotation is an assumption that decides the outcome: p = 0.027 with it, 0.214 without. Neither the paper's Methods nor the criterion mentions it.
  - The script's behaviour gives 0.070, which would also change the outcome.
  - The support for the rotation is overstated (section 2, item 2).
- **fig5b and both fig5a correlation claims:** partial is right. See section 2, item 4.
- **fig4s3, fig4s4 and fig4s5:** stated and reasonable.

**Claims file**
- I found no misreading of the paper that changes an outcome.
- Its header is out of date. It says "No data were looked at" and that component wyzrg was "seen by name only and not opened". Yet link-osf-epochs was written after its fit was seen, and the `checks` log does not record the addition.

## 2. Sentences the outputs do not support

**Bearing on a conclusion**

1. **"The difference comes from the EEG side."** (attempt record notes)
   - It is wrong for **fig4s6-alpha-visual-one-electrode**. The authors' own fits fail in the same way, with 32 and 15 electrodes including POz (cell 93).
   - It is unsupported for **fig3a**. The authors' own exponents never give both clusters below 0.05 with the claim's seed (cell 47).
   - It is supported for fig4b-auditory (0.026 with the deposited fits, cell 76). For the alpha/exponent correlation it holds only with the 8 to 12 Hz range.

2. **"The toolbox rotates each permuted solution to the original one"** (cell 99, record notes, finding 17) and **"run as in the paper"** (README).
   - The docstring in `stats.py` says the version read accepts cormode 0, 2, 4 and 6, while the script sets 8, "so the authors used another version".
   - The notebook, README and record never say this. The record's `inputs` even calls it the toolbox "that MAVIS_run_PLS.m calls".
   - Finding 17 should be conditional on the authors' version rotating in the same way.

3. **"With the authors' own exponents and peaks no electrode passes"** (cell 117, record).
   - This is true only for 8 to 12 Hz. With 7 to 13 Hz, cell 116 gives a lowest p of 0.037 and four electrodes (TP10, Pz, C2, P2).
   - The criterion takes its method from the main script, and that script uses 7 to 13 Hz.
   - The record's deviation "The test also holds in millimetres, with voltage and with both parts on one scale" is also wrong for this claim. All three variants have significant electrodes.

4. **"It also goes with slower auditory responses (-0.36…), where the paper has no significant relation"** (cell 108), and the paired speed results in cell 105.
   - Under the Methods' behaviour (cell 96), the residuals come from one regression over both modalities, with a constant. They sum to zero in each participant.
   - Mean auditory and visual speed therefore always have opposite signs. This explains the mirrored values: 0.56 and -0.55, -0.36 and 0.36, and -0.44 and 0.44 with the deposited fits.
   - The two speed correlations are one result, not two, and the "extra" auditory relation follows from the construction. The outcomes stay partial, but the text should say this.

5. **"The outcome rests on the resolution."** (cell 77)
   - This is incomplete. At 0.5 Hz, `recording` gives 0.046 and 0.042, `events` 0.016 and 0.012, and `attended` 0.050 and 0.042 (cell 76).
   - The result is fragile in general, not only to resolution.

**Not bearing on a conclusion**

6. **"Every claim shows the result under variants of these choices, among them the authors' own exponents"** (cell 0), and the README's "The notebook shows every claim under variants… with the authors' own exponents, and with ICLabel's cleaning". This is false for:
   - the evoked potentials, which have no deposited variant (cells 123, 126, 129)
   - the response functions, which have neither (cells 132, 135, 138)
   - fig2c and the stimulus correlation
7. **"Auditory exponents have no cluster (lowest p = 0.23)"** (cell 130). Clusters form; none is significant. The same cell also states the outcome twice.
8. **"Against the previous trial's stimulus no participant passes."** (cell 136). True at ridge 1000 only. One visual participant passes at ridge 1, and one auditory and two visual at 1e5 (cell 135).
9. **"…at a ridge parameter of 1000 or less, with lags from 0 to 500 ms, 0 to 300 ms or 0 to 800 ms"** (cell 133). For the last two ranges only 1000 and 1e6 were run.
10. **"Above the paper's range of ridge parameters the peak is at 212 to 224 ms"** (record response, fig4s3). At 1e4, also above the range, the peak is at 4 ms (cell 132).
11. **"No electrode passes Holm correction."** (cell 74). True for the main reading. In `volt` one electrode passes in each modality (cell 73).
12. **"In all 24 participants those are in the usual electrode order"** (cell 17, finding 3). No output prints this. It rests on an assertion in `mavis.py`.
13. **"give every other printed estimate"** (finding 18). The trial-number coefficient is never printed. The others match the supplementary tables.
14. **"state an average reference the data do not have"** (cell 140). Cell 18 tests participants 7 and 28 only, and prints the sidecar of 7 only.
15. **Omission in cell 124.** The Oz effect is not confined to 80 to 150 ms. Significant points run from 16 to 596 ms, and from -362 ms over the long range (cell 123), so part of the difference precedes the stimulus.

All other result sentences, the Summary, the README and the record notes match the outputs. The outcome tables in the README and cell 140 match the record.

**My round-1 reasons:** all 38 are quoted word for word, with my outcomes. The three `agrees: false` entries (fig3b interaction, fig4s1, fig4s4) fit my report.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, authors' data unused | Resolved. The analysis starts from their epochs, and the deposited fits are a variant. |
| B2, PLS test invalid | Resolved in substance: 82% false positives with rotation, 4% without (cell 98). The toolbox-version caveat is missing. |
| B3, exponents differ from the authors' | Resolved. Median r is 0.95 against 0.44 with ICLabel (cell 27). The Cz intercept and the resting-exponent effect remain unexplained, and this is said. |
| B4, small margins | Resolved for the fig3b interaction and the visual single-subject claim. 10,000 permutations were added for fig3a and fig4s1; both remain borderline, and this is said. |
| B5, ridge scale and lags | Resolved for fig4s3. Lags were not varied for fig4s4, and neither lags nor ridge for fig4s5. |
| B6, alpha units | Resolved. |
| B7, bins counted 1 to 4 | Resolved. |
| B8, channel order | Resolved in code, but not shown in an output. |
| B9, rejected trials | Resolved (cells 8 and 9, finding 15). |
| B10, `data: dataset` label | Left as is, with a reason. Acceptable. |

**What remains and bears on a conclusion:**
1. The PLS rotation rests on a toolbox version the authors did not use.
2. The two speed measures are opposite in sign by construction (fig5a claims, and the behaviour entering fig5a-pls and fig5b).
3. "The difference comes from the EEG side" is wrong for fig4s6-alpha and unsupported for fig3a.
4. The alpha/exponent correlation fails on the authors' own fits with the script's 7 to 13 Hz range, and this is not reported.
5. fig4s2 and fig4b-auditory follow 0.5 Hz, although the notebook's evidence points to 0.25 Hz for the reported results.

## 4. Critical findings

One of the 19 findings is rated `critical`.

**Finding 1 (target and catch times rounded to whole seconds):** the named cell, `finding-target-times`, is cell 12, and it shows what the finding states:
- 20,731 events lie within 21 ms of a whole second, and 100.00% equal the schedule rounded to a second.
- Event minus schedule runs from -495 to 508 ms.
- Measured from the events, response times of hits have an SD of 0.308 s and 11.4% are below 150 ms. From the schedule these are 0.185 s and 0.8%.
- Response times are less spread from the schedule in 24 of 24 participants.

One sentence is only partly shown: "Nothing in the dataset says that the times are rounded". Cell 19 prints just the first 400 characters of the events sidecar.

**Rating:** `critical` is right. The times look plausible, no printed output flags the rounding, and target-locked or response-time analyses come out wrong. A careful user could notice the whole-second values, but not the true times. The finding gives no `versions` or `fixed_in`, so there is nothing to check there.

I would not raise any other finding to `critical`.
