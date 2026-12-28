# Verifier report, round 2: hahn-2022-01

I did not re-run anything. Cell numbers are those of the round-2 notebook. The claims file holds 32 claims, and the attempt record has one outcome for each: 15 reproduced, 3 partially reproduced, 14 blocked.

## 1. Outcomes and assumptions

**I agree with all 32 outcomes.** That includes `fig3s2fg-outlier-removal`, now partially reproduced, which was my one disagreement in round 1.

| Claim | Basis for agreement where the outcome is close or conditional |
|---|---|
| fig3b | Two-sided p = 0.040 (0.024 to 0.040 over seeds) and 0.002; no cluster covers 0 s (cell 43). This depends on the electrode, see below. |
| fig3c | Two-sided p = 0.0001 with 20,000 permutations (cell 47). 1,000 permutations cannot decide p < 0.001 two-sided, and the record says so. |
| fig3d | Two-sided p = 0.034, or 0.041 with 20,000 permutations; three of five seeds exceed 0.05 (cell 50). `seed_sensitive: true` is right. |
| fig3e | Rho -0.449 is within tolerance; two-sided p = 0.108 or 0.095, above 0.05 under all five seeds (cell 53). |
| fig3s2cd | All four signs hold, and reading (b) fails (cell 58). |
| fig3s2fg | Two-sided p = 0.062 and 0.094, or 0.052 and 0.106 with 20,000 permutations (cell 61). |
| fig3s2a | Student p = 0.034 on n = 28 (cell 64), under the amended criterion. |

**`assumed: true` on fig3s2fg:** stated and reasonable. The Methods give "critical alpha level 0.05 two-sided", the Figure 3 legends give "cluster-corrected two-sided p < 0.05", and the claims file's opening comment repeats the two-sided alpha.

**fig3b also rests on an assumption but is not marked `assumed: true`.**
- The criterion allows only Cz or C4. If the traces were from Fz, as the statistics file says, neither reading could be run.
- The record states the choice in `deviations`, and it is reasonable.
- The Figure 3C legend adds some support that the notebook does not cite: single-electrode data "is shown for C4 instead of Cz". This implies that Cz is the default.
- I recommend marking it.

**Claims file:** I found no misreading of the paper that changes an outcome. Its fig3s2a criterion fits the legend ("after the sleep retention interval"), and the paper describes no exclusion there. Its `checks` list still has no entry for the amendment.

## 2. Sentences against the printed outputs

**Not supported, or overstated:**

1. **README:** "every participant is found once in each file". Two sleep-first adolescents are absent from Figure2A.mat (cell 10), and the 16 wake-first adults have no coupling data (cell 13). Cell 4 supports only that each row it matched was found once.
2. **Summary (cell 75):** "give the paper's behavioural statistics to the printed digits". There are two exceptions. The evening t for proficiency is 2.554 against the printed 2.252 (cell 37), and the fig3s2a degrees of freedom are 26 against 23 (cell 64). The notebook reports both elsewhere.
3. **Finding 1:** "The windows and p values of Figure 3B in the paper (-1.4 to -0.8 s, p = 0.023; 0.4 to 1.5 s) are those of this file." No cell prints the deposited statistic's windows or p values. Cell 6 prints only the design and the t gaps.
4. **README and Summary (cell 75):** "the traces fit the coupling strength at Cz" and "(the traces fit Cz)" are too flat. Cell 8 shows three of four measures highest at Cz. The fourth, the value at 0 s, is highest at O2 in adolescents and C3 in adults. Cell 9 discloses this, and that the pooled measure was chosen after seeing all four. Finding 2 and the fig3b note omit both points.
5. **Cell 17:** "Partial eta squared of the block effect is 0.224". Cell 16 prints 0.22452, which rounds to 0.225. This is trivial.
6. **Cell 0:** "Results near 0.05 are also given with 20000 permutations". The early fig3b cluster (two-sided p = 0.040) is not (cell 43). It is below 0.05 under all five seeds, so the outcome is not at risk.

**Accurate but incomplete:** cell 75 says "Read per tail under the claim's seed, fig3s2fg-outlier-removal would be reproduced and no other outcome would change." With 20,000 permutations the per-tail reading reverses this. fig3e would pass (0.047, cell 53) and fig3s2fg would fail (0.053, cell 61). Cells 56 and 62 say so, but the Summary does not.

**Not checkable from the outputs:** the fig3s2a note says that the first run recorded the claim as partially reproduced.

All other numbers in the "Result" conclusions, Summary, README and notes match the outputs.

**My round-1 reasons in the record:** they are faithful, and the `agrees` flags are correct. Three small omissions do not alter their meaning:
- The fig3e entry drops my point that the paper's printed 0.039 is per tail and so fails its own two-sided 0.05. Finding 6 carries it.
- "Found no errors" omits that one of my false-positive simulations ran high (0.163 against 0.10). I treated it as chance after four larger runs.
- My point that event detection and phase extraction cannot be checked is not quoted. The deviations state it.

## 3. Round-1 points

| Point | Status |
|---|---|
| B1, p-value convention | Resolved. Two-sided decides throughout, per-tail values are shown, and fig3s2fg was changed. |
| B2, neighbourhood | Resolved. Disclosed for fig3d and fig3e and in the Summary. |
| B3, amended criterion | Resolved in the notebook and record. The `checks` entry is for a reader to add. I still cannot see `questions/hahn-2022.yaml`. |
| B4, seed dependence | Resolved. |
| B5, built-in correlation | Resolved (cells 40, 41). |
| B6, Figure 3B electrode | Largely resolved. Both labels are named and a check was added. The electrode remains unproven. |
| B7, mislabelled test | Resolved. |
| B8, n = 67 | Resolved. All possible fillings for n = 69 give rho 0.983, and 0.968 to 0.970 (cell 22). |
| B9, readings not run | Resolved (cells 61, 70). |
| B10, outlier variables | Resolved. |
| C, electrode order, neighbour list, script and Readme lines | Resolved (cells 4, 8). |
| C, coupling computed from EEG | Cannot be resolved with this deposit. |

**What remains that bears on a conclusion:**
- fig3b depends on the traces being from Cz, and should be marked as assumed.
- fig3d stays on the threshold and fails with no neighbours. This is disclosed.
- fig3s2a depends on the amended criterion and on two adolescents. This is disclosed.

None of these changes an outcome. The wording points in section 2 should be corrected.

## 4. Critical findings

**No finding is rated `critical`.** The five findings with a severity are three major (1 to 3) and two minor (4, 5). None gives `versions` or `fixed_in`. I would not raise any to critical.

- **Finding 1 (major, cell 6): keep major.** The cell shows the grouping error: the t values match to 1.38e-14 only with adults stacked first under the 28/25 design. The error is in a derived test file. The participants' traces are not shown to be wrong, and the result holds with the right groups (cell 43, not the named cell). The sentence on windows and p values needs a printed output or should be removed.
- **Finding 2 (major, cell 8): major is acceptable.** The contradiction is visible in the files, which argues for a lower rating, but it decides whether fig3b can be tested. The finding should mention the fourth measure.
- **Finding 3 (major, cell 11): agree.**
- **Finding 4 (minor, cell 10): agree.**
- **Finding 5 (minor): agree.** It names no cell. Cell 4 shows the differing row orders and the matching.
