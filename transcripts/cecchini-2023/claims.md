# cecchini-2023 · claims · run 50970848955

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools | head -80; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py; grep -rl -i "A6JP-E63\|cecchini" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 423 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^#+ .*[Rr]eader/{p=1} p' docs/protocol.md | head -330 | cut -c1-1200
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
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/ebrains-a6jp-e63.yaml papers/datasets/cecchini-2023.yaml; ls -la paper; wc paper/*.txt; cat schemas/claims.schema.json | head -c 14000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2023.02.14.528595.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2023.02.14.528595.txt",
 "offset": 2578
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/manifest.yaml | grep -n -A15 2023.02.14.528595; grep -n -i -A25 'a6jp-e63' targets/ebrains.json | cut -c1-3500 | head -80; grep -n "github\|zenodo\|code avail\|osf" -i paper/*.txt; which pdftoppm mutool; python -c "import fitz; print(fitz.__doc__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2023.02.14.528595.pdf",
 "pages": "5-6"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2023.02.14.528595.pdf",
 "pages": "13-15"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2023.02.14.528595.pdf",
 "pages": "19-20"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2023.02.14.528595.supp.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "import pypdf; print(pypdf.__version__)"; pip list 2>/dev/null | grep -i pdf; which gs qpdf mutool pdfseparate uv; mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone https://github.com/gloriacec/Model_ConsequenceBasedDecisionMaking.git repo 2>&1 | tail -3; cd repo && git log --format='%H %ad %s' | head; ls -laR . | grep -v '^\./\.git' | head -80; echo $TMPDIR
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf; print(pypdf.__version__)
    ^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pypdf'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
Cloning into 'repo'...
067034d3b3de29e9ab290f1f1c01e206debfeddc Mon Jun 26 15:49:55 2023 +0200 Create LICENSE
811651a94e7af3ffabd54c898f13066239619f48 Mon Jun 26 15:38:54 2023 +0200 Update README.md
290aadd8b015b00a7ac44d257482a3845cc715e5 Mon Jun 26 11:48:26 2023 +0200 Update README.md
f518b6b385c1bdc5c917ac328f425ad01c98f62d Mon Jun 26 11:46:09 2023 +0200 Add files via upload
88f8082d4cdff8c258ebcd84980f4662862191b5 Mon Jun 26 11:45:28 2023 +0200 Initial commit
.:
total 60
drwxr-xr-x 3 runner runner  4096 Dec 22 04:25 .
drwxr-xr-x 3 runner runner  4096 Dec 22 04:25 ..
drwxr-xr-x 7 runner runner  4096 Dec 22 04:25 .git
-rw-r--r-- 1 runner runner  1063 Dec 22 04:25 LICENSE
-rw-r--r-- 1 runner runner   593 Dec 22 04:25 README.md
-rw-r--r-- 1 runner runner   850 Dec 22 04:25 f_loadStimuli.m
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo; for f in README.md f_loadStimuli.m script_main.m script_runModel.m; do echo "=== $f"; cat $f; done; head -4 hor*.txt
```

```
=== README.md
# Model of Consequence-Based Decision-Making

Implementation in Matlab of the mathematical model published in Cecchini G., DePass M., Baspinar E., Andujar M., Ramawat S., Pani P., Ferraina S., Destexhe A., Moreno-Bote R., Cos I. A Theoretical Formalization of Consequence-Based Decision-Making. bioRxiv 2023.02.14.528595

To run the model, download all the files contained in this folder, and save them in your computer. Open matlab, set current folder to the one where you save the files, and run the main script called script_main.m. Follow the instructions displayed in the command window.
=== f_loadStimuli.m
function [stimuli,minFeedback,maxFeedback,lAlB,nT,nE]=f_loadStimuli(nH,alpha,beta)
% load stimuli
block=1; % block within horizon

stimuli=load(['hor',num2str(nH),'_block',num2str(block),'.txt']);
stimuli=stimuli(:,2:end);

stim=nan(size(stimuli));
temp1=zeros(size(stimuli)./[1,2]);
for i=1:size(temp1,2)
    ind=(1:2)+2*(i-1);
    temp1(:,i)=mean(stimuli(:,ind),2);
    stim(:,ind)=stimuli(:,ind)-temp1(:,i)+0.5;
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/v && uv venv -q $TMPDIR/v/env 2>&1 | tail -2; UV_CACHE_DIR=$TMPDIR/uvc uv pip install -q --python $TMPDIR/v/env/bin/python pymupdf 2>&1 | tail -3; cat > $TMPDIR/v/r.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1])
for p in (5,6,13,14,15,19): d[p-1].get_pixmap(dpi=170).save(f"{sys.argv[2]}/p{p}.png")
E
$TMPDIR/v/env/bin/python $TMPDIR/v/r.py paper/10.1101-2023.02.14.528595.pdf $TMPDIR/v; ls $TMPDIR/v
```

Result: not kept, because it reads the paper's text.

**Agent**

The text and supplement are complete, and the linked repository holds only the model, not the behavioural analysis. I'm now checking the figures and Table 2, which the text garbles.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p19.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -i 's/(5,6,13,14,15,19)/(9,11,12)/' $TMPDIR/v/r.py; $TMPDIR/v/env/bin/python $TMPDIR/v/r.py paper/10.1101-2023.02.14.528595.pdf $TMPDIR/v 2>/dev/null
UV_CACHE_DIR=$TMPDIR/uvc uv pip install -q --python $TMPDIR/v/env/bin/python scipy
$TMPDIR/v/env/bin/python -c "
from scipy.stats import f
for F,ds in((59,[(1,20),(1,108),(4,105),(4,84)]),(160,[(1,27),(1,138),(4,135),(4,108)])):
  for d in ds: print(F,d,f.sf(F,*d))"
ls claims | wc -l; grep -l -i "simulat" claims/*.yaml | head; grep -h -i -B3 -A25 "model simul\|simulat" claims/*.yaml | grep -n "data:\|simulat" | head -40; grep -n -i "simulat\|model" docs/protocol.md | head -30
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p11.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p12.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/v/p9.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

Result: no output.

**Agent**

The PDF settles the garbled equations and Table 2. The printed F and p values also pin down the degrees of freedom behind Figures 2C and 2D, so I'm writing the claims file.

**Agent calls Bash**

```bash
cat > claims/cecchini-2023.yaml <<'EOF'
# Claims for Cecchini et al., the consequential decision-making task, doi:10.1101/2023.02.14.528595.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md, Reader section, steps 1 to 4.
#
# Text read. paper/10.1101-2023.02.14.528595.txt, main text, Methods and the 5-page supplement.
# Its header calls it the preprint, but the text is the version of record, Front. Behav. Neurosci.
# 18:1399394 (12 August 2024, doi:10.3389/fnbeh.2024.1399394), titled "Cognitive mechanisms of
# learning in sequential decision-making under uncertainty: an experimental and theoretical
# approach". No bioRxiv version was read. The PDF was opened for Figures 2, 3, 5, 7 to 10, Tables
# 1 and 2 and the equations, which the text garbles, and the supplement PDF for FigSupp 1 to 5.
#
# Code read. https://github.com/gloriacec/Model_ConsequenceBasedDecisionMaking at commit
# 067034d3b3de29e9ab290f1f1c01e206debfeddc (26 June 2023), the repository the data availability
# statement names. It holds the MATLAB model only (script_main.m, script_runModel.m,
# f_loadStimuli.m) and one stimulus list per horizon (hor0_block1.txt, hor1_block1.txt,
# hor2_block1.txt). It holds no analysis of the participants, no learning-time code, no
# mixed-effects model and no fitting code. The EBRAINS copy of the code (instance
# ffda985e-9023-4d06-aa79-0ec7109ff55c) was not opened. The dataset's data and files were not
# looked at; only its title and archive description were.
#
# The data the paper used. 28 participants (15 male, 13 female, 18 to 30 years, right handed),
# one session each on one day. Each did 100 episodes per horizon nH = 0, 1 and 2, an episode
# having nH + 1 dependent trials, in 6 blocks, 1 of nH 0 (100 trials), 2 of nH 1 (100 trials, 50
# episodes each) and 3 of nH 2 (105, 105 and 90 trials). Figure 3D draws the nH 2 blocks with
# borders near episodes 25 and 75, which does not fit 35, 35 and 30 episodes; the blocks as
# recorded are to be used. The order of horizons was randomized; one stimulus list per horizon
# served all participants. Two bars, heights 0 to 1, differ by dS = 0.01, 0.05, 0.1, 0.15 or 0.2,
# constant within an episode. Choosing the smaller (larger) bar raises (lowers) the mean of the
# next trial by G = 0.3 (nH 1) or 0.19 (nH 2). Measures per trial are the choice (larger or
# smaller), its side, the order of presentation, the reaction time (RT, GO signal, that is both
# bars shown together, to movement onset, sometimes negative) and error trials (no choice in 4 s).
# Performance (PF) is per episode, the summed value of the chosen bars scaled so that 0 is the
# minimum and 1 the maximum obtainable over all choice sequences of that episode (Results 2.2;
# f_loadStimuli.m computes the same minimum and maximum). The optimal strategy is larger in nH 0,
# smaller then larger in nH 1, and smaller, smaller, larger in nH 2.
#
# Details shared by several claims.
#
# LEARNING RULE (Results 2.2, paragraph 4; 2.5.3). The strategy is learned at the first episode
# after which it is used in at least 9 of the following 10 episodes and in 75% of the remaining
# episodes until the end of the block, leaving out the episodes with dS = 0.01. The learning time
# tL is the number of episodes before that point. An episode is optimal when all its choices
# follow the optimal strategy. Open, with the readings the text allows.
#   hard episodes: (a) removed from the sequence first, so that the 10 following episodes are 10
#     easier ones; (b) kept in place, so that the 10 are consecutive episodes and the proportion
#     is taken over the easier ones among them.
#   error trials: (a) an episode with one is not optimal (Figure 3A draws unexplained filled
#     black marks at PF 0, and script_runModel.m gives an episode with an undecided trial
#     PF 0); (b) such episodes are left out.
#   In both readings tL is counted in episodes as performed, hard ones included.
# A horizon is learned when the rule is met in at least one of its blocks (FigSupp 2).
#
# MIXED MODELS (Results 2.2, Methods 5.5, Table 2, Figure 2E and 2F). Fixed effects
# L*E + L*dS + L*nH*TE, all main effects and interactions, random intercept and slope on E per
# participant, (E|p), maximum likelihood. All variables but L enter as numbers (one coefficient
# each). L separates the 22 who learned nH 1 or 2 from the 6 who did not. In Table 2 the plain rows
# are the non-learners and the L1 rows the change for learners, as Figure 2E and 2F show. Poc is
# whether a trial's choice was the optimal one. TE is reversed, from last trial to first.
#   Signs. The TE rows of Table 2 for RT, and the t statistics (and for TE the interval, -3.88 to
#   4.89) for Poc, are on the reversed scale. The Poc estimates of TE, TE:nH and TE:L1 carry the
#   opposite sign to their t statistics, and match Figure 2E, which like Figure 2F and the text
#   shows TE in chronological direction. Criteria here state the direction in chronological words.
#   Open. Coding of reversed TE: (a) last trial 1, the one before 2, the first of three 3; (b)
#     last trial 0. It moves the nH and L1 main effects. Table 2 favours (a), as with it the
#     non-learners' predicted Poc is high for the last trial and low before it.
#   Open. Episode number E: (a) 1 to 100 within a horizon, as Figure 3 numbers episodes; (b) 1 to
#     300 through the session; (c) within the block. The ratio of Figure 2E to Table 2 for E:L1
#     (about 1.6 to 0.02) favours a largest E near 100, reading (a). Scaling E or dS by its
#     maximum, as Figure 2E seems to do, changes no test of a slope.
#   Open. Family for Poc: (a) binomial with logit link ("generalized linear mixed effects model"
#     on a binary choice, and an intercept of 6.35, impossible for a probability); (b) the linear
#     model named in the title of Table 2. RT is in seconds, normal with identity link.
#   Open. Error trials: (a) left out, having no choice; (b) for Poc, counted as not optimal.
#     Nothing says that negative RTs or outliers were removed, so all are kept.
#   Open. How the learners' own slopes in Figure 2E and 2F were tested: (a) the sum of the plain
#     and the L1 coefficient in the full model, the same as refitting with learners as the
#     reference; (b) a separate model per group.
#   Threshold. The paper states no significance level and does not define its stars. 0.05 is used
#     as the standard choice; every p the paper calls or marks significant is 0.001 or less in
#     order of magnitude and every other one is 0.10 or more.
#   Printed p-values such as 10^-12 are orders of magnitude.
#
# Not made claims, being illustrations of the model or statements of the design: Figure 1,
# Figure 4B (one simulated trial decided at 506 ms) and Figure 6.
schema_version: 2
paper: doi:10.1101/2023.02.14.528595
claims:
- id: learned-nh0
  statement: In the horizon without consequence (nH 0), 26 of the 28 participants learned and
    applied the optimal strategy of always choosing the larger stimulus.
  source: Results 2.2, paragraph 2; Supplementary Figure 2
  quote: nH = 0, 26 of the 28 participants learned and applied the optimal strategy, i.e.,
    repeatedly selecting the larger stimulus
  expected:
  - quantity: participants who learned nH 0
    value: 26
    tolerance: 2.6
    unit: participants of 28
  criterion: The learning rule of Results 2.2, paragraph 4, applied to each participant's nH 0
    block. Learned means that some episode is followed by 10 episodes of which at least 9 are
    optimal, and at least 75% of the remaining episodes to the end of the block are optimal, with
    the dS = 0.01 episodes left out (2.5.3 gives that value). Open details, with the readings named
    in the opening comment (LEARNING RULE), are whether hard episodes are removed before or after
    the window of 10 is formed, and whether an episode with an error trial is not optimal or is
    left out. Reproduced when the count is within tolerance under any of these readings.
- id: learned-nh12
  statement: Only 22 of the 28 participants learned the optimal strategy in the horizons with
    consequence (nH 1 and 2), choosing the larger stimulus in the last trial only; 6 never did.
  source: Results 2.2, paragraphs 2 and 5; Figure 2A; Supplementary Figure 2
  quote: In contrast, only 22 participants learned the optimal strategy during horizon nH = 1, 2
    blocks, i.e., selecting the larger stimulus in the last trial only
  expected:
  - quantity: participants who learned nH 1 or nH 2
    value: 22
    tolerance: 2.2
    unit: participants of 28
  criterion: The learning rule as in learned-nh0, applied to each of the five blocks of nH 1 and
    nH 2 separately. A participant has learned when at least one of these blocks meets the rule, as
    the supplement counts them ("learned at least one of nH 1, 2"). Same open details and readings
    as learned-nh0. Reproduced when the count is within tolerance under any reading. The
    participants found here define the learners (L) of the later claims; when readings differ in
    who they are, the later claims are run with each set.
- id: figs2-nested-learning
  statement: Two participants learned no horizon and four learned nH 0 but neither nH 1 nor nH 2, so
    the 22 who learned a horizon with consequence had all learned nH 0.
  source: Supplement, Learning time and order of performance, paragraph 2; Supplementary Figure 2
  quote: 2 participants did not learn any horizon, 4 participants learned nH 0, but not either nH 1
    or nH 2, and the remaining 22 managed to learn at least one of nH 1, 2
  depends_on:
  - learned-nh0
  - learned-nh12
  expected:
  - quantity: participants who learned no horizon
    value: 2
    tolerance: 0.2
    unit: participants
  - quantity: participants who learned nH 0 only
    value: 4
    tolerance: 0.4
    unit: participants
- id: fig2a-learning-times
  statement: Learning times differed widely among the 22 learners, who fall into fast, medium and
    slow groups.
  source: Figure 2A; Results 2.2, paragraph 5; Discussion, paragraph 1
  quote: We divided participants into 4 groups as a function of their learning speed ... Most
    participants eventually learned the optimal strategy, although with significant differences in
    their learning times
  depends_on:
  - learned-nh12
  criterion: One learning time per participant and session (Results 2.2, paragraph 4), the number of
    episodes before the learning rule is first met in an nH 1 or nH 2 block, taking blocks in the
    order performed. The paper gives no test of the differences and no borders between groups, so
    the histogram is compared. In Figure 2A (bars read from the figure, bin width about 10) 7
    learners lie at or below about 25 episodes, 12 between about 45 and 95, and 3 between about 115
    and 165, with none between. Reproduced when learners fall in all three ranges and the count in
    each is within 2 of these; partially reproduced when all three ranges are occupied but a count
    is further off. The margin of 2 is about 10% of the 22 learners. Which earlier episodes count
    is open. The readings are (a) nH 1 and nH 2 episodes only, favoured by the figures, as
    Supplementary Figure 2 shows six learners who did nH 0 first but Figure 2A shows only three
    learning times above 100; (b) all episodes of "the whole session", nH 0 included.
- id: fig2b-visual-discrimination
  statement: In the most difficult trials (dS = 0.01) participants chose the larger stimulus on
    average in 71% of cases, so discrimination there was poor.
  source: Results 2.2, paragraph 6; Figure 2B
  quote: On average, stimuli were discriminated correctly in 71% of the most difficult trials
  expected:
  - quantity: mean visual discrimination at dS = 0.01
    value: 71
    tolerance: 7.1
    unit: percent
  criterion: Per participant, the percentage of trials with dS = 0.01 in which the larger stimulus
    was chosen among the last 80 episodes of the nH 0 block (Results 2.2, paragraph 6; Figure 2B
    legend), then the mean over the 28 participants. Two details are open. The window is (a) the
    last 80 of the 100 episodes, or (b) the last 80 without error trials, as 2.5.1 says "the last
    80 correct trials". Error trials inside the window are left out of the denominator or counted
    as incorrect. Reproduced when the mean is within tolerance under any reading.
- id: fig2c-performance-difficulty
  statement: After learning, performance still depended on difficulty and was lowest for the
    smallest difference between stimuli.
  source: Results 2.2, paragraph 6; Figure 2C
  quote: Figure 2C which shows the grand average and standard error of the PF across subjects as a
    function of the difficulty level for all episodes following each participant's learning time
  statistics:
  - about: performance against dS, after learning
    statistic: F = 59
    p: 1.0e-12
    n: the learners, about 22 in Figure 2C, at 5 levels of dS
  depends_on:
  - learned-nh12
  - fig2a-learning-times
  criterion: For each learner, the mean PF at each of the five dS levels over all episodes after the
    participant's learning time (Results 2.2, paragraph 6). The paper does not name the test. Its F
    and p agree with 1 and 108 degrees of freedom (p = 7.6e-12), that is 22 learners by 5 levels
    with dS as a linear predictor, and not with a five-level ANOVA. The readings are (a) linear
    regression of these means on dS; (b) the same with a random intercept per participant.
    Episodes are those of (a) all horizons or (b) nH 1 and nH 2 only, and an episode with an error
    trial has PF 0 or is left out, none of which the text settles. Reproduced when the slope on dS
    is positive with p < 0.05 and the mean PF is lowest at dS = 0.01.
- id: fig2d-rt-difficulty
  statement: Reaction times were longer the more similar the two stimuli were.
  source: Figure 2D; Results 2.2, paragraph 6
  quote: The more similar the stimuli, the longer participants needed to make a decision
  statistics:
  - about: reaction time against dS
    statistic: F = 160
    p: 1.0e-25
    n: 28 participants at 5 levels of dS (from the degrees of freedom the p implies)
  criterion: For each of the 28 participants, the average RT at each of the five dS levels, over all
    trials of all horizons, as the legend, unlike that of Figure 2C, sets no limit to trials after
    learning. The test is not named; F and p agree with 1 and 138 degrees of freedom (p = 7.8e-25),
    28 participants by 5 levels with dS as a linear predictor. The readings are (a) linear
    regression on dS; (b) the same with a random intercept per participant; and the average per
    participant is the mean or the median, which is not stated. Error trials without an RT drop
    out. Reproduced when the slope on dS is negative with p < 0.05.
- id: fig2e-optimal-choice-trial
  statement: The probability of the optimal choice was lower for the earlier trials of an episode
    than for the last, in both groups and more strongly in those who did not learn.
  source: Results 2.2, paragraph 7; Figure 2E; Table 2
  quote: Poc increases with TE, suggesting that the first trial(s) within the episode are less
    likely to be guessed right, i.e., choosing the smaller stimuli ... looking at the amplitude of
    the regression coefficients, we can see that this effect is even stronger in the no-learning
    case
  statistics:
  - about: TE, non-learners
    test: generalized linear mixed effects model
    statistic: t = -16.9 (estimate printed as 4.38, SE 0.26)
    p: 1.0e-64
    n: 28 participants, 22 learners and 6 non-learners
  - about: TE by learning group (TE:L1)
    test: generalized linear mixed effects model
    statistic: t = 6.97 (estimate printed as -2.05, SE 0.29)
    p: 1.0e-12
    n: 28 participants, 22 learners and 6 non-learners
  depends_on:
  - learned-nh12
  criterion: The model Poc ~ L*E + L*dS + L*nH*TE + (E|p) of Methods 5.5, fitted by maximum
    likelihood to the choices of all participants and horizons, with TE reversed (last trial first)
    and non-learners as the reference. Reproduced when Poc falls from the last trial towards the
    first in non-learners (TE coefficient) and in learners (TE plus TE:L1), each at p < 0.05, and
    the TE:L1 term is significant with the smaller slope in learners. Partially reproduced when
    both slopes hold but not the difference. The open details (coding of reversed TE, episode
    number, family, error trials, test of the learners' slope) and their readings are listed in the
    opening comment under MIXED MODELS.
- id: fig2e-optimal-choice-horizon
  statement: The probability of the optimal choice fell with the horizon in learners and
    non-learners.
  source: Results 2.2, paragraph 7; Figure 2E; Table 2
  quote: The same argument can be made for the dependence with nH
  statistics:
  - about: nH, non-learners
    test: generalized linear mixed effects model
    statistic: t = -8.35 (estimate -1.55, SE 0.18)
    p: 1.0e-17
    ci:
      low: -1.92
      high: -1.18
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  depends_on:
  - learned-nh12
  criterion: The Poc model and readings of fig2e-optimal-choice-trial. Reproduced when the nH
    coefficient is negative at p < 0.05 for non-learners (nH) and learners (nH plus nH:L1).
    Partially reproduced when it holds in one group. The sentence quoted could also mean that the
    effect is stronger without learning, but Table 2 finds no group difference (nH:L1 -0.08, p =
    0.71), so that is not required and the nH:L1 term is reported. The confidence level of the
    intervals in Table 2 is not printed; 0.95 is taken because the bounds are the estimates plus
    and minus about 1.96 SE. As the model has an nH:TE term, the nH coefficient depends on the
    coding of TE, so both codings are run.
- id: fig2e-optimal-choice-time
  statement: The probability of the optimal choice rose over episodes in those who learned the
    strategy, and did not change significantly in those who did not.
  source: Results 2.2, paragraph 7 (continued after Figure 2); Figure 2E; Table 2
  quote: A strong difference between learning and no-learning can be appreciated when considering the
    time dependence ... for the learners group Poc increases as time goes by, i.e., E increases,
    while it is not significant for the group that did not learn the optimal strategy
  statistics:
  - about: E, non-learners
    test: generalized linear mixed effects model
    statistic: t = -0.40 (estimate -0.001, SE 0.003)
    p: 0.69
    ci:
      low: -0.01
      high: 0.01
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  - about: E by learning group (E:L1)
    test: generalized linear mixed effects model
    statistic: t = 4.88 (estimate 0.02, SE 0.003)
    p: 1.0e-6
    ci:
      low: 0.01
      high: 0.02
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  depends_on:
  - learned-nh12
  criterion: The Poc model and readings of fig2e-optimal-choice-trial. Reproduced when the learners'
    slope on E (E plus E:L1) is positive at p < 0.05, the E:L1 term is positive at p < 0.05, and the
    non-learners' slope (E) has p of 0.05 or more. The last part is a claim of absence, judged on
    the paper's model as written, with episode numbered 1 to 100 within a horizon, the numbering
    that Figure 2E and Table 2 together favour; the slope is given either way. Partially reproduced
    when the learners' rise and the group difference hold but the non-learners' slope is also
    significant.
- id: fig2e-optimal-choice-ds
  statement: The probability of the optimal choice rose with the difference between the stimuli in
    learners, but not in non-learners.
  source: Figure 2E; Table 2
  inferred: No sentence states it. Read from the dS bars and stars of Figure 2E and from the dS and
    dS:L1 rows of Table 2.
  statistics:
  - about: dS, non-learners
    test: generalized linear mixed effects model
    statistic: t = -1.65 (estimate -1.10, SE 0.67)
    p: 0.1
    ci:
      low: -2.4
      high: 0.21
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  - about: dS by learning group (dS:L1)
    test: generalized linear mixed effects model
    statistic: t = 11.08 (estimate 8.61, SE 0.78)
    p: 1.0e-28
    ci:
      low: 7.08
      high: 10.13
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  depends_on:
  - learned-nh12
  criterion: The Poc model and readings of fig2e-optimal-choice-trial. Reproduced when the learners'
    slope on dS (dS plus dS:L1) and the dS:L1 term are positive at p < 0.05 and the non-learners'
    slope (dS) has p of 0.05 or more, the last judged as an absence on the paper's model as
    written. Partially reproduced when the learners' part and the group difference hold alone.
- id: fig2e-groups-differ
  statement: Learners and non-learners differ overall in the probability of the optimal choice.
  source: Results 2.2, paragraph 7 (continued after Figure 2); Figure 2E legend; Table 2
  quote: for the learners group Poc increases as time goes by ... The two learning groups are globally
    statistically different (p = 10-7)
  statistics:
  - about: learning group (L1)
    test: generalized linear mixed effects model
    statistic: t = -4.90 (estimate -2.31, SE 0.47)
    p: 1.0e-7
    ci:
      low: -3.23
      high: -1.39
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  depends_on:
  - learned-nh12
  criterion: The Poc model and readings of fig2e-optimal-choice-trial. The p of the text is that of
    the L1 row of Table 2, so the test is the L1 main effect. Reproduced when it has p < 0.05. Its
    value and sign refer to the point where E, dS, nH and TE are zero and depend on the coding of
    TE, so the sign is reported and not required, and both codings are run.
- id: fig2f-rt-trial
  statement: Those who learned the strategy had longer reaction times for the earlier trials of an
    episode, whose choice has a consequence, than for the last; those who did not learn showed the
    opposite.
  source: Results 2.2, paragraph 7 (continued after Figure 2); Figure 2F; Table 2; Discussion,
    paragraph 1
  quote: RT shows converse effect directions between learning and no-learning groups for both
    dependencies on TE and nH. The participants who learned the optimal strategy exhibited longer RT
    for the earlier trials within the episode, consistent with the need to inhibit the selection of
    the larger stimulus
  statistics:
  - about: TE (reversed), non-learners
    test: generalized linear mixed effects model
    statistic: t = -7.04 (estimate -0.58, SE 0.08)
    p: 1.0e-12
    ci:
      low: -0.75
      high: -0.42
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  - about: TE (reversed) by learning group (TE:L1)
    test: generalized linear mixed effects model
    statistic: t = 11.89 (estimate 1.11, SE 0.09)
    p: 1.0e-32
    ci:
      low: 0.93
      high: 1.3
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  depends_on:
  - learned-nh12
  criterion: The model RT ~ L*E + L*dS + L*nH*TE + (E|p) of Methods 5.5, RT in seconds, fitted by
    maximum likelihood to the trials of all participants and horizons, with TE reversed (last trial
    first) and non-learners as the reference. Reproduced when RT rises from the last trial towards
    the first in learners (TE plus TE:L1 positive on the reversed scale) and falls in non-learners
    (TE negative), each at p < 0.05. Partially reproduced when the learners' part alone holds. As
    the model has an nH:TE term, these are slopes at nH = 0. The open details and their readings
    are in the opening comment under MIXED MODELS. The Discussion states the learners' part for all
    participants ("decisions involving the computation of future consequence took longer"), so the
    mean RT of last and earlier trials in nH 1 and 2 is also reported, for all and by group.
- id: fig2f-rt-horizon
  statement: Reaction times rose with the horizon in learners and fell with it in non-learners.
  source: Results 2.2, paragraph 7 (continued after Figure 2); Figure 2F; Table 2
  quote: Also, the larger the horizon, the longer the RT, opposite to the no-learning group
  statistics:
  - about: nH, non-learners
    test: generalized linear mixed effects model
    statistic: t = -8.36 (estimate -0.48, SE 0.06)
    p: 1.0e-17
    ci:
      low: -0.6
      high: -0.37
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  - about: nH by learning group (nH:L1)
    test: generalized linear mixed effects model
    statistic: t = 9.48 (estimate 0.62, SE 0.07)
    p: 1.0e-21
    ci:
      low: 0.49
      high: 0.75
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  depends_on:
  - learned-nh12
  criterion: The RT model and readings of fig2f-rt-trial. Reproduced when the nH coefficient is
    negative for non-learners (nH) at p < 0.05, the nH:L1 term is positive at p < 0.05, and the
    learners' slope (nH plus nH:L1) is above zero. The learners' slope is not required to be
    significant by itself, as Figure 2F puts no stars on it. Partially reproduced when the group
    difference holds but one of the two directions does not. The coefficient depends on the coding
    of TE, so both codings are run.
- id: fig2f-rt-ds
  statement: In both groups reaction times rose as the difference between the stimuli fell.
  source: Results 2.2, paragraph 7 (continued after Figure 2); Figure 2F; Table 2
  quote: As expected, RT increases with decreasing ΔS for both groups
  statistics:
  - about: dS, non-learners
    test: generalized linear mixed effects model
    statistic: t = -15.78 (estimate -0.24, SE 0.02)
    p: 1.0e-55
    ci:
      low: -0.27
      high: -0.21
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  - about: dS by learning group (dS:L1)
    test: generalized linear mixed effects model
    statistic: t = -3.42 (estimate -0.06, SE 0.02)
    p: 1.0e-3
    ci:
      low: -0.09
      high: -0.02
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  depends_on:
  - learned-nh12
  criterion: The RT model and readings of fig2f-rt-trial. Reproduced when the slope on dS is negative
    at p < 0.05 in non-learners (dS) and learners (dS plus dS:L1); partially reproduced when in one
    group only. The dS:L1 term is reported. The printed estimates seem to be for dS divided by its
    maximum of 0.2, as they equal the bars of Figure 2F; this does not change the tests.
- id: fig2f-rt-time
  statement: Reaction times fell over episodes in learners, with no significant change in
    non-learners.
  source: Figure 2F; Table 2
  inferred: No sentence states it. Read from the E bars and stars of Figure 2F and the E row of Table
    2. Table 2 finds no difference between the groups (E:L1, p = 0.62).
  statistics:
  - about: E, non-learners
    test: generalized linear mixed effects model
    statistic: t = -1.21 (estimate -0.05, SE 0.04)
    p: 0.23
    ci:
      low: -0.13
      high: 0.03
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  - about: E by learning group (E:L1)
    test: generalized linear mixed effects model
    statistic: t = -0.49 (estimate -0.02, SE 0.04)
    p: 0.62
    ci:
      low: -0.11
      high: 0.07
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  depends_on:
  - learned-nh12
  criterion: The RT model and readings of fig2f-rt-trial. Reproduced when the learners' slope on E (E
    plus E:L1) is negative at p < 0.05 and the non-learners' slope (E) has p of 0.05 or more, the
    latter judged as an absence on the paper's model as written, with episode numbered within a
    horizon. Partially reproduced when the learners' part alone holds.
- id: fig2f-groups-differ
  statement: Learners and non-learners differ overall in reaction time.
  source: Results 2.2, paragraph 7 (continued after Figure 2); Figure 2F legend; Table 2
  quote: As expected, RT increases with decreasing ΔS for both groups. The two learning groups are
    globally statistically different (p = 10-17)
  statistics:
  - about: learning group (L1)
    test: generalized linear mixed effects model
    statistic: t = -8.42 (estimate -1.45, SE 0.17)
    p: 1.0e-17
    ci:
      low: -1.79
      high: -1.11
      level: 0.95
    n: 28 participants, 22 learners and 6 non-learners
  depends_on:
  - learned-nh12
  criterion: The RT model and readings of fig2f-rt-trial. The p of the text is that of the L1 row of
    Table 2, so the test is the L1 main effect. Reproduced when it has p < 0.05. Its sign depends on
    the coding of TE and is reported, not required; both codings are run.
- id: figs1a-size-before-learning
  statement: Before they found the optimal strategy, participants' choices were mostly organised by
    the size of the stimuli, with little sign of strategies based on location or order of
    presentation.
  source: Results 2.2, paragraph 3; Supplementary Figure 1a; Supplement, Exploratory strategy
  quote: participants' choices overwhelmingly depended on stimuli size and there was little evidence
    other factors such as order of presentation or location were seriously considered in the
    decision-making process
  depends_on:
  - learned-nh12
  criterion: Supplementary Figure 1a shows, for nH 1 and nH 2 and each trial within episode, the mean
    proportion of trials assigned to each of three strategies, size (big or small), location (left
    or right) and order (first or second), over the episodes before learning. The three bars add up
    to about 1, and size has the largest in all five conditions (about 0.6 to 0.95). Reproduced when
    size has the largest proportion in all five conditions; partially reproduced when in three or
    four. How a trial is assigned to a strategy is fixed neither by the paper, the supplement nor
    the code, and could change the outcome. What the text allows is an assignment by the feature
    chosen repeatedly. The readings are (a) per participant and condition, all trials go to the
    feature whose choices depart most from an even split; (b) each trial goes to the feature with
    the longest run of same choices that contains it, ties shared equally. If they disagree and
    neither can be defended, the claim is methods_underspecified. "Before learning" is open too,
    being (a) before the session's single learning time or (b) before learning in each block.
- id: figs1b-nonlearners-order
  statement: Of the 6 participants who did not learn the optimal strategy, only one considered the
    order of appearance throughout the session.
  source: Supplement, Exploratory strategy, paragraph 3; Supplementary Figure 1b
  quote: only 1 considered the order of appearance throughout the whole session
  depends_on:
  - learned-nh12
  expected:
  - quantity: non-learners who considered the order of appearance
    value: 1
    tolerance: 0.1
    unit: participants of 6
  criterion: The assignment of trials to strategies is that of figs1a-size-before-learning, with the
    same open detail and readings, over the whole session of each non-learner. The supplement also
    draws on a questionnaire for this participant. "Considered throughout" has no stated threshold.
    The readings are (a) order is the feature with the largest proportion of trials in at least one
    horizon; (b) order has a proportion above zero in every horizon. Reproduced when exactly one
    non-learner qualifies under a reading.
- id: figs1-nonlearners-choose-larger
  statement: Most of the participants who did not learn the strategy for nH 1 and 2 (4 of 6) kept
    choosing the larger stimulus in all trials.
  source: Results 2.2, paragraph 3; Supplement, Exploratory strategy, paragraph 3
  quote: Most participants who did not learn the optimal strategy for nH = 1,2 repeatedly chose the
    larger stimulus for all trials
  depends_on:
  - learned-nh12
  criterion: For each non-learner, the proportion of trials of nH 1 and nH 2 in which the larger
    stimulus was chosen, over all trials within episode, without the dS = 0.01 trials that
    participants could not tell apart (Results 2.2, paragraphs 1 and 4). How often counts as
    "repeatedly" is not stated. The paper's own thresholds for a strategy being in use give the
    readings, (a) at least 75% of trials, (b) at least 90%, from its learning rule of 75% and 9 of
    10. Reproduced when more than half of the non-learners qualify under a reading. The supplement's
    count is 4 of 6, and whether it is met is reported.
- id: questionnaire-strategies
  statement: In a questionnaire at the end of the session only 4 participants mentioned the order of
    appearance as a strategy, and none the location.
  source: Supplement, Exploratory strategy, paragraph 2
  quote: according to a questionnaire we ran at the end of each session, asking participants what
    strategy they learned and/or tried, only 4 mentioned the order of appearance, and none the
    location
  expected:
  - quantity: participants who mentioned the order of appearance
    value: 4
    tolerance: 0.4
    unit: participants of 28
  - quantity: participants who mentioned the location
    value: 0
    tolerance: 0
    unit: participants of 28
- id: figs3a-nh0-order
  statement: Participants who did nH 0 as their first block took slightly longer to learn its
    strategy than those who had already done nH 1 or 2.
  source: Supplement, Learning time and order of performance, paragraph 3; Supplementary Figure 3a
  quote: If nH 0 was performed during the first block, participants took a little longer to learn the
    optimal strategy than if they had already performed nH 1 or 2 before
  depends_on:
  - learned-nh0
  criterion: Learning time of the nH 0 block by the rule of learned-nh0, for the participants who
    learned nH 0 (the 2 who did not are excluded, Supplementary Figure 3), split by whether nH 0 was
    the first block of the session. No test is reported. The figure compares boxplots, with medians
    of about 2 and 1 episodes. Reproduced when the median is higher in the group that did nH 0
    first. If the medians tie, the means decide, and the tie is recorded as a deviation. The
    readings of the learning rule are those of learned-nh0.
- id: figs3b-nh1-faster-after-nh2
  statement: Participants needed fewer episodes to learn the strategy of nH 1 when they had already
    done nH 2.
  source: Supplement, Learning time and order of performance, paragraph 3; Supplementary Figure 3b
  quote: participants needed less time to learn the optimal strategy of one horizon, if they had
    already performed the other one
  depends_on:
  - learned-nh0
  - learned-nh12
  criterion: Learning time in nH 1, counted in episodes through its two blocks in the order performed
    (the figure's values run past 50), for the participants who learned nH 0 (Supplementary Figure
    3), non-learners of nH 1 included and placed above 100, as in the figure. Split by whether nH 1
    was done before or after nH 2. No test is reported; the figure's medians are about 53 and 7
    episodes. Reproduced when the median is lower in the participants who did nH 1 after nH 2. As
    some participants alternated the two horizons, the split is open, by (a) which of the two
    horizons had the first block, or (b) only participants who finished one before starting the
    other. The readings of the learning rule are those of learned-nh0.
- id: figs3c-nh2-faster-after-nh1
  statement: Participants needed fewer episodes to learn the strategy of nH 2 when they had already
    done nH 1.
  source: Supplement, Learning time and order of performance, paragraph 3; Supplementary Figure 3c
  quote: participants needed less time to learn the optimal strategy of one horizon, if they had
    already performed the other one
  depends_on:
  - learned-nh0
  - learned-nh12
  criterion: As figs3b-nh1-faster-after-nh2 with the horizons exchanged, the learning time counted
    through the three nH 2 blocks. The figure's medians are about 74 (nH 2 before nH 1) and 19
    episodes (after). Reproduced when the median is lower in the participants who did nH 2 after
    nH 1, with the same readings.
- id: fig3-sample-participants
  statement: Of the three sample participants, all performed nH 0 correctly, participants 1 and 2 also
    learned nH 1, and participant 3 learned the strategy only in nH 2, having failed in nH 1.
  source: Results 2.2, last paragraph; Figure 3A, 3B and 3D
  quote: Note that all three participants performed the nH = 0 task correctly (Figures 3A,B). The ...
    first 2 participants also performed nH = 1 correctly, while participant 3 did not learn the
    correct strategy until executing nH = 2
  criterion: Sample participants 1, 2 and 3 are participants 20, 6 and 7 of Supplementary Figure 2.
    Whether the dataset uses these numbers is for the author to confirm by the order of horizons in
    Figure 3D, which is 1, 1, 2, 2, 2, 0 for participant 1, then 0, 1, 2, 1, 2, 2 for participant 2,
    then 1, 1, 0, 2, 2, 2 for participant 3. With the learning rule and readings of learned-nh0,
    reproduced when all three learn nH 0, participants 1 and 2 learn at least one nH 1 block, and
    participant 3 learns no nH 1 block and at least one nH 2 block.
- id: fig3c-negative-rts
  statement: Some reaction times are negative, because participants at times started to move before
    the GO signal.
  source: Results 2.2, last paragraph; Figure 3C
  quote: note that some RTs are negative. In these cases, the participant did not wait for the
    presentation of the GO signal to start the movement
  criterion: RT is the movement onset minus the time at which both stimuli are shown together (Results
    2.2, paragraph 1). Reproduced when trials with RT below zero occur among the three sample
    participants of fig3-sample-participants, whose traces the sentence describes, and make up a
    minority of their trials ("a few cases", 2.5.1). The proportion over all participants is
    reported too.
- id: table1-learning-times
  statement: In their first nH 1 block participant 1 learned the strategy after 8 episodes and
    participant 2 after about 15, while participant 3 did not learn it.
  source: Results 2.5.3, paragraph 3; Figure 9C; Table 1
  quote: All participants except one learned the strategy yielding maximum reward value. Participant 1
    learned very quickly (in just ... 8 episodes) ... participant 3 did not learn the correct
    strategy ... participant 2 learned the strategy fairly quickly (after only 15 episodes)
  depends_on:
  - fig3-sample-participants
  expected:
  - quantity: learning time, participant 1
    value: 8
    tolerance: 0.8
    unit: episodes
  - quantity: learning time, participant 2
    value: 15
    tolerance: 1.5
    unit: episodes
  criterion: Learning rule and readings of learned-nh0, applied to one nH 1 block of 50 episodes. The
    block is the first nH 1 block, as the marks of Figure 9C repeat episodes 1 to 50 of nH 1 in
    Figure 3A. The text (2.5.2) says a block of nH 2 was used for participant 2, but the legend of
    Figure 9 says horizon 1 and only two trials within episode are shown, so nH 1 is followed. The
    text gives 15 for participant 2 and Table 1 gives 14, both inside the tolerance. The
    count is open by one, (a) episodes before the learned point or (b) the number of the episode at
    which it is reached. Reproduced when both values match under one reading and participant 3 does
    not meet the rule in that block.
- id: fig9b-initial-bias
  statement: The initial bias towards the larger stimulus, for trials 1 and 2 of an episode, was 0.67
    and 0.56 for participant 1, 0.56 and 0.67 for participant 2 and 0.67 and 0.67 for participant
    3, whose bias was thus the stronger one.
  source: Results 2.5.2 and 2.5.3, paragraph 3; Figure 9B; Table 1
  quote: participant 3 began the task with a stronger bias toward choosing the larger stimulus
  depends_on:
  - fig3-sample-participants
  expected:
  - quantity: participant 1, trial 1
    value: 0.67
    tolerance: 0.067
  - quantity: participant 1, trial 2
    value: 0.56
    tolerance: 0.056
  - quantity: participant 2, trial 1
    value: 0.56
    tolerance: 0.056
  - quantity: participant 2, trial 2
    value: 0.67
    tolerance: 0.067
  - quantity: participant 3, trial 1
    value: 0.67
    tolerance: 0.067
  - quantity: participant 3, trial 2
    value: 0.67
    tolerance: 0.067
  criterion: As 2.5.2 defines it, f is the frequency with which the larger stimulus was chosen in the
    first 3 episodes, for each trial within episode, and the bias is (1 + f) / 3. The block is the
    first nH 1 block, as in table1-learning-times. Whether an episode with an error trial counts
    among the first 3 is open, (a) it is skipped, (b) it is kept and f is taken over the choices
    made. Reproduced when all six values match under one reading.
- id: fig5b-initial-condition
  statement: In the model's intended-decision layer, starting just below 0.5 (0.45) leads most
    trajectories to the attractor for the smaller stimulus, and a few to that for the larger.
  source: Results 2.3.2, paragraph 3; Figure 5B
  quote: most of the trajectories reach the fixed point at 0 and only a few of them, due to the
    initial noise, reach 1 as their final state
  data: elsewhere
  where: GitHub gloriacec/Model_ConsequenceBasedDecisionMaking at commit
    067034d3b3de29e9ab290f1f1c01e206debfeddc (simulation, no recorded data)
  criterion: Simulate Eq. 2 with initial value 0.45, noise amplitude 0.4 (Figure 5 legend) and time
    constant 10 ms (2.4), using the integration of script_runModel.m (step 0.1 ms, noise divided by
    (t + 1) squared). The figure shows 10 trajectories, 7 ending at 0 and 3 at 1, one random draw.
    The number of repeats cannot change the direction beyond sampling error, so 1000 are run as a
    standard choice. Reproduced when more than half, but not all, end at 0.
- id: fig7a-rt-tau-threshold
  statement: The model's reaction time rises, in mean and standard deviation, with the time constant
    tau and with the decision threshold Delta.
  source: Results 2.4, paragraph 1; Figure 7A; Supplementary Figure 4a, 4b, 4d and 4e
  quote: By increasing the time constant τ, the RT increases both in mean and standard deviation (see
    Supplementary Figures S4a,d). The same trend occurs when increasing the threshold Δ
  data: elsewhere
  where: GitHub gloriacec/Model_ConsequenceBasedDecisionMaking at commit
    067034d3b3de29e9ab290f1f1c01e206debfeddc (simulation, no recorded data)
  criterion: Simulate Eq. 3 with the constants of 2.4 (maximum rate 0.04, theta 0.015, slope 0.022,
    recurrent weight 1.4, inhibitory weight 1.5) and the linked code. As in Supplementary Figure 4,
    vary tau from 25 to 95 ms with Delta 22 Hz and sigma 0.001, and with Delta 26 Hz and sigma
    0.005; vary Delta over the plotted range of about 14 to 32 Hz with tau 67 and sigma 0.001, and
    with tau 39 and sigma 0.005. Reproduced when mean and standard deviation of RT rise with the
    parameter in all four series (Spearman correlation above 0.9 over the values run, a measure
    chosen here because the paper names none); partially reproduced when only the means do. The
    stimuli, their scaling and the number of trials for this analysis are not stated. The readings
    are the scaling of 2.5.1 (alpha = -0.018, beta between 0 and 0.1) with the horizon 0 list of the
    repository, or the scaling of the code (beta = 0.055 - 2.5 alpha, each pair centred on 0.5).
- id: figs4-rt-noise
  statement: The noise amplitude sigma has no substantial influence on the model's reaction time.
  source: Results 2.4, paragraph 1; Supplementary Figure 4c and 4f
  quote: When varying the noise σ, we did not find a substantial difference in the RT
  data: elsewhere
  where: GitHub gloriacec/Model_ConsequenceBasedDecisionMaking at commit
    067034d3b3de29e9ab290f1f1c01e206debfeddc (simulation, no recorded data)
  criterion: Simulations and readings of fig7a-rt-tau-threshold, varying sigma from 0.001 to 0.01 with
    tau 67 and Delta 22 Hz, and with tau 39 and Delta 26 Hz. The paper uses no test for this absence
    and gives no threshold for "substantial". It compares the curves with those for tau and Delta,
    so the claim is reproduced when, in both series, the range of mean RT over sigma is less than
    half of its range over tau and over Delta in the matching series, a margin chosen here. The
    ranges are reported.
- id: fig7b-learning-time-parameters
  statement: The model's learning time falls as the learning rate k rises and as the decisional
    uncertainty falls.
  source: Results 2.4, paragraph 1; Figure 7B
  quote: learning time decreases as learning rate k increases and decisional uncertainty σψ decreases
  data: elsewhere
  where: GitHub gloriacec/Model_ConsequenceBasedDecisionMaking at commit
    067034d3b3de29e9ab290f1f1c01e206debfeddc (simulation, no recorded data)
  criterion: Simulate nH 1 blocks of 50 episodes (2.4) with tau 81 ms, sigma 0.001 and Delta 30 Hz
    (Figure 7 legend), k from 0 to 3 and decisional uncertainty from 0.2 to 1 (the axes of the
    figure), and take the learning time by the rule of learned-nh0, above 50 meaning not learned.
    Reproduced when the mean learning time falls with k at every uncertainty and rises with
    uncertainty on average over the values of k at which learning occurs; partially reproduced when
    only the first holds. Initial bias, scaling of stimuli and number of runs are not stated for
    this figure. The readings are a bias of 0.5 as in Figure 8, 50 runs as in 2.5.3, and the two
    scalings of fig7a-rt-tau-threshold. The reward term is open as well, (a) the change in mean
    stimulus size of 2.3.3, which leaves the last trial undefined, or (b) the code's, 0.2 times the
    sign of the change, with the obtained reward minus the mean for the last trial.
- id: fig8-example-simulation
  statement: In an example simulation of nH 1 the model learns the optimal strategy, from the 17th
    episode on, after which only the most difficult trials lower its performance.
  source: Results 2.4, paragraph 2; Figure 8B
  quote: optimal strategy in this simulation was learned and applied from the 17th episode onward.
    After this point, only the most difficult trials (smallest ΔS) managed to diminish the
    performance
  data: elsewhere
  where: GitHub gloriacec/Model_ConsequenceBasedDecisionMaking at commit
    067034d3b3de29e9ab290f1f1c01e206debfeddc (simulation, no recorded data)
  criterion: Simulate 36 episodes of nH 1 with the parameters of the Figure 8 legend (G 0.3, Delta 25
    Hz, tau 80 ms, sigma 0.006, initial bias 0.5 for both trials, k 0.4, decisional uncertainty 0.4).
    One random run is shown and its seed is not given, so episode 17 is not required. Over many
    runs, reproduced when the learning point of learned-nh0 is reached within the block in some
    runs, episode 17 lies within the central 95% of those learning points, and after learning the
    mean performance is lowest at dS = 0.01. The share of runs that learn is reported. The scaling of
    the stimuli and the reward term are open, with the readings of fig7b-learning-time-parameters.
- id: table1-model-parameters
  statement: Fitting the model to one nH 1 block each of three participants gives time constants of
    67, 60 and 67 ms, stimulus scalings of 0.057, 0.051 and 0.045, and learning rates of 2.8, 0.5
    and 0.4, highest for the fastest learner.
  source: Table 1; Results 2.5.3, paragraph 3
  quote: The model fit to participant 1 yielded the highest learning rate
  data: with_inputs
  depends_on:
  - fig3-sample-participants
  - table1-learning-times
  - fig9b-initial-bias
  expected:
  - quantity: tau, participant 1
    value: 67
    tolerance: 6.7
    unit: ms
  - quantity: tau, participant 2
    value: 60
    tolerance: 6
    unit: ms
  - quantity: tau, participant 3
    value: 67
    tolerance: 6.7
    unit: ms
  - quantity: beta, participant 1
    value: 0.057
    tolerance: 0.0057
  - quantity: beta, participant 2
    value: 0.051
    tolerance: 0.0051
  - quantity: beta, participant 3
    value: 0.045
    tolerance: 0.0045
  - quantity: k, participant 1
    value: 2.8
    tolerance: 0.28
  - quantity: k, participant 2
    value: 0.5
    tolerance: 0.05
  - quantity: k, participant 3
    value: 0.4
    tolerance: 0.04
  criterion: The three-step fit of 2.5, run on the dataset with the model of the linked repository
    (gloriacec/Model_ConsequenceBasedDecisionMaking, commit
    067034d3b3de29e9ab290f1f1c01e206debfeddc). Step 1, on nH 0, 100-trial simulations over tau from
    25 to 95 ms and beta from 0 to 0.1, with alpha -0.018, sigma 0.001 and Delta = 2.57e-4 tau +
    0.0076, minimise the Kolmogorov-Smirnov distance between RT distributions plus 0.4 times the
    absolute difference in visual discrimination at dS = 0.01. Step 2 is fig9b-initial-bias. Step 3,
    on the nH 1 block of table1-learning-times, 50 simulations per k with decisional uncertainty
    0.6, minimise L + 0.1 I, with L the difference in learning time and I the mean square error of
    performance over the first five episodes. Reproduced when all nine values match and participant
    1 has the highest k; partially reproduced when participant 1 has the highest k and at least
    five values match. For k the text prints 2.6 for participant 1 and 0.2 for participant 3 where
    Table 1 prints 2.8 and 0.4, so matching either is accepted, as a reading. Open are the range of
    k ((a) 0 to 2.5 as in 2.5, which excludes the values printed for participant 1, (b) 0 to 3 as in
    Figure 7B and the code), the unit of L (episodes, or a fraction of the block as in Figure 9D),
    the bounds of the free time shift added to RT, the grid steps (about 7 ms for tau and 0.1 for k
    in Supplementary Figure 5) and the reward term, with the readings of
    fig7b-learning-time-parameters.
- id: fig9d-fit-quality
  statement: The model reproduces the three sample participants' behaviour, with goodness of fit
    between 0.85 and 0.91 for reaction times, 0.62 and 0.96 for initial performance, and 0.97 and 1
    for learning time.
  source: Figure 9D; Table 1; Results 2.5.3, paragraph 4
  inferred: The values are printed in Table 1 only; the text says what Figure 9D shows but states no
    result.
  data: with_inputs
  depends_on:
  - table1-model-parameters
  expected:
  - quantity: RT fit, participant 1
    value: 0.91
    tolerance: 0.091
  - quantity: initial performance fit, participant 1
    value: 0.96
    tolerance: 0.096
  - quantity: learning time fit, participant 1
    value: 1
    tolerance: 0.1
  - quantity: RT fit, participant 2
    value: 0.87
    tolerance: 0.087
  - quantity: initial performance fit, participant 2
    value: 0.62
    tolerance: 0.062
  - quantity: learning time fit, participant 2
    value: 0.97
    tolerance: 0.097
  - quantity: RT fit, participant 3
    value: 0.85
    tolerance: 0.085
  - quantity: initial performance fit, participant 3
    value: 0.93
    tolerance: 0.093
  - quantity: learning time fit, participant 3
    value: 1
    tolerance: 0.1
  criterion: For the fits of table1-model-parameters, with its open details and readings, the measures
    of the Figure 9 legend. RT is 1 minus the Kolmogorov-Smirnov distance between the distributions,
    initial performance is 1 minus the mean square error over the first five episodes (2.5.3), and
    learning time is 1 minus the difference between the participant's learning time and the model's
    mean, divided by the number of episodes. How the difference is taken when the participant or a
    run does not learn is open; the readings are (a) no learning is set just above 50, as in
    Supplementary Figure 5d, (b) runs that do not learn are left out of the mean. Reproduced when
    all nine values match; partially reproduced when at least five do.
- id: fig10-fit-all-participants
  statement: The model captures the behaviour of all 28 participants, with high goodness of fit for
    reaction time, initial performance and learning time.
  source: Results 2.5.3, paragraph 6; Figure 10
  quote: To illustrate that the model can capture the full range of behavior, Figure 10 shows the
    goodness of fit for the RT, initial performance PFi, and learning time tL for all 28 participants
  data: with_inputs
  depends_on:
  - table1-model-parameters
  - fig9d-fit-quality
  criterion: The fit of table1-model-parameters and the measures of fig9d-fit-quality for each
    participant. The paper prints no values, so the plot is compared. In Figure 10 the medians are
    about 0.87 (RT), 0.96 (initial performance) and 1 (learning time), and the lowest points about
    0.82, 0.61 and 0.94. Reproduced when all three medians are within 10% of these; partially
    reproduced when two are. The lowest values are reported beside the figure's. Which block was
    fitted for each participant is not stated. The readings are (a) the first nH 1 block, as for
    the sample participants; (b) the second nH 1 block. The other open details are those of
    table1-model-parameters.
- id: figs5-parameter-recovery
  statement: Refitting data simulated with known parameters recovers them well, with correlations of
    0.994 for tau, 0.9941 for beta and 0.9104 for the learning rate k.
  source: Results 2.5, paragraph 3; Supplement, Parameters recovery analysis; Supplementary Figure 5a
    to 5c
  quote: We obtained correlation coefficients close to 1, which reflect an excellent recovery
  statistics:
  - about: true against recovered tau
    test: correlation
    statistic: r = 0.994
    p: 0
  - about: true against recovered beta
    test: correlation
    statistic: r = 0.9941
    p: 0
  - about: true against recovered k
    test: correlation
    statistic: r = 0.9104
    p: 0
  data: elsewhere
  where: GitHub gloriacec/Model_ConsequenceBasedDecisionMaking at commit
    067034d3b3de29e9ab290f1f1c01e206debfeddc (simulation, no recorded data)
  expected:
  - quantity: correlation for tau
    value: 0.994
    tolerance: 0.0994
  - quantity: correlation for beta
    value: 0.9941
    tolerance: 0.09941
  - quantity: correlation for k
    value: 0.9104
    tolerance: 0.09104
  criterion: Simulate data at known values of tau, beta and k over the ranges plotted (tau 25 to 88,
    beta 0.0075 to 0.075, k 0 to 2.5), refit them with the procedure of table1-model-parameters and
    its readings, and correlate true with recovered values. Reproduced when all three correlations
    match. The type of correlation is not named; the readings are Pearson, the usual meaning of r,
    and Spearman. The number of data sets per value (about 10 for tau and beta in the plot) and the
    parameters held fixed while the others vary are not stated; 10 per value are run as a standard
    choice.
EOF
python tools/claims_check.py claims/cecchini-2023.yaml paper/10.1101-2023.02.14.528595.txt
grep -n -i "rather\|—\|–" claims/cecchini-2023.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/cecchini-2023.yaml'))['claims'];n=len(d)
ids={c['id'] for c in d}
print(n,{k:sum(k in c for c in d) for k in('quote','inferred','statistics','criterion','expected')},sum(len(c.get('statistics',[])) for c in d))
print([x for c in d for x in c.get('depends_on',[]) if x not in ids],[c['id'] for c in d if 'criterion' not in c])
from collections import Counter;print(Counter(c.get('data','dataset') for c in d))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes. Two simulation criteria still use margins I chose myself, so I'm replacing them with comparisons taken from the paper's own wording and plots.

**Agent calls Bash**

```bash
cat > $TMPDIR/v/fix.py <<'E'
p='claims/cecchini-2023.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("  quote: nH = 0, 26 of the 28 participants learned and applied the optimal strategy, i.e.,\n    repeatedly","  quote: For horizon nH = 0, 26 of the 28 participants learned and applied the optimal strategy,\n    i.e., repeatedly")
r("""with tau 39 and sigma 0.005. Reproduced when mean and standard deviation of RT rise with the
    parameter in all four series (Spearman correlation above 0.9 over the values run, a measure
    chosen here because the paper names none); partially reproduced when only the means do.""",
"""with tau 39 and sigma 0.005. The supplement says both "increase consistently". Reproduced when
    mean and standard deviation of RT rise from each axis tick of the figure to the next (tau 40, 60
    and 80; Delta 15, 20, 25 and 30 Hz) in all four series; partially reproduced when only the means
    do.""")
r("""and gives no threshold for "substantial". It compares the curves with those for tau and Delta,
    so the claim is reproduced when, in both series, the range of mean RT over sigma is less than
    half of its range over tau and over Delta in the matching series, a margin chosen here. The
    ranges are reported.""",
"""and gives no threshold for "substantial". It sets the curves beside those for tau and Delta on
    the same axes, so the claim is reproduced when, in both series, mean RT varies less over sigma
    than over tau and than over Delta in the matching series. The three ranges are reported, so
    that the size of any effect of sigma can be seen.""")
open(p,'w').write(s)
E
python $TMPDIR/v/fix.py && python tools/claims_check.py claims/cecchini-2023.yaml paper/10.1101-2023.02.14.528595.txt; rm -rf $TMPDIR/v $TMPDIR/code $TMPDIR/uvc; ls -la scripts .bashrc | head -5; git status --short | grep -v '^??'
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/cecchini-2023.yaml` is written, and the checker reports 0 problems. I did not commit anything.

**Text read**
- I read the full main text, the Methods and the 5-page supplement. The stored file's header calls it the preprint, but it is the published version (Front. Behav. Neurosci. 18:1399394, 2024), under a new title. I did not read any bioRxiv version.
- I read the figures, Tables 1 and 2 and the equations from the PDFs where the text garbles them.
- The linked GitHub repository (commit `067034d`) holds only the model and three stimulus lists. It has no behavioural analysis, mixed-model or fitting code. I did not open the EBRAINS copy of the code or the dataset's data.

**Claims**

| | Count |
|---|---|
| Claims | 37 |
| With a quote | 34 (the other 3 have an `inferred` note) |
| With statistics | 13 (22 tests) |
| With a criterion | 35 (the other 2 rest on expected values) |
| With expected values | 11 |
| Data: dataset / with_inputs / elsewhere | 28 / 3 / 6 |

The `elsewhere` claims are pure model simulations, and the `with_inputs` claims are model fits to participants.

**Left open, with the readings named in the file**
- **Learning rule:** whether the hardest episodes are dropped before or after the 10-episode window is formed, and whether episodes with an error trial count as not optimal or are left out.
- **Session learning time:** nH 1 and 2 episodes only (favoured by the figures), or all episodes.
- **Visual discrimination:** the last 80 episodes, or the last 80 without error trials.
- **Figures 2C and 2D:** the test is not named. The printed F and p fit a linear effect of the stimulus difference (1 and 108, 1 and 138 degrees of freedom). The readings are regression with or without a random intercept per participant. Which horizons count (2C) and mean or median RT (2D) are also open.
- **Mixed models:** the coding of the reversed trial number, the episode numbering, logit or linear, the handling of error trials, and how the learners' slopes were tested. No significance level is stated, so 0.05 is used.
- **Supplementary Figure 1:** how a trial is assigned to a strategy is not described. I name two readings, but they are only what the text loosely allows, and the claim may end as `methods_underspecified`.
- **Supplementary Figure 3:** how to split participants who alternated nH 1 and nH 2.
- **Non-learners:** what counts as "repeatedly" choosing the larger stimulus (75% or 90%).
- **Model:** stimulus scaling, the reward term, the range of k, the block fitted per participant, and how missing learning is scored.

**Inconsistencies in the paper, recorded in the file**
- In Table 2, three estimates in the optimal-choice model have the opposite sign to their t statistics.
- Fitted k is 2.6 and 0.2 in the text but 2.8 and 0.4 in Table 1 (participants 1 and 3).
- Participant 2's learning time is 15 in the text and 14 in Table 1.
- The text says an nH 2 block was fitted for participant 2, but the Figure 9 legend says nH 1.

**Missing for some claims**
- The analysis and fitting code, the questionnaire answers (not mentioned in the archive description) and the random seed of the Figure 8 simulation.
- Confirmation that the dataset numbers its participants as Supplementary Figure 2 does. The file gives the block orders to check this.

## End of run

26 turns, 5 minutes, $2.43 at API prices, result: success.
