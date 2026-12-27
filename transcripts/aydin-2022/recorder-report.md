````markdown
# aydin-2022, Aydin et al. 2022

Seventeen claims reproduced on the dataset, six partially, three not reproduced
and none blocked, so every claim could be tested. Nine outcomes rest on an
assumption, most because the paper names no measure or threshold for the
statement. The first verification round agreed with 25 of the 26 outcomes and
gave `figs1c-dip-in-inter-rbc` as partially reproduced where the record had
reproduced; the author took it. The second round agreed with all 26 and nothing
was proposed after it, so there was no third round. It pins Zenodo record
5804933 (version 1.0.0). The paper, Aydin, Verdier, Chaigneau and Charpak, "The
oxygen initial dip in the brain of anesthetized and awake mice" (PNAS,
doi:10.1073/pnas.2200205119), measures capillary pO2, red blood cell velocity
and flow and mitral cell calcium in olfactory bulb glomeruli during odor, and
reports a small initial dip in pO2 in the most sensitive glomerulus of
anesthetized mice, in half of the mice and with a delayed flow response, a
slightly larger dip without oxygen supplementation, and no dip in capillaries
or tissue of awake mice. The claims were written from the open access full
text, the SI Appendix and the paper's scripts
(alike-aydin/InitialDip_AydinEtAl), without sight of Figures 1 to 5. The mean
dip is 0.260 SD (paper 0.26), and 7 of 14 mice have one, the same seven as in
the paper. Both depend on choices the paper does not discuss: with the two end
points of the dip window counted the mean dip is 0.190 SD, outside the
tolerance, and with one baseline window for all sessions 8 or 6 mice have a
dip. The dip is 0.331 SD with and 0.467 SD without oxygen supplementation, but
it is deeper without in only 5 of the 10 mice, and three of four variants leave
a tolerance. Mice with a dip have a longer flow delay (p = 0.0005), but of
their delays of 1.61, 1.79 and 1.91 s two lie above the reported 1.2 to 1.6 s
even when it is widened by 10%, so that claim is partial. The dip between red
blood cells falls from 0.267 to 0.2153 SD once 26 out-of-range points are
removed, and is then significant under one reading of the baseline but under
the other with only 1 of 5 seeds. Without oxygen supplementation resting pO2
falls and velocity and flow rise, with the printed p values. The other partial
claims are the calcium response's order by concentration, which holds by area
and not by maximum, the reduced and the slower vascular responses without
oxygen, where the two readings of each disagree, and the tissue pO2 increase,
seen in 8 of 9 glomeruli. In awake mice the capillary value is 0.011 SD below
baseline; the tissue value, 0.135 SD below, is not significant by the
criterion's test but is by the bootstrap of the paper's scripts (P = 0.003 to
0.004), and three of the nine glomeruli have a dip of their own. Of the claims
not reproduced, `fig1a-most-sensitive-glomerulus` fails because every other
region also has a higher maximum during the odor than before it and two pass 2
SD, one by 0.02, though the named region clearly stands out at 10.7 SD, and
`fig1ef-no-obvious-dip` fails at 6% on a bin at -6.61, below zero and just
below the lowest baseline bin (-6.53). `fig5b-calcium-unchanged-by-lesion`
gives R2 of 0.51 and 0.48 against a threshold of 0.873 taken from Figure 1C,
which is no evidence of a change: shuffling the acquisitions before and after
the lesion gives a median of 0.46 to 0.48, and none of 10,000 shuffles reaches
the threshold. Round 1 found that the removal of points decided the inter-RBC
claim, that the mixed baselines had not been checked for Figures 1F and 2B,
that the tissue result depends on how the baseline is pooled and that a low R2
is weak evidence; in reply the variants, a control for the removal, the
shuffles and a simulation of false positives were added. Round 2 found
sentences the outputs did not support, among them that adding mouse M1512 does
not change Figure 4G, when it would make that claim partial, which were
corrected. Whether SciPy's sigmoid fits equal MATLAB's stays open. The author
asked a reader no questions. The author's work ran from 10:35 to 11:19 UTC and
the notebook takes about 2 minutes. During development a few downloads returned
error pages and one onset fit crashed on missing values, and the first full run
of the first revision stopped on a gateway timeout from Zenodo, after which a
retry was added.

In `awakeData.mat`, tissue pO2 acquisitions d30 and d31 of mouse 1951 on 20 May
2021 hold the same trace at all 281 points while their calcium traces differ
(correlation 0.07), so one recording is stored as two and the pO2 of one
acquisition is missing (critical); the effect here is small, with a mean tissue
dip of 0.135 SD with the trace counted once and 0.147 SD with it counted twice.
In session M1449_090221, which the paper does not use, one flow acquisition is
identical between the two capillary ends in two odor conditions, while their
pO2 differs by 25 to 36 mmHg at its largest; this was rated major and raised to
critical in round 2. The stored Delta and ZScore traces use a baseline of 5 to
10 s in 8 of the 17 main sessions and of 1 to 10 s in the other 9, where the
Methods say the first 10 s, and nothing says that sessions differ (major). Four
sessions with names ending in _Flow repeat recordings of the sessions of the
same names without it, which nothing says, so pooling all sessions counts them
twice (major). The record does not describe its files: the odor concentration
is coded as a voltage that only comments in the paper's scripts tie to a
percentage, and the labels of the awake recordings and the layout of the
matrices are not explained (major). Calcium before the lesion is there for
three glomeruli, where the legend of Figure 5B says four (major), and part of
the calcium after the lesion of mouse 1952 is filed under 21 July 2021 with
acquisition numbers among those of the tissue pO2 of 23 July, consistent with a
wrong date that the files do not settle (major). Some resampled traces run past
the end of the recording with extrapolated values up to 10^13, and 56 of 27,237
pO2 Inter RBC points differ from both neighbors by more than 100 mmHg, the size
of change the Methods give for removing points (both minor). In the paper, the
printed p values of SI Appendix Figure 1D come from groups other than those of
Figure 2B, and that of the flow onset in Figure 4E (0.11) from averaging a
session with oxygen into mouse M1514's condition without it; neither changes a
conclusion. `Fig5.m` overwrites one glomerulus, loads the same recordings twice
and leaves a column of zeros in its calcium panel, the scripts' bootstrap is
not the one the Methods describe, and three sessions with 6% ethyl tiglate, a
capillary-end session and mouse M1512 are left out of figures with no reason
given. Eleven questions are put to the paper's authors, among them what counted
as a response, a dip, an increase and unchanged calcium, which measures of
response size and of "slower" were used, whether the end points belong to the
dip window, which bootstrap was run, which points were removed as out of range
and why seven of the 25 averages were not fitted.

The author's points on the protocol: `check` bans image-reading calls, but the
raw photon data here are PNGs, which were decoded with `imagecodecs`; the MD5
of a zip cannot be checked when its members are read in place, so each member's
CRC-32 was checked and the listed MD5 recorded; the criterion of
`fig4f-vascular-responses-slower` gives no outcome when its two readings
disagree, and partial was recorded as an assumption; it is unclear whether
`assumed` applies when the criterion itself lists choices the paper never
makes, and it was set wherever the paper gives no measure or threshold, even if
all readings agree; any duplicated recording counts as critical however small
its effect, which was followed for the tissue trace; and there is no full
example of a README or record, so the `fouke-2025` files were used for format
only.
````

Summary (`summaries/aydin-2022-01.md`, 113 words):

The paper's main findings on the oxygen initial dip held up in this data, some narrowly. Under anesthesia, capillary oxygen in the glomerulus most sensitive to the odor dipped slightly before rising (0.26 SD on average, in 7 of 14 mice), and slightly more without supplemental oxygen; its size depends on the time window and baseline. Mice with a dip had later blood flow responses, though some delays exceeded the reported range. In awake mice neither capillaries nor tissue showed an average dip, though the paper's own bootstrap code finds one in tissue. That calcium responses stay identical after the capillary lesion was not confirmed, most likely because the recordings are too noisy.

`targets/dandisets.json` has no entry for this Zenodo dataset, so there was no `catalystneuro` field to read, and the notes say nothing about a CatalystNeuro conversion.
