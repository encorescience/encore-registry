I judged the one paper the archive links to this dataset. `papers/match/ebrains-487v-4aq.yaml` passes validation (the validator exited without errors).

**doi:10.1073/pnas.2000671117**, "The microcircuits of striatum in silico": **partial** (`by: agent`)
- **What decided it:** the paper's SI Appendix, in the "Synaptic dynamics" section, says the cortical and thalamic input data come from optogenetic activation of "ipsilateral M1, S1, thalamus and contralateral M1", and that "The data traces are available in the Knowledge Graph in EBRAINS." The dataset's four recording files match those four inputs exactly: M1LH, M1RH, S1 and TH.
- **Why partial and not primary:** this is a modelling paper. The dataset only holds the data behind its fits of cortex-to-striatum and thalamus-to-striatum synapse dynamics (Fig. 9A and SI Figs. S8 and S9). Its other findings rest on data held elsewhere:
  - neuron morphology and membrane properties
  - RNA-seq data
  - connectivity and synapse data between striatal neurons, including Planert et al. 2010
  - values read off figures in the literature
- **`data_in`:** the paper names only the Snudda GitHub repository (https://github.com/hjorthmedh/Snudda) as holding its other constraining data.
- **Original study:** the recordings come from Johansson & Silberberg, "The Functional Organization of Cortical and Thalamic…", cited as ref. 28 in the SI. I believe that paper (Cell Reports 2020, which I did not verify) is the primary paper for this dataset, but the archive does not link it.
