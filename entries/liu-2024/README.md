# Liu, Nair et al. (2024) on DANDI:001097

Tests the findings of [Liu, Nair, Coria, Linderman and Anderson (2024)](https://doi.org/10.1038/s41586-024-07916-w),
"Encoding of female mating dynamics by a hypothalamic line attractor", on
[DANDI:001097](https://dandiarchive.org/dandiset/001097/0.260624.0330), version 0.260624.0330, which this attempt
was asked to read. The paper links to version 0.240814.1849
(doi:10.48324/dandi.001097/0.240814.1849), which holds only the two per-mouse files with the rSLDS
weights. The data are streamed from the archive. The rSLDS models are fit with the package the paper names (ssm, at
commit eb6c8aa), using the settings of the authors' sample code (github.com/neuralcomputation/hypothalamic-dynamics,
commit 28fee70). One perturbation session that is not in the dandiset is read from that repository.

This is the version after the third verification round, which reviewed one change of outcome (Fig. 3a); each notebook says what
changed.

| Notebook | Claims |
|---|---|
| `liu2024_behaviour_cells.ipynb` | data check and findings; behaviour (Fig. 1), choice probability, GLMs, ACHW, pencil cup, the deposited weights (Extended Data Figs. 6e and 7), population mean (Extended Data Fig. 10c) |
| `rslds.ipynb` | rSLDS fits to the 15 receptive sessions, the 8 male-inhibition sessions and 7 more sessions with ejaculation (Figs. 3 and 4) |
| `rslds_cv.ipynb` | cross-validated rSLDS fits (Fig. 3a) and the number of states |
| `rslds_cycle.ipynb` | rSLDS fits across the oestrus cycle and after ovariectomy (Fig. 5c, Extended Data Fig. 9j) |
| `rslds_estrogen.ipynb` | rSLDS fits to the 42 oestrogen-injected trials (Fig. 5k) |
| `earlier_findings.ipynb` | no claim; the findings of the earlier attempt `liu-2024-01` that this one did not report, checked on the same version |

| Claim | Outcome |
|---|---|
| Accepting rises, resistance rises then falls (Fig. 1b) | Reproduced |
| 83.9% of female mating time is male-responsive (Fig. 1c) | Reproduced |
| Males spend 11.3 times more time in self-initiated behaviour (Fig. 1d) | Reproduced (one reading) |
| Mean interbout interval 13.7 s (Fig. 1e) | Reproduced |
| Social behaviour in 62% of bouts and 23% of intervals (Fig. 1g) | Reproduced (one reading) |
| 2 to 13% of cells tuned by choice probability (Fig. 2c) | Not reproduced |
| Behaviour GLMs explain 8, 14 and 15% (Fig. 2e) | Partially reproduced |
| Coupling raises cvR2 to 0.46 (Fig. 2f) | Reproduced (assumed penalty) |
| 30% of cells with ACHW above 25 s, mean 20 s (Fig. 2i) | Not reproduced |
| Shorter ACHW with the male under a pencil cup (Extended Data Fig. 3b) | Partially reproduced (assumed period) |
| rSLDS explains 64% of variance (Fig. 3a) | Not reproduced (assumed interval: 26% at 10 s, against 21% for a prediction of no change) |
| One dimension with a long time constant (Fig. 3c) | Partially reproduced (assumed state) |
| Integrator model, cvR2 0.88, time constant above 200 s (Extended Data Fig. 3s) | Not reproduced |
| 56% of contributing cells ramp (Extended Data Fig. 4b) | Not reproduced (assumed ramp) |
| Perturbation relaxes back to the attractor (Fig. 3k) | Blocked: data missing (one public example shown) |
| No decoding of bouts against intervals, activity as high (Fig. 4b) | Partially reproduced (seed-sensitive) |
| Elevated during male inhibition (Fig. 4d) | Partially reproduced (assumed sessions) |
| Peak before ejaculation (Fig. 4h) | Not reproduced |
| Line attractor on receptive, not unreceptive, days (Fig. 5c) | Not reproduced |
| Projection low on unreceptive days (Extended Data Fig. 6e) | Partially reproduced (assumed factor) |
| Weighted cells' ACHW lower on unreceptive days (Extended Data Fig. 7) | Partially reproduced |
| Attractor lost after ovariectomy, back after priming (Extended Data Fig. 9j) | Partially reproduced (seed-sensitive) |
| Integration dimension correlates with receptivity, r2 0.62 (Fig. 5k) | Partially reproduced (projection reading, seed-sensitive) |
| Population mean does not (Extended Data Fig. 10c) | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

Checks made on the data (`sanity` cells): file lists of the versions; counts of sessions, mice, frames and cells by
experiment; frame rate and timestamps; the trace scale against the description; behaviour labels by channel;
interval order; the clock of the neural and behaviour streams (cell-behaviour correlation against shifted labels);
recordings deposited twice; the cells of the weight files against the session files, and their rSLDS weights against
the fitted ones; the duration of the optogenetic intervals and male behaviour during them.

Findings about the data: m764's natural-cycle day 1 and its OVX hormone-primed session are the same recording, and the
files do not show which label is wrong; the m776 wireless-opto and primed sessions hold the same traces, which follow the
wireless-opto annotations; m541 day 2 and m542 day 1 appear to be one recording filed under two mice; the weight file
labelled m542 holds the cells of mouse 543; in three sessions (one of them the m776 primed file) the traces follow the
annotations best at a shift outside the 0 to 3 s of the other 102; raw-fluorescence series are labelled in lumens and one is z-scored; the device is called two-photon and the session
start times are the conversion date; the pencil-cup period is not marked; the `laser_on` intervals are male
inhibition, which the files do not say; the paper's perturbation of the female's VMHvl is not in the dandiset.

The Fig. 3a outcome depends on the interval of the forward simulation, which the paper does not give. At 5 s the score is 46%, and an
interval between 2 and 5 s would match the paper's 64%, but a prediction of no change passes through 64% in the same span.

All five notebooks were executed in full with this text in place.
