# bierlich-2024, Bierlich et al. 2024

Thirteen claims reproduced on the dataset, one not reproduced and three
blocked, all three for missing data; `wb-no-association-with-produced-ips`,
which the claims file lists as data elsewhere (`data: elsewhere`), is counted
apart and reproduced, tested on the produced IPS that turned out to be in the
companion study's folder of the same OSF project. No outcome rests on an
assumption: the three ratings claims did at first, on fitting all 59
participants of the ratings file, until the paper's deposited fitted model
(`mod_full_IDint.rds`) showed 59 random intercepts. Both verification rounds
agreed with all 18 outcomes, and nothing was proposed after the second, so
there was no third round. It pins the project as modified on
2026-11-05T08:54:19.121750, every file at version 1. The paper, Bierlich,
Scheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank and
Falter-Wagner, "Neural Mechanisms of Social Interaction Perception: Observing
Interpersonal Synchrony Modulates Action Observation Network Activation and
Is Spared in Autism" (Human Brain Mapping, doi:10.1002/hbm.70052), shows 26
autistic and 25 non-autistic adults silent videos of conversing dyads in
fMRI and reports that the interpersonal synchrony (IPS) of the videos
modulates activation in the action observation network without a group
difference, that non-autistic participants show more task activation, that
dyad composition has no effect, and Bayesian models of the naturalness
ratings. The claims were written from the version of record and Data S1,
with the paper's scripts on OSF read for the cluster-forming threshold
(t = 3.1), the contrasts and the masks. The dataset holds the subject-level
copes and masks, not the scans, and FSL randomise and TFCE were
reimplemented in Python; the recomputed group t maps equal all 17 deposited
ones to within 1e-6, and cluster by cluster the corrected p agree with the
deposited maps within 0.008 below p 0.1, each on the same side of 0.05. All
ten Table 2 clusters are found with the reported sizes and peaks, the nine
of Table S7.1 and the five of Table S8.1 likewise, the three ROI clusters
where non-autistic participants have more task activation, and the single
whole-brain right MFG cluster (189 voxels, p 0.043 to 0.049 over the five
seeds, close to the threshold); no group difference in IPS modulation
appears in either analysis, and no reading of the produced-IPS association
gives a cluster. TFCE gives one cluster of 38018 voxels with maximum 6.29,
as Table S4.1 reports. The ratings estimates reproduce on the 59
participants (IPS 0.2585, P 0.767) and not on the 51 of the fMRI analysis.
`dyad-composition-no-effect` is not reproduced: under cluster mass, the test
the Methods and the criterion name, the pooled mixed > non-autistic test has
a 535-voxel cluster at 54, -24, -2 (p 0.010 to 0.012 over five seeds), while
under TFCE, which the paper's dyad scripts use, there is none (p 0.072, as in
the deposited output). Age, IQ, AQ and the structural comparison are blocked.
Round 1 found that the claim's not reproduced outcome follows from the claims
file preferring the Methods to the code, that the corrected p were never
checked against the deposited maps, and that the 59-participant ratings
reading rested on a model file not read; in reply the deposited model was
read and `assumed` removed, check cells compare the corrected p with the
deposited maps, every IPS column runs under the five seeds, and whether to
judge the dyad claim on TFCE went to a reader in `questions/bierlich-2024.yaml`.
Round 2 found sentences the outputs did not support, among them run times,
a mask size and the claim that every t map had been compared, which were
corrected; it also noted that the produced IPS is in the dataset, which went
to a reader as a second question. On the re-run the NUTS ratings fits moved
in the third decimal, within tolerance, as they are not bitwise reproducible
across machines. The final run took 52 min (9, 19, 13 and 11 min for the four
notebooks), with peak memory about 2 GB; early development runs failed on
OSF rate limits (429), fixed with retries, and a typo found after the first
full entry run forced a second.

No demographic, questionnaire or structural per-participant data are
deposited: age, sex, CFT-20-R, MWT-B and AQ, and the regional grey and white
matter values, are absent, so Table 1 and the structural comparison cannot be
tested (minor); the project holds only the group summary tables of the
structural test, and the ADC, deposited in the companion study's folder,
gives the paper's means of 58.92 and 18.00. The Methods say the group
analyses used cluster mass, but the dyad-composition scripts use TFCE, and
the two give different answers for the pooled mixed > non-autistic test. The
ratings file holds 59 participants, the 51 analysed and the 8 the paper
excluded (IDs 7, 23, 25, 26, 28, 29, 35, 40), the ratings script and the
deposited model use all of them, and the paper reports a single sample of 51
without saying so. The whole-brain two-group tests pass randomise a 4D file of
the 51 subject masks, but the deposited outputs cover only the first
subject's (sub-04's) mask, 227942 voxels, restricted to voxels non-zero in any
subject, 225763 voxels; the intersection of all masks has 183902 voxels, and
the results do not change with it. The produced IPS is deposited only in the
companion study's folder (`data-for-analysis.csv`), with no pointer from the
paper's folder and no description of its columns, the meaning of the _h and
_m suffixes given only by comments in `conv_brms.R` (minor). In the paper,
Table S8.1 prints the left IFG pars triangularis peak as 17, 76, 49, its voxel
index on the 2 mm grid, which is -56, 26, 26 in MNI coordinates, and the
Results close "All modulations were present in both hemispheres" though the
superior temporal cluster is in the right hemisphere only. One question is
put to the paper's authors: which produced IPS value (`sync_head_h` or
`sync_head_m`) and which design the association analysis used.

The author's points on the protocol: a notebook cannot be re-run after its
conclusions are written without re-running the whole entry, costly at about
50 minutes, so the analysis was run outside the entry first and the entry run
once against it; the five-seed rule multiplies the cost of permutation tests
by five, so it was applied to every main test and only the claim's seed to
the variants; a `data: elsewhere` claim whose data turn out to be in the
dataset has no defined handling, and the file was listed under `inputs`; the
OSF guide does not mention 429 Too Many Requests; and a claim that leaves the
input variable and design open, with every reading agreeing, was recorded as a
`methods_unavailable` question with no assumption.
