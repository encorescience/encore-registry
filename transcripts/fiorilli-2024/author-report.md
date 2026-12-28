I finished the author steps 1 to 6 for fiorilli-2024. The entry is `entries/fiorilli-2024/` (the notebook `reproduce_fiorilli_2024.ipynb` and the helper `vita.py`), and the record is `attempts/fiorilli-2024-01.yaml`. Lock and `all` pass: the notebook runs in about 1000 s with 0 check errors. The verifier's package is in `executed/fiorilli-2024/handover`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| unit-counts | not reproduced |
| fig1d-above-chance, fig1d-multisensory-better, fig1e-multisensory-regardless-of-touches | reproduced |
| hpc-subfields-pooled | reproduced (only rat-16's units have subregion labels) |
| fig2c, fig2e, fig3d-light-onset-v2l-hpc, fig3e, fig4c-touch-s1bf-hpc, fig4e | partially reproduced |
| fig2d, fig3d-light-onset-absent-s1bf-per, fig4c-touch-absent-v2l-per, fig8b | not reproduced |
| fig9a-licking-defines-iop | not reproduced, resting on an assumption (the paper gives no test) |
| fig5f (both claims), fig8d, per-choice-cells-around-npr, fig10d, fig10f, fig10g, fig10h | blocked, methods_underspecified (analysed, every reading shown) |
| v2l-object-auroc-control | blocked, methods_underspecified (depends on fig5f) |
| v2l-object-a-preference | blocked, metadata_insufficient |
| the 10 decoding claims (fig6a, 6b, 6c, 6f, 6e ×2, 7b, 7c, per-no-object-multisensory, 8c) | blocked, too_large (measured estimate of about 98 h for fig6a and 172 h for fig7b/7c) |

## 2. Dataset, assumptions and questions

**Version.** v1 is the only published version and the one the paper cites, so it is pinned.

**Findings about the data:**
- **Sessions:** 25, where the paper has 27.
- **Area labels:** 247 of rat-27's 288 units have area 'unkown' and carry only a tetrode name. Rat-16 gives its areas in a different field.
- **Unit counts:** the per-rat and per-area counts do not match Supplementary Table S1. Single units under the files' labels are S1BF 88, V2L 129, PER 302 and HPC 124, against the paper's 91, 279, 191 and 179. Counting rat-27's per/peri tetrodes as V2L brings the totals close to the paper's. I show this as variant B throughout.
- **Object codes:** the files use -2, -1, 1 and 2, with no names, so the paper's object A cannot be identified.
- **File format:** the files are neo 0.8 pickles that current neo cannot open. `vita.py` reads them with an unpickler that replaces the neo classes.

**Assumptions:**
- The rate enters the GLM in Hz. I also ran spikes per 100 ms.
- Licks are the beam-break onsets at the chosen port.
- Rat-27's units get their area from the tetrode name.
- HPC units are kept only for rat-14 and rat-16; the paper says HPC was recorded in 2 rats.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- **GLM:** in what unit did the rate enter the Poisson model, and how was the Z statistic formed? With shuffled labels the procedure flags 40 to 60% of units with the rate in Hz and under 1% with spikes per 100 ms, while the paper implies about 5%.
- **Fig. 2:** what was the extent of the warped axis? The median sampling epoch is 0.32 s, which cannot give the implied chance level of about 0.12 on any 8 s axis.

**Questions to a reader:** none.

## 3. Protocol issues
1. The data proxy's `/public/datasets/<id>` route (the one in `docs/archives/ebrains.md` and the prompt) returned 504 for every dataset. The `/buckets/d-<kg_id>/<file>` route served the same files anonymously. I used it and said so in the notebook header and `vita.py`. `archives/ebrains.md` should name this fallback.
2. The protocol does not cover a test whose unit of input changes significance (the Poisson GLM on convolved rates). I used the chance-level rule ("a chance level far from the paper's means the procedure differs, so block") and extended it to every claim that rests on the same GLM selection, including ones where the paper states no chance level for that claim. Under every reading I ran, none of these claims holds; the notes say so.
3. "Develop on a subset" does not say whether derived extracts may be cached on disk while developing. I cached reduced session data in `$TMPDIR` for development only and deleted it. The notebook streams every file.
4. The rule against bold outside "Result" lines conflicts with the habit of bold labels in notebook headers. I removed them.
5. For seed sensitivity, it was unclear whether an outcome is "seed sensitive" when a sub-result changes with the seed but the outcome label does not (V2L in fig4e, HPC in fig3d). I set `seed_sensitive: false` and recorded the per-seed values in the notes.
6. The fig2 criterion fixes reading (b) as "an axis whose epoch shares match the implied chance levels", which the data cannot satisfy. I used an 8 s axis and reported the mismatch.

## 4. Runtime and failures
The run took about 3 h of the 5 h. The final notebook runs in 17 min (about 4 min streaming 5.5 GB, about 8 min of GLM fits) with peak memory around 2 GB. Early on, a first GLM version took 21 min until I vectorised it, and the protocol's dataset route was unusable. Nothing failed in the final run.
