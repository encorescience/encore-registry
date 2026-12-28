# chandak-2023, Chandak et al. 2023

Twenty-one claims reproduced on the dataset, nine partially, four not
reproduced and one blocked for missing data; the two claims that use outside
inputs (`with_inputs`), `fig1d-vapor-pressure` and `supp7-chemical-features`,
are counted apart and both reproduced, on the vapor pressures and spectra that
the deposit itself holds. Three outcomes rest on an assumption:
`supp5a-on-off-strength`, `supp6-manifolds-in-behaving-locusts` and
`fig10c-odor-ensembles`. The first verification round agreed with 36 of the 37
outcomes and gave `fig3b-dendrogram-on` as partially reproduced where the
record had reproduced; the author changed it to not reproduced, as the
criterion's partial outcome allows one misplaced odorant and three are, and
lowered `fig6b-cross-learning` and `fig6cd-reward-timing` to partially
reproduced, although the verifier had agreed with them. The second round agreed
with 36 and held that `supp6-manifolds-in-behaving-locusts` should be not
reproduced where the record had partially reproduced; the author proposed that
change, and a third round reviewed that one claim and agreed. It pins version
1, the only version. The paper, Chandak and Raman, "Neural manifolds for
odor-driven innate and acquired appetitive preferences" (Nature Communications,
doi:10.1038/s41467-023-40443-2), scores the palp-opening responses of 26
locusts to 22 odorants, records 89 projection neurons (PNs) with the same
odorants, and conditions locusts with a reward during (ON) or after (OFF) the
odor. It reports that ensemble PN activity predicts innate preference, that
locusts trained with any of four odorants respond to hexanol and isoamyl
acetate and hardly to benzaldehyde and citral, that a linear map from PN
activity gives the palp-opening dynamics, and that appetitive and
non-appetitive responses lie on separate manifolds. The claims were written
from the version of record, its supplement and the peer review file; the main
figures were not supplied, so the expected values of Figures 5b, 6 and 7 come
from the peer review file and may differ from the published panels. The
authors' code is in the deposit; for the PN response classes, Figure 3b and
Supplementary Figure 6, where it departs from the Methods, the Methods decide
and the code is shown as a variant. The preference classes, the ON- and
OFF-regressors (R2 0.725 and 0.490 against 0.726 and 0.489), their stable and
weakly correlated weights, the ON and OFF conditioning, all twelve palp-opening
dynamics correlations and the Hebbian model reproduce, the regressors only with
the single trials and z-scored inputs of the script and the Hebbian model only
with a mean update and counts per bin. `fig1f-monte-carlo-converges` holds only
when the index is averaged over 100 subsets before R2 is taken, which passes
from one or two locusts up and is hardly a test; with one R2 per subset it is
0.921 at 18 locusts and stays above 0.95 only from 21. `supp5a-on-off-strength`
matches 0.42 as R (0.418), not as R2 (0.174). In the partial claims, ON and OFF
responders rise with valence but inhibition does not grow as odorants become
less appetitive, the PN counts of Figure 2 match only in part, OFF weights
applied to ON activity give 0.278 against 0.156, five of six cross-learning and
six of seven reward-timing fractions match with the 8 s window, the six models'
weights are similar but split 45 positive and 44 negative against 21 and 19,
and no cut gives four clean clusters. Not reproduced are the dendrogram of
Figure 3b, which separates appetitive from unappetitive odorants only when the
4 s before the odor are subtracted, as the script does and the Methods do not
say; the manifolds in behaving locusts, where the Methods' baseline gives a
first variance of 24.19% against a lower limit of 24.84 and the separation
falls after training in the OFF period, while the script gives all four
variances exactly; the link between palp opening and neural similarity, where
one of four correlations is positive and significant; and the absence of a sex
difference at P > 0.1, where linalool gives P = 0.070, as the paper's own
Supplementary Figure 1a implies. Repeated presentation of hexanol could not be
tested. Round 1 also found that the search for those data was incomplete, that
`supp2a-error-falls-with-pns` stopped at 100 steps and that many PN claims had
not been rerun without the eight suspect PNs described below; in reply the
search was extended, fits with 10,000 steps were added and the claims were
rerun. Round 2 found sentences the outputs did not support, among them that no
outcome changes without those PNs, which were corrected. Two questions went to
a reader in `questions/chandak-2023.yaml`: whether the averaged reading of
Figure 1f should count, and a slip in the number of training paradigms. The
author's work ran from 06:08 to about 07:12 UTC, and the notebook ran in 400 s
at first and 681 s at the end. The paper's Source Data file could not be read
in full, because of server errors and time-outs, so whether it holds the
repeated-presentation data is unknown.

PNs 53 to 60 have nearly the same spike trains for hexanol and isoamyl acetate,
trial by trial in 50 ms bins (correlations 0.858 to 0.995; 7 of 10 trials of PN
56 and 3 of PN 53 are identical), where no other PN and pair of odorants
correlates above 0.254, so one of the two arrays appears to hold the other
odorant's recording (critical). The files do not show which is right. Without
these PNs the script's version of the Figure 3b clustering no longer separates
the appetitive odorants, and the variance of the first three components of
Figure 3a rises from 32.02 to 33.32%, past its limit of 33, which would make
that claim partially reproduced. The palp-opening scores of the 20 naive
locusts given hexanol six times are not in the deposit (major). No file says
which locust each PN comes from, or which of the 20 columns of the
behaving-locust files are the 10 hexanol-trained and the 10
benzaldehyde-trained animals, so no PN result can be checked by animal and the
two training groups cannot be told apart (major). Only 2 of the 89 PNs meet the
Methods' baseline rule as written, and 73 do when the ten trials of an odorant
are averaged first; spike times are deposited for 17 of the 89 PNs, the others
existing only as counts per 50 ms bin; and the deposit does not describe its
variables, so the bin width, odor time, frame rate and odorant order can be
read only from the scripts, and the 18 NMR rows have no odorant names (all
minor). In the authors' code, the 21 positive and 19 negative weights of Figure
8 come from averaging stored vectors of which three of six are in another order
of PNs (PN by PN the average gives 24 and 22); the response classification, the
preference index, the Figure 2e measure, the regression and the palp threshold
depart from the Methods; the regression script stops at 100 steps where the
stored results need about 10,000; 14 of the 18 NMR spectra are paired with
another odorant's score, which does not change the conclusion; and the errors
of Supplementary Figure 2a appear to be ten times too small. In the paper, the
two p-values of Supplementary Figure 4 seem to be exchanged, and the 11 PNs
said to respond to ten or more odorants fit more than ten. Seven questions are
put to the paper's authors: how inhibition is judged and what makes a PN tuned
like PN B, the window and threshold of a palp-opening response, whether a
baseline is subtracted before the clustering, the measure of response strength
in Supplementary Figure 5a, the measure of overlap in Supplementary Figure 6b,
the length of the pre-stimulus period of Figure 10c, and the template and curve
in each panel of Supplementary Figure 8.

The author's points on the protocol: the authors' code sits inside the dataset,
where the reader could not see it, so no criterion reflects it, and the Methods
were followed first with the code used only where they are silent; it does not
say what to do when the code uses a reading the criterion does not list, as for
the palp window of Figure 6; it has both the rule that any reading may match
and the rule that all must agree, and the first was used for readings the
criterion names and an assumption for details the author found; `with_inputs`
claims may have their inputs in the deposit, and the claims file was left as it
was; a criterion may define no partial outcome, as for
`fig2e-single-pn-valence-correlation`, and the protocol's general definition
was used; heavy resampling under five seeds is costly, and fewer draws were
used for the four additional seeds; and no finding kind fits one condition
holding another's data, which was recorded as `other` and rated critical.

---

Most of the paper's main findings held up in this data. Projection neuron activity during the odor predicted locusts' innate preference for left-out odorants (R2 0.725), and a fitted linear map matched the learned palp-opening dynamics. Training with hexanol or isoamyl acetate produced responses to the trained odorant, training with benzaldehyde or citral did not, and cross-learning to the first two held, with nearly all fractions matching. Separate appetitive and non-appetitive manifolds held only in part: responses were more alike within groups, but clustering gave no clean split, and the published dendrogram needs a baseline subtraction the Methods omit. Reduced manifold overlap after training failed for the period after the odor, under an assumed overlap measure.

---

Two points outside the files:
- **CatalystNeuro field:** `targets/dandisets.json` has no entry for this dataset. I used its entry in `targets/figshare.json`, where `catalystneuro` is empty, so the notes do not have the conversion sentence.
- **Extra source:** I also read `questions/chandak-2023.yaml`, which the attempt record cites, to describe the two reader questions.
