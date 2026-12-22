I've done steps 1 to 6 of the Author protocol for `zynudheen-2026`. Seven claims reproduced without resting on an assumption, six depend on a method choice the paper leaves open, and the response categories are not reproduced under any reading. The entry passes `python tools/entry.py all` from a clean environment, and the handover is built in `executed/zynudheen-2026/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Assumed |
|---|---|---|
| methods-units-bees | reproduced (146 units / 45 bees; exactly 140 / 43 in the Table S2 bees) | no |
| supp-table-s2-depth | reproduced (108.3 to 226.1 µm, matches Table S2 bee by bee) | no |
| fig3c-response-categories | not reproduced (31 bimodal units against the paper's 15 to 18; at most 1 of 5 shares within tolerance under any reading) | no |
| methods-compound-responders | partially reproduced (2 of 4 counts) | yes |
| fig4a-bimodal-enhancement-suppression | reproduced | yes |
| fig4b-bimodal-latency | reproduced, with one row per unit (latency averaged over the two stimulus sets) | yes |
| fig5a-unimodal-contrast-counts | partially reproduced (counts 18 / 20 / 26 against 17 / 29 / 24) | yes |
| fig5a-unimodal-both-directions | reproduced | yes |
| fig5b-unimodal-light-latency | reproduced (p = 0.157) | no |
| fig5c-unimodal-odour-latency | reproduced (p = 0.123) | yes |
| fig5bc-light-faster | reproduced | no |
| fig3a-phasic-responses | not reproduced | yes |
| figs2, fig7, fig8 (model, simulated from the paper's equations, `data: elsewhere`) | reproduced; none depend on the seed | no |

## 2. Dataset, assumptions and questions

**Dataset**
- **Version:** I pinned 0.261207.1523. The other published version, 0.261207.1508, holds the same assets; only the contributor order differs.
- **Extra bees:** the files hold 45 bees and 146 included units. Bees bee038 and bee039 are not in the paper's Table S2, and nothing in the files marks them as outside the paper (finding, minor).
- **Extra stimuli:** every session presented 8 stimuli (also green light and geraniol, 80 trials over 83 minutes). The paper describes 6 stimuli and about 70 minutes (finding, minor).
- **Depth range:** the Methods say 100 to 200 µm, but Table S2 and the files reach 226.1 µm, with four bees deeper than 200 µm (paper inconsistency).
- **Checks that passed:**
  - My rate computed from the spike times matches the authors' stored rates at lag 0 (correlation about 0.9999).
  - Moving the onsets 0.5 s earlier drops the responses from 341 to 80.
  - No unit was deposited twice.

**Assumptions** (each recorded as a deviation; the notebook shows every reading)
- **Kernel width:** the paper does not give it. I used the one the files' own description gives for the authors' script (alpha kernel, σ = 20·√2 ms).
- **Response test:** a 5σ crossing in 0 to 0.4 s. The Methods define non-responsive units as those that "never crossed" the threshold, and the mean-rate test leaves 70% of units non-responsive against the paper's 30%.
- **AUC window:** 0.4 s from the threshold crossing (Figure 2 legend). Results 3.5 implies the recordings' AUC accounted for latency, unlike the model's.
- **Unit set:** the 140 units are the included units of the 43 Table S2 bees.

**Questions for the paper's authors** (three `methods_unavailable` findings)
1. What exactly was the response test? Even the authors' own stored rates give 31 bimodal units.
2. Which AUC window was used?
3. How do the two stimulus sets enter the latency tests, and which unit and set pairs make the 70 contrasts of Figure 5A?

**Questions to a reader:** none.

## 3. Where the protocol was unclear, wrong or missing something
1. **Checker hang:** `tools/entry.py check` ran for an hour and timed out (and again at a 5-minute limit). Its long-literal regex backtracks exponentially on a short tuple of two-digit integers (here 43). I rewrote my list as a split string; the regex needs fixing.
2. **Two rules for readings:** the protocol has one rule for readings of an ambiguous number (the claim holds if any reading matches) and another for open method details (all readings must agree, or the author adopts one as an assumption). The claims file names both kinds in one criterion. I applied "any reading" to the rows, sets and pairs readings, and "adopt as an assumption" to the kernel, response test and AUC window.
3. **Dataset documentation as a source:** the protocol does not say whether the dataset's own description of the authors' code can supply a method detail. I used it as the basis of an assumption, not as a cited passage.
4. **Simulation-only claims:** `data: elsewhere` assumes another archive, but the model claims have no data at all. The checker required an `inputs` entry, so I listed the paper's equations and Table S1 by its DOI.
5. **Extra stimuli finding:** "a mismatch between the files and the paper is about the data" fits poorly when the files are correct and the paper omits something. I followed the rule (`about: data`, minor).
6. **Choosing the response test:** I used the outcome of the mean-rate test (70% non-responsive) as evidence against it, by analogy with the chance-level rule; the protocol covers this only indirectly.

## 4. Runtime and failures
- **Notebook:** 481 s in the clean run, peak memory 0.45 GB.
- **Session:** 13:16 to about 15:30 UTC; the checker hang cost an hour.
- **Nothing else failed.** The repository root shows untracked dotfiles (`.bashrc`, `.idea`, `scripts` and others). They are sandbox device placeholders, not my files, and I left them alone.
