# shalamberidze-2025, Shalamberidze et al. 2025

Twenty-eight claims reproduced on the dataset and two partially; none is not
reproduced and none blocked. Twenty-six outcomes rest on an assumption, because
the paper leaves open how power and Pepisode were computed, which sensors stand
for Fz, Pz and the frontal pairs, and which priors its Bayes factors use, and
the possible readings give different outcomes. Both verification rounds agreed
with all 30 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 1.0.0; 1.1.0 was read only to see which problems it
fixes. The paper, Shalamberidze, Nash and Caplan, "Rhythmic activity in
resting-state EEG predicts trait anxiety" (Imaging Neuroscience,
doi:10.1162/imag.a.44), records four one-minute phases of rest, eyes open and
eyes closed in turn, with a 256-channel net, and reports that more theta and
less alpha at Fz with eyes open predict higher BIS scores, both as oscillations
(Pepisode) and as power, that parietal alpha power explains less of the
variance, and that greater lateral frontal alpha asymmetry (F8-F7) in
oscillations goes with lower BIS scores.
The claims were written from the full text without the figures, and the paper
links no code. Every claim could be tested, on the authors' cleaned recordings
of 51 participants, 46 of them with BIS. The Fz oscillation model has R2 = 0.330
and adjusted R2 = 0.265 against 0.32 and 0.26, with beta 0.331 for theta and
-0.458 for alpha with eyes open against 0.33 and -0.46. Power is taken as log10
power averaged over the whole 60 s, which is not the first reading of the claims
file; it was chosen because it gives nine printed betas that no claim tests
within 0.003, and it also gives the four power betas of Table 4, which took no
part in the choice. Under the first reading five claims would be partial and
two, `pz-power-model` and `combined-theta-fz-bayes`, not reproduced. No reading
of the Pepisode background fit gives the printed values to rounding, so the
first was kept. `combined-theta-fz-bayes` is partial because theta at Fz is the
only predictor with a Bayes factor above 3, as in the paper, but at 3.77 against
3.26 with a tolerance of 0.326, and `table3-alpha-eo-pz-correlations` because
the correlation with STAI trait has p = 0.051. Both Table 5 claims reproduce
only with asymmetry as the plain difference, right minus left; with the
Methods' formula the correlation with BIS is -0.004. `fig3-reliability-plateau`
meets its criterion, but so do all 200 shuffles of the BIS scores between
participants, from 30% or 50% of the data. Round 1 found that the power reading
was chosen by its fit to coefficients of the tested models, that the plateau
test hardly discriminates and that eyes-open theta at Fz rests heavily on one
participant; in reply the Table 4 check, the shuffles and the models with each
participant left out were added. Round 2 found that the conclusions did not say
what happens without the four participants with BIS who exceed the paper's own
limit of 20% of components removed, and that some sentences were unsupported or
incomplete; these were corrected, and the notebook now shows that five claims
would not be reproduced without the four, among them
`fz-osc-eyes-open-not-closed` and `pz-osc-model-not-significant`. The outcomes
stand, as the paper's 46 participants include them. The author asked a reader no
questions. The clean run took about 5 minutes and streams 15 GB, and nothing
failed in it; during development the check of the raw against the cleaned files
failed for five participants, which is how the cut recordings below were found.

In five participants (sub-1033, sub-1034, sub-1052, sub-1061 and sub-1075) the
cleaned recording lacks the first 6.0 to 31.3 s of the raw one and nothing says
so, so the onsets in `events.tsv`, which fit only the raw files, place their
phases up to 31.3 s too late in the cleaned data; the beeps stored in the
cleaned `.set` headers are right, and the analysis uses them (major). The
cleaned files do not say which sensors were interpolated (major). The headers
show it indirectly: a median of 30% of the 256 sensors were filled in, and more
than 20% in 49 of the 51 participants, where the paper says participants with
more than 20% bad electrodes were excluded. Pz is interpolated in 41
participants and Fz in 16, so the Pz results rest mostly on signals estimated
from other sensors. `phenotype/bis.json` and the README describe the BIS scores
as coming from the RST-PQ, but they are those of the seven BIS items of the
BIS/BAS scales, as the paper says (major, fixed in 1.1.0). The other findings on
the data are minor. `phenotype/tipi.tsv` holds emotional stability, the mirror
image of the paper's neuroticism, without giving the direction, which 1.1.0
adds. The licence is CC0 in `dataset_description.json` and CC BY 4.0 in the
README. The README does not say that the paper recorded 69 participants and left
some out. Five of the 51 are above the paper's limit of 20% of components (20.2
to 31.4%) when each sensor in the ICA counts as one component, and three if
there was one component fewer. In the paper, the theta results rest on one
participant, sub-1033, whose eyes-open theta Pepisode at Fz is 0.242 where the
next highest is 0.107; without this participant eyes-open theta at Fz is not
significant in the Fz or the combined models (p from 0.080 to 0.138), its Bayes
factor in the combined oscillation model falls from 3.77 to 1.06, and the paper
reports no check of influential participants. The Methods define asymmetry as
ln[R] - ln[L], while the oscillation values of Tables 4 and 5 match the plain
difference. The unstandardised coefficients printed for the Fz power model
(17.26 and -15.26) do not fit Table 1, where the computation that gives the
table gives 15.26 and -16.86. The notes of Tables 1 and 2 give p = 0.013 for the
Pz power model and the text 0.037, which the data support. The Methods list BIS
item 2, but the items in 1.1.0 show that the scores use item 1 in its place. The
questions put to the paper's authors are whether power was averaged as log power
over the whole 60 s, which frequencies, shoulders, background fit, reference and
sensors were used, whether the asymmetry of oscillations was the plain
difference, how the segments of Figure 3 were drawn and its plateau judged,
which priors were set in JASP, and how the 20% of components was counted.

The author's points on the protocol: it does not say whether printed values that
no claim tests may be used to choose between open readings, which was done with
the result shown under every reading; adopting the best-supported choice can
conflict with the order of readings in the claims file, and the evidence was
followed with both results recorded; it does not say how to combine readings
when several details are open at once, and they were varied one at a time, with
a full grid to identify the power reading; the severity table lists events on
different clocks as critical, but the cut recordings were rated major because
the cleaned headers hold the right times; it asks for the checksum of every file
read in the notebook header, and with several hundred files they are printed in
the data check; pinning the newest version conflicts with this run's instruction
to use 1.0.0, which was pinned; and it has no rule for a claim that rests mostly
on interpolated signals, and those claims were tested with this noted in their
deviations.
