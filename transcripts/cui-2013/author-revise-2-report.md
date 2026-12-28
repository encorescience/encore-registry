# Round 2 revision: `cui-2013-01`

The verifier agreed with all 29 outcomes. None has changed and I propose no changes: 7 reproduced, 6 partially reproduced, 7 not reproduced, 9 blocked.

**The notebooks need one more run.** The full run passed (42, 33 and 45 min), but its outputs contradicted a few of my sentences. I corrected those afterwards, plus one README caveat and one runtime figure. No code changed, and the entry check gives 0 errors. There wasn't time for another two-hour run, so the executed copies hold the older wording in five text cells, and the next `run` will execute everything again.

## Corrected or added
- **Stale decoding numbers:** cell picks and Poisson counts shared one random generator, so tiny differences between machines changed which cells were drawn. They now have separate generators. The numbers moved, but no outcome did on any of the five splits.
- **`fig8c-nssup-no-further-gain`:** the text and record now say that the size of the errors does not favour the summed gain. I kept the sum because the paper's Eq. 5 implies it for a constant motion.
    - A new cell repeats the test in 20 draws. With the sum, NS-Sup lowers the vz error significantly in all 20.
    - With the peak gain, the claim would be reproduced in 16 of 20.
- **Assumptions:** the paired t test (`fig7c-mo-follows-translation`), the grid position and the 8-round limit are now recorded.
- **Penalty settings:** the miscounts are fixed, and the notebook now prints which settings change each outcome.
- **Other points:** the remaining contradicted statements and omissions in the report are also fixed.

## New in this run
With the kernel penalty ten times stronger, some outcomes differ between machines. For example, `fig5c-suppression-delayed` was partial in the run the verifier read and is not reproduced here. The main fit is stable, and the text gives both results.

## Critical findings
The verifier agreed with findings 1 and 2, and asked to split finding 3. Finding 3 is now only the spikes shared by Cell33 and Cell34 (critical). The trailing spikes in 18 files are a new minor finding at the end. I recorded `agrees: true` for finding 3 for the part the verifier rated critical, with its full reasoning quoted.

## Not done
- **Values read from the paper's figures** were not re-measured, because the PDF could not be rendered here.
- **The low translation in Cell16 to Cell25** is still unexplained.
- **No reader question** was added: the verifier found two incomplete criteria but no misreading of the paper.

The modified files under `tools/` and the untracked files at the repository root are not part of this work.
