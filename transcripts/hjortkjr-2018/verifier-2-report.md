# Verification report, round 2: doi:10.1111/ejn.13855, Zenodo 1158410

`docs/protocol.md` was not among my files, so I followed the request, the claims file and the attempt record. I did not re-run anything.

**Main result.** I agree with all 28 outcomes. However, much of the prose quotes a different run from the one printed in this notebook. In one place this changes what can be said: the claim that the theta n-back effect depends on excluding subject 6 is not supported by the printed numbers.

## 1. Outcomes and assumptions

The record has 28 outcomes: 19 reproduced, 1 partially reproduced, 1 not reproduced and 7 blocked. **I agree with every one.** The printed outputs meet the claims-file criteria under the main reading. I found no place where the claims file misreads the paper.

Nine outcomes are marked `assumed: true`, and each states its assumption.

| Claim | Is the assumption reasonable? |
|---|---|
| theta-rises-at-trial-start, theta-no-clusters, theta-no-noise-effect | Yes. O1a is closer to the paper, and O1b gives the opposite result (cells 40, 37, 31). |
| no-2back-specific-decline-in-power-or-pupil | Yes. The paper names no test. |
| band-entrainment-above-noise-floor | Yes. The claim is about group means, and the alternative is stated. |
| delta-entrainment-decreases-nback | Yes, but fragile: 4 of 16 readings pass (cell 84). |
| theta-entrainment-decreases-nback | Marking it is reasonable, but the subject 6 explanation needs correcting (section 2B). |
| trf-peak-no-nback-effect | The choice is allowed, but **the reason given is wrong**. |
| theta-entrainment-decreases-noise | The choice is allowed, but the reason is incomplete. |

- **Penalty (O4a).** The record adopts the derivative penalty "as the default of the toolbox the Methods link". Cell 45 says "the derivative is the linked toolbox's default".
  - Cell 46 prints the default as `K=[10,0]`, and order 0 is ordinary ridge. The derivative applies only when `K` is given as one number.
  - Cell 47 says this correctly and so contradicts cell 45.
  - The same error is in the record's `inputs`, in its TRF question ("that FindTRF.m applies by default") and in `nback.py:14-15`.
  - It matters because the identity penalty with averaged TRFs (O4b with O5b) makes this claim partial (p = 0.026 and 0.028, cell 61). The toolbox demonstration also averages TRFs.
- **Joining trials (O5a).** For theta noise, the record cites the demonstration in support of O6a. It does not say that the same demonstration goes against O5a. Cell 47 does say so. With O5b, p is 0.054 (cell 87).

## 2. Sentences against the printed outputs

### A. The prose comes from a different run

The printed main results are the same as those in my round-1 report. The conclusions, README and record give other values. No outcome changes.

| Text cell | Text says | Output prints (cell) |
|---|---|---|
| 29 | "F(1, 18) = 10.85"; "close to the paper's 10.88" | 10.88, equal to the paper's (28) |
| 32 | "p = 0.97, difference 0.0006" | p = 0.96, 0.0009 (31) |
| 38 | "P = 0.020 in the main reading, at Fp1, Fpz and AFz; 0.016 to 0.022 over five seeds" | P = 0.0232 at Fpz and AFz only; 0.0206 to 0.0256 (37) |
| 44 | "-0.062 (theta…) and -0.032 (alpha…)" | -0.061 and -0.031 (43) |
| 59 | "F(1, 18) = 19.23" | 19.08 (58) |
| 62 | "F(1, 18) = 1.30"; "p = 0.027 with cleaning" | 1.32; 0.026 (61) |
| 65 | "r = 0.0725 … 0.0486" | 0.0727, 0.0487 (64) |
| 68 | "0.0117 (F(1, 18) = 16.10" | 0.0116, 16.06 (67) |
| 73 | "F(1, 18) = 12.38"; "0.0177" | 12.26 (72); 0.0176 (70) |
| 76 | "F(1, 18) = 0.24, p = 0.63"; "0.0142 in 2-back"; "-0.0077" | 0.23, 0.64; 0.0141; -0.0078 (75) |
| 82 | "0.0181 (F(1, 18) = 15.06, p = 0.0011" | 0.0180, 14.81, 0.0012 (81) |
| 85 | "0.0124 (F(1, 18) = 4.93, p = 0.040"; "0.052 to 0.062" | 0.0125, 4.94, 0.039; 0.052 to 0.061 (84) |
| 88 | "0.0171 (F(1, 18) = 4.76, p = 0.043"; "0.052 to 0.070"; "p = 0.17"; "0.017 to 0.084" | 0.0170, 4.67, 0.0445; 0.054 to 0.072; 0.18 (87); 0.018 to 0.088 (93) |
| 91 | "0.0130 (F(1, 18) = 6.90, p = 0.017"; "p = 0.10" | 0.0131, 7.02, 0.016 (90); 0.094 (93) |
| 94 | Delta: "18.6%", "p = 0.099" | 20.1%, 0.092 (93) |
| 94 | Theta noise: "51.7%", "p = 0.031" | 49.0%, 0.033 (93) |
| 94 | Theta n-back: "9.5%", "p = 0.10", "p = 0.050" | 11.0%, 0.094, 0.046 (93) |
| 94 | Broadband n-back: "p = 0.017", "76%" | 0.016, 81.8% (93) |

The same values recur in these places:
- **README:** "p = 0.040", "p = 0.043", "p = 0.017, or 0.10 with all 22 subjects".
- **Cell 97:** "p = 0.040 and 0.043".
- **Attempt record:** the notes and deviations for these claims, the list finding ("0.0177"), and several responses. Those responses are "F is 10.85 in the new run", "0.016 to 0.022 over seeds", "76%", "18.6%", "51.7%" and "p = 0.050 with that subject, 0.10 with all 22".

### B. Sentences wrong in substance

- **Cell 97:** "The theta n-back effect depends on excluding subject 6." Not supported. With subject 6 put back alone, p = 0.046 and the effect holds (cell 93).
  - It is lost when subject 6 returns with subject 10 (0.057) or 13 (0.078), or when all three return (0.094).
  - The record's response, "it depends on leaving out subject 6 (p = 0.050 with that subject…)", has the same problem.
  - Dependence on the choice of exclusions in general is supported: 11.0% of choices give p < 0.05.
- **Cell 97:** "Between the run reviewed in round 1 and this one, the F values … differed by up to 2%". The printed F values here equal those of round 1. The 2% is the gap between the prose and the outputs.
- **Cell 45, and the record:** the "toolbox's default" statement (section 1).
- **README:** "'On an assumption' means that another reading … gives a different outcome, or that the outcome depends on which three subjects are excluded". This does not cover no-2back-specific-decline, where no reading changes the outcome (cell 43). It is assumed because the paper names no test.
- **Cell 19:** "Theta at AFz loses 0.4 to 5.7 dB". Cell 17 prints up to 5.8.

I found no other unsupported sentence in the "**Result:" cells, the Summary, the README or the record's notes.

### C. My round-1 reasons in the record

They are stated accurately, with the right numbers and close to my wording. Two points are not attached to any claim:
- Problem 11 (the 0.821 trial pair). Cells 3 and 4 and the last finding answer it.
- The general part of problem 1, on the cleaning thresholds.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Cleaning rules, O1a against O1b | Resolved. The outcomes are marked, and cells 16 to 18 show what was removed. |
| 2. Noise-floor level | Resolved as far as the paper allows. |
| 3. Fragile delta n-back and theta noise effects | Resolved. Both are called not robust. |
| 4. "Before the noise" window | Resolved (cells 40, 41). |
| 5. Lists confounded with noise | Resolved. The wording is corrected. |
| 6. Unequal trial rejection | Resolved (cells 13, 14). |
| 7. Joined r against an averaged floor | Resolved in code and output (cell 78). |
| 8. Whole-epoch divisor | Resolved. 64 comparisons, smallest p = 0.137. |
| 9. 3.8 against 7.6 neighbours | Disclosed. It does not affect a conclusion. |
| 10. Rank test for latency | Resolved. Wilcoxon p = 0.0036 (cell 55). |
| 11. The 0.821 pair | Resolved. Subject 22, trials 22 and 23, a transient at the first samples. |
| 12. Zenodo search output | Resolved (cell 96). |
| Lambda sweep, exclusion table, toolbox code | Supplied (cells 49, 93, 46). |

**What remains that bears on a conclusion**
1. Correct the subject 6 statement in cells 94 and 97 and in the record.
2. Correct the reason for O4a, on which trf-peak-no-nback-effect rests. State that the demonstration goes against O5a.
3. Make the prose, README and record match the printed run. This changes no outcome.
4. Some points cannot be settled from the deposit:
   - the paper's three excluded subjects
   - its cleaning choices
   - the noise-floor level
   - the penalty and trial joining
   - whether the n-back codes are correct

## 4. Critical findings

**No finding is rated `critical`.** The record has 12 findings, rated `major` or `minor` or left unrated. None gives `versions` or `fixed_in`. I see none that should be raised to `critical`, because the printed checks show no mislabelled, duplicated or misaligned data. The n-back code cannot be checked independently.

Some findings name a cell that shows only part of what they state:
- **Finding 3:** the offsets of "about 128,000" are in cell 3. The named cell 8 shows 15,841 for one subject.
- **Finding 4:** the evoked response at time 0 is in cell 5, not the named cell 7.
- **Finding 5:** "12 of 22 subjects" comes from cell 13, not the named cell 9.
- **Finding 12:** "16 of 22 subjects" and r = 0.82 are in cell 3. The named cell 10 shows subject 7 only.
