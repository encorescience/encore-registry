I added the `reconciliation` block to `attempts/gonzalez-suarez-2022-02.yaml`. `python tools/entry.py check entries/gonzalez-suarez-2022` gives 0 errors, and both notebooks pass `entry.py run`. Nothing is committed.

**1. Blind: yes.** The audit printed three lines. All three are the author's own material: the URL of its own run, the protocol's link to `docs/pilot-notes.md`, and its own record-building cell. None points at `gonzalez-suarez-2022-01`.

**2. Earlier findings**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | No stimulus, epochs or ROIs in any file | still_present | 1 |
| 2 | Series rate 3.0 Hz against an imaging rate of 13 Hz | still_present | 6 |
| 3 | Labelled \DeltaF/F but holds raw counts | still_present | 7 |
| 4 | Same-label CT1 duplicate, and the genotype conflict of sub-17211098749219193431 | still_present | 3 (same-label part in 2) |
| 5 | 16 movies deposited twice under two site labels | still_present | 2 |
| 6 | No identifier for the fly | still_present | 4 |
| 7 | Recordings the paper used are not marked | still_present | 4 |
| 8 | Spatial filter width 1000 times too narrow in the code | still_present | 13 |
| 9 | A = 6 in the Methods, A = 2 in the code | still_present | 10 |
| 10 | Gain-sweep and silencing scripts deconvolve twice and do not run as committed | still_present, checked in `earlier_findings.ipynb` | 14 (added, `found: on_prompt`) |
| 11 | Questions for the authors | still_present | 12 (part 3 is in 10; part 2 has no counterpart) |

One detail on earlier finding 5: the blind attempt's finding 2 says there are 11 Tm3 sloRNAi/Axons pairs. The table its own notebook prints has 10, which is what the earlier record says. I recorded this in the note and left the statement unchanged.

**3. New findings:** 5, 8, 9 and 11. Finding 14 is not new: it is the earlier finding 10, added on prompt.

**4. Outcomes that changed:** five claims went from reproduced in `-01` to blocked (`data_missing`) in `-02`:
- fig7fh-model-excitatory-shifts
- fig7jl-model-reversal
- fig7op-parallel-model-excitatory
- fig7qr-parallel-model-inhibitory
- figs7-model-robustness

All five have cause `label`, confidence `high`, and supports `blocked`. Both attempts ran the circuit model on the paper's code kernels (`filterData_250ms_deconv_20220206.mat`) and got the same numbers, for example 28.47 and 26.39 deg/s, and 22.99 against 7.50. The earlier attempt let that variant decide the outcome. The claims file makes kernels extracted from the dataset the main reading and says the code's file is to be reported apart. The dataset holds no stimulus, so the main reading cannot be run, which supports the block.

**5. What did not fit the protocol**
- The repository history is squashed into one commit. As a result, `git log -1 -- attempts/gonzalez-suarez-2022-01.yaml` returns HEAD, whose entry is the blind attempt's. Also, `earlier-entry/` was empty. I could not read the earlier attempt's notebooks or helpers. I diagnosed the outcome differences from the two records, the claims file and this entry's code, which was enough here because both attempts recorded the same numbers.
- Earlier finding 10 is about the paper's code, not the dataset files, so "check on version 0.220805.1724" does not quite apply. I checked it against the code at commit 100bb2f, the commit both attempts read.
- Earlier finding 11 is a multi-part question that maps onto two of the new findings. The schema allows only one `now`, so I named the other finding in the note.
- Untracked dotfiles and folders (`.bashrc`, `.idea`, `.vscode`, `scripts/` and others) showed up in the working tree during the run. I did not create them, and they should not be committed.
