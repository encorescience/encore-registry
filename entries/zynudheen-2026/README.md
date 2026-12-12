# Aliyam Veetil Zynudheen et al. (2026) from dandiset 002133

Tests the findings of [Aliyam Veetil Zynudheen et al. (2026)](https://doi.org/10.3389/fphys.2026.1898182)
on [DANDI:002133](https://dandiarchive.org/dandiset/002133/0.261207.1523), version 0.261207.1523,
which holds the sorted spike times of mushroom body output neuron units recorded with tetrodes in
the vertical lobe of 45 honeybees, during light, odour and light-odour compound stimuli.

| Claim | Outcome |
|---|---|
| 140 units from 43 bees | Reproduced |
| Recording depths 108.3 to 226.1 um | Reproduced |
| Response categories (20% light, 34% odour, 11% bimodal, 30% none, 7 compound only) | Not reproduced |
| Units with a compound response (15 bimodal, 18 light, 39 odour) | Partially reproduced (assumed) |
| Bimodal MBONs show enhancement and suppression, rarely additivity | Reproduced (assumed) |
| Bimodal latencies: compound as fast as light, odour slower | Reproduced (assumed) |
| Unimodal contrasts: 17 near 0, 29 decreased, 24 increased | Partially reproduced (assumed) |
| Both unimodal groups are modulated up and down | Reproduced (assumed) |
| Unimodal light MBONs: light and compound latencies equal | Reproduced |
| Unimodal odour MBONs: odour and compound latencies equal | Reproduced (assumed) |
| Light responses faster than odour responses | Reproduced |
| Most responses phasic, tonic activity more with odour | Not reproduced (assumed) |
| Model: basal ring KCs respond only to the compound | Reproduced (simulation, assumed) |
| Model: A3d feedforward inhibition gives both contrast signs | Reproduced (simulation) |
| Model: A3v feedback inhibition gives both contrast signs | Reproduced (simulation) |

"Assumed" marks an outcome that rests on a method choice the paper leaves open: the kernel width,
the response test, the AUC window, which compound responders form the bimodal group (for the
bimodal latencies), or, for the model, reading "only during the compound" as "only in the compound
condition" (the model's basal ring KCs also respond after the compound's offset). The notebook
shows every reading.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

The paper links no code. The rate kernel is the one the files' own description gives for the
authors' script, and the rate computed from the spike times matches the authors' stored rates.
Under every reading with the crossing test R(b), 30 or 31 of the 140 units come out bimodal, about twice the paper's 15 to 18,
so the groups of the later claims are larger than the paper's (the mean-rate test R(a) gives 1 to 9
bimodal units and leaves 68 to 110 units non-responsive). With the onsets moved 0.5 s
earlier the response test makes about 5 units bimodal by chance, and most bimodal units cross the
threshold by a small margin; computing the threshold from single trials leaves 118 to 137 units
non-responsive.

Checks made in the notebook: the two published versions hold the same files; trial counts (80 per
bee, 10 per stimulus), stimulus labels, onset intervals (62.89 to 64.76 s) and the stored depth
against Table S2; that spike times lie within the stored trial windows; the helper's rate against
the stored rates (lag 0); a contrast of responses at the true onsets against onsets moved 0.5 s
earlier, also as response categories; light against odour latency; the actual width of the
truncated kernels; and a search for units deposited twice (identical spike
times or per-trial counts; none found).

Found about the dataset and the paper: the files hold 45 bees and 146 included units where the
paper analyses 43 bees and 140 units, and nothing in the files marks the two extra bees. Every
session also presented green light and geraniol, which the paper does not mention. Four bees
exceed the 100 to 200 um depth range the Methods give.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/zynudheen-2026-01.yaml`](../../attempts/zynudheen-2026-01.yaml).

- `reproduce_zynudheen_2026.ipynb`: the analysis, five to seven minutes, most of it streaming the files
  and simulating the model.
- `mbon.py`: loading the files, the firing rate, the response test, latency and AUC, and the rate
  propagation model of the paper's Equations 1 to 10. Other notebooks on this dandiset can import it.
