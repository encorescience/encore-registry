I wrote both files and changed nothing else. Some files I did not create are untracked at the repository root (`.bashrc`, `.gitconfig`, `.vscode`, `scripts` and others); the reconcile report notes these too, and they should stay out of the commit.

## docs/pilot-notes/kaku-2025-02.md

# kaku-2025, Kaku et al. 2025, second attempt

Thirteen claims reproduced on the dataset, six partially, five not reproduced and 21 blocked: 18 for missing data, one as `methods_underspecified`, one as `metadata_insufficient` and one as too large to run. `fig3b-licking-units-in-premotor-regions` also needs the premotor maps of reference 43 (`with_inputs`), so it is counted apart; it is blocked for missing data. `fig3a-premotor-regions`, on those maps alone (`data: elsewhere`), is blocked as `other`, and the link claim `code-dataset-link` is reproduced (20,109 units pass the code's filter against 20,300). Three outcomes rest on an assumption: `ed8e-licking-units-protrusion`, on the bottom-view 2D tongue position, and `fig4e-licking-units-anticipate-breath` and `fig4f-breathing-units-anticipate-lick`, on judging the paper's recordings over all sessions. The first verification round agreed with 42 of the 48 outcomes; it gave `fig4d-simultaneous-recordings`, both `fig4g` claims and `fig4h-fewer-correlations-outside-oscillator` as blocked for missing data, which the author took, `ed8bc-prebotc-inspiration-phase` as not reproduced, and `region-spike-rates` as not reproduced where the record had partially reproduced, which the author kept with the disagreement recorded. The second round agreed with 46 of 48, still held `region-spike-rates` as not reproduced and would block `ed1-unidirectional-models-fail`; the author proposed that change, and a third round reviewed that one claim and agreed, so the rounds agree on every outcome but `region-spike-rates`. It pins version 0.251027.1953.

The paper, Kaku, Liu et al., "A brainstem map of orofacial rhythms" (bioRxiv preprint, v1), records 20,300 brainstem units with Neuropixels probes in 31 mice licking in a multi-directional task, with airflow for breathing and DeepLabCut tracking of jaw and tongue. It reports how licking, breathing and swallowing are coordinated, maps of units tuned to each, a licking premotor network that generates rhythm, coupled licking and breathing oscillators, and descending control at lick initiation. The claims were written from the preprint v1 and its Extended Data legends, with the methods fixed by the paper's code (NuoLiLabBCM/KakuEtAl2025 at fbc0abe), which was ported to the NWB files.

Of Figure 1, the breath delayed before a slower lick, the latencies after a swallow and the prolonged lick and breath cycles (33.45 and 47.99 ms) reproduce, and the breath interval across a swallow is preserved. But 26.41% of inspirations within lick bouts fall inside a tongue protrusion, against 5% (41.29% to 41.47% at chance). The lick-to-inspiration latency spreads by 62% across the licking modes where the criterion allows 20%, 4 of 20 mice give no positive lick delay before a slow breath, the lick interval across a swallow is not preserved (+120.5 ms), and the lick pause at swallows falls before the criterion's window. Of Figure 2, the locations of licking and breathing units reproduce, the tuned-unit counts only under the significance reading that counts every unit with MI > 0.6, and the swallow-modulated counts not at all. The anticipation of the other rhythm by licking and breathing units (Figure 4e-f) reproduces over all sessions. The cued task, the photostimulation, the rats, the raw videos and the simultaneous recordings of Figure 4d-h are not in the dandiset, so Figures 3 to 5 apart from Figure 4e-f cannot be tested, and the GLM of Extended Data Fig 7 would take about 11.3 hours.

Round 1 found that:
- the region near the preBotzinger complex was built from the 63 units labelled AMB;
- the simultaneous recordings belong to the cued task;
- airflow was not checked against video;
- tongue detections flicker;
- `ed1`, `ed7` and `ed8i` were testable.

In reply the regions were taken from the Allen CCF 2017 annotation volume, which moved `fig2f-breathing-units-location` and `ed8bc` from blocked to reproduced and `fig2h-swallow-units-location` to partially reproduced. `fig4f` moved to reproduced, the models of `ed1` were simulated, and a clock check, a chance level and a flicker finding were added. Round 2 found that the text did not match the printed outputs for 11 outcomes. The copy it read came from an earlier run of the same code; three new runs agreed with each other and with the text, and the cause of the difference was not established.

The blind reconciliation with `kaku-2025-01` found six outcomes changed: two because of how a criterion with no partial outcome was labelled, three because of how a method was read, and `fig2h` because of an error in this attempt, which runs only one of the two swallow modulation readings the criterion needs. All 15 earlier findings are still present, and the seven this attempt lacked were added as findings 14 to 20. The notebook ran in 36.8 minutes at first and about 49 minutes at the end. In development one run crashed on the mismatched histology lengths, which found that finding, and a full pass was killed at 50 minutes with nothing saved.

The spike index of every unit is stored as the start of its spikes, not the end the NWB convention gives (critical). A standard reader such as pynwb gives every unit the spikes of the unit before it, the first unit none, and drops the last unit's spikes; only the per-trial counts of the 'unit and trial pairs' table show the right reading (34 of 34 files checked). The idx field of the 3D tracking is the trial number minus one in 19 sessions of 15 subjects, which the files do not say (critical). In 19 of 335 files the CCF position and region columns are longer than the units table, so the 971 quality units in them have no position or region (major). The files hold the multi-directional licking task only, with no trial types, lickport target, cues or stimulation markers, and none of the cued task, the photostimulation, the rat recordings, the raw videos or the simultaneous recordings of Figure 4d-h (major). The 'left'/'right' text of the unit locations puts 99.5% of 260,249 units on the side opposite to the one ccf_x gives if it increases to the right, and the files name neither the CCF axes nor their direction (major).

The minor findings:
- every trial starts and stops at 0, so trials cannot be placed in session time;
- the CCF columns and the 3D tracking carry no axes or units, so which sign of x is the mouse's left is unknown;
- region names are full Allen names without acronyms;
- the subject age reads P210W to P303W and the stimulus 'photostim' in all 335 files;
- there are 335 probe files where the paper reports 339 insertions;
- the two files of each two-probe session hold the same airflow and tracking;
- in 8 mice (DL028 to DL035) the tongue likelihoods flicker within single protrusions, giving licking rates of 36 to 43 Hz and no session with 20 swallows;
- in six mice (DL029 to DL034) the airflow peaks later against the tongue, so a per-mouse offset of 20 to 30 ms cannot be excluded.

Eight questions are put to the paper's authors:
1. How were the preBotzinger complex and the posterior-dorsal IRN/PARN delimited, and which 43 recordings are the simultaneous ones?
2. What is the cross-correlation method the Results cite but the preprint lacks?
3. Which filter and significance test gave the Figure 2 counts?
4. Over what window was the lick pause at swallows measured?
5. What are the details of the simulations of Extended Data Fig 1d-i?
6. How was full tongue protrusion found, and what are the axes of the 3D tracking?
7. How is the swallow modulation index normalised?
8. Were the unequal peak windows of Figures 1g and 4e compared with a random split?

The author's points on the protocol:
- The claims file blocks a claim whose readings disagree where step 1.6 allows an assumption; the claims file was followed.
- A finding added after the run forces a full re-run of about 35 minutes, so finding cells should be written before the final run.
- No blocked reason fits a claim not run for lack of time; `other` was used.
- Data held elsewhere with no identifier has no blocked reason; `other` was used.
- Seed checks over thousands of per-unit resamples are practical only inside the single pass, where all five seeds were computed.

## summaries/kaku-2025-02.md

In this dataset the brainstem maps of licking and breathing units and the anticipation of each rhythm by the other's neurons hold up, while the coordination of licking, breathing and swallowing holds up only in part. Breaths are delayed before slower licks and swallows prolong the ongoing lick and breath cycles. But 26% of inspirations within lick bouts fall during a tongue protrusion, where the paper says never, and the lick-to-inspiration latency is not fixed across licking modes. The counts of swallow-modulated units do not match under any reading of the method. The premotor network, the photostimulation and cued-task results and the simultaneous oscillator recordings could not be tested, as those data are not in the dandiset.
