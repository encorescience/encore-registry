I finished steps 1 to 5 of the Author section and ran the handover (step 6). The entry is at `entries/findley-2021`, the record at `attempts/findley-2021-02.yaml`, and both `check` and `all` pass. I did not verify my own work. I did not see any earlier attempt's results, and I looked only at the paper, the claims file, DANDI:000217 and the paper's own code repository.

## 1. Outcomes (41 claims)

| Claim | Outcome |
|---|---|
| fig2b-first-session-above-chance | Partially reproduced: mean 74.38% and SD 9.20 match; 19 of 20 mice are above chance, but the count is short of 24 because 5 mice have no first session in the dataset |
| fig2b-exceed-80-within-four | Partially reproduced: 16 of 22 mice (73%, the paper's proportion); the count is outside 19 ± 1.9 |
| fig2s1-80-20-learning | Partially reproduced: first-session mean 62.58% matches; 13 or 14 of 20 mice against the paper's 17 |
| fig2c-omission-chance | Not reproduced: under the Methods selection mice get 52.77% of omission trials right, which is above chance (p = 0.0011). The code's extra exclusion gives p = 0.9997, close to the paper's 0.9989 |
| fig2d-performance-drops-with-ratio | Reproduced (every pair p ≤ 0.018) |
| fig2e-constant-gradient-equal | Reproduced: p = 0.525 pooled; the per-mouse test gives 0.465, exactly the paper's value |
| fig3bc-shorter-sniffs-in-trials | Reproduced in 11 of 11 mice under every reading (rests on an assumption, see below) |
| fig2c-omission-slower-tortuous, fig2d-duration-tortuosity-80-60, fig2d-100-0-longer, fig3a-sniff-time-course | Blocked, data missing. The testable half (trial duration, or the sniff time course) holds in each; tortuosity or the sniff-rate map needs tracking |
| fig2s2a-vanillin-generalizes, fig2f-naris-occlusion | Blocked, metadata insufficient |
| Figure 1 (4 claims), fig3f, fig3-sampling, Figure 5 (4), Figures 6 to 10 (18) | Blocked, data missing |

## 2. What I found

**About the dataset (version 0.220125.2004, the only published version):**
- **Critical: one trials table copied into 124 files.** The same 160-trial table is in 124 files from 14 mice; 122 of them carry the placeholder date 2021-01-01. It is the real table of mouse 2054's interleaved session 3, which its sniff signal confirms.
- **Critical: sniff signals copied into later sessions.** 113 of the 122 sniff files hold one of 18 byte-identical signals. Each signal lines up with the trials of only the lowest-numbered session that holds it.
- **Critical: two sessions deposited twice**, once as nostril-occlusion and once as interleaved.
- **Major:**
  - The dataset has no tracking, nose-poke, odor-map (PID) or calibration data, although its description names movement tracking.
  - Session numbers are missing in 30 series.
  - There are no labels for the occlusion condition or the odor of each session.
- **Minor:**
  - The sniff `rate` attribute holds 0.00125 (the sampling interval); the rate is 800 Hz.
  - Every trials table starts with an all-NaN row.
  - The table codes have no key, and `chosen` is described as a side but holds correct or incorrect.
- The paper's Dryad deposit (doi:10.5061/dryad.r7sqv9sc0) does not resolve, so the missing data are not public anywhere I could reach.

**About the paper:**
- The paper's code drops sessions as "contamination" (60% or more correct on omission trials); the Methods do not state this exclusion, and it decides the outcome of fig2c-omission-chance.
- The Methods say two-group tests pool all trials, but the p-value reported for Figure 2E is the per-mouse test's.

**Assumptions:** sniff peaks need a minimum prominence of 0.01 V, which the paper does not give (0.005 and 0.02 V give the same outcome). Trial duration is the table's stop time minus start time.

**Question for the paper's authors** (recorded as a `methods_unavailable` finding): which peak-detection parameters were used, and is inhalation onset a peak of the recorded signal?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. It has no rule for a claim where one part of the criterion can be tested and another cannot (for example, duration is in the data but tortuosity is not). I blocked the claim when the missing part could change the outcome, and put the tested part's numbers in the notes.
2. When a count cannot reach the expected value because sessions are missing from the dataset, but the mean, SD or proportion match, the criterion has no partial clause. I recorded `partially_reproduced` and gave the reason.
3. Seeds come only from claims, so data checks have none. For the clock check I used 99 evenly spaced time shifts, which needs no random draws.
4. The clock-check guidance is written for spikes and decoding. For a continuous sniff signal I compared the sniff rate within trials against the same trials shifted in time; this check also showed which session each copied signal belongs to.
5. Two findings point to the same output cell, since one cell shows both the copied table and the duplicated sessions. The protocol does not say whether that is acceptable.

## 4. Runtime and failures

The work took about 1 h 20 min of the 5 hours (02:04 to 03:25 UTC). The notebook runs in about 11 minutes (640 s), mostly streaming the 1121 files, and uses under 1 GB of memory. Nothing failed.
