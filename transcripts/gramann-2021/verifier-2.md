# gramann-2021 · verifier-2 · run 53210055567

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '^total' | head -60; cat round-1-report.md; wc -c $(find . -type f -size +0 | grep -v '^./\.')
```

```
.:
drwxr-xr-x 6 runner runner     4096 Jan  1 23:42 .
drwxr-xr-x 8 runner runner     4096 Jan  1 23:42 ..
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 22:31 .bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 22:31 .bashrc
drwxr-xr-x 5 runner runner     4096 Jan  1 23:42 .claude
-rw-r--r-- 1 runner runner        0 Jan  1 23:42 .env
-rw-r--r-- 1 runner runner        0 Jan  1 23:42 .env.development
-rw-r--r-- 1 runner runner        0 Jan  1 23:42 .env.development.local
-rw-r--r-- 1 runner runner        0 Jan  1 23:42 .env.local
-rw-r--r-- 1 runner runner        0 Jan  1 23:42 .env.production
-rw-r--r-- 1 runner runner        0 Jan  1 23:42 .env.production.local
-rw-r--r-- 1 runner runner        0 Jan  1 23:42 .env.test
-rw-r--r-- 1 runner runner        0 Jan  1 23:42 .env.test.local
drwx------ 2 runner runner     4096 Jan  1 23:42 .git
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 22:31 .gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 22:31 .github
-rw-r--r-- 1 runner runner        0 Jan  1 23:42 .gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 22:31 .idea
crw-rw-rw- 1 nobody nogroup    1, 3 Jan  1 22:31 .mcp.json
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; head -c 60000 gramann-2021-01.yaml
```

```
<persisted-output>
Output too large (62.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/4bb20e56-c64f-4140-aef0-76eb8cfaa8ec/tool-results/brx608e94.txt

Preview (first 2KB):
# Gramann, Hohlefeld, Gehrke & Klug (2021) on OpenNeuro ds004460

Tests the findings of [Gramann et al. (2021)](https://doi.org/10.1038/s41598-021-97749-8) on
[ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0. Participants turned
their whole body in virtual reality (physR) or a joystick-controlled view (joyR) after a moving sphere, and
turned back to the heading they started from, while EEG and motion were recorded.

| Claims | Outcome |
|---|---|
| Heading error, absolute (`fig1d-`, 7 claims) | all reproduced |
| Heading error, signed (`supp-relative-`, 5 claims) | 4 reproduced; the change of sign at about 110 degrees partially reproduced |
| Reaction time (`supp-reaction-time`, `supp-reaction-time-no-direction`) | reproduced |
| Duration of the rotation and its velocity bins (`supp-velocity-bins`) | not reproduced; the durations match, the bins do not |
| Presence and simulator sickness (`supp-presence`, `supp-sickness-increase`, `supp-sickness-same`) | blocked, data missing |
| Source clusters (`fig1e-`, 3 claims) | RSC partially reproduced; the two claims on the other clusters not reproduced |
| Amplitude and velocity (`fig2-`, 6 claims) | eye and brain amplitudes reproduced; neck, joyR distances and physR distances partially reproduced; no modulation in occipital cortex not reproduced |
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +60001 gramann-2021-01.yaml
```

**Agent calls Bash**

```bash
cat gramann-2021.yaml
```

```
<persisted-output>
Output too large (43.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/4bb20e56-c64f-4140-aef0-76eb8cfaa8ec/tool-results/bhx3xmm59.txt

Preview (first 2KB):
  as a variant for the claim's seed.
  - The worst 10% of epochs are ranked as Supplement, Methods III says, on the activity averaged over time
    per component. A participant with a single component in the cluster has no SD across components, and the
    other two measures decide. The ranking used before round 1 is a variant.
  - Every open point of M5 was run as a variant for all five seeds (200 ms baseline rule, 100 ms shift, baseline
    from the ERSP epochs, averaging before division, bootstrap test), with 20,000 permutations, FDR 0.05, a
    cluster-based permutation test (not the paper's) and, for the claim's seed, the other cluster and ICLabel
    rules.
  - The four check seeds use 1,000 clusterings each and the claim's seed 10,000, for run time. They cover the
    clustering and the permutation tests together.
  assumed: true
- claim: fig3-parietal-joyr
  outcome: partially_reproduced
  notebook: eeg.ipynb
  output: claim:fig3-parietal-joyr
  notes: In the rotation 3 to 9 Hz -1.32 dB (41% of bins significant), 13 to 30 Hz -1.39 (66%) and 30 to 60
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (66.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/4bb20e56-c64f-4140-aef0-76eb8cfaa8ec/tool-results/bvg1lvkwz.txt

Preview (first 2KB):
# Claims for Gramann, Hohlefeld, Gehrke & Klug (2021), Scientific Reports 11:18186, "Human cortical
# dynamics during full-body heading changes", doi:10.1038/s41598-021-97749-8. Dataset
# OPENNEURO:ds004460 ("EEG and motion capture data set for a full-body/joystick rotation task").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by PubMed Central (PMC8440696, JATS flattened), main text
# and Methods, in paper/10.1038-s41598-021-97749-8.txt, and the supplement (MOESM1, PDF, 23 pages, all
# read, including Supplement Figures 1 to 4). No PDF of the main text was supplied; Figures 1 to 3 were
# read as images at the publisher's site. The two videos on OSF (qrw9d, 6mfzg) were not viewed; no
# result rests on them. Claims whose source starts with "Supplement" quote the supplement PDF, so the
# quote checker needs its extracted text (pypdf was used) next to the main text.
#
# Code read. The paper links no code and has no code or data availability statement. Methods, Data
# analysis, names EEGLAB, MoBILAB, the RSA toolbox and "in-house toolboxes". Two were read, as toolboxes
# the paper names and not as its analysis scripts.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/im; cat > $TMPDIR/d.py <<'E'
import json,sys,base64,os
T=os.environ['TMPDIR']
for nb in ['behaviour','eeg']:
    d=json.load(open(nb+'.ipynb'));o=open(f'{T}/{nb}.txt','w')
    for i,c in enumerate(d['cells']):
        o.write(f"\n##### CELL {i} {c['cell_type']}\n"+''.join(c['source'])+'\n')
        for k,x in enumerate(c.get('outputs',[])):
            o.write(f'--- out{k} {x["output_type"]}\n')
            if 'text' in x:o.write(''.join(x['text'])+'\n')
            dd=x.get('data',{})
            if 'image/png' in dd:
                p=f'{T}/im/{nb}_{i}_{k}.png';open(p,'wb').write(base64.b64decode(''.join(dd['image/png'])));o.write('[IMG '+p+']\n')
            elif 'text/plain' in dd:o.write(''.join(dd['text/plain'])+'\n')
E
python3 $TMPDIR/d.py; wc $TMPDIR/*.txt; ls $TMPDIR/im; echo $TMPDIR; head -c 90000 $TMPDIR/behaviour.txt
```

```
<persisted-output>
Output too large (77.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/4bb20e56-c64f-4140-aef0-76eb8cfaa8ec/tool-results/bj9cl23an.txt

Preview (first 2KB):
  1178  11412  78382 /tmp/claude-1001/behaviour.txt
  1601  20132 144220 /tmp/claude-1001/eeg.txt
  2779  31544 222602 total
behaviour_13_1.png
behaviour_22_1.png
behaviour_25_1.png
behaviour_28_1.png
behaviour_31_2.png
behaviour_34_2.png
behaviour_37_1.png
behaviour_42_1.png
behaviour_45_1.png
behaviour_48_1.png
behaviour_51_1.png
behaviour_54_3.png
behaviour_59_1.png
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cat README.md; python3 - <<'E'
import yaml,os
T=os.environ['TMPDIR']
d=yaml.safe_load(open('gramann-2021-01.yaml'))
print({k:(type(v).__name__,len(v) if hasattr(v,'__len__') else v) for k,v in d.items()})
o=open(T+'/att.txt','w')
from collections import Counter
k=[k for k in d if isinstance(d[k],list)]
print(k)
for key,v in d.items():
    if key in('outcomes','results','claims'):
        prev={}
        for r in v:
            o.write(f"\n## {r.get('claim')} | {r.get('outcome')} | {r.get('output')} | {r.get('notebook')}\n")
            for a,b in r.items():
                if a in('claim','outcome','output','notebook'):continue
                if isinstance(b,list):
                    for z in b:
                        z=' '.join(str(z).split())
                        if z in prev:o.write(f'  {a}: [same #{prev[z]}]\n')
                        else:
                            prev[z]=len(prev);o.write(f'  {a} #{prev[z]}: {z}\n')
                else:o.write(f'  {a}: {b}\n')
        print(Counter(r['outcome'] for r in v),len(v))
    else:o.write(f'\n==== {key}\n'+yaml.safe_dump(v,width=200,allow_unicode=True,sort_keys=False))
c=yaml.safe_load(open('gramann-2021.yaml'));print(c.keys());print([ (k,len(v)) for k,v in c.items() if isinstance(v,list)])
E
wc $TMPDIR/att.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/behaviour.txt",
 "limit": 620
}
```

```
# Gramann, Hohlefeld, Gehrke & Klug (2021) on OpenNeuro ds004460

Tests the findings of [Gramann et al. (2021)](https://doi.org/10.1038/s41598-021-97749-8) on
[ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0. Participants turned
their whole body in virtual reality (physR) or a joystick-controlled view (joyR) after a moving sphere, and
turned back to the heading they started from, while EEG and motion were recorded.

| Claims | Outcome |
|---|---|
| Heading error, absolute (`fig1d-`, 7 claims) | all reproduced |
| Heading error, signed (`supp-relative-`, 5 claims) | 4 reproduced; the change of sign at about 110 degrees partially reproduced |
| Reaction time (`supp-reaction-time`, `supp-reaction-time-no-direction`) | reproduced |
| Duration of the rotation and its velocity bins (`supp-velocity-bins`) | not reproduced; the durations match, the bins do not |
| Presence and simulator sickness (`supp-presence`, `supp-sickness-increase`, `supp-sickness-same`) | blocked, data missing |
| Source clusters (`fig1e-`, 3 claims) | RSC partially reproduced; the two claims on the other clusters not reproduced |
| Amplitude and velocity (`fig2-`, 6 claims) | eye and brain amplitudes reproduced; neck, joyR distances and physR distances partially reproduced; no modulation in occipital cortex not reproduced |
| Percentages of significant RSA fields (`supp-rsa-`, 5 claims) | eye, RSC, parietal and occipital partially reproduced; neck not reproduced |
| Spectral perturbations (`fig3-`, 11 claims) | 1 reproduced (no alpha desynchronization in physR), 2 partially reproduced, 8 not reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the
[... 28 more lines not kept]
```

```
1	
2	##### CELL 0 markdown
3	# Gramann et al. (2021), part 1: dataset checks, heading error, reaction time and movement
4	
5	**Paper.** Gramann K, Hohlefeld FU, Gehrke L, Klug M (2021). Human cortical dynamics during full-body heading changes. *Scientific Reports* 11:18186. [doi:10.1038/s41598-021-97749-8](https://doi.org/10.1038/s41598-021-97749-8).
6	
7	**Dataset.** OpenNeuro [ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0 (doi:10.18112/openneuro.ds004460.v1.1.0). The paper cites no dataset version. 1.1.0 (2024-02-08) is the newest published snapshot, the other being 1.0.0 (2023-02-02), and both are later than the paper. Its files are fixed. Files are read at the addresses that OpenNeuro's API gives for this snapshot (`spotrot.files`); nothing is written to disk.
8	
9	**Text used.** The claims file was written from the full text in PubMed Central (PMC8440696), the supplement (PDF) and the images of Figures 1 to 3.
10	
11	**Parts.** This notebook holds the data check, the findings about the dataset and the claims on behaviour. `eeg.ipynb` holds the claims on source clusters, velocity-related amplitudes (Figure 2) and spectral perturbations (Figure 3). M1 to M6 are the methods in the opening comment of `claims/gramann-2021.yaml`.
12	
13	| Claim | Tested |
14	|---|---|
15	| `fig1d-physr-smaller-error`, `fig1d-eccentricity-effect`, `fig1d-interaction`, `fig1d-error-by-eccentricity`, `fig1d-joyr-increases`, `fig1d-physr-135-only`, `fig1d-physr-45-90-same` | here |
16	| `supp-relative-eccentricity`, `supp-relative-direction`, `supp-relative-interactions`, `supp-relative-joyr-larger`, `supp-relative-flip-110` | here |
17	| `supp-reaction-time`, `supp-reaction-time-no-direction`, `supp-velocity-bins` | here |
18	| `supp-presence`, `supp-sickness-increase`, `supp-sickness-same` | blocked, `data_missing`: the questionnaires are not in the dataset |
19	| all `fig1e-`, `fig2-`, `fig3-` and `supp-rsa-` claims | in `eeg.ipynb` |
20	
[... 600 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/behaviour.txt",
 "offset": 621
}
```

```
621	
622	--- out1 stream
623	wrapped, 200 ms, abs 3 SD          joyR means [14.37 19.26 23.11]; Wilcoxon p, 45-90 0.00013, 45-135 0.00021, 90-135 0.0062; below 0.05/9: 2, below 0.05/3: 3
624	wrapped, 200 ms, signed 3 SD       joyR means [14.42 19.34 23.64]; Wilcoxon p, 45-90 9.5e-05, 45-135 0.00016, 90-135 0.0053; below 0.05/9: 3, below 0.05/3: 3
625	unwrapped, start, abs 3 SD         joyR means [14.62 19.35 23.46]; Wilcoxon p, 45-90 0.00013, 45-135 0.00079, 90-135 0.0046; below 0.05/9: 3, below 0.05/3: 3
626	unwrapped, start, signed 3 SD      joyR means [14.67 19.43 24.04]; Wilcoxon p, 45-90 9.5e-05, 45-135 0.00079, 90-135 0.0046; below 0.05/9: 3, below 0.05/3: 3
627	unwrapped, 200 ms, abs 3 SD        joyR means [14.63 19.35 23.5 ]; Wilcoxon p, 45-90 0.00013, 45-135 0.00079, 90-135 0.0046; below 0.05/9: 3, below 0.05/3: 3
628	unwrapped, 200 ms, signed 3 SD     joyR means [14.68 19.43 24.02]; Wilcoxon p, 45-90 9.5e-05, 45-135 0.00079, 90-135 0.0046; below 0.05/9: 3, below 0.05/3: 3
629	
630	--- out2 display_data
631	[IMG /tmp/claude-1001/im/behaviour_34_2.png]
632	
633	##### CELL 35 markdown
634	**Result: reproduced.** The joyR error rises from 45 to 90 to 135 degrees, and all three pairs differ at p < 0.01, the bound the paper prints, in every reading. Assumed: a family of 3 comparisons (0.05/3). With a family of 9 (0.05/9 = 0.0056) the 90 against 135 test (p = 0.0062) just misses with wrapped errors and the absolute outlier rule, which would make the claim partially reproduced; it passes in the other six of the eight readings.
635	
636	##### CELL 36 markdown
637	### fig1d-physr-135-only
638	
639	> significant differences in the physR condition only for the most eccentric positions of 135° as compared to both 45° and 90°
640	
[... 539 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/eeg.txt",
 "limit": 420
}
```

```
1	
2	##### CELL 0 markdown
3	# Gramann et al. (2021), part 2: source clusters, velocity and amplitude, spectral perturbations
4	
5	**Paper.** Gramann K, Hohlefeld FU, Gehrke L, Klug M (2021). Human cortical dynamics during full-body heading changes. *Scientific Reports* 11:18186. [doi:10.1038/s41598-021-97749-8](https://doi.org/10.1038/s41598-021-97749-8).
6	
7	**Dataset.** OpenNeuro [ds004460](https://openneuro.org/datasets/ds004460/versions/1.1.0), snapshot 1.1.0 (doi:10.18112/openneuro.ds004460.v1.1.0), the newest published snapshot; the paper cites none. The EEG is streamed in byte ranges from that snapshot and nothing is written to disk.
8	
9	**Text used.** The claims file was written from the full text in PubMed Central (PMC8440696), the supplement and the images of Figures 1 to 3. `behaviour.ipynb` holds the data checks and the claims on behaviour. M1 to M6 are the methods in the opening comment of `claims/gramann-2021.yaml`; BP is the authors' toolbox, bemobil-pipeline at commit 4161fd5f.
10	
11	**What had to be substituted.** The dataset holds raw EEG only. The channels and segments the authors removed by hand, their AMICA decomposition and their clusters are not in it and not public. This notebook therefore makes a new decomposition (reading (b) of M4), with these steps in place of theirs:
12	
13	| Paper | Here |
14	|---|---|
15	| bad channels removed by hand (mean 17.6) | automatic rule on the correlation of each channel with its interpolation from its neighbours |
16	| bad segments removed by hand | the worst 10% of 1 s windows by amplitude |
17	| AMICA | extended infomax ICA (one model), 250 Hz, after PCA to the data's rank |
18	| DIPFIT | the same head model (DIPFIT's `standard_vol.mat`), lead field by MNE, one dipole per component |
19	| ICLabel in EEGLAB | the same network, through mne-icalabel; a component is kept when its summed brain and other score is above 0.7, as in BP's `bemobil_clean_with_iclabel.m` |
20	
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/eeg.txt",
 "offset": 421,
 "limit": 480
}
```

```
421	TR2 = sr.eeg_trials(B, "both")[0]                                        # M1, quantile over both conditions
422	core = {x for k in range(5) for n in NAMES for x in CHAIN[k, n]}
423	todo = [((s, c), (s, c, sr.VARIANTS if (s, c) in core else sr.VARIANTS[:1], TR[TR.s == s], MOT[s], MON, MOFF, TOUT)) for s, c in sorted({x for v in CHAIN.values() for x in v})]
424	todo2 = [(s, c, sr.VARIANTS[:1], TR2[TR2.s == s], MOT[s], MON, MOFF, TOUT) for s, c in sorted({x for n in NAMES for x in CHAIN[0, n]})]
425	with fork.Pool(4) as pool:
426	    DONE = dict(pool.map(sr._group_job, [x for _, x in todo], chunksize=1))
427	    DONE2 = dict(pool.map(sr._group_job, todo2, chunksize=1))
428	ep = np.array([np.r_[DONE[x][1], DONE[x][3]] for n in NAMES for x in CHAIN[0, n]])
429	print("epochs per participant and cluster, physR and joyR: baseline set {:.1f}, {:.1f} (paper 127.5, 131.9); ERSP set {:.1f}, {:.1f} (104.4, 125.0); velocity {:.1f}, {:.1f} (108, 111)".format(*ep.mean(0)[[0, 2, 1, 3, 4, 5]]))
430	print("participants in the main solution's clusters:", {n: len(CHAIN[0, n]) for n in NAMES}, "(paper: RSC 15, parietal 14, occipital 15, eye 14, neck 16)")
431	print(f"{(time.time() - t_start) / 60:.1f} min so far")
432	
433	--- out0 stream
434	participants (components) of each cluster; distance is from the legend's centroid, * within 17.2 units; centroid and RV are before cleaning
435	 seed   cluster  before distance     centroid    RV after_ICLabel variant artefact variant either            variant n14
436	   +0       rsc 15 (17)    14.1*   2, -30, 15  6.4%       14 (15)          14 (16)        14 (15) 14 (15), distance 14.1
437	   +0  parietal 12 (18)     24.8  33, -76, 41 11.7%       12 (17)          12 (18)        12 (15)   2 (2), distance 43.4
438	   +0 occipital 15 (26)     35.7 -15, -75, 46 12.5%       15 (21)          15 (21)        15 (19)   4 (7), distance 24.7
439	   +0       eye 14 (32)     7.5*  -2, 42, -31 16.8%       14 (32)          14 (32)        14 (32)  14 (32), di
[... 461 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/eeg.txt",
 "offset": 901,
 "limit": 380
}
```

```
901	[IMG /tmp/claude-1001/im/eeg_43_2.png]
902	
903	##### CELL 44 markdown
904	**Result: partially reproduced.** In RSC the band with the most significant fields in physR is 7-9.5 Hz and it is graded, as the paper says, in every seed. In parietal cortex hardly any field is significant (at most 0.34% in a band) and the top band is 4-6.5 Hz. In all four check seeds the parietal top band is 10-12.5 Hz, as in the paper, but it is graded only with +3000, whose cluster is frontal. Theta in RSC, which the Discussion names, is graded with fewer significant fields. With shuffled velocity bins the claim comes out partially reproduced in 18 of 40 draws. Assumed: the substituted decomposition, the cluster rule and the ICLabel rule.
905	
906	##### CELL 45 markdown
907	### fig2-occipital-physr-none
908	
909	> without significant velocity-associated distance modulations in the occipital cortex
910	
911	##### CELL 46 code
912	for k in range(5):
913	    q = RSA[k, "occipital"]
914	    print(f"seed +{1000 * k}: significant fields in physR {q['pct']['paired']['physR']:.2f}% paired, {q['pct']['unpaired']['physR']:.2f}% unpaired (criterion below 0.5%); largest mean ranked distance {q['rdm'][:90, :90].max():.2f} (joyR {q['rdm'][90:, 90:].max():.2f})")
915	_ = outcomes_rsa("fig2-occipital-physr-none")
916	fig, axes = plt.subplots(1, 2, figsize=(7, 3.2))
917	for ax, o, t in zip(axes, (0, 90), ("physR", "joyR")):
918	    m = RSA[0, "occipital"]["masks"]["paired"][o:o + 90, o:o + 90]
919	    ax.imshow(np.where(m, RSA[0, "occipital"]["rdm"][o:o + 90, o:o + 90], np.nan), origin="lower", vmin=0, vmax=1)
920	    ax.set(title=f"occipital, {t}: {m[np.triu_indices(90, 1)].mean() * 100:.1f}% of fields", xticks=range(0, 90, 10), yticks=range(0, 90, 10))
[... 360 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/eeg.txt",
 "offset": 1281
}
```

```
1281	   diff, main seed: no p below 0.0005 is possible, so FDR 0.01 marks a bin only when at least 5% of the plane has a p that small; smallest p found 0.0005, in 5.8% of the plane
1282	outcome by the criterion, seeds +0, +1000, ... +4000: ['partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced', 'partially_reproduced']
1283	seeds whose clusters all lie within 17.2 units of the paper's centroids: none
1284	outcome by variant, main seed: {'pre200': 'partially_reproduced', 'shift': 'partially_reproduced', 'base_ersp': 'partially_reproduced', 'avg_bp': 'partially_reproduced', 'rank_time': 'partially_reproduced', 'boot': 'not_reproduced', 'perm20k': 'partially_reproduced', 'clust': 'reproduced', 'fdr05': 'reproduced', 'alpha_b': 'partially_reproduced', 'artefact': 'partially_reproduced', 'either': 'partially_reproduced', 'n14': 'not_reproduced', 'q_both': 'partially_reproduced'}
1285	outcome by variant, seeds +1000 to +4000, where it differs from that seed's own: {'shift': {'+1000': 'reproduced'}, 'base_ersp': {'+1000': 'not_reproduced'}, 'rank_time': {'+1000': 'not_reproduced'}, 'boot': {'+1000': 'not_reproduced', '+2000': 'not_reproduced', '+3000': 'not_reproduced', '+4000': 'not_reproduced'}, 'perm20k': {'+3000': 'not_reproduced'}, 'clust': {'+1000': 'reproduced', '+2000': 'reproduced', '+4000': 'reproduced'}, 'fdr05': {'+1000': 'reproduced', '+4000': 'reproduced'}}
1286	
1287	--- out1 display_data
1288	[IMG /tmp/claude-1001/im/eeg_69_1.png]
1289	
1290	##### CELL 70 markdown
1291	**Result: partially reproduced.** In both clusters joyR is below physR from 8 to 30 Hz (-1.72 dB parietal, -1.13 dB occipital). The occipital difference has significant bins (16% of that range), the parietal one has none at FDR 0.01. All five seeds give this outcome. The bootstrap test finds nothing, the cluster-based test and FDR 0.05 find both. No seed has both clusters within 17.2 units; the main ones are 24.8 and 35.7 away. Assumed: the substituted 
[... 311 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/att.txt",
 "limit": 330
}
```

```
1	
2	==== schema_version
3	3
4	...
5	
6	==== id
7	gramann-2021-01
8	...
9	
10	==== datasets
11	- archive: openneuro
12	  id: ds004460
13	  version: 1.1.0
14	  doi: 10.18112/openneuro.ds004460.v1.1.0
15	  relation: primary
16	
17	==== paper
18	doi:10.1038/s41598-021-97749-8
19	...
20	
[... 310 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/att.txt",
 "offset": 331
}
```

```
331	## fig3-neck-ersp | not_reproduced | claim:fig3-neck-ersp | eeg.ipynb
332	  notes: No significant bin at FDR 0.01 in the claim's seed (smallest corrected p 0.0134 in joyR, 0.123 in physR). joyR theta -0.38, alpha -0.12, 13 to 60 Hz +0.13 dB. physR 3 to 10 Hz +0.58 and 10 to 60 Hz +0.20 dB. Same outcome in all five seeds, all with a cluster within 17.2 units. With +2000, the nearest (10.6 units), joyR has significant bins in all three ranges but not the order of the means; with 20,000 permutations, the 100 ms shift or FDR 0.05 it gives partially_reproduced, as does the claim's seed with the plain cluster rule. No p can be below 1/2001, so FDR 0.01 marks a bin only when 5% of the time-frequency plane has a p that small. The result is a lack of detection and weak evidence against the paper.
333	  deviations: [same #23]
334	  deviations: [same #24]
335	  deviations: [same #49]
336	  deviations: [same #50]
337	  deviations: [same #51]
338	  deviations #68: The worst 10% of epochs are ranked as Supplement, Methods III says, on the activity averaged over time per component. A participant with a single component in the cluster has no SD across components, and the other two measures decide. The ranking used before round 1 is a variant.
339	  deviations #69: Every open point of M5 was run as a variant for all five seeds (200 ms baseline rule, 100 ms shift, baseline from the ERSP epochs, averaging before division, bootstrap test), with 20,000 permutations, FDR 0.05, a cluster-based permutation test (not the paper's) and, for the claim's seed, the other cluster and ICLabel rules.
340	  deviations: [same #25]
341	  assumed: True
342	
343	## fig3-eye-ersp | not_reproduced | claim:fig3-eye-ersp | eeg.ipynb
344	  notes: joyR theta -0.44, alpha -0.22, 13 to 60 Hz -0.11 dB, no significant bin (smallest corrected p 0.023). physR theta +1.49 and alpha +1.06 dB, alpha significant at FDR 0.01 with three check seeds. physR 22 to 30.5 Hz +0.14 dB, no significant bin in any seed. Same o
[... 458 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 gramann-2021.yaml
```

```
# Claims for Gramann, Hohlefeld, Gehrke & Klug (2021), Scientific Reports 11:18186, "Human cortical
# dynamics during full-body heading changes", doi:10.1038/s41598-021-97749-8. Dataset
# OPENNEURO:ds004460 ("EEG and motion capture data set for a full-body/joystick rotation task").
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record as served by PubMed Central (PMC8440696, JATS flattened), main text
# and Methods, in paper/10.1038-s41598-021-97749-8.txt, and the supplement (MOESM1, PDF, 23 pages, all
# read, including Supplement Figures 1 to 4). No PDF of the main text was supplied; Figures 1 to 3 were
# read as images at the publisher's site. The two videos on OSF (qrw9d, 6mfzg) were not viewed; no
# result rests on them. Claims whose source starts with "Supplement" quote the supplement PDF, so the
# quote checker needs its extracted text (pypdf was used) next to the main text.
#
# Code read. The paper links no code and has no code or data availability statement. Methods, Data
# analysis, names EEGLAB, MoBILAB, the RSA toolbox and "in-house toolboxes". Two were read, as toolboxes
# the paper names and not as its analysis scripts.
#   BP  github.com/BeMoBIL/bemobil-pipeline, commit 4161fd5f (2024-12-11), the authors' toolbox. Its
#       misc/bemobil_detect_motion_startstops.m says it is the movement detector of this paper, and
#       misc/bemobil_load_time_frequency_data_of_cluster.m has this study's folder (Spot_Rotation) in
#       it. It also holds the repeated clustering. It is later than the paper and may differ from what
[... 324 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 gramann-2021.yaml | head -c 24000
```

```
sR in the six cells of direction
    and eccentricity. "Larger" is read as further from zero. The text and the figure disagree on the
    cells. Readings (a) anti-clockwise 45 and clockwise 135 (text), (b) clockwise 45 and anti-clockwise
    135 (Supplement Figure 1B and 1A). The number of comparisons for this interaction is open too, (i)
    6 condition pairs or (ii) 18 with the 12 eccentricity pairs. Reproduced when, under one reading,
    both cells are significant at the Bonferroni level with joyR further from zero. Partially reproduced
    when one is.
- id: supp-relative-flip-110
  statement: In both conditions and directions the signed error changes from overshoot to undershoot
    at an eccentricity of about 110 degrees.
  source: Supplement, Results, Relative heading error; Supplement Figure 2A and 2B
  quote: visual inspection of the relative heading errors in decimal steps revealed for both conditions
    and rotation directions a flip from “overshoot“ to “undershoot“ errors at about 110°
  expected:
  - quantity: eccentricity at which the signed heading error changes sign
    value: 110
    tolerance: 11
    unit: degrees
  criterion: Signed error as M2, in the 10 degree categories of Supplement Figure 2 (25 to 145 degrees,
    each +/- 5). The paper judged by eye. The sign change is taken where the line between category values
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48001 gramann-2021.yaml
```

```
ure
    2D, rows 3 and 4
  quote: 'for physR the effect was pronounced only in the alpha (RSC, 7–9.5 Hz) and alpha/beta frequency
    ranges (parietal: 10–15.5 Hz)'
  depends_on:
  - fig1e-rsc-cluster
  - fig1e-parietal-occipital-clusters
  criterion: Velocity grading as M6, physR quadrant. "Pronounced" is read as holding the largest share
    of significant fields. For RSC the band is 7-9.5 Hz; for parietal cortex it is one of 10-12.5 and
    13-15.5 Hz. Reproduced when in each cluster the band with the most significant fields is a named
    one and is graded. Partially reproduced in one cluster. The Discussion (paragraph 3) instead puts
    the RSC modulation in physR mainly in theta; the 4-6.5 Hz result is shown as a variant.
- id: fig2-occipital-physr-none
  statement: In occipital cortex velocity does not modulate the distances in physR.
  source: Results, Head rotation velocity differentiates oscillatory neural activity, paragraph 3; Figure
    2D, row 5; Discussion, paragraph 3
  quote: without significant velocity-associated distance modulations in the occipital cortex
  depends_on:
  - fig1e-parietal-occipital-clusters
  criterion: A claim of absence, judged on test II of M6 in the physR quadrant of the occipital cluster,
[... 285 more lines not kept]
```

**Agent**

I've read both notebooks, the record and the claims file. Next I'm checking the helper code behind a few doubtful points, then the plots.

**Agent calls Bash**

```bash
grep -n "^def \|^VARIANTS\|^LEGEND\|^EDGES\|^MAX_DIST" spotrot.py; python3 - <<'E'
import re
s=open('spotrot.py').read()
for f in ['perm','sign_flip','fdr','remask','band','judge_ersp','judge_rsa','pick_all','nearest','members','grading','_ersp_job','_null_job','clusters_test','clust','ersp_test','count_clean','shuffled','solution_scores','fit_dipoles']:
    m=re.search(r'^def '+f+r'\(.*?(?=^def |^[A-Z_]+ = |\Z)',s,re.S|re.M)
    if m: print(m.group(0))
E
```

```
53:LEGEND = {"rsc": (8, -42, 18), "parietal": (44, -63, 23), "occipital": (9, -81, 20), "eye": (4, 46, -28),
59:def seed(claim, k=0):
65:def files():
82:def fetch(path_or_url, start=None, stop=None):
101:def read_tsv(path, **kw):
105:def stem(s, c, kind="eeg"):
109:def motion_path(s, c):
121:def trials(ev):
139:def load_motion(s, c):
150:def yaw_of(q):
157:def yaw_velocity(t, q):
169:def detect(v, coarse, bp=False, buffer=2.0, min_dur=0.285):
198:def behaviour(s, conds=CONDS):
240:def rm_anova(X, names):
267:def wrap(x):
274:def heading_error(T, start="yaw0", rule="abs", wrapped=True):
288:def cell_means(V, absolute=True):
296:def head_model():
319:def project(p, V, F):
339:def coregister(P, neck, H):
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,yaml,re
# output labels -> cells
for nb in ['behaviour','eeg']:
    d=json.load(open(nb+'.ipynb'))
    print(nb,[(i,c.get('id'),c['metadata']) for i,c in enumerate(d['cells']) if c['cell_type']=='code' and (c['metadata'])][:60])
d=yaml.safe_load(open('gramann-2021-01.yaml'))
c=yaml.safe_load(open('gramann-2021.yaml'))
print(set(x['id'] for x in c['claims'])^set(r['claim'] for r in d['outcomes']))
ins={r['claim'] for r in d['outcomes'] if r.get('assumed')};print(len(ins))
r1=open('round-1-report.md').read()
tab={m[0]:(m[1],m[2]) for m in re.findall(r'^\| ([a-z0-9-]+) \| (.*?) \| (.*?) \|$',r1,re.M)}
for r in d['verifications'][0]['results']:
    o,re_=tab[r['claim']]
    if not o.startswith(r['outcome']): print('OUT',r['claim'],o,r['outcome'])
    a=re_.replace('°',' degrees').replace('−','-'); b=r['reason'].replace('degreess','')
    if a.strip()!=b.strip(): print('DIFF',r['claim'],'\n  R1:',a,'\n  REC:',b)
E
grep -n -i "women\|female\|age range\|range 20\|20 to 46\|20–46\|ICLabel\|IClabel" paper/*.txt | cut -c1-600
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 953,1006p spotrot.py; sed -n 1066,1112p spotrot.py; sed -n 53,64p spotrot.py; sed -n 137,138p paper/*.txt | cut -c500-1800; cat > $TMPDIR/p.py <<'E'
import sys,numpy as np
sys.path.insert(0,'.')
import spotrot as sr
# 12 participants, effect with the same sign in all participants over 30% of a plane
rng=np.random.default_rng(1)
X=rng.normal(size=(12,1000)); X[:,:300]=-abs(X[:,:300])-1
k=[]
for s in range(60):
    p=sr.perm_p(X,np.random.default_rng(s)); p=p[0] if isinstance(p,tuple) else p
    k.append((round(p.min(),4),int(sr.fdr_mask(p)[:300].sum())))
from collections import Counter
print(Counter(a for a,b in k)); print(k[:12])
# only 6% covered
X=rng.normal(size=(12,1000)); X[:,:60]=-abs(X[:,:60])-1
k=[]
for s in range(200):
    p=sr.perm_p(X,np.random.default_rng(s)); p=p[0] if isinstance(p,tuple) else p
    k.append(int(sr.fdr_mask(p).sum())>0)
print('6% of plane, 12 participants: share of permutation draws with any significant bin',np.mean(k))
E
PYTHONDONTWRITEBYTECODE=1 python3 $TMPDIR/p.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/im; python3 -c "
from PIL import Image;import glob
for f in sorted(glob.glob('*.png')): print(f,Image.open(f).size)
def sheet(fs,out,w=2,W=900):
    ims=[Image.open(f).convert('RGB') for f in fs]
    ims=[i.resize((W,int(i.height*W/i.width))) for i in ims]
    rows=[ims[i:i+w] for i in range(0,len(ims),w)]
    H=sum(max(i.height for i in r) for r in rows)
    s=Image.new('RGB',(W*w,H),'white');y=0
    for r in rows:
        for j,i in enumerate(r): s.paste(i,(j*W,y))
        y+=max(i.height for i in r)
    s.save(out)
b='behaviour_%s.png'
sheet([b%x for x in ('8_1','13_1','22_1','25_1','28_1','31_2')],'../s1.png')
sheet([b%x for x in ('34_2','37_1','42_1','45_1','48_1','51_1')],'../s2.png')
sheet([b%x for x in ('54_3','59_1','62_1','65_2')],'../s3.png')
e='eeg_%s.png'
sheet([e%x for x in ('8_1','11_1','14_1')],'../s4.png',1,1300)
" || echo nopil
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from PIL import Image;import glob
    ^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'PIL'
nopil
Shell cwd was reset to
```

**Agent calls Bash**

```bash
which python python3 convert montage ffmpeg node; for p in python3.1{0,1,2,3,4} python3; do command -v $p && $p -c 'import numpy,sys;print(sys.version,numpy.__version__)'; done 2>&1 | head; python3 -c "import math;print((1-2/4096)**2000,(1-2/8192)**2000,(1-2/2**15)**2000)"
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3.13
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,sys;print(sys.version,numpy.__version__)
    ^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
/usr/bin/python3.14
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,sys;print(sys.version,numpy.__version__)
0.37651364292212935 0.6136436681408562 0.88508283636512
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_8_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_13_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_22_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_25_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_28_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_31_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_34_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_37_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_42_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_45_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_48_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_51_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_54_3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_59_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_62_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/behaviour_65_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_8_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_11_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_14_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_25_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_25_3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_28_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_31_3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_31_4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_34_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_37_3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_40_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_43_2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_46_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_49_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_52_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_55_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_60_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_63_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_66_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_69_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_72_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_75_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_78_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_81_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_84_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_87_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/im/eeg_90_1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 897,950p spotrot.py; grep -n "SUBJECTS *=" spotrot.py; grep -n "SamplingFrequencyEffective" -r *.ipynb spotrot.py | cut -c1-200; grep -n -i "blocked\|testab" spotrot.py | head; sed -n 653,725p spotrot.py | head -75
```

```
def epoch_sets(d, pre="r500", avg=None):
    """Masks of the baseline and ERSP epochs of one condition. avg: |component activity| averaged over the epoch's
    time, trials x components of the cluster. The worst 10% go by the ranks of the Mahalanobis distance (weight
    3), the SD across components (1) and the mean (1), as Supplement, Methods III says. A participant with one
    component has no SD across components; the other two measures then decide."""
    moved = (d[pre] > 5) | (d["rmov"] > 5)
    base = (~moved & np.isfinite(d.on)).values
    ok = (~moved & ~d.first_off & np.isfinite(d.on) & np.isfinite(d.off)).values.copy()
    if avg is not None and ok.sum() > 10:
        i = np.flatnonzero(ok)
        x = avg[i]
        z = x - x.mean(0)
        maha = np.einsum("ij,jk,ik->i", z, np.linalg.pinv(np.atleast_2d(np.cov(x.T))), z)
        rank = 3 * ss.rankdata(maha) + ss.rankdata(x.std(1)) + ss.rankdata(x.mean(1))
        ok[i[np.argsort(rank, kind="stable")[len(i) - int(round(0.1 * len(i))):]]] = False
    return base, ok


def cluster_ersp(a):
    """ERSPs of one participant in one cluster, for each variant. Returns {variant: (cond, freq, time) power
[... 108 more lines not kept]
```

**Agent**

# Verifier report, round 2

Counts from the claims file and attempt record: 43 claims; 16 reproduced, 11 partially reproduced, 13 not reproduced, 3 blocked. 29 outcomes are `assumed: true` (all 25 EEG claims and 4 on behaviour), and 10 are seed-sensitive. I read all printed outputs, the helper's selection, test and criteria functions, and all 43 plots. I ran no analysis code: numpy is not available here. Cell indices count from 0 over all cells.

## 1. Outcomes and assumptions

**I agree with 42 of 43 outcomes and disagree with one.**

**Disagree: `fig3-parietal-joyr`, recorded as partially reproduced. I judge it not reproduced.**
- The significance depends on the random draw of permutations. Cells 75 and 87 test the same parietal joyR maps of the main seed with different draws.
  - Cell 75: smallest corrected p 0.0071, with 41% of the 3-9 Hz bins and 66% of the 13-30 Hz bins significant.
  - Cell 87: smallest corrected p 0.0112, so no significant bin.
- With 12 participants the exact two-sided p cannot be below 2/4096 = 0.00049, almost the same as 1/2001. The chance that 2,000 flips never hit the observed or the mirrored sign pattern is about 38%.
- With 20,000 permutations, a closer estimate of the same test, the outcome is not reproduced (cell 75).
- All four check seeds fail, including the three with a cluster within 17.2 units.
- The notebook calls the outcome fragile, but never says that the draw alone can change it.

**Agree by the criterion, but the evidence is weak**

| Claim | Why |
|---|---|
| `fig2-eye-amplitude-velocity` | Three of four check seeds give partial. Shuffled velocities reproduce it in 6 of 40 draws (cell 31). |
| `fig2-physr-narrow-distance` | Rests on RSC 7-9.5 Hz with rho 0.16 (cell 43). Shuffling gives the same outcome in 18 of 40 draws. |
| `fig2-joyr-broad-distance` | Shuffling gives partial in 13 and reproduced in 3 of 40 draws (cell 40). |
| `fig2-occipital-physr-none` | Two of four check seeds reproduce it. No seed has a cluster within the limit (cell 46). |
| `fig3-parietal-occipital-difference` | Carried only by an occipital cluster 35.7 units away. The bootstrap variant finds nothing (cell 69). |
| `fig3-occipital-joyr` | Two check seeds reproduce it and one does in part. The draw matters here too: seed +3000 alpha is 0% significant in cell 81 and 31% in cell 87. |
| `fig3-no-alpha-desync-physr` | The occipital part is only a non-detection, as stated. |
| Other fig3 "not reproduced" | Low power, as stated. |

The behavioural outcomes are solid. The three blocked claims are correctly blocked.

**Assumptions**
- **Behaviour (4 claims):** wrapping modulo 360 degrees, a family of 3 comparisons and the Methods' fine threshold are all stated and reasonable. What changes without them is given.
- **Source decomposition and ICLabel sum rule:** stated and reasonable. The ICLabel variants change no outcome.
- **Eye and neck clusters not cleaned with ICLabel:** reasonable, and the reason is in the record. No output shows that the cleaning would empty them.
- **Cluster rule:** stated, and openly revised after participant counts were known. It is reasonable as a fallback, but it is not M4.
  - The plain M4 rule (`n14`) changes seven outcomes: `fig2-neck-amplitude-velocity`, `fig2-brain-amplitude-falls`, `fig2-joyr-broad-distance`, `fig2-occipital-physr-none`, `fig3-neck-ersp`, `fig3-parietal-occipital-difference` and `fig3-parietal-joyr`.
  - Conclusions and notes say so only for `fig2-brain-amplitude-falls`, `fig3-neck-ersp` and `fig3-parietal-joyr`.
  - In `n14` the parietal and occipital clusters keep 2 and 4 participants (cell 20). No p below 0.5 or 0.125 is then possible, so the fig3 `n14` results on them are uninformative and should read "too few participants".

**Claims file:** I found no place where it misreads the paper.

## 2. Sentences the outputs do not support

**Notebook**
- **eeg cell 76:** "without a significant bin, which this test cannot give for a window of 3% of the plane". This is wrong when broad effects elsewhere are significant. In cell 81 the same window holds 15% and 3% significant bins (seeds +2000, +4000). In cell 75 the `artefact` variant has 1%.
  - The record repeats it: "that window is 3% of the plane, too small for this test".
  - Cell 57's wording, "an early burst alone", is correct.
- **eeg cell 92:** "the claims on them are tested on sources near to, but not the same as, the paper's". The clusters are 24.8 and 35.7 units away, beyond the 17.2 limit. Cell 19 calls a far cluster "another source".
- **eeg cell 92:** "The clusters other than RSC move with the seed" is too simple. RSC itself leaves the limit with +3000. The eye and neck clusters used downstream stay within it in all five seeds (cell 20).
- **eeg cell 67 and the record:** "the 8 to 30 Hz difference is significant in all five seeds". Cell 66 prints the band result of these variants only for the main seed. For the others it prints only "partially_reproduced", which could also come from theta.
- **eeg cell 44:** "it is graded, as the paper says". The rho of 0.16 is not given, and the plot shows a U shape, not a rise.
- **eeg cell 4:** the 17.2-unit rule "is of the same size as the error of a single noisy component". Median errors are 5 to 11 mm. Only the 90th percentile (14 to 30 mm) is that large.
- **behaviour cell 18:** `SamplingFrequencyEffective` "agrees with the values above". It is never printed.
- **behaviour cell 4:** "in 18 of 20 participants". Cell 5 covers 19 participants and shows 17 with logged yaw. sub-08 is not shown.

**README**
- "It takes about 40 minutes": the run took 47.4 (cell 93).
- "the parietal and occipital clusters lie 25 and 36 units from the paper's" holds for the downstream clusters. The ones judged in `fig1e-parietal-occipital-clusters` are 43.4 and 24.7 away. The README should say which it means.
- The outcome table and "Ten of the EEG outcomes differ between seeds" are correct.

**Attempt record**
- **Response to `fig2-neck-amplitude-velocity`:** "A test with shuffled velocity bins is added for every fig2 claim". It is missing for `fig2-occipital-physr-none` (cell 46).
- **Response to `fig3-rsc-difference`:** 20,000 permutations were added "as it suggested". I suggested a cluster-based test or counts at the smallest p, not that.
- **Findings whose named cell does not show all they state** (numbers are positions in the list):
  - 3: the `SamplingFrequencyEffective` part is not printed (cell 13).
  - 6: "the other 18 participants" log pose; cell 14 shows only sub-03.
  - 7: cell 15 prints only `current_angle` strings, not trial type, direction or pose.
  - 9: cell 16 prints 157 of 160 electrodes, not which three are missing, and covers only sub-03.

All other result sentences, summary rows, measured values and notes match the outputs.

**My round-1 reasons** are given in my own words for all 43 claims. Additions come from my section B, with its numbers. Cell indices there refer to the round-1 numbering.

## 3. Round-1 points

**Resolved**

| Point | How |
|---|---|
| B1 | Each source now has its own cluster, and distances are stated. |
| B2 | The testability rule is gone. The share of the plane needed is printed, and low power is stated. |
| B3 | Upper bin edge is now the main choice. 2 of 4 crossings fit in all 16 readings. |
| B4 | The occipital cluster now keeps 15 participants, but is farther away. |
| B6 | Three ICLabel readings were run. |
| B7 | Text corrected. |
| B8 | Epoch ranking follows the supplement. |
| B9 | The chance rate is measured and stated, except for `fig2-occipital-physr-none`. |
| B10 | Called a conjecture. |
| B11 | Quantile over both conditions and the M5 variants were run. |
| B12 | Disclosed or corrected. |

From section C, yaw direction, ICA convergence, dipole recovery and outcomes for near-enough seeds are now printed.

**Partly resolved:** B5, clustering instability. The ten blocks show that searches of 1,000 solutions vary widely. The spread at 10,000 remains unknown, as cell 18 says.

**Remaining, bearing on a conclusion**
1. `fig3-parietal-joyr` depends on the permutation draw (section 1). Clustering and permutation seeds are never separated.
2. The main-seed parietal and occipital clusters lie outside the limit, and no seed has both inside. Claims on them say little about the paper's sources.
3. The cluster rule was chosen after results were known, and four of its seven effects on outcomes are not mentioned.
4. Two participants' ICA stopped short of tolerance (sub-06, sub-12). This is disclosed, and its effect is untested.

## 4. Critical findings

**Finding 1 (repeated demographics) is the only one rated `critical`.** It names behaviour.ipynb, `finding-demographics-repeated`, which is cell 8.
- **Shown:** age, sex and handedness of sub-11 to sub-20 equal those of sub-01 to sub-10, in order. The file gives 12 women, mean age 26.00 (SD 3.89), 21 to 34.
- **Not shown by that cell:**
  - The README's figures are typed into a `print` statement, not read from the README.
  - "The EEG recordings themselves are not repeated" is shown in cell 3, not cell 8.
  - "At least half of the demographics are wrong" is an inference. It is sound for the rows as a whole, but single values could be right by chance.
- **Versions:** the finding gives neither `versions` nor `fixed_in`, and version 1.0.0 was not checked.
- **Rating:** `critical` is right. Each value looks plausible and nothing marks the repeat, so an analysis using age or sex as given comes out wrong. One point against it: the README's totals contradict the table, so a user who compares them would notice. No claim of the paper depends on it.

The `major` rating of finding 2 (questionnaires missing, cell 9) is reasonable, since it blocks three claims. I would not raise any `minor` finding.

## 5. Plots

No plot contradicts the printed numbers. All can be read, with these reservations:

- **eeg cells 11 and 14:** they draw the clusters judged in the fig1e claims. The parietal, occipital and neck clusters used in all later claims are different ones (cell 20) and are never drawn. This is the most useful missing plot.
- **eeg cell 43:** the RSC 7-9.5 Hz row is starred "graded", but is highest at both the slowest and fastest bins.
- **eeg cells 25, 31, 40 and 43:** each panel has its own colour scale, so panels cannot be compared. The star does not show rho or the share of significant fields. Lines of rank against bin, with the shuffled range, would show the result better.
- **eeg cell 46:** colour stands for distance, but there is no colour bar, and the vertical axis has no label.
- **eeg cell 63:** the colour scale saturates in theta and alpha. The title says so (10% of bins beyond ±2 dB in physR).
- **behaviour cell 8:** shows the repeat for age only, not sex or handedness.
- **behaviour cell 45:** the legend covers some participant lines.

**Claims or findings without a plot:** the three blocked claims and finding 2, where none is possible. `fig1d-physr-45-90-same` shares the plot of cell 37, which shows it adequately.

## End of run

67 turns, 3 minutes, $2.73 at API prices, result: success.
