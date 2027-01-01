The round-1 handover for `gaston-2023-01` is written, but the full re-run didn't finish. `region_of_interest.ipynb` (45 min) and `single_words.ipynb` (58 min) ran to the end. My time limit stopped `continuous_speech.ipynb` partway. `entry.py check` gives 0 errors, and nothing is committed or pushed.

**The entry must be run again before round 2:**
- **Audiobook notebook:** its map results (two `fig3d` claims and `fig3-continuous-surprisal-entropy-equal`) are still round-1 numbers, and the record says so. I did run its preparation, fitting and timing cells on one real listener (04), without errors.
- **Conclusions:** I wrote these after the run. The code cells are unchanged since then, but the executed copies hold the old text.

## Outcomes
The totals are 16 reproduced, 6 partially reproduced, 6 not reproduced and 2 blocked, the same as the verifier's.
- **One outcome changed:** `fig3a-surprisal-in-stg` goes from reproduced to partially reproduced, as the verifier said. In the new run the map's peak lies in precentral cortex.
- **Five more outcomes now marked as resting on an assumption:** another reasonable reading could change them.
  - `fig3a-entropy-no-improvement`
  - `fig3b-effect-size-entropy-single`
  - `fig3b-ratio-single-words`
  - `fig3bc-ratio-higher-continuous`
  - `fig4-effect-sizes-matched`

## Corrected
- **Solver error, which the verifier did not find:** my l1 solver (the paper's error measure) searched only part of the candidate steps. I replaced it with an exact one and withdrew the round-1 l1 numbers.
- **Main estimate in the region of interest:** this is now the squared error at all sources. The exact l1 error is shown beside it at about a quarter of the sources.

## Added
- l1 fits for the syllable models, the stress-kept lexicon (single words only) and the Figure 5 responses.
- Ratio tests for the other readings, and Figure 5 in source units. In source units `fig5d-dipole-auditory-cortex` would be not reproduced, which is stated.
- A timing check of the audiobook segments, and results without listeners 04, 05 and 06.
- Tables and maps of the removed ICA components, a noise comparison, and the words missing from SUBTLEX.

## Not done
- **l1 maps at all sources:** these would take many hours.
- **l1 fits of the audiobook with stress kept or the 0.6 power scale:** not in the notebooks, for time. In development the power scale reached p = 0.032 for `fig3bc-ratio-higher-continuous`, which would count as reproduced; the notebook and record say so.
- **The COCA variant of the audiobook correlation:** the published predictors are only on Dryad, which needs an account.

Results shift slightly between runs because the ICA solution varies, so near-tied peaks can move again.
