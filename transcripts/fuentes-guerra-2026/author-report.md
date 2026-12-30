The attempt on Fuentes-Guerra Toral et al. (2026) is finished and handed over. All 13 claims were tested and none is blocked: 7 reproduced, 5 partially reproduced and 1 not reproduced. Both notebooks run cleanly and `entry.py check` gives 0 errors. Nothing was committed or pushed.

## 1. Outcomes

| Claim | Outcome | Result here (paper) |
|---|---|---|
| `behaviour-eeg-link` (added by me) | reproduced | 25 of 25 participants match over 804 trials; sub-05 agrees on 99.0% |
| `fig2ab-rt-cueing-effect` | reproduced | 677 and 715 ms, effect -38.1 ms (-37) |
| `fig2cd-accuracy-no-cueing-effect` | reproduced, assumed, fragile | p = 0.057 (0.145) |
| `accuracy-bayes-factor` | partially reproduced | BF10 0.052 (0.28) |
| `fig2ef-drift-rate` | partially reproduced | 0.344 (0.313 ± 0.028) |
| `table1-hddm-model-selection` | partially reproduced | same order, DICs about 950 lower |
| `fig3a-animacy-decoding` | partially reproduced, assumed | 168 to 520 ms (128 to 520) |
| `fig3a-preprobe-decoding` | not reproduced, assumed | p = 0.070 (0.040) |
| `suppl-decoding-by-cue-side` | partially reproduced, assumed | three clusters between 88 and 1,000 ms (one, 200 to 1,000) |
| `suppl-preprobe-decoding-by-cue-side` | reproduced, assumed, seed-sensitive | p = 0.033 (0.021); significant under 3 of 5 seeds |
| `fig3b-searchlight-posterior` | reproduced, assumed | the five highest electrodes are all posterior |
| `fig4b-early-congruency-erp` | reproduced, assumed | 136 to 276 ms (136 to 284) |
| `fig4b-late-congruency-erp` | reproduced, assumed | 544 to 768 ms (536 to 756) |

## 2. Dataset, assumptions and questions

**Dataset findings (ds007180 1.0.0)**
- **Major:** the trigger codes have no key.
- **Major:** there are no responses and no record of which image was shown where. Both are only in the paper's OSF project (e3gxj), so that project should also be listed as one of the paper's datasets.
- **Minor:** the sidecars name a different amplifier and different stimulus software than the Methods.
- **Minor:** 20.5% of cue-to-probe intervals exceed the stated 350 ms.

**Assumptions**
- **Eye components and rejected trials:** the authors chose both by eye and give no lists, so I used rules. The trial threshold is set to leave the paper's mean trial counts.
    - The start of the decoding cluster depends on this rule. Two of the variants, no rejection and a stricter threshold, would reproduce the claim.
    - Both probe-potential clusters hold at robust z thresholds from 5 to 15. They disappear if the most extreme trials are kept.
- **Accuracy value of 11:** one trial has this value, and I read it as a mistyped 1. Taken as a number it would give p = 0.028.

**Questions for the paper's authors** (all in the record)
- Which components and trials were removed?
- How was "predominantly posterior" judged?
- What was the window of the supplementary cluster test?
- What does the smoothing width of 3 mean?
- How was BF10 = 0.28 computed? The paper's own chi-square gives about 0.024.
- Why choose the model whose DIC is closest to zero? With negative DICs that is the worst fit. In the model with both effects, the drift effect vanishes and cueing acts on nondecision time (37 ms).
- Were the models fitted on another version of the tables? The reported AIC and BIC imply about 12,722 correct trials, and the tables hold 12,596.
- Are the reversed answer keys of participants 5, 12 and 27 intended?

I have no questions for a reader.

## 3. Protocol points

1. **Claim fields:** it is unclear whether the author may set `data`, `where` and `depends_on` in the claims file. I added them and left statements, expected values and criteria untouched.
2. **Link claims:** the author's right to add one is only implied. I added `behaviour-eeg-link` and marked it as mine.
3. **OSF project:** it is both the paper's own data and "outside the dataset". I used `elsewhere` for behaviour, `with_inputs` for decoding and `with_labels` for the potentials.
4. **Five seeds:** the rule does not fit long MCMC runs. The claim's seed got the full 10,000 samples per chain and the other four got 1,500.
5. **Deterministic steps:** the seed rule does not cover them. The ICA has a fixed start, so I did not reseed it.
6. **`assumed` when all readings agree:** step 1.6 can be read as not needing it. I set it wherever an unpublished by-eye choice underlies the result.
7. **Seed-sensitive outcomes:** the claim's own seed decides, even at 3 of 5. I followed that and set the flag.
8. **Two expected values for one quantity:** `fig2ef-drift-rate` has 0.315 and 0.313 with different tolerances, and the outcome turns on the narrower one. I applied it as written.
9. **Several clusters:** the protocol does not say which to give as `measured`. I gave the strongest and listed the rest in the notes.
10. **Software that cannot be installed:** there is no guidance for R or HDDM. I rewrote their models in Python from the published definitions and recorded this as a deviation.
11. **No files on disk:** it is unclear whether this covers development. The entry reads everything into memory, but I kept temporary copies of the OSF scripts and the behaviour zip outside the repo.
12. **Text edits force a full re-run:** correcting notebook prose changes the entry's hash, which cost a second 38-minute run.

## 4. Runtime and failures

- **Runtime:** behaviour takes about 30 minutes, mostly sampling, and EEG about 8. That is over the ten-minute aim and under the sixty-minute limit. Two full runs gave identical results wherever they overlap.
- **Time used:** the work ended at 21:13 UTC, before the 22:17 cut-off.
- **Installation:** HDDM and PyMC 2 would not install, and R is not available.
- **Convergence:** some participant-level drift-model parameters did not fully converge (R-hat up to 1.27). The cueing effect did (1.00).
- **Fixed on the way:** missed blink components in two participants, and the value 11 being counted as a number.

The record is `attempts/fuentes-guerra-2026-01.yaml`, and the verifier's files are in `executed/fuentes-guerra-2026/handover/`.
