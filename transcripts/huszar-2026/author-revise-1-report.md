The round 1 revision is done: every point in the verifier's report is fixed or answered. The entry ran clean in 105 minutes, its check passes, and all 47 tested outcomes match the record. Nothing is committed.

One test in the repository's suite fails: `test_every_attempt_has_a_page_under_its_paper_naming_the_dataset_versions_it_used` in `tests/test_build_site.py`. It looks for a line about this attempt on the site page for 000552. It fails the same way with my changes removed, so I left it and the site code alone. The other 297 tests pass.

**Outcomes**

There are now 27 reproduced, 7 partially reproduced, 13 not reproduced and 10 blocked.
- **`fig6c-ca1-not-ca3`** is the only change, from partially reproduced to not reproduced. The verifier noticed that the decoders used an active set of 1000 points where MATLAB uses 2000. With that corrected, the CA1 effect under the claim's seed includes zero. The other four seeds still give partially reproduced.
- **`figs7d-convergence-coordination`** stays partially reproduced and no longer changes with the seed.
- The verifier agreed with every outcome in the first record, so there is no disagreement to record.

**Corrected**
- All decoder results were recomputed with the right active set.
- Light-responsive cells were matched to light sources by name, which was wrong. The names leave out CA3 shanks in 17 of the 21 sessions with pulses. All 219 labelled cells in those sessions now have a latency.
- The text now says that "none significant in both rests" holds by construction in `fig3a`. It also states which partial outcomes follow my own rule, because the criterion defines none.

**Added**
- **Baseline of the importance weights:** numerical zero now runs under all five seeds. It would make `fig6a` reproduced, but `figs6b`, `fig6c` and `figs7d` not reproduced. I kept the baseline in the paper's code.
- **Speed:** a new notebook, `speed.ipynb`, repeats 20 claims with speed computed from the positions. Only `figs7d` would change, to reproduced.
- **Connections:** rates are given by session, shank and region, with controls. The excess is mostly between cells on the same shank.
- **Other checks:**
  - a paired test for `figs1gh`
  - repeated random draws for `figs1ij`
  - a within-probe control for remapping
  - values per session for pooled pairs
  - variants without session 2_221102
  - partial tests of two blocked claims
- **Record:** it now has the verification round for all 57 claims and two new findings: the light-source names, and the paper's lab-server address, which no longer leads to the data.
- **Reader questions:** `questions/huszar-2026.yaml` asks about the percentile in `figs7d`, the word "only" in `fig5c`, and the data address missing from the claims file.

**Not done**
- The cause of the excess connections is still unknown.
- The ten blocked claims stay blocked, because the lab server's address now redirects to a general page that does not list this dataset.
- I did not log in to the lab's Globus share to look for the data there.
