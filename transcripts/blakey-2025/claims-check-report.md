The checker passes both before and after my edits: `claims/blakey-2025.yaml: 22 claims, 22 quotes, 37 statistical values, 0 problems`. I made four corrections, and the file is ready for an attempt.

To check what the criteria say about the code, I downloaded the analysis script from OSF (code only, no data). Its sha256 matches the hash pinned in the file's header. The model names, random effects, row counts (548 and 549), printed post hoc outputs, the REML F tests, the coding of the preferred informant in the Transfer tasks and the 343/689 counts all match the criteria. The Table S3A coefficients also give the full-model slopes (-1.215, -0.297, -0.269), which supports reading `follow-decline-per-species` from the full model.

**Changes, by claim**
- **`follow-sound-chance`**: the source said Discussion paragraphs 3 and 4. The sentences it quotes are in paragraphs 4 and 5, so I changed the source to match.
- **`coding-reliability`**: the statement said agreement on the Transfer measures was "very good". The supplement says it was moderate for the Begging approach in pigs (kappa .597). The statement now says it ranged from moderate to excellent, and the quote includes that sentence.
- **`follow-species-action-interaction`**: the criterion required p < 0.01, which the paper never uses. I changed it to p < 0.05, the paper's significance level.
- **`sample-inclusion`**: the criterion said the counts were "computed from the trials where the flag is not usable", which is backwards. It now says the counts come from the inclusion flag, or from the first four crouching trials with the Demonstrator where the flag cannot be used.

**Still open** (recorded under `checks`)
- The paper contradicts itself on rater agreement. The Methods say it was very good or excellent for every variable, but the supplement gives moderate for the Begging approach in pigs. The claim follows the supplement.
- The script does not say which trials form the peeking counts or the latency data (`ared.c1`). The alternative readings already listed in those two criteria stand.
- Table S3C is garbled in the extracted text, with estimates shifted across rows. Only its chi-square values (0.177 and 14.642) are used, and they read consistently.

Every main finding of the paper has a claim, and every claim comes from this paper. Nothing was committed.
