I've written `claims/su-2026.yaml`: 51 claims across both datasets, and every quote matches the paper. `claims_check.py` still exits non-zero. It flags six p-values in ED (Extended Data) Fig. 9h, 14i and 15c because they are printed in LaTeX form, such as `4.2\times {10}^{-4}`. I confirmed all six by reading the text.

## Text and code read
- **Paper:** the version of record, with main text, Methods and all figure and ED legends.
- **Supplement:** Supplementary Tables 1–3 (injection details, model priors) are not in the stored text. No result rests on them.
- **Code:** the paper's linked repositories. The commits are in the file's opening comment.

## Claims

| | Count |
|---|---|
| Total | 51 |
| With a quote / `inferred` | 50 / 1 (ED Fig. 15d) |
| With statistics | 27 |
| With expected values | 24 |
| With a criterion | 51 |
| Resting on `001893` | 6 (one uses transcriptomes held at NeMO) |
| Resting on `001950` | 31 (four need anatomy or gene expression axes from outside) |
| In neither dataset (`elsewhere`) | 14 |

- **Ids:** 48 are reused and 3 are new: `cortical-innervation-by-distance`, `ed9h-spontaneous-lick-preference` and `ed15c-waveform-axis-vs-gene-and-projection`. The opening comment maps the merged ids.
- **Changed values:** the old `001950` file was read from the preprint, so many of its numbers differ from the ones here.
- **Link claims:** I left out `patchseq-transcriptome-link` and `tau-table-link`. They rest on dataset files, so the author would need to add them again.

## Details left open, with the readings named
- **Trials and intervals:** which sessions count, whether ignored cues count, whether the interruption cut applies, and whether no-go cues end an interval.
- **Fig. 4c:** the R² measure (McFadden, Cox and Snell, or squared correlation), and which curve or parameter the 1.50 describes.
- **Fig. 4h:** 241 or 274 neurons; the printed r and p fit 274.
- **ED Fig. 9h:** which sessions are used (259 or all).
- **Fig. 5b:** the denominator of 46.5% (neurons with a coefficient, or all 241).
- **Fig. 5g,h:** whether a switch is judged against the previous trial or the previous responded trial.
- **Fig. 5k and 6j:** which groups the Fisher tests compare (axon sessions, cortex-projecting neurons, or both pooled). The outcome-period test is not in the code.
- **Fig. 6 (main text):** what counts as significant in the 76.8% (outcome coefficient in the kept window, in either window, or the whole model).
- **Fig. 6a:** whether the linear or the kNN test gives P = 3.0 × 10⁻⁴.
- **Fig. 6c:** whether the rank correlation is over trials, per-session bins or session-averaged bins.
- **Fig. 6i:** where the 2 s window sits.
- **Pupil time constant:** averaged over sessions or over units.
- **Anatomy and expression:** how noradrenergic identity was confirmed, which regions the axon density comparison covers, and the form of the ANCOVA.

Where the Methods and the code disagree, the Methods are the main reading and the code is the variant.

## Missing from the paper
- **No test reported:** several findings have none, including Fig. 2c, 2e, 2f, 5e, 6g and 6h. Their decision rules are marked as standard choices.
- **Likely misprint:** ED Fig. 15c gives p = 2.91 × 10⁻² for χ²(2) = 2.46, which should be about 0.29. That comparison is reported but not judged.
- **Other inconsistencies:** these are listed in the opening comment.
