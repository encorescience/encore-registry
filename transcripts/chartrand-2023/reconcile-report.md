The reconciliation of `chartrand-2023-02` with `chartrand-2023-01` is written in `attempts/chartrand-2023-02.yaml`. `tools/entry.py check` gives 0 errors, and both notebooks pass a clean run (1268 s and 334 s). The blind attempt's own outcomes, statements and notes are unchanged, and nothing is committed.

## 1. Was the author blind?
Yes (`blind: true`). The audit lines are links, the prompt's own blinding instructions and code repositories. The author's report also says it came across no earlier results.

## 2. Earlier findings

| Earlier | Subject | Status | Now |
|---|---|---|---|
| 1 | No t-type, subclass, layer or region in the files | still present | 4 |
| 2 | Six files with a time stamp as cell name | still present | 6 |
| 3 | Zeros where sweeps stopped early | still present, on prompt | 19 |
| 4 | `bias_current` in pA | still present, on prompt | 20 |
| 5 | Sex, age and species entries | still present | 8 (sex); age and species added as 21 |
| 6 | Amsterdam and Szeged cells missing | still present | 1 |
| 7 | Cell selection not described | still present, on prompt | 22 |
| 8 | Donor condition mostly missing | still present | 3 |
| 9 | Feature code not released | fixed | none |
| 10 | "High" d' not defined | still present, on prompt | 23 |
| 11 | Which ANOVA was used for Fig. 3D | still present | 15 |
| 12 | Sweep noise limits | still present | 14 |
| 13 | R2 of 0.74 in Fig. S3A | still present | 12 |
| 14 | Mouse files missing | still present | 9 |
| 15 | VISp in the paper, all visual areas in the code | still present, on prompt | 24 |
| 16 | No patch surface areas | still present | 2 |

Finding 9 was never a real gap. The code is in the IPFX fork that the paper's `environment.yml` installs, and the earlier attempt missed it.

## 3. New findings
5, 7, 10, 11, 13, 16, 17 and 18. Finding 10 (mouse TEa recordings) overlaps with part of earlier finding 14.

## 4. Outcomes that changed

| Claim | Earlier → this attempt | Cause | Evidence supports |
|---|---|---|---|
| `dandiset-cell-link` | partial → reproduced | label: one file with unknown sex, counted differently | not stated |
| `figs3a-sag-adaptation` | not → partial | claims changed: a reader reversed the direction asked for | partial |
| `fig2c-lamp5-gradient` | not → partial | label | partial |
| `fig4b-adarb2-irregular-firing` | not → partial | label | partial |
| `fig6a-ephys-dprime-subclass-structure` | not → partial | label; also depends on the seed | partial |
| `fig4d-mouse-no-rosehip-ephys` | not → partial | label | partial |
| `fig5d-mouse-pax6-doublets` | not → partial | label | partial |
| `fig3d-ephys-species` | partial → blocked | error in this attempt | partial |
| `fig3b-l1-cytoarchitecture` | blocked → reproduced | error in both | reproduced |
| `fig1e-subclass-proportions` | blocked → partial | data used: a public substitute for the mouse metadata | not stated |

Two of these need attention:
- **`fig3d-ephys-species`:** the criterion asks for mouse VISp cells, but the notebook used all visual areas (185 cells against 148) while printing "VISp". With VISp alone, the two readings agree on partially reproduced.
- **`fig3b-l1-cytoarchitecture`:** the authors rescale the deposited values by scan resolution.
  - The earlier attempt blocked the claim because it thought the resolutions were private, but they are printed in the authors' saved notebook.
  - This attempt used the unscaled values without saying so. The claim holds after rescaling, but the recorded mouse values and the higher human density do not.

Another 13 claims went from blocked to tested because the earlier attempt never tried them. They have no item, since only one attempt tested them.

## 5. What did not fit the protocol
- **Partial outcomes:** the protocol doesn't say what to record when one part of a claim fails and its criterion names no partial level. Five of the differences come from this.
- **"Fixed":** this is the only status for an earlier finding that was wrong from the start, as with finding 9.
- **Split findings:** an earlier finding can point to only one new finding, but finding 5 is now split between 8 and 21.
- **Errors found here:** there is no field to propose correcting the blind attempt's `fig3b` numbers or `fig3d` outcome, so they appear only in the reconciliation.
- **Severity of finding 19:** I rated the zero-filled sweeps `major`, while an earlier review rated them `critical`. The flat 0 mV is visible, IPFX's own reader handles it, and no verifier reviews findings added at this stage.
- **Pilot notes:** `docs/pilot-notes.md` stops at pilot-14, so I took the later changes from `docs/protocol.md`.
