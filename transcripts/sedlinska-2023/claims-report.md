I wrote `claims/sedlinska-2023.yaml`. The quote checker reports 17 claims, 16 quotes, 93 statistical values and 0 problems.

**Text read:** the version of record from Europe PMC (PMC10203223, open-access JATS, flattened to text). Its supplement, Data_Sheet_1.docx, is flattened into the same file: Supplementary Tables 1 to 5, plus Supplementary Figure 1 as a caption only. There was no PDF.

**Code:** the paper links no code repository. Its only link is osf.io/73huk, which is the dataset itself, so I did not open it. While I was looking up the dataset's archive metadata, a few of its file names showed up (EEG `.edf`/`.easy` raw files); I looked at nothing else. If there is an analysis script in OSF:73huk, it may settle the open details below, and the author should follow it.

**Claims:** 17 in total. 16 have quotes; the one without (other accuracy effects, read from Supplementary Table 3) is marked `inferred`. 16 have statistics and all 17 have criteria. Five are claims of absence and are judged on the paper's own test: blinding, PPI before and after stimulation, accuracy without transfer, the EEG null, and the theta terms in the mixed model.

**Details the paper leaves open, with the readings named:**
- **Sphericity correction:** Greenhouse-Geisser, Huynh-Feldt, or none. The supplement prints fractional df where the text prints whole ones.
- **Cohen's d for block against block:** standardised by the pooled SD of the two blocks, or by the SD of the differences.
- **PPI ANOVA design:** Block × Index × Stimulation (as in Supplementary Table 1), or a two-factor ANOVA on PPI itself.
- **Blinding chi-square:** with or without Yates correction. The printed counts give 3.47 without it.
- **Ratings sample:** df 54 implies 56 participants, and the paper does not say who is missing.
- **Per-card accuracy d values:** averaged over all three blocks, over blocks 1 and 3 only, or pooled over trials.
- **EEG:** baseline correction as decibel, percent or subtraction. Filtering, epochs, artifact rejection and which trials are kept are not given. The theta d is read as block 3 incongruent trials, or block 3 pooled over congruency.
- **RL model:**
  - the Pavlovian term in the Go weight only, or in both weights;
  - the reward with or without the go-cost;
  - Stimulation coded 0/1 or ±0.5;
  - whether beta multiplies or divides the weights;
  - initial values, priors and parameter transforms (which also fix the scale the MC values are on).
- **π–theta mixed model:** π as posterior mean or median; theta averaged over congruency or from incongruent trials only; effect or treatment coding.

**Missing from the paper:**
- The RL model's display equations were dropped in the flattened text and there is no PDF to check them against. The model criteria are built from the Methods' verbal description, and the gaps are named above.
- The perceived-control block 3 effect is printed as d = −0.933, 95% CI [−1.240, 0.652]. I treated it as a misprint and did not use it as an expected value.
- In Supplementary Table 2, the Index × Stimulation row (F = 0.011, p = 0.170) is internally inconsistent, so I did not use it.
- The text prints the accuracy three-way interaction with df 1.72,110; the table gives 1.72,94.47, and I took the table's.
