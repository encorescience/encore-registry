The Burleigh et al. 2023 attempt is finished and ready for verification. Of its 55 claims, 38 are reproduced, 3 partially reproduced, 11 not reproduced and 3 blocked. 21 of the outcomes rest on a stated assumption. I have not committed, pushed or verified anything.

The clean run executed without errors, `check` reports 0 errors, and I looked at every plot in the executed copy. The handover is in `executed/burleigh-2023/handover/`.

## 1. Outcomes
An asterisk marks an outcome that rests on an assumption.

| Claims | Outcome |
|---|---|
| fear: three-way-interaction, percept-by-phase, cs-main-effect, imagery-acquisition, visual-acquisition, imagery-to-view-generalization, view-to-imagery-generalization, visual-phase-view-vs-imagine, imagery-phase-imagine-above-view, viewed-stimuli-between-phases, imagined-csplus-between-phases, generalized-csminus*, other-pairs-not-different, full-sample, no-order-effect, bayes-acquisition, bayes-generalization | reproduced (17) |
| effort-interaction, effort-pairs-not-different, vividness-no-effects, vividness-robust | reproduced (4) |
| scr: three-way-interaction*, percept-by-phase*, cs-main-effect*, visual-acquisition*, no-view-to-imagery-generalization*, imagined-csplus-between-phases*, other-pairs-not-different*, no-order-effect* | reproduced (8) |
| scr: imagery-acquisition* (means too low), conditioned-above-generalized-within-phase* (one of two) | partially reproduced |
| scr: no-imagery-to-view-generalization* (p = 0.045), bayes-acquisition*, bayes-generalization* | not reproduced |
| roi: imagery-acquisition, visual-acquisition*, no-csminus-above-csplus | reproduced |
| roi: imagery-to-view-generalization*, view-to-imagery-generalization | not reproduced |
| wholebrain: imagery-acquisition, imagery-csminus-precentral*, visual-no-csminus; no-difference-visual-vs-imagery-acquisition | reproduced |
| wholebrain-visual-acquisition* (two of five regions) | partially reproduced |
| mvpa-ain: no-view-to-imagery-generalization*; mvpa-amygdala: no-visual-to-imagery-acquisition | reproduced |
| mvpa-ain: imagery-to-visual-acquisition* (P = 0.056), visual-to-imagery-acquisition, no-imagery-to-view-generalization* (P = 0.015) | not reproduced |
| mvpa-amygdala: imagery-to-visual-acquisition, imagery-to-view-generalization, view-to-imagery-generalization | not reproduced |
| habituation-imagery-conjunction, visual-cortex-imagery-phase, visual-cortex-visual-phase | blocked, `data_missing` |

The ratings match the paper's printed values. The classifier accuracies sit within a few points of chance and move with small changes in processing, so P values near 0.05 there are fragile.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Duplicate skin conductance (SCR) files (critical):** sub-03 imagery run 2 is identical to run 3, and sub-14 visual run 3 is identical to run 4.
- **Missing acquisition events:** the files of eight person-phases hold the habituation design instead. That leaves 28 people in the imagery phase and 26 in the visual phase, of 31.
- **Missing habituation events:** they are absent for nearly everyone, which blocks three claims.
- **Visual-phase design:** the doubled CS- trials are imagined according to the files, but viewed according to the paper.
- **SCR files:** four hold several runs joined together, and sub-28, 30, 31 and 32 have none.
- **T1 images:** 31 of 32 return a 404 error.
- **Minor:** SCR columns labelled "unused" are really triggers. Volume and slice counts differ from the paper, slice order is missing, and there are small metadata errors.

**Main assumptions**
- SCR is low-pass filtered at 1 Hz, a cut-off I chose. Without a filter the peaks follow noise (r = 0.99 across people). Under other filters or none, a few SCR results change.
- Events last 4 s, and there are no motion regressors. Adding motion regressors would reproduce the imagery-to-view insula claim and bring back both parietal regions.
- Trial estimates are z-scored within each run before classification.

**Questions for the authors (in the record)**
- Was the SCR filtered, and how?
- Were motion regressors used, and what event duration?
- How were trial estimates normalized, in which space were voxels taken, and how were amygdala voxels ranked?
- Were the four people left out sub-05, 07, 19 and 28? Only removing those four matches all 32 values in Table S2.
- Were the visual-phase CS- trials viewed or imagined?
- Is the right anterior insula mask the NeuroVault map I used?

I have no questions for a reader.

## 3. Where the protocol was unclear
1. **Version to pin:** it says to pin the version the paper cites, but 1.0.0 lacks the ratings. I pinned 1.0.4 and show what differs.
2. **Absence claims when readings disagree:** it doesn't say whether to mark these `assumed`. I let the main model decide and marked them.
3. **Main reading that is unusable:** the claims file makes unfiltered SCR the main reading. I used the filtered signal, marked every SCR outcome `assumed`, and show the unfiltered result.
4. **Inferred exclusions:** there is no rule for identifying left-out people from a published table. I recorded it as a deviation, not an assumption.
5. **Software that can't be locked:** it doesn't say when rewriting the method is acceptable instead of `not_runnable`. I rewrote the FSL and PyMVPA steps in Python and listed this as a deviation.
6. **Inputs without a DOI or commit:** the NeuroVault and TemplateFlow files have neither. I recorded their addresses and image number.
7. **Recoverable events:** it doesn't cover restoring missing events from another data stream. I show two such people as a variant that decides nothing.
8. **Finding about both data and paper:** the visual-phase mismatch could be either. I filed it under the data and put the question under the paper.

## 4. Runtime and failures
- The notebook takes 27 minutes, and I ran it cleanly twice. The second run followed corrections to two plots and some text.
- My first image registration was unstable: one scan landed in a wrong solution. I fixed it using only registration quality as the guide, and no outcome changed.
- PyMVPA 2.6.5 from PyPI does not build in a clean environment.
- One command, re-reading a saved copy of my own output, was denied by the permission system. I used my own log file instead, so nothing was lost.
