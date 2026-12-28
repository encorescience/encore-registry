# Report: attempt agarwal-2018-01 on SPARC:159, version 1

None of the paper's 26 findings could be tested on this dataset. The one check I added, linking the dataset to the paper, holds. The deposit does contain the paper's own recordings, but only from the Supplementary Figure 3 experiment. Cells treated with methyl-beta-cyclodextrin (MbCD, which depletes cholesterol) are mixed in without a label.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `link-figs3-example-traces` (registry check, added by me) | reproduced |
| `figs3c-iso3nm-similar-across-probes` | blocked, metadata insufficient |
| `figs3-mbcd-reduces-myrpalm-responses` | blocked, metadata insufficient |
| `figs3-mbcd-spares-epac2-and-caax` | blocked, metadata insufficient |
| `fig1b`, `figs1`, `fig2c`, `fig2d`, both `figs2` claims | blocked, data missing (no confocal or FRAP recordings) |
| `fig3d` | blocked, data missing (1 uM Iso is never given without IBMX) |
| both `fig4` claims, `pge1-camp-concentration` | blocked, data missing (no PGE1) |
| both `fig5` claims, `basal-camp-concentration`, `figs4`, `iso-3nm-camp-concentration` | blocked, data missing (no MDL12330A) |
| `fig6d` | blocked, data missing (no forskolin dose pair) |
| seven `fig7` claims | blocked, data missing (no PDE2, PDE3 or PDE4 inhibitors) |

## 2. The dataset, assumptions and questions

**Contents.** There are 116 FRET recordings. 45 follow the Supplementary Figure 3 protocol, and 71 use acetylcholine, which the paper does not report.

**Findings about the data:**
- **Critical: treated cells are not labelled.** The published "MbCD" trace is recording `2017_05_15_0005` and the "control" trace is `2017_05_25_0004`. Both match with r of at least 0.999999. The dataset describes the two in the same way.
- **Major: most of the paper's experiments are missing.** So are at least 8 of the 23 Epac2-MyrPalm cells in Supplementary Figure 3.
- **Minor:**
  - Two samples hold the same images, probably two cells in one field of view.
  - The manifest describes every recording as the cytosolic probe, and the probe label `MPE` is undefined.
  - Sex is missing for 21 of 48 subjects, and 11 are female where the paper reports only males.
  - The stored measures and the 0.25 bleed-through constant are undocumented.

**Why I did not assume all 45 cells were controls.** The link shows that is false. Tested together, the 45 cells show no difference across probes (p = 0.16 to 0.36), but that mixes treated and untreated cells. Among random control groups that fit the paper's counts, 0.2 to 3.9% give p < 0.05, so the labels are needed to decide.

**Assumptions.** No outcome rests on one.

**Questions for the paper's authors:**
- Which recordings were treated with MbCD? A list would make the three Supplementary Figure 3 claims testable, at least in part.
- Which frames give R0? The figure fits any window of the last 3 to 10 frames before the drug.
- Is a response read at its peak or at a steady level?

**Questions for a reader.** None.

## 3. Where the protocol was unclear

1. **Labels proven missing.** It does not say what to do when labels are shown to be missing but most possible labellings agree with a claim. I blocked the claims and showed the spread of results.
2. **Reading plotted points from the paper's PDF.** Neither "no figures read from files" nor the outside-data rules cover this. I streamed the supplement, checked its hash, listed it under `inputs`, and used it only to identify recordings.
3. **Link claims.** They are described for matching outside data, not for showing that a deposit is the paper's own. I added one marked `with_inputs`. Its criterion says it was written after I had first seen the match.
4. **Two blocking reasons at once.** Only one can be recorded, so I put the main one in `blocked_by` and the other in the notes.
5. **Severity of shared images.** One recording deposited as two is listed as critical, but two cells from one field is a milder case. I rated it minor.
6. **Checksums in the header.** 116 SHA-256 values do not fit there, so the first code cell prints them.
7. **Reading only what is needed.** The small data streams are scattered through each file, and ranged reads were much slower. I read whole files into memory and wrote none of the dataset's files to disk.
8. **Version of the supplement.** Its bucket gives no object version, so I pinned it by hash.

## 4. Runtime and failures

- The notebook ran from a clean environment in 141 s, and `entry.py` reported 0 errors. The handover package is built.
- The session took about 25 minutes. Nothing was blocked for time or size.
- During development, a slow ranged-read check took nearly 7 minutes and two loads failed on a second image layout. Both are fixed.
- I nearly recorded a false finding about a misplaced probe column. Checking the raw rows caught it, and it is not in the record.
- I ran `tools/claims_check.py` on the claims file, but it only printed its usage text, so the quote check was not run after I added the link claim. That claim has no quote.
- Nothing was committed or pushed.
