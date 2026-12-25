The attempt on chinta-2023 is finished: of 40 claims, 14 are reproduced, 5 partially reproduced, 3 not reproduced and 18 blocked. Steps 1 to 6 are done, the entry's checks show 0 errors, and the notebook ran from a clean environment. Nothing is committed, and I have not verified my own work.

## 1. Outcomes

"A" means the outcome rests on a stated assumption. "S" means it changes with the random seed.

| Claim | Outcome | Key result (paper) |
|---|---|---|
| tactile-responsive-fraction | reproduced, A | 61.8% (67 ± 6) |
| running-and-whisking-rates | blocked, data missing | no speed in the files; whisking 10.2 to 15.8 Hz (19 ± 1) |
| fig1a-whiskers-track-surface | reproduced | ordered in 9 of 12 mice, p = 0.0095 |
| figs1c-whisk-frequency-stable | reproduced | p = 0.955 and 0.966 |
| fig2a-no-transient-without-contact-change | partial, A | 17.0% transient against 61.4% for GoW/LoW; criterion allows 5% |
| fig2-single-whisker-sufficient | reproduced, A | gain p = 6e-9, loss p = 1e-4 |
| figs2b-gow-preferred | reproduced, A | 52.1% (55 ± 4); 12 of 48 readings meet the criterion |
| fig2c-transient-larger-than-self | reproduced | 24 of 24 readings, p < 0.0001 |
| fig2c-mean-rates | partial, A | 14.5 and 10.8 spikes/s; one matches with the legend's labels exchanged |
| figs2c-whisker-trimming | partial, A | 77.4% to 27.0% (59 to 6) |
| fig2d-gow-and-low-facilitated | reproduced, A | 51.4% (47.4 ± 4.7); 10 of 24 readings |
| fig2g-consecutive-gow | blocked, metadata insufficient | no whisker labels |
| figs3-velocity-no-effect | blocked, data missing | mice absent |
| figs4e-gow-whisker-number | not reproduced, A | small difference, p = 1e-5; not robust; one of two groups tested |
| figs4f-low-whisker-number | partial, A | p = 0.014; one of two groups tested |
| fig3e, fig3b, figs5d, figs5e, fig3d, figs5c, fig3f | blocked, methods underspecified | depend on how touch onset is defined |
| fig3g-run-speed-differs | blocked, data missing | no speed |
| fig4d (both claims), fig4c, fig4e, figs6c (both claims) | blocked, data missing | experiment absent |
| fig5e-transient-habituation | reproduced, A | p = 2e-12; 49 of 56 readings |
| fig5e-self-response-stable | reproduced, A | p = 0.18 |
| fig5-gow-interval | reproduced, A | 67.4 s (67 ± 5) |
| fig5b-whisking-stable | not reproduced, A | small drift, p = 0.035 |
| fig5f-spike-amplitude-stable | blocked, data missing | no amplitudes |
| fig6a-decoding-accuracy | reproduced, A | 95.9% (99 ± 9.9) |
| fig6a-chance-before-motion | reproduced, A, S | 36.5% (limit 36.7); one of five seeds is outside |
| fig6b-self-persistent-external-transient | partial, A | persistence holds; peaks 70.6 against 95.3% |
| fig6d-accuracy-follows-contact-change | not reproduced, A, S | 55.4, 45.6, 46.7% (94, 71, 56) |
| figs7b-self-code-persists | reproduced, A | 61.5, 51.9, 52.3%, all above 36.7 |
| figs8d-whisker-map | reproduced, A | would be partial under another assignment of whiskers to movements |

## 2. Dataset, assumptions and questions

**Dataset**
- **Main experiment:** complete, with 12 mice and 873 units.
- **Other experiments:** two of the four Fig. 3 mice are present. The Fig. 4 and velocity mice are absent.
- **Not in any file:** running speed, labels of whisker contact or whisker identity, touch times, and spike amplitudes.
- **Trimming in M38:** its trimmed trials are not marked. Its video stops at trial 205, but responses persist to about trial 234.
- **Control flag:** it is set on single trials of four other mice, where trimming cannot explain it.
- **Minor errors:** radians and pixels are labelled as degrees and mm. The strain, some ages, some frame rates and the movement durations differ from the paper.

**Main assumptions**
- Gains and losses of whisker contact (GoW/LoW) come from an index I built on whisker curvature. Eighteen outcomes rest on it.
- Each movement type enters the ANOVA alone. Pooling them gives 44% responsive neurons, far from the paper's 67%.
- M38 counts as trimmed from trial 206, and M42 is the example mouse of Fig. 6a.

**Questions for the paper's authors** (in the record)
- Which movements were GoW or LoW in each mouse, and which whiskers did they engage?
- How did movements enter the ANOVA?
- How was touch onset found, and over what period was the self-motion baseline taken?
- Which GoW movement was used for habituation, and where do neurons that are both transient and sustained belong?
- When was M38 trimmed, which mouse is shown in Fig. 6a, and which movements gained C1 and C3?
- Are the labels in the Fig. 2c legend exchanged?

I asked no reader any questions.

## 3. Points where the protocol was unclear

1. It does not say what to do when one of two expected values cannot be tested (running speed and whisking rate). I blocked the claim and reported the other value.
2. It has no rule for choosing among many crossed readings when one open choice feeds most claims. I adopted one set throughout and showed the others.
3. It does not say whether "within tolerance under a reading" still counts when most readings fail. I applied the criterion as written and gave the counts.
4. A claim that depends on a blocked claim must be blocked even if its own result is consistent (figs5c, for example). I followed the rule and showed the results.
5. It does not say how to check a detector the paper leaves undescribed. I used the population rate step at onset, which does not use the contrast being tested.
6. It is unclear whether `assumed` applies when all the readings run agree. I left it off for fig2c-transient-larger-than-self and set it for figs7b-self-code-persists and figs2c-whisker-trimming, where not every reading was run or a further assumption was needed.
7. It gives no advice on caching during development when nothing may be written to disk. I streamed the files again each time, about 80 to 95 s for all of them.
8. The header table must list blocked claims, so the verifier's round 1 package shows them. The helper's docstring also says that the touch results change with the threshold. I left both.
9. The example entry follows an older protocol, so its findings lack `severity` and `output`. I used the schema instead.

## 4. Runtime and failures

- The notebook takes about 12.5 minutes, over the ten-minute aim, and most of that is decoding. The run used about two of its five hours.
- After the first full run I changed fig3e from reproduced to blocked, and the six claims that depend on it with it. The figures showed that the "self touches" found in M50 were not touches, and in M52 the answer changed with the threshold and baseline. The final run includes this.
- The sandbox leaves untracked placeholder files in the repository root (`scripts`, `.bashrc`, `.mcp.json` and others). The workflow should commit only `entries/chinta-2023/` and `attempts/chinta-2023-01.yaml`.
