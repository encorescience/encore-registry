There was one open question. I changed the claims file to answer it.

**fig1e-peak-frequency: changed.** The search for the spectral peak had no upper limit, so it could pick up the respiratory peak near 2.5 Hz. That misreads the paper. The peak the paper reports belongs to the low-frequency oscillations, which its Introduction places "notably below cardiac and respiratory rates". So both readings in the criterion now look for the peak below 1 Hz:
- (a) all CWT frequencies below 1 Hz;
- (b) 0.1 to 1 Hz.

The 1 Hz limit comes from the Introduction's "Cerebrovascular dynamics at frequencies below 1 Hz". The expected value (0.25 ± 0.025 Hz) and the reproduced and partially reproduced conditions are unchanged. The question now has its `answer` and `answered: 2026-12-10`.

`tools/claims_check.py` reports 0 problems across all 22 quotes, and both YAML files parse. Only `claims/bressan-2026.yaml` and `questions/bressan-2026.yaml` are modified, and nothing is committed or pushed.
