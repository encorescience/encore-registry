**Verifier report, round 2: zynudheen-2026-01**

**1. Outcomes and assumptions**

The claims file has 15 claims and the attempt record has 15 outcomes: 9 reproduced, 2 partially_reproduced and 2 not_reproduced, plus 3 model outcomes counted among the reproduced. I agree with all 15.

- **No assumption needed:** methods-units-bees, supp-table-s2-depth, fig3c (no reading matches), fig5b (every rows-(a) reading gives p ≥ 0.05, cell 45), fig5bc (every reading has a lower light median, cell 49), fig7 and fig8. None of these is marked `assumed`.
- **`assumed: true`, all stated and reasonable:**
  - methods-compound-responders: kernel and R(b).
  - fig4a: R(b). The deviation also lists the AUC window, but every R(b) reading passes under both A readings.
  - fig4b: kernel, R(b) and the own-element selection.
  - fig5a-counts: kernel, R(b) and AUC window.
  - fig5a-both-directions: R(b).
  - fig5c: kernel.
  - fig3a: kernel.
  - figs2: "only during the compound" read as "in the compound condition".
- **figs2:** the claims file's wording can fairly be read the stricter way, by time. The record says so openly, and under that reading the claim fails. Acceptable.
- **fig3a:** the record says the outcome rests on the kernel because "the 100 ms kernel meets the whole criterion". The 20 ms kernel with R(b) at the 0.25 variant also passes (cell 52, row 9: 0.008 vs 0.000). My round-1 report missed this too. It does not change the outcome.

**2. Sentences the outputs do not support**

- **README:** "Under every reading, 30 or 31 of the 140 units come out bimodal." Only under every R(b) reading. R(a) gives 1 to 9 bimodal units and the single-trial readings give 0 or 1 (cell 22).
- **README:** "onset intervals (62.9 to 63.1 s)". Cell 5 prints 62.89 to 64.76 s.
- **README:** "about nine minutes". Cell 64 prints 7.1 min. Trivial.
- **Cell 26:** "Under R(a) 98 to 110 units are non-responsive at the three narrower kernels." The 50 ms kernel gives 89 (cell 22, row 16). The record's "68 to 110" is correct.
- **Cell 26:** "only the non-responsive share, under the second bimodal reading (28%), is within tolerance." 27.1% is also within 30 ± 3 under the first reading; cell 22 rows 2 and 3 both mark it within.
- **Cell 26, the record's finding 4 and the notebook Summary:** the stored rates give "the same counts"/"the same categories". Cell 22 row 34 gives 24/38/31/37/10 against 24/37/31/38/10, which is close but not the same.
- **Cell 40 and the record's fig5a notes:** "with A(a) at most one count is [within tolerance] … so the outcome rests on the AUC reading."
  - Cell 39, rows 97 (100 ms, R(a), pairs b) and 104 (100 ms, R(b), pairs a), are A(a) readings with 2 of 3 counts within tolerance, which is partial.
  - The record's own next sentence ("The 100 ms kernel … also gives two of three counts") refers to these A(a) rows.
  - The statement holds only for the adopted kernel.
- **Everything else checks out** against cells 5–63. This covers all other "**Result:" sentences, the Summary, the record's notes, the model numbers, and the KC_br offset numbers. The onset and offset peaks are equal because the PNs reach steady state, which is consistent with Equation 1.
- **My round-1 reasons:** the `verifications` block states them faithfully in its own words, for all 15 claims and problems 1 to 11.

**3. Round-1 points**

**Resolved:**
- **Problem 1:** single-trial sigma is now run (cells 22, 28, 39, 42).
- **Problem 2:** the chance-crossing control is applied to the categories (cell 24) and interpreted in cell 26: about 5 of 31 bimodal units come from chance.
- **Problem 5:** the kernel is now recorded as an assumption, with its reason.
- **Problem 6:** stated as a deviation.
- **Problem 7:** the kernels are called nominal and their actual SDs are printed (cell 7).
- **Problem 8:** stated as a deviation.
- **Problems 9, 10 and 11:** no change was needed.
- **Section C:** the kernel description is printed (cell 7), there is a per-unit bimodal table (cell 25), and the KC_br offset trace is shown (cell 55).

**Remaining items that bear on a conclusion (all disclosed):**
- **Problem 3, group sizes:** neither compound selection matches the paper's groups (27 or 28 bimodal units against 15), so fig4a, fig4b and fig5 are tested on different populations.
- **Problem 4, fig4b:** "reproduced" holds in 4 of 30 combinations, never under rows (a) at the adopted kernel, with p = 0.0009 against a 0.001 cutoff (cell 36). The criterion allows it, but the outcome is fragile.
- **fig5a "rests on the AUC reading":** misstated, as quoted in part 2.
- **Figure values:** still unavailable.

**4. Critical findings**

No finding in the attempt record is rated `critical`.
- **Findings 1 and 2** are rated minor, and their cells show what they state:
  - Finding 1, cell 12: bee038 has 4 units and bee039 has 2; 146 against 140.
  - Finding 2, cell 13: 8 stimuli, 80 trials, 82.9 min.
  
  Minor is right for both. The data are not wrong: the extra stimuli are labelled correctly, and the extra bees are visible by comparison with Table S2.
- **Findings 3 to 7** have no severity: one paper inconsistency and four questions for the authors.
- **Cell 10** finds no unit deposited twice, and cell 7 shows the rates on one clock (lag 0).
