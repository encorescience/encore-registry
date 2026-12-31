# ramirez-haro-2026 · verifier-1 · run 52645655656

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100 | xargs ls -la; cat docs/protocol.md | head -400
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 00:25 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 00:25 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 30 00:57 ./.env
-rw-r--r-- 1 runner runner       0 Dec 30 00:57 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 30 00:57 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 30 00:57 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 30 00:57 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 30 00:57 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 30 00:57 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 30 00:57 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 00:25 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 00:25 ./.github
-rw-r--r-- 1 runner runner       0 Dec 30 00:57 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 00:25 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 00:25 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 30 00:57 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 00:25 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 00:25 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 30 00:25 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 30 00:57 ./.yarnrc
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat ramirez-haro-2026.yaml
```

```
# Claims for Ramirez-Haro et al. (2026), "The neural processes of illusory occlusion in object
# recognition", Journal of Vision 26(8):4, doi:10.1167/jov.26.8.4, tested on OPENNEURO:ds009134.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The published article as served by PubMed Central (PMC13505799, JATS flattened),
# paper/10.1167-jov.26.8.4.txt, main text and Methods. It cites no supplement. No PDF was supplied, so the
# published figures were not seen, only their legends. The authors' notebook (below) holds
# drafts of Figures 3 and 4, which were looked at.
#
# Seen of the dataset: the sentences of its archive description quoted in
# papers/match/openneuro-ds009134.yaml, and that record's remark that it holds raw EEG (28 subject
# folders, 27 events files) and not the two online experiments. No data or file was opened.
#
# Data the paper used.
#   EEG experiment. 29 participants analysed (one more excluded for a technical error; the code names it
#   as subject 22). BioSemi, 64+2 electrodes, 2048 Hz. 360 stimuli, which are 90 grayscale object images
#   (30 objects, 3 exemplars each, in 10 categories, half biological) by partial or full image by aligned or
#   misaligned Kanizsa inducers. 200 ms on, 200 ms off, 24 sequences of 180 stimuli, 12 repetitions of each
#   stimulus. Two to eight targets per sequence (Kanizsa figures without an object) were counted by the
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt | tail -c +24000
```

**Agent calls Bash**

```bash
cat kanizsa_eeg.py
```

Result: not kept, because it reads the paper's text.

```
"""Load OpenNeuro ds009134 (snapshot 1.0.0), preprocess its EEG, decode it, and compute Bayes factors.

Where each parameter comes from. Letters are the shared methods in the opening comment of
claims/ramirez-haro-2026.yaml, which cites the paper (doi:10.1167/jov.26.8.4) and its code
(github.com/Almudena607/illusory-occlusion at 6749109915937bd66b5042d21cb221cf0eed0e22).

- Preprocessing (P): Methods, "EEG recording and preprocessing". Common average reference, 0.1 to 100 Hz,
  epochs of -100 to 800 ms, baseline -100 to 0 ms, then down-sampling to 1000 Hz. The order (reference,
  filter, epoch, resample), the 64 scalp channels and MNE's default filter and resampling settings
  are those of run_preprocess in eeg/data/functions.py.
- Labels (L): the file name in `stimpath`, as functions.py reads it.
- Decoding (D): Methods, "EEG decoding analyses", and functions.py. Linear discriminant analysis with equal
  priors at each sample, leaving one sequence out, balanced accuracy averaged over folds.
  The pooled covariance is solved directly, which gives the same classifier as scikit-learn's default (SVD)
  solver; `lda_check` compares the two. The average reference makes the 64 channels sum to zero, so one
  channel is dropped before solving; LDA does not change under an invertible linear map of the remaining 63.
- Smoothing (S): centered rolling mean of 10 samples, min_periods 1, from the paper's notebook.
- Bayes factors (B): Methods, "Statistical analysis", and statistics.R. Cauchy prior of width 0.707,
  truncated to the stated interval, against the point null.

[... 382 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
nb=json.load(open('reproduce_ramirez_haro_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print('=====',i,c['cell_type']);print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        t=''.join(o.get('text',[])) or ''.join(d.get('text/plain',[]))
        print('--- OUT',list(d));print(t[:9000])
" > $TMPDIR/nb.txt; wc -c $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
74430 /tmp/claude-1001/nb.txt
===== 0 markdown
# Reproducing Ramírez-Haro et al. (2026) from OpenNeuro ds009134

**Paper.** Ramírez-Haro A, Moerel D, Quek GL, Varlet M, Grootswagers T (2026). The neural processes of
illusory occlusion in object recognition. *Journal of Vision* 26(8):4.
[doi:10.1167/jov.26.8.4](https://doi.org/10.1167/jov.26.8.4). The claims file was written from the published
article as served by PubMed Central (PMC13505799), and from the authors' code
(`github.com/Almudena607/illusory-occlusion`, commit 6749109).

**Dataset.** [OpenNeuro ds009134](https://openneuro.org/datasets/ds009134/versions/1.0.0), snapshot 1.0.0,
doi:10.18112/openneuro.ds009134.v1.0.0. The paper cites no version. This is the only published snapshot, so
it is the one pinned. The `id` (checksum) of every file read is printed below.

**What the dataset holds.** Raw BioSemi EEG of the paper's EEG experiment: 28 recordings, 27 of them with an events
table, where the paper analyses 29 participants. One recording (sub-12) is cut short. The two online behavioral
experiments (Figure 2) are not in it.

No random numbers are drawn anywhere in this notebook.

[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb.txt | head -c 29000
```

```
1))
print("Subjects with a channel above 100 uV:", checks.index[checks["channel SD max uV"] > 100].tolist())
people = pd.read_csv(io.BytesIO(ke.get(files["participants.tsv"]["urls"][0])), sep="\t").set_index("participant_id")
for name, group in (("all 30 rows", people), ("without sub-22", people.drop("sub-22")), ("the 27 analysed here", people.loc[subjects])):
    print(f"{name}: age {group.age.mean():.1f} (SD {group.age.std():.1f}), {group.gender.value_counts().to_dict()}")
print("Paper, 29 participants: age 28.3 (SD 7.8), 23 female and 1 nonbinary")
--- OUT []
Channel SD over all epochs, uV: median over subjects of the median channel 10.0 ; largest channel per subject from 12.2 to 428.9
Subjects with a channel above 100 uV: ['sub-01', 'sub-20', 'sub-21', 'sub-24']
all 30 rows: age 27.9 (SD 8.1), {'Female': 23, 'Male': 6, 'Non-binary': 1}
without sub-22: age 28.2 (SD 8.0), {'Female': 22, 'Male': 6, 'Non-binary': 1}
the 27 analysed here: age 28.3 (SD 8.2), {'Female': 21, 'Male': 5, 'Non-binary': 1}
Paper, 29 participants: age 28.3 (SD 7.8), 23 female and 1 nonbinary

===== 11 markdown
Some recordings have a very noisy channel. The paper describes no artifact or channel rejection and its code has
none, so none is applied. The ages without sub-22 (28.2) fit the paper's 28.3. The paper's 23 women fit all
30 rows; without sub-22 there are 22.

## Problems found in the dataset
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56900 $TMPDIR/nb.txt
```

```
f 27

misaligned: mean accuracy 0.5046 from 100 to 350 ms and 0.4987 from 350 to 800 ms; participants above 0.5: 19 and 13 of 27

===== 32 code
for side in SIDES:
    for name in object_runs[side]:
        last = {r: (object_runs[side][name][r] or [(np.nan,) * 3])[-1][1] for r in ("T1", "T2")}
        print(f"(a) {side:10s} {name:16s} last run above chance ends at {last['T1']:.0f} ms (T1), {last['T2']:.0f} ms (T2); limit 440 ms")
W = [(100, 400), (400, 800)]
print("\n(b) Share of samples above chance, main (the criterion uses mean - SE):\n", shares("object", W).to_string())
print("\nWithout sub-12:\n", shares("object", W, who=keep).to_string())
print("\n12 folds (code):\n", shares("object", W, "blocks").to_string())
--- OUT []
(a) aligned    main             last run above chance ends at 415 ms (T1), 360 ms (T2); limit 440 ms
(a) aligned    without sub-12   last run above chance ends at 415 ms (T1), 359 ms (T2); limit 440 ms
(a) aligned    unsmoothed       last run above chance ends at 308 ms (T1), 307 ms (T2); limit 440 ms
(a) aligned    12 folds (code)  last run above chance ends at 417 ms (T1), 416 ms (T2); limit 440 ms
(a) misaligned main             last run above chance ends at 468 ms (T1), 274 ms (T2); limit 440 ms
(a) misaligned without sub-12   last run above chance ends at 468 ms (T1), 467 ms (T2); limit 440 ms
[... 237 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_ramirez_haro_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    for j,o in enumerate(c.get('outputs',[])):
        d=o.get('data',{})
        if 'image/png' in d:
            p=f"{os.environ['TMPDIR']}/f{i}.png";open(p,'wb').write(base64.b64decode(d['image/png']));print(p)
        if o['output_type']=='error' or o.get('name')=='stderr':print(i,o)
E
python3 -c "import mne,sklearn,scipy;print(mne.__version__)"
curl -s -X POST https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"query{dataset(id:\"ds009134\"){snapshots{tag}} snapshot(datasetId:\"ds009134\",tag:\"1.0.0\"){files(recursive:true){filename size}}}"}' | python3 -c "
import json,sys
d=json.load(sys.stdin)['data'];print(d['dataset'])
for f in d['snapshot']['files']:print(f['filename'],f['size'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys,types
for m in ("mne","threadpoolctl"):
    try: __import__(m)
    except ImportError:
        s=types.ModuleType(m); s.set_log_level=lambda *a:None
        import contextlib; s.threadpool_limits=lambda n:contextlib.nullcontext(); sys.modules[m]=s
sys.path.insert(0,'.')
import numpy as np, pandas as pd
import kanizsa_eeg as ke
from scipy import stats,integrate
def bf(t,n,iv):
    s=np.sqrt(2)/2;tot=m=0
    for a,b in iv:
        tot+=integrate.quad(lambda d:stats.nct.pdf(t,n-1,d*np.sqrt(n))*stats.cauchy.pdf(d,scale=s),a,b,limit=300)[0];m+=stats.cauchy.cdf(b,scale=s)-stats.cauchy.cdf(a,scale=s)
    return tot/m/stats.t.pdf(t,n-1)
for t in (-2,0,2,3,4.5): print(t,ke._bf(t,27,[(.5,np.inf)]),bf(t,27,[(.5,8)]),ke._bf(t,27,[(-np.inf,-.5),(.5,np.inf)]))
ms=np.arange(900)-100.1
f=np.zeros(900,bool);f[130:145]=1;f[250:258]=1;f[300:309]=1;f[895:]=1
print(ke.runs(f,ms),ke.onset(ke.runs(f,ms)))
x=np.zeros((1,30));x[0,15]=1;print(np.flatnonzero(ke.smooth(x)[0]>1e-9))
r=np.random.default_rng(0)
n=720;g=np.repeat(np.arange(24),30)
for k in (2,30):
    y=r.integers(0,k,n);X=r.normal(size=(n,10,3));X[:,:3,1]+=r.normal(size=(k,3))[y]*1.5;X-=X.mean(1,keepdims=True)
    a=ke.lda_time_course(X,y,g);print(k,a)
    try: print(ke.lda_check(X,y,g,[0,1,2]))
    except ImportError as e:print(e)
E
python3 $TMPDIR/t.py
python3 -c "
import json,urllib.request as u
q='{snapshot(datasetId:\"ds009134\",tag:\"1.0.0\"){readme description{Name DatasetDOI Authors ReferencesAndLinks}}}'
print(u.urlopen(u.Request('https://openneuro.org/crn/graphql',json.dumps({'query':q}).encode(),{'Content-Type':'application/json','User-Agent':'curl/8'})).read().decode())"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f29.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f23.png"
}
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 8, in <module>
    import numpy as np, pandas as pd
ModuleNotFoundError: No module named 'numpy'
{"data":{"snapshot":{"readme":"We studied the interaction of the neural dynamics of grouping, in the way of Kanizsa shapes as ‘occluders’, and filling-in of partial images. We ran two behavioural and one EEG experiment.\n\nWe recorded EEG data from 30 participants while they looked at a fast-rate stream of the stimuli (Kanizsa shapes with partial images). They were instructed to press a button every time they saw the target (Kanizsa shapes without partial images). \n\nMore information: \n    Publication: Ramírez-Haro, A., Moerel, D., Quek, G. L., Varlet, M., & Grootswagers, T. (2026). The neural processes of illusory occlusion in object recognition. Journal of Vision, 26(8), 4-4. doi: https://doi.org/10.1167/jov.26.8.4\n    Code and stimuli: https://osf.io/x6fv9/","description":{"Name":"The neural processes of illusory occlusion in object recognition","DatasetDOI":"doi:10.18112/openneuro.ds009134.v1.0.0","Authors":["Almudena Ramírez-Haro","Denise Moerel","Genevieve L. Quek","Manuel Varlet","Tijl Grootswagers"],"ReferencesAndLinks":["https://doi.org/10.1167/jov.26.8.4","https://osf.io/x6fv9/"]}}},"extensions":{"openneuro":{"version":"5.14.0"}}}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy scipy pandas scikit-learn mne threadpoolctl requests 2>&1 | tail -3
cat >> $TMPDIR/t.py <<'E'
eeg=(r.normal(size=(64,2048*60)).cumsum(1)*.5).astype(np.int32)
on=np.array([3000,20000,50000,100000])
o,t=ke.preprocess(eeg,0.03125,on);print(o.shape,np.abs(o[:,5]-ke.mne_check(eeg,0.03125,on,5)).max(),o[:,5].std())
E
$TMPDIR/v/bin/python $TMPDIR/t.py
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
-2 [1.28042438e-05] 1.4105982589656193e-05 [0.40244291]
0 [0.00206038] 0.0022698443735086737 [0.00206038]
2 [0.80487301] 0.8867001305659684 [0.40244291]
3 [13.29393579] 14.645458987549477 [6.64696894]
4.5 [646.86266207] 712.6257219133391 [323.43133119]
[(29.9, 43.9, 15), (199.9, 207.9, 9)] 199.9
[11 12 13 14 15 16 17 18 19 20]
2 [0.47759779 0.98641972 0.52387216]
[0.47759779 0.98641972 0.52387216]
30 [0.02025552 0.31337013 0.04255037]
[0.02025552 0.31337013 0.04255037]
(4, 64, 900) 1.1889245721263819e-07 0.79069704
```

**Agent**

Cell numbers are 0-indexed in the .ipynb. "Main" means 27 participants, 24 folds and smoothed accuracies.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig2a-exp1-accuracy | blocked (data_missing) | I listed the archive: 64 files, all EEG, events or metadata, with no behavioral file. 1.0.0 is the only snapshot. The README mentions the two behavioral experiments but gives only the OSF link for code and stimuli. No part is testable. |
| fig2a-exp1-rt | blocked (data_missing) | Same. |
| fig2b-exp2-accuracy | blocked (data_missing) | Same. |
| fig2b-exp2-rt | blocked (data_missing) | Same. |
| fig3-alignment-decodable | reproduced | Onset is 148.9 ms (T1) and 149.9 ms (T2), against 150 ± 15 (cell 22). It stays at 144.9–149.9 ms when any one participant is left out. The effect is small (peak accuracy 0.506), and unsmoothed accuracies give no run. |
| fig4a-category-above-chance | partially_reproduced | Both conditions have T1 runs, but onsets are 557.9 ms (aligned) and 189.9 ms (misaligned). The curve reading gives 112.9 and 114.9 ms, just outside 90–110 (cell 25). |
| fig4a-object-above-chance | partially_reproduced | Both conditions are clearly above chance, but earlier than stated. Onsets for aligned/misaligned are 76.9/85.9 ms (T1), 77.9/88.9 ms (T2) and 71.9/76.9 ms (curve), against 90–110 (cell 27). |
| fig4a-category-time-course | reproduced | Reading (b) gives aligned shares of 0.60 and 0.71, and misaligned shares of 0.66 and 0.06. Reading (a) also holds; (c) does not (cell 31). |
| fig4a-object-time-course | reproduced | Under (a) with T2, the last runs end at 360 and 274 ms. Under (b), shares are 0.86 then 0.21 (aligned) and 0.99 then 0.42 (misaligned). T1 fails for misaligned, at 468 ms (cell 32). |
| fig4c-category-no-alignment-effect | reproduced | Main has no run with BF ≥ 3 for 9 samples. The largest BF is 3.44 at 516 ms, and 95% of samples are below 1 (cell 33). The 12-fold variant does have two such runs (B2). |
| fig4c-object-no-sustained-effect | not_reproduced | There is a 13-sample run with BF ≥ 3 at 99–111 ms, with a maximum of 902 (cell 34). This turns on the claims file's 9-sample limit (B1). |
| fig4c-object-brief-misaligned-advantage | reproduced | BF is 902 at 105 ms and 491 at 222 ms, with misaligned higher at both. Both windows hold under every combination of readings (cell 35). |
| objects-decoded-before-illusion | reproduced | Alignment onset minus object onset (aligned/misaligned) is 72/63 ms (T1) and 72/61 ms (T2), all within 25–75 (cell 36). The curve reading reverses the order in the main set (B4). |
| object-category-peak-after-illusion | partially_reproduced | Category peaks at 562 and 234 ms, after the 149 ms alignment onset. Object peaks at 107 ms for misaligned and 94 ms for the mean of the conditions, so it fails under all four combinations (cell 37). |

## B. Problems

1. **[affects a conclusion] fig4c-object-no-sustained-effect rests on an assumed duration (cell 34).**
   - The paper gives no minimum duration. It reports this same 100–110 ms effect and calls it "not sustained enough".
   - The data therefore match the paper's description, while the 9-sample criterion returns not_reproduced.
   - The run disappears at a limit of 14 samples. Unsmoothed, the longest run is 5 samples, and with 12 folds it is exactly 9.
   - The 10-sample smoothing itself lengthens runs.
   - The conclusion should say that the disagreement is about the word "sustained", not about the data.

2. **[affects a conclusion] fig4c-category-no-alignment-effect depends on the fold scheme (cell 33).**
   - The code's 12 folds give BF ≥ 3 runs at 527–536 and 556–565 ms, with a maximum of 19.3. Under that variant the claim would not be reproduced.
   - The Methods state 24 folds, so the main outcome stands, but this must be reported. The times fall in the paper's "500 to 600 ms".
   - The paper's other named time, about 200 ms, is not seen: the largest BF from 180 to 220 ms is 0.11.

3. **[does not affect a conclusion under the criterion] Alignment decoding on partial images only (cell 22).**
   - The claims file pools partial and full images and says the paper does not state this.
   - With partial images only, onset is 176.9 ms (T1) and 178.9 ms (T2), which would make fig3 partially reproduced.
   - Cell 36 does not carry this variant into objects-decoded-before-illusion. From the printed onsets, the differences would be 90–101 ms under T1 and T2 (out of tolerance) and 68/63 ms under the curve reading (within).

4. **[does not affect a conclusion] The curve reading is fragile (`se`, cells 22 and 36).**
   - `se` uses the population SD (ddof = 0), following the authors' notebook. The alignment curve onset is 63.9 ms, from a 12-sample run.
   - With the sample SD it is 138.9 ms, which would remove the reversed order in cell 36. T1 and T2 already decide that claim.
   - The sample-SD check was not run for category or object. A larger SE can only delay those onsets, so the category curve onsets cannot move into tolerance.

5. **[does not affect a conclusion] The 50 ms limit excludes an early object run by about 1 ms (`onset`, cell 27).**
   - The misaligned T1 run at 49–59 ms starts just before the limit, which is the claims file's assumption. The claim is partial either way.
   - There is also a pre-stimulus run at −35 to −27 ms (BF up to 11.6). For the object difference, the pre-stimulus BF reaches 11.9 (cell 34).
   - Short runs with BF around 10 therefore occur where no effect is possible, and the conclusions should say so.

6. **[does not affect a conclusion] The sample is smaller than the paper's (cells 3, 12 and 14).**
   - It has 27 participants, not 29, and sub-12 contributes only 19 of 24 sequences.
   - Results without sub-12 are shown. No outcome changes under the criteria, though the aligned category T1 onset moves from 558 to 151 ms. That onset is therefore unstable.

7. **[does not affect a conclusion] The object-name check failed silently (cell 4).**
   - The regex is over-escaped (`\\d` in a raw string), so all 30 object names print as `nan`.
   - The code-to-object and biological/nonbiological mapping is therefore not shown. The counts (30 objects, 2160 biological trials) and the one printed file name (`0131010_artif_socks1…`) are consistent with it.

8. **[does not affect a conclusion] Noisy channels are kept (cell 10).** Four subjects have a channel above 100 µV SD, up to 429. The paper describes no rejection, so keeping them is faithful.

**Checks that passed**
- I ran the helper functions on synthetic data. `lda_time_course` equals scikit-learn for 2 and 30 classes.
- `preprocess` equals MNE to about 1e-7. `_bf` agrees with direct numerical integration once my shorter integration range is allowed for.
- `runs`, `onset` and `smooth` behave as described.
- Whole sequences are held out, so there is no trial leakage. The same images recur in training and test, as in the paper's design.
- Chance levels (1/2, 1/2, 1/30) match the paper. Units, trial selection and windows follow the claims file.
- All reported numbers derive from the loaded data.
- I found no misreading of the paper in the claims file. Its thresholds, durations and time-course measures are its own, and are marked as such.

## C. What I could not check

- **Raw-data results.** I did not re-run the decoding on the real recordings. Real-data agreement with MNE and scikit-learn rests on cell 8, which covers one subject, one channel and four time samples. The same table for a second subject, such as sub-12 or sub-26, would help.
- **Agreement with the authors' code.** The repository was not among my materials, so statements about `functions.py`, `statistics.R` and the authors' notebook are taken from the claims file and the helper. Quoting the relevant lines in the notebook would have settled this.
- **Object and category labels.** A corrected name table in cell 4 would confirm them.
- **Partial-only alignment in the dependent claims.** Adding that variant to cells 36 and 37, including its peak time, would show whether objects-decoded-before-illusion and the peak claim depend on pooling.
- **Published figures.** Only the text was available, so I could not compare the curves with Figures 3 and 4.
- **Missing participants.** The effect of the two absent participants cannot be assessed. sub-22 has a recording but no events table, and its triggers do not identify the stimuli (cell 15). sub-06 and sub-23 have no recording.

## End of run

14 turns, 2 minutes, $0.93 at API prices, result: success.
