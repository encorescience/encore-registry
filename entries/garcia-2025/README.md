# Garcia et al. (2025): a short-latency auditory pathway to deep cortical layers

Tests the findings of [Garcia et al. (2025)](https://doi.org/10.1038/s41467-025-61020-9) on the
paper's seven dandisets: the tracing images in DANDI:001344, 001345, 001346 and 001353, and the
probe recordings in DANDI:001419, 001420 and 001421.

| Claim | Outcome |
|---|---|
| A1 L4 gets its thalamic input mainly from rostral MGv | Reproduced |
| A2 L4 gets it mainly from caudal MGv | Reproduced |
| A2 L4 gets more from MGd than A1 L4 does | Blocked: methods underspecified |
| The two parts of MGv meet at -3.30 mm | Reproduced |
| L6 of A1 and A2 gets most input from MGm, SG and BIC | Reproduced |
| The A1 L6 and A2 L6 inputs overlap, A2 slightly caudal | Reproduced |
| A2 L4 gets five times more from caudal MGv than from MGd | Blocked: methods underspecified |
| Rostral MGv gets its midbrain input mainly from CIC | Blocked: methods underspecified |
| MGd gets it from the shell of the inferior colliculus | Reproduced |
| Caudal MGv resembles MGd | Reproduced |
| MGd and caudal MGv: shell input mainly from DCIC | Partially reproduced |
| TRIO starter cells lie in MGm and rostral BIC | Reproduced |
| Their inputs lie in DCIC and ECIC, few in CIC | Reproduced |
| Most of these shell inputs are in ECIC | Reproduced |
| 43% of them are rostral to -4.90 mm, 12% for caudal MGv, 20% for MGd | Partially reproduced |
| Contralateral cochlear nucleus inputs are 0.3% of those in the inferior colliculus | Blocked: data missing |
| No-Cre controls have no input neurons | Not reproduced |
| AVCN, PVCN and DCN project to every part of the inferior colliculus | Reproduced |
| CIC gets input mainly from AVCN | Reproduced |
| DCIC and caudal ECIC get it mainly from DCN | Partially reproduced |
| The AVCN and PVCN cells of these lie near the margins | Reproduced |
| Rostral ECIC gets more from AVCN than caudal ECIC | Reproduced |
| Click CSD sinks: L6 before L4, L4 later in A2 | Reproduced |
| The same for tones, about 2 ms later | Partially reproduced: CSD only |
| L6 preference index higher in A2 and for clicks | Not reproduced |
| Two MGm populations split at a peak-trough interval of 0.4 ms | Partially reproduced |
| BIC has two clusters, MGv and MGd long intervals | Partially reproduced |
| MGv spikes are larger and spontaneous rates higher | Reproduced |
| Spike latencies and tuning (ten claims) | Blocked: spike times are whole seconds |
| Rostral BIC belongs with the thalamus (Supplementary Figure 4) | Blocked: images not in the dandisets |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

**Read the tracing results with care.** The dandisets hold images only. The cell counts, the
borders of the divisions, the positions of the sections and the layer injected in each mouse of
001344 are not in them, and were made again here with a cell detector, hand-drawn landmarks and a
match to the Allen atlas. All outcomes on them rest on these assumptions, and several margins are
small. A sample of the detected spots was judged by eye, blind to mouse and division, and a rule
learned from it decides which spots of the retrograde tracers in the midbrain and brainstem count as
cells. The judging was done by the agent that wrote the attempt. Each notebook shows how the result
changes with the choices.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/garcia-2025-02.yaml`](../../attempts/garcia-2025-02.yaml).

- `1_auditory_thalamus.ipynb`, `2_inferior_colliculus.ipynb`, `3_cochlear_nucleus.ipynb`: the
  tracing images. The second takes about ten minutes, most of it placing sections in the atlas.
- `4_recordings.ipynb`: the probe recordings.
- `earlier_findings.ipynb`: findings of the earlier attempt `garcia-2025-01` that this one did not
  report, checked again.
- `garcia.py`: streaming and reducing the images, finding cells, statistics.
- `borders.py`: the landmarks and outlines drawn by hand, and their geometry.
- `atlas.py`: placing sections of the inferior colliculus in the Allen CCF v3.
- `handcheck.py`: the spots judged by eye, the rule learned from them, and the panels of counted cells.
- `ephys.py`: reading the recordings, CSD sinks and spike waveforms.
