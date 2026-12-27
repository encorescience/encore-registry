**Checker result:** `claims/vugt-2018.yaml: 24 claims, 24 quotes, 17 statistical values, 0 problems`. I got the same line before and after my edits.

**Changes, by claim:**
- **fig2b-miss-fraction-difficult:** The paper prints t46 = 2.5, P < 0.01. That t gives a two-tailed p of about 0.016 and a one-tailed p of about 0.008. So P < 0.01 only holds one-tailed, while the Methods say the tests are two-tailed. The criterion asked for two-tailed p < 0.01, which an exact reproduction would fail. It now names sidedness as open, judges one-tailed p < 0.01 and reports the two-tailed p. The partial outcome is two-tailed p < 0.05.
- **figs4-consistent-across-monkeys:** The criterion counted 12 cells, but six monkey and area pairs times three categories make 18. It is now 18, with partial reproduction at 15 of 18.
- **methods-recording-counts:** The Methods state the SNR and drift inclusion rule for V1 and V4 sites only, but the criterion applied it to dlPFC as well. It now says the dlPFC rule is not stated.
- **prestim-false-alarm-activity:** The criterion presented a paired t test as the paper's test, but the paper names none. The paired test is now marked as a reading, with the unpaired test as a variant.
- **fig3c-j-quintiles:** The paper does not say how J is computed on stimulus-absent trials. Applying the stimulus-present weights is now marked as a reading.
- **fig4d-microstim-hits-exceed-misses:** The pair counts (47, 41, 67) are given with the Fig. 4E tests, not Fig. 4D. The n field now says so.

**Still open:**
- The analysis code is in the dataset and was not read. So the psychometric fit, the genetic algorithm settings and the shuffled-null bound for S remain readings.
- The paper does not say which pairs the t tests for Fig. 1E, 4C and 4E compare. The criteria name possible readings.
- The supplementary Matlab files for the model were not supplied, and fig4-model-reproduces-data needs them.

Every main finding has a claim, and no claim draws on anything but this paper.

**Ready:** yes. The `checks` entry is added with `ready: true`. Nothing is committed.
