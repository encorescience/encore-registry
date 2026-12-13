# zhu-2023, Zhu et al. 2023, second attempt

Seven claims reproduced on the dataset, four partially, seven not reproduced
and 23 blocked, 21 for missing data and two, `fig3e-medial-vs-lateral` and
`ed7d-dentate-no-localization`, as `metadata_insufficient`; the claim that
also uses the MouseLight database (`with_inputs`), `ed2-mouselight-divergent`,
is counted apart and blocked, as the ALM-recipient pons it needs is not in the
dataset and the NeuronBrowser database has no version that could be pinned.
Twelve outcomes rest on an assumption, most on the one the region claims
share: the dataset has no unit positions, so each unit is placed in the lobule
its craniotomy targeted, and of four readings for the two sites the
coordinates do not settle, reading b was adopted because under it the Purkinje
cells per region match the paper's (104, 74 and 71 against 103, 74 and 67).
Three outcomes are seed-sensitive. The first verification round agreed with
all 42 outcomes but raised ten problems, among them that the notebook used
recording sites as regions for Figure 5c while blocking every other region
claim, the two scales of the laser trace and a bias from measuring control
selectivity on the trials that selected the cells; in reply 12 outcomes
changed, six of them from blocked once units were assigned by site. The second round
agreed with 41 and held that `methods-purkinje-count` should be partially
reproduced, since its split by region was fitted, not tested; the author
proposed that change, and a third round reviewed that one claim and agreed.
Round 2 also found sentences the outputs did not support, among them a seed
statement on Figure 5c and a stale duplicate question, which were corrected.
The attempt was made blind to the first (zhu-2023-01), an author run marked
as failed whose record has no verification rounds. It pins version
0.230826.0140, the version the paper cites and the only published one. The
paper, Zhu, Hasanbegović, Liu, Gao and Li, "Activity map of a
cortico-cerebellar loop underlying motor planning" (Nature Neuroscience),
records the left cerebellar cortex of mice in a delayed response task,
traces the ALM inputs and outputs of the cerebellum, and reports that delay
selectivity is strongest in conjunction regions where the two meet, that
perturbing these regions persistently abolishes cerebellar and ALM
selectivity, and that Purkinje cell simple spikes, but not complex spikes,
carry delay selectivity. The claims were written from the version of record
without its figures or Source Data; the paper publishes no code. The yield,
performance, ramping and selectivity time course claims reproduce, as do the
complex-spike claims that types do not differ between correct and error
trials and are not localized. Fewer cells are selective than the paper
reports (27, 101 and 271 against 42, 134 and 402), and the reconciliation
judged this an error of this attempt with medium confidence: it tests each
unit on every trial of its file, where units are recorded over part of the
session, and the earlier attempt, restricting each unit to its span, got 40,
127 and 388. No reading gives stronger or more frequent delay selectivity in
conjunction regions, Figure 5c finds 10 cells against 88 and meets its
criterion only with every photostimulation file and site kept, the
complex-spike clustering prefers two clusters, not six, and 13 of 250
Purkinje cells (0.052) are CS-selective in the delay, above the 5% bound. The
anatomy, the optogenetic mapping of Figure 4, the videos and the ALM
recordings are not in the dataset. The author's session ran from 22:34 to
about 00:52 UTC, and the notebook took about 21 min at first, 13 of them
streaming the 289 files, with peak memory 1.9 GB, and 2312 s in the last run.
Nothing failed in the final runs.

Two recordings of the Sim1 mouse BAYLORZJP01 are deposited twice under
different file names, with identical spike times (293,938 and 317,353
spikes), so 29 cells are counted twice by anyone who takes every file
(critical), and in sub-BAYLORNL46Z_ses-20200930 units 1 and 2 are the same
Purkinje cell, with 99.6% of unit1SS spikes within 0.5 ms of a unit2SS spike,
both labelled DefinedPC (critical). No unit has a CCF position or lobule
label; each file gives one craniotomy coordinate and depth, and every region
analysis of the paper depends on these positions (major). The dandiset holds
only the cerebellar recordings, without the ALM recordings, the
behaviour-only mapping sessions, the videos or the anatomy, and the Sim1
recordings come from one mouse where the paper reports two (major). In all
289 files the PhotostimulationType description describes ALM
photoinhibition, which none of these experiments is, and the column holds
only 0 and 1, so the stimulated epoch must be read from the laser trace
(major). That trace is labelled mW but peaks near 0.14 in 50 task files, all
those of eight mice, and near 1.7 in 98, where the paper gives 0.8 to 1.2 mW
(major), and in 13 of the 161 task files with photostimulation trials it
gives no reading of the stimulated epoch (major). The 1,466 units without
complex spikes are labelled PCSimpleSpikes, though the paper says the cell
type of most units could not be inferred (major). 585 of the 1,701 unit rows
of the task files span less than half of their file's trials, and the files
do not say over which trials a unit was recorded (major). The electrode
references of the SpikeEventSeries point past the end of the electrodes table
in all 289 files, as 1-based ids where NWB expects 0-based indices. The task
files hold 1,451 cells in 264 files (261 mouse-date sessions), against the
paper's 1,366 units in 271 sessions over 542 penetrations; 2,173 trials
marked GoodTrials have no outcome flag; the nine files of BAYLORNL33Z have a
1.2 s delay where the paper gives 1.3 s, with two undocumented CueTime
columns; and five of the ten recording sites are not among the craniotomy
coordinates the Methods list. All eleven findings of the earlier attempt are
still present. Three questions are put to the paper's authors: which
recordings and units make up the 88 neurons of Figure 5c and how their laser
power and stimulated epochs were recorded, which units and trials enter the
Figure 2e counts with the normalisation of the Figure 7c z-scores, and which
region each recording site belongs to.

The author's points on the protocol: it has no rule for a criterion with a
part the data cannot test, and partially reproduced was used when the
testable parts held; `data_missing` and `metadata_insufficient` both seemed
to fit absent unit positions, and `data_missing` was used; `measured` has no
form for a claim of which only one of four values is testable, and a single
number was recorded; it is unclear whether a wrong description that the laser
trace corrects is critical, and it was rated major; caching streamed spikes
and trials in a temporary directory during development may not fit "do not
download"; and removing `__pycache__` after the run did not invalidate the
clean-run stamp.

---

The time course of trial-type selectivity in cerebellar neurons held up in this data: sample selectivity fades, and delay selectivity ramps up and then collapses after the go cue. Fewer neurons were selective than reported (101 against 134 in the delay), likely because units were tested on trials when they were not recorded. Stronger delay selectivity in conjunction regions, and its loss after perturbing them, did not reproduce, but the dataset lacks unit positions, so regions were assigned by recording site. Purkinje simple spikes were delay-selective without the reported reversal on error trials, and complex spikes did not form six types. The anatomy, optogenetic mapping and ALM recordings are not in the dataset.
