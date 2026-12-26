# filzmayer-2020, Filzmayer et al. 2020

No claim reproduced on the dataset, none partially and none not reproduced;
all 39 are blocked, 34 for missing data and five for insufficient metadata.
Both verification rounds agreed with all 39 outcomes, and nothing was proposed
after the second, so there was no third round. It pins version 2, whose primary
files are identical to those of version 1. The paper, Filzmayer, Elfers, Michel
et al., "Compression and stretch sensitive submucosal neurons of the porcine and
human colon" (Scientific Reports, 2020), images submucous neurons with a
voltage-sensitive dye while a ganglion is compressed by an injection or
stretched, and reports that about 6 to 10% of pig neurons respond, alike in
proximal and distal colon, that larger stretch gives more action potentials,
that most neurons respond to one kind of stimulus, that most responders are
positive for ChAT, and that human neurons respond too. The claims were written
from the Europe PMC full text and the supplement, without the main figures; the
paper links no code. The dataset holds 158 voltage traces of pig neurons, 157 of
them distinct, one per neuron. The four comparisons of proximal and distal colon
are blocked because no trace is assigned to a region, the reproducibility claims
because there is no second application, the percentages because the neurons of a
ganglion are not counted, and the claims on stretch and area, on ganglia given
both stimuli, on staining and on human tissue because those data are not
deposited. `no-age-effect-responsiveness` is the only claim that could be
tested in part, with the regions pooled, while its criterion also needs the
comparison within each region. Pooled, the responsive neurons per ganglion do
not differ between pigs of 24 weeks and of 7 to 12 weeks (p = 0.133 under
compression, 0.927 under stretch), taking every trace as a responsive neuron.
Burst frequency under compression differs at none of 14 spike detector settings,
and under stretch it is higher at 24 weeks at all 14, with p < 0.05 at 3 of 14
per neuron and 1 of 14 per ganglion, so the pooled data do not show that age has
no effect on it. The paper gives no spike detection rule; the detector is the
author's, who saw the pooled p values while developing it. Round 1 listed ten
problems, none affecting a conclusion, among them that the detector takes
movement during compression for spikes (68 detections in inverted traces against
363 upright), that the search for region labels was incomplete and that the
signs of an unfinished deposit were not reported; in reply the tests were
repeated without detections near the stimulus, the text now says the burst
frequencies are not measurements, and the search was widened to every sheet, the
readme and the metadata records, and found no region for any sample. The status
table had been left in the notebook given to the first verifier, who saw the 39
statuses before judging. Round 2 found eight small points of wording or missing
output, which were corrected. The author asked a reader no questions. The
notebook ran in 17 s at first and in 30 s at the end, and no run of it failed in
the author's session.

The stretch files of sub-20190912_G1 and sub-20190912_G2 hold the same single
trace, all 3750 samples identical, under two subject ids and with different
stretch marks (frames 1 to 861 and 212 to 1302), so one recording is counted
twice and at least one mark is wrong (critical). No sheet, file name, workbook,
readme or metadata record says whether a ganglion is from the proximal or the
distal colon, the comparison the readme gives as the purpose of the study
(major). The dataset holds one trace per neuron where the paper applied each
stimulus twice, does not say which application it is, and has no count of all
neurons in a ganglion and no traces labelled as non-responding (major). The
neuron areas before and after stretch, the ganglia given both stimuli, the
staining and neuron counts and the human recordings are not in the dataset
(major). subject_id identifies a ganglion, not a pig: there are 54 subjects,
where the legends of Figures 1 and 2 allow at most 46 pigs, and no field states
which ganglia are from one pig (major). The compression mark covers 500 frames
in all 29 files, 400 ms at the stated 1.25 kHz, where the paper and the readme
give an injection of 500 ms (major). The deposit describes itself as unfinished:
its readme says it will be updated after image registration and gives a size of
about 1 GB, where the files make 22.8 MB. It has 29 compression ganglia and 24
distinct stretch recordings, where the legends give 31 and 26 ganglia, and does
not say how the deposited neurons were chosen. Two files are named for another
date than their subject folder, and the subject ids are probably mistyped; the
legend sheets of the two files with the same trace describe four neurons each
where each file holds one; one stretch mark has a "v" in place of "STR" at one
frame, and three neuron columns have misspelled headers; the legend calls raw
intensities "change in fluorescence"; and all pigs are listed as adult where the
paper calls them juvenile (all minor). In the paper, the share of NOS-positive
neurons in the distal colon is numerically higher in the Figure 6 legend and
significantly higher in the Discussion, which names no test; the mean proximal
stretch index is 16.3% in the Results and 15.88% in the Figure 3 legend; and the
human length-change index is printed as 7.8 [5.3/1.0]%, with an upper quartile
below the median. Three questions are put to the paper's authors: which region
each ganglion is from, which application each trace is from, and how spikes were
detected, artefacts left out and the duration of discharge bounded.

The author's points on the protocol: it does not say what to do when a criterion
needs two readings and the data allow only one, and the claim was blocked with
the reading that runs shown; it has no rule for a paper that leaves signal
processing such as spike detection open, and a grid of settings was run and
reported in full; it does not say how to choose between `data_missing` and
`metadata_insufficient` when both apply, and the latter was used where the
traces exist but cannot be assigned; it does not describe an entry with no
testable claim, and the notebook was kept for the data checks and the pooled
comparison; the SPARC guide asks for each file's SHA-256 in the header, which
makes a 55-row table here; and the severity table rates a scale off by a small
factor as major and a wrong unit as minor, neither of which fits the compression
mark well, and major was chosen.

---

None of the paper's main findings could be tested in this data, so it neither supports nor contradicts them. The dataset holds one voltage trace per pig neuron, without the labels and measurements the findings need. The similar responses of proximal and distal colon to compression and stretch could not be checked because no recording is labelled by region. The share of mechanosensitive neurons, the link between stretch and spike number, the separate responses to compression and stretch, the ChAT and substance P staining and the human results lack their data in the deposit. An effect of age could be examined only with the regions pooled, which does not settle the paper's claim that there is none.
