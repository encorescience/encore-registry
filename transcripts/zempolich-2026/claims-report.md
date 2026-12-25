I read the paper in full and wrote `claims/zempolich-2026.yaml`. It has 59 claims, and the quote and value checker reports 0 problems. I did not commit anything.

**Text read**
- I read the bioRxiv preprint version posted August 4, 2026: main text, Methods, main legends, and Extended Data Figures 1 to 16 with their legends. The paper cites no other supplement.
- I opened most figure pages as images to see which comparisons the stars mark. No expected value comes from a figure.
- **Code:** none read. The paper links no repository and has no code or data availability statement. The DANDI page names a conversion repository and an example notebook; I did not open them, because the paper does not link them.
- **Dataset:** I read only the title and description on the archive, plus its list of related links.

**Claims**

| Field | Claims with it |
|---|---|
| Quote | 59 (none inferred) |
| Criterion | 59 |
| Statistics | 36 (46 tests) |
| Expected values | 18 |
| `data: with_inputs` (non-skilled recordings) | 5 |

- "n.s." is recorded as p > 0.05, following the paper's own star legend.
- Tolerances are the paper's SDs or 10%. The two Procrustes claims where I used 10% despite a reported SD give the reason (Figures 4j and 4r).

**Details the paper leaves open, with the readings named**
- **Trial start:** the recorded event, or the lever leaving home.
- **A mouse's value:** pooled trials, or an average over sessions.
- **"Corrected" next trial:** correct, or anything but a repeat of the error.
- **Permutation test:** labels shuffled within each neuron, or counts pooled across neurons.
- **Rank-sum samples:** resampling runs, or the underlying units or time bins.
- **Zone and microzone trials:** all presses landing there, or correct presses only.
- **Variance explained:** all trials, or the mean over training halves.
- **Early sessions, chance level and entry speed:** two readings each.
- **M2 sustained-activity, decoder and licking windows:** two or three readings each.
- **Undershoot baseline and the 235-neuron selection:** two readings each.
- **Stars in Figure 3o:** the bootstrap values at +125 ms, their mean over 0 to 125 ms, or the time bins.
- **A1 delay:** relative to feedback, or relative to M2, with two onset rules.
- **PLS reference:** the text pairs a -1000 to -300 ms reference with -500 to +1000 ms predictors, which differ in length. Two readings are given.
- **Number of PLS components:** not stated, so 1 to 10 are run. That range is my choice.
- **Amplitude groups in the non-skilled task:** the skilled limits, or equal divisions of each mouse's range.

**Missing from the paper**
- **No test or measure:** several findings have none, so those criteria are marked as assumptions or as lacking a test. They are:
  - execution axes unaffected by errors (Extended Data 8 and 10)
  - omission neurons not motor (5e)
  - single-mouse structure (9 and 11)
  - M2 tone gating (7c)
  - onset of the silencing effect (15a to 15c)
- **Non-skilled recordings:** they are reused from the paper's references 12 and 30, and no deposit is named.
- **Total number of A1 neurons:** not given. 379 neurons at 28.2% implies about 1344.
