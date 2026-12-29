# jepma-2016 · claims · run 50969632144

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls -la paper claims | head -50; wc paper/*.txt; cat docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/claims_check.py; grep -rn "0r9p1" --include=* . -l | grep -v '^./.git/' | head
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; grep -n '^#' docs/protocol.md; wc docs/protocol.md; cat papers/datasets/jepma-2016.yaml papers/match/dryad-0r9p1.yaml; cat transcripts/match/dryad-0r9p1/paper-match-report.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md | head -c 28000
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pcbi.1005171.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat .gitignore | head -40; git log -3 --format='%h %ad %s'; ls -t claims | head -5; grep -L '^dataset:' claims/*.yaml | head -20; cat transcripts/match/dryad-0r9p1/paper-match.md | head -c 1500
mkdir -p $TMPDIR/tb && cd $TMPDIR/tb && git clone --depth 1 https://github.com/canlab/MediationToolbox.git 2>&1 | tail -3; git -C MediationToolbox log -1 --format='%H %ad'; find MediationToolbox -name '*.m' | head -80
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/fig && cd $TMPDIR/fig && for n in 003 004 005; do curl -sSL -m 60 -o g$n.png -w '%{http_code} %{content_type} %{size_download}\n' "https://journals.plos.org/ploscompbiol/article/figure/image?size=large&id=10.1371/journal.pcbi.1005171.g$n"; done; file *; curl -sSL -m 60 -o art.xml -w '%{http_code} %{size_download}\n' "https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1005171&type=manuscript"; grep -oE '<supplementary-material.{0,400}' art.xml | head; grep -oE 'Dryad.{0,200}' art.xml | head -3; grep -oE 'github.{0,100}' art.xml | head
```

```
__pycache__/
*.pyc
.ipynb_checkpoints/
.venv/
.DS_Store
executed/
site/
paper/
targets/local.json

# The protocol, laid over the checkout from encore-protocol at the version protocol.lock names
# (tools/protocol.sh). A file the protocol adds needs a line here; CI checks that laying it leaves the checkout clean.
/.protocol/
/docs/agents/
/docs/archives.md
/docs/archives/
/docs/author-responses.md
/docs/design.md
/docs/encore.md
/docs/outside-runs.md
[... 169 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; python3 -c "
from PIL import Image
Image.open('g004.png').resize((2000,1150)).save('g4s.png')" ; echo $TMPDIR; cd ../tb/MediationToolbox; find . -name '*.m' | grep -v geom2d | head -90; grep -rn "igls\|glmfit_multilevel" --include=*.m -l . | head; find . -iname 'mediation.m' | xargs sed -n '1,330p'
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image
ModuleNotFoundError: No module named 'PIL'
/tmp/claude-1001
./PDM_toolbox/PDMN.m
./PDM_toolbox/thresholdPDM.m
./PDM_toolbox/runPDM.m
./PDM_toolbox/multivariateMediation.m
./PDM_toolbox/BootPDMJoint.m
./PDM_toolbox/runBootstrapPDM.m
./PDM_toolbox/plotPDM.m
./PDM_toolbox/PVD.m
./PDM_toolbox/Multivariate_Mediation_ExampleScript.m
./PDM_toolbox/BootPDM.m
./mediation_toolbox/optimal_delay_mediation_search.m
./mediation_toolbox/mediation_sim_single_level2.m
./mediation_toolbox/mediation_results_interactive_view_init.m
./mediation_toolbox/Boot_samples_needed_fcns/var2b.m
./mediation_toolbox/Boot_samples_needed_fcns/GLScalc_for_boot_L2M.m
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p claims/zhong-2026.yaml; grep -l "digitised\|read from the figure\|read off" claims/*.yaml | head -5; grep -h -A3 "figure image" claims/*.yaml | head -20
```

```
# Claims for Zhong, Katkov & Tsodyks (2026), "Synaptic Theory of Chunking in Working Memory",
# eLife, doi:10.7554/elife.109538, tested on DANDI:000207.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-10, protocol pilot-14 as stated in docs/protocol.md.
#
# Text read. paper/10.7554-elife.109538.txt, fetched from eLife's site. Its header says
# "version of record", but the page it holds is the eLife Reviewed Preprint version 1
# (doi:10.7554/eLife.109538.1, 9 January 2026, "Not revised"). It holds the main text, the
# Methods (sections A to E), the legends of Figures 1 to 4 and of the supplementary Figures S1
# to S3, and the Data availability statement. No PDF was supplied. The equations (1) to (15)
# and the values of Table I (simulation parameters) did not survive extraction; Eq. (1) is
# known from the text as M* = 2^(C-1) ("M ∗ = 24−1 = 8" for C = 4, and "M ∗ = 2C−1" in the
# Figure 4 legend, superscripts lost). Figure axes and plotted values could not be read.
#
# Code. The paper links none. Data availability says "The code for simulation will be made
# available in a Github repository at a later stage"; no analysis code for Figure 3 or Figure 4
# is named. No repository or commit was read.
#
# Data the paper used.
# - Figures 1, 2 and S1, S2 are numerical simulations of the rate model of Methods A, with the
[... 65 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g003.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g004.png"
}
```

Result: no output.

## Prompt

[Image: original 4462x2565, displayed at 2000x1150. Multiply coordinates by 2.23 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g005.png"
}
```

Result: no output.

**Message**

[Image: original 1650x2098, displayed at 1573x2000. Multiply coordinates by 1.05 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR/tb/MediationToolbox/mediation_toolbox; sed -n '330,900p' mediation.m; cat bootbca_pval.m | head -90; cd $TMPDIR/tb; git clone --depth 1 https://github.com/canlab/CanlabCore.git 2>&1 | tail -1; git -C CanlabCore log -1 --format='%H %ad'; find CanlabCore -name 'glmfit_multilevel.m' -o -name 'igls.m' -o -name 'scn_stats_helper_functions.m'
```

```
if dolatent
            % ***need to update to cells for multiple mediators
            [paths(i,:), abetas{i}, bbetas{i}, cpbetas{i}, cbetas{i}, sterrs(i,:), intcpt, n(i), residm{i}, residy{i}, residy2{i}, ...
                totalsse(i), hrfparams{i}, hrf_xmy{i}, isconverged(i)] = ...
                mediation_latent(x, y, m, 'ga', domultilev, dorobust, boottop);

        elseif any(shiftrange)
            [paths(i,:), abetas{i}, bbetas{i}, cpbetas{i}, cbetas{i}, sterrs(i,:), intcpt, n(i), residm{i}, residy{i}, residy2{i}, ...
                totalsse(i), delays(i,:), isconverged(i)] = ...
                mediation_shift(x, y, m, shiftrange, 'ga', domultilev, dorobust, boottop);
            
        else
            [paths(i,:), abetas{i}, bbetas{i}, cpbetas{i}, cbetas{i}, sterrs(i,:), intcpt, n(i), residm{i}, residy{i}, residy2{i}, ...
                Vxm(i, :), Vmy(i), Vxy(i)] = ...
                mediation_path_coefficients(x, y, m, domultilev, dorobust, boottop, logistic_Y);
        end

        % Multilevel only: save std. deviations for getting standardized paths
        if N > 1, nrm(i, 1) = std(x) ./ std(y); end

[... 685 more lines not kept]
```

**Agent**

The figures are read, and Fig 5B prints its R values. One last code check before I write the claims: the toolbox's defaults for the regression and the second-level model.

**Agent calls Bash**

```bash
cd $TMPDIR/tb; sed -n 1,75p CanlabCore/CanlabCore/Statistics_tools/glmfit_multilevel.m; grep -nE "weight|'boot|nresample|varargin" CanlabCore/CanlabCore/Statistics_tools/glmfit_multilevel.m | sed -n 1,60p
```

```
function stats = glmfit_multilevel(Y, X1, X2, varargin)
% :Usage:
% ::
%
%     stats = glmfit_multilevel(Y, X1, X2, varargin)
%
% Mixed-effects models differ in their assumptions and implementation
% details. glmfit_multilevel is a fast and simple option for running a 
% two-level mixed effects model with participant as a random effect. 
% It implements a random-intercept, random-slope model across 2nd-level units 
% (e.g., participants). it fits regressions for individual 2nd-level
% units (e.g., participants), and then (optionally) uses a precision-weighted least
% squares approach to model group effects. It thus treats participants as a
% random effect. This is appropriate when 2nd-level units are participants
% and 1st-level units are observations (e.g., trials) within participants. 
% glmfit_multilevel was designed with this use case in mind.
%
% In Wilkinson notation, for DV Y and X1 with a series of predictors x01,
% x02, x03, and random subject indicator sid, the glmfit_multilevel model corresponds to:
% 'Y ~ x01 + x02 + x03 + (1 + x01 + x02 + x03|sid)'
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/tb/MediationToolbox/mediation_toolbox; grep -nE "domultilev *=|boottop *=|bootsamples *=|dobootfirstlevel *=|L2M|X_2ndlevel *=|scale\(|mean-cent" mediation.m | head -50; grep -nE "function|ab *=|\\\\ *y|X *=|pinv" mediation_path_coefficients.m | head -40; grep -n "glmfit_multilevel" *.m | head -5
```

```
24:% 'L2M'             Followed by second-level moderators (n subjects x k
120:% 'verbose', 'names', {'Speech-Base' 'HR increase' 'vmPFC'}, 'L2M', hrinc);
128:% for i = 1:N, X{i}=randn(n, 1); M{i}=randn(n, 1)+X{i}; Y{i}=randn(n, 1)+M{i}; M2{i}=randn(n,1); end, L2M = randn(N, 2);
130:% [paths, stats] = mediation(X, Y, M, 'M', M2, 'plots', 'verbose', 'L2M', L2M);
164:% 10/29/19 : Wani Woo:  moved the values in stats.mean_L2M to the ?stats.beta?
214:    wgls_L2M = @(paths, w, X_2ndlevel) GLScalc_for_boot_L2M(paths, w, X_2ndlevel); % bootfun for 2nd level moderator: added by Wani 06/28/13
842:                    means = bootstrp_havesamples(bootsam_plusBe, wgls_L2M, paths(whgood,:), w(whgood,:), X_2ndlevel(whgood,:));
858:        % wgls_L2M is a function handle (e.g., running GLScalc_for_boot_L2M)
859:        b = wgls_L2M(paths(whgood,:), w(whgood,:), X_2ndlevel(whgood,:));
874:%             stats2.mean = wgls_L2M(paths(whgood,:), w(whgood,:), X_2ndlevel(whgood,:));
890:            [stats2.p, stats2.z] = bootbca_pval(0, wgls_L2M, means, stats2.beta, paths(whgood,:), w(whgood,:), X_2ndlevel(whgood,:));
891:            if doCIs, ci2 = bootbca_ci(0.025, wgls_L2M, means, stats2.beta, paths(whgood,:), w(whgood,:), X_2ndlevel(whgood,:)); end
953:            stats.bootsamples = size(bootpaths, 1);
1157:        inputOptions.X_2ndlevel = X_2ndlevel;
1169:                inputOptions.final_bootsamples = size(means, 1);
1172:                inputOptions.final_bootsamples = size(bootpaths, 1);
1261:    boottop = 0;                  % bootstrap instead of OLS
1262:    dobootfirstlevel = 0;       % bootstrap first level in multi-level analysis
1266:    bootsamples = 1000;         % initial bootstrap samples
1270:    domultilev = 1;             % multi-level analysis (if N replications > 1)
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fig && curl -sSL -m 40 -o g002.png -w '%{http_code}\n' "https://journals.plos.org/ploscompbiol/article/figure/image?size=large&id=10.1371/journal.pcbi.1005171.g002"; file g002.png
grep -nE "center|scale\(|mean\(X" ../tb/CanlabCore/CanlabCore/Statistics_tools/glmfit_multilevel.m ../tb/CanlabCore/CanlabCore/Statistics_tools/glmfit_general.m | head
sed -n 75,106p ../tb/CanlabCore/CanlabCore/Statistics_tools/glmfit_multilevel.m
python3 - <<'E'
from math import sqrt
def go(n,vp,va,R,t):
    # session correlation r that gives corr(p,a-p)=R, then Pitman t (df n-2)
    best=min((abs((r*sqrt(vp*va)-vp)/sqrt(vp*(vp+va-2*r*sqrt(vp*va)))-R),r) for r in [i/1000 for i in range(-500,990)])
    r=best[1];F=vp/va
    T=(F-1)*sqrt(n-2)/(2*sqrt(F*(1-r*r)))
    print(vp,va,'r',r,'fit err',round(best[0],3),'Pitman t',round(T,2),'x2',round(2*T,2),'printed',t)
go(30,.021,.020,-.36,.37); go(30,.029,.019,-.66,2.6); go(30,.015,.009,-.68,3.3)
# extremes within rounding for the two significant classes
for vp,va,R in((.0295,.0185,-.66),(.0155,.0085,-.68)): go(30,vp,va,R,'')
for R in(-.56,-.72):
    for n in(25,23): d=n-2-6; print('partial',R,n,'t',round(R*sqrt(d)/sqrt(1-R*R),2),'df',d)
E
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/g002.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/jepma-2016.yaml <<'E'
# Claims for Jepma, Murphy, Nassar, Rangel-Gomez, Meeter & Nieuwenhuis (2016), "Catecholaminergic
# Regulation of Learning Rate in a Dynamic Environment", PLoS Comput Biol,
# doi:10.1371/journal.pcbi.1005171, tested on DRYAD:0r9p1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-22, protocol as stated in docs/protocol.md.
#
# Text read. paper/10.1371-journal.pcbi.1005171.txt, the open-access full text from Europe PMC
# (PMC5085041), with the main text, Methods and figure legends. The article XML at PLOS lists no
# supplementary material and the text cites none. No PDF was supplied. The published images of
# Figures 2 to 5 were read at journals.plos.org for what the text does not print (the R and p values
# of Figure 5B, the path signs and stars of Figures 3D and 4A, the axes of Figure 2B).
#
# Code read. The paper links no analysis code of its own. It links the Multilevel Mediation toolbox
# (http://wagerlab.colorado.edu/tools), read at github.com/canlab/MediationToolbox commit
# 46bdc01df8c3b22900a8cf89090fe8eea27ecc2d (mediation.m, bootbca_pval.m), and the regression function
# it calls, glmfit_multilevel.m, at github.com/canlab/CanlabCore commit
# 86abdbbd326740a7c6d65beed20306fddcaf5b5c. Both are current versions, later than the paper, which
# names no version and does not give the options it called them with.
#
# Data the paper used. 32 healthy participants, each with two sessions a week apart (placebo, and
# 40 mg atomoxetine; double-blind crossover). Each session has two 200-trial blocks of a
# predictive-inference task, one with generative SD 10 and one with SD 25. Four outcome sequences
# (two per SD) were used for everyone, in counterbalanced order. Per trial there is the prediction
# (0 to 300), the outcome, the prediction error, the learning rate, and the P3 amplitude. The EEG was
# 128 channels at 512 Hz; the P3 is the mean of four centroparietal electrodes around CPz and Pz,
# low-pass filtered at 6 Hz, 340 to 520 ms after the outcome. Two participants were excluded from
# everything (they fully updated on nearly all trials) and three more from the EEG analyses, leaving
# 30 for behaviour and 27 for EEG. Subjective state was rated by 25 participants. The archive
# describes the dataset as single-trial behavioural and task data and P3 amplitudes.
#
# Definitions used by several criteria, all from the Methods.
# - Prediction error PE(t) = outcome(t) - prediction(t). The learning rate that answers outcome t is
#   [prediction(t+1) - prediction(t)] / PE(t), and is paired with PE(t) and with the P3 to outcome t
#   (Predictive-inference task, paragraph 4). It is undefined when PE is 0.
# - REGRESSION (Statistical analyses, paragraphs 1 to 3). One linear model per participant over the
#   trials of both sessions, with absolute PE, generative SD, treatment and their interactions;
#   the participants' coefficients are then tested at the second level, with treatment order as a
#   second-level regressor. The dependent variable is the transformed learning rate (PE = 0 trials
#   left out) or P3 amplitude (with a binary regressor for PE = 0).
# - MEDIATION (Statistical analyses, paragraphs 4 to 7). X to M (path a), M to Y controlling for X
#   (path b), X to Y controlling for M (path c'), and a*b, per participant, with Y the
#   transformed learning rate and M the P3 amplitude; PE = 0 trials left out; treatment and SD as
#   covariates; treatment order as second-level moderator; 100,000 bootstrap samples. The toolbox
#   resamples participants at the second level, mean-centres the moderator, weights participants by
#   precision unless told not to, and gives bias-corrected and accelerated (BCa) p-values.
# - NORMATIVE MODEL (Normative model, paragraphs 1 to 4). H = .08, noise = the block's
#   generative SD, uniform likelihood 1/300 over 0 to 300, delta rule on the model's own
#   prediction. Total variance follows from the noise variance and relative uncertainty tau as
#   noise variance / (1 - tau), by the definition of tau.
# - TRIAL CLASSES (Results, atomoxetine section, paragraph 3). Obvious change point when the
#   change-point outcome is more than 2 SDs from the previous mean, nonobvious when less, and no
#   change point otherwise. Figure 2B puts the learning-rate peak at trial 0, so the learning rate
#   of a change-point trial is the update made to the change-point outcome itself.
#
# Details the paper leaves open, with the readings each criterion runs.
# - TRANSFORM. The Methods print ln(1/(1 - learning rate)) and call it a logit. Readings are (i) the
#   formula as printed, best supported; (ii) the standard logit ln(LR/(1 - LR)). Both are infinite at
#   a learning rate of 1, and (ii) also at 0. The paper does not say what was done with such trials.
#   Readings are (a) they are left out; (b) they take the participant's most extreme finite
#   transformed value.
# - WEIGHTS in REGRESSION. Readings are (a) equal weights with a t-test, the default of
#   glmfit_multilevel.m; (b) precision weights, its 'weighted' option, which fits the Methods'
#   sentence that both levels of variation are taken into account.
# - CODING in REGRESSION. The main effect of PE depends on how SD and treatment are coded when
#   interactions are in the model. Readings are (a) centred codes (-0.5, 0.5), so main effects are
#   averages over conditions; (b) 0/1 codes. The interactions can be read as (c) all two-way and the
#   three-way, or (d) two-way only. PE and P3 are in raw units, as "single-trial measures".
# - START of the NORMATIVE MODEL. Not given. Readings for the first belief of a block are (a) the
#   participant's first prediction; (b) 150, the middle of the range. The first tau is .5, the value
#   the update equation gives after a certain change point.
# - The first outcome of a block has no previous mean. It is left out of the three trial classes;
#   counting it as a no-change-point trial is shown as a variant.
# Under the protocol a claim holds if one of these readings gives it, except claims of absence; when
# readings disagree the author adopts the best supported as an assumption and shows them all.
# The paper's t statistics are recorded under `statistics` and are not targets, because
# they depend on these open options.
schema_version: 2
paper: doi:10.1371/journal.pcbi.1005171
claims:
- id: fig2a-pe-learning-rate
  statement: Learning rate increases with increasing absolute prediction error.
  source: Results, P3 amplitude predicts learning rate, paragraph 1; Figure 2A
  quote: learning rate increased with increasing prediction error ( t = 9.6, p < .001)
  statistics:
  - test: multilevel regression, main effect of prediction error
    statistic: t = 9.6
    p: 0.001
    p_relation: "<"
  criterion: REGRESSION on the transformed learning rate (opening comment; Methods, Statistical
    analyses, paragraphs 1 to 3), 30 participants. Reproduced when the second-level coefficient of
    absolute prediction error is positive with p < .001; partially reproduced when positive with p <
    .05 only. Open and run in each reading are TRANSFORM, WEIGHTS and CODING. The binned curves of
    Figure 2A are for display only, as the legend says.
- id: fig2a-pe-noise-interaction
  statement: The increase of learning rate with prediction error is steeper in the low-noise (SD 10)
    than in the high-noise (SD 25) block.
  source: Results, P3 amplitude predicts learning rate, paragraph 1; Figure 2A
  quote: this effect was stronger in the low-noise than the high-noise block (prediction error x noise
    interaction, t = 5.9, p < .001
  statistics:
  - test: multilevel regression, prediction error x noise interaction
    statistic: t = 5.9
    p: 0.001
    p_relation: "<"
  criterion: The same REGRESSION as fig2a-pe-learning-rate. Reproduced when the interaction of
    absolute prediction error and generative SD has p < .001 with the steeper slope at SD 10;
    partially reproduced with that direction and p < .05 only. Open and run in each reading are
    TRANSFORM, WEIGHTS and CODING.
- id: fig2b-learning-rate-after-change-point
  statement: Learning rate rises immediately at a change point and decays gradually over the following
    trials, in both noise blocks and both sessions.
  source: Results, P3 amplitude predicts learning rate, paragraph 1; Figure 2B
  quote: learning rate increased immediately following a change point and gradually decayed during the
    subsequent trials when participants adjusted their predictions to the new outcome distribution
  criterion: The paper gives no test. Raw learning rate, by trial relative to the change point from -3
    to 5 (the axis of Figure 2B), per SD and treatment, averaged over 30 participants. The
    figure draws a jump at trial 0 and a fall over trials 1 to 3. Reproduced when, in all four
    conditions, the mean at trial 0 is higher than at each of trials -3 to -1, and the means fall
    from trial 0 to 1 and from 1 to 2, with trial 3 below trial 1; partially reproduced when that
    holds in two or three. The averaging is open, with readings (a) the mean of participant
    means; (b) all trials pooled. Trials that follow a further change point within the window are
    another open point, with readings (c) kept; (d) left out.
- id: fig3a-p3-centroparietal
  statement: Number outcomes evoke a strong P3 whose amplitude is largest at centroparietal electrodes.
  source: Results, P3 amplitude predicts learning rate, paragraph 2; Figure 3A
  quote: The number outcomes evoked a strong P3, of which the amplitude was maximal at centroparietal
    electrodes
  criterion: Needs the epoched EEG of all scalp electrodes, processed as in Methods, EEG recording and
    analyses, paragraph 2. Reproduced when the grand-average voltage 340 to 520 ms after the
    outcome (the paper's P3 window) is positive and its scalp maximum lies in the
    centroparietal cluster around CPz and Pz. Single-trial P3 amplitudes alone cannot show the
    scalp maximum.
- id: fig3b-pe-p3
  statement: The amplitude of the outcome-evoked P3 increases with increasing absolute prediction error.
  source: Results, P3 amplitude predicts learning rate, paragraph 2; Figure 3B
  quote: Like learning rate, the amplitude of the outcome-evoked P3 increased with increasing
    prediction error ( t = 4.2, p < .001
  statistics:
  - test: multilevel regression, main effect of prediction error
    statistic: t = 4.2
    p: 0.001
    p_relation: "<"
  criterion: REGRESSION on single-trial P3 amplitude, with the binary regressor for a prediction error
    of exactly 0 (Methods, Statistical analyses, paragraph 2), 27 participants. Reproduced when the
    coefficient of absolute prediction error is positive with p < .001; partially reproduced when
    positive with p < .05 only. Open and run in each reading are WEIGHTS and CODING.
- id: fig3b-p3-no-noise-effect
  statement: P3 amplitude shows no significant main effect of noise and no prediction error x noise
    interaction.
  source: Results, P3 amplitude predicts learning rate, paragraph 2; Figure 3B
  quote: there was no significant main effect of noise ( p = .09) and no prediction error x noise
    interaction on P3 amplitude ( p = .12)
  statistics:
  - about: main effect of noise
    test: multilevel regression
    p: 0.09
  - about: prediction error x noise interaction
    test: multilevel regression
    p: 0.12
  criterion: A claim of absence, judged on the REGRESSION of fig3b-pe-p3 at p < .05, the level the
    paper's "significant" implies. Reproduced when neither effect is significant, partially
    reproduced when one is, and not reproduced when both are. Report both coefficients. The
    result is that of the reading best supported for the same model in fig3b-pe-p3; WEIGHTS and
    CODING are shown as variants.
- id: fig3b-p3-zero-pe
  statement: P3s are relatively large on trials when the prediction error is exactly 0.
  source: Results, P3 amplitude predicts learning rate, paragraph 2; Figure 3B
  quote: P3s were relatively large on trials when prediction error was exactly 0 ( t = 4.2, p < .001
  statistics:
  - test: multilevel regression, binary regressor for a prediction error of exactly 0
    statistic: t = 4.2
    p: 0.001
    p_relation: "<"
  criterion: The binary regressor in the REGRESSION of fig3b-pe-p3 (Methods, Statistical analyses,
    paragraph 2). Reproduced when its coefficient is positive with p < .001; partially reproduced when
    positive with p < .05 only. Participants with no such trial have no coefficient and are left out
    of its second-level test; say how many. Open and run in each reading are WEIGHTS and CODING.
- id: fig3b-p3-saturates
  statement: P3 amplitude is sensitive to prediction-error magnitude among low prediction errors and
    less so among very high ones (above about 80).
  source: Results, P3 amplitude predicts learning rate, paragraph 2; Figure 3B
  quote: P3 amplitude was highly sensitive to variation in prediction-error magnitude within the range
    of low prediction errors, but less so within the range of very high prediction errors
  criterion: The paper reads this off Figure 3B without a test, and draws no exact boundary; ~80 is the
    only value it names. P3 amplitude z-scored per participant and pooled across participants, as in
    the Figure 3B legend, PE = 0 trials left out. Reproduced when the pooled linear slope of P3
    on absolute prediction error is positive below 80 and larger than the slope above 80. Two open
    points are the lower range, with readings (a) all errors from 1 to 80; (b) 20 to 80, the
    rising part of the curve in the figure; and the sessions, pooled or taken separately.
- id: fig3c-p3-predicts-learning-rate
  statement: Larger single-trial P3 amplitudes go with higher learning rates, in both the placebo and the
    atomoxetine session, without controlling for prediction error.
  source: Figure 3C and its legend; Results, atomoxetine section, last paragraph
  quote: P3 amplitude predicts learning rate. Z -scored learning rates are sorted into 20 bins according
    to z -scored single-trial P3 amplitude, pooled across participants. The lines show the linear fit
    to the unbinned single-trial data.
  criterion: As the legend says, learning rate and P3 amplitude are z-scored, pooled across the 27
    participants, and a line is fitted to the unbinned trials of each session. The panel has no test.
    Reproduced when the slope is positive with its 95% confidence interval above 0 in both sessions;
    partially reproduced in one. The interval is a standard choice. How learning rate is z-scored
    is open, with readings (a) per participant; (b) per participant and session.
- id: fig3d-path-b
  statement: Larger P3s predict higher learning rates when controlling for prediction error.
  source: Results, P3 amplitude predicts learning rate, paragraph 4; Figure 3D
  quote: larger P3s predicted higher learning rates when controlling for prediction error (path b , p <
    .001
  statistics:
  - test: multilevel mediation, path b, bootstrap (100,000 samples)
    p: 0.001
    p_relation: "<"
  criterion: MEDIATION with absolute prediction error as X, 27 participants (opening comment; Methods,
    Statistical analyses, paragraphs 4 to 7). Reproduced when path b is positive with p < .001;
    partially reproduced when positive with p < .05 only. TRANSFORM is open and run in each reading.
    Participants are weighted by precision, the toolbox's default; equal weights are run
    as a second reading, as the paper does not name the option.
- id: fig3d-p3-mediates-pe
  statement: P3 amplitude formally mediates the effect of prediction error on learning rate, and the
    mediation is partial, since the direct effect of prediction error remains highly significant.
  source: Results, P3 amplitude predicts learning rate, paragraph 4; Figure 3D
  quote: P3 amplitude formally mediated the effect of prediction error on learning rate ( a * b , p =
    .02; Fig 3C ). When controlled for P3 amplitude, the relationship between prediction error and
    learning rate remained highly significant (path c' , p < .001), implying a partial rather than a
    full mediation.
  statistics:
  - about: path a, prediction error to P3
    test: multilevel mediation, bootstrap (100,000 samples)
    p: 0.001
    p_relation: "<"
  - about: a*b, mediated effect
    test: multilevel mediation, bootstrap (100,000 samples)
    p: 0.02
  - about: path c', direct effect
    test: multilevel mediation, bootstrap (100,000 samples)
    p: 0.001
    p_relation: "<"
  criterion: The same model and readings as fig3d-path-b. Reproduced when a*b is positive with p < .05
    and path c' is positive with p < .05; partially reproduced when only one of the two holds. Path a
    is reported.
- id: erp-mediators-specificity
  statement: Across all electrodes and 20-ms windows from 0 to 600 ms, only two ERP components mediate the
    effect of prediction error on learning rate, a centroparietal signal at 360 to 560 ms (the P3)
    and a centro-occipital signal at 160 to 200 ms (the P2).
  source: Results, P3 amplitude predicts learning rate, paragraph 6
  quote: "These analyses revealed only two ERP components that were significant mediators of the
    prediction error-learning rate relationship: (i) a 360–560 ms post-outcome centroparietal signal,
    corresponding to the P3 examined in detail above; and (ii) a 160–200 ms post-outcome
    centro-occipital signal, corresponding to the P2."
  criterion: Needs the single-trial EEG at every electrode. The MEDIATION of fig3d-path-b is repeated with
    the mean signal of each electrode in each 20-ms window as mediator (same paragraph). Reproduced
    when significant a*b effects form the two named clusters and no other. The threshold and any
    correction for the many tests are not given, with readings (a) p < .05 uncorrected; (b) p <
    .05 with false discovery rate control.
- id: erp-p2-negative
  statement: Unlike the P3, the P2 is negatively related to both prediction error and learning rate.
  source: Results, P3 amplitude predicts learning rate, paragraph 6
  quote: In contrast to the P3, the P2 component was negatively related to both prediction error and
    learning rate
  depends_on:
  - erp-mediators-specificity
  criterion: Needs the single-trial EEG. In the mediation models of erp-mediators-specificity, over the
    centro-occipital electrodes at 160 to 200 ms, reproduced when path a and path b are both negative
    with p < .05; partially reproduced when one is. The electrodes are those the first claim finds, as
    the paper does not list them.
- id: model-variables-correlations
  statement: Change-point probability correlates strongly with prediction error in every participant (.75
    to .85), while relative uncertainty is mostly uncorrelated with prediction error (-.01 to .15) and
    with change-point probability (-.07 to -.04).
  source: Results, P3 amplitude reflects both change-point probability and relative uncertainty,
    paragraph 1
  quote: the trial-to-trial changes in change-point probability and prediction error were strongly
    correlated in all participants (correlation ranges from .75 to .85, all p 's < .001) ... Relative
    uncertainty did not correlate with prediction error in most participants (correlation ranges from
    -.01 to .15; p > .05 for 20 of the 27 participants) ... the correlation between change-point
    probability and relative uncertainty was negative but non-significant for most participants
    (correlation ranges from -.07 to -.04; p > .05 for 24 of the 27 participants)
  statistics:
  - about: change-point probability with prediction error, each participant
    test: correlation within participant
    p: 0.001
    p_relation: "<"
    n: 27 participants
  expected:
  - quantity: lowest correlation of change-point probability with prediction error
    value: 0.75
    tolerance: 0.075
  - quantity: highest correlation of change-point probability with prediction error
    value: 0.85
    tolerance: 0.085
  criterion: NORMATIVE MODEL with H = .08, then for each of the 27 EEG participants the correlation over
    trials of both sessions. Reproduced when the change-point probability and prediction error
    correlations fall within the reported range widened by 10% of each bound with p < .001 in all 27,
    and most participants (at least 14) have p > .05 for each of the two relative-uncertainty
    correlations; partially reproduced when only the first or only the second part holds. The
    counts (20 and 24 of 27) and the small ranges (-.01 to .15, -.07 to -.04) are reported beside
    ours. Prediction error is absolute, as change-point probability rises with its size. Open are the
    coefficient, with readings (a) Pearson; (b) Spearman, and the START of the model.
- id: fig4b-cpp-p3
  statement: Change-point probability is a positive predictor of P3 amplitude.
  source: Results, P3 amplitude reflects both change-point probability and relative uncertainty,
    paragraph 2; Figure 4A and 4B
  quote: both change-point probability and relative uncertainty were positive predictors of P3 amplitude
    (path a , both p 's < .001
  statistics:
  - test: multilevel mediation, path a, bootstrap (100,000 samples)
    p: 0.001
    p_relation: "<"
  criterion: MEDIATION with change-point probability from the NORMATIVE MODEL (H = .08) as X, 27
    participants. Reproduced when path a is positive with p < .001; partially reproduced when positive
    with p < .05 only. Open and run in each reading are the START of the model and precision or
    equal weights. Shown as a variant is the separate regression of Methods, Statistical analyses,
    paragraph 3, with both model variables together, whose results the paper does not print.
- id: fig4b-ru-p3
  statement: Relative uncertainty is a positive predictor of P3 amplitude.
  source: Results, P3 amplitude reflects both change-point probability and relative uncertainty,
    paragraph 2; Figure 4A and 4B
  quote: That relative uncertainty was also predictive of P3 amplitude suggests that P3 amplitude
    reflects not only the unexpectedness of an outcome, but also the pre-existing uncertainty
  statistics:
  - test: multilevel mediation, path a, bootstrap (100,000 samples)
    p: 0.001
    p_relation: "<"
  criterion: As fig4b-cpp-p3, with relative uncertainty as X. The value for trial t is the one computed
    before outcome t (Methods, Normative model, paragraph 3).
- id: fig4a-p3-mediates-cpp
  statement: P3 amplitude mediates the effect of change-point probability on learning rate.
  source: Results, P3 amplitude reflects both change-point probability and relative uncertainty,
    paragraph 2; Figure 4A
  quote: P3 amplitude formally mediated the effect of both change-point probability and relative
    uncertainty on learning rate (path a * b , p = .003 and .001, respectively)
  statistics:
  - about: a*b, mediated effect of change-point probability
    test: multilevel mediation, bootstrap (100,000 samples)
    p: 0.003
  criterion: The model of fig4b-cpp-p3 with its readings, and TRANSFORM. Reproduced when a*b is positive
    with p < .05. Paths b and c' are reported; Figure 4A marks both as positive with p < .001.
- id: fig4a-p3-mediates-ru
  statement: P3 amplitude mediates the effect of relative uncertainty on learning rate.
  source: Results, P3 amplitude reflects both change-point probability and relative uncertainty,
    paragraph 2; Figure 4A
  quote: P3 amplitude formally mediated the effect of both change-point probability and relative
    uncertainty on learning rate (path a * b , p = .003 and .001, respectively)
  statistics:
  - about: a*b, mediated effect of relative uncertainty
    test: multilevel mediation, bootstrap (100,000 samples)
    p: 0.001
  criterion: The model of fig4b-ru-p3 with its readings, and TRANSFORM. Reproduced when a*b is positive
    with p < .05. Paths b and c' are reported; Figure 4A marks both as positive with p < .001.
- id: atx-no-group-effect-learning-rate
  statement: At the group level atomoxetine has no main effect on learning rate.
  source: Results, atomoxetine section, paragraph 2; Figure 5A
  quote: there were no main effects of treatment on learning rate ( p = .89; Fig 5A )
  statistics:
  - test: multilevel regression, main effect of treatment
    p: 0.89
  criterion: A claim of absence, judged on the treatment coefficient of the REGRESSION of
    fig2a-pe-learning-rate at p < .05. Reproduced when it is not significant. Report the
    coefficient and the mean learning rate per session. The result is that of the
    reading best supported in fig2a-pe-learning-rate; the other readings are variants.
- id: atx-no-group-effect-p3
  statement: At the group level atomoxetine has no main effect on P3 amplitude.
  source: Results, atomoxetine section, paragraph 2; Figure 3A
  quote: there were no main effects of treatment on learning rate ( p = .89; Fig 5A ) or P3 amplitude ( p
    = .82; Fig 3A )
  statistics:
  - test: multilevel regression, main effect of treatment
    p: 0.82
  criterion: A claim of absence, judged on the treatment coefficient of the REGRESSION of fig3b-pe-p3 at p
    < .05. Reproduced when it is not significant. Report the coefficient in microvolts. The other
    readings of that model are variants.
- id: atx-no-interactions
  statement: Treatment does not interact with the other task variables in any of the regressions on
    learning rate and P3 amplitude.
  source: Results, atomoxetine section, paragraph 2
  quote: treatment did not interact with other task variables in any of the above-reported regression
    analyses (all p 's > .38)
  statistics:
  - about: all interactions with treatment
    test: multilevel regression
    p: 0.38
    p_relation: ">"
  criterion: A claim of absence. Every interaction with treatment in the REGRESSIONs of
    fig2a-pe-learning-rate and fig3b-pe-p3, and the two (treatment x change-point probability,
    treatment x relative uncertainty) in the regression of Methods, Statistical analyses, paragraph
    3, tested at p < .05. Reproduced when none is significant, not reproduced when any is. Report every
    coefficient and p. The other readings of those models are variants.
- id: atx-no-effect-hazard-rate
  statement: The fitted hazard rate does not differ between the placebo and atomoxetine sessions (mean .31
    against .33).
  source: Results, atomoxetine section, paragraph 2
  quote: did not differ between the placebo and atomoxetine sessions either (mean estimated hazard rate =
    .31 vs. .33, respectively, t (29) = .64, p = .5)
  statistics:
  - test: t-test, placebo against atomoxetine (df 29, so paired)
    statistic: t(29) = .64
    p: 0.5
    n: 30 participants
  expected:
  - quantity: mean fitted hazard rate, placebo
    value: 0.31
    tolerance: 0.031
  - quantity: mean fitted hazard rate, atomoxetine
    value: 0.33
    tolerance: 0.033
  criterion: The NORMATIVE MODEL is fitted per participant and session with H free, minimising the summed
    squared difference between the participant's and the model's predictions (Methods, Normative
    model, paragraph 4), over both blocks, the model restarting in each. The absence is judged on
    the paired t-test at p < .05. Reproduced when it is not significant and both means are within
    tolerance; partially reproduced when it is not significant but a mean is outside. The START of
    the model is open and run in each reading. The search's start value and bounds are not given; a
    bounded search over 0 to 1 from several start values is the standard choice.
- id: hazard-rate-overestimated
  statement: Participants' fitted hazard rates are higher than the actual proportion of change points (.08),
    so they overestimate how often change points occur.
  source: Results, atomoxetine section, paragraph 2
  quote: the model-estimated hazard rate was higher than the actual proportion of change points, which was
    .08 (see Methods ), suggesting that participants overestimated the frequency at which change points
    occurred
  depends_on:
  - atx-no-effect-hazard-rate
  expected:
  - quantity: proportion of trials with a change point
    value: 0.08
    tolerance: 0.008
  criterion: The paper compares the numbers without a test. Reproduced when the mean fitted hazard rate
    exceeds the actual proportion of change-point trials in both sessions and that proportion is
    within tolerance.
- id: change-point-trial-classes
  statement: Obvious change points make up 6.4% of trials with a mean learning rate of .78, and less
    obvious ones 2% with a mean learning rate of .48, so learning rate is much lower after nonobvious
    than obvious change points.
  source: Results, atomoxetine section, paragraph 3
  quote: the trials on which an obvious change point occurred (change point outcome > 2 SDs from previous
    mean; 6.4% of all trials; mean learning rate = .78), and the trials on which a less obvious change
    point occurred (change point outcome < 2 SDs from previous mean; 2% of all trials; mean learning
    rate = .48). Note that learning rate was much lower following non-obvious than obvious change points
  expected:
  - quantity: obvious change-point trials, share of all trials
    value: 6.4
    tolerance: 0.64
    unit: "%"
  - quantity: nonobvious change-point trials, share of all trials
    value: 2
    tolerance: 0.5
    unit: "%"
  - quantity: mean learning rate, obvious change points
    value: 0.78
    tolerance: 0.078
  - quantity: mean learning rate, nonobvious change points
    value: 0.48
    tolerance: 0.048
  criterion: TRIAL CLASSES of the opening comment, raw learning rates, 30 participants, both sessions. The
    tolerance of the 2% share is half a unit of the digit printed. Reproduced when all four values are
    within tolerance; partially reproduced when the learning rate is lower for nonobvious change
    points but a value is outside. How the mean is taken is open, with readings (a) the mean of
    participant means; (b) all trials pooled. "SD" is the generative SD of the block, and the previous
    mean is the generative mean before the change.
- id: normative-learning-rates-change-points
  statement: The normative model's learning rate averages .87 on obvious and .26 on nonobvious change-point
    trials, so participants learn less than optimally after obvious change points and more than
    optimally after nonobvious ones.
  source: Results, atomoxetine section, paragraph 3
  quote: the average normative learning rates on obvious and nonobvious change-point trials, as computed by
    our model (see Methods ), were .87 and .26, respectively; hence participants used somewhat
    lower-than-optimal learning rates following obvious change points and higher-than-optimal learning
    rates following non-obvious change points
  depends_on:
  - change-point-trial-classes
  expected:
  - quantity: mean normative learning rate, obvious change points
    value: 0.87
    tolerance: 0.087
  - quantity: mean normative learning rate, nonobvious change points
    value: 0.26
    tolerance: 0.026
  criterion: The learning rate of the NORMATIVE MODEL with H = .08, averaged over the TRIAL CLASSES.
    Reproduced when both values are within tolerance and the participants' means lie below the model's
    for obvious and above it for nonobvious change points; partially reproduced when the two directions
    hold but a value is outside. The START of the model is open and run in each reading.
- id: fig5b-baseline-dependent-learning-rate
  statement: Across participants the atomoxetine effect on learning rate correlates negatively with the
    placebo-session learning rate, more strongly on nonobvious (R = -.66) and obvious (R = -.68)
    change-point trials than on trials with no change point (R = -.36).
  source: Results, atomoxetine section, paragraph 3; Figure 5B (R and p printed on the panels)
  quote: there were negative across-subject correlations between the atomoxetine effect on learning rate
    and learning rate in the placebo session ( Fig 5B ) ... this negative correlation was stronger on
    (obvious and non-obvious) change-point trials than on trials on which no change point occurred
  statistics:
  - about: trials with no change point
    test: across-subject correlation
    statistic: R = -.36
    p: 0.05
    n: 30 participants
  - about: nonobvious change points
    test: across-subject correlation
    statistic: R = -.66
    p: 0.001
    p_relation: "<"
    n: 30 participants
  - about: obvious change points
    test: across-subject correlation
    statistic: R = -.68
    p: 0.001
    p_relation: "<"
    n: 30 participants
  expected:
  - quantity: correlation, trials with no change point
    value: -0.36
    tolerance: 0.036
  - quantity: correlation, nonobvious change points
    value: -0.66
    tolerance: 0.066
  - quantity: correlation, obvious change points
    value: -0.68
    tolerance: 0.068
  criterion: For each participant the mean raw learning rate per session in each of the TRIAL CLASSES; the
    Pearson correlation of the placebo mean with the atomoxetine minus placebo difference (Results,
    same paragraph). Pearson is read from the straight-line fits of Figure 5B. Reproduced when the three
    values are within tolerance and both change-point correlations are stronger than the third;
    partially reproduced when all three are negative with that order but a value is outside. The
    paper does not test the difference between correlations.
- id: atx-hazard-rate-not-baseline-dependent
  statement: The atomoxetine effect on the fitted hazard rate does not depend significantly on the
    placebo-session hazard rate.
  source: Results, atomoxetine section, paragraph 3
  quote: There was no significant baseline-dependent atomoxetine effect on the hazard rate parameter
    (correlation = -0.23, p = .22)
  statistics:
  - test: across-subject correlation
    statistic: R = -0.23
    p: 0.22
  depends_on:
  - atx-no-effect-hazard-rate
  criterion: A claim of absence. The correlation of fig5b-baseline-dependent-learning-rate, computed on the
    hazard rates of atx-no-effect-hazard-rate, 30 participants. Reproduced when p > .05. Report R beside
    the paper's -0.23. The reading of the model's START is the one adopted for
    atx-no-effect-hazard-rate; the other is a variant.
- id: fig5c-beyond-regression-to-mean
  statement: The baseline-dependent atomoxetine effect on learning rate is stronger than regression to the
    mean predicts on change-point trials (proportion of permutations below the observed correlation .04
    nonobvious, .07 obvious) but not on trials with no change point (.42).
  source: Results, atomoxetine section, paragraph 4; Figure 5C
  quote: stronger than expected based on regression to the mean for the change-point trials (proportion of
    permutations below observed correlation = 0.04 and 0.07 for the nonobvious and obvious change-point
    trials, respectively) but not for the trials on which no change point occurred (proportion of
    permutations below observed correlation = 0.42
  statistics:
  - about: nonobvious change points
    test: permutation of session labels within participant, 100,000 permutations
    p: 0.04
  - about: obvious change points
    test: permutation of session labels within participant, 100,000 permutations
    p: 0.07
  - about: trials with no change point
    test: permutation of session labels within participant, 100,000 permutations
    p: 0.42
  depends_on:
  - fig5b-baseline-dependent-learning-rate
  expected:
  - quantity: proportion of permutations below observed, nonobvious change points
    value: 0.04
    tolerance: 0.01
  - quantity: proportion of permutations below observed, obvious change points
    value: 0.07
    tolerance: 0.01
  - quantity: proportion of permutations below observed, no change point
    value: 0.42
    tolerance: 0.042
  criterion: For 100,000 permutations the placebo and atomoxetine labels of each participant's two sessions
    are assigned at random and the correlation of fig5b-baseline-dependent-learning-rate is recomputed
    (Results, same paragraph). The tolerance of the two small proportions is one unit of the last
    digit printed, as 10% would be finer than the rounding. The paper states no threshold, and calls .07
    stronger than expected. Reproduced when the three proportions are within tolerance; partially
    reproduced when both change-point proportions are below .10 and the third is above .10. The .10 is
    this file's reading of the paper's use of .07, and is marked as an assumption.
- id: pitman-variance-learning-rate
  statement: The across-subject variance of learning rate is higher in the placebo than in the atomoxetine
    session for obvious (0.015 against 0.009) and nonobvious (0.029 against 0.019) change-point trials,
    and does not differ for trials with no change point (0.021 against 0.020).
  source: Results, atomoxetine section, paragraph 4
  quote: The across-subject variance in learning rate was indeed higher in the placebo than the atomoxetine
    session for the obvious change-point trials (0.015 vs. 0.009, t = 3.3, p = .002) as well as the
    nonobvious change-point trials (0.029 vs. 0.019, t = 2.6, p = .01), but did not differ between
    sessions for the trials on which no change point occurred (0.021 vs. 0.020; t = .37, p = .72)
  statistics:
  - about: obvious change points
    test: Pitman's test of equality of variance in paired samples
    statistic: t = 3.3
    p: 0.002
  - about: nonobvious change points
    test: Pitman's test of equality of variance in paired samples
    statistic: t = 2.6
    p: 0.01
  - about: trials with no change point
    test: Pitman's test of equality of variance in paired samples
    statistic: t = .37
    p: 0.72
  expected:
  - quantity: variance, obvious change points, placebo
    value: 0.015
    tolerance: 0.0015
  - quantity: variance, obvious change points, atomoxetine
    value: 0.009
    tolerance: 0.0009
  - quantity: variance, nonobvious change points, placebo
    value: 0.029
    tolerance: 0.0029
  - quantity: variance, nonobvious change points, atomoxetine
    value: 0.019
    tolerance: 0.0019
  - quantity: variance, no change point, placebo
    value: 0.021
    tolerance: 0.0021
  - quantity: variance, no change point, atomoxetine
    value: 0.020
    tolerance: 0.002
  criterion: Variance over 30 participants of the per-session means of
    fig5b-baseline-dependent-learning-rate. Pitman's test is a t-test, with n - 2 degrees of freedom,
    of the correlation between the sum and the difference of the paired values. Reproduced when the
    six variances are within tolerance, the test has p < .05 with placebo higher for both change-point
    classes, and p > .05 for the third; partially reproduced when the variances agree but a test
    does not. The t values are to be compared with those printed. For obvious change points, the
    printed variances and the R of Figure 5B (-.68) imply a t of about 1.6 (about 2.1 if the
    variances are at the edges of their rounding), against the printed 3.3, so the
    paper may have used another form of the test, which it does not describe.
- id: baseline-effect-controlling-subjective-state
  statement: The negative correlations between placebo-session learning rate and the atomoxetine effect on
    it remain, slightly stronger, when alertness, calmness and contentment are controlled for.
  source: Results, atomoxetine section, paragraph 5
  quote: Controlling for subjective state in fact led to a small increase in the strength of the negative
    correlations between the atomoxetine effect on learning rate and learning rate in the placebo
    session ( R = -.56, p = .02; R = -.76, p < .001; and R = -.72, p = .001, for the no change-point,
    nonobvious change-point and obvious change-point trials, respectively)
  statistics:
  - about: trials with no change point
    test: partial correlation
    statistic: R = -.56
    p: 0.02
  - about: nonobvious change points
    test: partial correlation
    statistic: R = -.76
    p: 0.001
    p_relation: "<"
  - about: obvious change points
    test: partial correlation
    statistic: R = -.72
    p: 0.001
  depends_on:
  - fig5b-baseline-dependent-learning-rate
  expected:
  - quantity: partial correlation, trials with no change point
    value: -0.56
    tolerance: 0.056
  - quantity: partial correlation, nonobvious change points
    value: -0.76
    tolerance: 0.076
  - quantity: partial correlation, obvious change points
    value: -0.72
    tolerance: 0.072
  criterion: Needs the subjective-state ratings. The correlation of
    fig5b-baseline-dependent-learning-rate, partialling out six covariates, the three ratings in the
    placebo session and the atomoxetine effect on each (Results, same paragraph). Reproduced when the
    three values are within tolerance; partially reproduced when all are negative with p < .05 but a
    value is outside. Ratings exist for 25 participants, and the paper does not say how many of them
    are among the 30 analysed; use all who have both. "Small increase" is against the R values of
    Figure 5B.
- id: subjective-state-no-drug-effect
  statement: Ratings of alertness, calmness and contentment do not differ between the placebo and
    atomoxetine sessions.
  source: Methods, General procedure
  quote: Ratings of alertness, calmness or contentment did not differ between the placebo and atomoxetine
    session ( t (48) = 1.0, p = .31, t (48) = 0.74, p = .46 and t (48) = 1.1, p = .26, respectively)
  statistics:
  - about: alertness
    test: t-test
    statistic: t(48) = 1.0
    p: 0.31
    n: 25 participants
  - about: calmness
    test: t-test
    statistic: t(48) = 0.74
    p: 0.46
    n: 25 participants
  - about: contentment
    test: t-test
    statistic: t(48) = 1.1
    p: 0.26
    n: 25 participants
  criterion: Needs the subjective-state ratings. A claim of absence, judged on the paper's test. With 25
    participants, 48 degrees of freedom is a two-sample t-test on paired data. Reproduced when none of
    the three has p < .05, not reproduced when any does. A paired t-test is shown as a variant.
- id: p3-baseline-correlation
  statement: Across participants the atomoxetine effect on P3 amplitude correlates negatively with
    placebo-session P3 amplitude in all three trial classes.
  source: Results, atomoxetine section, paragraph 6
  quote: "There were negative across-subject correlations between P3 amplitude in the placebo session and
    the atomoxetine effect on P3 amplitude ( R = -.46, p = .02; R = -.54, p = .003: and R = -.57, p =
    .002 for the no change-point, nonobvious change-point and obvious change-point trials, respectively)"
  statistics:
  - about: trials with no change point
    test: across-subject correlation
    statistic: R = -.46
    p: 0.02
  - about: nonobvious change points
    test: across-subject correlation
    statistic: R = -.54
    p: 0.003
  - about: obvious change points
    test: across-subject correlation
    statistic: R = -.57
    p: 0.002
  expected:
  - quantity: correlation, trials with no change point
    value: -0.46
    tolerance: 0.046
  - quantity: correlation, nonobvious change points
    value: -0.54
    tolerance: 0.054
  - quantity: correlation, obvious change points
    value: -0.57
    tolerance: 0.057
  criterion: As fig5b-baseline-dependent-learning-rate, on the mean single-trial P3 amplitude (not
    z-scored, since z-scoring per participant is described for the plots only) of 27 participants.
    Reproduced when the three values are within tolerance; partially reproduced when all are negative
    with p < .05 but a value is outside. Whether PE = 0 trials are kept is open, with readings (a)
    kept, as in the P3 regression; (b) left out.
- id: p3-baseline-is-regression-to-mean
  statement: The negative correlations for P3 amplitude do not differ from those regression to the mean
    predicts (proportion of permutations below observed .52, .60 and .37).
  source: Results, atomoxetine section, paragraph 6
  quote: permutation analyses showed that these correlations did not differ from those predicted by
    regression to the mean (proportion of permutations below observed correlations were 0.52, 0.60 and
    0.37 for the no change-point, nonobvious change-point and obvious change-point trials, respectively)
  statistics:
  - about: trials with no change point
    test: permutation of session labels within participant
    p: 0.52
  - about: nonobvious change points
    test: permutation of session labels within participant
    p: 0.6
  - about: obvious change points
    test: permutation of session labels within participant
    p: 0.37
  depends_on:
  - p3-baseline-correlation
  expected:
  - quantity: proportion of permutations below observed, no change point
    value: 0.52
    tolerance: 0.052
  - quantity: proportion of permutations below observed, nonobvious change points
    value: 0.60
    tolerance: 0.06
  - quantity: proportion of permutations below observed, obvious change points
    value: 0.37
    tolerance: 0.037
  criterion: A claim of absence, judged on the permutation test of fig5c-beyond-regression-to-mean applied
    to the values of p3-baseline-correlation. The paper states no threshold; .10 is used, as in
    fig5c-beyond-regression-to-mean, and is an assumption. Reproduced when all three proportions are
    above .10 and within tolerance; partially reproduced when all are above .10 but a value is outside;
    not reproduced when any is below .10.
- id: p3-variance-no-difference
  statement: The across-subject variance of P3 amplitude does not differ between the two sessions.
  source: Results, atomoxetine section, paragraph 6
  quote: the across-subject variance in P3 amplitude did not differ between the two sessions ( t 's < .5
    for the change-point, nonobvious change-point and obvious change-point trials)
  depends_on:
  - p3-baseline-correlation
  criterion: A claim of absence. Pitman's test, as in pitman-variance-learning-rate, on the values of
    p3-baseline-correlation. The paper prints only t < .5 and no p. Reproduced when no trial class has p
    < .05, not reproduced when any does. Report the variances and t. The sentence lists "change-point,
    nonobvious change-point and obvious change-point"; the first is read as the no-change-point trials,
    by the three classes used elsewhere in the paragraph, with all change-point trials as a variant.
- id: no-between-subject-lr-p3-correlation
  statement: Across participants, learning rate and P3 amplitude are not correlated in either session.
  source: Results, atomoxetine section, paragraph 6
  quote: the absence of significant across-subject correlations between learning rate and P3 amplitude in
    either session ( p 's > .3)
  statistics:
  - about: placebo and atomoxetine sessions, each
    test: across-subject correlation
    p: 0.3
    p_relation: ">"
  criterion: A claim of absence. Per session, the correlation over 27 participants of the mean raw learning
    rate with the mean P3 amplitude, at p < .05. Pearson, as in fig5b-baseline-dependent-learning-rate.
    Reproduced when neither is significant, not reproduced when either is. Report both R. All
    trials with a defined learning rate are used, as the sentence names no trial class; the three
    TRIAL CLASSES taken separately are shown as a variant.
E
python tools/claims_check.py claims/jepma-2016.yaml paper/10.1371-journal.pcbi.1005171.txt
grep -nE '—|\brather\b' claims/jepma-2016.yaml; python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/jepma-2016.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')],len(ids),sum(len(x.get('statistics',[])) for x in c),[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. The only "rather" left is inside a quote from the paper, so I'll trim the quote before it and rerun the check.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/jepma-2016.yaml';s=open(p).read()
a=""" implying a partial rather than a
    full mediation."""
assert s.count(a)==1
open(p,'w').write(s.replace(a," implying a partial"))
E
python tools/claims_check.py claims/jepma-2016.yaml paper/10.1371-journal.pcbi.1005171.txt; grep -nE '—|\brather\b' claims/jepma-2016.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/jepma-2016.yaml` with 35 claims, and the checker reports 0 problems. I didn't open the dataset's files or commit anything.

**Text read**
- **Paper:** the open-access full text from Europe PMC (PMC5085041), including the Methods and figure legends. The article XML at PLOS lists no supplement and the text cites none.
- **Figures:** no PDF was supplied, so I read the published images of Figures 2 to 5 at journals.plos.org. The R and p values of Figure 5B appear only there.
- **Code:** the paper links no analysis code of its own, only the Multilevel Mediation toolbox. I read that toolbox and its CanlabCore dependency at current commits, which are recorded in the file. The paper gives neither a version nor the options used.

**Counts**

| | Claims |
|---|---|
| With a quote | 35 |
| With statistics (42 entries) | 25 |
| With a criterion | 35 |
| With expected values | 11 |

**Details the paper leaves open, with the readings named**
- **Learning-rate transform:** the Methods call it a logit but print ln(1/(1 - LR)). The readings are the printed formula or the standard logit. Trials where it is infinite are either left out or set to the participant's most extreme finite value.
- **Second-level weighting:** equal or precision weights.
- **Regression coding:** centred or 0/1 condition codes, with or without the three-way interaction.
- **Normative model start:** the first belief is the participant's first prediction or 150.
- **Averaging of learning rates:** the mean of participant means or all trials pooled.
- **Single-claim choices:** these cover the electrode-wise mediation threshold, Pearson or Spearman for the model variables, z-scoring in Figure 3C, the lower range for P3 saturation, zero-error trials in the P3 baseline correlations, and trials near a second change point.
- **Permutation test threshold:** the paper gives none but calls .07 "stronger than expected". I used .10 for partial outcomes and for the P3 absence claim, marked as an assumption.

**Missing or inconsistent in the paper**
- **Pitman's test:** for obvious change points, the printed variances and R imply a t of about 1.6 (about 2.1 at the edges of rounding), not the printed 3.3. The paper doesn't describe its form of the test, and the criterion says so.
- **Subjective state:** ratings exist for 25 participants, but the paper doesn't say how many are among the 30 analysed. The reported t(48) is a two-sample test on paired data.
- **P3 variance:** only "t < .5" is printed, with no p, so that claim has no statistics entry.

**Data some claims need:** three claims need the full EEG (`fig3a-p3-centroparietal`, `erp-mediators-specificity`, `erp-p2-negative`). Two need the subjective-state ratings (`baseline-effect-controlling-subjective-state`, `subjective-state-no-drug-effect`). The archive's description mentions neither.

## End of run

23 turns, 4 minutes, $1.74 at API prices, result: success.
