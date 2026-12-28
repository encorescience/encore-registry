I checked `claims/cross-2024.yaml` against the paper and its supplement and corrected eight claims. The file is ready for an attempt. Nothing is committed.

**Checker result** (after the edits): `claims/cross-2024.yaml: 29 claims, 29 quotes, 98 statistical values, 0 problems`

Every estimate, CI, t and p in the file matches the supplementary tables. The opening comment's notes on inconsistencies in the paper also hold up:
- Table 1b's togetherness block is a copy of Table 2b.
- Year is a random intercept in Table 1a, though the Methods make it a fixed effect.
- The fMRI tables report N = 20, against 19 in the Methods.
- The ROI coordinates are in Table 10, not Table 3 as the text says.

Each main finding has a claim, and none comes from outside the paper.

**Changes, by claim**
- **beh-togetherness-posthoc**: the criterion asked for "all six contrasts". The paper's sentence (highest against all others, lowest against all others) covers five, so it now says five.
- **beh-togetherness-covariates**: the criterion contradicted itself. The text and the table give opposite signs for age, so the claim could never be fully reproduced. Each sign is now a reading, and the claim is reproduced under either. The expected age estimate is only compared when its units match.
- **beh-years-similar**: the criterion presented an invented test as the paper's. It is now marked open, with two readings: (a) same sign and p < 0.05 in each year, (b) same sign in each year.
- **aon-gaze**: "at least 10 of 12" was made up. The paper says all 12 ROIs had p < 0.05, so the criterion now requires all 12.
- **aon-togetherness-asynchronous**: "at least 6 of 8" was made up. It now requires all 8, as the paper reports. I also added readings for how the post hoc test is grouped, and labelled "more than half" as a reading of "many".
- **tom-gaze-right-sts**: dropped "only" from the statement. The quoted sentence does not say it.
- **wholebrain-synchrony** and **wholebrain-parametric-ratings**: the 10 mm peak distance is now labelled as chosen here, since the paper gives none.
- **wholebrain-gaze**: "four of five peaks" was made up. It now requires all five FWE peaks, and the 10 mm distance is labelled as chosen here.

**Still open** (each criterion names the readings it allows):
- How the fixed-effect p-values were computed.
- Whether year is a fixed effect or a random intercept.
- How age was scaled in the behavioural models.
- Whether the fMRI and whole-brain analyses used 19 or 20 participants.
- The test behind the exploratory correlation between enjoyment and togetherness.
- The method behind the Fig. 5 post hoc tests.
- How the ratings enter the parametric whole-brain model.
- tom-enjoyment-left-tpj reads "marginally" as p < 0.10. That is a convention, not a threshold the paper states.

These changes and open points are recorded in the `checks` entry at the end of the file.
