The reconciliation of `vu-2024-02` against `vu-2024-01` is written to `attempts/vu-2024-02.yaml`. The lock file is unchanged, the check gives 0 errors, and all four notebooks pass from a clean environment. I changed none of the blind attempt's outcomes, statements, notes or notebooks, nor the claims file, and I committed nothing.

## 1. Was the author blind?

Yes, `blind: true`. One listing in `author-revise-1` showed the file name `summaries/vu-2024-01.md`. The author said it was off limits and did not open it. The other audit hits are the author's instructions, this attempt's own files and the protocol's link to the pilot notes.

## 2. Earlier findings

| # | Earlier finding | Status | Now |
|---|---|---|---|
| 1 | No stimulation times or stimulated fiber | fixed | |
| 2 | DL18 tones without frequency; tone delay not stated | partly fixed (delay now described) | 1 |
| 3 | DL15 task variables missing | fixed | |
| 4 | `included` described wrongly; two Opto2 fibers not flagged | partly fixed (description corrected) | 4 |
| 5 | UG21 labelled tdTomato | still present | 22, on prompt |
| 6 | DL31 and DL32 stored at a regular rate that drifts | fixed | |
| 7 | Recordings not in the dandiset | still present | 5 |
| 8 | Planned fiber positions not deposited | still present | 13 |
| 9 | p < 1e-6 assumes independent frames | still present | 19 |
| 10 | Latencies one frame too long in the code | still present | 9 |
| 11 | Negative lags not shifted in the code | still present | 10 |
| 12 | Figure 1C fiber counts differ from the code | still present | 24, on prompt |
| 13 | Archive summary does not name photometry | still present | 23, on prompt |

Items marked fixed or on prompt, and the fixed parts of 2 and 4, were checked in the new notebook `earlier_findings.ipynb`.

## 3. New findings

These findings of `vu-2024-02` have no earlier counterpart: 2, 3, 6, 7, 8, 11, 12, 14, 15, 16, 17, 18, 20 and 21.

## 4. Outcomes that differ

| Claim | Earlier → now | Cause | Evidence supports |
|---|---|---|---|
| `fig1d-chronic-reward-stability` | partial → reproduced | `claims_changed` | reproduced |
| `figs5-isosbestic-no-pattern` | partial → not reproduced | `error`, in this attempt | partially reproduced |
| `figs6cd-gradients-individual-mice` | partial → reproduced | `error`, in the earlier attempt | reproduced |
| `figs1-no-tissue-damage` | blocked → reproduced | `data_used` | not stated |
| `figs3-targeting-errors` | blocked → reproduced | `data_used` | reproduced |
| `fig3-freely-moving-signals` | blocked → partial | `data_used` | not stated |
| `fig7d-ventral-not-dorsal-jaw` | blocked → reproduced | `data_used` | reproduced |
| `fig7ef-single-ventral-fiber` | blocked → partial | `data_used` | not stated |

- **`fig1d`:** the amended criterion includes the larger sessions and tests weeks 5 to 12. That was possible only because the new version added the task phase and cue tones. Under the old criterion this attempt also got partially reproduced.
- **`figs5`:** `spline_basis` in `microfiber.py` always uses 13 splines, but the paper's 18 Hz code has 9. With 9, the light ratio is 0.486 and not 0.550, which is under the criterion's half. The tone ratio still fails at 0.645. Confidence is medium, because the claims file's header also says 13 for Figure S5.
- **`figs6cd`:** the earlier notebook rounded each correlation to 3 decimals before counting negatives. I re-ran its code with its seed and version, outside the committed notebook. DL21 comes out at -0.0003, which rounds to 0 and was not counted. DL21 has no real gradient in either attempt.
- **The five blocked claims:** this attempt used the paper's Zenodo deposit, plus the drawing of Figure S3B for `figs3`. The earlier attempt did not try four of them, and blocked `figs3` because the planned positions are not deposited.

## 5. What did not fit in the protocol

1. `docs/pilot-notes.md` has no heading after pilot-14, so I took the changes up to pilot-20 from `docs/protocol.md`.
2. `tools/blind.sh` does not hide `summaries/<attempt>.md`, so the earlier summary stayed in the checkout during the blind runs.
3. No `cause` fits a claim the earlier attempt simply did not try. I used `data_used`, as earlier reconciliations did.
4. An error found while reconciling cannot change the outcome. `figs5` therefore stays not reproduced, and only this block says otherwise.
5. The claims file contradicts itself on Figure S5: the header says 13 splines, the criterion says the 18 Hz code. A reader should settle it.
