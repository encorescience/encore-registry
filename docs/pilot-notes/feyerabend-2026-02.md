# feyerabend-2026, Feyerabend et al. 2026, second attempt

Fifteen claims reproduced on the dataset, eight partially and six not
reproduced, and four are blocked for missing data; the five claims that also
use mouse and human cells of the Allen Institute (`with_inputs`) are counted
apart, with two reproduced, one partially and two not reproduced, and the link
claim `etype-labels` is left out of these counts and is partially reproduced.
Ten outcomes rest on an assumption, and `fig3d-ppv` is marked seed sensitive.
The first verification round disagreed with six of the 39 outcomes: the author
changed five from partially to not reproduced (`sfig4c-human-accuracy`,
`fig5c-lpfc-fsi-rheobase-bursts`, `fsi-burst-latency-ahp` and the two dendrite
claims of Figure 6B) and kept `etype-labels` as partial where the verifier had
reproduced. The second round agreed with all 39, and nothing was proposed after
it, so there was no third round. It pins version 0.261007.1914. The paper,
Feyerabend, Pommer et al., "Intrinsic neuronal diversity as a substrate for
cortical area specialization in primate vision" (Nature Communications,
doi:10.1038/s41467-026-73734-5), records neurons by whole-cell patch clamp in
slices of lateral prefrontal cortex (LPFC) and V1 from 51 marmosets, sorts them
into excitatory (EXC), fast-spiking (FSI) and non-fast-spiking (NFSI) cells
with a classifier trained on mouse cells, and reports that their intrinsic
properties, burst firing and dendrites differ between the two areas. The claims
were written from the version of record, its supplement and the feature code
(MATFX), without the Source Data. The claims on soma depth and on FSI axons and
dendrites could not be tested, nor could the 535 recorded neurons, as the
dataset holds only the 483 that passed quality control. No identifier links the
files to the paper's cells, so its labels were matched on 18 feature values,
which places all 464 labelled cells; `etype-labels` is partial because the
criterion's fallback, a new classification, gives 19 and 11 FSI against 22 and
16. EXC cells have lower input resistance in LPFC (209.3 against 471.7 MOhm),
higher rheobase and wider action potentials (0.92 against 0.80 ms), the claim
on the first two being partial because the V1 rheobase is 30 pA against 25. FSI
also have wider action potentials in LPFC, but their input resistance does not
differ (corrected p = 0.060), which depends on one V1 cell; with the paper's
value for that cell p is 0.032. The burst index is higher in LPFC for EXC but
not for FSI (p = 0.17). `fig5b-adaptation` reproduces only with 1 minus the
ratio of the last to the first bin, a formula the paper does not give and that
fits 78.7% of its per-cell values, while `fig5d-burst-adaptation-correlation`
is partial on another measure. Raw features classify marmoset cells better than
UMAP features (88.6 against 84.3%), the reverse of the paper, under every
forest setting tried, but the paper's settings and scaling are unknown and the
record does not call this a clean refutation. The dendrites of EXC cells are
longer and have more endings in LPFC, as claimed, but the corrected p is 0.052
with 20 of 31 reconstructions, 5 of 11 in V1, which is weak evidence against
the paper. On one median per animal 5 of 19 significant area differences are
lost. Round 1 found that a mean burst index had been found by matching the
Source Data and must not decide, that the supplement's own definitions of the
hero sweep, time constant and fast trough had not been shown, and that the port
kept spikes under 1 ms apart; in reply the index was labelled, the definitions
were run and put to a reader, and the spike rule was added, none of which
changed an outcome. With the supplement's time constant
`fig4d-ap-width-mixed-model` would not be met. Round 2 found sentences the
outputs did not support, among them that the seven weakly matched cells change
no tested comparison and that the failed FSI test depends on two cells, which
were corrected; without the seven cells `fig5a-burst-order` would be
reproduced. A question on the adaptation formula was answered before round 1
and changed one word of the claim and no outcome; the three on the definitions
are open. The attempt was blind, and 15 of 39 outcomes differ from
`feyerabend-2026-01`: six blocked claims were tested, five of which the first
attempt had no time for, five differ because of how an outcome was labelled on
much the same evidence, two because of the cells used, one because of the
reading of the criterion, and `fig4d-ap-width-mixed-model` is traced with
medium confidence to an error in the earlier time constant. The notebook ran in
27 minutes at first and 34 at the end. The publisher's site returned 503
errors, so the Source Data came from PubMed Central; one re-run took 49 minutes
on slow downloads, and the helper now drops and resumes slow connections; and
the same re-run moved `fig3d-ppv` across its limit on another processor, so the
entry now fixes the instruction set.

Dendritic type and layer are 'NA' in all 278 files recorded in Goettingen, and
in the 205 Western files the dendritic type is 'NA' in 95 and the layer in 74,
so claims on either cannot be tested on the files for these cells (major). Only
23 of the 45 reconstructions the paper reports are in the dataset, 20 of 31 EXC
and 3 of 14 FSI, and a 24th file holds a spiny cell that matches none of the
paper's EXC cells (major). The files give neither the paper's cell type nor an
identifier found in its Source Data (major), and no soma depth, which the paper
reports for 27 cells (major). The other findings on the data are minor. Three
files of subject M24G have the location 'NA' where the Source Data have V1. 12
of the 24 reconstructions use SWC type codes from 16 to 29 that nothing
explains. `bridge_balance` is in ohms in the files of one Goettingen laboratory
and in megaohms in the others, and `bias_current` is in amperes in the files of
the Institute for Neuroanatomy and in picoamperes in the others. In that
institute's files the stimulus trace includes the holding current, which they
do not say. Five sweeps of sub-A24W_ses-20220629T200610 have current steps
about 1000 times too large. The description of PyrID is a copy of that of
DendriticType, one file has the layer 'S', and the experimenter is 'Unknown' in
all Western files. Of the 13 findings of the first attempt 12 are still
present; the other, on an unnamed amplifier, was a mistake and is recorded as
fixed though nothing in the dataset changed. In the paper, the Source Data hold
a mean burst index over sweeps where the Methods define it on the hero sweep,
and with that mean FSI also differ between areas (p = 0.017). The supplement
and the code define the hero sweep, the time constant and the fast trough
differently, the effect size called rank-biserial is the correlation of ranks
with area, and the published code cannot give the paper's input resistance for
two FSI and compares `bias_current` with its limit whatever the unit. Ten
questions are put to the paper's authors: which burst index is shown, whether
adaptation is 1 minus the ratio, by what rule 16 cell labels were changed,
whether the classification code and the manual sweep flags can be shared, what
the 9 amplifier levels of the mixed model are, what counts as a burst at
rheobase, which definitions of the three features were used, which sweeps and
code version gave the input resistances of the two FSI, and how cells without a
layer were treated in choosing the 450.

The author's points on the protocol: the link criterion allows only an
identifier or a new classification while the protocol also allows matching on
published values; "partial" is defined more narrowly in some criteria than in
the protocol, and the criterion was followed where it had a rule; it does not
rank Source Data that contradict the Methods, and the Methods were followed; it
does not say what to do when none of a criterion's readings can give the
expected values, and a fourth was adopted as an assumption and put to a reader;
it is unclear whether `data_missing` fits data that are public only in the
supplement, as soma depth is, and those claims were blocked; filling missing
dendritic types from the paper makes a test circular, so
`fig3e-dendritic-type-by-prediction` was judged on the dataset's types alone;
five seeds are costly for a slow analysis, and the four further seeds had 50
repetitions against 500; and seeds are defined per claim, so one claim's seed
served all four classifier claims that share a simulation.
