I wrote the notes and the summary, and changed no other files. SPARC:48 has no entry in `targets/dandisets.json`, which lists only DANDI datasets. With no `catalystneuro` field to read, the notes don't say whether CatalystNeuro converted the dataset.

**`docs/pilot-notes/mccallum-2017-01.md`**

# mccallum-2017, McCallum et al. 2017

Seven claims reproduced on the dataset, four partially, five not reproduced and
14 blocked, all for missing data. Twelve outcomes rest on an assumption, most
on the spike threshold, which the paper calls "user-specified" and does not
give (3.9 SD, the default of UltraMegaSort2000, was used), or on the quality
measures being those of the fuzzy c-means clusters and not of clusters
separated by hand in that package. The first verification round agreed with 29
of the 30 outcomes and gave `fig4a-pc-stable` as partially reproduced where the
record had reproduced; the author took it. The second round agreed with all 30,
and nothing was proposed after it, so there was no third round. It pins version
1, the only version. The paper, McCallum, Sui, Qiu et al. (Scientific Reports,
doi:10.1038/s41598-017-10639-w), implants carbon nanotube (CNT) yarn electrodes
in rat nerves and reports two distinct groups of spikes in the glossopharyngeal
nerve that respond to hypoxia in opposite directions on days 7, 10 and 16,
vagus recordings up to 16 weeks, stable impedance and SNR over 10 weeks, thin
encapsulation and sciatic stimulation thresholds. Only the glossopharyngeal
claims could be tested. The claims were written from the version of record and
the text of its supplement; no figure was seen, so the firing rates in the
table inside Figure 3d could not be compared. The response to hypoxia
reproduces: over 11 events Group 1 falls from 9.93 to 3.93 spikes/s (p =
3.3e-05) and Group 2 rises from 3.38 to 9.03 (p = 0.0005), in these directions
on all three days, and both move back during recovery. The rise and recovery of
Group 2 hold in every reading, but with the threshold matched to Table 2 the
fall of Group 1 has p = 0.12 to 0.23. `fig3d-group1-returns-to-baseline` is not
reproduced on the leading reading (p = 0.030), a fragile result, as 13 of 16
readings find no difference, and `fig3d-group2-above-baseline` is partial (p =
0.063). The two groups are not distinct: no day has both within the overlap
limits, and the amplitudes form one continuous distribution that the clustering
cuts in two. With all spikes together the rate does not change (13.31 and 13.15
per second) while the median height rises from 10.05 to 13.10 uV, so the
opposite changes can come from spikes growing across the boundary between the
groups. The refractory claims of Table 1 and Figure 4 also fail, with 2 of 6
fractions below 0.17 and, on day 10, 96 violations in Group 1 against 13 in
Group 2, and the first five principal components hold 0.965 to 0.980 of the
variance per day, not above 99%. These cluster results do not show that
clusters separated by hand would fail. The upward trend of the day-10
cross-correlation reproduces with weak support (p = 0.0066, but 0.74 with the
matched threshold), and `snr-above-10db` is partial because there is no vagus
recording. Round 1 found an error in the port of the undetected-spike measure,
that repeat detections had not been checked, that the text did not mention the
hand separation, and that centring each day's scores makes the test of Figure
4a pass almost by construction; in reply the port was corrected, variants with a
dead time were added and uncentred scores were adopted. Round 2 found two
assumptions not stated and sentences the outputs did not support, which were
corrected, and `fig3-hypoxia-repeatable-days` was then marked as resting on the
threshold. The author asked a reader no questions. The author's work finished
at 16:12 UTC, and the notebook took about 2 minutes at first; the later runs of
the entry took 187 s and 136 s.

The dataset holds only the hypoxia recordings of the glossopharyngeal nerve of
one rat (major): the vagus recordings, the 10 week impedance and SNR series, the
sciatic stimulation thresholds, the bench tests and the histology are not in it,
which blocks 14 of the 30 claims, and the spike times, thresholds, clustering
code and blood oxygen values of the hypoxia experiment are also missing, though
the readme and the description call the dataset complete. The other findings are
minor. Each file has two sets of eight amplifier channels, and only a comment in
`run_Intan_postProcess.m` says that channels 1 to 8 are the nerve and 9 to 16 a
control electrode just outside it, which the paper does not mention. The hypoxia
trigger drops below 3 V within an event or flickers at its edges in four of
seven recordings, for up to 0.59 s, so the rule of the authors' script alone
gives more than the 11 events; joining drops shorter than 1 s gives 11. The
source manifest gives 15:05:59 as the start of a recording whose file name gives
13:05:59, and the readme says that the primary folder includes MATLAB files
where it holds only Intan .rhd files. Every recording is deposited twice, under
`files/primary` and `files/source`, with the same name and checksum (7
recordings in 14 files). Three questions are put to the paper's authors: which
spike threshold was used on each day and which clusters are behind Tables 1 and
2 and Figure 4; which recovery interval, 2 s window, rate measure and unit of
clustering were used; and whether the principal components of Figure 4a were
computed for each day or for all days together, and on centred waveforms.

The author's points on the protocol: it does not say what happens to a claim
whose `depends_on` claim is not reproduced, and all were tested; the claims file
gives no search range for the threshold matched to Table 2, and the match is not
unique, so 2.5 to 8 SD was searched; a further threshold, from the spike counts
that Table 2's censored fractions imply, was shown as a variant that decides
nothing; it does not rank code found in the dataset, and the authors' filtering
script was used only for details the paper leaves open; the claims file judges
the return to baseline on the leading readings alone though most others
disagree, which was followed and the result called fragile; it is unclear when
to mark `assumed` if all tested readings agree but an untestable one remains,
and those outcomes were marked; and the severity table lists one recording
deposited as two as critical, but these copies share a name and checksum and
were rated minor.

**`summaries/mccallum-2017-01.md`** (118 words)

The paper's finding that hypoxia lowers the firing of one group of spikes in the rat glossopharyngeal nerve and raises that of another, on all three recording days, held up in this data, though the fall depends on a spike threshold the paper does not give. That the two groups are distinct did not reproduce: spike amplitudes formed one continuous distribution, but the paper may have used clusters separated by hand. Both groups moved back towards their earlier rates after hypoxia. The wider case for carbon nanotube yarn electrodes, including stable impedance and signal quality over 10 weeks, vagus recordings, thin encapsulation and stimulation thresholds, could not be tested, as the dataset holds only one rat's hypoxia recordings.
