I've written the entry and record for repeat attempt 03. The entry is `entries/even-chen-2019/` (notebook, helper `evenchen.py`, README, `entry.yaml`, lock file) and the record is `attempts/even-chen-2019-03.yaml`. `entry.py all` passed with 0 errors, the notebook ran in 11.3 min, and the handover package is built. Nothing is committed. I did not see any earlier attempt's results. The one thing near them was the dandiset's own release notes, which list conversion fixes such as swapped M1/PMd unit labels; they give no attempt outcomes.

**(1) Outcomes** (dataset pinned at 0.261209.0511, the newest published version; the paper cites none)

| claim | outcome |
|---|---|
| session-configurations | not reproduced |
| r-trial-counts | not reproduced |
| j-sessions-complete | blocked, data_missing |
| delays-and-times | not reproduced |
| channels-task-correlated | reproduced (73 and 80, paper 74 and 80) |
| pca-variance | reproduced |
| spatial-plane-variance | not reproduced (J 3-rings 49% against 68%) |
| plane-timecourse | not reproduced (never converges to within 10%) |
| direction-regression-same-structure | reproduced |
| axes-nearly-orthogonal | not reproduced (R's x and y axes are 58 to 64° apart) |
| onoff-predicts-kinematics | reproduced |
| speed-axis-within-distance | reproduced (only with the whole-day average rate as baseline) |
| distance-after-speed | reproduced |
| speed-distance-projection | not reproduced (J ratio 0.92 to 1.13, paper about 0.5) |
| single-trial-variance | not reproduced |
| ellipse-orientation | reproduced |
| on-greater-than-off | reproduced (only with the trial-level test and the per-session delay-window baseline) |
| relative-deviation-decreases | reproduced |
| svm-ring-and-distance | not reproduced |
| svm-3rings-by-ring | not reproduced (J matches, R is below) |
| arc-error-distance-independent | reproduced, `assumed: true`, `seed_sensitive: true` |
| distance-error-below-direction | reproduced |
| distance-error-and-plane-projection | not reproduced (the increase is significant, but J's values are outside tolerance) |
| projected-distance-error-matches-direction | not reproduced |

Total: 11 reproduced, 12 not reproduced, 1 blocked.

**(2) Dataset, assumptions and questions**

What I found in the data, recorded as findings:
- **Missing sessions:** only 8 of J's 16 sessions are in the dandiset. The paper's Data Availability zip returns 403. Rated major.
- **Reggie's line sessions:** the targets are on the opposite axis from the Methods' dates. The x-axis line runs from 0.52 to 12 cm, 1.04 cm apart, where the Methods say 1 cm apart. Rated major.
- **No-delay trials:** R has none, where the paper says 10% had no delay. Rated major.
- **Delays:**
  - R's delays run to 1000 ms against the stated 400 to 900 ms.
  - J has 1 ms delays in about 10% of trials, besides the 0 ms trials the paper describes.
  - Both rated minor.
- **Undocumented selection (about the paper):** R's 912 3-rings trials equal the successful delayed trials of save_tag blocks 6, 8 and 10; the session holds 1340.

Before the run I checked the hand position against the targets and the spike clock against target onset; both passed.

One assumption, with a question for the paper's authors (recorded as a `methods_unavailable` finding):
- **Assumption:** the SVMs used hyperparameters tuned on held-out 3-rings trials, as the Methods describe.
- **Question:** which C and gamma did the SVMs use, and were the 2237 held-out trials excluded from the tests?
- **Why it matters:** the arc-error ANOVA depends on it. With tuned values p is 0.088 (J) and 0.195 (R). With scikit-learn defaults the ANOVA finds a difference (J p = 0.035, R p = 0.0004).

I asked a reader no questions.

**(3) Where the protocol was unclear**
1. It does not say whether "any reading matches" applies to readings named only in the claims file's opening comment (O1 to O7), as opposed to those in a criterion. I applied it, and the notes name the readings each outcome rests on.
2. Some measured values do not exist: no convergence time exists for plane-timecourse. I left `measured` out and gave the values in the notes.
3. It is unclear whether a session missing from a dandiset blocks a claim or only adds a deviation. I blocked the J count claim and tested the other J claims on the 8 sessions, with a deviation.
4. The protocol does not say how many draws each of the four extra seeds needs. I used 10000 permutations for the claim's seed and 2000 for each of the others, to keep the run time down, and said so in the record.

**(4) Runtime and failures**
- The notebook takes about 11 minutes, with peak memory under 1 GB.
- The first full run failed on an indexing error in one finding cell; I fixed it and the later runs passed.
- During development I found and fixed a distance-rounding bug (targets stored as, for example, 39.99 mm) that had inflated the 3-rings accuracies; it was caught before any outcome was recorded.
