I've tested all 24 claims on PhysioNet inipdmsa 1.0 and handed over for verification. 17 are reproduced, 1 partially reproduced, 1 not reproduced and 3 blocked for missing data. The notebook runs in 8 s, and `entry.py all` and `check` pass with 0 errors.

### 1. Outcome per claim

| Claim | Outcome |
|---|---|
| participant-flow | reproduced (9 INI, 6 placebo randomized, 14 analysed) |
| medications | blocked, `data_missing` |
| table1-demographics | partially reproduced: 13 of 14 testable values match; placebo disease duration is 5.17 years against 4.6; levodopa dose can't be tested |
| table1-groups-similar | reproduced (smallest p 0.278; levodopa dose not tested) |
| baseline-outcomes-similar | not reproduced, assumed: baseline FAS differs, p 0.021 to 0.041 under every reading except M2 |
| fas-total-ini-better-than-placebo | reproduced, assumed (M1 p = 0.021; M2 p = 0.27) |
| fas-percent-change | reproduced (+5.81%, -6.09%) |
| fas-letters | reproduced, assumed (S 0.025, F 0.090, A 0.083) |
| fas-within-group-unchanged | reproduced (p 0.370, 0.491) |
| fas-effect-size | reproduced (d 1.31 to 1.42 under all three readings) |
| fas-within-normal-range | reproduced |
| hy-decreased-ini | reproduced (2.625 to 2.0, p 0.038) |
| hy-placebo-unchanged | reproduced (p 1.0) |
| hy-between-groups-no-difference | reproduced (all readings p ≥ 0.114) |
| updrs3-decreased-ini | reproduced (31.5 to 25.6, p 0.022) |
| updrs3-placebo-unchanged | reproduced (p 0.824; the paper prints 0.27) |
| updrs1-trend-ini | reproduced (p 0.072) |
| bradykinesia-trend-ini | reproduced (p 0.087) |
| updrs-between-groups-no-difference | reproduced |
| moca-bdi-no-difference | reproduced |
| gait-unchanged | reproduced |
| vitals-unchanged | blocked, `data_missing`: no post-treatment heart rate or blood pressure; glucose tests p 0.055 and 0.446 are in the notes |
| msa-case-stable | reproduced, assumed: all 16 scores match |
| safety-no-hypoglycemia | blocked, `data_missing`: no adverse event records |

### 2. Dataset, assumptions and questions

The dataset is two per-subject CSV tables and a data dictionary. All three files match their SHA-256 checksums. The two tables agree with each other, and no subject appears twice. Problems recorded as findings:
- **Major:** there is no post-treatment heart rate, blood pressure or weight.
- **Major:** `PD-Table1.csv` has two pre-treatment column blocks with repeated names and nothing saying which visit each is. The dictionary covers only 25 of the 52 columns.
- **Major:** gait speed is 5 m divided by walk duration, and stride is about 144 inches (3.66 m) divided by steps. The paper describes a 4 m walk.
- **Minor:**
  - No medications, levodopa dose or adverse event records.
  - The MSA subject is coded as a man; the paper says female.
  - The placebo disease duration mean differs from Table 1.
  - Study 8's height (61.1 in) doesn't fit its BMI.
  - Missing values are written four ways.
  - Four placebo paired-test p values differ from the paper's, though the means match.

There are also two findings about the paper itself:
- **Swapped speeds:** Table 2's post-treatment gait speeds look swapped between the groups.
- **Question for the paper's authors:** which effect of the "repeated measures MANOVA adjusted for age" gives Table 2's p values.

Assumptions:
- **Between-group test:** I took the group effect over both visits with age as covariate (M1). The Methods' wording describes that test, and it reproduces 10 of 16 of Table 2's printed p values within 0.01; M2 reproduces none and M3 one. The notebook shows all three.
- **Baseline columns:** I took the second pre-treatment block as the baseline. It gives the paper's baseline vital signs to the decimal and the MSA case's MoCA of 30; the first block gives 27.

I asked no questions of a reader.

### 3. Where the protocol was unclear or didn't fit
1. **Claims that can only be partly tested.** The protocol doesn't say what to do when only part of a claim's data exists. For vitals-unchanged, two of eight tests can run, so I blocked it and put the glucose results in the notes. For table1-demographics, the criterion allows untestable variables but has no rule for a partial match, so I used `partially_reproduced`.
2. **`measured` with unmeasurable values.** `measured` must have one value per expected value, but there is no way to mark one as not measured (the levodopa dose). I left `measured` out and gave the values in the notes.
3. **Clock check.** The step 2 check that every data stream shares one clock doesn't apply to tables of scores. The notebook says so.
4. **Seeds.** Nothing uses random draws, so no seed was used. The notebook states this.
5. **Basis for an assumption.** The protocol lists the paper, cited methods, code and field practice as the basis. I also used how closely each reading matches the printed p values, and recorded that as part of the reason.
6. **Paper-versus-data mismatches.** The rule "a mismatch between the files and the paper is about the data" fits badly when the data agree with the paper elsewhere. For the placebo paired p values, I followed the rule and filed it as about the data, rated minor.

### 4. Runtime and failures
The session ran from 18:02 to 18:22 UTC. Nothing failed. The first notebook run hit a pandas join bug, which I fixed. The working tree has untracked dotfiles at the repository root that I did not create (they are sandbox device mounts); I left them alone. Nothing is committed.

Files are in `entries/novak-2019/`:
- `reproduce_novak_2019.ipynb`
- `inipd.py`
- `entry.yaml`
- `README.md`
- `requirements.in`
- `requirements.lock.txt`

The attempt record is `attempts/novak-2019-01.yaml`, and the verifier's package is in `executed/novak-2019/handover/`.
