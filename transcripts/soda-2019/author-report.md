# Soda et al. (2019) on EBRAINS 4B2J-MWG v1: attempt `soda-2019-01`

All 38 claims are blocked. The dataset holds 12 voltage-sensitive dye (VSD) recordings, and nothing says which genotype, drug or stimulation protocol each one had. The entry, attempt record and handover package are written, and the entry's checks pass with 0 errors. Nothing is committed.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `table1-*`, `fig1*`, `fig2*`, `fig5*` to `fig8*` (24, patch clamp) | Blocked, `data_missing` |
| `fig3ab-wt-center-surround`, `fig3c-core-diameter`, `fig3-weaker-surround-inhibition`, `fig3c-excitation-area`, `fig3b-stovepipe-shift`, `fig4-nmda-component-larger`, `fig4c-nmda-core-diameter` (7) | Blocked, `metadata_insufficient` |
| `fig9*` (7, plasticity maps) | Blocked, `data_missing` |

## 2. The dataset

- **No condition labels (major).** The descriptor says the filename gives the protocol, but it doesn't. The only strain named is Sv129.
- **Most of the paper's data are absent (major).** There are no patch-clamp recordings and no documented before/after HFS recordings. The files come from four mice and at most five slices; Figures 3 and 4 each need ten.
- **Subject 03 "slice1" and "slice2" appear to be one slice (major).** Their background images correlate at 0.89 to 0.93 with at most a 1-pixel shift, against at most 0.61 between mice. The images do not prove it.
- **Undocumented file format (major).** I worked out the `.dml` layout from the bytes, but not the ΔF/F0 scale.
- **Stimulus time and filtering (minor).** A marker sits 66 to 74 ms before the response, unexplained. The stored values do not show the 3 x 3 spatial filter the descriptor states.
- **The paper.** Two printed p-values for Figure 9 do not follow from its means and SEMs, as the claims file already notes.

I also made the Figure 3 excitation/inhibition maps with each recording of a pair in turn treated as the gabazine one. Neither order gave an averaged Mexican hat, so the data cannot supply the missing labels. This is not evidence against the paper.

**Assumptions:** no outcome rests on one. The exploratory maps assume filter kernels and a brightness mask, both stated in `vsdi.py`.

**Questions for the authors** (in the findings):
1. What were the genotype, drug and stimulation for each file, and is it one of the paper's recordings?
2. Is Subject 03 one slice or two?

**Questions for a reader:** none.

## 3. Protocol points

1. **Two block reasons can apply at once.** Figures 3 and 4 lack both labels and enough slices. I used `metadata_insufficient` throughout and put the shortage in the notes.
2. **No guidance when every claim is blocked.** The protocol doesn't say whether an entry is still expected. I wrote one with the data checks and finding cells.
3. **Exploratory analysis of a blocked claim has no defined place.** I gave it its own section and tag, `exploration-ei-balance`, and said no outcome rests on it.
4. **Severity of a probable but unproven mislabelling.** It would be `critical` if certain. I applied the "at most `major`" rule for unsettled problems.
5. **Questions about the data have no field.** `methods_unavailable` covers only the paper's methods, so I put them in the finding statements.
6. **The prompt and protocol pull apart on the pilot notes.** The protocol links them, but I was told not to read them, and did not.

## 4. Runtime and failures

- The final clean run took 22 s.
- The EBRAINS Knowledge Graph page timed out, so I used DataCite and the data descriptor instead. I did not see any extra metadata that page may hold.
- DataCite lists no other dataset linked to this paper. I judged the lab's other EBRAINS datasets by their descriptions only, and did not open their files.
- A web search for the `.dml` format found nothing useful.
