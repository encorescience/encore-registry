I wrote `claims/panichello-2024.yaml` with 44 claims. The checker reports 0 problems. I did not commit or push anything.

**Text read**
- I read the version of record (PMC11634780): main text, Methods, Extended Data legends, Reporting Summary and Peer Review File.
- I viewed ten Peer Review File pages, which reprint some Extended Data panels.
- I read the paper's GitHub code at commit 06492ac. It covers the On-state clustering, beta mixtures, cross-correlograms (CCGs) and the task. It has no code for the decoder, tuning, demixed PCA (dPCA), regressions, Manhattan distance or joint selectivity.
- I opened no dataset files. A search of the registry's own target list did show me the dataset's file count, size, format and one file name. The file's opening comment says so, and no claim rests on it.

**Counts**

| Field | Claims |
|---|---|
| Quote | 43 |
| Inferred note instead of a quote (Extended Data Fig. 7, per-monkey Manhattan distance) | 1 |
| Statistics | 20 |
| Expected values | 20 |
| Criterion | 44 |

**Shared open details, with the readings named**
- **O1, boxcar alignment:** centred, or covering the preceding 100 ms.
- **O2, Off threshold (P > 0.20):** one-sided or two-sided.
- **O3, span for counting states:** 0 to 1,400 ms, or up to fixation offset.
- **O4, trials behind the state counts:** the preferred cue location only, or all correct trials. The paper's 1,653 trials is only about 66 per session.
- **O5, CCG peak:** the maximum over all lags, or only within 10 ms.
- **O6, 1 Hz rate criterion:** measured over the delay, the delay at that cue location, or the whole recording.
- **O7, Manhattan label shuffle:** one permutation for all pairs, or one per pair.
- **O8, denominators:** all units, or only those above 1 Hz.
- **O9, "immediately after fixation offset":** the first sample after it, or the first whose boxcar lies wholly after it.
- **O10, error trials:** decoders trained on correct trials only, or on all trials.

**Open details within single claims**
- **Decoding and behaviour:** the unit of the within-session accuracy test, and when confidence is taken for the reaction-time regression.
- **Firing rates:** how variance explained is computed, and how the held-out halves are joined.
- **CCGs:** how the eight cues enter the 1.36% of pairs.
- **dPCA:** the number of components and the variance denominator.

For claims of absence, the outcome is judged on one stated reading and the others are shown as variants.

**Missing or unclear in the paper**
- There was no article PDF, so I did not see Figs 1 to 6 or some Extended Data panels.
- No performance value is printed for Fig. 1b. The 0.73 threshold in that criterion is my choice, read off a reprinted plot.
- No test is printed for the microsaccade, state-accuracy, state-reaction-time or unit-distance findings. Their criteria use the direction of the effect or the paper's intervals.
- The example session with z = 2.85 is not identified, so that claim may not be testable.
- The paper prints both 8,225 and 8,255 units. I used 8,225, which appears throughout the main text.
- The dPCA, single-unit ANOVA and mixture-mode numbers appear only in the Peer Review File.
