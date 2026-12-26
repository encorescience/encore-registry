The round 1 revision of `tang-2016-01` is finished. The entry re-ran cleanly with 0 errors, and every conclusion matches the new numbers. The 43 claims now stand at 14 reproduced, 11 partially reproduced, 12 not reproduced and 6 blocked. The verifier agreed with 39 of the 43 original outcomes.

**The four disagreements**

| Claim | Before | Now | Why |
|---|---|---|---|
| fig1d-rf-centres | reproduced | partially reproduced | The paper's sentence joins both ranges, and only 48.1% of units meet both. |
| dsos-noncircular | partially reproduced | not reproduced | The count must be exactly 3 and is 4. One failed stored fit decides it; replacing that fit gives 3. |
| fig1e-circular-fields | partially reproduced | kept | Most fields are circular in every variant, but 66.5% narrowly misses the 67.6% lower bound. Replacing the 11 failed stored fits gives 70.3%, within tolerance. |
| fig9c-mostly-transient | reproduced | kept, resting on an assumption | The verifier was right that the onset rule is biased: random spikes with no response pass in about 91% of units. With the onset taken from half the presentations and the index from the other half, random spikes give 48% to 50% and the real units 95.4% to 98.5%. |

Both kept disagreements are recorded for round 2.

**Added or corrected**
- **ON/OFF comparisons:** all 52 readings of the six measures are now shown, and none differs with the main polarity. The result is still fragile, since orientation selectivity has p = 0.051.
- **Temporal frequency:** with the peak left free in the fit, no unit changes type and no test changes.
- **Contrast gain:** the notebook now counts fits at their bounds and those extrapolated below the lowest contrast tested. The claim still fails without the extrapolated ones.
- **fig10b-on-lower-c50:** this is now marked as resting on the assumed polarity. One reading loses the difference (p = 0.30) once extrapolated values are removed.
- **Evoked rate:** the near match the verifier noticed is now discussed, along with why it is not the paper's measure.
- **Dataset files:** the README and `samplePlots.m` are printed in full. Neither gives a contrast-type rule, a unit location or the grey period used. This added `pypdf` to the locked packages.
- **Findings:** four statements were extended; their order and severity are unchanged.

**Not done**
- **Question for a reader:** I added none, because the verifier found no misreading that changes an outcome. The paper's own wording supports the claims file on the one inference it questioned.
- **Figures and other lags:** I could not compare with the paper's figures because no images were supplied. No other lag of the receptive field average is in the file.

**Checker conflict:** `tools/entry.py` rejects the `/tmp/dryad` path that `docs/archives/dryad.md` tells entries to use. As in the author run, the check passes only with `ENCORE_LOCAL_DATA=/tmp/dryad/b2t22/2614` set; without it, it reports one error. The tool or the guide needs fixing.
