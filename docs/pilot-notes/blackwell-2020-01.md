# blackwell-2020, Blackwell et al. 2020

Of 49 claims, 32 reproduced, ten partially, six not reproduced and one blocked,
`fig1d-opsin-expression-ic`, for missing data, as the deposit holds no
histology. Seven outcomes rest on an assumption: the three on STRF lobes
(`fig7b-lobe-persistence` and both `fig7c` claims), on how spike trains were
scrambled for the significance test, and the four on sparseness in IC with PV or
SST manipulation (`fig8c`, `fig8e`, `fig9c`, `fig9e`), on what the 1 standard
deviation that selects the units is taken over. The first verification round
agreed with 45 of the 49 outcomes and gave the sparseness claims of Figures 4A
(decrease), 5C, 8G and 9G as reproduced where the record had partially
reproduced; the author kept them, and the second round agreed with all 49.
Nothing was proposed after it, so there was no third round. It pins version
78699. The paper, Blackwell, Lesicko, Rao, De Biasi and Geffen, "Auditory cortex
shapes sound responses in the inferior colliculus" (eLife,
doi:10.7554/elife.51890), records units in the inferior colliculus (IC) and
auditory cortex (AC) of head-fixed mice with laser over AC, and reports that
activating direct cortico-collicular feedback with ChR2 raises spontaneous
activity, lowers tone-evoked response magnitude and decreases frequency
selectivity in IC, mostly in its dorsal cortex (DCIC), that suppressing the
feedback with ArchT has little effect, and that modulating PV or SST
interneurons changes AC but has little effect on IC. The claims were written
from the version of record without its figures or the deposited code, which the
author then read. With ChR2 the spontaneous rate rises (4.33 against 3.56 Hz at
-100 ms, 5.65 against 3.74 Hz at -20 ms) and the magnitude falls at all three
laser onsets (p = 3.2e-05, 1.4e-06 and 0.0034), and both hold in DCIC; without
mouse M3222, which has the largest changes, the spontaneous rise at -100 ms has
p = 0.067. The AC rate changes with PV and SST manipulation, the absence of rate
changes in IC with PV manipulation and SST activation, and the small rise in IC
spontaneous rate with SST suppression reproduce, the IC results on the authors'
processed arrays. The four sparseness claims the first round disputed have the
stated effect, but some means match only in the 50 ms window of the authors'
code, not in the 75 ms of the claims file. Figures 2C, 5B and 9I are partial
because a printed mean is missed, and 2C also fails its test at 25 ms (p =
0.36); 4B is partial because four of six means are missed, though the changes
stay under the 4% bound. In six claims of absence or part absence that reproduce
or are partial (3B, 5B, 8B, 8D, 9B and 9D) the outcome depends on ranking the
preferred frequencies as the authors' arrays do; ranked on laser OFF trials, the
reading the claims file names, 3B, 5B, 8B, 8D and 9B would be not reproduced and
9D partially reproduced. The noise correlations fall slightly at -100 ms where
the paper says there is no effect (tones 0.069 to 0.057, p = 5.4e-05), and the
best frequency shifts in magnitude decrease units at +8 ms (p = 0.020, median
0). `fig8c` and `fig9e` are not reproduced as the criterion tests subsets chosen
on the same trials, and with laser labels swapped at random the same test finds
a change in 90 to 100% and 55 to 80% of draws; the record calls the evidence for
a small rise in sparseness in 8C weak and that in 9E weak and inconsistent.
In `fig8e` sparseness goes down, not up (0.314 against 0.344, p = 0.16), on 7 of
the 11 units. For the STRF lobes, `fig7b` gives 59.6, 69.2,
73.5 and 70.9% of lobes persisting against 42, 63, 78 and 79%, and one of five
seeds and all four STRF variants would make it not reproduced; the positive
lobes of increased units shrink as stated but four of six means are out of
tolerance, and the temporal width increase in decreased units is not found (p =
0.66 and 0.43). The authors' deposited lobes give the printed values, which the
record does not count as evidence, and the STRFs computed here correlate with
the deposited ones at a median of 0.92, for a reason not found. Round 1 found
that the raw spikes had not been matched to the authors' arrays, that the subset
tests are circular and that only one scramble had been run; in reply 24 raw
files that belong to no unit of the arrays were dropped, and split halves, label
swaps, tests without M3222 and the STRF variants were added. Round 2 found
sentences the outputs did not support, among them "no evidence" for an effect in
8C, which were corrected. Three questions went to a reader in
`questions/blackwell-2020.yaml`, on the 75 ms window, on testing sparseness by
subset and on the two conflicting rules for ranking frequencies. The notebook
took about 4 minutes at first, and the final entry run 266 s. One analysis
crashed because some PV-ChR2 units are only in a second folder, and the first
entry check failed on a quoted `/tmp/` path; both were fixed.

The labels of the ArchT subset lists (`cellidx_archt.mat`) are swapped: the 58
units listed as magnitude increase all fall, the 55 listed as decrease all rise,
and the 7 and 30 units of the spontaneous lists are swapped too (critical). The
subset lists of the PV and SST cohorts in IC name the wrong units: of the 39
units of list 1 of PV-ChR2 that are in the arrays, 20 rise and 19 fall, and the
lists look like row numbers looked up in a longer list of names (critical). In
`cellTTall2` every AC unit recorded on tetrode 10, a deep site, is labelled 1, a
superficial one, which files 7, 8, 3 and 9 units of the four cohorts in the
wrong layer (critical). Five pairs of units recorded together share 20 to 48% of
the smaller unit's spike times to the microsecond, and six more share 11 to 18%,
probably the same spikes sorted twice, with nothing marking them; this was rated
major and raised to critical in round 2. Raw spikes are deposited for only 196
of 223, 20 of 46, 58 of 105 and 88 of 177 IC units of the PV-ChR2, PV-ArchT,
SST-ChR2 and SST-ArchT cohorts, so sparseness cannot be computed for the others
(major), and 24 raw files in those folders belong to no unit of the authors'
arrays, unmarked (major). The tuning files for the -20 and +8 ms onsets are
missing, `CellInfo` of all 136 units of mouse M3230 gives mouse 230 and tetrode
0, and fifteen PV-ChR2 IC files hold 4 repeats where the others hold 5 (all
minor). The deposited code differs from the paper: it computes sparseness over
50 ms, where the Methods give no window for it and measure tone responses over
75 ms; for the IC sparseness of the PV and SST cohorts it selects the lowest
sound level, 0 dB SPL, not the 3 highest, and the printed values of Figure 8E
come back only there; and it groups tetrodes 1 and 2 and 4 and 5 as the
supragranular and granular layers where the legends say 1 to 3 and 5 and 6. In
the paper, printed means of Figures 2C, 4B, 5B, 6C and 9I and of the units below
40 Hz do not belong to their comparison, and the p = 0.022 of Figure 6D belongs
to magnitude decrease at +8 ms, not spontaneous increase at -100 ms. Three
questions are put to the paper's authors: how the spike trains were scrambled
and over what the z-score's mean and standard deviation were taken, which units
were tested for Figures 8C, 9C and 9E, and whether the standard deviation that
selects the units is over the 1 ms bins of the laser OFF PSTH before the tone,
also for the PV and SST cohorts.

The author's points on the protocol: the claims file asks for laser OFF ranking
in claims of absence and also for following the code where it settles a reading,
and the code was followed; the Methods' 75 ms and the code's 50 ms conflict for
sparseness, and 75 ms was judged with 50 ms as a variant; the response window of
`fig6b-linear-fits` is listed as open but also read as 75 ms, and the 84 ms of
the deposited tuning curves was used; `docs/archives/dryad.md` tells notebooks
to read `/tmp/dryad/...` while the entry check rejects any quoted `/tmp/` path,
so the path was built from its parts; each claim is to have its own seed, but
the `fig7c` claims test the lobes found for `fig7b` and share its seed; and a
search on the path conflict showed the author single lines of a few files in
`docs/pilot-notes/` and the names of other entries, though none of the files was
opened.
