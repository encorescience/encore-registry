I've finished steps 1 to 5 of the Author section for inagaki-2022 and built the handover (step 6). The entry passes `entry.py check` with 0 errors and runs cleanly in 11 min. I did not commit.

The pinned version is 0.220307.1320. The paper cites no version, and the two published versions have identical asset lists.

**(1) Outcomes per claim** (57 claims: 13 reproduced, 5 partially reproduced, 12 not reproduced, 27 blocked)

| Claim | Outcome |
|---|---|
| fig1d, fig1g-mode-latencies, fig2c, figs2d, fig6k (figs6k), figs6h, fig7b, fig7c-alm-go-response-lost | reproduced |
| figs1h, figs1j, figs1l, fig7e, figs8f | reproduced, resting on an assumption |
| fig1-selective-neurons (pool 4762 matches, but fewer cells are selective), fig2-silenced-cell-depth (depth 792 µm matches, but 117 cells against 56), figs2ij, fig6b (p = 0.003, the claim needs < 0.001), figs6n (3 of 7 sessions; this outcome depends on the seed) | partially reproduced |
| fig1-selectivity-switch, fig1f (40–59% against 71.2%), figs1i, fig2e (400/217/183 against 248/150/129), fig2g (D_go is also attenuated, p = 0.029), figs2g, fig6e-stimulation-mode-switch, fig6e-no-lick-and-omitted, figs8c, fig7d, fig7f (r = 0.44); fig7c-ppn-cells-perturbed (rests on an assumption) | not reproduced |
| Thalamus, M1, auditory task, muscimol, whole-cell, video, anatomy and slices (fig3*, figs3d, fig4*, fig5d/e/f, figs5g, figs1ef, fig1g-precede-tongue, fig6d, figs7b/c/ik); fig6c, figs6g, figs6op | blocked: data_missing (24) |
| fig5a, figs5d, fig5g | blocked: metadata_insufficient (3) |

**(2) The dataset, assumptions and questions**

What I found in the data:
- **Duplicated session (rated critical):** HI159_090418 is deposited as two files with identical spikes. I followed the protocol's severity table here, which lists a session deposited twice as critical, even though the shared session ID makes it visible.
- **Early-lick trials (major):** 6126 trials have no outcome flag, so their trial type is lost. These include all 128 stimulation-triggered licks, whose lick direction is therefore also missing.
- **Unit positions (major):** z holds µm but is labelled mm. Midbrain and SC x/y are in an unlabelled frame, and 13 sessions have none. No unit has a brain area.
- **Perturbation timing (major):** the description says the laser starts 600 ms after the Go cue. The ALM data show it starting 600 ms before, as the Methods say.
- **Code 9 (major):** described only as "all other conditions"; it covers 9249 trials.
- **Missing data (major):** the paper's thalamus, M1, auditory-task, whole-cell, video, anatomy and slice data are not in the dandiset. It has 160 ALM sessions against the paper's 173.
- **Minor:** one session has 5607 spikes whose trial ID (413) is beyond its 412-row trial table. Trial start/stop times are all 0.

Assumptions:
- figs1h/j/l: the legends' "129 sessions" are the stimulation plus perturbation sessions. That is 129 files here, counting the duplicate.
- fig7e: control and perturbation trials are pooled in the regression.
- fig7c-ppn-cells-perturbed and figs8f: every unit on the midbrain probe counts as a PPN/MRN cell.

Questions for the paper's authors (recorded as 4 `methods_unavailable` findings):
- How "selectivity explained" and "activity explained" are computed.
- The period for the 2 spikes/s exclusion and the test for session inclusion.
- Which trials and windows Figures 7E and 7F use.
- How midbrain units were assigned to PPN/MRN.

Question to a reader (in `questions/inagaki-2022.yaml`): the figs2g criterion says the projection "falls" in both trial types. In lick-left trials the projection is negative, so the "collapse" the legend describes is a rise. Should the criterion compare magnitudes?

No other dataset of this paper was found.

**(3) Where the protocol was unclear**
1. Several claims share one loading pass, and the per-session and per-cell trial splits are drawn there. I varied the bootstrap and subsampling seeds five ways but drew those splits once, and recorded this as a deviation.
2. Some claims need dataset data plus missing data (fig3b needs ALM and thalamus). The protocol has no partial block, so I blocked the whole claim.
3. The severity table rates a session deposited twice as critical, even when the identical session ID shows it. I followed the table and flagged it for the verifier.
4. A major finding needs a tagged output cell, but tags like `sanity` are not unique. I used `sanity` for the missing-data finding.
5. I checked the clock only for ALM sessions (the population rate rises at the Go cue in 95% of sessions). I did not check it separately for the 15 midbrain sessions I used; only their Go cue responses suggest it holds.

**(4) Runtime and failures**
The run took about 1 h 50 min (05:45 to 07:35 UTC). The notebook takes 11 min with a peak of 2.6 GB, about 7 min of it streaming the files. During development, the code failed on spike trial IDs beyond the trial table and on empty trial groups; both are fixed. The final run had no failures.

Files are in `entries/inagaki-2022/`:
- `reproduce_inagaki_2022.ipynb`
- `inagaki.py`
- `README.md`
- `entry.yaml`

The record is `attempts/inagaki-2022-01.yaml`, and the reader question is `questions/inagaki-2022.yaml`.
