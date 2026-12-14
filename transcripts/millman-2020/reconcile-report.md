The reconciliation is written into `attempts/millman-2020-02.yaml`. The new notebook `entries/millman-2020/earlier_findings.ipynb` is listed in `entry.yaml`. The entry is locked, `entry.py check` gives 0 errors, and all three notebooks pass a clean `entry.py run`. Nothing is committed.

**1. Blind: yes (`blind: true`).** The audit flagged six lines. They are links to docs, the registry README, the clone of the paper's code, and the attempt's own runner URL. When the author listed `attempts/` in its runs, it saw only `millman-2020-02`.

**2. Earlier findings**

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Epoch start/stop times are frame indices labelled as seconds | still_present | 1 |
| 2 | Re-imaged ROIs are not marked in the files | still_present | 4 |
| 3 | Genotype of mouse 765991985 and area of session 795892214 | still_present | 3 (genotype part also in 5) |
| 4 | Trial counts differ from the Methods | still_present | 10 |
| 5 | E-E stability of Figure 5g cannot be computed from the paper | still_present | 6 |
| 6 | Figure 2d: which test and which family-wise family | still_present, checked in notebook | 11 (new, `found: on_prompt`) |
| 7 | Code differs from the Methods in three places | still_present, checked in notebook | 12 (new, `found: on_prompt`) |

For finding 7, the notebook runs the paper's code unchanged. The responsiveness test uses condition sums and 1000 shuffles. `calc_vector_sum` returns 0 degrees for cells that all prefer 180. `resample_sessions` never draws the second mouse when three sessions come from two mice.

**3. New findings:** 2, 5, 7, 8 and 9.

**4. Outcomes that changed (13 claims)**
- **`label` (8 claims):** fig2e-pyramidal-layer-progression, fig2-sst-weak-selectivity, fig2-pyramidal-selective-tile-directions, fig3-sst-running-high-contrast, fig3-rorb-comparable-across-contrast, fig5d, fig5i and fig5jl.
  - Both attempts get essentially the same numbers and fail the same part of the criterion. The earlier one recorded that as partially reproduced. This one recorded not reproduced, because the criterion has no partial clause.
  - In fig5i the peak values differ (0.73 against 0.434) because the two attempts compute the gain differently. The outcome difference is still the label.
  - In fig5jl the bifurcation also differs (0.85 against 0.97). This attempt's finer grid shows the rate rising smoothly through 0.85. The label still decides the outcome.
- **fig5g, `reading`:** under the normalisation both attempts share, they get the same results. The earlier attempt scored that one reading. This attempt ran four normalisations, found that only 30 sqrt(2/pi) matches the paper, and blocked the claim instead of picking one.
- **fig4 GLM, 4 claims:** earlier blocked as `too_large`; this attempt ran them. The earlier run left the GLM notebook out because it ran out of time. I left `cause` out because no option fits. `supports` follows this attempt's results: not reproduced for fig4 and fig4d, partially reproduced for fig4b and fig4c.

**5. Things in the protocol that did not fit**
- **No cause for a time-blocked claim:** none of the causes covers an earlier attempt blocked because its run ran out of time.
- **Partial outcomes are undefined:** the protocol doesn't say whether a criterion with no partial clause allows `partially_reproduced`. That gap alone explains 8 of the 13 differences, so I gave no `supports` on those.
- **Earlier entry not provided:** `earlier-entry/` was empty, and the checkout was a single shallow commit. `git log -1 -- attempts/millman-2020-01.yaml` returned this attempt's own commit, so `git show` would have given the new entry. I fetched more history and used commit 85f2775 (2026-12-09), whose message says "author (failure)". I then emptied `earlier-entry/` again, because it is not in `.gitignore` and the workflow might have committed it.
- **Runtime mismatch:** `ssn_model.ipynb` took 18 minutes against the 10 listed in `entry.yaml`. I left it alone because it belongs to the blind attempt.
