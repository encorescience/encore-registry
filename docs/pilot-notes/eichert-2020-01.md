# eichert-2020, Eichert et al. 2020

Twenty-eight claims reproduced on the dataset, seven partially and four not
reproduced, and two are blocked for missing data. Six outcomes rest on an
assumption: `fig2a-vocalization-two-regions`, `tables1-vocalization-peaks` and
`tables1-vowel-peaks`, that a printed maximum is the local maximum nearest the
printed coordinate, which favours a match; `figs1-vowel-gyral-is-breathing`, on
FEAT's default gamma response and on weaker meaning a lower maximum;
`figs2-cerebellum-larynx`, that two maxima in one cluster count as two
representations; and `fig4c-boundary-more-ventral-right`, on the settings of
the boundary profile. Both verification rounds agreed with all 41 outcomes and
nothing was proposed after the second, so there was no third round. It pins
version 3.0.0. The paper, Eichert, Papp, Mars and Watkins, "Mapping Human
Laryngeal Motor Cortex during Vocalization" (Cerebral Cortex,
doi:10.1093/cercor/bhaa182), scans 20 adults with fMRI during syllable
production and a basic localizer, and reports that vocalization activates a
dorsal and a ventral larynx region in both hemispheres, and that the ventral
one has lower myelin-related values than the dorsal larynx, lip and tongue
regions. The claims were written from the full text, the supplement and the
authors' code (commit 844974f), without the images of the main figures. Vocal
compliance and the hand maximum of Table S1 could not be tested, as the audio
and the hand task are not deposited. Where the authors deposited a group or
count map, that map decides the outcome, so agreement shows that the paper
matches its own files; a re-analysis from the raw BOLD, with Python and ANTs in
place of FSL, is shown beside it. On the raw BOLD alone
`figs2-cerebellum-larynx` would be partial, `fig3b-vowel-count-map` partial or
not reproduced, and `fig2a-vocalization-two-regions` partial with a double
gamma response. The two larynx regions are separate in both hemispheres, and
all four of their maxima are within 5 mm of Table S1 on every axis. The ventral
larynx has lower myelin-related values than each other region (F = 53.4, paper
60.69), and the right hemisphere higher values than the left. The dorsal
larynx, however, is above the lip (p = 0.0006), and the authors' own deposited
z-scores give the same (p = 0.0008). `clean-no-interaction` is not reproduced
but fragile: the patch means the Methods describe give p = 0.023, while the
authors' z-scores give 0.083, as printed, and dropping sub-19 in place of
sub-16 gives 0.064. The other two not reproduced are `fig1c-breathing-shape`,
where vowel production is not the most gradual exhalation under either reading,
and `figs1-vowel-gyral-is-breathing`, where the gyral activity stays against
breathing only, as the paper's Results say and its Discussion does not.
`lda-larynx-accuracy` reproduces at 0.851 against 0.94, on the fitted data only
and by one maximum. Among the partial claims, `figs2-sma-larynx` fails its
single-cluster criterion by one voxel, and `reliability-across-tasks` has three
of six medians below 10 mm. Round 1 found that the values recomputed at the
maxima do not equal the authors' z-scores, that outcomes read from deposited
maps needed the raw result stated beside them, and that the boundary settings
were not marked as assumptions; in reply a Gaussian weighting was found to
match the authors' table better (r 0.998 against 0.993), and 144 combinations
of the boundary settings were run, 99 giving partially reproduced and 45 not
reproduced. Round 2 found sentences the outputs did not support, among them
that no few maxima drive the interaction and that the cause of the mismatch had
been traced, and that no conclusion said that the choice of the excluded
subject changes `clean-no-interaction` and `lda-larynx-accuracy`; all were
corrected, with no outcome changed. The author asked a reader no questions. The
notebook ran in 33 minutes at first and 23 minutes at the end, with peak memory
of at most 13.4 GB. The first repeatable registration misaligned several runs
and crashed on one, and was rewritten. Two full runs gave the same outcomes but
differ in the last digit of some values, for a cause that was not traced. R was
not available, so the mixed models were not compared with lmerTest.

The event onsets of all 40 BOLD runs count from the 26th volume of the file and
not from its first, as BIDS defines them (major). The README says to discard
the first 25 volumes (20 s) but not that the onsets already assume it, so a
BIDS tool models every block 20 s early; the last event ends after 600 and 750
volumes in files of 625 and 775. The hand localizer has no BOLD run, events
file or group map, and the audio recordings and the raw multi-parameter mapping
images are missing (major). The dataset does not say which subject's
multi-parameter maps the paper excludes for motion blur (major): it is sub-16,
the only subject with no rows in the authors' value tables, whose MT, R1 and
R2* maps are deposited with no flag, while the authors' code calls the subject
19. The value tables behind Figure 5 have no subject column and are not in the
order of the subject numbers, so the order had to be recovered by matching
values to the deposited maps (r = 0.99 when matched, 0.31 in numerical order)
(major). The other findings on the data are minor. `mpm_ROIs_zvals.csv`
includes a region named precentral that is not described, leaves out the hand
and lacks one row. The `breathing-traces.pkl` files hold only the 16 blocks of
the basic localizer, where the README offers them as the traces of Figure 1C,
which shows both tasks. Several paths in the README do not exist in the
snapshot, the echo times in the `phasediff.json` files are text where BIDS asks
for numbers, and there is no `participants.tsv`. In the paper, the Results say
that the dorsal larynx, lip and tongue do not differ, which the authors' own
z-scores contradict; the Results and the Discussion disagree on gyral activity
for vowels; the effect of hemisphere is called stronger after thin maxima are
excluded, while its F falls from 43.54 to 20.81; and the z-scoring the Methods
describe, within each map and region, would leave no effect of region, so the
code's version was followed. In the code, `beh_breathing.py` applies one block
order to every subject where sub-06 had its own, with a small effect on the
group mean, and `func_ROIs.sh` lacks a closing `fi`, so it does not run as
published, and masks a tongue sphere of 7 mm radius where the supplement gives
a diameter of 7 voxels (16.8 mm). Seven questions are put to the paper's
authors: which haemodynamic response function was used, how the maxima of Table
S1 were chosen and what bounds the somatomotor strip, which map and threshold
gave the breathing peak at (55, 0, 43), what made the cerebellar activity two
representations and that of the supplementary motor area one, on which data the
accuracy of 0.94 was measured, how the values at the maxima were made, and how
the ventral boundary of somatomotor cortex was placed.

The author's points on the protocol: it does not say whether deposited results
or a re-analysis of the raw data decide an outcome, and the deposited maps
decided where they exist; it has no rule for two deposited sources that
disagree, as in `clean-no-interaction`, where values computed from the maps
were used and the authors' table was reported as a second source; some criteria
list readings without saying how they combine, and one was adopted and marked
as assumed; a criterion can fail on a technicality, such as the single voxel in
the supplementary motor area, and it was applied literally; it covers blocking
but not substitution when software such as FSL cannot be installed, and Python
and ANTs were used and recorded as a deviation; and it is unclear whether
deposited derivatives count as data under the rule to compute every result from
the data, and they were treated as data.
