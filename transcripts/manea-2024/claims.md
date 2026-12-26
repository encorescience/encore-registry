# manea-2024 · claims · run 51869443123

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls papers | head; ls papers/datasets/manea* ; cat papers/datasets/manea*; head -c 48000 paper/*.txt | cut -c1-12000
```

**Agent calls Bash**

```bash
tail -c +48001 paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +76001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-024-46488-1.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The stored text has no supplement, only a "Supplementary Information" heading. I'll check how the registry treats that before deciding whether to write claims.

**Agent calls Bash**

```bash
grep -il 'supplement[a-z ]*\(is\|was\|were\|are\|file\)* *\(not\|missing\|unavailable\)' claims/*.yaml | wc -l; grep -ihE -A2 'supplement[a-z ]*(was|is|were|are) (not|missing)|without the supplement|supplement.*not (stored|read|supplied|under)' claims/*.yaml | head -90; grep -n -i 'supplement' docs/*.md .github/workflows/papers.yml tools/*.py | cut -c1-400 | head -60
```

```
70
# Movies. The supplementary figures and movies were not supplied; their legends were read. S1 Data
# (paper/10.1371-journal.pbio.2006732.supp-pbio.2006732.s037.xlsx, the numbers behind S2, S7, S8,
# S14B and S14C, S22 and S23 Figs, per fly) was supplied and read at the check. No PDF was
--
    paragraph 3; Figure S4A and S4B (supplement, not read); Methods, Statistical test for
    total synchronization
  quote: We analyzed the distribution of synchronization index values ( Li et al., 2007 ) and
--
    reported. The supplement's statistics were not read.
- id: fig3-bulk-activity-does-not-track-po2
  statement: In example experiments where single neurons are correlated with PO2 (one
--
  - Open. The supplement (Figures S1 to S4, Lasso details) is not under paper/; figs4-no-total-synchronization rests on Figure S4, whose statistics were not read.
  - Open. Code claims were spot checked at commit cb6269c (lags 0 to 10, 240-sample windows, Lasso alpha 0.1, CMA threshold a/M divided again by M, 100 SI surrogates, PI threshold 0.3); the rest of the header's code notes were not re-read.
--
  criterion: The supplementary GSEA results file the claim cites was not available to the reader.
    Transcripts annotated (Methods, Functional annotation) as nAChR alpha-7, alpha-10 and beta-4
    subunits are read either (a) as core enrichment genes of a chronic-OA down-regulated synaptic
--
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "manea\|8sf7m0cx1" --include=* papers docs questions 2>/dev/null | cut -c1-600 | head -20; git status --short | head
```

```
papers/manifest.yaml:4726:  dryad-8sf7m0cx1:
papers/match/dryad-8sf7m0cx1.yaml:1:# Whether each paper Dryad:8sf7m0cx1 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
papers/match/dryad-8sf7m0cx1.yaml:5:  id: 8sf7m0cx1
papers/match/dryad-8sf7m0cx1.yaml:17:  reason: The paper names Dryad:8sf7m0cx1 and no other dataset.
papers/datasets/manea-2024.yaml:7:  id: 8sf7m0cx1
papers/triage.yaml:354:  dryad-8sf7m0cx1:
papers/keys.yaml:167:  10.1038/s41467-024-46488-1: manea-2024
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
```

**Agent calls Bash**

```bash
cat papers/match/dryad-8sf7m0cx1.yaml; sed -n 4720,4745p papers/manifest.yaml; sed -n 350,362p papers/triage.yaml; cd $TMPDIR && git clone -q --depth 1 -b 1.0.0 https://github.com/fooof-tools/fooof fooof && cd fooof && git log -1 --format=%H && grep -n "knee" -r fooof/core/funcs.py fooof/objs/fit.py | head -40 && grep -n "r_squared\|def _drop_peak_cf\|_ap_percentile\|_ap_guess\|maxfev" fooof/objs/fit.py | head -40
```

```
Exit code 128
# Whether each paper Dryad:8sf7m0cx1 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dryad
  id: 8sf7m0cx1
date: '2026-12-26'
papers:
- doi: 10.1038/s41467-024-46488-1
  relation: primary_article
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names Dryad:8sf7m0cx1 and no other dataset.
  - doi: 10.7554/elife.74929
    status: stored
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sL -m 30 https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.8sf7m0cx1 | python3 -I -c "
import json,sys,re
d=json.load(sys.stdin)
for k in ('title','abstract','versionNumber','relatedWorks'): print(k,':',re.sub('<[^>]+>',' ',str(d.get(k))))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/x" && cd "$TMPDIR/x" && git ls-remote --tags https://github.com/fooof-tools/fooof | tail -8; T=$(git ls-remote --tags https://github.com/fooof-tools/fooof | sed 's#.*/##' | grep -E '^v?1\.0(\.0)?$' | head -1); echo "tag=$T"; git clone -q --depth 1 -b "$T" https://github.com/fooof-tools/fooof fooof && cd fooof && git log -1 --format=%H; grep -n "knee" fooof/core/funcs.py fooof/objs/fit.py | head -40; grep -n "maxfev\|_ap_percentile\|_ap_guess\|freqs\[0\] == 0\|r_squared" fooof/objs/fit.py | head -40
```

```
809a3cfce2a8a082ecdbba76f46784c4deb7a5a5	refs/tags/v2.0.0rc1
3f1493bdb81281e0fb2193c6e62a30cc6bfb9f64	refs/tags/v2.0.0rc2
9ff8763973884f8725006e9f2e9ffecdf91baefe	refs/tags/v2.0.0rc2^{}
b0f56119d8516f3a4735285671312e96dae172da	refs/tags/v2.0.0rc3
693db16303774004e0ab3fa076d57aac8dae8b44	refs/tags/v2.0.0rc4
cd8e86fb3ca9b36b4ebef1bb919257fabae57d76	refs/tags/v2.0.0rc5
792c3317b0ce269a20b6101ec7ae63f4c5b62a92	refs/tags/v2.0.0rc6
49822195c93a17177646ba4f5d0dd528ef801c63	refs/tags/v2.0.0rc7
tag=v1.0.0
Note: switching to 'e27e1424a26d7aef8010a61ae3d06e36c6d77e40'.

You are in 'detached HEAD' state. You can look around, make experimental
changes and commit them, and you can discard any commits you make in this
state without impacting any branches by switching back to a branch.

If you want to create a new branch to retain commits you create, you may
do so (now or later) by using -c with the switch command. Example:

  git switch -c <new-branch-name>

[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cd  git status --short | head -3; cd "$TMPDIR/x"; curl -s -m 30 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10925022/supplementaryFiles?includeInlineImage=false' -o s.zip; ls -la s.zip; file s.zip; unzip -l s.zip | head -30
```

Result: the fetched text is not kept.

**Agent**

The supplement is not supplied, but every main result and the whole Methods are in the text, so I'm writing the file and marking what depends on the supplement.

**Agent calls Write**

```json
{
 "file_path": "claims/manea-2024.yaml",
 "content": "# Claims for Manea, Maisson, Voloh, Zilverstand, Hayden & Zimmermann (2024), \"Neural timescales\n# reflect behavioral demands in freely moving rhesus macaques\", Nature Communications.\n#\n# Written by an agent (model \"claude-opus-5-6\", Claude Code, runner \"GitHub Actions\"), 2026-12-26,\n# protocol as stated in docs/protocol.md. The dataset's data and files were not looked at; only its\n# title and description on Dryad (doi:10.5061/dryad.8sf7m0cx1) were read.\n#\n# Text read: the version of record, full text with Methods and figure legends, as flattened JATS XML\n# (PMC10925022). Not supplied, so not read: the Supplementary Information (Supplementary Figs. 1 to\n# 6 and Supplementary Table 1), the Source Data file, the peer review file and a PDF. No figure was\n# seen. The main results and all the Methods are in the text read. The supplement holds the sample\n# sizes per area (Fig. 2H to 2P), the channel counts (Fig. 1), the distributions of regression\n# coefficients (Figs. 3 and 4), the change as a percentage of baseline (Fig. 5), the window size\n# control (Fig. 6) and the discarded fits (Table 1). Only window-size-robust rests on it. The number\n# of sessions per area, which every test uses as n, is therefore unknown here.\n#\n# Code: the paper links no analysis code (\"All code and toolboxes used in this study are readily\n# available and cited in the manuscript\"). The one toolbox it names with a version, FOOOF 1.0.0, was\n# read at tag v1.0.0, commit e27e1424a26d7aef8010a61ae3d06e36c6d77e40 of\n# github.com/fooof-tools/fooof. In \"knee\" mode it fits offset - log10(knee + f^exponent)\n# (fooof/core/funcs.py), and its R squared is the squared correlation of the model with the log\n# spectrum (fooof/objs/fit.py). It settles none of the open choices below.\n#\n# Data the paper used. Two male rhesus macaques (W and Y) foraging freely in a 2.45 x 2.45 x 2.75 m\n# cage with four reward stations. Presses 1 to 4 at a station give 1.5 ml of water each and the\n# fifth starts a 3 min timeout. 197 sessions (Results: W 101, Y 96; Methods: W 102, Y 95; the paper\n# does not explain the difference), one session of Y dropped for lack of station interaction. LFPs\n# from a 128-channel microdrive in eight areas: OFC, striatum, VLPFC, DLPFC, ACC, FEF, PM and SMA.\n# Lever press times; 3D pose, with speed from the center of mass in 166 sessions. The Data\n# availability statement says that Dryad holds \"the neural timescales generated in this study\" and\n# that the dataset analyzed is available from the authors on request.\n#\n# Timescale estimation (Methods, Timescales estimation), used by every claim on timescales. Welch\n# spectra with 1 s Hamming windows and 500 ms overlap; FOOOF over 1 to 100 Hz, peak width limits\n# [2 8], at most 3 peaks, minimum peak height 0, peak threshold 2, aperiodic mode \"knee\";\n# tau = 1/(2 pi fk), fk = k^(1/exponent). Windows with a failed fit or R squared below 0.8 are\n# dropped, and channels with more than 20% failures are dropped. The area's value is the median over\n# its channels.\n#  - Session-wide: 10 s windows with 5 s overlap, the first 1190 windows (about 99 min) of each\n#    session, sessions under 95 min left out (two of Y, three of W).\n#  - Event-related: 5 s windows with 2.5 s overlap from 15 s before to 15 s after a press, a channel\n#    dropped for an event if any window fails, then the median per area, giving one time series per\n#    session and area. The window centered on the press is left out (Results), which leaves five\n#    before and five after (Fig. 4 legend), centered at 2.5, 5, 7.5, 10 and 12.5 s from the press.\n#  - Task-free: 5 s windows with 2.5 s overlap, averaged within a task-free period; the session's\n#    median over periods is the area's resting baseline.\n#  - Event types (Methods, Lever presses): first, the first press after the animal changed stations;\n#    final, the last press before it changes stations; stay and leave, the fourth press followed or\n#    not followed by a fifth.\n#  - Sessions, not events, are the observations of every test (Methods, Statistical analysis).\n#\n# Where a criterion grades a result as partially reproduced, the grade is this file's unless a\n# passage is cited; the paper gives none.\nschema_version: 2\npaper: doi:10.1038/s41467-024-46488-1\nclaims:\n- id: recording-sessions\n  statement: The study recorded 197 sessions, 101 in monkey W and 96 in monkey Y, lasting 97.8\n    minutes on average.\n  source: Results, paragraphs 1 (before \"Neural timescales are variable\")\n  quote: \"We recorded behavioral and neural data across 197 sessions (W: 101; Y: 96, see Supplementary\n    Fig. 1 for the number of channels/area). The average daily recording session was 97.8 minutes\"\n  expected:\n  - quantity: recording sessions\n    value: 197\n    tolerance: 19.7\n    unit: sessions\n  - quantity: mean session duration\n    value: 97.8\n    tolerance: 5.2\n    unit: min\n  criterion: The tolerance on the duration is the paper's SD (5.2 min); that on the count is 10%.\n    The Methods (Lever presses) give 102 sessions for W and 95 for Y, against 101 and 96 in the\n    Results, so the counts per monkey are reported against both and do not decide the outcome.\n- id: lever-press-counts\n  statement: Per session there were on average 44.7 first, 45.1 final, 19.1 stay and 11.9 leave\n    lever presses, with fewer first, final and leave presses in monkey W than in monkey Y.\n  source: Methods, Behavioral variables, Lever presses\n  quote: \"The average number of lever presses per session for this category was 44.7 (Monkey W: 38.7;\n    Monkey Y: 51.1) ... The average number of lever presses per session for this category was 45.1\n    (Monkey W: 39.1; Monkey Y: 51.4) ... The average number of lever presses per session for the stay\n    category was 19.1 (Monkey W: 18.9; Monkey Y: 19.3). The average number of lever presses per\n    session for the leave category was 11.9 (Monkey W: 8.9; Monkey Y: 15.4)\"\n  expected:\n  - quantity: first lever presses per session\n    value: 44.7\n    tolerance: 4.47\n    unit: presses\n  - quantity: final lever presses per session\n    value: 45.1\n    tolerance: 4.51\n    unit: presses\n  - quantity: stay lever presses per session\n    value: 19.1\n    tolerance: 1.91\n    unit: presses\n  - quantity: leave lever presses per session\n    value: 11.9\n    tolerance: 1.19\n    unit: presses\n  criterion: Event types as the Methods (Lever presses) define them. Settled by the four averages\n    over both monkeys; the averages per monkey are reported beside the printed ones. The paper does\n    not say whether a session without a press of a type counts as zero or is left out of that type's\n    average, so the readings are (a) counted as zero and (b) left out. The session without any\n    station interaction is excluded (same paragraph).\n- id: lfp-timescale-range\n  statement: Median session-wide LFP timescales of the eight areas lie between about 10 and 50 ms.\n  source: Results, Neural timescales are variable, paragraph 1; Figure 2A\n  quote: we computed the median neural timescales collapsing across sessions and subjects. We\n    demonstrated that neural timescales estimated from LFPs are ~10 times faster than those estimated\n    from neuronal spiking data, i.e., ~10–50 ms\n  criterion: Session-wide timescales (Methods, Session-wide). Reproduced when the median of every\n    area, over sessions and subjects, lies between 9 and 55 ms (the printed range widened by 10% of\n    each bound). The order of collapsing is open. The readings are (a) the median over all windows of\n    all sessions pooled and (b) the median over sessions of each session's median. Partially\n    reproduced when five to seven areas lie inside.\n- id: lfp-faster-than-spiking\n  statement: Timescales estimated from LFPs are about ten times faster than those estimated from\n    neuronal spiking in earlier studies.\n  source: Results, Neural timescales are variable, paragraph 1; spiking values in Figure 1A\n  quote: neural timescales estimated from LFPs are ~10 times faster than those estimated from neuronal\n    spiking data, i.e., ~10–50 ms, which is consistent with previous findings\n  data: with_inputs\n  expected:\n  - quantity: ratio of spiking timescale to LFP timescale\n    value: 10\n    tolerance: 1\n    unit: fold\n  criterion: The spiking values are the population timescales from published studies shown in Figure\n    1A; their numbers are not in the text read (the paper's Source Data file was not supplied). The\n    paper does not say how the ratio was formed. The readings are (a) the median over areas of the\n    spiking value over the LFP median of the same area, for the areas both have, and (b) the ratio of\n    the medians over all areas of each modality.\n- id: fig2a-decrease-over-session\n  statement: The magnitude of neural timescales decreases across the recording session in all eight\n    areas.\n  source: Results, Neural timescales are variable, paragraph 1; Figure 2A\n  quote: We further found that the magnitude of neural timescales decreased systematically across the\n    duration of the recording session in all areas\n  statistics:\n  - test: linear regression model\n    p: 0.05\n    p_relation: \"<\"\n  criterion: Session-wide timescales (Methods, Session-wide) regressed linearly on time, per area\n    (Results, as cited). What the model was fitted to is open. The readings are (a) the area's median\n    over sessions at each of the 1190 windows, as Figure 2A shows it (collapsed across sessions and\n    subjects), and (b) every session's value at every window, pooled. Reproduced when the slope is\n    negative with p < 0.05 in all eight areas; partially reproduced in five to seven. The paper names\n    no correction for this test.\n- id: decrease-every-session\n  statement: In both animals and in every recording session, both the magnitude of neural timescales\n    and task engagement decrease over time.\n  source: Discussion, paragraph 1\n  quote: in both animals and during every recording session, both the magnitude of neural timescales and\n    task engagement gradually and reliably decreased over time\n  criterion: The paper gives no test per session. Its measures are the linear trend of timescales over\n    time (Results, Neural timescales are variable, paragraph 1) and the number of lever presses in\n    ten equal segments (same section, paragraph 2). For each session, the sign of the linear slope of\n    each on time. Whether the statement holds per area is open. The readings are (a) the slope of\n    every area recorded in the session is negative and (b) the slope of the median over the session's\n    areas is negative. Reproduced when all sessions of both animals have negative slopes for\n    timescales and for presses; partially reproduced when more than half of the sessions of each\n    animal do. The share of sessions is reported for each measure.\n- id: fig2b-lever-presses-decrease\n  statement: Task engagement, taken as the number of lever presses, decreases across the recording\n    session in both animals.\n  source: Results, Neural timescales are variable, paragraph 2; Figure 2B\n  quote: We observed that task engagement (i.e., lever presses) also decreased across the recording\n    session in both animals\n  criterion: Mean number of lever presses over sessions in each of the ten segments of about 10 min\n    (Results, as cited, and Figure 2B legend), per animal. The paper gives no test. The readings of\n    \"decreased\" are (a) a negative slope, p < 0.05, of a linear regression of the ten means on\n    segment, the model the paper uses for the trend of timescales, and (b) a mean in the last segment\n    below that in the first. Reproduced when both animals show it; partially reproduced when one\n    does.\n- id: fig2c-engagement-correlation\n  statement: Within sessions, timescales correlate positively with the number of lever presses in all\n    areas, with median Pearson coefficients from 0.23 in the OFC to 0.65 in the VLPFC.\n  source: Results, Neural timescales are variable, paragraph 2; Figure 2C\n  quote: For all areas, we observed a strong positive relationship between task engagement and the\n    magnitude of the neural timescales, i.e., the median Pearson correlation coefficient across\n    sessions ranged between 0.23 in the OFC and 0.65 in the VLPFC (Fig. 2C ) ... In all areas, the\n    median Pearson correlation coefficient was significantly larger than 0\n  statistics:\n  - about: median correlation against 0, each area\n    test: one-sample Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 8 comparisons\n  expected:\n  - quantity: median correlation with lever presses, OFC (the lowest area)\n    value: 0.23\n    tolerance: 0.023\n  - quantity: median correlation with lever presses, VLPFC (the highest area)\n    value: 0.65\n    tolerance: 0.065\n  criterion: Per session and area, the Pearson correlation over ten equal segments of about 10 min\n    between the total number of lever presses and the timescale (Results, as cited; Methods,\n    Statistical analysis), then a one-sample Wilcoxon signed-rank test over sessions at p < 0.05/8.\n    Two details are open. The timescale of a segment is (a) the median or (b) the mean of its\n    windows; the test is (c) one-sided for a median above 0 or (d) two-sided. Reproduced when all\n    eight areas are significantly above 0 and both expected values are met, with OFC lowest and VLPFC\n    highest; partially reproduced when all eight areas are significant but a value or an extreme area\n    differs.\n- id: fig2d-speed-correlation\n  statement: Timescales correlate only weakly with movement speed, with median Pearson coefficients\n    from 0.05 in the PM to 0.14 in the VLPFC, though significantly above 0 in all areas.\n  source: Results, Neural timescales are variable, paragraph 3; Figure 2D\n  quote: We found that neural timescales were only weakly correlated with movement speed, i.e., the\n    median Pearson correlation coefficient across sessions ranged from 0.05 in the PM cortex to 0.14\n    in the VLPFC (Fig. 2D ) ... In all areas, the median Pearson correlation coefficient was\n    significantly larger than 0\n  statistics:\n  - about: median correlation against 0, each area\n    test: one-sample Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 8 comparisons\n  expected:\n  - quantity: median correlation with speed, PM (the lowest area)\n    value: 0.05\n    tolerance: 0.005\n  - quantity: median correlation with speed, VLPFC (the highest area)\n    value: 0.14\n    tolerance: 0.014\n  criterion: Speed is the magnitude of the derivative of the 3D center of mass, the midpoint of hip and\n    neck (Methods, Speed of movement), averaged in 10 s windows with 5 s overlap to match the\n    timescales (Figure 2D legend). Per session and area, the Pearson correlation over windows, then a\n    one-sample Wilcoxon signed-rank test over sessions at p < 0.05/8 (Results, as cited). Whether the\n    test is one-sided for a median above 0 or two-sided is open; both are run. Reproduced when all\n    eight areas are significantly above 0 and both expected values are met, with PM lowest and VLPFC\n    highest; partially reproduced when all eight areas are significant but a value or an extreme area\n    differs.\n- id: fig2e-engagement-order\n  statement: The effect of task engagement on timescales, with speed in the same model, grows from\n    ventral to dorsal areas, in the order OFC, striatum, then VLPFC, DLPFC and SMA together, FEF,\n    ACC, PM.\n  source: Results, Neural timescales are variable, paragraph 4; Figure 2E\n  quote: We demonstrated that the effect of task engagement was gradually stronger in more dorsal\n    areas—i.e., the regression coefficients were progressively larger ... displaying the following\n    ventro-dorsal ordering ... OFC <Striatum <VLPFC -DLPFC-SMA < FEF < ACC < PM\n  statistics:\n  - about: engagement coefficients between areas, pairwise\n    test: two-sided independent sample t-test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 28 comparisons\n    n: 1000 subsamples per area\n  criterion: Methods, Multiple regression analysis and subsampling. Per area, sessions with presses,\n    tracking and timescales, ten segments each; 1000 times, n observations (n the number of sessions)\n    are drawn without replacement from all session segments and timescale is regressed on lever\n    presses and speed. Coefficients are standardized (Results, as cited, on Supplementary Fig. 3).\n    Areas are compared with two-sided independent t-tests over the 1000 coefficients at p < 0.05/28.\n    Reproduced when all 25 pairs of areas in different steps of the order differ significantly in the\n    printed direction and the three pairs within the VLPFC, DLPFC and SMA step do not differ;\n    partially reproduced when more than half of the 28 relations hold. Two details are open. A\n    segment's timescale and speed are (a) the mean or (b) the median of its windows; standardizing is\n    done (c) within each subsample or (d) over all observations of the area. The random seed is not\n    given; any fixed seed is a standard choice.\n- id: fig2e-speed-order\n  statement: The effect of speed on timescales, with task engagement in the same model, is stronger in\n    ventral areas, falling in the order OFC, VLPFC, then striatum and ACC together, DLPFC, then SMA\n    and FEF together, PM.\n  source: Results, Neural timescales are variable, paragraph 4; Figure 2E\n  quote: Conversely, the effect of speed was gradually stronger in ventral areas ... displaying the\n    following ventro-dorsal ordering ... OFC > VLPFC > Striatum - ACC > DLPFC > SMA - FEF > PM\n  statistics:\n  - about: speed coefficients between areas, pairwise\n    test: two-sided independent sample t-test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 28 comparisons\n    n: 1000 subsamples per area\n  criterion: The same models, tests, open details and readings as fig2e-engagement-order (Methods,\n    Multiple regression analysis and subsampling), for the speed coefficient. Reproduced when all 26\n    pairs of areas in different steps of the order differ significantly in the printed direction and\n    the pairs striatum with ACC and SMA with FEF do not differ; partially reproduced when more than\n    half of the 28 relations hold.\n- id: fig2e-engagement-vs-speed\n  statement: The effect of task engagement is larger than that of speed in SMA, PM, FEF, ACC and DLPFC,\n    does not differ from it in VLPFC and striatum, and is smaller in OFC.\n  source: Results, Neural timescales are variable, paragraph 4; Figure 2E\n  quote: \"the effect of task engagement was larger than that of speed in more dorsal areas: SMA, PM, FEF,\n    ACC, and DLPFC ... In contrast, there was no significant difference between the two predictors in\n    VLPFC and the striatum, and the relationship was reversed in the OFC\"\n  statistics:\n  - about: engagement above speed in SMA, PM, FEF, ACC and DLPFC\n    test: two-sided paired t-test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 8 comparisons\n    n: 1000 subsamples per area\n  - about: speed above engagement in OFC\n    test: two-sided paired t-test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 8 comparisons\n    n: 1000 subsamples per area\n  criterion: The same models, open details and readings as fig2e-engagement-order. Per area, a two-sided\n    paired t-test over the 1000 subsamples between the two standardized coefficients at p < 0.05/8\n    (Results, as cited; Methods, Multiple regression analysis and subsampling). Reproduced when all\n    eight areas give the printed result, including no significant difference in VLPFC and striatum;\n    partially reproduced when five to seven do.\n- id: fig2a-hierarchy-order\n  statement: Session-wide timescales lengthen from ventral to motor areas in the order OFC, striatum,\n    VLPFC, ACC, DLPFC, FEF, PM, SMA.\n  source: Results, Neural timescales are variable, paragraph 5; Figure 2A\n  quote: \"with the following hierarchical organization: OFC <Striatum <VLPFC < ACC < DLPFC < FEF < PM <\n    SMA\"\n  criterion: Areas ranked by their median session-wide timescale over sessions and subjects (Results,\n    Neural timescales are variable, paragraph 1; Methods, Session-wide). The order of collapsing is\n    open, with the readings of lfp-timescale-range. Reproduced when the order is the printed one.\n    Partially reproduced when the order differs but the paper's summary of it holds (same paragraph\n    as the quote), that is, OFC, striatum and VLPFC are the three fastest, ACC and DLPFC are\n    intermediate, and PM and SMA are the two slowest.\n- id: bayesian-monotonic-effect\n  statement: Brain area, in the order of the hierarchy, has a monotonic effect on session-wide\n    timescales, with b = 2.29 (95% CI 2.27 to 2.31).\n  source: Results, Neural timescales are variable, paragraph 5; Methods, Bayesian regression model\n  quote: we demonstrated a monotonic relationship between brain areas and session-wide neural timescales\n    (b = 2.29, 95% CI = [2.27 2.31]; monotonic Bayesian regression model)\n  statistics:\n  - test: monotonic Bayesian regression model\n    statistic: b = 2.29\n    ci:\n      level: 0.95\n      low: 2.27\n      high: 2.31\n  expected:\n  - quantity: monotonic effect b of area on timescale\n    value: 2.29\n    tolerance: 0.02\n  depends_on:\n  - fig2a-hierarchy-order\n  criterion: Area as a monotonic effect in the printed order, session-wide timescale as the dependent\n    variable (Methods, Bayesian regression model). The tolerance is the half width of the paper's\n    interval. The unit is not printed; ms is assumed from the 10 to 50 ms range. Reproduced when b is\n    within tolerance; partially reproduced when the 95% interval of b lies above 0 but b is outside\n    tolerance. Three details are open. The observations are (a) every window of every session or (b)\n    one median per session; b is (c) the average step between neighboring areas or (d) the whole\n    change from the first to the last area, as the Methods call it \"the average increase/decrease in\n    the dependent variable associated with the variable\"; the priors, likelihood, software and any\n    grouping by session or subject are not given, so a Gaussian model with the defaults of the\n    software used and no grouping is the plainest reading of the Methods.\n- id: hierarchy-stable-over-session\n  statement: The order of the areas is stable across the session; the ranking at each time point\n    correlates with the session-wide hierarchy at a mean Spearman coefficient of 0.99 (SD 0.01).\n  source: Results, Neural timescales are variable, paragraph 5; Figure 2A\n  quote: we additionally ranked the areas at each time point and compared their ordering to the\n    session-wide hierarchy of neural timescales by using Spearman rank correlation (average Spearman\n    rank correlation coefficient 0.99, SD 0.01)\n  expected:\n  - quantity: mean Spearman correlation of the order at each time point with the session-wide order\n    value: 0.99\n    tolerance: 0.01\n  depends_on:\n  - fig2a-hierarchy-order\n  criterion: Areas ranked at each time point by the median timescale over sessions (Figure 2A legend) and\n    correlated with the session-wide ranking found here. The tolerance is the paper's SD. The time\n    points are open. The readings are (a) the 1190 windows of 10 s (Methods, Session-wide) and (b)\n    the ten segments of about 10 min used for the correlation with lever presses.\n- id: hierarchy-differs-from-earlier-work\n  statement: The hierarchy differs from earlier reports in primates; the ACC, usually the slowest area,\n    has intermediate timescales, and motor-related areas, earlier found faster than prefrontal areas,\n    have the slowest.\n  source: Discussion, paragraph 2; Figures 1A and 6A\n  quote: The first major discrepancy was that the ACC, usually displaying the slowest timescales 10 , 15 ,\n    was not at the top of our observed hierarchy, but rather exhibited intermediate timescales.\n    Moreover, motor-related areas, which previously displayed faster timescales relative to\n    prefrontal areas in nonhuman primates 23 , exhibited the slowest temporal dynamics in our\n    foraging environment\n  data: with_inputs\n  criterion: The paper gives no test. The earlier values are those of the studies in Figures 1A and 6A,\n    whose numbers are not in the text read. Reproduced when, for session-wide and for task-free\n    medians, PM and SMA are the two slowest areas and the ACC is neither slower than them nor among\n    the three fastest, while the earlier spiking values put the ACC slowest and motor areas faster\n    than prefrontal ones. Partially reproduced when only the ACC part or only the motor part holds.\n- id: task-free-period-length\n  statement: Task-free periods lasted 6.5 s on average (SD 0.4 s).\n  source: Results, The hierarchy of neural timescales at rest is dependent on behavioral demands,\n    paragraph 1\n  quote: we operationalized task-free trials as periods of 5 s (or longer) during which displacement of\n    the 3D center-of-mass was less than 40 cm, excluding task engagement (see Fig. 3A and Methods).\n    The average task-free period length was 6.5 s\n  expected:\n  - quantity: mean length of task-free periods\n    value: 6.5\n    tolerance: 0.4\n    unit: s\n  criterion: Periods as in the quote and Methods, Task-free trials. The tolerance is the paper's SD. If\n    the periods are to be found from the tracking, displacement is open. The readings are (a) the\n    largest distance from the period's starting point, (b) the distance between its start and end and\n    (c) the path length. The average is (d) over sessions of each session's mean or (e) over all\n    periods. How long after or before a press counts as \"continuous interaction with a reward\n    station\" is not given; periods that contain a press are excluded in every reading.\n- id: fig3b-task-free-hierarchy\n  statement: Task-free timescales are ordered as OFC, then striatum and VLPFC, DLPFC, ACC, FEF, then PM\n    and SMA, consistent with the session-wide hierarchy, and differ between all pairs of areas except\n    PM and SMA, ACC and FEF, and VLPFC and striatum.\n  source: Results, The hierarchy of neural timescales at rest is dependent on behavioral demands,\n    paragraph 2; Figure 3B\n  quote: \"We found the following hierarchy when the animal was at “rest”: OFC <Striatum - VLPFC < DLPFC <\n    ACC < FEF < PM-SMA (see Fig. 3B ). The magnitude of the neural timescales differed significantly\n    between areas, except for the following pairs: PM-SMA, ACC-FEF, and VLPFC-striatum\"\n  statistics:\n  - about: task-free timescales between areas, 25 of 28 pairs\n    test: two-sided Mann-Whitney U-test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 28 comparisons\n  criterion: Each session's median task-free timescale per area (Methods, Task-free), two-sided\n    Mann-Whitney U-tests over sessions at p < 0.05/28 (Results, as cited). Reproduced when the 25\n    pairs differ significantly in the direction of the printed order and the three named pairs do not\n    differ; partially reproduced when more than half of the 28 relations hold. The medians over\n    sessions are ranked and shown beside the session-wide order; the paper itself has DLPFC and ACC\n    the other way round there.\n- id: fig3cd-expansion-from-baseline\n  statement: Around first and final lever presses, timescales are longer than the task-free baseline in\n    all areas at every time point before and after the press.\n  source: Results, Neural timescales changes are dependent on the behavioral context, paragraph 2;\n    Figure 3C and 3D\n  quote: increase compared to baseline (defined as the median task-free timescales at rest) at any time\n    point before and after the event\n  statistics:\n  - about: timescale against task-free baseline, each area, time point and event type\n    test: one-sided Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 160 comparisons\n  criterion: Event-related timescales per session and area at the five windows before and five after the\n    press (Methods, Event-related; Figure 4 legend), against the same session's median task-free\n    timescale (Methods, Task-free), one-sided Wilcoxon signed-rank tests over sessions for an\n    increase at p < 0.05/160 (8 areas, 10 time points, 2 event types). Reproduced when all 160 tests\n    are significant; partially reproduced when more than half are.\n- id: event-hierarchy-order-stable\n  statement: The expansion of timescales around lever presses leaves the relative position of the areas\n    in the hierarchy unchanged.\n  source: Results, Neural timescales changes are dependent on the behavioral context, paragraph 2;\n    Figure 3C and 3D\n  quote: We found an expansion in the magnitude of timescales during task engagement without an associated\n    change in the relative position of an area in the overall hierarchy\n  criterion: The paper gives no test for this. Its own measure of a stable order is the Spearman rank\n    correlation of the areas' ranks at each time point with a reference order, there with a mean of\n    0.99 and SD 0.01 (Results, Neural timescales are variable, paragraph 5). Here, the ranks of the\n    medians over sessions at each of the ten windows, for first and for final presses. The reference\n    order is open. The readings are (a) the task-free order and (b) the session-wide order.\n    Reproduced when the mean correlation over windows is at least 0.98 for both event types, the\n    paper's mean less its SD; partially reproduced when it is lower but the correlation is\n    significant (p < 0.05) at every window.\n- id: fig3c-first-press-ramp-before\n  statement: Timescales increase linearly in the seconds before the first lever press in all areas.\n  source: Results, Neural timescales changes are dependent on the behavioral context, paragraph 3;\n    Figure 3C\n  quote: Before the first lever press, for all areas across recording sessions, the resulting regression\n    coefficients were significantly larger than 0\n  statistics:\n  - about: regression coefficients of timescale on time against 0, each area\n    test: one-sided Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 32 comparisons\n  criterion: Per session and area, a linear regression of the event-related timescale on time over the\n    five windows before the press, coefficients standardized, then a one-sided Wilcoxon signed-rank\n    test over sessions for coefficients above 0 at p < 0.05/32 (Results, as cited; Methods,\n    Event-related). Reproduced when all eight areas are significant; partially reproduced when five\n    to seven are. The test on unstandardized slopes is shown as a variant.\n- id: fig3c-first-press-after\n  statement: After the first lever press timescales start to increase again in SMA, FEF, ACC, VLPFC and\n    striatum, with no significant trend in the other areas (OFC, DLPFC and PM).\n  source: Results, Neural timescales changes are dependent on the behavioral context, paragraph 3;\n    Figure 3C\n  quote: After the event, in some areas such as SMA, FEF, ACC, VLPFC, and striatum neural timescales\n    started increasing again, while for the others, there was no significant trend across time\n  statistics:\n  - about: regression coefficients above 0 in SMA, FEF, ACC, VLPFC and striatum\n    test: one-sided Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 32 comparisons\n  criterion: As fig3c-first-press-ramp-before, over the five windows after the first press. Reproduced\n    when the one-sided test for coefficients above 0 is significant at p < 0.05/32 in the five named\n    areas and not in OFC, DLPFC and PM; partially reproduced when five to seven of the eight areas\n    give the printed result. The words \"some areas such as\" leave open whether the list is complete;\n    it is read as complete because the paper contrasts it with \"the others\".\n- id: fig3d-final-press-ramp-before\n  statement: Timescales increase linearly in the seconds before the final lever press in all areas.\n  source: Results, Neural timescales changes are dependent on the behavioral context, paragraph 3;\n    Figure 3D\n  quote: Similar to the first lever presses, we found that for all areas across events, the resulting\n    regression coefficients were significantly larger than 0 before the event\n  statistics:\n  - about: regression coefficients of timescale on time against 0, each area\n    test: one-sided Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 32 comparisons\n  criterion: As fig3c-first-press-ramp-before, over the five windows before the final press. Reproduced\n    when all eight areas are significant; partially reproduced when five to seven are.\n- id: fig3d-final-press-decline-after\n  statement: After the final lever press, timescales decline over time in all areas.\n  source: Results, Neural timescales changes are dependent on the behavioral context, paragraph 3;\n    Figure 3D\n  quote: In contrast, in all areas we found that regression coefficients were significantly smaller than 0\n    after the event\n  statistics:\n  - about: regression coefficients of timescale on time against 0, each area\n    test: one-sided Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 32 comparisons\n  criterion: As fig3c-first-press-ramp-before, over the five windows after the final press, with the\n    one-sided test for coefficients below 0. Reproduced when all eight areas are significant;\n    partially reproduced when five to seven are. The same paragraph also says that timescales\n    \"continued to increase after the interaction\"; the tested statement is the one used here, and the\n    rise from the window before to the window after the press is fig5c-final-increase.\n- id: fig4-grouping-before-presses\n  statement: Just before both first and final lever presses, the change of timescales from baseline is\n    smallest in striatum and OFC, significantly larger in VLPFC, DLPFC and ACC, and largest in FEF, PM\n    and SMA.\n  source: Results, The temporal adaptation of neural timescales varies by area, paragraph 2; Figure 4B\n    and 4C\n  quote: \"a ventral to dorsal grouping of the areas emerged before each event: (1) the striatum and OFC\n    displayed the smallest change in timescale magnitude; (2) the VLPFC, DLPFC, and ACC displayed an\n    intermediate level of magnitude change that was significantly higher than in the striatum and OFC;\n    (3) and the FEF, PM and SMA displayed the highest level of magnitude change ... We found this\n    grouping both before the first and final lever presses\"\n  statistics:\n  - about: change from baseline between areas, at each time point\n    test: two-sided Mann-Whitney U-test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 280 comparisons per event\n  criterion: Per session and area, the event-related timescale less the session's task-free baseline of\n    that area, compared between areas with two-sided Mann-Whitney U-tests over sessions at\n    p < 0.05/280 (28 pairs, 10 time points), in the last window before the press, as the grouping\n    emerged \"just before the events\" (same section, paragraph 1). Reproduced when, for both event\n    types, the medians of striatum and OFC are the two smallest, those of FEF, PM and SMA the three\n    largest, and all six pairs of VLPFC, DLPFC and ACC with striatum and OFC are significant.\n    Partially reproduced when this holds for one event type, or when the order of the three groups\n    holds for both but some of the six pairs are not significant. The paper does not say that the\n    third group is significantly above the second in every pair; those nine tests are reported. The\n    change as a percentage of baseline (Supplementary Fig. 5, not supplied) is shown as a variant.\n- id: fig4b-undifferentiated-after-first\n  statement: Immediately after the first lever press, the areas no longer differ in their change from\n    baseline.\n  source: Results, The temporal adaptation of neural timescales varies by area, paragraph 2; Figure 4B\n  quote: for the first lever presses, the areas clustered right before the event and became\n    undifferentiated immediately after\n  criterion: A claim of absence, judged on the paper's test, as in fig4-grouping-before-presses, in the\n    first window after the first press. Reproduced when none of the 28 pairs is significant at\n    p < 0.05/280, not reproduced when any is. The number of significant pairs and the mean effect\n    size are reported either way, beside those of the last window before the press. The tables of\n    Figure 4B were not seen, so whether the paper's own test left single pairs significant is not\n    known to this reader.\n- id: fig4c-grouping-persists-after-final\n  statement: After the final lever press, the grouping of areas by their change from baseline persists.\n  source: Results, The temporal adaptation of neural timescales varies by area, paragraph 2; Figure 4C\n  quote: For the final lever presses, similar clusters to those observed for the first lever presses\n    emerged before the event, but they persisted after the event\n  statistics:\n  - about: change from baseline between areas, at each time point\n    test: two-sided Mann-Whitney U-test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 280 comparisons per event\n  criterion: The change, test and grouping of fig4-grouping-before-presses, in windows after the final\n    press. How long the clusters must persist is open. The readings are (a) the first window after\n    the press and (b) all five windows after it. Reproduced when the order of the three groups and\n    the six significant pairs of that claim hold there; partially reproduced when the order of the\n    groups holds but some of the six pairs are not significant.\n- id: fig6b-differentiation-index\n  statement: The mean effect size of the differences between areas in their change from baseline grows\n    in the moments before first and final presses, then drops after first presses and stays up after\n    final presses.\n  source: Results, The temporal adaptation of neural timescales varies by area, paragraph 2; Figure 6B\n  quote: the differentiation between areas increased in the moments leading up to the lever presses.\n    However, the two types of events (first and final lever presses) diverge after the event. In\n    particular, the first lever presses display a drop, while the final lever presses display a\n    continuation of this differentiation between areas\n  criterion: For each time point and event type, the mean over the 28 pairs of the absolute\n    rank-biserial correlation of the Mann-Whitney U-test on the change from baseline (Results, as\n    cited), computed as 1 - 2U/(n1 n2), the standard formula. The paper compares the index by eye.\n    Reproduced when (1) for both event types the index is higher in the last window before the press\n    than in the first of the five; (2) for first presses it is lower in the first window after than\n    in the last before; and (3) for final presses the mean index over the five windows after is above\n    the index in the first of the five before, and above the same mean for first presses. Partially\n    reproduced when one or two of the three hold.\n- id: fig5b-first-decrease\n  statement: From just before to just after the first lever press, the change of timescales from\n    baseline falls significantly in all areas.\n  source: Results, The dynamics of neural timescales reflect key foraging events; Figure 5B\n  quote: We found that for all areas, the before-after change from resting-baseline to the first lever\n    press was characterized by a significant attenuation, with slower neural timescales before and\n    faster neural timescales after the event\n  statistics:\n  - about: change from baseline before against after, each area\n    test: one-sided Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 8 comparisons\n  criterion: Per session and area, the change from the task-free baseline at \"the time point preceding and\n    following a lever press event\" (Results, as cited), read as the last window before and the first\n    window after the press, the central window being left out. One-sided Wilcoxon signed-rank test\n    over sessions for a decrease at p < 0.05/8. Reproduced when all eight areas are significant;\n    partially reproduced when five to seven are. No outliers are removed, as the paper removed them\n    only from the plot.\n- id: fig5c-final-increase\n  statement: From just before to just after the final lever press, the change of timescales from\n    baseline rises significantly in all areas.\n  source: Results, The dynamics of neural timescales reflect key foraging events; Figure 5C\n  quote: The final lever press displayed the opposite pattern, with a significant increase in the change\n    from resting-baseline, and ultimately slower neural timescales after the event\n  statistics:\n  - about: change from baseline before against after, each area\n    test: one-sided Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 8 comparisons\n  criterion: As fig5b-first-decrease, for the final press, with the one-sided test for an increase.\n    Reproduced when all eight areas are significant; partially reproduced when five to seven are.\n- id: fig5d-stay-no-change\n  statement: At fourth lever presses followed by a fifth (stay), timescales do not change significantly\n    from before to after the press in any area.\n  source: Results, The dynamics of neural timescales reflect key foraging events; Figure 5D\n  quote: “stay” lever presses did not elicit significant changes in the before-after dynamics of any area\n  statistics:\n  - about: change from baseline before against after, each area, not significant (the paper prints the\n      threshold as p < 0.05)\n    test: two-sided Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \">\"\n    corrected: Bonferroni, 8 comparisons\n  criterion: A claim of absence, judged on the paper's test. As fig5b-first-decrease, for stay presses\n    (Methods, Lever presses), with a two-sided Wilcoxon signed-rank test at p < 0.05/8. Reproduced\n    when no area is significant, not reproduced when any is. The median change per area is reported\n    either way.\n- id: fig5e-leave-increase\n  statement: At fourth lever presses after which the animal leaves the station, timescales rise\n    significantly from before to after the press in all areas, as at final presses.\n  source: Results, The dynamics of neural timescales reflect key foraging events; Figure 5E\n  quote: In contrast, leave lever presses were accompanied by a significant before-after expansion of the\n    magnitude of neural timescales which mimicked that of the final lever presses\n  statistics:\n  - about: change from baseline before against after, each area\n    test: one-sided Wilcoxon signed-rank test\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni, 8 comparisons\n  criterion: As fig5b-first-decrease, for leave presses (Methods, Lever presses), with the one-sided test\n    for an increase. Reproduced when all eight areas are significant; partially reproduced when five\n    to seven are.\n- id: window-size-robust\n  statement: The length of the Hamming window used for the spectra (500, 1000 or 1500 ms) does not\n    affect the areas' relative position in the hierarchy.\n  source: Methods, Timescales estimation, PSD (Supplementary Fig. 6, not supplied)\n  quote: We did not find any evidence for the Hamming window size having an impact on the areas’ relative\n    position in the hierarchy\n  criterion: Needs the LFPs or timescales computed with each window. Spectra with 500 ms windows (250 ms\n    overlap) and 1500 ms windows (750 ms overlap) against the 1 s windows, in 20 sessions with data\n    in all areas, ten per monkey (Methods, as cited); which sessions is not given. The text names no\n    test, and Supplementary Fig. 6 was not supplied. The readings are (a) the order of the areas'\n    median timescales is the same for the three lengths and (b) the Spearman correlation of the order\n    at each other length with that at 1 s, the paper's measure of a stable order, is at least 0.98,\n    its reported mean less its SD.\n"
}
```

```
File created successfully at: claims/manea-2024.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/manea-2024.yaml paper/10.1038-s41467-024-46488-1.txt; grep -nE '—|\brather\b' claims/manea-2024.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/manea-2024.yaml'))['claims']
ids={c['id'] for c in d}
print(len(d),*[(k,sum(k in c for c in d)) for k in('quote','statistics','criterion','expected','data')])
print([x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python - <<'E'
p='claims/manea-2024.yaml';s=open(p).read()
for a,b in [("Results, paragraphs 1 (before","Results, paragraph 1 (before"),
("in more dorsal\n    areas—i.e., the regression coefficients were progressively larger ... displaying","in more dorsal\n    areas ... displaying"),
("our observed hierarchy, but rather exhibited","our observed hierarchy ... exhibited")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/manea-2024.yaml paper/10.1038-s41467-024-46488-1.txt; grep -nE '—|\brather\b' claims/manea-2024.yaml; git status --short claims papers docs
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/manea-2024.yaml` with 33 claims. The quote and schema checker reports 0 problems.

**Text read**
- I read the version of record in full (PMC10925022, flattened XML), including the Methods and figure legends.
- **Not supplied:** Supplementary Information, the Source Data file, the peer review file and a PDF. I saw no figures.
- I went ahead because the main text and Methods carry every main result. Only `window-size-robust` rests on a supplementary figure.
- The paper links no analysis code. I read FOOOF v1.0.0 (commit e27e142), the toolbox it names, and it settles none of the open choices.
- From Dryad I read only the title and description.

**Counts**
- All 33 claims have a quote and a criterion.
- 19 have statistics and 8 have expected values.
- 2 need outside data (`with_inputs`): `lfp-faster-than-spiking` and `hierarchy-differs-from-earlier-work`.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Area medians | all windows pooled; median of session medians |
| Regression of timescale on session time | medians over sessions; all session values pooled |
| Decrease in every session | in every area; in the median over areas |
| Decline in lever presses (no test given) | regression slope; last segment below first |
| Timescale and speed per 10 min segment | mean; median |
| Correlation tests against 0 | one-sided; two-sided |
| Standardized coefficients in the subsampling | within each subsample; over all observations |
| Bayesian model observations | every window; one median per session |
| Meaning of Bayesian b | average step between areas; whole change |
| Time points for hierarchy stability | 1190 windows; ten segments |
| Reference order around presses | task-free; session-wide |
| "Less than 40 cm" displacement | distance from start; start to end; path length |
| Average task-free length | mean of session means; all periods |
| Sessions without a press type | counted as zero; left out |
| Persistence of grouping after final presses | first window; all five windows |
| LFP against spiking ratio | per area; overall medians |
| Window size control (no test given) | same order; Spearman of at least 0.98 |

The Bayesian priors, likelihood, software and grouping are also not given. The criterion uses a Gaussian model with software defaults and no grouping. Most "partially reproduced" thresholds are my own, and the file says so.

**Missing information that claims needed**
- **Sessions per area:** this is the n of most tests, and it appears only in Supplementary Fig. 2.
- **Earlier spiking timescales:** the numbers behind Fig. 1A and 6A are not in the text.
- **Fig. 4 p-value tables:** without them I can't tell whether the paper's own test left isolated significant pairs after the first press. This affects `fig4b-undifferentiated-after-first`.
- **Window size control:** its result is in Supplementary Fig. 6, and the text doesn't name the 20 sessions used.

**Inconsistencies in the paper, recorded in the file**
- Sessions per monkey are 101 and 96 in the Results but 102 and 95 in the Methods.
- Timescales after the final press are said to "continue to increase", yet the regression slopes are significantly below 0. The claim uses the tested statement.
- ACC and DLPFC swap places between the session-wide and task-free orders.

## End of run

17 turns, 4 minutes, $1.47 at API prices, result: success.
