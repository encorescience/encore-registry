# dimitriadis-2018, Dimitriadis et al. 2018

Fourteen claims reproduced on the dataset, three partially reproduced, two not
reproduced and four blocked, all four for missing data; the four claims on the
acute CMOS recordings in the authors' Google Drive folder (`data: elsewhere`)
are counted apart, all reproduced. Three outcomes rest on an assumption:
`fig7b-adjacent-electrodes` and `fig7b-example-peaks`, that Kilosort4 and its
"good" label stand in for the paper's Kilosort with curation by hand, and
`fig6b-self-similar-regions`, that the DBSCAN rule the Methods give for the
video applies to the firing-rate embedding. Both verification rounds agreed
with all 27 outcomes, and nothing was proposed after the second, so there was
no third round. CRCNS gives hdr-1 no version, recorded as `unversioned`; the
record also lists EBRAINS 1YN8-1J4, version v1, as a primary dataset. The paper,
Dimitriadis, Neto, Aarts, ... and Kampff, "Why not record from every electrode
with a CMOS scanning probe?" (bioRxiv, doi:10.1101/275818), records with the
NeuroSeeker CMOS probe in anesthetized and freely moving rats and with a
256-channel ultra-dense probe, and reports more than 1000 units at once across
seven regions with one shaft, noise in the brain close to that of a passive
probe, firing changes around nose pokes, and a loss of units and of structure in
t-SNE embeddings when electrode density is lowered. The claims were written from
the preprint version posted March 24, 2020, its supplement and the authors' code
at commit f138cf5. hdr-1 holds only the ultra-dense survey, four of the 27
claims. The claims file names no deposit for the chronic recordings, but the
author found them in the EBRAINS deposit by the paper's authors, which made 15
claims testable; these start from the authors' curated sorting and deposited
t-SNE embeddings, and neither the sorting nor the t-SNE was run again. The unit
totals are within 3.8% of Table 1 and exact in Animals 2 and 3, the factors of
unit loss at 16 times lower density are 6.88 for all units and 19.05 for single
units summed over animals, and all twelve shares of Table 2 are within 10%.
Several reproduced outcomes are thin: in `units-seven-regions` the zona incerta
holds 3 and 1 units of Animal 2's 1172 and 1147, `fig6b-self-similar-regions` is
weak, with 0.983 against 0.977 in Animal 3, where "lost" is not shown, and
`fig6c-six-of-72-clusters` turns on one ratio of 0.5398 at a cut-off of 0.54 and
gives 6, 5, 5, 6 and 5 over the five seeds. The CMOS noise values (10.15 and
12.01 uV with 2 and 12 groups, 11.65 and 12.54 uV with external and internal
reference) match only in the paper's scale, a factor of 1171.87; at the gain of
1000 the deposit states they are outside the tolerance. `spike-spread-40-electrodes`
is not reproduced, as none of 24 combinations of reading and session puts spikes
on 10 to 50 electrodes with most on at least 40, and
`fig4-order-across-animals` gives three different orders of the six shared
regions (Kendall tau -0.60, 0.33 and -0.73). `fig4-poke-time-and-regions` is
partial because Animal 1 has significant points in one or two of seven regions,
and `pca-variance-explained` because average rates give 23.1% and 49.3% against
13% and 33%, with only the direction holding. `fig7b-example-peaks` matches two
panels of four in the final run, and random places match two or more in 33 to
36% of draws, so the evidence is weak. The impedance and the noise of the
ultra-dense probe in saline, the comparison of the two probes in saline and the
count of probes removed intact are blocked. Round 1 found that only five of the
ten candidate recordings for Figure 7B had been sorted, that the noise reading
of the spike spread covered one animal, and that the scale of the CMOS noise,
the PCA variant and the fragile Figure 6 results had to be stated; in reply all
ten were sorted, a stricter set of units was added, the noise reading was
extended to all three animals and the single notebook was split into three.
Round 2 found that the text on Figure 7B contradicted the output it reviewed,
which matched three panels; the sorting gives slightly different units on
different machines, and the notes now give both sets of numbers. An early run
failed after 19 minutes when a sorting worker died, probably from lack of
memory, and the author's final run took 46 minutes. In the first revision the
acute notebook failed on Google Drive's daily quota, and it ran in full before
round 2. In the second, the first clean run failed when a sorting cell passed
the limit of 3600 s, and in the run kept the survey notebook took 72 minutes,
over the protocol's 60.

hdr-1 does not say which electrodes are non-functional, although the paper says
16 of 255 are (major); the authors' code lists the 16 channels, and they are the
quietest of nearly every recording (4 to 5 uV against 8 to 15), so a user would
take them for good ones. In the EBRAINS deposit, "Data sets used.docx" says to
use the denoised sorting for Animal 1 day 7, but only 102 of its 2240 templates
are labelled as units, while the sorting in Analysis/Kilosort has 840 and matches
Table 1 (major). Files there above about 1 GB are served as a JSON list of pieces
under the file's own name, which the user must join (major). The hdr-1
recordings last 17.3 to 31.6 minutes, where the paper's table says 30 minutes
each, and the file names of CoP1, CoP2, CoP3 and St2 end in _int16, which
DataSummary.xlsx does not have; the saline recording and the impedances behind
Supplementary Figure 5 are not in hdr-1; and Animal 1's labels give 1155, 840 and
868 units against Table 1's 1113, 831 and 848 (all minor). In the paper, the
Bonsai workflow deposited with the acute files multiplies volts by 1171.87 where
a gain of 1000 calls for 1000, so the CMOS noise values look about 17% too high;
the 13% and 33% of variance come out only when each neuron is reduced to fired or
not in the window, as the code does, and not with the average rates of the
Methods; and Sparse long is a reduction by 4 in the Results and by 8 in the
legend of Figure 5, where the deposited channel maps have 360 of 1440 electrodes
in Animals 1 and 2 and 296 in Animal 3. Seven questions are put to the paper's
authors: whether the gain differed from 1000, which matrix was used for the
published embeddings, which recordings, units and sorter settings are behind
Figure 7B, the rule for an electrode that shows a spike, whether the video's
DBSCAN rule and the cut-off of 0.54 were used for Figure 6, how the order of
regions was compared over animals, and how the 83 pokes of Animal 1 and the 100
of Animal 3 were chosen.

The author's points on the protocol: the claims file gives `data: dataset` for
the chronic claims but names no deposit, and the EBRAINS one was used and listed
with the claims file left unchanged; Google Drive files and CRCNS data have no
version to pin, and file ids and dates or MD5 sums were recorded; the archive
page describes opening zips in place, but hdr-1 is `.tar.gz`, which can only be
read forward and was streamed; it does not say whether an authors' curated
sorting may replace a new one, which was done and recorded as a deviation; five
seeds are costly for a spike sorter, and all five were run on one recording per
region only; it defines no outcome for a variant that matches when the main
method does not, and partial was chosen for the PCA as the ordering holds;
correcting `runtime_minutes` after a run invalidates that run; and `lock` keeps
old hashes from an existing lock file, which broke the torch install until the
file was deleted.
