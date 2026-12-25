The round 2 revision of `siegle-2021-02` is done. No outcome changed and none is proposed, so no third round is needed. The verifier agreed with all 41 outcomes: 26 reproduced, 9 partially reproduced, 4 not reproduced and 2 blocked. The clean re-run passed on all three notebooks, the entry check reports 0 errors, and I checked the changed text against the new outputs.

## Added
- **Definition sets:** a new table shows every claim that depends on Methods versus code definitions, under all five sets. No single set brings them all to the paper's values, so I corrected the summary and README, which had implied one did.
- **Grey-screen test (ed7fg):** with all non-noise units, the grey period's r of 0.27 lies inside the 95% range of the subsampled gratings. Only 4.1 to 5.3% of draws are as low or lower. The conclusion, notes and README now say so.
- **Critical finding (z copies y):** the verifier agreed it is critical. The cell now prints the coordinate descriptions, which do not mention the copy. It also shows the shared value falling steadily up each probe, so it is the depth coordinate.
- **Smaller outputs:**
  - the fig2d example with one rate per unit, which is still reproduced
  - ranges of all unit metrics
  - dates of all 14 sessions in 000253
  - a check that 000021 and 000022 do not name the paper

## Corrected
- `link-unit-tables` is now marked as resting on an assumption (the preferred flash colour).
- The gaze claim now says its criterion defines no partial rating.
- fig4b carries two caveats: the early 000713 sessions also come from 12 mice, and the paper may have restricted its trials further.
- Findings 1, 2, 4, 5, 9 and 14 are reworded to match what the outputs show.
- The round 1 reasons now quote the verifier in full.
- I also fixed an error the verifier did not report: one ed10b-layers variant used the wrong receptive field test. No recorded number rested on it.

## Questions for a reader
`questions/siegle-2021.yaml` is new and asks two things:
- **ed1jk:** does the paper really say that the files hold only non-noise units?
- **fig3c:** is the use of all flashes as settled as the criterion has it?

## Not done
- The leave-one-mouse-out check was not run for ed7fg and ed10ce, as already stated in the notebook.
- The cause of the PM and LM targeting gap is still unknown.
- In a side variant of the grey-screen test, one peak in thousands differs between runs, probably from floating-point rounding. No stated number changes.
