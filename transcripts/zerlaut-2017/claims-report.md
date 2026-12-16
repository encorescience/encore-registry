I wrote `claims/zerlaut-2017.yaml`, and the quote checker passes: 17 claims, 17 quotes, 1 statistical value, 0 problems. Nothing is committed.

**Text read.** The version of record from Europe PMC (PMC5409182): main text, Table 1, figure legends, Methods, the legends of S1 to S5 Figs, and the S1 Text (the mathematical derivation). No PDF of the main article was supplied.

**Code read.** The Bitbucket link in the paper's Data Availability statement now returns HTTP 410 (gone). I read the repository of the same name on the first author's GitHub instead, https://github.com/yzerlaut/diverse_coupling_to_synaptic_activity, at commit e98d61f. It holds the impedance calibration code, 13 mouse impedance tables (matching the paper's n = 13), the 30 firing response cells and the code for Fig 5 and 6. I did not look at any data values.

**Claims.**
- **Counts:** all 17 have quotes. One has a statistics entry (Pearson, c < 0.4, p > 0.01). Twelve have criteria and eight have expected values.
- **On the dataset (7 claims):** the cell properties in the Methods, the input resistance range, the power-law exponent near -0.7, the phase dip around 100 Hz, the Table 1 grid fit, the size trend, and the model underestimating phase variation above 20 Hz.
- **Data elsewhere (10 claims):** the synapse count, Figs 3 to 6, S3, S4/S5, and the Discussion claim. These rest on the 30 firing response cells or on the model code, both pointed to the GitHub repo at commit e98d61f.

**Details the paper leaves open, with the readings named:**
- **Leak conductance unit.** Table 1 prints 325 µS/cm², but the code's grid gives 32.5 µS/cm². Only 32.5 matches the reported 32.4 ms time constant. Both readings select the same grid point, which is what the claim tests.
- **Grid range.** The Methods give 2 to 7 branches; the code uses 2 to 6. The criterion follows the code and runs the Methods grid as a variant.
- **Input resistance and time constant (Methods).** Taken either from the low-frequency impedance modulus or from a step response, if the dataset has one.
- **Frequency range of the -0.7 exponent.** 10 to 450 Hz, or 50 to 450 Hz.
- **What the 100 Hz phase dip is compared with.** The best single-compartment RC fit, or the data's own phase peak.
- **Size trend.** The phase band is 1 to 20 Hz or 20 to 450 Hz. The paper names no test, so a one-sided Spearman correlation is the stated standard choice.
- **"Almost one order of magnitude".** Read as a ratio of 5 to 11.
- **Fig 6 response measure.** The text's "mean response change" or the code's mean response over the range. The balance point is -55 mV in the text and -54 mV in the code, the latter run as a variant.

**Missing.** The Pearson values printed inside the Fig 6 panels are not in the text, and no main-article PDF was supplied to read them from. So the Fig 6 claims have no expected values, and "strong" correlation is judged against the paper's own bound for no effect (c < 0.4, p > 0.01).

**Note for the author.** The archive's match record says the dataset lists 18 cells against the paper's 13; I took that from the record, not from the data. Which cells correspond is for the author to work out.
