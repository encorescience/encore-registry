The author run is finished: all 22 claims have an outcome, and the entry passes `check` (0 errors) and `run`. The notebook runs in 196 to 229 s from a clean environment, and `handover` built the verifier package in `executed/moscato-2019/handover/`. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| spontaneous-rate | Reproduced on the 4 units held (8.49 Hz against 8.19 ± 0.99) |
| fig2b-burst-latencies | Partially reproduced, resting on an assumption. The one single-peak unit matches (15 ms, 10 ms long); the one double-peak unit does not |
| pause-first-latency | Partially reproduced, resting on an assumption. Mean latency 32.5 ms is within tolerance; duration 15 ms is not |
| fig3b-opto-modifies-pause | Partially reproduced, resting on the assumed light epoch. 1 of 2 units changes its pause beyond the threshold, no peak changes, and the outcome is the same under all three light readings |
| fig2a, fig3a, blockers-no-oscillation-change, fig5a, fig5b, stability-controls, fig5c, linear-change-frequency, fig6a, fig6b, fig7, figs1 | Blocked, data missing |
| burst-pause-delayed-pause, fig2c, fig4c, fig4de, fig4ce, fig4f | Blocked, other (too few units, or rests on fig4c) |

**2. The dataset, assumptions and questions**

- **Contents:** four mice, one unit each on SPK1 channel 14. Each is a single TDT block of about 605 s with 300 puffs at 0.5 Hz, plus a SpikeTrain `.spd` file with the sorted spikes for only the first third of the block. There is no spontaneous period, TSS, pharmacology, stability control or slice data.
- **Checks that passed:** the SpikeTrain trace is the tank trace (identical or one sample apart). Threshold crossings recover 95 to 99.6% of SpikeTrain's spikes, and a discriminant trained on its labels sorts the later two thirds with about 99% cross-validated accuracy. The four recordings are distinct, and spike amplitude stays within 20% over each block.
- **Clock:** spikes are locked to the puffs only in mice 1 and 2. Mice 3 and 4 show no response above chance; the 2 SD rule finds a "response" at shifted times in 7 of 24 cases.
- **Findings about the data:**
  - (major) Nothing in the files or the descriptor marks when the laser was on.
  - (major) The dataset holds 4 of the paper's 51 units, and 4 of its 8 optogenetics units.
  - (minor) Sorted spikes cover only the first third of each block.
  - (minor) The descriptor gives -5.8 AP, a 300 µm fibre depth and injection at three weeks; the paper gives -7.8 mm AP, 250 µm and 30 days.
  - (minor) The descriptor names none of the tank's stores.
- **Assumptions:**
  - Light is on in the second third of each recording; the third third and both together are also shown.
  - The initial response is looked for in 0 to 100 ms after the puff.
  - The paper's reported stability-control numbers stand in for the missing controls, as the criterion provides.
- **Within-data reference for fig3b:** when control and light trials are shuffled, pause changes as large as those observed occur in 17 to 88% of shuffles. So the data do not support the changes as effects of light.
- **Questions for the paper's authors** (recorded as `methods_unavailable` findings): which trials had light; the windows used for response detection and the pre-stimulus SD; how the autocorrelation side peak is picked.
- **Questions to a reader:** none.

**3. Where the protocol was unclear, wrong or missing something**

1. The dependency rule blocks a claim when a claim it depends on is blocked. fig2a is blocked only for its counts, while fig2b's and pause-first's criteria ask for results "over the units the dataset holds". I tested those two anyway and noted it as a deviation.
2. The EBRAINS doc recommends `scipy.io.loadmat`, but the `.spd` files are MATLAB classdef objects that scipy cannot read. `mat-io` needs a file path, so I read the bytes into an in-memory file (`os.memfd_create`), which avoids writing to disk.
3. The data proxy gave intermittent HTTP 500 and not-found errors, and fsspec cannot seek with `block_size=0`. I used ranged `cat_file` reads with retries.
4. "Develop on a subset" does not say whether reduced arrays may be cached on disk while developing. I cached derived channel data in `$TMPDIR` during development only; the entry streams everything.
5. The rule for `measured` covers several readings that match, not a partial match under one reading only. I recorded the reading that partially matches and said so in the notes.
6. The protocol does not say whether a within-data null outranks the criterion's threshold. I applied the criterion as written and reported the shuffle null in the notes.
7. When a unit shows no stimulus response, the clock cannot be shown with spikes. I named those mice (3 and 4), as the protocol asks.

**4. Runtime and failures**

About 55 min of the 5 h. Each full stream of the four 1.9 GB tanks took 2 to 3.5 min, with peak memory around 2 GB. The only failures were the transient proxy errors, handled by retries. `tools/entry.py check` needs `pyyaml`, which the system Python lacks, so I ran it through `uv run --with pyyaml --with jsonschema --with nbformat`.

Files are in `entries/moscato-2019/`:
- `reproduce_moscato_2019.ipynb`
- `dcn.py`
- `entry.yaml`
- `README.md`

The record is `attempts/moscato-2019-01.yaml`.
