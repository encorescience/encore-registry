# vittani-2025, Vittani et al. 2025

Thirteen claims reproduced on the dataset, 18 partially and nine not
reproduced; none is blocked. Seventeen outcomes rest on an assumption, most
often the reading of the cAMP traces that best matches Table S1 (baseline over
the whole 65 s, peak on the filtered trace, "80% decay" as the fall to 20% of
the peak, time from the first frame after the LED) or the rule for where the
first dilation ends. The first verification round agreed with 36 of the 40
outcomes, though for the 20 arteriole claims then blocked it did not accept
`too_large` as the reason; it gave `fig3cd-camp-awake-stable` as reproduced and
`awake-vs-anesthetized-camp-kinetics` as partially reproduced where the record
had not reproduced, and held that the two startle claims were not blocked. The
second round agreed with all 40, and nothing was proposed after it, so there
was no third round. It pins version 0.250603.1324, the only published version.
The paper, Vittani, Herlo, Wang et al., "Cerebral blood flow is modulated by
astrocytic cAMP elevation independently of IP3R2-mediated Ca2+ signaling in
mice" (PNAS 122, e2422069122), raises cAMP in mouse cortical astrocytes with
the light-activated cyclase bPAC, images cAMP, Ca2+ and arteriole diameter
through the thinned skull, and reports that arterioles dilate in anesthetized
and awake mice, equally with and without IP3R2, and also after mild
stimulation. The claims were written from the version of record and the SI
Appendix, without the figure images; the paper links no code. Every claim could
be tested in the end, but the reading of Figure 6 with the vasomotion exclusion
could not, as it leaves no control arterioles. The cAMP peak rises with
stimulation length (79.6, 104.7 and 113.1% for 0.2, 1 and 3 s, against 2.5% in
controls at 1 s) under all 32 readings, and 9 of the 12 values of Table S1
match, exactly the number the criterion asks for; some other ROIs, or peaks on
the unfiltered trace, would make that claim partial. Arterioles dilate and then
constrict in anesthetized mice, and the area under the curve is larger in bPAC
than in control arterioles in the second anesthetized cohort (577 against 17)
and in awake mice (380.7 against 47.7, p 0.013, but p 0.11 with mice as units).
The maximum dilation rates have the paper's direction, but no group mean
matches the paper's in percent per frame, which makes three claims partial.
Neither cAMP nor dilation differs between IP3R2-/- and IP3R2+/+ mice under the
adopted readings, but the vasomotion exclusion leaves little dilation to
compare, and with all arterioles the dilation is shorter in IP3R2-/- mice (8.5
against 13.8 s, p 0.008). The Ca2+ response is smaller and shorter in IP3R2-/-
mice, with 2 of 6 values in tolerance. The dilation times in awake mice are not
reproduced (peak at 33.4 s against 9 s in wild type), and
`figs5a-d-ca-transient-camp-sustained` fails in all four groups, mainly because
the 100-frame filter, run across the LED, puts the arteriole onset at or near
the first frame; filtering only the frames after the LED would make it partial.
After mild stimulation the area under the curve is not significantly larger in
bPAC mice (55.8 against 20.5, p 0.081, 11 and 11 arterioles against 13 and 14
in the paper), while the dilation rate, which the paper finds not significant
at p 0.0543, is (p 0.004). The first draft tested 15 claims and blocked 25.
Round 1 found a wrong test for `fig3cd-camp-awake-stable`, a removal of LED
frames that could delete real signal, decay times read on another trace than
the peak, ROI and background choices that were not varied, and that the
notebook's own streaming rate contradicted `too_large`; in reply these were
repaired, the rotation of the arteriole movies was recovered from their empty
corners, and all 25 blocked claims were tested, seven reproduced, 11 partially
and seven not. Round 2 listed 17 statements that the outputs contradicted or
did not show, which were corrected or backed by new output, and asked for the
assumption flag on `fig6c-e-camp-mild`, whose second match is accidental; the
author added one to `figs5a-d-ca-transient-camp-sustained` as well. The author
asked a reader nothing at first and filed two questions in
`questions/vittani-2025.yaml` after round 1, one of them on the use of
recordings 1 and 6 for the mild cAMP claim. The author's session ran from about
17:01 to 19:50 UTC; the first notebook run failed after 24 minutes on a movie
stored with time as the last axis, the next two passed in 32 and 34 minutes,
and the final run took 38 minutes.

The "rotated" arteriole movies, on which the kymograph rectangles were drawn,
hold only the integers 0 to 3 in the first and middle frame of all 272 copies
in the 177 arteriole files, apparently because ratio images were cast to
integers, and no rotation angle is stored; the angle had to be recovered from
the empty corners of the turned frame. Seven arteriole files hold rectangles
but no rotated copy. The files hold raw movies with no stimulus times, no ROIs
for the one-photon astrocyte signals or the background, and no traces or
results; the LED onset can be read from the light's step in most recordings and
the shock times from the movement of the awake mice. Six astrocyte movies are
deposited under more than one file, which leaves 8 files that repeat another,
some across mice, one pair joining a control and a bPAC mouse and one an
IP3R2-/- and an IP3R2+/+ mouse; the vessel pattern shows whose they are, and
once they are left out only one of the five awake wild type bPAC mice has all
four cAMP recordings. The movies of 25ms-alb20 ROI3 and ROI4 are also the same.
The awake startle recordings give an imaging rate of 5 Hz where 20 Hz is most
likely, as six movements shared by the 12 mice are 1205 frames apart, and the
two-photon stacks give 30 Hz where a frame took about 1.5 to 1.7 s. The movie
of recording 6 of mouse 25ms-PF5 is stored inside its recording 1 file with
only 2 frames, and region 1 of PF-GCaMP2 holds no stacks. The slice image of
Figure 1K does not say which frame is bPAC and which Pink Flamindo, and in the
two images of Figure S1J the second frame is blank. PF584-IP3R2-WT recording 2
is stored with time last, unlike every other movie; in one control recording
(PF5, 3 s) the LED comes on at frame 304, not at 325 or 326; and
sub-Ca581-IP3R2-WT recording 4 gives an age of P14.3W where the others give
P20.3W. In the paper, the Figure 1E legend describes the decay as the time "to
decay to 80% of its peak value", but the values of Table S1 match these data
only as the fall to 20% of the peak (9 of 12, against at most 3); the text says
shorter stimulation gives faster Ca2+ rise times where Table S4 shows the
opposite; the ANOVA of Figure 2D is printed with F = 0.0041, equal to its p;
and the t tests of Figure 4 have df = 34 for 75 arterioles. The questions put
to the paper's authors are what "80% decay time" means, whether peaks are read
on the filtered trace, where the ROIs were drawn, how the "Corrected dF/F0" was
computed and whether Table S1 uses it, how the end of the first dilation is
found, what the units of the dilation rate are and whether the differential was
filtered again, what threshold defined large vasomotion and how many arterioles
it excluded, when the tail shocks were given and which of them the peaks use,
in which part of a recording the peak was looked for, and whether the arteriole
filter ran across the removed LED frames.

The author's points on the protocol: the aim of under ten minutes cannot be met
when 191 GB must be streamed, and a run of about 35 minutes was accepted;
several claims share the same open readings, some without "under one
combination" wording, and one reading was adopted for all of them as a stated
assumption with every reading shown; it says to count each recording once but
not which copy to keep when duplicates span mice or groups; the criterion of
`fig6c-e-camp-mild` names recordings the data do not hold, and recordings 1 and
6 were used as a deviation; results must be markdown cells in the executed
notebook, so a 35-minute notebook needs two full runs;
`fig4j-ip3r2-lower-than-wt` depended on blocked claims but had a testable cAMP
part, and was blocked at first as the rule requires; each file holds one data
stream, so the LED step and the response after it served as the clock check;
and stimulus times had to come from the Methods, which was done for the whisker
onset at 65 s but not at first for the startle claims, whose stated 30 s onset
did not fit awake recordings labelled as 25 minutes long.
