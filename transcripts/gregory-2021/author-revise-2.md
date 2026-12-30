# gregory-2021 · author-revise-2 · run 52715709086

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -la entries/gregory-2021 transcripts/gregory-2021 paper questions; cat transcripts/gregory-2021/verifier-2-report.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd5394cf-bc79-4c69-a88f-af4e59bc72da/tool-results/bfu504wni.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd5394cf-bc79-4c69-a88f-af4e59bc72da/tool-results/bt7rjyn8k.txt

Preview (first 2KB):
Wed Dec 30 09:08:15 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la transcripts/gregory-2021 questions/gregory-2021* claims/gregory-2021* attempts/gregory-2021*; wc transcripts/gregory-2021/verifier-2-report.md; head -c 28000 transcripts/gregory-2021/verifier-2-report.md
```

```
ls: cannot access 'questions/gregory-2021*': No such file or directory
-rw-r--r-- 1 runner runner 50717 Dec 30 08:53 attempts/gregory-2021-01.yaml
-rw-r--r-- 1 runner runner 52588 Dec 30 08:53 claims/gregory-2021.yaml

transcripts/gregory-2021:
total 576
drwxr-xr-x   2 runner runner   4096 Dec 30 08:53 .
drwxr-xr-x 697 runner runner  20480 Dec 30 08:53 ..
-rw-r--r--   1 runner runner   6100 Dec 30 08:53 author-report.md
-rw-r--r--   1 runner runner   2556 Dec 30 08:53 author-revise-1-report.md
-rw-r--r--   1 runner runner 102282 Dec 30 08:53 author-revise-1.md
-rw-r--r--   1 runner runner 242242 Dec 30 08:53 author.md
-rw-r--r--   1 runner runner   2840 Dec 30 08:53 claims-check-report.md
-rw-r--r--   1 runner runner  32644 Dec 30 08:53 claims-check.md
-rw-r--r--   1 runner runner   2889 Dec 30 08:53 claims-report.md
-rw-r--r--   1 runner runner  68074 Dec 30 08:53 claims.md
-rw-r--r--   1 runner runner  10434 Dec 30 08:53 verifier-1-report.md
-rw-r--r--   1 runner runner  28841 Dec 30 08:53 verifier-1.md
-rw-r--r--   1 runner runner   9283 Dec 30 08:53 verifier-2-report.md
-rw-r--r--   1 runner runner  31554 Dec 30 08:53 verifier-2.md
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 25000 docs/protocol.md
```

```
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
  understand the claims, but the claims file binds it: it cannot change a
  claim's statement, expected values or criterion. A method detail the file
  lacks it takes from the paper, citing the passage, and it asks a reader
  only when it believes the file misreads the paper.
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +25001 docs/protocol.md
```

```
nts.in`, one or more notebooks, and usually a helper
module.

- **Stream the data** from the archive, at a pinned version of the dataset
  ([archives.md](archives.md)). Do not download files to disk or read local
  paths.
- **Compute every result from the data.** No embedded numbers, arrays or
  images, and no figures read from files.
- **Take every random seed from the claim.** Do not choose one. The seed of a
  claim's generator is `zlib.crc32(b"<paper key>/<claim id>")`, for example
  `np.random.default_rng(zlib.crc32(b"sohn-2019/initial-speed-biased"))`. A
  second generator for the same claim adds 1 to the seed, a third adds 2. Two
  attempts on a claim then start from the same seed, and each claim's section
  has its own generator, so that adding a cell earlier does not change its
  numbers. Never make a generator without a seed.
- **Say how much the seed matters.** A result that depends on random draws (a
  shuffle or permutation test, a bootstrap, a random split, a random start)
  is computed under the claim's seed and under four more: the seed plus 1000,
  2000, 3000 and 4000. Give the range of the measured value over the five in
  the notes. The outcome is the one under the claim's own seed: the criterion
[... 399 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/gregory-2021-01.yaml | head -c 29000
```

```
schema_version: 3
id: gregory-2021-01
datasets:
- archive: openneuro
  id: ds003702
  version: 1.0.2
  doi: 10.18112/openneuro.ds003702.v1.0.2
  relation: primary
paper: doi:10.1093/scan/nsab123
date: 2026-12-30
entry: gregory-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 455 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/gregory-2021-01.yaml | tail -c +29001
```

```
ut.
    The window also holds eye position and signal the filter spreads back from after the items appear,
    so the result is not a measure of attention. Question for the paper's authors. What event was time
    zero in the ERP analysis?
  deviations:
  - The authors' cleaned epochs (data_ica.mat) are used, reading (a) of E1. All 47 participants with EEG
    enter, as in the deposited script.
  - Readings of P1 (correct trials; all clean trials) are both run and agree.
  - The ERP script is not deposited, so the supplement's text is followed (baseline 200 to 0 ms before
    the cue shift, shift at 3 s). None of the deposited files in code/ mentions an ERP step.
- claim: supp-adan-no-interaction
  outcome: reproduced
  notebook: reproduce_gregory_2021.ipynb
  output: claim:supp-adan-no-interaction
  notes: F(1,46) = 0.559, p = 0.458 with correct trials; F = 0.479, p = 0.492 with all. Under the variant
    with time zero at 2.5 s, 500 ms before the cue shift, the interaction is significant (F = 4.69, p
    = 0.036 and F = 4.97, p = 0.031), unlike the printed F = 2.773. No outcome changes when the seven
    miscoded trials are corrected or noisy trials or cut-off participants are left out. The window also
    holds eye position and signal the filter spreads back from after the items appear, so the result is
    not a measure of attention. Question for the paper's authors. What event was time zero in the ERP
[... 338 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/gregory-2021/README.md entries/gregory-2021/entry.yaml; ls -la executed/gregory-2021; head -40 claims/gregory-2021.yaml; grep -n -i "osf" -r claims/gregory-2021.yaml paper/*.txt entries/gregory-2021/{vrwm.py,*.ipynb}; cat questions/README.md | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/gregory-2021/reproduce_gregory_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    if i>50 or i in(0,1,2,3,4,5,6,7,8,9,18,19): print(f'##### {i} {c["cell_type"]} {c.get("id")} {c["metadata"].get("tags")}\n'+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (40KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd5394cf-bc79-4c69-a88f-af4e59bc72da/tool-results/b9lgj0vpn.txt

Preview (first 2KB):
##### 0 markdown c000 None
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
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd5394cf-bc79-4c69-a88f-af4e59bc72da/tool-results/b9lgj0vpn.txt; tail -c +2000 $F | head -c 27000
```

```
P = 0.044 is significant. Held this way the test is not a two-sided test at 5%: a cluster of one sign or the other passes in about
10% of data sets without an effect (shown after the non-social theta test).

Outside inputs: for three claims the paper deposited the data on OSF: `ProcessedData_TablestudyOnline.csv`
(osf.io/s9xmu, file g87vm) and `DataCollatedAvatarRatings_Godspeed.csv` (osf.io/h89tz, file 8e6dw), each checked by SHA-256.

Seeds are `zlib.crc32(b"gregory-2021/<claim>")`, and that plus 1000, 2000, 3000 and 4000.

| Claims | Data | Status |
|---|---|---|
| Location and status accuracy (8 claims), reaction times (2) | dataset, 49 participants | tested |
| Experiment 2 (2), avatar ratings (1) | elsewhere (OSF) | tested |
| Theta and alpha power (13) | dataset, 47 participants | tested |
| ERP of the supplement (4) | dataset, 47 participants | tested |

No claim is blocked.
##### 1 code c001 None
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import hashlib, io, re, time, warnings, zlib
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/cd5394cf-bc79-4c69-a88f-af4e59bc72da/tool-results/b9lgj0vpn.txt; tail -c +29000 $F
```

```
: true_code[p["sub"], 0]}) if (p["sub"], 0) in true_code else p
over = lambda p, limit: [int(i) for i in np.flatnonzero(p["trial_sd"] > limit)]
SETS = {"as in the results above": people, "seven first stick trials recoded": [recoded(p) for p in people],
        "without sub-02": [p for p in people if p["sub"] != "02"],
        "without sub-02, 07 and 36": [p for p in people if p["sub"] not in ("02", "07", "36")],
        "without trials over 100 uV s.d.": [vrwm.adjust(p, drop=over(p, 100)) for p in people],
        "without trials over 50 uV s.d.": [vrwm.adjust(p, drop=over(p, 50)) for p in people],
        "without trials over 30 uV s.d.": [vrwm.adjust(p, drop=over(p, 30)) for p in people],
        "without sub-20": [p for p in people if p["sub"] != "20"]}
print("answers to the recoded trials correct:", {p["sub"]: bool(p["info"][np.flatnonzero(p["info"][:, 5] == 1)[0], 15] == 1) for p in people if (p["sub"], 0) in true_code})
rows = []
for name, group in SETS.items():
    row = {"data": name, "n": len(group)}
    get = lambda band, cue, v, span: vrwm.band_power(group, band, cue, v)[:, :, vrwm.window(*span)]
    for claim, band, cue in ENCODING:
        r = vrwm.cluster_test(get(band, cue, "valid", ENCODE), get(band, cue, "invalid", ENCODE), neighbours, seeds(claim)[0])
        row[f"{band} {'social' if cue == 'avatar' else 'stick'}"] = vrwm.smallest(r, 1 if (band, cue) == ("theta", "stick") else -1)
    r = vrwm.cluster_test(get("theta", "avatar", "pooled", SHIFT), get("theta", "stick", "pooled", SHIFT), neighbours, seeds("fig4a-cue-shift-theta-lower-social")[0])
    row["shift theta"] = vrwm.smallest(r, -1)
    D = {c: get("theta", c, "valid", ENCODE) - get("theta", c, "invalid", ENCODE) for c in ("avatar", "stick")}
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/gregory-2021/vrwm.py | sed -n 1,60p; sed -n 505,640p entries/gregory-2021/vrwm.py; curl -s -m 60 "https://api.osf.io/v2/nodes/s9xmu/files/osfstorage/" | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/gregory-2021/reproduce_gregory_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code' and i in (7,13,18,40,42,48,49,50,52,53,57,58,64,65,66,71,74,77,78,80,81,82,83,84):
        print('#####',i)
        for o in c['outputs']:
            print((''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])))[:5000])
E
```

```
##### 7
Settings in Analysis_MatlabScript_Fieldtrip.txt, with the number of times each line appears and its first line number:
   1 x  line 159  cfg.width = 3;
   1 x  line 161  cfg.pad = 'nextpow2';
   1 x  line 162  cfg.foi = 2:1:30;
   1 x  line 163  cfg.toi = -0.7:0.05:6.0;
   1 x  line 191  cfg.baseline = [-0.5 -0.1];
   1 x  line 192  cfg.baselinetype = 'db';
   2 x  line 264  cfg.latency = [2.5 3.5];
   6 x  line 266  cfg.frequency = [8 12];
  13 x  line 271  cfg.clusterthreshold = 'nonparametric_common';
  13 x  line 272  cfg.correctm = 'cluster';
  13 x  line 273  cfg.clusteralpha = 0.05;
  13 x  line 274  cfg.clusterstatistic = 'maxsum';
  13 x  line 275  cfg.minnbchan = 2;
  13 x  line 276  cfg.alpha = 0.025;
  13 x  line 277  cfg.numrandomization = 5000;
  13 x  line 279  cfg.neighbours = neighbours;
  13 x  line 280  cfg.statistic = 'ft_statfun_depsamplesT';
  13 x  line 288  cfg.alpha = 0.05;
[... 421 more lines not kept]
```

**Agent**

The OSF file list settles the main open point, so I'll walk it in full.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/walk.py <<'E'
import requests
def walk(url,depth=0):
    while url:
        r=requests.get(url,timeout=60); 
        if not r.ok: print('ERR',r.status_code,url); return
        j=r.json()
        for f in j['data']:
            a=f['attributes']
            print(a['materialized_path'],a['kind'],a['size'],a.get('guid'),a.get('date_modified'),f['id'],(a['extra'].get('hashes') or {}).get('sha256'))
            if a['kind']=='folder': walk(f['relationships']['files']['links']['related']['href'],depth+1)
        url=j['links'].get('next')
for n in ('s9xmu','h89tz','s4rm9'):
    for k in ('nodes','registrations'):
        r=requests.get(f'https://api.osf.io/v2/{k}/{n}/',timeout=60)
        if not r.ok: print(n,k,r.status_code); continue
        a=r.json()['data']['attributes']; print('=====',n,k,a['title'],a['description'],a['date_modified'])
        c=requests.get(f'https://api.osf.io/v2/{k}/{n}/children/',timeout=60).json(); print('children',[(x['id'],x['attributes']['title']) for x in c.get('data',[])])
        c=requests.get(f'https://api.osf.io/v2/{k}/{n}/linked_nodes/',timeout=60).json(); print('linked',[(x['id'],x['attributes']['title']) for x in c.get('data',[])])
        p=requests.get(f'https://api.osf.io/v2/{k}/{n}/files/',timeout=60).json(); print('providers',[x['attributes']['name'] for x in p['data']])
        w=requests.get(f'https://api.osf.io/v2/{k}/{n}/wikis/',timeout=60); print('wiki',w.text[:300])
        walk(f'https://api.osf.io/v2/{k}/{n}/files/osfstorage/')
E
python3 -I $TMPDIR/w/walk.py > $TMPDIR/w/osf.txt 2>&1; wc $TMPDIR/w/osf.txt; grep -v "/Experiment 1: Unity.*Assets" $TMPDIR/w/osf.txt | cut -c1-330 | head -150; grep -iE "erp|eeg|edan|adan" $TMPDIR/w/osf.txt | head -40
cd paper; python3 - <<'E'
import zipfile,re
z=zipfile.ZipFile('10.1093-scan-nsab123.supp-scan-21-182-File002.docx')
t=z.read('word/document.xml').decode(); t=re.sub(r'</w:p>','\n',t); t=re.sub(r'<[^>]+>','',t)
i=t.find('ERP'); print(t[max(0,i-500):i+7000])
print([ (m.start(),t[max(0,m.start()-200):m.start()+200]) for m in re.finditer('osf',t)])
E
```

```
4  18 160 /tmp/claude-1001/w/osf.txt
Traceback (most recent call last):
  File "/tmp/claude-1001/w/walk.py", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
uring the initial cue shift window (Theta effects only, panel A). Valid and invalid conditions are contrasted for each cue separately in the encoding window, theta band effects in gaze cues (B) and the stick cue (C), Alpha band effects in the gaze cue (D) and stick cue (C). Cluster significance levels from a two-tailed test are indicated as x p&lt;.05, ✱ p &lt; .01.
EEG artifacts

Figure 3. Figure shows example artifacts that were identified through the Independent component analysis (fastica)

ERP analysis
The pre-registration stated that we would look for known event-related brain potential (ERP) components, specifically, the early directing attention negativity (EDAN), a negative deflection over posterior scalp locations, elicited between 200 and 300 ms post-cue. This has been found previously for arrow cues but not gaze cues ADDIN CSL_CITATION {"citationItems":[{"id":"ITEM-1","itemData":{"DOI":"10.1016/j.brainres.2008.03.091","ISBN":"0006-8993 (Print)","ISSN":"00068993","PMID":"18485332","abstract":"Orienting of visual attention can be automatically triggered not only by illumination changes occurring in the visual periphery but also by centrally presented gaze and arrow cues. We investigated whether the automatic shifts of visuospatial attention triggered by centrally displayed gaze and arrow cues rely on the same neural systems. To this end we measured event-related potentials (ERPs) time-locked to the cue and target onsets while the participants (n = 17) performed a spatial cuing task. In the task, the participants detected and responded to laterally presented targets preceded by centrally presented, non-predictive, gaze or arrow cues. Manual reaction times and target-triggered ERP data showed that both gaze and arrow cues automatically oriented attention and facili
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; PY=$PWD/executed/gregory-2021/.venv/bin/python; $PY -I $TMPDIR/w/walk.py > $TMPDIR/w/osf.txt 2>&1; wc $TMPDIR/w/osf.txt; grep -v "Assets\|/Library/" $TMPDIR/w/osf.txt | cut -c1-330 | head -120; echo ----; grep -iE "erp|eeg|edan|adan" $TMPDIR/w/osf.txt | head -40
```

```
Wed Dec 30 09:08:41 UTC 2026
  127  1726 26020 /tmp/claude-1001/w/osf.txt
===== s9xmu nodes Memory enrichment by social context: a virtual reality EEG research project. Joint focus of attention between two individuals can influence the way that observers attend, encode and value items. Using a non-predictive gaze cuing task, where a disembodied face acted as gaze cue, we previously found that working 

This work is published in SCAN: https://academic.oup.com/scan/article/17/6/531/6437613 (open access) and the data is described in a data in brief article: https://www.sciencedirect.com/science/article/pii/S2352340922000397?via%3Dihub 2023-04-26T14:31:29.611239
children []
linked [('h89tz', 'Rating virtual humans')]
providers ['osfstorage']
wiki {"data":[{"id":"4b9ag","type":"wikis","attributes":{"name":"home","kind":"file","size":1908,"path":"/4b9ag","materialized_path":"/4b9ag","date_modified":"2023-04-26T14:30:10.579059","content_type":"text/markdown","current_user_can_comment":false,"extra":{"version":3}},"relationships":{"user":{"links
/Experiment 1: Unity project virtual cuing social and non social/ folder None None None 60c1e3f318f70b01f5a7928e None
/Experiment 1: Unity project virtual cuing social and non social/VR-Avatar-Unity project/ folder None None None 60c1e42bda0ff201e43914c2 None
/Experiment 1: Unity project virtual cuing social and non social/VR-Avatar-Unity project/TableStudyProgramme - VR - LSL -AvatarCondition.zip file 1811843014 fw8n6 2021-06-10T10:39:38.541871 60c1ebea18f70b01f8a7d356 63462991c847be3d573bcd23e95b8b4464c7ce8949bcb46ce9947be663b760ca
/Experiment 1: Unity project virtual cuing social and non social/VR-Stick-Unity project/ folder None None None 60c1eb0518f70b01f8a7cf6d None
/Experiment 1: Unity project virtual cuing social and non social/VR-Stick-Unity project/TableStudyProgramme - VR - LSL -StickCondition.zip file 1813979718 qztb5 2021-06-10T10:40:28.150140 60c1ec1c18f70b01f8a7d438 136a78b63da3458eb6d5713f4a53c9396989c3b59765ad81ff29
[... 113 more lines not kept]
```

**Agent**

The OSF project does have an "ADAN EDAN ERP Data" folder, and my walk listed nothing under it. I need to know if it's really empty.

**Agent calls Bash**

```bash
grep -n -A3 "ADAN EDAN" $TMPDIR/w/osf.txt | cut -c1-250; grep -n ERR $TMPDIR/w/osf.txt
B=https://api.osf.io/v2/nodes/s9xmu/files/osfstorage/60ca11c3f3ce9404f524ad76/
curl -s -m 60 "$B"; echo; curl -s -m 60 "$B?page[size]=100" | head -c 1500; echo; curl -s -m 60 https://api.osf.io/v2/files/60ca11c3f3ce9404f524ad76/ | head -c 1500; echo
curl -s -m 60 https://files.de-1.osf.io/v1/resources/s9xmu/providers/osfstorage/60ca11c3f3ce9404f524ad76/ | head -c 3000; echo
curl -s -m 60 "https://files.de-1.osf.io/v1/resources/s9xmu/providers/osfstorage/60c1e3f318f70b01f5a7928e/" | head -c 5000; echo
curl -sL -m 60 https://api.osf.io/v2/wikis/4b9ag/content/; echo; curl -sL -m 60 https://osf.io/download/zrfj8/
curl -s -m 60 "https://api.osf.io/v2/nodes/s9xmu/logs/?page[size]=100" | python3 -c "
import json,sys
for x in json.load(sys.stdin)['data']:
  a=x['attributes']; print(a['date'],a['action'],(a['params'].get('path') or a['params'].get('source') or ''))"
```

**Agent calls Bash**

```bash
grep -n -i "osf\|ERP data\|file list" transcripts/gregory-2021/{claims,claims-check,author,author-revise-1}.md | cut -c1-300 | head -60
```

Result: the fetched text is not kept.

```
transcripts/gregory-2021/claims.md:24:# When these criteria were written, the author had seen the data check only: the file list,
transcripts/gregory-2021/claims.md:140:curl -sL -m 60 "https://api.osf.io/v2/nodes/s9xmu/files/osfstorage/" | head -c 6000; echo; curl -sL -m 60 "https://api.osf.io/v2/registrations/s4rm9/" | head -c 15000; echo; curl -sL -m 60 "https://api.osf.io/v2/nodes/s4rm9/" | head -c 1500
transcripts/gregory-2021/claims.md:147:The full text, Methods and supplement are all there. Next I'm checking the supplement's cluster figures, and whether the paper's OSF project holds any analysis code or Experiment 2 data.
transcripts/gregory-2021/claims.md:162:walk("https://api.osf.io/v2/nodes/s9xmu/files/osfstorage/")
transcripts/gregory-2021/claims.md:163:r=g("https://api.osf.io/v2/nodes/s9xmu/");a=r['data']['attributes'];print(a['title'],a['description'])
transcripts/gregory-2021/claims.md:165:    print(k,[(n['id'],n['attributes']['title']) for n in g(f"https://api.osf.io/v2/nodes/s9xmu/{k}/")['data']])
transcripts/gregory-2021/claims.md:166:r=g("https://api.osf.io/v2/registrations/s4rm9/");m=r['data']['attributes']['registered_meta']
transcripts/gregory-2021/claims.md:215:cd $TMPDIR; curl -s "https://api.osf.io/v2/nodes/s9xmu/files/osfstorage/" >/dev/null; python - <<'E'
transcripts/gregory-2021/claims.md:229:walk("https://api.osf.io/v2/nodes/s9xmu/files/osfstorage/")
transcripts/gregory-2021/claims.md:359:# preregistration the paper links (https://osf.io/s4rm9) was read as well.
transcripts/gregory-2021/claims.md:365:# them (protocol, Reader, step 2). The OSF project https://osf.io/s9xmu holds the Unity and
transcripts/gregory-2021/claims.md:366:# PsychoPy experiments, example stimuli, ERP data and the Experiment 2 data; its file list
transcripts/gregory-2021/claims.md:376:# participants) and the avatar ratings (61 other participants) are separate data on OSF.
transcripts/gregory-2021/claims.md:728:  where: OSF https://osf.io/s9xmu/, folder "Experiment 2 
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/gregory-2021/verifier-1-report.md; python3 - <<'E'
import json
nb=json.load(open('entries/gregory-2021/reproduce_gregory_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    if 9<i<18 or 20<=i<51 and (c['cell_type']=='markdown' or i in(38,39,40,41,43,44,46,47)): print(f'##### {i} {c["cell_type"]} {c.get("id")} {c["metadata"].get("tags")}\n'+''.join(c['source']))
E
```

```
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
| supp-exp2-no-cue-type-or-interaction | reproduced | Cell 28: p = .111 and .108; means .5975 and 
[... 285 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,505p entries/gregory-2021/vrwm.py; cat executed/gregory-2021/.clean-run.json executed/gregory-2021/result.json; nproc; free -g | head -2; git status --short
```

```
N_PERM = 5000
KEEP_SINGLE_UV = 30.0                             # trials with a larger s.d. are also kept singly, for `adjust`

ANTERIOR = ("Fp1 Fpz Fp2 AF7 AF3 AF4 AF8 F7 F5 F3 F1 Fz F2 F4 F6 F8 FT7 FC5 FC3 FC1 FCz FC2 FC4 FC6 "
            "FT8").split()                        # Figure 3 legend
POSTERIOR = ("TP7 CP5 CP3 CP1 CP2 CP4 CP6 TP8 P7 P5 P3 P1 Pz P2 P4 P6 P8 PO7 PO5 PO3 POz PO4 PO6 PO8 "
             "O1 Oz O2").split()                  # Figure 3 legend
SOCIAL_CLUSTER = "CP1 P3 Pz POz P1 P2 PO3 Oz".split()             # Figure 4 legend
NONSOCIAL_CLUSTER = "Pz POz O1 O2 PO5 PO3 PO4 PO6 Oz".split()     # Figure 4 legend
SCRIPT_OCCIPITAL = ("P7 P5 P3 P1 Pz P2 P4 P6 P8 PO7 PO5 PO3 POz PO4 PO6 PO8 O1 Oz O2").split()  # script
ERP_SETS = {                                      # supplement, ERP analysis: left, right, window (s)
    "EDAN": (["P7", "PO7"], ["P8", "PO8"], (0.2, 0.3)),
    "ADAN": (["F5", "F7", "FC5", "FT7"], ["F6", "F8", "FC6", "FT8"], (0.3, 0.5))}


# ---------------------------------------------------------------- reading the snapshot

def list_files() -> dict[str, dict]:
    """Every file of the snapshot: name -> size, id (checksum) and pinned URL."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
[... 465 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22ds003702%22&format=json&resultType=lite" | head -c 3000; grep -n '"findings"\|"results"\|"proposed"' schemas/attempt.schema.json | head; python3 - <<'E'
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['verifications'],indent=0)[:5000])
E
grep -ln "^- date.*\|reviewed: Round 2" attempts/*.yaml | head -3; grep -h -A14 "reviewed: Round 2" attempts/*.yaml | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/dev.py <<'E'
import json,sys,time,pickle
sys.path.insert(0,'entries/gregory-2021')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('entries/gregory-2021/reproduce_gregory_2021.ipynb'))
src=lambda i:''.join(nb['cells'][i]['source'])
def main():
    g=globals(); t0=time.time()
    import io,contextlib
    for i in (1,10,18,40):
        exec(compile(src(i),f'c{i}','exec'),g); print('--',i,time.time()-t0,flush=True)
    exec(src(78).split('print("answers')[0],g)
    exec(open(sys.argv[1]).read(),g); print('total',time.time()-t0)
if __name__=='__main__': main()
E
cat > $TMPDIR/w/new.py <<'E'
t0=time.time()
ABSENT = [("shift alpha, pooled", "cue-shift-alpha-no-difference", 0, "alpha", "pooled", SHIFT), ("shift alpha, mean", "cue-shift-alpha-no-difference", 0, "alpha", "mean", SHIFT),
          ("eye alpha, pooled", "eye-contact-no-difference", 0, "alpha", "pooled", EYE), ("eye alpha, mean", "eye-contact-no-difference", 0, "alpha", "mean", EYE),
          ("eye theta, pooled", "eye-contact-no-difference", 1, "theta", "pooled", EYE), ("eye theta, mean", "eye-contact-no-difference", 1, "theta", "mean", EYE)]
def absences(group):
    get = lambda band, cue, v, span: vrwm.band_power(group, band, cue, v)[:, :, vrwm.window(*span)]
    out = {n: (c, k, get(b, "avatar", j, s), get(b, "stick", j, s)) for n, c, k, b, j, s in ABSENT}
    out["alpha interaction"] = ("encoding-alpha-no-interaction", 0, *[get("alpha", c, "valid", ENCODE) - get("alpha", c, "invalid", ENCODE) for c in ("avatar", "stick")])
    for k, (cue, name, band) in enumerate((c, n, b) for c, n in (("avatar", "social"), ("stick", "stick")) for b in ("alpha", "theta")):
        out[f"probe {band}, {name}"] = ("probe-no-validity-effect", k, get(band, cue, "valid", PROBE), get(band, cue, "invalid", PROBE))
    return out
P = lambda c, k, a, b: vrwm.smallest(vrwm.cluster_test(a, b, neighbours, seeds(c, k)[0]))
tab = pd.DataFrame({name: {n: P(*v) for n, v in absences(group).items()} for name, group in SETS.items()})
print(tab.round(4).to_string()); print(time.time()-t0,flush=True)
full = absences(people)
for n,(c,k,a,b) in full.items():
    keep=lambda i: np.arange(len(people))!=i
    s=pd.Series({p["sub"]:P(c,k,a[keep(i)],b[keep(i)]) for i,p in enumerate(people)}).sort_values()
    print(n, 'lowest', s.head(3).round(4).to_dict(), 'below .05:', int((s<.05).sum()),flush=True)
print(time.time()-t0)
# pre-shift
b0=(t>=2.3-1e-9)&(t<=2.5+1e-9)
for ver in ("unfiltered","band-passed"):
    x=np.stack([r[ver] for r in lateral]); x=x-x[...,b0].mean(-1,keepdims=True)
    tw=(x[:,0]-x[:,1])/2
    ed=np.arange(2.5,3.5,.1)
    m=np.stack([tw[...,(t>=a-1e-9)&(t<a+.1-1e-9)].mean(-1) for a in ed],-1)
    print(ver,'valid',m[:,0].mean(0).round(1),'invalid',m[:,1].mean(0).round(1))
    w0=(t>=2.8-1e-9)&(t<=3+1e-9); print(' 2.8-3.0 per sub',tw.mean(1)[:,w0].mean(1).round(1))
b1=(tc>=2.3-1e-9)&(tc<=2.5+1e-9)
def tow(p,v,lo,hi):
    m=[(p["erp"][:,d,v].sum((0,1))/p["erp_n"][:,d,v].sum()) for d in (0,1)]
    s=[q[L].mean(0)-q[Rr].mean(0) for q in m]; w1=(tc>=lo-1e-9)&(tc<=hi+1e-9)
    return (s[0][w1].mean()-s[0][b1].mean()-s[1][w1].mean()+s[1][b1].mean())/2
for lo in np.arange(2.5,3.5,.1):
    A=np.array([[tow(p,v,lo,lo+.1) for v in (0,1)] for p in people]); r=stats.ttest_rel(A[:,1],A[:,0]); print(round(lo,1),A.mean(0).round(2),'inv-val p',f'{r.pvalue:.2g}','toward vs 0',f'{stats.ttest_1samp(A.mean(1),0).pvalue:.2g}')
A=np.array([[tow(p,v,2.8,3.0) for v in (0,1)] for p in people]); r=stats.ttest_rel(A[:,1],A[:,0]); print('2.8-3.0',A.mean(0),r,stats.ttest_1samp(A.mean(1),0))
E
date -u; executed/gregory-2021/.venv/bin/python $TMPDIR/w/dev.py $TMPDIR/w/new.py 2>&1 | tail -90; date -u
curl -sL -m 60 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8800056/fullTextXML | sed 's/<[^>]*>/ /g' | grep -iE "ERP|EDAN|event-related|reject|excluded|missing|neighbo|artifact|artefact|OSF|filter" | cut -c1-1500 | head -30
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n -i -o ".\{200\}36 \?Hz.\{200\}" paper/*.txt; grep -n -i "two-pass\|bpfiltdir\|twopass" -r entries/gregory-2021 paper/*.txt | cut -c1-200
grep -n "One cluster\|0.089\|two-pass" attempts/gregory-2021-01.yaml entries/gregory-2021/README.md | cut -c1-200
cat > $TMPDIR/w/hist.py <<'E'
import sys; sys.path.insert(0,'entries/gregory-2021'); import vrwm,io,numpy as np,scipy.io as sio
from concurrent.futures import ThreadPoolExecutor
files=vrwm.list_files()
def one(s):
    m=sio.loadmat(io.BytesIO(vrwm.read_bytes(files[vrwm.PROCESSED.format(s)])),squeeze_me=True,struct_as_record=False,variable_names=['trialinfo','cfg','sampleinfo'])
    i=np.asarray(m['trialinfo'],float); g=vrwm._cleaning(m['cfg'])['rejected_by_eye']; _,k=vrwm.read_markers(files,s)
    return s,g,[(c,i[i[:,5]==c][:,8].min(),i[i[:,5]==c][:,8].max()) for c in (1,2)],{v:k['sample'][k.value==v].tolist()[:12] for v in('s3041','s3021')}
with ThreadPoolExecutor(3) as p:
    for r in p.map(one,['02','07','36']): print(*r,sep='\n  ')
E
executed/gregory-2021/.venv/bin/python $TMPDIR/w/hist.py
curl -sL -m 60 -o $TMPDIR/w/dib.xml -w "%{http_code} %{size_download}\n" https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8800056/fullTextXML; sed 's/<[^>]*>/ /g' $TMPDIR/w/dib.xml | grep -iE -o ".{0,200}(ERP |EDAN|reject|excluded|neighbour).{0,200}" | head -12
```

Result: the fetched text is not kept.

**Agent**

The ten rejected trials of sub-02 and sub-07 are exactly the ten practice trials, onset for onset, so the verifier's reading is confirmed. Now I'll write the notebook edits.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit.py <<'E'
import json
f='entries/gregory-2021/reproduce_gregory_2021.ipynb'
raw=open(f).read(); nb=json.loads(raw); C=nb['cells']
by={c['id']:c for c in C}
S=lambda i:''.join(by[i]['source'])
def put(i,s): by[i]['source']=s.splitlines(keepends=True)
def rep(i,a,b):
    s=S(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
def add(after,id_,kind,s,tags=None):
    c={'cell_type':kind,'id':id_,'metadata':{'tags':tags} if tags else {},'source':s.splitlines(keepends=True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    C.insert(C.index(by[after])+1,c); by[id_]=c
rep('r011',"The scripts test each contrast with `cfg.alpha = 0.025` and set no correction for two tails; 0.05 appears only in the calls that\nplot clusters.",
"The scripts test each contrast with `cfg.alpha = 0.025` and set no correction for two tails; `cfg.alpha = 0.05` appears only in the\ncalls that plot clusters, and the cluster-forming level, `cfg.clusteralpha`, is 0.05 in every test.")
rep('c010','''          f"stick {n.get('s3041', 0)}, avatar {n.get('s3021', 0)} (10 practice trials included)")''',
'''          f"stick {n.get('s3041', 0)}, avatar {n.get('s3021', 0)} (10 practice trials included)")
    practice = {k + 1 for v in ("s3041", "s3021") for k in marks["sample"][marks.value == v].iloc[:10]} | set(marks["sample"][marks.value == "s3041"].iloc[:10]) | set(marks["sample"][marks.value == "s3021"].iloc[:10])
    print(f"sub-{s}: of the trials rejected by eye, {sum(int(g) + 500 in practice for g in gone)} are practice trials (their cue onset is one of the first ten of a block)")''')
# simpler form of the practice set
rep('c010','''    practice = {k + 1 for v in ("s3041", "s3021") for k in marks["sample"][marks.value == v].iloc[:10]} | set(marks["sample"][marks.value == "s3041"].iloc[:10]) | set(marks["sample"][marks.value == "s3021"].iloc[:10])
''','''    practice = {int(k) for v in ("s3041", "s3021") for k in marks["sample"][marks.value == v].iloc[:10]}      # trials start 500 samples earlier
''')
add('c010','r014','markdown','''The 10 trials rejected by eye in sub-02 and in sub-07 are practice trials, so no main trial of theirs was rejected. Their raw recordings
hold 84 and 64 main trials of the short block, and all are kept. Only sub-36 lost main trials by eye.
''')
rep('c014',"files of the first eight participants with all trials. It is signed so that a shift toward the cued side is positive, before\nand after the Methods' 0.5 to 36 Hz two-pass filter.",
"files of the first eight participants with all trials. It is signed so that a shift toward the cued side is positive, before\nand after the Methods' 0.5 to 36 Hz filter. The scripts do not say in which direction the filter runs; two passes, forward and\nbackward, are FieldTrip's default and are used here.")
rep('c058','at 0.089 or more','at 0.0886 or more')
rep('c067' if False else 'r013','participants (0.003), or without trials over 30 uV (0.034).','participants (0.003), or without trials over 30 uV (0.034).\n\nThe next cell gives the other claims of absence the same reruns, and leaves out each participant in turn.')
add('r013','r015','code','''def absences(group):
    """The tests in which the paper finds no difference: claim, number of its generator, and the two conditions."""
    get = lambda band, cue, v, span: vrwm.band_power(group, band, cue, v)[:, :, vrwm.window(*span)]
    out = {}
    for name, claim, k, band, span in (("shift alpha", "cue-shift-alpha-no-difference", 0, "alpha", SHIFT), ("eye contact alpha", "eye-contact-no-difference", 0, "alpha", EYE),
                                       ("eye contact theta", "eye-contact-no-difference", 1, "theta", EYE)):
        for joining in ("pooled", "mean"):
            out[f"{name}, {joining}"] = (claim, k, get(band, "avatar", joining, span), get(band, "stick", joining, span))
    out["encoding alpha, interaction"] = ("encoding-alpha-no-interaction", 0, *[get("alpha", c, "valid", ENCODE) - get("alpha", c, "invalid", ENCODE) for c in ("avatar", "stick")])
    for k, (cue, name, band) in enumerate((c, n, b) for c, n in (("avatar", "social"), ("stick", "non-social")) for b in ("alpha", "theta")):
        out[f"probe {band}, {name}"] = ("probe-no-validity-effect", k, get(band, cue, "valid", PROBE), get(band, cue, "invalid", PROBE))
    return out

def absence_p(job):
    where, name, without = job
    claim, k, a, b = absent[where][name]
    keep = np.arange(len(a)) != without
    return vrwm.smallest(vrwm.cluster_test(a[keep], b[keep], neighbours, seeds(claim, k)[0]))

absent = {name: absences(group) for name, group in SETS.items()}
tests, whole = list(absent["as in the results above"]), "as in the results above"
jobs = [(s, n, -1) for n in tests for s in SETS] + [(whole, n, i) for n in tests for i in range(len(people))]
with ProcessPoolExecutor(4) as pool:
    values = dict(zip(jobs, pool.map(absence_p, jobs, chunksize=8)))
print("Smallest cluster P of either sign, first seed:")
print(pd.DataFrame({n: {s: values[s, n, -1] for s in SETS} for n in tests}).T.set_axis(["all", "recoded", "no 02", "no 02,07,36", "<100 uV", "<50 uV", "<30 uV", "no 20"], axis=1).round(4).to_string())
print("\\nWith one participant left out:")
for n in tests:
    one = pd.Series({p["sub"]: values[whole, n, i] for i, p in enumerate(people)}).sort_values()
    print(f"  {n:28s} P {one.iloc[0]:.4f} (without sub-{one.index[0]}), next {one.iloc[1]:.4f}; below 0.05 in {int((one < 0.05).sum())} of {len(one)}")
''',['finding-absences'])
add('r015','r016','markdown','''In all 47 participants none of these tests has P below 0.05, and that is the paper's test. Each of the four claims has a rerun that does.
Alpha in the cue shift differs between cues without sub-20 (P = 0.041 pooled, 0.038 for the mean). Alpha in the eye contact period
does without trials over 50 uV (0.043 and 0.044), without sub-11 (0.047 and 0.045), and for the mean without trials over 30 uV (0.047).
The alpha interaction at encoding is at P = 0.023 without the three cut-off participants. Theta at the probe, social cue, is at 0.037
without sub-02. All but the 0.023 would fail against 0.025, and with this many reruns some are expected to fall below 0.05 by chance. The
outcomes stand on the paper's test, but these data do not show that the conditions are alike.
''')
add('c071','r017','code','''def listing(node, path="", url=None):
    """Every folder and file of an OSF project: path, size (None for a folder)."""
    url, out = url or f"https://api.osf.io/v2/nodes/{node}/files/osfstorage/", []
    while url:
        reply = vrwm.requests.get(url, timeout=120)
        reply.raise_for_status()
        reply = reply.json()
        for f in reply["data"]:
            a = f["attributes"]
            out.append((a["materialized_path"], a["size"]))
            if a["kind"] == "folder":
                out += listing(node, url=f["relationships"]["files"]["links"]["related"]["href"])
        url = reply["links"].get("next")
    return out

osf = listing("s9xmu")
print(f"OSF project s9xmu, read {time.strftime('%Y-%m-%d', time.gmtime())}: {sum(s is not None for _, s in osf)} files. Folders and the number of files under each:")
for path, size in osf:
    if size is None:
        print(f"  {sum(p.startswith(path) and s is not None for p, s in osf):3d}  {path}")
print("Files, without the raw tables of Experiment 2 and the stimulus videos:")
for path, size in osf:
    if size is not None and "Raw data_" not in path and not path.endswith(".mp4"):
        print(f"  {size:>10d}  {path}")
''',['finding-erp-data'])
add('r017','r018','markdown','''The supplement says that the ERP data are on OSF. The project has a folder for them, "ADAN EDAN ERP Data", and it is empty. No other
file there is about ERPs, so the project cannot settle the time zero.

With time zero at 2.5 s the ADAN window is 2.8 to 3.0 s, before the cue moves at 3.0 s. The next cell looks at what the lateral frontal
signal holds there, with the baseline that variant uses (2.3 to 2.5 s).
''')
add('r018','r019','code','''before, base = (t >= 2.8 - 1e-9) & (t <= 3.0 + 1e-9), (t >= 2.3 - 1e-9) & (t <= 2.5 + 1e-9)
print("Ipsilateral minus contralateral at 2.8 to 3.0 s, baseline 2.3 to 2.5 s, before the cue shift. Raw recordings of eight participants (uV):")
for version in ("unfiltered", "band-passed"):
    x = np.stack([r[version] for r in lateral])
    toward = (x[:, 0] - x[:, 1]).mean(1) / 2                                   # mean of valid and invalid
    d = toward[:, before].mean(1) - toward[:, base].mean(1)
    print(f"  {version:12s} mean {d.mean():+.1f}; per participant", d.round(1).tolist())
e = vrwm.erp_means(people, "ADAN", "correct", 2.5)
d = (e["avatar", "ipsi"] + e["stick", "ipsi"] - e["avatar", "contra"] - e["stick", "contra"]) / 2
r = stats.ttest_1samp(d, 0)
print(f"The authors' cleaned epochs, 47 participants, correct trials: {d.mean():+.2f} uV, t({len(d) - 1}) = {r.statistic:.2f}, p = {r.pvalue:.1e} (printed: {-0.1532 - 0.6450:+.2f})")
''')
s=S('c072'); i=s.index('With time zero at 2.5 s the directions'); put('c072',s[:i]+'''With time zero at 2.5 s the ADAN directions are the printed ones: stick above gaze (F = 9.9 and 10.9, printed 10.8) and contralateral
above ipsilateral. The four means come close to the printed ones only for time zero near 2.4 to 2.5 s, and the largest posterior peak
falls near 1500 ms and the stick trough near 780 ms, where Supplementary Figure 5 has them, against 1000 and 280 ms with time zero at 3 s.
The supplement's ERP was probably cut with a time zero about 500 ms before the cue shift. The match is not exact. For the ADAN,
laterality has F = 25 and 34 against 63.7, and the interaction is significant (p = 0.036 and 0.031, printed 0.103). For the EDAN the cue type
effect shrinks (F = 6.2, p = 0.017 and F = 3.6, p = 0.065, printed 2.0), but the interaction of cue type and laterality becomes significant
(F = 6.4, p = 0.015 and F = 8.7, p = 0.005, printed F = 3.968, p = 0.052), so under this variant the EDAN claim would not be reproduced. No
ERP script or ERP data are deposited, so this is not settled. The variant was chosen after comparing with the paper's results, so it decides nothing.

The ADAN results should not be read as effects of attention under either time zero. With time zero at 3 s the window holds eye position
and the filter's leak of signal from after the items appear, shown in the data check. With time zero at 2.5 s the window ends as the
cue starts to move. In the raw recordings of eight participants the lateral signal there is small without a filter (+0.7 uV on average), and the
filter turns it to the contralateral side in all eight (-9.3 uV). A contralateral positivity in that window is what the filter makes of
the later shift. Leaving out noisy trials or cut-off participants, or correcting the seven codes, changes none of the four outcomes.
''')
rep('c073','It is complete enough to repeat nearly every test, with P values close to the printed ones. Problems found:',
'''It is complete enough to repeat nearly every test. The accuracy tests and the significant cluster tests give P values close to the printed
ones. The ERP tests do not (EDAN cue type p = 4e-10, printed 0.162), and the alpha interaction at encoding has P = 0.141, where the paper prints P > 0.20. Problems found:''')
rep('c073','two because the recording stops early and one because 53 trials in a row were rejected by eye,','two because the raw files hold no more trials of that block and one because 53 trials in a row were rejected by eye,')
rep('c073','| Encoding theta: interaction at','| Encoding theta: interaction at')
rep('c073','| Cue shift: theta lower for social; no alpha difference; eye contact period | Reproduced (3) |','| Cue shift: theta lower for social; no alpha difference; eye contact period | Reproduced (3); the two absences do not hold in every rerun |')
rep('c073','| Encoding alpha: social, non-social, no interaction | Reproduced (3) |','| Encoding alpha: social, non-social, no interaction | Reproduced (3); the absence does not hold in every rerun |')
rep('c073','| Probe: no validity effect | Reproduced |','| Probe: no validity effect | Reproduced; the absence does not hold in every rerun |')
for i,x in (('c047','\nLike the other claims of absence, these two do not hold in every rerun (see "Suspect trials and participants").\n'),
            ('c063','\nThe absence of an interaction does not hold in every rerun (see "Suspect trials and participants").\n'),
            ('c066','\nThis absence does not hold in every rerun (see "Suspect trials and participants").\n')):
    put(i,S(i).rstrip('\n')+x)
json.dump(nb,open(f,'w'),indent=1,ensure_ascii=raw.isascii()); open(f,'a').write('\n' if raw.endswith('\n') else '')
E
python3 $TMPDIR/w/edit.py && git diff --stat && rm -rf entries/gregory-2021/__pycache__ && (time python tools/entry.py all entries/gregory-2021) 2>&1 | tail -25; date -u
```

```
entries/gregory-2021/reproduce_gregory_2021.ipynb | 191 +++++++++++++++++++---
 1 file changed, 170 insertions(+), 21 deletions(-)
----- stdout -----
Ipsilateral minus contralateral at 2.8 to 3.0 s, baseline 2.3 to 2.5 s, before the cue shift. Raw recordings of eight participants (uV):
------------------

[31m---------------------------------------------------------------------------[39m
[31mIndexError[39m                                Traceback (most recent call last)
[36mCell[39m[36m [39m[32mIn[46][39m[32m, line 6[39m
[32m      2[39m print([33m"Ipsilateral minus contralateral at 2.8 to 3.0 s, baseline 2.3 to 2.5 s, before the cue shift. Raw recordings of eight participants (uV):"[39m)
[32m      3[39m [38;5;28;01mfor[39;00m version [38;5;28;01min[39;00m ([33m"unfiltered"[39m, [33m"band-passed"[39m):
[32m      4[39m     x = np.stack([r[version] [38;5;28;01mfor[39;00m r [38;5;28;01min[39;00m lateral])
[32m      5[39m     toward = (x[:, [32m0[39m] - x[:, [32m1[39m]).mean([32m1[39m) / [32m2[39m                                   [38;5;66;03m# mean of valid and invalid[39;00m
[32m----> [39m[32m6[39m     d = toward[:, before].mean([32m1[39m) - toward[:, base].mean([32m1[39m)
[32m      7[39m     print(f"  {version:12s} mean {d.mean():+.1f}; per participant", d.round([32m1[39m).tolist())
[32m      8[39m e = vrwm.erp_means(people, [33m"ADAN"[39m, [33m"correct"[39m, [32m2.5[39m)
[32m      9[39m d = (e[[33m"avatar"[39m, [33m"ipsi"[39m] + e[[33m"stick"[39m, [33m"ipsi"[39m] - e[[33m"avatar"[39m, [33m"contra"[39m] - e[[33m"stick"[39m, [33m"contra"[39m]) / [32m2[39m

[31mIndexError[39m: boolean index did not match indexed array along axis 1; size of axis is 1200 but size of corresponding boolean axis is 1701

[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
f='entries/gregory-2021/reproduce_gregory_2021.ipynb'
s=open(f).read(); a='before, base = (t >= 2.8 - 1e-9)'; assert s.count(a)==1
s=s.replace(a,'t = lateral[0][\\"t\\"]\\n",\n    "'+a); open(f,'w').write(s)
import json; print(''.join(next(c for c in json.loads(s)['cells'] if c['id']=='r019')['source'])[:300])
E
cat > $TMPDIR/w/mini.py <<'E'
import sys,json,re; sys.path.insert(0,'entries/gregory-2021')
import vrwm,numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy import stats
if __name__=='__main__':
    files=vrwm.list_files(); people=vrwm.load_eeg(files,['01','03'],2)
    with ProcessPoolExecutor(2) as q: lateral=list(q.map(vrwm.raw_lateral,[(files,p['sub'],p['info']) for p in people]))
    t=np.zeros(1701)
    exec(''.join(next(c for c in json.load(open('entries/gregory-2021/reproduce_gregory_2021.ipynb'))['cells'] if c['id']=='r019')['source']))
E
(time executed/gregory-2021/.venv/bin/python $TMPDIR/w/mini.py) 2>&1 | tail -12 &
python3 - <<'E'
import json,os
p='executed/gregory-2021/reproduce_gregory_2021.ipynb'; print(os.path.getmtime(p))
nb=json.load(open(p))
for i,c in enumerate(nb['cells']):
    if c.get('id') in('c010','r015','r017','c069','c070'):
        print('####',i,c['id']); print(''.join(''.join(o.get('text',[])) for o in c['outputs'])[:6000])
E
wait; rm -rf entries/gregory-2021/__pycache__
```

```
t = lateral[0]["t"]
before, base = (t >= 2.8 - 1e-9) & (t <= 3.0 + 1e-9), (t >= 2.3 - 1e-9) & (t <= 2.5 + 1e-9)
print("Ipsilateral minus contralateral at 2.8 to 3.0 s, baseline 2.3 to 2.5 s, before the cue shift. Raw recordings of eight participants (uV):")
for version in ("unfiltered", "band-passed
1798619450.7842736
#### 13 c010
sub-02: its file's history lists 10 trials rejected by eye, 0 of them after the last trial kept
sub-02: cleaned trials stick 84, avatar 112 of 112 each; cue onsets in the raw recording stick 94, avatar 122 (10 practice trials included)
sub-07: its file's history lists 10 trials rejected by eye, 0 of them after the last trial kept
sub-07: cleaned trials stick 112, avatar 64 of 112 each; cue onsets in the raw recording stick 122, avatar 74 (10 practice trials included)
sub-36: its file's history lists 53 trials rejected by eye, 53 of them after the last trial kept
sub-36: cleaned trials stick 59, avatar 112 of 112 each; cue onsets in the raw recording stick 122, avatar 121 (10 practice trials included)
The kept trials are the first ones of the block (code and answers agree): [{'sub': '02', 'cue': 'stick', 'n': 84, 'agree': 84}, {'sub': '07', 'cue': 'avatar', 'n': 64, 'agree': 64}, {'sub': '36', 'cue': 'stick', 'n': 59, 'agree': 59}]
Participants with all 224 trials after cleaning: 44 of 47
Largest s.d. over a cleaned trial (uV), top five: {'20': 322.0, '03': 127.0, '24': 87.0, '02': 77.0, '45': 75.0}
Participants whose history lists trials rejected by eye: ['02', '07', '36']
Kept trials with an s.d. over 100 uV: 20 in 2 participants; most in {'20': 19, '03': 1}
Kept trials with an s.d. over 50 uV: 63 in 11 participants; most in {'20': 42, '17': 4, '26': 4}
Kept trials with an s.d. over 30 uV: 123 in 19 participants; most in {'20': 60, '02': 18, '17': 7}

[... 55 more lines not kept]
```

**Agent**

The cell works, so I'll finish the README before the full run because the stamp covers the entry's files. The record can be written while the run goes.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/readme.py <<'E'
f='entries/gregory-2021/README.md'; s=open(f).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r("| Cue shift: lower theta for the social cue, no alpha difference; eye contact period (three claims) | Reproduced |","| Cue shift: lower theta for the social cue, no alpha difference; eye contact period (three claims) | Reproduced; the two absences do not hold in every rerun |")
r("no interaction (three claims) | Reproduced |\n| Probe: no effect of validity | Reproduced |","no interaction (three claims) | Reproduced; the absence does not hold in every rerun |\n| Probe: no effect of validity | Reproduced; the absence does not hold in every rerun |")
r("P = 0.006, so its absence in the 47 participants is weak evidence.\n","""P = 0.006, so its absence in the 47 participants is weak evidence. The other claims of absence (alpha in the cue shift, the eye contact
period, the alpha interaction, the probe) each have a rerun, without certain participants or noisy trials, in which P falls below 0.05.

""")
r("No ERP code is deposited, and the 2.5 s variant decides nothing.","""No ERP code is deposited, the folder for
the ERP data on OSF is empty, and the 2.5 s variant decides nothing. Under it the EDAN claim would not be reproduced, as cue type and laterality
interact. Its ADAN window ends as the cue starts to move, and the lateral difference there comes from the band-pass filter.""")
r("It takes about six minutes","It takes about seven minutes")
open(f,'w').write(s)
E
python3 $TMPDIR/w/readme.py
(time python tools/entry.py all entries/gregory-2021) > $TMPDIR/w/run.log 2>&1 &
PY=executed/gregory-2021/.venv/bin/python
python3 -c "import yaml;print(yaml.__version__)"; python3 - <<'E'
import yaml
f='attempts/gregory-2021-01.yaml'; s=open(f).read(); d=yaml.safe_load(s)
for w in (100,104,105,106,110):
    o=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)
    print(w,o==s,sum(a!=b for a,b in zip(o.split('\n'),s.split('\n'))))
E
wait; tail -8 $TMPDIR/w/run.log; date -u
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/gregory-2021/reproduce_gregory_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    if c.get('id') in('c010','r009','r015','r017','r019'):
        print('####',i,c['id']); print(''.join(''.join(o.get('text',[])) for o in c['outputs'])[:7000])
E
```

```
6.0.5
100 True 0
104 False 719
105 False 713
106 False 715
110 False 732
Installed kernelspec registry-gregory-2021 in executed/gregory-2021/.venv/share/jupyter/kernels/registry-gregory-2021
0 error(s)
pass  reproduce_gregory_2021.ipynb  (385 s)

real	6m44.969s
user	11m38.005s
sys	2m2.869s
Wed Dec 30 09:31:38 UTC 2026
```

```
#### 13 c010
sub-02: its file's history lists 10 trials rejected by eye, 0 of them after the last trial kept
sub-02: cleaned trials stick 84, avatar 112 of 112 each; cue onsets in the raw recording stick 94, avatar 122 (10 practice trials included)
sub-02: of the trials rejected by eye, 10 are practice trials (their cue onset is one of the first ten of a block)
sub-07: its file's history lists 10 trials rejected by eye, 0 of them after the last trial kept
sub-07: cleaned trials stick 112, avatar 64 of 112 each; cue onsets in the raw recording stick 122, avatar 74 (10 practice trials included)
sub-07: of the trials rejected by eye, 10 are practice trials (their cue onset is one of the first ten of a block)
sub-36: its file's history lists 53 trials rejected by eye, 53 of them after the last trial kept
sub-36: cleaned trials stick 59, avatar 112 of 112 each; cue onsets in the raw recording stick 122, avatar 121 (10 practice trials included)
sub-36: of the trials rejected by eye, 0 are practice trials (their cue onset is one of the first ten of a block)
The kept trials are the first ones of the block (code and answers agree): [{'sub': '02', 'cue': 'stick', 'n': 84, 'agree': 84}, {'sub': '07', 'cue': 'avatar', 'n': 64, 'agree': 64}, {'sub': '36', 'cue': 'stick', 'n': 59, 'agree': 59}]
Participants with all 224 trials after cleaning: 44 of 47
Largest s.d. over a cleaned trial (uV), top five: {'20': 322.0, '03': 127.0, '24': 87.0, '02': 77.0, '45': 75.0}
Participants whose history lists trials rejected by eye: ['02', '07', '36']
Kept trials with an s.d. over 100 uV: 20 in 2 participants; most in {'20': 19, '03': 1}
Kept trials with an s.d. over 50 uV: 63 in 11 participants; most in {'20': 42, '17': 4, '26': 4}
Kept trials with an s.d. over 30 uV: 123 in 19 participants; most in {'20': 60, '02': 18, '17': 7}

#### 79 r009
answers to the recoded trials correct: {'11': True, '20': True, '32': True, '33': True, '34': True, '45': True, '48': False}
[... 66 more lines not kept]
```

**Agent**

Everything ran, and one sentence is off: the unfiltered mean is +0.8 uV, not +0.7. I'll fix that, tighten two phrases to what the cells show, and write the record while the final run goes.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix.py <<'E'
import json
f='entries/gregory-2021/reproduce_gregory_2021.ipynb'; raw=open(f).read(); nb=json.loads(raw)
by={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    s=''.join(by[i]['source']); assert s.count(a)==1,(i,a); by[i]['source']=s.replace(a,b).splitlines(keepends=True)
rep('c072','is small without a filter (+0.7 uV on average), and the\nfilter turns it to the contralateral side in all eight (-9.3 uV). A contralateral positivity in that window is what the filter makes of\nthe later shift.','is small without a filter (+0.8 uV on average, -0.8 to +3.5),\nand the filter turns it to the contralateral side in all eight (-9.3 uV, -2.2 to -17.4). A contralateral positivity in that window can\ntherefore come from the filter spreading later signals back.')
rep('r018','No other\nfile there is about ERPs, so the project cannot settle the time zero.','No other\nfile name there mentions ERPs, so the project does not settle the time zero.')
open(f,'w').write(json.dumps(nb,indent=1,ensure_ascii=raw.isascii())+('\n' if raw.endswith('\n') else ''))
E
python3 $TMPDIR/w/fix.py; rm -rf entries/gregory-2021/__pycache__
(time python tools/entry.py all entries/gregory-2021) > $TMPDIR/w/run.log 2>&1 &
cat > $TMPDIR/w/rec.py <<'E'
import yaml
f='attempts/gregory-2021-01.yaml'; d=yaml.safe_load(open(f))
O={o['claim']:o for o in d['outcomes']}; F=d['findings']; V1={r['claim']:r for r in d['verifications'][0]['results']}
def r(obj,key,a,b):
    assert obj[key].count(a)==1,(a,obj[key].count(a)); obj[key]=obj[key].replace(a,b)
for c in ('fig4a-cue-shift-theta-lower-social','fig4b-encoding-theta-social-lower-valid','fig4b-encoding-theta-nonsocial-higher-valid','fig4c-encoding-alpha-social-lower-valid','fig4c-encoding-alpha-nonsocial-lower-valid'):
    r(O[c],'notes','One cluster,','One significant cluster,')
r(O['fig4a-cue-shift-theta-lower-social'],'notes','It passes both 0.05 and 0.025. Without a minimum of neighbours P is 0.032.',
  'With all trials and participants it passes both 0.05 and 0.025. It passes only 0.05 without a minimum of neighbours (0.032), without trials over 100 and 50 uV s.d. (0.036 and 0.031) and without sub-20 (0.029).')
r(O['encoding-theta-interaction-all-electrodes'],'notes','at 0.089 or more','at 0.0886 or more')
O['cue-shift-alpha-no-difference']['notes']+=' The absence does not hold in every rerun. Without sub-20 P is 0.041, or 0.038 with the mean of the averages; without any other single participant it is 0.057 or more, and in the other six reruns 0.071 or more.'
O['eye-contact-no-difference']['notes']+=' The absence for alpha does not hold in every rerun. P is 0.043 and 0.044 (pooled, mean) without trials over 50 uV s.d., 0.051 and 0.047 without trials over 30 uV, and 0.047 and 0.045 without sub-11; without any other single participant it is 0.055 or more. For theta P is 0.107 or more in every rerun.'
O['encoding-alpha-no-interaction']['notes']+=' The absence does not hold in every rerun. P is 0.023 without the three participants with cut-off blocks, 0.092 or more in the other reruns, and 0.060 or more with one participant left out.'
O['probe-no-validity-effect']['notes']+=' The absence does not hold in every rerun. For theta with the social cue P is 0.037 without sub-02, 0.058 or more in the other reruns, and 0.067 or more without any other single participant. For the other three tests it is 0.053 or more in every rerun.'
r(O['supp-edan-absent'],'notes','the cue type effect shrinks to F = 6.2 and 3.6 (printed 2.0).',
  'the cue type effect shrinks to F = 6.2 (p = 0.017) and 3.6 (p = 0.065; printed 2.0), but the interaction of cue type and laterality becomes significant (F = 6.43, p = 0.015 and F = 8.71, p = 0.005; printed F = 3.968, p = 0.052). Judged on that variant the claim would be not reproduced. The variant was chosen after comparison with the paper, so it does not decide the outcome.')
osf=' The folder for the ERP data on OSF (s9xmu) is empty, so the project does not settle the time zero.'
for c in ('supp-edan-absent','supp-adan-cue-type','supp-adan-laterality-reversed','supp-adan-no-interaction'):
    r(O[c],'notes',' Question for the paper\'s authors.',osf+' Question for the paper\'s authors.')
r(O['supp-adan-laterality-reversed'],'notes','as printed in direction (F = 63.7).',
  'as printed in direction (F = 63.7). That window, 2.8 to 3.0 s, comes before the cue moves. In the raw recordings of eight participants the ipsilateral minus contralateral signal there is +0.8 uV without a filter and -9.3 uV with the band-pass filter, negative in all eight, so the filter can produce this effect.')
r(O['supp-adan-laterality-reversed'],'notes','These electrodes also pick up eye position, and in this window the filter leak listed in the findings. ','')
# findings, order kept
r(F[0],'statement',"the scripts' two-pass 0.5 to 36 Hz filter creates","the scripts' 0.5 to 36 Hz filter, run forward and backward as is FieldTrip's default (the scripts state no direction), creates")
r(F[6],'statement',"The files' processing history lists trials rejected by eye only for those three, 10 each for sub-02 and sub-07 and the last 53 stick trials of sub-36.",
  "By the files' processing history only sub-36 lost main trials by eye, the last 53 stick trials. The 10 trials it lists for sub-02 and the 10 for sub-07 are practice trials, and all main trials in their raw recordings are kept.")
r(F[7],'statement','is not deposited, and the ERP data the supplement says are on OSF (s9xmu) are not in its file list.',
  'is not deposited. The supplement says the ERP data are on OSF (s9xmu); the project has a folder named "ADAN EDAN ERP Data", which was empty when read on 2026-12-30.')
r(F[7],'statement','For the authors, what event','The ADAN window then ends before the cue moves, and the lateral difference in it can come from the band-pass filter. For the authors, can the ERP data be added to that folder, and what event')
F[7]['notebook']='reproduce_gregory_2021.ipynb'; F[7]['output']='finding-erp-data'
F.append({'kind':'other','about':'paper','notebook':'reproduce_gregory_2021.ipynb','output':'finding-absences','statement':
 'Four other results the paper reports as no difference hold in all 47 participants (smallest P 0.073 to 0.114) and not in every rerun. The smallest cluster P is 0.038 for alpha in the cue shift without sub-20, 0.043 for alpha in the eye contact period without trials over 50 uV s.d., 0.023 for the alpha interaction at encoding without the three participants with cut-off blocks, and 0.037 for theta at the probe with the social cue without sub-02. With this many reruns some are expected below 0.05 by chance. The data do not show that the conditions are alike.'})
# round-1 reasons
r(V1['fig4b-encoding-theta-nonsocial-higher-valid'],'reason','the non-social effect gives P = .068. The deposited file',
  "the non-social effect gives P = .068. The notebook follows the script's minimum of 2, as the claims file directs. The deposited `neighbours.mat` gives PO5 and PO6 no neighbours, yet the paper's own cluster lists both. The deposited file")
P4="Problem 4: The supplement states a baseline before the cue shift, which is 3.0 s, so judging at 3.0 s is right. Supplementary Figure 5, which I viewed, has its peak near 1500 ms and its stick trough near 780 ms. That matches the notebook's 2.5 s curves and not its 3.0 s curves. The paper's ERP windows therefore very probably fell 500 ms too early, before the shift."
r(V1['supp-adan-cue-type'],'reason','Problem 4: The 2.5 s variant restores the direction of both ADAN main effects. It does not match fully.',P4+' The 2.5 s variant restores the direction of both ADAN main effects. It does not match fully: laterality F is 25 to 34 against 63.7, and the interaction is significant.')
for c in ('supp-edan-absent','supp-adan-laterality-reversed','supp-adan-no-interaction'): V1[c]['reason']+=' '+P4
# round 2
A='I agree with all 30 outcomes.'
B={}
loc=[c for c in O if c.startswith('fig2a')]; st=[c for c in O if c.startswith('fig2b')]
for c in loc: B[c]=(A+' Location accuracy (5), reproduced. Basis: Cell 24.','No change.')
for c in st: B[c]=(A+' Status accuracy (3), reproduced. Basis: Cell 27.','No change.')
for c in ('supp-location-rt-no-effects','supp-status-rt-no-effects'): B[c]=(A+' Cells 30 and 31: no effects, but the means are outside tolerance under reading (a), which decides. Round-1 point 3: Resolved. Cell 32 and both notes say it.','No change.')
for c in ('fig2c-exp2-better-valid','supp-exp2-no-cue-type-or-interaction'): B[c]=(A+' Experiment 2 (2), reproduced. Basis: Cell 34.','No change.')
B['table1-avatars-humanlike']=(A+' Basis: Cell 37.','No change.')
B['fig3-encoding-theta-up-alpha-down']=(A+' Cell 45: anterior theta is -0.03 and -0.06 dB.','No change.')
B['fig4a-cue-shift-theta-lower-social']=(A+' Cell 48: P = .0206 and .0222. On the note\'s "It passes both 0.05 and 0.025": This is true of the main test only. P is .036 and .031 without trials over 100 and 50 uV, and .029 without sub-20 (cell 78). These are not in the note. It is also .032 with no minimum of neighbours, which the note does give.','No change of outcome. The note now says which reruns pass only 0.05, with their P.')
ab='What remains, 3: The cue-shift alpha, eye contact, alpha interaction and probe tests were not rerun without sub-02 or the noisy trials. Their outcomes stand on the paper\'s test, but their robustness is unknown.'
ar='No change of outcome, as the claim is judged on the paper\'s test. The reruns were added (output finding-absences), with each participant left out in turn. '
B['cue-shift-alpha-no-difference']=(A+' Cells 52 and 53: smallest P .068 and .078. '+ab,ar+'P falls below 0.05 without sub-20 (0.041 and 0.038). The conclusion, the note and finding 16 say so.')
B['eye-contact-no-difference']=(A+' Cells 52 and 53: smallest P .068 and .078. '+ab,ar+'For alpha P falls below 0.05 without trials over 50 uV, without sub-11 and, for the mean of the averages, without trials over 30 uV (0.043 to 0.047). The conclusion, the note and finding 16 say so.')
B['fig4b-encoding-theta-social-lower-valid']=(A+' Cell 56: P = .0122. "One cluster" in several notes: this means one significant cluster. Cells 48, 56, 57, 69 and 70 print others.','No change of outcome. The notes of the five claims now say one significant cluster.')
as_="The assumption is reasonable as the paper's reading, because the paper calls P = .044 significant. Its cost is now stated: about a 10% test (cell 58)."
B['fig4b-encoding-theta-nonsocial-higher-valid']=(A+' Reproduced, assumed. Cell 57: P = .0432. '+as_+' On the round-1 reason in the record: One excerpt lost its premise. My reason was that `neighbours.mat` gives PO5 and PO6 no neighbours although the paper\'s cluster lists both. That sentence should be restored.','No change of outcome. The sentence is restored in the round-1 reason.')
B['encoding-theta-topography']=(A+' Reproduced, assumed. Basis: Cell 61. '+as_,'No change.')
B['encoding-theta-interaction-all-electrodes']=(A+' Cell 64: P = .1186. The criterion is the paper\'s test on all 47 participants. Cell 67 and the interaction note, "at 0.089 or more": The value is .0886 (cell 65).','No change of outcome. The conclusion and the note now give 0.0886.')
B['encoding-theta-interaction-occipital']=(A+' Cell 66: P = .030, .023 and .006. The occipital interaction passes .025 under readings (b) and (c).','No change.')
for c in ('fig4c-encoding-alpha-social-lower-valid','fig4c-encoding-alpha-nonsocial-lower-valid'): B[c]=(A+' Encoding alpha (3), reproduced. Basis: Cells 69 to 71.','No change of outcome. The note now says one significant cluster.')
B['encoding-alpha-no-interaction']=(A+' Encoding alpha (3), reproduced. Basis: Cells 69 to 71. The alpha interaction is also only .141 to .199 against the printed P > .20 (cell 71). '+ab,ar+'P is 0.023 without the three participants with cut-off blocks. The conclusion, the note and finding 16 say so. The summary no longer says that P values are close to the printed ones in nearly every test, and names this one.')
B['probe-no-validity-effect']=(A+' Cell 74: smallest P .114. '+ab,ar+'For theta with the social cue P is 0.037 without sub-02. The conclusion, the note and finding 16 say so.')
B['supp-edan-absent']=(A+' Cell 81: only cue type is significant. The note omits that the cue type by laterality interaction becomes significant there (F = 6.43, p = .015; F = 8.71, p = .005; cell 81). Under the criterion that would be "not reproduced". The note gives only the part of the variant that moves toward the paper. Cell 85 omits it too.','No change of outcome. The note, the conclusion and the README give the significant interaction at 2.5 s and say that the claim would not be reproduced under that variant. The OSF file list is printed (output finding-erp-data); the folder for the ERP data is empty.')
os_='ERP data on OSF: No notebook output settles this, and I did not check OSF. If the file exists, it could settle the time zero. The author should print the file list and correct whichever statement is wrong.'
B['supp-adan-cue-type']=(A+' Cell 82: both have the opposite sign. '+os_+' On the round-1 reasons in the record: The excerpt of problem 4 leaves out my main point, that the paper\'s ERP windows very probably fell 500 ms too early. It is attached to the cue type claim only.','No change of outcome. The file list is printed. The project has a folder "ADAN EDAN ERP Data" and it is empty, so finding 8 is corrected to say so. The claims file\'s opening comment, that the project holds ERP data, is true of the folder and not of any file; it is not a reading of the paper and is left as it is. The main point of problem 4 is restored in the round-1 reasons of all four ERP claims.')
B['supp-adan-laterality-reversed']=(A+' Cell 82: both have the opposite sign. Cell 85, "In either case the lateral frontal signal in this window also holds eye position and the filter\'s leak of signal from after the items appear": With time zero at 2.5 s the window is 2.8 to 3.0 s, which cell 18 uses as its baseline. Nothing is shown there, so "in either case" should go.','No change of outcome. The words are gone, and a new cell looks at 2.8 to 3.0 s with the baseline the variant uses. Before the cue moves the raw lateral signal of eight participants is +0.8 uV without the filter and -9.3 uV with it, so at 2.5 s the reversed laterality can come from the filter. The conclusion and the note say this.')
B['supp-adan-no-interaction']=(A+' Cell 82: p = .46 and .49.','No change.')
d['verifications'].append({'date':'2026-12-30','kind':'agent','by':d['verifications'][0]['by'],'reviewed':
 'Round 2. The full executed notebook with its conclusions and summary, the attempt record, the README, the helper module, the claims file and the paper. Its report is transcripts/gregory-2021/verifier-2-report.md. The verifier agreed with all 30 outcomes and with the assumption two of them rest on, and found no misreading of the paper in the claims file, so no question is asked of a reader and no outcome is proposed for change. No finding is rated critical and it would raise none to critical, so the round has no findings to record. It called major right for finding 1 and minor right for finding 2. Points on single claims are answered under each. The others are answered here. The summary\'s "complete enough to repeat nearly every test, with P values close to the printed ones" now excludes the ERP tests and the alpha interaction. Finding 7 now says that the 10 trials rejected by eye in sub-02 and in sub-07 are practice trials, which a new line of the data check shows onset by onset. The summary says that two raw files hold no more trials of a block, not that the recording stops early. The note on the scripts separates cfg.alpha from cfg.clusteralpha. Finding 1 says that two passes are FieldTrip\'s default and that the scripts state no direction. Not done, comparison with a run of FieldTrip, which needs MATLAB; the common threshold and the minimum of neighbours stay unchecked against it. Cell numbers in the reasons are those of the notebook reviewed in this round.',
 'results':[{'claim':c,'agrees':True,'outcome':o['outcome'],'reason':B[c][0],'response':B[c][1]} for c,o in O.items()]})
open(f,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
E
python3 $TMPDIR/w/rec.py && git diff attempts | grep "^[-+]" | grep -n "—\|rather" ; grep -n -i "rather\|—" entries/gregory-2021/README.md entries/gregory-2021/*.ipynb | head
wait; tail -6 $TMPDIR/w/run.log; date -u
```

```
0 error(s)
pass  reproduce_gregory_2021.ipynb  (389 s)

real	6m46.762s
user	11m54.430s
sys	1m59.687s
Wed Dec 30 09:39:16 UTC 2026
```

**Agent**

The final run passed. One slip in my new finding 16: the four smallest P values run to 0.141, not 0.114. I'll fix it, then run the checks and compare the final outputs with the round-2 notebook.

**Agent calls Bash**

```bash
sed -i 's/smallest P 0.073 to 0.114/smallest P 0.073 to 0.141/' attempts/gregory-2021-01.yaml; grep -c "0.073 to" attempts/gregory-2021-01.yaml
rm -rf entries/gregory-2021/__pycache__
python tools/entry.py check entries/gregory-2021; ls tools tests | head -60; grep -n "attempt" package.json .github/workflows/*.yml 2>/dev/null | grep "run:\|python" | head
python3 - <<'E'
import yaml,json,jsonschema,subprocess
d=yaml.safe_load(open('attempts/gregory-2021-01.yaml')); old=yaml.safe_load(subprocess.check_output(['git','show','HEAD:attempts/gregory-2021-01.yaml']))
try: jsonschema.validate(d,json.load(open('schemas/attempt.schema.json'))); print('schema ok')
except Exception as e: print(str(e)[:500])
print([ (a['claim'],a['outcome']) for a,b in zip(d['outcomes'],old['outcomes']) if a['outcome']!=b['outcome'] or a.get('measured')!=b.get('measured')], len(d['findings']), [len(v['results']) for v in d['verifications']])
for i in (0,6,7,15): print(i+1,d['findings'][i]['statement'])
nb=json.load(open('executed/gregory-2021/reproduce_gregory_2021.ipynb'))
tags={t for c in nb['cells'] for t in c['metadata'].get('tags',[])}
print('missing tags',[x['output'] for x in d['outcomes']+d['findings'] if x.get('output') and x['output'] not in tags])
for c in nb['cells']:
    if c.get('id') in('r019','r014','r016','r018','c072'): print(''.join(''.join(o.get('text',[])) for o in c.get('outputs',[])) or ''.join(c['source']))
E
git status --short | grep -v "^??"; git diff --stat
```

```
1
0 error(s)
tests:
conftest.py
test_build_site.py
test_build_targets.py
test_intake.py
test_notify.py
test_protocol_pin.py
test_publish_site.py
test_readme_row.py
test_replicates.py
test_reuse_targets.py
test_run_entry.py
test_run_requests.py
test_runner.py

tools:
__pycache__
agent_run.py
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/finding 16/finding 15/g' attempts/gregory-2021-01.yaml; grep -c "finding$" attempts/gregory-2021-01.yaml; grep -n -A1 "finding$" attempts/gregory-2021-01.yaml
python3 - <<'E'
import yaml,json,jsonschema
f='attempts/gregory-2021-01.yaml'; s=open(f).read().replace('and finding\n      16','and finding\n      15'); open(f,'w').write(s)
import re; print('16 left:',re.findall(r'finding\s+16',s), 'finding 15 refs:',len(re.findall(r'finding\s+15',s)))
d=yaml.safe_load(s); d['date']=str(d['date']); jsonschema.validate(d,json.load(open('schemas/attempt.schema.json'))); print('schema ok')
nb=json.load(open('executed/gregory-2021/reproduce_gregory_2021.ipynb'))
tags={t for c in nb['cells'] for t in c['metadata'].get('tags',[])}
print('missing tags',[x['output'] for x in d['outcomes']+d['findings'] if x.get('output') and x['output'] not in tags])
print('errors',sum(o['output_type']=='error' for c in nb['cells'] for o in c.get('outputs',[])))
for c in nb['cells']:
    if c.get('id') in('r019','r014','r016','r018','c072','c062'): print(''.join(''.join(o.get('text',[])) for o in c.get('outputs',[])) or ''.join(c['source']))
E
python tools/entry.py check entries/gregory-2021; git status --short | grep -v "^??"; git diff HEAD --stat -- claims questions; date -u
```

```
0
16 left: [] finding 15 refs: 4
schema ok
missing tags []
errors 0
The 10 trials rejected by eye in sub-02 and in sub-07 are practice trials, so no main trial of theirs was rejected. Their raw recordings
hold 84 and 64 main trials of the short block, and all are kept. Only sub-36 lost main trials by eye.

alpha, valid minus invalid: social minus non-social, 47 participants, 61 electrodes, 3.5 to 4.0 s
     - P = 0.1408, 6 electrodes, 3.50 to 3.55 s (2 times); mean over the cluster social -0.62 dB, non-social +0.29 dB
     - P = 0.1872, 6 electrodes, 3.50 to 3.50 s (1 times); mean over the cluster social -0.57 dB, non-social +0.33 dB
     smallest P under five seeds: negative 0.1406 to 0.1994, positive 1.0000 to 1.0000
     variant, no minimum of neighbours: negative 0.1972, positive 0.6325
     variant, parametric threshold: negative 0.1626, positive 1.0000
     variant, PO5 and PO6 given neighbours: negative 0.1098, positive 1.0000
       electrodes of its first cluster: P7 P3 O1 P5 PO5 PO3 PO7
Printed: P > 0.20

In all 47 participants none of these tests has P below 0.05, and that is the paper's test. Each of the four claims has a rerun that does.
Alpha in the cue shift differs between cues without sub-20 (P = 0.041 pooled, 0.038 for the mean). Alpha in the eye contact period
[... 42 more lines not kept]
```

**Agent**

## Round 2 revision of `gregory-2021-01`

**Outcomes:** none changed and none is proposed for change. The verifier agreed with all 30: 24 reproduced, 4 partially reproduced, 2 not reproduced. The entry re-ran without error in 389 s, its checks pass, and the conclusions match the new outputs. Round 2 is recorded for every claim. No finding is rated critical, so the round has none to record.

### Added
- **ERP data on OSF:** the file list is now printed. The project has a folder named "ADAN EDAN ERP Data", but it is empty, so it cannot settle the ERP time zero. Finding 8 now says so and asks the authors for the data.
- **Reruns of the other "no difference" claims:** these are cue-shift alpha, eye contact, the alpha interaction and the probe. All hold in the 47 participants, but each has at least one rerun with P below 0.05. The lowest is 0.023, for the alpha interaction without the three participants with cut-off blocks. This is new finding 15.
- **Signal before the cue moves:** with time zero at 2.5 s, the ADAN window falls before the cue shift. In eight raw recordings the lateral signal there is +0.8 uV unfiltered and -9.3 uV after the band-pass filter. The paper's reversed ADAN could therefore come from the filter, if that was its time zero.

### Corrected
- **EDAN:** the note, conclusion and README now give the significant interaction at 2.5 s. Under that variant the claim would not be reproduced.
- **Cue-shift theta:** the note now lists the reruns that pass 0.05 but not 0.025.
- **Finding 7:** the 10 trials rejected by eye in sub-02 and in sub-07 are practice trials, so only sub-36 lost main trials that way.
- **Finding 1:** it now says that running the filter in both directions is FieldTrip's default, not something the scripts state.
- **Wording:** the overstated summary sentences and the smaller slips are fixed.
- **Round-1 reasons:** the two passages the verifier said were cut short are restored.

### Not done
- **Comparison with FieldTrip:** it needs MATLAB, so the common threshold and the minimum of neighbours remain unchecked against it.
- **Claims file:** its opening comment says the OSF project holds ERP data, which is true of the folder but not of any file. I left it, because it is not a misreading of the paper, and for the same reason I asked no reader question.

## End of run

30 turns, 32 minutes, $2.61 at API prices, result: success.
