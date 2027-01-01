# valdebenito-oyarzo-2024 · claims · run 53204822085

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
ls -la paper claims | head -40; wc paper/*.txt; grep -n "^#" docs/protocol.md; cat schemas/claims.schema.json | head -c 12000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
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
 "file_path": "paper/10.1371-journal.pbio.3002452.txt",
 "limit": 170,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3002452.txt",
 "offset": 171,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat papers/datasets/valdebenito*; ls papers | head; grep -rl "ds004917" --include=*.y*ml --include=*.json --include=*.md . | head; ls claims | grep -i valde
```

```
total 3636
drwxr-xr-x  2 runner runner    4096 Jan  1 22:08 .
drwxr-xr-x 20 runner runner    4096 Jan  1 22:08 ..
-rw-r--r--  1 runner runner   48968 Jan  1 22:08 10.1371-journal.pbio.3002452.supp-pbio.3002452.s004.pdf
-rw-r--r--  1 runner runner   78773 Jan  1 22:08 10.1371-journal.pbio.3002452.supp-pbio.3002452.s005.pdf
-rw-r--r--  1 runner runner   52561 Jan  1 22:08 10.1371-journal.pbio.3002452.supp-pbio.3002452.s006.pdf
-rw-r--r--  1 runner runner 3413113 Jan  1 22:08 10.1371-journal.pbio.3002452.supp-pbio.3002452.s007.docx
-rw-r--r--  1 runner runner   18801 Jan  1 22:08 10.1371-journal.pbio.3002452.supp-pbio.3002452.s008.docx
-rw-r--r--  1 runner runner   92963 Jan  1 22:08 10.1371-journal.pbio.3002452.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pbio.3002452
title: The parietal cortex has a causal role in ambiguity computations in humans
datasets:
- archive: openneuro
  id: ds004917
  relation: primary
authors.yaml
datasets
institutions.yaml
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; which pdftotext pandoc; for f in *.pdf; do echo "=== $f"; pdftotext -layout $f - | head -400; done; for f in *.docx; do echo "=== $f"; python3 -I - "$f" <<'E'
import sys,zipfile,re,html
z=zipfile.ZipFile(sys.argv[1]);x=z.read('word/document.xml').decode()
x=re.sub(r'</w:p>','\n',x);t=html.unescape(re.sub(r'<[^>]+>','',x));print(len(t));print(t[:60000])
E
done
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fcc383be-9560-41b0-955d-e0cfef66c5d8/tool-results/b2rnn94wg.txt

Preview (first 2KB):
=== 10.1371-journal.pbio.3002452.supp-pbio.3002452.s004.pdf
/bin/bash: line 1: pdftotext: command not found
=== 10.1371-journal.pbio.3002452.supp-pbio.3002452.s005.pdf
/bin/bash: line 1: pdftotext: command not found
=== 10.1371-journal.pbio.3002452.supp-pbio.3002452.s006.pdf
/bin/bash: line 1: pdftotext: command not found
=== 10.1371-journal.pbio.3002452.supp-pbio.3002452.s007.docx
34516

We would like to thank the editor for allowing us to submit a revised version of our manuscript and the reviewers for their valuable comments. Thanks to the feedback we received, we have made several changes to the manuscript that have enhanced the robustness of our findings, as follows.

We have added an analysis demonstrating the influence of prediction error on the perception of ambiguity in the subsequent trial. This contributes to the rationale behind the design of TMS before feedback and the study of prediction error during the feedback period both in fMRI and EEG [new version of Figure 2D].
A new analysis, which correlates BOLD activity with behavior, supports the hypothesis regarding the direction of the TMS effect.
An additional analysis during the decision-making period in the EEG-TMS experiment provides further evidence of the mechanism through which TMS influences behavior. Thus, it appears that the disruption of the fronto-parietal network may underlie the perception of uncertainty during decision-making under ambiguity.


[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds004917.yaml; grep -n -i -A12 ds004917 targets/openneuro.json | head -60; curl -sS -m 30 'https://api.osf.io/v2/nodes/zd3g7/files/osfstorage/?page%5Bsize%5D=100' | python3 -c "
import sys,json
d=json.load(sys.stdin)
for f in d['data']:
  a=f['attributes'];print(a['kind'],a['materialized_path'],a['size'],f['relationships'].get('files',{}).get('links',{}).get('related',{}).get('href'))"; curl -sS -m 30 https://api.osf.io/v2/nodes/zd3g7/ | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  for u in 'nodes/zd3g7/files/' 'nodes/zd3g7/files/osfstorage/' 'nodes/zd3g7/children/' 'nodes/zd3g7/links/' 'nodes/zd3g7/linked_nodes/' 'nodes/zd3g7/wikis/'; do echo "== $u"; curl -sS -m 30 "https://api.osf.io/v2/$u" | python3 -c "
import sys,json
d=json.load(sys.stdin)
for f in d.get('data',[]):
  a=f['attributes'];print(f['id'],a.get('kind'),a.get('provider'),a.get('name') or a.get('title'),a.get('materialized_path'),a.get('size'))
print(d.get('errors'))"; done
cat papers/match/openneuro-ds004917.yaml; grep -n -A12 ds004917 targets/openneuro.json | head -60
python3 -c "import fitz" ; python3 -c "import pypdf"; python3 -c "import pdfplumber"; which mutool qpdf gs
```

**Agent calls Bash**

```bash
tail -c +1 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fcc383be-9560-41b0-955d-e0cfef66c5d8/tool-results/b2rnn94wg.txt | head -c 28000
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3002452.supp-pbio.3002452.s004.pdf"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3002452.supp-pbio.3002452.s005.pdf"
}
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3002452.supp-pbio.3002452.s006.pdf"
}
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

```
=== 10.1371-journal.pbio.3002452.supp-pbio.3002452.s004.pdf
/bin/bash: line 1: pdftotext: command not found
=== 10.1371-journal.pbio.3002452.supp-pbio.3002452.s005.pdf
/bin/bash: line 1: pdftotext: command not found
=== 10.1371-journal.pbio.3002452.supp-pbio.3002452.s006.pdf
/bin/bash: line 1: pdftotext: command not found
=== 10.1371-journal.pbio.3002452.supp-pbio.3002452.s007.docx
34516

We would like to thank the editor for allowing us to submit a revised version of our manuscript and the reviewers for their valuable comments. Thanks to the feedback we received, we have made several changes to the manuscript that have enhanced the robustness of our findings, as follows.

We have added an analysis demonstrating the influence of prediction error on the perception of ambiguity in the subsequent trial. This contributes to the rationale behind the design of TMS before feedback and the study of prediction error during the feedback period both in fMRI and EEG [new version of Figure 2D].
A new analysis, which correlates BOLD activity with behavior, supports the hypothesis regarding the direction of the TMS effect.
An additional analysis during the decision-making period in the EEG-TMS experiment provides further evidence of the mechanism through which TMS influences behavior. Thus, it appears that the disruption of the fronto-parietal network may underlie the perception of uncertainty during decision-making under ambiguity.


In the following paragraphs, we provide a detailed account of the new analyses and manuscript revisions, addressing each reviewer's comments individually.

REVIEWS:

[... 172 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/ls.py <<'E'
import json,urllib.request,sys
def get(u):return json.load(urllib.request.urlopen(u,timeout=40))
def walk(u):
  while u:
    d=get(u)
    for f in d['data']:
      a=f['attributes'];print(a['kind'],a['materialized_path'],a['size'],a.get('date_modified'),f['links'].get('download'))
      if a['kind']=='folder': walk(f['relationships']['files']['links']['related']['href'])
    u=d['links'].get('next')
walk('https://api.osf.io/v2/nodes/yptue/files/osfstorage/')
E
python3 -I $TMPDIR/ls.py; curl -s https://api.osf.io/v2/nodes/yptue/ | head -c 900; echo; curl -s https://api.osf.io/v2/nodes/yptue/files/ | python3 -c "
import sys,json
for f in json.load(sys.stdin)['data']: print(f['attributes']['provider'],f['relationships']['files']['links']['related']['href'])"
```

**Agent calls Bash**

```bash
tail -c +28000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/fcc383be-9560-41b0-955d-e0cfef66c5d8/tool-results/b2rnn94wg.txt
```

Result: the fetched text is not kept.

```
pplementary Figure 2). Furthermore, we assessed how other variables vary as a function of τi (Supplementary Figure 3). Higher τi values were associated with a shift in preference towards more rewarding options, accompanied by an increase in the mean reward obtained. Consequently, this shift led to a reduction in the mean rate of winning, resulting in a greater mean reward prediction error. The probability prediction error exhibited a peak near τi around 1, declining for values both lower and higher than this threshold. Therefore, the influence of PPE in the τi of the next decision, as illustrated in Figure 3D, appears to be an effective means to diminish prediction errors in subsequent decision-making. ” (Page 7, Paragraph 3.)


Supplementary Figure 3. Distribution of model variables derived from simulations as a function of the τi parameter. A. Mean reward obtained in a game as a function of the τi parameter. B. Mean rate of positive feedback or winning obtained in a game as a function of the τi parameter. C. Mean probability prediction error (PPE) obtained in a game as a function of the τi parameter. D. Mean reward prediction error (RPE) obtained in a game as a function of the τi parameter. E. Mean rate of choosing the more probable option in a game as a function of the τi parameter.




Finally, the variation in the τi parameter across different data sets is expected, as all three samples involve experiments with different contexts. In the second data set, experiment modifications were employed to assess biases in decision-making. Furthermore, to enhance the validity of our formulation, we compared it with models formulated for ambiguity aversion using a discount parameter. Our model exhibits a better fit than this discount-parameter-based model as described in the Results Section in the new version of the manuscript as follows.

“Finally, we compared the adjustments made to the τi model with a discount parameter model (ambiguity aversions [28]). Our model demons
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && for p in qut7d kytws vmycg mb9d2 k7w6c 2fkx8 rbphy; do curl -sSL -m 60 https://osf.io/download/$p/ -o $p.txt; done; ls -l; for p in qut7d; do cat $p.txt; done
```

**Agent calls Bash**

```bash
cd $TMPDIR/code && sleep 8; for p in kytws vmycg mb9d2 k7w6c 2fkx8 rbphy; do echo "##### $p"; cat $p.txt; done; curl -sSL -m 60 https://osf.io/download/sy5wd/
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p x && curl -sSL -m 50 'https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.3002452&type=manuscript' -o x/p.xml; ls -l x; python3 -I - <<'E'
import re,os,html
t=open(os.environ.get('TMPDIR','/tmp')+'/x/p.xml',encoding='utf8',errors='replace').read()
i=t.find('Statistical analysis of the behavior'); j=t.find('Anatomical data',i)
s=t[i:j]
print(len(t),i,j)
s=re.sub(r'<alternatives>|</alternatives>','',s)
s=re.sub(r'<(/?)(mml:)?(msub|msup|msubsup|mfrac)[^>]*>',lambda m:'{' if not m[1] else '}',s)
s=html.unescape(re.sub(r'<graphic[^>]*>','[IMG]',s))
s=re.sub(r'<[^>]+>',' ',s);print(re.sub(r'\s+',' ',s)[:9000])
k=t.find('sec-type="supplementary'); print(re.findall(r'<(?:fn|sec)[^>]*>.{0,200}[Dd]ata [Aa]vailability.{0,600}',t)[:2])
E
```

Result: the fetched text is not kept.

**Agent**

The publisher's XML supplies all the missing equations. I'll also view Figures 5 and 6, because the text doesn't say which way the EEG effects go, and check reference 28.

**Agent calls Bash**

```bash
cd $TMPDIR/x && for n in 2 4 5 6; do curl -sSL -m 50 "https://journals.plos.org/plosbiology/article/figure/image?size=large&id=10.1371/journal.pbio.3002452.g00$n" -o g$n.png & done; wait; file g*.png; python3 -I - <<'E'
import re,os
t=open(os.environ['TMPDIR']+'/x/p.xml',encoding='utf8').read()
for n in (28,73,89):
  m=re.search(r'<ref id="pbio.3002452.ref0%d">.*?</ref>'%n,t,re.S); print(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',m[0]))[:400])
i=t.find('ata Availability'); print(re.sub('<[^>]+>',' ',t[i:i+900]))
E
cd - >/dev/null; grep -n "claims_check" -B3 -A8 .github/workflows/papers.yml | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/x && curl -s "https://api.github.com/users/neurocics/repos?per_page=100" | python3 -c "
import sys,json
for r in json.load(sys.stdin): print(r['name'],'|',r['description'],'|',r['pushed_at'],r['default_branch'])"; python3 -c "
import PIL" 2>&1; cd - >/dev/null; echo $TMPDIR
```

**Agent calls Bash**

```bash
ls $TMPDIR/x; which convert ffmpeg
```

Result: the fetched text is not kept.

```
Exit code 1
g2.png
g4.png
g5.png
g6.png
p.xml
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/g5.png"
}
```

Result: no output.

## Prompt

[Image: original 1389x2400, displayed at 1158x2000. Multiply coordinates by 1.20 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/g6.png"
}
```

Result: no output.

**Message**

[Image: original 2450x2163, displayed at 2000x1766. Multiply coordinates by 1.23 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/g2.png"
}
```

Result: no output.

**Message**

[Image: original 2100x2112, displayed at 1921x1932. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR/x; curl -s "https://api.github.com/repos/neurocics/LAN_current/commits?per_page=1" | python3 -c "import sys,json;print(json.load(sys.stdin)[0]['sha'])"; curl -s "https://api.github.com/repos/neurocics/LAN_current/git/trees/master?recursive=1" | python3 -c "
import sys,json
d=json.load(sys.stdin)
for t in d['tree']:
  p=t['path'].lower()
  if any(k in p for k in ('cluster','perm','tms','glm','lm_','stat')): print(t['path'],t.get('size'))" | head -60; cd - >/dev/null
```

Result: the fetched text is not kept.

**Agent**

I now have everything I need: the text, S1 to S3 Tables, the peer-review responses, the equations, the figures and the code. Writing the claims file.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/gen.py <<'E'
import yaml,sys
HEAD='''# Claims for Valdebenito-Oyarzo et al. (2024) PLOS Biology, "The parietal cortex has a causal role
# in ambiguity computations in humans", doi:10.1371/journal.pbio.3002452.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC10824459, JATS flattened),
# main text, Methods and legends; S1 Table (fMRI behavioural models), S2 Table (fMRI clusters),
# S3 Table (TMS behavioural models); the two peer review response files (s007, s008). The flattened
# text drops Eqs 4, 6, 8 and 10 to 19; they were read from the publisher's XML of the same article.
# Figures 2, 5 and 6 were viewed on the publisher's site for signs, windows and printed p values.
# S1 to S3 Figs were read from their legends only.
#
# Code read: OSF zd3g7, component yptue "Scripts for Behavior" (files dated 2023-04-04):
# fmri_paper_V2_OSF.R, plots_.R, HDIofMCMC.r and the JAGS models Modelo_logic_bayesiano.txt,
# Modelo_cognitivo_bayesiano_tau_null / _tau_ih_bi / _tau_ih_bi_bias_l / _tau_ih_bi_bias_rew.txt.
# It covers the behaviour of the fMRI sample only and predates the revision: it has no script for
# the prediction error model, the discount model, the simulations, the replication sample, the TMS
# behaviour, the fMRI or the EEG. The workspace file (model_fMRI_23082022.RData) and the raw data
# components were not opened. The paper also names github.com/neurocics; that account holds the
# general LAN toolbox (LAN_current, commit 60ea0f05) and no repository for this paper. Of LAN only
# the file list was seen, and no criterion rests on it.
#
# Data the paper used. 74 healthy participants aged 18 to 45.
# - fMRI session: 39 participants (behaviour n = 38; the code reads subjects 1 to 36, 38 and 39),
#   40 trials each, 20 no-ambiguity and 20 ambiguity, in 5-trial blocks. 3T Siemens Skyra, T1w and
#   T2w at 1 mm, EPI at 3 mm.
# - TMS-EEG session: 24 participants (9 also in the fMRI session), 240 trials in 10-trial blocks per
#   condition, 6 runs of 40 trials: 2 with TMS on right PPC (MNI 14, -64, 56), 2 on right IPS
#   (46, -44, 57), 2 on the vertex (0, -29, 77), in random order. Two pulses per trial, 300 and
#   200 ms before feedback. 64-channel EEG at 5000 Hz, reference FCz.
# - Behavioural replication sample: 20 participants, 150 trials, mask division not revealed.
# Task: choose the left or right option. The two have complementary probabilities (lengths of a
# coloured bar) and complementary rewards; the likelier option has the lower reward. In ambiguity
# trials a grey mask hides 40, 50, 60, 70 or 80% of the bar (Pa). Feedback (win or no win) lasts 3 s.
# Variables: choice (left = 1), visible share of the left option, reward of the left option (the
# right one is 1 minus it in the code), Pa, reaction time, feedback, TMS site, run and trial order.
#
# Places where the paper disagrees with itself, kept in the claims concerned:
# - S3 Table gives the TMS effect on tau_i a mean of 0.497 (median 0.484); the Results print 0.66
#   with the same interval. The Results and S3 Table also differ on the null TMS effects on alpha,
#   tau_b and Wr.
# - In S2 Table the cluster list headed PPI [A > nA] is identical to the list headed Win, so it cannot
#   serve as the PPI result.
# - By S1 Table and the DIC formula of the code, tau_i + Wr has a slightly lower DIC (1507) than
#   tau_i (1510), and Figure 2C shows the same.
# - "p = 5-e7" and "p < 2e16" are printed so in the Results and are read as 5e-7 and 2e-16.
# A range printed as "[-4.6–3.1]" is read as -4.6 to -3.1, as S1 and S3 Tables show.
#
# Tolerances: the half-width of the printed 95% HDI or confidence interval, or 1.96 times the printed
# s.e.; otherwise 10% of the value.
'''
C=[]
def c(id,st,src,q=None,stats=None,exp=None,crit=None,**k):
    d=dict(id=id,statement=st,source=src)
    if q:d['quote']=q
    if stats:d['statistics']=stats
    if exp:d['expected']=exp
    for a in('inferred','data','where','depends_on'):
        if a in k:d[a]=k[a]
    if crit:d['criterion']=' '.join(crit.split())
    C.append(d)
def s(test=None,stat=None,p=None,rel=None,about=None,n=None,ci=None,corr=None,level=.95):
    d={}
    if about:d['about']=about
    if test:d['test']=test
    if stat:d['statistic']=stat
    if p is not None:d['p']=p
    if rel:d['p_relation']=rel
    if corr:d['corrected']=corr
    if ci:d['ci']=dict(level=level,low=ci[0],high=ci[1])
    if n:d['n']=n
    return d
def e(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u:d['unit']=u
    return d
CODE='fmri_paper_V2_OSF.R'
HP=f'''A choice counts as the highest probability when the chosen side has the larger visible share
(MayorP in {CODE}). '''
HPR='''Trials whose two options have equal visible shares are not addressed in the text. The readings
are (a) as the code's per-condition rates do, kept and counted as not choosing the highest probability;
(b) excluded, as the code does for its mixed models and its rates per ambiguity degree. '''
MCMC='''Posterior from JAGS, 3 chains, burn-in of at least 10,000, thinning 10, 3,000 kept samples,
Gelman-Rubin statistic near 1 (Methods, Statistical analysis of the behavior); 95% HDI as the shortest
interval (HDIofMCMC.r); p_MCMC is twice the smaller posterior tail beyond the reference value
(fmri_paper_V2_OSF.R). '''
COG='''Hierarchical prospect theory model of Eqs 1 to 18: v(x) = x^alpha, the weighting function of Eq 6
with gamma, a logistic choice rule with beta_0 and beta_1, participant parameters normal (tau_i, gamma and
alpha positive), group means uniform(0.01, 100) for alpha, tau_i and gamma and normal(0, 100) for Wr and beta,
group SDs uniform(0.001, 100). Rewards are on the 0 to 1 scale with the right option 1 minus the left, and
the visible probability is the visible share times 1 - Pa, as in the code. The code's choices that differ
from the Methods are run as a variant: no truncation at zero, mu_alpha uniform(0.1, 5), sigma_alpha
uniform(0.001, 1), mu_gamma uniform(0.1, 10), beta_0 added to beta_1 times U. '''
LG='''The code for the fMRI sample fits random slopes for all fixed effects by participant; the paper
gives no random effects for the TMS models. The readings are (a) random intercept and random slopes for all
fixed effects by participant, as in the fMRI code; (b) a random intercept by participant only. '''
T20='''Trials are the last 20 of each 40-trial run of one TMS site (Results, Parietal inhibition
increased the assignment of ambiguous probability; the response to reviewer 1, A.1.2, gives 20 ambiguity and
20 no-ambiguity trials per participant and site). Parietal pools IPS and PPC against the vertex. '''
BT='''Trials with equal visible shares are excluded in the code for the fMRI sample; the paper does not
say so for this sample, so the readings are (a) excluded and (b) kept. '''
ALLR='The outcome is the one the readings give; where they differ the protocol\'s rule for readings applies. '

# ---------- behaviour
c('fig2a-no-ambiguity-prefers-probability','Without ambiguity, participants chose the option with the highest objective probability more often than chance (rate 0.65).','Results, Behavior, paragraph 1; Figure 2A',
"participants favored the option with the highest objective probability without ambiguity (no-ambiguity condition, rate = 0.65; Wilcoxon test, n = 38, p = 3e-5",
[s('Wilcoxon test',p=3e-5,about='rate against 0.5',n='38 participants'),s('logit mixed model, intercept','beta = 1.17, s.e. = 0.18, z = 6.1, d.f. = 1444',6.8e-10,about='intercept, no-ambiguity condition')],
[e('mean rate of choosing the highest probability, no ambiguity',.65,.065),e('logit mixed model intercept',1.17,.35)],
HP+HPR+'''Rate per participant over no-ambiguity trials, averaged over participants; Wilcoxon signed-rank test of the
rates against 0.5 (code). Mixed model: MayorP ~ ambiguity dummy + (1 + ambiguity dummy | participant), binomial,
equal-share trials excluded (simpleModel_Pm in the code, d.f. 1444). Reproduced when the rate is within tolerance under
one reading, the Wilcoxon test has p < 0.05 with the rate above 0.5, and the intercept is positive with p < 0.05 and within
tolerance. Partially reproduced when both tests hold and a value is outside tolerance.''')
c('fig2a-ambiguity-no-preference','Under ambiguity the preference for the highest objective probability disappeared (rate 0.51, not different from chance).','Results, Behavior, paragraph 1; Figure 2A',
"This preference disappeared in the ambiguity condition (rate = 0.51, Wilcoxon test, n = 38, p = 0.6)",
[s('Wilcoxon test',p=.6,about='rate against 0.5',n='38 participants')],
[e('mean rate of choosing the highest probability, ambiguity',.51,.051)],
HP+'''A claim of absence, judged on the paper's test: Wilcoxon signed-rank test of the participants' ambiguity
rates against 0.5 (code: wilcox.test(MyP - 0.5), with equal-share trials kept). Reproduced when p >= 0.05 and the mean rate
is within tolerance; partially reproduced when p >= 0.05 only; not reproduced when p < 0.05. The same test without equal-share
trials is a variant.''')
c('fig2a-ambiguity-lowers-probability-choice','Participants chose the highest probability less often in the ambiguity than in the no-ambiguity condition.','Results, Behavior, paragraph 1; Figure 2A',
"resulting in a significant difference between the 2 conditions (Wilcoxon test, n = 38, p = 8e-5; mixed logit model, ambiguity dummy regressor: beta = −1.12, z-value = −7.1, p = 8.4e-13, d.f. = 1,444)",
[s('Wilcoxon test',p=8e-5,n='38 participants'),s('mixed logit model, ambiguity dummy regressor','beta = -1.12, z = -7.1, d.f. = 1,444',8.4e-13)],
[e('ambiguity coefficient of the mixed logit model',-1.12,.112)],
HP+HPR+'''Test 1: paired Wilcoxon signed-rank test of the participants' rates in the two conditions (code, paired =
TRUE). Test 2: the ambiguity coefficient of MayorP ~ ambiguity dummy + (1 + ambiguity dummy | participant), binomial,
equal-share trials excluded (simpleModel_Pm). Reproduced when both have p < 0.05 with a lower rate under ambiguity and the
coefficient is within tolerance; partially reproduced when the direction and both tests hold with the coefficient outside
tolerance, or when one test holds.''')
c('fig2b-ambiguity-degree','The more of the probability was hidden, the less often participants chose the highest probability.','Results, Behavior, paragraph 1; Figure 2B',
"a negative correlation between choosing the highest probability and the level of ambiguity (rho = −0.25, p = 0.0005, d.f. = 187; mixed logit model, ambiguity weighted regression: beta = −3.2, s.e. = 0.6, z-value = −5.0",
[s('Spearman correlation','rho = -0.25, d.f. = 187',.0005),s('mixed logit model, ambiguity weighted regression','beta = -3.2, s.e. = 0.6, z = -5.0, d.f. = 1,440',5e-7)],
[e('Spearman rho, rate against ambiguity degree',-.25,.025),e('ambiguity degree coefficient of the mixed logit model',-3.2,1.18)],
HP+'''Correlation: rates per participant and ambiguity degree, over the degrees above zero, equal-share trials
excluded, Spearman across all participant-by-degree points (MyPw in the code). Mixed model: MayorP ~ ambiguity dummy + Pa +
(1 + ambiguity dummy + Pa | participant), binomial, equal-share trials excluded (simpleModel_P2 in the code, whose residual
d.f. of 1440 is the one the paper prints); the coefficient is that of Pa. The code's model with Pa alone (simpleModel_P3) is a
variant. Reproduced when both are negative with p < 0.05 and within tolerance; partially reproduced when both are negative
with p < 0.05.''')
c('logit-probability-and-reward-weights','Without ambiguity both the probability and the reward of the options weighed on the choice.','Results, Behavior, paragraph 2',
"in no-ambiguity condition, probability and reward were considered (Logit mixed model: Probability regressor, beta = 12.8, s.e. = 1.5, z-value = 8.5, p < 2e16; Reward regressor, beta = 6.2, s.e. = 1.2, z-value = 5, p = 4.7e-7)",
[s('logit mixed model','beta = 12.8, s.e. = 1.5, z = 8.5',2e-16,'<',about='probability regressor'),s('logit mixed model','beta = 6.2, s.e. = 1.2, z = 5',4.7e-7,about='reward regressor'),
 s('logit hierarchical Bayesian estimation','mean = 6.7',.001,'<',about='beta probability',ci=(5.7,7.7)),s('logit hierarchical Bayesian estimation','mean = 1.2',.001,'<',about='beta reward',ci=(.8,1.7))],
[e('probability coefficient, mixed model',12.8,2.94),e('reward coefficient, mixed model',6.2,2.35),e('beta probability, posterior mean',6.7,1.0),e('beta reward, posterior mean',1.2,.45)],
'''Mixed model: left choice ~ P + P:Pa + Rw + Rw:Pa + Pa with random intercept and slopes for all of them by participant,
binomial, on all trials (glm.model1 in the code; Eq 19, which prints P + Pa where P and Rw terms are expected). P is the
visible share of the left option (pv in the code), Rw the left reward, Pa the hidden proportion, unscaled. The Results speak of
differences between options; these are linear in the left value, as the two options are complementary, and the code's coding
fixes the scale. Bayesian model: Modelo_logic_bayesiano.txt, with Rw and Pa z-scored and P unscaled, burn-in 20,000. '''+MCMC+'''
Reproduced when all four are positive with p < 0.05 and within tolerance; partially reproduced when all are positive with p <
0.05.''')
c('fig2d-ambiguity-lowers-probability-weight','Ambiguity lowered the weight of probability in the choice.','Results, Behavior, paragraph 2; Figure 2D; S1 Table',
"ambiguity only impacted the weight of probability and not reward (Probability-ambiguity interaction, beta = −15.5, s.e. = 2.1, z-value = −7.1, p = 1e-12",
[s('logit mixed model','beta = -15.5, s.e. = 2.1, z = -7.1',1e-12),s('logit hierarchical Bayesian estimation','mean = -3.9',.001,'<',ci=(-4.6,-3.1))],
[e('probability by ambiguity coefficient, mixed model',-15.5,4.1),e('probability by ambiguity, posterior mean',-3.9,.75)],
'''The models of logit-probability-and-reward-weights (glm.model1 and Modelo_logic_bayesiano.txt); the term is P:Pa.
'''+MCMC+'''Reproduced when both coefficients are negative with p < 0.05 and within tolerance; partially reproduced when both are
negative with p < 0.05.''')
c('fig2d-ambiguity-spares-reward-weight','Ambiguity did not change the weight of reward in the choice.','Results, Behavior, paragraph 2; Figure 2D; S1 Table',
"the posterior beta Reward-Ambiguity interaction had a mean of −0.16 and 95% HDI of [−0.3 0.07] (p MCMC = 0.18)",
[s('logit mixed model','beta = -2.9, s.e. = 1.5, z = -1.8',.06),s('logit hierarchical Bayesian estimation','mean = -0.16',.18,ci=(-.3,.07))],None,
'''A claim of absence, on the paper's tests: the Rw:Pa term of the models of logit-probability-and-reward-weights.
'''+MCMC+'''Reproduced when neither test finds the effect at 0.05; partially reproduced when one does; not reproduced when both do.
The coefficients are reported beside the paper's.''')
c('fig2c-tau-i-model-fits-best','Of the cognitive models fitted to the fMRI sample, the one with tau_i (the share of hidden probability assigned to the options) and without the laterality bias tau_b fitted best.','Results, Cognitive modeling of behavior, paragraph 4; Figure 2C',
"The model incorporating τ i and excluding τ b parameters showed the best data fit",None,None,
COG+'''The null model sets tau_i = 0 (Modelo_cognitivo_bayesiano_tau_null.txt); the tau_b model gives tau_b a beta
distribution by participant (Eqs 10, 17, 18); the logit model is Modelo_logic_bayesiano.txt. '''+MCMC+'''DIC is the mean deviance plus half
its variance, and LOOIC comes from the loo package on trial log-likelihoods, as in the code. Reproduced when tau_i has a lower DIC
and a lower LOOIC than the null, logit and tau_i + tau_b models; partially reproduced when that holds for one of the two
criteria. The models tau_i + Wr and tau_i with prediction error are reported and do not decide: the paper says only that they
gave no significant improvement, and Figure 2C shows them level with tau_i or slightly lower in DIC. DIC values in the code's
comments and S1 Table: null 1739, logit 1561, tau_i + tau_b 1527, tau_i 1510, tau_i + Wr 1507.''')
c('fig2d-tau-i-above-one','The group mean of tau_i was above 1: participants acted as if ambiguity made the choice more uncertain than it objectively did.','Results, Cognitive modeling of behavior, paragraph 4; Figure 2D; S1 Table',
"The posterior distribution of the parameter τ i was greater than 1, suggesting that participants overestimated the level of ambiguity (τ i mean = 1.8; HDI = [1.2 2.4]; p MCMC = 0.001",
[s('posterior distribution against 1','mean = 1.8',.001,ci=(1.2,2.4),n='38 participants')],[e('tau_i, posterior group mean',1.8,.6)],
COG+MCMC+'''Model with tau_b fixed at 0.5 (Modelo_cognitivo_bayesiano_tau_ih_bi.txt); mu.tau_i against 1. Reproduced when the mean is
within tolerance and p_MCMC < 0.05 above 1; partially reproduced when only the second holds.''')
c('fig2e-tau-i-predicts-shift','Participants with a higher tau_i shifted more away from the highest probability under ambiguity.','Results, Cognitive modeling of behavior, paragraph 4; Figure 2E',
"A correlation was observed between the τ i value of each participant and the behavioral shift between ambiguity and no-ambiguity conditions (rho = −0.76, p = 3e-7, df = 36; Linear regression correct for all the other model parameters, beta = −0.24, s.e. = 0.02, t-value = −9.7, p = 4e-11, d.f. = 32",
[s('Spearman correlation','rho = -0.76, df = 36',3e-7),s('linear regression with the other model parameters','beta = -0.24, s.e. = 0.02, t = -9.7, d.f. = 32',4e-11)],
[e('Spearman rho, tau_i against decision shift',-.76,.076)],
'''tau_i per participant is the median of its posterior (code). The decision shift can be read as (a) the difference in the
rate of choosing the highest probability, ambiguity minus no ambiguity (Figure 2E legend), or (b) the participant's random slope of
ambiguity in the mixed model MayorP ~ ambiguity dummy + (1 + ambiguity dummy | participant) (code). Spearman correlation over
participants, and a linear regression of the shift on z-scored tau_i, beta_1, gamma, alpha and beta_0 (code). Reproduced when, under one
reading, rho is within tolerance and both tests have p < 0.05 with a negative sign; partially reproduced when the signs and tests
hold only. The regression's -0.24 is in units of reading (b) and is reported, not required.''',depends_on=['fig2d-tau-i-above-one'])
c('fig2d-no-laterality-bias','Participants assigned hidden probability without a left or right bias (tau_b not different from 0.5).','Results, Cognitive modeling of behavior, paragraph 5; Figure 2D; S1 Table',
"The posterior distribution of the parameter τ b did not indicate a deviation from 0.5, suggesting there was no laterality bias in the ambiguity probability assignment (τ i + τ b Model; τ b mean = 0.5; HDI = [0.46 0.54]; p MCMC = 0.75",
[s('posterior distribution against 0.5','mean = 0.5',.75,ci=(.46,.54))],[e('tau_b, posterior group mean',.5,.04)],
COG+MCMC+'''Model tau_i + tau_b (Eqs 10, 17, 18; Modelo_cognitivo_bayesiano_tau_ih_bi_bias_l.txt, burn-in 20,000). The code's version
leaves beta_0 out of the choice rule and has kappa uniform up to 30; that is the variant. A claim of absence: reproduced when
p_MCMC >= 0.05 for mu.tau_b against 0.5 and not reproduced otherwise. The mean is compared with the expected value and reported.''')
c('fig2d-no-reward-bias','Ambiguity did not bias choices towards the option with the greater reward (Wr not different from zero).','Results, Cognitive modeling of behavior, paragraph 5; Figure 2D',
"the W r parameter was no different from zero, indicating no evidence of ambiguity biasing decisions toward options with greater rewards (W r mean = 0.5; HDI = [−0.05 1.3]; p MCMC = 0.08",
[s('posterior distribution against 0','mean = 0.5',.08,ci=(-.05,1.3))],None,
COG+MCMC+'''Model tau_i + Wr: under ambiguity Wr is added to alpha for the option with the greater reward (Eq 7). The code multiplies Wr
by the hidden proportion Pa, where Eq 7 has Wr alone; that, with its prior mu_alpha uniform(0.8, 1.2), is the variant. The code names
a tau_m it never defines; tau_b = 0.5 is meant, as for the tau_i model. A claim of absence: reproduced when p_MCMC >= 0.05 for mu.Wr
against 0, not reproduced otherwise; the mean is reported.''')
PPE='''The equation of this model is not printed and no script for it is deposited. The Results say the two parameters act on tau_i
in the subsequent trial. Taken from that: tau_i on trial t = the participant's tau_i + beta_valency * win(t-1) + beta_ppe * PPE(t-1), with
PPE the unsigned difference between the outcome (1 or 0) and P_all of the chosen option (Methods, fMRI, uPE-P_all). Left open: whether
P_all in PPE uses (a) the participant's tau_i or (b) tau_i = 1; whether the preceding trial is (c) any trial or (d) an ambiguity trial
only. The first trial of a run has no preceding trial and gets no adjustment, a standard choice. '''
c('fig2d-prediction-error-lowers-tau-i','After a larger probability prediction error, tau_i was lower on the next trial.','Results, Cognitive modeling of behavior, paragraph 5; Figure 2D',
"the value of β ppe:τ i was significantly less than zero, indicating that following unexpected feedback (e.i., with greater ppe), participants made adjustments in their subsequent decisions, leading to a reduction in the perceived uncertainty (β ppe:τ i mean = −0.87; HDI = [−1.5–0.21]; p MCMC < 0.001",
[s('posterior distribution against 0','mean = -0.87',.001,'<',ci=(-1.5,-.21))],[e('beta ppe:tau_i, posterior group mean',-.87,.645)],
PPE+COG+MCMC+'''Reproduced when the group mean of beta_ppe is below zero with p_MCMC < 0.05 and within tolerance; partially reproduced when
outside tolerance. '''+ALLR)
c('feedback-valency-no-effect-on-tau-i','Winning or not winning did not change tau_i on the next trial.','Results, Cognitive modeling of behavior, paragraph 5',
"feedback valency did not influence τ i parameter (β valency:τ i mean = −0.1; HDI = [−0.31 0.09]; p MCMC = 0.3)",
[s('posterior distribution against 0','mean = -0.1',.3,ci=(-.31,.09))],None,
PPE+COG+MCMC+'''A claim of absence: reproduced when p_MCMC >= 0.05 for the group mean of beta_valency, not reproduced otherwise. '''+ALLR)
c('tau-i-beats-discount-model','The tau_i model fitted better than an ambiguity aversion model with a discount parameter.','Results, Cognitive modeling of behavior, paragraph 5',
"Our model demonstrated superior performance to this model (DIC difference = 19.5 and LOOIC difference = 50.2)",None,
[e('DIC of the discount model minus DIC of the tau_i model',19.5,1.95),e('LOOIC of the discount model minus LOOIC of the tau_i model',50.2,5.02)],
'''The discount model is that of the paper's reference 28 (Levy et al. 2010, doi:10.1152/jn.00853.2009), a parameter that discounts the
objective probability with ambiguity; the paper prints no equation for it. Left open: whether it keeps the paper's probability weighting
(gamma) and (a) replaces tau_i by the discount only, or (b) is the reference's own formulation without gamma. '''+COG+MCMC+'''DIC and
LOOIC as in the code (mean deviance plus half its variance; loo package). Reproduced when both differences favour tau_i and are
within tolerance; partially reproduced when both favour tau_i. '''+ALLR,depends_on=['fig2c-tau-i-model-fits-best'])
c('figs2-tau-i-recovery','Fitting simulated choices recovers the tau_i values that generated them.','Results, Model simulations; S2 Fig',
"Our findings demonstrate the successful recovery of the generative τ i values",None,None,
'''Choices are simulated for the scenarios the participants met, with the other parameters fixed at their posterior means from the real
data (S2 Fig legend), and the tau_i model is refitted. '''+COG+MCMC+'''The text does not give the generative values; a grid from 0 to 3, covering
both sides of 1 and the fitted mean, is used and said to be a choice. Nor does it define success; the readings are (a) each generative
value lies in the 95% HDI of its recovered posterior; (b) the recovered means rise in the order of the generative values. Reproduced when
both hold; partially reproduced when one does.''',depends_on=['fig2d-tau-i-above-one'])
c('figs3-simulated-tau-i-consequences','In simulations a higher tau_i moves choices to the more rewarding option, raises the mean reward, lowers the rate of winning and raises the reward prediction error, and the probability prediction error peaks near tau_i = 1.','Results, Model simulations; S3 Fig',
"Higher τ i values were associated with a shift in preference towards more rewarding options, accompanied by an increase in the mean reward obtained. Consequently, this shift led to a reduction in the mean rate of winning, resulting in a greater mean reward prediction error. The probability prediction error exhibited a peak near τ i around 1",None,None,
'''The simulation of figs2-tau-i-recovery over the same grid. For each tau_i: mean reward per game, rate of winning, rate of choosing the more
probable option, mean PPE and mean RPE (S3 Fig legend). PPE is the unsigned difference between outcome and P_all of the chosen option
(Methods, fMRI). RPE is not defined beyond "the unsigned prediction error of the amount of the obtained reward"; the readings are the
unsigned difference between obtained reward and (a) P_all times the chosen reward or (b) the chosen reward. Reproduced when reward and RPE
rise with tau_i, winning and probable choices fall (Spearman sign over the grid), and the PPE maximum lies between 0.5 and 1.5, a band
chosen here for "near 1"; partially reproduced when three or four of the five hold.''',depends_on=['fig2d-tau-i-above-one'])

# ---------- replication
W=dict(data='elsewhere',where='OSF doi:10.17605/OSF.IO/G2EA3 (osf.io/zd3g7), the repository the paper gives for its data; its component 43ya7 is titled BEHAVIOR Raw Data')
REP='Independent sample of 20 participants, 150 trials each, options shown as two lotteries and the mask division never revealed. Methods as for the fMRI sample, which the paper calls a similar analysis. '
c('figs1-replication-shift','In the replication sample, participants also shifted towards the higher reward under ambiguity.','Results, Cognitive computation robustness; S1 Fig, panel A',
"In the ambiguity condition, the participants shifted their decisions toward the option with the highest reward (Rate differences, Wilcoxon test, n = 20, p = 0.001)",[s('Wilcoxon test',p=.001,n='20 participants')],None,
REP+HP+HPR+'''Paired Wilcoxon signed-rank test of the rates in the two conditions. Reproduced when p < 0.05 with the lower rate of
choosing the highest probability under ambiguity.''',**W)
c('figs1-replication-ambiguity-degree','In the replication sample, the shift grew with the degree of ambiguity.','Results, Cognitive computation robustness; S1 Fig, panel B',
"the ambiguity degree was correlated with the decision shift (rho = −0.58, p = 9e-6, d.f. = 48; mixed logit model, ambiguity weighted regression: beta = −3.3, s.e. = 0.5, z-value = −6.4, p = 1e-10, d.f. = 2,991)",
[s('Spearman correlation','rho = -0.58, d.f. = 48',9e-6),s('mixed logit model, ambiguity weighted regression','beta = -3.3, s.e. = 0.5, z = -6.4, d.f. = 2,991',1e-10)],
[e('Spearman rho',-.58,.058),e('ambiguity degree coefficient',-3.3,.98)],
REP+HP+'''Correlation of the rates per participant and ambiguity degree with the degree, and the coefficient of Pa in the mixed model,
as in fig2b-ambiguity-degree. The printed d.f. of 48 implies 50 points, which the paper does not explain for 20 participants; the number of points
is reported. Reproduced when both are negative with p < 0.05 and within tolerance; partially reproduced when outside tolerance.''',**W)
c('figs1-replication-tau-i-model','In the replication sample the tau_i model again fitted best and tau_i correlated with the decision shift.','Results, Cognitive computation robustness; S1 Fig, panels C and E',
"The τ i model outperformed other models, and individuals’ τ i values correlated with the decision shift (rho = −0.55, d.f. = 18, p = 0.01)",
[s('Spearman correlation','rho = -0.55, d.f. = 18',.01)],[e('Spearman rho, tau_i against decision shift',-.55,.055)],
REP+'''Model comparison by DIC and LOOIC as in fig2c-tau-i-model-fits-best, and the correlation as in fig2e-tau-i-predicts-shift with
both readings of the shift. Reproduced when tau_i beats the null, logit and tau_i + tau_b models on both criteria and, under one
reading, rho is within tolerance with p < 0.05; partially reproduced when one part holds.''',**W)
c('figs1-replication-no-bias','In the replication sample there was no laterality bias and no reward bias.','Results, Cognitive computation robustness; S1 Fig, panel D',
"No evidence was found for laterality (mean τ b = 0.51, HDI = [0.43 0.59], p MCMC = 0.6) or reward (mean Wr = 0.11, HDI = [−0.2 0.4], p MCMC = 0.5) biases",
[s('posterior distribution against 0.5','mean = 0.51',.6,about='tau_b',ci=(.43,.59)),s('posterior distribution against 0','mean = 0.11',.5,about='Wr',ci=(-.2,.4))],None,
REP+'''Models of fig2d-no-laterality-bias and fig2d-no-reward-bias. A claim of absence: reproduced when p_MCMC >= 0.05 for both, partially
reproduced for one.''',**W)
c('figs1-replication-prediction-error','In the replication sample the probability prediction error also lowered tau_i on the next trial.','Results, Cognitive computation robustness; S1 Fig, panel D',
"probability prediction error significantly reduce the τ i in the next trials (mean β ppe:τ i = −0.28, HDI = [−0.6–0.01], p MCMC = 0.04)",
[s('posterior distribution against 0','mean = -0.28',.04,ci=(-.6,-.01))],[e('beta ppe:tau_i, posterior group mean',-.28,.295)],
REP+PPE+'''Reproduced when the group mean is below zero with p_MCMC < 0.05 and within tolerance; partially reproduced when outside
tolerance.''',**W)
c('figs1-replication-tau-i-near-one','In the replication sample tau_i did not differ from 1, unlike in the first sample.','Results, Cognitive computation robustness; S1 Fig, panel D',
"Unlike in the first sample, the posterior distribution of the τ i parameter was no different from one, indicating that in these experimental conditions, the participants did not overestimate the uncertainty induced by the ambiguity condition (mean τ i = 1.1, HDI = [0.7 1.5], p MCMC = 0.6)",
[s('posterior distribution against 1','mean = 1.1',.6,ci=(.7,1.5))],[e('tau_i, posterior group mean',1.1,.4)],
REP+'''Model of fig2d-tau-i-above-one. A claim of absence: reproduced when p_MCMC >= 0.05 for mu.tau_i against 1, not reproduced otherwise;
the mean is compared and reported.''',**W)

# ---------- fMRI
F='''Volumes registered to the 2 mm standard image with FSL's nonlinear algorithm, regressors convolved with a double gamma function,
motion parameters included (Methods, Functional MRI data); group maps thresholded at Z = 3.1 with cluster correction (Figure 3 legend), cluster
p < 0.05. The paper does not give the smoothing, the high-pass filter, the group model or the cluster null. As FSL is the named package, its
defaults (5 mm, 100 s, FLAME 1, Gaussian random field) are a standard choice, stated as an assumption. '''
DUR='''The duration of the decision events is not given; the readings are (a) from the options' onset to the response and (b) a brief event
at the options' onset. '''
M1='''fMRI Model 1 (Eq 20): P_all[A], P_all[nA], Pa, Rw of the chosen option, reaction time, an ambiguity dummy and motion, with P_all
orthogonalized to Pa and computed with each participant's tau_i. '''
M2='''fMRI Model 2 (Eq 21): P_all(tau_i = 0), P_all(tau_i = 1), Pa, Rw, reaction time, an ambiguity dummy and motion, with the two P_all
regressors of the chosen option orthogonalized to each other in ambiguity trials. Mutual orthogonalization can be read as (c) each regressor entered
after removing the other, in two fits, or (d) both entered together, where the GLM credits each only with its unique part. '''
MF='''Feedback model (Methods, Functional MRI data): win dummy, Rw obtained, uPE-P_all[A], uPE-P_all[nA] and uPE-Rw. uPE-P_all is the unsigned
difference between winning (1 or 0) and P_all of the chosen option. The event duration is not given; the readings are (a) the 3 s of the feedback and
(b) a brief event at its onset. '''
REG='''The paper names regions without an atlas. A region counts as found when a significant cluster (a) covers the peak or local maximum S2
Table lists for it, or (b) overlaps the region in the Harvard-Oxford or Juelich atlas supplied with FSL. '''
dep=['fig2d-tau-i-above-one']
c('fig3a-reward-ventral-striatum','At the decision, activity in the ventral striatum rose with the reward of the chosen option.','Results, Value-related activity during decision-making; Figure 3A; S2 Table, Decision Model 1, Rw',
"The reward magnitude (R W , yellow) of the chosen option is related to the activity in the ventral striatum (CTD Z = 3.1, cluster corrected p -value < 3e-8",
[s('cluster threshold detection, Z = 3.1',p=3e-8,rel='<',corr='cluster')],None,
F+DUR+M1+REG+'''The S2 Table peaks are (16, 18, 10) and (-12, 6, 0). Reproduced when the positive Rw contrast has a significant cluster in the
ventral striatum of both hemispheres; partially reproduced for one.''',depends_on=dep)
c('fig3a-ambiguity-degree-parietal','At the decision, activity in the bilateral intraparietal sulcus and dorsal posterior parietal cortex rose with the degree of ambiguity.','Results, Value-related activity during decision-making; Figure 3A; S2 Table, Decision Model 1, Pa',
"the degree of ambiguity (P a ) correlated mainly with bilateral IPS and PPC",[s('cluster threshold detection, Z = 3.1',p=1e-10,rel='<',corr='cluster')],None,
F+DUR+M1+REG+'''S2 Table lists one cluster of 6,009 voxels with its peak at (-16, -64, 50) and centre near the midline. Reproduced when the
positive Pa contrast has significant clusters covering parietal cortex (superior parietal lobule or IPS) in both hemispheres; partially
reproduced for one.''',depends_on=dep)
c('fig3a-chosen-probability-right-ips','The probability of the chosen option correlated more with activity under ambiguity than without it in one cluster, in the right intraparietal sulcus.','Results, Value-related activity during decision-making; Figure 3A; S2 Table, Decision Model 1, Pall[A > nA]',
"This analysis revealed a unique cluster in the right IPS that correlated with the probability of the chosen option during ambiguity",[s('cluster threshold detection, Z = 3.1',p=.0002,corr='cluster')],None,
F+DUR+M1+REG+'''Contrast P_all[A] > P_all[nA]. The S2 Table cluster has 212 voxels, peak (30, -44, 40). Reproduced when the right IPS has a
significant cluster and no other region has one; partially reproduced when the right IPS cluster is found with others.''',depends_on=dep)
c('fig3a-underestimated-uncertainty-parietal','The probability of the chosen option computed as if uncertainty were ignored (tau_i = 0) correlated with activity in the intraparietal sulcus and posterior parietal cortex.','Figure 3A legend; Results, Value-related activity during decision-making; S2 Table, Decision Model 2',
"Underestimating uncertainty (red, P all(τi = 0) calculated with τ i = 0) correlated bilaterally with the IPS (corrected p -value = 0.0003) and the PCC (corrected p -value < 1e-10)",
[s('cluster threshold detection, Z = 3.1',p=.0003,corr='cluster',about='IPS'),s('cluster threshold detection, Z = 3.1',p=1e-10,rel='<',corr='cluster',about='posterior parietal cortex (printed PCC)')],None,
F+DUR+M2+REG+'''The S2 Table clusters peak at (14, -66, 58), 875 voxels with its centre left of the midline, and (32, -44, 42), 188 voxels. PCC in the
legend is read as the posterior parietal cortex, as the coordinates show. Reproduced when the positive contrast has significant clusters in the right
IPS and in dorsal posterior parietal cortex; partially reproduced for one.''')
c('fig3a-right-parietal-only-underestimation','Right parietal areas correlated with the tau_i = 0 probability and not with the tau_i = 1 probability, while left parietal areas correlated with both.','Results, Value-related activity during decision-making, paragraph 2; Figure 3A; S2 Table, Decision Model 2',
"the right parietal areas, including the IPS and the PCC, were uniquely correlated with P all(τi = 0) , suggesting that these regions are involved in a computation that underestimates the uncertainty of the options. In contrast, left parietal regions correlated with both P all(τi = 0) and P all(τi = 1)",None,None,
F+DUR+M2+REG+'''Judged by which thresholded maps reach each side, as the paper does; it reports no direct test of the two regressors. Reproduced when the
right parietal cortex has a significant cluster for tau_i = 0 and none for tau_i = 1, and the left parietal cortex has one for both. Partially
reproduced when the right side holds and the left does not.''',depends_on=['fig3a-underestimated-uncertainty-parietal','fig3a-objective-uncertainty-regions'])
c('fig3a-objective-uncertainty-regions','The probability of the chosen option under objective uncertainty (tau_i = 1) correlated with activity in left parietal and left somatosensory cortex, the supplementary motor area, the midcingulate cortex and the striatum.','Figure 3A legend; Results, Value-related activity during decision-making, paragraph 2; S2 Table, Decision Model 2',
"Objective uncertainty (green, P all(τi = 1) calculated with τ i = 1) correlated with the IPS, the PCC, the somatosensory area in the left hemisphere, and the SMA (all corrected p -value < 1e-10)",
[s('cluster threshold detection, Z = 3.1',p=1e-10,rel='<',corr='cluster')],None,
F+DUR+M2+REG+'''Peaks in S2 Table: (-54, -20, 42), (-16, -70, 52), (-14, 14, 0), (14, 16, 2). The Results add the MCC and the striatum. Reproduced when
significant clusters reach all five regions; partially reproduced for three or four.''')
c('fig3b-win-ventral-striatum','Winning raised activity at feedback in the bilateral ventral striatum.','Results, Feedback-related activity; Figure 3B; S2 Table, Feedback Model, Win',
"winning (positive feedback) elicited activity in several brain regions, with a peak in the bilateral ventral striatum",[s('cluster threshold detection, Z = 3.1',p=1e-5,rel='<',corr='cluster')],None,
F+MF+REG+'''The S2 Table peaks are (16, 16, 0) and (-20, 12, 0). Reproduced when the positive win contrast has significant clusters in the ventral
striatum of both hemispheres; partially reproduced for one.''',depends_on=dep)
c('fig3b-prediction-error-mcc','Under ambiguity, activity in the midcingulate cortex at feedback rose with the unsigned probability prediction error.','Results, Feedback-related activity; Figure 3B; S2 Table, Feedback Model, PE_Pall[A]',
"The probability prediction during ambiguity (uPE-P all [A], red) correlated with activity in the MCC (CTD Z = 3.1, cluster corrected p -value < 1e-5)",[s('cluster threshold detection, Z = 3.1',p=1e-5,rel='<',corr='cluster')],None,
F+MF+REG+'''P_all uses each participant's tau_i. The S2 Table cluster has 337 voxels, peak (-8, 18, 44). Reproduced when the positive uPE-P_all[A] contrast has
a significant cluster in the MCC.''',depends_on=dep)
c('prediction-error-mcc-both-conditions','The midcingulate correlate of the probability prediction error was present in both conditions and did not differ between them.','Results, Feedback-related activity',
"For ambiguity and no-ambiguity decisions, uPE-P all showed correlated activity in the MCC with no significant difference between the conditions",None,None,
F+MF+'''Reproduced when uPE-P_all[A] and uPE-P_all[nA] each have a significant positive cluster in the MCC and the contrast between them has none there, in
either direction; partially reproduced when the contrast has none and one condition lacks the cluster; not reproduced when the contrast finds a
difference.''',depends_on=['fig3b-prediction-error-mcc'])
c('no-reward-prediction-error-activity','No brain activity was significantly modulated by the unsigned reward prediction error.','Results, Feedback-related activity',
"No significant modulation was observed for uPE-R w",None,None,
F+MF+'''uPE-Rw is given only as the unsigned prediction error of the obtained amount; the readings are the unsigned difference between the reward obtained and
(c) P_all times the chosen reward or (d) the chosen reward. A claim of absence: reproduced when neither direction of the contrast has a significant
cluster under reading (c), the usual sense of the term, and not reproduced when one has; (d) is shown as a variant.''',depends_on=dep)
c('fig3b-ips-connectivity','At feedback, ambiguity raised the connectivity of the intraparietal sulcus with outcome-monitoring areas, among them the midcingulate cortex and the striatum.','Results, Feedback-related activity, paragraph 2; Figure 3B',
"This region increased connectivity with several outcome-monitoring areas, including the MCC and the striatum",None,None,
F+MF+REG+'''Psychophysiological interaction with the seed in the joint activity for P_all[A > nA] and P_all(tau_i = 0) (Results): the overlap of the two thresholded
maps in the right IPS. Interaction of the seed's time course with ambiguity minus no ambiguity at feedback, added to the seed and task regressors.
Left open: whether the seed signal is (c) the raw time course or (d) deconvolved. S2 Table cannot give peaks, as its PPI list repeats the Win list.
Reproduced when the positive interaction has significant clusters in the MCC and the striatum; partially reproduced for one. '''+ALLR,depends_on=['fig3a-chosen-probability-right-ips','fig3a-underestimated-uncertainty-parietal'])
ROI='''Mixed logit model of choosing the more probable option per trial (1) on ambiguity, the ROI signal and their interaction, with participants as the
random factor. The ROI signal is the BOLD at the decision. Left open: how a trial's signal is taken, as (a) single-trial GLM estimates or (b) the mean signal
from 4 to 6 s after the options' onset, a standard choice for the peak of the response; and the random effects, as (c) intercept only or (d) intercept and ambiguity slope. '''
c('parietal-bold-attenuates-shift','Higher parietal activity at the decision weakened the shift towards the more rewarding option under ambiguity, and had no effect without ambiguity.','Results, Predicting behavior',
"Parietal activity significantly attenuated this effect (Parietal-ambiguity interaction: beta = 0.27, s.e. = 0.12, t = 2.2, p = 0.02, d.f. = 1,436)",
[s('mixed logit model','beta = 0.27, s.e. = 0.12, t = 2.2, d.f. = 1,436',.02,about='parietal by ambiguity interaction'),s('mixed logit model','beta = -0.15, s.e. = 0.1, t = -1.5',.12,about='parietal regressor, no-ambiguity condition'),
 s('mixed logit model','beta = -1.08, s.e. = 0.1, t = -8.8',1e-10,'<',about='ambiguity regressor'),s('model comparison with and without the interaction','Chi-squared = 4.9',.02)],
[e('parietal by ambiguity coefficient',.27,.24)],
ROI+'''The ROI is the parietal cluster of the tau_i = 0 regressor of fMRI Model 2. Reproduced when the interaction is positive with p < 0.05 and within tolerance,
the likelihood ratio test of adding it has p < 0.05, and the parietal regressor alone has p >= 0.05; partially reproduced when the interaction holds and
another part fails. '''+ALLR,depends_on=['fig3a-underestimated-uncertainty-parietal'])
c('mcc-bold-no-effect-on-shift','Midcingulate activity at the decision did not change the shift under ambiguity, though the parietal and midcingulate models did not differ in fit.','Results, Predicting behavior',
"No significant effects were found for the MCC ROI (MCC-Ambiguity interaction: beta = 0.15, s.e. = 0.11, t = 1.2, p = 0.19, d.f. = 1436)",
[s('mixed logit model','beta = 0.15, s.e. = 0.11, t = 1.2, d.f. = 1436',.19,about='MCC by ambiguity interaction'),s('model comparison with and without the interaction','Chi-squared = 1.6',.1947),s('comparison of the parietal and MCC models','Chi-squared = 1.9',.16)],None,
ROI+'''The ROI is the MCC cluster of uPE-P_all[A]. A claim of absence: reproduced when the interaction has p >= 0.05, not reproduced otherwise. The comparison of the
parietal and MCC models is not described (they are not nested) and is reported as the difference in deviance only.''',depends_on=['fig3b-prediction-error-mcc'])

# ---------- TMS behaviour
c('fig4b-shift-under-both-stimulations','Under vertex and under parietal TMS, participants chose the highest probability less often with ambiguity than without.','Results, Parietal inhibition increased the assignment of ambiguous probability, paragraph 2; Figure 4B',
"both vertex and parietal TMS stimulation showed significant decision shifts between the no-ambiguity and ambiguity conditions (rate differences Vertex TMS = −0.11, confidence interval = [−0.19–0.02]; Wilcoxon test p = 0.02; Parietal TMS = −0.2, confidence interval = [−0.25–0.14]; p = 4e-5)",
[s('Wilcoxon test','difference = -0.11',.02,about='vertex TMS',ci=(-.19,-.02)),s('Wilcoxon test','difference = -0.2',4e-5,about='parietal TMS',ci=(-.25,-.14))],
[e('rate difference, ambiguity minus no ambiguity, vertex TMS',-.11,.085),e('rate difference, ambiguity minus no ambiguity, parietal TMS',-.2,.055)],
T20+HP+HPR+'''Rate difference per participant, ambiguity minus no ambiguity, under each stimulation; Wilcoxon signed-rank test against zero. Reproduced when both are
negative with p < 0.05 and within tolerance under one reading; partially reproduced when both tests hold outside tolerance or one holds.''')
c('fig4b-parietal-tms-larger-shift','The shift was larger under parietal than under vertex TMS.','Results, Parietal inhibition increased the assignment of ambiguous probability, paragraph 2; Figure 4B',
"with parietal TMS stimulation having a greater effect (mean difference = 0.09, confidence interval = [0.02 0.15], Wilcoxon test, p = 0.01)",
[s('Wilcoxon test','mean difference = 0.09',.01,ci=(.02,.15),n='24 participants')],[e('difference between the parietal and vertex shifts',.09,.065)],
T20+HP+HPR+'''Paired Wilcoxon signed-rank test of the participants' shifts under the two stimulations. Reproduced when the parietal shift is larger with p < 0.05 and
the mean difference is within tolerance under one reading; partially reproduced when outside tolerance.''',depends_on=['fig4b-shift-under-both-stimulations'])
c('parietal-tms-ambiguity-degree','Parietal TMS strengthened the relation between the degree of ambiguity and the shift.','Results, Parietal inhibition increased the assignment of ambiguous probability, paragraph 2',
"Parietal stimulation also increased the correlation between ambiguity degree and decision shift (linear mixed model, ambiguity degree and TMS interaction, beta = −0.7, s.e. = 0.3, z-value = −2.2, p = 0.02, d.f. = 2,737)",
[s('linear mixed model, ambiguity degree by TMS','beta = -0.7, s.e. = 0.3, z = -2.2, d.f. = 2,737',.02)],[e('ambiguity degree by TMS coefficient',-.7,.59)],
T20+HP+BT+'''Model: choice of the highest probability ~ Pa * TMS (parietal 1, vertex 0). It is called linear but has z values, so it is read as the logit link model of the fMRI
sample. '''+LG+'''Reproduced when the interaction is negative with p < 0.05 and within tolerance; partially reproduced when outside tolerance. '''+ALLR)
c('ips-ppc-tms-no-difference-behavior','IPS and PPC stimulation did not differ in their effect on behaviour.','Results, Parietal inhibition increased the assignment of ambiguous probability, paragraph 2',
"There was no evidence of a difference between IPS and PPC stimulation (linear mixed model, PPC-IPS difference, beta = 0.6, s.e. = 0.43, z-value = 1.4, p = 0.14, d.f. = 2,722)",
[s('linear mixed model, PPC minus IPS','beta = 0.6, s.e. = 0.43, z = 1.4, d.f. = 2,722',.14)],None,
T20+HP+BT+'''The logit mixed model of parietal-tms-ambiguity-degree with separate IPS and PPC terms. The term tested is not named; it is read as the difference of the two
interactions with (a) the degree of ambiguity, as in the preceding sentence, with (b) the ambiguity dummy as a variant. '''+LG+'''A claim of absence: reproduced when the
difference has p >= 0.05, not reproduced otherwise. ''')
c('ips-and-ppc-tms-each-modulate','Stimulation of the IPS and of the PPC each strengthened the effect of ambiguity, and of its degree, on choices.','Results, Parietal inhibition increased the assignment of ambiguous probability, paragraph 2',
"the separated analysis for both TMS stimulation showed that both significantly modulated behavior",
[s('linear mixed model','beta = -0.32, s.e. = 0.15, z = -2.0, d.f. = 2,737',.03,about='ambiguity by IPS'),s('linear mixed model','beta = -0.39, s.e. = 0.15, z = -2.6, d.f. = 2,737',.009,about='ambiguity by PPC'),
 s('linear mixed model','beta = -0.51, s.e. = 0.24, z = -2.1, d.f. = 2,737',.03,about='ambiguity degree by IPS'),s('linear mixed model','beta = -0.59, s.e. = 0.23, z = -2.4, d.f. = 2,737',.01,about='ambiguity degree by PPC')],
[e('ambiguity by IPS',-.32,.294),e('ambiguity by PPC',-.39,.294),e('ambiguity degree by IPS',-.51,.47),e('ambiguity degree by PPC',-.59,.45)],
T20+HP+BT+'''Two logit mixed models, one with the ambiguity dummy and one with Pa, each interacting with IPS and PPC dummies (vertex the reference). '''+LG+'''Reproduced when
all four interactions are negative with p < 0.05 and within tolerance; partially reproduced when two or three are, or when all hold outside tolerance. '''+ALLR)
TL='''Logit mixed model of the left choice as in logit-probability-and-reward-weights (Eq 19: P, Rw, Pa, P:Pa and Rw:Pa), with each term also interacting with the TMS dummy. The printed size
depends on the coding of ambiguity, left open here: (a) the hidden proportion Pa, as in the fMRI code; (b) the ambiguity dummy, as "ambiguity condition" in the sentence suggests. '''
BL='''Bayesian version: Modelo_logic_bayesiano.txt with the TMS terms of S3 Table. '''
c('parietal-tms-lowers-probability-weight','Parietal TMS made ambiguity lower the weight of probability even more.','Results, Parietal inhibition increased the assignment of ambiguous probability, paragraph 3; S3 Table, Logit',
"The interaction between probability, ambiguity, and TMS was significant (beta = −4.86, s.e. = 2.3, z-value = −2.1, p = 0.03, d.f. = 2,788)",
[s('logit mixed model','beta = -4.86, s.e. = 2.3, z = -2.1, d.f. = 2,788',.03),s('logit hierarchical Bayesian estimation','mean = -3.3',.027,ci=(-7.4,-.1))],
[e('probability by ambiguity by TMS coefficient, mixed model',-4.86,4.5),e('probability by ambiguity by TMS, posterior mean',-3.3,3.65)],
T20+TL+LG+BL+MCMC+'''Reproduced when both coefficients are negative with p < 0.05 and within tolerance; partially reproduced when one is. The Bayesian tail is printed one-sided in S3 Table
or two-sided, which the paper does not say for this sample; both are reported. '''+ALLR)
c('parietal-tms-spares-reward-weight','Parietal TMS did not change the effect of ambiguity on the weight of reward.','Results, Parietal inhibition increased the assignment of ambiguous probability, paragraph 3; S3 Table, Logit',
"the interaction between reward, ambiguity, and TMS was not significant (beta = −0.2, s.e. = 2.2, z-value = 0.08, p = 0.9)",
[s('logit mixed model','beta = -0.2, s.e. = 2.2, z = 0.08',.9),s('logit hierarchical Bayesian estimation','mean = 0.3',.4,ci=(-3.1,4.2))],None,
T20+TL+LG+BL+MCMC+'''A claim of absence: reproduced when the reward by ambiguity by TMS term has p >= 0.05 in both models, not reproduced when it is below in both.''')
c('parietal-tms-no-change-in-earnings','Parietal TMS changed neither the reward obtained nor the rate of winning.','Results, Parietal inhibition increased the assignment of ambiguous probability, paragraph 3',
"no significant alterations in reward levels or the accumulation of positive feedback (mixed model, Reward: TMS regressor beta = −0.12, s.e. = 0.2, z-value = −0.5, p = 0.6; TMS-ambiguity interaction beta = 0.15, s.e. = 0.2, z-value = 0.5, p = 0.6; Positive feedback (win): TMS regressor beta = 0.03",
[s('mixed model','beta = -0.12, s.e. = 0.2, z = -0.5',.6,about='reward, TMS'),s('mixed model','beta = 0.15, s.e. = 0.2, z = 0.5',.6,about='reward, TMS by ambiguity'),
 s('mixed model','beta = 0.03, s.e. = 0.1, z = 0.2',.8,about='win, TMS'),s('mixed model','beta = 0.003, s.e. = 0.1, z = -0.01',.9,about='win, TMS by ambiguity')],None,
T20+'''The sentence does not say whether this analysis uses those trials or all; the main reading is the last 20, as for the behavioural effects it follows up, with all trials as a variant.
Outcome ~ TMS * ambiguity dummy (terms in the response to reviewer 1, A.1.3), with a random factor for participant, for win (logit link) and for the reward obtained. The response
prints z values for the reward model, so a logit link is read there too, on rewards scaled 0 to 1. A claim of absence: reproduced when none of the four TMS terms has p < 0.05, not
reproduced when one has.''')
TC='''The tau_i model with a TMS term (parietal 1, vertex 0) added to each group and participant parameter (S3 Table). '''
c('fig4c-parietal-tms-raises-tau-i','Parietal TMS raised tau_i, the share of hidden probability taken into the decision.','Results, Cognitive computational modeling for TMS stimulation; Figure 4C; S3 Table, tau_i',
"TMS stimulation increased the τ i parameter (posterior distribution of interaction τ i and TMS, mean = 0.66, HDI = [0.07 0.88], p MCMC = 0.008",
[s('posterior distribution against 0','mean = 0.66',.008,ci=(.07,.88))],[e('TMS effect on tau_i, posterior mean',.66,.405)],
T20+TC+COG+MCMC+'''The Results print a mean of 0.66 and S3 Table 0.497 for the same interval; both are within the tolerance, which is the half-width of the interval. Reproduced when the effect is
positive with p_MCMC < 0.05 and within tolerance; partially reproduced when outside tolerance.''')
c('tms-tau-i-model-fits-best','In the TMS sample too, the tau_i model performed better than the other models.','Results, Cognitive computational modeling for TMS stimulation',
"Our results showed that the τ i model performed better than the other models",None,None,
T20+TC+COG+MCMC+'''The measure is not named here; it is read as DIC and LOOIC, as for the fMRI sample. By S3 Table and the code's DIC formula, the DIC of tau_i (3062) is below that of the logit
model (3129) and above those of tau_i + tau_b (about 3083 if the two last rows of its table are read as swapped) only in part, and tau_i + Wr has 3028, so the table does not show
tau_i as the best of all. Reproduced when tau_i is lower than the null, logit, tau_i + tau_b and tau_i + Wr models on both criteria; partially reproduced when it is lower than
the null, logit and tau_i + tau_b models on at least one.''')
c('tms-spares-other-parameters','Parietal TMS changed no other model parameter: not the side bias of the choice rule, tau_b, alpha or Wr.','Results, Cognitive computational modeling for TMS stimulation; S3 Table',
"none of the other model parameters were affected by TMS stimulation",
[s('posterior distribution against 0','mean = -0.04',.6,about='beta_0 by TMS',ci=(-.2,.1)),s('posterior distribution against 0','mean = 0.17',.17,about='tau_b by TMS',ci=(-.03,.12)),
 s('posterior distribution against 0','mean = 1.6',.5,about='alpha by TMS',ci=(-3.8,8.4)),s('posterior distribution against 0','mean = -0.1',.6,about='Wr by TMS',ci=(-.5,.2))],None,
T20+TC+COG+MCMC+'''beta_0, beta_1, alpha and gamma from the tau_i model, tau_b from tau_i + tau_b and Wr from tau_i + Wr. A claim of absence: reproduced when p_MCMC >= 0.05 for the TMS term of all six;
partially reproduced when it holds for the four the Results print (beta_0, tau_b, alpha, Wr) and not for beta_1 or gamma; not reproduced otherwise. S3 Table gives beta_1 by TMS
p_MCMC = 0.054 in the tau_i model and 0.037 in the Wr model. The printed tau_b mean of 0.17 lies outside its own interval; S3 Table has 0.071.''',depends_on=['fig4c-parietal-tms-raises-tau-i'])
c('ips-and-ppc-tms-each-raise-tau-i','PPC stimulation and IPS stimulation each raised tau_i.','Results, Cognitive computational modeling for TMS stimulation',
"Both stimulations independently led to an increase in the τ i parameter, with no statistically significant difference observed between them (posterior distribution of interaction between τ i and TMSppc, mean = 0.62, HDI = [0.06 1.27], p MCMC = 0.012; τ i and TMSips interaction, mean = 0.33, HDI = [0.01 0.72], p MCMC = 0.045",
[s('posterior distribution against 0','mean = 0.62',.012,about='PPC',ci=(.06,1.27)),s('posterior distribution against 0','mean = 0.33',.045,about='IPS',ci=(.01,.72))],
[e('PPC TMS effect on tau_i',.62,.605),e('IPS TMS effect on tau_i',.33,.355)],
T20+'''One tau_i model with separate PPC and IPS terms on tau_i against the vertex (response to reviewer 2, A.2.1). '''+COG+MCMC+'''Reproduced when both are positive with p_MCMC < 0.05 and
within tolerance; partially reproduced when one is.''')
c('ips-ppc-tms-no-difference-tau-i','The effects of PPC and IPS stimulation on tau_i did not differ.','Results, Cognitive computational modeling for TMS stimulation',
"Difference TMSppc—TMSips mean = 0.28, HDI = [−0.29 0.97], p MCMC = 0.35",[s('posterior distribution against 0','mean = 0.28',.35,ci=(-.29,.97))],None,
'''The model of ips-and-ppc-tms-each-raise-tau-i; posterior of the PPC term minus the IPS term. '''+MCMC+'''A claim of absence: reproduced when p_MCMC >= 0.05, not reproduced
otherwise.''',depends_on=['ips-and-ppc-tms-each-raise-tau-i'])
c('tms-spares-feedback-influence','Parietal TMS did not change how the previous prediction error or the previous win affected tau_i.','Results, Cognitive computational modeling for TMS stimulation',
"no specific modulation due to TMS stimulation in these parameters (TMS:ppe:τ i mean = −0.3, HDI = [−3.2 1.6], p MCMC = 0.5; TMS:valency:τ i mean = 0.9, HDI = [−1.6 10.9], p MCMC = 0.8)",
[s('posterior distribution against 0','mean = -0.3',.5,about='TMS by ppe on tau_i',ci=(-3.2,1.6)),s('posterior distribution against 0','mean = 0.9',.8,about='TMS by valency on tau_i',ci=(-1.6,10.9))],None,
T20+PPE+'''TMS terms are added to both parameters. '''+COG+MCMC+'''A claim of absence: reproduced when p_MCMC >= 0.05 for both, partially reproduced for one.''')

# ---------- EEG
P='''EEG prepared as in Methods, EEG preprocessing and TMS artifact removal: TMS components removed by ICA, the signal from -10 to 30 ms around each pulse
interpolated, 1000 Hz, 0.1 to 45 Hz, blinks removed by ICA, trials over 150 uV or with deviant spectra and those rejected by eye left out, average reference. The
inspection by eye cannot be repeated; the automatic rules stand in for it, as an assumption. Morlet wavelets of 5 cycles, 1 to 40 Hz in 1 Hz steps, every 10 ms, in dB
against the fixation phase at the beginning of the experiment. '''
G='''Per participant, a linear model over trials of the power with win, Rw, uPE-P_all(tau_i = 0), uPE-P_all(tau_i = 1), uPE-Rw, an ambiguity dummy, TMS regressors and their
interactions with the preceding regressors (Methods). The vertex effect is the main term and the TMS effect the interaction. uPE-P_all(tau_i = 0) is orthogonalized to
uPE-P_all(tau_i = 1) (Results). The trials of this analysis are not stated; the readings are (a) all artifact-free trials, as the 229 of 240 kept suggest, and (b) the last
20 per run, as for the decision period. '''
K='''Wilcoxon signed-rank test across participants at each point, clusters at p < 0.05, cluster statistic the sum of the test statistics, 5,000 permutations of
the tested regressor within participants (Methods, Cluster-based permutation test). '''
FE='''Mean over Fz, CFz, Cz, F1, FC1, C1, F2, FC2 and C2 (Methods; CFz is read as FCz, the acquisition reference, recovered by the average reference), from -0.25 to 0.8 s around
feedback. '''
SRC='''Sources as in Methods, EEG source estimation: LORETA minimum norm in Brainstorm, unconstrained, individual cortex of about 8,000 vertices, five-layer FEM (DUNEuro), first
principal component per vertex, wavelets in source space, Wilcoxon test over participants, FDR q < 0.05. '''
c('fig5a-delta-prediction-error','After feedback, under vertex TMS, frontal delta power rose with the prediction error computed as if uncertainty were ignored (tau_i = 0).','Results, Parietal inhibition interrupts the prediction error signal related to ambiguous probability, paragraph 2; Figure 5A',
"the delta activity reflected a distinct activity related to the ambiguity decision process, associated with decisions made underestimating uncertainty (cluster [1.5 4] Hz, [0.2 0.75] seconds post feedback, as determined by a cluster-based permutation test in frontal electrodes, cluster threshold detection (CTD) p < 0.05, corrected p = 0.008)",
[s('cluster-based permutation test',p=.008,corr='cluster-based permutation',n='24 participants')],None,
P+G+FE+K+'''The sign is positive in Figure 5A. Reproduced when a positive cluster with corrected p < 0.05 overlaps 1.5 to 4 Hz and 0.2 to 0.75 s after feedback. Figure 5A prints corrected p = 0.1 for the
tau_i = 1 regressor in the same analysis; it is reported beside it. '''+ALLR)
c('fig5a-parietal-tms-disrupts-delta','Parietal TMS weakened this delta prediction error signal.','Results, Parietal inhibition interrupts the prediction error signal related to ambiguous probability, paragraph 2; Figure 5A',
"parietal TMS stimulation disrupted this signal, resulting in a negative effect in the delta range (cluster [1.8 4] Hz, [0.3 0.78] seconds post-feedback, cluster-based permutation test in frontal electrodes, CTD p < 0.05, corrected p = 0.03)",
[s('cluster-based permutation test',p=.03,corr='cluster-based permutation',n='24 participants')],None,
P+G+FE+K+'''The joint parietal effect can be taken as (c) one dummy for both parietal sites or (d) the mean of the IPS and PPC interactions, as the Methods list a regressor for each
site. Reproduced when a negative cluster for TMS by uPE-P_all(tau_i = 0) with corrected p < 0.05 overlaps 1.8 to 4 Hz and 0.3 to 0.78 s. '''+ALLR,depends_on=['fig5a-delta-prediction-error'])
c('fig5b-delta-source-mcc','The delta prediction error signal and its reduction by parietal TMS had sources in the midcingulate cortex, near the fMRI cluster.','Results, Parietal inhibition interrupts the prediction error signal related to ambiguous probability, paragraph 2; Figure 5B',
"Source analysis revealed that the modulation caused by parietal TMS stimulation involved a similar area as found in the fMRI experiment in the MCC",None,None,
P+G+SRC+'''Window 2.3 to 3.6 Hz and 0.45 to 0.65 s (Figure 5B). Reproduced when the vertex effect is positive and the TMS effect negative in significant sources that overlap the fMRI
cluster for uPE-P_all[A] in the MCC; partially reproduced for one of the two. The S2 Table cluster (peak -8, 18, 44) is used if the fMRI claim fails. '''+ALLR,depends_on=['fig5a-parietal-tms-disrupts-delta','fig3b-prediction-error-mcc'])
c('fig5c-ips-and-ppc-tms-delta','IPS and PPC stimulation each reduced midcingulate delta activity, to different degrees, and differed from each other near the PPC site.','Results, Parietal inhibition interrupts the prediction error signal related to ambiguous probability, paragraph 2; Figure 5C',
"The separate analysis of the IPS and PPC TMS stimulations revealed that both modulated the MCC delta activity to varying degrees ( Fig 5C ). When comparing these TMS stimulations, a modulation effect was observed near the PPC stimulation site",None,None,
P+G+SRC+'''Window of Figure 5C, 2.3 to 3.6 Hz and 0.45 to 0.65 s, with a term for each site and their difference. The threshold of the maps in Figure 5C is not stated; it is read as FDR q < 0.05, as in
Figure 5B, with uncorrected p < 0.05 as the other reading. Reproduced when both sites have significant negative sources in the MCC and their difference has significant sources in right
dorsal parietal cortex near (14, -64, 56); partially reproduced for the first part only. '''+ALLR,depends_on=['fig5b-delta-source-mcc'])
D='''Epochs are aligned to the button press and cover about -0.9 to 0.1 s (Figure 6A). Trials are the last 20 per run (Results). Per participant, a linear model of the power with P_all of the chosen option under
ambiguity and without it and "multiple regressors", which the Results call similar to the fMRI analysis; they are read as those of fMRI Model 1 (Pa, Rw, reaction time, ambiguity dummy) with TMS
terms and interactions. tau_i for P_all is (a) each participant's from the TMS sample, as in Model 1, or (b) 1 for all. The effect is P_all[A] minus P_all[nA]. '''
c('fig6a-theta-alpha-chosen-probability','Before the response, under vertex TMS, theta and alpha power over frontal and central electrodes followed the probability of the chosen option more under ambiguity than without it.','Results, Parietal inhibition interrupts the value signal related to ambiguous probability; Figure 6A',
"We identified 2 clusters within the theta and alpha frequency ranges, localized in frontal and central electrodes ( Fig 6A , cluster-based permutation test corrected p < 0.05)",
[s('cluster-based permutation test',p=.05,rel='<',corr='cluster-based permutation')],None,
P+D+K+'''Whole-scalp test over time, frequency and electrode, as the Results call it exploratory. Figure 6A shows positive clusters, one within about -0.9 to -0.4 s in theta and one within -0.3 to 0 s reaching
alpha. Reproduced when two positive clusters with corrected p < 0.05 include frontal or central electrodes, one in 4 to 8 Hz and one reaching 8 to 12 Hz, before the response; partially reproduced for
one. '''+ALLR)
c('fig6a-theta-source-fef','The theta effect had its source near the right frontal eye field, where fMRI activity followed the degree of ambiguity.','Results, Parietal inhibition interrupts the value signal related to ambiguous probability; Figure 6A',
"revealed its proximity to the frontal eye field (FEF), a region that had shown a correlation with the degree of ambiguity (P a ) in the fMRI analysis",None,None,
P+D+SRC+'''Window 4 to 8 Hz and -0.9 to -0.4 s. Reproduced when significant positive sources overlap the fMRI Pa cluster at the right FEF (S2 Table peak 28, -4, 52, used if the fMRI claim fails). '''+ALLR,depends_on=['fig6a-theta-alpha-chosen-probability','fig3a-ambiguity-degree-parietal'])
c('fig6b-parietal-tms-lowers-theta','Parietal TMS weakened this theta effect over frontocentral electrodes and in the frontal eye field.','Results, Parietal inhibition interrupts the value signal related to ambiguous probability; Figure 6B',
"Parietal TMS inhibition demonstrated a negative modulation of this activity in the frontocentral electrode and the FEF region in the source space",
[s('cluster-based permutation test',p=.05,rel='<',corr='cluster-based permutation')],None,
P+D+K+SRC+'''The p value is the legend's bound; the panel prints corrected p < .03. The source window is 4 to 8 Hz and -0.6 to -0.4 s (Figure 6B). Reproduced when the TMS by P_all[A > nA] term has a negative cluster
with corrected p < 0.05 in frontocentral electrodes that overlaps theta before the response, and significant negative sources overlap the right FEF cluster; partially reproduced for one. '''+ALLR,depends_on=['fig6a-theta-alpha-chosen-probability'])
c('fig6c-only-ips-tms-modulates-fef','Taken separately, only IPS stimulation significantly changed theta in the frontal eye field, and the two stimulations did not differ.','Results, Parietal inhibition interrupts the value signal related to ambiguous probability; Figure 6C',
"only IPS exhibited significant modulation in the FEF region, with no differences between the 2 stimulations",None,None,
P+D+SRC+'''A term for each site, in the window of Figure 6B (4 to 8 Hz, -0.6 to -0.4 s), at FDR q < 0.05 (Figure 6C marks the PPC map as uncorrected). Reproduced when IPS has significant negative sources overlapping the right FEF
cluster, PPC has none there, and the contrast of the two has none there; partially reproduced when the IPS part holds and one other fails. '''+ALLR,depends_on=['fig6b-parietal-tms-lowers-theta'])

class Dm(yaml.SafeDumper):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
import re
def fl(d,v):
    r=repr(v); r=f'{v:.20f}'.rstrip('0') if 'e' in r else r
    return d.represent_scalar('tag:yaml.org,2002:float',r)
Dm.add_representer(float,fl); Dm.ignore_aliases=lambda *a:True
order=['id','statement','source','quote','inferred','statistics','data','where','depends_on','expected','criterion']
C=[{k:x[k] for k in order if k in x} for x in C]
open('claims/valdebenito-oyarzo-2024.yaml','w').write(HEAD+yaml.dump(dict(schema_version=2,paper='doi:10.1371/journal.pbio.3002452',claims=C),Dumper=Dm,sort_keys=False,allow_unicode=True,width=96))
ids={x['id'] for x in C}
print(len(C),sum('statistics' in x for x in C),sum('criterion' in x for x in C),sum('expected' in x for x in C),[ (x['id'],y) for x in C for y in x.get('depends_on',[]) if y not in ids],len(ids))
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/valdebenito-oyarzo-2024.yaml paper/*.txt
python3 -c "
for d,s in(('tau_i',(2902.18,17.902)),('logit',(2830.358,24.445)),('taub',(2892.347,19.509)),('wr',(2814.659,20.656))):print(d,s[0]+s[1]**2/2)"
grep -niE "—|rather" claims/valdebenito-oyarzo-2024.yaml; head -c 300 claims/abadchi-2020.yaml; grep -m1 -A4 "^dataset" claims/a*.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os,re
p=os.environ['TMPDIR']+'/gen.py';t=open(p).read()
t=t.replace("class Dm(yaml.SafeDumper):\n    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)","class Dm(yaml.SafeDumper): pass")
t=t.replace('"Difference TMSppc—TMSips mean','"Difference TMSppc ... TMSips mean')
a=t.index("By S3 Table and the code's DIC formula, the DIC of tau_i");b=t.index("Reproduced when tau_i is lower than the null, logit, tau_i + tau_b and tau_i + Wr")
t=t[:a]+'''S3 Table's deviances give, by the code's DIC formula, logit 3129, tau_i + tau_b 3083
(its last two rows read as swapped), tau_i 3062 and tau_i + Wr 3028 (its second table headed tau_i + tau_b), so the table itself puts tau_i + Wr lowest; it has no null model. '''+t[b:]
open(p,'w').write(t)
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/valdebenito-oyarzo-2024.yaml paper/*.txt
echo "with dataset:" $(grep -l '^dataset:' claims/*.yaml | wc -l) "of" $(ls claims/*.yaml | wc -l)
grep -nE "—|[Rr]ather" claims/valdebenito-oyarzo-2024.yaml; sed -n 55,130p claims/valdebenito-oyarzo-2024.yaml; git status --short; wc -c claims/valdebenito-oyarzo-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/gen.py';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("f'{v:.20f}'.rstrip('0') if 'e' in r else r","format(__import__('decimal').Decimal(r),'f') if 'e' in r else r")
r("(a) covers the peak or local maximum S2","(e) covers the peak or local maximum S2")
r("or (b) overlaps the region in the Harvard","or (f) overlaps the region in the Harvard")
r("The readings are (a) random intercept and random slopes","The readings are (e) random intercept and random slopes")
r("(b) a random intercept by participant only","(f) a random intercept by participant only")
r("so the readings are (a) excluded and (b) kept","so the readings are (g) excluded and (h) kept")
open(p,'w').write(t)
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/valdebenito-oyarzo-2024.yaml paper/*.txt
grep -n " p: " claims/valdebenito-oyarzo-2024.yaml | awk '{print $3}' | tr '\n' ' '; grep -n -A45 "id: tms-tau-i-model-fits-best" claims/valdebenito-oyarzo-2024.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I've written `claims/valdebenito-oyarzo-2024.yaml` with 58 claims. It fits the schema and every quote checks word for word. The checker still exits with one flag. For `fig2b-ambiguity-degree` the paper prints "p = 5-e7", a typo that I recorded as 5e-7 and confirmed by reading. Nothing is committed.

## Text read
- **Paper:** the version of record (PMC10824459), with main text, Methods and legends.
- **Supplement:** S1 to S3 Tables and both peer-review response files. For S1 to S3 Figs I had only the legends.
- **Publisher's site:** I took Eqs 4, 6, 8 and 10 to 19 from the article's XML, because the stored text drops them. I viewed Figures 2, 5 and 6 there for signs and time windows.
- **Code:** the "Scripts for Behavior" component on OSF, dated April 2023. It covers only the fMRI sample's behaviour and predates the revision. I opened no data files.

## Counts

| | Claims |
|---|---|
| Total | 58 |
| With a quote | 58 |
| With statistics | 45 |
| With expected values | 23 |
| With a criterion | 58 |

Six claims, on the 20-person replication sample, are marked `data: elsewhere` (OSF).

## Details the paper leaves open
Each is named in the criteria with its readings.
- **Behaviour:**
  - whether trials with equal visible shares are kept or excluded
  - whether the decision shift is a rate difference or a model slope
- **Prediction-error and discount models:** neither equation is printed. The readings cover which `tau_i` and which preceding trial the prediction error uses, and whether the discount model keeps probability weighting.
- **Simulations:** the grid of `tau_i` values and what counts as recovery.
- **TMS behaviour:**
  - the random effects
  - how ambiguity is coded in the three-way interaction
- **fMRI:**
  - event durations
  - how the two probability regressors are orthogonalized
  - the definition of reward prediction error
  - the connectivity seed signal
  - how single-trial signals are extracted
  - how regions are identified
  - smoothing, filtering and group model, which fall back on FSL defaults as an assumption
- **EEG:**
  - which trials enter the feedback analysis
  - how the two parietal sites are pooled
  - the regressors for the decision period
  - the threshold of the Figure 5C maps
  - visual trial rejection, which cannot be repeated

## Missing or inconsistent in the paper
- There is no code for the TMS behaviour, fMRI, EEG, simulations, or the prediction-error and discount models.
- The connectivity list in S2 Table is identical to the "Win" list, so it gives no usable peaks.
- The TMS effect on `tau_i` is 0.66 in the Results but 0.497 in S3 Table, with the same interval. Other TMS values that show no effect also differ between the two.
- By the code's DIC formula, the `tau_i + Wr` model scores slightly better than the `tau_i` model the paper calls best. This holds in both samples.

## End of run

33 turns, 7 minutes, $2.62 at API prices, result: success.
