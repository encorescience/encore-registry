Both answers are worked into the entry and the record, but **the clean run failed, so the entry is not ready for a verifier**. Zenodo refused this machine's downloads with a 403 ("unusual traffic from your network") from 07:46 to at least 11:26 UTC, and the notebook needs the paper's source data from there.

Neither answer changed the claims file. One outcome changed, `fig2b-rab3-phosphorylation`.

## Question 1: `fig6f-anxa1-spontaneous-per-mouse`
The reader confirmed the plain integral. I read the paper's code (`transient_by_threshold.m`), and it does not divide by duration either. The division stays as a variant, recorded as a deviation. I updated the notes and conclusions, but no test changed.

| Claim | Earlier | Now | Main numbers |
|---|---|---|---|
| `source-data-link` | not reproduced | not reproduced | part 4 matches 0 of 27 mice (15 of 27 if divided by duration) |
| `fig6f-anxa1-spontaneous-reduced` | reproduced | reproduced | p = 4.8e-72 |
| `fig6f-anxa1-spontaneous-per-mouse` | partially reproduced | partially reproduced | 5 of 8 mice, paper 6 |
| `supp8c-calb1-spontaneous-not-reduced` | reproduced | reproduced | p = 0.051, just above the threshold |

I re-ran the cells for the three spontaneous-release claims outside the entry, and their output was identical to before. `source-data-link` needs Zenodo, so it was not re-run.

## Question 2: `fig2b-rab3-phosphorylation`
The reader left the normalisation for me to take from the paper.

| Claim | Earlier | Now |
|---|---|---|
| `fig2b-rab3-phosphorylation` | not reproduced | partially reproduced, resting on an assumption (`assumed: true`) |

- **Assumption:** I subtract each sample's median. The Methods name no normalisation. The published volcano table fits median-normalised abundances to within 0.004 log2 units, with the sign reversed, and misses the raw ones by 0.62.
- **Result:** 282 peptides are altered under one of the two readings, within tolerance of 289; the other gives 243. RAB3 T86 still goes the opposite way to the claim.
- **Dependence on the choice:** normalising by mean or total gives the same outcome. Without normalisation, 1694 or 1810 peptides are altered and the claim is not reproduced.
- **Timing:** I chose the normalisation after seeing both results, and the record says so.
- **Correction:** the record had said the published values "equal" the median-normalised ones. They only fit closely, and the exact procedure is unknown, so I reworded that finding.

## State of the entry
- **Checks:** `lock` changed nothing and `check` gives 0 errors.
- **Figure 2B cells:** I ran the changed cells only outside the entry, reading the volcano table from the paper's Supplementary Data 1. That came from one `curl` download from Zenodo, made before I had read the block message. I did not use the unblock link or otherwise work around the block.
- **Handover:** I ran it, but it was built from the 07:07 executed copy, so its Figure 2B section is out of date. The record says this too.

**To finish:** once Zenodo allows access, run `python tools/entry.py all entries/chen-2026`, then `python tools/entry.py handover entries/chen-2026`. Check the Figure 2B numbers against the new output, then remove the note about the failed run from that claim in `attempts/chen-2026-03.yaml`.
