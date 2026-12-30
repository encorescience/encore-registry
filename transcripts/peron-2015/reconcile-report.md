The `reconciliation` block is written in `attempts/peron-2015-02.yaml`, and `entry.py check` gives 0 errors. All seven notebooks pass in the locked environment. I changed no outcome, statement or note of the blind attempt, nor its claims file or notebooks, and I committed nothing.

## 1. Was the author blind?
Yes (`blind: true`). Every line the audit printed was one of these:
- a link in the repository's own README or protocol
- the attempt's own run address
- the instruction not to look for earlier attempts

The author's report also says it came across none.

## 2. Earlier findings

| Earlier | About | Status | Now |
|---|---|---|---|
| 1 | Mice and recordings missing | still present | 5 |
| 2 | Raw fluorescence and events described but absent | still present | 3 |
| 3 | No layer, cell class or column labels | still present | 4 |
| 4 | Single-plane recordings at 29.4 Hz, planes without ROIs | still present | 20 (on prompt) |
| 5 | Structure name, misspelt file, placeholder citation | still present | 21 (on prompt) |
| 6 | Clock of an197522 on 2013-03-10 | not checked (see below) | none |
| 7 | Tracking errors in the whisker angle | still present | 22 (on prompt) |
| 8 | How whisking amplitude was measured | still present | 15 |
| 9 | Event detector validation | still present, in part | 13 |

- **Finding 1:** the five mice and the learning sessions that `peron-2015-01` missed are in ssc-2. The other missing recordings are in neither dataset.
- **Finding 6:** I did check it, and it is not a problem in the data. The earlier numbers repeat, but the imaging fits the touches of its own trial best, over the session and in 11 of 14 windows of trials. An offset below 1 s cannot be excluded.

## 3. New findings
1, 2, 6, 7, 8, 9, 10, 11, 12, 14, 16, 17, 18 and 19.

## 4. Outcomes that changed
Twelve claims differ, and all were blocked in `peron-2015-01`. No claim that both attempts tested came out differently.

**Different data (10 claims, `data_used`).** `peron-2015-01` read only the five sessions of ssc-1. This attempt also read ssc-2, with all 137 sessions.

| Claim | Now | Evidence supports |
|---|---|---|
| `table-s1-roi-counts` | reproduced | reproduced |
| `fig1e-days-to-criterion` | not reproduced | not reproduced |
| `fig1g-early-stereotypy` | reproduced | reproduced |
| `fig6b-touch-fraction-stable` | partially reproduced | not settled |
| `fig6b-whisking-fraction-early` | reproduced | reproduced |
| `fig6d-neurometric-flat` | partially reproduced | not settled |
| `fig6d-psychometric-improves` | reproduced | reproduced |
| `fig6efg-rfit-vectors-stabilize` | reproduced | reproduced |
| `fig6h-days-different` | reproduced | not settled |
| `figs7-direction-stable` | not reproduced | not settled |

**Different reading (2 claims, `reading`).** The open choice is whether neurons with a red nucleus may stand for L2/3 excitatory neurons when the files carry no labels. `peron-2015-01` said no and blocked both claims.
- `fig8b-direction-tuned` is now reproduced, but the evidence does not settle it: 86% of the non-touch neurons with a red nucleus also pass the tuning cutoff.
- `figs3d-neuropil-correction` is now reproduced, and the evidence supports that.

## 5. What did not fit the protocol
1. **Protocol changes:** `docs/pilot-notes.md` stops at pilot-14. I took the later changes from `docs/protocol.md` and `tools/entry.py`; neither says what pilot-16 changed. None of the changes caused an outcome to differ.
2. **No status for "checked, and not a problem":** finding 6 needed one. I used `not_checked` with a note, as other records do; `fixed` would wrongly suggest the file had changed.
3. **No partial match:** finding 13 covers only part of earlier finding 9, and the note says which part.
4. **Claims file:** it was rewritten on 2026-12-28 with 8 more claims. The checkout has a single commit, so I could not compare the old criteria word for word.
5. **Running the entry:** a full run takes about two hours, the limit for one command here. I ran it in three parts on temporary copies, so there is no single clean-run stamp.
6. **One package added:** `pypdf` is now in the entry's requirements, to read the PDF descriptions. No other version changed.

One read-only search of a saved tool output was refused by the permission check. I didn't need it.
