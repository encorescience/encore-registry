I tested 25 of the 29 claims; the other 4 are blocked because the project has no fMRI images. 18 reproduced and 7 partially reproduced. Of the 25 outcomes, 4 rest on an assumption about a method the paper leaves open. The entry passes `tools/entry.py all` (the notebook runs in 108 to 236 s) and the handover is built in `executed/cross-2024/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| beh-enjoyment-synchrony, beh-enjoyment-no-gaze, beh-enjoyment-covariates | reproduced |
| beh-togetherness-main-effects, beh-togetherness-posthoc | reproduced |
| beh-togetherness-covariates | reproduced (assumed: year is a random intercept) |
| beh-variance-explained | reproduced (0.0731, 0.3695) |
| beh-years-similar | partially (assumed); the togetherness interaction is p = 0.001 in 2012 and p = 0.66 in 2023 |
| fmri-enjoyment-synchrony, fmri-enjoyment-gaze-trend, fmri-variance-explained | reproduced |
| fmri-enjoyment-togetherness-correlation | partially (assumed); mixed model p = 0.002, partial correlation p = 0.066 |
| fmri-togetherness-main-effects | partially; only the per-cell gaze post hoc misses p < 0.001 |
| fmri-togetherness-covariates | partially; the data match Supplementary Table 2a, not the text |
| aon-gaze, aon-synchrony, aon-age-right-sts, aon-lifg-interaction | reproduced |
| tom-gaze-right-sts, tom-synchrony, tom-no-interaction-covariates | reproduced |
| aon-enjoyment-no-interaction, aon-togetherness-asynchronous, tom-enjoyment-left-tpj | reproduced |
| tom-togetherness-left-tp | partially (assumed); the significant slope is in a different cell from the one the paper names |
| wholebrain-synchrony, wholebrain-gaze, wholebrain-no-interaction, wholebrain-parametric-ratings | blocked, `data_missing` |

## 2. What was found about the dataset

**Dataset.** All 83 files in the current OSF listing have the versions and hashes in the target list, so the pinned versions are also the newest. The project holds the ratings as one mean per participant and condition, values already extracted for 19 AON and 9 ToM ROIs, and the authors' R script. My Python refit of their models matches Supplementary Tables 1a and 2a and their own deposited emmeans/emtrends output.

**Findings (11):**
- **Major:** there are no fMRI images and no trial-level ratings, although the paper says all raw data are on OSF.
- **Minor, about the data:**
  - The fMRI files hold 20 participants against the 19 in the Methods. No way of leaving one out matches the reported demographics; the supplementary tables use 20.
  - The behavioural file keeps the 2012 participant the Methods excluded for a missing age; the models drop them only because of that missing age.
  - `networks_response.csv` is undocumented and is not the mean of the ROI values.
  - There is no README or codebook.
- **About the paper:**
  - The Methods make year a fixed effect, but the code and Table 1a make it a random intercept.
  - The Methods say the three-way models keep age and dance; the code drops them.
  - The text states covariate signs that its tables contradict.
  - The left temporal pole post hoc is mislabelled: p = 0.049 belongs to synchronous facing-away dyads, not asynchronous facing-toward, in the authors' own output.
  - Two methods are unstated: the separate analyses by year (cited in the supplement, which holds none) and the test behind the exploratory enjoyment-togetherness association.

**Assumptions** (each recorded with a question for the authors):
- Year as a random intercept.
- Reading (a) for "no major differences" between years: same sign and p < 0.05 in each year.
- A mixed model for the exploratory association.
- The script's three-way model without age and dance.

**Question to a reader** (`questions/cross-2024.yaml`): fmri-togetherness-main-effects requires p < 0.001 under both post hoc readings. The paper and its script use only the averaged contrast; under that alone the claim would be reproduced.

## 3. Where the protocol was unclear
1. The paper's analysis code is a file of the dataset. Reader step 2 says to follow code that settles an open detail, but the author section says nothing for code found inside the data. I treated it as the paper's code and cited its line numbers.
2. Where the code settles a detail that the Methods' text contradicts (year, covariates in the three-way models), Methods-first conflicts with "follow the code". I adopted the code's reading, which matches the paper's tables, marked those outcomes as assumed, and showed both readings.
3. Some criteria say "both readings" when they seem to mean "either"; I read them as "either" and stated it. For fmri-togetherness-main-effects the wording explicitly needs both, so I applied it as written and asked a reader.
4. There is no clock to check: the data hold only condition means, so step 2's alignment check does not apply. I said so in the notebook.
5. A mismatch the paper also has with itself (fMRI N of 19 against 20) could be filed about the data or about the paper. I filed it once, about the data.
6. No R is available, so emmeans' Kenward-Roger df could not be reproduced. I used Satterthwaite df, which are within 0.25 df of the deposited Kenward-Roger df, and recorded this as a deviation.

## 4. Runtime and failures
About 45 minutes of the 5 hours (05:51 to 06:33 UTC). One OSF 503 error during the survey went through on retry, and the helper now retries. Nothing failed in the final run. Untracked placeholder files (`.bashrc`, `scripts` and others, dated 05:50) existed before the run; they are not mine and I left them alone.
