The entry, the record (`attempts/yang-2025-integrator-02.yaml`) and the handover are done. The final full run passed, the entry check gives 0 errors, and nothing is committed. I came across no earlier attempt's results. I saw other `yang-*` entries by file name only.

## 1. Outcomes

Of 36 claims, 14 are reproduced, 11 partially reproduced, 3 not reproduced and 8 blocked. "A" means the outcome rests on an assumption about an open method detail; "S" means it changes with the random seed.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig2c-block-adaptation | Reproduced | +0.75 s in 3-s blocks |
| fig2d-trial-history-regression | Partial | Switching delay half holds; no constant delay data |
| fig2e-cortical-screen-alm | Blocked, data missing | |
| ed2-single-cell-ramping | Partial | ALM 65.1/35.4%, striatum 76.5/34.4% |
| ed2-temporal-scaling-cells | Partial, A | 76.0% and 62.6%, each about 1 point over tolerance |
| fig3bcd-population-scaling | Reproduced | Five of five ranges in both areas |
| ed3-three-modes-explain | Reproduced, A | ALM 81.2% (limit 81.4), striatum 74.2% |
| ed3l-mode-temporal-scaling | Reproduced | |
| str-cell-types | **Not reproduced** | SPN 71.1%, fast-spiking 22.4%, n = 3,274 |
| ed4-alm-str-coupling | Reproduced | 11 of 11 selected sessions on both measures |
| ed4-trial-history-predicts-slope | Partial | 13 of 23 sessions |
| ed4k-alm-str-ramp-timing | Reproduced, S | p 0.26; one of five seeds gives 0.04 |
| ed2k-iti-predicts-lick | Reproduced, A | 26.0% |
| ed2l-trial-history-encoding | Partial, A | Above chance in all windows; no constant delay data |
| ed5d-trial-history-mode-predicts | Partial | Striatal slope is significant too |
| ed3m-modes-orthogonal | Reproduced | 87.8 and 85.5 degrees |
| ed5k-cue-intensity | Blocked, data missing | |
| fig4ab-alm-delay-silencing-shift | Reproduced, A | +0.53 s |
| fig4c-str-decrease-alm-silencing | Reproduced | 63.1% |
| fig4fghi-alm-recovery | Partial, S | Two of three parts; the third has p 0.0599 |
| ed7c-alm-decodability-recovers | Partial | The shift shrinks by 1.5 s |
| fig4jm-str-during-alm-silencing | **Not reproduced**, A | Three of four parts hold; the fourth in 10 of 12 bins |
| fig5cd-d1-inhibition-behaviour | Reproduced, A | +0.89 s, +25.5 points no-lick |
| fig5cd-unilateral-half | Reproduced, A | Ratio 0.61 |
| fig5e-inhibition-efficacy | Partial | One of four values matches |
| fig5hk-str-rewind | **Not reproduced** | The decay stops halfway through inhibition |
| fig5lo-alm-rewind | Partial | Two of three parts |
| ed11-rewind-direction | Blocked, other | One usable state under the claim's 30-point rule |
| fig6bc-timer-model | Reproduced, A | |
| ed1-network-models | Reproduced, A | |
| ed9-feedforward-models | Partial | Striatal shift below the ALM shift |
| fig6-onset-and-hazard, ed10-duration-and-no-lick, ed12-weak-alm-silencing, ed6-effect-attenuation, suppfig7-d2-and-dms | Blocked, metadata insufficient | |

## 2. Dataset, assumptions and questions

**Problems in the dataset** (0.251125.0504, the only published version)
- **Critical:** on all 16 simultaneous days of the D1 optrode mice, the ALM file also holds every striatal unit, labelled "MOs". That is 370 units, 216 of which pass the ALM selection; I left them out of the ALM.
- **Photostimulation codes (major):** they have no key, and there is no power, onset or duration. All 24,784 stimulated trials in "Others" are type 3 with site "NA". This blocks five claims.
- **Mismatched or missing codes (major):** the two files of a day disagree on 6 of 34 days, and 567 trials have no type. In the six ALM files with enough of those trials, they were silenced.
- **Missing sessions (major):** there are no constant delay, random delay, cue-intensity or clear-skull sessions.
- **Trial times (major):** start and stop times are all 0, spike times are relative to the trial and unsorted, and the trial columns carry a wrong description.
- **Unit selection (major):** 5,724 ALM and 3,274 striatal units pass the paper's rules, against 4,467 and 1,972 in the paper, with no flag for the ones it used.

**Assumptions**
- Median lick times are pooled over trials, and licks after 5 s are included.
- Warping keeps the firing rate.
- The mode analysis averages 10 trials per lick-time range.
- "Higher than chance" counts positive correlations only.
- The windows in ED Fig. 2l run in 1-s steps from −3 to 1 s.
- In the timer model, only the decay acts during the rewind, set from the median state at each onset.
- Network model shifts are averaged over input levels.
- Decoding "through silencing" is judged in every bin.

**Questions for the paper's authors**
- Each assumption above, except the ED Fig. 2l control details, is asked in the record.
- Was single-trial activity smoothed?
- How is the return time in ED Fig. 7u defined?
- Why does the trial-history mode as defined give the opposite sign to ED Fig. 5d?
- Why do the model code and Supplementary Table 2 disagree? With the table's A1 to S1 weight, the ED Fig. 1f model licks within 0.25 s.

I asked no reader questions, as I found no misreading in the claims file.

## 3. Where the protocol was unclear, and what I did

1. **Partial outcomes:** some criteria define "partial" more narrowly than the protocol does. I followed the criterion, so `fig4jm` and `fig5hk` are "not reproduced" although parts of them hold.
2. **Claims half covered by the dataset:** it doesn't say whether these are partial or blocked. I used partial when the testable half held (`fig2d`, `ed2l`, `ed5d`).
3. **Readings inside a criterion:** when they disagree and none is marked as main, I chose one and set `assumed`.
4. **Blocked claims with something to show:** I added cells tagged `ed6-shown`, `ed10-shown` and `suppfig7-shown`, which decide no outcome.
5. **Counts "of 19 sessions" when the dataset has another number:** I compared shares.
6. **`measured` for counts with a different base:** I gave the raw count and put the base in the notes.
7. **Units duplicated across areas:** the duplicate rule covers recordings, not units. I dropped them from the ALM and showed the coupling result with them included.
8. **Supplement:** the claims file says it was not supplied, but its text is under `paper/`. I used it for methods and left the claims as they are.
9. **MATLAB-only code:** the protocol doesn't say whether a port is acceptable. I ported it to numpy and recorded that as a deviation.

## 4. Runtime and failures

- The notebook takes 28 minutes (1,706 s), all by streaming. I ran it in full twice, and the results were identical.
- The first full run exposed two sentences with swapped values, a finding that claimed more than its cell showed, and an outcome that didn't follow its criterion (`fig4jm`). I fixed these before the second run.
- No claim was dropped for time or size.
- The check that spikes and trial table share a clock could not be established in 7 of 261 files; five of those have at most one unit.
