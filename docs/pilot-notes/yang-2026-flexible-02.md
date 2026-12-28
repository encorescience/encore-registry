# yang-2026-flexible, Yang et al. 2026, second attempt

Eight claims reproduced on the dataset alone; the 21 claims that also use the
paper's metadata join from its code and the NeMO Patch-seq count matrix
(`with_inputs`) are counted apart, with 17 reproduced, three partially and one
blocked, and the link claim `join-link`, which checks the files against the
paper's join, is counted apart too and reproduced. `wgcna-mobility-within-type`
is blocked as `not_runnable`, as it needs WGCNA 1.74 in R, which the locked
environment does not hold; its two cell counts that need no WGCNA (3,984 and
3,980 against 3,906 and 3,902) are within tolerance. 28 outcomes rest on an
assumption, chiefly that long-square sweeps stopped during the stimulus are left
out, reading the Methods' "only sweeps with a usable stimulus window contributed
features"; under the code's literal filter the long-pulse space would hold at
most 3,746 cells and `table1-phenotype-spaces` would be partial. The first
verification round agreed with 29 of the 30 outcomes and gave
`fig4-alternative-panels` as reproduced where the record had partially
reproduced; the author took it, and on the round's point about the random split
moved `split-half-reliability` to reproduced, marked seed-sensitive, as the
criterion's seed 0 gives the paper's 3,598 split cells exactly where the claim's
seed gives 3,256. The second round agreed with all 30, the author proposed
`join-link` to reproduced, and a third round reviewed that one claim and agreed.
It pins version 0.210913.1639, which the paper cites and which is the only
published version. The paper, Yang, "Flexible Cellular Phenotypes Retain a
Shared Type-Level Organization across Response Regimes" (eNeuro 13(11),
ENEURO.0275-26.2026), reuses the Allen Institute Patch-seq recordings of mouse
visual cortex GABAergic interneurons, builds a separate phenotype space from the
IPFX features of long-pulse, ramp and brief-pulse responses, and reports that
cell-level distances and neighborhoods are only partly conserved across the
regimes, that t-type anchors the phenotype more than Cre line does, that
type-level distance maps are shared across regimes, and that transcriptomic
distance tracks the shared map much more strongly than the regime-selective
differences. The attempt was made blind to yang-2026-flexible-01; the
reconciliation finds that the six transcriptomic claims that attempt left
blocked, when the NeMO server did not answer, were tested here on the same
public count matrix, five reproduced and `fig4ab-rna-tracks-shared-map`
partially, and that six of its seven findings are still present, the seventh
being a check that passed. The cell-level claims reproduce, with distance
correlations 0.439, 0.385 and 0.349, and so do the type-level ones, with 57
shared t-types and concordance 0.670, 0.609 and 0.446; long-pulse k80 is 10
against 11, within tolerance. Partial are the size of the t-type alignment A_t
(0.0338, 0.0228 and 0.0130 against 0.021, 0.025 and 0.021) and of the same after
removing each Cre line's mean (0.0028, 0.0063 and 0.0069 against 0.011, 0.010
and 0.004), each above every label shuffle, with a spread over the five seeds
wider than the tolerances, and the rank-range correlation of Figure 4 (0.095
against 0.083), while the mean-S correlation is 0.506. Round 1 found that a
helper error dropped three files, that the literal sweep filter had not been
run, that the 83 extra long-pulse cells were unexplained, that A_t depends on
pair sampling and tie order, and that a variant of `ttype-beyond-cre` was the
same data; in reply the helper was fixed, the literal filter was run on 680
sampled cells and failed in all of them, a stable-sort variant was added and the
variant was removed. Round 2 found that `cohort-label-join` rested on the sweep
assumption without saying so, and sentences in the README and a finding that
the outputs did not support, which were corrected; in reply the 83 cells were
explained (82 have coarse long squares, on which IPFX's default call fails), and
`join-link` reproduces on that call, while the other claims keep the -100 pA
space with the 82 extra cells (1.9%) and only three were checked without them.
The notebook extracts features from the 142 GB dataset in one run of about 50
minutes at first; the first revision's clean run took 3,610 s and failed the
60-minute check before it was trimmed, the second revision's run needed longer
limits, and the final runs took 62 minutes (3,716 s and 3,727 s) and failed the
60-minute limit of the author's own run.

One recording is deposited twice under two subjects (critical):
sub-673135474_ses-680563483 (Vip-IRES-Cre/wt;Ai14) and
sub-673135516_ses-680897463 (Ndnf-IRES2-dgCre/wt;Slc32a1-IRES2-FlpO/wt;Ai65)
have the same session start time and all 24 acquisition series byte-identical,
so at most one of the two subject, session and genotype labels is right, and the
paper's join holds both; the attempt left the second file out. In 1,958 of the
4,427 cells with long-square features (1,960 of the 4,431 files read) at least
one long-square sweep, 8,853 in all and mostly of the rheobase search, was
stopped during the stimulus; nothing in the files marks these sweeps, and with
the paper's sweep test IPFX 2.2.0's long-square analysis failed in all 680 such
cells tried, so up to 44% of the long-pulse cells are lost (major). The four
files of subject 636828314 list two response series for sweep 1, and neither
IPFX's reader nor the attempt's can open them; the paper's join leaves them out,
as it does sub-650125704_ses-653191386, which has no long-square, ramp or
short-square sweeps (minor). The files hold no transcriptomic label or sample
identifier, so t-types, subclasses and RNA sample ids come only from the Allen
metadata joined by file name or session, while the Cre line can be read from the
subject genotype (minor). On the paper's side, its long-pulse cohort leaves out
without saying so the 83 cells with coarse long squares (C1LSCOARSE), on which
IPFX's long-square analysis called as extract_data_set_features calls it fails,
as the sweep table has no stimulus amplitude, while its split-half script gives
them a minimum of -100 pA, so its 3,598 split cells can include about 80 cells
not in the space they are compared with. The script that ran IPFX on all cells
is not in the paper's code, nor the one that wrote
`q3b_primary_null_1000.csv`. The code ranks the binary t-type mismatch with ties
in an arbitrary order, and its q2_anchor.py, run unchanged with seed 0 on the
paper's own published PCA scores, gives A_t 0.0370, 0.0316 and 0.0106 against
the printed 0.0214, 0.0250 and 0.0213, while A_t minus the null mean is within
0.0005 of the printed difference. The split-half random fallback makes a fresh
seed-0 generator for each cell, so the seed decides the pool, which the paper
does not say. Four questions are put to the paper's author: which sweeps the
usable stimulus window excluded, what extract_ok = 1 requires, which IPFX
version was used, as long-pulse k80 is 10 here also on the join's 4,343
long-pulse cells, and whether the long-square analysis was called with no
subthreshold minimum.

The author's points on the protocol: the feature extraction of the 142 GB
dataset takes about 47 minutes and results cannot pass between notebooks without
local files, so a faster file reader was written and a single notebook kept
near the time limit; `entry_hash` includes the README, so any README change
forces a full re-run; the reproduced condition of `fig4-alternative-panels`
leaves out some expected values, and the partial clause was applied until round
1; `fig4ab-rna-tracks-shared-map` has no partial clause, and partially
reproduced was chosen; the protocol gives no method for finding recordings
deposited twice among 4,435 single-cell files, and blobs, sessions and feature
vectors were compared; and nothing says how to rate sweeps stopped early, which
is normal acquisition but undocumented and breaks the standard tool, rated
major.
