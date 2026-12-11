**Round-3 verification: Beinlich et al. 2024 on DANDI:000891 (beinlich-2024-01)**

The claims file has 54 claims, and the attempt record has 54 outcomes: 9 reproduced, 1 partially reproduced, 36 not reproduced and 8 blocked. Only two outcomes carry a `proposed` change, and I reviewed only those. All cell indices refer to `pockets_beinlich_2024.ipynb`.

| Claim id | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| figs9-no-pockets-in-mneongreen | partially_reproduced | Yes | – | See below. |
| fig4m-burden-lower-when-running | not_reproduced | Yes, but note the criterion's wording | – | See below. |

**figs9-no-pockets-in-mneongreen: agree with partially reproduced (cell 97).**

- **Reading (a), event rate below 10% of BLI.** It fails under the adopted code_b reading:
  - 0.17 against the Fig. 2 KX recordings.
  - 2.18 against the hyperoxia BLI at the same 6.75 µm pixel size.

  The code reading also fails (0.15 and 1.56). Under the Methods reading it holds (0.01 and 0.06).
- **Reading (b), the fraction of squares with a dB/B decrease of at least 20.6% lasting 3 to 150 s, below 10% of BLI.** It is now run with a grid of squares (`hypoxia.square_events`).
  - No mNeonGreen square crosses the bar at any of the three sides (25, 50 and 100 µm).
  - In the BLI recordings, 0.34 to 1.11% of the KX squares and 1.12 to 2.28% of the hyperoxia squares cross it.
  - The mNeonGreen median lowest dB/B is -0.31 to -0.61%, far from -20.6%.
- **The choices do not drive the result.** The same answer holds at every square size and against both BLI comparisons.
- **The criterion is applied as written.** It gives partially reproduced when one reading holds. Even if the Methods detection were taken, (a) would also hold and the outcome would be reproduced, so the outcome is at least partially reproduced either way.
- **Minor caveats:**
  - `square_events` measures dB/B against each square's 3rd-degree polynomial trend, not the 20 s before the event as in the Methods. The record's deviation names the grid but not this baseline.
  - The introduction in cell 96 still says "Reading (b) … is not run", which cells 97 and 98 contradict.

**fig4m-burden-lower-when-running: agree with not reproduced (cell 89).**

- **Only one combination reaches the tolerance.** The burden is computed for three detection readings and two amplitude readings (D6 (a), the minimum; D6 (b), the mean), six results in all.
  - The only one inside 52 ± 5.2% is code_b with D6 (b): 47.9%, near the lower edge (46.8%). The awake against running t test gives p = 0.085.
  - The other five give 23.3 to 38.5%. That includes code_b with D6 (a), the amplitude reading the record adopts everywhere else (38.3%).
- **The in-tolerance reading does not measure a decrease.** Cell 89 prints its mean decrease as -0.01% (KX), 2.01% (awake) and 1.73% (running).
  - 38%, 23% and 26% of the events are at or below 0. The `.clip(lower=0)` in the burden formula sets them to zero.
  - So that burden is mostly noise clipped at 0, and the 47.9% match is a ratio of noise terms.
- **The numbers derive from the data.** The burden formula follows Eqs. 5 and 6 of the claims file's criterion, and kappa = 1000 / FOV edge in µm.
- **This departs from the criterion's letter.** The criterion says "Reproduced when the relative reduction … is within tolerance under one reading". Taken literally, the 47.9% would count as reproduced.
  - I still agree with the change. A reading whose KX pockets show no mean decrease contradicts the paper's premise of pocket decreases (27% in Data S1, and the attempt's own fig2n result), so it is not a valid measurement of the paper's burden.
  - The criterion leaves open which of the six combinations counts, so one hit out of six, with the rest at 23 to 38.5%, is weak evidence.
  - This is my judgement and should be recorded as an exception to the criterion's wording. I am not saying the claims file misreads the paper.
