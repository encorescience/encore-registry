Both files are written and nothing else was changed. This dataset has no entry in `targets/dandisets.json`. Its entry is in `targets/zenodo.json`, where the `catalystneuro` field is empty, so the notes carry no conversion sentence.

**`docs/pilot-notes/schoppik-2017-01.md`**

# schoppik-2017, Schoppik et al. 2017

23 claims reproduced on the dataset, none partially, none not reproduced and
nine blocked, seven for missing data and two for insufficient metadata. Eight
outcomes rest on an assumption: four on the light responses, that they are
judged at the 100 ms flash or, for `text-panneuronal-smaller`, that the
comparison is with the fish of Figure 7B, and four on the model, with a time
constant of 1.5 ms and the larger of the two threshold values, as in the
deposited code. The first verification round agreed with 31 of the 32 outcomes
and gave `text-ascending-only` as not reproduced where the record had partially
reproduced; the author took it. The second round agreed with the other 31 and
held that this claim was not settled, as an image suggested a descending branch
left untraced; the author examined the raw stacks and proposed blocked
(`metadata_insufficient`), and a third round reviewed that one claim and agreed.
It pins record 3372782, the only version. The paper, Schoppik et al. (Journal of
Neuroscience, doi:10.1523/jneurosci.1711-17.2017), studies a genetically defined
population of central vestibular neurons in rhombomeres 5 to 7 of larval
zebrafish, and reports that most project to nIV, that activating them turns the
eyes down, that ablating them nearly eliminates the vestibulo-ocular reflex to
nose-up and nose-down tilts, that in a model larger populations encode the input
better without changing the strength of motoneuron output, and that fish that
lose them early fail to inflate the swim bladder. The claims were written from
the full text without the figures or movies; the paper links no code, but the
dataset holds some. The tracing, tilt, lesion, light and model claims could be
tested; the labeled population and its projections (Figure 1), the
electroporated neurons, the presynaptic puncta (Figure 4), the saccades after
ablation, the nIV collaterals of the sparsely labeled fish and the swim bladder
counts after early ablation (Figure 9 and text) could not. 23 of 27 traced
neurons have a collateral to nIV, which is the authors' own classification read
from their table. Laser ablation lowers the gain by a median of 96.5% in 14 fish
(94.5% in the paper, p = 0.00012), and the nitroreductase and KillerRed
ablations each separate from their siblings at p = 0.0079. At 100 ms the eyes
turn down in all 8 fish with at least 25 trials, and ablation cuts the median
peak from 4.46 to 0.22 degrees. In the model the variance explained rises from
0.153 for 30 neurons to 0.523 for 180. Several reproduced outcomes are weak or
fragile. The correlation of MLF fluorescence with the response is rho = 0.406,
just within tolerance, and 0.11 with the peak over 2 s that the Methods define;
9 of 12 sparse fish respond at 100 ms, but 8 of 12 with each fish's longest
flash, outside the tolerance; the 45 degrees/s is matched by one fish and one
filter (44.6); the model output peaks at 14 inputs and then falls, and whether
it passes as saturating depends on the threshold; the drop in variance explained
with basal activity (0.380 to 0.371) depends on the fit; and the facial lesion
and vertical movement claims are absences tested on six fish with little power.
Round 1 found that the eyes-down sign had not been checked and conflicted with
the tilt responses; in reply the author found that nose-up and nose-down had
been exchanged, corrected them and confirmed the sign on the videos, and
replaced the measure of vertical movement, which failed when the eye turns.
Round 2 found sentences the outputs did not support, which were corrected, an
assumption not marked on `fig7d-sparse-activation`, and the copied trace of
cell 17. An early sequential download failed partway and was replaced by ranged
requests with retries. The notebook ran in 502 s at first and 22 minutes at the
end, and the repository's own tests were not run, as `pytest` is not installed.

In the recordings of fish 95, 96, 109 to 124 and 126 the light channel is not on
the clock of the trials (critical): the logged 100 ms flash falls anywhere in
the 5 s of a trial, fish 114 and 118 turn by 3.05 and 2.46 degrees at the trial
start and by -0.04 at the logged light, and aligning to the light channel
removes the response. In `processed.mat` the somata of cells 12, 13 and 14 are
attached to each other's traces (critical), each 36 to 70 micrometres from its
own. The trace of cell 17 holds copies of 13 of the 14 paths of cell 16, 36% of
its points in `processed.mat`, so any measure of its arbor comes out wrong
(critical). The record lacks the data behind Figures 1, 4 and 9 and part of the
text, for which seven claims are blocked (major). Which two of the 27 traced
neurons also descend is not recorded: the traces show none, and the raw stack of
cell 15 shows a probable untraced branch (major). The type and brightness of
fish 120 and 123 differ between the table and the authors' code, whose version
gives the paper's 12 of 27 fish where the table gives 13 (major). The five
KillerRed fish and their siblings are marked "none or baseline" though the notes
of nine of them put the light exposure hours before the recording (major), and
eight lesion image folders, of three fish of Figure 5B, hold stacks named for
another fish (major). The minor findings are undescribed table columns and
fields, `num pulses` in unstated units of 10 microseconds, six facial lesion
fish where the paper has five, folder names and ages that do not match, a tilt
order that starts nose-down with a velocity channel of opposite sign to the
position, summed images that the README calls maximum projections, and no raw
stack for cells 24 and 25. The deposited code differs from the Methods. For the
tilts it uses another filter and window, with the same outcomes; for the model
it uses 1.5 ms where the text prints 1.5 s, the larger threshold where the text
says the minimum, and a basal rate of 28% of the peak where the text says 15%;
and for Figure 7D it takes the peak within 200 ms, which gives the printed 0.23
+/- 0.16 degrees. In the paper, the p = 0.41 for the gain after facial lesions
cannot come from an exact signed rank test on five fish, and the rule of 25
responses per fish is not met by most recordings of Figure 7B. The questions put
to the paper's authors cover how the 200 neurons were counted, which two neurons
are bifurcated, which five facial lesion fish were used and what the test ran
on, how the light responses were measured and compared, and the model's time
constant, threshold, basal activity and fit window. One question went to a
reader in `questions/schoppik-2017.yaml`, on the claims file's wording of the
model threshold.

The author's points on the protocol: the entry check rejects any `Image.open(`
call, even for raw camera images that belong to the dataset, which were decoded
with `imagecodecs`; it says to read only what is needed, but `tar.gz` files must
be read from start to end, and about 9 GB was streamed; it does not say whether
code inside the dataset record counts as an input, and it was treated as part of
the dataset; `text-ascending-only` has exact counts but no rule for a partial
match; it gives no rule for a count in the files that differs from the paper's
n, and all six facial lesion fish were used with every set of five also tested;
it is not clear whether the main reading alone settles an outcome when another
reading disagrees, and the main reading was taken and marked as assumed; it asks
for a printed number behind every conclusion, which judgements by eye such as
the swim bladders lack, and the pictures were shown with a contrast measure; and
it is unclear which value `measured` should hold when the test and the size each
have readings, and the first listed was recorded.

**`summaries/schoppik-2017-01.md`**

Most of the paper's main findings held up in this data, but its behavioral finding, that fish need these vestibular neurons to inflate the swim bladder, could not be tested because the counts after early ablation are not deposited. Most traced neurons project to the motoneurons that turn the eyes down, going by the authors' own classification. Activating the population with light turned the eyes down, and ablating it cut the gain of the vestibulo-ocular reflex by 96.5%. The model's result, that larger populations encode tilt better without changing motor strength, also held, with settings taken from the authors' code where the text is unclear. The link between labeling brightness and response size held only narrowly.
