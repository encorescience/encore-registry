# settell-2021, Settell et al. 2021

Six claims reproduced on the dataset, five partially and 11 blocked, ten for
missing data and one, `fiducial-distances`, for insufficient metadata. Two
outcomes rest on an assumption: `table1-best-location`, that the best contact
location is the mid-point of the sensory mode, and `fig4a-sln-visible`, that
medial is the right side of the live images. The first verification round agreed
with 21 of the 22 outcomes and gave `fig1ij-3d-reconstruction` as partially
reproduced where the record had reproduced, as the sympathetic trunk was never
marked; the author marked it, could follow it only to plane 165 of 276, and took
the change. The second round agreed with all 22, and nothing was proposed after
it, so there was no third round. It pins version 1. The paper, Settell, Skubal,
Chen et al., "In vivo Visualization of Pig Vagus Nerve 'Vagotopy' Using
Ultrasound" (Front Neurosci 15:676680), scans the cervical vagus nerve of three
live and three cadaver pigs from within the surgical pocket, and reports that
the sensory and motor groupings of fascicles can be seen and traced from the
nodose ganglion to the site of the stimulating cuff, that paired histology
confirms them, that the laryngeal branches are visible, and that nine volunteers
placed a hypothetical contact correctly in most of their attempts. The claims
were written from the version of record, with Table 1 and the figures read as
images; the supplementary videos were not opened, and the paper links no code.
The image claims were judged by eye, as in the paper, by an AI agent that had
seen its figures. The dark region of the nodose ganglion and its match to the
pseudo-unipolar cells on the slide of Cadaver 1, the two groupings at the cuff
site in Cadavers 1 and 2, the superior laryngeal nerve in a live subject and the
undissected tissue of subject 3 reproduce. The two groupings are seen along the
nerve in three of six subjects (Cadavers 1 and 2 and Live 1), and tracing to the
cuff and agreement with histology hold in two of three cadavers, since no
grouping is seen in Cadaver 3 from plane 99 on. That fascicle resolution does
not depend on being live or post-mortem is partial, and a contrast measure that
is not the paper's points against it, with all three cadavers (0.121, 0.158 and
0.162) below all three live subjects (0.174, 0.176 and 0.305), though state goes
together with scanner and coupling fluid. The best locations come out at 6:18,
5:13 and 10:12 against 6:45, 5:00 and 10:15, all three within half an hour in 5
of 9 segmentations; under the other reading, the point farthest from the nearest
motor fascicle, subject 3 is an hour off. The seven claims on the volunteers'
placements, the comparison of one animal live and after death, the recurrent
laryngeal nerve and the fascicle counts of the two branches could not be tested.
Round 1 found that the patch tracer can follow an edge with high correlations
and left the nerve in Cadaver 3, that the contrast measure went against the
resolution claim, that the orientation of the live scans was not checked and
that no search for the recurrent laryngeal nerve was shown; in reply the tracing
was rested on marks by eye in closely spaced planes, the conflict was stated,
and the live volumes were shown from end to end. A control added for the
dark-profile detector found as many profiles per area in tissue without a nerve
as in the laryngeal branch of Live 3, so its counts are weak evidence. Round 2
found sentences the outputs did not support, among them a comparison of plane
spacings in different units and the dark region counted in Cadaver 2, which were
corrected, and suggested marking `fig4a-sln-visible` as assumed. The matches to
the printed figures were made while preparing and cannot be checked from the
notebook's outputs. The clean run took 294 s at first and 289 s at the end, and
one development run failed when a connection dropped while reading the 105 MB
video, after which reads retry.

The dataset lacks the volunteers' answers of Table 1, the scan of one animal
live and after death (Figure 3), the scan of the recurrent laryngeal nerve
(Figure 4B), the surgical photographs with the ruler and the nodose slides of
Cadavers 2 and 3; ten of the 22 claims cannot be tested for lack of the first
three (major). The spacing of the planes of the six ultrasound volumes is not
given in the files, the sheets, the readme, the paper or the linked protocol, so
no length along the nerve can be measured, and no file gives an in-plane scale
for the live volumes or the volume of Cadaver 2 (major). The laboratory numbers
of the three cadavers in `subjects.xlsx` contradict the files: the sheet gives
20210730, 20210804 and 20210810 for Cadavers 1, 2 and 3, while their slides are
dated 210804, 210810 and 210730 and the scanner's screen names Cadaver Pig 2, 3
and 1, so it cannot be told whether the sex and body mass in the sheet belong to
the subject or to the pig number (major). No file states which side of an
ultrasound volume is medial, and the laryngeal branch leaves to the left in
Cadavers 1 and 3 and to the right in all three live subjects, so the live
volumes appear to be mirrored with respect to the cadaver volumes (major). The
nodose and cuff slides of Cadaver 1 and the cuff slide of Cadaver 3 are mirror
images of the paper's panels, and that of Cadaver 2 is not, with nothing saying
so (major). The experiment dates in `subjects.xlsx` put the cadavers in 2019,
though their laboratory numbers and video files date from 2021, and put the live
subjects on the three days of the cadavers' laboratory numbers; and the video
and the volume of Cadaver 2 are different recordings, which the manifest does
not say (both minor). In the paper, the legend of Figure 1 points to Cadaver 1
for panels D to F, but the images match the video and slide of Cadaver 2, and
Figures 1F and 6B label two different bodies, about 5 mm apart, as the
sympathetic trunk in the same video frame. Questions are put to the paper's
authors: which rule gave the best contact location and how the clock face was
fitted, what the step between planes was and whether the distances to the wire
were taken on the photographs or along the scan, at which planes the two
groupings are visible in Cadaver 3, Live 2 and Live 3, which side of the live
volumes is medial, and which body is the sympathetic trunk.

The author's points on the protocol: it gives no guidance for an agent that
judges by eye after seeing the figures; it is unclear how marks placed by eye
fit the rule against embedded numbers, and they were kept in the helper module
with their origins; the figures are not under `paper/` though several criteria
depend on them, and they were read at PubMed Central; parameters taken from
printed figures cannot be derived in the notebook, and they were disclosed as
such; there is no rule for a two-part criterion when one half lacks data, and
`fig4-fewer-fascicles-in-branches` was blocked with the other half reported; two
criteria have no clause for a partial result, and partially reproduced was used
with the reason given; the reader's "matches under any reading" conflicts with
the author's "the outcome they all give", and `table1-best-location` was
recorded as reproduced with an assumption; it is not clear how to rate a
conflict in subject numbers that the files themselves reveal, which was rated
major; and the seed and session rules are written for DANDI-type data, and the
seed rule was treated as not applicable, as no random numbers are used.
