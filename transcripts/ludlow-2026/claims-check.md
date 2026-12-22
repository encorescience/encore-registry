# ludlow-2026 · claims-check · run 48153359147

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i ludlow; cat claims/ludlow-2026.yaml; grep -n "Reader" -A60 docs/protocol.md | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/; cat -n claims/ludlow-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/ludlow-2026.yaml"
}
```

```
1	# Claims for Ludlow, Dhawan, Whitehead, Teoh, Ehrhardt, Cowan, Dickerson & Cohen (2026), "A
2	# multi-muscular, redundant strategy for free-flight roll stability", eLife, doi:10.7554/elife.112125,
3	# tested on DANDI:001851.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The eLife reviewed preprint, version 1 (eLife API, HTML flattened), in
8	# paper/10.7554-elife.112125.txt: eLife assessment and public reviews, main text, Methods and
9	# Materials, the legends of Figures 1 to 6 and of every figure supplement (Figure 1 supplements 1
10	# and 2, Figure 2 supplement 1, Figure 3 supplements 1 and 2, Figure 4 supplements 1 to 4), Data
11	# availability. There is no separate supplementary text. No PDF was supplied, so no figure could be
12	# read. What the extraction lost: the contents of Table 1 (fly stocks) and Table 2 (simulation
13	# constants), every equation (the PI controller, the quasi-steady force, lift and drag coefficients
14	# and torque), and all values printed only in figures (p-values, medians, the order of groups in
15	# Figures 1N-Q, 2J-K and their supplements). The text states no p-value. No claim here needs a
16	# number the text lacks except where noted; the quasi-steady claims take their constants from the
17	# code (below) because Table 2 was not read. The legends name the tests (Kruskal-Wallis with
18	# Bonferroni correction for Figures 1N-Q, 2J-K and their supplements) but the text gives no p-value
19	# or interval, so no claim carries a statistics entry; the tests are named in the criteria.
20	#
[... 408 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/ludlow-2026.yaml paper/10.7554-elife.112125.txt; wc -l paper/10.7554-elife.112125.txt; grep -n "^## \|^### \|Reader" docs/protocol.md | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 155
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent**

Now the paper.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.112125.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.112125.txt",
 "offset": 700,
 "limit": 290
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && timeout 120 git clone -q https://github.com/itaicohengroup/Fly-Hull-Reconstruction fhr 2>&1 | tail -2; cd fhr 2>/dev/null && git log -1 --format='%h %ad' && ls
```

```
a201b11 Mon Aug 12 16:42:54 2024 -0400
3D viz
LICENSE.txt
README.md
aerodynamics
calc kinematics
camera calibration
cine file handling
controller fitting
core functions
hull_reconstruction_demo.gif
large pert
manual correction
params
path_setup.m
plotting
post processing
simulation
temp_sam_analysis.m
util
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fhr; ls "controller fitting" aerodynamics; grep -n "linspace\|4.6\|0.7\|0.006\|pulse\|10\b\|50" "controller fitting/setControllerFitParams.m" | head -40; grep -n "=" aerodynamics/defineQuasiSteadyParams.m | head -40
```

```
aerodynamics:
calcQuasiSteady.m
calcQuasiSteadyTerms.m
calcWingRotVel.m
calcWingTipVelocity.m
checkQuasiSteady.m
defineQuasiSteadyParams.m
getForceCoeffs.m
getWingVecsFromAng.m
interpAngleNans.m
predictForceAndTorque.m
quasiSteadyForceAll.m
quasiSteadyTorque.m
testSyntheticData.m
wedge.m

controller fitting:
alignFlipTimes.m
calcSteadyPhiFront.m
fitControllerGains.m
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fhr; sed -n 1,110p "controller fitting/setControllerFitParams.m"; grep -n "linspace\|4.6\|0.0046\|min(\|islocalmin\|findpeaks" "controller fitting"/*.m | head; grep -n "1.8\|3.4\|0.4\|0.7\|r_hinge\|45\|0.219\|hinge" aerodynamics/defineQuasiSteadyParams.m aerodynamics/getForceCoeffs.m aerodynamics/quasiSteadyTorque.m | head -30
```

```
% -------------------------------------------------------------------------
% function to load default parameters for controller fitting
% -------------------------------------------------------------------------
function fit_params = setControllerFitParams(pulseTiming)
% -----------------------------
%% magnetic pulse duration
% note that this can be modified as an input, in case folks change this
if ~exist('pulseTiming','var') || isempty(pulseTiming)
    pulseTiming = [0.0, 0.007] ; % in seconds
end
% -----------------------------
%% delta t spacing
deltaT_min = 0.002 ; % in seconds
deltaT_max = 0.013 ;
deltaT_N = 100 ;

% for yaw, delay time is much longer
deltaT_minYaw = 0.002 ;
deltaT_NYaw = 200 ;
deltaT_maxYaw = 0.020 ;  % for yaw, delay time is much longer
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/fhr; grep -n "C_L\|C_D\|cos\|sin" aerodynamics/getForceCoeffs.m | head; grep -n "0\.7\|span" aerodynamics/quasiSteadyTorque.m | head; grep -rn "45\|beta_sp\|strokePlane" aerodynamics/defineQuasiSteadyParams.m | head -5; grep -n "abs\|diff" "controller fitting/getControllerKinData.m" | head
```

```
6:function [C_L, C_D] = getForceCoeffs(alpha, params)
10:    C_L_max = params.C_L_max ;
11:    C_D_0 = params.C_D_0 ;
12:    C_D_max = params.C_D_max ;
15:    C_L_max = 1.8 ;
16:    C_D_0 = 0.4 ;
17:    C_D_max = 3.4 ;
21:C_L = C_L_max.*sin(2*alpha) ; % lift coeff
22:C_D = ((C_D_max + C_D_0)/2)*(1 - cos(2*alpha)) ; % drag coeff
25:span = params.span ; 
33:spanHat = qs_force_struct.spanHat ; % span direction
35:N_frames = size(spanHat, 1) ; 
40:CoP = (0.7*span).*spanHat ; % 70 percent along span of wing, as per Dickinson
70:   norm_factor = g*body_mass*span ;
94:MOI_roll = .1145e-12 ; %N*m*s^2
109:Ixx_strokePlane = (0.64*body_mass*g*span)/f_steady^2 ; % N*m*s^2
110:Iyy_strokePlane = (1.07*body_mass*g*span)/f_steady^2 ; % N*m*s^2
111:Izz_strokePlane = (0.57*body_mass*g*span)/f_steady^2 ; % N*m*s^2
240:qs_params.Ixx_sp        = Ixx_strokePlane ; 
175:        phiR_amp = abs(diff(rmat(:,2))) ;
[... 10 more lines not kept]
```

**Agent**

Code descriptions in the opening comment check out against commit a201b11. Now checking the schema for range-type expected values before editing.

**Agent calls Bash**

```bash
cd  grep -n "tolerance\|lower\|upper\|range\|checks\|ready" tools/claims_check.py | head -40; ls schemas 2>/dev/null
```

```
5:Validates the file against schemas/claims.schema.json, checks every quote word for word
38:    return re.sub(r"\s+", " ", s).strip().lower()
75:    return {f.lower() for f in out}
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/claims.schema.json'));d=s.get('\$defs',s.get('definitions',{}))
print(json.dumps(s['properties'].get('checks'),indent=0)[:1500]);
import re
for k,v in d.items():
  if 'expect' in k.lower() or 'check' in k.lower(): print(k, json.dumps(v)[:1500])
"
```

```
{
"description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"date",
"kind",
"ready"
],
"properties": {
"date": {
"type": "string",
"format": "date"
},
"kind": {
"enum": [
"agent",
"person"
[... 22 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ludlow-2026.yaml",
 "old_string": "#   30, 31 and 12 over six groups, Figure 1 supplement 2 N = 50, 20, 30, 31, 9 and 30; the order of\n#   the groups is in the figure only, not read.",
 "new_string": "#   30, 31 and 12 over six groups, Figure 1 supplement 2 N = 50, 20, 30, 31, 9 and 30; the order of\n#   the groups is in the figure only, not read. None of the six Figure 1N counts is 17, so the\n#   control group of Figures 1N-Q is not the 17 movies of Figure 1I; the text does not say how the\n#   two sets of control movies differ.\n# - Figure 2J lists one control (N = 195, the CsChrimson control of panel A) for all six groups,\n#   b3 inhibition included, while panel G compares b3 inhibition with the GtACR1 control (N = 557)."
}
```

```
The file claims/ludlow-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ludlow-2026.yaml",
 "old_string": "#   5 x 10^-10 N m (the legends' contour spacing), or (ii) below a quarter of the largest contrast\n#   in the same analysis. The corrective",
 "new_string": "#   5 x 10^-10 N m (the legends' contour spacing), or (ii) below a quarter of the largest contrast\n#   in the same analysis. Reading (ii) and its quarter are not from the paper; an outcome that\n#   rests on (ii) alone rests on an assumption. The corrective"
}
```

```
The file claims/ludlow-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ludlow-2026.yaml",
 "old_string": "    peak corrective wingbeats and upper and lower wings as the Methods define them (Mechanical\n    perturbation experiments, paragraph 4); stroke amplitude by O1. The test is not named (open).\n    Readings (a) a two-sided Wilcoxon signed-rank test of the per-movie change, p < 0.05; (b) a\n    bootstrapped 95% confidence interval of the mean change (as the legend's shading) that\n    excludes zero.",
 "new_string": "    peak corrective wingbeats as the Methods define them (Mechanical perturbation experiments,\n    paragraph 4), upper and lower wings as the Results define them (paragraph 2); stroke amplitude\n    by O1. The test is not named (open). Readings (a) a two-sided Wilcoxon signed-rank test of the\n    per-movie change, p < 0.05; (b) a bootstrapped confidence interval of the mean change (as the\n    legend's shading; the legend gives no level, 95% is a standard choice) that excludes zero."
}
```

```
The file claims/ludlow-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now fig1n (control set), fig2abc (body-angle test and time window), fig2ghi, fig2s1.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ludlow-2026.yaml",
 "old_string": "    outcome rests on the reading and both are shown. Medians per group are reported. If the b1",
 "new_string": "    outcome rests on the reading and both are shown. The control movies are open (opening\n    comment, Figure 1N counts): (a) every SS01062 > UAS-GtACR1 roll perturbation movie that\n    meets the Methods' selection, (b) the 17 movies of Figure 1I; both are run. Medians per group\n    are reported. If the b1"
}
```

```
The file claims/ludlow-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ludlow-2026.yaml",
 "old_string": "    test with Bonferroni correction (O3, either reading, alpha 0.05). Body angles per movie as the\n    change from t = 0 to t = 50 ms (end of the light pulse; the paper plots averages and names no\n    time point, so (a) t = 50 ms and (b) the mean over 25 to 50 ms are both run), tested against\n    control by a two-sided Mann-Whitney test, which the paper does not name for body angles.\n    Reproduced when stroke amplitude and peak wing pitch decrease significantly against control,\n    body pitch falls significantly against control, and the mean roll and yaw changes are each\n    smaller in magnitude than the mean pitch change. Partially reproduced when the stroke amplitude\n    result holds and one other part fails.",
 "new_string": "    test with Bonferroni correction (O3, either reading, alpha 0.05). Body angles per movie: the\n    paper plots averages with bootstrapped confidence intervals (Figure 2A) and names no time\n    point, so (a) the change from LED onset to t = 45 ms (the last time every selected movie is in\n    view, Methods, Flight data selection) and (b) the mean over the stim period minus the mean\n    over the pre-stim period (Methods, Free-flight optogenetic experiments) are both run. They\n    are tested against control by the same Kruskal-Wallis test, as the Figure 2 legend says all\n    its statistics are. Reproduced when stroke amplitude and peak wing pitch decrease\n    significantly against control, the mean change in wing pitch amplitude is negative, body pitch\n    falls significantly against control, and the mean roll and yaw changes are each smaller in\n    magnitude than the mean pitch change. Partially reproduced when the stroke amplitude result\n    holds and one other part fails."
}
```

```
The file claims/ludlow-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ludlow-2026.yaml",
 "old_string": "  criterion: As fig2abc-i1-activation, b3 inhibition against the GtACR1 control. Reproduced when\n    stroke amplitude increases significantly against control, body pitch rises against control\n    (Mann-Whitney, p < 0.05), and the median",
 "new_string": "  criterion: As fig2abc-i1-activation, for b3 inhibition. The control is open (opening comment,\n    Figure 2J); readings (a) the GtACR1 control of panel G (N = 557), (b) the one control of panel\n    J (N = 195, CsChrimson). Reproduced when stroke amplitude increases significantly against\n    control, body pitch rises significantly against control (test as in fig2abc-i1-activation),\n    and the median"
}
```

```
The file claims/ludlow-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ludlow-2026.yaml",
 "old_string": "    (alpha 0.05) for change in stroke amplitude and in peak wing pitch (O1, O2, O4), O3 readings\n    as in fig1n-upper-stroke-unchanged-by-inhibition. The control is open, as the supplement's\n    legend lists one control of N = 345 for all three groups while panel G names the CsChrimson\n    control (N = 195) for b3 activation; readings (a) each group against its own effector's\n    control, (b) all three against the GtACR1 control. Body angle changes as in\n    fig2abc-i1-activation, tested against control by Mann-Whitney at 0.05 / 3. Reproduced when no\n    wing measure differs under the readings; not reproduced when one does under all of them;\n    otherwise the outcome rests on the reading. Effect sizes are reported.",
 "new_string": "    (alpha 0.05) for change in stroke amplitude and in peak wing pitch (O1, O2, O4), O3 readings\n    as in fig1n-upper-stroke-unchanged-by-inhibition. The supplement's legend names no test; the\n    test is the one the Figure 2 legend names for the same measures. The control is open, as the\n    supplement's legend lists one control of N = 345 for all three groups while panel G names the\n    CsChrimson control (N = 195) for b3 activation; readings (a) each group against its own\n    effector's control, (b) all three against the GtACR1 control. Body angle changes as in\n    fig2abc-i1-activation, by the same test. Reproduced when no wing or body pitch measure differs\n    under the readings; not reproduced when one does under all of them; otherwise the outcome\n    rests on the reading. Effect sizes are reported."
}
```

```
The file claims/ludlow-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ludlow-2026.yaml",
 "old_string": "  source: Results, Quasi-steady aerodynamic analysis of roll torque generation, paragraph 2; Figure\n    3F and Figure 3 supplement 1\n  quote: These calculations",
 "new_string": "  source: Results, Quasi-steady aerodynamic analysis of roll torque generation, paragraph 2; Figure\n    3D-F, Figure 3 supplement 1 and Figure 3 supplement 2A-C\n  quote: These calculations"
}
```

```
The file claims/ludlow-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ludlow-2026.yaml",
 "old_string": "    value: 3\n    tolerance: 1.4\n    unit: ratio",
 "new_string": "    value: 3.1\n    tolerance: 1.3\n    unit: ratio"
}
```

```
The file claims/ludlow-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ludlow-2026.yaml",
 "old_string": "  source: Results, Connectome evidence for redundancy in roll control, paragraphs 1 and 2; Figure 5D",
 "new_string": "  source: Results, Connectome evidence for redundancy in roll control, paragraph 1; Figure 5D"
}
```

```
The file claims/ludlow-2026.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now the checks entry.

**Agent calls Bash**

```bash
cd  cat >> claims/ludlow-2026.yaml <<'EOF'
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig1ij-stroke-amplitude-asymmetry, criterion. The upper and lower wings are defined in the Results (paragraph 2), not in the Methods paragraph cited; the confidence level of reading (b) is not in the legend, so 95% is now named as a standard choice.
  - fig1n-upper-stroke-unchanged-by-inhibition, criterion and opening comment. None of the Figure 1N group counts (30, 50, 20, 30, 31, 12) is the 17 control movies of Figure 1I, so which control movies enter the test is open; both readings are named.
  - fig2abc-i1-activation, criterion. The body-angle test was a Mann-Whitney test the paper does not use; replaced by the Kruskal-Wallis test the Figure 2 legend names for all its statistics. The time point t = 50 ms lies past the 45 ms the Methods guarantee each movie is in view, and the 25 to 50 ms window was not from the paper; the readings are now onset to 45 ms and the Methods' stim period minus pre-stim period.
  - fig2abc-i1-activation, criterion. The statement includes a decrease in wing pitch amplitude, which the criterion did not test; a negative mean change is now required.
  - fig2ghi-b3-inhibition, criterion and opening comment. Figure 2J lists only the CsChrimson control (N = 195) beside b3 inhibition while panel G uses the GtACR1 control (N = 557); the control is now open with both readings. The Mann-Whitney test for body pitch is replaced as in fig2abc-i1-activation.
  - fig2s1-no-effect-other-manipulations, criterion. The supplement's legend names no test; this is now said, and the test is taken from the Figure 2 legend. The Mann-Whitney body-angle test at 0.05 / 3 was not from the paper; body angles now use the same test and body pitch enters the outcome, as the statement includes body motion.
  - fig3f-upper-wing-pitch-drives-roll-torque, source. The criterion compares with Figure 3D-E and Figure 3 supplement 2A-C, which the source did not cite.
  - fig4kp-stroke-increase-torques, expected. Value 3 with tolerance 1.4 gave 1.6 to 4.4, not the 1.8 to 4.4 the criterion states (2 to 4 widened by 10% of each bound); now value 3.1, tolerance 1.3.
  - fig5d-midline-pathways-cluster, source. The connectome section is one paragraph in the text; there is no paragraph 2.
  - O6, opening comment. Reading (ii), a quarter of the largest contrast, is not from the paper; it is now marked as such, and an outcome resting on it alone rests on an assumption.
  - Checked, no change. Opening comment's account of the code (controller fit window, delay grid and selection, initial gains, quasi-steady constants, wing area variant) matches commit a201b11 of the linked repository.
  - Open. fig4kp-stroke-increase-torques takes the ratio as the median over six pairs; the paper says only about 2 to 4 times smaller and fixes neither the torque nor the aggregation.
  - Open. fig1lm-wing-pitch-changes reads generally conserved as a decrease in more than half of the movies; the paper gives no number.
  - Open. Table 2 and every equation are lost from the text and no PDF was supplied, so the quasi-steady constants rest on the code's defaults; whether these equal Table 2 cannot be checked.
  - Open. The b1 and b2 data (Whitehead et al. 2022) have no archive named in the paper; claims that use them are capped at partial reproduction if the dandiset lacks them.
EOF
python tools/claims_check.py claims/ludlow-2026.yaml paper/10.7554-elife.112125.txt; grep -n " — \|rather" claims/ludlow-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ludlow-2026.yaml",
 "old_string": "    comment, Figure 1N counts): (a) every",
 "new_string": "    comment, Figure 1N counts), readings (a) every"
}
```

```
The file claims/ludlow-2026.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  grep -n "[^ ]: " claims/ludlow-2026.yaml | grep -v "^[0-9]*:#" | grep -vE "^[0-9]+: *-? *[a-z_]+: " ; python tools/claims_check.py claims/ludlow-2026.yaml paper/10.7554-elife.112125.txt; grep -n " — \|rather" claims/ludlow-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ludlow-2026.yaml",
 "old_string": "Body angles per movie: the\n    paper plots",
 "new_string": "Body angles per movie. The\n    paper plots"
}
```

```
The file claims/ludlow-2026.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/ludlow-2026.yaml paper/10.7554-elife.112125.txt; grep -n " — \|rather" claims/ludlow-2026.yaml; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

I checked and corrected the claims file. The checker's result line, run after my edits: `claims/ludlow-2026.yaml: 20 claims, 20 quotes, 0 statistical values, 0 problems`. Every quote matches the text word for word. The paper prints no p-values in its text, so the file has no statistics entries. I compared the code details in the opening comment against the linked repository at commit a201b11 and they match.

**Changes, by claim**
- **fig1ij-stroke-amplitude-asymmetry:** The upper and lower wings are defined in the Results (paragraph 2), not the Methods paragraph the criterion cited. The bootstrapped interval's confidence level is not in the legend, so 95% is now marked as a standard choice.
- **fig1n-upper-stroke-unchanged-by-inhibition** (and opening comment): None of the Figure 1N group sizes is the 17 control movies of Figure 1I. Which control movies to use is now named as open, with both readings run.
- **fig2abc-i1-activation:**
  - The body-angle test was a Mann-Whitney test the paper never names. It is now the Kruskal-Wallis test, because the Figure 2 legend says all its statistics use it.
  - The time point t = 50 ms falls after the 45 ms the Methods guarantee each movie is in view, and the 25 to 50 ms window was invented. The readings are now onset to 45 ms, and the Methods' stim period minus pre-stim period.
  - The statement includes a drop in wing pitch amplitude, which was never tested; the criterion now requires it.
- **fig2ghi-b3-inhibition** (and opening comment): Figure 2J shows only the CsChrimson control (N = 195), while panel G uses the GtACR1 control (N = 557). The control is now open with both readings. The Mann-Whitney test was replaced as above.
- **fig2s1-no-effect-other-manipulations:** The criterion now says the supplement's legend names no test, so the test comes from the Figure 2 legend. The invented Mann-Whitney test at 0.05/3 is gone. Body pitch now counts toward the outcome, since the statement covers body motion.
- **fig3f-upper-wing-pitch-drives-roll-torque:** The source now cites Figure 3D-E and Figure 3 supplement 2A-C, which the criterion compares against.
- **fig4kp-stroke-increase-torques:** The expected value was 3 ± 1.4, which gives 1.6 to 4.4, not the stated 1.8 to 4.4. It is now 3.1 ± 1.3.
- **fig5d-midline-pathways-cluster:** The source cited paragraphs 1 and 2, but the connectome section is a single paragraph. It now cites paragraph 1.
- **Shared reading of "little" effect in the heatmaps (opening comment):** One reading uses "a quarter of the largest contrast". That threshold is not from the paper, and it is now marked as an assumption.

**Still open** (recorded in `checks`)
- **fig4kp:** The paper says only "about 2 to 4 times smaller". The criterion's choices of which torque and of taking the median over six pairs are readings, not the paper's.
- **fig1lm-wing-pitch-changes:** The criterion reads "generally conserved" as a decrease in more than half of the movies; the paper gives no number.
- **Quasi-steady model:** Table 2 and all equations were lost from the text, so the model constants come from the code's defaults. I could not confirm they match Table 2.
- **b1 and b2 data:** These come from Whitehead et al. (2022) and the paper names no archive for them. Claims that need them are capped at partial reproduction if the dataset lacks them.

Every main finding has a claim, and every claim comes from this paper. The file is ready (`ready: true`). Only `claims/ludlow-2026.yaml` was changed; nothing is committed or pushed.

## End of run

29 turns, 3 minutes, $1.31 at API prices, result: success.
