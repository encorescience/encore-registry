I wrote `claims/sollai-2017.yaml`. The quote checker finds all 28 quotes word for word. It still exits non-zero on one item: it cannot find the Table 1 value `1e-08`. The paper prints that value as "P < 1.00e-008" (Results, paragraph 1), and I confirmed it there by reading.

**Text read:** the version of record from Europe PMC (PMC5225483, open-access JATS): main text, figure legends, Table 1 and Methods. The supplementary file is not in the text. It holds Supplementary Fig. 1 (other taste qualities, cited only in the Discussion) and Supplemental Table 1 (an ANOVA showing the three taster groups exist). No claim rests on either, so I went ahead. The paper links no code; the analysis was done in Matlab, Clampfit and STATISTICA, and the data are "available on request".

**Counts:**
- 28 claims, all findings, all with quotes.
- 18 have statistics (35 values), 20 have expected values, 25 have criteria.
- They cover:
  - the group sizes and genotype counts;
  - bitterness rating by genotype (Fig. 1);
  - genotype and haplotype frequencies by taster group (Table 1, including the pairwise tests);
  - papilla density by taster group and genotype (Fig. 2);
  - waveform shape, amplitude range, example derivatives and the controls (Fig. 3);
  - the four correlations (Fig. 4a–d);
  - the four one-way ANOVAs (Fig. 5);
  - the time-course ANOVAs (Fig. 6);
  - two Discussion findings: the rate at 2.5 s is about twice as high, and two PAV alleles give no advantage early on.
- Six of the claims state an absence and are judged on the paper's own Newman-Keuls, repeated-measures ANOVA or Fisher's test.

**Details the paper leaves open (O1–O7 in the file's opening comment):**
- **O1, filter:** band edges, weights and whether it was run forward only are not given. This cannot change the outcome (the delay is 21 ms), so a standard design is used.
- **O2, time zero:** (a) the stimulus application at 15 s into the recording; (b) the detected start of the negative deflection; (c) the fit from (b) and the 2.5–15 s time points from (a). No onset rule is given.
- **O3, amplitude:** the peak within the 15 s of stimulation, measured against (a) the baseline mean or (b) the value at time zero; or (c) the peak over the 45 s after the stimulus.
- **O4, depolarization rate at 2.5, 5, 10 and 15 s:** (a) amplitude divided by time; (b) the change since the previous time point divided by the interval; (c) the derivative of the fit at that time.
- **O5, sphericity correction:** Greenhouse-Geisser or Huynh-Feldt, not said which. From the reported degrees of freedom I read the F values as the group-by-time interaction.
- **O6, bitterness rating:** (a) the rating given during the ETG recording; (b) the 3.2 mM rating from the session-1 test. For Fig. 4 the Discussion supports (a).
- **O7, "Fisher's method" in Genepop:** (a) Genepop's exact differentiation test; (b) Fisher's exact test on the contingency table.

**Gaps a claim needed:**
- The paper does not identify the representative subjects of Fig. 3c. That criterion therefore asks whether any subject in each taster group matches the reported value.
- The archive description lists 39 recordings; the paper analysed 43. The expected values are the paper's.
- The schema has no "≤" relation, so bounds printed as "P ≤ x" are recorded as "<" with the printed form noted in `about`.

Untracked dotfiles and a `scripts/` folder also show in `git status`. I did not create or touch them.
