# hubner-2017 · claims · run 52095374890

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls -la paper claims tools; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
ls -la paper tools; wc paper/*.txt; grep -n '^#' docs/protocol.md; wc docs/protocol.md; ls claims | grep -i hub; ls attempts queue papers questions| grep -i hubner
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

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 375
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
[... 355 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0175856.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -rl "ZENODO:5831826\|zenodo.5831826" --include=* targets queue papers questions attempts entries 2>/dev/null | head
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
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/hubner-2017.yaml; grep -n -B3 -A25 "hubner-2017" papers/manifest.yaml | head -60; python3 - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
def w(o):
    if isinstance(o,dict):
        if '5831826' in json.dumps({k:v for k,v in o.items() if not isinstance(v,(dict,list))}): print(json.dumps(o,indent=1)[:5000]);return
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
curl -sSL -m 60 https://zenodo.org/api/records/5831826 | python3 -c "import json,sys;d=json.load(sys.stdin)['metadata'];print(d['title'],d['description'],d.get('related_identifiers'),d.get('version'))"
mkdir -p $TMPDIR/p; curl -sSL -m 60 -o $TMPDIR/p/a.pdf "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0175856&type=printable"; ls -la $TMPDIR/p; file $TMPDIR/p/*; which pdftotext pdftoppm
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/a.pdf",
 "pages": "4-18"
}
```

```
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
```

**Agent calls Bash**

```bash
python3 -c "import fitz" ; python3 -c "import pypdf"; which mutool gs qpdf; cd $TMPDIR/p && git clone --depth 1 https://github.com/bbci/bbci_public.git b 2>&1 | tail -1; cd b && git log -1 --format='%H %ad'; ls; ls */ | grep -i 'shrink\|RLDA\|rSq\|crossval\|sampleDiv\|roc\|LLP\|epo\|jumping'; grep -rli 'label proportion\|LLP' . | head
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fitz
ModuleNotFoundError: No module named 'fitz'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import pypdf
ModuleNotFoundError: No module named 'pypdf'
Cloning into 'b'...
2e6fe9481537dcfee702e74544191dcf737f02ce Wed Dec 18 12:00:31 2019 +0100
HACKING.markdown
LICENSE
README.markdown
acquisition
classification
demos
doc
external
fileio
markers
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/p; for i in 1 2 3 4 5 6 7; do curl -sSL -m 60 -o g$i.png "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0175856.g00$i"; done; file g*.png; ls -la g*.png
curl -sSL -m 60 -o art.xml "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0175856&type=manuscript"; python3 -c "
import re
s=open('art.xml').read(); print(len(s))
print(re.findall(r'<supplementary-material.*?</supplementary-material>',s,re.S)[:3])
for m in re.findall(r'<disp-formula.*?</disp-formula>',s,re.S): print(m[:300])
print(re.findall(r'xlink:href=\"(http[^\"]*)\"',s))"
cd b; for f in processing/proc_rSquareSigned.m processing/proc_rValues.m processing/proc_baseline.m processing/proc_jumpingMeans.m classification/train_RLDAshrink.m validation/loss_rocArea.m; do echo "== $f"; cat $f; done; ls classification validation demos misc; grep -rl "sample_chronKFold\|chron" . --include=*.m
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g2.png"
}
```

Result: no output.

## Prompt

[Image: original 4000x1157, displayed at 2000x579. Multiply coordinates by 2.00 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g6.png"
}
```

Result: no output.

**Message**

[Image: original 3000x1382, displayed at 2000x921. Multiply coordinates by 1.50 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g3.png"
}
```

Result: no output.

**Message**

[Image: original 3000x1250, displayed at 2000x833. Multiply coordinates by 1.50 to map to original image.]

Result: no output.

**Message**

[Image: original 3000x3011, displayed at 1925x1932. Multiply coordinates by 1.56 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g5.png"
}
```

Result: no output.

**Message**

[Image: original 3000x1996, displayed at 2000x1331. Multiply coordinates by 1.50 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR/p; python3 -c "
import re
s=open('art.xml').read()
for m in re.findall(r'<disp-formula id=\"[^\"]*(e\d+)\".*?(<mml:math.*?)</mml:math>',s,re.S): print(m[0], re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',m[1])))
print(re.findall(r'xlink:href=\"(http[^\"]*)\"',s))
i=s.find('id=\"pone.0175856.ref007'); print(s[i:i+900]); i=s.find('ref022\"><'); print(s[i:i+900])"
sed -n '/== processing/,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/727bb519-05cd-4a34-8055-1ed0e2360012/tool-results/b631nv7kk.txt | head -c 30000
```

```
e001  ∑ i = 1 N ( w T x i - y i ) 2 = ∑ i = 1 N ( w T x i ) 2 + 1 - 2 w T ∑ i + x i + - ∑ i - x i - 
e003  2 w T ∑ i + x i + - ∑ i - x i - = 2 w T ( N + μ + - N - μ - ) 
e004  μ 1 ⋮ μ G = Π μ + μ - , Π : = π + 1 π - 1 ⋮ ⋮ π + G π - G 
e007  μ + μ - = Π - 1 μ 1 ⋮ μ G . 
e012  μ ^ j : = x 1 j + … + x N j N ∼ N ( μ j , σ 2 N ) 
e014  Π - 1 : = ν + 1 … ν + G ν - 2 … ν - G . 
e016  Var ( μ ^ + j ) = Var ∑ k = 1 G ν + k μ ^ k j = ∑ k = 1 G ( ν + k ) 2 Var ( μ ^ k j ) 
e017  Var ( μ ^ k j ) = σ 2 N G , k = 1 … G 
e020  NAF ≔ G · ∑ c ∈ { + , - } ∑ k = 1 G ( ν c k ) 2 
e021  μ 1 = 1 3 8 μ + + 5 8 μ - μ 2 = 2 18 μ + + 16 18 μ - 
e022  μ + = - 3 . 37 μ 1 - 2 . 37 μ 2 μ - = - 0 . 42 μ 1 + 1 . 42 μ 2 
e023  w = Σ - 1 μ + - μ - 
['http://creativecommons.org/licenses/by/4.0/', 'http://creativecommons.org/licenses/by/4.0/', 'http://doi.org/10.5281/zenodo.192684', 'http://doi.org/10.5281/zenodo.192684', 'http://dx.doi.org/10.1016/0013-4694(88)90149-6', 'http://dx.doi.org/10.1371/journal.pone.0009813', 'http://dx.doi.org/10.1111/j.1469-8986.2008.00783.x', 'http://dx.doi.org/10.3389/fnhum.2014.01039', 'http://dx.doi.org/10.3389/fnins.2010.00019', 'http://dx.doi.org/10.3389/fnins.2010.00198', 'http://dx.doi.org/10.1155/2007/71863', 'http://dx.doi.org/10.1016/j.neunet.2009.07.003', 'http://dx.doi.org/10.1109/TCIAIG.2012.2237517', 'http://dx.doi.org/10.3389/fnins.2016.00530', 'http://dx.doi.org/10.3389/fnins.2010.00182', 'http://dx.doi.org/10.3389/fneng.2012.00014', 'http://dx.doi.org/10.1016/j.neulet.2009.06.045', 'http://dx.doi.org/10.1016/j.clinph.2005.06.027', 'http://dx.doi.org/10.1016/S1388-2457(02)00057-3', 'http://dx.doi.org/10.1088/1741-2560/3/1/R02', 'http://dx.doi.org/10.1371/journal.pone.0033758', 'http://dx.doi.org/10.1371/journal.pone.0102504', 'http://dx.doi.org/10.1088/1741-2560/11/3/035005', 'http://dx.doi.org/10.1109/TBME.2010.2093133', 'http://dx.doi.org/10.1371/journal.pone.0002967', 'http://dx.doi.org/10.1109/JPROC.2015.2413993', 'http://dx.doi.org/10.1016/j.neunet.2
[... 741 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/p/b; sed -n '1,60p' classification/utils/clsutil_shrinkage.m; sed -n '60,200p' classification/utils/clsutil_shrinkage.m | head -90; cat validation/sample_chronKFold.m; sed -n '1,60p' validation/crossvalidation.m; grep -rn -i "cheby2\|cheb2" --include=*.m . | head -20; grep -n -i "band\|filt" online/calibration/bbci_calibrate_ERPSpeller.m | head -20
cd ..; curl -sSL -m 60 -o em.xml "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0033758&type=manuscript"; python3 - <<'E'
import re
s=open('em.xml').read()
t=re.sub(r'<[^>]+>','',re.sub(r'</p>|</title>','\n',s))
i=t.find('Methods'); 
for k in ['initiali','EM iteration','iterations','likelihood','classifiers in parallel','alpha','hyperparam','random']:
    for m in list(re.finditer(k,t))[:12]: print(k,'>>',re.sub(r'\s+',' ',t[max(0,m.start()-200):m.end()+250]));print()
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/g4.png"
}
```

Result: the fetched text is not kept.

Result: no output.

**Message**

[Image: original 3000x1264, displayed at 2000x843. Multiply coordinates by 1.50 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR/p; curl -sSL -m 60 -o e22.png "https://journals.plos.org/plosone/article/file?type=thumbnail&id=10.1371/journal.pone.0175856.e022"; file e22.png; curl -sSL -m 60 https://zenodo.org/api/records/192684 | python3 -c "import json,sys;d=json.load(sys.stdin)['metadata'];print(d['title'],d['description'])"; curl -sS -m 60 "https://api.github.com/search/repositories?q=learning+from+label+proportions+ERP" | head -c 1500; cat docs/archives.md | grep -n -i -A8 'zenodo' | head -40; head -40 claims/hubscher-2026.yaml
```

Result: the fetched text is not kept.

**Agent**

The figures supply what the text lacks, including the four matrices and their NAFs. Next I'll count the yellow and blue squares in Figure 6 to settle readings, and check Table 1's means.

**Agent calls Bash**

```bash
cd $TMPDIR/p; python3 -c "import PIL, numpy; print('ok')" || pip install --quiet --target $TMPDIR/lib pillow numpy 2>&1 | tail -1
cat > $TMPDIR/count.py <<'E'
import sys,os
sys.path.append(os.environ['TMPDIR']+'/lib')
from PIL import Image
import numpy as np
im=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(int)
R,G,B=im[...,0],im[...,1],im[...,2]
blue=(B>200)&(R<80)&(G<80); yel=(R>200)&(G>200)&(B<90)
m=blue|yel
W=im.shape[1]
for name,lo,hi in (('online',0,W//2),('posthoc',W//2,W)):
    s=m[:,lo:hi]; rows=np.where(s.sum(1)>800)[0]; 
    cols=np.where(s.sum(0)>400)[0]
    y0,y1,x0,x1=rows[0],rows[-1]+1,cols[0]+lo,cols[-1]+1+lo
    print(name,y0,y1,x0,x1)
    E=np.zeros((39,63),int)
    for r in range(39):
        for c in range(63):
            y=int(y0+(r+.5)*(y1-y0)/39); x=int(x0+(c+.5)*(x1-x0)/63)
            E[r,c]=yel[y-4:y+5,x-4:x+5].sum()>blue[y-4:y+5,x-4:x+5].sum()
    print('acc',100-100*E.mean(),'errors',E.sum()); print('per subj errors',E.reshape(13,189).sum(1), 'acc', np.round(100-100*E.reshape(13,189).mean(1),1))
    print('per sentence',E.sum(1).reshape(13,3).tolist())
    for k in (6,7,8): print('after',k,round(100-100*E[:,k:].mean(),2))
    if name=='online': O=E
    else: print('resolved',(O&(1-E)).sum(),'of',O.sum(),'new',(E&(1-O)).sum())
E
python3 $TMPDIR/count.py g6.png
python3 -c "
a=[-9.76,-11.11,-5.63,-9.48,-7.59,-12.17,-7.79,-3.57,-13.25,-12.01,-2.93,-4.35,-4.10];b=[150,150,170,160,160,170,150,180,140,140,180,150,160];c=[2.72,1.48,1.94,-.25,1.15,.65,1.13,3.87,.11,3.67,1.31,3.49,3.57];d=[340,400,500,500,410,470,450,360,380,380,300,370,370];e=[98.85,98.73,98.06,99.82,97.05,97.12,99.92,91.69,99.56,99.72,89.18,98.89,98.45]
print([round(sum(x)/13,3) for x in (a,b,c,d,e)])"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/e22.png"
}
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import PIL, numpy; print('ok')
    ^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'PIL'
online 98 890 203 1463
acc 84.41188441188442 errors 383
per subj errors [ 25  10  31  10  25   9  17  51  12  13 133  19  28] acc [86.8 94.7 83.6 94.7 86.8 95.2 91.  73.  93.7 93.1 29.6 89.9 85.2]
per sentence [[14, 5, 6], [4, 3, 3], [8, 10, 13], [5, 3, 2], [7, 12, 6], [3, 3, 3], [6, 4, 7], [18, 16, 17], [2, 4, 6], [5, 5, 3], [43, 47, 43], [7, 8, 4], [10, 10, 8]]
after 6 89.92
after 7 90.16
after 8 90.44
posthoc 99 890 1718 2978
acc 94.993894993895 errors 123
per subj errors [ 0  1  7  0  1  1  0 19  0  0 94  0  0] acc [100.   99.5  96.3 100.   99.5  99.5 100.   89.9 100.  100.   50.3 100.
 100. ]
per sentence [[0, 0, 0], [0, 1, 0], [3, 2, 2], [0, 0, 0], [0, 1, 0], [0, 0, 1], [0, 0, 0], [8, 4, 7], [0, 0, 0], [0, 0, 0], [31, 38, 25], [0, 0, 0], [0, 0, 0]]
after 6 94.96
after 7 95.01
after 8 94.97
[... 3 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/hubner-2017.yaml <<'E'
# Claims for Hübner, Verhoeven, Schmid, Müller, Tangermann & Kindermans (2017), PLoS ONE 12(4)
# e0175856, on Zenodo 5831826 ("Raw EEG Data for: Learning from Label Proportions in
# Brain-Computer Interfaces", version 1.0.0).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the version of record as served by Europe PMC (PMC5391120, open access JATS), full
# text with Methods, Results, legends, Table 1 and Discussion
# (paper/10.1371-journal.pone.0175856.txt). The article has no supplement. The stored text drops
# the equations and the figures (among them the mixing matrices and noise amplification factors
# printed inside Figure 2), and no PDF was supplied, so the equations and Figures 2 to 7 were read
# from the publisher's open access copy of the same article (journals.plos.org, 2026-12-27).
# Values said below to be "read from the figure" are readings by eye, except for Figure 6, whose
# coloured squares were counted from the image by a script.
#
# Data: the paper cites Zenodo 10.5281/zenodo.192684, which its description says holds the
# preprocessed, epoched data of the online study (N = 13), the auditory and visual offline data
# used for the simulations (N = 5), and sequence.mat, "Sequence data necessary for applying LLP to
# the online study". By its description Zenodo 5831826 holds only the raw EEG of the online study
# (BrainVision files, one per group of 7 characters). Only the titles and descriptions of the two
# records were read, no data and no data files.
#
# Code: the paper links no analysis code. The Methods name the BBCI Toolbox [7]. Its public
# repository was read (github.com/bbci/bbci_public, commit
# 2e6fe9481537dcfee702e74544191dcf737f02ce, 2019-12-18). It holds general functions
# (proc_baseline, proc_jumpingMeans, proc_rSquareSigned, clsutil_shrinkage, train_RLDAshrink,
# sample_chronKFold, crossvalidation, loss_rocArea) and nothing on label proportions, so it
# settles general choices only. It is later than the paper's own copy, which is not public.
# For the EM decoder the Methods point to Kindermans et al. 2012 [22]
# (doi:10.1371/journal.pone.0033758), whose Methods were read.
#
# DATA THE PAPER USED
#  - Online study. 13 subjects (S1 to S13; 5 female, mean age 26, SD 1.5; only S2 had EEG
#    experience), one session each. Copy-spelling with a 6 x 7 visual ERP speller of 32 symbols
#    and 10 "#" visual blanks. The sentence "Franzy jagt im komplett verwahrlosten Taxi quer
#    durch Freiburg" (63 characters) spelled three times, classifier reset before each.
#    A trial is one character: 68 highlighting events, 4 sequences of length 8 with 3 targets
#    (sequence 1, 32 events) and 2 sequences of length 18 with 2 targets (sequence 2, 36 events),
#    interleaved, 16 targets and 52 non-targets. SOA 250 ms, stimulus 100 ms. 12852 epochs per
#    subject. 31 EEG electrodes at 1 kHz, nose reference, ground FCz; EOG, pulse and breathing
#    recorded and not analysed. Onsets from an optical sensor.
#  - Simulations. 5 volunteers, each with a visual attention task (6 choices) and an auditory
#    spatial task like AMUSE, SOA 250 ms, 4860 epochs per paradigm, 64 channels.
#
# DEFINITIONS SHARED BY THE CRITERIA (source in brackets; OPEN marks what no source fixes)
#  PREPROCESSING [Methods, Preprocessing]. Third order Chebyshev Type II band-pass 0.5 to 8 Hz,
#    downsampled to 100 Hz, epochs -200 to 700 ms from stimulus onset, baseline -200 to 0 ms
#    subtracted per epoch and channel. No artefact removal [Results, Basic neurophysiology,
#    paragraph 2]. OPEN: the stop-band attenuation and the direction of the filter. Readings:
#    (i) 20 dB, forward only, as the toolbox's ERP speller script filters
#    (online/calibration/bbci_calibrate_ERPSpeller.m, cheby2 with 20 dB); (ii) 50 dB, forward
#    only (the toolbox's file_readBV.m example); (iii) 20 dB, forward and backward. Reading (i) is
#    the best supported, since the Methods say the same filter served the online experiment, which
#    can only filter forward. The downsampling method (averaging or picking samples) cannot matter
#    after an 8 Hz low-pass; picking every tenth sample is a standard choice.
#  FEATURES [Methods, Preprocessing]. Fp1 and Fp2 dropped, 29 channels; mean amplitude in [50 120],
#    [121 200], [201 280], [281 380], [381 530] and [531 700] ms, both ends included as in
#    proc_jumpingMeans.m; 174 features per epoch.
#  LLP MEANS [Methods, Sequence generation; Eqs for the means]. With m1 and m2 the means of all
#    epochs of sequence 1 and of sequence 2, target mean = 3.37 m1 - 2.37 m2 and non-target
#    mean = -0.42 m1 + 1.42 m2, the exact inverse of [3/8 5/8; 2/18 16/18]. (The article's XML
#    prints -3.37 for the first coefficient; the typeset equation and the inverse give 3.37.)
#  LLP CLASSIFIER [Methods, Classification]. w = inverse(C)(target mean - non-target mean), C the
#    pooled covariance of all epochs without labels, with Ledoit-Wolf shrinkage (towards the
#    average variance times the identity, the default of clsutil_shrinkage.m). Classifier output
#    is w'x. The symbol with the highest sum of outputs over the events that highlight it is
#    chosen, "#" excluded.
#  SUPERVISED CLASSIFIER [Methods, Classification]. Shrinkage-LDA with class means and class-wise
#    covariance from the labels, as train_RLDAshrink.m does by default (each class centred on its
#    own mean, then one shrunk covariance).
#  AUC [Methods, Scoring]. Area under the ROC curve for target against non-target epochs, chance
#    0.5, given in percent.
#  ONLINE LLP. Classifier from scratch at each sentence and retrained after each character
#    [Methods, Classification, paragraph 2]. OPEN: whether a character is decoded by the
#    classifier that already includes that character's own 68 epochs. Readings: (a) it is, since
#    "At the end of each trial, the LLP algorithm was applied on the complete set of observed
#    responses" (best supported); (b) it is decoded by the classifier of the characters before it.
#    Where the recordings hold the symbols selected online, these are the paper's own result and
#    are used directly, and the re-computed selections are shown beside them.
#
# TOLERANCES. 10% of the reported value where the paper gives no uncertainty, except for AUC,
# whose floor is 50% by chance. There 10% of the value would accept nearly a fifth of the usable
# range, so the tolerance is 10% of the distance from chance. Limits in the criteria that are not the paper's are
# called the registry's.
schema_version: 2
paper: doi:10.1371/journal.pone.0175856
claims:
- id: fig2-llp-above-chance
  statement: In simulations on artificial sequences, LLP classifies target against non-target
    epochs above chance on both the auditory and the visual data, for all four mixing matrices.
  source: Results, Simulations, paragraph 1; Figure 2A and 2B
  quote: First, the classifier performs well above chance level (50%) on the auditory and visual
    data sets, indicating LLPs feasibility to reconstruct the class means
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.192684
  criterion: Simulation as in Methods, Artificial data sets for simulations. For each of 5
    subjects and both paradigms, target and non-target epochs are assigned at random to new
    sequences that follow a mixing matrix, epochs are taken from the start of the experiment (500
    to 4860), and an LLP classifier is trained and tested in a 5-fold chronological
    cross-validation. The training sizes on the axis of Figure 2 run from about 400 to 3900,
    which is 80% of the epochs. The matrices, with target ratio first, are printed in
    Figure 2, P1 = [3/8 5/8; 0 1], P2 = [3/8 5/8; 2/18 16/18], P3 = [3/8 5/8; 2/10 8/10; 2/18
    16/18], P4 = [2/10 8/10; 2/18 16/18]. The pseudoinverse gives the means for P3 (Methods, Main
    concept). 64 channels, EOG regressed out, and for the auditory data the intervals [100 180],
    [181 300], [301 400], [401 600], [601 850] and [851 1200] ms. The auditory epochs must reach
    1200 ms, so their window is longer than the -200 to 700 ms of the Methods. The paper leaves open how epochs are
    shared between the sequences. The readings are (a) equal numbers of epochs per sequence, as
    the definition of the noise amplification factor assumes (N/G per group), with surplus epochs
    of either class left out, and (b) sequence sizes chosen so that all target and non-target
    epochs are used where the matrix allows it. The number of random assignments is also open
    and several are averaged, a standard choice. Reproduced when the AUC averaged over
    subjects exceeds 50% for every matrix, paradigm and number of epochs, as in Figure 2.
    Partially reproduced when that holds at the largest number of epochs only.
- id: fig2-visual-better-than-auditory
  statement: LLP performs much better on the visual than on the auditory data. On the visual data it
    is almost perfect for matrices P1 to P3. On the auditory data it still exceeds an AUC of 70% for
    P1 and P2 when given enough data.
  source: Results, Simulations, paragraph 1; Figure 2A and 2B
  quote: classification accuracy is much higher on the visual data ( Fig 2B ) where the algorithm
    reaches almost perfect performance for the well-conditioned mixing matrices ... The performance
    on the auditory data set is worse ( Fig 2A ), but still exceeds an AUC of 70% for matrices
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.192684
  depends_on:
  - fig2-llp-above-chance
  criterion: Simulation, matrices and readings as in fig2-llp-above-chance. Reproduced when, at the
    largest number of epochs, the subject-averaged AUC is above 70% for P1 and P2 on the auditory
    data, is higher on the visual than on the auditory data for all four matrices, and is at
    least 95% for P1, P2 and P3 on the visual data. The paper gives no number for "almost
    perfect"; 95% is the registry's limit, set from the figure, where the three curves end at
    about 98, 97.5 and 96.5%. Partially reproduced when only the first two parts hold.
- id: fig2-naf-ranking
  statement: The performance of the four mixing matrices ranks in the order of ascending noise
    amplification factor (NAF 22, 38, 56 and 375 for P1 to P4), so the NAF characterises how well a
    matrix supports LLP.
  source: Results, Simulations, paragraph 1; Figure 2 (NAF values printed beside the matrices)
  quote: we observe, that the performance over the four matrices can be ranked in the order of the
    ascending noise amplification factors, indicating that the NAF is a good parameter to
    characterize how well a mixing matrix determines the LLP performance
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.192684
  depends_on:
  - fig2-llp-above-chance
  expected:
  - quantity: NAF of P1
    value: 22
    tolerance: 0.5
  - quantity: NAF of P2
    value: 38
    tolerance: 0.5
  - quantity: NAF of P3
    value: 56
    tolerance: 0.5
  - quantity: NAF of P4
    value: 375
    tolerance: 0.5
  criterion: The NAF is the number of groups times the sum of the squared coefficients of the
    (pseudo)inverse of the mixing matrix (Methods, Noise amplification factor). It is computed
    from the matrices alone, so its tolerance is rounding. Simulation as in
    fig2-llp-above-chance. Reproduced when the four NAFs match and, in both paradigms, the
    subject-averaged AUC falls in the order P1, P2, P3, P4 when averaged over the numbers of
    epochs, and at the largest number. In Figure 2 the order holds at every point drawn, and
    the number of points at which it holds is reported. Partially reproduced when the order holds in one
    paradigm only.
- id: fig2-llp-needs-more-data
  statement: The learning curve of LLP resembles that of a supervised classifier, but LLP needs
    substantially more data to reach the same performance.
  source: Results, Simulations, paragraph 1; Figure 2A and 2B
  quote: we observe that the learning curve of LLP resembles a supervised method, however, a
    substantial amount of additional data is required to reach the same performance level
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.192684
  depends_on:
  - fig2-llp-above-chance
  criterion: Simulation as in fig2-llp-above-chance, with a supervised shrinkage-LDA trained and
    tested in the same 5-fold chronological cross-validation (Methods, Artificial data sets).
    Reproduced when, in both paradigms, the subject-averaged supervised AUC is above that of
    LLP for every matrix at every number of epochs, and each LLP curve is higher at the largest than
    at the smallest number of epochs, as in Figure 2. Partially reproduced when that holds in one
    paradigm. "Resembles" has no measure in the paper and is covered only by the rise of the
    curves.
- id: fig2-two-sequences-beat-three
  statement: Matrix P3, with three sequences, performs worse than some matrices with two. Dropping
    its middle sequence [2/10, 8/10] gives P2, which has a lower NAF and a higher performance.
  source: Results, Simulations, paragraph 1; Figure 2A and 2B
  quote: dropping sequence [2/10, 8/10] from Π 3 yields Π 2 , which has a lower NAF and a higher
    performance
  data: elsewhere
  where: Zenodo doi:10.5281/zenodo.192684
  depends_on:
  - fig2-llp-above-chance
  criterion: Simulation as in fig2-llp-above-chance. Reproduced when the subject-averaged AUC of P2
    exceeds that of P3, averaged over the numbers of epochs, in both paradigms, and the NAF of P2 is
    below that of P3. Partially reproduced when the AUC is higher in one paradigm only.
- id: fig3-n150
  statement: Target stimuli evoke a strong early occipital negativity (N150) at around 150 ms in
    almost all subjects, about -8 uV on average at O1 (Table 1 mean -7.98 uV at 158.46 ms), and
    the N150 is very reduced for non-target stimuli.
  source: Results, Basic neurophysiology and supervised performance, paragraph 1; Figure 3; Table 1
  quote: We found a strong early negative ERP upon target stimuli over the occipital lobe (hereafter
    called N150) at around 150 ms for almost all subjects with an average amplitude of around −8 μV
    . For non-target stimuli, the N150 was very reduced
  expected:
  - quantity: mean over 13 subjects of the N150 amplitude at O1
    value: -7.98
    tolerance: 0.798
    unit: uV
  - quantity: mean over 13 subjects of the N150 latency at O1
    value: 158.46
    tolerance: 15.85
    unit: ms
  criterion: Per subject, preprocessed epochs (file header) of all three sentences are averaged per
    class, and the N150 is the minimum of the target average at O1 in [100 200] ms (Table 1
    legend). Reproduced when both means are within tolerance and the same minimum of the
    non-target average has less than half the target's amplitude in the grand average. Half
    is the registry's limit, as the paper gives none; Figure 3 shows about -0.7 uV
    against -7.3 uV. Partially reproduced when the non-target part holds and one mean is within
    tolerance. The per-subject values are compared with Table 1 (amplitude in uV, latency in ms),
    S1 -9.76, 150; S2 -11.11, 150; S3 -5.63, 170; S4 -9.48, 160; S5 -7.59, 160; S6 -12.17, 170; S7
    -7.79, 150; S8 -3.57, 180; S9 -13.25, 140; S10 -12.01, 140; S11 -2.93, 180; S12 -4.35, 150;
    S13 -4.10, 160.
- id: fig3-p300
  statement: The late positivity of targets (P300) at central electrodes is late and weak, with an
    average peak at about 400 ms and an average amplitude of about 2 uV at Cz (Table 1 means 402.31
    ms and 1.91 uV).
  source: Results, Basic neurophysiology and supervised performance, paragraph 1; Figure 3; Table 1
  quote: The late positivity of targets (hereafter called P300) in the central electrodes is rather
    late and weak with an average peak time around 400 ms and an average amplitude of only around 2
    μV
  expected:
  - quantity: mean over 13 subjects of the P300 amplitude at Cz
    value: 1.91
    tolerance: 0.191
    unit: uV
  - quantity: mean over 13 subjects of the P300 latency at Cz
    value: 402.31
    tolerance: 40.23
    unit: ms
  criterion: Averages as in fig3-n150. The P300 is the maximum of the target average at Cz in [250
    500] ms (Table 1 legend). Reproduced when both means are within tolerance, partially
    reproduced when one is. The per-subject values are compared with Table 1 (amplitude in uV,
    latency in ms), S1 2.72, 340; S2 1.48, 400; S3 1.94, 500; S4 -0.25, 500; S5 1.15, 410; S6 0.65,
    470; S7 1.13, 450; S8 3.87, 360; S9 0.11, 380; S10 3.67, 380; S11 1.31, 300; S12 3.49, 370; S13
    3.57, 370.
- id: table1-supervised-auc
  statement: A supervised shrinkage-LDA separates target from non-target epochs with an average AUC
    of 97.5% over the 13 subjects, showing a very good signal-to-noise ratio of the data.
  source: Results, Basic neurophysiology and supervised performance, paragraph 2; Table 1
  quote: calculating the binary target vs. non-target classification accuracy based on a 5-fold
    chronological cross-validation, we obtained an average AUC of 97.5% which indicates a very good
    SNR of the data set
  expected:
    quantity: mean over 13 subjects of the cross-validated supervised AUC
    value: 97.5
    tolerance: 4.75
    unit: percent
  criterion: Features and supervised classifier as in the file header, on all epochs of each
    subject, in 5 consecutive folds in time order (sample_chronKFold.m). The AUC is computed per
    fold and averaged, as crossvalidation.m does; the AUC of the outputs pooled over folds is
    shown as a variant. The tolerance is 10% of the distance from chance (file header). Judged on
    the mean. The per-subject values are compared with Table 1, S1 98.85, S2 98.73, S3 98.06, S4
    99.82, S5 97.05, S6 97.12, S7 99.92, S8 91.69, S9 99.56, S10 99.72, S11 89.18, S12 98.89, S13
    98.45.
- id: homogeneity-bootstrap
  statement: The class-wise responses are the same for the two stimulation sequences in all but one
    of 26 tests. The one significant difference is in the target responses of S4.
  source: Results, Homogeneity, paragraph 1; Conclusion, paragraph 2
  quote: One significant difference for the corrected significance level ( p * = 0.05/13) was found,
    namely the differences in target ERP responses for S4
  statistics:
  - about: S4, target epochs of sequence 1, distance to the mean of sequence 1 against distance to
      the mean of sequence 2
    test: leave-one-out bootstrapping test with a two-sided T-test
    p: 0.05
    p_relation: "<"
    corrected: significance level divided by 13 for the subjects (0.05/13)
  expected:
    quantity: number of the 26 tests that are significant at 0.05/13
    value: 1
    tolerance: 0
  criterion: Methods, Bootstrapping. For each subject and class, for each epoch of sequence 1, the
    squared distance over [0, 700] ms and all channels to the average of sequence 1 (without that
    epoch) and to the average of sequence 2 of the same class, then a two-sided t-test on the two
    sets of distances at 0.05/13. Epochs are preprocessed as in the file header. Two details are
    open. The t-test can be (a) paired, as the two distances come from the same epoch, or (b)
    two-sample. "All channels" can be (c) the 29 left after dropping Fp1 and Fp2, as the Methods
    say the same preprocessing was applied, or (d) all 31. All four combinations are run.
    Reproduced when the only significant test is the target test of S4. Partially reproduced when
    S4 target is significant with at most one other test, or when no test is (the homogeneity
    holds but the exception does not). These limits are the registry's. The tolerance is 0
    because the value is a count.
- id: fig4-s11-sequences-similar
  statement: The ERP responses of S11 look extremely similar in sequence 1 and sequence 2, and
    visual inspection of all subjects found no systematic difference between the sequences.
  source: Results, Homogeneity, paragraph 1; Figure 4
  quote: Even though small differences can be observed, the ERP responses generally look extremely
    similar and we could not detect any systematic differences by visual inspection
  criterion: The paper judged this by eye and gives no measure, so this one is the registry's. For
    S11, the average target and non-target responses of each sequence (preprocessed as in the file
    header) over 0 to 700 ms at the two channels Figure 4 plots, O1 and Cz. Reproduced when the
    Pearson correlation between the sequences' time courses is at least 0.9 for both classes at
    both channels, partially reproduced when it is for three of the four. The same correlations
    are reported for every subject, with the scalp patterns in the figure's intervals [50 120], [120 200], [201
    380] and [381 700] ms.
- id: fig5ab-reconstructed-means
  statement: With the data of all three sentences, the target and non-target means that LLP
    reconstructs without labels match the true class means of S6 almost flawlessly.
  source: Results, Reconstructed means, paragraph 1; Figure 5A and 5B
  quote: We observe, that the reconstructed class means capture the characteristics of the original
    means almost flawlessly
  criterion: LLP means as in the file header, computed for every channel and time point from all
    epochs of S6, against the averages by label. The paper compares them by eye, so the measure is
    the registry's. Reproduced when the Pearson correlation between the reconstructed and the true
    mean, over all EEG channels and 0 to 700 ms, is at least 0.9 for targets and for non-targets.
    Partially reproduced when that holds for one class. The N150 at O1 (about -13 uV
    reconstructed and -12 uV true in the figure), the correlation of the scalp patterns in [50 120],
    [120 200], [201 380] and [381 700] ms and the values for the other 12 subjects are
    reported.
- id: fig5c-mean-convergence
  statement: As data accumulate over a sentence, the LLP estimate of the target pattern of S6 in
    [120 200] ms stabilises towards the supervised mean, with the occipital negativity going from
    strong to weak.
  source: Results, Reconstructed means, paragraph 2; Figure 5C
  quote: the mean target pattern in the interval [120 200] ms stabilizes towards the supervised true
    mean. While the negative potential over occipital channels undergoes a linear development from
    strong to weak intensity
  criterion: For S6, the LLP target mean in [120 200] ms from the epochs of the first 1, 3, 7, 14,
    28, 42 and 63 characters of a sentence (Results; Figure 5C, "during one Sentence"). The paper
    does not say which sentence, so each of the three is a reading. Nor does it say whether the
    supervised mean is that of the same sentence or of all three; both are readings. Reproduced
    when, under one reading, the distance (L2 norm over channels) to the supervised pattern falls
    with the number of characters (Spearman correlation below 0, and smaller at 63 than at 1, 3
    and 7), and the negativity averaged over O1 and O2 is weaker at 63 than at 1 character.
    Partially reproduced when only the distance part holds. The distance measure is the
    registry's, as the paper shows scalp maps only.
- id: fig6a-online-accuracy
  statement: In online spelling with LLP and no calibration, 84.5% of all characters were spelled
    correctly, against a chance level of 3%.
  source: Results, Online spelling performance, paragraph 1; Figure 6A
  quote: In total, 84.5% of all characters were spelled correctly (chance level = 3%)
  expected:
    quantity: correctly spelled characters, all subjects and sentences
    value: 84.5
    tolerance: 8.45
    unit: percent
  criterion: The share of the 2457 characters (13 subjects, 3 sentences, 63 characters) whose
    selected symbol is the one to be copied. Taken from the symbols selected online when the
    recordings hold them; otherwise from the online LLP procedure of the file header, under both of
    its readings, (a) and (b). Chance is one of the 32 selectable symbols.
- id: fig6a-accuracy-after-ramp-up
  statement: After a ramp-up of about 7 characters (about 3 minutes), 90.2% of the remaining
    characters were spelled correctly on average.
  source: Results, Online spelling performance, paragraph 1; Figure 6A
  quote: After a ramp-up phase of around 7 characters (which corresponds to 3 minutes wall clock
    time), this accuracy reaches 90.2% correct characters on the remaining characters on average
  depends_on:
  - fig6a-online-accuracy
  expected:
    quantity: correctly spelled characters from character 8 on
    value: 90.2
    tolerance: 9.02
    unit: percent
  criterion: The selections of fig6a-online-accuracy for characters 8 to 63 of each sentence. The
    squares counted in Figure 6A give 90.2% when the first 7 characters are left out (89.9% for 6
    and 90.4% for 8), which settles "around 7". Reproduced when the value is within tolerance and
    is above the accuracy over characters 1 to 7. Partially reproduced when only the second
    part holds.
- id: fig6a-all-but-s11
  statement: Online spelling worked for all subjects except S11, so 12 of 13 untrained participants
    could use the speller without calibration.
  source: Results, Online spelling performance, paragraph 1; Conclusion, paragraph 3; Figure 6A
  quote: In general, the algorithm worked well for all subjects except for S11
  depends_on:
  - fig6a-online-accuracy
  criterion: The paper gives no accuracy that counts as working well. The squares counted in
    Figure 6A give S11 about 30% correct and every other subject 73% (S8) or more. Reproduced when, in
    the selections of fig6a-online-accuracy, S11 has the lowest accuracy and is below 50%, and
    each of the other 12 is above 50%. The 50% limit is the registry's and lies in the gap the
    figure shows. Partially reproduced when S11 is lowest but one other subject is also below 50%.
- id: s11-low-snr
  statement: The poor performance of S11 goes with a low signal-to-noise ratio, seen in the lowest
    supervised AUC (89.18%) and the lack of a class-discriminative N150, and not with a violation of
    homogeneity.
  source: Results, Online spelling performance, paragraph 1; Table 1; Figure 4
  quote: The reason for S11’s low performance could be determined as an overall low SNR. It is
    evident also when looking at the supervised performance values provided in Table 1 and by the
    lack of class-discriminative N150 depicted by Fig 4 . However, we could not observe that the data
    of S11 explicitly violated the homogeneity assumption
  depends_on:
  - table1-supervised-auc
  - fig3-n150
  - homogeneity-bootstrap
  expected:
    quantity: supervised AUC of S11
    value: 89.18
    tolerance: 3.92
    unit: percent
  criterion: Three parts. (1) S11 has the lowest supervised AUC of the 13 subjects, within
    tolerance of 89.18 (10% of the distance from chance). (2) S11 has the smallest difference
    between the target and non-target averages at O1 over the N150 window [100 200] ms, taken as
    the difference of the two minima (the paper shows this only as curves in Figure 4, so the
    measure is the registry's). (3) Neither test of S11 in homogeneity-bootstrap is significant at
    0.05/13. Reproduced when all three hold, partially reproduced when part 1 and one other do.
- id: fig6b-post-hoc
  statement: Re-analysing every character with the LLP classifier obtained at the end of its sentence
    gives extremely high performance, with zero or one error for 10 of 13 subjects.
  source: Results, Online spelling performance, paragraph 2; Figure 6B
  quote: The post hoc performance of the LLP is extremely high, showing zero or one error for 10 out
    of 13 subjects
  expected:
    quantity: subjects with at most one post hoc error in their 189 characters
    value: 10
    tolerance: 1
    unit: subjects
  criterion: For each sentence the LLP classifier of the file header trained on all 63 characters
    decodes all 63 again (Results, same paragraph; Methods, Unsupervised post hoc
    classification). Errors are counted per subject over the three sentences, which is what Figure
    6B shows (S3, S8 and S11 have more than one; about 95% correct overall by counting its
    squares).
- id: fig6b-resolves-online-errors
  statement: The post hoc classifier corrects the majority of the characters misclassified online.
  source: Results, Online spelling performance, paragraph 2; Figure 6A and 6B
  quote: The post hoc classifier is able to resolve the majority of characters misclassified by the
    online LLP seen in Fig 6A
  depends_on:
  - fig6a-online-accuracy
  - fig6b-post-hoc
  criterion: Reproduced when more than half of the characters wrong in fig6a-online-accuracy are
    right in fig6b-post-hoc, over all subjects and sentences. The squares counted in Figure 6 give
    about 70%. The number of characters right online and wrong post hoc is reported.
- id: fig7a-llp-steady-improvement
  statement: In the simulated online comparison, LLP improves steadily over a sentence and is well
    above chance for all 39 sentences.
  source: Results, Comparing LLP to another unsupervised algorithm, paragraph 3; Figure 7A
  quote: While LLP is constantly improving over time and performs well above chance level for all
    sentences
  criterion: Results, same section, paragraph 2. For each of the 39 sentences the LLP classifier of
    the file header is retrained after each character, and its AUC is computed on its own training set, all
    epochs of the sentence so far. The paper leaves open whether "the training set" is that, or the whole
    sentence at every step. The first is the plain reading and the second is run as well.
    Reproduced when, for every sentence, the AUC is above 50% after each character from the
    first to the last, and the average curve is higher after 63 characters than after 20, and after
    20 than after 5. Partially reproduced when the average curve rises so but at most 3 sentences
    fall to 50% or below at some point. These steps are the registry's. In Figure 7A the average
    runs from about 72% through 77% (5 characters) and 85% (20) to about 90%.
- id: fig7a-em-dichotomous
  statement: The EM classifier behaves dichotomously. Depending on its random initialisation it either
    works extremely well from early on or shows no significant increase for a relatively long time.
  source: Results, Comparing LLP to another unsupervised algorithm, paragraph 3; Figure 7A
  quote: the EM algorithm behaves dichotomous ... depending on the initialisation, it either works
    extremely well from an early time point on, or fails to display significant performance increases
    for a relatively long time period
  criterion: The EM decoder of Kindermans et al. 2012 (reference 22), with "the same parameters as
    described in [22]", retrained after each character and reset at random before each sentence,
    scored as in fig7a-llp-steady-improvement. For a decoder that starts untrained online, that
    paper gives 10 pairs of classifiers with opposite initial weights, 3 EM iterations per new
    character, a cap on the regularisation parameter, selection by the highest data log likelihood,
    and the worse of each pair reset to the opposite of the better. Open are the features given to
    EM. The readings are (a) the 174 features of LLP, as a fair comparison on the same data
    implies, and (b) the same with a bias term. Several random seeds are run, as the seed can change
    the outcome. Reproduced when, after 10 characters, both groups of the figure are present, at
    least a quarter of the 39 sentences with an EM AUC of 95% or more and at least 4 sentences
    below 70%, in most seeds. Partially reproduced when only one group is. The limits are the
    registry's, set from Figure 7A.
- id: fig7b-after-five-characters
  statement: After 5 characters the LLP AUC lies between 65% and 90% for every subject and sentence,
    while the EM AUC is very spread out, from below chance to almost perfect.
  source: Results, Comparing LLP to another unsupervised algorithm, paragraph 3; Figure 7B
  quote: One can see that the LLP performance for each subject and sentence is between 65% and 90%
    whereas the EM performance is very spread out with instances below chance level (50%) and cases
    with almost perfect performance
  depends_on:
  - fig7a-llp-steady-improvement
  - fig7a-em-dichotomous
  criterion: The AUCs of the two comparison claims after 5 characters, 39 values each. For the
    reported range the claim holds inside 65 to 90% widened by 10% of each bound, 58.5 to 99%.
    Reproduced when all 39 LLP values are inside, the EM values span a wider range than LLP's, at
    least one EM value is below 50% and at least one is 95% or more ("almost perfect" has no number
    in the paper; 95% is the registry's). For EM this is judged over the random seeds, and holds when it
    does in most of them. Partially reproduced when the LLP range holds and EM is more spread but
    has no value below 50%. How many LLP values lie in the unwidened range is reported.
- id: fig7a-em-beats-llp-at-end
  statement: After the full 63 characters the EM classifier outperforms LLP on most sentences and
    almost reaches the performance of a supervised classifier.
  source: Results, Comparing LLP to another unsupervised algorithm, paragraph 3; Figure 7A
  quote: After having learned on the full data of 63 characters, the EM-based approach outperforms
    LLP on most sentences almost reaching the performance of a supervised classifier
  depends_on:
  - fig7a-llp-steady-improvement
  - fig7a-em-dichotomous
  criterion: The AUCs after 63 characters, with the supervised shrinkage-LDA trained and tested on
    the same epochs in a 5-fold cross-validation (Figure 7 legend; chronological folds, as
    elsewhere in the paper). Reproduced when EM is above LLP in more than half of the 39 sentences
    and the average EM AUC is within 4.7 percentage points of the supervised average, which is
    10% of that average's distance from chance (about 97% in Figure 7A, against about 96.5% for EM
    and 90% for LLP). Partially reproduced when only the first part holds. For EM, judged over the
    random seeds, as in fig7b-after-five-characters.
- id: optical-markers-improve-auc
  statement: Using optical markers for stimulus onset, in place of markers from the presentation
    software, improves the average supervised classification performance by about 0.5%.
  source: Discussion, Visual highlighting scheme, paragraph 1
  quote: Compared to an alternative strategy to use markers elicited by the presentation software,
    jitter and delay caused by the graphics adapter and the LCD screen are eliminated by the optical
    markers. This improves the average supervised classification performance by approximately 0.5%
  depends_on:
  - table1-supervised-auc
  expected:
    quantity: gain in mean supervised AUC with optical over software markers
    value: 0.5
    tolerance: 0.05
    unit: percentage points
  criterion: The supervised analysis of table1-supervised-auc with epochs cut at the optical markers and
    again at the software markers, which the recordings must hold for the claim to be tested. The
    measure is taken to be the AUC, which the paper uses for all supervised performance. "0.5%" can
    be read as (a) percentage points or (b) a relative gain, and both are given. Partially reproduced
    when the gain is above 0 but outside tolerance.
E
python tools/claims_check.py claims/hubner-2017.yaml paper/10.1371-journal.pone.0175856.txt
grep -n "—\|–\|rather" claims/hubner-2017.yaml; git status --short
python3 -c "
import yaml;d=yaml.safe_load(open('claims/hubner-2017.yaml'))['claims']
print(len(d),[sum(k in c for c in d) for k in('quote','statistics','expected','criterion')],sum(c.get('data')=='elsewhere' for c in d))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/hubner-2017.yaml';s=open(p).read()
a="""called P300) in the central electrodes is rather
    late and weak"""
assert a in s
s=s.replace(a,"""called P300) in the central electrodes is ...
    late and weak""");open(p,'w').write(s)
E
python tools/claims_check.py claims/hubner-2017.yaml paper/10.1371-journal.pone.0175856.txt; grep -c rather claims/hubner-2017.yaml; rm -rf "$TMPDIR/p" "$TMPDIR/count.py"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/hubner-2017.yaml` with 23 claims, and the checker reports 0 problems. Nothing is committed.

## Text read
- **Paper:** the version of record from Europe PMC (PMC5391120), in full. The article has no supplement.
- **Figures and equations:** the stored text drops the equations and all figures, including the mixing matrices and noise amplification factors (NAFs) printed in Figure 2. No PDF was supplied, so I read these from the publisher's open access copy. The file header says so.
- **Code:** the paper links no analysis code. I read the BBCI Toolbox it names (commit `2e6fe948`), which has no label-proportion code. I also read the Methods of Kindermans 2012, which the paper cites for the expectation-maximization (EM) decoder.
- **Dataset:** only the archive titles and descriptions of Zenodo 5831826 and 192684.

## Counts
- All 23 claims have quotes and criteria, 10 have expected values, and 1 has statistics (the homogeneity test, the only test the paper reports).
- 5 claims (the Figure 2 simulations) are `data: elsewhere`. They use the five-volunteer data in Zenodo 192684; 5831826 describes only the online study.

## Details the paper leaves open, with the readings named

| Detail | Readings |
|---|---|
| Filter attenuation and direction | 20 dB forward (best supported); 50 dB forward; 20 dB both ways |
| Online decoding of a character | classifier includes that character's own epochs (best supported); or only earlier ones |
| Homogeneity t-test | paired or two-sample; 29 or 31 channels |
| Epochs per sequence in the simulations | equal numbers; or sizes that use all epochs where possible |
| Figure 5C | which of the three sentences; supervised mean from that sentence or from all three |
| Figure 7 "training set" | epochs so far; or the whole sentence |
| EM features | the 174 features, with or without a bias term; several random seeds |
| Optical marker gain of "0.5%" | percentage points; or relative |

"Around 7 characters" is settled: counting the squares in Figure 6A gives 90.2% when the first 7 are left out.

## For the second reader to check
- **Limits I set:** where the paper judges by eye or gives no number ("almost flawlessly", "almost perfect", "worked well"), the limits are mine and are marked as the registry's. Several were set from the figures.
- **AUC tolerance:** I used 10% of the distance from the 50% chance level, not 10% of the value, with the reason stated.
- **Sign error in the article's XML:** it prints -3.37 for the first coefficient of the target mean. The typeset equation and the matrix inverse both give +3.37, which the file uses.

## What some claims need
- **Optical marker claim:** needs the presentation software's markers as well as the optical ones.
- **LLP claims:** need each epoch's sequence and highlighted symbols. The description of 192684 lists a `sequence.mat` for this; that of 5831826 does not mention one.

## End of run

32 turns, 4 minutes, $1.74 at API prices, result: success.
