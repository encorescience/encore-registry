I wrote `claims/hjortkjr-2018.yaml` with 28 claims. The checker finds no problems, and every quote and p-value is in the text. I did not commit anything.

**Text read**
- **Main text:** full text from Europe PMC (PMC7155003), including Methods, Results, figure legends and Discussion.
- **Supplement:** the one supplied file is the journal's peer review file. The authors' responses in it settle some methods, such as per-subject power normalization and taking the TRF peak on the 12-electrode average.
- **Dataset:** I read only the title and description on Zenodo, not the data.
- **Code:** the paper's link now leads to an unrelated casino site. An archived 2018 copy points to the Telluride Decoding Toolbox, which I read at commit `4d64f96`. It is a general toolbox and holds none of this paper's own scripts.

**Counts**

| | Claims |
|---|---|
| Total | 28 |
| With a quote | 28 |
| With a criterion | 28 |
| With statistics | 20 (23 entries) |
| With an expected value | 1 (TRF peak at about 170 ms) |

**Details the paper leaves open, with the readings named**
- **EEG cleaning by eye, three excluded subjects not named:** automatic rules set to approach the paper's counts, or no rejection with all 22 subjects.
- **Power from 5 to 45 s:** windows wholly inside that span, or windows centred in it.
- **Power normalization:** per electrode, or over all electrodes.
- **TRF penalty (lambda = 2^12):** first derivative, or plain ridge.
- **Combining training trials:** joined for one fit, or fitted singly and averaged.
- **Prediction accuracy (Pearson's r):** per trial then averaged, or over all held-out data at once.
- **Noise floor:** distribution of the group mean, or pooled over subjects; condition mean, or each condition.
- **d' false alarm rate:** over all non-targets, or lures only. The correction for rates of 0 or 1 is not given.
- **Pupil:** baseline divided or subtracted; time zero at speech or noise onset; peak from the average trace or per trial.
- **Theta rise at trial start:** first window starting at speech onset, or centred on it.
- **TRF peak time (170 ms):** from the average TRF, or the mean of individual latencies.
- **Clean against noisy envelope t-test:** three possible pairings, as no degrees of freedom are given.
- **Cluster test:** one-sided or two-sided is not stated. The criterion uses two-sided and shows one-sided.
- **Claims with no test in the paper:** the 2-back performance decline, the pupil time course, the theta rise, the entrainment topography, and the lack of a matching 2-back decline in power or pupil. The last has no stated procedure at all, so its outcome will rest on an assumption.

**Missing from what I had**
- **Article PDF:** not supplied, so values shown only in figures are unknown.
- **Second supporting file:** the text lists one without a name or description. Nothing in the paper cites it, so I did not stop for it.
- **Possible gaps in the dataset:** its description names no pupil data, button presses or noisy audio. The behaviour, pupil and noisy-envelope claims may therefore be untestable, which is for the author to establish.

I left out the paper's check that rejected trials did not differ between conditions, because it is a data-quality check and depends on rejection by eye.
