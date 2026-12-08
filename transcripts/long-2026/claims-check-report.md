The file is now fit for an attempt (`ready: true`). After my edits the checker reports: `claims/long-2026.yaml: 50 claims, 50 quotes, 52 statistical values, 0 problems`. Before them it was 48 claims, 0 problems. Most claims matched the paper. I checked the method details against the paper's code (commit b011f342), cloned temporarily and then deleted.

**Changes, by claim**
- **Opening comment, neural method:** the file said the Methods and code agree on chamber entries and exits. They don't. The Methods exclude events with a strike or a chamber transition in the 2 s baseline. `figure_2.m` only filters transitions of the same kind and keeps strikes (`removeIeiTraces "No"`). The Methods' rule is now the main reading and the code's filter a variant.
- **fig2i-k, fig2l-n, supp9c-f:** these criteria said "as figure_2.m does" for that filter. They now follow the Methods, with the code's filter as a variant.
- **fig1m-markov:** the criterion now says the permutation p is Sidak-corrected across all transitions. The legend, the Methods and `Markov_Analysis_release.mlx` all do this.
- **fig3i:** the pass threshold of p < 0.1 was made up. It is now the Methods' trend threshold, p < 0.07.
- **fig3j-k:** the file said the printed r and p fit 8 or 9 Oxtr−/− males. They fit only 9: with 8, p would be 0.0017, not 0.0007, and 0.00016, not < 0.0001. The reading is now all 9, with the 8 (no-preference male left out) as a variant.
- **fig4l-m:** the slope signs come from paragraph 5 of the section, not paragraph 4. Citation corrected.
- **supp6g-l:** the criterion fixed a 0–5 s window and then listed 0–2 s and 0–5 s as readings. It now judges over each reading's window.
- **fig4c:** I added an `about` to its statistic. It is a main effect of behavior, not the group difference the claim states.
- **fig1q-s:** its note excluding the bouts started by side-by-side contact now points to the new claim below.
- **New, fig1-side-by-side-bouts-no-difference:** the Results state that NAc activity at bouts started by side-by-side contact did not differ by genotype in either sex. That finding had no claim.
- **New, supp4e-k-mutant-males-no-strikes:** the Results and Discussion state that Oxtr−/− males struck females less than WT males, and none struck at all. That finding had no claim.

**Still open**
- The Supplementary Information and Supplementary File 1 are not under `paper/`. So the tests, outlier removals and transforms for the supplement-only claims and the behavioral claims stay open; each criterion names its readings.
- **fig4c:** I couldn't settle whether a main effect of behavior belongs under its statistics at all. It is the panel's only printed test.
- **supp12a-e and supp12o-r** rest on readings the paper does not give: what counts as rest, and the "little effect" threshold for the tdTomato control. Both criteria say so.
- **fig1n-p:** the legend prints the same F and p for peak and AUC, possibly a copy-paste error. Each measure is judged on its own test.

Nothing was committed or pushed.
