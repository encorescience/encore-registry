# meijer-2020 · claims · run 50970033008

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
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
ls -la paper claims tools; wc paper/*.txt; grep -rl "HT6M-VF" . --include=* 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls papers | head; cat papers/datasets/meijer-2020.yaml; grep -n -A8 "meijer-2020" papers/keys.yaml | head -20; ls claims/meijer-2020.yaml; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -120; ls docs/agents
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

[... 107 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.107636.txt",
 "limit": 1150,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.107636.txt",
 "offset": 1151,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat docs/agents/claims.md; python3 -c "
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1)[:9000])"
```

```
You are the reader for paper `{key}` in the reproduction registry; its data are in {dataset}.{reader_several} The repository is checked out in the current directory. Read docs/protocol.md, the "Reader" section, first: it is the whole method for this run. Look at claims/fouke-2025.yaml for the file format.

Paper: doi:{paper}, "{title}". Its full text is under `paper/`: a `.txt` file per paper (main text, Methods and supplement, with a header saying where it came from), and the PDF where there is one. Read the text; open a PDF page only to read a figure or a table that the text garbles. If the full text, the Methods, or a supplement the results rest on is missing, stop and say what is missing: write no claims. Never write claims from the abstract. You may read the code the paper links to. Do not look at the dataset's data or its files; its title and description on the archive are enough to know which experiments it is meant to hold.

{existing}

Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py {claims} paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `{claims}` is kept.

Provenance for the opening comment: written by an agent (model "{model}", Claude Code, runner "{runner}"), {date}, protocol as stated in docs/protocol.md.

Write prose plainly: no em dashes, never the word "rather". YAML plain scalars must not contain ": " (colon space).

Your final message is a report: the text read (version, supplement), the number of claims and how many have quotes, statistics and criteria; the details the paper leaves open and the readings named for each; anything missing from the paper that a claim needed. Be concise.

Run every command in the foreground and wait for it to finish.
{

[... 342 more lines not kept]
```

**Agent**

The text includes the Methods and supplement. Next I'll check the linked model code, the archive description and the figures.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/m && cd $TMPDIR/m && (git clone -q https://github.com/ModelDBRepository/263992 mdl 2>&1 | tail -3; cd mdl && git log -1 --format='%H %cd' && ls -laR . | grep -v '\.git/' | head -60; wc -c $(git ls-files))
```

```
4e6b1f61cca64ffbc105ece671466a0cbd9db1a6 Sat Apr 18 11:10:01 2020 -0400
.:
total 100
drwxr-xr-x 3 runner runner  4096 Dec 22 04:19 .
drwxr-xr-x 3 runner runner  4096 Dec 22 04:19 ..
drwxr-xr-x 7 runner runner  4096 Dec 22 04:19 .git
-rw-r--r-- 1 runner runner   105 Dec 22 04:19 bringparam.m
-rw-r--r-- 1 runner runner  1595 Dec 22 04:19 main1.m
-rw-r--r-- 1 runner runner 17018 Dec 22 04:19 main1.png
-rw-r--r-- 1 runner runner  1218 Dec 22 04:19 main2.m
-rw-r--r-- 1 runner runner 18390 Dec 22 04:19 main2_1.png
-rw-r--r-- 1 runner runner 20589 Dec 22 04:19 main2_2.png
-rw-r--r-- 1 runner runner  1035 Dec 22 04:19 parameters.m
-rw-r--r-- 1 runner runner  1122 Dec 22 04:19 readme.html
-rw-r--r-- 1 runner runner  2202 Dec 22 04:19 trial.m

./.git:
total 48
drwxr-xr-x 7 runner runner 4096 Dec 22 04:19 .
drwxr-xr-x 3 runner runner 4096 Dec 22 04:19 ..
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls papers/match | grep -i -E "ht6m|ebrains|meijer" | head; grep -rli "ht6m-vf" papers docs 2>/dev/null | head; grep -n -i -A25 "ebrains" docs/archives.md | head -80
```

```
ebrains-12x0-nby.yaml
ebrains-1cc5-0be.yaml
ebrains-3nts-q0b.yaml
ebrains-3pmm-fpw.yaml
ebrains-42nk-ryf.yaml
ebrains-487v-4aq.yaml
ebrains-5ge0-6mf.yaml
ebrains-6c7v-hkw.yaml
ebrains-74dx-jvc.yaml
ebrains-7njq-anh.yaml
papers/manifest.yaml
papers/match/ebrains-ht6m-vf.yaml
papers/datasets/meijer-2020.yaml
```

**Agent calls Bash**

```bash
cd  python3 -c "import fitz" 2>&1; which pdftoppm; for p in 3 5 8 9; do pdftoppm -r 110 -f $p -l $p -png paper/10.1016-j.celrep.2020.107636.pdf $TMPDIR/p 2>&1 || python3 -c "
import fitz,os
d=fitz.open('paper/10.1016-j.celrep.2020.107636.pdf');d[$p-1].get_pixmap(dpi=110).save(os.environ['TMPDIR']+'/p-$p.png')"; done; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/ebrains-ht6m-vf.yaml; cd $TMPDIR/m/mdl; for f in *.m readme.html; do echo "== $f"; cat $f; done
```

```
# Whether each paper EBRAINS:ht6m-vf names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: ebrains
  id: ht6m-vf
date: '2026-12-22'
papers:
- doi: 10.1016/j.celrep.2020.107636
  relation: IsDocumentedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: partial
  by: agent
  reason: The dataset is the paper's own two-photon and behavioural recordings from V1 and AL in the audiovisual detection task, but its file list names only 6 subjects (5 with V1 files, 4 with AL files) where the paper reports 9 mice (8 with V1, 7 with AL). The behavioural, V1 and AL findings can be tested on that subset, with fewer animals than the paper used; whether pupil data are included is not stated in the metadata, and the V1 to AL network model is on ModelDB.
  evidence:
  - source: Results
    quote: "V1: 1,149 ± 95 trials, n = 8 mice, total of 32 recording sessions; AL: 1,175 ± 54 trials, n = 7 mice, total of 28 recording sessions"
[... 226 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.celrep.2020.107636.pdf",
 "pages": "3,5,8,9"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install pymupdf 2>&1 | tail -2; $TMPDIR/v/bin/python - <<'E'
import fitz,os
d=fitz.open('paper/10.1016-j.celrep.2020.107636.pdf')
for p in (3,5,8,9): d[p-1].get_pixmap(dpi=150).save(os.environ['TMPDIR']+f'/p{p}.png')
s=fitz.open('paper/10.1016-j.celrep.2020.107636.supp.pdf')
for p in (3,5,7,8,10): s[p-1].get_pixmap(dpi=120).save(os.environ['TMPDIR']+f'/s{p}.png')
E
ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s3.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s8.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E' 2>/dev/null
import fitz
d=fitz.open('paper/10.1016-j.celrep.2020.107636.pdf')
for p,x in((4,(300,100,590,760)),):
    pass
for p in (4,5,6,7,9,10): d[p-1].get_pixmap(dpi=110).save(__import__('os').environ['TMPDIR']+f'/t{p}.png')
E
ls claims | wc -l; grep -l "archive: ebrains" papers/datasets/*.yaml | head -4
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/t7.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
head -45 claims/beest-2019.yaml; grep -h -i -B1 -A3 "tolerance.*SEM\|SEM.*tolerance" claims/beest-2019.yaml claims/arsenault-2019.yaml claims/b*.yaml | head -50
python3 - <<'E'
from math import comb,erf,sqrt
def up(k,n,p): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
for nm,v,a in(('AV',26,39),('both',10,25),('V',45,20)):
    p=v/81; q=a/84; pl=(v+a)/165; z=(q-p)/sqrt(pl*(1-pl)*(1/81+1/84))
    t=up(a,84,p) if q>p else 1-up(a+1,84,p)
    print(nm,round(100*p,1),round(100*q,1),'binom1',t,'z',z,'p2',1-erf(abs(z)/sqrt(2)))
E
```

```
# Claims for van Beest, Mukherjee, Kirchberger et al. on EBRAINS dataset VKV1-X9C.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-21, protocol as stated in docs/protocol.md (version pilot-20).
#
# Text read: paper/10.2139-ssrn.3441090.txt. The registry names the SSRN preprint
# (doi:10.2139/ssrn.3441090, "A Fovea-Like Representation of Space in Mouse Visual Cortex"),
# but the text supplied is its version of record, "Mouse visual cortex contains a region of
# enhanced spatial resolution", Nature Communications 12, 4029 (2021),
# doi:10.1038/s41467-021-24311-5: main text, Methods, Supplementary Information
# (Supplementary Figs. 1 to 8), the peer review file and the reporting summary. All claims are
# read from the version of record. The PDF could not be rendered in this run, so figure
# values are taken from the text layer of the PDF where it prints them.
#
# Code read: https://github.com/fattsmellf/Focea-pRF-Fits at commit
# af76819185656949417ef93cb73537abbe8f41c3 (README.md and pRF_examplecode.m). It fits the
# wide-field pRF model to one example session: every other pixel of the 800 x 800 image (a
# 400 x 400 map), a regression without constant for each Gaussian (lscov), Gaussians whose
# gain beta is negative set to infinite error, the Gaussian of least squared error kept,
# FWHM = 2 sqrt(2 ln 2) sigma, and fit quality as Pearson's r between the prediction and the
# 31 evoked responses. The Code Availability statement says the rest of the analysis code is
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
$TMPDIR/v/bin/python - <<'E' 2>/dev/null
import fitz
d=fitz.open('paper/10.1016-j.celrep.2020.107636.pdf')
for i,p in enumerate(d):
    for w in p.get_text('dict')['blocks']:
        for l in w.get('lines',[]):
            t=''.join(s['text'] for s in l['spans'])
            if '10' in t and ('\ufffd' in t or '\x01' in t) and ('p <' in t or 'p<' in t or t.strip().startswith('10')): print(i+1,repr(t[:120]))
E
```

Result: not kept, because it reads the paper's text.

**Agent**

The text, figures, supplement and model code are all read. Next is the claims file.

**Agent calls Bash**

```bash
cat > claims/meijer-2020.yaml <<'EOF'
# Claims for Meijer, Marchesi, Mejias, Montijn, Lansink & Pennartz (2020), Cell Reports 31,
# 107636, tested on EBRAINS HT6M-VF.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-22, protocol as stated in docs/protocol.md (version pilot-20).
#
# Text read: paper/10.1016-j.celrep.2020.107636.txt, the version of record (main text, STAR
# Methods) with its supplement (Methods S1, Figures S1 to S5). The figures were read from the PDFs.
# The text file garbles the minus sign of exponents; "p < 10-5" and the like were read from
# the PDF. No data and no data file of the dataset were seen. What is known of it here is the
# registry's match record, which quotes the archive's description and says that its file list
# names 6 subjects (5 with V1 files, 4 with AL files), fewer than the paper's 9 mice.
#
# Code read: the paper links only the computational model, ModelDB 263992, read at
# https://github.com/ModelDBRepository/263992 commit 4e6b1f61cca64ffbc105ece671466a0cbd9db1a6
# (main1.m makes Figure 3B, main2.m Figures 3C and 3D, parameters.m, trial.m). The code of the
# data analysis is not public ("available from the Lead Contact upon request"), so no code
# settles what the Methods leave open below.
#
# Data the paper describes:
# - 9 male C57BL/6 mice; V1 imaged in 8 and AL in 7 (6 mice in both, 2 V1 only, 1 AL only). V1
#   32 sessions and 1,149 +/- 95 trials per mouse; AL 28 sessions and 1,175 +/- 54 trials.
#   3 to 6 recording days per imaging location, the same neurons found on each day. Mice did
#   260 +/- 11 trials per day and 1902 +/- 153 in total.
# - Two-photon GCaMP6f imaging of layer II/III at 25.4 Hz, 365 x 365 um, 130 to 195 um deep.
#   dF/F0 per neuron, F0 the lower half of the fluorescence in a 30 s window before each frame.
# - Trials last 1 s, 3 to 5 s apart. Types: visual staircase (25%, 0.5 to 15% contrast),
#   auditory staircase (25%, 65 to 80 dB), audiovisual staircase (25%, the last used visual and
#   auditory intensities), visual 100% contrast (6.25%), auditory 90 dB (6.25%), both together
#   (6.25%), blank (6.25%). Gratings move at 90, 210 or 330 degrees. A lick during the stimulus is
#   a hit, none is a miss; a lick in a blank trial is a false alarm.
# - Also lick times, and pupil size from video of the right eye.
# - Responsive neurons pooled over mice: 264 in V1, 253 in AL.
#
# Methods shared by the criteria (all from the paper):
# M1 Sessions with a false alarm rate above 45% are excluded (Methods, Behavioral task).
# M2 A neuron's response in a trial is its maximum dF/F0 in the 500 ms after stimulus onset, blank
#    trials included (Methods, Two-photon calcium imaging).
# M3 Neural analyses use responsive neurons only (Results, paragraph 3): the response in high
#    intensity uni- or multisensory trials exceeds the average in blank trials by at least one SD.
#    Each modality (V 100%, A 90 dB, AV) is tested and one is enough.
# M4 A neuron's visual response is that to its preferred direction (Results, paragraph 4).
# M5 Low contrast is 2 to 4% in Figure 2A and 0 to 12% in the cross-modal analyses (Figure 4C and
#    4G legends); high contrast is 100%. Contrast bins are 0-2, 2-4, 4-12 and 100%
#    (Figures 2C and 4F).
# M6 Threshold or staircase trials are those of the staircases, without the 100% and 90 dB trials.
# M7 The test is the one the paper names for the result. Its general rule (Quantification and
#    Statistical Analysis) is a parametric test unless a Jarque-Bera test gives p < 0.05, and
#    then the rank-based equivalent; where that rule and the named test differ on the data at
#    hand, the named test decides and the other is shown. Significance is p < 0.05, two-sided (the
#    paper names no one-sided test).
#
# Details the paper leaves open, with the readings it allows. A criterion that cites one of these
# is run under each reading listed.
# O1 Recording days. (a) A neuron's trials are pooled over its recording days, as the paper follows
#    the same neurons over days and counts each once; (b) the measure is computed per session and
#    averaged over days. (a) is the better supported.
# O2 The SD of M3. (a) SD of the neuron's responses over blank trials; (b) SD over the high
#    intensity trials compared. (a) is the better supported by the wording.
# O3 Preferred direction. The direction with the largest mean response, taken from (a) the 100%
#    contrast visual trials, as in Figure S1H; (b) all visual-only trials.
# O4 Trials behind Figure 2A to 2E, S2H and S2I. The paper restricts the decoding (Figure 2F to
#    2I) and the cross-modal analyses (Figure 4) to hit trials and says nothing for these.
#    (a) All trials; (b) hit trials only.
# O5 Modulation index. It is not defined; the Results say only that it is positive when the tone
#    enhances the visual response. (a) The neuronal d' of Equation 5, the only such metric in
#    the Methods, with its sign reversed, (mean AV - mean V) / sqrt((varV + varAV) / 2); (b) the
#    contrast ratio (AV - V) / (AV + V) of the mean responses. In both, a neuron is modulated when
#    its absolute d' exceeds the 95th percentile of 500 shuffles of the V and AV labels
#    (Methods, Neuronal d').
# O6 Significance of a hit neuron. The Results ask that the reportability (AUC) is above 0.5 and
#    its bootstrapped 95% confidence interval excludes 0.5. The Methods shuffle the hit and
#    miss labels 500 times and ask that "the lower bound of the 95th percentile of the
#    bootstrapped distribution was > 0.5", which a label shuffle centred on 0.5 cannot meet.
#    (a) Trials resampled with replacement 500 times, the 2.5th percentile of the AUC above 0.5;
#    (b) as (a) with the 5th percentile; (c) labels shuffled 500 times, the observed AUC above the
#    97.5th percentile of the shuffles; (d) as (c) with the 95th percentile.
# O7 Psychometric and decoder thresholds. The logistic fit is on log10 contrast (or dB) and the
#    threshold is the midpoint between the lower and upper boundary of the fitted function.
#    (a) The boundaries are the lowest and highest values the fitted curve attains over the
#    tested range ("minimum- and the maximum-attained values", Results); (b) they are the
#    asymptotes 0 and 1, so the threshold is the 50% point. Whether blank trials enter the
#    behavioural fits is not stated for Figure 1; (i) left out, (ii) entered at 0.1% contrast
#    or 60 dB, where the axes of Figures 1F, 1H and 2G start. For Figure 2 the Methods exclude false
#    alarm trials from the behavioural fit.
# O8 Likelihood of the Bayesian decoder. The paper gives leave-one-out cross-validation and the
#    product of the posteriors over neurons (Equation 3), and cites Montijn et al. (2015) for the
#    likelihood. A Gaussian per neuron and class is the standard choice, and the form the paper
#    names for its other Bayesian decoder (Methods, Hit-miss decoding). No class prior is
#    mentioned, so none is used. Decoding is per mouse and area. Days are as in O1, where (b)
#    here means one decoder per session.
# O9 FDR correction. Neither the procedure nor the family is given. Benjamini-Hochberg is the
#    standard choice. (a) The family is the tests of the figure panel; (b) the uncorrected p is
#    shown beside it.
# O10 Z-scoring for the hit-miss difference (Figure 5A and 5B). (a) Each neuron's dF/F0 trace is
#    z-scored over its recording session; (b) the per-trial responses (M2) of a neuron are z-scored
#    over all its trials.
#
# Tolerances. A mean printed with an SEM over mice takes that SEM as its tolerance; every other
# value takes 10% of the reported value.
#
# Places where the paper disagrees with itself, kept in the claims they touch: the legend of Figure
# 5F compares V1 visual with V1 audiovisual where the Results compare V1 with AL; the decoding of
# stimulus type in AL is given with n = 8 mice where AL was imaged in 7; the significance rule
# for hit neurons (O6); a Wilcoxon signed-rank test, which needs pairs, for V1 against AL
# neurons (Figure 4H). Findings given as "data not shown" (response reliability, population
# sparseness, weakly against strongly responsive cells) have no claim.
schema_version: 2
paper: doi:10.1016/j.celrep.2020.107636
claims:
- id: fig1e-multisensory-detection-benefit
  statement: Mice respond more often to audiovisual than to visual or auditory staircase stimuli;
    the response rate rises by 16.8% from visual to audiovisual stimuli.
  source: Results, paragraph 2; Figure 1E
  quote: compared to visual and auditory stimuli across stimulus contrasts (16.8% ± 1.9% increase of
    response rate between visual and audiovisual stimuli
  statistics:
  - test: one-way ANOVA with post hoc Tukey-Kramer
    p: 1.0e-5
    p_relation: "<"
    n: 9 mice
  expected:
    quantity: increase of response rate from visual to audiovisual stimuli, mean over mice
    value: 16.8
    tolerance: 1.9
    unit: "%"
  criterion: Response rate (hits over trials) per mouse over all visual, auditory and audiovisual
    staircase trials (M6; Figure 1E legend), sessions as M1. One-way ANOVA over the three
    types with mice as observations and Tukey-Kramer post hoc tests. The size of the increase can
    be read as (a) the difference in percentage points or (b) the increase relative to
    the visual rate. Reproduced when audiovisual exceeds both others at p < 0.05 and the increase
    is within tolerance under one reading; partially reproduced when only the tests hold, or when
    audiovisual exceeds only one of the two.
- id: false-alarm-and-lapse-rates
  statement: Mice lick seldom in blank trials (false alarm rate 21.0%) and seldom miss high
    intensity stimuli (lapse rates 4.0% visual, 8.0% auditory, 2.1% audiovisual).
  source: Results, paragraph 1; Figure S1A
  quote: >-
    the rate of licking in blank trials, in which no stimulus was shown, was relatively low
    (false-alarm rate: 21.0% ± 2.4%, mean ± SEM., n = 9; Figure S1A). Mice were highly motivated to
    perform the task, as revealed by the low rates of omitted responses
  expected:
  - quantity: false alarm rate, mean over mice
    value: 21.0
    tolerance: 2.4
    unit: "%"
  - quantity: lapse rate, 100% contrast visual trials
    value: 4.0
    tolerance: 0.8
    unit: "%"
  - quantity: lapse rate, 90 dB auditory trials
    value: 8.0
    tolerance: 0.8
    unit: "%"
  - quantity: lapse rate, 100% contrast and 90 dB audiovisual trials
    value: 2.1
    tolerance: 0.7
    unit: "%"
  criterion: Per mouse, the fraction of blank trials with a response (Methods, Behavioral task) and
    of each high intensity trial type without one, averaged over mice, sessions as M1. The
    auditory tolerance is 10% of the value, because the printed SEM (0.3%) is smaller than the
    error bar drawn in Figure S1A. Reproduced when all four are within tolerance; partially
    reproduced when two or three are.
- id: figs1a-lapse-rates-similar
  statement: Response rates to high intensity visual, auditory and audiovisual stimuli do not
    differ.
  source: Figure S1A legend
  quote: Response rates for high intensity stimuli were not significantly different for V, A, or AV
    trials
  statistics:
  - test: one-way ANOVA
    p: 0.097
    n: 9 mice
  criterion: A claim of absence, judged on the paper's test, a one-way ANOVA over V (100%), A (90 dB)
    and AV (both) response rates with mice as observations. Reproduced when p >= 0.05. The three
    mean rates are given either way.
- id: perceptual-thresholds
  statement: The mean perceptual threshold is 1.3% contrast for visual and 72.9 dB for auditory
    stimuli.
  source: Results, paragraph 2
  quote: The mean visual perceptual threshold across mice was 1.3% ± 0.3% contrast and the mean
    auditory threshold was 72.9 dB ± 0.7 dB
  expected:
  - quantity: visual detection threshold, mean over mice
    value: 1.3
    tolerance: 0.3
    unit: "% contrast"
  - quantity: auditory detection threshold, mean over mice
    value: 72.9
    tolerance: 0.7
    unit: dB
  criterion: Per mouse, logistic regression (binomial, as MATLAB glmfit) of response on log10
    contrast for visual-only trials and on dB for auditory-only trials, all recording days merged
    (Methods, Behavioral analysis), threshold and blank trials as O7. Reproduced when both
    are within tolerance under one reading of O7; partially reproduced when one is.
- id: fig1g-sound-lowers-visual-threshold
  statement: A subthreshold sound given with the visual stimulus lowers the visual detection
    threshold and steepens the psychometric curve.
  source: Results, paragraph 2; Figure 1F and 1G
  quote: facilitated visual stimulus detection performance, which was demonstrated by a significantly
    lower visual detection threshold and a steepening of the slope of the psychometric curve
    compared with the visual-only condition
  statistics:
  - about: threshold, visual against visual with subthreshold sound
    test: paired t test
    p: 0.009
    n: 9 mice
  - about: slope, visual against visual with subthreshold sound
    test: paired t test
    p: 0.035
    n: 9 mice
  criterion: Per mouse, psychometric fits as in perceptual-thresholds for visual-only trials and for
    audiovisual trials whose sound is below the auditory threshold (Methods, Behavioral analysis),
    taken as the mouse's own threshold because the Methods print the bound as 72.7 +/- 0.7 dB. The
    slope is not defined; (a) the regression coefficient on log10 contrast, (b) the steepest
    gradient of the fitted curve. Reproduced when paired t tests over mice give p < 0.05 for a
    lower threshold and for a steeper slope; partially reproduced when one does.
- id: fig1i-light-lowers-auditory-threshold
  statement: A subthreshold visual stimulus given with the sound lowers the auditory detection
    threshold and steepens the psychometric curve.
  source: Results, paragraph 2; Figure 1H and 1I
  quote: the cross-modal facilitation of auditory detection performance by a subthreshold visual
    stimulus (AV) resulted in a lowering of the detection threshold and a steepening of the slope
    of the psychometric curve
  statistics:
  - about: threshold, auditory against auditory with subthreshold visual stimulus
    test: paired t test
    p: 0.001
    p_relation: "<"
    n: 9 mice
  - about: slope, auditory against auditory with subthreshold visual stimulus
    test: paired t test
    p: 0.008
    n: 9 mice
  criterion: As fig1g-sound-lowers-visual-threshold, with auditory-only trials against audiovisual
    trials whose contrast is below the mouse's visual threshold (Methods, Behavioral analysis,
    0.5% to 1.2 +/- 0.2% contrast), fitted on dB, with the same readings of the slope.
    Reproduced when paired t tests over mice give p < 0.05 for a lower threshold and for a steeper
    slope; partially reproduced when one does.
- id: figs1b-reaction-times
  statement: Reaction times are shorter for more intense stimuli whatever the modality, and longer
    for visual-only than for auditory-only and audiovisual stimuli, which do not differ.
  source: Figure S1B legend
  quote: Reaction times were lower for higher intensity stimuli, regardless of stimulus type ... Mice
    responded significantly more slowly to visual-only stimuli compared to auditory-only and
    audiovisual stimuli ... There was no significant difference between auditory-only and
    audiovisual reaction times.
  statistics:
  - about: effect of intensity
    test: two-way ANOVA
    p: 1.0e-4
    p_relation: "<"
    n: 9 mice
  - about: visual-only against auditory-only and audiovisual
    test: two-way ANOVA with post hoc Tukey-Kramer
    p: 0.0001
    n: 9 mice
  criterion: Reaction time is taken as the time from stimulus onset to the first lick of the response
    in hit trials. Per mouse, its mean for V, A and AV in three intensity classes, high (100%
    and 90 dB), supra-threshold and sub-threshold staircase trials (Figure S1B legend). Two-way
    ANOVA on intensity and modality with Tukey-Kramer post hoc tests, mice as observations.
    How audiovisual trials are classed is not stated; (a) by the visual and the auditory
    component both being below, or both above, their thresholds, (b) by the visual component
    alone. Reproduced when the intensity effect has p < 0.05 with shorter times at high
    intensity, visual is slower than both others at p < 0.05, and auditory against audiovisual
    has p >= 0.05; partially reproduced when only the intensity effect or only the slower
    visual responses hold.
- id: fig1m-responsive-fraction
  statement: About a third of neurons respond to at least one stimulus modality, 29.3% in V1 and
    34.5% in AL.
  source: Results, paragraph 3; Figure 1M
  quote: In V1, 29.3% ± 3.5% (mean ± SEM over mice) of neurons were responsive to at least one
    stimulus modality ... In area AL, a similar percentage of neurons was stimulus responsive
    (34.5% ± 3.1%
  expected:
  - quantity: responsive neurons in V1, mean over mice
    value: 29.3
    tolerance: 3.5
    unit: "%"
  - quantity: responsive neurons in AL, mean over mice
    value: 34.5
    tolerance: 3.1
    unit: "%"
  criterion: Responsive neurons as M2 and M3, percentage of all recorded neurons per mouse and area,
    mean over mice, under the readings O1, O2 and O3 (the preferred direction for V and AV trials,
    M4). Reproduced when both areas are within tolerance under one reading; partially reproduced
    when one area is. The reading that matches is the first to use in the claims that depend on
    this one. The counts pooled over mice are reported beside the paper's 264 and 253.
- id: fig1m-no-area-difference
  statement: The percentage of responsive neurons does not differ between V1 and AL.
  source: Results, paragraph 3; Figure 1M
  quote: a similar percentage of neurons was stimulus responsive (34.5% ± 3.1%; two sample t test of
    V1 versus AL, p = 0.29
  statistics:
  - test: two-sample t test, V1 against AL
    p: 0.29
    n: 8 mice with V1 and 7 with AL
  criterion: A claim of absence, judged on the paper's test, a two-sample t test of the percentages
    per mouse, V1 against AL. Reproduced when p >= 0.05. The difference of the means is given
    either way.
  depends_on:
  - fig1m-responsive-fraction
- id: responsive-fraction-per-condition
  statement: The proportions of neurons responsive to visual, to audiovisual and to auditory
    stimuli are similar in V1 and AL.
  source: Results, paragraph 4
  quote: The proportions of responsive neurons in V1 and AL were similar for each stimulus condition
    (visual, audiovisual, and auditory)
  criterion: A claim of absence. The paper prints no test here; the test it uses for all responsive
    neurons (two-sample t test over mice, Figure 1M) is applied to the percentage responsive
    in each of the three high intensity conditions alone. Reproduced when all three give p >= 0.05.
  depends_on:
  - fig1m-responsive-fraction
- id: auditory-responsive-neurons
  statement: Few neurons respond to sound alone (2.7% in V1, 2.5% in AL), and about half of these
    also respond to a visual stimulus.
  source: Results, paragraph 4; Figure S2A and S2D
  quote: >-
    a small percentage of neurons was responsive to auditory stimulation without any visual
    stimulation (V1: 2.7% ± 0.9%, AL: 2.5% ± 0.8%); approximately half of these neurons also
    responded to a visual stimulus
  expected:
  - quantity: neurons responsive to auditory-only stimuli in V1
    value: 2.7
    tolerance: 0.9
    unit: "%"
  - quantity: neurons responsive to auditory-only stimuli in AL
    value: 2.5
    tolerance: 0.8
    unit: "%"
  criterion: Neurons that pass M3 in 90 dB auditory-only trials, mean over mice. The denominator can
    be read as (a) responsive neurons, as in the legends of Figure S2A and S2D (8 of 264, 6 of
    253), or (b) all recorded neurons. "Half" is judged on the counts pooled over mice in the
    legends (5 of 8 in V1, 3 of 6 in AL also respond to visual and audiovisual stimuli).
    Reproduced when both percentages are within tolerance under one reading and between 40% and
    70% of the pooled neurons (62.5% and 50% widened by 10% of each bound, 45% to 69%, rounded
    outward) also respond to visual stimuli; partially reproduced when the percentages hold in one
    area, or in both without the half.
  depends_on:
  - fig1m-responsive-fraction
- id: figs1h-stable-preferred-direction
  statement: The preferred direction of neurons is stable over recording days.
  source: Results, paragraph 4; Figure S1G and S1H
  quote: The preferred direction of neurons was stable over days (Figures S1G and S1H)
  criterion: The paper shows four example V1 neurons over four days, with responses to the three
    directions at 100% contrast, and gives no population measure, so the measure is open. For
    responsive neurons the preferred direction is taken per day from the 100% contrast visual
    trials. Readings are (a) for each pair of consecutive days, the fraction of neurons with the
    same preferred direction, against the one third expected by chance; (b) the fraction of
    neurons with one preferred direction on all their days. Reproduced when more than half of the
    neurons keep their direction under both; partially reproduced when that holds for (a) only.
    Matching neurons across days needs an identifier or a shared order in the dataset.
  depends_on:
  - fig1m-responsive-fraction
- id: fig2a-al-stronger-low-contrast
  statement: At low visual contrast (2 to 4%) AL neurons respond more strongly than V1 neurons.
  source: Results, AL Is More Sensitive to Weak Stimuli, paragraph 1; Figure 2A and 2C
  quote: Neurons in area AL showed a significantly stronger mean response to low-contrast (2%–4%
    contrast) visual stimuli compared to neurons in V1
  statistics:
  - test: Wilcoxon rank-sum
    p: 0.007
    n: 264 V1 and 253 AL neurons
  criterion: Per responsive neuron, the mean over visual-only trials of 2 to 4% contrast of the
    response M2 to the preferred direction (M4). Wilcoxon rank-sum test of AL against V1 neurons
    pooled over mice. Readings O1, O2, O3 and O4; the maximum may also be taken (ii) of the
    neuron's trial-averaged trace in 0 to 500 ms instead of (i) per trial, as the text says
    "maximum fluorescence in 0-500-ms window" and Methods define it per trial. Reproduced when
    p < 0.05 with AL higher; partially reproduced when AL is higher without p < 0.05.
  depends_on:
  - fig1m-responsive-fraction
- id: fig2b-v1-stronger-high-contrast
  statement: At 100% visual contrast V1 neurons respond more strongly than AL neurons.
  source: Results, AL Is More Sensitive to Weak Stimuli, paragraph 1; Figure 2B and 2C
  quote: Contrary to low contrasts, high-contrast stimulation (100%) elicited significantly stronger
    V1 responses to visual stimuli than AL responses
  statistics:
  - test: Wilcoxon rank-sum
    p: 0.01
    n: 264 V1 and 253 AL neurons
  criterion: As fig2a-al-stronger-low-contrast, with 100% contrast visual-only trials and the same
    readings. Reproduced when p < 0.05 with V1 higher; partially reproduced when V1 is higher
    without p < 0.05.
  depends_on:
  - fig1m-responsive-fraction
- id: fig2e-al-lower-neurometric-threshold
  statement: AL neurons have lower neurometric thresholds for visual contrast than V1 neurons.
  source: Results, AL Is More Sensitive to Weak Stimuli, paragraph 2; Figure 2D and 2E
  quote: Neurons in AL showed significantly lower neurometric thresholds compared to V1 neurons
  statistics:
  - test: Wilcoxon rank-sum
    p: 0.001
  criterion: Per responsive neuron, the mean response in three equally populated contrast bins of the
    visual staircase trials, in blank trials (0%) and at 100%, against log10 of the mean contrast,
    fitted with the four-parameter cumulative Gaussian of Equation 2 (Methods, Neurometric
    psychophysics); the threshold is the contrast midway between the lower and upper boundary. The
    place of 0% on a log axis is not stated and is set to 0.1%, where Figure 2D draws it.
    Which fits were kept is not stated; (a) every fit that converges with a threshold between
    0.1% and 100%, (b) every fit that converges. Readings O1 to O4. Reproduced when a
    rank-sum test over neurons gives p < 0.05 with AL lower; partially reproduced when AL is lower
    without p < 0.05.
  depends_on:
  - fig1m-responsive-fraction
- id: hit-rate-same-v1-and-al-sessions
  statement: Visual hit rates are the same in V1 and AL recording sessions (0.69 against 0.68).
  source: Results, AL Is More Sensitive to Weak Stimuli, paragraph 2
  quote: >-
    better behavioral performance during AL compared to V1 recording sessions (visual-only hit
    rates; V1: 0.69 ± 0.04, AL: 0.68 ± 0.02; two-sample t test, p = 0.90)
  statistics:
  - test: two-sample t test, V1 against AL sessions
    p: 0.9
  expected:
  - quantity: visual-only hit rate, V1 sessions
    value: 0.69
    tolerance: 0.04
  - quantity: visual-only hit rate, AL sessions
    value: 0.68
    tolerance: 0.02
  criterion: A claim of absence, judged on the paper's test, a two-sample t test of hit rates in V1
    against AL sessions. Open are the trials, (a) visual staircase trials, whose rate in Figure
    1E is near 0.69, or (b) all visual-only trials; and the observation, (i) mouse or (ii)
    session. For the test, absence is judged on (a) with mice, and the others are shown.
    Reproduced when p >= 0.05 and both rates are within tolerance under one reading; partially
    reproduced when only the test holds.
- id: figs2hi-audiovisual-sensitivity
  statement: AL neurons are also more sensitive than V1 neurons to audiovisual stimuli, with stronger
    responses at low contrast, weaker responses at 100% contrast and lower neurometric thresholds.
  source: Results, AL Is More Sensitive to Weak Stimuli, paragraph 4; Figure S2H and S2I
  quote: AL neurons responded more strongly to low-contrast audiovisual stimuli and more weakly to
    high-contrast audiovisual stimuli compared to V1 neurons (Figures S2H and S2I)
  statistics:
  - about: neurometric thresholds, AL against V1
    test: Wilcoxon rank-sum
    p: 0.05
    p_relation: "<"
  - about: population response at 2 to 4% and at 100% contrast, AL against V1
    test: Wilcoxon rank-sum
    p: 0.01
    p_relation: "<"
  criterion: The analyses of fig2a, fig2b and fig2e repeated on audiovisual trials, by the visual
    contrast of the trial, with the same readings. Reproduced when rank-sum tests give p < 0.05 for
    AL higher at 2 to 4%, V1 higher at 100% and AL lower in threshold; partially reproduced
    when one or two of the three do.
  depends_on:
  - fig1m-responsive-fraction
- id: fig2f-decoder-beats-single-neurons
  statement: Decoders of population activity detect the visual stimulus at much lower contrasts than
    single neurons.
  source: Results, AL Is More Sensitive to Weak Stimuli, paragraph 4; Figure 2F
  quote: The thresholds of the decoders were indeed much lower compared to the average threshold of
    single neurons
  statistics:
  - test: Wilcoxon rank-sum
    p: 1.0e-3
    p_relation: "<"
  criterion: Per mouse and area, a Bayesian maximum-likelihood decoder of blank against staircase
    trials with leave-one-out cross-validation (Methods, Decoding stimulus presence; O8), on hit
    trials (Results), visual-only. Logistic regression of "present" on log10 contrast, threshold
    as O7. Hits at 100% contrast are decoded with the same likelihoods, since the curves of
    Figure 2G run to 100%, and the fit without them is shown. A rank-sum test compares the decoder
    thresholds of all mice and areas with the single-neuron thresholds of
    fig2e-al-lower-neurometric-threshold; per area it is shown too. Reproduced when p < 0.05 with
    the decoder lower.
  depends_on:
  - fig1m-responsive-fraction
  - fig2e-al-lower-neurometric-threshold
- id: decoder-al-lower-threshold-than-v1
  statement: Decoding stimulus presence from AL populations gives lower detection thresholds than
    decoding from V1 populations.
  source: Results, AL Is More Sensitive to Weak Stimuli, paragraph 4; Figure 2G and 2I
  quote: decoding stimulus presence from AL population activity resulted in significantly lower
    detection thresholds compared to V1 populations
  statistics:
  - test: Wilcoxon rank-sum
    p: 0.037
    n: 8 V1 and 7 AL mice
  criterion: Decoder thresholds as in fig2f-decoder-beats-single-neurons, one per mouse and area, V1
    against AL by rank-sum test. The text does not say which trials; (a) visual-only, (b)
    visual-only and audiovisual thresholds together, as the paragraph covers both. Reproduced when
    p < 0.05 with AL lower; partially reproduced when AL is lower without p < 0.05.
  depends_on:
  - fig2f-decoder-beats-single-neurons
- id: fig2i-no-audiovisual-shift-in-decoders
  statement: The decoder thresholds of V1 and of AL do not shift between visual and audiovisual
    stimuli.
  source: Results, AL Is More Sensitive to Weak Stimuli, paragraph 5; Figure 2H and 2I
  quote: there was no significant shift in the neurometric threshold in the audiovisual compared to
    visual-only stimuli for both V1
  statistics:
  - about: V1, audiovisual against visual-only
    test: paired Wilcoxon signed-rank
    p: 0.39
    n: 8 mice
  - about: AL, audiovisual against visual-only
    test: paired Wilcoxon signed-rank
    p: 0.75
    n: 7 mice
  criterion: A claim of absence, judged on the paper's test, a paired Wilcoxon signed-rank test over
    mice of the decoder thresholds for audiovisual against visual-only hit trials, in V1 and
    in AL. Audiovisual trials are decoded as visual-only ones are, by their visual contrast.
    Reproduced when both give p >= 0.05; partially reproduced when one does. The mean shift is
    given, and the smallest p the number of mice allows.
  depends_on:
  - fig2f-decoder-beats-single-neurons
- id: fig2i-audiovisual-shift-in-behavior
  statement: The behavioural threshold for contrast is lower in the audiovisual than in the visual
    condition.
  source: Results, AL Is More Sensitive to Weak Stimuli, paragraph 5; Figure 2I
  quote: Mouse behavior did show a shift in psychometric threshold in the audiovisual compared to the
    visual condition
  statistics:
  - test: paired Wilcoxon signed-rank
    p: 1.0e-3
    p_relation: "<"
  criterion: Psychometric thresholds per mouse as O7, false alarm trials excluded (Methods, Decoding
    stimulus presence). The audiovisual trials can be read as (a) all audiovisual trials by their
    contrast, as in Figure 2H, or (b) those with a subthreshold sound, as in Figure 1F.
    Reproduced when a paired signed-rank test over mice gives p < 0.05 with audiovisual lower;
    partially reproduced when it is lower in every mouse but the number of mice cannot give
    p < 0.05. With 9 pairs the smallest two-sided p of this test is 0.004, so the paper's p < 0.001
    must rest on more observations (sessions, or a mouse counted once per area); the
    test over sessions is shown as a variant.
- id: fig2i-v1-thresholds-above-behavior
  statement: V1 decoder thresholds, visual and audiovisual, are higher than the audiovisual
    behavioural threshold, while AL decoder thresholds do not differ from it.
  source: Results, AL Is More Sensitive to Weak Stimuli, paragraph 5; Figure 2I
  quote: the neurometric thresholds from V1 for both visual and audiovisual stimuli were significantly
    higher than the audiovisual behavioral thresholds whereas the AL neurometric thresholds were not
    statistically different from audiovisual behavioral thresholds
  statistics:
  - test: Kruskal-Wallis with post hoc Tukey-Kramer
    p: 0.0018
  criterion: Kruskal-Wallis test over the six groups of Figure 2I (V1, AL and behaviour, each
    visual and audiovisual), mice as observations, with Tukey-Kramer comparisons of mean ranks,
    using the thresholds of the two claims before. Reproduced when the test has p < 0.05, V1
    visual and V1 audiovisual are both above audiovisual behaviour at p < 0.05, and neither AL group
    differs from it; partially reproduced when the overall test holds and one V1 group differs,
    or both V1 and an AL group do.
  depends_on:
  - fig2f-decoder-beats-single-neurons
  - fig2i-audiovisual-shift-in-behavior
- id: figs2jm-decoding-worse-in-misses
  statement: Stimulus presence is decoded less well from trials the mouse missed than from hit trials,
    in V1 and AL and for visual and audiovisual stimuli.
  source: Figure S2J to S2M legend
  quote: Decoding of stimulus presence deteriorates during trials in which the animal did not respond
    to the stimulus.
  criterion: The decoder of fig2f-decoder-beats-single-neurons run on hit trials and on miss trials of
    the staircases apart, for V1 and AL and for visual-only and audiovisual stimuli (Figure S2J to
    S2M). The paper gives no test. The percentage of staircase trials decoded as present is
    averaged over mice, and the fitted curves are shown. Whether the likelihoods for misses come
    from miss trials or from hit trials is open; (a) trained and tested on each kind apart, as the
    legend's "from either hit trials or miss trials" reads, (b) trained on hits and tested on
    misses. Reproduced when the percentage is lower for misses in all four cases; partially
    reproduced when in two or three.
  depends_on:
  - fig2f-decoder-beats-single-neurons
- id: figs2g-sound-not-decoded
  statement: Decoding the presence of sound-only stimuli from V1 or AL activity does not resemble the
    behaviour of the mouse.
  source: Figure S2G legend
  quote: Bayesian decoding of stimulus presence for audio-only stimuli, using all responsive neurons
    ... The neurometric functions did not resemble the behavioral performance of the animal.
  criterion: The decoder of fig2f-decoder-beats-single-neurons on auditory-only trials with all
    responsive neurons, fitted against dB. The paper gives no test; in Figure S2G the curves of both
    areas rise less than the behavioural curve and stay well below it at 90 dB. Reproduced when,
    averaged over mice, both areas rise less from the lowest intensity to 90 dB than behaviour does
    and lie below it at 90 dB; partially reproduced when one area does.
  depends_on:
  - fig1m-responsive-fraction
- id: fig3c-model-weak-input
  statement: In the network model, weak input (5 mV) gives a larger fluorescence response in AL than
    in V1.
  source: Results, AL Is More Sensitive to Weak Stimuli, paragraph 3; Figure 3C
  quote: providing weak input (5 mV) to the model resulted in a stronger modeled fluorescence response
    in the AL layer compared to V1
  data: elsewhere
  where: ModelDB accession 263992 (https://modeldb.yale.edu/263992), GitHub
    ModelDBRepository/263992 commit 4e6b1f61cca64ffbc105ece671466a0cbd9db1a6
  criterion: The model of Methods S1 as main2.m, trial.m and parameters.m implement it (400 V1 and 100
    AL leaky integrate-and-fire neurons, short-term depression, input of 0.3 s), response as
    the peak of (F - F0) / F0 with F0 the mean of the 0.9 s after the 2 s transient, as in main1.m,
    averaged over 10 runs as main1.m does. The code settles how spikes enter the calcium signal (the
    fraction of neurons in their refractory period). Reproduced when the AL peak exceeds the V1
    peak at 5 mV.
- id: fig3d-model-strong-input
  statement: In the network model, strong input (12 mV) gives a larger fluorescence response in V1
    than in AL, so that short-term depression can account for the weaker AL response at high contrast.
  source: Results, AL Is More Sensitive to Weak Stimuli, paragraph 3; Figure 3B and 3D
  quote: When providing a strong input (12 mV) to V1, this area shows a stronger response than AL.
  data: elsewhere
  where: ModelDB accession 263992 (https://modeldb.yale.edu/263992), GitHub
    ModelDBRepository/263992 commit 4e6b1f61cca64ffbc105ece671466a0cbd9db1a6
  criterion: As fig3c-model-weak-input, at 12 mV. Reproduced when the V1 peak exceeds the AL peak at
    12 mV. The responses over the inputs of main1.m up to 12 mV (Figure 3B) are shown, with the
    input at which the two curves cross.
- id: fig4e-separate-modulated-populations
  statement: Neurons whose visual response a tone modulates at low contrast and those it modulates at
    high contrast are largely different neurons; 1.6% are modulated at both, no more than chance.
  source: Results, Different Subsets of Neurons, paragraph 2; Figure 4E and S3E
  quote: the percentage of neurons modulated in both intensity ranges (1.6% ± 0.5%) was not
    significantly different from chance (paired t test versus joint probability, p = 0.90)
  statistics:
  - test: paired t test against the joint probability
    p: 0.9
  expected:
    quantity: neurons modulated at both low and high contrast
    value: 1.6
    tolerance: 0.5
    unit: "%"
  criterion: Hit trials only (Results, paragraph 1 of the section). Per responsive neuron, d' of
    Equation 5 between visual-only and audiovisual trials, tested by 500 label shuffles as in O5, at
    low contrast (0 to 12%) and at 100%. The joint probability is the product of the fractions
    modulated at low and at high contrast. The observation is open; (a) each mouse and area, (b)
    each mouse with its areas pooled, (c) each area on its own. Absence is judged on the paper's
    paired t test under (a). Reproduced when p >= 0.05 there and the percentage is within
    tolerance under one reading; partially reproduced when only the test holds. The percentages
    modulated at low only and at high only are reported.
  depends_on:
  - fig1m-responsive-fraction
- id: fig4h-modulation-same-in-v1-and-al
  statement: The strength of cross-modal modulation does not differ between V1 and AL, at high or at low
    contrast.
  source: Results, Different Subsets of Neurons, paragraph 2; Figure 4H
  quote: we found no difference between the modulation strength of V1 and AL neurons during both high-
    and lowcontrast stimulation
  statistics:
  - about: high contrast, V1 against AL
    test: Wilcoxon signed-rank
    p: 0.43
  - about: low contrast, V1 against AL
    test: Wilcoxon signed-rank
    p: 0.29
  criterion: A claim of absence. Absolute modulation index (O5) per neuron, hit trials, at 100% and at 0
    to 12% contrast. The paper names a Wilcoxon signed-rank test, which needs pairs that V1
    and AL neurons do not form, so its unpaired form, the rank-sum test, is used. Which neurons
    enter is open; (a) those significantly modulated at the contrast tested, (b) all responsive
    neurons. Reproduced when p >= 0.05 at both contrasts under every reading; partially reproduced
    when at one contrast only, or under some readings.
  depends_on:
  - fig4e-separate-modulated-populations
- id: fig4h-modulation-weaker-at-low-contrast
  statement: Cross-modal modulation is weaker for low-contrast than for high-contrast stimuli.
  source: Results, Different Subsets of Neurons, paragraph 4; Figure 4H
  quote: The absolute modulation strength was significantly weaker for low- compared to highcontrast
    stimuli
  statistics:
  - test: Wilcoxon signed-rank
    p: 1.0e-18
    p_relation: "<"
  criterion: Absolute modulation index (O5), hit trials, at 0 to 12% against 100% contrast, V1 and AL
    pooled as the line of Figure 4H spans both. Neurons are open as in
    fig4h-modulation-same-in-v1-and-al; (b) all responsive neurons gives pairs for the signed-rank
    test the paper names, while (a) the neurons modulated at each contrast are two groups and take a
    rank-sum test. Reproduced when p < 0.05 with low contrast weaker.
  depends_on:
  - fig4e-separate-modulated-populations
- id: fig4f-modulation-varies-with-contrast
  statement: In AL, the modulation of both the low-contrast-modulated and the high-contrast-modulated
    neurons varies with visual contrast.
  source: Results, Different Subsets of Neurons, paragraph 3; Figure 4F
  quote: Both high- and low-contrast modulated subpopulations of neurons varied their cross-modal
    modulation with contrast
  statistics:
  - about: low-contrast-modulated neurons
    test: one-way ANOVA
    p: 0.032
  - about: high-contrast-modulated neurons
    test: one-way ANOVA
    p: 1.0e-8
    p_relation: "<"
  criterion: Mean absolute modulation index (O5) of AL neurons in the bins 0-2, 2-4, 4-12 and 100%,
    hit trials, for the low-contrast-modulated and the high-contrast-modulated neurons of
    fig4e-separate-modulated-populations. Neurons modulated at both are (a) left out, as Figure 4E
    colours them apart, or (b) counted in each. One-way ANOVA over the four bins in each group.
    Reproduced when both give p < 0.05; partially reproduced when one does. The neurons are chosen
    on the same trials as they are measured on, so a control with split trials is shown.
  depends_on:
  - fig4e-separate-modulated-populations
- id: fig4f-populations-modulated-at-own-contrast
  statement: In AL, low-contrast-modulated neurons are more strongly modulated than
    high-contrast-modulated neurons at 2 to 4% and 4 to 12% contrast, and less at 100%.
  source: Results, Different Subsets of Neurons, paragraph 3; Figure 4F
  quote: the population modulated at high contrast did not show modulation when the visual contrast was
    low, and vice versa
  statistics:
  - about: 2 to 4% contrast, high against low
    test: two-sample t test
    p: 0.033
    corrected: FDR
  - about: 4 to 12% contrast, high against low
    test: two-sample t test
    p: 0.0023
    corrected: FDR
  - about: 100% contrast, high against low
    test: two-sample t test
    p: 1.0e-9
    p_relation: "<"
    corrected: FDR
  criterion: Groups, bins and readings as fig4f-modulation-varies-with-contrast; per bin, a two-sample
    t test of the two groups, FDR corrected (O9; Figure 4F legend). Reproduced when low-contrast
    neurons are higher at 2 to 4% and 4 to 12% and lower at 100%, each with p < 0.05; partially
    reproduced when one or two of the three hold. The 0 to 2% bin, which the paper does not
    mark as different, is reported.
  depends_on:
  - fig4e-separate-modulated-populations
- id: figs3f-v1-populations-modulated-at-own-contrast
  statement: V1 shows the same two populations; low-contrast-modulated neurons are more modulated at 0
    to 2% and 2 to 4% contrast, high-contrast-modulated neurons at 100%, and both vary with
    contrast.
  source: Figure S3F and its legend
  quote: Mean absolute modulation index of the low-contrast modulated V1 neuronal population (light
    blue) and the high-contrast modulated population (dark blue) ... Both low- and highcontrast
    modulated groups of neurons significantly varied their modulation strength with contrast
  statistics:
  - about: 0 to 2% contrast, high against low
    test: two-sample t test
    p: 0.01
    p_relation: "<"
    corrected: FDR
  - about: 2 to 4% contrast, high against low
    test: two-sample t test
    p: 0.05
    p_relation: "<"
    corrected: FDR
  - about: 100% contrast, high against low
    test: two-sample t test
    p: 0.001
    p_relation: "<"
    corrected: FDR
  criterion: The analyses of the two Figure 4F claims on V1 neurons. The bins that differ are read from
    the asterisks of Figure S3F. Reproduced when the low-contrast neurons are higher at 0 to 2% and
    2 to 4% and lower at 100%, each with p < 0.05, and both ANOVAs give p < 0.05; partially
    reproduced when the 100% bin and at least one low bin hold.
  depends_on:
  - fig4e-separate-modulated-populations
- id: fig4g-al-stimulus-type-decoding
  statement: Whether a stimulus was visual or audiovisual is decoded above chance from AL only with
    low-contrast-modulated neurons for low-contrast trials and only with high-contrast-modulated
    neurons for 100% contrast trials.
  source: Results, Different Subsets of Neurons, paragraph 3; Figure 4G
  quote: For low-contrast trials, the stimulus type (visual or audiovisual) could only be decoded above
    chance level from the activity of AL populations composed of neurons that were modulated at low
    visual contrast
  statistics:
  - about: low-contrast trials, low-contrast-modulated neurons against 50%
    test: t test
    p: 0.0028
    corrected: FDR
    n: 8 mice, as printed (AL was imaged in 7)
  - about: 100% contrast trials, high-contrast-modulated neurons against 50%
    test: t test
    p: 0.0009
    corrected: FDR
    n: 8 mice, as printed (AL was imaged in 7)
  criterion: Per mouse, the Bayesian decoder with leave-one-out cross-validation (O8) of visual-only
    against audiovisual hit trials, at 0 to 12% and at 100% contrast, from the low-contrast- and from
    the high-contrast-modulated AL neurons. Percentage correct against 50% by one-sample t test
    over mice, FDR corrected over the four tests (O9). Reproduced when the two matching pairs are
    above 50% at p < 0.05 and the two others are not; partially reproduced when one matching
    pair is above chance, or both are and another is too. The neurons are chosen on the
    decoded trials in the paper as far as its text says; a version that chooses them within the
    training trials is shown. Balanced accuracy is shown beside the percentage correct, as hit
    trials need not be equal in number.
  depends_on:
  - fig4e-separate-modulated-populations
- id: figs3g-v1-stimulus-type-decoding
  statement: In V1 too, stimulus type is decoded above chance only with low-contrast-modulated neurons
    for low-contrast trials and only with high-contrast-modulated neurons for 100% contrast trials.
  source: Figure S3G legend
  quote: For low visual contrast (0-12% contrast), stimulus modality could only be decoded above chance
    (50%; dotted line) when training the decoder on the low contrast modulated population and not
    when trained on the high contrast modulated population. The opposite was true when modality was
    decoded from high contrast trials
  statistics:
  - about: low-contrast trials, low-contrast-modulated neurons against 50%
    test: t test
    p: 0.01
    p_relation: "<"
    corrected: FDR
  - about: 100% contrast trials, high-contrast-modulated neurons against 50%
    test: t test
    p: 0.001
    p_relation: "<"
    corrected: FDR
  criterion: As fig4g-al-stimulus-type-decoding, on V1 neurons, with the same outcomes.
  depends_on:
  - fig4e-separate-modulated-populations
- id: fig5a-visual-hit-miss-similar
  statement: In visual threshold trials neurons respond more in hits than in misses, by a similar
    amount in V1 and AL.
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 1; Figure 5A
  quote: The mean hit-miss difference for visual-only threshold intensity trials was positive for both
    V1 and AL, and of similar strength
  statistics:
  - about: hit-miss difference, V1 against AL
    test: two-sample t test
    p: 0.72
    n: 264 V1 and 253 AL neurons
  criterion: Per responsive neuron, the mean z-scored response in hits minus that in misses over
    visual staircase trials, with the maximum in 0 to 500 ms (Figure 5A legend), readings O1 and
    O10, preferred direction (M4). The maximum is taken (i) per trial, as M2, or (ii) of the
    hit-miss difference trace. Two-sample t test of V1 against AL neurons. Reproduced when
    p >= 0.05 and the mean difference is positive in both areas; partially reproduced when one
    of these holds.
  depends_on:
  - fig1m-responsive-fraction
- id: fig5b-audiovisual-hit-miss-stronger-in-al
  statement: In audiovisual trials the hit-miss difference is larger in AL than in V1 neurons.
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 1; Figure 5B
  quote: During multisensory stimulation, however, neurons in area AL showed a stronger mean hit-miss
    response difference than V1 neurons
  statistics:
  - test: two-sample t test, V1 against AL
    p: 1.0e-3
    p_relation: "<"
  criterion: As fig5a-visual-hit-miss-similar, on audiovisual staircase trials. Reproduced when
    p < 0.05 with AL larger; partially reproduced when AL is larger without p < 0.05.
  depends_on:
  - fig1m-responsive-fraction
- id: fig5e-hit-neuron-count
  statement: Similar numbers of responsive neurons signal hits against misses in V1 (81 of 264) and AL
    (84 of 253).
  source: Figure 5E; Results, AL Neuronal Activity Is Associated with the Behavioral Report,
    paragraph 3
  quote: the number of neurons that show a neural correlate of reportability was similar in V1 and AL
  expected:
  - quantity: hit neurons among responsive neurons in V1 (81 of 264)
    value: 30.7
    tolerance: 3.1
    unit: "%"
  - quantity: hit neurons among responsive neurons in AL (84 of 253)
    value: 33.2
    tolerance: 3.3
    unit: "%"
  criterion: Per responsive neuron, the area under the ROC curve of hits against misses in visual-only
    and in audiovisual staircase trials apart (Methods, Hit-miss reportability), significance as O6,
    days as O1, preferred direction (M4). A hit neuron is significant for either. The counts are
    compared as fractions, as the dataset may hold fewer mice. Reproduced when both are within
    tolerance under one reading; partially reproduced when one is. The reading that matches is the
    first to use in the claims that depend on this one. The fraction found with shuffled hit and miss
    labels is reported.
  depends_on:
  - fig1m-responsive-fraction
- id: fig5e-more-audiovisual-hit-neurons-in-al
  statement: Neurons that signal hits only for audiovisual stimuli are a larger share of the hit neurons
    in AL (46%) than in V1 (32%).
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 3; Figure 5E
  quote: >-
    The group of audiovisual hit neurons in AL was significantly larger than in V1 (V1: 32%, AL: 46%
  statistics:
  - test: binomial test of proportions
    p: 0.011
    n: 84 AL hit neurons
  expected:
  - quantity: audiovisual-only hit neurons among V1 hit neurons
    value: 32
    tolerance: 3.2
    unit: "%"
  - quantity: audiovisual-only hit neurons among AL hit neurons
    value: 46
    tolerance: 4.6
    unit: "%"
  criterion: Among the hit neurons of fig5e-hit-neuron-count, those significant in audiovisual but not
    in visual trials. The form of the "binominal test of proportions, n = 84" is not given; (a) a
    binomial test of the AL count against the V1 proportion, (b) a test of two proportions with both
    counts. On the paper's own counts neither gives its p exactly (0.004 one-sided for (a), 0.060
    two-sided for (b), against 0.011). Reproduced when AL is higher at p < 0.05 under one of them and
    both shares are within tolerance; partially reproduced when the direction holds with only the
    test or only the shares.
  depends_on:
  - fig5e-hit-neuron-count
- id: fig5e-more-both-hit-neurons-in-al
  statement: Neurons that signal hits for both visual and audiovisual stimuli are a larger share of the
    hit neurons in AL (30%) than in V1 (12%).
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 3; Figure 5E
  quote: >-
    The same held for the group of AL neurons coding both visual and audiovisual detection as compared
    to V1 (V1: 12%, AL: 30%
  statistics:
  - test: binomial test of proportions
    p: 0.0014
    n: 84 AL hit neurons
  expected:
  - quantity: hit neurons for both stimuli among V1 hit neurons
    value: 12
    tolerance: 1.2
    unit: "%"
  - quantity: hit neurons for both stimuli among AL hit neurons
    value: 30
    tolerance: 3.0
    unit: "%"
  criterion: As fig5e-more-audiovisual-hit-neurons-in-al, for neurons significant in both visual and
    audiovisual trials, with the same tests and outcomes.
  depends_on:
  - fig5e-hit-neuron-count
- id: fig5e-fewer-visual-hit-neurons-in-al
  statement: Neurons that signal hits only for visual stimuli are a smaller share of the hit neurons in
    AL (24%) than in V1 (56%).
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 3; Figure 5E
  quote: >-
    AL's proportion of visual-only hit neurons was significantly smaller compared with V1 (V1: 56%,
    AL: 24%
  statistics:
  - test: binomial test of proportions
    p: 1.0e-5
    p_relation: "<"
    n: 84 AL hit neurons
  expected:
  - quantity: visual-only hit neurons among V1 hit neurons
    value: 56
    tolerance: 5.6
    unit: "%"
  - quantity: visual-only hit neurons among AL hit neurons
    value: 24
    tolerance: 2.4
    unit: "%"
  criterion: As fig5e-more-audiovisual-hit-neurons-in-al, for neurons significant in visual but not in
    audiovisual trials, with AL lower, and the same tests and outcomes.
  depends_on:
  - fig5e-hit-neuron-count
- id: fig5f-visual-reportability-stronger-in-v1
  statement: In visual-only trials the hit-miss reportability of hit neurons is higher in V1 than in AL.
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 4; Figure 5F
  quote: During visual-only trials, V1 neurons showed stronger hit-miss reportability compared to AL
    neurons
  statistics:
  - test: two-sample t test, V1 against AL
    p: 0.048
    corrected: FDR
    n: 81 V1 and 84 AL neurons
  criterion: Reportability (AUC) in visual-only staircase trials of all hit neurons of
    fig5e-hit-neuron-count, whichever stimulus they are significant for. Two-sample t test of V1
    against AL, FDR corrected (O9; the tests of Figure 5F). Reproduced when corrected p < 0.05
    with V1 higher; partially reproduced when V1 is higher with only the uncorrected p < 0.05.
    The Figure 5F legend states another comparison, V1 visual above V1 audiovisual; that paired
    test is reported too.
  depends_on:
  - fig5e-hit-neuron-count
- id: fig5f-audiovisual-reportability-stronger-in-al
  statement: In audiovisual trials the hit-miss reportability of hit neurons is higher in AL than in V1.
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 4; Figure 5F
  quote: AL neurons, on the other hand, showed a stronger correlate of reportability compared to V1
    during audiovisual stimulation
  statistics:
  - test: two-sample t test, V1 against AL
    p: 0.008
    corrected: FDR
    n: 81 V1 and 84 AL neurons
  criterion: As fig5f-visual-reportability-stronger-in-v1, in audiovisual staircase trials. Reproduced
    when corrected p < 0.05 with AL higher; partially reproduced when AL is higher with only the
    uncorrected p < 0.05.
  depends_on:
  - fig5e-hit-neuron-count
- id: fig5f-al-audiovisual-above-visual
  statement: In AL, the hit-miss reportability of hit neurons is higher for audiovisual than for visual
    stimuli.
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 4; Figure 5F
  quote: AL neurons showed stronger hit-miss reportability for audiovisual compared with visual stimuli
  statistics:
  - test: paired t test, audiovisual against visual
    p: 0.002
    corrected: FDR
    n: 84 AL neurons
  criterion: Paired t test over the AL hit neurons of audiovisual against visual reportability, FDR
    corrected (O9). Reproduced when corrected p < 0.05 with audiovisual higher; partially reproduced
    when it is higher with only the uncorrected p < 0.05.
  depends_on:
  - fig5e-hit-neuron-count
- id: figs5ad-driven-by-enhanced-neurons
  statement: The V1-AL differences in reportability come mostly from neurons whose visual response the
    tone enhances; suppressed neurons do not show the pattern.
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 4; Figure
    S5A to S5D
  quote: V1-AL differences were mostly driven by neurons that showed a cross-modal enhancement, whereas
    cross-modally suppressed neurons did not show this pattern
  statistics:
  - about: enhanced neurons, low contrast (Figure S5A)
    test: t tests as in Figure 5F
    p: 0.05
    p_relation: "<"
    corrected: FDR
  - about: enhanced neurons, 100% contrast (Figure S5B)
    test: t tests as in Figure 5F
    p: 0.01
    p_relation: "<"
    corrected: FDR
  criterion: The hit neurons of fig5e-hit-neuron-count split by the sign of their modulation index (O5)
    at low contrast and at 100% contrast (Figure S5A to S5D), and the V1 against AL tests of Figure
    5F in each group (the legend's "as in Fig. 4f" is taken to mean 5f). Reproduced when enhanced
    neurons, at both contrasts, show V1 above AL for visual and AL above V1 for audiovisual stimuli
    at p < 0.05, and suppressed neurons show neither V1-AL difference at p < 0.05; partially
    reproduced when that pattern holds at one contrast, or when at least one of the V1-AL
    differences is significant in enhanced neurons and none is in suppressed ones.
  depends_on:
  - fig5e-hit-neuron-count
- id: fig5g-av-v-ratio-larger-in-al
  statement: The ratio of audiovisual to visual reportability of hit neurons is larger in AL than in V1.
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 5; Figure 5G
  quote: The ratio of audiovisual to visual was larger in area AL compared to V1, consistent with the
    stronger audiovisual hit-related modulation of AL neurons
  statistics:
  - test: Kolmogorov-Smirnov
    p: 0.006
    n: 81 V1 and 84 AL neurons
  criterion: Per hit neuron pooled over mice, the audiovisual AUC divided by the visual AUC, and a
    two-sample Kolmogorov-Smirnov test of V1 against AL. Reproduced when p < 0.05 with the AL median
    ratio higher; partially reproduced when the AL median is higher without p < 0.05.
  depends_on:
  - fig5e-hit-neuron-count
- id: fig5h-visual-decoding-better-in-v1
  statement: In visual trials, hits and misses are decoded better from V1 than from AL population
    activity, already before stimulus onset.
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 6; Figure 5H
  quote: During visual trials, decoding performance of behavioral outcome was significantly better in V1
    compared to AL, even before stimulus onset
  statistics:
  - test: Z-test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni
  criterion: At every imaging frame, a Gaussian Naive Bayes decoder of hit against miss on 300 random
    groups of 30 neurons, 5-fold cross-validation, scored by F1 for the miss class (Methods,
    Hit-miss decoding, Equation 4). Per frame a linear mixed model of F1 with area as fixed effect
    and a random intercept per mouse; the area coefficient is AL minus V1, tested by Z-test with
    Bonferroni correction over frames. Visual staircase trials (hits and misses at threshold). Open
    are the neurons, (a) responsive neurons, as Results paragraph 3 says for all analyses unless
    specified, or (b) all neurons; and the groups, 300 per mouse and area, within a mouse as its
    neurons must share trials. Decoding is within a session or over days joined, as O1. A mouse and
    area with fewer than 30 neurons cannot be used and is counted. Fold assignment is stratified, a
    standard choice. Reproduced when the coefficient is negative at corrected p < 0.01 in most
    frames of -0.5 to 0 s and in most frames of 0 to 1 s; partially reproduced when in one of the
    two windows. The Z-test treats overlapping groups as independent; the difference per mouse is
    shown.
  depends_on:
  - fig1m-responsive-fraction
- id: fig5h-audiovisual-decoding-shifts-to-al
  statement: In audiovisual trials hits and misses are decoded better from V1 before the stimulus and
    better from AL during it.
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 6; Figure 5H
  quote: In audiovisual trials, the pre-stimulus dominance of V1 over AL persisted, but during stimulus
    presentation this shifted to a significantly higher decoding of behavioral outcome in AL
  statistics:
  - test: Z-test
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni
  criterion: As fig5h-visual-decoding-better-in-v1, on audiovisual staircase trials. In Figure 5H the
    coefficient is above zero from about 0.3 to 0.8 s, not over the whole stimulus. Reproduced when it
    is negative at corrected p < 0.01 in most frames of -0.5 to 0 s, and in 0 to 1 s significant
    frames favouring AL occur and outnumber those favouring V1; partially reproduced when
    only one of these holds.
  depends_on:
  - fig1m-responsive-fraction
- id: fig5h-al-better-after-offset
  statement: After stimulus offset, during reward consumption, hits and misses are decoded better from AL
    than from V1.
  source: Results, AL Neuronal Activity Is Associated with the Behavioral Report, paragraph 6; Figure 5H
    legend
  quote: During reward consumption, after stimulus offset, decoding of response type (hit or miss) was
    better in AL compared to V1.
  criterion: As fig5h-visual-decoding-better-in-v1, for frames after 1 s. The end of the window is open;
    (a) 1.5 s, the end of Figure 5H, (b) 2.9 s, about the end of Figure S5E. The Results say it
    for audiovisual trials ("largely continued") and the legend for both. Reproduced when, for
    audiovisual and for visual trials, frames favouring AL at corrected p < 0.01 outnumber those
    favouring V1 under one window; partially reproduced when for one trial type only.
  depends_on:
  - fig1m-responsive-fraction
- id: figs5eh-decoding-robust
  statement: The V1-AL differences in hit-miss decoding during and after the stimulus hold for other
    decoders, another score and other group sizes, while the differences before the stimulus do not.
  source: Figure S5E to S5H legend; Results, AL Neuronal Activity Is Associated with the Behavioral
    Report, paragraph 6
  quote: V1-AL differences during and after stimulus presentation were largely consistent over decoders
    and metrics. The pre-stimulus differences were not robust over decoders and metrics
  criterion: The analysis of the Figure 5H claims with Naive Bayes, logistic regression and random forest,
    each scored by F1 and by the ROC AUC, with 30 neurons (Figure S5E and S5F), and with groups of
    10, 20, 30, 40 and 50 neurons (Figure S5G and S5H). Decoder settings are not given; the
    scikit-learn defaults are the standard choice. "Largely consistent" is judged on what the six
    panels of S5E and S5F share, an audiovisual coefficient that rises from before the stimulus to a
    significant advantage for AL within 0 to 1 s. Reproduced when at least five of the six show
    it and the sign of the mean coefficient at -0.5 to 0 s is not the same in all six for visual
    trials; partially reproduced when three or four show it, or when only the first part holds.
    Group sizes that the number of neurons does not allow are left out and named.
  depends_on:
  - fig5h-audiovisual-decoding-shifts-to-al
- id: figs4bd-pupil-same-across-modalities
  statement: Pupil size in the 500 ms after stimulus onset does not differ between visual, auditory and
    audiovisual trials, for high intensity hits, threshold hits or misses.
  source: Results, Different Subsets of Neurons, paragraph 1; Figure S4B to S4D
  quote: There was no difference in pupil diameter in the time window used to gauge neuronal activity
    (0–500 ms after stimulus onset)
  statistics:
  - about: high intensity hit trials
    test: one-way ANOVA with post hoc Tukey-Kramer
    p: 0.82
    n: 9 mice
  - about: staircase hit trials
    test: one-way ANOVA with post hoc Tukey-Kramer
    p: 0.16
    n: 9 mice
  - about: miss trials
    test: one-way ANOVA with post hoc Tukey-Kramer
    p: 0.78
    n: 9 mice
  criterion: A claim of absence, judged on the paper's test. Mean z-scored pupil size in 0 to 500 ms per
    mouse and modality (Figure S4B legend), one-way ANOVA over the three modalities for each of the
    three trial sets. Z-scoring is over the recording, as in Figure S4A. Reproduced when all three give
    p >= 0.05; partially reproduced when two do.
- id: figs4eg-pupil-hits-and-misses
  statement: Pupil size in the 500 ms after stimulus onset does not differ between hits and misses for
    visual-only or audiovisual threshold stimuli, but does for auditory-only stimuli.
  source: Figure S4E to S4G legend
  quote: No difference in pupil size was found between hit versus miss trials in the 0-500 ms time window
    for visual-only threshold intensity stimuli ... There was a significant difference in pupil size
    between hit and miss auditory-only stimuli
  statistics:
  - about: visual-only, hit against miss
    test: paired t test
    p: 0.8
    n: 9 mice
  - about: audiovisual, hit against miss
    test: paired t test
    p: 0.33
    n: 9 mice
  - about: auditory-only, hit against miss
    test: paired t test
    p: 0.025
    n: 9 mice
  criterion: Pupil size as figs4bd-pupil-same-across-modalities, staircase trials, hits against misses
    by paired t test over mice. Reproduced when visual-only and audiovisual give p >= 0.05 and
    auditory-only gives p < 0.05; partially reproduced when only the two absences hold.
- id: figs4hk-results-hold-in-300-ms
  statement: The main results hold with a 0 to 300 ms response window that precludes almost all licks,
    except that V1 and AL no longer differ in reportability for visual-only stimuli.
  source: Discussion, AL Neurons Correlate More Closely, paragraph 3; Figure S4H to S4K
  quote: All main results held up except for the difference in hit-miss reportability between V1 and AL
    during visual-only stimulation.
  statistics:
  - about: population response at 2 to 4% and at 100% contrast, V1 against AL (Figure S4H)
    test: as in Figure 2C
    p: 0.05
    p_relation: "<"
  - about: audiovisual reportability, V1 against AL (Figure S4J)
    test: as in Figure 5F
    p: 0.01
    p_relation: "<"
    corrected: FDR
  - about: AL reportability, audiovisual against visual (Figure S4J)
    test: as in Figure 5F
    p: 0.05
    p_relation: "<"
    corrected: FDR
  - about: audiovisual to visual ratio, V1 against AL (Figure S4K)
    test: as in Figure 5G
    p: 0.01
    p_relation: "<"
  criterion: The analyses of Figures 2C, 4F, 5F and 5G repeated with the maximum dF/F0 in 0 to 300 ms
    (Figure S4H to S4K). Six tests must hold at p < 0.05, AL above V1 at 2 to 4% contrast,
    V1 above AL at 100%, high- above low-contrast-modulated neurons at 100% (Figure S4I), AL
    above V1 in audiovisual reportability, AL audiovisual above visual, and the ratio larger in AL;
    and V1 against AL in visual-only trials must give p >= 0.05. Whether neurons are selected again in
    the new window is open; (a) selected again, (b) the neurons of the 500 ms window. Reproduced when
    all seven hold; partially reproduced when at least four do.
  depends_on:
  - fig1m-responsive-fraction
  - fig4e-separate-modulated-populations
  - fig5e-hit-neuron-count
EOF
python tools/claims_check.py claims/meijer-2020.yaml paper/10.1016-j.celrep.2020.107636.txt
grep -n -i "rather\|—" claims/meijer-2020.yaml; awk 'length>104' claims/meijer-2020.yaml | head
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/meijer-2020.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')],[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/meijer-2020.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("""showed a stronger mean hit-miss
    response difference than V1 neurons""","""showed a stronger mean hit-miss
    response difference than V1""")
r("""Reproduced when both percentages are within tolerance under one reading and between 40% and
    70% of the pooled neurons (62.5% and 50% widened by 10% of each bound, 45% to 69%, rounded
    outward) also respond to visual stimuli;""","""Reproduced when both percentages are within tolerance under one reading and between 45% and
    69% of the pooled neurons of both areas (50% and 62.5% widened by 10% of each bound) also
    respond to visual stimuli;""")
r("""#    4G legends); high contrast is 100%.""","""#    4G legends), which leaves out staircase trials of 12 to 15%; high contrast is 100%.""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/meijer-2020.yaml paper/10.1016-j.celrep.2020.107636.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/t4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/t10.png"
}
```

Result: no output.

**Agent**

I wrote `claims/meijer-2020.yaml` with 52 claims. The checker finds every quote and no schema errors. It still exits with 4 "value not found" notes: p < 10⁻⁵ (twice), 10⁻⁸ and 10⁻⁹. The text file garbles the minus sign in those exponents, and I confirmed all four on the PDF pages.

**Text read**
- I read the version of record (Cell Reports 31, 107636) with its STAR Methods and supplement (Methods S1, Figures S1 to S5). I also viewed the pages with Figures 1, 2, 4, 5 and S1 to S5.
- The only code the paper links is the network model, ModelDB 263992 (commit 4e6b1f6). The data-analysis code is available from the authors on request only.
- I saw no data. I did read the registry's match record, which says the archive lists 6 subjects where the paper has 9 mice.

**Counts**

| | Claims |
|---|---|
| Total | 52 |
| With a quote | 52 |
| With statistics | 39 |
| With expected values | 11 |
| With a criterion | 52 |
| Tested on the ModelDB model (`data: elsewhere`) | 2 |

**Details the paper leaves open, with the readings named**
- **Recording days:** trials pooled over days, or computed per session.
- **SD in the responsive-neuron rule:** over blank trials, or over high-intensity trials.
- **Preferred direction:** from 100% contrast trials, or from all visual trials.
- **Trials for Figure 2A to 2E, S2H and S2I:** all trials, or hits only.
- **Modulation index (never defined):** sign-reversed d′, or (AV − V)/(AV + V).
- **Hit-neuron significance:** resampling or label shuffle, each at two percentile cut-offs. The rule as the Methods word it cannot be met by a shuffle centred on 0.5.
- **Psychometric threshold:** midpoint of the attained range, or the 50% point; blank trials in or out of the fit.
- **Bayesian decoder likelihood:** a Gaussian is used as the standard choice.
- **FDR correction:** Benjamini-Hochberg is used as the standard choice, with uncorrected p shown.
- **Z-scoring for hit-miss differences:** over the trace, or over trials.
- **Single claims:** smaller choices are named in the criteria, such as the slope definition, the form of the binomial test, which neurons enter Figure 4H and the 5H decoder, and which trials count as audiovisual behaviour.

**Inconsistencies in the paper, noted in the file**
- The Figure 5F legend and the Results describe different comparisons.
- AL stimulus-type decoding is given with n = 8 mice, but AL was imaged in 7.
- A signed-rank test is named for V1 against AL neurons, which are not paired.
- The printed p < 0.001 for the behavioural threshold shift is impossible for a two-sided signed-rank test on 9 mice.
- Neither form of the binomial test I tried on the paper's counts gives its printed p-values.

**Missing from the paper**
- **No test printed:** Six claims lack one, including S2G, S2J to S2M, direction stability (S1H) and post-offset decoding. Their criteria use the direction the figure shows, or a related test from the paper.
- **My own cut-offs:** Where the paper gives no threshold, some pass marks are mine, such as "most frames" or "five of six panels". The second reader should look at these.
- **No claim written:** Findings given as "data not shown" were left out.

## End of run

32 turns, 6 minutes, $2.49 at API prices, result: success.
