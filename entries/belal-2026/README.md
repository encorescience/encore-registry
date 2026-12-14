# Belal et al. (2026) on DANDI:001832

Tests the claims of Belal et al. (2026), "Cholinergic interneuron control of GABAergic circuits
targeting spiny projection neurons is disrupted in parkinsonian models" (bioRxiv,
doi:10.64898/2026.06.17.732978), on dandiset 001832, version 0.260611.2102, the only published
version.

The notebook `reproduce_belal_2026.ipynb` streams the 184 whole-cell recordings, the 164 GRAB-ACh
imaging trials and the four RNAscope count tables, and ports the paper's analysis code
(github.com/vernonclarke/analysis_Belal2026 at ff4ef821): peaks, charge transfer, two-component
product-function fits with the code's per-recording settings (`belal_settings.py`), Wilcoxon tests
with Holm adjustment, and mixed models with a cluster bootstrap (`belal.py`).

Of 44 claims, 35 were tested: 30 reproduced, one partially reproduced and four not reproduced
(fig2e, the slow component larger than the fast one in dSPNs; fig3l, the NGFI slow decay similar to
the ChI slow decay; figs2 and figs3, the model's dendritic spike thresholds and its threshold for the
inhibition of somatic spiking by GABA synapses). Two are blocked because the TH images and
cylinder-test scores are not in the dandiset. A second notebook, `simulations_belal_2026.ipynb`,
runs the paper's NEURON model for four of the 11 simulation claims, figs3 without its impedance
part, which is too costly to run; the other seven need hundreds of runs of 600 to 830 ms of
simulated time each and are blocked as too large.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

Checks made in the notebook: group membership and counts against the paper's code, units and
sampling rates, the stimulus clock (current before and after the stored stimulus time), duplicate
recordings (pairwise correlation of all averaged traces), the imaging clock (dF/F before and after
the stimulus), the RNAscope counts per animal and side, and the port's peak amplitudes and fitted
decay constants against the paper's per-cell tables. Peaks match the paper to within 1% in every cell
but one; the fitted decay constants differ in some cells, as the two-component fits are not unique.
