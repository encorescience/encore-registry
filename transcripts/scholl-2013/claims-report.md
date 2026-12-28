I wrote `claims/scholl-2013.yaml`, and the quote checker passes it with no problems: 25 claims, 25 quotes, 18 statistical values. Nothing is committed.

**Text read.** The version of record, as text extracted from the PDF. The paper has no supplement, and the text includes the Methods and the figure legends. The paper links no code. Two limits of the text:
- **Lost symbols.** The extraction replaced every =, <, >, ± and Greek letter with a junk character, and there was no tool on the runner to render the PDF and read them. I inferred them from context: p-values printed as 0.31 or 0.003 are taken as "p =", while "0.001" and "0.05" are taken as "p <". The file header records this. Quotes are cut with "..." where a symbol is missing.
- **Garbled equations.** The OSI equation and the Gaussian fit equation are unreadable in the text. I reconstructed them from the symbols that survive and from the cited definition (Ringach et al., 2002).

**Claims.**
- **Mouse LGN (10):** population OSI, sine against square gratings (two tests), the tuned fraction, the horizontal bias, tuning width, direction selectivity (DSI), the Figure 2 example cells, receptive-field orientation, and cortical inactivation with muscimol.
- **Mouse V1 (6):** subthreshold input (Vm) against LGN, simple against complex cells, spike OSI higher than LGN and Vm, extracellular units, and depth.
- **Firing rate and noise (2):** OSI against peak firing rate, and the width of the confidence interval against OSI.
- **Cat (4):** LGN, LGN against mouse, V1 Vm, and V1 spikes.
- **Summary (3):** Figure 4B tuning curves, and a mouse-against-cat summary claim.

All 25 have quotes and criteria, and 13 have statistics entries.

**Details the paper leaves open, and the readings named:**
- **Spontaneous rate:** the interleaved blank trials, or the 250 ms pre-stimulus blank.
- **Negative peak responses:** kept as computed, or set to zero.
- **Visual-response ANOVA:** the alpha is not given; 0.05 is used as the standard choice.
- **Which 53 cells:** the paper gives n = 53 for the LGN population. This is read as the 72 cells minus the 19 recorded under muscimol, with all 72 as the second reading. The 42% tuned fraction is read as 30 of 72, with 30 of 53 as the alternative.
- **Tuned cut-off:** OSI above 0.20, or at least 0.20.
- **"Horizontal":** the stimulus orientation value may name the bar orientation or the drift direction.
- **Gaussian fit:** a constant (DC) term for all cells, only for cells with high spontaneous rates, or none.
- **Preferred direction for DSI:** the direction with the largest response, or the one at the vector-average orientation.
- **DSI bootstrap test:** two-sided, one-sided, or with the preferred direction chosen anew in each resample.
- **Paired sine/square test (n = 11):** the rank-sum test, as the Methods' default; a signed-rank test is shown as a variant.
- **Muscimol numbers:** the sentence's placement leaves unclear whether they describe the muscimol cells; they are read as such.
- **Confidence-interval slopes (8.7, 5.4):** the measure is unclear, since slopes above 1 don't fit a width in OSI units. Readings are the width, the width in percent of OSI, or the axes swapped.
- **Cell-type coding for the depth fit:** a 0/1 label or the F1/F0 ratio.
- **Median filter width:** used to remove spikes from Vm; not given.
- **Peak rate:** with or without the spontaneous rate subtracted.

**Problems in the paper itself:**
- The example cells have no identifiers, so that claim can only be judged if the dataset names them.
- For intracellular V1 spikes, the subgroup means (0.31 and 0.29) cannot both sit below the pooled mean of 0.38 for the same 21 cells. These values are reported but not judged.
- The dataset description names only mouse LGN responses to drifting gratings, with a muscimol flag. The V1, cat and sparse-noise claims will likely be untestable, but whether the data are there is the author's to find.
