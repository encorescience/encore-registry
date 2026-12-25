I wrote `claims/lee-2026.yaml`, and the quote checker reports 0 problems. I did not open the dataset's data or files.

**Text read**
- I read the bioRxiv preprint posted 3 September 2026: main text, Methods and figs. S1 to S8 with their legends.
- Significance marks and a few numbers appear only inside figure panels. I read Figs. 1 to 4 from the PDF. I read the supplementary figures from the copies in the authors' code repository, because PDF pages could not be rendered here.
- The linked code was read at commit `9899abb8`. It gives the session dates, epochs and example cells, which the paper leaves out. The Zenodo archive and Docker images were not opened.

**Claims:** there are 29. All have a quote and a criterion, 7 have statistics (8 tests) and 15 have expected values.

**Open details, with the readings named**

| Claim | What the paper leaves open | Readings |
|---|---|---|
| Neuron counts | Type of SD | Sample or population |
| Fig. S1C | Denominator of the 0.6 and 0.7 fractions | Neuron-path pairs or neurons, each with all or only dark-active cells |
| Fig. 1D | No test reported | Peak-order correlation from the code, pooled or per animal |
| Fig. 2C | "Lower for many neurons" | More than half below unity, and a lower median |
| Fig. S4A | "All retained units" | All V1 units, or those above 0.5 Hz in the dark |
| Fig. 3C | Whether the light offset moves in the independent model | Stays or moves |
| Fig. S6C | How the four paths count | Neurons, neuron-path pairs, or the code's version |
| Fig. 4F | Who counts as "not predictable" | All other dark-active units, or only those tested |

**Judged with my own yardstick:** the paper gives no test or threshold for the example cells (Figs. 1B, 1C, 2A), motor similarity (fig. S5B), ripple modulation (fig. S7A,B) or the correlograms (Fig. 4A). Each criterion says what is borrowed or assumed. Fig. 4A can only be judged descriptively.

**Conflicts recorded in the file**
- **Fig. 3:** the Methods transfer the light offset together with the gain, but the code does not. The criterion follows the Methods, with the code's choice as a variant.
- **Fig. S6C:** the text says neurons, but the code counts neuron-path pairs and uses a different additive model.
- **V1 count:** the stated mean of 316.5 per animal implies 1,266 neurons, while the paper gives 1,262.

**Missing from the paper**
- The tuning to specific stimuli of the 27% dark-inactive cells has no measure or count, so that part is not judged.
- The rule for picking the Fig. 4A CA1 cells is not given.
