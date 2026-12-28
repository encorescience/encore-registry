**Checker:** `claims/hartoyo-2020.yaml: 20 claims, 17 quotes, 0 statistical values, 0 problems`

I checked the file against the full text, S1 and S2, the journal's images of Figures 1 to 5, the Methods of ref 33, and the authors' code at the cited commit. I opened no data files. All printed D_JS values, slopes and errors match the figures. The paper reports no p-values or intervals, so the lack of statistics entries is correct.

**Changes**
- **Opening comment:** added a disagreement that was not named. The paper says it uses ref 33's fitting scheme (80 particles, fixed inertia weight), but its code uses 111 particles and randomized inertia. The code is followed.
- **`fig2-good-fits`:** the criterion now says how the "good fits" part is treated. The paper gives no measure for it, so it is reported and does not decide the outcome.
- **`fig3-pei-distributions`:** noted that the notebook computes the kernel bandwidth with n = 32 (parameters) in place of 100 (fits). This affects the drawing only.
- **`fig4-no-response`:** replaced the two-error rule. It would also count gamma_e as zero, which the paper does not. The limit is now 10% of the p_ei slope, a choice that separates the paper's numbers as the paper does.
- **`fig4-pee-weak-trend`:** the statement now says "weak", as the paper does, not "weaker than p_ei". Added a test for "weak and not monotonic", marked as a choice.
- **`figb-unregularized`:** the statement claimed regularization is "needed". It now follows the Fig B legend, which says "difficult to observe".
- **`figd-optimal-lambda`:** added the reason for the zero tolerance.
- **`gamma-i-identifiable-eyes-open`:** the divergence estimator was wrong. Ref 33 uses a 10-bin histogram for swarm fits, not a kernel density. The comparison is now among ref 33's 22 parameters, with eta only reported.

**Still open (recorded under `checks`)**
- The paper sets no limits for "good", "generally", "essentially zero", "weak", "mostly negligible" or "monotonically". Outcomes that turn on them rest on assumptions.
- Preprocessing, detrending and the handling of runs longer than one minute are not stated.
- The number of seeds per lambda in Fig D is not stated.
- The gamma_i claim rests on one sentence, with no figure or described method.

The main findings each have a claim, and none comes from another paper. I left the remark that eta is needed to fit some eyes-open spectra without a claim, because the paper shows no test of it.

**Ready:** yes, `ready: true`. Nothing was committed or pushed.
