**Checker result:** `claims/rauscher-2026.yaml: 28 claims, 25 quotes, 11 statistical values, 0 problems`. I got the same result before and after my edits.

I read the paper text and the supplement. I also cloned the code the paper links (NIL-NeuroScience/Neuromodulation, commit d7e38e8). What the file's opening comment says about the code is correct: the window lengths and the NE moving mean, the circular shifts, the NE regression without the lag, the IRF built as `[hrf1, -hrf2]`, and the test functions (fitlme, kstest2, signrank). The kstest2 p for 3 against 3 fully separated values comes out at 0.033, the value Extended Data Fig. 6i prints.

**Changes, by claim:**
- **fig1ef-variant-irf-modest:** The statement said the Variant against Global comparison had "paired Wilcoxon, p < 0.05". The text never says which pairs in Fig. 1f carry the star, so I removed that from the statement. The criterion still uses the test, now labelled as a reading.
- **ext9-ne-regression-removes-divergence:** The criterion used the code's method, which subtracts NE without the fitted lag tB. The Extended Data Fig. 9b legend says the regression uses the "weights and lag", and the paper takes precedence over the code. The lagged version is now the main reading and the code's version a variant.
- **fig2jk-shuffled-ne-reverts:** The 0.26 to 0.41 range used to judge "reverted" is not from the paper. It is now labelled as a choice made in the file, and the criterion notes that the starred pairs in Fig. 2k cannot be read.
- **fig3h-hbt-fc-region-specific:** The criterion requires p < 0.05 for both example pairs, but the text does not say they carry the "+" mark. This is now labelled as a reading.
- **methods-cohorts-sessions:** I added the per-mouse NE session counts from Supplementary Table 2 to the criterion (7, 9, 31, 18, 16, 14, 10, 9, totalling 114).

**Still open (recorded under `checks`):**
- Which pairs carry stars in Fig. 1f, Fig. 2k and Extended Data Figs. 3q and 5o, and which pairs carry "+" in Fig. 3g and 3h, can't be read without the article PDF.
- Several pass thresholds are set by the file, not the paper. They are in ext2k, ext6, ext4, fig1h, ext2c, fig3g and ext7-8. Each criterion says so, and those outcomes rest on them.
- The Methods exclude some runs but give no threshold, and the code excludes none. The NE cohort is 114 sessions in Supplementary Table 2 but 123 in the Fig. 3 and Extended Data Figs. 7 and 9 legends. The file names both readings.

Every main finding has a claim, and none comes from outside this paper.

**Ready:** yes. The `checks` entry is marked `ready: true`. Only the claims file is modified, and nothing was committed.
