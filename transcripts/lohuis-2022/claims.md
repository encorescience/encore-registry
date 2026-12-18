# lohuis-2022 · claims · run 50099487685

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
}
```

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
[... 180 more lines not kept]
```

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
wc -l paper/*.txt; cat papers/datasets/lohuis-2022.yaml 2>/dev/null; grep -rl "Q8R8-24V\|lohuis" papers/ datasets/ 2>/dev/null | head; python tools/claims_check.py --help 2>&1 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.2150-21.2022.txt",
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Methods read so far; the paper says data and code are on request, so there is no linked code. Continuing with the Results.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.2150-21.2022.txt",
 "offset": 700,
 "limit": 750
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.2150-21.2022.txt",
 "offset": 1450,
 "limit": 700
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "extended data\|supplement\|github" paper/*.txt | head; grep -rn -i -A8 "q8r8-24v" --include=*.yaml --include=*.json . 2>/dev/null | grep -v "^./claims" | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "archive: ebrains" claims/*.yaml | head -3; f=$(grep -l "archive: ebrains" claims/*.yaml | head -1); head -40 $f; grep -n "\"enum\"\|\"properties\"" schemas/claims.schema.json | head -30
```

```
claims/nagelhus-2023.yaml
# Claims for Nagelhus, Andersson, Gonzalo Cogno, Moser & Moser (2023), "Object-centered population
# coding in CA1 of the hippocampus", Neuron 111, 2091-2104, on EBRAINS dataset 10.25493/Q0FG-1X8.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-20, protocol
# as stated in docs/protocol.md (pilot-10).
#
# Text read: the version of record (open access, CC BY), from the PDF supplied by a person, as
# extracted to paper/10.1016-j.neuron.2023.04.008.txt: main text, figure legends, STAR Methods and
# the Supplemental information (Supplementary Figures 1 to 8 and Supplementary Table 1). The legend
# of Supplementary Figure 7 is an image in the PDF and is missing from the text; it was read from
# PDF page 46. The CA3 p-values of Supplementary Figure 3F were read from PDF page 35. Supplementary
# Table 1 is garbled in the text (exponents of some p-values are lost); its values were read from PDF
# page 49.
#
# Code read: the paper's code on Zenodo (doi:10.5281/zenodo.7797252, "v1.0"), a snapshot of GitHub
# sebasoa/Object-centered-population-coding at tag v1.0, commit 4e4f5ac. It holds MATLAB functions
# for the object-tuning score (objectTuningScore.m, templateMatchingScore.m,
# shuffledTemplateMatchingScore.m, rateMapData.m, compareThreshold.m) and for the distance decoder
# (distanceDecoder.m, divideTrainingTesting.m, binningSpikeMatrix.m, equalDistanceEdges.m,
# calculateDistanceMap.m, calculateDecodingAccuracy.m), with a rate-map function (calculateRateMap.m,
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,70p claims/nagelhus-2023.yaml; cat schemas/claims.schema.json | python -c "import json,sys; s=json.load(sys.stdin); print(json.dumps(s,indent=1)[:6000])"
```

```
# and Supplementary Figure 8A legends say 14 tetrode sessions (2 rats). Measured variables: spike
# times, position, head direction, object position per trial, cell identity across days (tetrodes),
# recording region (CA1 or CA3) and the proximodistal implant site.
#
# The dataset is described on EBRAINS as "Extracellular unit recordings from CA1/CA3 pyramidal cells
# in rats exploring an open arena with object landmarks" (v1, MATLAB files). Whether it holds the
# control sessions, the CA3 cells, cell identities across days and the implant sites is the
# author's to find.
#
# Methods shared by many claims, with their sources.
#
# Rate maps for single cells (Fig 1 to 2, 7, S2 to S4). Methods, Firing rate maps: 2.5 cm bins,
# spikes over time per bin, Gaussian smoothing with SD 2 bins, only epochs with speed above 2.5 cm/s.
# Spatial correlation (Methods, Spatial correlation and rate overlap): Pearson correlation over bins
# with a value in both maps. Rate overlap: mean rate in the less active trial over that in the more
# active trial. Firing fields (Methods): contours from the peak down to 3 x MAD of all bins, fields
# at least 225 cm2 with a rate of at least 1 Hz. Open: whether the mean rate for rate overlap uses
# all of the trial or only the speed-filtered epochs; readings (a) speed-filtered, (b) whole trial.
# Open (answered 2026-10-21, not given): whether the 1 Hz rule applies to the field's peak (field
# reading a) or to every bin of the field (b, threshold max(3 x MAD, 1 Hz)); the Methods say only
[... 212 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json; s=json.load(open('schemas/claims.schema.json')); print(json.dumps(s['\$defs'],indent=1)); print(json.dumps({k:v for k,v in s['properties'].items() if k not in ('dataset','claims','paper')},indent=1)[:3000])"
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "
import fitz
d=fitz.open('paper/10.1523-jneurosci.2150-21.2022.pdf')
p=d[6]; pix=p.get_pixmap(dpi=110, clip=fitz.Rect(0,0,p.rect.width,p.rect.height*0.62)); pix.save('p7.png')
p=d[4]; pix=p.get_pixmap(dpi=90); pix.save('p5.png')
"; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-jneurosci.2150-21.2022.pdf",
 "pages": "7"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Write**

```json
{
 "file_path": "claims/lohuis-2022.yaml",
 "content": "# Claims for Oude Lohuis, Marchesi, Pennartz & Olcese (2022), \"Functional (ir)Relevance of Posterior\n# Parietal Cortex during Audiovisual Change Detection\", J Neurosci 42(26):5229-5245, on EBRAINS\n# dataset 10.25493/Q8R8-24V. Written by an agent (model \"claude-opus-5-5\", Claude Code, runner\n# \"GitHub Actions\"), 2026-12-17, protocol as stated in docs/protocol.md (pilot-20).\n#\n# Text read: the version of record, from the PDF supplied by a person, as extracted to\n# paper/10.1523-jneurosci.2150-21.2022.txt: main text, Materials and Methods, figure legends and\n# Table 1. The paper has no supplement or Extended Data. The PDF could not be rendered in this run,\n# so figure values that appear only in a panel (the Venn percentages of Figure 3E, bar heights) were\n# not read; claims rest on the text and legends.\n#\n# Code read: none. The paper links no code; it says \"The data and code that support the findings\n# of this study are available from authors M.N.O.L., C.M.A.P. and U.O., on reasonable request.\"\n# Every method below is from the Methods and legends; what they leave open is named in the\n# criterion with the readings the text allows.\n#\n# Data the paper used, as it reports them. 24 male mice (PVcre, and PVcre x Ai9 F1), head-fixed,\n# water-deprived. Task: a drifting grating (1.5 Hz, 0.08 cpd, 70% contrast) and a Shepard tone are\n# presented continuously; a trial is an instantaneous change of grating orientation (visual) or of\n# tone centre frequency (auditory), or no change (catch, 8%; visual 46%, auditory 46%), with a\n# 1500 ms response window; licks to one spout report visual changes and to the other auditory\n# changes (side counterbalanced across mice). Intertrial interval exponential, mean 6 s, 3 to 20 s.\n# Recording sessions used two levels of change per modality (threshold and maximal); psychometric\n# sessions used four or five. Cohorts: multisensory trained (MST, n = 17) and noncontingently\n# exposed (NE, n = 7), rewarded for licks in a hidden window decorrelated from the stimuli. In a\n# subset of sessions 25% of trials were conflict (audiovisual) trials, both spouts rewarded. The\n# last 20 trials of each session (unresponsiveness) are discarded; sessions are excluded for a\n# false alarm rate above 50% or a hit rate of 30% or less on maximal visual or auditory changes.\n# Recordings: 32- or 64-channel NeuroNexus arrays in left PPC (and V1), 32 kHz, Klusta and Phy;\n# single units kept with isolation distance above 10, under 0.1% of spikes within 1.5 ms, and\n# spikes in more than 90 of 100 session bins: 671 PPC neurons from 14 animals over 32 sessions\n# (218 NE, 453 MST). Pupil area from DeepLabCut on 25 Hz video. Optogenetics: ChR2 in PV cells,\n# bilateral 473 nm light through thinned skull, 50% of trials, from stimulus onset to the choice;\n# PPC 10 ms pulses at 20 Hz; V1 variable pulses averaging 20 Hz at 75% duty cycle; separate\n# cohorts for V1 and PPC; 5 animals with PPC inactivation. Measured variables: spike times,\n# lick times and sides, reward times, trial type, amount and identity of change, photostimulation,\n# pupil area, laminar depth of units.\n#\n# The dataset is described on EBRAINS as \"Audio-visual change detection task in mice\", with\n# behaviour, optogenetic silencing of V1 and PPC, muscimol in auditory cortex, multi-area recordings\n# (~3000 neurons) and video. It is a larger deposit than this paper; which of its sessions are this\n# paper's PPC recordings, NE sessions and PPC or V1 inactivation sessions is the author's to find.\n#\n# Statistics. The paper reports Bayes factors (BF) for most tests, with BF > 3 read as support for\n# an effect and BF < 1/3 as evidence of absence (Methods, Statistics). The schema records only\n# p-values and intervals, so Bayesian results are given in the criteria and as expected values,\n# and `statistics` holds the frequentist tests (chi-square, permutation and Wilcoxon tests).\n# The paper says frequentist tests gave \"nearly identical results, except for one statistical test\n# in Figure 8C\".\n#\n# Open details shared by many claims, with the readings named.\n# - Bayesian t-test prior (Methods, Statistics, citing Rouder et al. 2009): the scale of the\n#   Cauchy (JZS) prior is not given. Readings: (a) r = 0.707, the usual default; (b) r = 1, as in\n#   Rouder et al. 2009. Bayesian ANOVA and Bayesian correlation priors are likewise not given; the\n#   standard defaults (JZS, r = 0.5 for fixed effects; stretched beta width 1 for correlation) are\n#   used and named as a standard choice.\n# - Signal detection model (Methods, Behavior: analysis of performance): d' and criterion per\n#   modality from the multialternative detection model of Sridharan et al. 2014, fit to the response\n#   rates of each session; the fitting procedure (likelihood or least squares on rates) is in that\n#   paper and not restated. Readings: (a) maximum likelihood on trial counts; (b) least squares on\n#   response rates.\nschema_version: 2\npaper: doi:10.1523/jneurosci.2150-21.2022\nclaims:\n- id: behavior-reaction-times\n  statement: Trained mice respond quickly, with a median reaction time of 324 ms across all auditory\n    hits and 407 ms across all visual hits.\n  source: Materials and Methods, Audiovisual change detection task, paragraph 3\n  quote: median reaction time was 324 ms across all auditory hits and 407 ms across all visual hits\n  expected:\n  - quantity: median reaction time, all auditory hits\n    value: 324\n    tolerance: 32.4\n    unit: ms\n  - quantity: median reaction time, all visual hits\n    value: 407\n    tolerance: 40.7\n    unit: ms\n  criterion: Reaction time is the time from stimulus change to the first lick on the correct side\n    within the 1500 ms window (Methods). Open which sessions are pooled. Readings (a) all MST\n    sessions after the exclusions of the Methods; (b) all MST sessions with control trials only\n    where photostimulation was used. Reproduced when both medians are within tolerance under one\n    reading.\n- id: behavior-lateralized-licks\n  statement: Mice lateralized their licks well, with 10.5% errors at the visual lick spout and 14.9%\n    errors at the auditory lick spout.\n  source: Results, paragraph 2 (page 7)\n  quote: Mice lateralized their licks well, with occasional licks to the incorrect spout (10.5%\n    errors at the visual lick spout, 14.9% errors at the auditory lick spout)\n  expected:\n  - quantity: error rate at the visual lick spout\n    value: 10.5\n    tolerance: 1.05\n    unit: '%'\n  - quantity: error rate at the auditory lick spout\n    value: 14.9\n    tolerance: 1.49\n    unit: '%'\n  criterion: The paper does not define the denominator. Readings (a) licks (first responses) to the\n    visual spout on auditory trials as a fraction of all first responses to the visual spout on\n    visual and auditory trials, and likewise for the auditory spout; (b) first responses to the\n    visual spout as a fraction of all auditory trials (and to the auditory spout as a fraction of\n    visual trials); (c) as (a) or (b) over the psychometric sessions of Figure 1A only. Reproduced\n    when both values are within tolerance under one reading.\n- id: fig1a-performance-increases-with-change\n  statement: Trained mice selectively report orientation and frequency changes, and their hit rate\n    increases with the amount of change.\n  source: Results, paragraph 1; Figure 1A\n  quote: Trained animals selectively reported both orientation and frequency changes and performance\n    increased as a function of the amount of change\n  criterion: From the psychometric sessions (four or five levels of change per modality), per\n    session the hit rate (correct-spout responses) at each level. Reproduced when, in the majority\n    of MST mice with such sessions, the hit rate at the maximal change exceeds that at the smallest\n    change in both modalities, and correct-spout responses exceed wrong-spout responses at the\n    maximal change in both modalities.\n- id: fig1e-more-responsive-in-trained\n  statement: The fraction of PPC neurons responding to visual changes rises from 5% in NE mice to\n    29.3% in MST mice, and to auditory changes from 31.6% to 39.3%.\n  source: Results, paragraph 3 (page 7); Figure 1D,E\n  quote: the fraction of neurons responding to visual stimuli with changes in firing rate\n    significantly increased from 5% in naive animals to 29.3% in trained animals, and from 31.6% to\n    39.3% for auditory stimuli\n  expected:\n  - quantity: fraction of NE neurons responsive to visual changes\n    value: 5\n    tolerance: 0.5\n    unit: '%'\n  - quantity: fraction of MST neurons responsive to visual changes\n    value: 29.3\n    tolerance: 2.93\n    unit: '%'\n  - quantity: fraction of NE neurons responsive to auditory changes\n    value: 31.6\n    tolerance: 3.16\n    unit: '%'\n  - quantity: fraction of MST neurons responsive to auditory changes\n    value: 39.3\n    tolerance: 3.93\n    unit: '%'\n  criterion: Per neuron (218 NE, 453 MST), a Bayesian paired one-sided t-test of the firing rate\n    from -500 to 0 ms against 0 to 500 ms around stimulus change over trials, one test for an\n    increase and one for a decrease, responsive when BF > 3 (Figure 1E legend). A neuron is counted\n    responsive when it is increased or decreased. Open which trials form a modality's set.\n    Readings (a) all trials of that modality (threshold and maximal, all outcomes); (b) maximal\n    changes only. The prior scale is open (shared readings, above). Reproduced when all four\n    fractions are within tolerance under one reading; partially reproduced when the visual\n    increase from NE to MST holds (claim fig1e-chi2-tests) but some fraction is outside tolerance.\n- id: fig1e-chi2-tests\n  statement: The fractions of PPC neurons with increased or decreased firing to visual changes, and\n    with increased firing to auditory changes, are larger in MST than in NE mice; the fraction with\n    decreased firing to auditory changes is not.\n  source: Figure 1E legend\n  quote: is increased in MST versus NE animals\n  statistics:\n  - about: visual increase, MST against NE\n    test: chi-square two-sample test\n    p: 0.001\n    p_relation: <\n    n: 453 MST and 218 NE neurons\n  - about: visual decrease, MST against NE\n    test: chi-square two-sample test\n    p: 0.003\n    n: 453 MST and 218 NE neurons\n  - about: auditory increase, MST against NE\n    test: chi-square two-sample test\n    p: 0.031\n    n: 453 MST and 218 NE neurons\n  - about: auditory decrease, MST against NE\n    test: chi-square two-sample test\n    p: 0.998\n    n: 453 MST and 218 NE neurons\n  depends_on:\n  - fig1e-more-responsive-in-trained\n  criterion: Responsive neurons as in fig1e-more-responsive-in-trained, separately for increase\n    and decrease. A chi-square test of the 2 x 2 table (cohort by responsive) for each of the four\n    fractions. Open whether a continuity correction was applied; readings (a) without, (b) with\n    Yates correction. Reproduced when, under one reading, the three increases are significant at\n    p < 0.05 with the MST fraction higher, and the auditory decrease is not significant; partially\n    reproduced when two of the three hold.\n- id: fig1f-modulation-amplitude\n  statement: In trained mice, neurons with increased and with decreased firing show a larger\n    amplitude of modulation to visual and auditory changes than in naive mice.\n  source: Figure 1F legend\n  quote: z-scored firing rate for neurons with increased and decreased rate for visual and auditory\n    trials separately shows increased amplitude of modulation for trained versus naive mice\n  depends_on:\n  - fig1e-more-responsive-in-trained\n  criterion: Activity binned at 1 ms, convolved with a Gaussian of 50 ms SD and z-scored to the\n    baseline from -1 to -0.2 s (Methods, Neural data processing), averaged over responsive neurons of\n    each set. The paper gives no test. Reproduced when the mean z-scored rate from 0 to 500 ms is\n    further from zero in MST than in NE for at least three of the four sets (visual increase,\n    visual decrease, auditory increase, auditory decrease).\n- id: fig2-no-laterality\n  statement: The rise in responsive PPC neurons in trained mice does not depend on which lick spout\n    is contralateral to the recorded hemisphere.\n  source: Results, paragraph 3 (page 7); Figure 2E\n  quote: The rise in the fraction of significantly responsive neurons was not significantly\n    different based on laterality\n  statistics:\n  - about: contralateral to auditory spout, visual decrease\n    test: chi-square two-sample test\n    p: 0.0149\n  - about: contralateral to auditory spout, auditory increase\n    test: chi-square two-sample test\n    p: 0.018\n  - about: contralateral to auditory spout, auditory decrease\n    test: chi-square two-sample test\n    p: 0.424\n  - about: contralateral to visual spout, auditory decrease\n    test: chi-square two-sample test\n    p: 0.143\n  expected:\n  - quantity: Bayes factor, contralateral against ipsilateral rise in responsive fraction\n    value: 0.35\n    tolerance: 0.035\n  depends_on:\n  - fig1e-chi2-tests\n  criterion: MST neurons split by the modality-side pairing of their mouse (PPC is in the left\n    hemisphere), and the tests of fig1e-chi2-tests repeated per group against all NE neurons\n    (Figure 2C,D; the visual increase and, for the visual group, visual decrease and auditory\n    increase have p < 0.001). For Figure 2E, the rise (MST minus NE) of each of the 8 fractions\n    (2 modalities x increase or decrease x 2 pairings) is labelled contralateral or ipsilateral by\n    whether that modality's spout is on the right; a Bayesian t-test of contralateral against\n    ipsilateral rises (n = 8 fractions). Open whether paired or unpaired; readings (a) paired by\n    modality and direction, (b) unpaired. A claim of absence: reproduced when BF < 3 (the test\n    does not find the effect) and the six significant chi-square results of Figure 2C,D hold at\n    p < 0.05 with the auditory decreases not significant; BF is reported either way.\n- id: fig3-encoding-model-fit\n  statement: A kernel-based encoding model explains on average 46.1% of the trial-averaged and 11.6%\n    of the trial-to-trial firing rate variance of PPC neurons from 0 to 500 ms after stimulus.\n  source: Results, Sensory and behavioral correlates are heterogeneously distributed across single\n    parietal neurons, paragraph 1\n  quote: This model accurately predicted single neuron firing rates (Fig. 3A, dashed lines),\n    explaining on average 46.1% of trial-averaged and 11.6% of trial-to-trial firing rate variance\n    during 0-500 ms after stimulus\n  expected:\n  - quantity: mean explained variance, trial-averaged\n    value: 46.1\n    tolerance: 4.61\n    unit: '%'\n  - quantity: mean explained variance, single trials\n    value: 11.6\n    tolerance: 1.16\n    unit: '%'\n  criterion: The model of the Methods (Single-neuron encoding model). Spikes in 25 ms bins\n    convolved with a Gaussian of 50 ms SD, -0.5 to 2 s around stimulus change, trials concatenated.\n    Predictors as raised-cosine kernels; per combination of orientation or frequency and amount of\n    change, 2 kernels of 100 ms SD over 0 to 200 ms and 10 kernels of 200 ms SD over 0 to 2000 ms;\n    reward 10 kernels over 0 to 2000 ms after change in hit trials (visual and auditory) and 10\n    over -500 to 1500 ms around reward; licks 3 kernels over -200 to 400 ms per side; z-scored pupil\n    area at offsets 0, -800 and -400 ms; three binary history predictors over the trial (previous\n    modality, reward, choice); trial number. Poisson GLM with glmnet, elastic net alpha 0.95, 5-fold\n    cross-validation, lambda the largest within 1 SE of the minimum error. Cross-validated EV over\n    single-trial bins, and over the concatenated averages of visual and auditory hits and misses.\n    Open, with readings. (1) The kernel spacing (centres evenly spread over each span is the\n    standard choice). (2) Which neurons: the legend of Figure 3G says N = 483, while Figure 1\n    counts 453 MST neurons; readings (a) all MST neurons, (b) MST neurons of sessions with pupil\n    video. (3) Whether EV is restricted to 0 to 500 ms: the Results say so; readings (a) EV over\n    bins from 0 to 500 ms only, (b) model fit on -0.5 to 2 s and EV computed on 0 to 500 ms. EV is\n    1 minus residual variance over total variance (a standard choice). Reproduced when both means\n    are within tolerance under one reading.\n- id: fig3d-variance-by-predictor\n  statement: The trial-to-trial variance explained is shared by visual (12.1%) and auditory (23.4%)\n    stimulus features, reward (37.6%), licking (7.8%), pupil size (16.3%) and trial history (2.9%),\n    and differs between predictor groups.\n  source: Results, Sensory and behavioral correlates are heterogeneously distributed across single\n    parietal neurons, paragraph 1; Figure 3D\n  quote: This trial-to-trial variance was jointly explained by visual (12.1%) and auditory (23.4%)\n    stimulus features, as well as reward (37.6%), licking movement (7.8%), pupil size (16.3%), and\n    trial history (stimulus, choice, and reward on the previous trial; 2.9%)\n  depends_on:\n  - fig3-encoding-model-fit\n  expected:\n  - quantity: share of explained variance, visual\n    value: 12.1\n    tolerance: 1.21\n    unit: '%'\n  - quantity: share of explained variance, auditory\n    value: 23.4\n    tolerance: 2.34\n    unit: '%'\n  - quantity: share of explained variance, reward\n    value: 37.6\n    tolerance: 3.76\n    unit: '%'\n  - quantity: share of explained variance, licking\n    value: 7.8\n    tolerance: 0.78\n    unit: '%'\n  - quantity: share of explained variance, pupil size\n    value: 16.3\n    tolerance: 1.63\n    unit: '%'\n  - quantity: share of explained variance, trial history\n    value: 2.9\n    tolerance: 0.29\n    unit: '%'\n  criterion: Per neuron and predictor group, the single-trial EV of the prediction from that group's\n    weights alone (Methods), 0 to 500 ms after change. The percentages sum to 100.1, so they are\n    read as each group's share of the summed group EV. Readings (a) share of the sum of the mean\n    group EVs over neurons; (b) mean over neurons of each neuron's shares. A Bayesian ANOVA with\n    predictor group as factor (BF = 7.9e13 in the paper). Reproduced when, under one reading, all\n    six shares are within tolerance and the ANOVA gives BF > 3; partially reproduced when the\n    ranking reward > auditory > pupil > visual > licking > history holds but some share is outside\n    tolerance.\n- id: fig3e-mixed-selectivity\n  statement: Visual, auditory and reward encoding are mixed across PPC neurons, with some neurons\n    encoding one variable and others two or all three.\n  source: Results, Sensory and behavioral correlates are heterogeneously distributed across single\n    parietal neurons, paragraph 1; Figure 3E,F\n  quote: We found a mixed profile, with some neurons coding a single variable, while other neurons\n    encoded two or all three of these variables simultaneously\n  depends_on:\n  - fig3-encoding-model-fit\n  criterion: A neuron encodes a variable when the single-trial EV of that group exceeds the 99th\n    percentile of EV computed against 1000 trial shuffles (Methods). Reproduced when every one of\n    the seven Venn regions (visual, auditory, reward alone and in each combination) holds at least\n    one neuron, and at least 5% of neurons encode two or more of the three.\n- id: fig3h-joint-encoding-above-chance\n  statement: Fewer neurons than expected by chance encode auditory features alone (14%) or reward\n    alone (11%), and more than expected encode all three variables (11%).\n  source: Figure 3H legend\n  quote: The fractions of neurons exclusively encoding auditory stimulus features (14%) or reward\n    (11%) were significantly lower than shuffled, while the percentage of neurons encoding all three\n    variables (11%) was higher than that expected based on a random distribution\n  depends_on:\n  - fig3e-mixed-selectivity\n  expected:\n  - quantity: neurons encoding auditory only\n    value: 14\n    tolerance: 1.4\n    unit: '%'\n  - quantity: neurons encoding reward only\n    value: 11\n    tolerance: 1.1\n    unit: '%'\n  - quantity: neurons encoding visual, auditory and reward\n    value: 11\n    tolerance: 1.1\n    unit: '%'\n  criterion: The labels of each variable are shuffled across neuron indices relative to each other\n    1000 times and the Venn regions recomputed (Methods). The Methods give a two-sided test at the\n    2.5 and 97.5 percentiles; the Figure 3H legend gives the 1 and 99 percentiles. Readings (a) 2.5\n    and 97.5, (b) 1 and 99. Reproduced when the three percentages are within tolerance and,\n    under one reading, the auditory-only and reward-only regions fall below and the triple region\n    above the shuffle bounds.\n- id: fig4-decoding-sessions\n  statement: PPC population activity suffices to decode the presence of an auditory change (12 of 14\n    sessions), a visual change (8 of 14), the modality of the change (13 of 14) and reward (14 of\n    14), and the postchange orientation (5 of 13) and tone frequency (5 of 11) in a subset.\n  source: Results, Structure and content of parietal ensemble activity, paragraph 1; Figure 4B,E,H\n  quote: found that PPC activity sufficed to decode the presence of a sensory change (Fig. 4A-C;\n    significant decoding in 12 of 14 sessions for audition, 8 of 14 for vision), as well as the\n    sensory modality of this change\n  expected:\n  - quantity: sessions with significant decoding, auditory against catch\n    value: 12\n    tolerance: 1.2\n  - quantity: sessions with significant decoding, visual against catch\n    value: 8\n    tolerance: 0.8\n  - quantity: sessions with significant decoding, visual against auditory\n    value: 13\n    tolerance: 1.3\n  - quantity: sessions with significant decoding, rewarded against unrewarded\n    value: 14\n    tolerance: 1.4\n  - quantity: sessions with significant decoding, postchange orientation\n    value: 5\n    tolerance: 0.5\n  - quantity: sessions with significant decoding, postchange frequency\n    value: 5\n    tolerance: 0.5\n  criterion: Methods, Population decoding analysis. Sessions with at least 15 neurons and 15 trials\n    per class; spike counts per neuron in the bin from 0 to 0.5 s after change; random forest with\n    200 trees (scikit-learn), 5 x 5 stratified cross-validation; 300 label permutations; a\n    session is significant when the fraction of shuffled accuracies larger than the observed one is\n    below 0.05 (Figure 4B and 4E legends). Presence and modality contrasts use maximal changes only;\n    orientation and frequency decoding group the four postchange stimuli into two pairs (AB against\n    CD, Table 1) on trials that change from one pair to the other. Open, with readings. (1) The\n    trials of the reward contrast: (a) all visual and auditory trials, hits against non-hits; (b)\n    all trials including catch. (2) Which sessions enter: the counts total 14 (13 and 11 for\n    stimulus identity), and the session filter alone fixes them. (3) Rewarded trials are hits\n    (Methods, Single-neuron encoding model). Each count is a session count, so a tolerance of\n    one session is used in place of 10% for counts of 8 and 5 (rounded up); reproduced when, under\n    one reading, all six counts are within one session of the paper's, given the number of eligible\n    sessions found.\n- id: table1-decoding-accuracy\n  statement: At 0 to 0.5 s after change, the median decoding accuracies are 0.741 for auditory\n    against catch, 0.665 for visual against catch, 0.697 for modality, 0.734 for reward, 0.647 for\n    postchange frequency and 0.590 for postchange orientation, against shuffled accuracies of 0.603,\n    0.588, 0.503, 0.548, 0.528 and 0.527.\n  source: Table 1\n  inferred: Numbers from Table 1 (medians and interquartile ranges over sessions); no sentence\n    states them.\n  depends_on:\n  - fig4-decoding-sessions\n  expected:\n  - quantity: median accuracy, auditory against catch\n    value: 0.741\n    tolerance: 0.035\n  - quantity: median accuracy, visual against catch\n    value: 0.665\n    tolerance: 0.031\n  - quantity: median accuracy, visual against auditory\n    value: 0.697\n    tolerance: 0.040\n  - quantity: median accuracy, rewarded against unrewarded\n    value: 0.734\n    tolerance: 0.046\n  - quantity: median accuracy, postchange frequency\n    value: 0.647\n    tolerance: 0.07\n  - quantity: median accuracy, postchange orientation\n    value: 0.590\n    tolerance: 0.042\n  criterion: As fig4-decoding-sessions. Tolerance is half the paper's interquartile range for each\n    median (the stated spread). Reproduced when at least five of the six medians are within\n    tolerance and every observed median exceeds the shuffled median.\n- id: fig4i-decision-before-response\n  statement: Rewarded and unrewarded trials can be decoded from PPC activity about 250 ms before the\n    first lick.\n  source: Results, Structure and content of parietal ensemble activity, paragraph 1; Figure 4I\n  quote: population activity sufficed to decode the animal's decision (Fig. 4F,I,J, significant in\n    14 of 14 sessions for reward), already ;250 ms before reaction time\n  statistics:\n  - test: Wilcoxon signed-rank test across recordings, Benjamini-Yekutieli corrected\n    p: 0.05\n    p_relation: <\n    corrected: Benjamini-Yekutieli\n  expected:\n  - quantity: time at which decoding reaches half of its maximum, relative to the first lick\n    value: -0.25\n    tolerance: 0.05\n    unit: s\n  criterion: Trials aligned to the first lick at least 100 ms after change; 100 ms windows moved\n    by 50 ms; decoder as in fig4-decoding-sessions; accuracy minus the mean shuffled accuracy;\n    per time point a Wilcoxon signed-rank test across sessions against 0, Benjamini-Yekutieli\n    corrected at 0.05 (Methods; the Figure 4A legend says p < 0.01, a second reading). Unrewarded\n    trials have no first lick in the window; open how they are aligned. Readings (a) to the first\n    lick of the response window when there is one, misses excluded; (b) to a lick of the same\n    latency drawn from hit trials. Reproduced when the half-maximum time is within one 50 ms step of\n    -0.25 s and corrected decoding is significant before 0 s.\n- id: fig5-tca-components\n  statement: Unsupervised tensor component analysis finds latent components of PPC activity\n    expressed selectively in auditory, visual and hit trials, with auditory components peaking\n    first, then visual, then decision components.\n  source: Results, Structure and content of parietal ensemble activity, paragraph 2; Figure 5B,C\n  quote: This analysis showed that the distributed patterns of task-related neuronal activity were\n    well described by latent components that closely corresponded to auditory and visual responses\n    and decision-related behavior\n  criterion: Methods, Tensor component analysis. Sessions with at least 15 neurons, rank 8;\n    components expressed in under 20% of units or under 20% of trials removed; per component the\n    AUC of its trial factors for auditory against catch, visual against catch and correct against\n    incorrect, with a permutation p-value; a component is labelled by its highest AUC when p <\n    0.05. Open, with readings. (1) The decomposition: (a) nonnegative CP (tensortools, Williams et\n    al. 2018), (b) unconstrained CP. (2) The tensor: neurons x time x trials of binned rates, time\n    window and binning as in Figure 5A (-0.5 to 1.5 s is a standard choice). (3) What \"expressed\"\n    means: a factor entry above a fraction of its maximum; readings (a) above 10% of the maximum,\n    (b) above the mean. (4) The number of permutations (1000 is the standard choice). Reproduced\n    when, under one reading, components significant for each of the three contrasts are found in\n    at least half of the sessions and the peak of the mean time factor of auditory components\n    precedes that of visual components, which precedes that of hit components.\n- id: fig6-ppc-silencing-effective\n  statement: Photostimulation of PV interneurons inhibits most PPC neurons (95 inhibited, 39\n    excited), excited neurons have narrower waveforms, inhibition is weaker in the deepest layers,\n    and V1 activity rises slightly during PPC photostimulation.\n  source: Results, Sensory and task-related representations in PPC are not required for task\n    performance, paragraph 1; Figure 6E,F,H\n  quote: photostimulation excited a fraction of PPC neurons (putative ChR2-expressing PV cells) while\n    effectively suppressing ongoing activity (Fig. 6D-F). Optogenetic inactivation was less powerful\n    in the deepest layers\n  expected:\n  - quantity: PPC neurons inhibited by photostimulation\n    value: 95\n    tolerance: 9.5\n  - quantity: PPC neurons excited by photostimulation\n    value: 39\n    tolerance: 3.9\n  - quantity: peak-to-trough delay, inhibited neurons\n    value: 0.81\n    tolerance: 0.081\n    unit: ms\n  - quantity: peak-to-trough delay, excited neurons\n    value: 0.70\n    tolerance: 0.070\n    unit: ms\n  - quantity: Cohen's d, V1 activity during PPC photostimulation against baseline\n    value: 0.41\n    tolerance: 0.041\n  criterion: Per neuron recorded in PPC during photostimulation, the firing rate on\n    photostimulation trials as a percentage of baseline (Figure 6F). How a neuron is labelled\n    inhibited or excited is not given; readings (a) a Bayesian t-test of rate on photostimulated\n    against control trials with BF > 3 and the sign of the change, (b) any decrease or increase\n    of the rate. The legend of Figure 6E gives 90 against 38 neurons and Figure 6F 95 against 39;\n    both are allowed. Waveform peak-to-trough delays compared by a Bayesian t-test (BF = 4.47);\n    V1 neurons during PPC photostimulation against baseline by a Bayesian t-test (n = 213, BF =\n    4.08). Reproduced when, under one reading, the counts are within tolerance, excited neurons\n    have the shorter delay with BF > 3, the mean PPC modulation is smaller (closer to 100%) in the\n    deepest third of depths than above, and V1 shows a rise with BF > 3.\n- id: fig7a-v1-inactivation-impairs-vision\n  statement: Bilateral V1 inactivation reduces visual detection performance (d') at threshold and\n    maximal changes, with no effect on auditory performance.\n  source: Results, Sensory and task-related representations in PPC are not required for task\n    performance, paragraph 2; Figure 7A,B\n  quote: Bilateral inactivation of V1 strongly reduced detection of visual orientation changes, but\n    not auditory frequency changes\n  expected:\n  - quantity: Cohen's d, visual d', threshold, control against V1 inactivation\n    value: 1.162\n    tolerance: 0.116\n  - quantity: Cohen's d, visual d', maximal, control against V1 inactivation\n    value: 1.251\n    tolerance: 0.125\n  criterion: Per session (19 V1 sessions), d' per modality and difficulty from the signal detection\n    model fit separately to control and photostimulated trials (shared readings, above); Bayesian\n    paired t-tests, control against photostimulation. Reproduced when both visual tests give BF >\n    3 with lower d' under photostimulation (paper, BF = 135.55 and 593.51) and both auditory tests\n    give BF < 3 (paper, BF = 0.49 and 0.30).\n- id: fig7a-ppc-inactivation-no-effect\n  statement: Bilateral PPC inactivation does not affect visual or auditory detection performance\n    (d') at threshold or maximal changes, with evidence for the absence of an effect.\n  source: Results, Sensory and task-related representations in PPC are not required for task\n    performance, paragraph 2; Figure 7A,C\n  quote: Surprisingly, optogenetic silencing of PPC had significant effects on neither visual nor\n    auditory change detection, with evidence for the absence of an effect\n  expected:\n  - quantity: BF, visual d' threshold, control against PPC inactivation\n    value: 0.34\n    tolerance: 0.034\n  - quantity: BF, visual d' maximal\n    value: 0.30\n    tolerance: 0.030\n  - quantity: BF, auditory d' threshold\n    value: 0.27\n    tolerance: 0.027\n  - quantity: BF, auditory d' maximal\n    value: 0.32\n    tolerance: 0.032\n  criterion: As fig7a-v1-inactivation-impairs-vision, on the 15 PPC sessions. A claim of absence,\n    judged on the paper's test: reproduced when none of the four Bayesian paired t-tests gives BF\n    > 3, not reproduced when any does. Whether each BF is below 1/3 (the paper's evidence of\n    absence) and the Cohen's d values (paper -0.197, -0.110, -0.178, 0.417) are reported either\n    way; a frequentist paired t-test is shown as a variant.\n- id: fig7d-reaction-times-unchanged\n  statement: PPC inactivation does not affect reaction times (auditory hits 257 against 238 ms,\n    visual hits 391 against 392 ms).\n  source: Figure 7D legend\n  quote: PPC inactivation did not affect reaction times\n  expected:\n  - quantity: median reaction time, auditory hits, control\n    value: 257\n    tolerance: 25.7\n    unit: ms\n  - quantity: median reaction time, auditory hits, photostimulation\n    value: 238\n    tolerance: 23.8\n    unit: ms\n  - quantity: median reaction time, visual hits, control\n    value: 391\n    tolerance: 39.1\n    unit: ms\n  - quantity: median reaction time, visual hits, photostimulation\n    value: 392\n    tolerance: 39.2\n    unit: ms\n  criterion: Reaction times of hits pooled over PPC inactivation sessions (1454 against 915\n    auditory, 1115 against 735 visual trials), compared by a Bayesian t-test over trials (paper,\n    BF = 0.033 and 0.016). A claim of absence: reproduced when neither test gives BF > 3, not\n    reproduced when one does; the medians are checked against tolerance and reported.\n- id: fig7f-no-relation-to-criterion\n  statement: The change in d' with PPC inactivation is not related to the criterion for visual or\n    auditory report.\n  source: Figure 7F legend\n  quote: The change in d9 by PPC inactivation was not related to the threshold for visual or\n    auditory report\n  expected:\n  - quantity: correlation, visual\n    value: -0.06\n    tolerance: 0.1\n  - quantity: correlation, auditory\n    value: 0.01\n    tolerance: 0.1\n  criterion: Per PPC session, change in d' (photostimulation minus control) against the control\n    criterion, per modality; Bayesian Pearson correlation (paper, BF = 0.18 and 0.17). Open whether\n    d' and criterion pool threshold and maximal changes; readings (a) one point per session and\n    difficulty, (b) one per session averaged over difficulty. A claim of absence: reproduced when\n    neither correlation gives BF > 3. Tolerance 0.1 in r, since 10% of values near zero is not\n    meaningful.\n- id: fig8-psychometric-unaffected\n  statement: In sessions with four levels of change, PPC inactivation leaves hit rates and the\n    psychometric parameters (d', sensitivity, threshold, criterion) without evidence of an effect.\n  source: Results, Sensory and task-related representations in PPC are not required for task\n    performance, paragraph 3; Figure 8A-C\n  quote: when we inactivated PPC at various levels of auditory and visual stimulus difficulty\n    levels, hit rates were unaffected (Fig. 8A). We fit each session with a psychometric version of\n    our signal detection model and found no evidence for an effect\n  criterion: Nine sessions; per session and condition (control, photostimulation) the\n    psychometric model of Equation 1 (d'max, n, s50 and a criterion per modality, 8 parameters)\n    fit to response rates; Bayesian paired t-tests per parameter. The text names d', sensitivity,\n    threshold and criterion; the mapping of d'max, n and s50 onto these names is open (readings\n    (a) d' = d'max, sensitivity = n, threshold = s50; (b) sensitivity = d'max, d' = d' at the\n    threshold change). A claim of absence, judged on the paper's test: reproduced when no\n    parameter, under one mapping, gives BF > 3 (paper, largest BF = 2.108). The paper notes the\n    frequentist test showed a slight effect on the auditory threshold; that test is shown as a\n    variant.\n- id: fig9b-history-predicts-choice\n  statement: A multinomial model of choice shows that trial number and sensory, reward and choice\n    history each predict choice better than a null model, and the current stimulus improves\n    prediction most.\n  source: Results, Behavioral choice is history-dependent, but this effect is not dependent on PPC,\n    paragraph 1; Figure 9B\n  quote: Relative to a null model, including sensory history improved model performance slightly,\n    while including reward history and choice history had larger effects\n  expected:\n  - quantity: Cohen's d, sensory evidence model against null\n    value: 4.25\n    tolerance: 0.425\n  - quantity: Cohen's d, choice history model against null\n    value: 3.51\n    tolerance: 0.351\n  - quantity: Cohen's d, reward history model against null\n    value: 1.27\n    tolerance: 0.127\n  criterion: Methods, Behavior, regression model of choice. Per animal (17), all sessions\n    concatenated; multinomial logistic regression (lick visual, lick auditory, no lick as\n    reference) with glmnet, elastic net alpha 0.95, threefold cross-validation; regressors as\n    listed in Figure 9A (log amount of change for current and previous stimuli, previous reward per\n    spout, side of last lick, trial number, a random predictor in the null model). Performance is\n    the fraction of held-out trials whose most probable choice is the actual one. Open: lambda is\n    \"maximized while not decreasing cross-validated performance\"; readings (a) the largest lambda\n    within 1 SE of the best (lambda_1se), (b) the largest lambda whose accuracy equals the best.\n    Bayesian paired t-tests of each model against the null over animals. Reproduced when models 2\n    to 6 all exceed the null with BF > 3 and the sensory evidence model has the largest gain.\n- id: fig9c-choice-weights\n  statement: In the full choice model, trial number has a small negative weight, the current\n    stimuli strong positive weights, sensory history a slight negative weight and previous reward a\n    positive weight, and the previous choice weights indicate that mice repeat their choice.\n  source: Results, Behavioral choice is history-dependent, but this effect is not dependent on PPC,\n    paragraph 2; Figure 9C\n  quote: Trial number had a small negative weight on both lick probabilities, in line with growing\n    satiety. The other weights were modality-specific\n  depends_on:\n  - fig9b-history-predicts-choice\n  criterion: Weights of model 8, per animal, for the auditory and visual choice. Reproduced when the\n    mean over animals has the sign the paper states for trial number (negative, both), the current\n    stimulus of each modality on its own choice (positive), previous reward at a spout on that\n    spout's choice (positive), and the last-lick regressor with opposite signs on the two choices\n    such that the last spout is favoured; sensory history is reported.\n- id: fig9d-h-history-not-ppc-dependent\n  statement: PPC inactivation does not change how current sensory information or trial history\n    affect choice, tested in four ways.\n  source: Results, Behavioral choice is history-dependent, but this effect is not dependent on PPC,\n    paragraph 3; Figure 9D-H\n  quote: found no evidence for effects of PPC inactivation on how sensory information of the current\n    trial is used, nor how trial history affects behavior\n  depends_on:\n  - fig9b-history-predicts-choice\n  criterion: In the 5 PPC inactivation animals, Bayesian t-tests over animals of (D) model 7 against\n    model 9, (E) model 8 against model 10, (F) a model trained on control trials tested on control\n    against photostimulated trials, (G) model 8 trained and tested on control against on\n    photostimulated trials, (H) the summed motor and reward weights under (G). A claim of absence:\n    reproduced when none of the five tests gives BF > 3 (paper BF 0.643, 0.397, 0.437, 0.582,\n    0.436); the effect sizes are reported.\n- id: fig10-conflict-choice-unchanged\n  statement: In audiovisual conflict trials, PPC inactivation does not change the fraction of\n    auditory or visual choices, nor reaction times.\n  source: Results, Behavioral choice is history-dependent, but this effect is not dependent on PPC,\n    paragraph 4; Figure 10B,C\n  quote: In contrast to Song et al. (2017), who found that PPC inactivation shifted behavioral choice\n    from auditory to visual report, we observed no such effect\n  expected:\n  - quantity: Cohen's d, auditory choice fraction, control against photostimulation\n    value: 0.21\n    tolerance: 0.021\n  - quantity: median reaction time, auditory choice, control\n    value: 253\n    tolerance: 25.3\n    unit: ms\n  - quantity: median reaction time, visual choice, control\n    value: 368\n    tolerance: 36.8\n    unit: ms\n  criterion: Per PPC session with conflict trials (15), the fraction of conflict trials with a first\n    lick to the auditory spout, and to the visual spout, on control and photostimulated trials;\n    Bayesian paired t-tests (paper BF 0.289 and 0.30). Reaction times over trials by Bayesian\n    t-tests (paper BF 0.018 and 0.018). Open whether the fractions are of all conflict trials or of\n    responded conflict trials; both are readings. A claim of absence: reproduced when none of the\n    four tests gives BF > 3; effect sizes reported.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/lohuis-2022.yaml paper/10.1523-jneurosci.2150-21.2022.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n ': [^ ].*: ' claims/lohuis-2022.yaml | grep -v '^\s*[0-9]*:#' | grep -v ':#'
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -nE '^ {4,}[^-#].*: ' claims/lohuis-2022.yaml | grep -vE '^[0-9]+: +(- )?[a-z_]+: '
```

```
225:    modality and direction, (b) unpaired. A claim of absence: reproduced when BF < 3 (the test
256:    standard choice). (2) Which neurons: the legend of Figure 3G says N = 483, while Figure 1
258:    video. (3) Whether EV is restricted to 0 to 500 ms: the Results say so; readings (a) EV over
381:    trials of the reward contrast: (a) all visual and auditory trials, hits against non-hits; (b)
382:    all trials including catch. (2) Which sessions enter: the counts total 14 (13 and 11 for
456:    0.05. Open, with readings. (1) The decomposition: (a) nonnegative CP (tensortools, Williams et
457:    al. 2018), (b) unconstrained CP. (2) The tensor: neurons x time x trials of binned rates, time
541:    judged on the paper's test: reproduced when none of the four Bayesian paired t-tests gives BF
569:    BF = 0.033 and 0.016). A claim of absence: reproduced when neither test gives BF > 3, not
587:    difficulty, (b) one per session averaged over difficulty. A claim of absence: reproduced when
603:    threshold change). A claim of absence, judged on the paper's test: reproduced when no
630:    the fraction of held-out trials whose most probable choice is the actual one. Open: lambda is
688:    responded conflict trials; both are readings. A claim of absence: reproduced when none of the
```

**Agent**

Several criteria have colon-space inside plain scalars; replacing those with semicolons.

**Agent calls Bash**

```bash
sed -i -E '225s/: /; /g;256s/: /; /g;258s/: /; /g;381s/: /; /g;382s/: /; /g;456s/: /; /g;457s/: /; /g;541s/: /; /g;569s/: /; /g;587s/: /; /g;603s/: /; /g;630s/: /; /g;688s/: /; /g' claims/lohuis-2022.yaml
grep -nE '^ +(- )?[a-z_]+: .*: ' claims/lohuis-2022.yaml; python tools/claims_check.py claims/lohuis-2022.yaml paper/10.1523-jneurosci.2150-21.2022.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import re
p='claims/lohuis-2022.yaml'
L=open(p).read().split('\n')
for i,l in enumerate(L):
    if l.lstrip().startswith('#'): continue
    m=re.match(r'^(\s*(- )?[a-z_]+: )(.*)$',l)
    body=m.group(3) if m else l
    if ': ' in body:
        print(i+1,l); L[i]=(m.group(1) if m else '')+body.replace(': ','; ')
open(p,'w').write('\n'.join(L))
E
python tools/claims_check.py claims/lohuis-2022.yaml paper/10.1523-jneurosci.2150-21.2022.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 455,462p claims/lohuis-2022.yaml; sed -i '459s/^    means: /    means; /' claims/lohuis-2022.yaml; python tools/claims_check.py claims/lohuis-2022.yaml paper/10.1523-jneurosci.2150-21.2022.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -nE '[^ ]:$' claims/lohuis-2022.yaml | grep -vE '^[0-9]+:\s*(- )?[a-z_]+:$'
```

```
662:    photostimulated trials, (H) the summed motor and reward weights under (G). A claim of absence:
```

**Agent calls Bash**

```bash
sed -i '662s/absence:$/absence;/' claims/lohuis-2022.yaml; python tools/claims_check.py claims/lohuis-2022.yaml paper/10.1523-jneurosci.2150-21.2022.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "—\|rather" claims/lohuis-2022.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/lohuis-2022.yaml'));c=d['claims'];print(sum('criterion' in x for x in c), sum('statistics' in x for x in c), sum('expected' in x for x in c))"; git status --short
```

```
25 3 17
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/lohuis-2022.yaml
?? scripts
```

**Agent**

I wrote `claims/lohuis-2022.yaml`. The quote checker passes: 25 claims, 24 quotes, 9 statistical values, 0 problems. Nothing is committed.

**Text read.** The version of record (J Neurosci 42(26):5229–5245), from the supplied PDF's text: main text, Methods, figure legends and Table 1. The paper has no supplement or Extended Data. It links no code; it says code and data are "available ... on reasonable request", so all methods come from the Methods and legends. The PDF could not be rendered here (no poppler), so numbers shown only inside figure panels were not read. That includes the Venn percentages of Fig. 3E; Fig. 3H's legend gives the three numbers the claim needs.

**Counts.**
- 25 claims; 24 have quotes and one is marked `inferred` (the Table 1 accuracies).
- All 25 have a criterion and 17 have expected values.
- 3 claims carry `statistics`, 9 values in all: the chi-square tests of Fig. 1E and 2C,D, and the corrected Wilcoxon test of Fig. 4I. The paper reports nearly every other test as a Bayes factor. The schema only takes p-values or intervals, so those Bayes factors and Cohen's d values are in the criteria and expected values.
- Claims cover: behaviour, responsive fractions in trained versus naive mice (Fig. 1–2), the encoding model (Fig. 3), decoding (Fig. 4, Table 1), TCA (Fig. 5), the check that silencing worked (Fig. 6), V1 and PPC inactivation (Fig. 7–8), the choice model (Fig. 9) and conflict trials (Fig. 10). The six PPC-inactivation results are claims of absence, judged on the paper's Bayesian tests.

**Open details and the readings named for each:**
- **Bayesian t-test prior scale:** r = 0.707 or r = 1. The Bayesian ANOVA and correlation use standard defaults, named as such.
- **Signal detection model fit:** maximum likelihood on counts, or least squares on response rates.
- **Error-rate denominator (10.5% / 14.9%):** three readings.
- **Pooling for the 324 / 407 ms reaction times:** all trained-mouse sessions, or control trials only in inactivation sessions.
- **Trials for counting a neuron as responsive (Fig. 1E):** all trials of the modality, or maximal changes only.
- **Continuity correction in the chi-square tests:** with or without.
- **Fig. 2E t-test:** paired or unpaired.
- **Encoding model:**
  - Neuron set: Fig. 3G says N = 483, but Fig. 1 counts 453 trained neurons.
  - EV window: fit on −0.5 to 2 s with EV taken on 0–500 ms, or EV over 0–500 ms bins only.
  - Kernel spacing: a standard choice.
- **Fig. 3D shares:** two ways of averaging.
- **Shuffle bounds for joint encoding:** 2.5/97.5 percentiles (Methods) or 1/99 (Fig. 3H legend).
- **Trials for the reward decoding contrast:** with or without catch trials.
- **First-lick alignment of unrewarded trials (Fig. 4I):** two readings. The significance level is 0.05 in the Methods and 0.01 in the legend.
- **TCA:**
  - Decomposition: nonnegative or unconstrained.
  - Meaning of "expressed in" for the 20% filter: two readings.
  - Tensor time window and number of permutations: standard choices.
- **Labelling neurons as inhibited or excited (Fig. 6):** two readings. The counts also differ between legends: 90/38 in Fig. 6E and 95/39 in Fig. 6F.
- **Fig. 7F points:** per session and difficulty, or per session.
- **Fig. 8 psychometric parameters:** how d'max, n and s50 map onto the named d', sensitivity and threshold.
- **Choice-model lambda rule:** lambda_1se, or the largest lambda with equal accuracy.
- **Conflict-trial choice fractions:** of all trials, or of trials with a response.

**Missing from the paper.**
- No analysis code, so every method detail above comes from the Methods or is open.
- No figure-panel values could be read from the PDF.
- The paper does not say which sessions of the much larger EBRAINS deposit (about 3000 neurons, muscimol experiments) are its PPC, naive-mouse and inactivation sessions; the file leaves that for the author to find.

## End of run

25 turns, 4 minutes, $1.82 at API prices, result: success.
