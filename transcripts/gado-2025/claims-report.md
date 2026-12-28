I wrote `claims/gado-2025.yaml` and it passes the quote checker with 0 problems. It is not committed.

**Text read:** the version of record from Europe PMC (PMC12031922, open access), with Methods, Results and figure legends, plus the full supplement (Supplementary file 1, Tables S1 to S11). Nothing the claims need is missing.

**Code:** the paper says its code is on OSF at mc85y, but that project holds no code. I read the first author's GitHub repository, `sabrinagado/virtualvisit` at commit 67bbbad, instead. The paper does not link it. I used it because its models give the degrees of freedom the paper reports.

**One deviation you should know about:** while looking for the code, I listed the OSF project's file tree (file names only). I opened no data file, no claim rests on the listing, and the file's opening comment says this.

**Counts:** 36 claims. 35 have quotes; one is `inferred` (the Experiment 1 phase by condition null, F = 2.58, p = .111, which appears only in Table S6). 29 claims carry statistics (49 recorded values), 26 have expected values (mostly the reported F statistics, ±10%), and all 36 have criteria. The claims cover the sample, the ratings, acquisition-phase physiology and gaze, test-phase gaze, distance, room time, clicks and the supplement's physiology.

**Details the paper leaves open, and the readings named:**
- **Ratings model:** the Methods name a four-level agent factor. The reported F(1, 46) and the code use friendly against unfriendly only. The two-level model is the one tested; four levels is shown as a variant.
- **Previous-behavior ratings:** these report df 92, not 46, with no explanation. The claim tests the same two-level model, since 92 is what that fit gives when it estimates no between-participant variance.
- **Social anxiety score in the models:** the Methods don't say how it enters. The code z-scores it, and the claims follow the code.
- **Cluster tests (heart rate, skin conductance, pupil):** the 0 to 5 s window, 10 Hz sampling, cluster length as the statistic and the 95th-percentile null all come from the code. The per-time-point model is open:
  - (a) the code's ordinary least squares fit, whose `(1|VP)` term is read as a number, not a random effect;
  - (b) a mixed model with a random intercept per participant, as "repeated-measures" in the Methods implies.
- **Experiment 2 distance samples:**
  - (a) the code's selection, which keeps only samples flagged with a visibility event and drops those where both agents are flagged;
  - (b) every test-phase sample, as the Methods say.
- **Clicks:** participant and agent pairs with no click are (a) dropped, as the code does, or (b) entered as 0.
- **Paper inconsistencies, recorded without changing the claims:**
  - The Experiment 2 social anxiety F = 3.16 printed in the Results belongs to the visible-only model; the all-samples model gives 2.42. Both are tested.
  - The text cites Fig. S10 E for a panel that is S9 E.
  - The supplement's text cites its tables one number off.
  - Three partial eta squared values in the supplement's text differ from its tables. No claim rests on them.

**Missing from the paper:** no claim lacks a source. Some measures are pinned to the code because the Methods don't define them:
- the gaze windows;
- how attention shifts are counted (the code counts a head entry as a body entry too, which favours the body);
- what counts as an agent being "visible" in Experiment 2.

The skin conductance N of 37 in Figure 3 (not 41) is explained only by the code dropping interactions that have no skin conductance response.
