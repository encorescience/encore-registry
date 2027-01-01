# aminoff-2015, Aminoff et al. 2015

Nine claims reproduced on the dataset, five partially and eight not reproduced,
and eight blocked for missing data. Sixteen outcomes rest on an assumption,
mostly the rules for drawing the scene-selective regions and the sections of
the parahippocampal place area (PPA), which the paper leaves open, and four are
marked seed sensitive, as they change with the registration seed. The first
verification round agreed with 29 of the 30 outcomes and gave
`fig3a-gradient-within-halves` as partially reproduced where the record had
reproduced; the author kept it, as the protocol takes the claim's own seed. In
reply to the same round the author replaced the rule for the PPA sections,
which changed `fig3a-lh-pattern-gradient` from partially reproduced and
`gradient-individual-participants` from reproduced, both to not reproduced. The
second round agreed with all 30, that one on the condition that the protocol
does take the claim's own seed and flags disagreement, which it does, and
nothing was proposed after it, so there was no third round. It pins version
1.0.0. The paper, Aminoff and Tarr, "Associative Processing Is Inherent in
Scene Perception" (PLOS ONE, doi:10.1371/journal.pone.0128840), trains
participants (15 analysed) on triples of shapes with repeated positions (SP),
identities (ID), both (SPID) or neither (NA), scans them with fMRI, and reports
that the associations activate the PPA, the retrosplenial cortex (RSC) and the
occipital place area (OPA), that their patterns resemble those of scenes, and
that the left PPA runs from identity associations in front to spatial ones at
the back. The claims were written from the version of record and the supporting
methods, without the figure images; the paper links no analysis code. The 22
claims on activity, patterns, missed trials and movement in runs 1 and 2 could
be tested, two of them only in part; the six that need the learning scores and
the two on adaptation over runs 3 to 6 could not. Activity differs across the
four conditions in all six regions, though in left PPA (p = .030) this leans on
sub-01 (p = .086 without this participant). SPID is above NA in every region
but left RSC, as in the paper, and SP in five of six, with left PPA at p =
.080. ID is also above NA, in right PPA (p = .007) and right OPA (p = .021),
where the paper finds no significant difference. The association patterns
correlate with the scene patterns with all six means within tolerance, right
PPA being the weak point (p = .043), and resemble scenes more than objects in
three of the four regions required. The whole-brain map of SPID against NA is
empty at 4 mm smoothing, FDR q < .05 and clusters of 10 voxels, so the three
claims on its regions fail and `scenes-more-extensive` (7747 voxels against 0)
is met only because of that; with 6 mm smoothing 1252 voxels pass and all five
scene regions overlap. In left PPA average activity shows no gradient
(interaction p = .58, linear p = .13), and in the patterns SP minus ID rises
from -0.13 in front to +0.13 at the back without either test being significant
(both p = .24). By itself the ID pattern resembles scenes least in front, the
opposite of the claim. The two absences in right PPA reproduce but say little,
as the same tests find nothing on the left. Round 1 found that the first rule
for the sections used the whole anatomical label where no localizer voxels were
found, in 9 of the 15 most anterior sections on the left; a section now needs
10 voxels at p < .05 or is left out, a rule fixed after the results of the
earlier one were known. Round 2 found that the text did not say that the ID
pattern runs against the claim, and that a variant without voxels near the
occipital pole had been reported only where it helps; both were corrected. The
author asked a reader no questions. The notebook took about 13 minutes at
first, 16 after round 1 and 21 after round 2. The first clean run did not match
the draft, because `antspyx` silently ignored the seed argument; this was fixed
and everything recomputed.

The dataset holds runs 1 and 2 of the six experimental runs and no result of
the tests of learning, so eight of the 30 claims cannot be tested and two only
in part (major). The image file of sub-01's experimental run 1 is cut off, with
132 of the 224 volumes its header states, and its size and MD5 match the
archive's own, so it was deposited that way (major). The other findings on the
data are minor. The localizer events of sub-06 are out of order in time and
their durations were computed from the wrong order, four of them negative, one
-259 s; the onsets are intact and sorting by them restores the 12 blocks. This
was rated major and lowered to minor in round 2. The events columns are not
described, with no events.json and no README, the condition codes are not
explained, and the green fixation cross marks the change to detect
(participants answered in 1057 of 1080 cases) where the paper says the cross
turned from green to red. The two experimental runs of sub-01 have 36 slices, 5
of them empty, where the other runs checked have the 31 the paper states. In
the paper, the Methods give 10 s of fixation between blocks where the events
have 8 s, the only value that fits 18 blocks of 16 s in 224 volumes, and the
Results call the localizer contrast scenes versus objects/scrambled, though the
localizer had no scrambled images. The questions put to the paper's authors are
which threshold was used for a participant without a region at FWE p < .01, how
the regions were bordered and whether lingual voxels near the occipital pole
counted in the PPA; how the PPA sections were thresholded and labelled, how far
the lingual one reached and in which voxel size they were counted, as here they
hold 26.8 and 30.5 voxels on average against 127 and 141; whether the FDR was
voxel-wise or topological and over which search volume; and by what measure the
gradient was highly reliable in individual participants.

The author's points on the protocol: seeds are set per claim, but one
registration serves every claim, so one seed was made from the paper key and
"preprocessing"; the outcome follows the claim's own seed even when others
disagree, which was followed with `seed_sensitive` set; nothing asks for proof
that a seed takes effect, and requiring two runs to match is suggested; no rule
covers a criterion's threshold that leaves no participants, and a looser one
was used and marked as assumed; partial or blocked is unclear when only some
runs exist, and the criteria, which allow partial, were followed; `measured`
has no form for missing expected values, so it was left out for
`tables3-movement-runs`; `measured` takes the first matching reading listed,
though for `tables2-missed-trials-runs-1-2` the second is closer to the paper;
an atlas is outside input but the claims file names none, and it was recorded
under `inputs`; there is no clear severity for a colour code opposite to the
paper's, and minor was chosen; and the advice to stream large files does not
fit gzipped images, which were read whole into memory.
