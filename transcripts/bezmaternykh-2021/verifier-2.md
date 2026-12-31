# bezmaternykh-2021 · verifier-2 · run 53018062917

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '/dev/null' | head -80; wc -c *.md *.y* *.json *.py paper/* 2>/dev/null; cat round-1-report.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat README.md; mkdir -p $TMPDIR; python3 - <<'E'
import json,os
nb=json.load(open('reproduce_bezmaternykh_2021.ipynb'))
out=open(os.environ['TMPDIR']+'/nb.txt','w')
for i,c in enumerate(nb['cells']):
    out.write(f"\n=== CELL {i} {c['cell_type']}\n"+''.join(c['source'])+"\n")
    for k,o in enumerate(c.get('outputs',[])):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        out.write(f"--- out {k} {o['output_type']} {list(o.get('data',{}).keys())}\n{t}\n")
out.close()
E
wc $TMPDIR/nb.txt; echo $TMPDIR; head -c 3000 bezmaternykh-2021-01.yaml; python3 -c "
import yaml
a=yaml.safe_load(open('bezmaternykh-2021-01.yaml'))
for k,v in a.items(): print(k,type(v).__name__,len(str(v)))
c=yaml.safe_load(open('bezmaternykh-2021.yaml'))
for k,v in c.items(): print(k,type(v).__name__,len(str(v)))
"
```

```
# Bezmaternykh et al. (2021) from OpenNeuro ds002748 and ds003007

Tests the findings of [Bezmaternykh et al. (2021)](https://doi.org/10.1155/2021/8846097) on
[ds002748](https://openneuro.org/datasets/ds002748/versions/1.0.5) (resting state fMRI of 51 patients
with mild or moderate depression and 21 healthy controls) and
[ds003007](https://openneuro.org/datasets/ds003007/versions/1.0.1) (29 of the patients scanned twice,
untreated or before and after psychotherapy or neurofeedback). The images are preprocessed, split into
20 and 17 group independent components, matched to the paper's networks, and the correlations between
their time courses are compared between groups and sessions and with depression scores.

Of 47 claims, 5 are reproduced, 5 partially reproduced and 37 not reproduced. "On an assumption" marks
an outcome that differs between readings of a detail the paper leaves open.

| Claim | Outcome |
|---|---|
| `s1-components` | Reproduced |
| `s1-seven-pairs-five-after-motion` | Not reproduced |
| `s1-dmn-lfr-ic1-ic9` | Not reproduced, on an assumption |
| `s1-within-dmn-ic1-ic16` | Not reproduced, on an assumption |
| `s1-dmn-lfr-ic9-ic16` | Not reproduced |
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
a=yaml.safe_load(open('bezmaternykh-2021-01.yaml'))
for k,v in a.items():
    if k in('claims','findings','results','outcomes'): continue
    if len(str(v))<14000: print('##',k,yaml.safe_dump(v,allow_unicode=True,width=250))
    else: print('##',k,'LONG',len(str(v)))
E
```

```
## schema_version 3
...

## id bezmaternykh-2021-01
...

## datasets - archive: openneuro
  doi: 10.18112/openneuro.ds002748.v1.0.5
  id: ds002748
  relation: primary
  version: 1.0.5
- archive: openneuro
  doi: 10.18112/openneuro.ds003007.v1.0.1
  id: ds003007
  relation: primary
  version: 1.0.1

## paper doi:10.1155/2021/8846097
...

[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
a=yaml.safe_load(open('bezmaternykh-2021-01.yaml'))
import collections
print(collections.Counter(o['outcome'] for o in a['outcomes']))
d=collections.Counter()
for o in a['outcomes']:
    for x in o.get('deviations',[]) : d[str(x)]+=1
print("COMMON DEVS"); ids={}
for i,(x,n) in enumerate(d.items()): ids[x]=i; print(f'D{i} x{n}: {x}')
for o in a['outcomes'][:24]:
    print('\n#',o['claim'],o['outcome'],o.get('assumed'),o.get('output'),o.get('measured'),[k for k in o if k not in('claim','outcome','assumed','output','measured','notes','deviations','notebook')], 'D',[ids[str(x)] for x in o.get('deviations',[])])
    print(o.get('notes')); 
    for k in o:
        if k not in('claim','outcome','assumed','output','measured','notes','deviations','notebook'): print(k,':',o[k])
E
```

```
Counter({'not_reproduced': 37, 'reproduced': 5, 'partially_reproduced': 5})
COMMON DEVS
D0 x1: The measured values are those of the one reading that matches, normalisation of the functional images directly (O2 b) with signed tissue correlations (O4 a).
D1 x45: SPM12, GIFT 3.0a and the FNC toolbox need MATLAB. Their steps are re-implemented in Python from the source of SPM12 and GIFT, and ANTs does the normalisation in place of SPM12.
D2 x2: The ICA settings the paper does not give are GIFT's defaults (O3 a), with 5 ICASSO runs.
D3 x2: Both normalisation routes (O2) and both tissue rules (O4) are run, with SPM12's tissue maps as masks; the paper names none.
D4 x2: The registrations use the fixed seed 1.
D5 x43: Assumed, normalisation through the anatomical image (O2 a), which the paper calls "the reference anatomical image" (Methods 2.3, paragraph 1). The direct route from the functional image is the other reading.
D6 x43: Assumed, time courses detrended as GIFT does by default (DETRENDNUMBER 3). The paper does not mention it. With it the motion rule keeps 84.0% of data units and without it 9.0%, where the paper kept 85.8% (Methods 2.3, paragraph 5). This was settled after results without detrending had been seen; they stay among the readings.
D7 x43: Assumed, a time shift of up to 3 s (O6 a), the value GIFT's defaults file gives as the same as in the FNC toolbox. The paper gives no bound (Methods 2.3, paragraph 4), and the toolbox is no longer served.
D8 x43: Each of the paper's components is given its best match whatever its quality (O5), since the paper gives no lower bound. A lower bound that would have blocked claims was tried while preparing and dropped after connectivity had been seen.
D9 x43: The ICA is shared by all claims of a study, so its seeds are those of the study's component claim and not of this one. The registrations use the fixed seed 1.
D10 x34: Assumed, a significant result is counted as support only where both best matches correlate at 0.1 or mo
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
a=yaml.safe_load(open('bezmaternykh-2021-01.yaml'))
for o in a['outcomes'][24:]:
    print('\n#',o['claim'],o['outcome'],o.get('assumed'),o.get('output'),o.get('measured'))
    print(o.get('notes')); 
    for k in o:
        if k not in('claim','outcome','assumed','output','measured','notes','deviations','notebook'): print(k,':',o[k])
E
```

```
# s2-cbt-ic1-ic3 partially_reproduced True claim:s2-cbt-ic1-ic3 [0.14, 0.61]
Through the anatomical image (main reading) mean FC goes from 0.14 to 0.61 (paper 0.3 to 0.53; both within tolerance), paired t = -3.06, p = 0.018, and rises in 7 of 8 patients. Directly from the functional image it goes from 0.41 to 0.68, p = 0.025. Over the 56 readings the anatomical route gives 28 partially reproduced, and the direct route 14 partially reproduced, 14 reproduced. Our counterpart of IC3 is a weak match (template r 0.28, paper 0.36; by the direct route 0.15). The rise and both means hold. The paper reports it as short of significance (p = 0.051), and here it is significant, which is the part that fails. If only matches of fair quality counted, the outcome would be not reproduced. The outcome is the same under the five ICA seeds, and the measured values agree to within 0.01. The readings of the open details differ, so the outcome rests on the assumptions below, and the authors are asked about them in the findings.

# s2-cbt-ic5-ic11 not_reproduced None claim:s2-cbt-ic5-ic11 [-0.08, -0.1]
Through the anatomical image (main reading) mean FC goes from -0.08 to -0.10 (paper 0.36 to 0.54; not both within tolerance), paired t = 0.15, p = 0.886, and rises in 3 of 8 patients. Directly from the functional image it goes from -0.04 to 0.18, p = 0.241. All 56 readings give this outcome. The outcome is the same under the five ICA seeds, and the measured values agree to within 0.01.

# s2-cbt-ic5-ic13 not_reproduced True claim:s2-cbt-ic5-ic13 [-0.1, 0.08]
Through the anatomical image (main reading) mean FC goes from -0.10 to 0.08 (paper 0.45 to 0.61; not both within tolerance), paired t = -1.13, p = 0.296, and rises in 5 of 8 patients. Directly from the functional image it goes from 0.46 to 0.65, p = 0.032. Over the 56 readings the anatomical route gives 28 not reproduced, and the direct route 16 reproduced, 12 not reproduced. This outcome rests on the assumed normalisation route. The dir
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
a=yaml.safe_load(open('bezmaternykh-2021-01.yaml'))
print(yaml.safe_dump(a['findings'],sort_keys=False,width=250))
print(yaml.safe_dump(a['verifications'],sort_keys=False,width=250))
E
```

```
- kind: metadata_error
  severity: critical
  datasets:
  - openneuro-ds002748
  - openneuro-ds003007
  notebook: reproduce_bezmaternykh_2021.ipynb
  output: finding-sub51-sub28
  statement: ds002748 sub-51 and ds003007 sub-28 have identical values in 15 of the 16 participant columns the two tables share (sex, IQ, diagnosis and all questionnaire scores, among them ZSRDS 53 and BDI 33), but their images are of different people.
    After rigid registration the fine detail of their anatomical images correlates at 0.41 and 0.36, as between different people (0.21 to 0.47), where two sessions of one person give 0.72 to 0.96. The one column that differs is age, 29 and 27. The other
    28 patients of ds003007 all have their first recording in ds002748, with rows equal in every shared column. So one of these two rows carries another person's scores, or one set of images is filed under the wrong number. Which of the two could not be
    told, and nothing in the files points to it.
- kind: identifier_missing
  severity: major
  datasets:
  - openneuro-ds002748
  - openneuro-ds003007
  notebook: reproduce_bezmaternykh_2021.ipynb
  output: finding-same-recordings
  statement: 26 first-session runs of ds003007 are byte-identical to runs of ds002748, and two more hold the same voxels. The subject numbers differ for all but sub-06 (ds003007 sub-01 is ds002748 sub-18, sub-02 is sub-08, and so on). Neither dataset says
    that its recordings are also in the other, or gives a table of the numbers. Someone who pools the two counts these people twice.
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'E'
import json,re
nb=json.load(open('reproduce_bezmaternykh_2021.ipynb'))
out=open('mo.txt','w')
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown': out.write(f"\n=== {i} MD\n{s}\n")
    else:
        lab=re.findall(r'#\|.*|# ?label.*',s)[:2]
        out.write(f"\n=== {i} CODE ({len(s)}ch) id={c.get('id')} meta={c.get('metadata')}\n")
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            out.write("> "+t+"\n")
out.close()
E
wc mo.txt; head -c 60000 mo.txt
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/dbf1ee70-7754-4c5d-bb1e-09de1ee6cec7/tool-results/by5uzl205.txt

Preview (first 2KB):
  2403  31208 228303 mo.txt

=== 0 MD
# Reproducing Bezmaternykh et al. (2021) from OpenNeuro ds002748 and ds003007

**Paper.** Bezmaternykh DD, Melnikov ME, Savelov AA, et al. Brain Networks Connectivity in Mild to Moderate Depression:
Resting State fMRI Study with Implications to Nonpharmacological Treatment. Neural Plasticity 2021, 8846097,
[doi:10.1155/2021/8846097](https://doi.org/10.1155/2021/8846097).

**Data.** Study 1 is OpenNeuro ds002748, snapshot 1.0.5 (doi:10.18112/openneuro.ds002748.v1.0.5), with 51 patients and 21
healthy controls scanned once. Study 2 is OpenNeuro ds003007, snapshot 1.0.1 (doi:10.18112/openneuro.ds003007.v1.0.1), with 29
patients scanned twice. The paper cites no version of either. These are the most recent published snapshots, which is
what the protocol asks for in that case, and their counts match the paper's. Files are listed and read
through the addresses each snapshot gives, without an account, and nothing is stored.

**Claims.** From `claims/bezmaternykh-2021.yaml`, written from the full text on PubMed Central (PMC7822653). "M" and "O" numbers
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +60001 mo.txt | head -c 70000
```

```
<persisted-output>
Output too large (68.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/dbf1ee70-7754-4c5d-bb1e-09de1ee6cec7/tool-results/b3w7wi7b8.txt

Preview (first 2KB):
.** Through the anatomical image (main reading) mean FC is -0.07 in HC and 0.05 in DEP (paper -0.09 and 0.14; not both within tolerance), t = -1.43, p = 0.157 with all cases and p = 0.541 after the motion rule. Directly from the functional image it is 0.12 and 0.22, p = 0.194 and 0.236. Over the 224 readings the anatomical route gives 76 not reproduced, 36 partially reproduced, and the direct route 112 not reproduced. The partial ones have the shift of up to 2 TR with detrending, or no detrending.

=== 37 MD
### s1-within-dmn-ic1-ic16

FC between the two DMN components (IC1 and IC16) is lower in depressed than in healthy participants (mean 0.35 against 0.52), and the difference remains after motion-correlated data are excluded.

> The first result is decreased within-DMN FC in depressed group, with one component of the pair suiting classical DMN topography

(Discussion 4.1, paragraph 1; Table 3, row 1-16; Figure 1)

=== 38 CODE (72ch) id=c034 meta={'execution': {'iopub.execute_input': '2026-12-31T20:15:01.054399Z', 'iopub.status.busy': '2026-12-31T20:15:01.054259Z', 'iopub.status.idle': '2026-12-31T20:15:01.850211Z', 'shell.execute_reply': '2026-12-31T20:15:01.849548Z'}, 'tags': ['claim:s1-within-dmn-ic1-ic16']}
> Matches of IC1 and IC16: anatomical route component 15 (template r 0.76, paper 0.69, region r 0.59), component 17 (template r 0.20, paper 0.57, region r 0.09, a poor match) ; direct route component 8 (template r 0.65, paper 0.69, region r 0.43), component 16 (template r 0.13, paper 0.57, region r 0.05, a poor match)

> Paper: HC 0.52 +/- 0.09, DEP 0.35 +/- 0.11 (tolerances)
norm     HC    DEP       t      p  t_clean  p_clean  kept_HC  kept_DEP
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; tail -c +130001 mo.txt
```

```
<persisted-output>
Output too large (96KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/dbf1ee70-7754-4c5d-bb1e-09de1ee6cec7/tool-results/bw9i7np1p.txt

Preview (first 2KB):
nces)
norm  n     pre    post       t      p
  t1 14 -0.1300 -0.0993 -0.2173 0.8313
 epi 14 -0.0376  0.0253 -0.7936 0.4417
Patients whose FC rises: 7 of 14; median change -0.013
Variant without a shift, anatomical route: {'pre': -0.057, 'post': -0.123, 't': 0.641, 'p': 0.533}
Range over five seeds: first -0.1302 to -0.1300, second -0.0996 to -0.0993, p 0.8313 to 0.8319
Range over readings: t -0.82 to 3.66, p 0.0029 to 0.9812
Both means within tolerance, main readings: {'t1': False, 'epi': False}

> Outcome under the main reading (anatomical route): not reproduced
Outcome with the direct functional route, all else equal: not reproduced
Outcomes over the 56 readings: {'not reproduced': 56}
  anatomical route: {'not reproduced': 28} ; direct route: {'not reproduced': 28}
Main reading under the five seeds: ['not reproduced', 'not reproduced', 'not reproduced', 'not reproduced', 'not reproduced']
Counting every match, whatever its quality: anatomical route not reproduced; direct route not reproduced; over the readings {'not reproduced': 56}
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -i -E "s/meta=.*'tags': (\[[^]]*\]).*/tag=\1/; s/ id=c[0-9]+ meta=.*//" mo.txt; wc mo.txt; split -C 48000 mo.txt part_; ls -la part_*; grep -n '^=== ' mo.txt | grep CODE | head -150
```

```
2403  30558 212803 mo.txt
-rw-r--r-- 1 runner runner 47948 Dec 31 20:27 part_aa
-rw-r--r-- 1 runner runner 47989 Dec 31 20:27 part_ab
-rw-r--r-- 1 runner runner 47847 Dec 31 20:27 part_ac
-rw-r--r-- 1 runner runner 47849 Dec 31 20:27 part_ad
-rw-r--r-- 1 runner runner 21170 Dec 31 20:27 part_ae
95:=== 1 CODE (1038ch)
104:=== 3 CODE (178ch)
121:=== 5 CODE (2278ch) id=c005 tag=['sanity']
147:=== 6 CODE (1037ch) id=c006 tag=['sanity']
178:=== 9 CODE (2192ch) id=1df80f63 meta={'execution': {'iopub.execute_input': '2026-12-31T20:07:25.348414Z', 'iopub.status.busy': '2026-12-31T20:07:25.348182Z', 'iopub.status.idle': '2026-12-31T20:07:25.953479Z', 'shell.execute_reply': '2026-12-31T20:07:25.952831Z'}}
203:=== 11 CODE (699ch) id=c009 tag=['finding-same-recordings']
212:=== 12 CODE (2148ch) id=c010 tag=['finding-sub51-sub28']
224:=== 13 CODE (694ch) id=c011 tag=['finding-headers-differ']
230:=== 14 CODE (184ch) id=c012 tag=['finding-no-second-t1']
234:=== 15 CODE (519ch) id=c013 tag=['finding-madrs-missing']
257:=== 16 CODE (426ch) id=c014 tag=['finding-stripped-and-length']
270:=== 18 CODE (1170ch)
292:=== 20 CODE (503ch)
364:=== 22 CODE (1007ch) id=165cb891 meta={'execution': {'iopub.execute_input': '2026-12-31T20:14:28.454547Z', 'iopub.status.busy': '2026-12-31T20:14:28.454397Z', 'iopub.status.idle': '2026-12-31T20:14:28.790936Z', 'shell.execute_reply': '2026-12-31T20:14:28.790348Z'}}
[... 55 more lines not kept]
```

**Agent**

Attempt record read in full: its 47 outcomes match my round-1 calls (5 reproduced, 5 partial, 37 not). Now I'm checking the notebook's printed outputs against its text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part_aa"
}
```

```
1	
2	=== 0 MD
3	# Reproducing Bezmaternykh et al. (2021) from OpenNeuro ds002748 and ds003007
4	
5	**Paper.** Bezmaternykh DD, Melnikov ME, Savelov AA, et al. Brain Networks Connectivity in Mild to Moderate Depression:
6	Resting State fMRI Study with Implications to Nonpharmacological Treatment. Neural Plasticity 2021, 8846097,
7	[doi:10.1155/2021/8846097](https://doi.org/10.1155/2021/8846097).
8	
9	**Data.** Study 1 is OpenNeuro ds002748, snapshot 1.0.5 (doi:10.18112/openneuro.ds002748.v1.0.5), with 51 patients and 21
10	healthy controls scanned once. Study 2 is OpenNeuro ds003007, snapshot 1.0.1 (doi:10.18112/openneuro.ds003007.v1.0.1), with 29
11	patients scanned twice. The paper cites no version of either. These are the most recent published snapshots, which is
12	what the protocol asks for in that case, and their counts match the paper's. Files are listed and read
13	through the addresses each snapshot gives, without an account, and nothing is stored.
14	
15	**Claims.** From `claims/bezmaternykh-2021.yaml`, written from the full text on PubMed Central (PMC7822653). "M" and "O" numbers
16	below are the methods and open details listed in its opening comment.
17	
18	**How it is done.** The paper used SPM12, GIFT 3.0a and the FNC toolbox, which need MATLAB. Their steps are
19	re-implemented in `rsn.py`, from the source of SPM12 and GIFT where they can be read. Where the paper leaves a
20	detail open, every reading the claims file lists is run. When they differ, one is adopted as an assumption.
[... 492 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part_ab"
}
```

```
1	CSF       0.11   0.15   0.13  0.07   0.08   0.17  0.04   0.27  -0.02   0.04  0.03    0.2   0.13   0.07  0.02   0.0 -0.11   0.12 -0.11  0.07
2	accepted  True  False  False  True  False  False  True  False  False  False  True  False  False  False  True  True  True  False  True  True
3	epi: minimal description length, mean 18.31, median 18, range 13 to 27 over 72 runs (paper 20)
4	   accepted components: {'signed': 10, 'absolute': 4} (paper 11); pairs 45; over five seeds [10, 10, 10, 10, 10]
5	   epi, signed rule: estimate within tolerance True, count within tolerance True
6	   epi, absolute rule: estimate within tolerance True, count within tolerance False
7	            1     2      3     4      5      6     7     8      9      10    11     12     13    14    15     16    17    18     19     20
8	GM        0.11  0.08   0.11  0.17   0.07  -0.01  0.25  0.05  -0.08  -0.05  0.12   -0.0  -0.01  0.18  0.07   0.01  0.14   0.2    0.1  -0.03
9	WM       -0.11 -0.13  -0.17 -0.16  -0.21  -0.08 -0.17 -0.06  -0.13  -0.06 -0.18  -0.02  -0.01 -0.21  -0.1  -0.17 -0.14 -0.19  -0.22   0.03
10	CSF       0.05  0.08   0.12  0.04   0.27   0.16 -0.06  0.04   0.28   0.14  0.12   0.05   0.04  0.11  0.06   0.27  0.03  0.05   0.23  -0.01
11	accepted  True  True  False  True  False  False  True  True  False  False  True  False  False  True  True  False  True  True  False  False
12	Outcome: reproduced
13	Matched components that the tissue rule accepts, anatomical route: [1, 2, 5, 8, 10, 16, 20]
14	Counterparts of fair quality: 9 of 11 ; direct route 8
15	
16	
17	=== 29 MD
18	**Result: reproduced.** The estimate is a mean of 18.3 components for the images normalised directly and 19.0 through the anatomical image (paper 20, tolerance 2). With 20 extracted, the tissue rule accepts 10 (signed) or 4 (absolute) by the direct route and 9 or 7 by the anatomical one (paper 11, tolerance 1.1). Both numbers are within tolerance under one reading, the direct route with signed correlations, giving 45 pairs w
[... 506 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part_ac"
}
```

```
1	accepted  False  False  True  False  False  True  False  True  False  False  True  False  False  True  True  True  True
2	epi: minimal description length, mean 17.71, median 18, range 9 to 27 over 58 runs (paper 17)
3	   accepted components: {'signed': 7, 'absolute': 5} (paper 13); pairs 21; over five seeds [7, 7, 7, 7, 7]
4	   epi, signed rule: estimate within tolerance True, count within tolerance False
5	   epi, absolute rule: estimate within tolerance True, count within tolerance False
6	            1      2     3      4     5      6     7     8      9      10    11    12     13     14     15     16     17
7	GM        0.16   0.03  0.14   0.09  0.25   0.07  0.12  0.29  -0.03   0.08   0.1  0.05    0.1  -0.02   0.09   0.01  -0.03
8	WM       -0.16  -0.07 -0.12  -0.15 -0.21  -0.14 -0.08 -0.22  -0.14  -0.22  -0.1   0.0  -0.16   0.02  -0.27   0.04   -0.0
9	CSF       0.06   0.07  -0.0   0.11  0.01    0.1 -0.02 -0.03   0.23   0.26  0.04 -0.06   0.13   0.01   0.31  -0.09   0.07
10	accepted  True  False  True  False  True  False  True  True  False  False  True  True  False  False  False  False  False
11	Outcome: partially reproduced
12	Matched components that the tissue rule accepts, anatomical route: [1, 5, 7, 9, 10, 12, 16, 17]
13	Counterparts of fair quality: 9 of 13 ; direct route 9
14	
15	
16	=== 72 MD
17	**Result: partially reproduced.** The estimate is a mean of 17.7 components through the anatomical image and 17.7 by the direct route (paper 17, tolerance 1.7). The tissue rule accepts 8 of 17 (signed) or 8 (absolute) and by the direct route 7 or 5 (paper 13, tolerance 1.3), so the count is outside tolerance under every reading. Of the paper's 13 components 9 have a counterpart of fair quality by the anatomical route and 9 by the direct one; the mean template correlation is 0.45 against the paper's 0.60.
18	
19	=== 73 MD
20	### s2-nt-ic3-ic17
[... 578 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part_ad"
}
```

```
1	**Result: not reproduced.** Through the anatomical image (main reading) mean FC goes from 0.27 to -0.03 (paper -0.1 to 0.28; not both within tolerance), paired t = 1.31, p = 0.248, and rises in 2 of 6 patients. Directly from the functional image it goes from 0.39 to 0.20, p = 0.114. All 56 readings give this outcome.
2	
3	=== 124 MD
4	### s2-nfb-ic13-ic14
5	
6	In the neurofeedback group, FC between the sensorimotor (IC13, paracentral lobule) and supplementary motor (IC14) components falls from before to after treatment (mean 0.3 to -0.04).
7	
8	> a decrease of FC within sensorimotor system is detected after neurofeedback course, namely, between components representing paracentral lobule and supplementary motor cortex
9	
10	(Discussion 4.2, paragraph 5; Table 6, neurofeedback group, row 13-14; Figure 3)
11	
12	=== 125 CODE (99ch) id=c121 tag=['claim:s2-nfb-ic13-ic14']
13	> Matches of IC13 and IC14: anatomical route component 1 (template r 0.32, paper 0.66, region r 0.13), component 5 (template r nan, paper nan, region r 0.02, not recovered) ; direct route component 12 (template r 0.52, paper 0.66, region r 0.11), component 7 (template r nan, paper nan, region r 0.21)
14	
15	> Paper: first 0.3 +/- 0.27, second -0.04 +/- 0.44 (tolerances)
16	norm  n     pre   post       t      p
17	  t1  6  0.3447 0.0257  1.5679 0.1777
18	 epi  6 -0.2112 0.1347 -2.4313 0.0593
19	Patients whose FC rises: 3 of 6; median change -0.270
20	Variant without a shift, anatomical route: {'pre': 0.321, 'post': 0.227, 't': 0.751, 'p': 0.487}
[... 516 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/part_ae"
}
```

```
1	**Result: reproduced.** Every mean score falls. Untreated, BDI -4.1 (95% CI -9.1 to 0.8, N = 14) and ZSRDS -3.3 (95% CI -8.1 to 1.5, N = 14); treated, BDI -10.1 (95% CI -18.3 to -1.9, N = 11), ZSRDS -4.3 (95% CI -9.5 to 0.9, N = 10), MADRS -13.0 (95% CI -17.3 to -8.7, N = 9). The criterion asks for the direction only. The intervals of both scales in the untreated group and of ZSRDS in the treated group include zero.
2	
3	=== 169 MD
4	## Both studies
5	
6	=== 170 MD
7	### two-pairs-shared-between-studies
8	
9	Matched by the spatial correlation of their maps, only two component pairs differ between groups in study 1 and also change over time in study 2; pair 1-16 matches 10-12 (within DMN) and pair 11-13 matches 11-16 (DMN and executive control).
10	
11	> Only two pairs of components were identified both in first and second parts of study ... 1-16 (10-12 in dynamics test) and 11-13 (11-16 in dynamics test)
12	
13	(Results, paragraph 6; Table 11; Figure 4)
14	
15	=== 171 CODE (3957ch) id=c167 tag=['claim:two-pairs-shared-between-studies']
16	> t1, unthresholded: map correlations {'S1 IC1 with S2 IC10': 0.97, 'S1 IC16 with S2 IC12': -0.09, 'S1 IC11 with S2 IC16': -0.38, 'S1 IC13 with S2 IC11': 0.91} (paper 0.85, 0.41, 0.57, 0.63)
17	   variants: S1 IC16 with S2 IC16 0.2 (paper 0.41); S1 IC11 with S2 IC17 0.07 (paper 0.56)
18	   significant in study 1 with all cases and after M9: [(5, 10), (5, 17), (5, 20)]
19	   significant in study 2 in any group: [(1, 3), (1, 17), (5, 12), (5, 14), (5, 16), (7, 10), (10, 11), (10, 15), (10, 16), (11, 12), (11, 16), (12, 14)]
20	   study 1 pairs whose best-matching pair changes in study 2: [] | not reproduced
[... 218 more lines not kept]
```

**Agent**

The printed outputs support most of the text so far. Next I'll check the claims criteria, the paper tables behind the findings, the round-1 reasons against my report, and the code for the new rule.

**Agent calls Bash**

```bash
sed -n 1,140p bezmaternykh-2021.yaml | cut -c1-1500 | head -c 22000
```

```
# Claims for the paper doi:10.1155/2021/8846097, "Brain Networks Connectivity in Mild to Moderate
# Depression: Resting State fMRI Study with Implications to Nonpharmacological Treatment", on
# OpenNeuro ds002748 (study 1) and ds003007 (study 2).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read. The full text as served by PubMed Central (PMC7822653, open access JATS), in
# paper/10.1155-2021-8846097.txt, with the Methods, the legends of Figures 1 to 4 and Tables 1 to
# 11. The text mentions no supplement. No PDF was supplied and the figures were not seen; every
# number used here is printed in the text or a table. Table numbers below follow the order of the
# tables in the text file, which agrees with the citations in the Results.
#
# Code read. None. The paper links no analysis code. It names SPM12, GIFT 3.0a, the FNC toolbox
# (mialab.mrn.org/software/fnc) and SPSS 21. The FNC address now leads to a page at
# trendscenter.org that describes the toolbox in two sentences, with no code, manual or
# default values (visited 2026-12-31).
#
# Seen of the datasets. The title and readme of each on OpenNeuro, nothing else. ds002748
# (snapshot 1.0.5) is described as 51 subjects with mild depression and 21 healthy controls;
# ds003007 (snapshot 1.0.1) as two sessions in three groups (no treatment, CBT, NFB). Both say 100
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml,re
c=yaml.safe_load(open('bezmaternykh-2021.yaml'))
print(c['claims'][0].keys())
for x in c['claims']:
    if x['id'] in('s1-components','s1-seven-pairs-five-after-motion','s1-dmn-lfr-ic1-ic9','s1-visual-language-ic5-ic17','s2-components','s2-tr-ic5-ic13','s2-cbt-ic1-ic3','s2-cbt-no-change-correlations','s2-nfb-baseline-correlations','s2-nfb-smn-unrelated-to-outcome','s2-dmn-ecn-unrelated-to-outcome','no-result-survives-correction','s2-decrease-untreated-increase-treated','s2-nt-baseline-correlations'):
        print('\n##',x['id']); print({k:v for k,v in x.items() if k not in('id','quote','statement')})
print(c['checks'])
a=yaml.safe_load(open('bezmaternykh-2021-01.yaml'))
r=open('round-1-report.md').read()
rows={m[0]:(m[1],m[2]) for m in re.findall(r'^\| (\S+) \| (\S+) \| (.*) \|$',r,re.M)}
print(len(c['claims']),len(rows),len(a['outcomes']))
norm=lambda s:s.replace('`','').strip()
v={x['claim']:x for x in a['verifications'][0]['results']}
o={x['claim']:x['outcome'] for x in a['outcomes']}
for k,(oc,re_) in rows.items():
    if oc=='Outcome':continue
    if k not in v: print('MISSING',k);continue
    if v[k]['outcome']!=oc or o[k]!=oc: print('OUT',k,oc,v[k]['outcome'],o[k])
    if norm(v[k]['reason'])!=norm(re_): print('DIFF',k,'\n  R1:',re_,'\n  AR:',v[k]['reason'])
readme=open('README.md').read()
nb=open('/tmp/claude-1001/nb.txt').read().split('## Summary')[-1]
for x in a['outcomes']:
    m=re.search(r'\| `%s` \| (.*) \|'%x['claim'],readme).group(1); n=re.search(r'\| `%s` \| (.*) \|'%x['claim'],nb).group(1)
    base=m.split(',')[0].lower().replace(' ','_'); 
    if base!=x['outcome'] or ('assumption' in m)!=bool(x.get('assumed')) or ('assumption' in n)!=bool(x.get('assumed')) or n.split(' (')[0].replace(' ','_')!=x['outcome']: print('MISMATCH',x['claim'],m,n,x.get('assumed'))
E
```

```
dict_keys(['id', 'statement', 'source', 'quote', 'expected', 'criterion', 'data', 'datasets'])

## s1-components
{'source': 'Methods 2.3, paragraphs 2 and 3; Results, paragraph 1; Table 2', 'expected': [{'quantity': 'number of components by minimal description length, study 1', 'value': 20, 'tolerance': 2, 'unit': 'components'}, {'quantity': 'grey matter components accepted, study 1', 'value': 11, 'tolerance': 1.1, 'unit': 'components'}], 'criterion': 'M1 to M4 on study 1. The number of components is estimated with the minimal description length criterion (Methods 2.3, paragraph 2), then 20 are extracted whatever the estimate, and the accepted ones are counted; the pairs follow from the count. Reproduced when both numbers are within tolerance under one reading of O2 to O4; partially reproduced when one is. Also reported, without bearing on the outcome, how many of the 11 accepted components of M6 have a counterpart and its template correlation beside the value in Table 2.', 'data': 'with_inputs', 'datasets': ['openneuro-ds002748']}

## s1-seven-pairs-five-after-motion
{'source': 'Results, paragraph 1; Table 3; Figure 1', 'expected': [{'quantity': 'pairs differing at p < 0.05, all cases', 'value': 7, 'tolerance': 0.7, 'unit': 'pairs'}, {'quantity': 'of those, pairs still differing after motion exclusion', 'value': 5, 'tolerance': 0.5, 'unit': 'pairs'}], 'criterion': 'M1 to M9 over all pairs of accepted components. Count the pairs with p < 0.05 with all cases, and those of them that keep p < 0.05 after M9. Reproduced when both counts are within tolerance under one reading of O1 to O4 and O6 to O9; partially reproduced when one is. The count expected by chance, 5% of the pairs tested, and the share of data units M9 keeps (85.8% in the paper) are reported beside them.', 'data': 'with_inputs', 'depends_on': ['s1-components'], 'datasets': ['openneuro-ds002748']}

## s1-dmn-lfr-ic1-ic9
{'source': 'Discussion 4.1, paragraph 3; Table 3, row 1-9; Figure 1', 'statistics': [{'a
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 62000 | grep -n -i -E "table [0-9]+|IC[0-9 ]|stanford|51 |29 |seven|exclu|lay|minutes|dysthym|F3|occipital|anatom|normaliz|artifact|MADRS" | cut -c1-900 | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('reproduce_bezmaternykh_2021.ipynb'))
for i in (12,11,13,15,33,132,174,127,177,143,152): print('=====',i); print(''.join(nb['cells'][i]['source']))
E
grep -n -i -E "def |recover|MIN_MATCH|0\.1\b" rsn.py | head -120
```

```
===== 12
score = ["Zung_SDS", "BDI", "MC-SDS", "TAS-26", "ECR-avoid", "ECR-anx", "RRS-sum", "RRS-brooding", "Edinburgh"]
a = people1.set_index("participant_id").loc["sub-51"]
b = people2.set_index("participant_id").loc["sub-28"]
print("ds002748 sub-51:", [a[c] for c in score], "age", a.age)
print("ds003007 sub-28:", [b[c if c in b else c + "_ses-pre"] for c in score], "age", b.age)
# all columns the two tables share, for the people whose recordings are in both, and for this pair
study1 = {ids[p]: s for s, _, p in runs[1]}
shared_people = {s: study1[ids[p]] for s, e, p in runs[2] if e == "ses-pre" and ids[p] in study1} | {"sub-24": "sub-41", "sub-25": "sub-40"}
name = {c: c if c in people2 else c + "_ses-pre" for c in people1.columns[1:] if c != "group" and (c in people2 or c + "_ses-pre" in people2)}
A, B = people1.set_index("participant_id"), people2.set_index("participant_id")
def differing(x, y):
    return [c for c, d in name.items() if not (A.loc[x, c] == B.loc[y, d] or (pd.isna(A.loc[x, c]) and pd.isna(B.loc[y, d])))]
print(f"{len(shared_people)} people with recordings in both datasets; columns compared {len(name)}; people whose rows differ in any:",
      [y for y, x in shared_people.items() if differing(x, y)])
print("Columns in which sub-51 and sub-28 differ:", {c: (A.loc["sub-51", c], B.loc["sub-28", name[c]]) for c in differing("sub-51", "sub-28")})
t1 = lambda s, e: f"{s}/{e}/anat/{s}_{e}_T1w.nii.gz"
print("Fine-detail correlation of the anatomical images after rigid registration")
treated, mine = list(people2.participant_id[15:]), (files1, "sub-51/anat/sub-51_T1w.nii.gz")
others = [s for s in treated if s != "sub-28"]
[... 231 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re
t=open([__import__('glob').glob('paper/*')][0][0]).read()
for k in ['Stanford','findlab','no match','6 minutes','excluded because','part of the','subset','Study 2','study 2','openneuro','OpenNeuro','reference anat','default settings','dysthymia','MADRS and BDI','not matched']:
    for m in list(re.finditer(k,t))[:6]: print('*',k,':',t[max(0,m.start()-250):m.end()+250].replace('\n',' '),'\n')
E
grep -n "Table 2\|Table 5\|Table 9\|Table 3" paper/*.txt | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_bezmaternykh_2021.ipynb'))
d=os.environ['TMPDIR']
for i,c in enumerate(nb['cells']):
    for k,o in enumerate(c.get('outputs',[])):
        p=o.get('data',{}).get('image/png')
        if p: open(f'{d}/f{i}_{k}.png','wb').write(base64.b64decode(p)); print(i,k,len(p))
# any errors
    for o in c.get('outputs',[]):
        if o['output_type']=='error' or o.get('name')=='stderr': print('ERR',i,str(o)[:300])
E
sed -n 600,700p rsn.py; sed -n 974,1050p rsn.py; sed -n 1130,1180p rsn.py; sed -n 779,803p rsn.py
```

```
9 1 450748
23 0 368128
23 2 600988
23 3 373184
23 5 602828
23 6 430488
23 8 549996
23 9 427924
23 11 550312
59 1 46568
127 0 48832

# ------------------------------------------------------------------ naming the components (M4 to M6, O4, O5)

# For each component of the paper, its FMRIB template(s) (Tables 2 and 5), the regions its text puts it in
# (Discussion 4.1 to 4.3, as M6 cites them) as SPM12 Neuromorphometrics labels, and the printed template correlation.
# The Stanford ROIs are not served any more, so IC11 and IC17 of study 1 rest on regions alone. "sup" keeps
# the part of the region above z = 40 mm ("superior precuneus").
_B = lambda *names: [f"{s} {n}" for n in names for s in ("Right", "Left")]
_L = lambda *names: [f"Left {n}" for n in names]
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 9p paper/*.txt; grep -n -A110 "GM: gray\|Table 5\b" paper/*.txt | grep -n -i "Yes\|No\b" | head -60; grep -n -B2 -A3 "MADRS" paper/*.txt | sed -n '/Table 9/,$p' | cut -c1-500 | head -60
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f9_1.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f23_6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f23_8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f127_0.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
a=yaml.safe_load(open('bezmaternykh-2021-01.yaml'))
for o in a['outcomes']:
    d=[str(x) for x in o.get('deviations',[])]
    if o['claim'] in('s2-decrease-untreated-increase-treated','no-result-survives-correction','s1-seven-pairs-five-after-motion','s2-cbt-no-change-correlations','s2-dmn-ecn-unrelated-to-outcome','s1-components','s1-dmn-lfr-most-discriminating','two-pairs-shared-between-studies','s2-tr-ic5-ic13','s2-nt-ic10-ic12'):
        print(o['claim'],o.get('assumed')); [print('   -',x[:150]) for x in d]
    if o.get('assumed') and not any(x.startswith('Assumed') for x in d): print('NOASSUME',o['claim'])
print([o['claim'] for o in a['outcomes'] if o.get('assumed') and any('O4' in str(x) for x in o['deviations'])])
E
sed -n 270,310p paper/*.txt >/dev/null; python3 - <<'E'
import glob,re
t=open(glob.glob('paper/*')[0]).read().split('\n')
i=[k for k,l in enumerate(t) if l.startswith('IC no.')]
print(i)
for k in i: print(' | '.join(x for x in t[k-3:k+230] if x)[:2600],'\n')
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -A6 "## 2.1" paper/*.txt; grep -n -A4 "## 2.4" paper/*.txt; python3 - <<'E'
import json
nb=json.load(open('reproduce_bezmaternykh_2021.ipynb'))
for i in (28,129,22): print('=====',i); print(''.join(nb['cells'][i]['source']))
E
sed -n 840,853p rsn.py; grep -n "LAGS\b" rsn.py | head; grep -n -A12 "^LAGS\|LAGS =" rsn.py
```

Result: not kept, because it reads the paper's text.

**Agent**

## 1. Outcomes and assumptions

**Outcomes.** I agree with all 47 stated outcomes: 5 reproduced, 5 partially reproduced, 37 not reproduced. The claims file, attempt record, README and Summary (cell 178) agree with one another. The two I disputed, `s2-nfb-baseline-correlations` and `s2-tr-baseline-correlations`, are now "not reproduced".

**Agreement with reservations**
- **`s1-components`** is reproduced under one of four readings (cell 28), which the criterion allows. The other three give "partially", and all pair claims use one of those three. By the README's definition of "on an assumption" and the claims file's rule, it should be `assumed: true`, or the definition should exempt it.
- **`s2-tr-ic1-ic3` and `s2-cbt-ic1-ic3`** rest on a weak IC3 (template r 0.28; 0.15 direct). In the cell 23 montage, its main slice is at z = -22, at the occipital-cerebellar edge. The first holds only with detrending. Both limits are disclosed.
- **`s2-dmn-ecn-unrelated-to-outcome` and `s2-cbt-no-change-correlations`** are literal results of the t approximation. With exact p they become reproduced on the main route (cells 161, 143). This is stated.
- **`no-result-survives-correction`** depends on the number of accepted pairs. This is stated in the notes.

**Assumptions.** 24 outcomes are marked `assumed: true`, and each lists its assumptions.

| Assumption | Judgement |
|---|---|
| Normalisation through the anatomical image (O2 a) | Reasonable, but the direct route has better templates for 5-13 |
| GIFT detrending | Reasonable: 84.0% of data units kept with it, 9.0% without (cell 25). Chosen after results were seen, which is disclosed |
| Time shift up to 3 s | Reasonable |
| Best match whatever its quality | Follows the claims file |
| Match of 0.1 or more needed for support | Reasonable. It departs from the criterion's wording and was added after results were seen; both are disclosed. Main-route matches are at 0.02 or less, or 0.20 or more, so the exact bound does not matter there |
| t approximation for p | Follows the claims file |

**One assumption is missing.** The signed tissue rule (O4 a) is not listed for any `assumed: true` outcome.
- For `s2-decrease-untreated-increase-treated` it decides the result. The absolute rule gives "not reproduced" on the anatomical route (cell 129), and neither the conclusion nor the notes say so.
- It should also be listed for `no-result-survives-correction`, because it sets the pair count.

**Claims file.** I found no misreading of the paper that changes an outcome.

## 2. Text against printed outputs

The numbers in the "**Result:" cells and the outcome notes match the outputs, apart from the points below.

**Not supported, or too strong**
1. **Attempt record, question on group maps:** "Three components of study 2 … IC12, IC14 and IC17, were not recovered here (best matches correlate at 0.02 or less …)". This is true of the anatomical route only. By the direct route IC14 is 0.21 and IC17 is 0.15, both marked recovered (cell 20). The README's "were not recovered" also omits the route. The Summary states it correctly.
2. **Summary, cell 178:** "The normalisation route alone decides three claims". Within the direct route, 11-13 also needs detrending and anatomical matching (cell 44). Both 5-13 claims also need detrending (cells 92, 110).
3. **Summary, cell 178:** the same bullet gives `s1-visual-language-ic5-ic17` as the other claim that changes by route. It omits `s2-nfb-baseline-correlations`, which goes from "no to partly" (cell 177).
4. **Summary, cell 178:** "The number of significant pairs is at or little above what chance gives." The main reading has 4 against 1.8. The direct matched set has 8 against 2.8 (cell 31).
5. **Summary, cell 178:** "The Stanford maps are not served any more, so IC11 and IC17 of study 1, and IC14 and IC17 of study 2, are matched by region alone." The reason is wrong for study 2. The paper's Table 5 gives no match for those two components.
6. **README:** "It takes about 50 minutes". The notebook prints 56.0 min (cell 174).
7. **Cell 7:** leaving out sub-45 "changes no significance in study 1". Cell 59 tests only the eight pairs of Table 3.

**Not visible in the outputs**
- **Cell 84 and the note for `s2-nt-ic10-ic12`:** "Six readings of the direct route". Cell 83 prints six readings without giving the route.
- **Finding 3, "the same voxels":** the code for cell 13 compares every 20th volume only.

**Omitted**
- With no time shift, the anatomical route gives a significant rise for TR 5-13 (p = 0.015, cell 92) and CBT 5-13 (p = 0.016, cell 110).
- It also gives significant differences for 11-13 (p = 0.037, 0.024 after M9, cell 44) and 11-17 (p = 0.012, cell 53).
- The claims file makes zero shift a variant only, so no outcome changes. However, "The anatomical route does not find it in any" (cells 93, 111) should mention it.

**Unclear wording**
- **Cell 54:** "On the printed means and SDs giving t near -1.7 …" is hard to follow.
- **Cell 126:** for NFB 13-14, "the result is the same" by the direct route holds for the outcome only. The change there has the opposite sign (-0.21 to 0.13, cell 125).

**My round-1 reasons.** All 47 are present with the right outcomes, and the two disagreements are marked `agrees: false`. Of these, 38 are verbatim. The other 9 add a sentence taken from my problem list, and all are faithful. The labels "B1" to "B6" mean nothing without my report.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Components that are not the paper's | Resolved: rule stated, full tables and maps added (cells 20, 22, 23), wording corrected |
| 2. Normalisation decides three claims | Resolved, apart from the wording in section 2 |
| 3. Spearman with n = 3 | Resolved: exact p and n are printed and discussed |
| 4. Exact p not carried through | Resolved (cells 143, 177) |
| 5. sub-51 and sub-28 scores | Resolved: variant in cell 132, stated in the affected conclusions |
| 6. Correction bound | Resolved: outcome under the paper's bounds is printed (cell 174) |
| 7. Late choice of detrending | Disclosed |
| 8. Undetrended 1 and 2 TR shifts | Resolved: added, giving 224 and 56 readings |
| 9. Matched set outside the counts | Resolved: stated, with its own counts (cell 31) |
| 10, 11. Stanford maps; re-implementation | Remain as declared limits |
| 12. "Same MD5" | Resolved: the file id contains the MD5 (cell 11) |

My requests for registration checks, all-component maps and outcome counts by reading are met (cells 9, 22, 23, 35 onward). The images of the weakest fits show good alignment.

**What remains that bears on a conclusion**
- The tissue rule is not stated as an assumption for `s2-decrease-untreated-increase-treated`.
- `s1-components` is not marked as differing between readings.
- There is no side-by-side run with GIFT or the FNC toolbox. The missing components may therefore come from this pipeline, as the README and Summary allow.

## 4. Critical findings

One finding is rated `critical`.

**Finding 1: ds002748 sub-51 and ds003007 sub-28.** The named cell, `finding-sub51-sub28` (cell 12), shows what it states:
- **Scores:** 16 shared columns were compared and only age differs (29 and 27). ZSRDS 53 and BDI 33 are identical.
- **Images:** sub-51 correlates with sub-28's two sessions at 0.41 and 0.36. Two sessions of one person give 0.72 to 0.96, and different people give 0.21 to 0.47. Sub-28's own two sessions agree at 0.88.
- **Other patients:** the 28 people with recordings in both datasets have no differing rows.

**`critical` is the right rating.** Either a row of scores or a set of images is filed under the wrong person, and neither dataset shows it alone. Only comparing the two reveals it. The paper says the study 2 patients were drawn from the 51, which makes the missing match more telling. It also affects results: without these scores, TR 10-12 with ZSRDS goes from p = 0.034 to 0.128, and NFB 13-14 with BDI from 0.008 to 0.054 (cell 132). Which record is wrong is unknown, and the finding says so. It gives no `versions` or `fixed_in`, so there is nothing to check there.

**A rating to consider: finding 2 (`major`).** Cells 11 and 13 show 26 byte-identical recordings, plus two with matching voxels, all but one under different subject numbers. Neither README names the other dataset. A user who pools the two would not notice, which fits the "one recording deposited as two" wording of `critical`. I would keep `major`, because each dataset is correct when used alone, but the record should give that reason.

I would not change the other ratings.

## End of run

29 turns, 3 minutes, $2.42 at API prices, result: success.
