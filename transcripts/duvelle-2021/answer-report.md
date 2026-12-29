There was one question, and I changed the claims file to answer it.

**fig1i-time-per-box (changed):** The claims file had the wrong variable. Table 1 row I calls it "Time per box in every session", and the Figure 1I legend says "Average time spent in each box in each session". A proportion of session time adds up to one in every session, so it could not produce the session effect F(4, 216) = 1.2 that Table 1 reports. The criterion now tests the time spent in each box in each session, in seconds. I left the statement, quote, statistics, expected session duration, ANOVA readings and the p ≥ 0.05 rule as they were.

I set `answered: 2026-12-15` on the question. `python tools/claims_check.py` reports 0 problems. Only `claims/duvelle-2021.yaml` and `questions/duvelle-2021.yaml` are modified, and nothing is committed.
