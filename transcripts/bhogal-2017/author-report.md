All 15 claims were tested on PhysioNet osv 1.0.0 and none are blocked: 10 reproduced, 2 partially reproduced and 3 not reproduced. `tools/entry.py all` reports 0 errors, and the notebook passed a clean run in 119 s. The handover package is built in `executed/bhogal-2017/handover/`.

## 1. Outcomes

| Claim | Outcome | Key number |
|---|---|---|
| population-groups | reproduced | 36 people: 20 young (9 men, 11 women), 16 old (8, 8); ages 21.05 and 49.94; age test p = 3.1e-07 |
| table1-mean-sd-spo2 | reproduced | mean SpO2 97.706 %, mean SD 0.707 % |
| poincare-sd2-greater-than-sd1 | partially reproduced | SD2 0.987 matches, but SD1 is 0.153 (paper 0.500); SD2 > SD1 in all 36 |
| fig3-mean-spo2-vs-sd | reproduced | r = -0.737 |
| table1-dfa-alpha | reproduced, rests on an assumption | alpha1 1.304, alpha2 0.872 with the split in the authors' script; fails under the claims file's readings (a) and (b) |
| dfa-alpha-not-correlated-with-mean-spo2 | not reproduced | alpha1 correlates with mean SpO2 (r = -0.65, p = 1.5e-05) under every reading |
| table1-sample-entropy | not reproduced | 0.112 at m = 2; the m = 0 estimate gives 0.877 |
| osv-entropy-vs-hrv-rrv | reproduced | 0.112 is below 1.8 and nearer 1 |
| fig5-sample-entropy-vs-mean-spo2 | not reproduced | r = -0.689 at m = 2 (paper -0.779); m = 0 gives -0.782 |
| fig6-mse-increases-with-scale | reproduced | rises 0.11 to about 1.0, over 18 or 19 of 19 steps |
| mse-sum-vs-mean-spo2 | reproduced | r = -0.664 |
| table2-no-age-difference-spo2-sd-dfa | reproduced | p = 0.090, 0.409, 0.102, 0.781, the same as Table 2 |
| table2-no-age-difference-sample-entropy | partially reproduced | no difference (p = 0.31), but group means at m = 2 are far from the table |
| fig7-mse-lower-in-old | reproduced | F 98.88 and 65.34 against the paper's 99.02 and 65.44; not significant with participants as the unit (p 0.17 to 0.21) |
| no-sex-difference | reproduced | smallest p = 0.216 |

## 2. Dataset, assumptions and questions

**The data match their description.** The checks that passed:
- 36 records at 1 Hz in %, each 59.8 to 60.8 minutes long, with no missing values.
- The WFDB and text copies are identical once rounded to 0.1 %.
- The record headers agree with `participants.csv`.
- No recording was deposited twice.
- Group sizes, sex counts and ages match the Methods.
- Every file matches its listed SHA-256.

**Two minor findings about the data:**
- Eight records hold SpO2 values above 100 %, up to 100.6 %; in record 230117B they are 3.1 % of the samples.
- Smoking status is spelled five ways for three categories.

**The dataset includes the authors' own script, `matlab-script.m`.** It runs PhysioNet's DFA and MSE programs and its sample entropy code, and these reproduce the paper's DFA, sample entropy and MSE numbers almost exactly. Comparing them shows four things about the paper:
- **Sample entropy:** the paper's 0.877 is the m = 0 estimate that `sampen(A,2,0.2)` returns first, not the m = 2 the Methods state. Recorded as a code mismatch.
- **SD1:** the paper's 0.500 equals the SD of SpO2 divided by √2, not the standard Poincaré SD1.
- **MSE age effect:** it only holds in the paper's ANOVA on the 40 group-by-scale means. With participants as the unit it is not significant.
- **Participant count:** the Results say one participant was excluded, but the tables, the Methods and the dataset all count 36.

**One assumption:** the DFA split into alpha1 and alpha2 is taken from the authors' script (box sizes 4 to 45 and 49 onwards). All readings named in the claims file are shown too.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- Confirm that the script's DFA split was used for every participant.
- Confirm the MSE parameters: m 2, r 0.15 times the SD of the original series.

**Questions to a reader:** none. I don't think the claims file misreads the paper; the details it leaves open are settled by the authors' code.

## 3. Where the protocol was unclear

1. **Code deposited inside the dataset.** Readers never see the dataset, so the claims file's DFA readings missed the authors' script, which settles the split. The protocol does not say whether an author may add a reading that the criterion doesn't list. I treated the script as the paper's code under Author step 1.6, adopted its split as an assumption, and showed readings (a) and (b) as well.
2. **Claims of absence that also carry expected values.** table2-no-age-difference-sample-entropy says "reproduced when p >= 0.05" but also lists expected group means, which miss badly. I recorded it as partially reproduced and explained why in the notes.
3. **Clock check.** The step that checks every data stream shares the trial table's clock does not apply: each record has one signal and no events. I said so in the notebook.

## 4. Runtime and failures

- The notebook takes about 2 minutes, most of it the duplicate check and the entropy calculations; peak memory is 0.22 GB.
- The whole author run took about 25 minutes of wall time.
- `tools/entry.py` first failed because `pyyaml` was not installed. I installed it with `jsonschema` and `nbformat` in a temporary environment, and it then ran without problems.
- Nothing else failed.
- The repository root has untracked files I did not create (`.bashrc`, `.idea`, `scripts`, and others). I left them alone; the workflow's commit should leave them out.

Files are in `entries/bhogal-2017/` and `attempts/`:
- reproduce_bhogal_2017.ipynb
- osv.py
- entry.yaml
- README.md
- requirements.in
- requirements.lock.txt
- bhogal-2017-01.yaml (in `attempts/`)
