The attempt on scarano-2023 is finished: 32 claims tested, 27 reproduced, 5 partially reproduced, none blocked. The entry passes `check`, all three notebooks ran from a clean environment, and the handover package is built. I have not verified my own work or committed anything.

## 1. Outcomes

"(A)" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Main result |
|---|---|---|
| fig1b-iaa-increases-stinging | reproduced (A) | 14.6% to 50.0% |
| fig1b-geosmin-alone-no-effect | reproduced | 10.4% and 14.6% against 14.6% |
| fig1b-low-geosmin-suppresses-iaa-stinging | reproduced (A) | 25.0%, corrected p = 0.026 |
| fig1b-low-geosmin-mixture-like-control | reproduced | p = 0.27 |
| fig1b-high-geosmin-no-suppression | reproduced | 43.8%, p = 0.60 |
| fig1b-high-geosmin-above-control | reproduced | p = 0.005 |
| fig2b-geosmin-dose-response | reproduced | p = 0.0015 or less |
| fig2b-low-geosmin-not-detected | reproduced | p = 1 |
| fig2c-iaa3-mixtures-increase | reproduced | p = 0.009 or less |
| fig2c-iaa3-geo6-not-significant | reproduced | mean 0.944, p = 0.94 |
| fig2d-geo5-reduces-iaa-response | reproduced | mean 0.971, p = 0.014 |
| figs1c-most-bees-reduced | **partial** | 16 of 24 bees plus 3 rounding ties; the paper has 18 |
| fig2d-geo6-geo4-not-significant | reproduced | only 10^-3 is significant |
| figs1f-mixture-below-sum | reproduced (A) | below the sum at 4 of 4 concentrations |
| fig3a-geosmin-low-response-map | reproduced | 10 of 10 under reading (b), 8 of 10 under (a) |
| fig3a-geosmin-broader-than-floral | **partial** | 14 glomeruli against 6, 6 and 4; the claim allows at most 4 |
| fig3a-geosmin-high-response-vanishes | **partial** | ratio 0.44, but smaller in only 6 of 10 |
| fig3a-glomeruli-19-36-geosmin-concentration | **partial** (A) | t = 8.81 (printed 12.1) and 2.26 |
| fig3a-glomerulus-28-not-significant | reproduced | p = 0.17 |
| fig3b-iaa-glomeruli-also-geosmin | reproduced | glomeruli 28 and 36 |
| fig3b-geo6-changes-iaa-response | reproduced | t = 2.56 and 3.15 |
| fig3b-glomerulus-19-not-significant | reproduced | 3 bees, p = 0.13 |
| fig3b-geo3-changes-iaa-response | reproduced (A) | t = 3.41 |
| fig3b-glomerulus-52-between-mixtures | reproduced | t = 3.19 |
| fig3b-mixture-is-sum | reproduced | smallest uncorrected p = 0.12 |
| fig3c-stereotyped-across-bees | reproduced | median r = 0.72; 0.07 without glomeruli 28 and 36 |
| fig4d-model-geosmin-nonmonotonic | reproduced | 10 of 10 runs |
| figs6-monotonicity-width-correlation | reproduced | R = -0.844 and -0.900 |
| figs3-breadth-decisive | reproduced | 9 of 9 combinations, 5 of 5 seeds |
| fig4b-model-orn-mixture-suppression | reproduced | 10 of 10 runs |
| figs7-overlap-sets-interaction | reproduced | with k2 = 0.003 kHz only |
| fig4e-model-patterns-like-imaging | **partial** | the sharpening part fails in every run |

No outcome depends on the random seed.

## 2. Findings, assumptions and questions

**Dataset** (one major finding, the rest minor)
- **Glomerulus 43 (major):** it is in 4 bees where the paper's test implies 7. An unexplained glomerulus 27 is also in 4 bees.
- **Extra dyads:** the stinging file has 36 unmarked dyads beyond the paper's 288, all from four days in August 2020.
- **Smaller problems:**
  - one imaging trace is missing;
  - the README has errors in the period lengths, the `Response` codes and the counts;
  - rounding of the EAG values creates the three ties above;
  - only averages are deposited.

**Paper and code**
- None of the imaging differences called significant survives a false discovery rate (FDR) correction over the 19 glomeruli.
- The paper gives two values for k2 of "Geosmin", 0.003 and 0.03 kHz.
- The spike counts printed in the authors' notebook match mine within 1% only if the receptors reset when the odour stops. The authors' code would do this on a GPU, but the Methods do not describe it.

**Assumptions**
- The paper's sample is the 288 dyads from days when all six groups were tested.
- The imaging stimulus is frames 31 to 60, as the README says.
- The additive expectation is (IAA + Geo) / IAA.

**Questions for the paper's authors**
- Which dyads were used, and why were the 36 left out?
- Which frames were averaged? Frames 30 to 60 give t = 12.12 for glomerulus 19, against the printed 12.1. I did not adopt that window just because it matches.
- Over which tests was the FDR correction made?
- What threshold counts as a response?
- How does the additive line treat the solvent response?

I asked a reader nothing.

## 3. Protocol points

1. **`entry.py check` can hang.** Its long-literal pattern stalled for an hour on a list of 15 six-digit numbers. I wrote the list as a parsed string and left the tool alone; the pattern should be fixed.
2. **Rewriting the paper's code is not covered.** PyGeNN 4 is not on PyPI, so it cannot be locked. I rewrote the model in numba, checked it against the authors' printed counts, and recorded this as a deviation.
3. **Two rules on readings conflict.** One says a claim is reproduced if any reading matches; the other says to adopt one reading as an assumption. I used the first only for readings the criterion names.
4. **Seed rules overlap.** The protocol asks for five seeds, while some criteria ask for ten runs. I used ten where the criterion says so.
5. **Values tied by rounding have no rule.** I called figs1c partial and gave the possible range, 16 to 19.
6. **Any text edit forces a full rerun.** Fixing one sentence cost 47 minutes. Hashing only the code cells would avoid this.
7. **Shared model runs.** Three claims use the same runs, so I took the seed from the claim that defines them (fig4d).

## 4. Runtime and failures

- **Final clean run:** 31 s, 29 min and 18 min for the three notebooks. Its results are identical to those I wrote the conclusions from.
- **Failures:** only the hung check, which cost one hour.
- **Before committing:** `git status` lists sandbox placeholders such as `.bashrc`, `.idea` and `scripts`, which are not mine. Only `attempts/scarano-2023-01.yaml` and `entries/scarano-2023/` should be staged.
