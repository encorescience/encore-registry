I've written `claims/fleming-2026.yaml`. The quote checker reports 25 claims, 25 quotes, 47 statistical values and 0 problems. Nothing is committed.

**Text read:** the published version from Europe PMC (PMC12768912, open access): main text, Methods, Table 1 and the figure legends. I also read supplement mmc1 (Supplemental Methods and Results, Figs S1 to S4, Tables S1 and S2) and mmc2, which is only the Key Resources Table. The supplement's equations came through garbled, but the words around them make their meaning clear. I opened no PDF pages or figures. The PsyArXiv preprint was not read.

**Code:** the paper's scripts are stored in OSF b9z5v, which is also the target dataset. I treated them as dataset files and did not read them, as earlier OSF claim files did. The paper links no separate code repository. The file tells the author to report which reading the scripts use and to run every reading named.

**Claims:**
- **Counts:** 25 claims, all with quotes and none marked inferred. 17 claims carry statistics (26 entries, mostly 90% HDIs). All 25 have a criterion.
- **Data:** four validation claims are `with_inputs`, because they also need the 52 participants of the later study at OSF rcusg.
- **Coverage:** the 8 exclusions and the sample in Table 1, model fit and model comparison, parameter recovery, and the Figure 2 checks of glucose against age and body weight. It also covers the fasting glucose to iAUC correlation, the main result (reward learning rate with iAUC, r = 0.32), the loss learning rate, outcome sensitivity (no link), and the same correlations with fasting glucose. The rest are accuracy (no link), win-stay, the symptom correlations in Figure 4, the iAUC null results for other symptoms, the decline in mood ratings and its link with learning rate, and the supplement's task-validation tests.

**Details the paper leaves open, with the readings named (O1 to O8 in the file):**
- **O1, model details:** starting Q values (0 or 0.5), and outcome coding (1/0 or 25/0 points). The priors for the two learning rates are taken to be the supplement's single learning-rate prior. Outcome sensitivity is used as is, since no link function is named for it.
- **O2, correlation per posterior draw:** Pearson on parameters after the logistic link, or on the logit scale. Spearman is shown as a variant.
- **O3, correlations between two observed measures:** read as an rstanarm regression on z-scored variables, with the slope taken as r.
- **O4, win-stay:** staying with a rewarded symbol the next time the same pair appears. No-response trials are either skipped or counted as not staying.
- **O5, accuracy:** no-response trials either left out or counted as errors.
- **O6, the age and body-weight regressions:** one regression per risk factor or one joint model. The outcome's scale is open (raw iAUC per hour or per minute, or z-scored), which matters because the reported coefficients depend on it. For the combined sample, with or without a term for study.
- **O7, mood-rating models:** trial index as the training trial number (1 to 360) or the order of that rating type's ratings. Random intercept and slope, or intercept only. The moderator either z-scored or raw.
- **O8, questionnaire scoring:** SHAPS scored 0/1 or 1 to 4; I-8 as a total or by subscale.
- **Claim-specific:** what "16 standardised units" in the model comparison means (difference divided by its standard error, or the raw difference). Whether the training ANOVAs are one two-way test or two one-way tests. Which point estimate parameter recovery used (posterior mean taken as the standard choice). Which anxiety scale counts for the null result, so both BAI and GAD-7 are tested.

**Missing or inconsistent in the paper:**
- **Printed interval for iAUC against body weight:** it is "0.01 to 0.04" in the primary sample, which excludes zero. That contradicts "no consistent association" and Figure 2, which leaves this relationship out. The lower bound is probably missing a minus sign. The claim's test of no association rests on the combined sample's interval, and the primary interval is reported alongside.
- **Statistical methods:** the paper never names the test behind fasting glucose against iAUC (r = 0.15, p = 0.30) or the supplement's ANOVAs. I chose the readings the reported numbers fit.
- **Win-stay and questionnaire scoring:** neither is defined in the paper.
