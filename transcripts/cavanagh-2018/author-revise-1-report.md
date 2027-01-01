I've finished revision round 1 for `cavanagh-2018-01`, and no outcome changed: 23 claims reproduced, 8 partially reproduced, 4 not reproduced. The clean run took 45 minutes and `entry.py check` gives 0 errors. The conclusions, summary, README and record match its numbers. I couldn't run the repository's own tests because `pytest` isn't installed here. Nothing is committed.

**Disagreements**

The verifier agreed on 32 of 35 outcomes. I kept my outcome on the other three and recorded each disagreement:

| Claim | Verifier | Kept | Pinned run |
|---|---|---|---|
| `fig2c-off-habituation-years-dx` | partially reproduced | not reproduced | p = 0.054 |
| `fig2c-off-correlation-frontal-midline` | partially reproduced | not reproduced | Fz p = 0.054 |
| `fig6c-off-correlation-grows` | partially reproduced | reproduced | difference correlation 0.14 |

- **Cause:** the verifier read a run made on another processor. Rounding differences there changed the ICA solution for a few recordings.
- **Fix:** `oddball.py` now fixes the instruction set, which should make machines agree, but I have only run it on this one. It now needs a processor with AVX2.
- **Still borderline:** both Figure 2C results sit right at p = 0.05, and the text says so.

**Markings changed**
- **Rests on an assumption (added):** target counts, the rise in accuracy over thirds, and midline features.
- **Depends on the seed (removed):** `fig6c-off-correlation-grows`.

**Added**
- **Blink removal:** a table for recordings with weak blink detection. Every EEG claim was also rerun with the eye channel filtered at 1 to 20 Hz, and two ICA restarts were run on all but the Figure 7 claims. These are checks and don't decide outcomes.
- **Uncertainty:** bootstraps and 100 further trial draws for Figures 5C and 6C, and a chance rate for Figure 3D.
- **Sources and limits:** the cited lines of the paper's scripts, the component matching without its 1000 ms limit, and the target counts read as second-visit counts.
- **Findings:** two new ones. In 10 of 75 recordings the eye channel has little in common with the frontal electrodes. There is also a question for the authors about which visit the target counts are from.

**Corrected**
- "Reproduced" for Figures 2B and 4C now says that only a difference exists, in the direction opposite to the paper's words.
- The limits of Figures 5C, 6C and 7 are spelled out, along with why Spearman decides for Figure 6C.
- I removed the statement that the blink rule was fixed before any result was seen, because the files can't show it.

**Not done**
- The raw eye-channel rule stays as the main one, because it is what the authors' script uses. The filtered version would change six outcomes, and these are named in the notebook.
- I added no question about the claims file, since the verifier found no misreading that changes a test.
