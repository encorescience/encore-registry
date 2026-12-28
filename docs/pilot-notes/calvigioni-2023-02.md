# calvigioni-2023, Calvigioni et al. 2023, second attempt

Ten claims reproduced, three partially, three not reproduced and 15 blocked,
all 15 for missing data; `fig2d-markers`, on the Patch-seq data in BioStudies
S-BSST1069, is counted apart and is partially reproduced on an assumption, and
the link claim `code-outputs-link`, which the counts leave out, is not
reproduced. Four of the counted outcomes rest on an assumption
(`fig4e-opto-modulation-genotypes`, `ed7bd-latency-similar`,
`fig4g-tuned-unit-counts` and `fig4jl-pl-esr1`), and
`fig4e-opto-modulation-genotypes` is seed-sensitive. The first verification
round agreed with 32 of the 33 outcomes and gave
`fig4e-opto-modulation-genotypes` as partially reproduced where the record had
reproduced; the author kept reproduced, marked seed-sensitive. The second round
agreed with all 33, with a reservation that fig4e had been run under the seed of
`fig4g-opto-tuning-score`, not its own; in reply the author ran it under its own
seed and proposed partially reproduced, and, after checking the paper's code,
proposed `fig4h-opto-clusters` as reproduced. A third round reviewed those two
claims and agreed with both. It pins version 0.261121.1750; its 25 processed
files are the same assets as in 0.230417.1502, the version the paper cites, and
the newer version only adds raw AP-band files. The paper, Calvigioni, Fuzik, Le
Merre et al., "Esr1+ hypothalamic-habenula neurons shape aversive states"
(Nature Neuroscience 26, 1245-1255), classifies lateral hypothalamic neurons
projecting to the lateral habenula (LHA-LHb) into six types by patch-clamp,
Patch-seq and anatomy, tests their roles in aversive behavior and stress, and
records the left mPFC with Neuropixels in 25 head-fixed mice (Esr1-cre,
Vglut2-cre, Npy-cre and C57BL/6J controls) during blocks of tones, tones paired
with LHA-LHb light stimulation, and air puffs; the dataset holds only these
recordings (Fig. 4 and Extended Data Figs. 7 to 9). The claims were written from
the version of record, its Supplementary Information and the linked code at
commit 85187f3, whose session table gives the genotypes and whose GLM and
activity-mode outputs are outside inputs. The mPFC claims could be tested except
those on pupil and eye; the LHA optotagging and the ex vivo, anatomy, behavior
and stress findings of Figs. 1 to 3 and 5 could not. Reproduced are, among
others, `ed7a-unit-counts` (4,159 units against 4,152), `fig4k-decoding-pl` (PL
at 150 units, Esr1 0.964 and Vglut2 0.938 against Ctl 0.849 and Npy 0.846),
`ed9a-pca-divergent-block2`, `ed8r-comodulated-units`, `fig4h-opto-clusters`
(two clusters meet the 90% rule, 133 units at 100% and 51 at 98%, though 2,189
units are clustered against 1,770 +/- 177) and `fig4jl-pl-esr1`, which rests on
summing the state shift over units; per unit or at a common unit number PL is
not first in Esr1. Partial are `fig4e-opto-modulation-genotypes` (Vglut2 46.1%
and Esr1 26.9% light-tuned against Ctl 10.0%, but Npy 13.9%, p = 0.035, and the
light part fails under three of five seeds), `fig4g-tuned-unit-counts` (two of
eight counts within tolerance, the ordering holds) and `fig4i-activity-modes`
(part (i) holds, the state-mode ranges of blocks 1 and 2 and of 3 and 4
overlap). Not reproduced are `fig4g-glm-units` (2,195 units against 1,945),
`fig4g-opto-tuning-score` (Esr1 corrected p = 0.648, with 7 Esr1 mice where the
paper used ten) and `ed9no-decoding-other-regions` (48 group differences beyond
the larger s.d.). `fig2d-markers` holds for four of five marker assignments
under an assumed numbering of the deposit's types. The attempt was blind, and a
reconciliation with `calvigioni-2023-01` found five outcomes that differ: the
earlier attempt fitted the GLM over blocks 1 to 4 and this one over the whole
session, which explains `code-outputs-link` and `fig4g-glm-units`, and the
earlier reading, which matched the code's fitted-unit lists in 18 of 25
sessions, is favoured; `fig4i-activity-modes` turns on whether the state mode is
trained on single-trial baseline rates, as the code does and the earlier attempt
did, or on time bins, and the earlier reading is favoured; `fig4h-opto-clusters`
differs in how a failed unit count was weighed; and `fig2d-markers` was blocked
earlier for want of a type mapping. Round 1 found that the code's tmu indices
are 0-based where the notebook subtracted 1, that the code's Mean_FR rates are
about 0.96 of those here, that the PL lead of fig4jl might come from unit
numbers and that the fig4e verdict flips with the seed; in reply the indexing
was fixed, after which the tuning scores agree with the code's (median r 0.88 to
0.92), two other rate readings and a trial-fold decoding variant were added, and
four questions went to a reader in `questions/calvigioni-2023.yaml`. Round 2
found sentences the outputs did not support, among them the 4% duration stated
the wrong way round and the code's tuned flags said to equal the paper's counts
for Npy and Esr1, which were corrected; two more reader questions followed, on
fig4jl and fig4h, for six in all. The author's run went from 22:52 to about
00:45 UTC, with the notebook at 14.4 min, 671 s after round 1, 25.3 min after
round 2 and 1,472 s after round 3; a closed-form GLM that failed on overlapping
regressors in session 147463, a non-deterministic randomized PCA and thread
oversubscription in the decoding were fixed during development.

The two control mice 216300 and 216301 are labelled Vglut2-cre in the files and
the archive's asset metadata, where the code's session table gives C57BL-6J and
the paper has five of each (the files give seven and three), and their
population rate falls after the light (-0.96 and -0.22 Hz per unit) where it
rises in all five other Vglut2 sessions (+0.81 to +3.53); an analysis by the
files' labels puts 527 control units among the Vglut2 units (critical). Pupil,
eye and blink traces are in one of the 25 files (128514, an Npy mouse), so the
pupil and eye-closing analyses of Figure 4f and Extended Data Figure 7g-j cannot
be repeated, and that trace is named eye_area but described as a smoothed pupil
trace from Facemap (major). Ten of the 25 subjects are labelled female, where
the Figure 4 legend says all were male (major). The trials table's opto_power is
0 in every trial and the OptogeneticSeries holds 0.22 to 1.01 'mW' in the two
sessions shown, against the paper's 6 mW in block 2 (major), and the stimulus
site is 'LHA' with a description of Vglut2 LHA-LHb neurons in all 25 files,
whatever the genotype, though the Esr1-cre mice were stimulated at LHA somata or
LHb terminals (major). In session 147463 a light train is delivered in 49 of the
50 block-4 trials; the trials tables hold undescribed blocks 9 to 12, block 0
and 100-trial blocks; the quality column holds ISI violation counts, not rates,
and there is no curation label; opto_pulse_ts has no unit and is 11,574.1 times
the pulse times; three sessions hold 629, 520 and 570 tone events; and
airpuff_duration is 0.02 s against the Methods' 50 ms; in session 147463 the
'LFP saturation' period from 1500.1 to 2670.6 s covers block 3, so removing it
as the Methods' words say leaves no block-3 spike in any of its 209 units (all
minor). On the paper's side, four mice (128515, 258412, 259112, 273853) have no
unit in the four mPFC subregions, so units come from 21 mice and Esr1 from
seven; the code's GLM outputs list 1,937 units where its own rules select 2,195;
and the Patch-seq deposit names the types only by number and holds 169 cells
against the paper's 163. The reconciliation found all 19 of the earlier
attempt's findings still present, as the processed files have not changed. Six
questions are put to the paper's authors: which rule and duration give the 1,945
GLM-fitted units, which light trains form the GLM's light regressor, how the
response latency and its baseline were defined, which type each Patch-seq
number stands for, how the per-region state shift was scaled, and which rule
reduced the fitted units to 1,770 or 1,788 for the clustering.

The author's points on the protocol: a tuning GLM shared by eight claims does
not fit one seed per claim, and the shared shifts were drawn from the seed of
`fig4g-opto-tuning-score` with every dependent verdict run under all five seeds;
it does not say how to pin data in an archive without versions such as
BioStudies, and the accession, release date and file sizes were recorded under
`inputs`; `fig2d-markers` has no criterion, and one was defined from the Methods
and marked as assumed; there is no clear kind or `about` for a finding on the
paper's other deposit, which was filed as `other` about the paper; and fixing
one rounded number in a conclusion forces a full 15-minute re-run.
