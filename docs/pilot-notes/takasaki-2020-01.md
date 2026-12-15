# takasaki-2020, Takasaki et al. 2020

Eleven claims reproduced and five not reproduced; seven are blocked, all seven
for missing data. Five outcomes rest on an assumption: `fig3-three-photon-stable`,
`fig3b-two-photon-contrast-decline` and `fig4a-balance-depth` on the dark level
assumed for the 20 movie pairs without blank frames,
`fig3c-two-photon-motion-deep` on the paper's search window of 102 pixels (set
with maxregshift 0.4 in Suite2p 1.1.0) and the 0.68 um pixel, and
`fig4a-model-prediction` on a reading of the ballistic power at the focus, which
the printed equations leave undefined. The first verification round agreed with
17 of the 23 outcomes; it gave `fig3-three-photon-stable` as not reproduced
where the record had partially reproduced, `fig3b-two-photon-contrast-decline`
and `fig4a-balance-depth` as partially reproduced where it had reproduced,
`measures-deteriorate-400-550` as not reproduced where it had blocked, and held
that the two model claims, blocked as other, could be run. The second round
agreed with 21 and held that `depth-limit-equals-balance-depth` could be decided
as reproduced and `mouse-variability-deep` as not reproduced; the author proposed
both changes, and a third round reviewed those two claims, agreed with the
second and disagreed with the first, withdrawing its own round-2
recommendation, so `depth-limit-equals-balance-depth` stays blocked with the
proposal left on it. CRCNS does not version data sets, so the record gives
`unversioned`, with the MD5 sums of the files read. The paper, Takasaki,
Abbasi-Asl and Waters, "Superficial Bound of the Depth Limit of Two-Photon
Imaging in Mouse Brain" (eNeuro 7(1):ENEURO.0255-19.2019), alternates
two-photon (920 nm) and three-photon (1300 nm) excitation line by line to image
the same planes from 200 to 650 um in awake Slc17a7-IRS2-Cre;Ai162 mice, and
reports that two-photon motion correction, ROIs, trace correlations and
direction preferences agree with three-photon ones near the surface and get
worse more than 400 um below it, near the depth of about 450 um at which
in-focus and out-of-focus two-photon fluorescence are equal, shallower than the
600 to 700 um of a model of focused light in scattering tissue. The claims were
written from the version of record flattened from JATS XML, which lost the
model's displayed equations; the paper links no code, its manual ROI editing and
matching cannot be repeated, and eight details are left open, among them the
pixel size, the Suite2p version and which experiments share a mouse. The
superficial motion (largest SD 1.69 um), ROI match (80.2% at the lowest under
the centroid rule; the overlap rule fails) and correlation claims reproduce, the
last only under the median over IoU-matched ROIs, 2 of 12 readings, a narrow
pass that keeps the best-matched cells. Two-photon contrast falls with depth,
though below a fifth of the three-photon contrast at 650 um only on the
motion-corrected projection, whose two-photon registration failed; the
two-photon motion SD at 650 um is 27.25 um, bounded by the search window; few
two-photon ROIs remain at 600 and 650 um; and the three-photon images stay
stable in 48 of 96 combinations of readings, all with classified ROIs. The
empirical contrast ratio falls with depth (rho -0.972) and crosses 0.5 at 395.3
to 419.8 um with dark current subtracted, against 475.7 to 502.3 um on the
stored values; the model, with its equations taken from the version of record's
JATS XML on Europe PMC, puts the crossing at 681.4 to 717.1 um (764.5 to 806.9
um on the axis), and gives a three-photon contrast ratio of at least 0.99988.
The superficial movies hold 106 to 311 ROIs with all ROIs and 55 to 171 with
classified ones, against 50 to 90 per image; the three-photon ROIs total 2679,
or 1373 classified, against 1145; no correlation reading first falls between
360 and 450 um; the two-photon ROI count is below 80% of its superficial mean
already at 350 um, so `measures-deteriorate-400-550` fails whatever the
direction match gives; and the range of the contrast ratio across experiments at
500 to 650 um is 0.82 to 1.45 times that at 350 um, short of twice. The
direction-preference claims of Figure 3G, 3H and 3J, Figure 1 and the cubic
power dependence are blocked, and `depth-limit-equals-balance-depth` with them:
read as the depth before a measure first falls below 80%, which is what "still"
in its criterion says, the match depth is 350 um and no combination is decided
without the direction match. Round 1 found that three movies were outliers
wherever they appeared and suspected blank frames and an unsubtracted dark
current, as well as an any() bug, an unbounded mask offset and blocked claims
whose outputs decided them; in reply the blank frames were cut and dark current
subtracted, which moved `dataset-size` and `fig3ef-match-correlation-decline`
from reproduced to not reproduced, though round 1 had agreed with both, and
`fig3-three-photon-stable` to reproduced, the model claims were implemented, and
the other points were fixed. Round 2 found numbers in the notes that the run did
not print, which were corrected. The author asked a reader no questions. The
first full run took 37 minutes, with peak memory 7.2 GB, after two earlier full
runs failed on an ROI mask moved off the image and a deep two-photon movie in
which Suite2p found no ROI. The first revision's run took 61 minutes and was
marked as failing the local 60-minute limit, and the second revision's first
re-run took 63; with one thread per CPU in Suite2p, the next archive streamed
during processing and fewer uncut re-runs, the run took 53 minutes, and the last
2396 s. The classified ROI counts move by a few between runs.

The data set holds no record of the visual stimuli (major): the paper's gratings
in 12 directions at two spatial frequencies, 8 repeats in random order, cannot
be placed in the movies, as no file in the bucket or member of the archives
gives their order or times and the TIFF tags hold no time stamps, so six of the
paper's claims cannot be tested. Three movie pairs hold frames without
illumination, unmarked and inside the movies (major): expt180831 at 500 um (66
two-photon and 62 three-photon frames in two runs, with 30 imaged frames between
them) and expt181003 at 450 and 600 um (the last 6 to 29 frames); left in, they
give three-photon motion SDs of 6.67, 3.44 and 4.85 pixels against 1.45, 1.73
and 2.17, 29, 241 and 12 three-photon ROIs against 129, 120 and 95, and a median
two-photon against three-photon r of 0.08 against 0.35 at expt181003 450 um. The
other 20 pairs hold no such frames and no dark value is given, so the dark
current the paper subtracts cannot be measured for them; their darkest frame has
a mean of 133 to 220 units, against dark levels of 113.0, 97.7 and 98.7 where
blank frames exist (minor). The files state no frame rate, pixel size or time
stamps and do not say which experiments come from the same mouse or the sex of
each (minor); the description gives about 3.6 Hz, the paper about 8 Hz, and the
576 s stimulus protocol fits the shortest movie (2058 frames) only at 3.57 Hz or
more. The data set holds only the three Slc17a7-IRS2-Cre;Ai162 experiments, with
planes from 220 to 650 um, and not the Emx1-IRES-Cre;CaMK2a-tTA;Ai94 mouse of
Figure 1 or any power series. The expt181003 movies are 480 x 240 pixels where
the Methods give 256 x 512, the shallowest planes are at 220, 250 and 300 um,
one per experiment, where Figure 3 starts at 200 um, and expt180831 has no plane
at 650 um (minor). Each pair's movies have equal frame counts and traces that
correlate best at lag 0, and no movie duplicates another. Five questions are put
to the paper's authors: the Suite2p version and search window, whether contrast
was computed on the raw or the motion-corrected projection, how dark current was
measured for the pairs without blank frames and whether the blank frames were
cut, which rule counted an ROI as matched and whether the Figure 3F correlations
are over matched ROIs only, and how the ballistic power at the focus was
evaluated in the model.

The author's points on the protocol: Suite2p needs its input and registered
movie on disk, which were written to a temporary directory and deleted; it does
not say how to treat a method detail, here the Suite2p version, that changes how
the paper's stated parameter behaves, and the paper's stated window was kept as
an assumption; blocking every claim that depends on a blocked claim also blocks
claims whose other parts can be tested; claims that use only the paper's model
and no recordings fit no block reason, and `other` was used; and it does not say
how to judge criteria that are conjunctions over many readings, where two of
three parts holding was first recorded as partially reproduced.
