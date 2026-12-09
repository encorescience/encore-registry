I checked and corrected `claims/bianchi-2022.yaml`. It is ready for an attempt. Nothing is committed.

**Checker:** `claims/bianchi-2022.yaml: 16 claims, 16 quotes, 2 statistical values, 0 problems`. The result is the same before and after my edits.

**Changes, by claim**
- **lab2-recordings:**
  - The tolerances were 10% of the means. The protocol asks for the paper's own stated spread, so they are now the Methods' SDs: 25.95 MOhm and 3.9 mV.
  - The file said reading n = 35 as cells was impossible. The paper says "Cells selected for recordings", which allows 35 cells recorded with the 7 used as a subset. That is now one of the readings.
  - Using the voltage before the step as the resting potential is now labelled a standard choice, since the Methods don't say how it was measured.
- **fig2a-dbl-up-to-60mv:** one case had no outcome: a maximum below 54 mV with a range under 20 mV. It is now "not reproduced".
- **fig1-ap-amplitude-unchanged:** the file didn't say what happens when the two readings of "peak amplitude" give different results. Now both readings must agree. If they don't, the AP_amplitude feature of eFEL (the paper's feature tool) is adopted as an assumption. "Two-sided" is now labelled a standard choice.
- **fig3a-threshold-shift-10mv:** `expected` was written as a single mapping, unlike every other claim. It is now a one-item list; the values are unchanged.
- **fig4b-nap-increases-excitability:** the persistent Na+ model is in Document S1, section 2, which says it was "used for Fig.5". The main text puts it in Fig. 4B. I noted this in `where`.
- **fig7-predicted-shifts:**
  - The criterion now tests the statement's point that Na+ needs a larger kinetic shift than K+ and Ca2+.
  - The Na+ range is pooled over both cells, but only one cell's model can be run. The criterion now says that cell's shifts must lie inside the widened ranges, written out (Na+ 4.5 to 22 mV, K+ 27 to 55 mV).
- **fig8-ion-concentration-change:**
  - The statement mentions a doubling of internal Na+ and a 15% fall in internal K+; I added both as expected values.
  - I added a criterion: Nernst equation at 35 C applied to the Fig. 7 shifts, as the Results describe. It also gained a dependency on fig7-predicted-shifts.
  - The paper doesn't say how the concentration change splits across the membrane or what the starting concentrations were. Both are named as open.

**Still open** (recorded in the `checks` entry)
- The file's header says the deposited model of cell 203030003_R uses a 500 ms step, but the Methods give 400 ms steps for laboratory 1. I didn't read the code, so the author should confirm this before running fig5 to fig8.
- Several pass/fail thresholds are choices made in this file, not the paper's. Each is labelled as a choice in its criterion:
  - "a few millivolts" read as 5 mV;
  - spike counts within one spike;
  - DBL ranges differing by more than 5 mV;
  - a 20 mV range for "wide";
  - partial reproduction at 5 of 7 cells.
- fig6-cells-differ-dbl-range reads "correlated" as the higher-frequency cell having the larger DBL range. The paper gives no direction.

**Coverage:** every main finding has a claim (Figs 1 to 9, the AP amplitude test and the comparison between laboratories). All claims come from this paper.
