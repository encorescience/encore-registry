# lensj-2024 · claims · run 50999876598

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper claims | head -50; wc paper/*.txt; ls tools
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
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
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper tools; wc paper/*.txt; ls claims | wc -l; F=$(ls /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/*/tool-results/bmhkt2g3e.txt); grep -n '^#' $F; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' $F
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150; head -c 22000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplied text is the Science Advances version of record, although its header says "preprint". I'll read the rest.

**Agent calls Bash**

```bash
f=paper/10.1101-2024.10.28.620563.txt; tail -c +22001 $f | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/10.1101-2024.10.28.620563.txt; tail -c +51501 $f | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
f=paper/10.1101-2024.10.28.620563.txt; tail -c +81001 $f
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -rn "6B00-3N8\|lensj" --include=*.yaml --include=*.json --include=*.md --include=*.csv . -i -l | head; ls papers/datasets | grep -i lens; cat papers/datasets/lensj-2024.yaml; grep -l "archive: ebrains" claims/*.yaml | head -3
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
      "required": [
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/ebrains-6b00-3n8.yaml; grep -n -i -A14 "lensj" papers/manifest.yaml; grep -n -i -B3 -A12 "6b00-3n8" targets/ebrains_choices.yaml; python3 - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and '6b00-3n8' in v.lower() for v in x.values()): print(json.dumps(x,indent=1)[:5000]); return
        for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
head -60 claims/nagelhus-2023.yaml; which pdftoppm; python3 -c "import fitz"
```

```
Exit code 1
# Whether each paper EBRAINS:6b00-3n8 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: 6b00-3n8
date: '2026-12-22'
papers:
- doi: 10.1101/2024.10.28.620563
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names EBRAINS:6b00-3n8 and no other dataset.
40-  - 10.25493/WQQ0-PSR
41-  - 10.25493/1CC5-0BE
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sL -m 60 "https://api.datacite.org/dois/10.25493/6b00-3n8" | python3 -c "
import json,sys
a=json.load(sys.stdin)['data']['attributes']
print(a['titles'],a['descriptions'],a['relatedIdentifiers'],a.get('version'))"
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.10.28.620563.pdf",
 "pages": "2-7"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1101-2024.10.28.620563.supp.pdf",
 "pages": "2-9"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 60 https://api.github.com/repos/buzsakilab/buzcode/commits/master | head -5; for p in detectors/detectEvents/bz_FindRipples.m analysis/SharpWaveRipples/bz_FindRipples.m; do echo "== $p"; curl -sfL -m 60 https://raw.githubusercontent.com/buzsakilab/buzcode/master/$p | head -260; done; curl -sL -m 60 "https://api.github.com/repos/buzsakilab/buzcode/git/trees/master?recursive=1" | grep -i '"path".*\(ripple\|spindle\)'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/v; pip install -q --target $TMPDIR/v pymupdf 2>&1 | tail -2; echo $TMPDIR; cd $TMPDIR && cat > $TMPDIR/r.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/v')
import fitz
R='paper/10.1101-2024.10.28.620563'
for f,ps in ((R+'.pdf',[2,3,5,6,7]),(R+'.supp.pdf',[2,5,7,9])):
    d=fitz.open(f)
    for p in ps:
        d[p-1].get_pixmap(dpi=110).save(f"{sys.argv[1]}/{'s' if 'supp' in f else 'm'}{p}.png")
E
python3 r.py $TMPDIR; ls *.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s9.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/lensj-2024.yaml <<'E'
# Claims for Lensjø, Nystuen, Rogge, Tøndel, Sugden, Shurnayte, Grødem, Malthe-Sørenssen, Hafting,
# Andermann & Fyhn, "Local inhibitory circuits mediate cortical reactivations and memory
# consolidation", Sci. Adv. 11, eadu9800 (2025), registered under its preprint, "Cortical
# Reactivations Modulated by Local Inhibitory Circuits Mediate Memory Consolidation"
# (doi:10.1101/2024.10.28.620563). Its data are in EBRAINS 10.25493/6B00-3N8.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: paper/10.1101-2024.10.28.620563.txt. Its header calls it a preprint, but its content is
# the version of record in Science Advances (doi:10.1126/sciadv.adu9800, published 30 May 2025): main
# text, Materials and Methods, and the supplement (figs. S1 to S8 with legends). The bioRxiv text was
# not supplied, so differences between the two are unknown. Pages 2, 3, 5, 6 and 7 of the PDF and
# pages 2, 5, 7 and 9 of the supplement were opened to read figures. Statements marked "read from the
# figure" come from there.
#
# Code: the paper's own analysis software is deposited only inside the EBRAINS dataset ("custom
# analysis software used for reactivations", Data and materials availability). It was NOT read,
# because the reader may not open the dataset's files. Details called open below are open in the text,
# and that software may settle some of them; the author should look there first and cite it. The one
# public repository the paper names is buzcode (reference 51), from which the ripple and spindle
# scripts were adapted. Read there: analysis/SharpWaveRipples/bz_FindRipples.m, GitHub
# buzsakilab/buzcode, branch master at commit e615663b2b100782d1f378580f6d7aaa35c12937. The adapted
# scripts themselves are not in it.
#
# What was seen of the dataset: its title and description. The registry's own record of the dataset
# (targets/ebrains.json) also printed the first few file names and sizes while the description was
# being looked up. No file was opened and nothing here rests on those names.
#
# Data the paper used, as it reports them. PV-Cre mice with bilateral virus injections in lateral
# visual cortex (visPOR), expressing hM4Di-mCherry or inert mRuby3 in PV+ cells. Behaviour: 7 mRuby3
# and 13 hM4Di mice over 10 daily sessions (hM4Di: 7 at BIDMC/HMS, 6 at Oslo, fig. S1G); 4 mice with
# unilateral hM4Di; a subset of hM4Di mice trained up to 25 days. Imaging: 8 of these mice, 4 per
# group (male), two-photon at 30.9 Hz, RiboL1-jGCaMP8s in layer 2/3, 42,977 cells in all; the field of
# view changed during the experiment in 2 mice (fig. S4A), and one further mouse was excluded
# (fig. S2C). LFP: tetrodes in CA1 and visPOR, 4800 Hz, posttraining rest only; fig. S1I counts 20
# hM4Di sessions from 2 mice and 19 mRuby3 sessions from 3 mice. Each session: a baseline in darkness
# (run 0), three 30-min training runs (runs 1 to 3; 54 presentations each of the plus, minus and
# neutral cue per run), an injection of saline or CNO on alternating days, ad libitum Ensure, and two
# 30-min rest recordings in darkness (runs 9 and 10). Trials: 3 s cue, 2 s response window, grey
# screen. Measured variables: licks, trial type and outcome, body weight, running speed, pupil area,
# fluorescence and deconvolved traces per cell, LFP.
#
# How readings are used. Where a criterion lists readings of a method, each is run: the outcome is the
# one they all give, and otherwise the one of the reading the paper best supports, marked as an
# assumption. A reported number is matched when any listed reading gives it. For claims of absence the
# paper's test decides. The significance level is 0.05, the lowest level the paper marks (Fig. 5
# legend). Every open detail is a deviation to record.
#
# Shared methods, cited by letter in the criteria.
#
# [D] Performance d'. Methods, Behavioral training: the discriminability index from the standardized
#   hit rate (trials with licks to the plus cue) and false alarm rate (trials with licks to the minus
#   cue). A lick counts in the 2-s response window. The Methods call d' "the ratio between" the two.
#   Readings: (a) z(hit rate) minus z(false alarm rate), the usual index, which is 0 at chance as in
#   Fig. 1C; (b) the literal ratio z(hit)/z(false alarm), which is 1 when the rates are equal and so
#   does not fit Fig. 1C. Reading (a) is the better supported. Open: how rates of 0 and 1 are treated;
#   readings (i) replaced by 1/(2N) and 1 - 1/(2N), (ii) 0.5 added to counts and 1 to N for all rates.
#   Open: whether the Pavlovian plus trials of the first 4 days (5%) count; readings (i) left out,
#   (ii) kept. One d' per session, over its three runs.
# [G] "Generalized linear mixed-effects model" (Methods, Data reporting and statistics: it "accounts
#   for shared variance and repeated measurements from the same population"; statistics in GraphPad
#   Prism 10). The family, link and random effects are not given. Read as Gaussian with identity link,
#   fixed effects group, time and their interaction, and a random intercept per mouse. Open: time as
#   (a) a categorical factor or (b) a number.
# [P] Training phases. Results, Learning-induced changes, paragraph 2: naive is sessions 1 and 2; late
#   is the final two sessions; learning is, for mRuby3 mice, the sessions with the highest shift in
#   performance (5 and 6 in two mice, 7 and 8 in two), and for hM4Di mice sessions 5 and 6. Which
#   mRuby3 mice have which pair is not said. Taken as the pair (5 and 6, or 7 and 8) with the larger
#   gain in d' over the session before it; if that does not give two mice each, the two mice with the
#   largest difference in favour of 7 and 8 get 7 and 8. One value per mouse, cue and phase, the mean
#   of its two sessions, as the error degrees of freedom in fig. S4D imply (F(4, 27), 36 values).
# [V] Visually responsive cells. Methods, Quantification of visual responses: trials binned in 1-s
#   bins from cue onset; the change of the median neuropil-corrected fluorescence Fc against the 1-s
#   baseline before onset; for each cue a Wilcoxon signed-rank test for an increase in the first or
#   second bin, alpha 0.01, Bonferroni corrected across cells, cues and bins; responsive if either bin
#   is significant. A cell responsive to several cues goes to the cue "with the highest significant
#   response". Open: "highest" as (a) the largest change in fluorescence, which Results, paragraph 1
#   ("the strongest response") supports, or (b) the smallest p-value. Fc = F - 0.7 Fneu + 0.7
#   median(Fneu); dF/F0 uses the running median of Fc over 600 s as F0 (Methods, Image analysis).
# [R] Reactivations. Methods, Reactivations. Per session, a Random Forest (scikit-learn) with frames as
#   samples and cells as variables, on deconvolved traces after a rolling maximum filter of about 340
#   ms. Classes plus, minus, neutral and other; other is run 0; the interstimulus intervals of runs 1
#   to 3 are left out. Trained on 70% of the samples (every second frame), tested on the other 30%;
#   hyperparameters by exhaustive grid search with fivefold cross-validation. Applied to all frames of
#   runs 9 and 10. Predictions are dropped where running speed is above 0.1 cm/s and 10 s before and
#   after, and kept only in frames where the mean activity of at least one responsive cell group [V] is
#   more than 3 SD above that group's mean. (Results, Cortical reactivations, paragraph 2 say
#   two-thirds and one-third for the split; the Methods and Fig. 4A say 70 and 30, and are followed.)
#   Open: the frames labelled with a cue, (a) the 3-s cue, (b) the cue and the 2-s response window.
#   Open: the span for the group mean and SD, (a) the whole run, (b) the resting frames of the run.
#   Open: how kept frames make an event; (a) each unbroken series of kept frames of one class is one
#   event, (b) as (a), with series of one class closer than the filter's 340 ms joined.
#   Open: the time a rate is divided by, (a) the resting time left after removing running (Results,
#   Cortical reactivations, paragraph 3: "Only data from periods where we analyzed reactivation
#   activity were included"), (b) the whole recording. Open and not expected to change an outcome: the
#   grid of hyperparameters and the random seed (a standard grid over trees, depth and leaf size).
# [L] LFP events. Methods, Electrophysiology analysis. SWRs: CA1 LFP filtered 130 to 250 Hz, Hilbert
#   amplitude, events "between 2 and 5 SDs above the mean", 15 to 200 ms long, merged when within 30
#   ms, all inspected by hand (this step cannot be repeated from the text). Spindles: visPOR LFP
#   filtered 12 to 15 Hz, Hilbert amplitude, the same 2 and 5 SDs, 200 to 2000 ms long, merged when
#   within 100 ms. Open: the two SD values; (a) an event starts and ends at 2 SD and its peak must
#   exceed 5 SD, which is what the pair [2 5] means in bz_FindRipples.m; (b) the peak must lie between
#   2 and 5 SD, with start and end at 2 SD. Rates are events per second of recording. The channel used
#   per tetrode and the filter design are open (bz_FindRipples.m uses a third-order Butterworth
#   filter); take the channel with the largest band power and that filter, standard choices.
schema_version: 2
paper: doi:10.1101/2024.10.28.620563
claims:
- id: fig1c-group-difference
  statement: Over 10 days of training, mice with hM4Di in visPOR PV+ cells, inhibited after training
    every other day, perform worse (d') than mRuby3 control mice.
  source: Figure 1C and its legend; Results, Offline reduction of PV+ activity prevents learning,
    paragraph 2
  quote: Behavioral performance (d′) for mice injected with mRuby3 (n = 7) or hM4Di (n = 13) in visPOR
    across 10 days of training. The difference was statistically significant P < 0.0001, generalized
    linear mixed-effects model.
  statistics:
  - test: generalized linear mixed-effects model
    p: 0.0001
    p_relation: "<"
    n: 7 mRuby3 and 13 hM4Di mice, 10 sessions
  criterion: d' per mouse and session [D], sessions 1 to 10, in the mixed model [G]. The legend does
    not say which term the P value is for. Readings, (a) the main effect of group, (b) the group by
    session interaction. Reproduced when the term has p < 0.05 and the mean d' of mRuby3 mice over
    the last two sessions is above that of hM4Di mice.
- id: fig1c-mruby3-learn
  statement: Control mice expressing mRuby3 learn the task to a high level, above 90% correct, within
    10 days.
  source: Results, Offline reduction of PV+ activity prevents learning, paragraph 2; Figure 1C and 1D
  quote: Control mice with expression of inert mRuby3 (n = 7) were able to learn the task to a
    high-performance level (>90% correct, shown as discriminability, d′) within 10 days
  criterion: The paper does not define percent correct. Readings, (a) hits and correct rejections over
    plus and minus trials, (b) the same with neutral trials, where no lick is correct, (c) the hit rate
    (about 0.9 on day 10, read from Figure 1D, where the false alarm rate is still about 0.2). Each is
    taken as the mean over mice (i) on session 10 or (ii) at each mouse's best session within the 10.
    Reproduced when a reading exceeds 90% and the mean d' [D] is higher in session 10 than in
    session 1. Partially reproduced when only d' rises.
- id: fig1c-hm4di-no-improvement
  statement: Mice injected with hM4Di show no improvement in performance across the training period.
  source: Results, Offline reduction of PV+ activity prevents learning, paragraph 2; Figure 1C
  quote: animals injected with hM4Di (n = 13) did not show any sign of improved ... performance across
    the training period
  criterion: A claim of absence. The paper names no test within this group. The one it names for the
    panel is the mixed model [G], applied here to the hM4Di mice alone, d' [D] on session 1 to 10.
    Reproduced when the effect of session is not significant (p >= 0.05) or is a decline. The slope of
    d' per session is reported either way.
- id: fig1d-hit-fa-rates
  statement: In mRuby3 mice the hit rate rises and the false alarm rate falls over training, while in
    hM4Di mice the two rates stay alike.
  source: Figure 1D
  inferred: Read from the curves of Figure 1D. The legend says only that the panel shows the false
    alarm and hit rates across training, and no sentence states the pattern.
  criterion: Hit and false alarm rates per mouse and session as in [D]. The paper gives no test for
    this panel. Judged on the direction of the group means, as the figure shows it. Reproduced when, in
    mRuby3 mice, the mean hit rate is higher and the mean false alarm rate lower in the last two
    sessions than in the first two, and in hM4Di mice the last-two-session difference between the
    rates is smaller than in mRuby3 mice. Partially reproduced when one of the two mRuby3 changes is
    present.
- id: fig1e-hm4di-cno-decrease
  statement: In hM4Di mice performance improves in the session after a saline injection and drops in
    the session after a CNO injection.
  source: Figure 1E and its legend; Results, Offline reduction of PV+ activity prevents learning,
    paragraph 2
  quote: in hM4Di-injected animals, performance improved in the training sessions where saline was
    injected following the prior session, and it decreased by a similar amount in training if CNO was
    injected the previous day
  statistics:
  - about: next-day change in d', saline against CNO, hM4Di mice
    test: two-tailed unpaired t test
    p: 0.0052
  criterion: The change in d' [D] from one session to the next, grouped by the injection given after the
    earlier session. Saline against CNO with a two-tailed unpaired t test (Figure 1E legend). The
    sample unit is not given. Readings, (a) one mean per mouse and injection, (b) every pair of
    consecutive sessions. Reproduced when p < 0.05, the mean change after saline is above zero and
    the mean change after CNO is below zero. Partially reproduced when the test holds but one sign does
    not.
- id: fig1e-mruby3-no-cno-effect
  statement: In mRuby3 control mice the next-day change in performance does not differ between CNO and
    saline injections.
  source: Figure 1E and its legend; Results, Offline reduction of PV+ activity prevents learning,
    paragraph 2
  quote: we observed no effect of CNO compared to saline injections in mRuby3 control mice
  statistics:
  - about: next-day change in d', saline against CNO, mRuby3 mice
    test: two-tailed unpaired t test
    p: 0.96
  criterion: A claim of absence, on the same measure, test and sample units as fig1e-hm4di-cno-decrease,
    in mRuby3 mice. Reproduced when the two-tailed unpaired t test has p >= 0.05. The difference
    between the means is reported.
- id: figs1d-saline-like-naive
  statement: The performance gain of hM4Di mice after saline sessions does not differ from that of
    mRuby3 mice over their first three sessions.
  source: Results, Offline reduction of PV+ activity prevents learning, paragraph 2; fig. S1D
  quote: when comparing the change in performance following saline sessions with only the first three
    sessions of mRuby3-injected animals, there was no difference between groups
  criterion: A claim of absence. The day-to-day change in d' [D] after saline in hM4Di mice against the
    changes among training days 1 to 3 in mRuby3 mice (fig. S1D legend). No test is named for this
    panel; Figure 1E, which shows the same measure, uses a two-tailed unpaired t test, taken here.
    Sample units as in fig1e-hm4di-cno-decrease. Open, whether "first three sessions" means (a) the two
    changes between sessions 1, 2 and 3, or (b) the three changes that follow sessions 1, 2 and 3.
    Reproduced when p >= 0.05. The hM4Di CNO group, shown as different from saline in the panel (two
    asterisks, read from the figure), is reported too.
- id: figs1c-within-session
  statement: The performance of hM4Di mice often improves within a training session.
  source: Results, Offline reduction of PV+ activity prevents learning, paragraph 2; fig. S1C
  quote: despite the fact that the performance often improved during training sessions (fig. S1C)
  criterion: d' [D] per training run, and its change from run 1 to 2 and from run 2 to 3, in hM4Di mice
    split by the previous day's injection (fig. S1C, shown for example animals). "Often" has no
    number and no test in the paper. The share of session pairs with a gain is reported, and the claim
    is reproduced when gains are at least half of the changes, over (a) both run-to-run changes pooled
    or (b) run 1 to run 3 per session. That bound is not the paper's, so the outcome rests on an
    assumption.
- id: figs1e-extended-training
  statement: hM4Di mice trained for up to 25 days with CNO every second day still show no improvement.
  source: Results, Offline reduction of PV+ activity prevents learning, paragraph 3; fig. S1E
  quote: The performance of these mice showed no improvement, despite undergoing more than twice the
    number of training sessions
  criterion: A claim of absence with no test named. d' [D] of the mice trained beyond 10 sessions, over
    all their sessions, in the mixed model [G] used for the learning curves (Figure 1C), with session
    as the only fixed effect. Reproduced when the effect of session is not significant (p >= 0.05) or
    is a decline. The slope is reported.
- id: figs1f-unilateral
  statement: Mice with hM4Di in one hemisphere only learn like mRuby3 control mice.
  source: Results, Offline reduction of PV+ activity prevents learning, paragraph 3; fig. S1F
  quote: animals with hM4Di injected into only one hemisphere displayed behavior comparable to that of
    the mRuby3-injected control group
  criterion: A claim of absence with no test named (fig. S1F, 4 unilateral and 7 mRuby3 mice). d' [D] per
    session in the mixed model [G] used for the learning curves in Figure 1C. Reproduced when neither
    the group effect nor the group by session interaction is significant (p >= 0.05).
- id: figs1g-two-labs
  statement: The lack of learning in hM4Di mice was reproduced in two laboratories.
  source: Results, Offline reduction of PV+ activity prevents learning, paragraph 3; fig. S1G (7 mice
    at BIDMC/HMS, 6 at the University of Oslo)
  quote: The behavioral effects of offline hM4Di activation experiments were reproduced in two labs
  criterion: No test is named. The criterion of fig1c-hm4di-no-improvement applied to the hM4Di mice of
    each site alone. Reproduced when it holds at both sites, partially when at one.
- id: figs1h-licks-and-weight
  statement: Lick rate and pretraining body weight do not differ between hM4Di and mRuby3 mice.
  source: Results, Offline reduction of PV+ activity prevents learning, paragraph 3; fig. S1H
  quote: We did not detect significant differences between groups for the mean number of licks per second
    or daily pre-training body weight
  criterion: A claim of absence. The test is not named; the paper states that comparisons of group
    across time mainly used the mixed model [G] (Methods, Data reporting and statistics). Mean licks
    per second and body weight as a percentage of ad libitum weight, per mouse and session. Reproduced
    when the group effect is not significant (p >= 0.05) for both, partially when for one. Open,
    whether licks are counted over (a) the whole training runs or (b) the trials only.
- id: fig2c-psd-coherence
  statement: CNO does not change the visPOR power spectrum or the CA1 to visPOR coherence, compared with
    saline sessions in the same hM4Di mice.
  source: Figure 2C and its legend; Results, Offline reduction of PV+ activity prevents learning,
    paragraph 4
  quote: Mean power spectral density (PSD) in visPOR and coherence of LFP signals between CA1 and visPOR.
    No significant differences between sessions were observed
  criterion: A claim of absence. Welch spectra with a window of 1024 samples and 70% overlap (Methods,
    Electrophysiology analysis), shown to 40 Hz for power and 80 Hz for coherence (Figure 2C). Open,
    the sampling rate the window applies to, (a) the recorded 4800 Hz, (b) 1250 Hz after downsampling,
    the default rate in bz_FindRipples.m. Open, the normalization of power, (a) z-scoring (Methods),
    (b) division by total power, which fits the positive values in Figure 2C. The test is not named.
    Readings, (a) saline against CNO sessions at each frequency, (b) on the mean over the plotted
    range, each with a t test or, when the values are not normal, a Mann-Whitney U test (the Methods
    say tests were chosen after a normality test), corrected across frequencies in (a). Reproduced when
    no difference is significant.
- id: fig2d-event-rates-saline-cno
  statement: In hM4Di mice, the rates of hippocampal sharp-wave ripples and of visPOR spindles are the
    same after CNO as after saline.
  source: Figure 2D; Results, Offline reduction of PV+ activity prevents learning, paragraph 4
  quote: We found no effect of hM4Di activation on the incidence rates of hippocampal SWRs or spindles in
    visPOR, compared to recordings from the same animals with saline injections
  criterion: A claim of absence. Events and rates as in [L], one rate per session, saline against CNO
    sessions of hM4Di mice. Figure 2D names no test; fig. S1I tests the same rates between groups with
    a Mann-Whitney U test, taken here. Reproduced when p >= 0.05 for both rates, partially when for
    one.
- id: figs1i-spindle-rate-higher
  statement: Cortical spindles occur at a slightly higher rate in hM4Di mice than in mRuby3 controls.
  source: Results, Offline reduction of PV+ activity prevents learning, paragraph 4; fig. S1I and its
    legend
  quote: We detected a significant difference in the incidence rate of cortical spindles between groups
    (Mann-Whitney U-test, p=0.0016. n=20 (hM4Di), and 19 (mRuby3) sessions from 2 and 3 mice,
    respectively)
  statistics:
  - about: spindle rate, hM4Di against mRuby3 sessions
    test: Mann-Whitney U test
    p: 0.0016
    n: 20 hM4Di sessions from 2 mice and 19 mRuby3 sessions from 3 mice
  criterion: Spindle rate per session as in [L], saline and CNO sessions pooled within each group
    (fig. S1I shows two bars). Reproduced when a Mann-Whitney U test over sessions has p < 0.05 with
    the hM4Di rate higher.
- id: figs1i-other-event-measures
  statement: The rate and duration of sharp-wave ripples and the duration of spindles do not differ
    between hM4Di and mRuby3 mice.
  source: fig. S1I and its legend
  quote: No significant differences in the incidence rate or duration of sharp-wave ripples were found
    ... but not for duration of spindles
  criterion: A claim of absence. Events as in [L]; SWR rate, mean SWR duration and mean spindle duration
    per session, Mann-Whitney U test over sessions between groups (fig. S1I legend). Reproduced when
    p >= 0.05 for all three, partially when for one or two.
- id: fig2e-joint-occurrence
  statement: The joint occurrence of sharp-wave ripples and cortical spindles does not differ between
    mRuby3 mice, hM4Di saline sessions and hM4Di CNO sessions.
  source: Figure 2E and its legend
  quote: Joint occurrence rate of isolated SWRs and spindle events from CA1 and visPOR, respectively. No
    significant difference between groups was found. One-way analysis of variance (ANOVA), F = 0.32, P =
    0.72.
  statistics:
  - test: one-way ANOVA
    statistic: F = 0.32
    p: 0.72
  criterion: A claim of absence. Events as in [L]. A ripple within 25 ms of a spindle center is a joint
    event, and the count is divided by the number of spindles in the session (Methods,
    Electrophysiology analysis). Open, the time of a ripple, (a) its peak, (b) any part of it inside
    the window; and the spindle center, (a) the midpoint, (b) the amplitude peak. Reproduced when a
    one-way ANOVA over sessions in the three groups has p >= 0.05.
- id: fig2f-crosscorrelation
  statement: Ripples and spindles are weakly but significantly more synchronous around the spindle
    center, in all three groups (mRuby3, hM4Di saline, hM4Di CNO).
  source: Results, Offline reduction of PV+ activity prevents learning, paragraph 5; Figure 2F
  quote: although somewhat weak, the synchrony between the two areas was comparable to earlier work from
    other brain areas ... with a significant increase in synchrony around the spindle center. This held
    true across all groups (hM4Di saline and CNO sessions and mRuby3)
  criterion: Cross-correlation of the instantaneous amplitudes of the ripple and spindle bands within 4 s
    of spindle centers, in 10-ms shifts (Methods, Electrophysiology analysis; bands as in [L]),
    averaged per session. The test and the baseline for the "significant increase" are not given. Read
    as the mean coefficient within 0.5 s of the center (the inset of Figure 2F) against the mean at
    larger lags, (a) out to 3 s, the range plotted, or (b) out to 4 s, the range computed, with a
    paired t test or, when not normal, a Wilcoxon signed-rank test over sessions. Reproduced when
    p < 0.05 with the center higher in all three groups, partially when in one or two.
- id: figs2-no-epileptiform
  statement: Reducing PV+ activity causes no epileptiform or seizure-like events in the LFP or imaging
    recordings used in the analysis.
  source: Results, Offline reduction of PV+ activity prevents learning, paragraph 6; Methods, Seizure
    analysis; fig. S2
  quote: We detected no epileptiform event or seizure-like activity in any of the recordings (fig. S2)
  criterion: Methods, Seizure analysis. LFP, no spike above the amplitude limit lasting more than 10 ms;
    the limit is printed as 1000 V, and since the same paragraph says that no event exceeded 200 μV it
    is read as 1000 μV. Imaging, the mean fluorescence of the field of view per frame relative to its
    mean over frames shows no large spikes; no numerical limit is given, so the trace is shown and
    its maximum reported without judging it. Reproduced when no LFP event in any session passes the
    limit; whether any passes 200 μV is reported as well.
- id: cell-count
  statement: 42,977 cells were identified over the imaging sessions of eight mice, 588 per mouse and
    session on average.
  source: Results, Learning-induced changes in cortical neurons, paragraph 1; fig. S4A
  quote: "total number of identified cells: 42,977, mean number of cells per mouse per session: 588 ± 302
    (mean ± SD)"
  expected:
  - quantity: total number of identified cells
    value: 42977
    tolerance: 4297.7
    unit: cells
  - quantity: mean number of cells per mouse per session
    value: 588
    tolerance: 58.8
    unit: cells
  criterion: Cells kept after manual curation of the Suite2p output (Methods, Image analysis), summed and
    averaged over all sessions of the eight mice. The tolerance on the mean is 10%, because the SD of
    302 is the spread between sessions and not the uncertainty of the mean. Reproduced when both
    values match, partially when one does.
- id: figs4b-responsive-fraction-groups
  statement: The fraction of cells that respond to any visual cue does not differ between hM4Di and
    mRuby3 mice in any training phase.
  source: fig. S4B and its legend; Results, Learning-induced changes in cortical neurons, paragraphs 1
    and 2
  quote: We observed no significant differences between groups. GLMM with multiple comparisons, p=0.76
    (naive), p=0.26 (learning), p=0.4 (late)
  statistics:
  - about: naive, mRuby3 against hM4Di
    test: GLMM with multiple comparisons
    p: 0.76
  - about: learning, mRuby3 against hM4Di
    test: GLMM with multiple comparisons
    p: 0.26
  - about: late, mRuby3 against hM4Di
    test: GLMM with multiple comparisons
    p: 0.4
  criterion: A claim of absence. Responsive cells [V] over all cells, per mouse and phase [P], in the
    mixed model [G] with phase as time, and the group contrast in each phase. The correction is not
    named; Tukey's, as in the Figure 3C legend, is taken. Reproduced when no contrast has p < 0.05. The
    fractions are reported beside the roughly 30% that the Results cite from earlier work.
- id: figs4b-responsive-fraction-stable
  statement: The fraction of cells that respond to any visual cue stays stable over training in both
    groups.
  source: Results, Learning-induced changes in cortical neurons, paragraph 2 (which cites fig. S3B for
    fig. S4B); fig. S4B legend
  quote: the proportion of neurons showing significant response to any visual cue remained stable in both
    groups
  statistics:
  - about: mRuby3, naive against learning
    test: GLMM with multiple comparisons
    p: 0.14
  - about: mRuby3, naive against late
    test: GLMM with multiple comparisons
    p: 0.71
  - about: mRuby3, learning against late
    test: GLMM with multiple comparisons
    p: 0.4
  - about: hM4Di, naive against learning
    test: GLMM with multiple comparisons
    p: 0.1
  - about: hM4Di, naive against late
    test: GLMM with multiple comparisons
    p: 0.28
  - about: hM4Di, learning against late
    test: GLMM with multiple comparisons
    p: 0.99
  criterion: A claim of absence. The model of figs4b-responsive-fraction-groups, with the contrasts
    between phases within each group. Reproduced when none has p < 0.05, partially when that holds in
    one group only.
- id: fig3c-mruby3-plus-bias
  statement: In mRuby3 mice, the share of responsive cells biased to the plus cue grows with training and
    exceeds the shares for the minus and neutral cues in the learning and late phases.
  source: Figure 3C, left, and its legend; Results, Learning-induced changes in cortical neurons,
    paragraph 2
  quote: we found a significant increase in the fraction of visually responsive cells with a bias toward
    the plus cue compared to both the “minus” this and neutral cues (Fig. 3C, left). The large increase
    in cue bias appeared in the learning stage and persisted through the late stages of training.
  statistics:
  - about: minus against plus, learning
    test: generalized linear mixed-effects model, post hoc Tukey
    p: 0.0001
    p_relation: "<"
    corrected: Tukey
    n: 4 mice
  - about: neutral against plus, learning
    test: generalized linear mixed-effects model, post hoc Tukey
    p: 0.0001
    p_relation: "<"
    corrected: Tukey
    n: 4 mice
  - about: minus against plus, late
    test: generalized linear mixed-effects model, post hoc Tukey
    p: 0.0011
    corrected: Tukey
    n: 4 mice
  - about: neutral against plus, late
    test: generalized linear mixed-effects model, post hoc Tukey
    p: 0.0098
    corrected: Tukey
    n: 4 mice
  criterion: Cells biased to each cue over cells responsive to any cue [V], per mouse and phase [P].
    Mixed model [G] with cue, phase and their interaction as fixed effects, and Tukey's comparisons
    between cues within each phase (Figure 3C legend). Reproduced when plus exceeds minus and neutral
    at p < 0.05 in both the learning and late phases, and no pair differs in the naive phase (marked
    ns in the figure). Partially reproduced when plus is higher and significant in some but not all
    four comparisons. The figure marks both late comparisons with three asterisks, which does not fit
    the P values in the legend; the legend is followed.
- id: fig3c-hm4di-no-bias
  statement: In hM4Di mice no cue bias develops over the training phases.
  source: Figure 3C, right, and its legend; Results, Learning-induced changes in cortical neurons,
    paragraph 2
  quote: in hM4Di-injected mice, no development in the cue bias was detected across training stages
  criterion: A claim of absence. The measure, model and Tukey comparisons of fig3c-mruby3-plus-bias in
    hM4Di mice. Reproduced when no pair of cues differs (p >= 0.05) in any phase. The change of the
    plus share from naive to late is reported.
- id: figs4d-bias-whole-population
  statement: The growth of plus-cue bias in mRuby3 mice, and its absence in hM4Di mice, also holds when
    biased cells are counted as a share of the whole recorded population.
  source: Results, Learning-induced changes in cortical neurons, paragraph 2; fig. S4D and its legend
  quote: This was also true when comparing the development across learning stages within the entire
    recorded population and not limited to cue-responsive cells (fig. S4D)
  statistics:
  - about: mRuby3, minus against plus, learning
    test: two-way ANOVA with Tukey's multiple comparisons test, F (4, 27)
    p: 0.0002
    corrected: Tukey
  - about: mRuby3, neutral against plus, learning
    test: two-way ANOVA with Tukey's multiple comparisons test, F (4, 27)
    p: 0.0001
    p_relation: "<"
    corrected: Tukey
  - about: mRuby3, minus against plus, late
    test: two-way ANOVA with Tukey's multiple comparisons test, F (4, 27)
    p: 0.011
    corrected: Tukey
  - about: mRuby3, neutral against plus, late
    test: two-way ANOVA with Tukey's multiple comparisons test, F (4, 27)
    p: 0.0088
    corrected: Tukey
  criterion: Cells biased to each cue [V] over all cells, per mouse and phase [P]. Two-way ANOVA (cue,
    phase, interaction) per group with Tukey's comparisons between cues within each phase (fig. S4D
    legend; 27 error degrees of freedom are those of an ordinary ANOVA on 4 mice). Reproduced when in
    mRuby3 mice plus exceeds minus and neutral at p < 0.05 in the learning and late phases, and in
    hM4Di mice no pair differs. Partially reproduced when one group's result holds.
- id: figs4e-bias-before-lick
  statement: When only the first second of the cue, before any lick, is analysed, the same trend toward
    the plus cue is seen in mRuby3 mice but is not significant.
  source: Results, Learning-induced changes in cortical neurons, paragraph 2; fig. S4E and its legend
  quote: When focusing our analysis solely on the stimulus responses occurring within the first second of
    cue presentation and before any licking behavior, we continued to observe the same trend in relation
    to learning (fig. S4E). However, this observation did not reach statistical significance.
  criterion: Responsive cells and cue bias as in [V] but from the first second of the cue or until the
    first lick within it (Methods, Quantification of visual responses), as a share of responsive cells
    per mouse and phase [P]. Test as in fig. S4D (the legend calls fig. S4E similar to d), two-way
    ANOVA with Tukey's comparisons. Reproduced when in mRuby3 mice the mean plus share is above the
    minus and neutral shares in the learning and late phases and no comparison between cues is
    significant (p >= 0.05). Partially reproduced when the trend is present and significant, or absent
    and not significant.
- id: figs5a-shift-each-mouse
  statement: In every mRuby3 mouse the population comes to respond more strongly to the plus cue with
    training, and in hM4Di mice it does not.
  source: fig. S5A and its legend; Figure 3B
  quote: We observed a similar trend in all mRuby3 injected animals, where the population responded
    stronger to the “plus” cue with training. No such development was seen in hM4Di injected mice treated
    with CNO.
  criterion: Per mouse, from the first to the last day of training, as in Figure 3B and fig. S5A. The
    paper gives no number per mouse. Readings, (a) the share of responsive cells biased to the plus cue
    [V], (b) the mean z-scored dF/F0 during the 3-s plus cue over the 150 most responsive cells of the
    day (Figure 3B). Reproduced when the measure rises in all four mRuby3 mice and its rise in every
    hM4Di mouse is smaller than the smallest rise in an mRuby3 mouse. Partially reproduced when it
    rises in all four mRuby3 mice only.
- id: fig3e-mruby3-bias-performance
  statement: In mRuby3 mice the fraction of cells with a plus-cue bias is strongly related to task
    performance (R2 = 0.5845).
  source: Figure 3E and its legend; Results, Learning-induced changes in cortical neurons, paragraph 3
  quote: Quantification of the relationship between behavioral performance and plus cue bias. Linear
    regression, R2 = 0.5845, P < 0.0001, n = 4 mice (mRuby3).
  statistics:
  - test: linear regression
    statistic: R2 = 0.5845
    p: 0.0001
    p_relation: "<"
    n: 4 mice
  expected:
  - quantity: R2 of d' on the fraction of the population with plus cue bias, mRuby3 sessions
    value: 0.5845
    tolerance: 0.05845
  criterion: One point per session, all sessions of the four mRuby3 mice pooled (Figure 3E shows many
    points per group). Linear regression of d' [D] on the fraction of the whole population biased to
    the plus cue (axis label of Figure 3E; cells as in [V]). Reproduced when the slope is positive with
    p < 0.05 and R2 is within tolerance under any listed reading, partially when only the first holds.
- id: fig3e-hm4di-no-relation
  statement: In hM4Di mice plus-cue bias and performance are not related.
  source: Figure 3E, right (R2 = 0.05063, ns), and its legend; Results, Learning-induced changes in
    cortical neurons, paragraph 3
  quote: In hM4Di mice, we found no significant relationship.
  criterion: A claim of absence. The regression of fig3e-mruby3-bias-performance on the sessions of the
    four hM4Di mice. Reproduced when the slope has p >= 0.05. R2 is reported beside the 0.05063 printed
    in the figure.
- id: fig3f-single-cells
  statement: Cells tracked over the whole experiment gain a bias to the plus cue or reward in many cases
    in mRuby3 mice, and keep stable responses in hM4Di mice.
  source: Figure 3F; Results, Learning-induced changes in cortical neurons, paragraph 4; Methods, Cell
    matching across sessions
  quote: In mRuby3-injected controls, we observed a wide range of dynamic response profiles, where many
    cells gained response bias to the plus cue or reward (examples shown in Fig. 3F, left). In
    hM4Di-injected mice, we observed visual responses and cue selectivity that remained stable across the
    experiment
  criterion: The Methods say this analysis was "mainly observational and not quantified", so the paper
    gives no measure to test. Cells matched as the Methods describe (Dice score above 0.5 and at least
    0.15 above the next candidate). As the nearest reading the text allows, among cells matched between
    the naive and late phases [P], the share whose cue preference [V] becomes the plus cue is compared
    between groups. Reproduced when that share is higher in mRuby3 mice; the outcome rests on an
    assumption, as the measure is the reader's.
- id: fig4b-classifier-accuracy
  statement: A Random Forest classifier tells cue and non-cue frames apart in held-out data with a mean
    accuracy of 98.7% and under 1% false positives.
  source: Results, Cortical reactivations promote memory consolidation, paragraph 2; fig. S6A; Figure 4B
  quote: which classified the stimulus and nonstimulus events with high accuracy (mean prediction accuracy
    of 98, 7%) and a low rate of false positives (<1%)
  expected:
  - quantity: mean prediction accuracy of the Random Forest on the test set
    value: 98.7
    tolerance: 1.3
    unit: percent
  criterion: Classifier and split as in [R], one accuracy per session, averaged over all sessions of the
    eight mice. The number is printed "98, 7%" and read as 98.7%, which fits the mean in fig. S6A. The
    tolerance is 1.3 points, because 10% would reach below the other classifiers in fig. S6A and past
    100%. False positives are not defined. Readings, (a) baseline ("other") frames given a cue class,
    over all baseline frames of the test set, (b) those frames over all frames of the test set.
    Reproduced when accuracy is within tolerance and false positives are under 1%, partially when one
    holds.
- id: fig4b-shuffled
  statement: When the data are shuffled in time and by cell, prediction accuracy falls to below 5%, far
    under that on the real test set.
  source: Results, Cortical reactivations promote memory consolidation, paragraph 2; Figure 4B and its
    legend
  quote: When shuffling the data in time (on a frame-by-frame basis) and by cell ID before predicting
    visual ... stimuli from the test set, the prediction accuracy dropped to less than 5%
  statistics:
  - about: accuracy on the test set against shuffled data
    test: unpaired t test
    p: 0.0001
    p_relation: "<"
  depends_on:
  - fig4b-classifier-accuracy
  criterion: The trained classifier of [R] applied to the test set after permuting frames and cell
    identities. Accuracy on shuffled data is not defined, and with four classes of unequal size overall
    accuracy need not be low. Readings, (a) correct frames over all test frames, (b) cue frames given
    their true cue, over all cue frames ("predicting visual stimuli"). Reproduced when, under one
    reading, mean shuffled accuracy is under 5% and an unpaired t test over sessions against the real
    test set has p < 0.05. Partially reproduced when only the test holds.
- id: figs6a-random-forest-best
  statement: The Random Forest has higher accuracy and fewer false positives than logistic regression and
    quadratic discriminant analysis.
  source: fig. S6A and its legend; Results, Cortical reactivations promote memory consolidation,
    paragraph 2
  quote: Random Forest performed better when compared to Logistic regression and QDA.
  statistics:
  - about: accuracy, logistic regression against Random Forest
    test: one-way ANOVA with Tukey's multiple comparisons test
    statistic: F = 12.6
    p: 0.0003
    corrected: Tukey
  - about: accuracy, QDA against Random Forest
    test: one-way ANOVA with Tukey's multiple comparisons test
    statistic: F = 12.6
    p: 0.0001
    p_relation: "<"
    corrected: Tukey
  - about: false positives, logistic regression and QDA against Random Forest
    test: one-way ANOVA with Tukey's multiple comparisons test
    statistic: F = 33.9
    p: 0.0001
    p_relation: "<"
    corrected: Tukey
  criterion: The three classifiers trained and tested as in [R], with data standardized to mean 0 and SD
    1 for logistic regression and QDA (Methods, Reactivations). False positives as in
    fig4b-classifier-accuracy. One-way ANOVA over sessions with Tukey's comparisons. Reproduced when
    the Random Forest has significantly higher accuracy and fewer false positives than both others,
    partially when that holds for one of the two measures.
- id: fig4c-pupil
  statement: The pupil is smaller at reactivation onset than during running and during other stationary
    periods.
  source: Figure 4C and its legend; Results, Cortical reactivations promote memory consolidation,
    paragraph 2
  quote: reactivations were associated with periods of low arousal, when the pupil was constricted Fig. 4C.
    This was in contrast to running and stationary periods where the animal was alert
  statistics:
  - about: running, reactivation onset and other, all pairwise comparisons
    test: one-way ANOVA with Tukey's multiple comparisons test
    statistic: F = 2524
    p: 0.0001
    p_relation: "<"
    corrected: Tukey
  depends_on:
  - fig4b-classifier-accuracy
  criterion: Pupil area in the rest recordings at reactivation onsets [R], during running (speed above 0.1
    cm/s) and at "other" events (frames the classifier assigns to the other class). The area is
    "compared to the running mean across the recording" (Figure 4C legend); the window of that mean is
    not given. Readings, (a) area less the mean of the recording, in SD, (b) the fractional difference
    from the mean of the recording. The sample unit is not given. Readings, (a) single frames or
    events, which the F of 2524 suggests, (b) session means. Reproduced when a one-way ANOVA with
    Tukey's comparisons finds reactivation onset below both running and other at p < 0.05.
- id: fig4e-activity-ratio
  statement: From the pretraining baseline to posttraining rest, overall activity falls in mRuby3 mice and
    rises slightly in hM4Di mice.
  source: Figure 4E, left, and its legend; Results, Cortical reactivations promote memory consolidation,
    paragraph 3
  quote: While mRuby3-injected mice showed reduced activity after training compared to pretraining baseline
    recordings, the overall activity in hM4Di-injected animals was slightly increased (Fig. 4E, left)
  statistics:
  - about: activity ratio, mRuby3 against hM4Di
    test: Mann-Whitney U test
    p: 0.0001
    p_relation: "<"
  criterion: (rest - baseline)/baseline of mean dF/F0 (Figure 4E legend), baseline from run 0 and rest from
    runs 9 and 10, over the resting periods used for reactivations [R] (Results, paragraph 3), all
    cells and sessions. The sample unit is not given. Readings, (a) one ratio per cell and session, as
    the spread of values in fig. S6E suggests, (b) one ratio per session from the mean over cells.
    Reproduced when a Mann-Whitney U test between groups has p < 0.05, the mean ratio is below zero in
    mRuby3 mice and above zero in hM4Di mice. Partially reproduced when the test holds with mRuby3
    lower but one sign does not.
- id: fig4e-reactivation-rate
  statement: The mean reactivation rate is higher in mRuby3 mice than in hM4Di mice.
  source: Figure 4E, right, and its legend; Results, Cortical reactivations promote memory consolidation,
    paragraph 3
  quote: when comparing the incidences of reactivations within the same time periods, mRuby3-injected
    controls showed significantly higher reactivation rates than hM4Di-injected mice
  statistics:
  - test: Mann-Whitney U test
    p: 0.0001
    p_relation: "<"
  depends_on:
  - fig4b-classifier-accuracy
  criterion: Reactivation events per second in runs 9 and 10 [R]. The legend gives the rate "across all
    cues, sessions, and animals". Readings of the unit, (a) one rate per cue and session, (b) one rate
    per session over the three cues. Reproduced when a Mann-Whitney U test between groups has p < 0.05
    with mRuby3 higher.
- id: figs6b-time-resting
  statement: The fraction of posttraining rest spent resting does not differ between mRuby3, hM4Di saline
    and hM4Di CNO sessions.
  source: Results, Cortical reactivations promote memory consolidation, paragraph 3; fig. S6B and its
    legend
  quote: The fraction of time spent in quiet waking (i.e., not moving) was not significantly different
    between the groups (fig. S6B)
  criterion: A claim of absence. The fraction of runs 9 and 10 with the mouse at rest. Readings, (a)
    running speed not above 0.1 cm/s, (b) what is left after also removing 10 s before and after
    running (Methods, Reactivations). Mixed model [G] on session values with the three groups as fixed
    effect and mouse as random intercept (fig. S6B legend, GLMM). Reproduced when no pair of groups
    differs at p < 0.05.
- id: figs6d-reactivations-persist
  statement: Reactivations persist at similar rates over the recording period, up to 2 hours after
    training.
  source: Results, Cortical reactivations promote memory consolidation, paragraph 2; fig. S6D and its
    legend
  quote: The reactivation events persisted at similar incidence rates throughout our recording period (up
    to 2 hours after training) (fig. S6D)
  depends_on:
  - fig4b-classifier-accuracy
  criterion: Rate per session [R] in run 9 against run 10, paired, in each group (fig. S6D, which shows
    example sessions from two mice per group). No test is named. A paired t test or, when not normal,
    a Wilcoxon signed-rank test (the Methods say tests were chosen after a normality test). Readings,
    (a) all sessions of all mice, (b) two mice per group; which two is not said, so all pairs are
    shown. Reproduced when the rates do not differ (p >= 0.05) in either group and reactivations occur
    in run 10, partially when that holds in one group.
- id: figs6e-ratio-by-cell-class
  statement: The group difference in the activity ratio holds within every cell category, cue-responsive
    and other, after saline and after CNO, with no differences within a group.
  source: fig. S6E and its legend; Results, Cortical reactivations promote memory consolidation,
    paragraph 3
  quote: Within mRuby3 and hM4Di groups we found no significant differences, but across groups we observed
    significant difference in ratios within all cell categories (p<0.0001, GLMM with multiple comparisons
  statistics:
  - about: activity ratio across groups, all cell categories
    test: GLMM with multiple comparisons
    p: 0.0001
    p_relation: "<"
  criterion: The ratio of fig4e-activity-ratio, with the same readings of the unit, for responsive [V] and
    other cells in saline and CNO sessions. Mixed model [G] with group and category (four levels) as
    fixed effects and mouse as random intercept. The correction is not named; Tukey's, as elsewhere in
    the paper, is taken. Reproduced when the groups differ at p < 0.05 in all four categories with
    mRuby3 lower and no two categories differ within a group. Partially reproduced when the groups
    differ in all four but a within-group difference appears, or in two or three.
- id: fig5a-plus-reactivations
  statement: Plus-cue reactivation rates are higher in mRuby3 than in hM4Di mice, and change over the
    training phases.
  source: Figure 5A and its legend; Results, Cortical reactivations promote memory consolidation,
    paragraph 4
  quote: We observed significant effects both of time and between groups for plus (P = 0.0094, P = 0.0052)
  statistics:
  - about: plus reactivations, effect of time
    test: generalized linear mixed-effects model
    p: 0.0094
  - about: plus reactivations, effect of group
    test: generalized linear mixed-effects model
    p: 0.0052
  depends_on:
  - fig4b-classifier-accuracy
  criterion: Plus reactivation rate [R] per mouse and phase [P] in the mixed model [G] with group, phase
    and interaction. Reproduced when both main effects have p < 0.05 and the mRuby3 mean is higher,
    partially when one effect does with mRuby3 higher. The same model for neutral reactivations, for
    which the paper reports no effect, is shown.
- id: fig5a-minus-reactivations
  statement: Minus-cue reactivation rates are higher in mRuby3 than in hM4Di mice, a small effect.
  source: Figure 5A and its legend; Results, Cortical reactivations promote memory consolidation,
    paragraph 4
  quote: a small but significant group effect for minus (P = 0.04, generalized linear mixed-effects model)
  statistics:
  - about: minus reactivations, effect of group
    test: generalized linear mixed-effects model
    p: 0.04
  depends_on:
  - fig4b-classifier-accuracy
  criterion: The model of fig5a-plus-reactivations on minus reactivation rates. Reproduced when the group
    effect has p < 0.05 with mRuby3 higher.
- id: fig5a-learning-peak
  statement: In mRuby3 mice plus-cue reactivations are more frequent in the learning phase than in the
    naive and late phases.
  source: Results, Cortical reactivations promote memory consolidation, paragraph 4; Figure 5A
  quote: plus-cue reactivations were more frequent during the learning phase for mRuby3-injected controls
    compared to the naive and late phases
  depends_on:
  - fig4b-classifier-accuracy
  criterion: The paper reports the effect of time (fig5a-plus-reactivations) but no comparison between
    phases. From that model, the contrasts of learning against naive and against late within mRuby3
    mice, with Tukey's correction as in Figure 3C. Reproduced when learning is higher at p < 0.05 in
    both, partially when the mean is higher than both without both being significant.
- id: fig5a-hm4di-flat
  statement: In hM4Di mice reactivation rates do not change across training.
  source: Results, Cortical reactivations promote memory consolidation, paragraph 4; Figure 5A
  quote: Reactivation rates in hM4Di-injected mice did not show any significant changes across training
  depends_on:
  - fig4b-classifier-accuracy
  criterion: A claim of absence. The model of fig5a-plus-reactivations for each cue, with Tukey's
    contrasts between phases within hM4Di mice (correction as in Figure 3C, not named here).
    Reproduced when none has p < 0.05 for any cue, partially when for one or two cues.
- id: figs8a-mruby3-relative-rate
  statement: Over the whole training period, plus reactivations of mRuby3 mice are more frequent than
    neutral ones in the same session; minus reactivations are not significantly so.
  source: fig. S8A and its legend; Results, Cortical reactivations promote memory consolidation,
    paragraph 4
  quote: The relative rate for plus reactivations was significantly higher in mRuby3 control mice (RM ANOVA
    with Dunnett’s multiple comparisons test for paired data, p=0.08 for minus vs neutral, 0.03 for plus
    vs neutral)
  statistics:
  - about: plus against neutral, mRuby3
    test: repeated measures ANOVA with Dunnett's multiple comparisons test
    p: 0.03
    corrected: Dunnett
  - about: minus against neutral, mRuby3
    test: repeated measures ANOVA with Dunnett's multiple comparisons test
    p: 0.08
    corrected: Dunnett
  depends_on:
  - fig4b-classifier-accuracy
  criterion: Rates [R] normalized to the neutral reactivations of the same session (fig. S8A legend). The
    neutral bar has an error bar and is near but not exactly 1 (read from the figure), so the
    normalization is unclear. Readings, (a) each rate over the session's neutral rate, neutral being 1
    by definition, sessions without neutral reactivations left out, (b) each rate over the mouse's mean
    neutral rate. The unit is (a) the session or (b) the mouse mean. Repeated measures ANOVA over cues
    with Dunnett's test against neutral. Reproduced when plus is above neutral at p < 0.05 and minus
    does not differ, partially when plus is above neutral and minus also differs.
- id: figs8a-hm4di-relative-rate
  statement: In hM4Di mice the relative reactivation rates of the three cues do not differ, over all
    sessions or within saline or CNO sessions.
  source: fig. S8A and its legend
  quote: For hM4Di there were no significant differences across days, or within saline or CNO sessions
    (right panel)
  depends_on:
  - fig4b-classifier-accuracy
  criterion: A claim of absence. The measure, readings and test of figs8a-mruby3-relative-rate, in all
    hM4Di sessions, saline sessions and CNO sessions. Reproduced when neither plus nor minus differs
    from neutral (p >= 0.05) in any of the three sets, partially when in one or two.
- id: hm4di-rate-saline-cno
  statement: In hM4Di mice the rate and cue bias of reactivations do not differ between saline and CNO
    sessions.
  source: Results, Cortical reactivations promote memory consolidation, paragraph 6
  quote: In hM4Di-injected mice, we observed no differences in the incidence rate or cue bias of
    reactivations between saline and CNO sessions
  depends_on:
  - fig4b-classifier-accuracy
  criterion: A claim of absence with no test or panel named. Rates [R] per cue and session of hM4Di mice.
    The mixed model [G] with injection, cue and their interaction as fixed effects, the paper's stated
    choice for comparisons across several factors (Methods, Data reporting and statistics).
    Reproduced when neither the injection effect (rate) nor the interaction (cue bias) has p < 0.05,
    partially when one does.
- id: figs8b-participation-cue-stage
  statement: The probability that a cell takes part in a reactivation does not differ between cues or
    training stages.
  source: Results, Cortical reactivations promote memory consolidation, paragraph 5 (which cites
    fig. S8C); shown in fig. S8B
  quote: Participation in reactivations was defined by cells whose activity was higher (>2 SD) in
    reactivation events compared to their mean activity. We found no difference between cues or training
    stage
  depends_on:
  - fig4b-classifier-accuracy
  criterion: A claim of absence. A cell takes part in an event [R] when its activity in the event is more
    than 2 SD above its mean activity; its probability is the share of events it takes part in
    (Results, paragraph 5), averaged over cells per mouse, cue and phase [P]. Open, the activity in an
    event, (a) the mean or (b) the maximum of the filtered deconvolved trace over its frames. No test
    is named; the mixed model [G] with cue, phase and interaction, per group, is the paper's stated
    choice for such designs. Reproduced when no effect of cue or phase has p < 0.05 in either group,
    partially when in one group.
- id: figs8c-cue-cells-participate-more
  statement: Cue-responsive cells take part in reactivations more than other cells, in both groups of
    mice.
  source: Results, Cortical reactivations promote memory consolidation, paragraph 5 (which cites
    fig. S8D); shown in fig. S8C
  quote: cue-responsive cells showed higher participation compared to others in both groups of mice
  depends_on:
  - fig4b-classifier-accuracy
  criterion: Participation in plus reactivations (fig. S8C legend) as in figs8b-participation-cue-stage,
    for responsive [V] and other cells. No test is named. Read as the mixed model [G] with cell class
    and injection as fixed effects, per group, over (a) session means or (b) mouse means. Reproduced
    when responsive cells are higher at p < 0.05 in both groups, partially when in one, or when the
    means are higher in both without significance.
- id: figs8c-participation-groups
  statement: Participation in reactivations does not differ between hM4Di and mRuby3 mice, or between CNO
    and saline sessions in hM4Di mice.
  source: Results, Cortical reactivations promote memory consolidation, paragraph 5 (which cites
    fig. S8D); shown in fig. S8C
  quote: we did not detect any differences between groups or when we compared CNO and saline sessions in
    hM4Di mice
  depends_on:
  - fig4b-classifier-accuracy
  criterion: A claim of absence, on the measure and units of figs8c-cue-cells-participate-more, with no
    test named. The mixed model [G] within each cell class, with group (mRuby3, hM4Di) and injection
    (saline, CNO) as fixed effects. Reproduced when neither the group effect nor the saline against CNO
    contrast in hM4Di mice has p < 0.05 for either cell class, partially when one of them holds for
    both classes.
- id: figs8d-influential-cells
  statement: The number of cells with the greatest influence on the classification does not differ between
    groups for any single cue, nor between cues or training stages.
  source: Results, Cortical reactivations promote memory consolidation, paragraph 5 (which cites
    fig. S8E); shown in fig. S8D
  quote: we determined the number of cells that had the greatest influence on the reactivation
    classification (defined as having a feature importance of >2 SD above the mean). Again, we observed
    no significant differences between cues, training stage, or experimental groups
  depends_on:
  - fig4b-classifier-accuracy
  criterion: A claim of absence. Cells whose Random Forest feature importance [R] is more than 2 SD above
    the mean over cells, counted per cue and averaged per mouse. How importance is given per cue is
    open. Readings, (a) responsive cells [V] of each cue among those of high importance, (b) importance
    from a one-against-rest forest for each cue. Two-way ANOVA (group, cue), repeated over cues in
    each mouse, which fits F(2,12) for eight mice (fig. S8D legend), then group comparisons per cue
    with a multiple-comparison correction (not named, Tukey's taken as in fig. S4D). Reproduced when no
    single-cue group comparison and no cue effect has p < 0.05, and phase [P] as a factor has none.
    The text and the legend disagree on the overall group effect. The text reports no group
    difference, and the legend a significant one across all conditions (p=0.01) with more such cells in
    hM4Di mice (read from the figure). The statement keeps to what both say; the overall group effect
    is reported and does not decide the outcome.
- id: fig5d-fidelity
  statement: Plus-tuned cells favour plus reactivations over the other types most in mRuby3 sessions, less
    in hM4Di saline sessions and least in hM4Di CNO sessions.
  source: Figure 5D and its legend; Results, Cortical reactivations promote memory consolidation,
    paragraph 6
  quote: we observed a strong tendency wherein mRuby3 sessions showed the highest fidelity, ... saline
    sessions in hM4Di mice showed intermediate fidelity, and CNO sessions in hM4Di mice showed very low
    fidelity between cue and reactivations (Fig. 5D)
  depends_on:
  - fig4b-classifier-accuracy
  criterion: For each session, cells tuned to the plus cue [V], their participation (as in
    figs8b-participation-cue-stage) in plus reactivations against the mean of minus and neutral, as
    (plus - other)/other (Results, paragraph 6). Open, (a) the ratio taken from participation averaged
    over cells, (b) a ratio per cell, then averaged, cells with zero in the denominator left out. The
    paper calls it a tendency and gives no test. Reproduced when the session means are ordered mRuby3
    above hM4Di saline above hM4Di CNO, partially when only mRuby3 against CNO holds. A Kruskal-Wallis
    test, as in Figure 5E, is shown.
- id: fig5e-stimulus-similarity
  statement: Plus reactivations resemble the plus-cue response most in mRuby3 mice, less in hM4Di saline
    sessions and least in hM4Di CNO sessions.
  source: Figure 5E and its legend; Results, Cortical reactivations promote memory consolidation,
    paragraph 7
  quote: the correlation between the stimulus-response and reactivations was strongest in the mRuby3
    controls (Fig. 5E). While reactivation events in saline sessions from hM4Di mice showed weaker
    correlations than mRuby3 mice, the correlations were significantly lower during CNO sessions.
  statistics:
  - about: mRuby3 against hM4Di saline
    test: Kruskal-Wallis test with Dunn's multiple comparisons
    p: 0.01
    corrected: Dunn
  - about: mRuby3 against hM4Di CNO
    test: Kruskal-Wallis test with Dunn's multiple comparisons
    p: 0.0001
    p_relation: "<"
    corrected: Dunn
  - about: hM4Di saline against hM4Di CNO
    test: Kruskal-Wallis test with Dunn's multiple comparisons
    p: 0.009
    corrected: Dunn
  depends_on:
  - fig4b-classifier-accuracy
  criterion: Methods, Correlations. The template is each cell's filtered deconvolved activity averaged over
    1 s from plus-cue onset and over trials; it is correlated (Pearson) with the population vector of
    each plus reactivation [R]. Open where the Results and Methods differ, the trials, (a) all, as the
    Methods read, (b) the first 50 per cue (Results, paragraph 7); and the cells, (a) all, as the
    Methods read, (b) responsive cells [V] (Results, paragraph 7). Open, the vector of an event, (a)
    its mean over frames, (b) its first frame; and the unit of the test, (a) single events, which the
    Methods support by correlating "all identified reactivation events", (b) session means.
    Kruskal-Wallis test with Dunn's comparisons. Reproduced when mRuby3 exceeds saline and saline
    exceeds CNO with all three comparisons at p < 0.05, partially when mRuby3 exceeds CNO at p < 0.05
    but another comparison fails.
- id: fig5f-reactivation-generalization
  statement: Plus reactivations resemble minus and neutral reactivations most in hM4Di CNO sessions, less
    in hM4Di saline sessions and least in mRuby3 mice.
  source: Figure 5F and its legend; Results, Cortical reactivations promote memory consolidation,
    paragraph 7
  quote: the correlation (i.e., the similarity in reactivation patterns) was significantly stronger during
    CNO sessions compared to saline (Fig. 5F). The mRuby3 controls showed the lowest correlation
  statistics:
  - about: mRuby3 against hM4Di saline
    test: Kruskal-Wallis test with Dunn's multiple comparisons
    p: 0.0001
    p_relation: "<"
    corrected: Dunn
  - about: mRuby3 against hM4Di CNO
    test: Kruskal-Wallis test with Dunn's multiple comparisons
    p: 0.0001
    p_relation: "<"
    corrected: Dunn
  - about: hM4Di saline against hM4Di CNO
    test: Kruskal-Wallis test with Dunn's multiple comparisons
    p: 0.0003
    corrected: Dunn
  depends_on:
  - fig4b-classifier-accuracy
  criterion: Pearson correlation of the population vector during plus reactivations [R] with the mean of
    minus and neutral reactivations (Figure 5F legend). Traces, cells and event vectors with the
    readings of fig5e-stimulus-similarity. Open, the unit, (a) each plus event against the session's
    mean minus and neutral vector, (b) the session's mean plus vector against it. The Results also
    count "other" events among those compared; the legend does not, and is followed, with the Results'
    version as a variant. Kruskal-Wallis test with Dunn's comparisons. Reproduced when CNO exceeds
    saline and saline exceeds mRuby3 with all three comparisons at p < 0.05, partially when CNO exceeds
    mRuby3 at p < 0.05 but another comparison fails.
E
python tools/claims_check.py claims/lensj-2024.yaml paper/10.1101-2024.10.28.620563.txt
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/lensj-2024.yaml'))['claims']
ids=[x['id'] for x in c]; assert len(set(ids))==len(ids)
for k in('quote','statistics','criterion','expected','inferred'):print(k,sum(k in x for x in c))
for x in c:
  for d in x.get('depends_on',[]): assert d in ids
E
grep -n -i "—\|\brather\b" claims/lensj-2024.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/lensj-2024.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""paper's test decides. The significance level is 0.05, the lowest level the paper marks (Fig. 5
# legend).""","""paper's test decides. The significance level is 0.05, the weakest level the paper marks with an
# asterisk (Fig. 5 legend).""")
r("Imaging: 8 of these mice, 4 per\n# group (male)","Imaging: 8 mice, 4 per\n# group (male; whether they are among the 20 is not stated)")
r("""mRuby3 mice have which pair is not said. Taken as the pair (5 and 6, or 7 and 8) with the larger
#   gain in d' over the session before it; if that does not give two mice each, the two mice with the
#   largest difference in favour of 7 and 8 get 7 and 8.""","""mRuby3 mice have which pair is not said, nor how the shift is measured. Readings: (a) the two
#   mice whose gain in d' over the session before the pair most favours 7 and 8 over 5 and 6 get 7
#   and 8, the other two 5 and 6; (b) each of the six ways to give two mice each pair, all shown.""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/lensj-2024.yaml paper/10.1101-2024.10.28.620563.txt
rm -rf $TMPDIR/v $TMPDIR/r.py $TMPDIR/[ms][0-9].png; git status --short --ignored scripts tools; ls -la scripts | head -4; sed -n 22,50p claims/lensj-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

That whole command was blocked because of its cleanup step, so the edits weren't applied. I'll make just the edits and leave the temporary files where they are.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/lensj-2024.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("""paper's test decides. The significance level is 0.05, the lowest level the paper marks (Fig. 5
# legend).""","""paper's test decides. The significance level is 0.05, the weakest level the paper marks with an
# asterisk (Fig. 5 legend).""")
r("Imaging: 8 of these mice, 4 per\n# group (male)","Imaging: 8 mice, 4 per\n# group (male; whether they are among the 20 is not stated)")
r("""mRuby3 mice have which pair is not said. Taken as the pair (5 and 6, or 7 and 8) with the larger
#   gain in d' over the session before it; if that does not give two mice each, the two mice with the
#   largest difference in favour of 7 and 8 get 7 and 8.""","""mRuby3 mice have which pair is not said, nor how the shift is measured. Readings: (a) the two
#   mice whose gain in d' over the session before the pair most favours 7 and 8 over 5 and 6 get 7
#   and 8, the other two 5 and 6; (b) each of the six ways to give two mice each pair, all shown.""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/lensj-2024.yaml paper/10.1101-2024.10.28.620563.txt
git status --short claims paper tools docs
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/lensj-2024.yaml` with 53 claims, and the quote and schema checker reports 0 problems. I have not committed or pushed.

**Text read**
- The supplied file is labelled a preprint, but it is the published version: Science Advances 11, eadu9800, 30 May 2025. It has the main text, the Methods and the supplement (figs. S1 to S8).
- The bioRxiv text was not supplied, so I don't know how the two versions differ.
- I opened nine PDF pages to read figures.

**Counts**

| Item | Claims |
|---|---|
| Quote | 52 (the other, Figure 1D, is marked `inferred`) |
| Statistics | 21 (42 values) |
| Criterion | 53 |
| Expected numbers | 3 |

**Open details and the readings named**
- **Performance (d'):** the Methods call it a "ratio", while Figure 1C fits a difference. Rates of 0 or 1 and Pavlovian trials are also open.
- **"Above 90% correct":** three definitions, each on session 10 or at the best session.
- **Mixed model:** no family or random effects are given. I read it as Gaussian with a random intercept per mouse, and session as categorical or numeric.
- **Learning phase:** the paper does not say which control mice have sessions 5 and 6 and which have 7 and 8. The readings are the larger gain, or all six assignments.
- **Cue preference:** the "highest" response is the largest change or the smallest p-value.
- **Reactivations:** which frames count as cue, the span for the 3 SD threshold, how frames become events, and the time a rate is divided by.
- **Ripples and spindles:** "between 2 and 5 SDs" is either start/end and peak thresholds (as in buzcode) or a range for the peak.
- **LFP measures:** sampling rate, power normalization, ripple and spindle times, and the cross-correlation baseline.
- **Sample units:** often not given (Figures 1E, 4C, 4E, 5E, 5F and fig. S8A).
- **Correlations (Figure 5E, 5F):** all trials or the first 50, and all cells or responsive cells only.

**Missing from the paper**
- **Analysis code:** the authors' own code is deposited only inside the EBRAINS dataset, so I did not read it. It may settle several of the open details. I did read buzcode's ripple detector.
- **Tests:** none is named for many "no difference" claims, including figs. S1D to S1H, Figure 2C and 2D, and most of fig. S8. The criteria say which test was taken and why.
- **Measures:** Figure 3F was "not quantified". The measure there, and the bound for "often improved" (fig. S1C), are mine and marked as assumptions.
- **Inconsistencies:** the file records these:
  - Supplement panel letters cited in the text do not match the figures.
  - Figure 3C asterisks do not fit its P values.
  - The LFP limit is printed as "1000 V".
  - Text and legend disagree on a group effect in fig. S8D.

**For your attention**
- **Dataset file names seen:** looking up the dataset description in `targets/ebrains.json` also printed some of its file names and sizes. I opened no data files, and no claim uses those names. The file's opening comment says so.
- **Cleanup blocked:** deleting my temporary files needed an approval this run could not get. Page images, a small script and a PyMuPDF install remain in `/tmp/claude-1001`, outside the repository.

## End of run

27 turns, 5 minutes, $2.01 at API prices, result: success.
