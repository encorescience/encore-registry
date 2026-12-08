I've finished steps 1 to 5 and the handover for arbabi-2023. Of 30 claims, 20 reproduced, 2 partially reproduced and 8 are blocked; none failed. The checks pass with 0 errors, and nothing is committed.

The main thing I found: the paper says its human traces come from DANDI:000209, but none of its 278 human cells are in that dandiset. All 278 are in DANDI:000023 (the Berg et al. release of June 2020, version 0.210914.1900). I tested the human claims on 000023, listed it under `inputs`, and the registry should list this paper on 000023 (relation `reuses`).

**1. Outcomes**

| Claim | Outcome |
|---|---|
| fig1eh-mean-contamination-scores | reproduced |
| fig2a, fig2b, fig2d, fig2e, figs3 | reproduced |
| figs5a, figs5c, figs5d, figs5e, figs7 (Scala) | reproduced |
| fig2c-break-in-time, figs2b-seal-resistance | reproduced |
| fig2f-human-variance-partition | partially reproduced |
| fig4c, fig4ab, fig4g-human | reproduced |
| fig4a-human-variance-explained | reproduced, rests on an assumption |
| fig4def-mouse-pvalb-sema3e | reproduced |
| link-gouwens-dandi (added by me) | reproduced |
| link-berg-dandi (added by me) | partially reproduced: cells in 000023, none in 000209 |
| fig2f-gouwens, fig4g-gouwens-mixed-models, fig4g-gouwens-fi-slope-trend | blocked, too_large (about 300 min for 4,193 files, 133 GB) |
| fig1-umap, fig3a (two claims), fig3c, figs6c | blocked, not_runnable (need Seurat, DESeq2 and hypeR in R) |
| fig1-microglial-markers-in-neurons | blocked, other (the mouse counts' address in the paper's code returns 404) |

**2. Dataset, assumptions and questions**
- **Pinned versions:** DANDI:000020 at 0.210913.1639 and DANDI:000209 at 0.230522.1918, each the only published version.
- **Mouse data:** every scored mouse cell is in 000020, with one animal per subject.
- **Features match the paper:** with the settings of the paper's own notebook, IPFX features, seal resistance and recording dates from the files equal the paper's per-cell tables for nearly all cells. That is 270 of 270 human cells on input resistance and the other subthreshold features, and 167 of 167 mouse cells. No problem was found in the files themselves.
- **fig2f-human (partial):** the paper's values (20.3, 9.25, 2.40, 2.16, 1.66) come out exactly, but only on the code's cell set. That set has no t-type filter and drops 6 cells whose feature extraction failed. On the Methods' set, which the claim names, donor is 18.0 and seal 1.4. Recorded as a `code_mismatch` finding.
- **Other findings about the paper:**
  - The Methods say "replaced by a random intercept" where the code drops the term.
  - The Scala code fits REML where the Methods say maximum likelihood.
  - The Figure 4C example cells have scores 0.81 and 0.072 in the paper's file, where the text says 1.00 and 0.06.
  - The code converts 9 weeks to P90 and 6 weeks to P60 for 25 mice.
- **Assumption (fig4a):** each correlation is taken over the cells that have its variables. This gives 4.99% and 5.08%. Over only the cells that have a depth, the score's share is 4.62%, outside tolerance.
- **Question for the paper's authors:** how the 5.2% and 5.1% were computed.
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. It has no rule for a reused dataset that the paper cites wrongly when the data sit in another dandiset on the same archive. I used 000023 as an input, added a deviation to each human claim, and made the link claim partially reproduced.
2. A link claim's `datasets` can only name the paper's listed datasets, and the protocol says dependent claims are blocked when the link fails. I tested the dependent claims anyway, because the link is complete in 000023, and said so in their notes.
3. Link criteria are written by the author after seeing the data. I wrote them openly as author-added.
4. It is unclear whether a cell-set choice the criterion calls a variant counts as a "reading". I kept the criterion's main set, which is why fig2f-human is partial.
5. A `data: elsewhere` input whose address is dead cannot be `data_missing`. I used `other`.
6. R-only methods cannot be locked in an entry. I used `not_runnable`.
7. There is no guidance on caching intermediate results while developing. Any edit forces a full re-run, so I cached features in a temporary directory outside the entry, for development only.

**4. Runtime and failures**
- About 2 h 10 min of the 5 h (20:18 to about 22:27 UTC).
- Two full runs. Final notebook times: scores 19 s, human 1,190 s, mouse 762 s. Peak worker memory was 3.9 GB.
- IPFX found no long-square features for 8 human and 9 mouse cells. The paper's tables have none for them either.
- Nothing else failed.
- The working tree has untracked dotfiles and a `scripts` device file in the repository root that I did not create (the sandbox made them at 20:17). I left them alone.

The record is `attempts/arbabi-2023-01.yaml`, the entry is `entries/arbabi-2023/`, and the claims file gained only the two link claims and their `depends_on` entries. The handover package is in `executed/arbabi-2023/handover/`.
