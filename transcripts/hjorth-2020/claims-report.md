I wrote `claims/hjorth-2020.yaml` with 22 claims. The quote checker passes with no problems.

**Text read.** I read the version of record from Europe PMC (PMC7197017): the main text, figure legends and short Methods, plus the full SI Appendix extracted into the same `.txt` (Methods, Figs. S1–S9 legends, Tables S1–S11). The main-text reference list is not in the extraction, so the claims cite references by number. I did not open the PDF.

**Code read.** Hjorthmedh/Snudda at commit ff6e2bad (30 April 2020, the last commit before publication). It settles three things the Methods leave open:
- how PSP amplitudes are measured: pulse timing, peak windows, and the baseline taken from the exponential decay of the previous PSP;
- which recorded cells each model was fitted to: dSPN e150602_c1, e150917_c6/c9/c10; iSPN e150908_c4, e150917_c11, e151123_c1, e160118_c10; ChIN e170614_cell6; LTS Experiment-9862;
- the input file names and data type for the 487V-4AQ recordings.

**Claims.** All 22 have quotes. None have statistics, because the paper reports no tests. Four have expected values: 9 LTS experiments, 4 FS cells, terminal branches at 80% of dendritic length, and the 0.7% SPN-to-ChIN connection estimate. The network's 6.46 million synapses is a fifth expected value. All the others are judged by a criterion.
- **Tested on the recordings alone (5):**
  - iSPNs have a lower rheobase than dSPNs (MZE0-BH5);
  - the LTS has high input resistance and a large time constant;
  - nine experiments on one LTS cell show high subthreshold variability (5GE0-6MF);
  - the ChIN shows a prominent Ih sag (3NTS-Q0B);
  - cortical inputs are depressing and thalamic input is facilitating (487V-4AQ).
- **Recordings plus the Snudda models (6, `with_inputs`):** model fits for dSPN, iSPN, LTS and ChIN, and the synaptic model fits in Fig. S8.
- **Model or literature data only (11, `elsewhere`):** FS fits, dendritic plateaus, calcium falloff from backpropagating spikes, ChIN rebound and pause, dopamine modulation, connection probabilities, the 0.7% estimate, the 6.46 million synapses, the dopamine response of the network, in vivo rates, and dSPN-to-dSPN facilitation.

**Details the paper leaves open, with the readings named in each criterion:**
- **Facilitation and depression:** measured as 2nd/1st or 8th/1st PSP. "dSPN" means D1-labelled cells only, or all SPNs, since the fitted files pool them as "MS". "Several" cortical sources means two or all three.
- **The optimizer's 2 SD acceptance rule:** the population is either the repeated sweeps of one cell or all recorded cells of that type. The full feature list is not given.
- **Rheobase:** the step amplitude alone or with the holding current; computed on the four modelled cells or on every recording.
- **"High" input resistance and time constant:** compared with the SPNs, or with the SPNs and the ChIN.
- **"Prominent" sag:** a sag ratio above 0.1, or a sag larger than 2 SD of the steady-state voltage.
- **"High" LTS variability:** the voltage-current curves of the nine experiments overlap. This is the only reading I could fix.
- **Plateaus:** match the experimental midpoints, or are NMDA-dependent and long-lasting.
- **Calcium falloff:** the fitted value at 100 µm is below half, or the length constant is under 100 µm.
- **Fig. 10:** the dopamine window is compared with the window before it, or with a run without dopamine. The signal timings are not given.
- **"Similar" to in vivo rates:** within the reported range, or within a factor of two.
- **Not fixed by anything:** whether M1LH or M1RH is the ipsilateral input, and the hyperpolarizing step used for the rebound in Fig. 5C.

**Missing from the paper.**
- **Feature extraction code:** the single-cell optimization setup (BluePyOpt and eFEL feature definitions and protocols) is not in the linked code.
- **Literature counts:** the per-pair counts for the Wilson intervals of the connection probabilities have to come from the cited papers.
- **NeuroMorpho list:** the 499 reconstructions used for Fig. S2 are not listed.
- **Unlisted deposits:** the paper names other EBRAINS deposits that are not listed as its datasets. These are the FS recordings and models (10.25493/E883-NFA) and the morphologies YP8N-HD2, 3FNQ-5KG, DVPH-RDE, 3EV4-TDG and ADRK-VJP. E883-NFA is needed for the FS fit claim.
