I've written `claims/tuna-2026.yaml` with 24 claims. The quote checker passes: 24 claims, 24 quotes, 33 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record (Brain Stimulation 19 (2026) 102984), from a PDF a person supplied. That covers the main text, Methods, Results, Discussion and the legends of Figs 1 to 5. I opened PDF page 3 only to read how Fig. 1D groups trials into blocks.

**Code read:** github.com/marenlab/RE-OptoStim_dHPC-mPFC_Coupling at commit 4f91e46c. It covers the LFP preprocessing, Welch spectra, PLV and the two shuffled-null scripts. It has no behavioural analysis, no grooming-scoring software, no ART, Mann-Whitney or Wilcoxon tests, and not the `shuffle_esc` function both null scripts call.

**Missing from the paper:** the supplement is not under `paper/`. That is Figs S1 to S5, Tables S1 to S3, and the Source Data Tables the Results cite for the null-distribution tests. I still wrote claims, following the precedent in `claims/bressan-2026.yaml`: the main results and their statistics are in the main text. Four claims rest on the supplement and are taken from the Results sentences alone, so their numbers and tests are unknown:
- the three grooming claims (Tables S1 to S3)
- the claim that synchrony lasted the whole 20-s stimulation (Figs S4 and S5)

The per-animal z values against the nulls were also not seen.

**Counts:**
- 24 claims, all with quotes, none inferred.
- 15 have statistics.
- All 24 have criteria.
- 2 have expected values: Rosenthal's r = 0.8165, tolerance 0.08. With 4 rats per group that amounts to the two groups not overlapping at all.
- 11 claims are behavioural (Fig. 1 and grooming) and 13 are LFP claims.

**Details the paper leaves open, and the readings named:**
- **Freezing window per trial:** (a) the 10-s CS, (b) the CS plus the following interval, (c) in extinction, the 20-s light period. How ChR2-NoExt rats, which heard no CSs, are scored is also not said; I read it as the matching time windows.
- **Recording channel:** the paper says "a single channel" per region. Readings: (a) the code's rows 1, 3 and 15, whose mapping to the dataset's channel numbers is unknown; (b) every channel in the region, one at a time.
- **Artifact exclusion:** no rule is given. Readings: (a) keep all trials, (b) the trial exclusions hard-coded in the code, where the animal can be identified.
- **"Laser on" in extinction:** the code's 10-s CS window, with the full 20-s light period as a variant. The baseline, laser-on and laser-off windows themselves come from the code.
- **PLV:** (a) the Methods' 250-ms windows, (b) the code's PLV over each whole segment.
- **ART ANOVA:** the unit of observation and the model are not given, and the error df (62, and 28 for PL-dHPC) can't be derived from the paper. Readings: (a) per-block values with fixed factors, (b) the same with animal as a repeated factor, (c) one value per animal and phase.
- **Power null distribution:** the Methods and code disagree on the shuffle (200 against 1000 segments) and the Welch overlap (90% against 50%). The Methods come first and the code's settings are the variant. The shuffle itself is read as a random permutation of segments. The group decision is (a) the group-median z or (b) every animal's z. For extinction, the Fig. 3 insets show (i) the first block or (ii) each of the nine blocks.
- **PLV null distribution:** the shuffle is (a) a circular shift or (b) a permutation of 200 segments. The code shuffles the same region for both pairs, which looks like a slip; each pair's own mPFC phase is shuffled instead.
- **Grooming:** "early" and "later" trials are read as the first and last five, with trials 1 to 10 as a second reading for "early". "Similar" and "no longer showed" have no threshold in the paper. I named readings and said that the yardstick for "similar" is not from the paper.
- **Synchrony over the 20 s:** "sustained" is (a) above the animal's pre-stimulation PLV or (b) above its laser-off PLV.

**Other details the author needs:**
- From the code: the baseline recording session also held five 4-Hz stimulations, in a counterbalanced order listed per rat. The paper doesn't mention them; only the 8-Hz trials are analysed.
- The Methods give a 1-s shock and Fig. 1B gives 2 s.
- The dataset's description lists only the 8 recorded rats. The behaviour claims use 31 rats, and whether the dataset holds their freezing data is for the author to find.

`git status` also shows untracked files I didn't create (`.bashrc`, `.idea`, `scripts` and others). I left them alone.
