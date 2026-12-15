# marques-smith-2018, Marques-Smith et al. 2018

Sixteen claims reproduced on the dataset, four partially, four not reproduced
and one blocked, `rig-alignment-in-air`, for missing data. Two outcomes rest on
an assumption: `distance-major-factor` on the claims file's own choice of a
Spearman correlation over all 43 cells, as the paper gives no test, and
`predicted-channel-accuracy` on the table's `chan_predicted`, the authors' own
output of the formula, as the targeted depth the formula needs is not in the
table. The first verification round agreed with 23 of the 25 outcomes and gave
`inclusion-21-of-43` and `fig6-spikes-retained` as partially reproduced where
the record had reproduced and not reproduced; the author kept both with the
disagreement recorded. The second round agreed with all 25, disagreed only
with how finding 1 was put, which was recast, and nothing was proposed after
it, so there was no third round. CRCNS spe-1 is recorded as `unversioned`. The
paper, Marques-Smith, Neto, Lopes, Nogueira, Calcaterra, Frazao, Kim,
Phillips, Dimitriadis and Kampff, "Recording from the same neuron with
high-density CMOS probes and patch-clamp: a ground-truth dataset and an
experiment in collaboration" (bioRxiv doi:10.1101/370080), pairs a Neuropixels
Phase3A probe with a patch-clamp recording of a nearby cortical neuron in 43
cells of anaesthetized rats, and reports that 21 cells have clear
extracellular action potentials, that five are putative interneurons with
smaller amplitudes, that distance to the probe is the major factor in
amplitude, how well threshold detection on the probe finds the patched spikes
(Figure 5), how spike features vary within a cell (Figure 6) and how the
waveform changes along the probe (Figure 7). The claims were written from
version 1 of the preprint and its three supplements, without the supplements
to Figure 7 or a PDF of the main text, and the paper's code (kampff-lab/sc.io
at commit f1095961) was read for method details and ported into the helper
`spe1.py`, with no data taken from it. The dataset description, distance and
depth claims reproduce, as do the five interneurons (c7, c12, c16, c18, c22),
their lower median amplitude (13.0 against 66.0 uV), the Mann-Whitney test on
distance (U = 31, p = 0.495, the paper's values), the c46 example, the feature
CVs and amplitude decline of Figure 6 and the waveform classes of Figure 7
(45.5, 47.6 and 7.0%). `inclusion-21-of-43` reproduces under reading (b),
which takes the four non-canonical cells from the figure, so that count is not
tested on the data; reading (a) gives 24 included cells. Firing rate against
amplitude gives r = 0.183, p = 0.241, against the paper's 0.115 and 0.464, and
the verifier found that the paper's own `spearmanr` line on the code
repository's table, which has the same MD5 as the CRCNS `Data_Summary.xlsx`,
also gives 0.183. Amplitude is not correlated with distance over 43 cells (r =
-0.005, p = 0.976). The sessions give 3 clear then undetected and 3 only
undetected against 2 and 4, and no reading can give the paper's seven
candidate dark neurons. In Figure 5, 9 cells exceed a ratio of 0.5 under the
code's channel but c37 has 0.952, not 1 or more, and 3 cells whose waveform
lies below threshold are detected above 0.5. With each spike's z-scores taken
against the PSTA's features, as the Results say, the nine cells retain 53.6% of
spikes, and with the code's reference, the mean of the per-spike features,
85.4%, the paper's value; a reader asked about this answered that the claim
stands, and nothing changed. Round 1 found that eleven included cells had been
read for their first 270 s only, that the 16 cells below 10 uV came from the
table, that the reconstruction of the targeted depth was the notebook's own
and that "clear EAP" as the inclusion set cannot give the paper's candidates;
in reply all 21 included cells were read in full, a second notebook computed
the PSTAs of the 16 (exactly the table's 16 fall below 10 uV), which moved
`interneurons-lower-amplitude` to reproduced, `predicted-channel-accuracy`
moved to reproduced on the table's values (the reconstructions give 11, 8 and
3 of 21), and questions went to a reader in `questions/marques-smith-2018.yaml`
on the sessions and on `distance-major-factor`. Round 2 found sentences the
outputs did not support, among them the README's run times, and that every
PSTA rested on the archive's patch spike files, the code's 167 Hz filter, not
the Methods' 100 Hz, which became a deviation on each outcome, with the Figure
5 ratios recomputed on the 100 Hz spikes and unchanged. The dataset is 296 GB
of tar.gz, read as sequential 32 MB range requests; the first full run failed
when one long streamed request timed out after 300 s, a second took 51.7 min,
and the first entry run passed in 46.6 min, with the conclusions copied into
the executed copy after it. At the end the main notebook ran in 46.7 min and
the inclusion notebook in 41.5 min.

The table the paper's code reads does not hold the targeted channel depth that
the Methods' predicted-channel formula needs, though it gives the formula's
result, `chan_predicted`; taken as the distance from the insertion point to the
targeted channel, the formula differs from `chan_predicted` by up to 8.8
channels (median 4), and the question of which depth was used, and how the 137
um tip offset was applied, is put to the paper's authors. Several other columns
of `Data_Summary.xlsx` have no description: "Spike T" is stored as text, holds
numbers for 42 cells and "-76.9 pA" for c46, and is not defined, "Ratio to
Paxinos" is empty, and "cell order(day)" and "# channels pk >20µV" are
undescribed (minor). The data descriptor describes `cXX_extracellular_spikes.npy`
in two ways that differ, as the extracellular peak on the channel closest to
the soma and as the peaks of the patch spikes; the files hold the first, equal
in all 21 cells to the paper's conversion of the patch sample plus the lag of
the PSTA's negative peak, from -15 to 14 samples, and read as patch spike times
they would shift the spike-triggered average by up to 0.5 ms (minor). The
calibration measures in air are not in the dataset. Otherwise the files agree
with the table: 43 archives, recording lengths, patch sampling rates and patch
spike counts match, and the two sync channels line up within 3.2 samples. The
paper's code builds its patch high-pass for 30 kHz and applies it to the 50.02
kHz trace, a 167 Hz cutoff, and the archive's `cXX_wc_spike_samples.npy`
matches it exactly in 42 of the 43 cells, while the Methods' 100 Hz gives up to
13% more spikes (c24 2,690 against 2,378). The code's
`extracellular_spike_features_adaptive` raises an error on a trough narrower
than five samples, which the paper does not say how to handle. In the paper,
two of the seven candidate dark neurons (c2 and c15) are among the 21 cells with
clear EAP waveforms, and c46 lies 65 um from the probe in the Results and 45 um
in the Figure 4D legend.

The author's points on the protocol: it has no rule for reading part of each
recording when the dataset cannot be streamed within a 60-minute notebook; its
CRCNS guide covers zips opened in place but not tar.gz archives, which must be
read in order; writing the conclusions after a run invalidates that run, so the
final markdown was copied into the executed copy; showing a data finding would
have needed a whole archive streamed, so both data findings point to the sanity
cell; it says a claim is reproduced under any listed reading while the claims
file labels some alternatives variants, and the main reading was judged; a
reading that takes its counts from the paper's figure reproduces by
construction; and it has no rule for published code that fails on the data,
which was treated as an assumption with a question for the authors.
