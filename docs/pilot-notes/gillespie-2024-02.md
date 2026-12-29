# gillespie-2024, Gillespie et al. 2024, second attempt

Nineteen claims reproduced on the two dandisets, eight partially, one not
reproduced and six blocked, all six as `too_large`; the two link claims on the
control cohort are counted apart, with `control-cohort-trial-counts` reproduced
and `control-decode-counts` partially reproduced. The nineteen include
`fig5a-search-efficiency`, which the reconciliation judges an error of this
attempt that supports not reproduced. Twelve outcomes rest on an assumption:
that head speed is smoothed by a 0.1 s gaussian, that a rat leaves the port at
its last beam release before it pokes elsewhere, or, for
`fig2s1g-no-refractory`, that the reference is the mean pre-reward rate on delay
trials. Both verification rounds agreed with all 36 outcomes and nothing was
proposed after the second, so there was no third round. It pins versions
0.240627.0646 of 000629 and 0.210914.1732 of 000115. The paper, Gillespie,
Astudillo Maya, Denovellis, Desse and Frank, "Neurofeedback training can
modulate task-relevant memory replay rate in rats" (eLife 12, RP90944), rewards
four rats for large sharp-wave ripples (SWRs) at a neurofeedback (NF) port,
compares them with delay trials and with four control rats, and reports more
SWRs and more remote replay before reward, a compensating change after it,
preserved replay content and no trial-by-trial change in memory performance.
The claims on SWRs, dwell time, head speed and behavior could be tested; the six
on replay could not, as the files hold no spikes or decoded positions and
decoding would start from 6.0 TB of raw voltage, 4.3 hours of reading at the
speed of the last run. Before reward the SWR rate is higher on NF than on delay
trials in all four rats, 2.13 times over the cohort, and both are above the
control cohort (p = 3.3e-15 and 0.0059), with suprathreshold events left out
too. Stays after reward are 0.41 (NF) and 0.50 (delay) of the control cohort's,
but with the first beam release as exit the cohorts do not differ. Over both
periods NF trials stay 0.16 Hz above control trials (p = 0.0015) where the paper
finds no difference (p = 0.237), and the whole-time count differs at p = 0.039.
The rate after reward is higher on delay trials in three of four rats (gus p =
0.36), and the control rats are not above delay trials then (0.561 against 0.602
Hz). `fig1s1c-prereward-dwell-matched` is partial by 0.0005, with a ratio of
1.1005 in bernard, and jaq has 3143 SWRs before reward against 2660.
`trialwise-pre-post-correlation` is not reproduced: the signs are the paper's,
but no r is within tolerance and gus has 0.196 against 0.130.
`fig3bc-speed-matched-rates` is weak in fievel (p = 0.046), and
`fig5b-redundant-search-balanced` is partial because gus is biased to NF trials
(p = 0.0074), which depends on which 14 of its 20 epochs the paper used. Round 1
asked for the smoothing of the speed to be varied in the rule that SWRs fall in
immobility, for the start of the pre-reward period to be justified, for a table
of the epochs of gus and for variants announced but not shown; in reply these
were added, five more outcomes were marked as assumed, and the author found and
fixed an error the verifier had not reported, that the variants on the last 10
and 7 training days used days of gus read only in part. Round 2 found sentences
the outputs did not support and findings worded more widely than the files
checked; all 171 files were then checked, which showed the spurious pulses in
four files of gus too. No outcome changed in either round. The attempt was
blind, and the reconciliation with `gillespie-2024-01` finds all eight earlier
findings still present and 25 outcomes that differ. Seventeen are SWR claims
blocked there as too large, which this attempt tested by reading the port time
and a sample of the rest, four come from recovering remy from the behaviour
logs, two from the label of a partial outcome and one from the definition of
leaving the port. The last is `fig5a-search-efficiency`: the helper starts a
goal block one trial too early, and with the authors' function delay trials are
above control by 0.043 (p = 0.211), not 0.076 (p = 0.023). The reconcile step
cannot change an outcome, so the record still says reproduced. It also found
that a question in `questions/gillespie-2024.yaml`, on the 0.9 phase label, has
a wrong premise. The notebook took 50.6 minutes at first and streamed 707 GB, 45
minutes after round 1, 38 minutes after round 2 and 2506 s in the
reconciliation. In development a file listing hung for an hour, one run was
killed for memory and an epoch had a gap in its voltage, all fixed, and the last
run before round 1 ended at 00:46 UTC, after the stop time.

No finding is rated critical. In 000629 every run epoch is described as
pretraining, days with neurofeedback included, and nothing marks those days, the
online threshold, the stable period that every main analysis uses or the epochs
with good decoding, so the stable period had to be inferred from the paper's
trial counts; 10 run epochs of gus are named bad without explanation (major).
Neither dandiset holds a trial table: trial type, goal, reward and lockout come
only from parsing the behaviour programme's logs, whose format is not described,
the event series are described by hardware channel alone, and nothing says which
center port is the neurofeedback port (major). The port event series of remy are
swamped by spurious pulses, in 19 of 21 series from session 14 on and in 2 to 19
series in sessions 6 to 11, as are 15 to 34 of 36 series in gus sessions 13, 15,
16 and 17, while the logs in the same files hold the true pokes (major). The
files of remy hold no beam series for arms 5 to 8 (major). In gus session 18,
epoch 04_r2, and bernard session 26, epoch 02_r2, 60 s of samples span 59.72 and
59.92 s of timestamps, so times there are off by 0.46% and 0.13% (major). The
other findings on the data are minor. Both cohorts hold the raw 30 kHz voltage
(16.8 TB in 000629 and 9.1 TB in 000115) with no LFP, SWR times, sorted units or
decoded positions, and nothing says which CA1 tetrodes are in the cell layer.
The control files do not mark the epoch flags the paper's code selects on, and
jaq has 27 run epochs where Figures 4 and 5 use 24. The position series of
000629 have a conversion of 0 to meters in all 114 files, session_start_time is
1970-01-01 in all 29 files of remy, remy sessions 16 and 28 lack their first
sleep epoch, and the position timestamps of all 57 control files hold NaN
values. In the paper, the stable period is given as 7 to 10 days, while its
trial counts are matched by the last 16, 5, 10 and 12 session days of remy, gus,
bernard and fievel; the trigger delays differ between the Methods and the legend
of Figure 1-figure supplement 1B; and the line of the public code for the
dwell-time correlation correlates dwell time before reward with SWR rate after
it. Five questions are put to the paper's authors: which epochs make up the
stable period and which have good decoding, how leaving the port is defined, how
head speed was computed, which reference was meant for the absence of extended
suppression and how it was judged, and which version of the predicted wait is in
Figure 2-figure supplement 1B.

The author's points on the protocol: many criteria define only "reproduced", and
partially reproduced was used when the effect held in most rats or most parts;
nothing says how to treat a value just outside tolerance, such as 1.1005 against
1.1, and the limit was applied literally; it is unclear whether a choice the
claims file prescribes, such as the stable period, counts as an assumption, and
it was recorded as a deviation only; any text edit forces a full re-run, so the
conclusions were written from a cached run of the same code before the final
one; `too_large` covers blocking a claim but not analysing a subset of channels,
and 8 tetrodes per rat, tried first, biased some sessions by up to 55%, so all
tetrodes are used except in the days of rising threshold; and two traces of
other attempts are visible in the checkout, the claims file's mention of an
earlier attempt and the entry `entries/gillespie-2021` on the same control
dandiset, and neither that attempt nor that entry was read.
