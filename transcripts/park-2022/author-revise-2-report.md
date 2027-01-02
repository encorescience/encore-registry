The round-2 revision is finished, but I did not run `python tools/entry.py all entries/park-2022` on the final three-notebook entry. No outcome changed and none is proposed: 27 reproduced, 1 partially reproduced, 5 not reproduced, 1 blocked. The verifier agreed with all 34.

With a third notebook the full run takes about 2.5 hours, and a command in this session is stopped at 2 hours. I ran the entry in two parts with `entry.py run`, each in a clean environment:

| Notebook | Time | Result |
|---|---|---|
| `reproduce_park_2022.ipynb` | 41 min | passed |
| `seeds.ipynb` | 57 min | passed |
| `seeds_2.ipynb` | 54 min | passed |

- **Text written after a run:** I wrote the conclusion of `seeds_2.ipynb` after it ran, from its printed numbers.
- **Checks:** `entry.py check` gives 0 errors, and every number printed before is unchanged.
- **CI:** it will run all three again, because there is no clean-run stamp for the final entry.

## What I added
- **Five seeds:** `seeds_2.ipynb` runs the two that were missing. Two outcomes depend on the seed at the deciding reading, and both stay marked:
  - `no-age-gender-stress-effects` has clusters under seed + 3000.
  - `positive-parenting-no-effects` has one under seed + 1000.
- **How fragile other results are:**
  - The SES cluster 1 s later appears under all five seeds.
  - The cerebellar cluster with the filtered regressor appears under two of five.
  - The VTA result 1 s later holds under two of five.
- **Amygdala claims:** each test is now printed for O1b to O4b.
- **VTA and cerebellum without the outlying parents:** the test is also run with the outliers counted here, and the outcome is the same.
- **Plots:** volume times are shown in every amygdala plot. I added the O3b map and the authors' VTA and cerebellum values, and made the maps larger with significance marked.

## What I corrected
- **Assumptions:** three more outcomes are marked as resting on one: `motion-summary`, `motion-age-ses` and `amygdala-interaction-stress-not-robust`.
- **Wording:** the Summary on fragility and on the cerebellar cluster, the "as printed" t values, the run times, and the motion of the three children without a movie signal.
- **Finding 1:** the undocumented columns are now rated `minor`, as the verifier would rate them.
- **Round-1 record:** the three defects the verifier named are fixed.

## What I did not do
- **Main seed in the plot of `seeds.ipynb`:** this would mean preprocessing that seed again. The main notebook now draws the same plot for its own seed, on the same axes.
- **Cluster comparison with FSL:** FSL cannot be installed here.
- **Reader questions:** none, as the verifier found no misreading of the paper.
