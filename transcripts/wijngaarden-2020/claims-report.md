I wrote `claims/wijngaarden-2020.yaml` and did not commit it. It holds 69 claims and passes the schema. All 69 quotes were found word for word.

The checker still exits non-zero because it can't find two p-values. I confirmed both by reading: they are printed as "9.0 × 10 −8" and "4.0 × 10 −5", with a trailing zero the checker doesn't handle.

**Text read**
- I read the version of record (PMC7609058 full text), with the Methods and the legends of all figure supplements.
- The paper links no analysis code of its own. I read parts of the linked EMDeBruijn/FastEMD code (commit c745c94); it does not fix how the paper used it.
- On Dryad I read only the title and description, including the usage notes that name the deposited variables. I opened no data file.

**Counts**

| Claims | With quote | With statistics | With criterion | With expected values |
|---|---|---|---|---|
| 69 | 69 | 48 | 69 | 33 |

**Main details the paper leaves open** (the readings are in each criterion)
- **EMD score:** the ground distance and its scaling to 0–1. There are four readings, and the printed 0.191 cut-off can tell them apart. The kernel width, unvisited bins and arenas that are not 100 cm are also open.
- **Firing-rate criterion:** the whole day or each session.
- **Manipulation sessions:** the two sessions of a type averaged, or only the first pair. The weight of the added wall in its template is also open.
- **Drop edge:** which cells form the null used to call a cell "affected".
- **Rotation:** which sessions select head-direction cells, which pairs make up "A-B", and whether the null is per cell or pooled.
- **Decoder:** the test (bootstrap or t-test). The width of the head-direction band has no supported reading, so several widths are to be shown.
- **Motion and turning:** the lag step and the form of the t-test.
- **RSC against MEC:** what counts as "near each wall", and which map gives the peak rate.
- **Linear-nonlinear models:** bins, test and folds, which the paper leaves to Hardcastle et al. (2017).

**Bounds I set:** where the paper gives only words or no test, the bound is my reading. This affects arena shapes, the "small fraction" found by the border score, far templates, the "nearly all" of Figure 6B, waveforms, and behaviour under laser light. Most of these criteria say so.

**Missing or inconsistent in the paper**
- No PDF was supplied, so numbers printed only in figures were not read, such as the Venn counts and the Figure 6B proportions.
- The number of MEC border cells used in Figure 6 is not stated.
- The text says eight RSC animals, but the histology supplement shows seven.
- Two printed z values do not fit their samples: −2.95 for 8 drop-edge cells (the largest possible is 2.52), and 1.05 for 7 against 10 of 49 cells (0.80 by a two-proportion test). The criteria say not to match these.
