# Browe, Peng, Nanduri, Prabhakar & Garcia (2023) from Dryad 44j0zpchc

Tests the findings of [Browe et al. (2023)](https://doi.org/10.7554/eLife.81978) on
[DRYAD:44j0zpchc](https://doi.org/10.5061/dryad.44j0zpchc), version 219238, which holds the per-slice and
per-neuron values behind the paper's figures and tables: IrS AMP, I/O ratios, transmission, burst-area
distributions, subnetwork counts, drive currents, action potentials, rheobase and H2S production. Each claim is
tested by recomputing the paper's test on those values.

| Outcome | Claims |
|---|---|
| Reproduced | 31 |
| Partially reproduced | 7 |
| Blocked: data missing (immunohistochemistry images) | 2 |

The partially reproduced claims: Table 1 (XIIn frequency falls at p = 0.044 with ChrMP459, as Table 1 prints; XIIn
amplitude differs between HO-2 null and wild-type at p = 0.0498), Figure 2B (both means outside tolerance),
Figure 2D and Figure 8B (a mean outside tolerance), Figure 3C and Figure 8, figure supplement 1 (one part could not
be tested, as its data are not deposited).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
differences from the paper's method.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/browe-2023-01.yaml`](../../attempts/browe-2023-01.yaml).

Checks made on the data: every file's SHA-256 against Dryad's file list; the README's file list against the
deposit; counts per panel against the paper's n; ranges and units of every measure; values shared between panels
(Table 2 against Table 1 and Figures 1, 2, 4 and 8; Figure 7B against Figures 1D and 2D; Figure 5C against Figure
1C; Figure 9 neurons against Figure 4); repeated rows and I/O columns; the raw layouts of the burst-area and
Table 1 sheets, with formulas; and the empty, "N/A" and zero cells of every I/O file. The deposit has no time series, so no
clock check applies. Problems found, each shown in a cell tagged `finding-...`: recordings deposited twice
(Figures 1D, 1E, 3B, 4A, 4C), four wild-type ChrMP459 slices in the HO-2 null transmission group of Figure 2E, a
missing Figure 3C file, zero cells in subnetwork percentages, a Figure 2B wild-type mean far from the paper's, HO-2
null subsets that cannot be traced to Figure 2, Figure 9 neurons not in Figure 4, transmission above 100%, and
README errors.

- `reproduce_browe_2023.ipynb`: the analysis. It runs in under a minute.
- `browe.py`: reading the staged workbooks (with each file's digest checked against Dryad's list), parsing the
  I/O, burst-area, subnetwork and Table 1 sheets, and the tests. Other notebooks on this dataset can import it.

Dryad needs a token to download, so the files are staged under `/tmp/dryad/44j0zpchc/219238/` before the
notebook runs (`docs/archives/dryad.md`).
