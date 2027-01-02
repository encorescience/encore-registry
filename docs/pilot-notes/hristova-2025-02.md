# hristova-2025, Hristova et al. 2025, second attempt

Eighteen claims reproduced on the dataset, four partially and four not
reproduced, and eight are blocked for missing data. The four not reproduced,
all on spectral power, rest on assumptions. Both verification rounds agreed
with all 34 outcomes and nothing was proposed after the second, so there was no
third round. It pins version 0.261119.1736. The paper, Hristova, Fasol et al.,
"Absence seizures and sleep-wake abnormalities in a rat model of GRIN2B
neurodevelopmental disorder" (Epilepsia 66:4996-5013), compares EEG of 15
Grin2b+/- (Het) and 9 wild-type (WT) rats and reports more and longer
spike-wave discharges (SWDs), less REM sleep and wake, altered spectral power,
and fewer SWDs under ethosuximide. The claims on baseline SWDs, sleep and
spectra could be tested on all 24 rats; those on western blots, development,
the sleep scorer's agreement with visual scores and the systemic and thalamic
drug experiments could not. Het have 715.3 SWDs per day against 31.4 in WT (W =
4.5, p = .0002, the paper's W) and spend 59.95 min per day in them against the
paper's 59.97. REM sleep is 47.4 min per day in Het and 65.4 in WT (p = .016),
in fewer and longer bouts. The lower wake time in Het (821 against 926 min, p =
.0019) and their more numerous, shorter wake bouts follow from taking SWD
epochs out of wake: with those epochs left in, wake time is the same (p = .97)
and the bout result reverses. SWD time correlates with wake time at R = -0.75,
and at -0.23 (p = .41) with the epochs left in. `fig2b-swd-hourly` is partial
because hour of day has p = .0484, and it would be reproduced without
GRIN2B-132 (p = .17), which the claims file leaves out for want of a genotype
and this version gives as a WT. `fig5a-swd-state-distribution` is partial
because 0.2% of SWDs are in REM sleep against 0.5%, `fig5c-transition-swds`
because 14 of 15 Het have an SWD at a wake-NREM transition where the paper has
all 15, and `fig5def-no-other-correlations` because two of eight measures
correlate with SWD time. The spectral outcomes depend on the channel, the slope
step, the baseline and the power scale, which the paper leaves open: among the
combinations that could be tested, Figure 2E is reproduced in 1 of 40, 4A in 17
of 64, 4B in 1 of 56 and 4C in 10 of 64. `figs5b-transition-percent` covers the
Het value only and was not blind, as its rule had been corrected after the
first rule failed on the data. Round 1 found that the notebook wrongly said the
paper names S1_Tr_R for the spectra, that a constant offset in the repaired
event times of GRIN2B-424 had not been tested, and that other baselines and
slope readings were missing; in reply the repair factor was refined from 1.024
to 1.02396 with no offset left, and the spectral claims were run over the
combinations above. Round 2 found six statements the numbers did not support,
among them that the channel alone decides Figure 4C, which were corrected. Five
questions went to a reader in `questions/hristova-2025.yaml`, on GRIN2B-132,
the sex test, and the channel, slope step and baseline of the spectra. One
clean run failed on a quoting error in a print line, which was fixed; the final
clean run took 425 s at first and 371 s in the first revision. The
reconciliation with `hristova-2025-01` records the attempt as not blind,
because the opening comment of the claims file gives earlier results. Ten
outcomes differ from the first attempt, all put down to the changed dataset,
which now has six more WT and one more Het: seven moved to reproduced,
`fig2b-swd-hourly` from reproduced to partially reproduced,
`fig2e-swd-delta-power` from blocked to not reproduced and `fig4a-rem-spectrum`
from reproduced to not reproduced, the last with medium confidence. Of the 14
earlier findings eight are fixed, two partly fixed and four still present.

The dataset was converted by CatalystNeuro
(catalystneuro/gonzalez-sulser-lab-to-nwb). The SWD event times of GRIN2B-424
are on another clock than its EEG and sleep scores (critical): they have to be
multiplied by 1.02396, an error of 34 min by the end of a day, and the stored
durations are 2.3% short. The attempt repaired them; with the times as stored,
`fig2b-swd-hourly` would be reproduced, and `fig3g-rem-bout-duration` and
`fig3h-nrem-bouts` only partially. The electrodes differ between the paper and
the files (major): the paper detects SWDs and scores sleep over primary
somatosensory cortex, while the files name M2_anterior_R or M2_anterior_L for
scoring and no channel for the SWDs, and the lab's detector, rerun on the raw
EEG, matches the stored SWDs better on the named M2 channel than on S1_Tr_R in
four of five animals. The stored spectra of seven days are on another scale
than the rest (major), as over 5% of their epochs have no signal, which moves
the 5th percentile used to normalize them; the description does not mention
this. The western blots, the survival, weight and reflex measures, the visual
sleep scores and the drug recordings are not in the dandiset (major), which
blocks eight claims. The other rated findings are minor. GRIN2B-424 has no
per-epoch SWD flags and no SWD spectrum, 375 has flags and hourly counts for
one day, 140 and 378 have spectra for one day, and 238 and 375 have no
`seizure_events` table, without a note that no SWD was found. The description
says that animal 424 will be added in a later version, though its file is in
this one. Noise and lost samples are not described per recording: S1_Tr_R
passes 3000 uV in 15.9% of the epochs of GRIN2B-139, and 8 to 66% of the epochs
of a recording have lost samples. GRIN2B-228 (Het) has 2 SWDs in its two days
and none at a wake-NREM transition, where the paper reports such SWDs in all 15
Het. In the lab's code, the sleep scorer takes out a median of 48% by animal of
the epochs that SWD events overlap, where the Methods exclude SWD times. In the
paper, some statistics in the legend of Figure 5 do not fit each other, such as
T = -1.47 with R = -.13 for NREM time, and the legend of Figure 3 denies a net
difference in wake while giving p = .014 for it. The questions put to the
paper's authors are which channel and band limits the spectra used, whether the
line of the slope step was fitted to power or log power, over which frequencies
and in which units, which type of sums of squares the mixed models used, which
average and scale normalized the power and which Het is missing from Figure 4,
and which SWD epochs were taken out for Figures 3 and 5.

The author's points on the protocol: the summary of the earlier attempt was
left in the checkout, where its file name was seen but the file not opened; the
opening comment of the claims file reveals earlier results for
`figs5b-transition-percent`; that file describes 17 rats with 2 WT where the
version has 24 with 9 WT, although the task says the data are unchanged; its
rule to leave out GRIN2B-132 is outdated; its sex criterion says the
interaction model cannot be fitted, which it now can; it calls S1_Tr_R the
SWD-detection channel, where the data suggest otherwise; "one storage chunk at
ZT" is ambiguous, and the first chunk starting at or after each time was taken;
the ANOVA type is not fixed for unequal groups, and type III was used with type
II shown; no rule says whether to repair a wrong clock before testing, and it
was repaired with the stored version shown; and absent recordings count as a
major finding, which needs a code cell though there is little to show, so a
cell listing what the files hold was added.
