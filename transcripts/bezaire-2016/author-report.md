I finished steps 1 to 5 of the Author section and ran the handover (step 6). `tools/entry.py all` passed: check gave 0 errors and the notebook ran in 660 s from a clean environment. Nothing is committed. The verifier's package is in `executed/bezaire-2016/handover/`.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| network-size | reproduced |
| table1-synapse-counts | reproduced (all 99 entries) |
| table2-benchmarks | reproduced |
| resources-4s | partially reproduced, assumed |
| afferent-spikes-per-cycle | reproduced |
| fig4-pyr-theta-peak | partially reproduced |
| fig4b-celltype-theta | reproduced |
| fig4d-gamma-71hz | not reproduced |
| fig4a-theta-onset | reproduced |
| fig4a-theta-stable | reproduced, assumed |
| fig4c-gamma-at-trough | reproduced |
| table5-phases | reproduced |
| table5-modulation | partially reproduced |
| table5-firing-rates | not reproduced |
| fig5a, fig5c, fig5d, discussion-axo-pv-state | reproduced |
| scaled-inhibition-sparse-firing | blocked: data_missing |
| fig6a, fig6b, fig6d, fig6e, fig6f-converge-to-pv, fig6g | partially reproduced |
| fig6-supp1b, fig6f-variable-rmp, fig6h, fig6-supp1h | reproduced |
| fig6c-pyr-pyr-connections | not reproduced |
| gabaa-weight-300x | reproduced (with outside input) |

Most of the partial outcomes have one cause. The claims file defines local cells as those within 100 µm of the electrode, as the figure legends say. At that radius the peak frequencies and patterns match, but the SDF powers are about 500 times below Table 7. With the code's radius (each run's `MaxEDist`, 500 µm, around (2000, 500) µm), every Table 7 row matches, and so do Table 5's modulation levels and its Rayleigh p-values. I show that variant beside every result, but no outcome rests on it.

## 2. Dataset, assumptions and questions

**Dataset.** sim-1 is unversioned, so it is pinned as `unversioned` with its DOI, and the MD5 sums from `checksums.md5` are listed in the notebook header. Every archive's MD5 matched while streaming. The main findings:
- **4 s control missing.** The 4 s control of Figures 3 to 5 (`ca1_nlfp_long_exc_065_01_02` in the descriptor) is not in sim-1. The paper's own OSF project, OSF:v4ceh (doi:10.17605/OSF.IO/V4CEH, cited in the Methods), holds a matching run under another name, `ca1_centerlfp_long_exc_065_01`. I used it and listed it under `inputs`. **The paper should be listed on OSF:v4ceh.**
- **Other runs not deposited:** Figure 6C with the recurrent connections removed, the first Figure 6H control, the scaled-up inhibition run, and the 5 and 2 mV resting-potential runs.
- **Runs end early.** Both Figure 6D runs end at 2900 ms; their receipts say 4000 ms and the descriptor says 1600 ms. The halved-connections run ends at 1900 of 2000 ms.
- **Minor problems:** bad UID and RunName fields in two receipts, `memory.dat` covers one process only, the descriptor gives the convergence steps in the wrong order, and `old/` and `tmp/` hold copies that differ from `live/`.
- **About the paper:** Table 5's firing-rate column is permuted across cell types (each value is another type's rate, within 0.05 Hz). The text's 5.19e9 synapses is 5.14e9 in the data and in Table 1.

**Assumptions:**
- The OSF run is the paper's control.
- Total memory is host 0's reading times the number of processors.
- The criterion of fig4a-theta-stable is applied as written, although its "peak within 5 to 10 Hz" test cannot fail.

**Questions for the paper's authors** (`methods_unavailable` and `code_mismatch` findings): which radius and electrode point the figures used; which signal gives the 71 Hz gamma; and the spectrogram parameters and stability test.

**Question to a reader** (`questions/bezaire-2016.yaml`): should the code's radius (`MaxEDist`) and the run's electrode point be a named variant reading? The claims header describes `NearElectrode.m` without noting that its radius comes from `MaxEDist`.

## 3. Protocol issues

1. `crcns.md` describes zip archives read in place with fsspec. sim-1 holds tar.gz archives, which cannot be read at random. I streamed each one with a single GET through `tarfile`, with nothing written to disk. Range requests through fsspec also hit HTTP 429 on OSF.
2. It is unclear whether a paper deposit that the registry does not list belongs under `datasets` or `inputs`. I put it under `inputs`, as step 1.4 says.
3. The question route covers only a claims file that misreads the paper. Here the file follows the legends but omits the code's variant that reader step 2 requires. I treated that as grounds for a question.
4. `measured` has no way to mark an expected value that cannot be tested, such as a missing run. For resources-4s I recorded three values against four expected values and explained this in the notes.
5. "Record the first reading" covers the case where several readings match. When none match, I recorded the first reading listed.
6. The clock check in step 2 is written for trial tables. For simulations I used an LFP shift test, which only shows the streams are consistent with a shared clock (they share one by construction).
7. Seeds did not apply: no analysis uses random draws.

## 4. Runtime and failures

- **Runtime:** the whole session took about 1 h 20 min (11:35 to 12:53 UTC). The notebook takes about 11 min and streams 15.3 GB with a 2.7 GB peak memory.
- **Failures:** none in the final run.
- **Blocked command:** one `sed` read of a saved tool-output file needed an approval this session cannot grant. I re-ran the output into $TMPDIR instead.
- **Placeholder files:** the untracked entries in the repository root (`.bashrc`, `scripts`, `.idea` and others) are character-device files dated 11:34, from before this run started. I left them alone.
