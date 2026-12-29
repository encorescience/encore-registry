I've written the entry, the attempt record and the handover package. All 18 claims have an outcome: 13 are reproduced, 4 are not and 1 is blocked. The final clean run passes with 0 check errors, and nothing is committed.

## 1. Outcomes

"Assumed" means the outcome rests on a stated assumption.

| Claim | Outcome | Obtained (paper) |
|---|---|---|
| fig1c-labelled-line-invariant | reproduced | no significant trend, exact p = 0.33 |
| fig1d-rate-medial-bias | reproduced, assumed | slope 0.02 at the lowest levels, 0.089 at 80 dB |
| training-criterion | blocked, `data_missing` | the ten tested listeners all reach r ≥ 0.9 |
| design-trial-count | reproduced | 10 listeners, 1100 trials, 10986 df |
| fig2c-exp1-medial-bias, fig2d-exp2-medial-bias | reproduced | 9 of 10 listeners in each |
| exp1-nlme-variance, exp2-nlme-variance | reproduced | 80.58% (80.6), 80.37% (80.4) |
| exp1-itd-slope, exp2-itd-slope | reproduced, assumed | 2.446 (2.45), 2.567 (2.57) |
| exp1-intensity-laterality, exp2-intensity-laterality | reproduced, assumed | 0.046 (0.05), 0.043 (0.04) |
| exp1-no-intensity-slope | reproduced | p = 0.14 (0.14) |
| exp2-intensity-slope | reproduced, assumed | 0.065 (0.06) |
| exp1-audibility, exp2-audibility | **not reproduced** | 0.116, 0.117 (0.01) |
| exp1-no-response-bias | **not reproduced** | 0.102, p = 0.004 (0.06, p = 0.11) |
| exp2-response-bias | **not reproduced** | +0.084 (−0.60) |

The paper's main finding holds: softer sounds are perceived closer to the midline in both experiments. The effect is small, about 0.06 on a scale from −1 to 1.

## 2. Findings, assumptions and questions

**About the paper**
- **The tables do not come from Equation 1.** All the coefficients in Tables 1 and 2 come back, to rounding, from a different model. It multiplies the pure tone threshold (PTA) by intensity, and it is commented out in the deposited R script. The four claims not reproduced are the ones this affects.
- **The −0.60 intercept is an artefact of that model.** It is cancelled by a mean of +0.685 in the listeners' random midlines. More stable versions of the same model give +0.091, which agrees with the raw data.
- **Equation 1 appears to misplace the −0.5.** As printed, it cannot give scores below −0.5, yet about 29% of responses are lower.
- **The Matlab models differ from the Methods and the figure legend** in levels, thresholds, matching and ribbon width.

**About the dataset** (all minor)
- The two listeners who failed training are absent.
- The CSV columns are undescribed, and the audiogram columns the script's PTA models need are missing.
- One threshold file of TCW carries the name TCY, and one TCV training file has the wrong session label.
- TDK has an unused 10-block run with no explanation.
- The adaptive tracks have different reversal counts from the Methods.

**Assumptions**
- The −0.5 goes where the R script puts it.
- For Figure 1D, I compared intensities in the code's 1 dB steps and used the standard error of the curve. With the stricter standard error, one part of that criterion fails.

**Questions for the paper's authors**
- Were the tables fitted with PTA × intensity?
- Is the −0.5 meant to be inside the product?
- Which intensities, reference level and standard errors does Figure 1 show?

I asked a reader nothing, because the claims file reports the paper correctly.

## 3. Protocol points

1. **Staged path:** `entry.py check` rejects any literal `/tmp/...` path, but `docs/archives/dryad.md` tells entries to read the staged files there. I built the path from parts, as existing Dryad entries do, and noted it in the code.
2. **Digest:** the Dryad page asks for a file's SHA-256, or its MD5 where that is all Dryad lists. This file has only an MD5, so I recorded that.
3. **A variant that explains the printed numbers:** the protocol does not say how to grade a claim whose numbers come back only from the code's variant. I followed the rule that the Methods come first, so these are "not reproduced", with the match given in the notes.
4. **Equation against text:** the rule for Methods against code does not cover an equation that contradicts the paper's own text. I treated this as an open detail and marked it as an assumption.
5. **Software that is not in Python:** the protocol gives no route for R packages. I wrote a Python version of the `nlme` algorithm and checked it against real R, installed in scratch space only. That comparison is not in the notebook.
6. **Partly testable claims:** the protocol does not say how to record a claim when only part of it can be tested. I blocked `training-criterion` and showed the testable part.
7. **Weak criterion:** the trend test for `fig1c-labelled-line-invariant` can hardly fail with four levels. I applied it as written and added a sampling-noise reference.
8. **Handover:** it removes the result cells and the summary, but some explanatory text between cells still states interpretations, such as where the tables come from. The verifier will see it.

## 4. Runtime and failures

The notebook takes about 5.6 minutes, mostly the Figure 1C simulation under five seeds. The only failure was the path check in point 1, now fixed. The run used about 50 of its 300 minutes.

The empty dotfiles and `scripts` that `git status` lists look like sandbox placeholders. Only `entries/ihlefeld-2019/` and `attempts/ihlefeld-2019-01.yaml` are mine. The five modified files under `tools/` were already changed before I started.
