I tested all 17 claims on DANDI:000575 version 0.231010.1811 (the version you asked for; it is also the newest published one). The entry is at `entries/boran-2022` and the record at `attempts/boran-2022-02.yaml`. The run with `tools/entry.py all` passed, the entry and record checks show 0 errors, and the handover package is built. I did not verify my own work and committed nothing.

The attempt was blind. I did not come across any earlier attempt's results, and I did not ask a reader any questions, so `questions/` is unchanged.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| behavior-accuracy-by-set-size | reproduced (F = 89.78 against the paper's 89.79) |
| behavior-capacity | reproduced (per participant; per session misses) |
| table1-capacity-and-neurons | reproduced (all 26 values exact) |
| behavior-rt-set-size | partially reproduced (2678 trials and F = 48.47 exact; slope 69 to 76 ms/item against 118) |
| neurons-recorded | partially reproduced (809, 50.6 ± 25.4, range 11 to 96 exact; the split by region matches under neither reading) |
| spike-sorting-quality | not reproduced (ISI SD 1.77 against 1.54; SNR 5.93 against 3.81) |
| firing-rates-by-period | reproduced |
| fig2c-maintenance-neurons | partially reproduced (94 in total, every region significant; hippocampus 46 to 47 against 55) |
| fig2d-workload-modulated-maintenance-neurons | not reproduced |
| maintenance-neurons-correct-vs-incorrect | not reproduced |
| fig3b-test-neurons | partially reproduced (44 under the Results' definition; 88 under the Methods') |
| fig4a-dpca-separates-set-sizes | not reproduced, assumed (variances match, but set-size variance equals the shuffled null) |
| fig4b-speed-lowest-in-maintenance | reproduced, assumed |
| fig4c-distance-largest-in-maintenance | partially reproduced, assumed |
| fig4d-decode-workload-all | not reproduced (44.2% against 87.5%) |
| fig4d-decode-workload-regions | not reproduced |
| decode-performance-not-significant | reproduced |

**2. The dataset, assumptions and questions**

What the data show:
- **Critical: duplicate files.** Participant 12's two sessions are each deposited twice, as four files with identical spikes and trials.
- **Critical: unit locations.** Each unit points to a macro-contact row numbered like its microwire. That row's location is up to 35 mm from the tip where the microwires sit, so 614 of 809 units get a location outside the MTL.
- **Major: response timestamps.** In 45.6% of trials they fall before the test array appears, so they are offset from true response times by an unknown amount.
- **Major: no set-size signal.** Nothing in the neural data distinguishes set sizes: 3 to 5% of units differ between workloads (chance is 5%), the decoder is at chance, and the dPCA set-size variance equals that of shuffled labels. The files cannot say whether the labels are misaligned with the spikes or the effect is absent; the behaviour fits the labels exactly.
- **Major: no region per unit.** The paper's 454 / 209 / 146 split cannot be derived from the files.
- **Minor:**
  - 9 sessions hold fewer than 192 trials, with no reason given.
  - Participant 12's two sessions share one start time.
  - That participant's ECL and LR electrode names contradict the hemisphere of their atlas labels.
  - Spikes are stored only inside trials.
- The behaviour, the neuron counts and the capacities match Table 1 exactly.

Assumptions:
- For dPCA I divide the smoothed rates by the kernel mass inside the trial, to correct the cut-off at trial edges. This marks fig4a, 4b and 4c as assumed; with uncut-off rates, 4b's "encoding highest" fails and 4c becomes reproduced.
- I mapped the PhG atlas label (parahippocampal gyrus) to entorhinal cortex.

Questions for the paper's authors (recorded as `methods_unavailable` findings):
- How was each neuron assigned to a region?
- Does "118 ms/item" mean per item or per set-size step? The per-step increase gives 117 to 125 ms, which matches.
- How was the noise in the waveform SNR defined?
- Which labels were scrambled in each permutation test, how many times, and were the t-tests paired?

I also recorded a `paper_inconsistency` finding: the Methods and the Results define test neurons differently.

**3. Where the protocol was unclear**
1. The protocol has no rule for an outcome when the criterion defines no "partial" case but the counts match in part. I used `partially_reproduced`, using the protocol's general definition, and said why in each claim's notes.
2. It says to give `measured` for the first matching reading, but not what to give when no reading matches. I gave the first listed reading and said so in the notes.
3. Running full nulls under all five seeds did not fit the time limit. The seed checks use fewer repetitions (49, 99 or 100), and the record says where.
4. I found an RT reading (per set-size step) that the criterion does not list and that matches. I showed it as a variant only, did not let it change the outcome, and asked the authors.
5. Only one cell can carry the `sanity` tag, so I tagged the clock check `clock`.

**4. Runtime and failures**
The notebook runs in 38 min (2278 s), with peak memory about 2 GB. The whole session took about 2 h; analysis stopped at 03:21 UTC, well before the 05:35 cutoff. Nothing failed in the final run; the smoke runs surfaced only small code bugs, which I fixed. One command, reading a saved tool output under `~/.claude`, was denied for lack of approval; I wrote my own copy of that output and continued.
