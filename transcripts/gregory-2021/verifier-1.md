# gregory-2021 · verifier-1 · run 52700126226

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '^total' | head -80; wc -c $(find . -type f -size +0 | head -50)
```

```
.:
drwxr-xr-x 6 runner runner    4096 Dec 30 07:23 .
drwxr-xr-x 8 runner runner    4096 Dec 30 07:23 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 07:09 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 07:09 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 30 07:23 .claude
-rw-r--r-- 1 runner runner       0 Dec 30 07:23 .env
-rw-r--r-- 1 runner runner       0 Dec 30 07:23 .env.development
-rw-r--r-- 1 runner runner       0 Dec 30 07:23 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 30 07:23 .env.local
-rw-r--r-- 1 runner runner       0 Dec 30 07:23 .env.production
-rw-r--r-- 1 runner runner       0 Dec 30 07:23 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 30 07:23 .env.test
-rw-r--r-- 1 runner runner       0 Dec 30 07:23 .env.test.local
drwx------ 2 runner runner    4096 Dec 30 07:23 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 07:09 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 07:09 .github
-rw-r--r-- 1 runner runner       0 Dec 30 07:23 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 07:09 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 07:09 .mcp.json
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 gregory-2021.yaml
```

```
# Claims for the paper by Gregory and colleagues (2021), "EEG alpha and theta signatures of socially and
# non-socially cued working memory in virtual reality", doi:10.1093/scan/nsab123.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The version of record as served by PubMed Central (PMC9164206, open access JATS,
# flattened to text), with Methods and figure legends, and the supplement
# (scan-21-182-File002.docx: text and its figures). The images of the main figures were not
# supplied, so Figures 2 to 4 were read from their legends. Quotes from the supplement were
# checked against text extracted from the docx; they are not in the main text file. The
# preregistration the paper links (https://osf.io/s4rm9) was read as well.
#
# CODE. The Methods say that "analysis scripts and data are available from OpenNeuro"
# (ds003702). Those scripts sit inside the dataset, which a reader may not open, so they were NOT
# read. Where a detail is called open below, it is open in the paper, supplement and
# preregistration. If the deposited scripts settle it, the author follows the scripts and cites
# them (protocol, Reader, step 2). The OSF project https://osf.io/s9xmu holds the Unity and
# PsychoPy experiments, example stimuli, ERP data and the Experiment 2 data; its file list
# and read-me files were read, and it lists no EEG analysis script.
#
[... 448 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 gregory-2021.yaml
```

**Agent calls Bash**

```bash
cat vrwm.py
```

```
ocial than the non-social cue ( P = 0.023
  statistics:
  - about: theta power, social against non-social cue, 2.5 to 3.5 s
    test: cluster-based permutation test, two-tailed
    p: 0.023
    corrected: cluster-based, across time points and electrodes
    n: not stated for this test; 47 participants in the ERP tests on the same data
  criterion: Methods E1 to E4 and E6, theta, social against non-social cue, window 2.5 to 3.5 s, all
    electrodes. Validity was not yet known to the participant, and the paper does not say how valid
    and invalid trials are joined. Readings are (a) all trials of a cue type averaged together; (b) the
    mean of the valid and invalid averages. Reproduced when, by rule R1, a cluster with
    P < 0.05 has lower theta for the social cue, and the group mean theta over that cluster is below
    0 dB for both cues; partially reproduced when the cluster is found but theta is not below baseline
    for both cues. Supplementary Figure 2A shows the cluster from 3.30 to 3.50 s; its extent is
    reported and not judged.
- id: cue-shift-alpha-no-difference
  statement: During the cue shift (2.5 to 3.5 s) alpha power did not differ between cue types, with both
    cues showing a reduction in alpha power.
  source: Results, Cue shift window, paragraph 2 (it cites Figure 4A, whose legend says theta only)
  quote: Results show no significant differences in alpha power changes between cue types in this
[... 355 more lines not kept]
```

```
"""Loading and measures for the virtual reality working memory EEG data of OpenNeuro ds003702.

Gregory, Wang & Kessler (2021), Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsab123.

The snapshot holds, for 47 participants, the authors' own cleaned EEG epochs
(derivatives/EEGPreprocessedDataTableStudy/sub-XX/ProcessedData/data_ica.mat, a FieldTrip structure),
their MATLAB scripts (code/), and, for 49 participants, one table of trials per cue type. Files are
read from the snapshot into memory; nothing is written to disk.

Where the parameters come from ("script" is code/Analysis_MatlabScript_Fieldtrip.txt in the snapshot,
the paper's own analysis code, which the Methods name):

- Cleaned data: the authors' data_ica.mat, reading (a) of E1 in the claims file.
- Wavelets: Morlet, three cycles, 1 Hz steps, 50 ms steps (Methods, Time-frequency analysis; script,
  cfg.width = 3, cfg.toi = -0.7:0.05:6.0). The kernel follows FieldTrip 20191028, the version the
  Methods name (specest/ft_specest_wavelet.m): Gaussian of s.d. 3 / (2 pi f) cut at 3 s.d., no value
  where the kernel passes the end of a trial, each trial's mean removed first (ft_freqanalysis
  default). A time point's average is over the trials that have a value there (ft_freqanalysis).
  Only 3 to 12 Hz are computed, the two bands the claims use.
- Baseline: decibel, -0.5 to -0.1 s, on the trial average (Methods; script). Theta 3 to 7 Hz and
[... 475 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +29000 paper/*.txt | head -c 7500; mkdir -p $TMPDIR/s; python3 -I - <<'E'
import zipfile,re
z=zipfile.ZipFile('paper/10.1093-scan-nsab123.supp-scan-21-182-File002.docx')
x=z.read('word/document.xml').decode()
t=re.sub(r'<[^>]+>','',re.sub(r'</w:p>','\n',x))
i=t.find('ERP analysis');print(len(t));print(t[:12000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_gregory_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        t=''.join(o.get('text',[])) or ''.join(d.get('text/plain',[]))
        print('>>> OUT',list(d)if d else '' ,'\n'+t)
        if o.get('ename'): print(o['ename'],o['evalue'])
E
wc -c $TMPDIR/nb.txt; head -c 29000 $TMPDIR/nb.txt
```

```
84288 /tmp/claude-1001/nb.txt

##### [0] markdown
# Reproducing Gregory et al. (2021) from OpenNeuro ds003702

Paper: Gregory SEA, Wang H, Kessler K (2021). EEG alpha and theta signatures of socially and non-socially cued
working memory in virtual reality. *Social Cognitive and Affective Neuroscience*.
[doi:10.1093/scan/nsab123](https://doi.org/10.1093/scan/nsab123). The claims file was written from the version of record
in PubMed Central (PMC9164206) and its supplement.

Dataset: [OPENNEURO:ds003702](https://openneuro.org/datasets/ds003702/versions/1.0.2), snapshot 1.0.2
(doi:10.18112/openneuro.ds003702.v1.0.2). The paper names the dataset and no version. 1.0.2 is the newest snapshot. It
differs from 1.0.1 in `CHANGES`, `README`, `dataset_description.json` and two added files, `code/neighbours.mat` and
`code/layout_64WG.mat`; the first of these is needed for the cluster tests. No recording or behavioural file changed.

What it holds: raw EEG and the authors' own cleaned EEG epochs of 47 participants, the authors' MATLAB scripts, and the
behaviour of 49 participants. The scripts settle most of what the claims file lists as open, and are followed (protocol,
Reader, step 2): the authors' cleaned data are used (E1); CPz is not among their 61 channels; clusters need two neighbouring
channels, with the neighbours in `neighbours.mat` (E4); the cluster-forming threshold is "nonparametric_common"; all trials of
a cue type are averaged together for the cue contrasts; all 47 participants enter the tests (E6).
[... 377 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29000
```

```
, 14, 19, 17, 14, 11, 9]
   invalid [1, 7, 20, 38, 49, 58, 61, -14, -23, -18, -12, -5, 1]
   invalid minus valid at 3.3 to 3.5 s, per participant: [20, 20, 28, 61, 26, 31, 50, 37]

The same measure in the authors' cleaned epochs, all 47 participants:
   3.3 to 3.5 s, valid 0.23, invalid 4.19 uV; paired t(46) = 5.73, p = 7.3e-07


##### [16] markdown
Without a filter, valid and invalid trials are the same until the items appear at 3.5 s. Signals move toward the cued side
during the shift, then stay there on valid trials and cross to the other side on invalid ones. That is what eyes that follow the
cue and then the items would give, so the direction labels are right and name the side as the participant sees it.

After the two-pass filter the two conditions differ before any item is shown. A high-pass filter run in both directions
spreads the large deflection at 3.7 s back in time. The authors' cleaned epochs carry this: at 3.3 to 3.5 s they differ by
validity, which nobody could know yet. It bears on the ERP claims, whose window is 3.2 to 3.5 s.

##### [17] markdown
## Behaviour, Experiment 1

[... 436 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 $TMPDIR/nb.txt | head -c 29500
```

```
0.3645, 3 electrodes, 1.55 to 1.55 s (1 times); mean over the cluster social -1.34 dB, non-social -0.77 dB
     smallest P under five seeds: negative 0.3625 to 0.3753, positive 0.0782 to 0.0868

>>> OUT  
     variant, no minimum of neighbours: negative 0.3717, positive 0.1130
     variant, parametric threshold: negative 0.3607, positive 0.0784

>>> OUT  
     variant, PO5 and PO6 given neighbours: negative 0.3057, positive 0.0844
       electrodes of its first cluster: C3 CP5 CP1 P3 C1 CP3 P5 P1

>>> OUT  
theta, mean: social minus non-social, 47 participants, 61 electrodes, 1.5 to 2.5 s
     no cluster formed
     smallest P under five seeds: negative 1.0000 to 1.0000, positive 1.0000 to 1.0000

>>> OUT  
     variant, no minimum of neighbours: negative 0.3751, positive 0.5921
     variant, parametric threshold: negative 1.0000, positive 1.0000

[... 442 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/t $TMPDIR/img; export NUMBA_CACHE_DIR=$TMPDIR/nc
python3 -c "import numba,scipy,numpy,pandas,requests;print('ok')" || (python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numba scipy pandas requests numpy matplotlib 2>&1 | tail -3)
python3 -I - <<'E'
import zipfile,os,re
z=zipfile.ZipFile('paper/10.1093-scan-nsab123.supp-scan-21-182-File002.docx')
o=os.environ['TMPDIR']+'/img/'
for n in z.namelist():
    if n.startswith('word/media'): open(o+os.path.basename(n),'wb').write(z.read(n)); print(n,z.getinfo(n).file_size)
x=z.read('word/document.xml').decode()
t=re.sub(r'<w:instrText.*?</w:instrText>','',x)
t=re.sub(r'<[^>]+>','',re.sub(r'</w:p>','\n',t))
i=t.find('ERP analysis\n');print(t[i:i+9000])
E
curl -s -m 60 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{snapshot(datasetId:\"ds003702\",tag:\"1.0.2\"){readme files(recursive:true){filename size directory}}}"}' > $TMPDIR/api.json; wc -c $TMPDIR/api.json
python3 -I - <<'E'
import json,os,re
d=json.load(open(os.environ['TMPDIR']+'/api.json'));s=d['data']['snapshot'];f=[x for x in s['files'] if not x['directory']]
print(len(f)); print([ (x['filename'],x['size']) for x in f if x['filename'].startswith('code')])
print(sum(x['filename'].endswith('data_ica.mat') for x in f), sum(x['filename'].endswith('_trial_results.csv') for x in f))
print([x['filename'] for x in f if '/' not in x['filename']]);print(s['readme'][:3000])
E
```

**Agent calls Bash**

```bash
grep -c '^- id:' gregory-2021.yaml; python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_gregory_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    for k,o in enumerate(c.get('outputs',[])):
        if 'image/png' in o.get('data',{}):
            open(f"{os.environ['TMPDIR']}/img/nb{i}.png",'wb').write(base64.b64decode(o['data']['image/png'])); print(i)
E
```

Result: the fetched text is not kept.

```
30
34
44
58
```

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json,os
s=json.load(open(os.environ['TMPDIR']+'/api.json'))['data']['snapshot'];print(s['readme'][2500:])
E
```

```
the status of the objects

s3047 Resp 2 made - i.e. moment that the participants have responded to the status probe



Trial info EEG processed data

1: Main condition (MainCon)

	1 = Stick Congruent 

	2 = Stick Incongruent

	3 = Avatar Congruent

	4 = Avatar Incongruent

2: Cue condition left or right (MConCueLR)

[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t/w.py <<'E'
import sys,os; sys.path.insert(0,os.getcwd())
import numpy as np, vrwm
from scipy import stats
# wavelet: tone recovery, step localisation
n=int(7.75*500)+1; t=np.arange(n)/500-1
for f0 in (5,10):
    x=np.where((t>3.5)&(t<4),2.,1.)*np.sin(2*np.pi*f0*t)
    P=[]
    for f in vrwm.FREQS:
        W,boi,k=vrwm.wavelet_matrix(f,n); P.append(np.abs(x@W)**2)
    P=np.array(P); i=vrwm.window(1,2); print('tone',f0,'peak at',vrwm.FREQS[P[:,i].mean(1).argmax()])
    j=list(vrwm.FREQS).index(f0); d=vrwm.decibel(P[j]); print(' dB at',[(vrwm.TOI[a],round(d[a],2)) for a in vrwm.window(3.2,4.3)[::3]],'expected plateau 6.02')
# reference morlet by direct convolution
f=7;W,boi,k=vrwm.wavelet_matrix(f,n);x=np.random.default_rng(0).normal(size=n)
s=3/(2*np.pi*f);p=np.abs(x@W)**2;q=[]
for T in vrwm.TOI: 
    g=np.exp(-(t-T)**2/(2*s*s))*(np.abs(t-T)<=3*s+1e-9)*np.exp(2j*np.pi*f*(t-T));q.append(np.abs((x*g).sum())**2)
r=p/np.array(q);print('wavelet ratio spread (should be ~0)',r.std()/r.mean())
# anova vs direct F
r=np.random.default_rng(1);a=r.normal(size=(49,2,2))+r.normal(size=(49,1,1))
T=vrwm.anova_2x2(a[:,0,0],a[:,0,1],a[:,1,0],a[:,1,1])
def F(ax):
    m=a.mean(2 if ax==1 else 1);g=a.mean();e=m.mean(0)-g;s=m.mean(1);ss=2*49*(e**2).sum();rs=2*((m-m.mean(0)-s[:,None]+g)**2).sum();return ss/(rs/48)
print('anova',T.F.values[:2],F(1),F(2))
# ERP lateralisation: synthetic, left cue => negative over right electrodes
labels=sum([list(l)+list(rr) for l,rr,_ in vrwm.ERP_SETS.values()],[]); nt=1701
e=np.zeros((2,2,2,2,len(labels),nt));tt=2.2+np.arange(nt)/500
for d,side in ((0,1),(1,0)):
    for ch in vrwm.ERP_SETS['ADAN'][side]: e[:,d,:,:,labels.index(ch)]=-10.*((tt>=3.3)&(tt<=3.5))
m=vrwm.erp_means([dict(labels=labels,erp=e*1,erp_n=np.full((2,2,2,2),1))]*2,'ADAN','all')
print('ERP contra should be negative (-10*?):',{k:v[0] for k,v in m.items()})
E
cat > $TMPDIR/t/c.py <<'E'
import sys,os; sys.path.insert(0,os.getcwd())
import numpy as np, vrwm
from scipy import ndimage
C=20;T=11;N=47;nb=np.abs(np.subtract.outer(range(C),range(C)));nb=(nb>0)&(nb<=2)
r=np.random.default_rng(int(sys.argv[1]));fp=[0,0];R=150
for i in range(R):
    d=ndimage.gaussian_filter(r.normal(size=(N,C,T)),(0,1.5,1.5))
    o=vrwm.cluster_test(d,np.zeros_like(d),nb,i,n_perm=500);p=vrwm.smallest(o)
    fp[0]+=p<.025;fp[1]+=p<.05
print('family-wise false positives, own tail P<.025 / <.05:',fp[0]/R,fp[1]/R,'n',R)
d=ndimage.gaussian_filter(r.normal(size=(N,C,T)),(0,1.5,1.5));d[:,5:10,4:7]-=.25
o=vrwm.cluster_test(d,np.zeros_like(d),nb,1,n_perm=500);c=o['clusters'][0];print('injected neg',c['sign'],c['p'],c['size'],np.flatnonzero(c['mask'].any(1)))
E
P=$TMPDIR/v/bin/python; [ -x $P ] || P=python3
$P $TMPDIR/t/w.py > $TMPDIR/w.txt 2>&1 & for s in 1 2; do NUMBA_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 150 $P $TMPDIR/t/c.py $s > $TMPDIR/c$s.txt 2>&1 & done; wait; cat $TMPDIR/w.txt $TMPDIR/c?.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/image5.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/image7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/nb58.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/img/image2.png"
}
```

```
tone 5 peak at 5
 dB at [(np.float64(3.2), np.float64(0.01)), (np.float64(3.35), np.float64(0.43)), (np.float64(3.5), np.float64(3.55)), (np.float64(3.65), np.float64(5.79)), (np.float64(3.8), np.float64(5.96)), (np.float64(3.95), np.float64(4.62)), (np.float64(4.1), np.float64(1.14)), (np.float64(4.25), np.float64(0.0))] expected plateau 6.02
tone 10 peak at 10
 dB at [(np.float64(3.2), np.float64(-0.0)), (np.float64(3.35), np.float64(-0.0)), (np.float64(3.5), np.float64(3.49)), (np.float64(3.65), np.float64(6.02)), (np.float64(3.8), np.float64(6.02)), (np.float64(3.95), np.float64(5.41)), (np.float64(4.1), np.float64(0.13)), (np.float64(4.25), np.float64(-0.0))] expected plateau 6.02
wavelet ratio spread (should be ~0) 0.02367216898333968
anova [0.06069116 0.03810612] 0.060691157132561104 0.03810611780511781
ERP contra should be negative (-10*?): {('stick', 'ipsi'): np.float64(0.0), ('stick', 'contra'): np.float64(-10.0), ('avatar', 'ipsi'): np.float64(0.0), ('avatar', 'contra'): np.float64(-10.0)}
family-wise false positives, own tail P<.025 / <.05: 0.06 0.12666666666666668 n 150
injected neg -1 0.001996007984031936 15 [5 6 7 8 9]
family-wise false positives, own tail P<.025 / <.05: 0.03333333333333333 0.06666666666666667 n 150
injected neg -1 0.001996007984031936 15 [5 6 7 8 9]
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

**Agent**

**Verifier report, round 1: doi:10.1093/scan/nsab123, OPENNEURO:ds003702 v1.0.2**

The claims file has 30 claims. My outcomes are 24 reproduced, 4 partially reproduced, 2 not reproduced and 0 blocked. Cluster P values are first-seed values of the cluster's own tail, not doubled.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| fig2a-location-no-cue-type-effect | reproduced | Cell 21: p = .332; means .8932 and .9034, within tolerance. |
| fig2a-location-no-validity-effect | reproduced | Cell 21: p = .512; means .8965 and .9001, within tolerance. |
| fig2a-location-interaction | reproduced | Cell 21: F = 8.68, p = .005. Valid minus invalid is +.0066 social and -.0138 non-social, the printed direction. |
| fig2a-location-social-no-validity-effect | reproduced | Cell 21: p = .349; means .8965 and .8899, within tolerance. |
| fig2a-location-nonsocial-worse-valid | reproduced | Cell 21: t = -2.287, p = .027; means .8965 and .9103, within tolerance. |
| fig2b-status-no-cue-type-effect | reproduced | Cell 23: p = .859; means .6735 and .6753, within tolerance. |
| fig2b-status-better-valid | reproduced | Cell 23: F = 5.96, p = .018; means .6848 and .6640, within tolerance. |
| fig2b-status-no-interaction | reproduced | Cell 23: p = .687. |
| supp-location-rt-no-effects | partially_reproduced | Cell 25, reading (a), the mean: no effect (p = .42, .93, .33), but all four means are 1.18 to 1.21 s against about 1.03 s printed. Reading (b), the median, gives 1.029, 1.033, 1.027 and 1.034 s. The criterion judges under (a). |
| supp-status-rt-no-effects | partially_reproduced | Cell 26, reading (a): no effect (p = .19, .63, .38), but the means are 1.65 to 1.70 s, outside tolerance. The median gives all four printed means within tolerance. |
| fig2c-exp2-better-valid | reproduced | Cell 28: F = 33.33; means .6263 and .5816, within tolerance; valid is higher for both cues. |
| supp-exp2-no-cue-type-or-interaction | reproduced | Cell 28: p = .111 and .108; means .5975 and .6104, within tolerance. |
| fig3-encoding-theta-up-alpha-down | partially_reproduced | Cell 34: alpha is below 0 dB in both sets for both cues. Theta is above 0 only posteriorly (+.12, +.20 dB); the anterior means are -.03 and -.06 dB. Theta therefore fails under reading (b), and under (a) if both sets must show it. Only one band holds. |
| fig4a-cue-shift-theta-lower-social | reproduced | Cell 36: P = .0206 pooled and .0222 for the mean of averages, 3.30 to 3.50 s, social lower. Cluster means are below 0 dB for both cues (-.78, -.13). |
| cue-shift-alpha-no-difference | reproduced | Cell 38: smallest P is .083 pooled and .068 for the mean of averages. Alpha is -.86 and -.82 dB. |
| eye-contact-no-difference | reproduced | Cell 39: smallest alpha P is .078; no theta cluster forms. |
| fig4b-encoding-theta-social-lower-valid | reproduced | Cell 41: P = .0122 (.0072 to .0122 over seeds), valid lower (+.05 against +.98 dB). |
| fig4b-encoding-theta-nonsocial-higher-valid | reproduced, fragile | Cell 42: P = .0432 (.0432 to .0476), valid higher (+.38 against -.30 dB). This holds only with one-tail P against .05 (problem 1). |
| encoding-theta-interaction-all-electrodes | reproduced | Cell 46: smallest P is .117, above the printed bound of .10. |
| encoding-theta-topography | reproduced | Cell 44: social has 8 time points and 40 electrodes; non-social has 3 and 8, all in the posterior list. It depends on the fragile claim above. |
| encoding-theta-interaction-occipital | reproduced | Cell 47: P = .030, .023 and .006 for readings (a), (b) and (c), non-social higher. Readings (b) and (c) also pass at .025. |
| fig4c-encoding-alpha-social-lower-valid | reproduced | Cell 49: P = .0004 (at most .0014), valid lower. |
| fig4c-encoding-alpha-nonsocial-lower-valid | reproduced | Cell 50: P = .0004 (at most .0010), valid lower. |
| encoding-alpha-no-interaction | reproduced | Cell 51: smallest P is .141 to .199. That meets the criterion but is below the printed bound (P > .20). |
| probe-no-validity-effect | reproduced | Cell 53: smallest P over the four tests is .114. All trials have values from 5 to 6 s. |
| supp-edan-absent | partially_reproduced | Cell 56, time zero 3.0 s: laterality p = .64 and .47, interaction p = .13 and .11. Cue type is very strong (F = 62.6 and 65.2). |
| supp-adan-cue-type | not_reproduced | Cell 57, 3.0 s: significant in the opposite direction (gaze +.45, stick -.02 uV, p = .0003), under both trial readings. |
| supp-adan-laterality-reversed | not_reproduced | Cell 57, 3.0 s: ipsilateral is more positive (+1.36 against -.93 uV, F = 73.5), under both trial readings. |
| supp-adan-no-interaction | reproduced | Cell 57, 3.0 s: p = .46 and .49. With time zero at 2.5 s it would fail (p = .036 and .031). |
| table1-avatars-humanlike | reproduced | Cell 30: all six means match; p < 1e-10 on all three scales under both test readings. |

## B. Problems

1. **[affects a conclusion] Tail of the cluster P (cells 0 and 42, `cluster_test`).**
   - The notebook holds one-tail P against .05 and states this as an assumption. The non-social theta effect depends on it, and so does the topography claim. At .025 per tail, which the notebook says the script's `cfg.alpha` sets, P = .043 fails.
   - I think the assumption is reasonable as the paper's reading. The undoubled values (.0122, .0432, .0206) closely match the printed .012, .044 and .023.
   - It is not a two-sided 5% test. In my null simulations of `cluster_test` (300 data sets), about 10% passed at .05 and about 5% at .025. The write-up should say so.

2. **[affects a conclusion] Neighbour settings for the same claim (cells 31 and 42).**
   - With no minimum of neighbours, reading (a) of E4, the non-social effect gives P = .068. The notebook follows the script's minimum of 2, as the claims file directs.
   - The deposited `neighbours.mat` gives PO5 and PO6 no neighbours, yet the paper's own cluster lists both. The deposited file is therefore probably not the one used. The notebook discloses this and runs a variant (P = .030).

3. **[affects a conclusion] Reaction-time criterion (claims file; cells 25 and 26).** The claims file judges on the mean because the paper mentions no median. The printed means and s.d. match per-participant medians and not means. Under reading (b) both claims would be reproduced. The mismatch looks like an unreported summary choice in the paper, and the note should say so.

4. **[affects a conclusion] Time zero of the paper's ERP (cells 56 to 58).**
   - The supplement states a baseline before the cue shift, which is 3.0 s, so judging at 3.0 s is right.
   - Supplementary Figure 5, which I viewed, has its peak near 1500 ms and its stick trough near 780 ms. That matches the notebook's 2.5 s curves and not its 3.0 s curves. The paper's ERP windows therefore very probably fell 500 ms too early, before the shift.
   - The 2.5 s variant restores the direction of both ADAN main effects. It does not match fully: laterality F is 25 to 34 against 63.7, and the interaction is significant.
   - The 2.5 s variant was chosen after comparison with the paper's results. It should stay a variant.

5. **[does not affect a conclusion] Filter leakage (cells 15 and 16).** The two-pass filter spreads item-evoked eye signals back before 3.5 s. The authors' cleaned epochs differ by validity at 3.3 to 3.5 s (p = 7e-7). The ADAN window therefore contains ocular and post-item signal, and the ADAN results should not be read as attention effects.

6. **[does not affect a conclusion] Wavelet smear (`wavelet_matrix`, cell 36).** At 3 Hz the kernel reaches ±0.48 s. The cue-shift theta cluster at 3.30 to 3.50 s therefore includes activity after item onset. The paper's method has the same limit.

7. **[does not affect a conclusion] Wrong condition codes (cell 9).** Seven first stick trials have a wrong condition code in the EEG, and three of them have the wrong validity. They are reported, but no corrected run is shown. One trial in each of three participants is negligible.

8. **[does not affect a conclusion] Truncated blocks (cell 10).** Subs 02, 07 and 36 have cut-off blocks, and sub-20 has a trial with s.d. 322 uV. All are kept, as in the authors' 47. No run without them is shown.

9. **[does not affect a conclusion] Cue direction (cell 7).** The EEG direction column is not compared directly with the behaviour table's `Gaze`. The dataset README defines the column as the code uses it, and the eye signal in cell 15 supports the labels.

**Checks that passed**
- `wavelet_matrix` and `decibel` recover synthetic tones and a 6 dB step.
- `anova_2x2` matches a direct sum-of-squares calculation.
- `erp_means` assigns ipsilateral and contralateral correctly.
- `cluster_test` finds an injected cluster with the right sign and electrodes.
- Every reported result derives from loaded data. Printed values are typed in only for comparison.
- There is no training and test split, so leakage does not arise. The paper states no chance level for a selection.

**Blocked claims:** the notebook blocks none, and I agree. The archive's file list shows 502 files, 47 `data_ica.mat` files, 98 trial tables and the `code/` scripts, as the notebook says.

I found no place where the claims file misreads the paper. Problem 3 concerns a choice the paper leaves open.

## C. What I could not check

- **What the authors' scripts say.** I saw only their names and sizes. The settings attributed to them are unconfirmed: `cfg.alpha = 0.025`, `nonparametric_common`, `minnbchan = 2`, pooling of trials, and the 19 occipital electrodes. Printing the relevant script lines would settle this.
- **The ERP time zero in the authors' code.** Printing any ERP or `ft_timelockbaseline` lines, or stating that there are none, would confirm or refute problem 4.
- **Agreement with FieldTrip itself.** I tested the reimplementation on synthetic data only. One participant's power or one cluster test run in FieldTrip would let me compare.
- **Effect of the three miscoded trials, the truncated participants and the high-variance trials.** The four encoding tests rerun without them would show it.
- **The OSF inputs.** I did not download them. I relied on the checksum test in `read_osf` and the printed output. Printing the ratings read-me would confirm the scale items in cell 30.
- **The main-text figure images.** They were not supplied, so Figures 2 to 4 were checked from their legends only.

## End of run

18 turns, 3 minutes, $1.38 at API prices, result: success.
