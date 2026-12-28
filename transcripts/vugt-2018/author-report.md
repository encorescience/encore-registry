I did steps 1 to 6 for `vugt-2018` on EBRAINS REHY-EEX v1, read through the data proxy into memory. Of the 23 claims, 16 were tested and reproduced in full or in part, and 5 are blocked. The lock and `all` checks pass with 0 errors, both notebooks ran, and the verifier's package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| methods-recording-counts | partially reproduced: V1 has 38 sites where the paper has 35; V4 (37 sites, 23 sessions) and dlPFC (28 sites) match |
| figs1-contrast-thresholds | partially reproduced: 4 of 6 means match; the dlPFC thresholds are about half the paper's |
| false-alarm-rates | reproduced: 6 of 6 |
| fig1e-contrast-response | partially reproduced: the order holds everywhere, but only 2 of 6 steps reach p < 0.001 |
| fig2a-hits-exceed-misses-early | partially reproduced: 8 of 9 cells (V4 easy p = 0.034) |
| fig2-late-hit-miss-sustained | partially reproduced: 7 of 9 cells; the effect is largest in dlPFC |
| fig2b-miss-fraction-difficult | partially reproduced: one-tailed p = 0.017, not < 0.01; V1 is 41.1% or 45.9% depending on the reading |
| fig2b-miss-fraction-v1-v4-similar | reproduced, resting on an assumption (pooled-variance t test; Welch gives p = 0.045) |
| fig2b-miss-fraction-v4-dlpfc | reproduced: 62.1, 33.1, 83.5 and 22.2%, with the paper's N and degrees of freedom |
| fig2a-easy-miss-vs-difficult-hit | reproduced |
| figs4-consistent-across-monkeys | reproduced: 18 of 18 |
| fig2a-false-alarm-activity | reproduced |
| prestim-false-alarm-activity | reproduced, resting on an assumption (which sites are averaged) |
| fig3a-prestim-mua-auroc | reproduced under every reading |
| fig3a-choice-probability | reproduced, resting on an assumption (which sites are averaged); not sensitive to the seed |
| fig3a-joint-measure-j, fig3c-j-quintiles, fig3a-bias-measure-b, fig3e-sensitivity-measure-s | blocked, too large: about 1,126,500 fits, roughly 1,500 h on one core, before the LFP files are even read |
| fig4c, fig4d, fig4e (microstimulation) | reproduced |
| microstim-thresholds-and-pairs | partially reproduced, resting on an assumption (which monkey each pair belongs to) |
| fig4-model-reproduces-data | blocked, not runnable: the publisher returned 403 for the Matlab model file, and Matlab cannot be installed in the locked environment |

## 2. Dataset, assumptions and questions

**Problems in the data.**
- **Copied trials (major).** In 21 of 30 microstimulation session files, the per-current trial arrays run past the session's list of currents. Every extra entry is an exact copy of an earlier session's trials, sometimes from the other monkey.
- **dlPFC contrast scale (major).** dlPFC contrast values are on a scale about half that of the paper's thresholds (ratios 1.94 and 1.78), and no file states a unit.
- **Contradictory channel list (minor).** One V1 file (B20141211_1) lists all 96 channels as overlapping the stimulus, including the 20 its non-overlap list names.
- **Unnormalized per-trial data (minor).** The per-trial MUA files hold raw values with no unit; the readme does not say they differ from the normalized pooled files.
- **No monkey or session labels (minor).** The pooled files do not say which session or monkey a row belongs to. I matched every V1 and V4 session file to its row, but only 17 of 29 dlPFC files match a row.
- **Missing files (minor).** A few files are absent: one INTERTRIAL file, some PUPIL files, and two saccade-aligned session files.

**Problems in the paper or its code.**
- **Microstim inclusion rule.** The dataset's Fig. 4E script includes sites above 10% of the texture response; the Methods say 1%.
- **Session counts.** The paper's session-selection rule gives V4 15 sessions where the paper reports 8.

No recordings were deposited twice.

**Assumptions:**
- the unpaired t tests pool the variances, because the paper's printed degrees of freedom for V4 against dlPFC fit that test;
- "all recording sites" in the pre-stimulus analyses means the sites that overlap the stimulus and are included, normalized to the texture response; this gives exactly the paper's 35 V1 sites;
- the two receptive-field positions of the stimulated V1 sites are the two monkeys (58 and 26 pairs, the paper's split);
- the dlPFC rows are monkey E then monkey J.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings): whether the t tests pool variances; which sites are averaged and how they are normalized for Fig. 3A; which psychometric function was used; and the genetic algorithm's settings.

**Questions to a reader:** none.

**Dataset to list:** none found outside REHY-EEX.

## 3. Where the protocol was unclear

1. It names only one kind of reading per criterion, but a detail the criterion left open (the site set) changed the outcome. I applied step 1.6: I ran every reading and adopted the best-supported one as an assumption.
2. For a claim of absence the protocol says to use "the paper's test as written", but the test's variance assumption is open and the readings disagree. I adopted the pooled test as an assumption and showed Welch.
3. An expected value can name two areas at once ("V1 and V4"), and the protocol does not say what `measured` should hold then. I recorded the mean of the two and said so in the notes.
4. The protocol does not say how to apply a Holm correction over figure bars when only some of them can be computed. I used p × 12 as an upper bound.
5. The timing estimate for J is approximate, since the genetic algorithm's settings are unknown. I timed scipy's `differential_evolution` as a stand-in and stated that.
6. It is not clear which tag a minor finding should point to when it has no cell of its own. I pointed those findings at the `sanity` cells.

## 4. Runtime and failures

The main notebook runs in about 4 minutes and the pre-stimulus notebook in about 5 (9.7 GB streamed, 2.5 GB peak memory). Work took from 18:46 to 20:26 UTC.

- **Proxy errors.** The EBRAINS data proxy sometimes returns HTTP 500; the helper retries.
- **Fixed during development.** These failures were fixed before the final run:
  - h5py range reads through the proxy failed, so whole files are now read into memory;
  - the dlPFC INTERTRIAL files have no contrast values, so contrasts are taken from the matching MUA file;
  - empty MATLAB arrays were being counted as two trials;
  - the RF-overlap lists of some V1 files also include V4 channels, so only the file's own area is used now.

Files are in `entries/vugt-2018/`:
- `reproduce_vugt_2018.ipynb`
- `prestim_markers.ipynb`
- `vugt.py`

The record is `attempts/vugt-2018-01.yaml`, and the handover package is in `executed/vugt-2018/handover/`.
