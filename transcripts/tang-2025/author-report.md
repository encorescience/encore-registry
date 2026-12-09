I finished steps 1 to 5 and ran the handover (step 6). The entry passes `tools/entry.py all`: 0 errors, and the notebook runs in 42 s. The run took about 35 minutes (16:14 to 16:47 UTC).

The main result is that DANDI:001537 holds no stall annotations, so no claim can be tested on the dandiset alone. I tested the claims on the stall-o-grams the paper deposited on GitHub instead (BUNPC/OCTBesselStalls, commit 17dfa04).

**1. Outcomes per claim**

| Claim | Outcome |
|---|---|
| github-stallogram-link (link claim I added) | reproduced, matched per session only |
| fig2ab, tables2, tables3, fig2c-downsampled, fig2c-long-stalls | reproduced |
| figs1-one-hour | reproduced, after breaking a tie in the fit (both components came out identical) |
| fig3a, fig3b | reproduced |
| figs3-duration-not-related-to-rate | reproduced, resting on an assumption |
| figs4-imaging-sequence (control mice) | blocked: data_missing |
| fig4-most-stalls-short | partially reproduced |
| fig4-duration-distributions-comparable | not reproduced |
| fig5a-repeatability-10min | partially reproduced (only the consecutive half could be computed) |
| fig5b, fig5-bessel-rises | blocked: metadata_insufficient |
| fig6c, fig6d | reproduced |
| fig7a, fig7bc | reproduced |
| tables4-stroke-prevalence | not reproduced (2 of 5 values within tolerance) |
| fig7d | partially reproduced |
| fig7e | not reproduced |
| discussion-more-stalling, discussion-plasma, figs7 | reproduced |
| figs8-branch-order | blocked: data_missing |

**2. The dataset, assumptions and questions**

Dataset version: I pinned 0.260921.1805, the only published version. The paper cites none, and the draft lists the same 12 assets.

What the dataset holds:
- 12 NWB files with the OCT and Bessel-2PM angiograms only.
- No stall-o-grams, capillary counts or capillary positions, although every file's processing module is named and described as holding stall-o-grams.
- None of the 1-hour recording, the stroke mice, the control mice or the branch orders.

Problems in the dataset:
- Every session of a mouse has the same age (P19W to P30W), and the paper gives 12 to 16 weeks.
- Mouse002_3 is dated ten months before Mouse002_1, so either its date or its subject is wrong. I rated this major.
- Time is on the last axis of every series (NWB puts it first). The Gaussian z-stacks are stored as 1 Hz time series and are missing for subject 003.
- With no capillary positions, the clock of the annotations against the images could not be checked.

Problems in the paper's repository:
- One Bessel capillary in Mouse001_1 carries an undocumented code 3. The figure scripts count it and the statistics files do not, which is why the counts are 321 against 320.
- The precomputed Figure 6 counts do not follow from the repository's own stall-o-grams.
- The Table S4 coefficients are not the optimum of the paper's fit on the deposited stroke data.

Assumption (figs3): the paper names no test. I adopted a t-test on per-capillary mean durations, since the paper compares distributions by t-tests elsewhere. Rank-based tests would find a significant difference. The question to the authors is recorded as a `methods_unavailable` finding.

Questions to a reader, in `questions/tang-2025.yaml`:
- **fig4-most-stalls-short:** the paper's counts of 662 and 809 stalls equal the deposited counts with each capillary's first stall left out, as Figure7.m does. The criterion counts every stall, which gives 983 and 1056.
- **fig7e:** the same question. Under the leave-first-out reading, fig4-most-stalls-short and fig7e would both be reproduced.

**3. Where the protocol was unclear**
1. The protocol has no clear rule for a claim whose data the dandiset lacks but the paper put in a public non-archive (GitHub). `data_missing` requires "not public anywhere", the claims file had `data: dataset`, and the readers' runs are said to be the only ones that write the claims file. Author step 4 tells the author to give `where`, so I set `data: elsewhere` and `where` on the 19 claims tested on GitHub. I did not change any statement, expected value or criterion.
2. The criteria require link claims to be written before the analysis. I wrote mine after surveying the data, because only then was it clear that capillaries could not be matched. I recorded this as a deviation.
3. The schema rejected `inferred` on a link claim, which the protocol does not mention. I removed it.
4. `measured` cannot record a value that could not be computed (fig5a, 1-week half). I left `measured` out and put the values in the notes.
5. When a fit returns two identical components, the criterion cannot decide. I used the protocol's tie rule from reader step 3 and showed the other result.
6. The protocol asks for a clock check, but it gives no method when annotations come from outside the files and carry no positions. I ran a blind correlation check on one session, reported that it could not establish the clock, and kept it out of the outcome.

**4. Runtime and failures**

About 35 minutes wall time; the notebook itself takes about 1 minute. Nothing failed. The only odd output: untracked dotfiles (`.bashrc` and similar) and an empty `.claude/` directory under the entry, which look like harness artifacts. I left them alone, and the empty directory will not be committed.
