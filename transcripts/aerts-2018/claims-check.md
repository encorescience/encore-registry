# aerts-2018 · claims-check · run 52831951417

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims docs; wc paper/*.txt; for t in paper/*.txt; do python tools/claims_check.py claims/aerts-2018.yaml $t; done
```

**Agent calls Read**

```json
{
 "file_path": "claims/aerts-2018.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

Result: not kept, because it reads the paper's text.

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 800 more lines not kept]
```

```
1	# Claims for "Modeling Brain Dynamics in Brain Tumor Patients Using the Virtual Brain" (eNeuro,
2	# 2018), doi:10.1523/eneuro.0083-18.2018 (aerts-2018), whose data are in OPENNEURO:ds001226.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
4	# protocol as stated in docs/protocol.md (Reader).
5	#
6	# Text read. The full text from PubMed Central (PMC6001263, JATS flattened, in
7	# paper/10.1523-eneuro.0083-18.2018.txt): main text, Methods, Table 1, all figure legends and the
8	# published review synthesis. No PDF was supplied, so no figure was seen. Two extended data items
9	# were not supplied. Table 1-1 (a TIF) shows the percentage of voxels of each tumor node that the
10	# tumor affected; no result is computed from it, as the Methods define tumor nodes in words.
11	# Extended Data 1 (a ZIP) is the code, which was read from the repositories the paper names.
12	#
13	# Code read (called "the code" below).
14	# - github.com/haerts/The-Virtual-Brain-Tumor-Patient, commit
15	#   0e720abef9d5f6e8d6b9e6e4d5bcfed0d1e623c7. TVBii_run.sh (simulation settings), PSE.m (model fit,
16	#   optimal G, median J, region size correction, the four variants of Figure 2), GTA_SC.m (graph
17	#   metrics), descriptives.R (group tests, covariates), regression_models.R (Figures 5 and 6),
18	#   SanChecks_ModelFit.R (Figure 2). It holds no data, but comments in the scripts print a few
19	#   results (the Tukey table of Figure 2, some Kolmogorov-Smirnov tests, r values for Figure 6).
20	# - github.com/BrainModes/The-Hybrid-Virtual-Brain, commit
[... 663 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; for t in paper/*.txt; do echo $t; python tools/claims_check.py claims/aerts-2018.yaml $t | tail -8; done; tail -30 claims/alasfour-2024.yaml; grep -c "" paper/*.txt; grep -n "  data:" claims/alasfour-2024.yaml | head -3
```

**Agent calls Bash**

```bash
python - <<'E'
import glob
t=open(glob.glob('paper/*0083*.txt')[0]).read()
i=t.lower().find('materials and methods'); print(len(t),i); print(t[:42000])
E
```

**Agent calls Bash**

```bash
python - <<'E'
import glob
t=open(glob.glob('paper/*0083*.txt')[0]).read()
print(t[42000:90000])
E
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import glob
t=open(glob.glob('paper/*0083*.txt')[0]).read()
print(t[2300:26000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import glob
t=open(glob.glob('paper/*0083*.txt')[0]).read()
print(t[26000:42100]); print("=====TAIL"); print(t[69000:])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && git clone -q https://github.com/haerts/The-Virtual-Brain-Tumor-Patient tvb; git clone -q https://github.com/BrainModes/The-Hybrid-Virtual-Brain hyb; git -C tvb log --oneline | head -3; git -C hyb log --oneline | head -3; find tvb -type f -not -path '*/.git/*' | xargs wc
```

```
0e720ab Update README.md
4c087e0 Update README.md
e1d667e Create README.md
84c2b84 Delete MATLAB/data directory
3272531 input file naming scheme updated
3ef9ae0 numerical instability checks
    19    114   1008 tvb/README.md
   263    898  11023 tvb/regression_models.R
   111    293   2419 tvb/TVBii_run.sh
   720   2022  28097 tvb/descriptives.R
   116    393   3770 tvb/GTA_SC.m
   729   2219  25559 tvb/PSE_SanChecks.m
    42    148   1827 tvb/SanChecks_Ji.R
    43    168   1880 tvb/ModelFit_SanChecks.R
    29     76    686 tvb/TVBii_initiate.sh
   729   2219  25559 tvb/PSE.m
    43    168   1880 tvb/SanChecks_ModelFit.R
  2844   8718 103708 total
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tvb; cat TVBii_run.sh GTA_SC.m SanChecks_ModelFit.R README.md SanChecks_Ji.R; sed -n 1,20p TVBii_initiate.sh
```

```
#!/bin/bash

#PBS -N TVBii
#PBS -m abe
#PBS -l walltime=72:00:00
#PBS -l nodes=1:ppn=1
#PBS -l vmem=30GB

###########################################################################
# Run TVBii code to run on HPC infrastructure.
# 
# Written by Hannelore Aerts 
# (UGent, Faculty of Psychology, Department of Data Analysis)
# Date last modification: 28/11/2017
###########################################################################

if [ -z "$PBS_ARRAYID" ]
then
	echo 'ERROR: $PBS_ARRAYID is not set, submit job(s) using "qsub -t <array expression>"'
	exit 1
[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tvb; cmp PSE.m PSE_SanChecks.m; cat -n PSE.m | sed -n 1,400p
```

```
1	%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
     2	% TVB parameter space exploration + checks on modeling parameters
     3	% 
     4	% Written by Hannelore Aerts 
     5	% (UGent, Faculty of Psychology, Department of Data Analysis)
     6	% Date last modification: 05/02/2018
     7	%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
     8	
     9	% Settings
    10	scale = 68;
    11	thr = {'thrA', 'thrR'};
    12	dist_metric = {'Len', 'Log'};
    13	
    14	%% Loop over all subjects
    15	main='[removed: a home directory path]/Documents/ANALYSES/TVB_global2/subjects/';
    16	sublist=dir(main); 
    17	n=length(sublist);
    18	
    19	for sub=1:n
    20	    for tt = 1:2
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tvb; cat -n PSE.m | sed -n 400,729p
```

```
400	    emp_sim_corP(sub,1) = corr(FC_emp_zv, FC_sim_zv);
   401	    emp_sim_corS(sub,1) = corr(FC_emp_zv, FC_sim_zv, 'Type', 'Spearman');
   402	
   403	    clear FC_* TS_sim in_fold out_fold
   404	end
   405	
   406	results_fold='[removed: a home directory path]/Documents/ANALYSES/TVB_global2/results_TVBii';
   407	cd(results_fold)
   408	emp_sim_corP_CONavgSC=emp_sim_corP;
   409	emp_sim_corS_CONavgSC=emp_sim_corS;
   410	save('SanChecks_thrA', 'emp_sim_corP_CONavgSC', 'emp_sim_corS_CONavgSC', '-append');
   411	    
   412	
   413	% Difference between 2 distributions significant?
   414	[h,p,ks2stat] = kstest2(emp_sim_corP_CONavgSC, TVBii_results_thrA(:,3))
   415	    % --> yes! ks2stat=0.4444, p=0.001 
   416	
   417	   
   418	
   419	%% Sanity check 3: use average SC matrix to optimize indiv modelparams 
[... 311 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tvb; cat -n descriptives.R | sed -n 1,420p
```

```
1	###################################################################################################################
     2	###                                                                                                             ###
     3	###                 MODELING BRAIN DYNAMICS IN BRAIN TUMOR PATIENTS USING THE VIRTUAL BRAIN                     ###
     4	###               ==============================================================================                ###
     5	###                                       PART 1: DESCRIPTIVE ANALYES                                           ###
     6	###                                                                                                             ###
     7	### Created by Hannelore Aerts                                                                                  ###
     8	### Date last update: 09/02/2018                                                                                ###
     9	### --> use Ji corrected for ROI size only, not ROI size + in-strength                                          ###
    10	###################################################################################################################
    11	
    12	library(corrplot)
    13	
    14	### Read in data and prepare for analyses ------------------------------------------------------------------------#
    15	
    16	setwd("[removed: a home directory path]/Documents/ANALYSES/TVB_global2")
    17	results=read.table(file="RESULTS_ALL.csv", header=TRUE, sep=",")
    18	
    19	str(results)
    20	results$subID = as.character(results$subID)
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tvb; cat -n descriptives.R | sed -n 420,720p
```

```
420	
   421	
   422	lm_Eglob = lm(SC_thrA_Eglob ~ age + sexbin + hand + lesion_vol + intnorm_scaling + fmri_MD + fmri_TR + STAI)
   423	summary(lm_Eglob)
   424	Eglob_res = lm_Eglob$residuals
   425	shapiro.test(Eglob_res) 
   426	hist(Eglob_res)
   427	results$Eglob_res=Eglob_res
   428	
   429	lm_Q = lm(SC_thrA_Q ~ age + sexbin + hand + lesion_vol + intnorm_scaling + fmri_MD + fmri_TR + STAI)
   430	summary(lm_Q)
   431	Q_res = lm_Q$residuals
   432	shapiro.test(Q_res) 
   433	hist(Q_res)
   434	results$Q_res=Q_res
   435	
   436	lm_PC = lm(SC_thrA_PC ~ age + sexbin + hand + lesion_vol + intnorm_scaling + fmri_MD + fmri_TR + STAI)
   437	summary(lm_PC)
   438	PC_res = lm_PC$residuals
   439	shapiro.test(PC_res) 
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/tvb; cat -n regression_models.R
```

```
1	###################################################################################################################
     2	###                                                                                                             ###
     3	###                   MODELING BRAIN DYNAMICS IN BRAIN TUMOR PATIENTS USING THE VIRTUAL BRAIN                   ###
     4	###                ==============================================================================               ###
     5	###    				 Use regression model to check effect of GTA/cognition on modeling params    			    ###
     6	###                                                                                                             ###
     7	### Created by Hannelore Aerts                                                                                  ###
     8	### Date last update: 06/02/2018                                                                                ###
     9	### --> use Ji residuals, corrected for ROI size only (not for in-strength)
    10	###################################################################################################################
    11	
    12	### Read in data and prepare for analyses ------------------------------------------------------------------------#
    13	
    14	setwd("[removed: a home directory path]/Documents/ANALYSES/TVB_global2/")
    15	results=read.table(file="RESULTS_cleaned3.csv", header=TRUE, sep=";")
    16	results$group = factor(results$group, ordered=TRUE, levels=c('CON', 'MEN', 'GLI'))
    17	attach(results)
    18	
    19	library(car)
    20	library(lsr)
[... 244 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code; git -C tvb rev-parse HEAD; git -C hyb rev-parse HEAD; ls -R hyb | grep -v '^$' | head -60; cd hyb/C; wc -l *.c; grep -n "J_NMDA\|w_plus\|fscanf\|argv\|FIC\|SC_rowsums\|fprintf\|3\.0\|meanFR\|G  *=\|sigma" TVBii.c | head -120
```

```
0e720abef9d5f6e8d6b9e6e4d5bcfed0d1e623c7
84c2b8441749a266ea3b522aa7def645aed7063e
hyb:
C
LICENSE
MATLAB
README.md
hyb/C:
TVBii.c
TVBii_update.c
hyb/MATLAB:
computeGAWs_fast_timescale.m
computeGAWs_fast_timescale_agg.m
computeGAWs_slow_timescale_agg.m
compute_alpha_regressor.m
extract_statevars.m
generate_artificial_input.m
generate_hybrid_model_input.m
generate_input_SC.m
postprocess_simulation_results.m
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd claims; grep -l "kind: link" *.yaml | wc -l; ls *.yaml | wc -l; grep -A14 "kind: link" agarwal-2018.yaml atanas-2023.yaml ammann-2025.yaml | head -60; python -c "
from scipy import stats as s
for t,d in((4.42,32),(2.67,21),(4.23,18),(2.62,18),(1.27,18),(.61,18)):print(t,d,2*s.t.sf(t,d))"; cat ../papers/datasets/aerts-2018.yaml
```

```
130
717
agarwal-2018.yaml:  kind: link
agarwal-2018.yaml-  statement: The two example traces of Supplementary Figure 3 (Epac2-MyrPalm, control in panel A and
agarwal-2018.yaml-    MbCD-treated in panel B) are recordings of this dataset, so it holds the paper's own data for that
agarwal-2018.yaml-    figure.
agarwal-2018.yaml-  source: Supplementary Figure 3A and 3B
agarwal-2018.yaml-  data: with_inputs
agarwal-2018.yaml-  criterion: A check added by the author of attempt agarwal-2018-01, written after a first look at the
agarwal-2018.yaml-    match. The plotted points are read from the vector drawing in the supplement's PDF and compared
agarwal-2018.yaml-    with the corrected ratio stored in each of the 45 recordings of the 3 nM isoproterenol group, at
agarwal-2018.yaml-    every offset in time, with a line fitted between the two. No identifier links the figure to the
agarwal-2018.yaml-    recordings. A trace is matched when one recording has a correlation above 0.999 and a residual at
agarwal-2018.yaml-    least ten times smaller than that of any other recording, and that recording has the figure's
agarwal-2018.yaml-    probe and drugs. Reproduced when both traces are matched, partially reproduced when one is. The
agarwal-2018.yaml-    description the dataset gives of the matched recordings is compared with the figure's labels
agarwal-2018.yaml-    (control, MbCD).
--
atanas-2023.yaml:  kind: link
atanas-2023.yaml-  statement: The neuron classes labeled in the recordings can be matched by name to the nodes of
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > $TMPDIR/e.py <<'E'
p='claims/aerts-2018.yaml'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("""#   SanChecks_ModelFit.R (Figure 2). It holds no data,""","""#   SanChecks_ModelFit.R (Figure 2), SanChecks_Ji.R (group tests of J corrected for in-strength or for
#   size; its comment gives the r of 0.80 without saying over what). It holds no data,""")
r("""#   the lesion filled from the other hemisphere (BCBtoolkit, enantiomorphic).
""","""#   the tumor segmented (USwithLesion toolbox) and the lesion filled from the other hemisphere
#   (BCBtoolkit, enantiomorphic).
""")
r("""# score drop out. The printed t and p agree with 32 (G), 21 (graph metrics, patients) and 18
# (cognition, 23 patients) residual degrees of freedom.
""","""# score drop out (descriptives.R places the gaps at the 17th patient for all scores, PAT22, and the
# 2nd for RVP, PAT02, in the order of Table 1). This leaves 32 (G), 21 (graph metrics, patients) and
# 18 (cognition, 23 patients) residual degrees of freedom. The paper does not print them; the t and
# p it gives for patients agree with 21 and 18, and for G it gives only p < 0.001.
""")
r("""#    regions, the mean over CON of J brain, by analogy with O5; (b)""","""#    regions, the mean over CON of J brain, by analogy with O5 (PSE.m reads one parameter set for
#    all subjects, BOLD_param_set_CON, which fits a single J but does not prove it); (b)""")
r("""# Findings not given a claim, as the paper gives no number or method for them: J_i""","""# Findings not given a claim, as the paper gives no number or test for them: the J_i of a subject have
# a skewed distribution; all SC networks stay fully connected after the threshold; J_i""")
r("""  criterion: Patients are matched by subject ID to Table 1""","""  criterion: A check of the dataset for the registry, not a finding of the paper. The numbers are the
    paper's; the margins (1 year, three patients) are this file's.
    Patients are matched by subject ID to Table 1""")
r("""  statement: Subjects whose structural network has a higher global efficiency need a lower global
    coupling (r = -0.67).""","""  statement: Subjects whose structural network has a higher global efficiency have a lower optimal
    global coupling (r = -0.67).""")
r("biophysical model parameters, paragraph 5\n","biophysical model parameters, paragraph 6\n")
r("""    Figure 6 leaves out PAT31 as an outlier (comment in regression_models.R) while the regression
    keeps it;""","""    The reaction time panels of Figure 6 leave out PAT31 as an outlier (regression_models.R) while the
    regression keeps it;""")
r("""    scores in patients (M7; M1 to M4, M6, simulator O1, size O2). Reproduced when both coefficients
    have p of 0.05 or more, not reproduced when either is below.
""","""    scores in patients (M7; M1 to M4, M6, simulator O1, size O2). Reproduced when both coefficients
    have p of 0.05 or more, not reproduced when either is below. The reaction time panel leaves out
    PAT31 (a comment in regression_models.R gives a plain r of 0.32 without that patient and -0.19
    with them) while the regression keeps all 23; the regression without PAT31 is shown as a variant.
""")
r("""  statement: Simulating a subject's BOLD at the other of the two repetition times gives nearly the same
    functional connectivity (average r = 0.97).""","""  statement: Simulating a subject's BOLD at the other of the two repetition times gives highly similar
    functional connectivity (average r = 0.97).""")
r("""    last 180 volumes are used, or all that remain after the first 20 when fewer. Reproduced""","""    last 180 volumes are used (PSE.m). Under (b) 420 s at 2.4 s gives only 175 volumes; the paper and
    code do not cover this case, and this file then drops the first 20, as many as PSE.m drops from
    its 200. Reproduced""")
t=t.rstrip('\n')+"""
checks:
- date: 2026-12-30
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - j-tumor-not-related-to-efficiency. The source said paragraph 5 of the Discussion section; the sentence is in paragraph 6 ("Despite a lack of large group differences").
  - fig5-g-global-efficiency. The statement said subjects "need" a lower coupling; the Results report an association, so it now says they have a lower optimal coupling.
  - tr-simulated-fc-similar. "Nearly the same" said more than the paper, which calls the similarity high; now "highly similar". The rule for runs with fewer than 180 volumes had no source; it is now marked as this file's, with the case it applies to.
  - fig6-reaction-time-j-tumor. Said that only the reaction time panels of Figure 6 leave out PAT31; the code keeps that patient in the sustained attention panels.
  - fig6-j-nontumor-no-cognition. Added the variant without PAT31, since the code leaves that patient out of this reaction time panel too and prints the r with and without them.
  - link-participants. Said that it is a check for the registry and not a finding of the paper, and that its margins (1 year, three patients) are this file's.
  - Header M1. Added the USwithLesion segmentation of glioma tumors, a step the Methods give before the filling.
  - Header M7. The file said the printed t and p agree with 32 degrees of freedom for G; the paper prints only p < 0.001 there, so the agreement holds for the patient regressions alone. Named the two patients with missing scores, from the row positions in descriptives.R.
  - Header O4. Added that PSE.m reads a single parameter set for all subjects, which favors reading (a) without settling it.
  - Header, code read and findings without a claim. Listed SanChecks_Ji.R, which holds the r of 0.80, and two descriptive remarks of the paper that have no number (skewed J_i, networks fully connected).
  - Open. The simulator binary is not public (O1), and region size (O2), the units of the tumor against non-tumor tests (O3), the average control parameters (O4), the TR on the average matrix (O6) and the motion measure (O7) are not settled by the paper or its code. The readings stand.
  - Open. The Results and the Discussion disagree on the direction of the reaction time association (fig6-reaction-time-j-tumor). The Results are followed; only the authors can settle it.
  - Open. The sentence behind no-working-memory-association names one measure twice; planning accuracy may have been meant and is kept as a variant.
  - Open. No PDF was supplied, so the figures and Table 1-1 were not seen; the claims rest on the text, the legends and the code.
"""
open(p,'w').write(t)
E
python $TMPDIR/e.py
python tools/claims_check.py claims/aerts-2018.yaml paper/10.1523-eneuro.0083-18.2018.txt
grep -niE "—|\brather\b" claims/aerts-2018.yaml; git diff --stat; git status --short; awk 'length>102' claims/aerts-2018.yaml | grep -v '^  - ' 
python -c "
import yaml;d=yaml.safe_load(open('claims/aerts-2018.yaml'));print(len(d['claims']),[type(c).__name__ for c in d['checks'][0]['changes']])"
sed -n 1,30p $TMPDIR/code/tvb/regression_models.R >/dev/null; rm -rf $TMPDIR/code $TMPDIR/e.py
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker result:** `claims/aerts-2018.yaml: 31 claims, 31 quotes, 32 statistical values, 0 problems` (same result before and after my edits).

I checked every claim against the full text, and against the authors' two code repositories at the commits the file cites. The statistics, expected values and tolerances are the paper's, or have their basis stated. The paper's main findings each have a claim. No claim's id, expected value or statistic was changed, and no pass/fail rule changed.

**Changes, by claim**
- **`j-tumor-not-related-to-efficiency`**: the source is paragraph 6 of that Discussion section, not paragraph 5.
- **`fig5-g-global-efficiency`**: "need a lower coupling" is now "have a lower optimal coupling", because the Results report an association.
- **`tr-simulated-fc-similar`**: "nearly the same" is now "highly similar". The rule for runs shorter than 180 volumes is now marked as this file's own.
- **`fig6-reaction-time-j-tumor`**: only the reaction time panels of Figure 6 leave out PAT31, not the whole figure.
- **`fig6-j-nontumor-no-cognition`**: I added the variant without PAT31, since the code leaves that patient out of this panel too.
- **`link-participants`**: it is now described as a registry check, with margins (1 year, three patients) set by this file and not by the paper.
- **Header notes**:
  - Added the missing step that segments glioma tumors.
  - Corrected an overstated remark on degrees of freedom for G.
  - Named the two patients with missing scores (PAT22 and PAT02), worked out from the code.
  - Noted code evidence that favors one reading of the average control parameters.
  - Listed `SanChecks_Ji.R` and two descriptive remarks that have no number.

**Still open**
- **Methods the paper and code leave unsettled:** the file lists the possible readings for each of these.
  - the simulator, whose binary is not public
  - how region size was measured
  - the units of the tumor against non-tumor tests
  - the average control parameters
  - the TR used with the average matrix
  - the motion measure
- **Contradiction in the paper:** the Results and Discussion disagree on the direction of the reaction time association. The file follows the Results.
- **`no-working-memory-association`:** the paper's sentence names the same measure twice. It may have meant planning accuracy, which is kept as a variant.
- **Figures not seen:** no PDF was supplied, so the figures and Table 1-1 could not be checked.

**Ready for an attempt:** yes (`ready: true`). The check entry is at the end of the file, and nothing was committed or pushed.

## End of run

19 turns, 2 minutes, $1.43 at API prices, result: success.
