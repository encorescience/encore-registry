I wrote both files, `docs/pilot-notes/yu-2021-01.md` and `summaries/yu-2021-01.md` (118 words), and changed nothing else. Nothing is committed.

The dataset has no entry in `targets/dandisets.json`, so I used its entry in `targets/figshare.json`. Its `catalystneuro` field is empty, so the notes leave out the CatalystNeuro conversion sentence.

## Notes

# yu-2021, Yu et al. 2021

Nine claims reproduced on the dataset, one partially, three not reproduced and
35 blocked, all for missing data. Five outcomes rest on an assumption:
`fig5a-rsu-posthoc`, that the printed post hoc p-values are uncorrected and
judged at 0.005; `fig5eg-sshk-unit-classes`, that the spike durations were not
scaled before k-means; `fig5gh-sshk43-no-effect`, that the formula in the
deposited script's comment is the intended one; and `fig3a-mua-time-locked` and
`supp6ad-firing-only-with-tfus`, that the first 50 ms bin decides. Both
verification rounds agreed with all 48 outcomes, and nothing was proposed after
the second, so there was no third round. It pins version 2, which holds the same
file as version 1. The paper, Yu, Niu, Krook-Magnuson and He, "Intrinsic
functional neuron-type selectivity of transcranial focused ultrasound
neuromodulation" (Nature Communications 12:2519), records from rat S1 during
transcranial focused ultrasound (tFUS) at five pulse repetition frequencies
(PRF, 30 to 4500 Hz) and reports that regular-spiking units (RSUs) raise their
rate with PRF while fast-spiking units (FSUs) do not, under two anesthetics and
at a constant duty cycle, that sham stimulation, including ultrasound at the
electrode shank (SSHK), has no such effect, and that PV and CaMKII-alpha neurons
in mice prefer different PRFs. The claims were written from the main text of the
version of record; the supplement and the Source Data file were not read, as the
journal's site answered 503 and Europe PMC could not be reached. The deposit
holds only the isoflurane experiment of Figure 5, so the claims on
ketamine/xylazine (Figures 3b to 4), the constant duty cycle (Figure 6), the
mice (Figure 7), the flipped and front-of-skull shams, SSHK at 28% and 13%, the
pressure fields, the auditory cortex, the LFP, deafened animals, recovery and
histology are blocked. The tFUS claims of Figure 5 reproduce closely: 245 RSUs
and 347 FSUs, chi-squared 42.00 for the RSUs against 42.02, p = 0.199 for the
FSUs against 0.19, and an interaction of cell type and PRF at p = 2.4e-07 against
4.09e-07. At 100% SSHK neither class shows an effect (p = 0.733 and 0.0778).
These absences are fragile, as leaving out one animal brings p below 0.05 for the
tFUS FSUs and for both classes at 100% SSHK. `fig5gh-sshk43-no-effect` is
partial, with p = 0.731 for FSUs and 0.0215 for RSUs; the deposited script as
written, which adds trials of earlier units and which the paper probably used,
gives 0.382 for the RSUs and would reproduce the claim, and of 15 readings of
rate and class 7 give reproduced, 5 partially reproduced and 3 not reproduced,
so the record says the outcome should carry little weight. The two time-locking
claims are not reproduced: in the first 50 ms no tFUS recording of ten rises at
1500 Hz and one does at 3000 Hz, and over all units the RSUs rise under 100% SSHK
(108.4 against 88.1 spikes/s) and not under tFUS (60.7 against 64.2). The tFUS
response starts at 45 ms, so the `fig3a-mua-time-locked` outcome depends on the
bin, but over the whole 67 ms RSUs still rise under both, 1.494 and 1.172 times.
`arf-range` and `safety-low-mi-and-heating` are arithmetic on the paper's printed
parameters: the acoustic radiation force comes out at 1.12 nN to 0.169 uN, 9.7
times below the printed range, which Supplementary Table 1 could explain, and the
mechanical index (0.112) and heating are within the stated limits. Round 1 found
that the choice of each unit's own trials alone moves fig5gh from reproduced to
partially reproduced, that matching the deposited labels is circular, that the
absences are fragile and that the Figure 5 legend names a Bonferroni correction
the claims file omits, and asked whether other spike times had been rescaled; in
reply the time scales were checked, which gave the second critical finding below,
and the Bonferroni wording went to a reader in `questions/yu-2021.yaml`. Round 2
found sentences the outputs did not support, among them that the tFUS response
lies after the ultrasound, which rests on an assumed absolute time scale, and
these were corrected. The author's work took about 35 minutes, and the notebook
ran in 39 s at first and 133 s at the end. Two early notebook runs failed on
small bugs, both fixed.

76 of the 525 units in the SSHK_43 files are units of the SSHK_100 files of the
same animal, with every spike before onset identical and every time after onset
multiplied by 1.125; 54 are filed under a different PRF and 35 change label from
RSU to FSU, and nothing in the files says so (critical). Without them neither
class shows an effect at 43% (p = 0.14 and 0.119). In every file the spike times
before and after onset are on different time scales, with a ratio of 0.9 in all
tFUS and SSHK_100 files and 0.8 (292 units) or 0.741 (233 units) in SSHK_43,
which the README does not say (critical). A unit that does not respond then has a
normalized rate of 0.9, 0.8 or 0.741, not 1, and in SSHK_43 the scale goes with
PRF, so its rates cannot be compared across PRFs as they are; comparisons across
PRFs within tFUS and within SSHK_100 are not affected. The absolute scale is not
known, and with the first 67 ms of restored time, on an assumed scale, the
interaction of Figure 5c is gone (p = 0.331 and 0.377). The sorted units do not
look like single neurons: in 1502 of 1503 more than 1% of the intervals are below
1 ms, and the median rate before onset is 73.4 spikes/s (major). Seven pairs of
tFUS units filed under different PRFs share 20% to 38% of the smaller unit's
spikes, and two pairs of SSHK_100 units 20% and 20.9%, though leaving them out
does not change the tests of Figure 5a and 5e (major). RSU rates rise from 45 ms
under tFUS but from 5 ms under SSHK_100, and with no stimulus record the onset
cannot be checked (major). `Determine_Normalized_Spike_Rate.m` never clears its
arrays, so units are averaged with trials of earlier units, and 50 of the 592
values in `tFUS.csv` differ by more than 1%, by up to 58%, from the rate of the
unit's own trials (major). The other experiments and the spike waveforms are not
deposited (major). 15 of the 150 combinations of condition, animal and PRF have
no file, and trial counts differ within 26 of 135 recordings by more than 5,
without explanation; the README gives 2.5-2% isoflurane where the paper gives
1.5-2% (both minor). Six questions are put to the paper's authors: whether the
post hoc p-values are before or after the Bonferroni correction, whether the
durations were scaled before k-means, whether Figure 5g and 5h were computed with
the leftover trials, which measure, units and PRFs show the time-locking, whether
a parameter or the volume behind the radiation force differs in Supplementary
Table 1, and what windows were recorded and how and why the spike times were
rescaled.

The author's points on the protocol: it does not say whether the paper's code
means what it describes or what it computes when the two differ, and the
description was used with the script as written as a variant; counting each
recording once does not cover copies filed under another condition, which were
kept in the main test and left out in a variant; it is not clear whether a
journal's Source Data file counts as public elsewhere, and the claims were
blocked as `data_missing`; claims that are only arithmetic on printed parameters
have no `data` category and count towards the dataset; the severity of a derived
table that is silently wrong but does not change the group tests is not covered,
and it was rated major; it is not clear whether `assumed` still applies when the
data support one reading, and it was kept; and the two time-locking criteria
define no partial outcome, so not reproduced was used.

## Summary

The paper's central finding held up in this data under isoflurane: regular-spiking units in rat S1 respond more to focused ultrasound at higher pulse repetition frequencies, while fast-spiking units do not change. The claim that firing locks to the ultrasound only when it targets the recorded neurons did not reproduce; the paper gives no measure for it, and regular-spiking units also rose with ultrasound on the electrode shank. That shank control showed no frequency effect at full power, but the 43% result is unreliable, as 76 of 525 units are rescaled copies. The same selectivity under ketamine/xylazine and at constant duty cycle, and the cell-type preferences in mice, could not be tested, as those recordings are not deposited.
