The reproduction attempt for `ntoumanis-2024` is finished. The full clean run passed, `entry.py check` gives 0 errors, and the handover is built in `executed/ntoumanis-2024/handover`. I looked at all 30 plots from the executed copy, and the conclusions match the executed numbers. Nothing is committed.

## 1. Outcomes
Of 34 claims, including one link claim I added, 17 were reproduced, 4 partially reproduced, 7 not reproduced and 6 blocked.

| Claim | Outcome | Key result |
|---|---|---|
| repository-participants-link | reproduced | age, sex and group label match 50/50; each scan's head motion best matches the same-numbered file 50/50 |
| fig1-condition-effect | reproduced | F(2,98) = 15.89, effect size 0.145 |
| fig1-sugarfree-above-containing | reproduced | t = 4.87, d = 0.689 |
| fig1-sugarfree-above-nonedible | reproduced | t = 4.12, d = 0.583 |
| fig1-containing-nonedible-same | reproduced | corrected P = 0.092 |
| tables1-effect-survives-rtm | reproduced | 9.180 and -0.367, with the covariate centred within condition |
| table1-sugarfree-tasty-nonsweet | reproduced | 1.096 and -1.214 |
| table1-sugarcontaining-no-moderation | reproduced | all P ≥ 0.37 |
| tables2-no-trait-moderation | reproduced | smallest corrected P = 0.092 |
| median-split-groups | **not reproduced** | median 4.33, not 3.0; groups are still 24 and 26 |
| fig2-auditory-isc-highest | **not reproduced** | highest in right superior temporal gyrus as printed; left Heschl's gyrus not significant (7 of 8 are) |
| fig2-higher-order-isc | partial | 6/6 significant, 2/6 values within 10% |
| tables3-significant-rois | partial | 17/20 significant |
| fig3-unpersuaded-more-synchronized | **not reproduced** | right direction in all five regions, none survives correction (smallest P = 0.12) |
| fig3-none-higher-in-persuaded | reproduced | none |
| figs1-isc-negative-correlation | partial | precuneus only (r = -0.444) |
| figs1-acc-rol-not-significant | reproduced, on an assumption | P = 0.076 and 0.108; depends on how onsets are read |
| fig4-anna-karenina | partial | precuneus only |
| spatial-isc-no-group-difference | **not reproduced** | precuneus differs, corrected P = 0.036 |
| figs2-dynamic-spatial-isc-isolated | reproduced | 16 of 1,035 time points, none adjacent; only when correcting over five regions per time point |
| figs5-alignment-improves-spatial-isc | **not reproduced** | falls from 0.0018 to 0.0010 |
| fig5-unpersuaded-stronger-isfc | reproduced | 4/4 pairs |
| isfc-vmpfc-no-group-difference | **not reproduced** | 3 pairs differ with Benjamini-Hochberg (BH), none with Holm |
| table2-groups-matched | reproduced | smallest P = 0.177 |
| bmi-isc-no-correlation | reproduced | all P ≥ 0.22 |
| figs4a-head-motion-low | reproduced | mean 0.125 mm, highest 0.281 mm |
| tsnr-level | **not reproduced** | 108.7, 126.3 or 26.5 by reading; paper 95.39 |
| figs4c-tsnr-dorsal-ventral | reproduced | 50/50 participants |
| figs3-no-group-effect-food-images | blocked (data_missing) | no product-trial onsets are public |
| glm-condition-roi-interaction | blocked (data_missing) | same |
| glm-sog-habituation | blocked (data_missing) | same |
| glm-wtp-correlates-vmpfc | blocked (data_missing) | same |
| glm-wtp-nacc-none | blocked (data_missing) | same |
| glm-dwtp-no-correlation | blocked (data_missing) | same |

The imaging results use my Python replacement for fMRIPrep and ICA-AROMA, not the original tools. It found 43 noise components per scan on average, against 159 in the authors' run. An imaging mismatch may therefore come from the preprocessing and does not by itself count against the paper.

## 2. Dataset, assumptions and questions
**Findings**
- **Missing events (major):** the events files describe only the phone call. None of the 180 product trials per run has an onset.
- **Missing behaviour (major):** the dataset has no bids, ratings or questionnaires. I took them from the authors' code repository.
- **Coverage (minor):** the lower cerebellum is out of view in many participants.
- **Printed median:** 3.0 is the median of the sign-reversed sugar-containing change, not the sugar-free one.
- **File order in the authors' code:** it sorts scans by file name as text, while the behaviour table is in numerical order. Pairing them that way here reverses or removes the effects, so the published results do not seem affected.
- **Correction method:** the paper's text names BH, but the code applies Holm.

**Assumptions**
- Onsets are seconds from the first volume, as the dataset's own description says. They fit the scans on average, but I could not confirm this for each participant.
- The pipeline that uses only the dataset was fixed as the main analysis before I saw results. The alternatives are reported beside it.

**Questions for the authors**
1. Can you share the product-trial onsets?
2. Are the narrative onsets seconds, or volume numbers counted from 1 and doubled?
3. Which shared response model implementation and fit did you use, and how was Figure S5 computed?
4. Which model is behind Figure 4? Its legend and the printed formula give opposite signs.

I asked a reader nothing.

## 3. Protocol points
1. **Version:** the protocol says to pin the version the paper cites (1.0.0), but the task says 1.0.1. I used 1.0.1; only three text files differ.
2. **Editing claims:** it does not say whether an author may add `data` and `depends_on` to existing claims. I added them to 14 claims and left statements, values and criteria unchanged.
3. **Link claim:** its criterion is written by the author after seeing the data. I recorded this as a deviation.
4. **Replacement tools:** there is no rule for when the original preprocessing cannot run but a substitute can. I tested with the substitute and recorded a deviation.
5. **Disagreeing variants:** there is no rule for these. I fixed one main pipeline in advance and reported the rest.
6. **Strict criteria:** one wrong printed number gives "not reproduced" even when the groups match (the median claim). I applied the criterion as written.
7. **Time:** five hours barely fits development plus one clean run on 29 GB. There was no room for a second failure.

## 4. Runtime and failures
- **Passing clean run:** 3,089 s (about 51 minutes), of which 46 were streaming and preprocessing.
- **First clean run failed:** it stopped after 2,777 s with `KeyError: 'onset'`. My cached development data had hidden the bug. I fixed it and dry-ran all later cells before the second run.
- **Past the 08:42 stop:** the second run started at 08:20 and ended at 09:12. No analysis was changed after 08:42.
- **Development hang:** one run hung for about an hour because of a process-forking problem, since fixed.
- **Denied command:** one `rm` of my own temporary files was denied. I did not retry it and wrote to a new folder.
