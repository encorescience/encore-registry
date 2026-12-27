# hubscher-2026, Hubscher et al. 2026

Fifteen claims reproduced on the dataset, ten partially, two not reproduced and
two blocked, `questionnaire-only-stop-reasons` for missing data and
`cmg-pressure-most-common-trigger` as `methods_underspecified`. Fourteen
outcomes rest on an assumption, most on the baseline, the artefact limit of 20
mmHg or the length of the resting and catheter periods, none of which the paper
gives. The first verification round agreed with all 29 outcomes but raised
problems that bore on them; in reply three outcomes changed, and the second
round agreed with all 29. Nothing was proposed after it, so there was no third
round, but nine more outcomes were marked as assumed in reply to it, of which
the verifier had asked for two. It pins version 1, the only version. The paper,
Hubscher, Wang, Manning et al. (Neurotrauma Reports 7), measures blood pressure
and heart rate in 56 people with spinal cord injury during bladder filling
(CMG) and anorectal manometry (ARM), and reports that systolic pressure (SBP)
rises by more than 20 mmHg in most of them in both tests, often without
symptoms, that heart rate falls as SBP rises in CMG but not in ARM, that the
heart rate change in CMG depends on the level of injury, that questionnaires
report more symptoms than the tests show, and which events trigger the maximum.
The claims were written from the published text without its figures; the paper
has no supplement and links no code. Every claim was run under the baselines
the claims file names, for CMG rest with catheters before filling (B1), the
first 60 s (B2) and the beginning of infusion (B3), and for ARM rest before
insertion (B1) and after it (B2). The share above 20 mmHg is 85.5% in CMG (on
B3 only; 81.5% on B1 is just below the tolerance) and 90.7% in ARM, and the
mean rise is 43.7 mmHg in CMG and 40.0 in ARM (on B2 only). The correlation of
SBP and heart rate in CMG (-0.52), its absence in ARM (p = 0.073, lost on B2),
the absence of a difference between AIS grades, the missing fall in heart rate
at T6 and below, and the majority without symptoms (58.2% in CMG and 91.1% in
ARM) reproduce. The two trigger majorities reproduce under assumptions: 26 of
42 participants have the CMG maximum within 30 s of maximum vesical pressure or
a sensation, which fails at 15 s, and 30 of 55, a narrow majority, have the ARM
maximum at catheter insertion or removal. Symptoms during ARM are not
reproduced, with 5 of 56 participants (8.9%) against 23.6%, and the typed
comments, the only record of them, may be incomplete; nor is the 28.6% without
symptoms above 60 mmHg (38.5 to 54.5%, in groups of 11 to 14). Both
questionnaire comparisons are partial: the bladder forms give the paper's 47
but CMG gives 23 against 30, and the bowel forms give 29 against 33, where one
more form would make the claim reproduced. The heart rate change in CMG depends
on level (p = 0.027), but T6 to L3 does not differ from T1 to T5. The
correlation of baseline heart rate with its change is weaker (-0.41 against
-0.63), the larger rise in participants with symptoms is not significant (47.0
against 41.4 mmHg, p = 0.272), and the comparison of CMG with ARM turns on a
mean difference of under 1 mmHg on B1 (43.67 against 44.11). Whether pressure
was the most common CMG trigger is blocked because it trails the other events
with windows of 15 to 25 s and leads from 40 s. Round 1 found that the 30 s
window and the baselines were the author's own choices, that three recordings
with misaligned clocks were kept in the trigger counts, and that no other
lengths of the ARM periods had been run; running them exposed an error that had
cut the insertion out of six sessions, and its correction moved
`fig3abc-cmg-arm-comparable` and `no-level-difference-except-cmg-hr` from
reproduced to partially reproduced, while `cmg-pressure-most-common-trigger`
went from not reproduced to blocked. Round 2 found sentences the outputs did
not support in full, among them how few participants would change
`no-symptoms-above-60` (one on B3) and a 30 s variant that favours the blocked
trigger claim, which were corrected, and one question went to a reader in
`questions/hubscher-2026.yaml`, whether the arm cuff reading should be a
baseline. The notebook ran in 48 s at first and 90 s at the end. Early on the
author saved five dataset files to a temporary directory against the
instructions, and deleted them; no failed run is reported.

The bladder blood pressure recording of A243 is a byte-identical copy of A252's
(critical): its comments (pump stopped at 115 mL) fit A252's Laborie recording
(116.6 mL) and not A243's (500.9 mL), so A243's own recording is missing, and
A243 was left out of the CMG results. The dataset holds raw recordings and
scans only, with no table of the event times, blood pressure and heart rate
changes, symptoms, reasons for stopping the fill, or leak and residual volumes
(major); typed comments replace them only in part, with a stop reason for 21 of
55 fills, ARM insertion for 23 and removal for 13 of 55 sessions, and an ARM
symptom for 5 participants where the paper has 13, and the 115 Laborie exports
hold columns of numbers without comments. `subjects.xlsx` disagrees with Table
1 in the AIS grade of B213 and C193, the level of B238 (C4 against C5) and the
years since injury of several participants, among them A248 (8 against 0.8) and
B280 (28 against 9), and which is right is not known (major). The bladder blood
pressure of B40 has a gap from 503 to 2102 s that covers most of the infusion,
the anorectal session of A252 has no beat-to-beat pressure, the Laborie export
of A108's filling stops after 136 s, and that of A102 holds one infusion of 263
s where three fills are typed over 475 s. In `performances.xlsx` 22 of 285 rows
have no date, one blood pressure recording is described as a questionnaire, and
the dated questionnaires carry the 2026 dates of the files and not of the
visits. The blood pressure recordings are deposited only as LabChart .adicht
files, a proprietary format that the attempt had to decode (these last three
minor). The paper gives the participants with symptoms during CMG as 43.6% (24
of 55), 30 of 56 and 25 of 56, where the comments give 23 of 55. Five questions
are put to the paper's authors as findings: which rest is the baseline, over
how long, and whether values were calibrated to the arm cuff; how artefacts
were removed and over what interval a maximum was taken; how close to an event
the maximum must be; how insertion and removal were delimited in ARM; and which
signs count as symptoms, where they were recorded and who is missing from the
denominators. The notes on `fig4b-cmg-hr-by-level` add a sixth, which test
compared the pairs of level groups.

The author's points on the protocol: it does not cover proprietary formats, and
a decoder was written and checked against the extremes stored in the files, the
device's own values and the cuff readings; it does not cover reading results
from scanned forms, which were detected in code and compared by eye with all 56
forms; its rule to read only the parts needed does not work for formats that
need the whole file, so whole files were read into memory; it has no general
rule for which wins when the paper and the metadata disagree, and Table 1 was
followed with the metadata as a variant; some criteria list baselines without
saying whether any one is enough, and B1 was used and the outcome marked as
assumed; `measured` needs one number per expected value, and it was left out
for the example participant, where one is missing; and it is unclear whether a
claim tested on an incomplete record is not reproduced or blocked, so the ARM
symptoms were tested and the stop reasons blocked.
