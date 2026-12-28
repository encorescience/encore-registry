I wrote `claims/jones-2026.yaml` with 50 claims. The quote check passes, with one exception: two p-values it could not find by itself, which I checked by reading the text.

**What I read**
- **Paper:** the version of record, open access (PMC13107481, the text as served by Europe PMC). That covers the main text, the Fig. 1–5 legends, Methods, the Extended Data Fig. 1–10 legends, and the Data and Code availability statements. There was no PDF, so I read no figure images.
- **Supplement:** only the captions are in the text, not the tables themselves.
- **Code:** github.com/emilyasterjones/AeryJones_2025 at commit dfbbde1. This includes the Yggdrasil package and the extraction and figures notebooks. The code settled the decoder setup, how distance is measured along the track, how local and nonlocal bouts and the fragmented exclusion are defined, the per-mouse tests, the shuffles, the field detection and which days each figure uses.

**Counts**
- 50 claims, all with quotes, none `inferred`.
- 32 claims carry statistics (82 values), 11 carry expected values, and all 50 have criteria.
- `claims_check` still exits non-zero on two values: P = 3.0 × 10⁻⁶ and 2.0 × 10⁻⁶ (Fig. 5e,f). Both are printed that way in the text; the checker doesn't recognise the trailing ".0".
- Tolerances use the paper's ± (s.e.m.) as the protocol asks, with a 10% band counting as a partial reproduction. The two logistic-regression accuracies and one ED5f percentage use 10% instead, because their printed ± values are too narrow to use.

**Details the paper leaves open, and the readings named**
- **Fig. 2f–h numbers:** days 1–20 (code) or 1–10, with fragmented bins included (code) or excluded.
- **Fig. 4c, "identical position bins":** the same 2-cm decoder bin, or the code's per-session 26×26 histogram diagonal.
- **Fig. 4e–g co-firing:**
  - Methods: a 1–10 ms window, with CA1 spikes shuffled into random immobility bouts.
  - Code: a single 10-ms correlogram bin, with spikes shuffled within the same condition's bouts.
- **Fig. 5j/l, paired against unpaired:**
  - By reward identity.
  - Or by the code's destination/non-destination construction.
  - Fig. 5l also allows all choice-reward bouts (code) or inbound bouts only.
- **Fig. 5m duration matching:** the legend samples incorrect bouts to match correct ones; the code takes the nearest-duration correct bout for each incorrect one.
- **Fig. 5d–h chance lines:** the Methods' /210 values, with the code's /230 values as a variant.
- **Smaller open details:**
  - Fig. 3g depth bins.
  - ED5f shuffle percentile.
  - ED7f gamma z-scoring.
  - ED1b days.
  - ED3d denominator.
  - The behavioural claims (Fig. 1b,d, ED1d, ED3b, Fig. 3d,e), where the paper reports no test. There I applied the paper's general statistics rule and said so.

**Inconsistencies in the paper and code, noted in the claims**
- ED6g: the Results say SWRs with nonlocal content are longer, but the legend gives p = 0.24.
- ED5d: the legend says "any non-local vs only non-local"; I followed the Results, which say "only local".
- ED4b prints the same statistics as Fig. 3c.
- The code's spike-removal step for Fig. 3d,e loads a file named "_shuffledspikes", which looks like a slip; I followed the legend.

**Missing from the paper**
- **Supplementary Tables 1–3** (sessions and cells per mouse, all post hoc pairwise comparisons, all shuffled-decoder comparisons). Because of this, `fig5dh-rewards-overrepresented`, `fig5-opposite-side-reward`, `shuffle-model-controls` and the post hoc parts of `fig3fg-ventral-recruitment` and `fig5bc-location` have no pairwise statistics. For `fig5-opposite-side-reward` I wrote the paper's post hoc method into the criterion instead.
- **The source data files.**
- **The depth of the MEC dorsal border per mouse** (Fig. 3f,g) appears only in the code (`border_dict`), not in the text.

No claim uses outside data. Nothing was committed.
