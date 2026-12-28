I wrote `claims/obermayer-2018.yaml` with 24 claims. The quote checker reports 0 problems, and nothing is committed.

**Text read**
- **Main text:** the version of record, from the Europe PMC open-access copy (PMC6173769). It includes the Results, the figure legends and the Methods.
- **Supplement:** the Supplementary Information PDF (Supplementary Figures 1 to 3), read from the PDF itself.
- **Code:** the paper links none. The analysis was done in Clampfit, Igor Pro, MATLAB and Prism, and the data are "available on request".

**Counts**
- 24 claims, all with a quote and none `inferred`. Quotes for findings that appear only in the supplement come from the main-text sentences that cite it.
- 22 claims have statistics, 44 tests in all. 18 have expected values. Tolerances are the stated s.e.m., or 10% where none is printed.
- All 24 have criteria.
- The claims cover:
  - the K-means split into fast and delayed IPSPs, and how often each was seen
  - the cholinergic effects in mouse: light and bath ACh, the frequency series, and the drug experiments showing the effect runs through heteromeric nicotinic receptors
  - Martinotti cells in mouse: their depolarization, linear summation of inputs, unchanged PC–MC synapses (Fig. 5, Supp. Fig. 3), and their AP delay, number, threshold and frequency
  - the human experiments (Fig. 7 to 10)

**Details the paper leaves open, with the readings named**
- **Baseline in light-ON trials:** the 100 ms before the first presynaptic AP, or before the first light pulse.
- **Time to peak in the cluster analysis:** measured from the start of stimulation, or from the response onset.
- **Which sweeps form the bath conditions:** the last 5 to 20 sweeps of each period, or all sweeps after the first 5 min.
- **Martinotti cell AP measures:** the window for counting APs (the 150 ms train, or the whole response window), and the definition of firing frequency. The AP threshold is set by a standard dV/dt rule, labelled as a standard choice.
- **Fig. 2c, effect of light:** the test is unclear because its df (3, 22) has the frequencies as groups. Readings: paired t-tests at each frequency, or a two-way repeated-measures ANOVA.
- **Fig. 3, drug experiment:** a one-way ANOVA with df (12, 24) fits no six-group design of 13 pairs. Readings: an ANOVA followed by paired tests, or a light-by-drug interaction.
- **Fig. 9, human drug experiment:** the factors of the two-way ANOVA are not named. Readings: condition by pair, or paired t-tests alone.
- **Fig. 4d:** the measure is called an EPSP amplitude but printed as absolute membrane potentials. Readings: baseline against peak in the same sweeps, or peak in no-light against light sweeps.
- **Fig. 5:** what the ANOVA values are: the eight per-AP means per condition (which fits df 21), or per-pair values.
- **Incidence of fast and delayed inhibition (23.36% and 0.4%):** the denominator could be ordered pairs, unordered pairs or recording sessions.
- **Areas and layers pooled:** unstated for the cluster analysis and for the n = 7 fast pairs.
- **Supp. Fig. 2:** the bath-ACh pairs are labelled mPFC in the figure but S1 in panel A, so both areas are to be searched.

**Missing or flawed in the paper**
- No main-text PDF was available, so the group means of Fig. 3 and Fig. 9, shown only in figures, are not used. Those two claims have no expected values.
- The supplement is PDF only, so the checker could not search it. The supplement-only numbers (for example p = 0.3648 and p = 0.0756) were checked by reading the PDF, not mechanically.
- Printing errors are flagged in the criteria:
  - two values printed without a minus sign (68.89 and 50.23 mV), read as negative
  - "F = 1260", likely 1.260
  - a bath s.e.m. of ±1 ms at n = 8, which looks implausibly small, so 10% is used instead
  - the Discussion says human IPSP amplitude increased in ACh, against Fig. 9; the Results and legend are followed
- Fig. 4f needs light-only sweeps to form the expected sum; if the data lack them, that claim cannot be tested.
- The dataset's title names only human neocortex. Whether it also holds the mouse recordings is left for the author to find.
