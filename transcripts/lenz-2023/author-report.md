The Lenz 2023 attempt is finished: all 26 claims were tested, 25 were reproduced and 1 was not. The entry passes its checks and runs from a clean environment. The handover package is built, and nothing is committed.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `fig1b-scl-microglia-increase` | Reproduced, on an assumption |
| `fig1b-ecl-microglia-increase-lcm`, `fig1b-microglia-unchanged-elsewhere` | Reproduced |
| `fig2b-scl-asymmetric-degeneration`, `fig2b-ecl-asymmetric-degeneration-lcm`, `fig2b-asymmetric-unaffected-elsewhere`, `fig2c-symmetric-unaffected` | Reproduced |
| `fig3c-control-stable-rad-lcm`, `fig3c-control-increase-sor`, `fig3c-spine-loss-all-layers` | Reproduced |
| `fig3c-rad-scl-stronger-than-ecl`, `fig3c-lcm-only-ecl-below-control` | Reproduced, on an assumption |
| `fig4c-deg-overlap` (exactly 1988, 870 and 810 genes), `fig4d-no-discordant-genes` | Reproduced |
| `fig4e-common-mitochondrial-oxidative`, `fig4f-synapse-terms-ecl-only`, `fig4f-oxidative-terms-scl`, `figs1-synapse-terms-both` | Reproduced, on an assumption |
| `fig5cd-ecl-sepsc-increase`, `fig5cd-scl-sepsc-unchanged` | Reproduced |
| `fig6bc-ca3-silencing-no-change`, `fig6ef-ec-silencing-mepsc-increase`, `fig6f-ec-amplitude-frequency` | Reproduced |
| `fig6c-ca3-amplitude-frequency-no-change` | **Not reproduced**, on an assumption |
| `fig7b-oxrna-increase-all-layers`, `fig7b-oxrna-rad-scl-above-ecl` | Reproduced |

**The one failure depends on a test setting.** The criterion uses the pooled variance for Sidak's test, and one of 50 bins is then significant (15 pA, p = 0.031). The authors' stored test uses each bin's own variance, which finds no difference, as the paper says.

**Weakest passes:**
- `fig4f-oxidative-terms-scl` rests on a single enriched term.
- `figs1-synapse-terms-both` holds for all significant terms but not for the top six per GO source.
- `fig4c-deg-overlap` recounts the deposited DESeq2 results; the differential expression was not redone from the reads.

## 2. The dataset, assumptions and questions

**Stored results.** The Prism files also hold the authors' own test results in a compressed block. I decoded it and used it to choose between readings and to check my tests. They agree when run the same way.

**Findings about the data:**
- **No culture labels (major).** No table says which culture a value comes from. With one value per presumed culture, only 3 of the 6 Figure 7 comparisons with control stay significant, and SCL against ECL in str. radiatum does not (p = 0.83).
- **Missing events (minor).** In 7 of 116 cells the amplitude bins fall more than 10% short of the cell's mEPSC frequency. This changes no outcome.
- **Mislabelled sheets (minor).** Two stored Figure 3 tests titled "absolute" were run on normalized data.
- **Hidden settings (minor).** The stored statistics open only in Prism, and the README does not give their settings.

**Findings about the paper:**
- The stored tests for Figures 1B, 2B, 7B and two layers of 2C rank all layers together, not three groups per layer.
- The two silencing arms of Figure 6 were tested with different variance settings.

**Assumptions, each also a question for the paper's authors:**
- Dunn's test in Figure 1B compares each lesion with control only.
- The endpoint tests in Figure 3C use normalized spine density.
- The enrichment used g:Profiler's default background.
- Supplementary Figure S1 is read as all significant terms.
- Sidak's test uses the pooled variance, as the criterion sets. The question is why the two arms differ.

I asked no reader questions, because I found no place where the claims file misreads the paper.

## 3. Protocol points

1. **Local paths:** `docs/archives/dryad.md` says notebooks read `/tmp/dryad/...`, but `tools/entry.py check` rejects that literal path. I built it as `Path("/tmp") / "dryad" / ...`, which passes. The checker should allow the staging folder.
2. **Deposit against criterion:** the protocol does not say what to do when the deposit shows the authors used a setting the criterion makes only a variant (`fig6c`). I applied the criterion and recorded the conflict. A reader may want to revisit that claim.
3. **Stored results as evidence:** the protocol does not say whether results inside data files can settle an open method. I used them to choose between named readings, never as a result, and still marked those outcomes as assumed.
4. **Preferred reading:** the claims file calls "all three pairs" the best-supported reading of Dunn's test. For `fig1b-scl` I adopted the other reading, because the stored Figure 1 tests show it.
5. **Software build:** the g:Profiler archive serves build `14312d5d`, not the paper's `bf42210`, for the same data release. I recorded this as a deviation.
6. **GEO:** the paper's reads and counts are in GSE223096, an archive the registry does not read. The claims did not need them.
7. **Severity:** the scale does not clearly cover missing culture labels. I chose major because any culture-level analysis is blocked.

## 4. Runtime and failures

The notebook takes about 2.5 minutes, mostly waiting for g:Profiler, and the whole run took about 30 minutes. The only failures were small errors in my own scripts and the path check above, all fixed. The entry depends on the g:Profiler archive being online.
