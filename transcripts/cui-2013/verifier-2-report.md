# Verification report, round 2: Cui et al. 2013 on CRCNS mt-1

**Scope**
- Cells are those of `reproduce_cui_2013.ipynb` unless marked "checks" (`fit_checks.ipynb`) or "readings" (`fit_readings.ipynb`).
- The claims file and the attempt record each have 29 claims: 20 tested and 9 blocked.
- `docs/protocol.md` was not in my directory. I followed the task text.
- I did not re-run anything.

## 1. Outcomes and assumptions

**I agree with all 29 outcomes.** Each follows from the printed outputs and the criterion under the adopted reading. Six agreements need a qualification:

| Claim | Qualification |
|---|---|
| best-model-likelihood-gain: reproduced | Passes under one of eight readings (cell 28). |
| fig5d-nssup-farther: reproduced | Holds on 2 of 5 splits (cell 36). With 24 lags, per-unit sparseness or no fixation rule it fails on this split (readings cell 7). |
| fig7b-dssup-drives-divergence: reproduced | Holds on 1 of 5 splits (cell 50) and under only 2 of 8 fit settings (checks cell 16). |
| fig7c-mo-follows-translation: partial | Holds only with the paired t test. The unpaired test gives 0 of 4 levels, so not reproduced (cell 52). |
| fig8c-nssup-no-further-gain: not reproduced | Reverses with the "peak" gain (cell 56). See below. |
| fig5b-circular-variance: partial | Would be reproduced with the alternated refit (cell 32). |

**Assumptions.** Every tested claim except methods-recordings has `assumed: true`, and the assumptions given are reasonable. These points are missing or weak:

- **Gain (sum or peak).** The record adopts Poisson noise because it is the "only reading with errors near the size of Figure 8C" (about 4 to 6%).
  - By that same argument, the peak gain fits vx and vy better: 4.3 to 5.0%, against 1.9 to 2.2% with the sum.
  - The sum fits vz better, at 12 to 13% against 16 to 17%, though both are far from the paper (cell 54).
  - The size argument therefore does not support the sum, and the sum decides fig8c-nssup-no-further-gain. The record should say so.
- **fig7c.** The paired test is in the notes but is not listed as a deviation or assumption, although the outcome depends on it.
- **Grid position and round limit.** Centring the grid on the mean aperture position (O5) and the 8-round limit are missing from the record's deviations. The round limit changes two outcomes under the main reading, fig7b-mo-es-diverge and fig7b-dssup-drives-divergence (checks cell 16).

**Claims file.** I found no misreading of the paper. Two criteria are incomplete, as I said in round 1: methods-recordings has no partial rule, and fig5b does not say which refit decides.

## 2. Text against printed outputs

### Statements that the outputs contradict

1. **Cell 57 and the record (notes and response), fig8c-nssup.** "has p = 0.06 and 0.05 for vx and vy". Cell 56 prints p = 0.04, 0.02 and 0.00, so all three are significant.
   - The response says this comes from "this run, on another machine", but the notebook supplied is not that run.
   - "6 to 7% less error" should be 5 to 7% (6.72, 7.28, 4.86). The record's "7.1, 7.1 and 5.6%" is also not printed.
   - The record's peak-gain values, "-4.3, -6.5, 1.0%", are printed as -6.89, -4.47 and 1.52.
2. **Checks cell 17.** "Same outcome under all eight changes: … `fig5c-suppression-delayed`". Checks cell 15 prints it as partially reproduced with the kernel penalty x 10.
3. **Checks cell 17, counts of changed outcomes.**

   | Claim | Text says | Checks cell 16 prints |
   |---|---|---|
   | fig7c | "not reproduced in three" | four |
   | fig8c-es-decodes-better | "partial in two" | one |
   | fig8c-nssup-no-further-gain | "reproduced in one" | two (kernel x 10, sparseness x 3) |
   | fig8d | "partial in three" | two |

   The record repeats the last error in its fig8d notes ("Three of the changes of the penalties") and response. Its fig8c-nssup notes name only the stronger sparseness penalty and omit kernel x 10.
4. **Checks cell 17.** "Two outcomes differ from the main fit" with 30 rounds. The tables show three, because best-model-likelihood-gain goes from partial to reproduced (against the excitation-only reference used there).
5. **Record, decoding-degrades-off-center.** "from 2.1 to 8.0% (MO) and from 1.9 to 10.0% (full), and those for vz … to about 115%". Cell 60 prints 2.24 to 8.49, 1.89 to 8.36, and about 120 to 121%.
6. **Cell 55 and the record's Figure 8 deviations.** "errors of 23 to 399%". Cell 54 prints 23 to 345% with the sum gain, and up to 568% with the peak gain.
7. **Record, translation-scale finding.** "Scaling it up by 3 or 10 makes it worse in all ten". Checks cell 8 shows x3 better in 1 of 10 files. The statement is true for x10 only.

### Stale decoding numbers

- **Cell 55.** The text gives 2.05, 2.00 and 13.3% (MO) against 1.83, 1.80 and 11.6%. Cell 54 prints 2.15, 2.11 and 13.17 against 1.88, 1.83 and 11.65.
- **Cell 55, held-out test with noise.** The text gives 2.22, 2.14 and 13.5 against 2.55, 2.43 and 14.8. Cell 54 prints 2.25, 2.16 and 13.41 against 2.55, 2.40 and 14.61.
- **Cell 59.** "9, 12 and 6%" for orthogonal units. Cell 58 prints 9.6, 13.2 and 6.9.
- **Record.** The per-split decoding values for fig8c-es and fig8d have the same problem.
- **README.** "move by up to about 0.1 points for vx and vy" understates it. The off-centre vx error differs by 1.6 points, vz by up to 0.3 or more, and p values cross 0.05.

None of these changes an outcome. The text and the record should be regenerated from the notebook that is deposited.

### Small points

- Record, subunit claim: 0.94 on the last split is printed as 0.95 (cell 24).
- Record, fig5a: measured 15.51 is printed as 15.53 (cell 30).
- Cell 37: "because its weights are larger" is an explanation with no printed support.
- Record, temporal-kernel question: "on one split of five" holds for the main latency measure. With the largest positive value, a second split is partial (readings cell 8).

### Omissions from the record's notes that bear on an outcome

- **fig5c:** partial with the kernel penalty x 10.
- **fig5f-group-counts:** partial without the fixation rule, and on 3 of 5 splits with 24 lags.
- **fig6a:** reproduced under two penalty settings (kernel x 10, sparseness / 3).
- **fig7b-dssup:** changes under five of the six penalty and speed-bound settings other than those that keep it (kernel / 10 and sparseness x 3 keep it; 30 rounds is already noted).
- **fig7c:** not reproduced under four penalty settings.

### What checks out

- The other "**Result:" conclusions, the Summary (cell 67) and the README's outcome table agree with the outputs and the record.
- The "nine tested claims" count in cell 66 is right.

### My round-1 reasons

The record states them faithfully, nearly word for word, with the related B points added. Two qualifications:
- The fig6a reason leaves out that 2 of 4 synthetic fits selected the NS-Sup-only model, and that the risk also bears on fig8d.
- The cell numbers quoted are those of the round-1 notebook and no longer match.

The verification text says I found no misreading. It should add that I called the fig5b criterion incomplete.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1 latency sign | Resolved. The largest lobe is used and four measures are shown on all splits (cells 19, 34). |
| B2 24 lags | Resolved. All five splits are run and the main notebook reports it. |
| B3 sign and identifiability | Answered and disclosed, but the limitation remains. |
| B4 fig7a on all data | Resolved (cell 46). |
| B5 gain, window, repeats | Window and repeats resolved. The choice of gain is disclosed but weakly justified. |
| B6 held-out decoding | Resolved. The gain holds on held-out motions with noise. |
| B7 penalties | Run, but misreported in places (section 2). |
| B8 split dependence | Resolved. It is marked in the summary, README and record. |
| B9 drift speed | Resolved. |
| B10 amplitudes | Tested. The low translation in Cell16 to Cell25 is still unexplained. |
| B11 Cell77, B12 repeated blocks, B13 convergence | Resolved. |
| C: velocity field, README text, per-unit signs, fig5b refit by split | Resolved. |
| C: values read from figures | Still not re-measured. |

**What remains that bears on a conclusion**
1. The sum or peak gain decides fig8c-nssup-no-further-gain, and the reason given does not favour the sum.
2. The fit selects both components in only 1 of 8 simulated responses with antagonistic DS-Sup and NS-Sup (checks cell 11). This makes fig6a weak evidence, as stated. It could also distort the antagonistic group in fig8d, where the record cites only the group's small size.
3. In 9 of 27 units the main lobe of the "NS-Sup" kernel raises the rate (cell 19). This limits every claim about NS-Sup and is disclosed.
4. The dependence on penalties for fig5c, fig6a, fig7b-dssup and fig7c must be stated correctly.
5. The incorrect p values for fig8c-nssup must be corrected.

## 4. Findings rated critical

Findings 1, 2 and 3 are rated `critical`. None gives `versions` or `fixed_in`, and the data set has one unversioned release, so there is nothing to check on that.

**Finding 1, multisite duplicates (`finding-multisite-duplicates`, cell 5): shown. I agree with critical.**
- All 21 files are identical to the first file of their recording, with 16 channels in `spkt` and `spkbinned` matching the count of channel 1.
- There are five recordings, with 7, 1, 5, 5 and 3 files. One "set" (clu216) is therefore a single file.
- The repeated `cellid` is a hint, but nothing says the responses are the same. Taking the files as given counts one response up to seven times.

**Finding 2, Cell6 offset (`finding-cell6-offset`, cell 7): shown. I agree with critical.**
- The correlation is 0.03 at zero offset and 0.999 at 57,504 frames (960.3 s).
- It affects only analyses that use `spkt`. `spkbinned` is aligned with the stimulus, and the finding could say so.

**Finding 3, spikes after the stimulus (`finding-spikes-after-stimulus`, cell 6): partly shown. I would split it.**
- The cell shows the shared train: 3,903 spikes each, with 3,902 of 3,902 intervals equal.
- It lists 19 files with spikes outside the stimulus. The finding's 18 is right once Cell6 is excluded, but the cell does not say so.
- "Up to 24 minutes" is shown in cell 62 (Cell48, 23.98 min), and the match with `spkbinned` in cell 3. Neither is in the named cell.
- "At least one of the two files holds spikes of another unit" is an inference. It holds only if clu095 and clu096 are different units, as their labels say.
- **My rating:** `critical` for the Cell33/Cell34 shared train. `minor` for the trailing spikes in the 18 files, because comparing spike times with the stimulus length reveals them and they are easy to drop.
