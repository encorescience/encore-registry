# fiorilli-2024, Fiorilli et al. 2024

Five claims reproduced on the dataset, five partially, nine not reproduced and
17 blocked: ten population decoding claims as too large to run, the six
GLM claims aligned on the nose poke for reward (NPR) as methods underspecified,
and `v2l-object-a-preference` for insufficient metadata. Five outcomes rest on
an assumption: the two `fig5f` claims and `v2l-object-auroc-control` on the
GLM test read as an empirical permutation test, `fig3e-v2l-touch-suppresses-light`
on a window that starts at the light onset, and `fig9a-licking-defines-iop` on
the tests the claims file names, as the paper gives none. The first
verification round agreed with 34 of the 36 outcomes and gave
`fig2e-per-post-npr-preference` as not reproduced and `fig9a-licking-defines-iop`
as partially reproduced where the record had partially and not reproduced; the
author took both, and running the permutation test the verifier found unused
moved the two `fig5f` claims from blocked to not reproduced and
`v2l-object-auroc-control` to reproduced. The second round agreed with 35
outcomes and held that `fig3e-v2l-touch-suppresses-light` should be not
reproduced; the author proposed that change, and a third round reviewed that
one claim and agreed. It pins version v1, the only published version and the
one the paper cites. The paper, Fiorilli, Marchesi, Ruikes, Huis in 't Veld,
Buckton, Quintero, Reiten, Bjaalie and Pennartz, "Neural correlates of object
identity and reward outcome in the sensory cortical-hippocampal hierarchy:
coding of motivational information in perirhinal cortex" (Cerebral Cortex 34,
bhae002), records tetrodes in S1BF, V2L, PER and HPC of 4 rats that
discriminate two objects by sight, touch or both, and reports better
performance with both senses, light and touch responses by area, object
identity coded by V2L cells and populations, briefly by S1BF populations in
touch and by HPC populations across modalities after the NPR, and PER coding of
choice side and trial outcome while the rat waits for reward. The claims were
written from the version of record and Supplementary Table S1; Figures S1 to
S5 were not supplied, the paper links no code, and the formula of its z-test
for proportions is missing from the text. The behavioural claims reproduce
(T(24) = 14.03, 15.29 and 26.07 against 0.5; F = 28.63 where the paper has
31.37), and CA1, CA3 and DG do not differ, on rat-16's units only. The dataset
holds 25 sessions, not 27, and single units by the Methods' criteria are S1BF
88, V2L 129, PER 302 and HPC 124 against 91, 279, 191 and 179. PER cells peak
during sampling above chance (13.9% of 302) where the paper finds no
preference, S1BF shares PER's preference for the second after the NPR at a
higher fraction (25.0%), PER is modulated by light (14.2% for V > T) and V2L
and PER by touch, and PER cells carry choice side at 93 of 100 steps of the
turn. With VT trials aligned on the light, V2L suppression of light responses
by touch is 2 of 33 cells, not significant; from the start of sampling it
would have been partial. S1BF and HPC respond to touch at about twice the
paper's fractions, and the S1BF touch-onset result (36.4%) is not shown to be
a touch response, as the mean rate shows none and the significant units split
16 up and 16 down. Under the adopted GLM test V2L is 8.5% in both visual and
tactile trials, not above chance, and HPC codes object above chance (12.1% and
15.3%); the test is conservative, as with 500 permutations a unit needs at
least 2 bins at the floor of 0.002. For the six NPR-aligned GLM claims, p from
Z under the normal flags 83 to 94% of units with shuffled labels, and
empirical p values would need about 26,000 permutations per unit and
predictor. One random-forest fit takes 0.107 s, so fig6a needs about 43 h on 4
cores and fig7b about 75 h, and a reduced run for V2L in visual trials alone
(0.6 h) would not fit beside the notebook's 28.9 minutes. Round 1 found that
the permutation test was never called, that VT trials were aligned on the
start of sampling though the Fig. 3 legend aligns them on the light, that the
area labels were not checked against the data descriptor, that the noise
trials of the dataset's loader were kept, that first licks were not bounded to
the trial, that the clock shared by the video frames and the spikes was not
checked, and that a reduced decoding run was feasible; in reply the test was
run, the light-onset alignment, noise-trial variants, per-rat tables and
bounded licks were added, and findings 8, 9 and 10 were written. Round 2
found the fig3e assumption unreasonable and sentences the outputs did not
support, among them stale decoding costs, a wrong noise-trial count and a
fig10g note that hid a significant error-up majority (14 against 5), which
were corrected. The author's session took about 3 h, and the notebook ran in
17 min at first, with peak memory around 2 GB, 41 min after round 1 and about
46 min at the end. The protocol's data proxy route returned 504 for every
dataset, so files were read through the bucket route, and a first GLM version
took 21 min until it was vectorised. In the second revision the EBRAINS data
proxy did not answer from 12:16 to 15:20 UTC, so the entry was not re-run, and
the changes written then (a five-seed light-onset run, a clock check for fig4e
with touch onsets shifted by -0.5 to +0.5 s, a table of missing licks, a
printout of the permutation floor and fig10 on the bounded IOP) were not kept.

The units' areas cannot be settled from the files (major): 247 of rat-27's 288
units have area 'unkown' and carry only a tetrode name, rat-16 gives its areas
in another field that includes areas outside the paper's four, and the
tetrodes with units per area do not match the data descriptor's Table 1
(rat-14 has PER units on 8 tetrodes where it lists 4, rat-26 on 12 where it
lists 2, rat-27 on 11 where it lists 8, and rat-26 and rat-27 have units on
hippocampal tetrodes where it lists none), so every per-area count and
analysis depends on which is right. Under the files' labels the rats have 252,
496, 177 and 288 units against Table S1's 252, 556, 245 and 203, and counting
rat-27's per and peri tetrodes as V2L brings the area totals close to the
paper's (major). The dataset holds 25 sessions (rat-14 7, rat-16 10, rat-26 4,
rat-27 4) where the paper reports 27, and which two are missing is not said
(major). The sample_start event marks the earlier of the light and the first
touch, which in VT trials is the first touch in 65% of trials, with the light
following by up to 0.73 s, and neither the files nor the descriptor say so; in
this attempt it decides the outcome of fig3e (major). The object column holds
-2, -1, 1 and 2 with no description, so the paper's object A cannot be
identified (major), and round 1 noted that code -1 is correct on the left in
every session, so the code marks the rewarded side, not object A or B. The
session files are pickles of neo 0.8 objects that current neo cannot unpickle,
and the dataset's own loader needs Python 3.7 (minor). The dataset's loader
flags 251 of 3248 trials as noise trials, which the paper does not mention;
they were kept, and leaving them out changes no outcome. Three questions are
put to the paper's authors: how the GLM's Z statistic was formed and in what
unit the rate entered it, the extent of the warped time axis of Fig. 2c to 2e,
and whether the light-onset window of Fig. 3d and 3e started at the start of
sampling or at the light. Two questions went to a reader in
`questions/fiorilli-2024.yaml`, whether the fig3d and fig3e criteria should put
the window at the light onset.

The author's points on the protocol: the data proxy's `/public/datasets/<id>`
route in `docs/archives/ebrains.md` returned 504 for every dataset while the
`/buckets/d-<kg_id>/<file>` route served the same files, and the document
should name it; it does not cover a test whose unit of input changes
significance, and the chance-level rule was extended to every claim resting
on the same GLM selection; it does not say whether derived extracts may be
cached on disk during development, and they were cached and deleted; its rule
against bold conflicts with bold labels in notebook headers, which were
removed; it is unclear whether an outcome is seed sensitive when a sub-result
changes with the seed but the outcome does not, and `seed_sensitive` was set
false with the per-seed values in the notes; and the fig2 criterion fixes an
axis whose epoch shares match the implied chance levels, which the data cannot
satisfy, so an 8 s axis was used and the mismatch reported.

---

The behavioural result held up: rats told the objects apart by sight, touch or both, best with both. The central coding findings could not be tested: population decoding of object identity, including in hippocampus across modalities, was too costly to run, and perirhinal coding of choice and reward outcome rests on a GLM test the Methods do not describe fully enough to match. Single V2L cells did not code object identity specifically in vision (8.5% of cells in both visual and tactile trials). Several sensory claims held only in part; perirhinal cells responded to light and touch, and to choice side during the turn, where the paper found none. Per-area results rest on area labels the descriptor contradicts.

---

`targets/dandisets.json` has no entry for EBRAINS:AM91-2D, so I couldn't check whether CatalystNeuro converted it. The notes don't say either way.
