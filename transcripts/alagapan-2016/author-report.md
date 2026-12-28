The attempt on alagapan-2016 is recorded: 22 of 26 claims reproduced, 1 not reproduced and 3 blocked. The entry passes `tools/entry.py all`, and the handover for the verifier is built. Nothing was committed. `git status` also lists an untracked `scripts`; it is a sandbox placeholder, not mine, and should not be staged.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| static-osc-strength-endogenous | reproduced, assumed (percent change) |
| static-osc-strength-stimulation, static-stim-strength, static-state-dependence | reproduced |
| network-eyes-closed, network-eyes-open, network-task-engaged | reproduced |
| network-no-thalamus, network-no-cortico-cortical | blocked, `methods_underspecified` |
| artifact-suppression | blocked, `data_missing` (no recorded voltage) |
| p001-stimulation-during, p001-endogenous-during, p001-no-state-difference-during | reproduced |
| p001-peak-shift-during | **not reproduced** |
| p001-peak-shift-after | reproduced, assumed (search range) |
| p001-endogenous-after, p001-stimulation-after | reproduced |
| p005-endogenous-during | reproduced, assumed (which endogenous peak) |
| p005-stimulation-during | reproduced, assumed (band width) |
| p005-endogenous-after, p005-stimulation-after | reproduced |
| p008-endogenous-during, p008-endogenous-after, p008-stimulation-during, p008-stimulation-after | reproduced |
| figs5-local-enhancement | reproduced when participants are pooled |

- **The claim not reproduced is fragile.** Neither search range in the claims file shows P001's peak shifting during stimulation. Searching from 7 Hz on trial-averaged spectra gives 8.95 Hz, p = 0.0108; the paper prints 9 Hz, p = 0.010. I found that range by scanning the data, so it is reported but does not decide the outcome.
- **The S5 Fig result hides differences.** "No change beyond 20 mm" holds only for the pool: P001 and P008 rise there, P005 falls, and they cancel.

## 2. The dataset, assumptions and questions

**Findings about the data**
- **P005, electrode 4 (major):** its deposited modulation indices do not follow from its deposited spectra. The other 37 electrodes agree to 1e-6 or better.
- **Distance table (major):** the row order is undocumented and differs between participants. Taken in file order, distances are wrong for P005 and P008. P008 also has 12 empty rows.
- **Missing data (major):** the raw ECoG and the S1 Fig simulations are not in the record.
- **Minor:**
  - The static model's parameter sweep disagrees with its example series.
  - Trial and electrode counts differ from Table 1.
  - Several file conventions are undocumented.
  - Some power remains at 30 to 50 Hz near the electrodes during stimulation.

**Assumptions:** the four marked in the table. I also assumed that P005's group of five distance rows covers three eyes-closed trials.

**Questions for the paper's authors**
1. Was the endogenous band centred on each electrode's own eyes-closed peak? The deposited indices show this, and the paper does not say it.
2. What range was searched for P001's peak, and were spectra averaged over electrodes first?
3. How was the network model stimulated? With the printed pulse and Table 2 values, the rebuilt model does not respond, and its eyes-closed state does not oscillate.
4. Is the violet line in Figure 1F a percent change?
5. Which data are right for P005's electrode 4?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. **A reading found in the data.** It does not say what to do when the data reveal a method the criterion does not list (per-electrode peaks, the 7 Hz search). I showed both and let neither decide an outcome.
2. **When to set `assumed`.** It is unclear for a rule met by "any combination of readings". I set it where the main readings fail or the listed readings disagree.
3. **Which value to record under `measured`** when only some combinations pass. I used a passing combination and named it in the notes.
4. **Band edges.** Neither the paper nor the claims file says whether edge bins count. I ran both; the main reading leaves them out, as the deposited indices do.
5. **"Higher than before" in a noisy simulation.** The criterion gives no test. I used eight repetitions and a one-sided Wilcoxon test.
6. **A failed precondition inside a criterion.** No blocking reason is named for it. I used `methods_underspecified`.
7. **Equations missing from `paper/`.** The text file drops them, so I read them at Europe PMC.
8. **A sibling deposit.** Zenodo record 45783 has the same title and restricted files. The protocol does not cover this; I noted it and did not use it.
9. **Severity when it is unknown which of two arrays is wrong.** I used `major`, following the "at most major" rule.

## 4. Runtime and failures

The notebook takes about 5 minutes, nearly all of it network simulation. The whole attempt took about 50 minutes of the 5 hours. No analysis had to be cut for time or memory, and nothing in the final run failed.

The entry is in `entries/alagapan-2016/` and the record is `attempts/alagapan-2016-01.yaml`.
