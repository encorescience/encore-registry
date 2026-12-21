I've written `claims/bianchi-2022.yaml`. The quote checker passes: 16 claims, 16 quotes, 0 problems.

**Text read:** the version of record, open access (PMC8873947, JATS via Europe PMC): main text, Methods and figure legends, plus both supplements. S1 gives the Na+ and persistent Na+ (Nap) channel equations; S2 is the article PDF. Nothing the claims need is missing. The figures could not be opened because no PDF renderer is installed, so every number comes from the text. The reference list is missing from the extracted text.

**Code read:** ModelDB 266900, version 18 (2022-01-18). It holds the NEURON model for the laboratory 1 cell 203030003_R (Figure 5, left; Table 1 parameters) and that cell's experimental traces from 0.05 to 0.35 nA. The trace files are named `20303003_R`, one digit shorter than the paper's name. It has no code for the depolarization baseline (DBL), spike threshold, AP amplitude or statistics, and no model of cell 170518_4e.

**Claims:**
- **Counts:** 16 claims, all quoted, none `inferred`; 11 have criteria; 2 statistics (Mann-Whitney p = 0.244, and p < 0.001 for the laboratory comparison).
- **Testable on EBRAINS VAV5-BXU (laboratory 2 only):**
  - the recording sample and cell properties;
  - DBL increases with current in every cell;
  - DBL up to +60 mV above rest;
  - no change in AP amplitude between 0.15 and 0.4 nA (a claim of absence);
  - spike threshold rises with current.
- **Not in the dataset:**
  - The laboratory 1 recordings (32 cells) are not deposited anywhere except seven traces of one cell. So the laboratory comparison and Figure 3A (no 0.4 nA trace) cannot be tested.
  - Model claims (Figures 3B to 9) are `data: elsewhere`. Only the cell 203030003_R model can be run, for Figures 5 to 7.
  - The comparison between the two modeled cells is `with_inputs`: it uses the ModelDB traces of the laboratory 1 cell alongside the dataset.

**Details the paper leaves open, and the readings named:**
- **Which minima make the DBL:** (a) the minima between successive spikes only (one fewer than the spikes), or (b) one per spike, the last running to the end of the step.
- **The five repeats per current:** averaged per cell, or each repeat taken as its own trace.
- **Junction correction:** compare after the −10 mV correction; whether the deposited data already carry it is for the author to find.
- **Spike detection:** eFEL's default, a standard choice.
- **Spike-threshold feature:** the paper names the eFEL tool but not the feature; readings are AP_begin_voltage at its default derivative threshold, or at 20 mV/ms.
- **AP "peak amplitude":** peak voltage, or peak minus onset voltage. Test on traces, with cell means as a variant. The paper does not say whether its sample pooled both laboratories.
- **"Increased systematically":** the DBL at the highest current exceeds that at the lowest, or a positive Spearman correlation.
- **Input resistance:** no method is given. Readings are the steady-state deflection at the 50 pA step, or the subthreshold slope. "n = 35" is read as 7 cells × 5 repeats.
- **Resting potential sign:** printed without a sign, read as −67.4 mV; corrected and uncorrected readings are both named.
- **Laboratory comparison test:** Mann-Whitney or t-test, unassigned per current.
- **Figure 7 shifts:** the maximum over the step, or the value at the step end.
- **Thresholds I set, each marked as a stated choice in the file:**
  - "a few millivolts" read as 5 mV, with 3 mV as a variant;
  - spike counts must match within one spike;
  - a DBL range of at least 20 mV for "wide";
  - a gap of more than 5 mV, matched with the cell that fires faster, for "correlated" DBL ranges between the two modeled cells.

**Missing from the paper that claims needed:**
- the laboratory 1 data;
- the conventional, Nap and synaptic models;
- the cell 170518_4e model;
- the eFEL settings;
- the input-resistance method;
- the initial ion concentrations behind Figure 8.

I did not commit anything.
