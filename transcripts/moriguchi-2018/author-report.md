I finished steps 1 to 5 of the Author section and ran the handover (step 6). Twelve claims were tested and all are reproduced; the five EMG claims are blocked because the data they need is not in the dataset. `python tools/entry.py all` reports 0 errors and the notebook passes in 118 s. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| fig1-pp-forefoot-decrease | reproduced |
| fig1-pp-rearfoot-decrease | reproduced |
| fig1-pp-total-decrease | reproduced |
| fig2-pti-forefoot-decrease | reproduced |
| fig2-pti-rearfoot-decrease | reproduced |
| fig2-pti-total-decrease | reproduced |
| fig12-midfoot-unchanged | reproduced (under one middle step per walk the midfoot pressure means are outside tolerance) |
| table1-rom-unchanged | reproduced (17 subjects; means equal Table 1, P-values differ) |
| table2-gait-parameters-unchanged | reproduced (4 of 5 P-values equal the paper's) |
| fig3-hsff-up-ff-down | reproduced (both parts only with all steps but the first and last) |
| fig3-forefoot-contact-decrease | reproduced |
| fig3-rearfoot-contact-decrease | reproduced, but only after the duplicated walks are removed; as deposited it would be partially reproduced |
| muscle-activation-sequence, table3-gm-onset-delayed, table3-gm-peak-delayed, table3-gm-unchanged, table3-ta-unchanged | blocked, `data_missing` |

## 2. The dataset, assumptions and questions

What the files hold:
- **Pressure:** one file per walk with the authors' own per-step table for each foot area (start, end, duration, peak pressure, pressure time integral). The area boundaries and the PTI definition are therefore theirs (claims header O3 and O4).
- **Summary sheet:** the per-subject values behind Tables 1 and 2.
- **EMG:** raw signals only, for 9 of the 20 subjects.

Problems found, each with its own tagged notebook cell:
1. Critical: subject 007's four post-ES walks are the same data as subject 009's four pre-ES walks (three files are byte-identical).
2. Critical: three more pairs of walks share their rear foot, midfoot and total tables. One pair is a pre-ES and a post-ES walk of subject 019. Subjects 005 and 006 also share a forefoot table.
3. Major: in ten walks the total-surface table disagrees with the area tables of the same file.
4. Major: there is no heel strike signal for the EMG and no maximum contraction recordings, and only 9 subjects have EMG.
5. Major: the EMG and pressure files do not start at the same time. In none of 72 walks does the best alignment fall within 0.1 s of zero; it ranges from -6 to 6 s.
6. Minor: some EMG walks clip near 3.34. Some labels are misspelled, some Summary-sheet values are missing (age for 2 subjects, range of motion for 3), and a few EMG time values are broken.
7. Minor: Table 2 prints P = 0.99 for the number of steps, but the deposited values give 0.675. Table 1's P-values are not reproduced either.

**Cleaning choice:** the main analysis drops these 21 walks, which leaves 17 subjects, and shows the data as deposited beside it. It follows the protocol's "count each recording once". The only outcome that depends on it is the rear foot contact claim. I did not mark it `assumed`; a deviation states it.

**Other choices:**
- The pressure files hold one foot, which the files don't name. I took it as the right foot, the side of the EMG.
- Which steps of a walk the paper used is open (O2). I ran both readings the claims file lists, as it requires.

**Question for the paper's authors** (recorded as a `methods_unavailable` finding): which steps of each walk, and which foot, were used?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. The protocol has no rule for handling duplicated or self-inconsistent recordings when it isn't known which copy belongs where. I dropped every copy and showed the data as deposited beside it. I did not set `assumed`, because the cleaning is not a paper method; a deviation says it decides one outcome.
2. `assumed` is defined only for method choices left open by the paper, not for data-handling choices like the one above. I used deviations and notes instead.
3. The archive guide says to give the SHA-256 of each file read in the notebook header, but a markdown header can't hold computed values. They are printed by the first code cell instead.
4. The protocol requires showing that data streams share a clock, but doesn't say how to record a clock that fails when no claim can be tested. I recorded it as its own finding (`metadata_insufficient`, major).
5. Severity of the clock finding: "signals on different clocks" is listed as a critical example. Here the files never claim a shared clock, so I rated it major.
6. It is unclear whether `measured` should come from the first reading listed even when that reading's means fall outside tolerance (the midfoot claim). I followed the rule and recorded the middle-step values, and the notes say they are outside tolerance.

## 4. Runtime and failures

- **Runtime:** about 25 minutes of work. The notebook runs in about 2 minutes.
- **Failures:** the first notebook run failed because two EMG files have "]" in place of a time value. The helper now reads those cells as missing, and this is reported in the labels finding.
- **Untracked files:** the working tree has untracked files I did not create (`.bashrc`, `.idea`, `scripts` and others), so check what the workflow's commit picks up. My changes are `attempts/moriguchi-2018-01.yaml` and `entries/moriguchi-2018/`.
