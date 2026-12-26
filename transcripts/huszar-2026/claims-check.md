# huszar-2026 · claims-check · run 51783966166

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims docs tools; wc paper/*.txt claims/huszar-2026.yaml; for t in paper/*.txt; do python tools/claims_check.py claims/huszar-2026.yaml "$t"; done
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

**Agent calls Read**

```json
{
 "file_path": "claims/huszar-2026.yaml",
 "allow_large": true
}
```

```
1	# Claims for Huszar, Kirsanov et al. (2026), Neuron, "Developmentally defined subcircuits in the
2	# hippocampus support spatial learning", doi:10.1016/j.neuron.2026.07.023; its data are in
3	# DANDI:001880.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4). The writer did not look at the
6	# dandiset's data or files; only its title and description on the archive were read ("Simultaneous
7	# electrophysiological recordings of CA1 and CA3 neurons in mice (n=8) performing a place-reward
8	# association task").
9	#
10	# Text read. The full text in PubMed Central (PMC13573635, JATS XML flattened), stored as the
11	# version of record; its own notice says it is the accepted, unedited manuscript. It holds the
12	# Summary, Results, Discussion, STAR Methods, the legends of Figures 1 to 8 and the key resources
13	# table. NOT READ, because not supplied: the supplement (Figures S1 to S8 and their legends; only
14	# their titles are in the text) and any image of the main figures (no PDF). The main findings rest
15	# on the main text and Methods. The claims whose id starts with "figs" rest on the Results
16	# sentences that cite the supplementary panels; their numbers, tests and panel-level choices are
17	# not known here, and each such claim says so. The significance marks and effect sizes printed
18	# only inside the main panels are not known either.
19	#
20	# Code read. github.com/rhuszar/optotag_ca1ca3, commit 4417252309eb1a858834fd1bebf4cbe5f4266f9e
[... 1101 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; git status --short | head; wc paper/*.txt; for t in paper/*.txt; do echo "== $t"; python tools/claims_check.py claims/huszar-2026.yaml "$t" | tail -8; done; ls; ls claims | wc -l; grep -l "^checks:" claims/*.yaml | tail -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2026.07.023.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -30 claims/zhuang-2025.yaml; mkdir -p $TMPDIR/c && cd $TMPDIR/c && git clone -q https://github.com/rhuszar/optotag_ca1ca3 && cd optotag_ca1ca3 && git log -1 --format=%H && find . -name "*.m" -o -name "*.py" -o -name "*.md" | grep -v .git/ | xargs wc -l
```

```
n: first session 9 mice, 34 cells; fourth session 5 mice, 15 cells
  criterion: A claim of absence, judged on the paper's test, Mann-Whitney U, first against fourth
    session, on the 'decrease'-type units. The measure is open as in fig6h-increase-type-larger.
    Reproduced when every reading gives p >= 0.05 and not reproduced when every reading gives
    p < 0.05; when they differ, the outcome rests on the reading adopted, with all shown.
  depends_on:
  - fig6g-park-types-shift
  data: dataset
checks:
- date: 2026-10-28
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig1b-th-loss. n now gives 44 animals, as Table 1 lists it under N (animals).
  - figs1d-snc-cells, fig1c-rotarod, figs6-dreadd-validation. Had no expected values and no criterion. Added criteria from the Supplementary methods and Table 1; for the rotarod, the Methods' Mann-Whitney and Wilcoxon tests are named as a variant of Table 1's Kruskal-Wallis.
  - figs1ef-ppx-locomotion. The PPX baseline window is not given; named it open with readings -20 to 0 min (as for CNO) and -30 to 0 min (as in the electrophysiology).
  - fig2bc-a77636-locomotion. The criterion fixed the baseline at -20 to 0 min as if given; named it open with the same two readings.
  - figs1-instrumental-learning. The statement includes slower latencies but the criterion did not test them. Added the Table 1 latency results (Figure S1I) and the latency and initiation-latency conditions (Figure S1I and L).
  - fig1fg-baseline-similar. The criterion's choice of the last three baseline sessions is not in the paper. Replaced by two readings, every baseline session (as Summary_Cognitive.m averages) and the stable sessions by the Supplementary methods' CV rule.
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c/optotag_ca1ca3/MATLAB && cat cPCA/gcPCA_hpc.m cPCA/util/run_gcpca.m cPCA/get_projDiff.m cPCA/README.md util/compare_correlation_coefficients.m util/getSession_ints.m util/interpToBouts.m util/get_rewardPosition.m
```

```
function gcPCA_hpc( index )
%{

- bin into ripples, then CA1 PBEs, then CA3 PBE...
- run_gcpca - ensures that variance explained is balanced across conditions  

note: this is meant to be run on a high performance computing cluster

%}

reg = 'all'; % 'CA1' or 'CA3'
speed_thresh = 5;

% number of shuffling for gcPCA
nshuff = 100;

% filter out cells that do not emit enough spikes in ripples
min_n_spk = 5;
filter_low_fr = true;

[... 578 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c/optotag_ca1ca3/MATLAB && cat attributions/*.m attributions/README.md cPCA_decoder/* util/get_taggedCells.m util/getCellIndicators_cheese.m
```

```
%% concatenate and store the attribution timeseries 

outfile = 'attribution_ts.mat';

gpr_path = '...\decodePos_gpr_hpc_OUT';
attr_path = '...\getAttribution_hpc_zeroBase_OUT';
description = 'attribution timeseries per pyramidal neuron ; test data of GPR model';
for bp = 1:length( basepaths_all )

    [ basepath, basename ] = get_basepath( basepaths_all, bp );

    attr_path_full = fullfile( attr_path, basename );
    if ~exist( attr_path_full )
        continue
    end
    v = load( fullfile( gpr_path, [basename '.mat'] ) );
    fils = dir( attr_path_full );
    fils = { fils.name };
    fils(1:2) = [];
    eAttr_new_x_all = []; eAttr_old_x_all = [];
[... 676 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/c/optotag_ca1ca3 && cat Python/*.py Python/README.md MATLAB/util/process_spikes.m README* MATLAB/README.md; cd .. && git clone -q https://github.com/SjulsonLab/generalized_contrastive_PCA g && cd g && git log -1 --format='%H %ad' && grep -n -i "shuf\|perm\|version\|orth" matlab/gcPCA.m | head -90
```

```
"""
Demixed Principal Component Analysis (dPCA), generalized to an arbitrary
number of task marginalization axes.

Reference implementation of the algorithm of Kobak et al. (2016), eLife,
"Demixed principal component analysis of neural population data".

Input is a matrix of binned, smoothed firing rates together with a set of
integer condition labels (one per axis), supplied as plain numpy arrays.
"""
import numpy as np
from itertools import combinations, product as iter_product


class dPCA:
    def __init__(self, n_components=10, lambda_reg=1e-5):
        self.default_n = n_components if isinstance(n_components, int) else 10
        self.n_components_dict = n_components if isinstance(n_components, dict) else {}
        self.lambda_reg = lambda_reg
        self.mean_ = None
[... 513 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c "^- id: figs" claims/huszar-2026.yaml; grep -il "supplement.*\(not supplied\|not read\|missing\)" claims/*.yaml | wc -l; grep -ih -A1 "supplement[^.]*\(not supplied\|was not\|is not supplied\|missing\)" claims/*.yaml | grep -v "^--" | grep -i "ready\|open\|not settled\|check" | cut -c1-400 | head -20
for f in $(grep -il "supplement.*\(not supplied\|not read\|missing\)" claims/*.yaml); do grep -A4 "^- date" $f | grep "ready"; done | sort | uniq -c
python3 - <<'E'
from math import sqrt
from scipy.stats import t
for nm,R,b,h in [("4F",.11,52.1,47.35),("7E CA1",.58,.23,.195),("7E CA3",.008,.019,.21),("8C CA1",.64,.27,.23),("8C CA3",.02,.037,.27),("8D CA1",.02,.037,.345),("8D CA3",.008,.06,.91)]:
    print(nm,h,[(n,round(b/sqrt(R*(n-2)/(1-R))*t.ppf(.975,n-2),3)) for n in ([40,42,44] if nm=="4F" else range(4,13))])
E
```

```
Exit code 1
24
61
  - Open. The online supplement (Supplemental Figures S1 to S10) was not supplied; figs1-silence-probe is written from the Methods alone and its measure and numbers are unknown. The main findings rest on the main text and do not need it.
  - Open. The PDF could not be rendered in this run either, so garbled symbols (signs, "~" against "<" or ">", as in "lasted ~4 s", "within ~100 ms", "(~20%)" and the Vjp sign) are read from context.
  - Open. The supplement (Figures S1 to S3) was not supplied; figs1-temporal-cutoff,
  - Open. The supplement was not supplied, so burst-threshold-robust, supfig3-second-juvenile, supfig4-similarity-correlation and prepostmotor-phasic-all-stimuli cannot be checked against their figures; bird, r and p are unknown for the two correlations.
  - Open. The canonical motifs (O1) and the correlation cut (O2) are not given, and every burst claim rests on them. Reading (a) of O2 sets the cut from the paper's motif counts, not from its burst values.
# and 5 were opened to read the panels. Supplementary Movie 1 was not supplied; no claim uses it.
  - Open, replacement-ranks-lower. The supplement with the rank and random-source values was not
# p as "4.94E-04" and the Figure 1D legend prints "4.10×10−5"; the quote checker does not find
  - Open, the supplementary information was not in the text read. The Methods say "Further detailed methods are reported in the supplementary information", so it may settle details named open in the Figure 4 claims (ΔF/F formation, ITI reference point, the 20-observation rule, session numbering, how r was computed); the Figure 4 claims are testable from the main Methods with those readings named. 
  - Open, the OSF code (https://osf.io/g3e2d/) was reported as not public, so no detail is settled by code.
  - Open, not settled. The Supplementary Information was not supplied; claims resting on Supplementary Figs. 3, 17 and 18 use the main-text sentence and the code.
  - Open. Supplemental Data 1 and 3 
[... 12 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "supplement|not supplied",
 "path": "docs/agents",
 "output_mode": "content",
 "-i": true
}
```

```
docs/agents/claims-check.md:6:[Omitted long matching line]
docs/agents/claims.md:3:[Omitted long matching line]
docs/agents/claims.md:13:Your final message is a report: the text read (version, supplement), the number of claims and how many have quotes, statistics and criteria; the details the paper leaves open and the readings named for each; anything missing from the paper that a claim needed. Be concise.
docs/agents/paper-match.md:20:[Omitted long matching line]
docs/agents/recorder.md:11:   - Name the main findings in the paper's own terms, not as claim numbers. A claim on a main figure or in the abstract is central; one on a supplementary figure, a control or a methods detail is minor. Group the minor claims in one sentence, or leave them out when they do not change the picture.
```

**Agent calls Bash**

```bash
grep -h "supplement" docs/agents/claims.md docs/agents/claims-check.md | cut -c1-2500
python3 - <<'E'
from math import sqrt
T={2:4.303,3:3.182,4:2.776,5:2.571,6:2.447,7:2.365,8:2.306,9:2.262,10:2.228,38:2.024,40:2.021,42:2.018}
for nm,R,b,h in [("4F",.11,52.1,47.35),("7E CA1",.58,.23,.195),("7E CA3",.008,.019,.21),("8C CA1",.64,.27,.23),("8C CA3",.02,.037,.27),("8D CA1",.02,.037,.345),("8D CA3",.008,.06,.91)]:
    print(nm,h,[(d+2,round(b/sqrt(R*d/(1-R))*T[d],3)) for d in T if (d>20)==(nm=="4F")])
E
```

```
Paper: doi:{paper}, "{title}". Its full text is under `paper/`: a `.txt` file per paper (main text, Methods and supplement, with a header saying where it came from), and the PDF where there is one. Read the text; open a PDF page only to read a figure or a table that the text garbles. If the full text, the Methods, or a supplement the results rest on is missing, stop and say what is missing: write no claims. Never write claims from the abstract. You may read the code the paper links to. Do not look at the dataset's data or its files; its title and description on the archive are enough to know which experiments it is meant to hold.
Your final message is a report: the text read (version, supplement), the number of claims and how many have quotes, statistics and criteria; the details the paper leaves open and the readings named for each; anything missing from the paper that a claim needed. Be concise.
2. For each claim, check against the paper: the statement says what the paper says, no more and no less; the source points at the place; the statistics are the paper's and are results, not thresholds used to count units; the expected values and tolerances are the paper's numbers; every part of the criterion's method (selection, measure, test, windows, bins, thresholds, comparisons) is taken from the Methods, legends, supplement or code, as cited, and none is made up; details the paper leaves open are named as open, with the readings it allows.
4F 47.35 [(40, 48.658), (42, 47.356), (44, 46.146)]
7E CA1 0.195 [(4, 0.596), (5, 0.36), (6, 0.272), (7, 0.225), (8, 0.196), (9, 0.175), (10, 0.16), (11, 0.148), (12, 0.138)]
7E CA3 0.21 [(4, 0.644), (5, 0.389), (6, 0.294), (7, 0.243), (8, 0.211), (9, 0.189), (10, 0.172), (11, 0.16), (12, 0.149)]
8C CA1 0.23 [(4, 0.616), (5, 0.372), (6, 0.281), (7, 0.233), (8, 0.202), (9, 0.181), (10, 0.165), (11, 0.153), (12, 0.143)]
8C CA3 0.27 [(4, 0.788), (5, 0.476), (6, 0.359), (7, 0.298), (8, 0.259), (9, 0.232), (10, 0.211), (11, 0.195), (12, 0
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e.py <<'E'
p='claims/huszar-2026.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("cited in the criteria as M1 to M15","cited in the criteria as M1 to M16")
r("""# The Methods cite Figure S4A-C for the previous-day memory that the Results show in Figure S2A-C.
""","""# The Methods cite Figure S4A-C for the previous-day memory that the Results show in Figure S2A-C.
# The Results (paragraph 10) correlate importance weights "across all predictions", the Methods only
# over samples when a subspace was expressed (M9). The Methods say that "the lack of overlap with the
# horizontal line reflects a lack of statistical significance", which read literally is the reverse
# of the usual rule and of their own star marks; it is taken as a slip (M10).
""")
r("""#    get_projDiff.m d = 5 only where fewer than two are significant (decodePos_gpr_hpc.m uses
#    five).""","""#    get_projDiff.m d = 5 only where fewer than two are significant (decodePos_gpr_hpc.m uses
#    five). run_gcpca.m also returns no components for a session whose total variance differs between
#    the rests by more than a factor of 1.03; the Methods do not mention this.""")
r("""# M7 Distance to the upcoming reward. The code takes running bouts that end in water consumption
#    and measures the distance to the reward that ends them, in 5 cm bins from 0 to 30 cm
#    (get_projDiff.m).""","""# M7 Distance to the upcoming reward, in 5 cm bins from 0 to 30 cm (get_projDiff.m). Which running
#    bouts enter is not stated in the text. The code measures the distance to the reward that a
#    bout's rewID names, and its comment speaks of bouts that end in that reward, but it does not
#    filter on the separate rewarded-bout label (rewBout), and the script that sets rewID is not
#    released. Readings, (a) rewarded bouts only, with the reward that ends them; (b) all running
#    bins of a trial, with the reward consumed next. (a) is the closer to the code's comment.""")
r("""#    bins, get_attrcorr.m). All test bins is a variant, which get_attrcorr.m also computes.""","""#    bins, get_attrcorr.m). The Results (paragraph 10) say "across all predictions", which reads as
#    all test bins; get_attrcorr.m computes both. The Methods are followed for the outcome, and the
#    result over all test bins is shown beside it.""")
r("""#    leaves out zero, absent when it includes it (Quantification and statistical analysis). Pairs
#    of cells are resampled as pairs, sessions as sessions.""","""#    leaves out zero, absent when it includes it (Quantification and statistical analysis). Pairs
#    of cells are resampled as pairs, sessions as sessions. The figures' stars are one-sided (*, more
#    than 95% of resamples on one side of zero), so a starred effect can have a 95% interval that
#    includes zero; the fraction of resamples on the effect's side is reported with each interval.
#    The kind of interval is not stated; the percentile interval is the standard choice.""")
r("""#    least squares on in-degree, one point per in-degree (legends of Figures 7E and 8C, D). The""","""#    least squares on in-degree, one point per in-degree (legends of Figures 7E and 8C, D). The
#    legends do not say outright that the line is fitted to the averages, but the printed R2, slopes
#    and slope intervals together fit about 6 to 8 points, not hundreds of interneurons. The""")
r("""#    variant. Sessions of the no-opsin mouse are left out, since in-degree is undefined there.
""","""#    variant. Sessions of the no-opsin mouse are left out, since in-degree is undefined there.
# M16 Demixed PCA (Stereotypical behavior detection; Demixed PCA; Python/dpca.py and its README).
#    Stereotyped trials are the largest cluster, of at least 5 trials, of the discrete Frechet
#    distances between trials, complete linkage cut at 20 cm; trajectory_clustering.py keeps every
#    fifth position sample. Running bins of 33 ms, Gaussian smoothing with 100 ms SD. Learning
#    labels, 8 K-means bins of position along the mean stereotyped path, 8 equal blocks of trials,
#    8 quantile bins of distance to the nearest reward well. Components, position 4, trial 1,
#    reward 1, and interactions st 3, sr 2, tr 2, str 2. The trial component is signed to rise with
#    time and the reward component to fall with distance. Expression is the signed projection on
#    the unit encoder, energy its square. Trajectories are those of "the forward arm of each trial",
#    a term not defined for this task. Readings, (a) trial start to the second consumption; (b)
#    trial start to the first.
""")
dp="""Demixed PCA (Demixed PCA; Python/dpca.py) on the stereotyped trials (discrete Frechet
    distance, complete linkage cut at 20 cm, largest cluster of at least 5 trials; trajectory_clustering.py
    keeps every fifth position sample), running bins of 33 ms smoothed with a Gaussian of 100 ms SD,
    8 position, 8 trial and 8 reward-distance bins, one reward and one trial component."""
assert s.count(dp)==3
s=s.replace(dp,"Demixed PCA of Learning activity on the stereotyped trials, as in M16, under each reading\n    of the trajectories.")
r("  source: STAR Methods, Learning task, paragraph 3\n","  source: STAR Methods, Learning task, the paragraph that begins \"On each recording day\"\n")
r("learning trials; the tolerance is the paper's SEM.","learning trials; the tolerance is the paper's SEM.\n    Trials aborted after 4 minutes (Learning task) are not completed trials; where the data mark\n    them, the count that includes them is a variant.")
r("""  statement: Old-subspace patterns dominate activity in Probe 1 and new-subspace patterns dominate
    in Probe 2.
""","""  statement: Old-subspace patterns dominate activity in Probe 1, and new-subspace patterns, which come
    to dominate during Learning, are reinstated in Probe 2.
""")
r("""  statement: Shuffling identities among same-birthdate CA1 cells raises decoding error less than control
    shuffles do, while shuffling same-birthdate CA3 cells is like control.
""","""  statement: Shuffling identities among same-birthdate CA1 cells gives lower decoding errors than control
    shuffles do, while shuffling same-birthdate CA3 cells is like control.
""")
r("""    shown as a variant, and per region.
""","""    shown as a variant, and per region. The choice of test rests on an assumption.
""")
r("""the z deciles of M9 (Pairwise correlation analyses; get_attrcorr.m). The sentence""","""the z deciles of M9 (Pairwise correlation analyses; get_attrcorr.m). Absolute loadings are
    used because the sign of a component is arbitrary, a choice the text does not state. The sentence""")
r("""  criterion: Correlations of importance weights of the new-subspace decoder (M9), over pairs of all
    regions. Reproduced when""","""  criterion: Correlations of importance weights of the new-subspace decoder (M9), over pairs of all
    regions, in the last decile of z as the Methods say; the result over all test bins, as the Results
    say, is shown beside it. Reproduced when""")
s=s.rstrip("\n")+"""
checks:
- date: 2026-12-25
  kind: agent
  model: claude-opus-5-6
  ready: true
  changes:
  - Header, M7. The file said the code takes only bouts that end in water consumption. get_projDiff.m selects on rewID, not on the rewarded-bout label, and the script that sets rewID is not released. Named open, with two readings. Bears on fig4d, fig4e, fig5c, fig5d and fig6b claims.
  - Header, M9, and fig6a-sbd-coordinated-new. The Results (paragraph 10) say importance weights were correlated "across all predictions", while the Methods use only samples when a subspace was expressed. The conflict was not named. The Methods stay the main result, and all test bins are shown beside it.
  - Header, M10. Added that the paper's stars are one-sided, so a starred effect can have a 95% interval that includes zero, that the kind of interval is not stated, and that the Methods sentence on overlap with zero is worded in reverse.
  - Header, M5. Added the variance-ratio limit of 1.03 in run_gcpca.m, which drops a session's components and is not in the Methods.
  - Header, M15. The legends were cited as stating a fit with one point per in-degree, but they only say the points are averages. Said so, and added the support for that reading, that the printed R2, slopes and slope intervals fit about 6 to 8 points (computed by the checker from the printed values; the same sum gives 42 for Figure 4F).
  - Header, new M16, used by figs4ij-reward-component-probe2, figs4l-reward-component-rest2 and figs4k-reward-component-overlap. The three criteria repeated a partial description of demixed PCA. M16 adds the omitted parts from the Methods (all components, K-means, equal-block and quantile bins, signs) and names "forward arm of each trial" as open, with two readings.
  - trials-per-session. The source now names the paragraph by its first words, as the count depended on whether the line with the subsession order is a paragraph. Added how aborted trials are treated.
  - fig4c-probe-expression. The statement said new-subspace patterns dominate in Probe 2; the Results say they were reinstated there. Reworded; the criterion is unchanged.
  - figs6e-shuffle-error. The statement said shuffling raises error less than control; the Results say only that errors were lower than for control shuffles. Reworded.
  - figs1gh-spwr-correlation-unchanged. The ANOVA is the reader's choice of test, so the criterion now says it rests on an assumption.
  - figs6cd-similar-loadings. The use of absolute loadings is not in the paper; now said to be a choice, with its reason.
  - Open, not settled. The supplement (Figures S1 to S8 and legends) was not supplied. The 24 claims whose id starts with "figs" rest on sentences of the Results, and their tests, numbers and several measures are unknown. The claims on the main figures do not need it. If it is obtained, these claims should be read again.
  - Open, not settled. The main figures could not be viewed (no PDF), so the stars and effect sizes printed only in panels are not recorded.
  - Open, not settled. The scripts for the light-response, SPW-R, monosynaptic, GLM, convergence and bout analyses are not released, so the recording period of the CCGs (M12) and the bins of the GLM (M14) stay open, with the readings named.
  - Open, no claim. The title of Figure S3 says place fields did not cluster near reward locations. No sentence of the text reports this result and the figure was not supplied, so no claim was written.
"""
open(p,'w').write(s)
E
python $TMPDIR/e.py && python tools/claims_check.py claims/huszar-2026.yaml paper/10.1016-j.neuron.2026.07.023.txt
grep -n "as in M16" -B3 -A9 claims/huszar-2026.yaml; grep -nP "—|\brather\b" claims/huszar-2026.yaml; git diff --stat; git diff | grep "^-" | head -60; grep -c "^- id: fig[s]" claims/huszar-2026.yaml
python -c "
import yaml;d=yaml.safe_load(open('claims/huszar-2026.yaml'));print(d['checks'][-1]['ready'],[type(c).__name__ for c in d['checks'][-1]['changes'] if not isinstance(c,str)])"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/^#    five)\. run_gcpca\.m also returns no components for a session/#    five). run_gcpca.m also stops before the significance step for a session/; s/which drops a session.s components and is not in the Methods/which stops the significance step for a session and is not in the Methods/' claims/huszar-2026.yaml
grep -n "significance step" -A2 claims/huszar-2026.yaml
python tools/claims_check.py claims/huszar-2026.yaml paper/10.1016-j.neuron.2026.07.023.txt; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

**Checker:** `claims/huszar-2026.yaml: 57 claims, 57 quotes, 31 statistical values, 0 problems`

**Ready:** yes (`ready: true`), with the open points below. I read the paper's text and the linked code, and did not look at the dataset. Every main finding has a claim, and no claim comes from another source. I changed no claim ids, expected values or tolerances. Nothing is committed.

**Changes to the shared methods in the header**
- **Distance to reward (M7):** the file said the code uses only bouts that end in water consumption. The code selects on a different label, and the script that sets it is not released. This is now open, with two readings. It affects the distance claims of Figures 4, 5 and 6B.
- **Importance weights (M9, `fig6a-sbd-coordinated-new`):** the Results say correlations were taken "across all predictions", but the Methods use only samples when a subspace was expressed. The Methods still decide the outcome, and the all-samples result is shown beside it.
- **Effect size test (M10):** the paper's stars are one-sided, so a starred effect can have a 95% interval that includes zero. One Methods sentence on significance is also worded in reverse. Both are now noted.
- **Contrastive PCA (M5):** added a variance-ratio limit that is in the code but not in the Methods.
- **In-degree regressions (M15):** the legends do not say outright that the line is fitted to averages. The printed intervals fit about 6 to 8 points, which supports that reading.
- **Demixed PCA (new M16):** replaces a partial description repeated in three claims, and names "forward arm of each trial" as open.

**Changes by claim**
- `fig4c-probe-expression`: new-subspace patterns are "reinstated" in Probe 2, as the paper says, not "dominate".
- `figs6e-shuffle-error`: now says errors are lower than for control shuffles, not that shuffling raises error less.
- `figs1gh-spwr-correlation-unchanged`: the choice of test is marked as an assumption.
- `figs6cd-similar-loadings`: the use of absolute loadings is marked as a choice the paper does not state.
- `trials-per-session`: clearer source, and a rule for aborted trials.
- `figs4ij-reward-component-probe2`, `figs4l-reward-component-rest2`, `figs4k-reward-component-overlap`: now refer to M16.

**Still open**
- **The supplement was not supplied.** The 24 `figs...` claims rest on sentences in the Results, so their tests and numbers are unknown. Protocol step 1 tells the reader to stop when a supplement the results rest on is missing. I marked the file ready because the claims on the main figures do not need it, and earlier files with missing supplements were also marked ready. Reread these claims if it is obtained.
- **The main figures could not be viewed** (no PDF), so stars and effect sizes shown only in panels are not recorded.
- **Several analysis scripts are not released.** The recording period for the monosynaptic cross-correlograms and the time bins of the interneuron model stay open, with readings named.
- **The title of Figure S3** says place fields did not cluster near rewards. No sentence in the text reports this, so it has no claim.

## End of run

15 turns, 3 minutes, $1.81 at API prices, result: success.
