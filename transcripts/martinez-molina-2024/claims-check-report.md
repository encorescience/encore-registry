**The claims file is ready for an attempt (`ready: true`).** All statements, quotes, statistics and expected values agree with the paper, each main finding has a claim, and none comes from elsewhere. The problems were in the criteria.

**Checker:** `39 claims, 39 quotes, 104 statistical values, 5 problems`. The five are p-values the checker can't find in the main text. All are in Supplementary Table 4 as recorded, and adding the supplement's text gives 0 problems.

I also read the supplement, the decoded reply letter, Figures 2, 4 and 5, and the cited code. I opened no data tables.

**Changes to the shared methods comment**
- **Model priors:** I added the missing priors on non-decision time (tau), drift and learning rate. Tau sits at the limit of its prior in the paper's Go-Nogo and TMS fits, so the betas and DIC depend on it.
- **TMSsfg:** this is now defined as active TMS over the SFG, as the code has it.
- **Learning rate for fMRI:** I added the code's floor of 0.015.
- **Figure 5 electrodes:** the reply letter confirms the same ten frontal electrodes as in Figure 4.
- **EEG reference:** this is now named as open, with two readings. FCz is both the recording reference and an analysed electrode.
- **n = 22:** I noted that this conflicts with the Reporting Summary, which says all data were included.

**Changes by claim**
- `msit-theta-below-half`: reading (b) could not be run as written, because its tau prior excludes any reaction time in seconds. It now uses the prior of the other MSIT models.
- `msit-m3q-best-model`: Q = 0.5 is now stated for M2.
- `figs6-msit-replication-behaviour`: the halved-beta reading is excluded, because the replication script reports the full coefficient. `fig2d-msit-model-betas` notes this.
- `fig5a-expectation-theta`: the panel title and legend disagree on electrodes. The legend is followed, and the right-sided electrodes are a variant.
- `fig5b-expectation-pac`: it now says why LAN's own coupling function is not the paper's measure.

**Still open**
- Which two participants are missing from the n = 22 tests.
- The EEG reference, the coupling measure and its filters, and the first-level fMRI settings. Outcomes that depend on these rest on assumptions.
- The 8 mm rule for locating fMRI clusters is the first reader's, not the paper's.
- The paper contradicts itself on the MSIT and TMS betas, the LOOIC of M3(Q), and the coefficient "beta 11a". The criteria name each conflict.

Nothing was committed or pushed.
