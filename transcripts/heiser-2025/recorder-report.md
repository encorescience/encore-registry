# heiser-2025, Heiser et al. 2025, second attempt

Seven claims reproduced, nine partially, one not reproduced and 28 blocked,
all 28 for missing data. Five outcomes rest on an assumption, the claims
header's reading (b) of the Tukey family (groups within each phase, and for
phases within a group Tukey-Kramer on the RM ANOVA's within-subject error):
`figs2-no-licking-speed-change`, `fig3de-decoder-early-loss`,
`fig3de-decoder-recovery-late`, `figs5b-noncoding-synchronous-pairs` and
`fig5e-spatial-synchrony-decline`. The first verification round agreed with 43
of the 45 outcomes; it gave `fig5d-synchronous-place-cell-pairs` as partially
reproduced (weak) where the record had not reproduced, which the author kept
and the verifier accepted in round 2, and held that `figs8-no-sex-difference`
was partly testable where the record had blocked it, which the author took.
The second round agreed with all 45, and nothing was proposed after it, so
there was no third round. The attempt was made blind to the first
(heiser-2025-01), an author run marked as failed whose record has no
verification rounds. It pins version 0.240829.1458, the version the paper
cites and the only published one. The paper, Heiser, Kiessler, Roggenbach,
Ibanez, Wieckhorst, Helmchen, Gjorgjieva and Wahl, "Brain-wide microstrokes
affect the stability of memory circuits in the hippocampus" (Nature
Communications), images CA1 in mice running a 4 m virtual corridor with four
reward zones before and after microsphere injection or sham surgery, and
reports that microstrokes impair task performance, with four mice that do not
recover and five that do, that they reduce stable place cells and cause place
cell turnover, that the loss of within-session and cross-session decoding and
of stable network structure tracks the outcome, and that highly synchronous
place cells of recovered mice gather close to reward zones. The claims were
written from the version of record and its supplement, with details the
Methods leave open taken from the paper's code (Wahl-lab/Heiser_BrainwideMicrostrokes
at commit 2bc9f98), which is the attempt's only outside input. The behaviour
claims reproduce: 88.8% of licks fall in the reward zones, the group by time
interaction is F(22, 183) = 6.16 (paper F(22, 180) = 5.38), and running speed
and licks do not differ between groups after surgery. The outcome groups match
Table S2 except mouse 108, injected and Sham in Table S2, which has a late-only
deficit (77.5% early, 69.7% late) that the Methods' rule assigns to no group.
Place cell ratio and within-session stability correlate with performance early
after stroke (r = 0.71 and 0.82), but the firing rate part was not tested, as
the dataset holds no CASCADE output and CASCADE was not run. The decoder is
above chance in five of six healthy tests (Recovery accuracy p = 0.089 after
Bonferroni), and the early loss and the Recovery rise hold under reading (b)
with values partly outside tolerance. `fig5d-synchronous-place-cell-pairs` is
not reproduced with the Methods' place cells (p = 0.29 and 0.15) and is
reproduced in full with the code's place cell parameters, a variant;
`fig5g-sham-reward-zones` reproduces under reading (c) of "close" and
`fig5g-recovery-close-fields` holds in part only under reading (a), so no
single reading supports both. The 28 blocked claims are 18 on cells matched
across sessions (stable place cells, transitions, the cross-session decoder,
population vector correlations, network similarity), eight on histology and
two on sensorimotor tests; `figs8-no-sex-difference` was tested on VR
performance alone (sex effect p = 0.57). The reconciliation traced the two
outcomes that differ from the earlier attempt: `fig3a-outcome-groups`, reproduced there,
to an error in the earlier rule, which called mouse 108 Sham without testing the
late phase (high confidence), and `figs8-no-sex-difference`, blocked there, to
labelling (medium confidence). Round 1 found that two sessions had been
dropped on network errors and reported as missing from the dataset, that the
widened Methods zones gave a sensitivity chance of 53.0% against the paper's
43.75%, that reading (b) used paired t-tests in place of Tukey-Kramer, that
artefact ROIs and the held-out trial entered the decoder, and that figs8 was
partly testable; in reply failed sessions are retried, sensitivity uses the
code's 35 of 80 reward-zone bins (chance 44.4%), Tukey-Kramer on the RM error
moved `fig5e-spatial-synchrony-decline` from partially reproduced to
reproduced, runs without the artefact ROIs and with cells ranked on training
trials changed no outcome, and a question on the claims header's zones went
to a reader in `questions/heiser-2025.yaml`. Round 2 found sentences the
outputs did not support, among them a p bound of 0.27 for 0.265 and that the
artefact ROIs left p-values unchanged, which were corrected, and noted that
the RM-error test has no GG correction and gives p-values far smaller than the
paired tests' and the paper's (0.0013 against 0.071 and 0.026 for fig5e). The
notebook ran in 36 minutes at first, 29 of them streaming all 295 sessions
with 4 processes, 40 minutes after round 1 and about 45 after round 2. A first
full processing run of about 28 minutes was lost to an empty-bin indexing bug,
and the author finished three minutes past the cutoff. The reconciliation
found the earlier entry missing from `earlier-entry/` and recovered it from a
separate clone.

The files hold no matches of cells across sessions, no CASCADE spike
probabilities, no raw or red-channel imaging (the TwoPhotonSeries is an empty
external link, and the only reference images are the GCaMP mean and local
correlation images), no histology and no sensorimotor tests, though the paper
says raw and processed data are on DANDI; the analysis/ group is empty in all
295 files, and 28 of the 45 claims cannot be tested and two more only in part
(major). In 18 sessions (mouse 63 days 1 to 12, mouse 89 days -13 to -6 except
-11, mouse 95 days -13 to -6) the position runs from 0 to 1.70 m in place of 0
to 4 m, with nothing in the files saying so, and the attempt rescales them by
4/1.7 (major). The reward zones in the files are 33.3 cm wide, as in the code,
where the Methods say 40 cm. Table S2 lists one session more than the dataset
holds for 9 mice, in each the last one; the session of mouse 115 on 2022-08-21
has NaN for every timestamp; 21 ROIs in four sessions of mice 41 and 85 have
dF/F from about -548000 to 157000, which changes no conclusion; mouse 121 is in
the dataset but not in the paper, and no file gives a mouse's outcome group;
and the trials table's si_perf cannot be recomputed from the licks with the
Methods' formula (Pearson r 0.44 to 0.72). All 13 findings of the earlier
attempt are still present. In the paper, mouse 108's grouping fits no group of
the Methods' rule, and the code's place cell classifier smooths with a boxcar
of six bins in place of a Gaussian of 5 cm and compares summed transient dF/F
in criterion 3. Five questions are put to the paper's authors: which
comparisons form the Tukey family, which Bonferroni family the decoder tests
use and which Recovery mouse was excluded from Figure 3D to F, whether Figure
5 uses the Methods' or the code's place cells, how close to a reward zone is
defined, and which running velocity Figure S2D shows.

The author's points on the protocol: it has no rule for claims that can be
tested only in part, and the criterion's partial clause was used for fig1g
while figs8 was first blocked; for outcomes no criterion clause covers
(figs5b, fig3d) the protocol's general definition of partially reproduced was
used; the rule on stated chance levels covers selections only, and the
decoder's differing chance was reported without blocking; and seed
sensitivity was checked on six sessions under five seeds, as a full rerun
would take about two hours.

---

The paper's behavioural findings held up: mice lose task performance after microstrokes and split into four that do not recover and five that do, though one sham mouse fits no group under the paper's rule. Its central findings on place cell stability, turnover and network structure could not be tested, as they need cells matched across sessions, which the dataset lacks. The loss of position decoding after stroke and its return in recovered mice held in part, under one reading of the post-hoc test. Fewer synchronous place cell pairs in non-recovering mice did not reproduce with the Methods' place cells, but did with the code's. Histology and sensorimotor data are not deposited, so those claims could not be tested.
