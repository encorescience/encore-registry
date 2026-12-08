# martini-2017, Martini et al. 2017

Six claims reproduced, five partially, one not reproduced and six blocked,
all six as `metadata_insufficient`. Eleven outcomes rest on an assumption,
in every case that the ROIs found again by an automatic detector stand in for
the paper's neurons. Both verification rounds agreed with all 18 outcomes,
and nothing was proposed after the second, so there was no third round.
CRCNS has no versions, so the data set is recorded as `unversioned` with its
DOI and the MD5 of its single 8 GB `data.tar.gz`, which the notebook reads
once as a stream. The paper, Martini, Molano-Mazon and Maravall,
"Interspersed Distribution of Selectivity to Kinematic Stimulus Features in
Supragranular Layers of Mouse Barrel Cortex" (Cerebral Cortex 27:3782-3789),
images layer 2/3 of barrel cortex in 10 anesthetized mice while the whiskers
receive position, velocity and acceleration waveforms at three amplitudes,
and reports that most neurons are not tuned to any feature (71.8%
non-tuned), that all categories of selectivity occur among tuned neurons,
that pairwise correlations are above shuffled and fall with distance over
about 200 um, and that tuning shows no spatial organization within fields or
relative to the barrel map. The claims were written from the version of
record and its supplement, which holds only figure legends; the paper links
no code. The data set holds raw movies and stimulus files only, so every
result was rebuilt from the movies, with a Laplacian-of-Gaussian blob
detector in place of Caltracer with manual supervision; it finds 2626 ROIs
against the paper's 1054. The tuned fraction reproduces under the main
reading (78.4% non-tuned, within 64.6 to 79.0%; 10 of 16 readings fall
within the tolerance), as do the four tuning classes, tuning consistency
across halves (99.5% and 86.5%, only with all neurons as the denominator),
the shuffle test of tuning in its testable parts, the absence of a
correlation gradient beyond 200 um (p = 0.459) and the absence of spatial
organization of the similarity index (p = 0.614), though the field counts
and median slopes of the last two miss. The pooled tuned fraction does not
hold mouse by mouse: for the three mice whose counts the paper gives, 22 of
349, 25 of 219 and 16 of 238 ROIs are tuned against 59 of 167, 39 of 102 and
47 of 117 neurons. Correlations are above shuffled in all 49 fields and fall
with distance, and neuropil is more correlated than neurons, but the means
miss (0.2328 and 0.1195 against 0.1004 and 0.011; neuropil 0.6123 against
0.1792). The responsive fraction, on a definition the paper does not give,
is 44.7% against 45.2 to 55.2%. The example neuron and example field are not
identified, and the barrel-map tests are blocked because only exp8's
histology places its fields. Round 1 found that the ROI set had not been
checked, that the per-mouse tuned counts conflict with the paper, that the
literal halo formula and the neuropil dF/F0 reading had not been run, that
exp8's histology places five fields, and that the example matches were
skipped, not tried; in reply ROI overlays for all 49 fields, a strict set of
the 1054 strongest ROIs and a sensitivity section were added, both halo
readings were run, the histology PDFs were rendered at full resolution, and
the 9 presentations of the smallest position stimulus were shown to be the
stimulus, not a parser miss, with no outcome changed. Without the five
fields that fail the clock check the responsive fraction is 45.5%, just
inside the tolerance; the outcome keeps all 49 fields. Round 2 found many
strict-set ROIs in dark regions with no visible soma, and sentences the
outputs did not support, among them a p bound, the range of the responsive
fraction over variants and the Summary's statement that only that claim
crosses a bound; in reply a soma set of 1051 ROIs was added, on which no
outcome changes, the sentences were corrected, Figure 2C and the Figure 3F
inset were checked on the paper's PDF, and a question went to a reader in
`questions/martini-2017.yaml` on whether fig4c's per-mouse counts, which
fail, should be scored. The reader step had run before verification, when
there were no questions. The author's first report gave totals of 7
reproduced and 5 blocked where its own table gives 6 and 6, as the record
does. The author's session took about 2 h 05 min, and the notebook ran in
about 25 min at first, 15 to 17 of them streaming, with peak memory 2.3 GB,
and 35.8 min at the end. `tools/entry.py lock` wrote `python: "3.13"` into
`entry.yaml`, which the entry schema rejects, and the line was removed by
hand in both author runs; nothing else failed.

The data set holds raw movies and stimulus files only, with no ROIs, traces,
neuron positions or tuning labels, so the paper's 1054 neurons cannot be
identified, and the paper does not say how they (about 21 per field) were
chosen from the somata visible in the mean images (34 to 70 per field were
found here), nor how fields with excessive motion were judged. Six movies,
the first recording of a field in six mice, have no stimulus file. Each
complete stimulus file holds 89 deflections, with the smallest position
stimulus presented 9 times where the paper states 10, and 188 of 190 files
hold one and the same order where the paper states that waveforms and
amplitudes were randomly interleaved. Of the histology figures of
experiments 8 to 10 only exp8's places its fields and their neurons on the
surface image, and the surface image the paper used for the alignment is not
deposited, so the Figure 4 analyses cannot be repeated. Two stimulus files
are incomplete (52 and 87 deflections), and nine start just after a frame
pulse, holding 831 pulses where the others hold 832; the movies have 833
frames. The data description says 3 to 6 fields were acquired per mouse
where the data hold 3 to 8, and the description's header and the tar's
README.txt name the data set "ssc-5". Six questions are put to the paper's
authors: how the 1054 neurons were selected, what defines a responding
neuron, which false discovery rate variant and family were used and whether
negative slopes counted, the scale of the similarity index and which 26
fields entered Figure 3G, which mouse and field hold the examples, and where
each field lies on the barrel maps.

The author's points on the protocol: the CRCNS section of archives.md
assumes zip files and does not cover streaming a single tar.gz; raw movies
without ROIs are not anticipated, and the protocol does not say whether a
re-implemented segmentation counts as the paper's method, so it was treated
as an assumption; it does not say whether a cached extraction may be used
during development; it does not say how to treat a claim of absence whose
expected values miss while its test passes, which was judged on the test;
`tools/entry.py lock` writes a `python` line the entry schema rejects; and it
does not say how far to go in matching example neurons or fields to figures
by eye.
