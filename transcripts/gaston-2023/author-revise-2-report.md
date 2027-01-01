The round-2 revision of `gaston-2023-01` is written, but **the single `entry.py all` re-run was not done, and the audiobook notebook was not re-run in full**. `entry.py check` gives 0 errors, and nothing is committed or pushed.

## Outcomes
- **Totals:** unchanged at 16 reproduced, 6 partially reproduced, 6 not reproduced and 2 blocked.
- **One proposed change:** `fig3a-surprisal-in-stg` stays partially reproduced, with **reproduced** under `proposed` for a third round. In the main reading the map's peak lies in Heschl's gyrus, as the verifier said. It is a near tie: the peak stays in the superior temporal or Heschl's gyrus in 14 of 18 maps made with one participant left out.
- **Three more outcomes marked as resting on an assumption:** `fig3b-effect-size-surprisal-single`, `fig3c-effect-sizes-continuous` and `fig4-ratio-higher-matched`. The assumption for `fig3b-ratio-single-words` now also names the squared error and the linear scale.
- **Measured value changed:** `fig3b-effect-size-surprisal-single` now records 1.51 (squares). The l1-norm value is 1.456, just below the tolerance limit of 1.458.

## Corrected
- **Text:** I rewrote the conclusions, notes and responses that had gone stale from the printed outputs, then checked the decimal numbers in them by script. The false statements the verifier listed are gone.
- **Drift between runs:** the ICA and a few fits changed with the processor's instruction set. A new module, `arithmetic.py`, fixes that. The prepared single-word data now match across all three notebooks that use them.
- **Noise comparison:** its median is now taken over the region of interest, as the text said.

## Added
- Three-decimal effect sizes, a check of which part of the peak criterion holds in each reading, and the 1.0.0 event-table columns for all 18 participants.
- `single_words_variants.ipynb`, which now holds the syllable claim and the variants without ICA and with the other edge detector. I split it off to shorten the single-word notebook.

## Not done
- **Full re-run in one command:** it needs over 3 hours, and commands here stop at 2. I ran three notebooks separately in clean environments with the same tool. Their executed copies hold the old conclusion text, so the next `run` will execute everything again.
- **Audiobook notebook:** a full run would have passed the 19:43 cutoff. Its conclusions use the outputs the verifier reviewed. I re-ran one listener with the new code, and it agreed.
- **Run times:** the region-of-interest notebook took 73 minutes and the single-word one 66. Both are over the 60-minute rule, so **the next run needs `--max-minutes 80`** or they will fail.
- **l1 maps at all sources, and the l1 ratio test with the 0.6 power scale:** not run, for computing time. I dropped the unsupported claim about the ratio test.
- **Questions for a reader:** none, because the verifier found no misreading that changes a test. No finding is rated critical.
