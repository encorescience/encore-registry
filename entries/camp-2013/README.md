# de Camp (2013) from figshare 695021

Tests the findings of [de Camp (2013)](https://doi.org/10.12688/f1000research.2-127.v1) on
[FIGSHARE:695021](https://doi.org/10.6084/m9.figshare.695021.v5), version 5: eight Spike2 recordings from feedback neurons
of the honeybee brain. The two claims on staining use the paper's confocal images
([figshare 695020](https://doi.org/10.6084/m9.figshare.695020.v3), version 3).

| Claim | Outcome |
|---|---|
| Every successful Neurobiotin injection into PCT neurons stained a group of coupled cells, except for one anatomically exceptional PCT neuron with no arborizations in the calyces. | Blocked |
| Most PCT neurons colocalize with GABA and GAD immunostaining; at least one intracellularly labelled cell was colocalized in four of five immunostained cases. | Reproduced |
| Each single-electrode recording of dye-coupled PCT neurons contains several units with different spike shapes and amplitudes, 2 to 5 per recording and 23 in all. | Not reproduced |
| Antisynchronous activity between units is present in every recording of dye-coupled PCT neurons. | Partially reproduced |
| With spike times in 1 s bins, the pairwise Spearman correlations between units of a recording range from -0.84 to 0.78 with the values listed in Table 1, most of them negative. | Not reproduced |
| With original, unbinned spike times, the pairwise Spearman correlations between units of a recording range from -0.75 to 0.56 with the values listed in Table 1. | Not reproduced |
| On the short timescale a negative correlation between units is the rule; 18 of the 32 pairs in Table 1 are antisynchronous there, and 9 are synchronous. | Not reproduced |
| Antisynchrony on both the short and the 1 s timescale is the most frequent pattern among unit pairs, found in eight pairs. | Partially reproduced |
| Many unit pairs change sign between timescales; seven are synchronous on the short and antisynchronous on the 1 s timescale, and six are the reverse. | Not reproduced |
| Eight unit pairs are antisynchronous on one timescale with no trend on the other (four on each), and one is synchronous on the 1 s timescale only. | Partially reproduced |
| Synchrony on both timescales is rare, found in two unit pairs. | Not reproduced |
| Spikes in dye-coupled PCT neurons are small (about 10 mV, called spikelets), and much smaller than the spikes of the singly stained PCT neuron. | Partially reproduced |
| The singly stained PCT neuron, sorted in the same way, yields one neuronal unit with uniform spikes; the second sorted unit is noise from cell penetration at the beginning of the recording. | Reproduced |
| Neither unit of the left-hemisphere recording of bee n90127 responds clearly to linalool, alone or with white light. | Reproduced |
| Unit 2 of the left-hemisphere recording of bee n90127 raises its spontaneous spike rate continuously over the five stimulation trials. | Partially reproduced |
| Of the five units in the right hemisphere of bee n90127, units 1, 2 and 5 raise their firing rate during linalool, unit 3 lowers it, and unit 4 does not respond. | Partially reproduced |
| Over the five linalool trials in the right hemisphere of bee n90127, the response of unit 1 weakens, that of unit 2 stays about constant, and that of unit 5 grows. | Reproduced |
| The linalool-evoked decrease of unit 3 becomes more pronounced from trial 1 to 5 because its spontaneous rate around the stimulus rises, and it is silent during the first 2 s of the odour. | Reproduced |
| In the right hemisphere of bee n90127 the linalool responses of units 1 and 2 have a phasic and a tonic component, unit 2 with an additional peak at stimulus offset, while that of unit 5 is purely phasic. | Partially reproduced |
| Unit 4 in the right hemisphere of bee n90127 is active only in periods where the other units show decreased spiking. | Partially reproduced |
| The two units in the left hemisphere of bee n90127b respond to linalool in opposite directions. | Not reproduced |
| In the same two units of bee n90127b, both decrease their rate to heptanal and both change in a similar way to hexanol; for octanone the paper describes the responses both as antagonistic and as similar. | Not reproduced |
| Unit 2 of bee n90127b has a lower baseline firing rate than unit 1 and reaches higher peak rates on stimulation. | Partially reproduced |
| Unit 2 of bee n90122b is multisensory, responding to light, sugar, odour and tactile stimuli. | Partially reproduced |
| Unit 1 of bee n90122b responds only to the first sugar water stimulation of the ipsilateral antenna and fires very sparsely afterwards. | Partially reproduced |
| Over the recording of bee n90122b the activity of the two units changes in opposite directions, one rising over trials while the other falls. | Reproduced |
| PCT units show oscillatory spiking after sensory stimulation, as in the second linalool trial of unit 2 of bee n90127b, in bee n90122b, and in unit 2 of the right hemisphere of bee n90127. | Blocked |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

The deposit has no sorted spikes and the paper gives no thresholds or templates, so the recordings were sorted
again, and all but one of the tested outcomes rest on that assumed sort. The notebook runs them under ten other sorts and
five seeds, and compares the sort with the 28 spikes whose unit the paper's figures print (18 agree) and with the spike
counts that Table 1 implies. It also shows how far the sort depends on where k-means starts and on which of two equal
peaks is kept: one outcome, on heptanal and hexanol in n90127b, turns on a single spike. The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/camp-2013-01.yaml`](../../attempts/camp-2013-01.yaml).

Checks made on the data that passed: the MD5 of every file, durations against Figure 5, the stimulus lists of the
other five recordings with text markers against the legend of Figure 5, the length of the stimuli (4.03 s), the
clock of the markers against the spikes in two recordings, the stretches of recording drawn in Figures 6C, 7F and 11C, and no recording deposited twice.

- `reproduce_camp_2013.ipynb`: the analysis. It takes about four minutes.
- `pct.py`: a reader for Spike2 `.smr` files held in memory, which also recovers deleted channels, and the
  filtering, sorting, correlations and response measures. Other notebooks on this dataset can import it.
