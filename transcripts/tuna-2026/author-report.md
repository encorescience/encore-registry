The attempt is recorded and the entry passes its checks (0 errors). The notebook ran from a clean environment in about 19 minutes, and the verifier's package is built in `executed/tuna-2026/handover/`. Nothing is committed. Every tested outcome rests on one assumption of mine about which channel to use, explained under point 2.

**1. Outcomes per claim** (`attempts/tuna-2026-01.yaml`)

| Claim | Outcome |
|---|---|
| fig2gi-baseline-power-above-null | reproduced |
| fig3gi-extinction-power-above-null | reproduced (first block) |
| fig2jl-baseline-power-chr2-higher | partially reproduced (holds in IL only) |
| fig2jl-baseline-power-no-difference-off | reproduced |
| fig3jl-extinction-power-group-effect | reproduced (only under ART reading a) |
| psd-8hz-peak | not reproduced (the spectral maximum is at 2 Hz) |
| fig4kl-baseline-plv-chr2-higher | reproduced (whole-trial PLV, not 250-ms windows) |
| fig4kl-baseline-plv-no-difference-off | reproduced |
| fig5kl-extinction-plv-group-effect | reproduced |
| fig4ij-baseline-plv-above-null | reproduced |
| fig5ij-extinction-plv-above-null | reproduced (segment-permutation shuffle) |
| figs4-sustained-synchrony | partially reproduced (PL-dHPC only) |
| 9 behaviour claims, 3 grooming claims | blocked, data_missing |

**2. Dataset, assumptions, questions**

- **Version:** I pinned 0.261119.2120, the only published version. The paper cites none.
- **Contents:** baseline and extinction LFP from the 8 recorded rats (4 ChR2, 4 mCherry), whose sexes and 4/8-Hz bout order match the paper and its code. There are no freezing scores, no other sessions, none of the 24 optogenetics-only rats, and no grooming data.
- **Data findings:**
  - Every signal has a negative `starting_time` (-473 to -17786 s), so on the file's own clock no event falls inside the recording in 15 of 16 files. The 8-Hz phase locking to the light onset in every ChR2 session shows the first sample is actually at time 0. Rated major.
  - TTFM7's extinction recording holds 20 of the 45 trials. Rated major.
  - The behaviour and grooming data are missing. Rated major.
  - The cohort-1 freezing channel FP64 is not decoded and has no description of how to decode it. Rated minor.
- **Main assumption:** the paper uses "a single channel" per region without saying which. Its code's rows (1, 3, 15) can't be mapped to the dandiset, where channel 1 is the reference and 15 is in PL. I ran every channel and every channel pair, and counted a region's part of a criterion as holding when it holds on more than half of its channels. Every LFP outcome is marked `assumed: true`.
- **Questions for the paper's authors** (recorded as `methods_unavailable` findings):
  - Which channel was analysed per region?
  - What does the unpublished `shuffle_esc` function do (segment permutation or circular shift, and how many segments)?
  - What were the rows and error term of the ART models? The reported df of 62 and 28 can't be derived.
  - Which segments were excluded as artifacts?
- **Code finding:** a `code_mismatch` records where the code and Methods disagree (null settings, PLV windows).
- **Questions to a reader:** none. I checked Figure 2G-I in the PDF, and the psd criterion matches the figure.

**3. Where the protocol was unclear or missing something**

1. It has no rule for turning a per-channel sweep into an outcome, which the claims file's "report how many channels" reading leaves open. I adopted the majority rule as an assumption.
2. It doesn't say how to apply the five-seed check when there are thousands of null distributions. I ran all five seeds for the baseline session and extinction block 1, and the claim seed only for blocks 2 to 9.
3. Reader step 3 says a claim is reproduced if any listed reading matches, while author step 1.6 says the outcome is the one all readings give. They conflict when the claims file itself lists the readings (fig5ij shuffle, fig4kl PLV). I followed the criterion's "under one reading" and recorded which reading gave the outcome.
4. A criterion with no partial clause, as in fig3gi and figs4, leaves "holds only in part" undefined. I used `partially_reproduced` when one region or pair type held.
5. Severity for a clock error that is obvious in most files but silent in one is ambiguous. I rated the starting-time finding major and explained why.
6. The newest-entry example (fouke-2025, pilot-5) lacks the pilot-20 finding fields, so I took the formats from the schema.

**4. Runtime and failures**

- The notebook takes about 19 minutes (5 to stream the data, 10 for power nulls, 4 for PLV nulls), with about 3.2 GB peak memory. That is above the protocol's 10-minute aim and under the 60-minute limit.
- My first dev run of the power nulls took 37 minutes. Rewriting the Welch sum as an exact quadratic form and running 4 workers brought it down without changing any value.
- The entry ran twice through `entry.py all`, with identical results apart from one added finding cell.
- Untracked files that I did not create are in the checkout (`.bashrc`, `.idea`, `.mcp.json`, `scripts/` and others); I left them alone.
