# aksenov-2026 · claims-check · run 48160274221

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/ | grep -i aksenov; cat claims/aksenov-2026.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/058fa41a-abe2-449c-8fd5-fe50950e8c79/tool-results/bbwg0qd8o.txt"
}
```

```
1	# Claims for Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller, Drobyshevsky & Linsenmeier,
2	# "Assessing chance in neuro-vascular interactions", NeuroImage (2026), 121676, on DANDI:001689.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-12-08, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC12863138, JATS
7	# flattened to paper/10.1016-j.neuroimage.2025.121676.txt). Main text, Methods, Table 1 and
8	# the legends of Figures 1 to 5. No PDF was supplied, so the figures were not seen. The
9	# supplement (Figures S1 to S4, and the "Supplement" the Results cite for the Lasso
10	# regression) is not under paper/ and was not read. Only one finding rests on it (Figure
11	# S4, claim figs4-no-total-synchronization), and the main text states that finding; its
12	# statistics are not in the main text.
13	#
14	# Code read: github.com/eddoubov/AssessingChanceinNeuroVascularInteractions, commit
15	# cb6269caf76e87c9f0467ba35426e028364d6bb4 (2025-09-18), linked in the Data and code
16	# availability statement. It holds PaperCode/NeuronVasomotionFunc.py (lag matrix, rolling
17	# windows, AAFT surrogates through pyunicorn, the surrogate p-value, the CMA synchronization
18	# index and participation index), "Bootstrap Testing Final.ipynb" (the rolling window
19	# correlation and Lasso analysis for recorded and surrogate experiments, single units and
20	# LFP bands) and "Output_Bootstrap_Data_fin.ipynb" (counts of Bonferroni-correlated
[... 572 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^## Reader/,/^## Author/' docs/protocol.md; ls paper/ | grep -i neuroimage.2025.121676; python tools/claims_check.py claims/aksenov-2026.yaml paper/10.1016-j.neuroimage.2025.121676.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the paper.

**Agent calls Bash**

```bash
wc -c paper/10.1016-j.neuroimage.2025.121676.txt; cat paper/10.1016-j.neuroimage.2025.121676.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/058fa41a-abe2-449c-8fd5-fe50950e8c79/tool-results/bow9ldwyj.txt"
}
```

```
1	76859 paper/10.1016-j.neuroimage.2025.121676.txt
2	DOI: 10.1016/j.neuroimage.2025.121676
3	Version: as served by europe_pmc
4	Source: europe_pmc (PMC12863138, open access JATS)
5	Stored: 2026-12-08
6	Extracted: JATS XML flattened
7	------------------------------------------------------------------------
8	Assessing chance in neuro-vascular interactions
9	
10	Interpreting correlations between neuronal activity and hemodynamic signals is complicated by their inherently strong autocorrelation. Standard parametric tests underestimate false positives, creating the appearance of widespread neurovascular coupling during rest. Here we present a surrogate-based statistical framework designed to calibrate inference in autocorrelated physiological signals. Using simultaneous recordings of cortical oxygen tension (PO 2 ), single-unit firing, and local field potentials (LFP) in awake rabbits, we applied amplitude-adjusted Fourier surrogates to generate null distributions that preserve temporal structure but remove cross-dependence. This workflow embeds lag optimization, controls for multiple comparisons across windows and units, and scales to population-level inference.
11	
12	Applying the method to 43 experiments, we found that PO 2 correlations with delta-band LFP and a minority of single neurons exceeded chance levels, while correlations with other LFP bands were not significant under surrogate testing. Aggregated activity such as multi-unit signals failed to predict PO 2 , but small synchronized subpopulations produced robust associations, highlighting the role of limited synchronization rather than global activity.
13	
14	These findings refine resting-state neurovascular coupling: broad apparent correlations reduce to selective and reproducible effects once calibrated testing is applied. More broadly, the framework demonstrates how surrogate-based inference prevents misinterpretation of autocorrelated data and offers a generalizable approach for electrophysiology, neuroim
[... 251 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/058fa41a-abe2-449c-8fd5-fe50950e8c79/tool-results/bow9ldwyj.txt",
 "offset": 265
}
```

```
265	
266	0.652
267	
268	Gamma 1 (30–50 Hz)
269	
270	6
271	
272	4.63 ± 2.24
273	
274	0.108
275	
276	0.316
277	
278	Gamma 2 (50–80 Hz)
279	
280	4
281	
282	3.25 ± 1.67
283	
284	0.0756
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
from scipy.stats import binom
for k,p in [(15,.124),(17,.124),(16,.1384),(16,5.95/43),(8,.110),(8,.0988),(7,.0988),(4,.102),(6,.108),(4,.0756),(7,.109)]:
  print(k,p,binom.sf(k-1,43,p))
print(binom.pmf(5,43,.1384))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy.stats import binom
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
python3 -c "
from math import comb
sf=lambda k,n,p: sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
for k,p in [(15,.124),(17,.124),(16,.1384),(8,.110),(8,.0988),(7,.0988),(4,.102),(6,.108),(4,.0756),(7,.109)]:
  print(k,p,'%.4g'%sf(k,43,p))
print(comb(43,5)*.1384**5*.8616**38)
"
```

```
15 0.124 0.0001235
17 0.124 6.527e-06
16 0.1384 0.0001145
8 0.11 0.0943
8 0.0988 0.05725
7 0.0988 0.1272
4 0.102 0.6512
6 0.108 0.318
4 0.0756 0.4109
7 0.109 0.1829
0.1701146189221166
```

**Agent calls Bash**

```bash
cd $TMPDIR && git clone -q https://github.com/eddoubov/AssessingChanceinNeuroVascularInteractions repo 2>&1 | tail -2; cd repo && git log -1 --format='%H %ad' && ls -R | head -30
```

```
cb6269caf76e87c9f0467ba35426e028364d6bb4 Thu Sep 18 13:54:39 2025 -0500
.:
PO2_LFP_Data
PO2_SU_Data
PaperCode
README

./PO2_LFP_Data:
README
rs_exp1.csv
rs_exp10.csv
rs_exp11.csv
rs_exp12.csv
rs_exp13.csv
rs_exp14.csv
rs_exp15.csv
rs_exp16.csv
rs_exp17.csv
rs_exp18.csv
rs_exp19.csv
[... 12 more lines not kept]
```

**Agent**

The checker passes, and I've cloned the paper's code at the commit the file cites. Next I'm spot-checking the file's code claims, reading code only and no data CSVs.

**Agent calls Bash**

```bash
cd $TMPDIR/repo/PaperCode && ls; grep -n "def \|alpha\|/M\|0.05\|ppf\|range(0, *1[01]\|lag" NeuronVasomotionFunc.py | head -80
```

```
Bootstrap Testing Final.ipynb
NeuronVasomotionFunc.py
Output_Bootstrap_Data_fin.ipynb
46:def createLagMat(X, tau_list):
51:    num_rows_lag = num_rows_X - start_ind
53:    lag_X_matrix = np.zeros((num_rows_lag, num_tau))
58:        lag_X_matrix[:,i] = X[(start_ind-temp_tau):(num_rows_X-temp_tau)]
60:    return lag_X_matrix
62:def CMA_Sync(X, N, eig_values, eig_vecs, alpha, smooth):
93:    alpha_bonf = alpha/m
95:    K = st.norm.ppf(1-alpha_bonf/2)
113:def createTimeWindows(data, T, w):
150:def detCorrSigTimeLags(X, L, tau_list):
153:    lag_X_matrix = createLagMat(X, tau_list)
163:        temp_corr = np.corrcoef(L_temp, lag_X_matrix[:,i]);
166:    return [corr_vec, lag_X_matrix]
168:def moving_average(x, w):
174:def smooth_mat(neur_data_raw, ma_w):
187:def genNull_Distr(X_mat, L_mat, tau_list, num_iter):
217:def det_pvalue(X_mat, L_mat, target_corr, tau_list, num_iter):
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/PaperCode && sed -n 62,112p NeuronVasomotionFunc.py; python3 - <<'EOF'
import json,re
for f in ["Bootstrap Testing Final.ipynb","Output_Bootstrap_Data_fin.ipynb"]:
    nb=json.load(open(f))
    src="\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"]=="code")
    for pat in [r"CMA_Sync\(.*", r"Lasso\(.*", r"tau_list\s*=.*", r"0\.3\b.*", r"0\.15.*", r">\s*15|<\s*15|== *15.*", r"det_pvalue\(.*", r"createTimeWindows\(.*", r"num_iter\s*=.*",r"alpha\s*=.*"]:
        for m in sorted(set(re.findall(pat,src)))[:6]: print(f[:6],"|",m.strip()[:150])
EOF
```

```
def CMA_Sync(X, N, eig_values, eig_vecs, alpha, smooth):

    import numpy as np
    import scipy.stats as st
    
    import pyunicorn
    from pyunicorn import timeseries
    from pyunicorn.timeseries.surrogates import Surrogates
    
    m = len(eig_values)
    lambda_mat_surr = np.zeros((N, len(eig_values)))

    ts = timeseries.surrogates.Surrogates(X.T, silence_level=2)
    for i in np.arange(N):
        surr_ts = ts.AAFT_surrogates(X.T)
        surr_ts = surr_ts.T
        
        if smooth[0] == 1:
            surr_ts = smooth_mat(surr_ts, smooth[1])
        
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/PaperCode && python3 - <<'EOF'
import json,re
for f in ["Bootstrap Testing Final.ipynb","Output_Bootstrap_Data_fin.ipynb"]:
    nb=json.load(open(f))
    src="\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"]=="code")
    lines=src.split("\n")
    for i,l in enumerate(lines):
        if re.search(r"CMA_Sync\(|PI_thresh|part.*thresh|thresh.*=|> *0\.3|>= *0\.3|max_tau *=|Tw *=|^\s*w *=|^\s*N *= |lmbda *=|< *15|> *15|best_fit|argmax\(R",l):
            print(f[:6],i,"|",l.strip()[:140])
EOF
```

```
Bootst 494 | sync_ind, _, _, _ = nvf.CMA_Sync(X_norm_temp_orig, N, sorted_eig_values,
Bootst 581 | lmbda = .1        # Regularization parameter for lasso regression
Bootst 582 | Tw = 240          # Size of time window for rolling window analysis
Bootst 583 | w = Tw-1          # Overlap of time windows
Bootst 585 | max_tau = 10      # Maximum time lag for determining correlations
Bootst 586 | N = 100           # Number of surrogates to generate for Synhronization index calculations
Bootst 645 | lmbda = .1
Bootst 646 | Tw = 240
Bootst 647 | w = Tw-1
Bootst 649 | max_tau = 10
Bootst 650 | N = 100
Output 63 | Tw = 240
Output 103 | N = 100             # Number of surrogates to run for Synchronization Index analysis
Output 105 | PI_thresh = .3      # Threshold of participation index in order to be added to participation cluster
Output 106 | sync_thresh = 0     # Threshold of synchronization index to record experiment's synchronization index
Output 139 | sync_ind, PI_mat, _, _ = nvf.CMA_Sync(X_norm_temp_orig, N, sorted_eig_values,
Output 144 | perc_cluster = (np.sum(PI_vec > PI_thresh))/len(PI_vec)
Output 148 | synch_cluster_neurons = neuron_ind_range[PI_vec > PI_thresh]
Output 315 | best_fit_param_ind = [alpha_inds[beta_ind], beta_ind]
Output 316 | best_fit_param_value = [alpha_list[best_fit_param_ind[0]], beta_list[best_fit_param_ind[1]]]
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/repo/PaperCode && python3 - <<'EOF'
import json
nb=json.load(open("Bootstrap Testing Final.ipynb"))
src="\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"]=="code").split("\n")
for i in range(440,500): print(i,src[i][:130])
EOF
```

```
440                     time_lag_corr_mat[:,n,t] = temp_corrs;
441                     sig_corr_ind = np.argmax(temp_corrs);
442                     sig_tl_corr_mat[n,t] = temp_corrs[sig_corr_ind]
443                     sig_lag_X_matrix[:,n] = temp_lag_X_matrix[:,sig_corr_ind]
444 
445                 if np.isnan(X_norm_temp_orig).any():
446                     break
447 
448                 if np.isinf(X_norm_temp_orig).any():
449                     break   
450 
451                 const_vec = np.ones((sig_lag_X_matrix.shape[0],1))
452 
453                 indep_X = np.concatenate((const_vec, sig_lag_X_matrix), axis = 1)
454 
455                 if lasso:
456                     temp_clf = linear_model.Lasso(alpha=lmbda)
457                     temp_clf.fit(indep_X, tau_shifted_L)
458 
459                     temp_score = temp_clf.score(indep_X, tau_shifted_L)
[... 41 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/aksenov-2026.yaml",
 "old_string": "updating, and each LFP p-value equals P(Binomial(43, MAP) >= recorded count) to the\n# printed precision. The single-unit",
 "new_string": "updating, and each LFP p-value equals P(Binomial(43, MAP) >= recorded count) to within\n# the rounding of the printed MAP (0.094, 0.318 and 0.183 against the printed 0.0935, 0.316\n# and 0.185 for theta, gamma 1 and gamma 3). The single-unit"
}
```

```
The file claims/aksenov-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/aksenov-2026.yaml",
 "old_string": "#     The code tests each unit only at the Lasso best-fit window. Readings: (W-a) the code,\n#     the best-fit window only; (W-b) the Methods text, any window of the rolling matrix P'\n#     with its own surrogate p-value, Bonferroni over the M units. The Methods come first,\n#     so W-b is the main reading and W-a the code's variant; both are run,",
 "new_string": "#     The code tests each unit only at the Lasso best-fit window. The Methods also define\n#     the experiments of the limited synchronization test as those \"which contain at least\n#     one Bonferroni correlated neuron during the best fit time window\" (Statistical test for\n#     limited synchronization), which is W-a. Readings: (W-a) the code and that paragraph,\n#     the best-fit window only; (W-b) the Methods' definition of z_obs, any window of the\n#     rolling matrix P' with its own surrogate p-value, Bonferroni over the M units. W-b is\n#     the main reading for the prevalence test, W-a its variant; both are run,"
}
```

```
The file claims/aksenov-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/aksenov-2026.yaml",
 "old_string": "    counts and the MAP are reported either way. Table 1 prints a MAP of 0.110 for theta,\n    which does not equal 4.25/43 (0.0988, the alpha row's value); both give p near 0.094, so\n    the MAP is reported and not used as a target.",
 "new_string": "    counts and the MAP are reported either way. Table 1 prints a MAP of 0.110 for theta,\n    which does not equal 4.25/43 (0.0988, the alpha row's value). The MAP 0.110 gives p =\n    0.094, the printed p; 4.25/43 gives p = 0.057. The theta mean, identical to the alpha\n    row, may be a copy error (0.110 x 43 = 4.73, inside the tolerance of 4.25 +/- 1.75). The\n    MAP is reported and not used as a target."
}
```

```
The file claims/aksenov-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/aksenov-2026.yaml",
 "old_string": "    bands. Reproduced when every band has Bonferroni-correlated surrogate experiments (p <\n    0.05/7) in at least half of the 100 iterations, as means of 3.25 to 5.95 per 43\n    (Table 1) imply. The per-band mean is reported.",
 "new_string": "    bands. The paper gives no count for this sentence beyond Table 1's surrogate means\n    (3.25 to 5.95 per 43). Reproduced when every band has more than one Bonferroni-correlated\n    surrogate experiment (p < 0.05/7) over the 100 iterations (\"multiple correlations\").\n    The per-band mean is reported beside Table 1's."
}
```

```
The file claims/aksenov-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/aksenov-2026.yaml",
 "old_string": "    the experiments. Reproduced when p > 0.05 under each reading run; not reproduced when p\n    <= 0.05 with SI higher at the best-fit window. The mean SI",
 "new_string": "    the experiments. Reproduced when p > 0.05 under each reading run; not reproduced when p\n    <= 0.05, in either direction, since the Results state \"no significant difference\" (the\n    Methods frame the test as SI higher at the best-fit window; the direction is reported).\n    The mean SI"
}
```

```
The file claims/aksenov-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/aksenov-2026.yaml",
 "old_string": "    +0.5 within each part and -0.5 between them, the reference unit in the 75% part (the\n    paper does not give the within and between correlations; this is the one valid matrix\n    its words describe). The threshold",
 "new_string": "    +0.5 within each part and -0.5 between them, the reference unit in the 75% part. The\n    paper does not give the correlation within the negative part, the size of the negative\n    correlation, or where the reference unit sits; this matrix (positive semi-definite, all\n    pairs at magnitude 0.5) is the reading taken, and these details are open. The threshold"
}
```

```
The file claims/aksenov-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/aksenov-2026.yaml",
 "old_string": "    n: Bonferroni-correlated experiments (15)\n  depends_on:\n  - su-bonferroni-experiments\n  criterion: Method from the Methods (Single unit synchronization index; Statistical test\n    for limited synchronization) and the Figure 5 legend. In each Bonferroni-correlated\n    experiment, at the best-fit window,",
 "new_string": "    n: Bonferroni-correlated experiments (the number in Fig. 5I is not stated)\n  depends_on:\n  - su-bonferroni-experiments\n  criterion: Method from the Methods (Single unit synchronization index; Statistical test\n    for limited synchronization) and the Figure 5 legend. The experiments are those with at\n    least one Bonferroni-correlated neuron during the best fit time window (Methods,\n    Statistical test for limited synchronization, that is the set of su-bonferroni-experiments\n    under W-a; the set under W-b is a variant). In each, at the best-fit window,"
}
```

```
The file claims/aksenov-2026.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/aksenov-2026.yaml",
 "old_string": "    Bonferroni-correlated neuron at the best-fit window (Figure 3A and 3G, which Figure 5\n    uses \"for comparison\"); (b) it exceeds the Lasso R of the non-participating cluster.",
 "new_string": "    Bonferroni-correlated neuron at the best-fit window (Figure 3A and 3G; the legend says\n    \"For comparison, experiments from Fig. 3 are used\"); (b) it exceeds the Lasso R of the\n    non-participating cluster; (c) it exceeds the absolute correlation of the averaged\n    single-unit activity (and MUA, if the dataset holds it) with PO2 at the best-fit window\n    (Figure 3B, 3C, 3H and 3I)."
}
```

```
The file claims/aksenov-2026.yaml has been updated successfully.
```

**Agent**

Now the `checks` entry.

**Agent calls Bash**

```bash
cat >> claims/aksenov-2026.yaml <<'EOF'
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - lfp-theta-not-above-chance, criterion corrected. It said the MAP 0.110 and 4.25/43 both give p near 0.094; 4.25/43 gives 0.057, and only 0.110 gives the printed 0.0935. The note now says so and flags the theta mean (identical to alpha) as a possible copy error.
  - fig1b-surrogates-correlate-every-band, criterion. The threshold "in at least half of the 100 iterations" is not in the paper; replaced by more than one Bonferroni-correlated surrogate experiment per band, from the Results' "multiple correlations".
  - figs4-no-total-synchronization, criterion. Outcome left undefined when p <= 0.05 with SI lower at the best-fit window; the Results state no significant difference, so p <= 0.05 in either direction is not reproduced.
  - fig4-mua-model-synchrony-needed, criterion. The block matrix (+0.5 within parts, -0.5 between) was called the one valid matrix the paper describes; it is not, since the paper does not give the within-part correlation of the negative 25%, the negative correlation's size or the reference unit's part. Named as the reading taken, with these details open.
  - fig5i-participating-clusters-predict-po2, statistics n and criterion. The paper does not say Fig. 5I has 15 experiments; the Methods (Statistical test for limited synchronization) define its set as experiments with a Bonferroni-correlated neuron during the best fit window (W-a), now stated, with W-b as variant.
  - fig5-example-clusters-fit-better, criterion. The legend's "For comparison" means the Figure 3 experiments are reused, not a comparison with the single neuron; quote corrected, and reading (c), fit better than the averaged single units and MUA of Figure 3B, 3C, 3H and 3I, added as a reading the text allows.
  - Header, reading W. Added that the Methods paragraph on limited synchronization supports W-a, so W-a is not only the code's choice.
  - Header, Table 1 arithmetic. The LFP p-values match the binomial only to within the rounding of the printed MAP (theta, gamma 1, gamma 3), not to printed precision.
  - Open. The single-unit p (6.53e-6) does not follow from 15 and 0.124 (1.2e-4; it equals P(Z >= 17)); the claim keeps it as the paper's value and does not target it.
  - Open. The supplement (Figures S1 to S4, Lasso details) is not under paper/; figs4-no-total-synchronization rests on Figure S4, whose statistics were not read.
  - Open. Code claims were spot checked at commit cb6269c (lags 0 to 10, 240-sample windows, Lasso alpha 0.1, CMA threshold a/M divided again by M, 100 SI surrogates, PI threshold 0.3); the rest of the header's code notes were not re-read.
EOF
python tools/claims_check.py claims/aksenov-2026.yaml paper/10.1016-j.neuroimage.2025.121676.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The file is ready for an attempt. I made 8 corrections and left 3 problems open.

**Checker:** `claims/aksenov-2026.yaml: 18 claims, 18 quotes, 9 statistical values, 0 problems`. This is the same result before and after my edits.

**Changes, by claim:**
- **lfp-theta-not-above-chance:** the note was wrong when it said the MAP 0.110 and 4.25/43 both give p near 0.094. 4.25/43 gives 0.057, and only 0.110 gives the printed 0.0935. The note now says this, and flags the theta mean as a possible copy error, since it is identical to the alpha row.
- **fig1b-surrogates-correlate-every-band:** the threshold "in at least half of the 100 iterations" is not in the paper. I replaced it with "more than one Bonferroni-correlated surrogate experiment per band", taken from the Results' "multiple correlations".
- **figs4-no-total-synchronization:** the criterion gave no outcome for a significant result with SI lower at the best-fit window. The Results say "no significant difference", so p <= 0.05 in either direction now counts as not reproduced.
- **fig4-mua-model-synchrony-needed:** the file called its correlation matrix for the 75%/25% case "the one valid matrix" the paper describes. It is not. The paper does not give the correlation within the negative 25%, the size of the negative correlation, or which part the reference unit is in. These are now named as open, and the matrix as the reading taken.
- **fig5i-participating-clusters-predict-po2:** the paper never says Fig. 5I uses 15 experiments, so `n` no longer gives that number. The criterion now uses the set the Methods define: experiments with a Bonferroni-correlated neuron during the best-fit window.
- **fig5-example-clusters-fit-better:** the file misread the legend's "For comparison". It means the Figure 3 experiments are reused, not that the fit is compared with the single neuron. I corrected this and added a reading (c): the fit beats the averaged single-unit activity and MUA of Figures 3B, 3C, 3H and 3I.
- **Header:**
  - The Methods paragraph on limited synchronization supports reading W-a, so W-a is not only the code's choice.
  - The LFP p-values match the binomial only to within the rounding of the printed MAP, not "to printed precision".

**Verified without change:** I recomputed every Table 1 binomial p-value. I also spot-checked the code at commit cb6269c, reading code only and no data CSVs. These hold:
- lags 0 to 10 samples
- 240-sample windows
- Lasso alpha 0.1
- SI threshold that divides by M twice
- 100 SI surrogates
- participation threshold 0.3

The rest of the claims cover the paper's main findings, and all come from this paper.

**Open:**
- The single-unit p of 6.53e-6 does not follow from 15 experiments and p_null 0.124, which give 1.2e-4. The printed value equals the probability of 17 or more. The claim keeps it as the paper's value but does not use it as a target.
- The supplement is not under `paper/`, so the statistics for Figure S4, which figs4-no-total-synchronization rests on, were not read.
- I did not re-read the header's remaining code notes.

The `checks` entry is appended with `ready: true`. Nothing is committed.

## End of run

23 turns, 2 minutes, $1.07 at API prices, result: success.
