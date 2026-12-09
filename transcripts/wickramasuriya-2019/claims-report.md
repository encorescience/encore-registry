I wrote `claims/wickramasuriya-2019.yaml`, and the quote checker passes it: 13 claims, 13 quotes, 0 problems. Nothing is committed.

**Text read:** the open-access version of record from Europe PMC (PMC6692489, as flattened text). I read the Introduction, Methods, Results, Discussion, Tables 1 to 3 and the figure legends.
- The paper has no supplement and links no code.
- No PDF was supplied, so I did not see Figures 2 to 4, only their legends.
- The equations, including the definition of the high arousal index (HAI), are lost in the flattened text. The prose and the cited model (Smith et al. 2004) describe them well enough for the criteria.

**Claims:** 13, all with quotes.
- **Statistics:** none, because the paper reports no tests or intervals.
- **Expected values:** 4 claims have them:
  - Table 1: the six subjects used.
  - Table 2: the rise and decay times (tau_r, tau_d), the impulse counts, and R² (how well the model fits).
- **Criteria:** the other 9 claims are judged by criterion, and the Table 1 and Table 2 claims also carry one:
  - Table 3: recovery from simulated data.
  - Figure 4: one claim per participant (1 to 6).
  - Figure 4: arousal during cognitive stress above emotional stress.
  - Figure 4: the arousal state follows the HAI.
- **Tolerances:** 10% throughout. The exception is Table 3, whose numbers depend on a random noise draw and on impulses the paper does not print, so it is judged on the paper's stated thresholds instead: R² above 0.98, time errors under 10% for five participants, impulse counts off by at most 3.

**Details the paper leaves open, and the readings named:**
- **The 3-minute segment used to estimate the times:** (a) the backward counting task; (b) the first 3 minutes from the start of the instruction period.
- **The analysed window:** (a) from the instruction period to the end of emotional stress; (b) the same plus the relaxation periods on either side.
- **Resampling to 0.5 s:** (a) separate the tonic and phasic parts first, then downsample; (b) downsample first.
- **R²:** (a) 1 − SSE/SST; (b) the squared Pearson correlation.
- **The baseline impulse probability p0:** (a) over the analysed window; (b) over the whole recording.
- **"Cognitive tasks":** (a) counting and Stroop only; (b) with the 40 s instruction period.
- **Figure 4 wording:** "remains above 90%" is read as (a) every bin or (b) the majority of bins. "Drops" is read as mean HAI in relaxation below 0.5. "Increase at start" uses a 60 s or 150 s window.
- **Settings the paper gives no value for:** the p of the sparsity penalty, the solver settings, the number of random starts, the stopping rule, and the EM starting values. Standard choices are named, and outcomes rest on them.
- **Choices I made in the criteria:** a 0.2 minimum for a "notable increase" (participants 2 and 5), and a Spearman correlation above 0.5 for "follows the general trend". These are my own choices, and the file says so.

**Missing from the paper:**
- **Period times:** the paper gives no clock times for the stress and relaxation periods, so the boundaries must come from the dataset's own annotations.
- **The impulse train:** the estimated impulses are not printed, so Table 3 must be simulated from the attempt's own estimates.
- **Figure 4 numbers:** the figure claims are described only in words, with no numbers or tests.
