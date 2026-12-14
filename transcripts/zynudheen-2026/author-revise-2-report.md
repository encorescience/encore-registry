The round-2 verifier agreed with all 15 outcomes, so no outcome changed and nothing is under `proposed`. Every sentence it flagged was wrong against the outputs, and I corrected each one. I re-ran the entry with `python tools/entry.py all entries/zynudheen-2026`: it passed in about 5 minutes, and every number the report cites came out the same. `tools/entry.py check` reports 0 errors.

**Corrected text:**
- **README:**
  - "30 or 31 bimodal units under every reading" now says this holds only under the crossing test R(b). It also gives the other test's range: R(a) gives 1 to 9 bimodal units and 68 to 110 non-responsive.
  - The onset intervals now read 62.89 to 64.76 s.
  - The run time now reads five to seven minutes, in place of nine.
- **Notebook, cell 26 (fig3c):**
  - Under R(a), 68 to 110 units are non-responsive; the three narrower kernels give 89 to 110.
  - The non-responsive share is within tolerance under both bimodal readings.
  - The authors' stored rates give "nearly the same" counts. Both sets are now listed: 24/38/31/37/10 against 24/37/31/38/10. The Summary and finding 4 in the record are corrected the same way.
- **Notebook, cell 40 and the record's fig5a notes:** "with A(a) at most one count is" within tolerance now holds only at the adopted kernel. The two 100 ms A(a) readings with 2 of 3 counts are named. The outcome rests on the AUC reading only at the adopted kernel.
- **Notebook, cell 53 and the record's fig3a notes:** the 20 ms kernel with R(b) at the 0.25 threshold is added as a reading that also passes. The 100 ms kernel passes under R(b) at all three thresholds.

**Added:** a second entry under `verifications` in `attempts/zynudheen-2026-01.yaml`. For each of the 15 claims it gives the verifier's agreement, its outcome, its reason in its own words, and my response. It has no `findings` list, because no finding is rated `critical`. The verifier confirmed minor for findings 1 and 2.

**Not done:**
- No question was added to `questions/zynudheen-2026.yaml`, because the verifier reported no place where the claims file misreads the paper.
- The remaining items it raised were already disclosed in the record, so I did not re-analyse them:
  - The group sizes differ from the paper's (27 or 28 bimodal units against 15).
  - The fig4b result is fragile (it passes in 4 of 30 combinations, at p = 0.0009 against a 0.001 cutoff).
  - The values behind the paper's figures are unavailable.
- Nothing is committed, as instructed.
