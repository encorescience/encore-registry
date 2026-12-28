# zeydabadinezhad-2023, Zeydabadinezhad et al. 2023

Fifteen claims reproduced on the dataset, five partially, two not reproduced
and none blocked. Eighteen outcomes rest on an assumption, most on selecting
features and cross-validating on all samples of a scenario and on reading
"bootstrapped" scores as reordered samples, both taken from the deposited code,
and four change with the random seed. Both verification rounds agreed with 20
of the 22 outcomes and gave `fig5-auc-selected-30hz` and
`fig5-selection-improves-30hz` as partially reproduced, because three of five
seeds miss the tolerance; the author kept both as reproduced, since the
protocol takes the outcome from the claim's own seed, and the disagreement is
recorded. No outcome changed and there was no third round. It pins version 1,
the only one. The paper, Zeydabadinezhad et al., "Quantifying the effects of
vagus nerve stimulation on gastric myoelectric activity in ferrets using an
interpretable machine learning approach" (PLOS ONE,
doi:10.1371/journal.pone.0295297), records gastric myoelectric activity in
seven awake ferrets for 10 min of baseline and 10 min of vagus nerve
stimulation (VNS) at 10 or 30 Hz, computes 29 features per one-minute window,
selects among them with a voting algorithm, and reports that a Random Forest on
the selected features separates VNS from baseline with a mean AUC of 0.71 at 10
Hz and 0.74 at 30 Hz, with a distinct set of features for each rate. The claims
were written from the version of record and its supplement; the paper links no
code, but the dataset holds some of the authors' notebooks, and twelve details
are left open (O1 to O12). Every claim could be tested, on the deposited
feature tables, with the raw traces of two sessions missing from the dataset
taken from the paper's Zenodo deposit. The mean AUC with selected, random and
shuffled-label features is 0.689, 0.640 and 0.495 at 10 Hz and 0.672, 0.614 and
0.498 at 30 Hz, where the first is close to its limit of 0.666. Selected
features beat all 29 (0.689 against 0.643, and 0.672 against 0.614) and each
set does worse on the other rate (0.635 and 0.623), but the features are
selected on the samples that score the classifier: permuted labels give gains
of 0.047 and 0.045 on average, as large as the true labels do, and with
selection inside each training fold the selected features do no better than all
features or the other rate's set. The record says that this does not support
that selection improves the classifier. The voting algorithm selects 17
features at 10 Hz, nine of the paper's ten among them, and 18 at 30 Hz, with
all eleven of the paper's, so both sets are partial; Hjorth complexity ranks
first at 10 Hz where the paper has Sample Entropy and then RMS, and 35 % of the
10 Hz set describes amplitude where the paper says most does. The Petrosian
Fractal Dimension ranks first at 30 Hz, level with PrEn. The sample counts are
partial because the two 30 Hz counts appear to be exchanged in the paper, and
the discarded samples (26 and 11, against 33 and 44) are not reproduced. The
RMS and dominant frequency (DF) differences match the paper with the baselines
of both scenarios pooled; against the baseline of the same sessions RMS is
lower during VNS at 30 Hz, not higher, and the larger DF change is at 10 Hz.
Round 1 found that the main input was not the pipeline the Methods state, that
selection and scoring share samples, that the 40 Hz band keeps the stimulation
line and that the selection methods were not cross-validated as Table 2 says;
in reply two notebooks of robustness checks were added and five more outcomes
were marked as assumed. Round 2 found sentences the outputs did not support,
among them that the AUC does not fall without the stimulation line, when the
line had not been removed in several sessions; with it gone in every session
the AUC falls by 0.02 to 0.03 at 10 Hz, so a contribution of the pulses there
cannot be excluded. The first notebook ran in 53 minutes, after an early trial
run hit a 25-minute limit. The first revision ended without a complete run, as
its one full run stopped on a bug in a table and the main notebook was then run
alone; the full run of the second passed, at 36, 22 and 31 minutes for the
three notebooks.

The deposited features were computed from a signal filtered from 0.01 to 40 Hz,
not 0.01 to 0.5 Hz as the README and the paper say (critical): RMS recomputed
from the raw signal agrees with the tables to a median of 0.001 % with a 40 Hz
limit and differs by 8 % with 0.5 Hz, and no deposited code, text file or
spreadsheet mentions 40 Hz. The stimulation rates are thus inside the band of
the time-domain and entropy features, and the median line length is 17 times
and the median sample entropy 11 times what the documented band gives. With the
band alone changed to 0.5 Hz the AUC goes from 0.692 to 0.614 at 10 Hz and from
0.684 to 0.563 at 30 Hz, where random features give 0.553; with the band and
the overlapping windows of the Methods the 30 Hz AUC claim is met under three
seeds (0.672 to 0.692). The *_raw_data.pkl files are described as pre-processed
but hold the raw signal, with values up to 3.4e38 (major).
raw_data_gastric2.pkl, in the folder of sub-87-21 at 30 Hz, holds ten sessions
of five animals as a list with no names (major). No file defines the 29 feature
columns, several differ from the paper's Table 1 (PMMP is not a percentage, and
BP1 and BP2 cover 3 to 7 and 7 to 10.9 cpm), and the definitions of Mode, SpEn
and HI could not be recovered (major). Ferret 59-21 has two sessions at 10 Hz
and none at 30 Hz, so 13 sessions enter the analysis where the paper has 14
(major). The raw signals of 58-21 at 30 Hz and of the first 10 Hz session of
59-21 are only in the Zenodo deposit, and the README gives a 20-second overlap
where the tables have none (both minor). In the paper and its code, the 19.2 %
of discarded data holds only if the 10 minutes after VNS are included; the
Random Forest is ExtraTreesClassifier in the code; the bootstrapped scores come
from reordering the samples, so their spread does not measure sampling error;
the selection notebook runs 19 methods where Table 2 lists nine and then
applies a mutual information filter the paper does not mention; and the labels
of Fig 1b are wrong. The questions put to the paper's authors are which filter
band was used, how the scores were bootstrapped, which methods entered the vote
and how the 30 Hz set was selected, how F1 and F2 were averaged, whether LZ and
PFD count as entropy based, whether the baseline was pooled on purpose, which
windows the discard counts cover, and what the preliminary analysis of DF alone
was.

The author's points on the protocol: it does not say what to do when the
deposited data contradict the Methods, and the deposited tables gave the main
result with the stated method as a variant; it does not say whether an
implausible reading named in the claims file can change an outcome, as one
would make `discarded-samples` partial; it does not say how many repeats the
four extra seeds need, and 40 each were used against 500 for the main seed; it
does not say whether a step found only in the code can decide an outcome, as
the undocumented filter would make `fig4-selected-set-30hz` reproduced; the
severity table lists misfiled data as critical, but the ten-session file was
rated major because a user would notice the unnamed list; and any text edit
forces a full re-run of the notebook, which is costly at this length.
