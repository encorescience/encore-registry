The attempt on omelyusik-2026 is complete: of 56 claims, 26 are reproduced, 15 partially reproduced, 11 not reproduced and 4 blocked. `entry.py all` reports 0 errors and the notebook ran in 195 s. The handover is in `executed/omelyusik-2026/handover/`. I committed and pushed nothing.

## 1. Outcomes

"A" means the outcome rests on an assumption. "S" means it changes with the random seed.

| Outcome | Claims |
|---|---|
| Reproduced (26) | fig1b-performance, behaviour-no-learning, fig2b-single-trial-bursts, figs3-lmfg-delay-rate, figs3-rmtg-delay-rate, figs4c-rmfg-burst-rate, figs6a-lmtg-power, fig3d-rmtg-anticorrelation, figs6d-lmtg-anticorrelation, figs5-short-window-correlations, fig4b-rmtg-beta-period (A), figs16-scales-with-number-correct, figs8b-parallel-dynamics (A), fig5b-pbc-delay-raw, fig5c-pbc-top-down, fig5d-nonuniform-pairs, fig5d-preferred-phase, figs9-pbc-performance, figs10-pbc-other-rois (S), figs12-mutual-information (A), figs13-ppl-frontotemporal, figs13-plv-rmtg, figs14a-missouri-performance, figs14c-missouri-burst-rates, figs14c-rmtg-beta-rate-cohorts, figs14e-missouri-pbc |
| Partially reproduced (15) | fig2a-lmfg-power, fig2c-lmfg-burst-rate, figs4a-rmfg-power, fig3a-rmtg-power, fig3c-rmtg-beta-burst-rate (S), fig2d-lmfg-anticorrelation, figs4d-rmfg-anticorrelation, figs15c-missouri-mtg-anticorrelation, figs15c-missouri-rmfg-positive, figs7a-raw-rate-performance, figs7a-rmfg-lmtg-raw-rate (A), figs7bc-lmtg-gamma-incorrect (S), figs3-trial-by-trial-glme, figs18-pbc-by-patient, figs11-top-pbc-performance (A) |
| Not reproduced (11) | figs1-broadband-modulated, figs6c-lmtg-beta-late-delay, fig4a-lmfg-gamma-performance, fig4a-lmfg-beta-performance, fig4a-rmtg-beta-performance, fig4b-lmfg-period-averages, fig5a-dpli-correct (A), fig5a-dpli-incorrect (A), fig5c-pbc-bottom-up, figs9-pbc-bottom-up-performance (S), figs15c-missouri-lmfg-anticorrelation |
| Blocked, data missing (4) | behaviour-no-position-effect, figs17b-mu7-rmtg-beta, figs17c-mu7-pbc, mu7-performance |

## 2. What was found

**What drives the results**
- **Cluster test:** the paper's code does not build the null distribution its Methods cite. On data with no effect it finds a cluster in 52% and 60% of tests, against 7% and 2% for the cited method. Seven of the partial or failed claims are reproduced with the code's version.
- **Phase-burst coupling (PBC):** the rise in the delay is just as large when phase and bursts come from different trials. It also comes from one patient, P6.
- **Phase lag (Figure 5a):** the effect appears only when phase differences are left unwrapped, as in the code.
- **Spearman tests:** 73 to 84% of Utah channels reach p < 0.05 even when one burst rate is shifted in time.

**Dataset**
- **Major:**
  - Patient MU7 is absent.
  - 34 of 143 channels have no electrode coordinates, and 7 have coordinates in the hemisphere opposite to their label.
  - Snapshot 1.0.0, which the paper cites, has no trial numbers. This is fixed in 1.0.1.
- **Minor:**
  - Item positions and identities are missing.
  - Only trials kept after cleaning are deposited: 1415, where the paper's statistics imply 1469.
  - The sidecar files give a wrong duration and channel type.

**Assumptions**
- The mixed models use fixation and incorrect trials as reference levels.
- Phase differences are wrapped, as in the method the paper cites.
- For Figure S11, pairs are ranked by their own direction's PBC, with a 400 to 600 ms baseline.
- The criterion's two mutual information estimators stand in for the paper's undescribed one.
- Spearman's correlation is the measure for Figure S8b, as the criterion names it.

**Questions for the paper's authors**
1. Which reference levels did the mixed models use?
2. Was the unwrapped phase difference intended, and does Figure 5a hold with the wrapped one?
3. What is the mutual information estimator?
4. What exactly was the rule for "2 SD" broadband-modulated channels?
5. Which ranking and baseline were used in Figure S11?

I asked no questions of a reader.

## 3. Protocol points

1. **Version:** the protocol says to pin the version the paper cites (1.0.0), but the task named 1.0.1. I used 1.0.1 and gave the reason in the header.
2. **Empty permutations:** the criteria do not say what to do when a permutation has no cluster. I counted it as 0.
3. **Toolbox edge rule:** the claims file does not mention that the toolbox skips the duration check for bursts at a trial's edge. I followed the Methods and show the toolbox rule as a variant.
4. **Period rule:** one window past the border counts as "in the delay". That alone makes figs4a-rmfg-power and fig3a-rmtg-power partial.
5. **Choosing between readings:** nothing says whether the paper's printed values may be used to choose. I used 16 printed F values, some of which belong to tested claims, and said so in the record.
6. **Two readings that must agree:** the criterion for fig4b-rmtg-beta-period wants the outcome both codings give, and they differ. I used the assumption rule.
7. **Seeds with several readings:** the protocol does not say how to combine them. I marked a claim seed-sensitive when its outcome under the adopted or either listed reading changed.
8. **`measured` when no reading matches:** this is not defined. I recorded the first reading listed.
9. **Several random generators in one claim:** "add 1 to the seed" does not cover claims that need a separate generator for each test. I used fixed offsets.

## 4. Runtime and failures

- The run took about 46 minutes, from 13:13 to 13:59 UTC.
- No notebook run failed.
- The sandbox shows untracked placeholder files in the repository root, such as `.bashrc`, `.mcp.json` and `scripts`. If they are still there when the workflow commits, it should stage only `entries/omelyusik-2026/` and `attempts/omelyusik-2026-01.yaml`.
