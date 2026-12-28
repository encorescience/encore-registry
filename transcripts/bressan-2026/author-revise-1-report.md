I worked through all of the round-1 report. The entry was re-run with `python tools/entry.py all entries/bressan-2026`: it passes in 91 s, and the checks give 0 errors. The conclusions, the summary, the README and the attempt record all match the new numbers. Round 1 is recorded under `verifications` for all 22 claims. Nothing is committed.

**Outcome changes**
- **fig3c-genus-stim-vs-baseline: partially reproduced → not reproduced (still marked as resting on an assumption).** As the verifier asked (point 1), Model 2's age covariate is now the age in days, worked out from the whole weeks and the exact session dates (`vop.age_in_days`), not 7 times the weeks. With that change the GENUS Stim estimate is 0.118 with p = 0.0500 (0.05003), which is not below 0.05, so the criterion's test fails. The notes say the result sits right at the threshold. Under two of the readings p is 0.048, and two of the three ways of handling the interpolated Stim series would reproduce the claim.
- **fig2d: kept as not reproduced; the verifier said reproduced.** The disagreement is recorded. The whole Stim hour stays the adopted reading for every claim that uses Stim (point 2), and the notes and notebook now set out the paper's support for that choice. One new result: the Control peak near 0.05 Hz comes entirely from the 19 Control Stim series that were interpolated from 2 Hz.
- All other outcomes are unchanged.

**Added or corrected**
- **Interpolated Stim series (point 3).** The notebook now runs three checks:
  - The 23 Stim series recorded at 10 Hz were reduced to 2 Hz and interpolated back. Their VOP rose by 7% on average, so on the real data interpolation raises VOP, which contradicts the verifier's synthetic test where it fell about 6%.
  - Model 2 was refitted with an indicator for interpolated series, without those series, and with every Stim series at 2 Hz.
  - The Control results are split by interpolation.

  Without the interpolated series, the GENUS-minus-Control Stim contrast drops below its tolerance (0.153) and the sex p-value becomes 0.039. The notes on fig3c-genus-vs-control-stim and fig3d-sex-vop-ns now say this.
- **Interpolation detector (point 4).** The verifier was only half right. The deposited series really give 0.6, not 0.8, because the 2 Hz samples fall between the 10 Hz grid points, so each one bends two neighbouring second differences. The docstring now explains both cases, and the notebook prints the pattern.
- **Other report points, all printed now:**
  - FFT peaks taken as local maxima: same result (point 6).
  - Group-mean spectra at the grid points near the peak: the fig1e outcome does not depend on the grid.
  - Sex coefficient to five decimals: −0.04547.
  - The 90% "within 10%" threshold is now labelled as this attempt's own (point 5).
  - Conclusions are split into separate `**Result:` cells, so the handover now removes all of them (point 8).
- **Partial looks at blocked claims (point 7), shown as context only:**
  - Within-mouse slope of VOP change on days between sessions: −0.00142 per day, p = 0.25.
  - Whole-window change in the oscillation maps at 30 min: +7.7% in GENUS, +2.5% in Control.

  Both stay blocked. The maps' Stim change does not match the ROI series, so the Stim maps may cover a different part of the hour; the notes say so.
- **Record:** findings 1 and 10 updated, with a new question for the paper's authors: which Stim recordings were made at 2 Hz, since the paper says 14 and the dandiset has 26.

**Not done**
- No reader questions were added to `questions/bressan-2026.yaml`, because the verifier found no place where the claims file misreads the paper.
- There is no `findings` entry for round 2, because no finding is rated critical.
