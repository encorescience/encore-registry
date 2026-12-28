I've written the entry at `entries/ramachandran-2022/` and the record at `attempts/ramachandran-2022-02.yaml`, and built the handover. `entry.py check` reports 0 errors, and the notebook runs clean from a fresh environment in 89 s. Nothing is committed. I did not see any earlier attempt on this paper.

## 1. Outcomes

| claim | outcome |
|---|---|
| fig3a-psth-shape | not reproduced: burst, trough and second wave are there, but the trough never drops to baseline |
| fig3b-ultrasound-increase-vs-sham | reproduced |
| fig3b-sham-no-increase | reproduced |
| fig3b-10hz-highest | not reproduced: 10 Hz is highest but not significantly above 75 or 125 Hz |
| fig3b-75hz-least | not reproduced: 50 Hz has the least change |
| fig3b-control | blocked (data_missing) |
| control-vs-sham-firing | blocked (data_missing) |
| fig3c-increase-duration | reproduced (median 10 min) |
| fig4a-correlation-vs-sham | not reproduced: 75 Hz does not differ from sham and 10 Hz does; it reproduces when all sessions are kept |
| fig4a-control-only-100hz | blocked (data_missing) |
| fig4a-100hz-highest | partially reproduced: above 4 of 5 groups, not significantly above 125 Hz; no control |
| fig4a-50hz-lowest | partially reproduced: all 4 testable comparisons hold; no control |
| fig4a-direction-by-srf | reproduced |
| fig4b-significant-change-ratio | reproduced |
| fig4-mixed-changes | partially reproduced: holds in 6 of 6 conditions; no control |
| fig4ce-correlation-duration | reproduced (0.508 last to the end, others 10 min) |
| fig4fh-few-neurons-drive-changes | reproduced, only under reading S3 |
| correlation-75hz-least | partially reproduced: least correlation change, but not least firing change |
| large-correlation-change-with-firing-change | reproduced, only under reading F1 |
| fig5 layer claims (4) | blocked (data_missing) |

In total: 8 reproduced, 4 partially, 4 not reproduced, 7 blocked.

## 2. The dataset, assumptions and questions

I pinned version 0.220927.0404. The paper cites no version, and the two published versions list the same paths and sizes.

- **Duplicate files:** the 118 assets are 59 recordings. 57 are deposited twice and one three times, with identical spike times (major).
- **Shared sham recording:** each file holds its own ultrasound session followed by the rat's sham session. That sham recording is in every file of the rat, sorted separately; the same spikes sit on the same samples at a fixed lag (27 to 29% against 0.2% by chance). I rated this critical.
- **Spike times only:** the files have no stimulus times, no ultrasound times, no layout and no electrodes or unit depth (major).
- **Ultrasound period cut out:** the 30 min and 60 min blocks are joined, with the ultrasound period itself not in the recording.
- **Counts:** there are no control sessions, and the files hold 16 recordings at 100 Hz and 13 at 50 Hz where the paper reports 15 and 15 (major).
- **Path dates:** 56 asset paths carry the date 2021-11-03 whatever the rat's session date (minor).

**Assumptions** (`assumed: true` on every tested outcome):
- I recovered the session layout and stimulus times from the spikes. The end of ultrasound is the join where the 5 s stimulus phase changes. Stimuli are taken as strictly periodic, phased on the onset of the population response. The checks are strong: response 19.8 against 3.0 spikes per trial half a period later (97 of 99 sessions), and the join separates two stimulus trains in 96 and 99 of 99 sessions.
- Each rat's sham recording is counted once; pooling all copies is shown as a variant.
- Sessions need the paper's 120 trials and 10 min on each side; the all-sessions variant is shown.

**Questions for the paper's authors** (recorded as a `methods_unavailable` finding):
- Which standard deviation defines a significant correlation change?
- Which comparisons form the Bonferroni family?
- When does a change count as ended?
- What counts as a significant firing change or an outlier neuron?
- How were sessions with short blocks handled?

I also recorded a paper inconsistency: "thirty sessions analyzed" against the 60 ultrasound and 30 sham sessions the Methods describe. I asked a reader no questions.

## 3. Where the protocol was unclear

1. It has no rule for data whose experimental structure must be inferred from the recordings. I inferred it, stated it as an assumption, and set `assumed`, which the protocol defines for method choices only.
2. Several criteria need a condition the dataset lacks (control). I applied them literally, which gives partial at best, and said why in the notes.
3. The multiple-readings rule covers choices the paper leaves open, not my own data-handling choices such as session selection. I used the paper's 120-trial windows for the main analysis and showed the variant; one outcome depends on it.
4. "Count each recording once" does not say which of several separate sortings to use. I took the first file in path order and showed the pooled variant.
5. The clock check assumes several data streams; there is only spike data. I used a contrast between the recovered stimulus times and a half-period shift.
6. I compared the older version only by paths and sizes, so the findings carry no `versions` for it.
7. The seed rules did not apply: nothing in the analysis is random.

## 4. Runtime and failures

The notebook runs in 89 s with 0.7 GB peak memory. Analysis finished at 03:26 UTC, about 1 h 20 min into the run.

- An early layout pass took 16 min; I rewrote it and the full run now takes 89 s.
- One command to read a saved tool output outside the sandbox was denied (no approval possible); I re-printed the outputs into the scratch directory instead.
- Nothing failed in the final run.
