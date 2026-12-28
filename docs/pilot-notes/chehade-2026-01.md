# chehade-2026, Chehade et al. 2026

Seventeen claims reproduced on the dataset, three partially, six not
reproduced and four blocked, all four for missing data; the two claims on the
paper's TH and histology images on Zenodo (`data: elsewhere`),
`supp1i-striatal-th-loss` and `supp1df-lens-position-matched`, are counted
apart and both blocked as `not_runnable`, as the TH rectangles must be placed
by eye and the lens coordinates need interactive atlas registration (QuickNII,
VisuAlign). Ten outcomes rest on an assumption, most on which SD the event
threshold uses, and `fig6-seven-functional-clusters` is seed sensitive. The
first verification round agreed with 30 of the 32 outcomes and gave
`fig6-seven-functional-clusters` and `fig7a-accuracy-no-group-difference` as
partially reproduced where the record had reproduced; the author kept both.
The second round agreed with 30 and held that
`fig7a-reach-decoding-accurate` should be not reproduced and
`fig2n-nonreach-event-frequency` partially reproduced; the author proposed
three changes, and a third round reviewed them and agreed with all three. It
pins version 0.261028.2212, the only published version. The paper, Chehade,
Berezhnoi, Somavarapu, Wang, Jiang, Chen, Risk, Wichmann and Chu, "Emergence of
Task-Related Motor Cortical Dysfunction in Mice with Progressive Parkinsonism"
(bioRxiv, doi:10.64898/2026.05.29.728524), images caudal forelimb M1 with a
one-photon microscope in MitoPark mice and littermate controls doing a
single-pellet reaching task at 14, 16, 18 and 20 weeks, with corticospinal
(CSp) or intratelencephalic (IT) neurons labelled retrogradely, and reports
that reaching declines from 16 weeks, that Ca2+ event frequency falls, in
reach epochs most in CSp neurons, that fewer neurons are modulated by grasp
onset, that seven functional clusters shift in proportion, and that a
logistic regression decodes reaches equally well in both groups but needs
more principal components in MitoPark mice. The claims were written from
bioRxiv version 1 as PubMed Central serves it, without the figures, and from
the code and Source Data of the paper's Zenodo deposit; the event detection,
denoising and peri-event classification ran on the Inscopix IDEAS platform
with no code in the deposit. The DANDI files hold only videos, so every claim
was tested on the CNMF-E traces, cell lists and reach times of Zenodo records
20213678 and 24798336, each trace file linked to a DANDI file by subject, age
and frame count. RUSBoost decodes reaches above shuffled data in all 8 group
and age contrasts, though MitoPark F1 is 0.20 to 0.31 against the paper's 0.38
to 0.45, and reach epochs shorten in MitoPark mice. Event detection was run
without the IDEAS denoising, and its control frequency at 14 weeks is 3.51
(noise SD) or 1.52 events/min (trace SD) against the paper's 2.22; the
non-reach reduction is partial only through the additive model's means (about
10% at every age), and no reading matches the reach-epoch reductions or the
CSp decline of 22, 45 and 88%, while the claims of no change reproduce. With
the peri-event statistic of the public IDEAS source, control cells are 57.1 to
64.2% non-modulated and MitoPark cells 77.5 to 87.0%, and the CSp,
up-modulation magnitude and cluster overlap claims reproduce, but the
variability claims of Figure 4G and 4H do not, and down-modulation magnitude
differs at three of four ages.
The silhouette peaks at K = 7 under the claim's seed (0.359 against 0.358 at
K = 5) and at K = 5 under three of the other four; at 20 weeks the same four
clusters as the paper's differ, but no pair of ages differs within either
group. The decoder reaches group means of 0.820 to 0.903 against the Source
Data's 0.75 to 0.83 with no group difference, and MitoPark mice need a share of
PCs 14.7 percentage points larger; the cluster weights of Figure 7C diverge only under
raw weights or pointwise bands, and the weight variability of Supp. Fig. 6A
differs at 16 and 18 weeks (BH p 0.031), as the Source Data's adjusted p =
0.002 at 18 weeks also shows, against the legend. Figure 1 is blocked as no
deposit holds every reach with its outcome, and Figure 5 as no cross-session
registration of cells is deposited. R was not available, so the mixed models
use Satterthwaite df in place of Kenward-Roger and the qgam and mgcv models
of Supp. Fig. 3 and Figure 7C were replaced by stated substitutes, which after
round 1 moved those two claims from blocked to reproduced and not reproduced.
Round 1 also found that the peri-event reading was called main without basis,
that percentages from model means were not computed, that the mixed models
fell back silently to simpler fits and that the noise SD was underestimated;
in reply the IDEAS source was followed, model means added, the fallbacks
removed and CaImAn's GetSn used. Round 2 found logistic-regression numbers
that differed from those the verifier's run printed; the cause was a Firth fit
that never converged, so results moved with floating-point rounding, and with
step halving 799 of 800 folds converge, which led to the three proposed
changes. The author's session took about 3 h 15 min (20:57 to about 00:13
UTC), and the notebook ran in 24 min at first, mostly streaming 2.3 GB from
Zenodo, with peak memory 2.6 GB, and 1763 s at the end. One subset test hit a
50-minute timeout, so RUSBoost and the logistic regression ran under the
claim's seed only, and imblearn's RUSBoost aborts on shuffled data, so it was
reimplemented.

Each DANDI file holds only the raw OnePhotonSeries (18,084 to 28,888 frames)
and subject metadata, with no ROIs, cell traces, red-channel cell labels,
reach times or behaviour, so no claim can be tested from the dataset alone
(major); the paper's derived data are on Zenodo (records 20213678 and
24798336), which the dandiset links only through record 23734033, with the URL
http://10.5281/zenodo.23734033, which has no doi.org host. Four session_id
values disagree with the subject metadata: the ncb2696 file at P16W is named
"25w_ncb2647-20250404-111511", the ncb2691 file at P14W "15w_ncb2991", and
other 14-week files 15w and 12w, while subject and age are right (minor). The
deposited traces are in units of noise SD (median 0.99 in every cohort, group
and year), not dF/F. Two findings concern the paper's Zenodo deposit and carry
no severity, as it is an input and not the dataset; the verifier would rate
them critical and major. In record 20213678, the version the Key Resource
Table cites, 50 of the 96 reach-time files (49 IT sessions and 20w_ncb2769) are
byte-identical copies of one list of 10 times, which records 23734033 and
24798336 replace. Those later files hold, in all 46 sessions that can be
compared, exactly the reaches more than about 1 s after the previous one, less
one, where the Methods define isolated reaches by a 2-s gap (3 of 46 sessions
match that rule); no version holds every reach with its outcome, and three
sessions with reaches in the Source Data have no reach file but the
placeholder, 16w ncb1898 (144 reaches, listed as not recorded in the mouse
table), 18w ncb1898 (294) and 18w ncb1903 (140). In the paper's Source Data,
the Figure 7B summary rows put controls above MitoPark, the reverse of the
text, and Supp. Fig. 3 and 6A show results significant at p < 0.05 where the
text says there are none. Two questions are put to the paper's authors: which
SD the event threshold uses and with which MAD cut-off outliers were removed,
and from which periods the non-reach segments of the logistic regression were
drawn; a third finding asks that the paper state its peri-event statistic or
cite the IDEAS source, and the paper should be listed on its Zenodo deposit.

The author's points on the protocol: nearly all the testable data are in the
authors' Zenodo deposit, which the protocol puts under `inputs` only, so its
problems have no dataset page and were filed about the paper; the paper cites
two Zenodo versions and neither is usable alone; the five-seed rule did not
fit the time limit for RUSBoost and the logistic regression; the registry has
no route for R-only statistics (Kenward-Roger df, qgam, mgcv); editing the
entry's README changes its hash and forces a full re-run of the notebook; and
the meaning of "lowest age" in the expected values of
`fig4d-fewer-modulated-pyramidal` is unclear, so the lowest and highest control
proportions were recorded.
