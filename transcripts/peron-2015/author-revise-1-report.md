The revision of `peron-2015-02` is written up, but **the entry still needs a full re-run**. `tools/entry.py check` passes with 0 errors; `tools/entry.py all` never finished, because it hit its 81-minute cap while running the controls notebook.

| Notebook | State of the executed copy |
|---|---|
| Main, neuropil | Run in full; I then edited their text and removed unused functions from `peron.py`, so the text in the copies is older |
| Controls (new) | A reduced version ran on its own and passed |
| Learning | Not re-run; code is unchanged, text was edited |

`result.json` is from the previous run, and there is no clean-run stamp.

## Outcomes changed
- **`fig6h-days-different`:** partially reproduced, now not reproduced.
- **`figs7-direction-stable`:** blocked, now not reproduced.

## Kept against the verifier
The reasons are recorded in the round.
- **`fig6b-touch` and `fig6d-neurometric`:** still partially reproduced, because I apply the claims file's bounds strictly.
- **The two Discussion claims:** still blocked, under the dependency rule.
- **`methods-event-detection`:** the reason for the block is unchanged.

## Added or corrected
- **Red nuclei:** they now mark excitatory neurons in the main and neuropil notebooks.
    - With them, `fig8b` meets all three of its conditions. However, 86% of non-touch ROIs also exceed the 0.5 index, so that part of the test is weak.
- **New major finding on genotype:** 78% of ROIs in an194181 have a red nucleus. That contradicts the GABAergic marker in Table S1 and fits the Emx1 genotype in the files.
- **Trimmed-whisker session (an171923, 2012-06-16):** the videos show whisker stubs, and d-prime is 0.08 against 0.96 the day before.
- **Wider penalty scan:** the best overall penalty is still 10. The best curvature penalty is still at the edge of the grid (0.01), so that point stays open.
- **Smaller items:** I tested the parts of blocked claims that could be tested, recorded what the NWB files contain, and corrected the documentation errors.
- **Question for a reader:** `questions/peron-2015.yaml` asks about the DOI the claims file gives to ssc-1, which resolves to ssc-2.

## Not done
These runs did not finish. About 2.5 hours went to a hung test script and to development runs with a wrong thread setting, both my mistakes.
- The decoder's chance level with shuffled labels
- The effect of the event detector on Rfit
- The extra null tests and readings for `figs7`
- Other random seeds for `fig6b` on all neurons
- The learning claims restricted to neurons with red nuclei

My last write of the attempt record also lost its YAML indentation. I rebuilt the structure and confirmed that the text is unchanged apart from whitespace and hyphens, with all 51 outcomes, 51 verifier results and 18 findings present.
