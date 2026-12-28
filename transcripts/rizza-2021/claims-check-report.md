The claims file for rizza-2021 needed eight corrections, all now made, and I've marked it ready for an attempt. Three questions remain open.

**Checker:** `claims/rizza-2021.yaml: 25 claims, 23 quotes, 9 statistical values, 0 problems`, both before and after my edits.

All quotes, p-values, expected values and tolerances match the paper. The text extraction drops Supplementary Tables 2, 4 and 5, so I pulled them out of the supplement PDF as images and checked them too. Their values agree with the file, and the per-cell values in Supplementary Table 2 give the stated morphology means and SEMs.

**Changes, by claim:**
- **supp-table45-features:** the rule "at least seven of the nine values" was made up. It now passes when all nine are within tolerance, and partially when some are.
- **fig3b-sag-delay-isi:** the criterion now says the paper defines none of sag amplitude, first spike delay and first ISI, and that the usual definitions are used.
- **fig4-epsc-facilitation-depression:** the tenth-pulse limit, the one-SEM floor and the frequency ranking were written as if the paper gave them. They are now labelled as choices made here.
- **fig4b-model-stp-fit:** "R2" could mean a squared correlation or a coefficient of determination, so the second is added as a reading.
- **model-matches-pacemaking:** the file required both an amplitude and a threshold reading of Figure 2C to show no difference. Supplementary Table 4 reports the model's amplitude as significantly larger (p = 0.04), so the paper's own data would fail the amplitude reading. It is now judged on threshold, with amplitude shown.
- **supp-table45-model-amplitude:** the table names no test and doesn't say which experimental column the models are compared with. An unpaired t-test on the table's own means and SEMs does not give its printed p-values: spontaneous AHP comes out near 0.7 against 0.24 printed, and 16 pA frequency near 0.04 against 0.06. I computed these by hand. The test is now named as open, with the eFEL and Clampfit columns as readings.
- **fig6cd-sc-gain-sigmoid:** the 20% margin for saturation is now marked as a standard choice.
- **fig7-nmda-gaba-regulation:** the file fixed 32 inhibitory synapses for the 50 Hz value, citing Figure 7A, but that panel shows 100 Hz. The synapse number is now open, with readings of 20, 27 and 32.

**Still open:**
- **fig6a-burst-frequency-increase:** the paper doesn't say whether its n = 4 means four cells or the four models. The criterion already names this.
- **supp-table45-model-amplitude:** the test behind the table's p-values can't be recovered from the table.
- **Abstract finding:** the near-linear rise in Purkinje cell firing with input frequency when stellate cells are off (Figure 8C) has no claim of its own, because no Results sentence states it. It enters only as the reference case in fig8-sc-low-pass-pc.

**Ready:** yes, and the `checks` entry at the end of the file records every change and open problem. Nothing is committed. Untracked files such as `.bashrc` and `scripts` sit in the working tree; they were there before this run and I didn't touch them.
