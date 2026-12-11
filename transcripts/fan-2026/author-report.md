I've tested 38 of the 41 claims and recorded all 41 outcomes. The entry passes `check` and ran cleanly with `entry.py all`, and the handover package is built in `executed/fan-2026/handover/`; nothing is committed. Every tested outcome rests on one assumption about how the paper's code selects neurons, explained below.

The record is `attempts/fan-2026-01.yaml` and the entry is `entries/fan-2026/` (two notebooks and the helper `lcgc.py`). The dataset is DANDI:002009 at version 0.260928.1442. The paper cites no dandiset version and this is the only published one.

### 1. Outcomes per claim
| Outcome | Claims |
|---|---|
| reproduced (28) | fig2b, fig2c, fig2d, fig2e, fig2fg (DR ratio 1.437 against 1.55 ± 0.155), fig2g, figs3ab, figs4a, fig2h, figs5a, figs5bc, figs6, fig3b, fig3cde, fig3e, figs4b, fig3fg, fig3hij, fig3j (seed-sensitive, p from 0.032 to 0.051), figs4c, figs3ef, figs7c, figs7b, fig4gjm-scale-shift, fig4gjm-flexible, figs8-tonic-correlation, fig5di, figs9 |
| partially reproduced (5) | figs1a (shares match, 2 of 3 counts miss), figs1b, fig4ehk (significance pattern holds, 2 of 3 odds ratios miss), figs3cd, figs8-tonic-decoding |
| not reproduced (5) | fig3a (3 population sizes significant; seed-sensitive), figs5d, figs5gi, fig4fil, figs7di |
| blocked, `data_missing` (3) | fig1ij, fig5bc (photometry), figs2 (lick test) |

### 2. Dataset, assumptions and questions
**Dataset**
- It holds 62 files from 13 ChrimsonR and 3 tdTomato mice, which matches the paper.
- No recording appears twice, and the traces and trial labels are aligned: tastant information appears only after delivery, and the phasic stimulation contrast only from delivery on.

**Findings recorded about the data**
- **Missing data (major):** the photometry and lick data are not in the dataset.
- **Neuron counts (minor):** the counts differ from the paper's by −23% to +17%, while the phasic shares match. Several files' notes say the conversion chose a retest session, so the deposited session may not be the one the paper analysed.
- **Trial order (minor):** acquisition order and onset times are missing, so the tonic block design can't be checked against the stimulation labels.

**Finding recorded about the paper**
- The Zenodo deposit the paper cites for all data holds Git LFS pointer files, not data.

**Assumptions**
- **Time factor in the selection ANOVAs.** The paper's code passes time bin to MATLAB's `fitrm` as a number, so `ranova` tests a single weighted sum of the bins (weights 1 to 10) rather than time bin as a factor. Only this reading gives the paper's shares: 20.99% against 20.83%, and 2.90% against 2.88% in controls. The Methods' categorical reading gives 51.6%.
- **PCA time points:** I used all 151 aligned frames. This choice changes the outcome only for figs5a.
- **Decoder:** I took MATLAB's minimal-Gamma regularisation to its limit for the singular covariance; the pseudoinverse classifier is shown as a variant.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- Was time bin meant to be numeric in the selection ANOVAs?
- Which time points went into the PCA?
- How did `fitcdiscr` handle the singular covariance?

I also recorded two places where the paper disagrees with itself: Figure 2H's legend says ordinary two-way ANOVA while the Methods say repeated-measures, and the Figure S9 title disagrees with the Results on which axes rotate.

**Questions asked of a reader:** none.

### 3. Protocol gaps
1. **Seeds for tests that share one permutation run.** The protocol gives each claim its own generator, but the paper runs one permutation run for the DR, angle, dispersion and pairwise tests. I gave each claim its own run under its own seed.
2. **Seed sensitivity for slow tests.** Five seeds at 1,000 permutations didn't fit the decoding notebook within the time limit. I used 150 permutations for the four extra seeds and recorded this as a deviation.
3. **Notebook limit against a heavy method.** Decoding alone takes about 31 minutes even with four processes. I split it into its own notebook.
4. **Archive outage.** The DANDI API returned 503 for a while, and the first run lost 44 minutes to it. The protocol says nothing about this. I now read the version's published `assets.jsonld` manifest and the S3 blob URLs from the archive's own bucket, each file read into memory.
5. **Handover stripping.** `handover` strips only markdown cells that begin with `**Result:`. Three of my cells had the result after a quote, so I split them out and ran the entry again.
6. **Severity of a count mismatch.** When the shares match and the counts don't, the severity table points both ways (major for counts far from the paper's, minor for a small difference). I rated it minor and gave the reason.

### 4. Runtime and failures
- Total about 3 h 12 min (19:04 to 22:16 UTC).
- The clean run took 3 min for the main notebook and 31 min for the decoding notebook, with peak memory about 2 GB.
- The only failure was the first execution, lost to the 503s.
- An empty `entries/fan-2026/.claude/.cc-writes/` directory, left by the harness, is still in the entry. I needed to delete it so it isn't committed, but the deletion needs approval and this session can't grant it, so it should be removed before commit.
