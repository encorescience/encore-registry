# Bezaire, Raikov, Burk, Vyas & Soltesz (2016) from CRCNS sim-1

Tests the findings of [Bezaire et al. (2016)](https://doi.org/10.7554/elife.18566), a full-scale
model of the rat CA1 that generates theta oscillations, on
[CRCNS sim-1](https://doi.org/10.6080/K05H7D60), which holds the results of the paper's
perturbation and benchmark simulations. The 4 s control run of Figures 3 to 5 is not in sim-1; a
4000 ms control run is read from the paper's own OSF project,
[v4ceh](https://doi.org/10.17605/OSF.IO/V4CEH).

| Claim | Outcome |
|---|---|
| Network size and synapse total (338,740 cells, 5.19e9 synapses) | Reproduced |
| Synapse counts of Table 1 | Reproduced |
| Benchmark times of Table 2 | Reproduced |
| Memory and run time of a 4 s simulation | Partially reproduced (assumption) |
| Afferent spikes per theta cycle | Reproduced |
| Pyramidal SDF peaks at 7.8 Hz, gamma 25.4 Hz (with powers) | Reproduced (code reading, assumption) |
| Cell-type SDFs share the 7.8 Hz theta | Reproduced |
| Dominant gamma of 71 Hz | Not reproduced |
| Theta within one period of the start | Reproduced |
| Theta power steady over 4 s | Reproduced (assumption) |
| Gamma envelope largest at the theta trough | Reproduced |
| Preferred theta phases of Table 5 | Reproduced |
| Theta modulation levels of Table 5 | Partially reproduced |
| Firing rates of Table 5 | Not reproduced |
| Two interneuron groups by phase; phase and modulation correlated | Reproduced |
| Comparison with anesthetized and awake phases (two claims) | Reproduced |
| Scaled-up inhibition gives sparse pyramidal firing | Blocked: data missing |
| Excitation levels (Figure 6A) | Reproduced (code reading, assumption) |
| Muting each cell type (Figure 6B) | Reproduced (code reading, assumption) |
| Peak frequencies after muting | Reproduced (code reading, assumption) |
| Pyramidal-to-pyramidal connections (Figure 6C) | Not reproduced |
| PV+ against SOM+ disinhibition (Figure 6D) | Partially reproduced |
| Single interneuron profile, convergence to PV+ basket cells, all-PV+ excitation (Figure 6E to G) | Reproduced (code reading, assumption; three claims) |
| Variable resting potential | Reproduced |
| GABA-B removal and the strong GABA-A synapse (Figure 6H, two claims) | Reproduced |
| GABA-A conductance raised almost 300 times | Reproduced (outside input) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

After this attempt asked about it, a reader amended the claims file (open detail 4): local cells
are taken (i) within 100 um of the Methods' electrode point, as the paper's legends say, or (ii)
within each run's own `MaxEDist` of its own `ElectrodePoint`, as the paper's code does, an outcome
under (ii) resting on the code. The runs record 500 um in most 2000 ms runs, without an electrode
point, and 100 um around (2000, 500) um in the 4 s control and the Figure 6C and 6D runs. "Code
reading, assumption" marks outcomes that hold under (ii) only with the point assumed for the runs
that record none, (2000, 500) um; around the code's default or the Methods' point they are partially
reproduced or not reproduced. At 100 um Table 7's absolute powers are several hundred times the
measured ones (for example 883 against 5.0e5 for the 4 s control), and the Figure
6C pattern fails in every reading, which is why Figure 6C and 6D, whose runs record 100 um, keep
their outcomes. The Figure 6B pattern also fails at 100 um under reading (i). With 100 um around
(2000, 500) um in every run, a variant added after the first verification, the patterns of Figure
6A and 6B hold; they fail only around the two points near the arena's longitudinal edge. The
assumed point rests on the other runs' receipts. A test of where the LFP analog was computed does
not settle it: in the three runs that record (2000, 500) um, the LFP's gamma band follows the cells
near the arena's edge, while in the runs that record no point it follows those near (2000, 500) um.
Either the test does not locate the electrode, or the receipts' point is not where the LFP was
computed. Table 5's firing rates match the data's rates of other cell types: the column appears
permuted in the paper.

Checks made on the data: MD5 of every archive against `checksums.md5`; run names, stimulation
rates and durations against the receipts and the descriptor; spike counts against `sumnumout.txt`;
cell types and gid ranges across runs; positions against the arena and layer sizes; LFP sampling
step; spike and LFP clocks (phase shift test).

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/bezaire-2016-01.yaml`](../../attempts/bezaire-2016-01.yaml).

- `reproduce_bezaire_2016.ipynb`: the analysis. It streams about 15 GB and takes about 14
  minutes, most of it reading the archives.
- `ca1sim.py`: streaming the run archives, the SimTracker measures (SDF, Welch spectrum, LFP
  filter, spike phases) and the per-run summaries. Other notebooks on sim-1 can import it.
