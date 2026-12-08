# johnson-2017, Johnson et al. 2017

Eleven claims reproduced, three partially, seven not reproduced and one,
`power-anterior-theta-controls`, blocked for another reason: the deposited
segments have no buffers, so no valid 2 to 7 Hz Z against the baseline can be
formed. Six outcomes rest on an assumption: `erp-lesioned-maintenance`,
`erp-intact-none` and `power-lowtheta-interaction` on the descriptor's
hemifield coding (coding A), the first also on the Methods' segment clock and
the third also on padded windows and the 3 to 4 Hz band mean;
`accuracy-no-hemifield-condition-effect` on fitglme being given the data's raw
codes; `psi-alphabeta-bottomup` on Nolte's PSI; and
`psi-alphabeta-no-group-effect` on Nolte's PSI and the claims file's clustering
readings. The first verification round agreed with 18 of the 22 outcomes; the
author took its reproduced for `accuracy-patients-impaired`, its blocked for
`power-anterior-theta-controls` and its reproduced for
`psi-alphabeta-no-group-effect`, and moved
`accuracy-no-hemifield-condition-effect` from reproduced to not reproduced
where the verifier had given partially reproduced, as that criterion has no
partial level. The second round agreed with 21 and held that claim reproduced
on the paper's test with the data's codes; the author proposed that change,
and a third round reviewed that one claim and agreed. CRCNS data sets are not
versioned, and the files under `pfc-5/live/` are pinned by the MD5 sums the
notebook prints. The paper, Johnson, Dewar, Solbakk, Endestad, Meling and
Knight, "Bidirectional Frontoparietal Oscillatory Systems Support Working
Memory" (Current Biology 27, 1829-1835), records 64-channel scalp EEG from 14
patients with unilateral lateral PFC lesions and 20 controls in a lateralised
visuospatial working memory task, and reports that patients are less accurate,
that their ERPs and low-theta (3 to 4 Hz) power differ over the lesioned
hemisphere, and, with the phase slope index (PSI), that delta-theta flow runs
from parieto-occipital cortex to PFC at encoding and from PFC back in controls
but not in patients during maintenance and active processing, while alpha-beta
flow runs bottom-up throughout, unaffected by the lesions. The claims were
written from the version of record and its supplement, whose figures could not
be rendered; the paper's MATLAB code is deposited with the data, and seven
details are left open (O1 to O7). The cohort, the trial counts (187.3 per
subject, to the trial under coding A), the demographics, the patient factors
and above-chance accuracy reproduce. The impairment reproduces in the binomial
logit model (F(1,202) = 25.83, p = 8.5e-7), though not with the paper's F of
16.77, and Table S1 matches in 20 of 28 values, only under a coding that
contradicts the paper's own note. The ERP maintenance clusters (p = 0.006 and
0.014), the intact-hemifield nulls and the baseline interaction (p = 0.004, the
paper's value) reproduce under coding A; the processing ERP interaction does
not (smallest p = 0.294). Low-theta power at processing gives p = 0.040 in the
lesioned hemifield and 0.134 in the intact one, and the posterior alpha-beta
decreases do not appear. With Nolte's PSI, the only reading whose Z is close to
calibrated, no delta-theta claim reproduces and the alpha-beta Z never passes
-1.96; the literal code of psianalysis.m meets the alpha-beta criterion (median
about -23), but its sign does not follow which channel leads. Round 1 found
that the data argue against the segment clock (no posterior response before
656 ms), that only Nolte's PSI is calibrated, that padded windows bias
low-frequency Z upward, that the per-seed PSI test is uncorrected across seeds,
that the accuracy model's raw codes make condition a simple effect, and that
the 0.60 PSI scripts were not read; in reply clock checks, a PSI calibration, a
measure of the padding bias and the missing codings and variants were added,
and four outcomes changed. Round 2 found sentences the outputs did not support,
on which patients match Table S1, ctrl08's trial table and the PSI Z spread,
which were corrected, and asked that the clock be marked as an assumption for
`erp-lesioned-maintenance`, which it now is. No question was put to a reader,
and the answer runs changed nothing. The author's clean run took 27.3 min, with
peak memory 3.4 GB, as each run streams about 20 GB, and the revisions ran in
36.5, 29 and 36 min. The first full development pass failed after 18 min on the
two-block subjects, the full binomial accuracy model did not converge, and an
attempt to locate the derived trials in the raw .bdf recordings to settle the
clock was stopped without a reliable match.

psianalysis.m computes the cross-spectrum without a complex conjugate, in both
deposited versions, so its normalised cross-spectrum depends on channel A only
through its sign and is not the phase slope index of Nolte et al. (2008) that
the Methods cite; run as written (or with the conjugate) its Z has an sd of 33
to 104 on white noise and on trial-shuffled surrogates (36 to 106 on the
data), with 79 to 94% of pairs beyond 1.96, and this literal code reproduces
the paper's alpha-beta PSI pattern. psianalysis_ver_0_60.m, the PSI code
deposited at publication, has no loop over time and cannot produce the PSI time
courses of Figures 3 and 4. The deposited segments are 500, 1500 and 900 ms
long with no buffers, so FieldTrip's 3/f windows give no baseline power below
7 Hz, no 3 to 4 Hz power in processing and no delta-theta PSI in any segment;
whether the analyses ran on longer segments or let windows run into the zero
padding is the one question put to the paper's authors. Whether the segments
share the trial tables' clock could not be established: the stimulus hemifield
cannot be decoded from either task segment (mean AUC 0.486 to 0.534), nor the
previous or next trial's, the posterior ERP departs from zero only at 656 ms,
and the pretrial segment, before the start screen, decodes the hemifield
slightly above chance (mean AUC 0.534 to 0.554). The descriptor calls
trialinfo column 3 the intact (1) and lesioned (2) hemifield, but it equals the
trial table's left/right column in every trial of every subject, and the docs
summary file, whose patient values are Table S1's, gives the lesioned-hemifield
accuracy as that of hemifield 1 in 9 of 14 patients, against the paper's note;
the ERP and baseline results reproduce under the descriptor's coding and not
under the left/right one. The processing segment holds the trials in another
order than the other segments in all 34 subjects, which the descriptor does not
say, and erp_compute.m and tfr_compute.m select its trials with the encoding
segment's indices, so they average processing trials of the wrong accuracy and
hemifield; with the code's selection the processing ERP gives a group main
effect (p = 0.036) that the matched trials do not (p = 0.636). The per-seed PSI
test of psi_stat_group.m tests each of the 64 seeds with no correction across
seeds and finds at least one significant cluster in 38 of 40 tests with the
group labels shuffled. The channel order differs in 13 subjects, where an
interpolated channel is moved to the end; six subjects recorded in two blocks
have trial tables whose trial numbers overlap, so derived trials can be linked
only by trial number with response time (6369 of 6369), and for pfc10 to pfc13
the docs summary and Table S1 accuracies do not match the two tables
(differences up to 0.098); which 10 controls were swapped across the midline is
not recorded; the pretrial fsample field reads 255.64 Hz in 33 subjects; and
the descriptor gives 6 male patients where the docs summary file and the paper
give 5. In the paper, the accuracy model on numeric codes tests each main
effect where the other code is 0; with centred predictors condition differs
(linear F(1,200) = 7.55, p = 0.007; binomial logit F = 50.46, p < 0.001), the
subject means being 0.879, 0.956 and 0.922 in the identity, spatial and
temporal conditions.

The author's points on the protocol: `entry.py lock` writes `python: "3.13"`
into `entry.yaml`, which the entry schema rejects, and the line was deleted;
archives.md covers zips only, while pfc-5 is tar.gz, so each file was streamed
with urllib; there is no rule for code that is wrong, as opposed to code that
disagrees with the Methods, and Methods first was applied with the literal code
as a variant; absence claims are to be judged on the paper's test, but that
test's clustering was itself open; it does not say which wins when an expected
value fails but the criterion's condition passes; the suggested clock check
assumes trial-level decoding is available, and here it was inconclusive and
recorded as not established; trusting the data cannot settle a conflict between
two of the data set's own documents, and the descriptor's coding was adopted as
an assumption; and the under-10-minute target cannot be met when each run
streams about 20 GB and caching between runs is not allowed.
