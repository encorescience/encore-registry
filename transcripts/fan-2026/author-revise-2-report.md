No outcome changed. The round-2 verifier agreed with all 41 outcomes (27 reproduced, 6 partially reproduced, 5 not reproduced, 3 blocked), and I found no reason to propose a change, so the record has no `proposed` entries. The fresh run of `python tools/entry.py all entries/fan-2026` passed all three notebooks, and `check` reports 0 errors. The numbers the corrected text uses are unchanged in the new run.

**What I corrected** (in `reproduce_fan_2026.ipynb`, the README and `attempts/fan-2026-01.yaml`):
- **Same-condition variant:** it would change four outcomes, not three. figs1a would become reproduced (counts 269, 116, 100, all within tolerance), alongside figs5a, fig3j and figs3ef. Fixed in cell 113, the Summary (cell 115), the README and the figs1a notes.
- **PCA window (Summary and README):** they now keep the two windows apart.
  - The other Methods reading (baseline+10s) changes only figs5a.
  - The code's window, which the claims file treats as a variant, would change five outcomes: figs5a and fig3j would not be reproduced, and fig2h, figs3ef and fig4gjm-flexible would be partially reproduced.
  - The verifier named only figs3ef and fig4gjm-flexible as extra changes. I checked every PCA claim's output and added fig2h (NaCl p = 0.78) and fig3j (p = 0.054).
- **figs4a (cell 42 and notes):** the sentence contradicted itself. It now states the result under the two Methods readings, and then the code's window separately: there N-Q is significant with Euclidean distances under all five seeds, but not with the own-axis distance under the claim's seed.
- **fig2h:** cell 48 and the notes now say the claim also holds under the baseline+10s window (NaCl p = 0.034).
- **fig4fil:** cell 87 and the notes now say the palatability absence fails under the code's window (r = +0.119, p = 0.0196). The outcome is still not reproduced.
- **fig4gjm-flexible:** cell 92 now gives the angle p as ≤ 0.002 under the Methods readings and ≤ 0.003 under the code's window.
- **README table:** the figs1a/figs1b row was wrong for figs1b. It now says the tonic palatability share and count and the control share miss tolerance.
- **Verification round 2 recorded:** one entry per claim with `agrees: true`, the verifier's outcome, its reason from the report and my response. No finding is rated `critical`, so the round has no `findings` list.

**Not done:**
- **MATLAB was not run.** The verifier still lists the time-factor assumption and fig3a's dependence on a single seed as open. Neither can be settled here, so both stay recorded as an assumption and `seed_sensitive: true`.
- **No new reader questions.** The verifier reported no place where the claims file misreads the paper.
- **Decoding runtime not updated.** The decoding notebook took 50 minutes this time, against the 34 stated in `entry.yaml` and the README. It is still under the 60-minute limit. I left the figure alone because editing `entry.yaml` would force another 75-minute run.
