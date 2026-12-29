# Peron, Freeman, Iyer, Guo & Svoboda (2015) from CRCNS ssc-1 and ssc-2

Tests the findings of [Peron et al. (2015)](https://doi.org/10.1016/j.neuron.2015.03.027) that can be tested
on CRCNS [ssc-1](http://crcns.org/data-sets/ssc/ssc-1) and [ssc-2](http://crcns.org/data-sets/ssc/ssc-2),
which hold calcium imaging, whisker video and behavior of eight mice in 137 sessions.

| Claim | Outcome |
|---|---|
| ROI counts and spared whiskers of Table S1 | Reproduced |
| Learning sessions and neurons of Table S1 | Partially reproduced |
| 245 ± 71 trials per session | Reproduced |
| Trials per visit, sessions per subvolume, trials per neuron | Reproduced |
| About 1,200 neurons at a time | Not reproduced |
| Criterion after 11 ± 4 days | Not reproduced |
| Whisking amplitude of 55.5 ± 13.3 degrees | Not reproduced |
| Whisking becomes stereotyped before performance rises | Reproduced |
| Performance rises from 52% to 66% correct | Reproduced |
| Touch fraction constant during learning | Partially reproduced |
| Whisking fraction rises early in training | Reproduced |
| Ensembles of ten neurons discriminate at a flat 75 to 78% | Partially reproduced |
| Rfit vectors stabilize during learning | Reproduced |
| Share of later days that differ from a reference day (weak support: it holds with all imaged frames fitted, not with the frames with whisker video alone) | Reproduced |
| Most touch neurons are direction tuned | Reproduced |
| More touch neurons without the neuropil correction | Reproduced |
| Direction tuning stable across days (Figure S7) | Not reproduced |
| Claims by layer, cell class or barrel column (21 claims) | Blocked: metadata insufficient |
| Claims on L4 axons, anesthetized mice, dendrite pairs, nuclei counts, full trimming (12 claims) | Blocked: data missing |
| Single action potentials found by the event detector | Blocked: methods underspecified |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method. The attempt record is
[`attempts/peron-2015-02.yaml`](../../attempts/peron-2015-02.yaml).

- `reproduce_peron_2015.ipynb`: data check, counts, behavior, whisking and direction tuning.
- `reproduce_peron_2015_learning.ipynb`: touch and whisking neurons, ensembles and stability during learning.
- `reproduce_peron_2015_neuropil.ipynb`: touch neurons with and without the neuropil correction, from raw frames.
- `reproduce_peron_2015_controls.ipynb`: the penalty scale on a wider grid, and the session without touches.
- `reproduce_peron_2015_seeds.ipynb`: the touch and whisking fractions of Figure 6B under four more seeds, on all neurons.
- `reproduce_peron_2015_detector.ipynb`: the decoder's chance level, what the rebuilt event detector does to the learning
  claims, the reading of Figure 6H that its outcome rests on, and further readings of Figures 6H and S7.
- `earlier_findings.ipynb`: findings of the earlier attempt `peron-2015-01` that this one did not report, checked again.
- `peron.py`: loading the CRCNS files, event detection, the encoding model, and the other measures, with the
  passage of the paper each parameter comes from. Other notebooks on these datasets can import it.

Three sessions need care: an198503_2013_03_21 carries the trial table of the day before, and the imaging trials are
labelled one too high in an194672_2013_01_31 before trial 163 and in the whole of an171923_2012_06_04.
