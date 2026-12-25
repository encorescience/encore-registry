I've written `claims/lawlor-2018.yaml`. The quote checker reports 20 claims, 20 quotes, 4 statistical values and 0 problems. Nothing is committed.

**Text read:** the PMC author manuscript (PMC6409107), including the main text, Methods, figure legends and Table 1, plus the publisher's supplement (Supplemental Results, Figures S1 to S6, Supplementary Methods). I did not read the version of record. The Pseudo-R2 equations are lost in the extracted text, so their form comes from the code. I read the linked code at github.com/pnlawlor/LNTWP, commit 0c0bc45, but not its sample data file.

**Claims:** 20 findings, all quoted.
- **Statistics:** 4 claims carry a statistics entry: per-neuron bootstrap tests at p < .05 for the basic time warp, comprehensive time warp, spike history and directional tuning.
- **Criteria:** all 20 claims have one; 13 also have expected values with tolerances.
- **On the dataset (16):** unit counts after exclusion; Figs 7 and 8; the four Table 1 rows (basic time warp, shuffle, comprehensive time warp, spike history plus directional tuning); the ordering of effects; prior selection; lambda sensitivity; gain (Fig S3); speed threshold (S4); bin duration (S5); convergence (S6).
- **`data: elsewhere` (4):** the simulations (Figs S1 and S2). The paper's code generates them and they are not deposited.

**Details the paper leaves open, with the readings named:**
- **Which side of zero counts as a "significant" neuron:** (a) the 95% interval lies wholly above zero, or (b) it excludes zero on either side. Table 1's shuffle row supports (a). The code fixes the rest of the bootstrap test: bootci, 1000 resamples of bins.
- **Shuffle direction bins:** the Methods say 45 degrees, but not where the bins sit: (a) centred on multiples of 45 degrees, or (b) with edges at multiples of 45 degrees. The code uses 22.5 degree bins, so that is listed as a variant.
- **Raised-cosine basis widths:** the Methods (75 to 200 ms, and the spike-history widths) disagree with the code's parameters. The Methods are followed and the code's widths are a variant.
- **Fit measure for choosing the prior:** (a) median held-out Pseudo-R2, or (b) summed held-out log likelihood.
- **Gain analysis (Fig S3):** the monkey is not stated: Monkey M, Monkey T, or both pooled.
- **Reach exclusion:** the 12 cm/s peak and multiple-speed-peak rules are in the Methods, but the code does not implement them (`is_reach_wonky.m` is empty). I noted this as open in the file's opening comment without listing readings.
- **Values the paper never gives**, so the file sets them as standard choices: lambda values in the sensitivity test; basis widths when the bin size changes (kept fixed in milliseconds, as the code does).
- **Thresholds I added for vague wording**, each marked in the file as the reader's addition:
  - "same order" and "modestly lower" (effect ordering)
  - "reasonably consistent" (bin duration)
  - "not particularly sensitive" (lambda)
  - per-reach and step-count tests for the by-eye Figs 7 and 8

**Missing or inconsistent:**
- **Monkey M unit count:** the dataset description lists 94 PMd units for MM_S1; the paper says 95. This is flagged for the author.
- **Monkey T session:** the paper names no session. MT_S1 is inferred from its 49 units.
- **Simulated data:** not deposited. The simulation claims depend on regenerating them with the code.
- Nothing the claims needed is missing from the paper.
