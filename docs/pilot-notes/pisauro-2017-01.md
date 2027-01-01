# pisauro-2017, Pisauro et al. 2017

Fourteen claims reproduced on the dataset, seven partially and nine not
reproduced, and four blocked for missing data. Twenty-three outcomes rest on an
assumption, among them the names of the EEG electrodes, the participant left
out and the reading of the model fit, and three are marked seed sensitive. The
first verification round agreed with 30 of the 34 outcomes; it gave
`fig2ab-rt-modulation-larger-than-vd` and `fig2ab-common-boundary` as partially
reproduced where the record had reproduced,
`suppfig3a-slopes-weakly-predict-rt` as reproduced where it had partially, and
`suppfig3b-no-serial-autocorrelation` as partially reproduced where it had not
reproduced, and the author kept all four with the disagreement recorded. The
second round agreed with all 34, and nothing was proposed after it, so there
was no third round. It pins version 1.0.2. The paper, Pisauro, Fouragnan,
Retzler and Philiastides, "Neural correlates of evidence accumulation during
value-based decisions revealed via simultaneous EEG-fMRI" (Nature
Communications 8:15808), has 21 participants choose between snack items during
simultaneous EEG and fMRI, and reports that centroparietal EEG follows the
accumulation profile of a leaky sequential sampling model, that activity in the
posterior-medial frontal cortex (pMFC) follows that EEG signal over and above
stimulus, value difference and reaction time (RT), and that the pMFC is
negatively coupled with the ventromedial prefrontal cortex (vmPFC) and the
striatum. The claims were written from the version of record, the supplement
and the Peer Review File; the paper links no code. The claims on the value task
could be tested, and the two on the reward task and the two on the control EEG
experiment could not. Accuracy rises and RT falls with value difference (t(20)
= 15.66 and -4.29, against 15.7 and -3.95), and the model fits both (r = 0.916
and 0.951). The leaky model has the lowest BIC in every run, but the boundary
and core models lie further from it than printed, and the mean parameters are
partial only when slow simulated trials are dropped. The EEG follows the model
in one centroparietal cluster (mean r = 0.653, against 0.68), whose nine
electrodes hold only with the model's decision placed at the response; the main
reading gives ten. Accumulation is slower in slow and in difficult trials, but
the larger effect of RT depends on the slope window adopted, and the common
boundary for easy and hard trials fails under three of the other four seeds.
Steeper slopes go with higher accuracy (r = 0.489 and 0.557 in the two windows,
against 0.53), but with the electrodes of the other alignment the intervals
include zero. Lost trials are 2.42%, against under 1%, because 171 late
responses count as lost. No cluster of the EEG regressor survives within 8 mm
of the printed pMFC peak, where the largest Z is 2.08 against 3.71; a medial
frontal cluster of 210 voxels (Z = 3.18) in the regions the paper's Discussion
names has its nearest voxel 10.4 mm away. The other pMFC claims on the value
task fail too, and where they needed a region they were tested on an 8 mm
sphere at the printed peak. The coupling gives a negative cluster in vmPFC, one
of seven that survive, and none in the striatum. The stimulus map matches 15 of
16 peaks; the RT map matches 19 or 20 of 25 in 2 mm voxels, weak evidence as
13.8 would match by chance, and the value difference map at most 5 of 13. Round
1 found that the electrode names had been read from the data but were called
the usual order of the cap, that the box used for the striatum was too
generous, and that noisy trials had been left in the EEG regressor of the fMRI
models; leaving them out raised the largest Z near the pMFC peak from 1.20 to
2.08 and changed `supptable1-other-eeg-clusters` from not reproduced to
partially reproduced, as the verifier had it. Round 2 found that the record did
not mention the medial frontal cluster, that it claimed variants without late
responses which had not been run for nine fMRI claims, and that it wrongly said
the main reading decides every claim; these were corrected and the variants
run. The author asked a reader no questions. FSL could not be installed, so its
run and group models were rewritten and ANTs replaced FNIRT, which the author
names, with the missing field maps and the unknown scaling of the EEG
regressor, as the most likely ways the pMFC failure could be the attempt's own.
The fMRI analyses use one seed for the model fit and at most two for the
registration. An early full run failed in three cells on an empty seed region
in the coupling analysis, which was fixed. The notebook ran in 44 minutes on 4
CPUs at first and 40 minutes at the end; a run in between took 62 minutes, over
the 60-minute limit, and the model fit was made faster.

The BOLD file of sub-05 run 1 holds sub-04 run 1 (critical): the voxel time
series correlate at a median of 0.998 over 72,579 voxels and follow the events
of sub-04, but no value is bitwise equal, so checksums do not reveal it, and
the first run of sub-05 is missing. Both BOLD runs of sub-14 are out of step
with their events (critical): visual and motor voxels follow the stimuli when
about 30 s are taken off the EEG clock, not the 25 s the files imply, and with
the events as given they show almost no response. The dataset holds the value
task only (major); the reward task, the control EEG experiment, the B0 maps, a
participants table and the raw recordings are missing, which blocks four claims
and rules out the paper's B0 unwarping. The 64 EEG channels have no names,
positions or montage file (major); names for 62 were put together from the
usual first 20 sites and the correlations between channels, and are not
established. The dataset has 22 participants where the paper analyses 21, and
neither says which one was left out (major); sub-14 was left out here, and
sub-13 fits the order of Supplementary Table 2 as well. The BOLD file of sub-20
run 2 stops after 231 of 307 volumes, and 42 trials come after its end (major).
In 39 of 44 BOLD files the sform code is set but the matrix is the identity, so
software that reads the sform first gets a wrong geometry, while the qform
worked (major); the voxels are 2.55 x 2.55 x 3 mm, where the paper gives 3 x 3
x 3 mm. The event files keep 172 responses given after the 1.25 s limit with
nothing to mark them (minor). In the paper, P = 0.95 does not fit r = -0.06 for
short RT trials, and Supplementary Table 1 lists a pMFC cluster for the
stimulus, three clusters for the EEG regressor and no vmPFC cluster for value
difference, against the text. The questions put to the paper's authors are
which participant was left out; how slow simulated trials were treated; where
the model's decision was placed and how error trials entered its profile; which
window gave the slopes of Figure 2; how trials were combined for the
correlations of slope and RT; whether late responses counted as lost; how the
EEG regressor was built and scaled, whether value difference and RT were
demeaned and to which voxel size the 76-voxel threshold refers; whether noisy
trials were left out of that regressor; and what the coupling model held,
whether its seed was deconvolved and which atlas named its clusters.

The author's points on the protocol: five seeds do not fit the time limits when
each fMRI repeat takes about 20 minutes, so one seed and two variants were run;
the seed rule does not mention random steps inside libraries, and the ANTs
registration silently ignored the seed until this was fixed; it covers claims
that depend on a blocked claim but not on one that was not reproduced, and
these were tested with a substitute region as an assumption; it has no guidance
for a dataset with more participants than the paper; it is unclear whether
"under one reading" or "adopt a reading" applies when the open choice lies
upstream; it does not say how to mark seed sensitivity when a value sits on the
edge of the tolerance, and it was marked sensitive until the first revision
removed the mark; a criterion with a bound and no partial outcome turns a
narrow miss into not reproduced; the coupling criterion does not say how to
count one cluster that covers two named regions, and it was counted once; the
rule against writing files to disk conflicts with the temporary transform files
of ANTs; it is unclear whether templates shipped inside packages count as
`inputs`, and the MNI template was not listed; the ids of over 150 files do not
fit in the notebook's header, so the first code cell prints them; and it does
not say whether a final re-run may continue past the stop time, which this one
did with no analysis after it.
