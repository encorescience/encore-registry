The file is ready for an attempt. I made eight corrections and logged three open problems under `checks`. Nothing was committed or pushed.

**Checker result** (before and after my edits): `claims/masoli-2020.yaml: 25 claims, 25 quotes, 5 statistical values, 0 problems`

The statements, quotes, sources, statistics and expected values all match the paper. Each of the paper's main findings has a claim, and every claim comes from this paper.

**Changes, by claim**
- **fig1-early-stable-late-diverse:** Figure 1b shows only the three example cells, but the sentence reads like a statement about all cells. I added both readings: every cell firing at 10 pA, and the example cells only.
- **ppr-adapting-vs-accelerating:** The counts (47 measures from 4 cells) don't establish one PPR measure per train. I added a second reading, each EPSC of a train over the first, and the measure count of each reading is to be reported.
- **fig4-trpm4-currents-accelerating:**
  - The criterion called DISC detection and "maximum charge transfer" unstated but gave no readings. I added two readings for each.
  - It didn't say how cells in the separate TRPM4 set are classed. They are now classed by the 10 pA current-clamp step recorded after the protocol (Figure 4a legend).
  - The 27 comparison cells are "non-accelerating" in the text and "strong-adapting" in the Figure 4c legend. I added both readings.
  - The "no increase" in strong-adapting cells is now judged by the paper's own paired t-test.
- **fig4-trpm4-absent-nonaccelerating:** It uses the same two group readings. The one-sample t-test became a paired t-test against baseline, stated as the paper's default because the paper reports no test for this.
- **fig7a-cav22-ifc-correlation:** The `data` field was missing, which defaults to the dataset. The test uses the 150 models, which are not deposited, so I set `data: elsewhere` with a `where` note.
- **fig7b-potassium-current-adaptation:**
  - The 5 to 10 mV upstroke difference was missing from `expected`. I added it as 7.75 ± 3.25 mV, which is the range widened by 10% of each bound.
  - The criterion placed the K+ currents at the soma, which the legend doesn't say. The location is now open, with soma and all-sections readings.
- **fig8b-ppr-release-probability:** The paper doesn't say how PPRs outside the model curve's range are mapped. I added clipping and extrapolation readings.
- **fig8cd-model-sfc-sn:** The criterion required the accelerating model's SFC to beat the strong-adapting model's at every release probability. The Figure 8c legend says only "at high p", so I added that as a reading. The S/N parts are judged at two synapses, the Figure 6c setup.

**Still open**
- Neither the paper nor the code it links says whether the four example recordings it names are the cells shown in Figures 1 and 2. Three Figure 1 claims treat them that way as one reading and fall back on the whole population.
- The DISC detection thresholds (3 and 5 SD) and the 2 s area windows before and after the protocol are standard choices, not taken from the paper. The fig4 outcome may depend on them.
- Only 4 of the 150 analysed models are deposited. fig7a can't be tested, and fig6b, fig7b and fig8cd rely on the four deposited models standing in for the subtypes.
