# kim-2020-mapping, Kim et al. 2020

Fourteen claims reproduced on the dataset, ten partially, 11 not reproduced and
30 blocked, all 30 for missing data. All 35 tested outcomes rest on assumptions:
that a neuron counts as labelled above Fiji's default IsoData threshold, that a
straight line placed by eye at the waist of the fused ganglion separates nodose
from jugular, and that a medulla structure is labelled when it is brighter than
the reticular formation of the same section, in regions placed by eye. The first
verification round agreed with all 65 outcomes but raised problems that bore on
them; in reply four outcomes changed, and the second round agreed with all 65.
Nothing was proposed after it, so there was no third round. It pins version 1.
The paper, Kim, Hadley, Maddison, Patil, Cha, Kollarik and Taylor-Clark,
"Mapping of Sensory Nerve Subsets within the Vagal Ganglia and the Brainstem
Using Reporter Mice for Pirt, TRPV1, 5-HT3, and Tac1 Expression" (eNeuro,
doi:10.1523/eneuro.0494-19.2020), crosses four Cre strains with a tdTomato
reporter, describes the labelled neurons of the nodose and jugular ganglia by
TRPV1, TRKA and TRKB staining and by size, maps the labelled fibres in the
medulla, and traces vagal and lung afferents to the nucleus of the solitary
tract (nTS) with AAV. The claims were written from the Europe PMC full text
without its figures; the paper links no code, and eight details are left open
(O1 to O8). The ganglion claims and the medulla maps of the reporter mice could
be tested; the cleared medulla, the TRPV1-stained medulla, the intrinsic neurons
of Pirt-tdT and Tac1-tdT, and all the AAV and lung tracing could not. In the
ganglia, Pirt-tdT labels all four groups of neurons, 74.3% of nodose and 50.8%
of jugular TRPV1-tdT neurons are TRPV1+ (paper 71 and 50%), Tac1-tdT neurons are
mostly jugular (62.5%), nodose neurons are larger than jugular ones in the three
other strains, and TRKA is mostly jugular (66.0%) and TRKB mostly nodose
(89.0%). In Pirt-tdT, 75.8% of nodose and 71.5% of jugular neurons are TRPV1+
against 35 to 40%, and tdTomato covers 48.9 and 23.0% of the TRPV1+ neurons
against more than 95%; a limit for TRPV1 of 1.7 times the threshold brings the
first pair into range as means of animals, and no setting takes the second above
72.7%. TRPV1+ neurons are larger, not smaller, in Pirt-tdT (0.8 um) and TRPV1-tdT
(4.3 um), and most of the TRKA and TRKB percentages are outside tolerance, with
TRKB from one mouse per strain. In the medulla, the maps of Pirt-tdT, 5-HT3-tdT
and TRPV1-tdT reproduce, as do the low 5-HT3-tdT label in the area postrema and
dorsal column nuclei and the medial and caudal TRPV1-tdT label in the nTS; the
Tac1-tdT map is partial, as Sp5 exceeds the mean of the section in none of five
mice, and the overlap of Tac1-tdT and TRPV1-tdT is not lowest in the nTS at any
of five thresholds in section pairs of similar size, a measure the record says tells little against the paper.
`fig13a-pirt-nts-subnuclei` is reproduced but fragile: in three of four moves of
the regions it would be not reproduced. Round 1 found that one threshold per
image makes bright neurons measure larger, that "labelled" was set against too
weak a background, that the 20x TRPV1 fields and the whole-ganglion TRK images
had been left out, and that the brightness parts of three Figure 13 claims could
be tested; in reply neurons were outlined at half their own peak, which moved
`fig3e-tac1-no-size-difference` from not reproduced to reproduced (adjusted
p = 0.17, 0.74 or 0.047 by ANOVA reading), the background was changed, the images
were added, and the three claims moved from blocked to reproduced
(`fig13a-pirt-nts-subnuclei`) and partially reproduced
(`fig13b-5ht3-nts-subnuclei` and `fig13c-trpv1-nts-subnuclei`). A full count by
eye was not done; on six crops, counted by the agent knowing the paper's
percentages, 56% of the paired neurons were TRPV1+ by eye against 85% by the
rule. Round 2 found sentences that were too strong or incomplete, which were
corrected, and that the count of soma-like bodies misses them in bright tissue;
a test with added discs confirmed this, and the neuron part of
`fig13c-trpv1-nts-subnuclei` is now called untestable. The author asked a reader
no questions. The author's work took about 45 minutes, and the notebook ran in
99 s at first, 223 s after the first revision and just under 6 minutes at the
end. The first entry check failed on its rule against reading image files and
passed after a change.

`subjects.xlsx` and `samples.xlsx` give different strains for four of the 19
medulla mice (F38OCT0501, M4JUN1203, M25 and M4MAR0601), with the labels in
`samples.xlsx` apparently shifted by one row; the images fit `subjects.xlsx`,
which was used, for F38OCT0501 and M25 and mostly for M4JUN1203, and do not
settle M4MAR0601. The finding was rated critical and lowered to major in round 2,
as comparing the two sheets shows the conflict. The dataset holds the images
behind Figures 1 to 6 and 8 to 12 only, with 2x sections that allow part of
Figures 13 and 14: the cleared medulla, the Nissl and TRPV1 stained medulla, the
AAV-injected mice and the lung-instilled mice are missing, as are the counts,
diameters and neuron labels behind Figures 2, 3 and 6 (major). It holds fewer
mice than the paper reports, 4 of 8 Pirt-tdT and 4 of 6 5-HT3-tdT medulla series,
2 of 3 mice per strain with TRKA staining and 1 of 3 with TRKB (major). The Obex
column of `subjects.xlsx` has no definition and the direction of the sections is
not stated, so no section can be placed relative to obex without an assumption
(major); it was read as a slide position, counted from the first section in two
Pirt-tdT mice, and without that `fig12ab-pirt-5ht3-throughout-nts` and
`fig13a-pirt-nts-subnuclei` would be not reproduced. 24 of the 88 nd2 files of
F38OCT0501 state a pixel size of 0.645 um where the others state 3.225, wrong by
a factor of five (major). The ganglion images are single-plane 8-bit RGB pictures
with clipped pixels and no scale in the file, and the anti-TRPV1 set was taken
with a Keyence BZ-X700 at 10x where the paper describes 20x confocal z-stacks, so
dim neurons may have been lost (major). Exposure (400 to 1000 ms) and gain differ
between the medulla series with no note, and the number of imaged sections in
`subjects.xlsx` differs from the files for three mice (both minor). Five questions
are put to the paper's authors: what made a neuron count as labelled, where the
boundary between the ganglia was drawn, what the factors and comparisons of the
Figure 3 ANOVAs were and how the outlines were drawn, how medulla intensity was
processed and when a structure was called labelled or overlapping, and how obex
was fixed and what the deposited number counts.

The author's points on the protocol: the entry check refuses any `imread(` call
as reading an image file even when the images are the data, and needs an exception
for streamed data; "no embedded numbers" does not say whether lines and landmarks
placed by hand are allowed, and they were kept in the helper as coordinates;
listing the SHA-256 of over 300 files in the header is not practical, and a header
written beforehand cannot hold computed values, so it points to a list printed at
the end; it does not say how to pick a primary setting when "under one reading"
applies to some open details and others are assumptions, and one setting was fixed
for all ganglion claims after first results had been seen; blinding the handover
removes only cells that open with "Result:", so conclusions in other text stay;
and the severity guide's "nothing in the files shows it" does not quite fit two
sheets that contradict each other.
