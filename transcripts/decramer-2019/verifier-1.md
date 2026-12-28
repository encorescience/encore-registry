# decramer-2019 · verifier-1 · run 52152160661

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; ls docs docs/archives 2>/dev/null
```

```
Exit code 2
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 18:33 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 18:33 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 27 18:56 ./.env
-rw-r--r-- 1 runner runner       0 Dec 27 18:56 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 27 18:56 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 27 18:56 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 27 18:56 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 27 18:56 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 27 18:56 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 27 18:56 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 18:33 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 18:33 ./.github
-rw-r--r-- 1 runner runner       0 Dec 27 18:56 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 18:33 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 18:33 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 27 18:56 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 18:33 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 18:33 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 27 18:33 ./.vscode
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat loc_arrays.py; python3 - <<'E'
import json
nb=json.load(open('reproduce_decramer_2019.ipynb'))
for i,c in enumerate(nb['cells']):
    print(i,c['cell_type'],len(''.join(c['source'])), sum(len(json.dumps(o.get('text',''))) for o in c.get('outputs',[])))
E
```

**Agent calls Bash**

```bash
head -c 48000 decramer-2019.yaml
```

```
"""Loading and measures for DRYAD:qd4vd71 (Decramer et al. 2019), version 38603.

The files are read in place from the directory where the registry stages a Dryad version
(docs/archives/dryad.md), into memory. They hold figure values, not trials.

Where the parameters come from:
- HIGH_GAMMA, 80 to 120 Hz: the claims file (Methods, LFP analysis).
- WINDOWS, 0 to 400 ms and 50 to 300 ms after onset: the two readings of the claims file.
- Rows of the spectra are taken as 1 to 120 Hz in steps of 1 Hz. ASSUMPTION: the files give no
  frequency axis. There are 120 rows and the paper's high-gamma band ends at 120 Hz.
- ONSET, the sample of stimulus onset: ASSUMPTION, derived from the data. Power was divided by its mean
  in the interval before onset (Methods, LFP analysis), so the mean over that interval is exactly 1. In
  patient 1 it is exactly 1 over samples 0 to 199 and in patient 2 over samples 0 to 99, at 1,000 Hz.
- BANDS below 80 Hz: the conventional limits, a standard choice; the paper names no lower bands.
- LOWEST, 4 Hz: ASSUMPTION. The Methods exclude the lowest frequencies without a limit.
- Permutations: 1,000 in the paper. 10,000 here where a Bonferroni level needs a finer p.
"""
import hashlib
import io
import warnings
[... 321 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48001 decramer-2019.yaml
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/eaeaf6d0-dd31-4906-aec3-7a2baf73f9b3/tool-results/bbahtxa2a.txt

Preview (first 2KB):
# Claims for Decramer, Premereur, Uytterhoeven, Van Paesschen, van Loon, Janssen & Theys (2019),
# PLoS Biology, "Single-cell selectivity and functional architecture of human lateral occipital
# complex". Data in DRYAD:qd4vd71.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md. The dataset's files were not opened.
#
# Text read: the version of record, full text from PubMed Central (PMC6759181, JATS flattened),
# with its Methods and the legends of S1 to S4 Fig, which are the whole supplement. The formula
# for d' was also read in the publisher's XML, and Figures 2, 3, 5, 6, 7, 8 and 9 were viewed on
# the publisher's site for axes and conventions only. No expected value was measured from a figure.
# The check of 2026-12-27 viewed Figures 2, 3, 5, 6, 7 and 8 again, and read by eye the marks of
# Figure 7A and the ratio in Figure 6D that are noted below; neither is an expected value.
#
# Code: the paper links to none. It says only "custom-written Matlab (MathWorks, MA) software",
# with SPM12, FieldTrip and Plexon Offline Sorter 4. So every choice the text omits stays open.
#
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (46.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/eaeaf6d0-dd31-4906-aec3-7a2baf73f9b3/tool-results/bvr3e2sxi.txt

Preview (first 2KB):
gression"
    ci:
      level: 0.95
      low: 0.082
      high: 0.1018
  - about: "slope, scrambled lines, patient 2"
    test: "linear regression"
    ci:
      level: 0.95
      low: -0.0043
      high: 0.0034
  depends_on:
  - high-gamma-channels-prefer-intact
  expected:
  - quantity: "regression slope, high-gamma, shapes, patient 1"
    value: 0.1015
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 65000
```

Result: not kept, because it reads the paper's text.

**Agent**

Read in chunks.

**Agent calls Read**

```json
{
 "file_path": "decramer-2019.yaml",
 "allow_large": true
}
```

```
1	# Claims for Decramer, Premereur, Uytterhoeven, Van Paesschen, van Loon, Janssen & Theys (2019),
2	# PLoS Biology, "Single-cell selectivity and functional architecture of human lateral occipital
3	# complex". Data in DRYAD:qd4vd71.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-27, protocol as stated in docs/protocol.md. The dataset's files were not opened.
6	#
7	# Text read: the version of record, full text from PubMed Central (PMC6759181, JATS flattened),
8	# with its Methods and the legends of S1 to S4 Fig, which are the whole supplement. The formula
9	# for d' was also read in the publisher's XML, and Figures 2, 3, 5, 6, 7, 8 and 9 were viewed on
10	# the publisher's site for axes and conventions only. No expected value was measured from a figure.
11	# The check of 2026-12-27 viewed Figures 2, 3, 5, 6, 7 and 8 again, and read by eye the marks of
12	# Figure 7A and the ratio in Figure 6D that are noted below; neither is an expected value.
13	#
14	# Code: the paper links to none. It says only "custom-written Matlab (MathWorks, MA) software",
15	# with SPM12, FieldTrip and Plexon Offline Sorter 4. So every choice the text omits stays open.
16	#
17	# Data the paper used: two patients with refractory epilepsy, each with one 96-channel Utah array
18	# (4 x 4 mm, 400 micron spacing). Patient 1, 28-year-old female, right LOC, MNI 55, -71, 1;
19	# patient 2, 44-year-old male, left LOC, MNI -55, -77, 6.
20	#   - LOC localizer: 20 shapes, 20 line drawings and scrambled versions of each, 8.5 degrees,
[... 1661 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pbio.3000280.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os
nb=json.load(open('reproduce_decramer_2019.ipynb'))
n=0
for part,(a,b) in enumerate([(0,18),(18,34),(34,54),(54,73)]):
    s=''
    for i in range(a,b):
        c=nb['cells'][i]
        s+=f"\n=== {i} {c['cell_type']}\n"+''.join(c['source'])+'\n'
        for o in c.get('outputs',[]):
            if 'text' in o: s+='--- out\n'+''.join(o['text'])
            elif 'data' in o:
                s+='--- data '+str(list(o['data']))+'\n'+''.join(o['data'].get('text/plain',''))[:6000]+'\n'
                if 'image/png' in o['data']:
                    import base64
                    open(f'{os.environ["TMPDIR"]}/f{i}.png','wb').write(base64.b64decode(o['data']['image/png']))
            else: s+='--- '+json.dumps(o)[:1500]
    open(f'{os.environ["TMPDIR"]}/p{part}.txt','w').write(s); print(len(s))
print(os.environ['TMPDIR'])
E
```

```
29373
19171
21728
17378
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p0.txt",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p1.txt",
 "allow_large": true
}
```

```
1	
2	=== 18 markdown
3	**Which points the paper regressed.** The Methods do not say whether Table 2's regressions used every channel's response or
4	the 20 means over channels. The 20 deposited means give the printed slopes and intervals, so the paper regressed the means. This
5	is the claims file's reading (b), and is the only one these files allow.
6	
7	The rows that differ include the ones the claims file suspected of being misprinted. The means give -0.0047 to 0.0028 for the
8	single-unit scrambled lines (printed -0.289 to -0.0047), -0.0028 (-0.0056 to 0.0000) for the multi-unit scrambled lines of patient
9	1 (printed 0.1483, -0.0028 to -0.0056) and 0.0070 for the multi-unit neighbors of patient 2, lines (printed 0.0007).
10	
11	=== 19 markdown
12	## fig3-broadband-response
13	
14	> On average, we observed a broad-band response after stimulus onset in all 4 conditions (permutation test, p < 0.01, corrected
15	> for multiple comparisons)
16	
17	Per channel, power is compared with its baseline of 1. The permutation test swaps the labels "response" and "baseline" within
18	channels. The channels are those in the files (163 and 268, close to the paper's 164 and 269 responsive ones). Reading (a): a
19	significant increase at some time in every band, over 5 bands and 8 bins of 50 ms (40 tests per condition). Reading (b): the mean
20	over 4 to 120 Hz and 0 to 400 ms, one test per condition, corrected over the 4 conditions.
[... 263 more lines not kept]
```

```
1	
2	=== 0 markdown
3	# Reproducing Decramer et al. (2019) from DRYAD:qd4vd71
4	
5	**Paper.** Decramer T, Premereur E, Uytterhoeven M, Van Paesschen W, van Loon J, Janssen P, Theys T (2019).
6	Single-cell selectivity and functional architecture of human lateral occipital complex. *PLoS Biology*.
7	[doi:10.1371/journal.pbio.3000280](https://doi.org/10.1371/journal.pbio.3000280). The claims file was written from the
8	version of record (PMC6759181).
9	
10	**Dataset.** [DRYAD:qd4vd71](https://doi.org/10.5061/dryad.qd4vd71), version id 38603. The paper cites the DOI and no
11	version. This is the only published version. The files are read in place, where the registry stages them; their MD5
12	digests, the ones Dryad lists, and their SHA-256 are printed below.
13	
14	**What the dataset is.** The values behind the figures: averages over units, channels or trials. It has no spike times,
15	no LFP traces, no single trials and no values per single unit. So 14 of the paper's 41 claims can be
16	tested and 27 are blocked.
17	
18	| Claim | Here |
19	|---|---|
20	| `fig1-array-in-loc` | blocked: metadata insufficient |
[... 419 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p2.txt",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p3.txt",
 "allow_large": true
}
```

```
1	
2	=== 34 markdown
3	### fig6ab-mua-ranking
4	
5	> The results were highly similar for the MUA responses in both patients (N = 46, Fig 6A and 6B and S2 Fig)
6	
7	=== 35 code
8	show({("Pt1", "MUA", "shapes", "intact"): (0.049, 0.0042), ("Pt2", "MUA", "shapes", "intact"): (0.0623, 0.0062),
9	      ("Pt1", "MUA", "lines", "intact"): (0.0468, 0.0037), ("Pt2", "MUA", "lines", "intact"): (0.0469, 0.0037)})
10	--- out
11	         curve                     slope         expected  within                   scrambled  intervals apart                difference
12	Pt1 MUA shapes 0.0489 (0.0448 to 0.0531)  0.049 +- 0.0042    True -0.0026 (-0.0064 to 0.0011)             True 0.0516 (0.0462 to 0.0570)
13	Pt2 MUA shapes 0.0623 (0.0561 to 0.0685) 0.0623 +- 0.0062    True -0.0005 (-0.0098 to 0.0087)             True 0.0628 (0.0521 to 0.0736)
14	 Pt1 MUA lines 0.0468 (0.0431 to 0.0505) 0.0468 +- 0.0037    True -0.0028 (-0.0056 to 0.0000)             True 0.0496 (0.0451 to 0.0541)
15	 Pt2 MUA lines 0.0469 (0.0432 to 0.0506) 0.0469 +- 0.0037    True  0.0073 (-0.0047 to 0.0194)             True 0.0396 (0.0274 to 0.0517)
16	
17	=== 36 markdown
18	### fig6cd-high-gamma-ranking
19	
20	> The most effective intact shape elicited 3 to 4 times more high-gamma activity than the least-preferred shape ... and no
[... 254 more lines not kept]
```

```
1	
2	=== 54 markdown
3	The latencies of the example of Figure 2A are 125 ms, as the paper says. Its d' and the permutation tests, which the criterion also
4	requires, need single trials.
5	
6	=== 55 code
7	curves8 = {s: np.array([st["example", d, s] for d in (1, 2, 3)]) for s in ("convex", "concave")}
8	for w, q in {"50-300 ms": (tb > 50) & (tb < 300), "0-800 ms": tb > 0}.items():
9	    print(w, "| convex by depth", curves8["convex"][:, q].mean(1).round(2), "| concave", curves8["concave"][:, q].mean(1).round(2),
10	          "| convex higher", (curves8["convex"][:, q].mean(1) > curves8["concave"][:, q].mean(1)))
11	mean = curves8["convex"].mean(0)
12	print("convex, mean over depths, bins centered on", tb[:12], "\n", mean[:12].round(1), "| highest bin", tb[mean.argmax()], "ms; by depth", tb[curves8["convex"].argmax(1)])
13	--- out
14	50-300 ms | convex by depth [5.6  8.53 1.83] | concave [1.94 2.03 2.69] | convex higher [ True  True False]
15	0-800 ms | convex by depth [8.65 8.93 6.82] | concave [2.04 3.98 3.67] | convex higher [ True  True  True]
16	convex, mean over depths, bins centered on [ 25  75 125 175 225 275 325 375 425 475 525 575] 
17	 [-1.7 -0.6  2.1  3.9  7.1 14.1 11.2 12.1 10.5 10.7 13.4 11.3] | highest bin 275 ms; by depth [525 275 575]
18	
19	=== 56 markdown
20	The convex response of this unit is highest in the bin centered on 275 ms when averaged over depths. It is higher than the concave
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
ls $TMPDIR; for u in "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.qd4vd71" "https://datadryad.org/api/v2/versions/38603/files?per_page=100"; do curl -sS -m 60 "$u" | python3 -m json.tool | head -150; done
```

```
-home-runner-work--temp
-home-runner-work--temp-work
bash-edit-diff
f21.png
f27.png
p0.txt
p1.txt
p2.txt
p3.txt
plugin-tool-staging
{
    "_links": {
        "self": {
            "href": "/api/v2/datasets/doi%3A10.5061%2Fdryad.qd4vd71"
        },
        "stash:versions": {
            "href": "/api/v2/datasets/doi%3A10.5061%2Fdryad.qd4vd71/versions"
        },
        "stash:version": {
            "href": "/api/v2/versions/38603"
[... 258 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f21.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
curl -sS -m 60 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.qd4vd71/versions" | python3 -c "
import json,sys
for v in json.load(sys.stdin)['_embedded']['stash:versions']: print({k:v.get(k) for k in ('versionNumber','versionStatus','curationStatus','versionChanges','publicationDate','lastModificationDate')},v['_links']['self'])"
grep -c '^- id:' decramer-2019.yaml
python3 - <<'E'
import json
nb=json.load(open('reproduce_decramer_2019.ipynb'))
s=''.join(nb['cells'][0]['source'])
print(s.count('| tested |'),s.count('| blocked:'))
E
python3 -c "import nibabel,openpyxl,scipy,numpy;print('ok')"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys,types,os
for n in ('nibabel','openpyxl'):
    try: __import__(n)
    except ImportError: sys.modules[n]=types.ModuleType(n)
sys.path.insert(0,'
import numpy as np
import loc_arrays as la
rng=np.random.default_rng(0)
# sign flip null calibration and power
ps=[];pm=[]
for i in range(300):
    a,b=la.sign_flip(rng.normal(size=(40,5)),rng,1000); ps.append(a[0]); pm.append(b.min())
print('signflip null FPR',np.mean(np.array(ps)<.05),'FWER max',np.mean(np.array(pm)<.05), 'effect',la.sign_flip(rng.normal(1,1,(40,1)),rng,1000))
y=0.05*np.arange(1,21)+rng.normal(0,.05,20)
print('slope',la.slope(y),'diff',la.slope_difference(y,y-0.05*np.arange(1,21)))
print('rank',la.rank_at(np.arange(1,21.),10))
t=np.arange(-175,476,50.); ab=np.zeros(14,bool); ab[[0,1,6,8,9]]=True; print('first',la.first_of_two(ab,t))
print('band', la.band_window(np.ones((120,502,3)),'Pt2'))
# rf area: linear ramp & gaussian blob
gx=np.linspace(-25,25,5);gy=np.linspace(-15,15,5);X,Y=np.meshgrid(gx,gy)
for how in('linear','cubic','nearest'):
    print(how,'ramp(half=750)',la.rf_area((X+25)/50,how,'centers'),'gauss sig12 (true %.0f)'%(np.pi*2*np.log(2)*144),la.rf_area(np.exp(-(X**2+Y**2)/288),how,'centers'))
# bias of baseline-normalised power under NO response
fs=1000
def sim(expo,base,pre,ntr=400,foi=(5,10,20,50,80,100,120)):
    N=2048; f=np.fft.rfftfreq(N,1/fs); amp=np.zeros_like(f); amp[1:]=f[1:]**(-expo/2)
    r={}
    X=np.fft.irfft(amp*(rng.normal(size=(ntr,len(f)))+1j*rng.normal(size=(ntr,len(f)))),N)
    for fo in foi:
        s=7/(2*np.pi*fo); tt=np.arange(-4*s,4*s,1/fs); w=np.exp(2j*np.pi*fo*tt-tt**2/2/s**2)
        L=N+len(w); P=np.abs(np.fft.ifft(np.fft.fft(X,L,axis=1)*np.fft.fft(w,L),axis=1))**2
        P=P[:,len(w)//2:len(w)//2+N]; o=1000
        b=P[:,o-pre:o].mean(1,keepdims=True); q=(P[:,o:o+400]/b).mean(1)
        r[fo]=round(float(q.mean()),2)
    return r
for e in(0,2):
    print('exponent',e,'100ms base',sim(e,1,100),'200ms',sim(e,1,200))
E
python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 6, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls /usr/bin/python3* ~/.venv 2>/dev/null; which -a python3 uv conda pip; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy nibabel openpyxl 2>&1 | tail -3; $TMPDIR/v/bin/python $TMPDIR/t.py
```

```
/usr/bin/python3
/usr/bin/python3-config
/usr/bin/python3.14
/usr/bin/python3.14-config
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/usr/bin/pip
/bin/pip

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
signflip null FPR 0.04666666666666667 FWER max 0.043333333333333335 effect (array([0.000999]), array([0.000999]))
slope (np.float64(0.046541217762209076), np.float64(0.04246265382222586), np.float64(0.05061978170219229)) diff (np.float64(0.05000000000000001), np.float64(0.04443198474763747), np.float64(0.05556801525236255))
rank (10, 10)
first 225.0
band [1. 1. 1.]
linear ramp(half=750) 750.0 gauss sig12 (true 627) 583.36
[... 4 more lines not kept]
```

**Agent**

## A. Outcomes

The claims file has 41 claims. The notebook tests 14 and blocks 27. My tally:

| Outcome | Claims |
|---|---|
| reproduced | 10 |
| partially_reproduced | 2 |
| not_reproduced | 2 |
| blocked | 27 |

**Tested claims**

| Claim | My outcome | Reason |
|---|---|---|
| mua-selectivity-latency | reproduced | Reading (b), pooled stimuli, gives 125 ms in both patients and combined (cell 25). Shapes alone gives 75 or 175 ms at bin centers. The SE is over channels, not over trials as the claims file says. |
| fig3-broadband-response | reproduced | 5/5 bands are significant in all 8 patient-by-condition cells under all three corrections, and so is the 4–120 Hz mean (cell 20). The low-frequency part is weak evidence (problem 1). |
| fig3-high-gamma-average | reproduced | Intact exceeds scrambled in all four comparisons and both windows, p = 0.000999 with 1,000 permutations and 0.0001 with 10,000 (cell 23). Only channel-mean label swapping could be run. |
| fig5-sua-ranking | reproduced | Slopes are 0.0404 and 0.0443, both within tolerance. Intervals are apart from the scrambled ones (cell 29). |
| fig5-half-maximum-rank | reproduced | The nearest rank is 17 for shapes and 16 for lines. The response at rank 1 is -0.390 for shapes (cell 31). |
| fig5-scrambled-no-tuning | reproduced | Both intervals include zero: -0.0058 to 0.0042 and -0.0047 to 0.0028 (cell 33). This uses the 20 means, not the per-channel points the criterion names. |
| fig6ab-mua-ranking | reproduced | All four slopes are within tolerance and all intervals are apart (cell 35). |
| fig6cd-high-gamma-ranking | reproduced | All four slopes are within tolerance and all intervals are apart. Patient 2 shapes is 0.0896 against 0.0892 (cell 37). |
| fig6cd-high-gamma-range | partially_reproduced | Patient 1 passes: ratio 3.41 and rank 14 under (b). Patient 2 has ratio 2.63, below 2.7, and ranks 10–12 under (b) and (c) (cell 39). |
| fig6cd-scrambled-no-tuning | not_reproduced | Patient 1's interval (-0.0129 to -0.0025) excludes zero (cell 41). It matches Table 2, so the paper's sentence and its table disagree. The slope is negative, so there is no tuning in the direction of the ranking. |
| fig6-shape-preference-clustered | reproduced | All four neighbor slopes for shapes are within tolerance, and intervals are apart from the center slopes (cell 43). |
| fig7a-rf-size | not_reproduced | The paper's rule gives means of 164–258 deg² against 473 ± 47.3, under all 12 combinations (cell 47). Reading (b), all responsive units, cannot be run. |
| fig7-average-rf-bilateral | reproduced | This holds only under the lenient fovea reading (b). The single-unit fovea is at 0.08 of the maximum, but the midline position next to it and 2 ipsilateral positions pass. Both high-gamma maps pass 25/25 positions, which is trivial (cells 45, 49). |
| fig8c-selectivity-across-depth | partially_reproduced | Reading (a) holds at all depths for both signals and both windows (cell 51). Reading (b), p < 0.05, cannot be tested. |

**Blocked claims**

I checked the archive through the Dryad API. Version 38603 is the only version listed and has three files. Their MD5 digests match cell 3. The README and the array shapes in cell 5 show no trials, no per-unit tables, no behavior and no CT.

| Claim | My outcome | Can any part be tested? |
|---|---|---|
| fig1-array-in-loc | blocked, metadata_insufficient | T maps and anatomy exist, but there is no CT or MNI transform. A registered position is off by millimeters, and the nearest suprathreshold voxel is 1.6–3.5 mm away. |
| fig8b-array-near-stereo-activation | blocked, metadata_insufficient | As above. Patient 1's map is also labeled as an interaction. |
| fig2a-example-neuron | blocked, data_missing | Yes, the latencies. The named unit gives 125 ms for both (cell 53). d' and the tests need trials. |
| fig8c-example-neuron | blocked, data_missing | Yes, direction and peak. The peak bin is 275 ms. Convex is higher at all depths over 0–800 ms, but not at depth 3 over 50–300 ms (cell 55). |
| fig8d-example-channel | blocked, data_missing | Yes, the first half. Convex is higher at each depth (cell 57). |
| 3d-latencies | blocked, data_missing | Partly bounded (problem 5). |
| fig2cd-mua-average | blocked, data_missing | Direction only. The bounds do not settle p < 0.001 (cell 59). |
| high-gamma-responsive, high-gamma-channels-prefer-intact, low-frequencies-less-selective | blocked, data_missing | Direction per channel only (cell 61). No trial variance, so no test or d'. |
| high-gamma-3d-selective, fig9-3d-preference-clustered | blocked, data_missing | Only a d' map and 14 and 11 unlabeled traces. No ANOVA or responsive count is possible. |
| rf-preferred-hemifield, rf-bilateral-units | blocked, data_missing | Only the 4 example maps and one average exist. |
| fig2b-responsive-units, fig2b-half-prefer-intact, sua-response-latency, sua-selectivity-latency, fig2cd-mua-prefer-intact | blocked, data_missing | No. |
| shape-selective-sua-mua, fig4-example-neuron, high-gamma-shape-selective | blocked, data_missing | No. |
| high-gamma-scrambling-clustered, mua-scrambling-clustered, fig8c-3d-selective-units, fig8c-mua-convex, stereo-behavior | blocked, data_missing | No. |

## B. Problems

1. **[affects a conclusion] Biased null in the broad-band test (cell 20, `sign_flip` against 1).**
   - Power is divided by the baseline per trial and then averaged, so its expected value exceeds 1 even with no response.
   - I simulated noise with no response, using 7-cycle Morlet wavelets and a 0–400 ms window. A 100 ms baseline gave about 2.4–3.4 at 5 Hz, 2.8–2.9 at 10 Hz and 1.2–1.4 at 80–120 Hz. A 200 ms baseline gave about 1.8–2.4 at 5–10 Hz and 1.1–1.2 at 80–120 Hz.
   - The theta, alpha and some beta results (patient 1 alpha peaks at 2.1–3.1) are therefore not clear evidence of a response. "100% of channels > 1" is not either.
   - High gamma (peaks of 1.65–3.5) is mostly well above the simulated bias.
   - The outcome under the criterion stands, because this is the paper's own normalization. The conclusion needs the caveat, and the notebook does not mention it.

2. **[affects a conclusion] Wrong statement about grid orientation (cell 46).**
   - The notebook says left/right orientation "does not affect the claims below". It does for the average single-unit map, which has 2/10 ipsilateral and 0/10 contralateral positions above half.
   - Flipping the columns would remove the ipsilateral response and make the claim partial.
   - The assumption looks right, because the claims file says Figure 7A marks two ipsilateral positions and the midline one below the fovea. The notebook should cite that instead.

3. **[does not affect a conclusion] Unused source discrepancy (cells 13, 25).** Patient 1's `lines_scr` differs from the workbook by up to 0.172 in the 100–150 ms bin, the bin that sets the 125 ms latency. By my estimate the workbook value could move patient 1's pooled latency to 175 ms. Patient 2 and the combined average should still give 125 ms. The workbook version was not run.

4. **[does not affect a conclusion] SE over channels (cells 14, 24).** That `se` is over channels is inferred, not documented. It departs from the claims file's trial-based SE. It is stated as an assumption and is reasonable, but the 125 ms result depends on pooling shapes and lines.

5. **[does not affect a conclusion] 3d-latencies bound is incomplete (cells 67–68).**
   - Selectivity is later than the response for every assumed SE, which is the criterion's partial condition. The notebook does not say so.
   - The bin-start reading is not shown. With an SE of 0.25 it would give 100 and 300 ms, which meets the criterion.
   - The claim stays blocked because the SE is unknown.

6. **[does not affect a conclusion] Channels are treated as independent (cells 20, 23).** There are 163 and 268 channels from 96-electrode arrays, so electrodes recur across sessions, and neighbors share signal. The p-values are too small as evidence. The criterion allows this reading.

7. **[does not affect a conclusion] Patient 2 channels 182–268 (cell 9).** Their first 100 samples do not average to 1 (off by up to 0.389). Onset at sample 100 is assumed for them, and no other window was searched. The split in cell 23 shows the same direction in both groups.

8. **[does not affect a conclusion] Baseline length (cell 9).** Patient 1's data are normalized over 200 ms, while the Methods say 100 ms. The notebook prints both facts but does not state the contradiction.

9. **[does not affect a conclusion] The ranking claims are mostly a recomputation.** The deposited 20-point curves are the ones behind Table 2, and 23 of 28 rows match it (cell 17). This confirms the paper's regression, not its selection, normalization or ranking. The rise of the ranked curves is also expected from using the same trials, as cell 26 says.

10. **[does not affect a conclusion] Unexplained mismatch (cell 17).** Patient 2's high-gamma neighbor slope for shapes is 0.0296, against 0.0285 in Table 2. It is within tolerance, but the text does not discuss it.

11. **[does not affect a conclusion] Trivial high-gamma RF test (cell 49).** Every position passes on normalized power. With power less 1, patient 1 has 0/10 ipsilateral positions at sigma 0. The criterion requires the notes to say this; I cannot see whether the removed text does.

12. **[does not affect a conclusion] Points in the claims file.** I found no misreading of the paper.
    - `fig5-scrambled-no-tuning` and `fig6cd-scrambled-no-tuning` require per-channel regression, but the data show the paper regressed the 20 means. The notebook's departure is justified.
    - The second fovea reading in `fig7-average-rf-bilateral` was added after viewing the figure, and it alone allows a full reproduction.

**Helper checks on synthetic input:**
- `sign_flip` had a false-positive rate of 0.047 and a family-wise rate of 0.043.
- `slope`, `slope_difference`, `rank_at`, `first_of_two` and `band_window` behaved as documented.
- `rf_area` returned the exact area of a ramp with linear and cubic interpolation. For a Gaussian of 627 deg² it gave 583 (linear), 628 (cubic) and 469 (nearest), so interpolation error cannot explain the gap to 473.

## C. What I could not check

- **Helpers that read the files.** I did not download the data, so parsing (`rankings`, `rf_maps`, `stereo_curves`) and `place_array` are checked only by reading and by their printed results. Printing the raw rows of each workbook would settle the parsing.
- **Low-frequency response in Figure 3.** This needs a null for the ratio bias, such as per-band time courses with pre-onset values, or a comparison with simulated noise.
- **Patient 1's latency with the workbook values.** This needs the workbook's `lines_scr` row and the latency recomputed from it.
- **Onset for patient 2's channels 182–268.** This needs their mean time course and a search for a window averaging exactly 1.
- **RF area with example 3 rescaled.** Its maximum is 1.741, not 1. Printing the four 5 × 5 maps would allow a check at a level of 0.5.
- **Array position.** The crosshair slices of Figures 1B and 8B could perhaps be matched to the deposited anatomy. The notebook did not try this. An overlay of the estimated position on those slices would help.

## End of run

18 turns, 2 minutes, $1.54 at API prices, result: success.
