# Round 2 revision of `jamshidi-2025-01`

**No outcome changed and none is proposed for change:** 8 claims are not reproduced and 8 are blocked, and the verifier agreed with all 16. However, **the entry has no complete clean run**, because one new notebook still has to be executed by the runner.

## Re-run status
`python tools/entry.py all` did not complete. It hit a 2-hour limit on a single command, and the main notebook had failed in it because of a naming clash I introduced (now fixed).

| Notebook | Status |
|---|---|
| `first_120_s.ipynb`, `wide_grid.ipynb` | Passed in that run; unchanged since |
| `reproduce_jamshidi_2025.ipynb` | Passed after the fix, run separately with the runner's own command and environment |
| `wide_grid_exact.ipynb` (new) | **Not yet executed as a notebook.** Its code ran once in full as a script, and its numbers come from that |

The new notebook needs about 45 minutes, and too little time was left. There is no clean-run stamp, so the next `run` will execute all four notebooks, in about 2 h 40 min. The entry's checks pass, the earlier results came out identical, and the record notes the gap.

## Corrected
- **False summary sentence:** "none of the draws came near the paper's values" is gone. The text now says that 2 of 100 splits with searched settings reach the paper's area of 0.80, as do up to 7 of 1,000 with the reported settings. One particular choice of patients therefore cannot be excluded.
- **Artefact finding:** it now rests on all 94 channel files, where every channel is marked good.
- **Findings 2 and 3:** the cells they name now show everything they state.

## Added
- **Exact filtering of the wide grid:** 8 channels were filtered exactly in all 5,040 bands. This puts the lowest channel at no more than 81.8% in the median draw, below the 83.9% needed. It replaces the 821-band comparison the verifier questioned.
- **Other filter readings:** these now cover all eight tested claims.
  - At full length, FCz reaches at most 59.1% and P5 at most 61.4%, so partial reproduction is ruled out too.
  - Out-of-sample accuracy with searched settings is 47.2 to 53.9%.

## Not done
- **All 59 channels with exact filtering:** this would take over three hours, and the 8-channel bound is enough to judge the claim.
- **Round-1 reasons:** I left that entry as it was and recorded the omitted remarks under round 2.
- **Critical findings and reader questions:** there were none to record.

The new file `entries/jamshidi-2025/wide_grid_exact.ipynb` needs to be committed. The untracked dotfiles and `scripts` at the repository root are not part of this work.
