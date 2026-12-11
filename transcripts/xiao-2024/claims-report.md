I wrote `claims/xiao-2024.yaml`, and the quote checker passes it: 28 claims, 28 quotes, 0 problems. Nothing was committed.

**Text read.** I used the version of record from Europe PMC (PMC11156562, open access). It has the main text, figure legends, Methods and the legends of Extended Data Figs. 1 to 9. The Supplementary Information file, which is only the Reporting Summary, was not provided, but no result depends on it. There was no PDF, so no figure page was opened and no number comes from a figure. I also read the paper's code at github.com/willwx/free_viewing, commit 8b0c4af. Its `test_data` folder holds dataset files, which I did not open.

**Counts.**
- **Quotes:** all 28 claims have one; none needed an `inferred` note.
- **Statistics:** 13 claims carry 19 entries (tests and 95% CIs).
- **Expected values:** 14 claims have them.
- **Criteria:** all 28 claims have one.
- **Data:** 16 claims use the dataset alone. 12 are `with_inputs`, because they need things the dataset does not hold: the images on OSF (sde8m), the face regions in the code's `db/ROIs`, the public ViT model, or the per-neuron receptive-field table in the code.

**Details the paper leaves open, and the readings named.**
- **Neuron latency** (it sets the start of each neuron's response window): (a) re-estimate it as the Methods describe; (b) use the code's precomputed table, `db/per_unit_latency-fix_on.csv.gz`; (c) the per-region default latencies alone, as a check.
- **Unit stability exclusion:** the Methods compare the first and second halves of a session; the code compares the second half with the whole session. The Methods reading is the main one, the code's a variant.
- **Self-consistency time bins:** the Methods say 50-ms bins in 25-ms steps; the code uses a 50-ms moving average sampled every 10 ms. Both are run.
- **Fig. 3b denominator:** either all units, or only units with a valid self-consistency value (the code reports the latter).
- **Face versus nonface fixation:** the Methods say "within 1 s.d. of the RF center"; the code checks whether the RF centre falls in the face region enlarged by half the RF size. Both are run.
- **Which latency estimates Fig. 5a,b keep:** the Methods' strict cut (bootstrap s.d. below 25 ms) or the code's looser set (below 50 ms).
- **Fig. 5f "exceeded chance":** either the fraction is above 0.01, or the lower bound of its 95% CI is.
- **Fig. 3e example neuron:** whether its return pairs are decorrelated is open; both are reported.
- **Ext. Data Fig. 2 differences:** whether they are of means or medians; both are reported.
- **Unique to the code:** the code settles the Fig. 1g normalisation and names the example neurons (Pa200515 unit 4a for Fig. 3e).

**Untested wording, where I chose the test.** The paper gives no test for these, so each criterion names readings or sets a rule, and says so:
- "similar" in Fig. 6b, read through overlapping 95% CIs;
- "remained different" in Fig. 4c;
- the face-to-face adaptation result;
- the absence of history integration in Fig. 7d;
- the windows used for Fig. 1g.

**Tolerances.** Where the paper states a spread I used it, as the protocol says, for example the s.d. across monkeys in the eye-movement numbers. Two cases are loose because of that:
- The 19 ± 29 ms latency gap takes the s.d. across neurons as its tolerance, so a recomputed mean anywhere from about -10 to 48 ms would pass. That claim also requires the one-tailed Wilcoxon test to agree, which keeps the direction.
- The Fig. 5b values use the larger distance from each value to a bound of the paper's 95% CI, and must also lie inside that CI.

**What a claim needed that the paper lacks.** There are two gaps:
- **Conventional RF mapping data:** the agreement claim in Ext. Data Fig. 7 needs the flashed-stimulus mapping sessions. The paper does not say where these are; the author must find out whether the dataset holds them.
- **Re-estimating RFs:** this requires the OSF images and the ViT model, so the face claims rely on the code's RF table unless the author redoes the modelling.
