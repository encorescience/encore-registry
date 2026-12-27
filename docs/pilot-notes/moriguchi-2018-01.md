# moriguchi-2018, Moriguchi et al. 2018

Twelve claims reproduced, none partially, none not reproduced and five blocked,
all five for missing data. Two outcomes rest on an assumption:
`table2-gait-parameters-unchanged`, which takes the Summary sheet's per-subject
values as deciding, and `fig3-rearfoot-contact-decrease`, which counts once the
recording filed under both subject 007 and subject 009. Both verification rounds
agreed with all 17 outcomes, and nothing was proposed after the second, so there
was no third round. It pins version 1.0.0, the only version. The paper,
Moriguchi, Hasegawa et al., "Modulation of plantar pressure and gastrocnemius
activity during gait using electrical stimulation of the tibialis anterior in
healthy adults" (PLoS ONE), gives 20 healthy male adults 30 min of electrical
stimulation (ES) of both tibialis anterior (TA) muscles and reports that peak
pressure (PP) and the pressure time integral (PTI) fall under the forefoot, rear
foot and total plantar surface and not under the midfoot, that ankle
dorsiflexion range of motion and the gait parameters of Table 2 do not change,
that the heel strike to foot-flat (HS-FF) duration lengthens while foot-flat (FF)
and the forefoot and rear foot contact durations shorten, and that gastrocnemius
medialis (GM) onset and peak are delayed while the other EMG measures do not
change. The claims were written from the version of record as JATS, without the
supplement, so the three Figure 3 claims carry no expected values; the paper
links no code. The pressure files hold the authors' own per-contact PP, PTI and
contact times by area for one unnamed foot, taken as the right, so the region
boundaries and the PTI definition are theirs. The main analysis drops 21
duplicated or self-inconsistent walks (17 subjects), with the data with only the
007 and 009 copies dropped and the data as deposited beside it. The six PP and
PTI claims reproduce in all nine rows (three versions of the data, three readings
of the contacts), with t-test P at most 0.04 and both means within tolerance, and
no midfoot reading reaches P < 0.05 (lowest 0.06). Tables 1 and 2 reproduce from
the Summary sheet, whose means equal the paper's, but its P-values for range of
motion (0.61 and 0.79 against 0.49 and 0.68) and step count (0.675 against 0.99)
do not; stance time computed from the pressure files' events of the cleaned data
shortens (P = 0.023), so the Table 2 outcome rests wholly on the Summary sheet.
HS-FF and the forefoot contact change significantly by the t-test only with all
contacts but the first and last, not with one middle contact per walk. The rear
foot contact decrease holds with only the 007 and 009 copies dropped (P = 0.029,
complete contacts) and as deposited would be partially reproduced. The five EMG
claims are blocked, as there is no heel strike signal to place the EMG in stance
and no maximum isometric contraction recordings; the part that needs no heel
strike, GM onset during TA activity, was run on the EMG alone (50% and 55% of
onsets, against TA active 44% and 47% of the time) and does not decide the claim.
The claims check replaced a 90% of trials margin, which the paper does not give,
with the paper's "In all gait trials". The author asked a reader no questions.
Round 1 found that the cleaned reading was the author's own and a milder one was
not run, that the lag scan did not support the clock finding, that the O5 variant
was printed but never applied, that GM onset during TA activity and stance and
swing from the events could have been tested, and that `Summary-sheet.xlsx` was
never opened; in reply the duplicates-only reading, the O5 variant, the phase of
the best lag within a stride and these tests were added, and the xlsx proved to
hold the same values as the txt. Round 2 found sentences the outputs did not
support, on the count of inconsistent walks, the label difference of the 007 and
009 pair, the EMG saturation and the Table 2 events, which were corrected, and
asked that `fig3-rearfoot-contact-decrease` be marked assumed, which it now is.
The author's work took about 25 minutes, and the notebook ran in 118 s at first,
103 s after round 1 and 159 s at the end; the first run failed on two EMG files
with "]" in place of a Time value, and in the first revision a run failed after
33 s with no error message and the next passed with no change to the entry.

Subject 007's four post-ES pressure walks and subject 009's four pre-ES walks are
the same data (critical): three files are byte-identical and the fourth pair
differs only in the total-surface label, and nothing tells which subject they
belong to. Further walks share whole tables (critical): P_015_pre2 and pre3,
P_016_pre1 and pre2, and P_019_pre1 and P_019_post1, a pre-ES and a post-ES walk,
share their rear foot, midfoot and total-surface tables, and P_005_post2 and
P_006_post2 share a forefoot table. In ten walks the total-surface table does not
agree with the area tables of the same file (major): in nine none of the total
contacts has the peak pressure of an overlapping area contact and in P_019_pre1
2 of 7 do, where the other walks give 75 to 100%. EMG is deposited for 9 of the 20
subjects, as two channels with no heel strike signal, and the maximum isometric
contraction recordings are not deposited (major). The EMG and pressure files do
not appear to share a time zero and no offset is given (major): the phase of the
stride at which GM is highest inside the contacts is spread evenly over the 72
walks (resultant length 0.021), and the EMG records run 10.2 to 20.85 s while the
pressure contacts end by 6.2 to 10.94 s. Several EMG walks appear to saturate,
with values between -3.268 and 3.343 piling up at both ends. The Summary sheet
has no age, height or weight for subjects 010 and 012 and no range of motion for
007, 010 and 012, its "Height (m)" column holds centimetres and gender is spelled
"mail"; the four areas carry eight different labels, two E files have "]" in
place of a Time value and four have Time steps other than 1 ms, and the foot of
the pressure files and the unit of the EMG are not stated. One question is put to
the paper's authors: which contact or contacts of each walk, and which foot, were
used.

The author's points on the protocol: it has no rule for duplicated or
self-inconsistent recordings when it is not known which copy belongs where, and
every copy was dropped with the data as deposited shown beside it; `assumed` is
defined only for method choices the paper leaves open, not for data handling, and
deviations and notes were used; the archive guide asks for each file's SHA-256 in
the notebook header, which cannot hold computed values, so the first code cell
prints them; it does not say how to record a failed clock check when no claim can
be tested, and it was recorded as its own finding; it lists signals on different
clocks as critical, and as the files never claim a shared clock the finding was
rated major; and it is unclear whether `measured` should come from the first
reading when that reading's means are outside tolerance, as for the midfoot claim,
where the rule was followed and the notes say so.
