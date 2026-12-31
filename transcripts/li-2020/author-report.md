The attempt on li-2020 is finished: of 26 claims, 8 are reproduced, 7 partially reproduced, 9 not reproduced and 2 blocked. The entry passes `check` and `run` with 0 errors, and the handover package is built. Nothing is committed.

## 1. Outcomes

p values are FDR-corrected at the base readings, except where marked uncorrected. The last column gives the outcome if the trials marked -1 are left out (section 2).

| Claim | Outcome | Key result | Without trials marked -1 |
|---|---|---|---|
| fig4a-exec-right-ifg-pmv | Not reproduced | p 0.133 | **Reproduced** (0.036) |
| fig4b-exec-bilateral-m1 | Partial | left 0.035, right 0.091 | Partial |
| fig4c-exec-right-ipl | Reproduced | p 0.040 | Same |
| fig4d-exec-right-mog | Not reproduced | p 0.385 | Same |
| fig4-exec-left-not-significant | Not reproduced | IFG/PMv and IPL both 0.035 | **Reproduced** |
| exec-left-ipl-right-sts-uncorrected | Partial | right STS as stated; left IPL survives correction | Partial |
| fig5a-obs-control-right-ifg-pmv | Not reproduced | p 0.189 | **Reproduced** (0.031) |
| fig5b-obs-control-right-m1 | Not reproduced | p 0.189 | Same |
| fig5c-obs-control-right-ipl | Not reproduced | p 0.251 | Same (0.067) |
| fig5-obs-control-left-not-significant | Reproduced | smallest p 0.370 | Same |
| obs-simple-control-none | Reproduced | smallest p 0.222 | Same |
| fig6a-obs-complexity-right-ifg-pmv | Not reproduced | p 0.405 | Same |
| fig6b-obs-complexity-bilateral-m1 | Partial | left 0.005, right 0.385 | **Not reproduced** |
| fig6c-obs-complexity-right-ipl-marginal | Not reproduced | p 0.385 | Same |
| fig5d-6d-obs-mog-no-difference | Reproduced | smallest p 0.417 | Same |
| fig7-group-hbo-peak-times | Reproduced | 10.16 s and 4.12 s | Same |
| hbo-peaks-earlier-in-execution | Reproduced | 6.18 s against 9.04 s, p 0.002 (uncorrected) | Same |
| hbr-peak-time-no-difference | Reproduced | p 0.367 (uncorrected) | Same |
| hbr-lags-hbo-in-execution | Partial | lag 1.32 s, paper about 3 s | **Not reproduced** |
| figs2-obs-simple-against-baseline | Partial | channel 53 yes, channel 50 no (0.060) | Partial |
| figs3-obs-complex-against-baseline | Partial | 4 of 5 regions | **Reproduced** |
| figs4-exec-simple-against-baseline-none | Reproduced | smallest p 0.222 | Same |
| figs5-exec-complex-against-baseline | Partial | right IPL yes, right IFG/PMv no | Partial |
| figs6-control-against-baseline-none | Not reproduced | channel 4, p 0.001 | Same |
| right-handed-only-unchanged | Blocked (`metadata_insufficient`) | handedness not given | n/a |
| fig8-11-image-peak-windows | Blocked (`data_missing`) | no digitized optode positions | n/a |

## 2. Dataset, assumptions and questions

**Problems in the data**
- **Critical:** sub-6110 run-3 is a cropped copy of run-2. I left it out.
- **Major:**
  - 197 of 2240 trials are marked -1 in the SNIRF files with no explanation, and `events.tsv` doesn't show it. These trials contain about six times more motion than the others.
  - The event times of sub-6101 run-1 drift against the recorded trigger, from 1.04 s late to 0.36 s early. Correcting them moves no region test across 0.05.
  - Age, sex and handedness are missing.
  - Digitized optode positions are missing.
- **Minor:**
  - Three channels hold corrupt values.
  - Trial duration is given as 5 s; the paper says 4 s.
  - Every stimulus group is stored twice.
  - There is no README.

**Main assumption: all trials are used.** The paper mentions no trial exclusion, but the HOMER2 function it names skips trials marked -1. Leaving them out changes six outcomes: four move toward the paper and two away. I chose "all trials" before seeing any result and kept it, so the outcome didn't drive the choice. The verifier should look at this first.

**Other assumptions:** all 21 participants are used, and the claims file's base readings apply to the filter, drift, run combination and peak-time details. Every outcome except fig6a and the two blocked claims is marked `assumed`.

**Questions for the paper's authors** (recorded as findings):
1. Were the trials marked -1 left out of the GLM?
2. What settings were passed to the HOMER2 functions?
3. Which region, conditions and search interval give the peak times, and were the three participants without usable digitization left out of the region tests?

I asked no reader questions.

## 3. Protocol points

1. **A reading that only the data reveals.** The -1 marks aren't in the claims file, which readers write without seeing the data. I added it as reading R8 under step 1.6. The protocol doesn't say how to pick a base for such a reading; it could require fixing it before results are seen.
2. **Combining readings.** The claims file changes one reading at a time. I crossed R8 with all the others, because it matters most.
3. **A reading that can't be run (R1b).** The three participants aren't identified, so I ran all 1330 ways of leaving three out. I set `assumed` when any of them changed the outcome, which is strict and marks almost everything. The protocol should say whether that is intended.
4. **"Six-order Butterworth" is ambiguous even within reading R4(a).** It can mean six per band edge or six in all. I used the first and ran the second as R4c.
5. **R2(b) can't be right.** With 10 log10, every channel is excluded, so I treated R2 as settled.
6. **Severity of clock errors.** The table lists different clocks as `critical`, but this affects one recording, is visible in `aux1` and changes no result. I rated it `major`.
7. **Blocked claims with partial evidence.** For the right-handed claim I tested all 210 possible pairs; only 4 leave all 50 tests unchanged. The protocol doesn't say whether a blocked claim may carry an output, so I gave it one.
8. **Finding kinds.** None fits a duplicated recording or a clock error, so I used `other`.

## 4. Runtime and failures

- The final notebook run took 106 s, streaming all 64 recordings into memory. The whole attempt took about 50 minutes of the five hours.
- The first full run took 505 s because the maths threads competed for the CPUs; limiting them to one fixed it.
- I found and fixed one bug of mine: the Figure 7 verdict came out as partial although both peaks were in range.
- The ported steps were tested on synthetic data and against scipy and statsmodels, but not against HOMER2 itself, which needs MATLAB.
