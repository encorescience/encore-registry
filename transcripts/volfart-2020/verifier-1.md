# volfart-2020 · verifier-1 · run 51896957421

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -100 | xargs ls -la; cat docs/archives/*ryad* 2>/dev/null; f=$(find . -name '*claims*' -type f | head -1); echo $f; cat $f
```

```
-rw-r--r-- 1 runner runner  12205 Dec 26 04:35 ./facename.py
-rw-r--r-- 1 runner runner 115933 Dec 26 04:47 ./paper/10.1371-journal.pbio.3000659.txt
-rw-r--r-- 1 runner runner  93950 Dec 26 04:35 ./reproduce_volfart_2020.ipynb
-rw-r--r-- 1 runner runner  64258 Dec 26 04:35 ./volfart-2020.yaml
```

**Agent calls Bash**

```bash
cat facename.py; wc -c volfart-2020.yaml; head -c 33000 volfart-2020.yaml
```

```
<persisted-output>
Output too large (44.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/27f88e90-ef42-41ba-a6eb-87bdc56ab5ee/tool-results/bq7f6wg3q.txt

Preview (first 2KB):
"""Load DRYAD:m8t391m (Volfart et al. 2020) and compute the paper's frequency-tagging measures.

Where each parameter comes from
- Bin numbers. The scalp epochs hold 15,235 samples at 256 Hz and the SEEG epochs 30,471 at 512 Hz
  (about 59.5 s, 34 identity cycles; Methods, EEG analysis, and the deposit's headers), so harmonic h of
  the identity change (0.571 Hz) is FFT bin 34 h and harmonic h of the base rate is bin 238 h.
- Chunks of 31 bins summed over six harmonics, then the baseline: claims file, opening comment (Methods,
  Experiment 1, EEG analysis). Baseline readings Ba and Bb, Z-score readings Za and Zb, noise readings and
  the amplitude scale S are the claims file's open details B, Z, N and S.
- Sample standard deviation (n - 1): claims file, "Code read" (Letswave).
- SEEG Z-score, bins 2 to 12 on each side, thresholds 3.1 and 1.65: claims file (Methods, Intracerebral
  EEG analysis).
- ROIs: claims file, opening comment (Results).
- Greenhouse-Geisser correction when Mauchly's test has p < 0.05. The paper says "when sphericity was
  violated" (Methods, Statistical testing) and does not name the test or its level; Mauchly's test at 0.05
  is the standard choice. Uncorrected and corrected p are both returned.
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +33001 volfart-2020.yaml
```

```
<persisted-output>
Output too large (30.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/27f88e90-ef42-41ba-a6eb-87bdc56ab5ee/tool-results/b0u32tv9g.txt

Preview (first 2KB):
, and the other two conditions have p of at least 0.05; partially
    reproduced when only the interaction or only the Face Only difference holds. Open details B, A and P.
- id: exp2-roi-noise-equal
  statement: The noise level at the electrodes of the left and right ROIs does not differ in any of the three
    conditions of Experiment 2a.
  source: Results, Experiment 2a, Comparison between Face Name and control conditions, paragraph 5; S1 Fig
  quote: the level of noise recorded on the electrodes of the two ROIs did not differ in all 3 conditions ( p
    -value range = 0.30 to 0.98; S1 Fig )
  statistics:
  - about: left against right ROI, lowest p-value of the three conditions
    test: not named
    p: 0.30
    n: 5 electrodes in each ROI
  - about: left against right ROI, highest p-value of the three conditions
    test: not named
    p: 0.98
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('reproduce_volfart_2020.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"=== {i} {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--- out',o['output_type'], list(o.get('data',{})), len(''.join(t))); print(''.join(t))
E
```

```
<persisted-output>
Output too large (63.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/27f88e90-ef42-41ba-a6eb-87bdc56ab5ee/tool-results/ba0w8bf8b.txt

Preview (first 2KB):
=== 0 markdown
# Reproducing Volfart et al. (2020) from Dryad m8t391m

**Paper.** Volfart A, Jonas J, Maillard L, Colnat-Coulbois S, Rossion B (2020). Neurophysiological evidence for
crossmodal (face-name) person-identity representation in the human left ventral temporal cortex. *PLoS Biology*.
[doi:10.1371/journal.pbio.3000659](https://doi.org/10.1371/journal.pbio.3000659). The claims file was written from
the version of record (JATS XML from PubMed Central, with the legends of S1 to S9 Fig).

**Dataset.** [DRYAD:m8t391m](https://doi.org/10.5061/dryad.m8t391m), version 55448. The paper cites the DOI without a
version, and this is the only version Dryad lists. Files read, with the MD5 the file list gives:
`FaceNameAssociation_Metadata.zip` (2290c92cb29a0120b56687dbf0d77dbe) and
`README_for_FaceNameAssociation_Metadata.txt` (e180fbc990bd3519839a49f451672525). They are read in place from the
staged copy, as Dryad needs a token (docs/archives/dryad.md).

**What the dataset holds.** One averaged, preprocessed scalp epoch per participant (Experiment 1) or per participant
and condition (Experiment 2a), and SEEG epochs by patient and condition (Experiment 2b). The SEEG signals of four of
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/27f88e90-ef42-41ba-a6eb-87bdc56ab5ee/tool-results/bq7f6wg3q.txt"
}
```

```
1	"""Load DRYAD:m8t391m (Volfart et al. 2020) and compute the paper's frequency-tagging measures.
2	
3	Where each parameter comes from
4	- Bin numbers. The scalp epochs hold 15,235 samples at 256 Hz and the SEEG epochs 30,471 at 512 Hz
5	  (about 59.5 s, 34 identity cycles; Methods, EEG analysis, and the deposit's headers), so harmonic h of
6	  the identity change (0.571 Hz) is FFT bin 34 h and harmonic h of the base rate is bin 238 h.
7	- Chunks of 31 bins summed over six harmonics, then the baseline: claims file, opening comment (Methods,
8	  Experiment 1, EEG analysis). Baseline readings Ba and Bb, Z-score readings Za and Zb, noise readings and
9	  the amplitude scale S are the claims file's open details B, Z, N and S.
10	- Sample standard deviation (n - 1): claims file, "Code read" (Letswave).
11	- SEEG Z-score, bins 2 to 12 on each side, thresholds 3.1 and 1.65: claims file (Methods, Intracerebral
12	  EEG analysis).
13	- ROIs: claims file, opening comment (Results).
14	- Greenhouse-Geisser correction when Mauchly's test has p < 0.05. The paper says "when sphericity was
15	  violated" (Methods, Statistical testing) and does not name the test or its level; Mauchly's test at 0.05
16	  is the standard choice. Uncorrected and corrected p are both returned.
17	
18	The files are read in place from the staged copy of the pinned version (docs/archives/dryad.md).
19	"""
20	import hashlib
[... 824 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/27f88e90-ef42-41ba-a6eb-87bdc56ab5ee/tool-results/b0u32tv9g.txt"
}
```

```
1	, and the other two conditions have p of at least 0.05; partially
2	    reproduced when only the interaction or only the Face Only difference holds. Open details B, A and P.
3	- id: exp2-roi-noise-equal
4	  statement: The noise level at the electrodes of the left and right ROIs does not differ in any of the three
5	    conditions of Experiment 2a.
6	  source: Results, Experiment 2a, Comparison between Face Name and control conditions, paragraph 5; S1 Fig
7	  quote: the level of noise recorded on the electrodes of the two ROIs did not differ in all 3 conditions ( p
8	    -value range = 0.30 to 0.98; S1 Fig )
9	  statistics:
10	  - about: left against right ROI, lowest p-value of the three conditions
11	    test: not named
12	    p: 0.30
13	    n: 5 electrodes in each ROI
14	  - about: left against right ROI, highest p-value of the three conditions
15	    test: not named
16	    p: 0.98
17	    n: 5 electrodes in each ROI
18	  criterion: A claim of absence whose test the paper does not name. By analogy with Experiment 1 (F(2,6) over
19	    nine electrodes) the units are the electrodes. The readings are (a) an unpaired comparison of the five
20	    left with the five right electrodes (one-way ANOVA, the test that the degrees of freedom printed for
[... 500 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/27f88e90-ef42-41ba-a6eb-87bdc56ab5ee/tool-results/ba0w8bf8b.txt"
}
```

```
1	=== 0 markdown
2	# Reproducing Volfart et al. (2020) from Dryad m8t391m
3	
4	**Paper.** Volfart A, Jonas J, Maillard L, Colnat-Coulbois S, Rossion B (2020). Neurophysiological evidence for
5	crossmodal (face-name) person-identity representation in the human left ventral temporal cortex. *PLoS Biology*.
6	[doi:10.1371/journal.pbio.3000659](https://doi.org/10.1371/journal.pbio.3000659). The claims file was written from
7	the version of record (JATS XML from PubMed Central, with the legends of S1 to S9 Fig).
8	
9	**Dataset.** [DRYAD:m8t391m](https://doi.org/10.5061/dryad.m8t391m), version 55448. The paper cites the DOI without a
10	version, and this is the only version Dryad lists. Files read, with the MD5 the file list gives:
11	`FaceNameAssociation_Metadata.zip` (2290c92cb29a0120b56687dbf0d77dbe) and
12	`README_for_FaceNameAssociation_Metadata.txt` (e180fbc990bd3519839a49f451672525). They are read in place from the
13	staged copy, as Dryad needs a token (docs/archives/dryad.md).
14	
15	**What the dataset holds.** One averaged, preprocessed scalp epoch per participant (Experiment 1) or per participant
16	and condition (Experiment 2a), and SEEG epochs by patient and condition (Experiment 2b). The SEEG signals of four of
17	the seven patients are empty and those of a fifth are cut to a quarter of their length (shown below).
18	
19	**Readings.** The claims file names details the paper leaves open. Each section runs them: Ba and Bb (baseline bins 2
20	to 11, or 2 to 12, on each side, without the maximum and minimum), Za and Zb (Z-score bins 1 to 11, or 2 to 12), S
[... 960 more lines not kept]
```

**Agent calls Bash**

```bash
cd $PWD; for u in "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.m8t391m" "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.m8t391m/versions" "https://datadryad.org/api/v2/versions/55448/files"; do echo "== $u"; curl -sS -m 60 "$u" | head -c 5000; echo; done
grep -n -i -E "surrounding bins|spheric|normality|Bonferroni|adjacent bin|local maximum|key ?press|respon(se|d) (time|window)|ICA|interpolat|196 contacts|41 contacts|noise|Data Availability|dryad|4 participants|excluded|Letswave|participants 1|two sessions|30,471|2,?048|512 Hz|trigger|averaged" paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, facename as fn
from scipy import stats
rng=np.random.default_rng(0)
# amplitude + bins
t=np.arange(15235); x=3*np.sin(2*np.pi*34*t/15235)
a=fn.amplitude(x); print('amp',a[34],a[:34].max())
s=np.arange(31.); print('around Ba',fn.around(s,15,2,11),'Bb n',fn.around(s,15,2,12).size,'Za',fn.around(s,15,1,11).size)
s=rng.random(31); b=np.r_[s[3:14],s[17:28]]; print('Bb',fn.corrected(s,15,'Bb'), s[15]-np.sort(b)[1:-1].mean(), 'Zb',fn.zscore(s,15,'Zb'),(s[15]-b.mean())/b.std(ddof=1))
c=fn.chunk_sum(a,34,6); print('chunk centre',c.argmax(),c.max())
# two-way ANOVA vs explicit
y=rng.normal(size=(20,3,2))+rng.normal(size=(20,1,1)); y[:,0]+=.5
def full(y):
    n,A,B=y.shape; g=y.mean()
    m=lambda ax:y.mean(ax,keepdims=True)
    a_=m((0,2))-g; b_=m((0,1))-g; s_=m((1,2))-g; ab=m(0)-g-a_-b_; as_=m(2)-g-a_-s_; bs=m(1)-g-b_-s_
    e=y-g-a_-b_-s_-ab-as_-bs; S=lambda z:(np.broadcast_to(z,y.shape)**2).sum()
    return S(a_)/(A-1)/(S(as_)/((A-1)*(n-1))), S(b_)/(B-1)/(S(bs)/((B-1)*(n-1))), S(ab)/((A-1)*(B-1))/(S(e)/((A-1)*(B-1)*(n-1)))
print(full(y),fn.rm_anova(y.mean(2))['F'],fn.rm_anova(y.mean(1))['F'],fn.rm_anova(y[:,:,1]-y[:,:,0])['F'])
# Mauchly false positive + GG eps
ps=[fn.rm_anova(rng.normal(size=(20,3)))['p_mauchly'] for _ in range(4000)]; print('mauchly FP',np.mean(np.array(ps)<.05))
Y=rng.normal(size=(20,3)); r=fn.rm_anova(Y); C=np.cov(Y.T); k=3
H=np.eye(3)-1/3; D=H@C@H; print('eps',r['eps'],np.trace(D)**2/((k-1)*(D**2).sum()))
# sequences / detections
h=dict(codes=np.array([4,8,9,4,8,4,4,8,9]*2),latency=np.array([2.,3,3.5,4,10,12,2,5,7]*2))
q,n=fn.sequences(h); print(len(q),n); print(fn.detections(q,1,61.5))
print('F p check',stats.f.sf(5.996,2,38),2*np.sqrt(24.546/19))
E
python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, facename as fn
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
(python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas h5py openpyxl 2>&1 | tail -3; $TMPDIR/v/bin/python $TMPDIR/t.py)
F=/home/runner/.claude/projects/-home-runner-work--temp-work/27f88e90-ef42-41ba-a6eb-87bdc56ab5ee/tool-results/b74xdax58.txt
grep -n '^==' $F; awk '/versions\/55448\/files/{p=1} p' $F | head -c 3500; echo; grep -o '"version[A-Za-z]*":[^,]*' $F | head
wc -l paper/*.txt; grep -n -i "Materials and methods" paper/*.txt | cut -c1-100
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open('paper/10.1371-journal.pbio.3000659.txt').read()
def show(p,b=300,a=900,m=4):
    print('#####',p)
    for i,x in enumerate(re.finditer(p,t)):
        if i>=m:break
        print('...',t[max(0,x.start()-b):x.end()+a].replace('\n',' '),'\n')
show('surrounding bins'); show('pheric'); show('level of noise|standard deviation of the noise'); show('S1 Fig',50,500,6); show('Statistical testing',10,2500); show('Contact localization|localization of (the )?contacts',50,2500,2); show('key press|response key|space ?bar|keyboard',400,900); show('30,471|2,048',500,900); show('Data Availability|Dryad',100,500,3); show('randomi[sz]ed|random order',300,300)
E
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent**

Helper functions pass the synthetic checks so far. I'm now checking the claims file's quotes against the paper, the archive's file list, and the P6 frequency bins.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/pip -q install pyyaml 2>&1 | grep -v notice
cat > $TMPDIR/q.py <<'E'
import yaml,re,json
from collections import Counter
t=open('paper/10.1371-journal.pbio.3000659.txt').read()
n=lambda s:re.sub(r'[\s*_]+','',s).lower()
T=n(t); C=yaml.safe_load(open('volfart-2020.yaml'))['claims']; print(len(C))
for c in C:
    for part in c['quote'].split('...'):
        if n(part) not in T: print('QUOTE?',c['id'],part[:200])
nb=json.load(open('reproduce_volfart_2020.ipynb')); s=json.dumps(nb)
print('ids absent from nb',[c['id'] for c in C if c['id'] not in s])
def show(p,b,a,m=3):
    for x in list(re.finditer(p,t))[:m]: print('\n##',p,'...',t[max(0,x.start()-b):x.end()+a])
show('first to fifth base harmonics',900,700,1); show('16\\) = ',900,150,1); show('Epochs|epochs were then',500,700,2)
show('harmonics 3, 4, 5, and 6',300,500,1); show('two sessions|2 sessions',400,500,2); show('F’3 in participant 2|participant 6',300,300,3); show('sixth base harmonic',50,400,2)
print('\nP6 bins: 34h ->',[round(34*h*2048/30471,3) for h in range(1,7)],' 238 ->',238*2048/30471,' 0.571 at bin',3.999/7*30471/2048)
E
$TMPDIR/v/bin/python $TMPDIR/q.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 "https://datadryad.org/api/v2/versions/55448/files" | python3 -I -c "
import json,sys
d=json.load(sys.stdin); print(d.get('count'),d.get('total'))
for f in d['_embedded']['stash:files']: print({k:f.get(k) for k in ('path','size','mimeType','digest','digestType','description','status')})"
curl -sS -m 60 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.m8t391m" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k in ('versionNumber','versionStatus','curationStatus','versionChanges','publicationDate','lastModificationDate','methods','usageNotes','relatedWorks'): print(k,':',d.get(k))"
```

Result: the fetched text is not kept.

**Agent**

**A. Outcomes**

The claims file has 39 claims. My outcomes are 26 reproduced, 4 partially reproduced, 0 not reproduced and 9 blocked.

`docs/protocol.md` was not among my materials, so I could not apply its rule for open details whose readings disagree. The affected rows say so. Amplitudes in µV are for the doubled spectrum (scale Sa).

| Claim | Outcome | Reason |
|---|---|---|
| exp1-scalp-harmonics | reproduced | Harmonics 3 to 6 have Z of 4.45 or more under Za and Zb (cell 20). Harmonics 1 and 2 also pass 1.65 (2.27 to 2.72), although the paper does not list them. |
| exp1-topography | reproduced | The largest left channel is PO11 and the largest right channel is PO12, under Ba and Bb (cell 21). |
| exp1-roi-harmonics | reproduced | All 12 values exceed 1.65, and the smallest is 4.31 (cell 22). |
| exp1-roi-middle-lower | reproduced | Bb gives F(2,22) = 13.95, post hoc p = 0.0083 and 0.0004, and means 1.088, 0.654 and 1.126 µV (cell 23). With the undoubled scale the means miss tolerance, which would be partial. |
| exp1-left-right-equal | reproduced | Bonferroni p = 1; the difference is -0.038 µV [-0.26, +0.18] (cell 23). |
| exp1-roi-noise-equal | reproduced | All eight readings have p of at least 0.060 (cell 24). None gives the printed F = 0.935 exactly; the nearest is 0.912. |
| exp1-individual-significance | reproduced | Zb gives 12 of 12 above 2.33 and a range of 2.589 to 11.600, matching the paper. Za gives a maximum of 9.54, outside tolerance, which would be partial (cell 25). |
| exp1-base-harmonics | reproduced | All six Z-scores are at least 6.9 (cell 26). |
| exp1-base-roi | reproduced | Bb gives F = 4.92, p = 0.017, the left ROI lowest, and means 2.205, 2.999 and 3.191 µV (cell 27). This depends on Sa. |
| exp1-task-and-recognition | partially_reproduced | With windows of 1 s or more, accuracy is 97.6 to 98.1% and response time 489 to 492 ms, both within tolerance (cell 28). The questionnaire value is not in the deposit. |
| exp2-harmonic-range | partially_reproduced | All nine base harmonics exceed 3.1, but oddball harmonic 2 reaches only 1.93 (Za) or 1.74 (Zb) (cell 29). |
| exp2-scalp-harmonics-by-condition | partially_reproduced | Under Zb the counts are 5, 4 and 3, against the paper's 5, 2 and 0 (cell 30). Under Za they are 5, 5 and 3, so Face Name does not exceed Face Only and even the partial criterion fails. I weight Zb because it recovers the printed range in cell 25. |
| exp2-scalp-face-name-larger | reproduced | Bb gives chi2 = 10.80, adjusted p = 0.0085 and 0.0058, and means 0.318, 0.122 and 0.086 µV (cell 31). This depends on Sa. |
| exp2-scalp-controls-equal | reproduced | Adjusted p is at least 0.995; raw p is 0.33 to 0.41 (cell 31). |
| exp2-roi-harmonics | reproduced | 30 of 30 values exceed 1.65; the smallest is 1.73 (cell 32). |
| exp2-roi-face-name-larger | reproduced | F is about 24.6 and both post hoc p are below 0.001 (cell 33). This F fits the paper's d = 2.27, not its printed F = 5.996. |
| exp2-roi-controls-equal | reproduced | Bonferroni p = 0.966 (Ba) and 0.938 (Bb) (cell 33). |
| exp2-roi-no-side-effect | reproduced | p = 0.306 (Ba) and 0.320 (Bb) (cell 33). |
| exp2-face-only-right-lateralized | reproduced | The interaction has p = 0.040, and Face Only has p = 0.028 under family reading (a), matching the printed value. Under reading (b) it is 0.085, which would be partial (cell 33). |
| exp2-roi-noise-equal | partially_reproduced | Test (a) finds no difference in all three conditions under only 3 of 8 noise readings (cell 34). Face Name passes in all eight; Face Only or Name Only fails in the other five. The criterion defines no partial outcome, so this is my judgement. |
| exp2-sum-not-lateralized | reproduced | t = -1.20, p = 0.24 (cell 35). |
| exp2-subtraction-left-lateralized | reproduced | Left is 0.34 µV and right 0.21 to 0.22 µV on the group map (cell 36). Left minus right over participants has p = 0.27, and F6 ranks first or second, so this is weak evidence of lateralization. |
| exp2-face-name-exceeds-sum | reproduced | F = 4.82, p = 0.041 (Ba); F = 5.01, p = 0.037 (Bb) (cell 35). |
| exp2-face-name-sum-no-interaction | reproduced | ROI p is at least 0.31 and interaction p is 0.29 (cell 35). |
| exp2-face-name-exceeds-sum-left | reproduced | Left p = 0.014 to 0.015; right p = 0.14 to 0.16 (cell 35). |
| exp2-unexplained-share | reproduced | The ratio of means gives 68.0% and 79.5% (Bb) (cell 35). The mean of ratios gives 80% and 142%, but the criterion needs only one reading. |
| exp2-base-harmonics | reproduced | Over 128 channels, 22 of 22 exceed 1.65 (cell 37). Over the ten ROI electrodes it is 21 of 22, which would be partial. I weight the 128-channel reading, the wording the paper uses in Experiment 1. |
| exp2-base-face-only-larger | reproduced | Bb gives F(1.386, 26.340) = 8.561, p = 0.0035, post hoc p = 0.0033 and 0.0003, and all means within tolerance under Sa (cell 38). |
| exp2-base-roi | reproduced | ROI p = 0.009, condition p = 2e-5, and both Face Only comparisons have p below 0.001 (cell 39). |
| exp2-base-roi-absences | reproduced | Face Name against Name Only has p = 1; the interaction has p = 0.42 to 0.43 (cell 39). |
| exp2-task-equal | blocked (metadata_insufficient) | All 20 participants have the same 12-sequence event list in all three condition files, with no condition mark shown (cell 8). |
| seeg-atl-responsive-contacts | blocked (data_missing) | P1, P2, P4 and P5 have empty arrays and P6 is truncated (cells 10 and 11). There are no ATL or grey-matter labels (cell 14). |
| seeg-atl-condition-profiles | blocked (data_missing) | Five of the seven named contacts are in empty files and two are in truncated P6. |
| seeg-pure-face-name | blocked (data_missing) | The three named contacts are in P1, P2 and P6. |
| seeg-pure-share-antfg | blocked (data_missing) | The pure contacts cannot be tested, and the deposit has no anatomical labels (metadata_insufficient as well). |
| seeg-ptl-responsive-contacts | blocked (data_missing) | Seven of the eight contacts are in P2 and P4, which are empty. In P3, F'1 responds in Name Only alone (Z = 3.40), as the paper reports (cell 40). Read literally, the partial criterion is met by this one contact, but the counts cannot be tested. |
| seeg-ptl-no-pure | blocked (data_missing) | No P3 F' contact is pure, but the two contacts at issue are in P2. |
| seeg-noise-equal | blocked (data_missing) | Fourteen of the 15 significant contacts are in empty or truncated files. |
| seeg-task-equal | blocked (data_missing) | The SEEG headers read for all seven patients hold no events, and there is no behavioural file (cell 13). |

**Archive check.** The Dryad API lists one version (55448) with two files, the zip and the README. Their MD5 digests match cell 1. No other file could supply the missing SEEG, questionnaire or condition data. For the contents of the zip I rely on the notebook's outputs.

**B. Problems**

1. **[does not affect a conclusion]** Cell 40, P6 table: the Z-scores are at the wrong frequencies.
   - The code uses bin 34h, which assumes 512 Hz, but P6 was sampled at 2,048 Hz. Those bins are 2.285, 4.570, 6.856 Hz and so on, not 0.571 Hz and its harmonics.
   - The base-rate bin 238 is 16 Hz, not 4 Hz.
   - Cell 42 quotes these values (TM'2 Z = 1.19, TM'3 Z = -0.55) as those contacts not responding. They do not test the identity response and should be removed or recomputed. Cell 41 corrects only the base rate.
2. **[affects a conclusion]** exp2-roi-noise-equal (cells 24 and 34): the result depends on the noise reading.
   - The literal reading, bins around 0.571 Hz, fails in all four versions.
   - None of the eight readings gives the printed p range of 0.30 to 0.98.
   - The baseline-corrected variant finds no difference, but it is the author's own and is labelled as outside the claims file. It should not decide the outcome.
3. **[affects a conclusion]** exp2-scalp-harmonics-by-condition (cell 30): the outcome changes between Za (not reproduced) and Zb (partial).
4. **[does not affect a conclusion]** Cells 20 and 30: most whole-scalp Z-scores are higher than the paper's p levels imply, for example Experiment 1 harmonic 4 at about 4.5 against a printed p < 0.05. Experiment 2a harmonic 2 is lower than printed. ROI and individual values match closely, so the paper's whole-scalp spectrum was probably computed differently. The notebook does not discuss this.
5. **[affects a conclusion]** The µV claims (cells 23, 27, 31 and 38) are reproduced only with the doubled spectrum. The claims file allows this reading, and all 12 printed means fit it. The undoubled reading would make all four partial.
6. **[does not affect a conclusion]** Cell 8 prints "code, latency, epoch" as fixed text, but `read_header` keeps only code and latency. It also drops the header's `name` field and all history settings except the interpolated channel index. The notebook therefore does not show that these fields lack condition information. The block is reasonable but not fully demonstrated.
7. **[does not affect a conclusion]** The README describes a 30 Hz low-pass filter on the SEEG (cell 18), while the paper says no further preprocessing was applied. The notebook prints this without comment. All tested SEEG harmonics are below 30 Hz.
8. **[does not affect a conclusion]** All 32 participants' headers list an ICA step (cell 5), while the README names 3 and 6 participants. The notebook does not explain the difference.
9. **[does not affect a conclusion]** The TM'1 and TB'4 coordinates of P1 and P2 are swapped between paper and deposit (cell 16). The notebook prints this without comment.
10. **[does not affect a conclusion]** `rm_anova` uses Mauchly's test at 0.05, a stated and reasonable assumption. No outcome changes with or without the correction; the closest is the ROI interaction, with corrected p of 0.047 to 0.048.
11. **[does not affect a conclusion]** Cell 42 and the status table in cell 0 still contain the author's statements on the blocked claims, so my view of those was not fully blind.

**Checks that passed**
- **Synthetic tests of the helper module:** amplitude scaling, bin selection, Ba/Bb and Za/Zb arithmetic, chunk centring, the two-way ANOVA by marginal means and differences, Greenhouse-Geisser epsilon, Mauchly false-positive rate (5.0%), and sequence and detection logic.
- **Provenance:** I found no hard-coded results, and there is no train/test step that could leak.
- **Claims file:** every quote appears in the paper, and I found no misreading that changes a test. No tested claim states a chance level.

**C. What I could not check**

1. **Values from the raw files.** I did not download the data, so I rely on the printed outputs.
2. **Whether Experiment 2a sequences can be assigned to conditions.** Printing the `epoch` values, the full history settings, the header `name` field and the order of the 12 sequences would settle this.
3. **Why the whole-scalp Z-scores differ from the paper.** Z-scores with all 132 channels, and with Z computed per channel or per participant and then averaged, would help.
4. **P6 at its true sampling rate.** Identity-change Z-scores over 8 whole cycles (bins 8h of 28,677 samples) would show whether anything can be said. The 22 surrounding bins would still overlap neighbouring harmonics.
5. **Detail A, reading (b), averaging by identity.** The deposit holds one average per participant and condition, so no added output could test it.
6. **The protocol's rule for conflicting readings.** It bears on exp1-individual-significance, exp2-face-only-right-lateralized, exp2-base-harmonics, exp2-roi-noise-equal, exp2-scalp-harmonics-by-condition and the four µV claims.

## End of run

14 turns, 2 minutes, $1.21 at API prices, result: success.
