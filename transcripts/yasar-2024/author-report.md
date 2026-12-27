# Yasar et al. (2024) on ZENODO:11236154: author run finished

Of 40 claims, 15 are reproduced, 7 partially reproduced, 4 not reproduced and 14 blocked. The entry is locked, passes its checks and runs cleanly, and the handover package is built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

"A" marks an outcome that rests on a stated assumption. "R2" means only Rat 2 could be tested.

| Claim | Outcome | Key result |
|---|---|---|
| fig2b-impedance-in-vitro | reproduced | 53.8 ± 16.1 kOhm, n = 243 |
| fig2b-broken-channels | reproduced | 4 of 256 (1.56%) |
| fig4c-impedance-rat1, fig4c-impedance-rat2 | reproduced | medians as printed |
| fig4c-impedance-course | partial, A | Rat 1 exceeds the bound on day 92 |
| suppfig7b-impedance-phase | reproduced, A | -17 to -10 degrees |
| suppfig4b-isi-single-vs-multi | reproduced, R2 | 0.19% against 1.47% |
| fig4d-yield-hippocampus | reproduced, R2 | all four weeks within 10% |
| fig4d-yield-cortex | partial, R2 | two of four weeks within 10% |
| fig4e-tracking-durations | partial, R2 | three of four shares within 10% |
| fig4f-mouse-units-tracked | reproduced | 277 and 257 days |
| suppfig9d-mouse-tracking-durations | reproduced | all five shares match |
| suppfig9a-mouse-impedance, suppfig9c-mouse-snr | reproduced, A | inside the bounds read off the figures |
| fig4g-neuron-density | **not reproduced** | 11.9% lower near the tract, not 10.9% higher |
| fig4g-no-glial-reaction | **not reproduced**, A | the test finds a difference, but GFAP is lower near the tract |
| fig5a-ensemble-counts | partial, R2 | 34 ensembles, which the paper assigns to Rat 1 |
| fig5a-ensemble-composition | **not reproduced** | 18 and 6, against 11 and 3 |
| fig5b-member-firing | reproduced | 20028 events, means within the printed s.d. |
| fig5c-silent-then-reactivated | partial | 3 ensembles, one silent session each |
| interareal-ensembles-silent-for-weeks | reproduced, A | 4 ensembles, 16 to 28 days |
| fig5d-ensemble-vs-neuron-lifetime | reproduced | 4 and 24 days |
| fig5e-swr-activation | **not reproduced**, A, R2 | none of 34 above 2 s.d. |
| fig5f-activation-short-vs-long | reproduced | 26.5 against 0.78, p = 0.0027 |
| fig5f-lifetime-high-vs-low | partial | medians match, printed threshold does not |
| fig5f-composition | partial | counts match; one ensemble is not purely hippocampal |
| silent-contacts, the four fig3a claims, suppfig4a, suppfig4c, suppfig5a, suppfig5b, per-unit-stability, fig4d-snr-over-weeks, snr-vs-state-of-the-art, supptable1 | blocked | data missing |
| fig1a-footprint | blocked | methods underspecified |

## 2. What was found

**Dataset**
- **Histology samples (rated critical).** The paper's script swaps row and column when it reads the image. The three `*_fluo_ds.npy` files, and the printed 10.9% increase, therefore come from a different part of the slice.
- **Mouse impedances (rated critical).** The columns for 21 August and 4 September 2020 are identical in all 64 magnitudes and phases.
- **Missing data (rated major).** The record has no spikes for Rat 1, and no raw recordings, LFP, waveforms by session, noise levels or head direction.
- **Minor problems.** Variables are undescribed, spike and ripple times are out of order, and mouse unit counts disagree between two files.

**Paper**
- The ensemble counts of the two rats appear to be exchanged.
- The Fig. 5f activation threshold, printed as 2.9, is the mean alone; mean plus s.d. is 9.35.
- The IL p-value in Fig. 5b is ten times too small.
- The Fig. 5d p-value is that of a paired signed-rank test, not the rank-sum test named.

**Assumptions**
- The bounds for "stable", the samples of the KS test and the threshold for "significant" ripple activation come from the claims file.
- I adopted one reading myself: "inactive for weeks" sets no condition on the members being detectable.

**Questions for the paper's authors** (all in the record)
- Which samples did the KS tests compare?
- How were "primarily", "stable" and "significant activations" judged?
- Must an ensemble's members stay detectable while it is "inactive for weeks"?
- Which areas give the 2.5 and 22 times footprint ratios?

I asked no reader questions.

## 3. Protocol points

1. **Pooled claims with one animal deposited.** The protocol does not say whether to test or block. I tested on Rat 2 and recorded it as a deviation.
2. **Publisher Source Data.** It is neither in the dataset nor in an archive the protocol covers. The file exists (92.5 MB), but I could not fetch it: the publisher returned 503 and Europe PMC 500. Some blocked claims might be testable on it if a reader allows that.
3. **Image data.** The check rejects `imread(` even when the images are the dataset. I read them with `TiffFile` instead.
4. **Half-testable claims.** When a criterion needs two parts and only one can be tested, no outcome fits. I blocked fig3a-rsc-tuning and showed the theta half.
5. **Deposited files made by faulty code.** The protocol does not say whether this is about the data or the paper. I recorded one finding for each.
6. **Smoothing in the claims file.** It describes MATLAB's `smooth` as a 3-point average, but Rat 2's stored trace is a local linear fit. I used the stored traces; no outcome changes.
7. **Development cache.** The no-download rule does not mention caching. While developing I kept decoded variables and images in the temporary directory; the entry itself streams everything.

## 4. Runtime and failures

The final notebook run took 201 s, about half of it reading the files. The first check failed on the `imread` rule and passed after the change. Every file read matched its MD5. I did not read the three full-resolution images or the bench phase file, which no claim needs.

The empty dotfiles and `scripts` shown as untracked in the repository root are sandbox placeholders and should not be committed.
