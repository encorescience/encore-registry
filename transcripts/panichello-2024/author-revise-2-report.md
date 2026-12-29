# Round 2 revision: panichello-2024-01

**Outcomes:** none changed and none are proposed for change. The verifier agreed with all 44: 20 reproduced, 8 partially reproduced, 7 not reproduced and 9 blocked. The round is recorded under `verifications`. No finding is rated critical, and the verifier found no misreading in the claims file, so no reader question was added.

## Corrected
- **Mismatched digits:** some text came from an earlier run. Rounding in the compiled decoder depends on the processor's instruction set, so the notebooks now fix it. The linear algebra library still follows the processor, so last digits can still vary, and the text says so. After the re-run I corrected the conclusions, notes and finding 9.
- **`edfig5b-component-modes`:** the notes on seeds were wrong. Seed 1 fails both readings, so the outcome is now marked `seed_sensitive`.
- **`fig1b-performance`:** the note gave each monkey's lowest session as its average.
- **`recording-yield`:** now flagged as resting on an assumption.
- **Finding 12:** no monkey shows a significant rise in rate during On states.
- **Smaller fixes:** session counts for Fig 4e, monkey A's On-state result under O5 (b), and the run times.
- **Round 1 responses:** three quoted the earlier run and are corrected.

## Added
- **Solver and window variants:** O1 (b) and O11 (b) for the cross-temporal and Gaussian mixture claims, and O1 (b) for the cross-state claim. All give the same outcomes.
- **Fig 4e:** a test for each monkey.
- **Fig 4d:** counts of the units left out. They are all the units of 15 of the 50 halves.
- **Cross-correlogram check:** extended to pairs with very few spikes, and 24 of 24 agree with the published code. The unsupported explanation of the round 1 mismatches is removed.

## Not done
- **`entry.py all` in one go:** it needs more than the two hours one command may run here. I ran each notebook through the same runner in a clean environment, and all passed (37, 56 and 49 minutes). Code cells match the executed copies, but those copies still show the old conclusions, and there is no clean-run stamp, so the next run will execute everything.
- **O11 (b) for the cross-state claim:** it leaves almost no On states above 100 units, so there is little to train on.
- **For time:** O1 (b) and O11 (b) on the On and Off ensemble graphs, more halvings for Fig 4d, more shuffles, and lifting the 25,000-pair limit. The notes say what this means for the On-state claims.

`entry.py check` reports 0 errors. `tools/build_site.py` and `tools/site_assets/list.js` were already modified when I started, and I did not touch them.
