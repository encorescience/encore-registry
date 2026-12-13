# liao-2023, Liao et al. 2023, second attempt

Twenty-three claims reproduced, two partially and six not reproduced; none is
blocked. Three outcomes are marked as resting on an assumption:
`fig6bc-two-yaw-clusters`, on density bins of pi/8, `fig5b-neck-phase-shifts`,
on the criterion's "under one reading of P and C", and
`fig2d-yaw-lag-difference`, which kept the mark after its outcome stopped
resting on the random-time correction. The first verification round agreed
with 29 of the 31 outcomes and gave `fig2d-yaw-locked-both-states` and
`fig2d-yaw-lag-difference` as not reproduced where the record had partially
reproduced; the author took the first and kept the second. The second round
agreed with 29 and held that `fig2d-yaw-lag-difference` should be not
reproduced and `fig5b-neck-phase-shifts` partially reproduced where the record
had not reproduced; the author proposed both changes, and a third round
reviewed those two claims and agreed. It pins version 0.230515.0530. The
paper, Liao and Kleinfeld, "A change in behavioral state switches the pattern
of motor output that underlies rhythmic head and orofacial movements" (Current
Biology 33), records breathing, head and torso orientation and neck and
orofacial EMG in 33 rats searching for food pellets in an arena, and reports
that head pitch separates foraging from rearing, that sniffing is centred near
11 Hz in foraging and 8 Hz in rearing, that head movements and muscle activity
lock to breathing in both states, that the phase of the neck and orofacial
muscles relative to breathing shifts between the states, and that delayed
coupled oscillators account for the shifts. The claims were written from the
PubMed Central author manuscript and the supplement's legends. The paper links
no code, but the dandiset's description links the authors' MATLAB repository,
which the attempt followed (commit 876c6f1) for the column names, the EMG
channel map, the session types and the processing choices; before round 1 a
reader amended fig1f, fig1g and fig1h to the cross-entropy fits of its
scripts, which moved fig1f and fig1h from partially reproduced to reproduced.
The Figure 1 state, sniffing, trial and wall claims, the yaw coherence with
breathing, the neck and orofacial coherence and timing claims, the Figure 6
and S3 turn claims and both model calculations reproduce, several with the
paper's counts (1,167 trials from 10 rats; 5, 11 and 16 of 17 rats in Figure
S3). `fig2e-pitch-phase-shift` gives 0.74 to 0.83 pi against pi in the
Results and about pi/2 in the legend. `fig2d-yaw-locked-both-states` fails
because the sum of both directions has a peak near onset above 2 SE in
foraging (13 to 21 deg/s), and `fig2d-yaw-lag-difference` because no reading
measures a foraging lag of a peak near onset that exceeds the rearing one. The
neck subgroups of Figure 5A meet one of four parts with pi/8 bins, the
orofacial phases of Figure 5C fail, with one inspiratory maximum for DN and
its mode in expiration, and the left-right coactivation of Figure S3G fails
on CT, whose curves are nearly flat. `fig5b-neck-phase-shifts` is partial on
SM 0.978, CM 0.967 and CT 0.455 pi with breathing as the onset train, CT
clearing its bound by 0.005 pi in one of six combinations of readings, and
`fig5d-orofacial-phase-shifts` on DN alone (0.648 pi). Round 1 found that
splitting snippets by the sign of the velocity at onset, as figure_2_D.m
does, puts a peak at lag 0 by itself, that the onset-train reading of the
coherence was never run, and missing readings in figs3g, fig5a, fig5c and
fig6bc; in reply the bias was measured around random times and on synthetic
noise, the onset-train reading was added, which changed only fig5b, and the
missing readings were run. Round 2 found sentences on matching counts that
were too broad, which were corrected, and held that the 9.5 ms sensor delay
finding fit the definition of critical; a cell now shows it, and it was
raised from minor to major. Thermocouple polarity, on which every phase claim
rests, was made plausible but not tested, as the dataset holds no second
breathing signal. The blind reconciliation with liao-2023-01 traced seven
changed outcomes: fig1f and fig1h to the amended claims, fig6bc and figs3cdef
to the earlier attempt not applying the sensor delay, fig2d-yaw-lag-difference
to how CW and CCW are separated, fig5b-neck-phase-shifts to the channels and
segments used, and figs3ab to choices it did not separate. The checkout was a
shallow clone, so the earlier entry was fetched by unshallowing, and the
earlier record has no verifications. The notebook ran in about 18 min at
first, 15 of them streaming about 85 GB, with peak memory 7.7 GB, 799 s after
round 3 and 1045 s in the reconciliation. Nothing failed.

The NWB files do not say what the 36 columns of processing/data_36columns
hold (its description is "nan|nan|nan|nan" and its unit "NA"), which muscle
and side each EMG column records, or whether a file comes from a session with
the torso sensor, and the file identifier is "nan"; the column table, the EMG
channel map and the session names are only in the authors' GitHub
repository, and trial epochs, video frame boundaries, excluded behaviour,
arena ellipse parameters and percentiles are stored as delimited strings, not
as NWB tables (major). The orientation columns 9 to 35 are not corrected for
the 9.5 ms delay of the sensors that every figure script removes, and the
files do not mention it (major); in SLR087 d1 the lag of head pitch velocity
against breathing is 44.0 ms as stored and 53.5 ms with the shift, and the
reconciliation found that missing it changed two of the earlier attempt's
outcomes. Trial epochs are present for 12 of the 33 rats (1,425 rows) and
DeepLabCut torso tracking for 19 (302 of 495 files), while the paper counts
trials across all 33 rats (471 trials) and over 17 rats (254), and the
trial table's status columns, with values 0, -1 and -2, are described in no
file (major, found on prompt in the reconciliation). For SLR107 and SLR108
the repository's channel map puts the right cleidomastoid in columns 6 and 5,
which hold only zeros in every file, while column 4, marked N/A, carries a
signal (minor). In the paper, the Results give the pitch phase shift as pi
and the Figure 2E legend as about pi/2; the figure scripts choose rats,
session types and EMG channels per figure without the paper saying so, Figure
1F using 29 of 33 rats and SLR115 entering with its h files; and the CW and
CCW split of figure_2_D.m gives a peak at lag 0 around random times (30 to 78
deg/s), so the Figure 2D peaks near onset and the 11 ms lag cannot be taken
as timing relative to breathing. The onset counts of Figures 3E and 4D are
2.3 to 4.5 times the legends', for a reason not found. No questions are put
to the paper's authors; a reader answered two on the fits of Figure 1, and
two more were put to a reader, on the conflict between opening comment C and
the criterion of `fig5b-neck-phase-shifts` and on whether "time-lag" means
distance before onset.

The author's points on the protocol: the code is linked from the dataset, not
from the paper, and the claims file said there was none, so it was treated as
the paper's code and recorded as an input; a criterion naming a method that
contradicts the authors' code is not quite a misreading of the paper, and a
reader was asked anyway, with the claim tested as written and the code's
method as a variant; the readings for state assignment are settled by the
code, so only reading (a) was run; `measured` cannot be filled when the
criterion's own method gives no value; a partial-outcome rule can be met by a
difference smaller than one sample, and it was applied literally; and the
files were streamed with parallel HTTP range reads, not remfile.

---

Most of the paper's behavioural findings held up in this data: head pitch and sniffing frequency separate foraging from rearing, head turns are coherent with breathing, and inspiration falls where turns switch from outward to inward. The shifts in muscle phase relative to breathing between states held only in part: sternomastoid, cleidomastoid and deflector nasi shift as reported, most other muscles do not, and the muscles' firing phases within the sniff cycle did not reproduce. Head pitch shifted by 0.79 pi, matching neither value the paper gives. Yaw locking to breathing per turn direction did not reproduce, as the sum of both directions, reported as uncorrelated, locks during foraging. Every claim was tested; minor ones mostly reproduced.
