# kobayashi-2022, Kobayashi et al. 2022

No claim rests on the dataset alone: all 25 claims also use the warmth and
competence ratings of an independent online sample, taken from the authors' OSF
project (`with_inputs`), and are counted apart, with 19 reproduced, two
partially and four not reproduced; none is blocked. The eight imaging outcomes
rest on assumptions, and two outcomes are marked seed sensitive. The first
verification round agreed with 23 of the 25 outcomes and gave
`fig2b-mentalizing-trait` and `fig2b-frontal-trait` as partially reproduced
where the record had reproduced; the author took both. The second round agreed
with all 25, and nothing was proposed after it, so there was no third round. It
pins version 1.0.0. The paper, Kobayashi, Kable, Hsu and Jenkins, "Neural
representations of others' traits predict social decisions" (PNAS 2022,
doi:10.1073/pnas.2116944119), scans 32 people while they choose between equal
and unequal allocations of money for 20 recipients described by a social group,
and reports that a recipient's warmth goes with fewer unequal choices when the
inequity favours the participant and competence with fewer when it favours the
recipient, that response patterns in the left lateral orbitofrontal cortex (OFC)
and five other regions follow the recipients' traits, and that only those in the
OFC predict individual choices. The claims were written from the version of
record, the SI Appendix and the one posted script, without the figure images and
without opening the OSF data folder. Every claim could be tested, but the
imaging ones only with a substitute pipeline, as the T1 images cannot be read
and SPM12 and FSL could not be installed: gray matter and normalisation come
from the mean EPI registered to a template, and the models and the group test
were written in Python. Of the 17 behavioural claims 16 reproduce. Warmth gives
r = -0.599 in advantageous trials (P = 0.0040, against -0.60 and 0.004) and
competence r = -0.428 in disadvantageous ones (one-tailed P = 0.0395, against
-0.43 and 0.040; 0.059 in two tails). `fig1c-disadv-competence-stronger` is
missed at the threshold with a matching number, P = 0.0508 against 0.049, and
two of five seeds fall below 0.05. In the imaging analysis the reading adopted
for the trait claims of presence, gray matter above 0.1 with the covariance of
the training run, is the one whose maps agree best with the 32 first-level maps
the authors deposited (median r 0.773, against 0.693 in the claims file's main
reading). No cluster is found at the OFC (smallest corrected P 0.123, and 0.443
in the main reading), while the deposited maps give P 0.018 in the same group
test, so the difference arises before the group stage; the record calls this a
failure of the substitute pipeline and not evidence against the paper. The
mentalizing claim is partial because the printed peak of the right
temporoparietal junction lies in a significant cluster (P 0.043) and that of the
left superior temporal sulcus does not (P 0.055); both pass if a significant
voxel within 10 mm is enough. The frontal claim is partial because the right
premotor cortex is missed (P 0.080), though the main reading has all three
regions within 10 mm. `tables1-peaks` is not reproduced, with three of six
clusters found, two T values within tolerance and no cluster size. The absence
of trait signal in the medial prefrontal cortex and hippocampus reproduces. The
link of OFC patterns with choices is not reproduced (corrected P 0.910 against
0.011, and 0.297 at the lowest over the variants), in what the record calls a
weak test: the masks come from the deposited maps, as the raw data gave no OFC
cluster, the region holds a median of 12 native voxels, and the positive mean
rests largely on one participant. That no other region predicts choices
reproduces with weak support, as the pipeline finds no relation to choices
anywhere. Round 1 found an unstated signal mask that could remove OFC voxels, an
adopted reading that was not the claims file's main one and no list of clusters
outside Table S1; in reply SPM12's default mask was used and stated, and timing,
motion and cluster checks were added. Round 2 found that the "weak tendency"
stated for the OFC and choices was not supported and that the frontal claim also
depends on the group mask. In reply the author ran the template's gray matter as
the mask, with which both mentalizing regions pass under all five seeds, which
would be a reproduction; the outcome was kept as partial, and no verifier has
reviewed that result. Two questions went to a reader in
`questions/kobayashi-2022.yaml`, on the code's rule for repeated pairs and on
the deposited maps as masks. The behavioural notebook ran in 67 s and the
imaging one in 54.7 min at first, and in 55 s and 56 min at the end, against a
60-minute limit. The registration first ignored its seed, so development runs
differed until this was fixed.

None of the 32 T1-weighted images that snapshot 1.0.0 lists can be read: each
address answers 404, with or without its version id, while all 64 BOLD runs
answer, so the paper's segmentation and normalisation cannot be done from this
snapshot (major). In sub-BQEOSS, sub-CTOBJA, sub-INTQZE and sub-UYWGQY, 35 to 39
of the 160 recipient and payoff pairs were shown twice and as many never (149 of
5,120 over the dataset), where the Methods say each recipient is seen once with
each payoff (minor, lowered from major after round 2). Keeping one choice per
pair, as the paper's code does, matches the 22 printed correlations within
0.005; counting every trial gives values up to 0.049 from them and would make
`figs2b-disadv-competence-by-payoff` partial. The Methods say the equal
allocation was always on the left, while `task-DG_events.json` and the authors'
own choice logs have it on the right in every trial; the error is likely in the
Methods. In the paper's code, `choicecorr_permutation.m` counts permuted
correlations at or above the observed one, which for the negative correlations
of Figure 1C gives about 1 minus the printed P. In the OSF deposit, the averages
called those of the scanned participants are over all 38 people rated, not the
32 analysed, which changes the correlations with the independent sample in the
third decimal only. The deposited first-level maps give the six regions of Table
S1 and five of six T values in the group test used here, but none of the cluster
sizes within 10% (right temporoparietal junction 100 voxels against 518, right
premotor cortex 138 against 36); part of the difference may come from the group
mask or the cluster definition, as FSL randomise itself was not run. The paper
excluded people who moved more than 2 mm or 2.5 degrees, and by the realignment
used here three of the 32 exceed 2 mm (2.73, 2.06 and 2.21), which may be a
difference of measure; without them the adopted reading finds the same regions.
No code for the imaging analyses is deposited. The questions put to the paper's
authors are how gray matter and the group mask were defined and whether voxels
with low signal were left out; what the target and weight of the covariance
shrinkage were, and whether the residuals came from the training run or both
runs; which strings were counted for the character control and with what
distance; how missing responses, and a participant with the same choices for
every recipient, were handled in the choice analysis; which T Table S1 gives and
why its sizes differ from those of the deposited maps; and which atlas bounds
the medial prefrontal cortex and the hippocampus.

The author's points on the protocol: it does not say whether to substitute or
block when a file the method needs cannot be read, and the mean EPI was
substituted with the deviation recorded; the task says to open each file at its
first address, which fails for the T1 images, and no other copies were looked
for; the criterion of `fig3b-ofc-predicts-choice` allows no mask without an OFC
cluster found here, though the authors' maps are public, and they were used as a
stated assumption; some claims define only "reproduced", which leaves no middle
outcome for a P value that straddles 0.05, and the claim's own seed was followed
and the outcome marked seed sensitive; the five-seed rule covers the test's own
random draws and not randomness in preprocessing, so the registration seed was
fixed and the variation described; the Figure 2B criteria list two readings of
location without saying which decides, and the 10 mm one was used at first;
`datasets` has no place for the authors' OSF project, which was listed under
`inputs`; `measured` needs a number even when a cluster is missing, and the
largest T within 10 mm and a size of 0 were given at first; and any edit to a
conclusion forces a full rerun, which did not fit in the time left.
