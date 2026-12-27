# maffei-2020, Maffei et al. 2020

Eighteen claims reproduced on the dataset, four partially, four not reproduced
and 16 blocked for missing data. Ten outcomes rest on an assumption: nine
time-course claims on t-contrasts in the group ANOVA with its pooled error, on
bin 1 being the first FIR bin and on the sign of each contrast, and
`roi-language-ffa-pits` on small-volume correction at the peak level. Both
verification rounds agreed with all 42 outcomes and nothing was proposed after
the second, so there was no third round. It pins Zenodo record 4575702. The
paper, Maffei et al., "Sensitivity of occipito-temporal cortex, premotor and
Broca's areas to visible speech gestures in a familiar language" (PLoS ONE,
doi:10.1371/journal.pone.0234695), shows silent clips of Italian and Arabic
speakers, played forward or backward, to Italian volunteers with no familiarity
with Arabic, and reports from fMRI in 20 of them where the time course of the
response depends on the language, on the rendering mode (forward or backward)
and on their interaction. The claims were written from the version of record
without its figure images; the supplement is four example clips, and the paper
links no code. The record holds three group-level SPM12 analyses, so the
regional effects and the differences between conditions over time could be
tested, while the 12 behavioural claims, the motion energy of the clips, the
network engaged by all clips against rest (Figure 2), the lack of a preference
for Italian Forward clips in the pars triangularis and the analysis with error
trials could not. All 22 peaks of Table 1 come out at their printed coordinates
and F values and all ten cluster sizes match to the voxel, but the table is
compared with the authors' own group maps, not with an analysis from
participants' data. The left posterior fusiform gyrus is more active for Italian
in bins 1 to 3 and for Arabic in bins 6 to 8, but bin 7 narrowly fails (q =
0.0515), so that claim is partial, as is the early Forward preference of the
right intraparietal sulcus and left FGb, where FGb fails in bin 2 (q = 0.063).
The claims on the pars triangularis and the lingual gyrus are partial because
the responses against rest cannot be read. The precuneus reversal is not
reproduced, as Italian is above Arabic in bins 7 and 8 but not significantly
after FDR (q = 0.071 and 0.152). The interaction in the left PMvi is not
reproduced either (F = 0.87, p = 0.57 at the PMvi peak of Table 1), nor is its
late peak for Italian Forward clips, and `roi-rendering-absent` fails because
the left FFA passes the threshold of 0.0042 at the peak level (p-FWE = 0.0028)
and the TVSA at the cluster level (0.0037). With an approximate t(19) across
participants `fig4-iog-ots-like-fga` and `fig4d-left-ips-trend` would not be
reproduced and `fig5a-pmvs-pmd-late-italian` would be partial. Round 1 found
that these conclusions did not state their dependence on the pooled t, that the
time bins are not independent as the deposited model assumes, and that the
correlations of the lingual gyrus time courses had been set against a statement
of the paper they do not test; in reply the text was corrected and a variant
with dependent bins, not the paper's method, was added, in which the precuneus,
left FGb and right intraparietal clusters lose whole-brain significance and
`roi-rendering-absent` would be reproduced. Round 2 found sentences the outputs
did not support, among them a run time of five minutes in the README and
round 1 responses that described changes the conclusion cells did not have,
which were corrected. The author asked a reader no questions. The author's
session ran from about 12:18 to 12:46 UTC, and the notebook ran in 318 s and
then 228 s, nearly all of it reading from Zenodo, and in 92 s after round 2.
Zenodo returned one 504 error during development, so the loader now retries.

The group analysis of all stimuli against rest, one of the four ANOVAs of the
paper and the source of Figure 2, is not in the record, so no response level
against rest can be read and the time courses of Figures 4 and 5 can be rebuilt
only as differences between conditions (major). The participants' contrast
images (240 per analysis) are missing, and SPM.mat lists them only by their old
paths on the authors' disk, so the group models cannot be fitted again and
tests across participants cannot be repeated (major). The behavioural responses
of the three experiments and the 160 clips are missing too, so Figure 1 and the
motion energy check cannot be tested (major). No file says which condition is
positive in each contrast or gives the first-level weights, and there is no
README; the paper's order of conditions gives all 19 phases it describes their
stated direction (minor). The record holds the same three files (same MD5) as
record 3881470, the one the paper cites, under a separate concept DOI, and
neither record names the other (minor). In the paper, the text cites Table 1
for the PMvi interaction, but the table has no such row, and the statement that
no posterior region shows a main effect of rendering mode does not hold in the
deposited map unless the degrees of freedom are reduced for dependent bins. The
deposited SPM.mat files model unequal variances but no covariance between bins,
while neighbouring bins correlate at 0.19 to 0.25 in the residuals (-0.09
expected if independent). Four questions are put to the paper's authors: whether
the post-hoc t-tests were made across participants or in the group ANOVA, and
whether bin 1 is the first FIR bin; whether the small-volume correction was at
the peak or the cluster level; where and how the PMvi interaction was tested;
and whether the group analyses modelled the correlation between time bins.

The author's points on the protocol: it does not say what to do when one of two
allowed readings cannot be run because data are missing, and the other was run,
marked as assumed and shown with an approximation of the missing one; it does
not say how to judge a claim when part of its criterion cannot be tested, and
the partial outcome was used for `fig4g-ifg-triang-shifted` and
`fig4h-lingual-deactivation`, with the untested part noted; it says the rule for
several readings does not apply to a claim of absence, but these criteria list
two correction levels, which for `roi-rendering-absent` give the same outcome;
it asks each finding cell to load only what it needs, and two reuse data already
in memory to avoid another slow download; and it does not say whether reduced
arrays may be kept on disk during development, and a temporary file was kept
outside the repository.

---

Most of the paper's regional brain effects held up, though only as checked in the authors' own group maps, and its behavioural findings could not be tested because no responses are deposited. Language affected the left fusiform gyrus, right occipito-temporal sulcus, precuneus and left premotor cortex, forward or backward playback affected the intraparietal sulci and PMvi in Broca's area, and the two interacted in the pars triangularis. Their interaction in PMvi did not reproduce, and the table the paper cites for it has no such entry. The fusiform shift from an early Italian to a late Arabic preference held only in part, and the opposite pattern in the precuneus did not reproduce, because late differences missed significance.
