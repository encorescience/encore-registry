# connolly-2024 · author-revise-1 · run 52214043690

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/connolly-2024/verifier-1-report.md; ls -la entries/connolly-2024 entries/connolly-2024/* transcripts/connolly-2024 paper; wc docs/protocol.md; ls questions attempts 2>/dev/null | head -50
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ca8e5c0-0377-4891-b7ec-1ff97c46f626/tool-results/bbsxywqmt.txt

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
Mon Dec 28 03:34:10 UTC 2026
**A. Outcomes**

The claims file has 20 claims. Only epc-sessions-blocks gets any computation, and for one animal. I judge all 20 blocked. I queried the DANDI API: version 0.240701.1903 has 117 NWB files, all `sub-Dory`, and no other file type. The draft has 302 files: Dory 117, EPCNHP1 107, EPCNHP2 78.

| Claim | Outcome | Reason |
|---|---|---|
| epc-sessions-blocks | blocked (data_missing) | Only one of two EPC animals is published, so 16 sessions, 2 animals and 48 blocks cannot be checked. For the female, cell 14 finds 26 blocks on 8 days, 23 with a pulse interval of a paper setting (7 Hz Full 6, 7 Hz Ring 4, 31 Hz 13). This does not contradict the paper. Full and Ring meet the minimum of 3; Wide and Dual Ring are not separated. |
| gin-sessions-blocks | blocked (data_missing) | No file comes from the GIN cohort (two males, 500 Hz). Cells 3 and 7 show one female at 2000 Hz. |
| suppfig1-ring-admes-artifact-fluctuation | blocked (data_missing) | The criterion needs GIN sessions, and none exist in the version or the draft. |
| table1-gin-seizure-metrics | blocked (data_missing) | No GIN recordings and no seizure marks (cells 7, 8). |
| fig3d-gin-ring-time-stim-above-post | blocked (data_missing) | As for Table 1. |
| fig3d-gin-ring-frequency-stim-above-post | blocked (data_missing) | As for Table 1. |
| fig3d-gin-ring-frequency-post-below-pre | blocked (data_missing) | As for Table 1. |
| fig3d-gin-no-pre-stim-difference | blocked (data_missing) | As for Table 1. |
| tables2-gin-other-phase-effects-absent | blocked (data_missing) | As for Table 1. |
| tables4-gin-settings-do-not-differ | blocked (data_missing) | As for Table 1. |
| table2-epc-seizure-metrics | blocked (data_missing) | Cell 8 lists every dataset kind, and none holds seizure times. The claims file requires the authors' marks because the paper gives no detection rule. One of two animals is also missing. |
| fig4d-epc-full-frequency-stim-above-pre | blocked (data_missing) 
[... 140 more lines not kept]
```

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

**Agent calls Bash**

```bash
cat attempts/connolly-2024-01.yaml; ls questions claims targets 2>/dev/null | grep -i conn; cat entries/connolly-2024/{README.md,entry.yaml,requirements.in,stimblocks.py}
```

```
schema_version: 3
id: connolly-2024-01
datasets:
- archive: dandi
  id: '001054'
  version: 0.240701.1903
  doi: 10.48324/dandi.001054/0.240701.1903
  relation: primary
paper: doi:10.1016/j.heliyon.2024.e34257
date: '2026-12-28'
entry: connolly-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 510 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/connolly-2024/reproduce_connolly_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'=== {i} {c["cell_type"]} {c.get("id")} out={len(c.get("outputs",[]))}'); print(''.join(c['source']))
E
```

```
=== 0 markdown cell-00 out=0
# Stimulation blocks of Connolly et al. (2024) in dandiset 001054

**Paper.** Connolly MJ, Piallat B, Sendi M, Mahmoudi B, Higgins MK, Gutekunst CA, Devergnas A, Gross RE
(2024). Effects of acute hippocampal stimulation in the nonhuman primate penicillin model of temporal
lobe seizures. *Heliyon*. [doi:10.1016/j.heliyon.2024.e34257](https://doi.org/10.1016/j.heliyon.2024.e34257).
The claims were written from the version of record (Europe PMC, PMC11296028) and its supplement.

**Dataset.** [DANDI:001054](https://dandiarchive.org/dandiset/001054/0.240701.1903), version
0.240701.1903. The paper's data statement cites this version, and it is the only published one. The
draft has more files, which are not published. They are read here only to say what a later version may
fix, and for one variant marked as such. No outcome rests on them.

**What this notebook can test.** The files hold raw field potentials of one of the paper's four animals.
They hold no seizure marks, and the claims file says that a test of the seizure findings needs the
authors' marks, as the paper gives no detection rule. What the traces do show is the stimulation
artifact, so the blocks of stimulation can be found and counted for that animal.

No random numbers are drawn in this notebook.

[... 290 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat claims/connolly-2024.yaml; cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls executed/connolly-2024 2>&1; cat transcripts/connolly-2024/author-report.md; which python uv; python tools/entry.py --help | tail -20; grep -ln "agrees:" attempts/*.yaml | head -3; grep -n "verifications" -r schemas docs/*.md | head; cat questions/connolly-2024.yaml; which pandoc; nproc; free -g|head -2
```

```
reproduce_connolly_2024.ipynb
result.json
I finished steps 1 to 6 for connolly-2024: the entry is written, locked, checked (0 errors) and run, and the handover package is built. All 20 claims are blocked as `data_missing`, because the version the paper cites holds raw traces from only one of the paper's four animals.

## 1. Outcomes

| Claims | Outcome |
|---|---|
| `epc-sessions-blocks` | blocked, `data_missing` (partial count below) |
| `gin-sessions-blocks`, `suppfig1-ring-admes-artifact-fluctuation` | blocked: no GIN recordings |
| `table1-gin-seizure-metrics`, four `fig3d-gin-*`, `tables2-gin-other-phase-effects-absent`, `tables4-gin-settings-do-not-differ` | blocked: no GIN recordings, no seizure marks |
| `table2-epc-seizure-metrics`, two `fig4d-epc-*`, `tables2-epc-other-phase-effects-absent`, `tables4-epc-settings-do-not-differ` | blocked: no seizure marks, one of two animals |
| `post-stimulation-decrease-both-cohorts`, `no-therapeutic-effect` | blocked: rest on the claims above |
| `pcn-volume`, `seizure-behaviour`, `fig3c-fig4c-electrode-placement` | blocked: no volumes, behaviour or histology |

**Partial count for `epc-sessions-blocks`:**
- I found the stimulation blocks from their artifacts. The one animal, taken to be EPC 2, has 26 blocks on 8 of 18 recording days.
- 23 blocks have a pulse interval of one of the paper's settings: 6 Full ADMES, 4 Ring ADMES and 13 at 31 Hz.
- Each setting has at least 3 blocks if the groups among the 31 Hz blocks are Wide Ring and Dual Ring.
- Adding the other EPC animal from the unpublished draft gives 57 blocks on 18 days, or 45 with the paper's intervals. The paper reports 48 blocks in 16 sessions. This variant decides nothing.
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,75p claims/connolly-2024.yaml; grep -n "id: " claims/connolly-2024.yaml; python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/connolly-2024.yaml'))
for c in d['claims']:
    if c['id'] in('epc-sessions-blocks','pcn-volume','gin-sessions-blocks'): print(yaml.dump(c,width=160))
E
```

```
# Claims for Connolly, Piallat, Sendi, Mahmoudi, Higgins, Gutekunst, Devergnas & Gross (2024),
# "Effects of acute hippocampal stimulation in the nonhuman primate penicillin model of temporal
# lobe seizures", Heliyon, doi:10.1016/j.heliyon.2024.e34257, tested on DANDI:001054.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record as flattened from Europe PMC JATS (PMC11296028), in full, and
# the supplement mmc1.docx: Supplementary Figure 1 and Tables S1 to S5. The docx is the authors'
# manuscript with tracked changes; it was read with insertions kept and deletions left out, and its
# Methods and Results match the article. Figures 3 and 4 were read from the images in the docx.
# Each is there twice: the image under a tracked deletion has other significance marks and was
# not used. No PDF was supplied. Of the dataset, only the archive's title and description were read.
#
# Code. The paper links none. It says only that all analyses were run in SPSS v.27. Where the
# Methods name a procedure and no option, SPSS 27's documented default is the first reading
# (IBM, GENLIN, MODEL and REPEATED subcommands: normal distribution, identity link, independent
# working correlation, robust covariance). That the authors kept the defaults is not stated.
#
# Data the paper used. Four adult rhesus macaques.
#   GIN cohort: 2 males (GIN-1, GIN-2), 3 hemispheres (GIN1-R, GIN1-L, GIN2-R); two 4-contact ring
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/connolly-2024/reproduce_connolly_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code':
        print(f'=== {i} {c["metadata"].get("tags")}')
        for o in c['outputs']: print(''.join(o.get('text',o.get('data',{}).get('text/plain','')))[:7000])
        for o in c['outputs']:
            if 'image/png' in o.get('data',{}):
                import base64,os; open(os.environ['TMPDIR']+'/f.png','wb').write(base64.b64decode(o['data']['image/png']))
E
cat executed/connolly-2024/result.json; echo $TMPDIR
```

```
=== 1 None
version 0.240701.1903: 117 files, 29.0 GB
draft (modified 2024-07-10T12:37:57.479827Z): 302 files, 185 of them not in the published version
read the metadata of all in 29 s

=== 3 ['sanity']
Subjects: {('Dory', 'F', 'P7Y'): 117}
Sampling rates (Hz): [2000.0] ; units: ['volts']
Microvolts per count, over all channels: [0.25, 152.593]
Channel sets: Counter({'chan1 chan3 chan4 chan5 chan7 chan9 chan33 chan34 chan35 chan36 chan37 chan38 chan39 chan40 chan41 chan42 chan43 chan44 chan45 chan46 chan47 chan48 chan49 chan50 chan51 chan52 chan53 chan54 chan55 chan56 ainp1 ainp2 ainp3 ainp4 ainp5': 117})
Files whose recording is split into several series: [['2021-01-04-002', 471], ['2021-03-15-003', 2], ['2021-04-12-004', 2]]

Files and minutes per recording day:
            files  minutes  first
day                              
2020-08-31      7    305.0  14:57
2020-09-14      5    260.0  14:03
2020-09-28      7    280.0  14:46
2020-10-12      6    224.0  14:21
2020-10-26      5    124.0  15:22
[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "stimulation paradigm|5-s|5 s|kHz|7 ms|programs|dual ring|wide ring|31 ?Hz|penicillin.*day|session|artifact" paper/*.txt | cut -c1-1500; sed -n 380,520p schemas/attempt.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import zipfile,re,xml.etree.ElementTree as E
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
r=E.fromstring(zipfile.ZipFile('paper/10.1016-j.heliyon.2024.e34257.supp-mmc1.docx').read('word/document.xml'))
for t in r.iter(W+'tbl'):
    print('--- table')
    for row in t.iter(W+'tr'): print(' | '.join(''.join(x.text or '' for x in c.iter(W+'t')) for c in row.iter(W+'tc')))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
for a in ['alasfour-2024-01','aimon-2019-01']:
    d=yaml.safe_load(open(f'attempts/{a}.yaml')); v=d['verifications'][0]
    v={k:(x[:3] if isinstance(x,list) else x) for k,x in v.items()}
    print(yaml.dump(v,width=150,sort_keys=False))
E
```

```
date: '2026-12-08'
kind: agent
by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
reviewed: 'The first executed notebook with the conclusion cells and the summary removed, the helper module ajile.py and the claims file, with the paper''s
  full text (PMC11169785). The verifier queried the archive''s asset metadata and tested the helpers on synthetic inputs (bh_fdr against statsmodels, finite_chance,
  lda2 against scikit-learn, folds_and_buffers, _runs, artifact_drop, a sine through the envelope, roi_assignment). It had no attempt record and took the
  claims from the claims file. Its remaining points: day 3 of participant 04 decodes below chance (the notebook now gives per-day accuracy for every participant
  and the main pipeline without that day, which changes none of the Figure 2 and 5 claims under the main reading (corrected in round 2; the round-1 check
  covered only those 12 claims); no shifted offset was tried, since the offset that ends the ECoG at 24 h is the one that aligns sub-01 ses-7 and any other
  would need the file streamed again); signal-level features were not re-derived (not changed); the effect of the channel set is now shown for every claim.'
results:
- claim: roi-projection-link
  agrees: true
  outcome: partially_reproduced
  reason: 'Row counts match for 4 of 5 participants (01: 98 rows, 94 electrodes). ROI agreement is 0.51 to 0.64, which meets "at least half" but not 90%
    (cell 14). The log-weight vs distance correlation is 0.955. Participant 01''s 4 extra rows are all zero (I checked), which supports matching rows by
    index.'
  response: 'No change of outcome; the notes add that participant 01''s extra rows are all zero. Problem 4: roi_assignment reading (a) now requires a nonzero
    weight to one of the eight ROIs, as O5 (a) says, and gives no ROI otherwise (tested on a synthetic input); no electrode changes here.'
- claim: cohort-selection
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; mkdir -p $TMPDIR/w; cd $TMPDIR/w; uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python -r ~/work/encore-registry/encore-registry/entries/connolly-2024/requirements.lock.txt 2>&1 | tail -3
cat > probe.py <<'E'
import sys,time; sys.path.insert(0,'entries/connolly-2024')
import stimblocks as sb, numpy as np
a=sb.list_assets(); x=next(q for q in a if '2020-10-30-004' in q['path'])
t=time.time(); f=sb.open_file(x); d=f['acquisition/ElectricalSeries/data']
print(x['size']/1e6,d.shape,d.chunks,d.compression,d.id.get_num_chunks(),time.time()-t)
t=time.time(); s=[d.id.get_chunk_info(i).size for i in range(d.id.get_num_chunks())]; print(s[:8],time.time()-t)
t=time.time(); r=sb.reduce_file(x); print('reduce',time.time()-t,len(r['pulses']))
E
v/bin/python probe.py
```

```
Mon Dec 28 03:34:45 UTC 2026
154.018738 (2696700, 35) (142857, 35) gzip 19 0.6665141582489014
[7454862, 8254882, 8401056, 8292264, 8229521, 8188322, 8264686, 8254261] 7.891654968261719e-05
reduce 4.0943615436553955 27750
Shell cwd was reset to
```

**Agent**

The environment works and streaming is fast. I'll cache the reduced traces for development, covering the published files and the draft male.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cache.py <<'E'
import sys,time,pickle; sys.path.insert(0,'entries/connolly-2024')
import stimblocks as sb
if __name__=='__main__':
    a=sb.list_assets(); d=[x for x in sb.list_assets('draft') if 'EPCNHP1' in x['path']]
    t=time.time(); r=sb.parallel(sb.reduce_file,a); print(time.time()-t,flush=True)
    r1=sb.parallel(sb.reduce_file,d); print(time.time()-t)
    pickle.dump((r,r1),open('recs.pkl','wb'))
E
v/bin/python cache.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f.png"
}
```

```
121.02287721633911
168.25729632377625
Mon Dec 28 03:37:48 UTC 2026
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > scan.py <<'E'
import pickle,numpy as np
from concurrent.futures import ProcessPoolExecutor
P=np.arange(4,20.01,0.1)
def scan(level,window=300,step=60):
    out=[]
    if len(level)<window: return np.zeros((0,3))
    t,y=level[:,0],np.log(level[:,1]+1)
    for a in np.arange(0,t[-1]-window+2,step):
        m=(t>=a)&(t<a+window)
        if m.sum()<.8*window: continue
        u=t[m]-a; z=y[m]-np.polyval(np.polyfit(u,y[m],3),u)
        s=2*abs((z*np.exp(-2j*np.pi*u/P[:,None])).mean(1))**2/(z.var()+1e-9)
        out.append((a,P[s.argmax()],s.max()))
    return np.array(out).reshape(-1,3)
def trains(p,gap=1.5):
    if len(p)<100: return None
    q=[x for x in np.split(p,np.flatnonzero(np.diff(p)>gap)+1) if len(x)>10]
    if len(q)<2: return len(q),(q[0][0]/60,q[0][-1]/60) if q else None
    L=[x[-1]-x[0] for x in q]; S=np.diff([x[0] for x in q])
    return len(q),round(np.median(L),2),round(np.median(S),2),np.percentile(S,[10,90]).round(2).tolist(),round(q[0][0]/60,1),round(q[-1][-1]/60,1),round(np.median([len(x)/max(x[-1]-x[0],.1) for x in q]),1)
def one(r):
    s=scan(r['level']); hi=s[s[:,2]>.3] if len(s) else s
    return r['session'],round(r['minutes'],1),len(r['pulses']),(s[s[:,2].argmax()].round(2).tolist() if len(s) else None),len(hi),(np.median(hi[:,1]).round(2) if len(hi) else None),trains(r['pulses'])
if __name__=='__main__':
    r,r1=pickle.load(open('recs.pkl','rb'))
    with ProcessPoolExecutor(2) as p:
        for name,x in(('DORY',r),('MALE',r1)):
            print(name)
            for o in p.map(one,x):
                if o[2]>1000 or (o[3] and o[3][2]>.25): print(*o)
E
cat > pat.py <<'E'
import sys; sys.path.insert(0,'entries/connolly-2024')
import stimblocks as sb,numpy as np
from concurrent.futures import ProcessPoolExecutor
W=[('2020-09-28-005',300),('2020-11-09-004',300),('2020-11-23-004',300),('2020-12-21-005',300),('2020-12-21-007',300),('2021-02-17-004',300),('2021-02-17-007',300),('2021-03-01-003',300),('2021-03-01-004',300),('2021-03-01-005',300),('2021-03-01-006',420),('2020-10-30-004',300),('2021-02-03-008',900),('2021-02-03-010',400)]
A={sb.session_of(a['path']):a for a in sb.list_assets()}
def go(w):
    s,t=w; f=sb.open_file(A[s]); d=f['acquisition/ElectricalSeries/data']; ch=[c.decode() for c in f['general/extracellular_ephys/electrodes/channel_name'][:]]
    x=d[t*2000:(t+60)*2000].astype(np.int32); st=np.abs(np.diff(x,axis=0)); c=[ch.index(k) for k in sb.CONTACTS]
    m=np.minimum(np.median(st[:,c],1),8000); n=8000
    o=np.convolve(m,np.ones(n),'valid')[::200].argmax()*200
    z=m[o:o+n]-m[o:o+n].mean(); ac=np.correlate(z,z,'full')[n-1:]/z.dot(z)
    pk=[(k/2,round(ac[k],2)) for k in range(4,800) if ac[k]>.3 and ac[k]>=ac[k-1] and ac[k]>=ac[k+1]]
    big=[k for k in range(4,800) if ac[k]>=ac[k-1] and ac[k]>=ac[k+1]]; big=sorted(big,key=lambda k:-ac[k])[:5]
    prof=np.median(st[o:o+124*64].reshape(124,64,-1).max(1),0).astype(int)
    q=np.convolve(m,np.ones(2000),'valid')[::200].argmin()*200
    quiet=st[q:q+2000].max(0)
    return s,t,'peaks',pk[:14],'best',[(k/2,round(ac[k],2)) for k in big],'\n contact step',dict(zip([ch[i][4:] for i in c],prof[c].tolist())),'\n median quiet',np.median(quiet[c]),'\n ainp on/off std,range',[(k,round(float(x[o:o+n,i].std()),1),round(float(x[q:q+2000,i].std()),1),int(np.ptp(x[o:o+n,i]))) for i,k in enumerate(ch) if not k in sb.CONTACTS]
if __name__=='__main__':
    with ProcessPoolExecutor(2) as p:
        for o in p.map(go,W): print(*o)
E
(OMP_NUM_THREADS=1 v/bin/python scan.py > scan.txt 2>&1) & (OMP_NUM_THREADS=1 v/bin/python pat.py > pat.txt 2>&1) & wait; cat scan.txt; echo; cat pat.txt; date -u
```

```
<persisted-output>
Output too large (30.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/4ca8e5c0-0377-4891-b7ec-1ff97c46f626/tool-results/bhzhqx1kb.txt

Preview (first 2KB):
DORY
2020-08-31-001 10.3 1095 [180.0, 19.0, 0.03] 0 None (13, np.float64(2.11), np.float64(18.25), [6.9, 59.58], np.float64(2.3), np.float64(10.3), np.float64(18.6))
2020-08-31-004 60.4 1357 [120.0, 5.5, 0.06] 0 None (2, np.float64(21.21), np.float64(110.93), [110.93, 110.93], np.float64(44.3), np.float64(46.3), np.float64(24.8))
2020-09-14-001 15.1 7177 [0.0, 17.3, 0.07] 0 None (8, np.float64(13.68), np.float64(20.24), [13.64, 209.25], np.float64(0.1), np.float64(10.0), np.float64(3.2))
2020-09-28-001 12.2 1073 [120.0, 17.5, 0.08] 0 None (5, np.float64(5.24), np.float64(52.17), [11.8, 225.64], np.float64(0.0), np.float64(6.7), np.float64(35.7))
2020-09-28-004 53.8 54162 [720.0, 10.5, 0.88] 22 10.5 (121, np.float64(4.98), np.float64(10.52), [10.52, 10.53], np.float64(3.5), np.float64(25.8), np.float64(90.7))
2020-09-28-005 43.9 54588 [180.0, 10.5, 0.88] 20 10.5 (120, np.float64(4.98), np.float64(10.53), [10.52, 10.53], np.float64(0.6), np.float64(21.5), np.float64(91.3))
2020-09-28-006 45.1 54792 [660.0, 10.5, 0.86] 20 10.5 (120, np.float64(4.98), np.float64(10.54), [10.53, 10.54], np.float64(0.6), np.float64(21.6), np.float64(91.6))
2020-09-28-007 44.6 55091 [960.0, 10.5, 0.86] 20 10.5 (120, np.float64(4.98), np.float64(10.55), [10.52, 10.55], np.float64(0.5), np.float64(21.5), np.float64(91.7))
2020-10-26-001 35.0 4646 [1680.0, 20.0, 0.77] 6 20.0 (29, np.float64(2.25), np.float64(14.9), [4.64, 20.19], np.float64(27.4), np.float64(33.4), np.float64(62.7))
2020-10-30-004 22.5 27750 [1020.0, 19.6, 0.1] 0 None (63, np.float64(5.25), np.float64(21.44), [7.6, 23.0], np.float64(0.8), np.float64(21.6), np.float64(80.3))
2020-11-09-004 42.0 39985 [360.0, 10.5, 0.88] 20 10.5 (120, np.float64(5.01), np.float64(10.52), [10.51, 10.52], np.float64(
[... 4 more lines not kept]
```

**Agent**

The scan shows two things the first run missed. File 2020-10-30-004 has 63 trains over about 21 min, starting roughly every 21 s, and 2020-10-26-001 has trains every 20 s. I'll read the rest.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed 's/np.float64(\([^)]*\))/\1/g' scan.txt | tail -n +14 | cut -c1-190
```

```
2020-11-09-006 41.9 38037 [60.0, 10.5, 0.87] 20 10.5 (120, 5.01, 10.54, [10.52, 10.54], 0.9, 21.9, 62.8)
2020-11-23-003 43.1 39355 [780.0, 10.5, 0.87] 22 10.5 (120, 5.0, 10.52, [10.52, 10.52], 2.4, 23.4, 63.0)
2020-11-23-004 43.2 39427 [300.0, 10.5, 0.87] 20 10.5 (120, 5.0, 10.52, [10.51, 10.53], 0.6, 21.5, 63.0)
2020-11-23-005 46.1 39015 [780.0, 10.5, 0.86] 20 10.5 (120, 5.0, 10.52, [10.52, 10.54], 0.3, 21.2, 63.0)
2020-11-23-006 41.3 39553 [60.0, 10.5, 0.86] 19 10.5 (119, 5.0, 10.52, [10.52, 10.55], 0.1, 20.9, 63.4)
2020-12-21-004 42.1 50929 [900.0, 10.5, 0.88] 20 10.5 (120, 4.97, 10.52, [10.52, 10.52], 0.7, 21.7, 85.2)
2020-12-21-005 44.6 42364 [60.0, 10.5, 0.88] 21 10.5 (120, 4.95, 10.53, [10.53, 10.53], 1.0, 21.9, 63.7)
2020-12-21-006 42.9 37725 [60.0, 10.5, 0.88] 20 10.5 (120, 5.0, 10.54, [10.53, 10.54], 0.6, 21.6, 62.8)
2020-12-21-007 44.2 16920 [60.0, 10.5, 0.87] 20 10.5 (120, 5.01, 10.55, [10.54, 10.55], 0.5, 21.5, 28.1)
2021-01-04-004 45.2 43870 [1140.0, 10.5, 0.86] 22 10.5 (120, 5.43, 10.55, [10.52, 10.55], 3.5, 24.5, 70.0)
2021-01-04-006 52.4 50576 [900.0, 10.5, 0.86] 20 10.5 (120, 4.97, 10.55, [10.52, 10.55], 0.5, 21.5, 84.7)
2021-01-04-008 43.3 39364 [360.0, 10.5, 0.87] 20 10.5 (120, 5.01, 10.55, [10.52, 10.55], 0.3, 21.3, 63.1)
2021-01-20-004 42.2 16868 [420.0, 10.5, 0.91] 20 10.5 (120, 5.01, 10.52, [10.52, 10.52], 0.5, 21.4, 28.1)
2021-01-20-006 45.5 38813 [360.0, 10.5, 0.89] 22 10.5 (122, 5.01, 10.52, [10.52, 10.53], 2.6, 44.5, 62.9)
2021-01-20-007 44.4 40356 [720.0, 10.5, 0.88] 21 10.5 (120, 4.95, 10.54, [10.52, 10.54], 1.3, 22.3, 65.5)
2021-02-03-001 16.9 14652 [660.0, 18.4, 0.11] 0 None (23, 3.51, 33.52, [9.44, 87.01], 0.4, 16.1, 19.5)
2021-02-03-008 51.5 109618 [2700.0, 13.6, 0.07] 0 None (1, (8.006033333333333, 36.13314166666667))
2021-02-03-010 43.3 17861 [1320.0, 16.3, 0.06] 0 None (1, (0.6036833333333332, 11.254083333333334))
2021-02-03-013 45.6 105301 [720.0, 20.0, 0.07] 0 None (1, (0.1856, 25.652191666666667))
2021-02-17-004 50.6 16946 [96
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed 's/np.float64(\([^)]*\))/\1/g' pat.txt | cut -c1-900
```

```
2020-09-28-005 300 peaks [(12.0, 0.89), (23.5, 0.84), (35.5, 0.91), (47.5, 0.9), (59.5, 0.84), (71.0, 0.88), (83.0, 0.94), (95.0, 0.86), (106.5, 0.83), (118.5, 0.89), (130.5, 0.88), (142.5, 0.84), (154.0, 0.86), (166.0, 0.88)] best [(83.0, 0.94), (284.5, 0.91), (35.5, 0.91), (47.5, 0.9), (201.5, 0.9)] 
 contact step {'33': 35640, '34': 40043, '35': 30389, '36': 40402, '37': 44243, '38': 39220, '39': 44633, '40': 40610, '41': 28281, '42': 26662, '43': 29778, '44': 30991, '45': 30701, '46': 17976, '47': 30303, '48': 31530, '49': 30118, '50': 31088, '51': 29869, '52': 35699, '53': 23633, '54': 30696, '55': 35719, '56': 25823} 
 median quiet 85.0 
 ainp on/off std,range [('chan1', 3644.6, 242.7, 15601), ('chan3', 9148.9, 527.2, 53342), ('chan4', 1774.8, 192.9, 11307), ('chan5', 2974.1, 160.6, 18224), ('chan7', 5022.7, 75.0, 24733), ('chan9', 3778.3, 98.5, 14314), ('ainp1', 18.3, 2.2, 954), ('ainp2', 3789.1, 14.3, 38882), ('ainp3', 3.8, 3.8, 27), ('ainp4', 2302.0, 22.6, 43133), ('ainp5', 19.8, 19.9, 148)]
2020-11-09-004 300 peaks [(16.0, 0.77), (32.0, 0.95), (48.0, 0.76), (64.0, 0.9), (80.0, 0.74), (96.0, 0.84), (112.0, 0.71), (127.5, 0.83), (143.5, 0.72), (159.5, 0.87), (175.5, 0.74), (191.5, 0.91), (207.5, 0.73), (223.5, 0.94)] best [(32.0, 0.95), (223.5, 0.94), (191.5, 0.91), (255.5, 0.91), (64.0, 0.9)] 
 contact step {'33': 29299, '34': 16654, '35': 27577, '36': 35224, '37': 33443, '38': 33710, '39': 34320, '40': 30700, '41': 32241, '42': 35027, '43': 29523, '44': 28933, '45': 39928, '46': 31171, '47': 31657, '48': 31437, '49': 33375, '50': 29962, '51': 28522, '52': 34511, '53': 32172, '54': 39005, '55': 35121, '56': 32223} 
 median quiet 186.0 
 ainp on/off std,range [('chan1', 4219.4, 306.5, 26809), ('chan3', 7915.7, 569.9, 65535), ('chan4', 1369.3, 175.8, 8565), ('chan5', 3212.4, 92.5, 27504), ('chan7', 8716.3, 132.6, 42853), ('chan9', 769.9, 141.6, 5050), ('ainp1', 15.6, 2.1, 790), ('ainp2', 4102.8, 15.4, 41082), ('ainp3', 3.9, 3.9, 26), ('ainp4', 1041.3, 21.8, 1
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > snip.py <<'E'
import sys,pickle; sys.path.insert(0,'entries/connolly-2024')
import stimblocks as sb,numpy as np
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor
def go(b):
    f=sb.open_file(b); ch=[c.decode() for c in f['general/extracellular_ephys/electrodes/channel_name'][:]]
    s=max(f['acquisition'],key=lambda k:f['acquisition'][k]['data'].shape[0]); i=int(b['middle_s']*2000)
    return b,ch,f['acquisition'][s]['data'][i:i+24000]
if __name__=='__main__':
    r,r1=pickle.load(open('recs.pkl','rb'))
    R=[x for x in r+r1 if len(x['pulses'])>5000]
    with ProcessPoolExecutor(3) as p:
        B=[b for x in p.map(sb.find_blocks,R) for b in x]
    A={sb.session_of(x['path']):x for x in r}
    for s,t in(('2020-10-30-004',300),('2021-03-01-006',420),('2021-02-03-008',900),('2021-02-03-010',400),('2021-02-03-013',400),('2020-10-26-001',1800)):
        B.append(dict(session=s,middle_s=t,url=A[s]['url'],path=A[s]['path'],extra=1))
    with ProcessPoolExecutor(6) as p: o=list(p.map(go,B))
    pickle.dump(o,open('snip.pkl','wb')); print(len(o))
E
cat > rate.py <<'E'
import pickle,numpy as np
o=pickle.load(open('snip.pkl','rb')); CON=[f'chan{i}' for i in range(33,57)]
for b,ch,x in o:
    x=x.astype(np.int32); c=[ch.index(k) for k in CON if k in ch]
    st=np.abs(np.diff(x,axis=0)); m=np.minimum(np.median(st[:,c],1),8000); n=8000
    a=np.convolve(m,np.ones(n),'valid')[::200].argmax()*200
    y=m[a:a+n]-m[a:a+n].mean(); F=np.abs(np.fft.rfft(y*np.hanning(n),2**17))**2; fr=np.fft.rfftfreq(2**17,1/2000)
    g=np.arange(15,200,.02); hs=sum(np.interp(g*h,fr,F)*(g*h<1000) for h in range(1,5)); 
    # rate: the highest fundamental whose harmonics hold near the maximal share
    top=[(round(float(g[i]),2),round(float(hs[i]/hs.max()),2)) for i in range(1,len(g)-1) if hs[i]>hs[i-1] and hs[i]>=hs[i+1] and hs[i]>.3*hs.max()]
    f=top[-1][0]
    # per pulse amplitudes by contact
    k=int((n/2000)*f)-1; ph=max(np.arange(0,1,.05),key=lambda q:np.interp((np.arange(k)+q)/f*2000,np.arange(n),m[a:a+n]).sum())
    seg=x[a:a+n]; V=[]
    for j in range(k):
        i=int(round((j+ph)/f*2000)); w=seg[max(i-3,0):i+4,:][:,c]; V.append(np.r_[w.max(0)-w[0],w.min(0)-w[0]])
    V=np.array(V,float); V-=V.mean(0); V/=V.std(0)+1e-9
    cc=[round(float((V[:-N]*V[N:]).mean()),2) for N in range(1,25)]
    an={h:int(np.ptp(x[a:a+n,ch.index(h)])) for h in ch if h.startswith('ainp')}
    print(b['session'],top[-4:],cc,an)
E
v/bin/python snip.py && OMP_NUM_THREADS=2 v/bin/python rate.py; date -u
```

```
63
2020-09-28-004 [(28.12, 0.4), (42.18, 0.69), (84.36, 1.0), (168.7, 0.45)] [-0.44, 0.42, -0.44, 0.34, -0.43, 0.42, -0.44, 0.42, -0.43, 0.36, -0.44, 0.4, -0.44, 0.55, -0.44, 0.36, -0.43, 0.34, -0.44, 0.45, -0.44, 0.49, -0.44, 0.49] {'ainp1': 953, 'ainp2': 38027, 'ainp3': 27, 'ainp4': 43641, 'ainp5': 141}
2020-09-28-005 [(28.12, 0.4), (42.18, 0.68), (84.34, 1.0), (168.7, 0.44)] [-0.43, 0.43, -0.44, 0.34, -0.43, 0.42, -0.43, 0.42, -0.43, 0.35, -0.44, 0.39, -0.43, 0.56, -0.43, 0.36, -0.43, 0.33, -0.43, 0.46, -0.43, 0.49, -0.43, 0.47] {'ainp1': 954, 'ainp2': 47524, 'ainp3': 29, 'ainp4': 43215, 'ainp5': 151}
2020-09-28-006 [(28.12, 0.39), (42.16, 0.69), (84.34, 1.0), (168.66, 0.44)] [-0.36, 0.45, -0.36, 0.37, -0.36, 0.44, -0.36, 0.45, -0.36, 0.38, -0.37, 0.39, -0.37, 0.56, -0.37, 0.39, -0.37, 0.34, -0.37, 0.45, -0.37, 0.51, -0.37, 0.5] {'ainp1': 907, 'ainp2': 56763, 'ainp3': 27, 'ainp4': 43151, 'ainp5': 157}
2020-09-28-007 [(28.12, 0.4), (42.18, 0.67), (84.34, 1.0), (168.68, 0.44)] [-0.44, 0.43, -0.44, 0.37, -0.44, 0.43, -0.44, 0.41, -0.44, 0.38, -0.44, 0.38, -0.44, 0.56, -0.44, 0.36, -0.44, 0.35, -0.44, 0.46, -0.44, 0.47, -0.44, 0.49] {'ainp1': 961, 'ainp2': 38637, 'ainp3': 32, 'ainp4': 43038, 'ainp5': 197}
2020-11-09-004 [(20.88, 0.46), (31.32, 0.72), (62.64, 1.0), (125.28, 0.42)] [-0.68, 0.58, -0.69, 0.87, -0.68, 0.6, -0.69, 0.7, -0.68, 0.64, -0.69, 0.59, -0.68, 0.66, -0.68, 0.59, -0.69, 0.64, -0.68, 0.69, -0.69, 0.6, -0.68, 0.86] {'ainp1': 950, 'ainp2': 39658, 'ainp3': 28, 'ainp4': 17988, 'ainp5': 81}
2020-11-09-005 [(20.88, 0.47), (31.32, 0.73), (62.64, 1.0), (125.28, 0.41)] [-0.67, 0.58, -0.68, 0.87, -0.67, 0.59, -0.68, 0.7, -0.67, 0.62, -0.68, 0.59, -0.68, 0.64, -0.68, 0.58, -0.68, 0.63, -0.68, 0.69, -0.68, 0.59, -0.67, 0.86] {'ainp1': 971, 'ainp2': 45445, 'ainp3': 29, 'ainp4': 18401, 'ainp5': 80}
2020-11-09-006 [(20.88, 0.47), (31.32, 0.72), (62.64, 1.0), (125.28, 0.41)] [-0.69, 0.6, -0.69, 0.88, -0.69, 0.61, -0.69, 0.71, -0.69, 0.63, -0.69, 0.6, -0.69, 0.65, -0
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; H=entries/connolly-2024
cat > c1.py <<'E'
import pickle,numpy as np
r,_=pickle.load(open('recs.pkl','rb')); R={x['session']:x for x in r}
for s in ('2020-10-30-004','2020-10-26-001','2021-03-01-006','2021-02-03-001','2021-04-12-004'):
    p=R[s]['pulses']; q=[x for x in np.split(p,np.flatnonzero(np.diff(p)>1.5)+1) if len(x)>10]
    print(s,[(round(float(x[0]),1),round(float(x[-1]-x[0]),1),len(x)) for x in q][:70])
E
cat > c2.py <<'E'
import pickle,numpy as np
from scipy.cluster.hierarchy import fcluster,linkage
from scipy.spatial.distance import squareform
o=pickle.load(open('snip.pkl','rb')); CON=[f'chan{i}' for i in range(33,57)]; P=[];S=[]
for b,ch,x in o:
    if b['session'] not in {'2020-11-09-004','2020-11-09-005','2020-11-09-006','2020-11-23-003','2020-11-23-004','2020-11-23-005','2020-11-23-006','2020-12-21-005','2020-12-21-006','2021-01-04-004','2021-01-04-008','2021-01-20-006','2021-01-20-007'}: continue
    x=x.astype(np.int32); st=np.abs(np.diff(x,axis=0))[:,[ch.index(k) for k in CON]]; n=8000; m=np.minimum(np.median(st,1),8000)
    a=np.convolve(m,np.ones(n),'valid')[::200].argmax()*200; p=np.median(st[a:a+124*64].reshape(124,64,-1).max(1),0); P.append(p);S.append(b['session'])
    i=ch.index('ainp4'); j=ch.index('ainp2'); z=x[a:a+n]; k=np.flatnonzero(np.abs(z[:,j])>3000)
    print(S[-1],(p/1000).round().astype(int).tolist(),'ainp2 q',np.percentile(z[:,j],[.5,5,95,99.5]).round().tolist(),'ainp4 q',np.percentile(z[:,i],[.1,.5,5,95,99.5,99.9]).round().tolist())
C=np.corrcoef(P); D=1-C; T=linkage(squareform(D,checks=False),'average'); print('merge heights',T[:,2].round(2))
for k in range(2,8):
    g=fcluster(T,k,'maxclust'); s=[]
    for i in range(13):
        same=(g==g[i]); same[i]=0
        if not same.any(): s.append(0);continue
        a=D[i][same].mean(); bb=min(D[i][g==h].mean() for h in set(g)-{g[i]}); s.append((bb-a)/max(a,bb))
    print(k,round(float(np.mean(s)),3),g.tolist())
E
cat > c3.py <<'E'
import numpy as np
def rate(m,n=8000):
    y=m-m.mean(); F=np.abs(np.fft.rfft(y*np.hanning(n),2**17))**2; fr=np.fft.rfftfreq(2**17,1/2000); g=np.arange(15,200,.02)
    hs=sum(np.interp(g*h,fr,F) for h in range(1,5)); return g[hs.argmax()]
rng=np.random.default_rng(0)
for f,N in ((84,12),(28,4),(62,2),(144,6),(62.64,2),(90,12)):
    for amp in ('equal','0.5-1','0.2-1'):
        A=np.ones(N) if amp=='equal' else np.linspace(float(amp[:3]),1,N); out=[]
        for clip in (8000,1e9):
            m=np.zeros(8000)
            for k in range(int(4*f)-1):
                i=int(round(k/f*2000)); m[i:i+5]+=30000*A[k%N]*np.array([1,.8,.5,.2,.1])[:len(m[i:i+5])]
            m+=rng.random(8000)*100; out.append(round(float(rate(np.minimum(m,clip))),2))
        print(f,N,amp,'clipped, raw:',out)
E
cat > c4.py <<'E'
import numpy as np
# Table 2 pooled mean, Table S5 EPC1, EPC2 : share w of EPC1 with pooled = w e1+(1-w) e2 ; rounding +-0.005
T={'Full':[(.17,.18,.16),(.20,.21,.19),(6.07,6.79,5.49),(7.33,8.16,6.50),(6.30,8.02,4.58),(36.86,39.49,34.76),(36.06,38.10,34.01),(28.58,36.51,20.65)],
'Ring':[(6.33,4.67,8.0),(6.70,3.15,10.25),(5.52,4.61,6.42),(41.24,36.71,45.78),(35.78,30.86,40.71),(39.88,39.54,40.23)],
'Wide':[(6.89,9.15,5.53),(7.69,8.17,7.40),(8.74,12.92,6.23),(39.57,54.39,30.68),(50.17,73.73,36.03),(59.33,98.77,35.66)],
'Dual':[(8.17,5.78,12.94),(7.07,5.45,10.86),(11.54,10.87,13.11),(39.33,41.82,34.35),(36.69,38.34,32.85),(73.20,88.75,36.92)]}
for k,v in T.items():
    print(k,[round((p-b)/(a-b),3) for p,a,b in v if a!=b],[(n1,n-n1) for n in range(6,30) for n1 in range(3,n-2) if all(abs((n1*a+(n-n1)*b)/n-p)<=.0101 for p,a,b in v)][:12])
E
cat > c5.py <<'E'
import sys,time,hashlib; sys.path.insert(0,'H')
import stimblocks as sb
def sizes(a):
    with sb.open_file(a) as f:
        return [(s,)+tuple((c.chunk_offset,c.size) for c in (f['acquisition'][s]['data'].id.get_chunk_info(i) for i in range(f['acquisition'][s]['data'].id.get_num_chunks()))) for s in sb.series_names(f)]
def full(a):
    h=hashlib.md5()
    with sb.open_file(a) as f:
        for s in sb.series_names(f):
            d=f['acquisition'][s]['data'].id
            for i in range(d.get_num_chunks()): h.update(d.read_direct_chunk(d.get_chunk_info(i).chunk_offset)[1])
    return h.hexdigest()
if __name__=='__main__':
    A={sb.session_of(a['path']):a for a in sb.list_assets()}; B=[a for a in sb.list_assets('draft') if 'EPCNHP2' in a['path']]
    one=[A[sb.session_of(b['path'])] for b in B]; print(len(B),sum(b['size'] for b in B)/1e9,'GB')
    t=time.time(); x=sb.parallel(sizes,B); y=sb.parallel(sizes,one); print('all chunk sizes equal',sum(p==q for p,q in zip(x,y)),sum(len(s)-1 for p in x for s in p),time.time()-t)
    k=sorted(range(len(B)),key=lambda i:B[i]['size'])[::10]; t=time.time(); x=sb.parallel(full,[B[i] for i in k]+[one[i] for i in k]); print('full',len(k),sum(p==q for p,q in zip(x[:len(k)],x[len(k):])),sum(B[i]['size'] for i in k)*2/1e9,'GB',time.time()-t)
E
sed -i "s#'H'#'$H'#" c5.py
export OMP_NUM_THREADS=1
v/bin/python c1.py >o1 2>&1 & v/bin/python c2.py >o2 2>&1 & v/bin/python c3.py >o3 2>&1 & v/bin/python c4.py >o4 2>&1 & v/bin/python c5.py >o5 2>&1 & wait
for i in 1 2 3 4 5; do echo "== $i"; cat o$i; done; date -u
```

```
== 1
2020-10-30-004 [(48.3, 3.1, 121), (57.2, 0.7, 35), (94.0, 1.6, 13), (97.1, 5.3, 321), (117.2, 7.7, 616), (139.6, 9.5, 1432), (162.5, 2.0, 341), (169.8, 0.6, 30), (187.2, 6.3, 985), (206.9, 7.9, 748), (229.7, 7.4, 650), (252.1, 2.3, 270), (282.2, 1.1, 47), (299.6, 6.1, 971), (319.2, 8.2, 852), (341.6, 7.6, 425), (364.1, 2.3, 104), (386.5, 9.3, 1176), (409.1, 6.3, 955), (425.4, 6.4, 483), (446.9, 2.1, 58), (469.0, 7.6, 565), (491.4, 2.2, 259), (498.8, 0.7, 43), (520.2, 0.8, 41), (538.8, 4.5, 416), (558.3, 2.3, 274), (566.1, 0.3, 25), (580.7, 8.9, 1010), (603.3, 7.5, 630), (625.8, 8.8, 1122), (648.3, 2.4, 338), (655.8, 1.1, 45), (693.0, 7.8, 174), (715.8, 7.3, 668), (738.1, 2.3, 252), (745.7, 0.6, 43), (763.4, 4.7, 178), (783.0, 8.0, 530), (805.4, 2.4, 260), (827.8, 8.8, 1091), (850.3, 7.8, 1241), (871.7, 8.8, 910), (894.7, 7.9, 662), (917.5, 2.0, 56), (924.6, 0.6, 44), (946.9, 0.4, 20), (985.1, 6.6, 195), (1006.8, 8.5, 1054), (1028.8, 2.2, 297), (1036.1, 0.8, 65), (1053.9, 4.4, 491), (1073.3, 6.4, 776), (1094.7, 10.4, 1528), (1118.4, 2.0, 282), (1148.3, 0.6, 45), (1165.6, 4.9, 263), (1185.4, 6.7, 319), (1207.1, 5.3, 149), (1227.4, 5.3, 151), (1247.7, 5.3, 208), (1267.8, 5.3, 155), (1288.1, 5.3, 191)]
2020-10-26-001 [(1643.7, 4.4, 252), (1661.9, 6.1, 377), (1682.4, 5.6, 351), (1702.4, 3.3, 93), (1707.3, 1.5, 71), (1722.4, 5.6, 234), (1736.9, 11.1, 524), (1761.8, 8.7, 197), (1782.5, 0.7, 44), (1787.7, 0.6, 74), (1802.5, 1.4, 91), (1806.1, 2.2, 89), (1822.5, 1.0, 89), (1826.6, 2.5, 217), (1842.5, 0.5, 40), (1847.7, 1.2, 128), (1862.6, 2.6, 93), (1867.6, 1.7, 153), (1882.6, 2.2, 110), (1887.7, 1.3, 130), (1902.6, 2.4, 112), (1907.8, 1.2, 132), (1922.6, 5.8, 184), (1942.7, 2.2, 151), (1947.7, 0.9, 102), (1962.7, 1.5, 98), (1966.2, 2.6, 109), (1982.7, 5.7, 214), (2002.8, 1.9, 130)]
2021-03-01-006 [(128.6, 0.5, 56), (320.5, 90.7, 2451), (627.4, 225.9, 6612), (927.9, 36.0, 315), (976.7, 57.1, 1445), (1053.6, 143.6, 4432), (1219.1, 2.4, 12), (1223.0, 30.2, 173), (1270.8, 
[... 53 more lines not kept]
```

**Agent calls Bash**

```bash
cp entries/connolly-2024/stimblocks.py $TMPDIR/w/old_stimblocks.py
python3 - <<'E'
import re
p='entries/connolly-2024/stimblocks.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
i=s.index('- Contacts chan33'); j=s.index('"""\nimport hashlib')
s=s[:i]+'''- Contacts chan33 to chan56. Consistent with the paper (Methods, Surgery: two electrodes of 12
  contacts). The files do not say which channel is which contact. This is an assumption. The notebook
  prints the size of the artifact on each of the 24. No result needs the order of the contacts.
- Pulses per second of each setting, from Methods, Stimulation paradigms: Full ADMES is 12 programs in
  1/7 s (84 per s, 11.9 ms apart), Ring ADMES 4 programs in 1/7 s (28 per s, 35.7 ms), Wide Ring and
  Dual Ring 2 programs in 1/31 s (62 per s, 16.1 ms).
- A block of 20 min of stimulation, 5 s on and 5 s off, with 10 min before and after, from Methods,
  Seizure experiments. That is a train every 10 s. Every period from 9 to 12 s is searched, so that the
  search does not depend on the period (the files show 10.5 s). A second scan covers 4 to 20 s.
- Conventions of this attempt, not from the paper: the 5 min window, the 0.5 cut on the periodic
  share, the 15 min minimum length, the 10% margin on a pulse rate, and the 0.7 cut on the
  autocorrelation used for the interval shown beside it. The notebook shows how the counts change with
  the cuts.
'''+s[j:]
rep('''PERIOD = 10.5                                           # s, from one train to the next
SETTING_MS = {"7 Hz Full ADMES": 1000 / 84, "31 Hz Wide or Dual Ring": 1000 / 62, "7 Hz Ring ADMES": 1000 / 28}
''','''PERIODS = np.arange(9, 12.01, 0.1)                      # s, from one train to the next, searched for blocks
WIDE = np.arange(4, 20.01, 0.1)                         # s, searched for any other intermittent stimulation
SETTING_RATE = {"7 Hz Full ADMES": 84, "31 Hz Wide or Dual Ring": 62, "7 Hz Ring ADMES": 28}      # pulses per s
''')
rep('''def survey(asset):''','''def spans(f):
    """Name, start (s) and number of samples of each series of at least 1 s (shorter ones are fragments between
    lost packets), on the file's clock. One draft file restarts at 0, so a series never starts before the last ended."""
    out, end = [], 0.0
    for s in series_names(f):
        n = f["acquisition"][s]["data"].shape[0]
        if n >= RATE:
            start = max(float(f["acquisition"][s]["starting_time"][()]), end)
            end = start + n / RATE
            out.append((s, start, n))
    return out


def survey(asset):''')
i=s.index('def middle_chunk'); j=s.index('def coverage(')
s=s[:i]+'''def chunk_sizes(asset):
    """Start time, samples, and the stored (compressed) size of every chunk of every series of a file."""
    with open_file(asset) as f:
        data = [f["acquisition"][s]["data"] for s in series_names(f)]
        return (f["session_start_time"][()].decode(), sum(d.shape[0] for d in data),
                [[d.id.get_chunk_info(i).size for i in range(d.id.get_num_chunks())] for d in data])


def content_hash(asset):
    """Hash of the stored bytes of every chunk of a file's traces."""
    h = hashlib.md5()
    with open_file(asset) as f:
        for s in series_names(f):
            d = f["acquisition"][s]["data"].id
            for i in range(d.get_num_chunks()):
                h.update(d.read_direct_chunk(d.get_chunk_info(i).chunk_offset)[1])
    return h.hexdigest()


def channel_names(f):
    return [c.decode() for c in f["general/extracellular_ephys/electrodes/channel_name"][:]]


def reduce_file(asset):
    """One value per second (line length: mean absolute step between samples, median of 8 contacts), the times
    of stimulation pulses (steps above 1000 counts, 250 microvolts, in the median contact), the range of ainp1
    in each second (None when the file has no ainp1), and the periodic shares of the line length."""
    with open_file(asset) as f:
        channels = channel_names(f)
        use = [channels.index(c) for c in DETECT]
        analog = channels.index("ainp1") if "ainp1" in channels else None
        seconds, pulses, sync, end = [], [], [], 0.0
        for s, start, n in spans(f):
            data, end = f["acquisition"][s]["data"], start + n / RATE
            for i in range(0, n, data.chunks[0]):
                raw = data[i:min(i + data.chunks[0], n)]
                step = np.abs(np.diff(raw[:, use].astype(np.int32), axis=0))
                big = np.flatnonzero(np.median(step, axis=1) > 1000)
                if len(big):
                    pulses.append(start + (i + big[np.r_[True, np.diff(big) > 6]]) / RATE)
                k = len(step) // RATE
                if k:
                    level = np.median(step[:k * RATE].reshape(k, RATE, -1).mean(1), axis=1)
                    seconds.append(np.c_[start + i / RATE + np.arange(k), level])
                    if analog is not None:
                        sync.append(np.ptp(raw[:k * RATE, analog].astype(np.int32).reshape(k, RATE), axis=1))
        level = np.concatenate(seconds) if seconds else np.zeros((0, 2))
        return {"path": asset["path"], "session": session_of(asset["path"]), "url": asset["url"],
                "start": f["session_start_time"][()].decode(), "minutes": end / 60, "level": level,
                "pulses": np.concatenate(pulses) if pulses else np.zeros(0),
                "sync": np.concatenate(sync) if sync else None,
                "share": periodic_share(level), "wide": periodic_share(level, WIDE, step=60)}


def periodic_share(level, periods=PERIODS, window=300, step=30):
    """Share of the variance of log line length at the best of some periods, in sliding windows:
    (window start, share, period)."""
    out = []
    if len(level) < window:
        return np.zeros((0, 3))
    t, y = level[:, 0], np.log(level[:, 1] + 1)
    for a in np.arange(0, t[-1] - window + 2, step):
        m = (t >= a) & (t < a + window)
        if m.sum() < 0.8 * window:
            continue
        u = t[m] - a
        z = y[m] - np.polyval(np.polyfit(u, y[m], 3), u)
        share = 2 * np.abs(np.mean(z * np.exp(-2j * np.pi * u / periods[:, None]), axis=1)) ** 2 / (z.var() + 1e-9)
        out.append((a, share.max(), periods[share.argmax()]))
    return np.array(out).reshape(-1, 3)


def trains_of(pulses, gap=1.5):
    """Trains: more than 10 pulses with no pause over `gap` s. One (start, length, pulses) per train."""
    runs = np.split(pulses, np.flatnonzero(np.diff(pulses) > gap) + 1) if len(pulses) else []
    return np.array([(q[0], q[-1] - q[0], len(q)) for q in runs if len(q) > 10]).reshape(-1, 3)


def runs_of(flag, times, gap=2):
    """Start and end (s) of the stretches in which a per-second flag holds, bridging pauses up to `gap` s."""
    t = times[flag]
    return [(q[0], q[-1] + 1) for q in np.split(t, np.flatnonzero(np.diff(t) > gap + 1) + 1)] if len(t) else []


def find_blocks(rec, cut=0.5, min_minutes=15, window=300):
    """Stretches of intermittent stimulation: consecutive windows above the cut, at least min_minutes long.
    Start and end are those of the first and last train (over 60 pulses in 5 s) inside the stretch, when pulses
    are found there."""
    share = rec["share"]
    ok = np.flatnonzero(share[:, 1] > cut)
    blocks = []
    for run in np.split(ok, np.flatnonzero(np.diff(ok) > 4) + 1) if len(ok) else []:
        a, b = share[run[0], 0], share[run[-1], 0] + window
        if (b - a) / 60 < min_minutes:
            continue
        p = rec["pulses"][(rec["pulses"] >= a) & (rec["pulses"] <= b)]
        ahead = np.searchsorted(p, p + 5) - np.arange(len(p))          # pulses in the 5 s after each, and before
        behind = np.arange(len(p)) - np.searchsorted(p, p - 5)
        first, last = (p[ahead > 60][0], p[behind > 60][-1]) if (ahead > 60).any() and len(p) > 1000 else (a, b)
        blocks.append({"session": rec["session"], "start_min": first / 60, "end_min": last / 60,
                       "stim_min": (last - first) / 60, "share": float(np.median(share[run, 1])),
                       "period_s": float(np.median(share[run, 2])),
                       "middle_s": (a + b) / 2, "url": rec["url"], "path": rec["path"]})
    return blocks


def snippet(block, seconds=21):
    """The 4 s with the strongest artifact in 21 s near the middle of a block: autocorrelation of the artifact,
    pulses per s, largest step on each contact with stimulation on and in the quietest 1 s, and the traces."""
    with open_file(block) as f:
        channels = channel_names(f)
        contacts = [channels.index(c) for c in CONTACTS if c in channels]
        name, start, _ = next(x for x in spans(f) if x[1] <= block["middle_s"] < x[1] + x[2] / RATE)
        i = int((block["middle_s"] - start) * RATE)
        x = f["acquisition"][name]["data"][i:i + seconds * RATE]
    step = np.abs(np.diff(x[:, contacts].astype(np.int32), axis=0))
    s = np.minimum(np.median(step, axis=1), 8000)
    n = 4 * RATE
    o = np.convolve(s, np.ones(n), "valid")[::200].argmax() * 200
    q = np.convolve(s, np.ones(RATE), "valid")[::200].argmin() * 200
    z = s[o:o + n] - s[o:o + n].mean()
    return {"ac": np.correlate(z, z, "full")[n - 1:] / z.dot(z), "rate": pulse_rate(s[o:o + n]),
            "profile": np.median(step[o:o + 124 * 64].reshape(124, 64, -1).max(1), axis=0),       # per 32 ms
            "quiet": np.median(step[q:q + 1984].reshape(31, 64, -1).max(1), axis=0),
            "trace": x[o:o + n], "channels": channels}


def pulse_rate(s):
    """Pulses per s: the rate, 15 to 200, whose first four harmonics hold the most power of the artifact. It does
    not depend on the pulses being equally large, as the lag of an autocorrelation peak does."""
    power = np.abs(np.fft.rfft((s - s.mean()) * np.hanning(len(s)), 2 ** 17)) ** 2
    f, rates = np.fft.rfftfreq(2 ** 17, 1 / RATE), np.arange(15, 200, 0.02)
    return float(rates[sum(np.interp(rates * h, f, power) for h in range(1, 5)).argmax()])


def shortest_interval(ac, cut=0.7):
    """Shortest lag (ms, from 4 ms) that is a local peak of the autocorrelation above the cut."""
    lag = np.arange(8, 200)
    hit = [k for k in lag if ac[k] > cut and ac[k] >= ac[k - 1] and ac[k] >= ac[k + 1]]
    return hit[0] * 1000 / RATE if hit else np.nan


def setting_of(rate, margin=0.1):
    """The paper's setting whose pulse rate is within a margin of the one measured."""
    return next((k for k, r in SETTING_RATE.items() if abs(rate - r) < margin * r), "none of the four")


'''+s[j:]
open(p,'w').write(s)
E
cd $TMPDIR/w; cat > t.py <<'E'
import sys,pickle,time; sys.path.insert(0,'entries/connolly-2024')
import stimblocks as sb,numpy as np
if __name__=='__main__':
    A=[a for a in sb.list_assets() if any(s in a['path'] for s in ('2020-10-30-004','2020-10-26-001','2021-03-01-006','2021-03-01-005','2021-01-20-004','2021-04-12-004','2021-01-04-002','2020-11-23-006','2021-02-03-001'))]
    t=time.time(); R=sb.parallel(sb.reduce_file,A,4); print(time.time()-t); pickle.dump(R,open('r2.pkl','wb'))
    for r in R:
        on=r['sync']>100; T=r['level'][:,0]
        ru=sb.runs_of(on,T,1); lv=[x for x in sb.runs_of(r['level'][:,1]>1000,T) if x[1]-x[0]>300]
        B=sb.find_blocks(r); print(r['session'],'sync s',int(on.sum()),'runs',len(ru),ru[:2],'level runs',lv,'blocks',[(round(b['stim_min'],2),b['period_s'],b['share']) for b in B],'max wide',r['wide'][r['wide'][:,1].argmax()] if len(r['wide']) else 0, 'sync max off', np.sort(r['sync'][~on])[-3:])
        for b in B:
            q=sb.snippet(b); print('   ',q['rate'],sb.shortest_interval(q['ac']),(q['profile']/q['quiet']).round().min())
    r=next(r for r in R if r['session']=='2020-10-30-004')
    f=sb.open_file(r); d=f['acquisition/ElectricalSeries/data'][:]; ch=sb.channel_names(f); c=[ch.index(k) for k in sb.CONTACTS]
    lv=r['level']; ru=sb.runs_of(lv[:,1]>200,lv[:,0],1)
    print('10-30 level runs',[(float(a),float(b-a)) for a,b in ru])
    out=[]
    for a,b in ru:
        if b-a<4: continue
        i=int((a+1)*2000); st=np.minimum(np.median(np.abs(np.diff(d[i:i+6000][:,c].astype(np.int32),axis=0)),1),8000); out.append((int(a),round(sb.pulse_rate(st),1)))
    print(out)
    # detector on stretched real time axis
    r=next(r for r in R if r['session']=='2021-01-20-004')
    for p in (9,9.6,10,10.2,10.8,11,12):
        lev=r['level'].copy(); u=np.arange(0,lev[-1,0]*p/10.52); lev2=np.c_[u,np.interp(u*10.52/p,lev[:,0],lev[:,1])]
        print(p,[(round(b['stim_min'],1),round(b['period_s'],1)) for b in sb.find_blocks(dict(r,level=lev2,pulses=r['pulses']*p/10.52,share=sb.periodic_share(lev2)))])
E
OMP_NUM_THREADS=1 v/bin/python t.py; date -u
```

```
20.05591917037964
2020-10-26-001 sync s 0 runs 0 [] level runs [] blocks [] max wide [1.68000000e+03 7.69030669e-01 2.00000000e+01] sync max off [21 22 24]
2020-10-30-004 sync s 0 runs 0 [] level runs [] blocks [] max wide [1.02000000e+03 9.84843455e-02 1.96000000e+01] sync max off [22 23 23]
2020-11-23-006 sync s 654 runs 119 [(np.float64(4.0), np.float64(10.0)), (np.float64(15.0), np.float64(21.0))] level runs [] blocks [(np.float64(20.79), 10.499999999999995, 0.8509142377107133)] max wide [60.          0.86330325 10.5       ] sync max off [98 99 99]
    62.639999999998984 16.0 127.0
2021-01-04-002 sync s 0 runs 0 [] level runs [] blocks [] max wide [2.10000000e+03 4.72292456e-02 1.04000000e+01] sync max off [23 23 23]
2021-01-20-004 sync s 655 runs 120 [(np.float64(27.0), np.float64(32.0)), (np.float64(38.0), np.float64(44.0))] level runs [] blocks [(np.float64(20.96), 10.499999999999995, 0.898910066872379)] max wide [420.           0.91084669  10.5       ] sync max off [93 94 98]
    27.939999999999724 36.0 62.0
2021-02-03-001 sync s 0 runs 0 [] level runs [] blocks [] max wide [6.60000000e+02 1.05183293e-01 1.84000000e+01] sync max off [20 21 21]
2021-03-01-005 sync s 706 runs 120 [(np.float64(50.0), np.float64(56.0)), (np.float64(60.0), np.float64(66.0))] level runs [] blocks [(np.float64(20.72), 10.499999999999995, 0.8263541970123219)] max wide [300.          0.8434985  10.5      ] sync max off [70 72 85]
    143.93999999999724 7.0 85.0
2021-03-01-006 sync s 1290 runs 1 [(np.float64(128.42849999999999), np.float64(1426.1415))] level runs [(np.float64(128.42849999999999), np.float64(1426.1415))] blocks [] max wide [2.04000000e+03 7.41141756e-02 1.97000000e+01] sync max off [21 21 21]
2021-04-12-004 sync s 0 runs 0 [] level runs [] blocks [] max wide [60.          0.11587414 20.        ] sync max off [22 23 23]
10-30 level runs [(48.0, 11.0), (71.4285, 9.0), (93.4285, 10.0), (117.4285, 8.0), (139.42849999999999, 9.428500000000014), (161.857, 10.0), (183.857, 10
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit.py <<'E'
import json
p='entries/connolly-2024/reproduce_connolly_2024.ipynb'; nb=json.load(open(p)); C=nb['cells']
print([(i,c['metadata'].get('tags')) for i,c in enumerate(C) if c['metadata'].get('tags')])
def put(i,t): C[i]['source']=t.strip('\n').splitlines(True)
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a,s.count(a)); C[i]['source']=s.replace(a,b).splitlines(True)
rep(4,'she is taken to be the paper\'s EPC 2.','she is taken to be the paper\'s EPC 2. This is an assumption.')
put(10,'''
# In the draft, the files of EPCNHP2 are files of Dory again: same start, same length, same stored chunks.
by_session = {sb.session_of(a["path"]): a for a in assets}
again = [a for a in draft_new if "EPCNHP2" in a["path"]]
pair = [by_session[sb.session_of(a["path"])] for a in again]
one, two = sb.parallel(sb.chunk_sizes, again), sb.parallel(sb.chunk_sizes, pair)
print(f"draft files of EPCNHP2: {len(again)}; same start, length and compressed size of every chunk as the Dory file of the session:",
      sum(a == b for a, b in zip(one, two)), f"({sum(len(s) for x in one for s in x[2])} chunks compared)")
sizes = [n for x in {x[0]: x for x in one}.values() for s in x[2] for n in s]
print("different values among those chunk sizes:", len(set(sizes)), "of", len(sizes))
some = range(0, len(again), 8)
h1, h2 = sb.parallel(sb.content_hash, [again[i] for i in some]), sb.parallel(sb.content_hash, [pair[i] for i in some])
print(f"every 8th pair, hash of all stored bytes of the traces: {sum(a == b for a, b in zip(h1, h2))} of {len(h1)} pairs identical;",
      len(set(h1)), "different hashes among them")
print("example:", again[0]["path"], one[0][:2], "\\n        ", pair[0]["path"], two[0][:2])
print("Dory files still in the draft:", sum("sub-Dory" in a["path"] for a in draft))
print("age given for the same recordings: Dory", sorted(set(info.age)), ", EPCNHP2", sorted(set(draft_info[draft_info.subject == "EPCNHP2"].age)))
print("Dory days without a copy:", sorted(set(info.day) - {sb.session_of(a["path"])[:10] for a in again}))
''')
put(12,'''
## epc-sessions-blocks

> In the EPC cohort, 16 PCN seizure induction sessions were performed in 2 NHPs, for a total of 48 blocks
> of pre/stim/post. Each stimulation setting was evaluated at least 3 times per subject. (Results, second
> section, paragraph 1)

The files do not mark the blocks, so they are found from the artifact. Stimulation was "20 min" in "an
intermittent pattern of 5-s stimulation/5 s off" (Methods, Seizure experiments). A block is a stretch of
at least 15 min in which the per-second line length follows a period between 9 and 12 s. The setting is read
from the number of pulses per second, which the paper's description of each pattern fixes (Methods,
Stimulation paradigms): 84 for 7 Hz Full ADMES, 28 for 7 Hz Ring ADMES, 62 for both 31 Hz settings, within 10%.
Wide and Dual Ring share a pulse rate and differ in the contacts used.

**Assumption: a day with a block is a penicillin session.** No file says on which days penicillin was injected.
The paper describes 20 min blocks only inside penicillin sessions, and 2 min blocks when the amplitude was set
(Methods, Stimulation paradigms and safety thresholds, and Seizure experiments). The assumption is not checked.
''')
put(13,'''
# The period of the trains in every block, from two sources: the artifact, and the analog input ainp1, which pulses with the
# stimulator (range within a second above 100 counts). ainp1 needs no assumption about the period or about what a block is.
found = [b for r in recs for b in sb.find_blocks(r)]
by_name = {r["session"]: r for r in recs}
rows = []
for b in found:
    r = by_name[b["session"]]
    tr = np.array(sb.runs_of(r["sync"] > 100, r["level"][:, 0], gap=0))
    at_10 = np.median(sb.periodic_share(r["level"][(r["level"][:, 0] > b["start_min"] * 60) & (r["level"][:, 0] < b["end_min"] * 60)], np.array([10.0]))[:, 1])
    pt = sb.trains_of(r["pulses"])
    rows.append((b["session"], b["period_s"], b["share"], at_10, np.median(pt[:, 1]), np.median(np.diff(pt[:, 0])),
                 len(tr), np.median(np.diff(tr[:, 0])), (tr[-1, 1] - tr[0, 0]) / 60))
print(pd.DataFrame(rows, columns=["session", "best_period_s", "share", "share_at_10.0", "train_s", "train_to_train_s", "ainp1_trains", "ainp1_train_to_train_s", "ainp1_min"]).round(2).to_string(index=False))
print("(train_s and train_to_train_s are not reliable where a train is split by missed pulses, as in the 144 per s blocks.)")
many = [(r["session"], len(sb.runs_of(r["sync"] > 100, r["level"][:, 0], gap=0))) for r in recs]
print("\\nFiles with 20 or more ainp1 trains:", sum(n >= 20 for _, n in many), "; the same files as the blocks:", {s for s, n in many if n >= 20} == {b["session"] for b in found})
print("Files with 1 to 19 ainp1 trains:", [(s, n) for s, n in many if 0 < n < 20])
wide = [(r["session"], len(w), np.median(w[:, 2]).round(1), w[:, 1].max().round(2)) for r in recs if len(w := r["wide"][r["wide"][:, 1] > 0.3])]
blocks_in = {b["session"] for b in found}
print("Scan of periods from 4 to 20 s, files without a block and a share above 0.3 (session, 5 min windows, period, share):", [w for w in wide if w[0] not in blocks_in])
print("Periods found by that scan in the files with a block:", sorted({float(w[2]) for w in wide if w[0] in blocks_in}))
''')
put(14,'''
def table_of(recs):
    rows = [b for r in recs for b in sb.find_blocks(r)]
    for b, part in zip(rows, sb.parallel(sb.snippet, rows)):
        b.update(part)
        b["pulses_per_s"] = b.pop("rate")
        b["interval_ms"] = sb.shortest_interval(b["ac"])
        b["setting"] = sb.setting_of(b["pulses_per_s"])
        b["pre_min"], b["post_min"] = sb.coverage(b, recs)
    return pd.DataFrame(rows)

show = ["session", "start_min", "stim_min", "pre_min", "post_min", "period_s", "share", "pulses_per_s", "interval_ms", "setting"]
blocks = table_of(recs)
blocks["day"] = blocks.session.str[:10]
print("Blocks of intermittent stimulation in the published version (EPC 2):")
print(blocks[show].round(2).to_string(index=False))
paper = blocks[blocks.setting != "none of the four"]
print(f"\\n{len(blocks)} blocks on {blocks.day.nunique()} of {info.day.nunique()} recording days; "
      f"{len(paper)} blocks on {paper.day.nunique()} days have the pulse rate of one of the paper's settings.")
print("Blocks per setting:", blocks.setting.value_counts().to_dict())
print(pd.crosstab(blocks.day, blocks.setting).to_string())
print("Block days on which every block has the same pulse rate:", [d for d, g in blocks.groupby("day") if g.setting.nunique() == 1],
      "(the paper: 2-5 settings in each session)")
print(f"Blocks with less than 9 min recorded before or after: {int(((blocks.pre_min < 9) | (blocks.post_min < 9)).sum())}")
gain = np.stack(blocks.profile) / np.stack(blocks.quiet)
print("Artifact on each of chan33 to chan56, largest step with stimulation over largest step in the quietest second, lowest over the blocks:")
print("  ", dict(zip(sb.CONTACTS, gain.min(0).round(0).astype(int).tolist())))
''')
put(15,'''
# How the count changes with the cuts.
for cut in (0.3, 0.5, 0.7):
    n = {m: len([b for r in recs for b in sb.find_blocks(r, cut, m)]) for m in (10, 15, 19)}
    print(f"periodic share above {cut}: blocks at least 10, 15, 19 min long: {n}")
rest = sorted(((r["share"][:, 1].max(initial=0), r["session"]) for r in recs if r["session"] not in blocks_in), reverse=True)
print("highest share at a period of 9 to 12 s in a 5 min window of a file without a block:", [(s, round(float(v), 2)) for v, s in rest[:4]])
for margin in (0.02, 0.05, 0.1):
    print(f"pulse rate within {margin:.0%} of a setting:", dict(Counter(sb.setting_of(r, margin) for r in blocks.pulses_per_s)))
print("Second measure, shortest interval of the autocorrelation, as pulses per s:")
for cut in (0.5, 0.6, 0.7, 0.8):
    print(f"  autocorrelation above {cut}:", dict(Counter(sb.setting_of(1000 / sb.shortest_interval(ac, cut)) for ac in blocks.ac)))
''')
put(16,'''
# The 31 Hz blocks: do they fall into groups by which contacts carry the artifact?
ring = blocks[blocks.setting == "31 Hz Wide or Dual Ring"].reset_index(drop=True)
print("Largest step on chan33 to chan56 (thousands of counts), with stimulation:")
print(pd.DataFrame((np.stack(ring.profile) / 1000).round().astype(int), index=ring.session, columns=[c[4:] for c in sb.CONTACTS]).to_string())
corr = np.corrcoef(np.stack(ring.profile))
tree = linkage(squareform(1 - corr, checks=False), "average")
print("\\nCorrelation of contact profiles between 31 Hz blocks:")
print(pd.DataFrame(corr.round(2), index=ring.session, columns=[s[2:] for s in ring.session]).to_string())

def silhouette(d, g):
    """Mean silhouette width; a block alone in its group counts 0."""
    out = []
    for i in range(len(g)):
        own = (g == g[i]) & (np.arange(len(g)) != i)
        if not own.any():
            out.append(0)
            continue
        a, b = d[i][own].mean(), min(d[i][g == h].mean() for h in set(g) - {g[i]})
        out.append((b - a) / max(a, b))
    return float(np.mean(out))

print("\\nNumber of groups, their sizes, and the mean silhouette width (higher is better separated):")
for k in range(2, 7):
    ring[f"group{k}"] = fcluster(tree, k, "maxclust")
    print(k, sorted(ring[f"group{k}"].value_counts().tolist(), reverse=True), round(silhouette(1 - corr, ring[f"group{k}"].values), 2))
print("three groups:", ring.groupby("group3").session.apply(list).to_dict())
''')
def code(id_,tag,t): return {"cell_type":"code","execution_count":None,"id":id_,"metadata":{"tags":[tag]} if tag else {},"outputs":[],"source":t.strip('\n').splitlines(True)}
shares=code('cell-16b','claim:epc-sessions-blocks','''
# What the paper's own tables imply for the split of each setting's blocks between its two animals. Table 2 pools the blocks, so
# pooled = w * EPC 1 + (1 - w) * EPC 2, where w is the share of the blocks that EPC 1 had. Values typed from Table 2 and Table S5 as
# (pooled, EPC 1, EPC 2), for pre, stim, post. In Table S5 the headings "Time spent" and "Mean duration" are swapped: its values
# under each only fit Table 2 under the other. Frequencies are left out, as two decimals are too coarse for them.
TABLES = {
    "7 Hz Full ADMES": {"time": [(6.07, 6.79, 5.49), (7.33, 8.16, 6.50), (6.30, 8.02, 4.58)], "duration": [(36.86, 39.49, 34.76), (36.06, 38.10, 34.01), (28.58, 36.51, 20.65)]},
    "7 Hz Ring ADMES": {"time": [(6.33, 4.67, 8.00), (6.70, 3.15, 10.25), (5.52, 4.61, 6.42)], "duration": [(41.24, 36.71, 45.78), (35.78, 30.86, 40.71), (39.88, 39.54, 40.23)]},
    "31 Hz Wide Ring": {"time": [(6.89, 9.15, 5.53), (7.69, 8.17, 7.40), (8.74, 12.92, 6.23)], "duration": [(39.57, 54.39, 30.68), (50.17, 73.73, 36.03), (59.33, 98.77, 35.66)]},
    "31 Hz Dual Ring": {"time": [(8.17, 5.78, 12.94), (7.07, 5.45, 10.86), (11.54, 10.87, 13.11)], "duration": [(39.33, 41.82, 34.35), (36.69, 38.34, 32.85), (73.20, 88.75, 36.92)]}}
for name, t in TABLES.items():
    print(name, "share of EPC 1:", {k: [round((p - b) / (a - b), 2) for p, a, b in v] for k, v in t.items()})
print("Table S5 frequency, EPC 1, Full ADMES, post: printed 2.20, EPC 2 0.14, pooled 0.18. Half of each would give", round((2.20 + 0.14) / 2, 2), "; with 0.220,", round((0.22 + 0.14) / 2, 2))
print("\\nWith shares of 1:1 (Full), 1:1 (Ring), 3:5 (Wide) and 7:3 (Dual), whole numbers of blocks, at least 3 each, 48 in all:")
options = [(n, 5 * k + 3 * j) for k in range(1, 6) for j in range(1, 5) if (48 - 8 * k - 10 * j) % 2 == 0 and (n := (48 - 8 * k - 10 * j) // 2) >= 6]
print("  EPC 2 has (Full and Ring together, 31 Hz together):", options, "; totals", sorted({a + b for a, b in options}))
count = blocks.setting.value_counts()
print("  counted here:", (int(count["7 Hz Full ADMES"] + count["7 Hz Ring ADMES"]), int(count["31 Hz Wide or Dual Ring"])), "; total", len(paper))
print("  splits of the 13 blocks at 31 Hz into 5k Wide and 3j Dual:", [(5 * k, 3 * j) for k in range(1, 4) for j in range(1, 5) if 5 * k + 3 * j == len(ring)])
''')
put(17,'''
# Stimulation that is not one of the paper's: another pulse rate, trains that never pause, or trains of another timing.
odd = blocks[blocks.setting == "none of the four"]
print("Intermittent blocks with another pulse rate (session, pulses per s, shortest interval in ms):", odd[["session", "pulses_per_s", "interval_ms"]].round(2).values.tolist())
print("\\nSustained stimulation, line length above 1000 counts for over 5 min (session, minutes, pulses per s, pulses counted):")
for r in recs:
    for a, b in sb.runs_of(r["level"][:, 1] > 1000, r["level"][:, 0]):
        if b - a > 300:
            print("  ", r["session"], round((b - a) / 60, 1), round(sb.snippet(dict(r, middle_s=(a + b) / 2))["rate"], 2), len(r["pulses"]))
print("(In 2021-03-01-006 the artifact stays above the step threshold between pulses, so few separate pulses are counted there.)")
print("\\nEvery file with over 3000 pulses and no block. Trains are pulses with no pause over 1.5 s:")
rows = []
for r in recs:
    if len(r["pulses"]) > 3000 and r["session"] not in blocks_in:
        tr, w = sb.trains_of(r["pulses"]), r["wide"]
        best = w[w[:, 1].argmax()] if len(w) else (np.nan,) * 3
        rows.append((r["session"], len(r["pulses"]), len(tr), np.median(tr[:, 1]), np.median(np.diff(tr[:, 0])) if len(tr) > 1 else np.nan, best[2], best[1], int((r["sync"] > 100).sum())))
print(pd.DataFrame(rows, columns=["session", "pulses", "trains", "train_s", "train_to_train_s", "best_period_4_to_20", "share", "ainp1_on_s"]).round(2).to_string(index=False))
# 2020-10-30-004, train by train: seconds with a line length above 200 counts, and the pulse rate from the 2nd to the 5th second.
r = by_name["2020-10-30-004"]
tr = [(a, b) for a, b in sb.runs_of(r["level"][:, 1] > 200, r["level"][:, 0], gap=1) if b - a >= 5]
rate = [round(sb.snippet(dict(r, middle_s=a), seconds=6)["rate"]) for a, b in tr]
print(f"\\n2020-10-30-004: {len(tr)} trains over {(tr[-1][1] - tr[0][0]) / 60:.1f} min, median length {np.median([b - a for a, b in tr]):.0f} s, median start to start "
      f"{np.median(np.diff([a for a, _ in tr])):.1f} s; pulses per s, train by train: {rate}")
print("\\nRecording days with no block:", sorted(set(info.day) - set(blocks.day)))
''')
fig2=code('cell-17b','',''' 
# 100 ms of each pulse pattern: the median contact, and the analog inputs. Then the timing of the trains over 2 min.
examples = [("2020-09-28-005", "7 Hz Full ADMES"), ("2020-11-23-004", "31 Hz"), ("2021-02-17-004", "7 Hz Ring ADMES"), ("2021-03-01-003", "none of the four")]
lines = ["median of chan33 to chan56", "ainp1", "ainp2", "ainp4"]
fig, axes = plt.subplots(len(lines) + 1, 4, figsize=(12, 8))
for j, (name, label) in enumerate(examples):
    b = blocks[blocks.session == name].iloc[0]
    x, ch = b.trace[2000:2200].astype(float), b.channels
    for i, line in enumerate(lines):
        y = np.median(x[:, [ch.index(c) for c in sb.CONTACTS]], axis=1) if i == 0 else x[:, ch.index(line)]
        axes[i, j].plot(np.arange(200) / 2, y / 1000, lw=0.8, color="0.25")
        axes[i, j].tick_params(labelsize=7)
        axes[i, 0].set_ylabel(line.replace("median of", "median of\\n") + "\\n(1000 counts)", fontsize=7)
        print(f"{name} {label:18s} {line:27s} {y.min():9.0f} to {y.max():7.0f} counts")
    axes[0, j].set_title(f"{name}\\n{label}, {b.pulses_per_s:.1f} per s", fontsize=8)
    axes[3, j].set_xlabel("ms", fontsize=8)
timing = [("2020-09-28-005", "a block"), ("2021-03-01-003", "144 per s"), ("2020-10-30-004", "mixed rates"), ("2020-10-26-001", "20 s period")]
for ax, (name, label) in zip(axes[4], timing):
    lv = by_name[name]["level"]
    a = 1700 if name == "2020-10-26-001" else 300
    m = (lv[:, 0] >= a) & (lv[:, 0] < a + 120)
    ax.plot(lv[m, 0] - a, lv[m, 1] + 1, lw=0.8, color="0.25")
    ax.set_yscale("log")
    ax.set_title(f"{name}, {label}", fontsize=8)
    ax.set_xlabel("s", fontsize=8)
    ax.tick_params(labelsize=7)
    print(f"{name} line length over the 2 min shown: {lv[m, 1].min():.0f} to {lv[m, 1].max():.0f}")
axes[4, 0].set_ylabel("line length", fontsize=7)
fig.tight_layout()
plt.show()
print("range of each analog input over 4 s with stimulation, all blocks (lowest, highest, counts):",
      {a: (min(v), max(v)) for a in ("ainp1", "ainp2", "ainp3", "ainp4", "ainp5")
       if (v := [int(np.ptp(t[:, c.index(a)].astype(int))) for t, c in zip(blocks.trace, blocks.channels)])})
print("highest range of ainp1 in a second, files with no sustained or intermittent stimulation found:",
      max(int(r["sync"].max()) for r in recs if r["session"] not in blocks_in and not (r["sync"] > 100).any()))
''')
rep(18,'fig.suptitle("Line length per second (counts per sample, plus 1) and the blocks found", y=0.93, fontsize=10)','fig.suptitle("Line length per second (counts per sample, plus 1) and the blocks found", y=0.915, fontsize=10)')
rep(20,'print(f"with a pulse interval of the paper\'s settings: {len(matched1)} blocks on {matched1.day.nunique()} days")',
'''print(f"with a pulse rate of the paper's settings: {len(matched1)} blocks on {matched1.day.nunique()} days")
print("within 5% and not 10%:", dict(Counter(sb.setting_of(r, 0.05) for r in blocks1.pulses_per_s)), "(the male's Full ADMES blocks have 90 pulses per s, not 84)")''')
rep(20,'blocks, paper\'s intervals              ','blocks, paper\'s pulse rates            ')
rep(20,'streamed {len(recs1)}','read {len(recs1)}')
C.insert(18,fig2); C.insert(17,shares)
nb['cells']=C; json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python3 $TMPDIR/w/edit.py; python3 -c "
import json;nb=json.load(open('entries/connolly-2024/reproduce_connolly_2024.ipynb'))
for c in nb['cells']:
  if c['cell_type']=='code': compile(''.join(c['source']),c['id'],'exec')"
cd $TMPDIR/w && python3 - <<'E'
# run the notebook as a script, for development
import json
nb=json.load(open('entries/connolly-2024/reproduce_connolly_2024.ipynb'))
s="import sys,matplotlib;matplotlib.use('Agg');sys.path.insert(0,'entries/connolly-2024')\n"
b=''
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code': b+=f"print('\\n=== {c['id']}',flush=True)\n"+''.join(c['source']).replace('plt.show()',f"plt.savefig('fig{i}.png',dpi=80)")+'\n'
open('nb.py','w').write(s+b)
E
time OMP_NUM_THREADS=1 v/bin/python nb.py > nb.out 2>&1; tail -5 nb.out; date -u
```

```
[(3, ['sanity']), (5, ['sanity']), (7, ['finding-animals-missing']), (8, ['finding-no-annotations']), (9, ['finding-no-contact-map']), (10, ['finding-draft-duplicates']), (11, ['finding-paper-not-linked']), (13, ['finding-train-period']), (14, ['claim:epc-sessions-blocks']), (15, ['claim:epc-sessions-blocks']), (16, ['claim:epc-sessions-blocks']), (17, ['finding-other-stimulation']), (20, ['variant:epc1-draft'])]

real	4m44.732s
user	8m52.568s
sys	2m13.146s
                          paper   EPC 2 (published)   EPC 1 (draft)   sum
animals                      2          1                  1            2
days with a block           16          8                 10           18
blocks                      48         26                 31           57
blocks, paper's pulse rates            23                 22           45
Mon Dec 28 03:47:54 UTC 2026
Shell cwd was reset to
```

**Agent**

The revised code runs from start to finish in under five minutes. I'll check its numbers before writing any conclusions.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "===" nb.out | head -40; sed -n '/=== cell-10/,$p' nb.out | cut -c1-330; ls fig*
```

```
2:=== cell-01
7:=== cell-03
38:=== cell-05
44:=== cell-07
51:=== cell-08
61:=== cell-09
66:=== cell-10
76:=== cell-11
79:=== cell-13
114:=== cell-14
161:=== cell-15
175:=== cell-16
218:=== cell-16b
230:=== cell-17
258:=== cell-17b
282:=== cell-18
285:=== cell-20
=== cell-10
draft files of EPCNHP2: 78; same start, length and compressed size of every chunk as the Dory file of the session: 78 (2505 chunks compared)
different values among those chunk sizes: 2503 of 2505
[... 263 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig19.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "chan56'" nb.out | grep -o "'chan5[3-6]': [0-9]*"; grep "2020-10-30-004: " nb.out; sed -n 1,50p nb.out | cut -c1-200; grep -n "compared to\|compared with" ~/work/encore-registry/encore-registry/paper/*.txt | sed -n 1p | grep -o "We also found an increase.\{0,400\}"; sed -n 53,57p ~/work/encore-registry/encore-registry/paper/*.txt | cut -c1-200; python3 - <<'E'
import json,glob
for f in ['schemas/attempt.schema.json']:
    s=json.load(open(f)); print(json.dumps(s['properties']['findings']['items'])[:3500])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/edit2.py <<'E'
import json
p='entries/connolly-2024/reproduce_connolly_2024.ipynb'; nb=json.load(open(p)); C={c['id']:c for c in nb['cells']}
def put(i,t): C[i]['source']=t.strip('\n').splitlines(True)
def rep(i,a,b,n=1):
    s=''.join(C[i]['source']); assert s.count(a)==n,(i,a,s.count(a)); C[i]['source']=s.replace(a,b).splitlines(True)
rep('cell-13','gap=0','gap=1',2)
rep('cell-13','are not reliable where a train is split by missed pulses, as in the 144 per s blocks.)','are not reliable where missed pulses split a train, as in the 144 per s blocks. ainp1 times are to the second.)')
rep('cell-12','(Methods, Stimulation paradigms and safety thresholds, and Seizure experiments)','(Methods, Determining subject- and pattern-specific safety thresholds, and Seizure experiments)')
rep('cell-17','and the pulse rate from the 2nd to the 5th second.','and the pulse rate in the strongest 4 s of the first 6 s.')
rep('cell-20','"within 5% and not 10%:"','"settings with a margin of 5% in place of 10%:"')
rep('cell-00','No random numbers are drawn in this notebook.','No random numbers are drawn in this notebook.')
print([k for k in C if C[k]['cell_type']=='markdown'])
put('cell-21','''
**Result: blocked (data missing).** The claim is about two animals, and the published version holds one.

For that animal, taken to be EPC 2, the traces show 26 blocks of intermittent stimulation, 20.1 to 21.0 min
long, on 8 of 18 recording days. The search covers every train period from 9 to 12 s, and all 26 have a period
of 10.5 s. The analog input `ainp1` picks out the same 26 files without any assumption about the period.

In 23 of the 26, on the same 8 days, the pulse rate is that of one of the paper's settings: 6 blocks of 7 Hz Full
ADMES (84 per s), 4 of 7 Hz Ring ADMES (28 per s) and 13 at 31 Hz (63 per s). The other 3 have 144 pulses per s,
which none of the paper's EPC settings has, and what they were is not known.

Wide Ring and Dual Ring blocks cannot be told apart without a contact map. The contact profiles do not fix a number of
groups either: the silhouette is 0.71 to 0.74 for three to six groups. With three groups (7, 3 and 3 blocks) or
four (4, 3, 3 and 3), any assignment of groups to the two settings gives each at least 3 blocks. With five or six it need
not. So the part of the claim about at least 3 evaluations per setting holds here for Full and Ring, and is open for Wide
and Dual.

The paper's Tables 2 and S5 imply how each setting's blocks were split between the animals: about 1:1 for Full and for
Ring, 3:5 for Wide and 7:3 for Dual. With 48 blocks in all, EPC 2 would have 21 to 25. The 23 counted here are in that
range, and 13 blocks at 31 Hz fit those ratios only as 10 Wide and 3 Dual. No whole-number solution has exactly the 10 Full and
Ring and 13 blocks at 31 Hz counted here; the nearest has 11 and 13. This is a comparison with the paper's tables, not an
identification of the blocks.

Days with a block stand in for penicillin sessions, which is an assumption. On three of the eight days all blocks have
the same pulse rate, where the paper says that 2 to 5 settings were tested in each session. Blocks at 31 Hz on one day could still
be two settings.

With the draft's male added, there are 57 blocks on 18 days, or 45 blocks when only the paper's pulse
rates count, against 48 blocks in 16 sessions in the paper. Under the claim's criterion that would be
partially reproduced (the animals match, the counts do not). It rests on unpublished files that can change
and decides nothing.
''')
s=''.join(C['cell-23']['source']); a=s.index('**How the analysis'); 
put('cell-23',s[:a]+'''
**How the analysis differs from the paper's.** The paper knew its blocks and settings from the experiment.
Here they are inferred from the artifact. The cuts that find a block and assign a setting are conventions
of this notebook. The 26 blocks do not change over the cuts shown, and the settings are the same for a margin of
2, 5 or 10% on the pulse rate. A second measure, the shortest interval of the autocorrelation, gives the same settings for
cuts of 0.5 to 0.7, and at 0.8 leaves three of the 31 Hz blocks without one.

**Assumptions.** Channels chan33 to chan56 are the 24 hippocampal contacts; the artifact is at least 10 times the
quiet level on each of them in every block. The female "Dory" is the paper's EPC 2, as the draft's name for the same
recordings suggests. A day with a block is a penicillin session.

**What was found about the dataset.**

- The version the paper cites holds one of its four animals. The draft adds the other EPC animal. The GIN
  cohort is in neither.
- No file holds seizure marks, stimulation times, settings, injections or notes.
- Channels have no location or contact map, and the analog inputs are not described. Four of the five
  (ainp1, ainp2, ainp4 and ainp5) change with the stimulation, so they would help to time it.
- The recordings include stimulation the paper does not describe: three blocks at 144 pulses per s, four stretches of 11 to 28 min
  without a pause, and about 21 min of trains every 22 s with a pulse rate that changes from train to train (2020-10-30-004).
  On 10 days there is no block of the paper's design. Nothing says which recordings the paper used.
- Trains start every 10.5 s, where the paper says 5 s on and 5 s off.
- In the draft, 78 recordings are deposited twice, under two subject names.
- The dandiset's metadata does not name the paper.

**What was found about the paper.** In Table S5 the headings of the time in seizure and of the mean duration are swapped, and
the 2.20 seizures per min of EPC 1 does not fit the pooled 0.18 of Table 2; 0.22 would.
''')
rep('cell-00','| epc-sessions-blocks | counted for the one animal in the version; the claim as a whole is blocked |','| epc-sessions-blocks | blocked: one of two animals (its blocks are counted) |')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
p='entries/connolly-2024/README.md'; s=open(p).read()
def r2(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
i=s.index('The stimulation blocks can be'); j=s.index('The attempt record, with')
s=s[:i]+'''The stimulation blocks can be found from their artifacts. For the animal present there are 26, on 8 of
18 recording days, and 23 of them have the pulse rate of one of the paper's settings: 6 Full ADMES, 4 Ring
ADMES and 13 at 31 Hz. Wide Ring and Dual Ring blocks cannot be told apart without a contact map. The
paper's tables imply 21 to 25 blocks for this animal.

Checks made: sampling rate, units and channels of every file; that files do not overlap in time; the
period of the stimulation trains, searched from 9 to 12 s and compared with an analog input that pulses with the
stimulator; every other file with strong artifacts; and how the counts change with each cut.

'''+s[j:]
r2('It takes about five minutes, most of it streaming.','It took RUNTIME, most of it streaming; an earlier run on a slower connection took 30.')
open(p,'w').write(s)
E
python3 $TMPDIR/w/edit2.py
cd $TMPDIR/w; python3 - <<'E'
import json
nb=json.load(open('entries/connolly-2024/reproduce_connolly_2024.ipynb'))
print([ (c['id'],len(c['source'])) for c in nb['cells']][-8:])
E
cd ~/work/encore-registry/encore-registry; (time timeout 3500 python tools/entry.py all entries/connolly-2024) 2>&1 | tail -25; date -u
```

```
['cell-00', 'cell-02', 'cell-04', 'cell-06', 'cell-12', 'cell-19', 'cell-21', 'cell-22', 'cell-23']
[('cell-17', 24), ('cell-17b', 35), ('cell-18', 20), ('cell-19', 4), ('cell-20', 17), ('cell-21', 30), ('cell-22', 13), ('cell-23', 34)]
Installed kernelspec registry-connolly-2024 in executed/connolly-2024/.venv/share/jupyter/kernels/registry-connolly-2024
0 error(s)
pass  reproduce_connolly_2024.ipynb  (291 s)

real	5m6.502s
user	9m13.373s
sys	2m26.069s
Mon Dec 28 03:53:41 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
p='entries/connolly-2024/stimblocks.py'; s=open(p).read()
a='"trace": x[o:o + n], "channels": channels}'; assert s.count(a)==1
s=s.replace(a,'"trace": x[o:o + n], "still": x[q:q + RATE], "channels": channels}'); open(p,'w').write(s)
p='entries/connolly-2024/reproduce_connolly_2024.ipynb'; nb=json.load(open(p)); c=next(c for c in nb['cells'] if c['id']=='cell-17b'); s=''.join(c['source'])
i=s.index('print("range of each analog input'); j=s.index('print("highest range of ainp1')
s=s[:i]+'''print("\\nRange of each analog input over the blocks (lowest, highest, counts):")
for label, part in (("4 s with stimulation", blocks.trace), ("quietest 1 s between trains", blocks.still)):
    span = {a: [int(np.ptp(t[:, c.index(a)].astype(int))) for t, c in zip(part, blocks.channels)] for a in ("ainp1", "ainp2", "ainp3", "ainp4", "ainp5")}
    print("  ", label, {a: (min(v), max(v)) for a, v in span.items()})
'''+s[j:]
c['source']=s.splitlines(True); json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
p='entries/connolly-2024/README.md'; s=open(p).read(); s=s.replace('It took RUNTIME,','It took about five minutes,'); open(p,'w').write(s)
p='entries/connolly-2024/entry.yaml'; s=open(p).read()
print(s.count('runtime_minutes: 6'))
E
sed -i 's/marks, the other cohort and the rest of the/marks, the other cohort and the rest of the/' entries/connolly-2024/entry.yaml
timeout 3500 python tools/entry.py all entries/connolly-2024 2>&1 | tail -2
cat > $TMPDIR/w/show.py <<'E'
import json,sys
nb=json.load(open('executed/connolly-2024/reproduce_connolly_2024.ipynb'))
for c in nb['cells']:
    if c['id'] in sys.argv[1:]: print('==',c['id']); [print(''.join(o.get('text',[]))[:5200]) for o in c.get('outputs',[])]
E
python3 $TMPDIR/w/show.py cell-10 cell-13 cell-15 cell-16b cell-17 cell-17b | cut -c1-260
python3 $TMPDIR/w/show.py cell-14 | tail -18 | cut -c1-520; python3 $TMPDIR/w/show.py cell-20 | tail -14; date -u
```

```
1
0 error(s)
pass  reproduce_connolly_2024.ipynb  (292 s)
== cell-10
draft files of EPCNHP2: 78; same start, length and compressed size of every chunk as the Dory file of the session: 78 (2505 chunks compared)
different values among those chunk sizes: 2503 of 2505

every 8th pair, hash of all stored bytes of the traces: 10 of 10 pairs identical; 10 different hashes among them
example: sub-EPCNHP2/sub-EPCNHP2_ses-2020-08-31-001_ecephys.nwb ('2020-08-31T14:57:56.826000-04:00', 1238448) 
         sub-Dory/sub-Dory_ses-2020-08-31-001_ecephys.nwb ('2020-08-31T14:57:56.826000-04:00', 1238448)
Dory files still in the draft: 117
age given for the same recordings: Dory ['P7Y'] , EPCNHP2 ['P8Y']
Dory days without a copy: ['2020-09-14', '2020-12-07', '2020-12-21', '2021-01-04', '2021-01-20', '2021-04-12']

== cell-13
       session  best_period_s  share  share_at_10.0  train_s  train_to_train_s  ainp1_trains  ainp1_train_to_train_s  ainp1_min
2020-09-28-004           10.5   0.87           0.04     4.98             10.52           120                   10.43      20.97
2020-09-28-005           10.5   0.87           0.04     4.98             10.53           120                   10.43      20.96
2020-09-28-006           10.5   0.86           0.04     4.98             10.54           120                   10.43      21.00
2020-09-28-007           10.5   0.85           0.04     4.98             10.55           120                   10.43      21.00
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/rec.py <<'E'
import json,yaml
p='entries/connolly-2024/reproduce_connolly_2024.ipynb'; nb=json.load(open(p)); c=next(c for c in nb['cells'] if c['id']=='cell-23'); s=''.join(c['source'])
a='''Four of the five
  (ainp1, ainp2, ainp4 and ainp5) change with the stimulation, so they would help to time it.'''
assert s.count(a)==1
c['source']=s.replace(a,'''Three of the five
  (ainp1, ainp2 and ainp4) have large pulses during stimulation and none between trains, so they would help to time it.''').splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')

p='attempts/connolly-2024-01.yaml'; d=yaml.safe_load(open(p)); O={o['claim']:o for o in d['outcomes']}; F=d['findings']
e=O['epc-sessions-blocks']
e['notes']=("The claim is about two animals and the published version holds one, the EPC female (Dory, taken to be EPC 2). Her files show 26 blocks of intermittent stimulation, "
"20.1 to 21.0 min long, on 8 of 18 recording days. The search covers train periods of 9 to 12 s, and all 26 have a period of 10.5 s. The analog input ainp1, which pulses with the stimulator, "
"picks out the same 26 files, with 120 trains in each (119 in one). In 23 of the blocks, on the same 8 days, the pulse rate is that of one of the paper's settings, 6 of 7 Hz Full ADMES, 4 of 7 Hz Ring ADMES "
"and 13 at 31 Hz. Full and Ring so have at least 3 blocks each. Which of the 31 Hz blocks are Wide Ring and which Dual Ring cannot be told without a contact map, and the contact profiles do not fix the number of groups "
"(mean silhouette 0.71 to 0.74 for three to six groups). With three groups (7, 3 and 3) or four (4, 3, 3 and 3) any assignment gives both settings at least 3 blocks, and with five or six it need not. "
"The other 3 blocks have 144 pulses per s, which none of the paper's EPC settings has. Tables 2 and S5 of the paper imply a split between EPC 1 and EPC 2 of about 1 to 1 for Full and for Ring, 3 to 5 for Wide and 7 to 3 for Dual, "
"which gives EPC 2 between 21 and 25 of the 48 blocks; 23 were counted. The files do not say which days had penicillin, so the number of sessions cannot be counted, only days with a block. "
"On 3 of the 8 days all blocks have the same pulse rate, where the paper says 2 to 5 settings were tested in each session. "
"As a variant that decides nothing, the unpublished draft's EPC male has 31 blocks on 10 of 14 days, 22 of them with a pulse rate within 10% of the paper's settings (17 within 5%, as his Full ADMES blocks have 90 pulses per s and not 84). "
"The two animals together have 57 blocks on 18 days, or 45 with the paper's pulse rates, against 48 blocks in 16 sessions, which under the criterion would be partially reproduced.")
e['deviations']=[
"Blocks and settings are inferred from the stimulation artifact, as the files do not give them. The pulse rate of each setting is taken from Methods, Stimulation paradigms (\"12 ordered programs that cycled at fixed intervals over 1/7 s\", \"4 ordered programs ... over 1/7 s\", \"2 ordered programs ... over 1/31 s\").",
"The cuts that define a block (periodic share above 0.5 at a period of 9 to 12 s, for at least 15 min) and a setting (pulse rate within 10%) are conventions of this attempt. The 26 blocks are the same for shares of 0.3 to 0.7, and the settings are the same for margins of 2, 5 and 10%. A second measure, the shortest interval of the autocorrelation, gives the same settings for cuts of 0.5 to 0.7, and at 0.8 leaves three 31 Hz blocks without one.",
"Channels chan33 to chan56 are assumed to be the 24 hippocampal contacts; the files do not say. The artifact is at least 10 times the quiet level on each of them in every block.",
"Days with a block are assumed to be penicillin sessions. No file shows that penicillin was injected on a given day. The paper describes 20 min blocks only inside penicillin sessions, and 2 min blocks when the amplitude was set (Methods, Determining subject- and pattern-specific safety thresholds, and Seizure experiments)."]
F[3]['statement']=("Electrode locations are all unknown, the electrodes are in one group, and nothing maps channels to the contacts and rings of the two electrodes or says what the other channels (chan1 to chan9, ainp1 to ainp5) recorded. "
"Wide Ring and Dual Ring blocks, which share a pulse rate, cannot be told apart by name. The analog inputs ainp1, ainp2 and ainp4 have large pulses during stimulation and none between trains, so they could time the stimulation if they were described.")
F[4]['statement']=("The files do not say which recordings the paper used. Of 18 recording days 10 have no block of the paper's design. Three intermittent blocks (2021-02-17-007, 2021-03-01-003 and 2021-03-01-005) have 144 pulses per s, which is none of the paper's EPC settings. "
"Stimulation runs without a pause for 11 to 28 min in three files of 2021-02-03 and for 22 min in 2021-03-01-006. In 2020-10-30-004 trains start every 22 s for 21 min, with a pulse rate that changes from train to train between 28 and 144 per s.")
F[5]['statement']=("In the draft, 78 recordings are deposited twice, as subject Dory and as subject EPCNHP2, with the same start time, length and stored size of every chunk (2505 chunks). In the 10 pairs whose traces were read whole, all stored bytes are the same. "
"Counting subjects by name gives three animals where there are two. The copies give another age (P8Y against P7Y). Six of Dory's 18 days have no copy, three of them with stimulation blocks, so EPCNHP2 alone is incomplete. The published version has no copies.")
F[9]['statement']=("Questions for the paper's authors about the recordings. Which days were the 16 EPC penicillin sessions, and which blocks were the 48 analysed? Which of the 31 Hz blocks were Wide Ring and which Dual Ring? What was the stimulation with 144 pulses per s (2021-02-17 and 2021-03-01), and the mixed trains of 2020-10-30? "
"What do the analog inputs ainp1 to ainp5 record?")
F.append({'kind':'paper_inconsistency','statement':"In Table S5 the headings of time spent in seizure and of mean seizure duration are swapped, as the values under each fit Table 2 only under the other. The 2.20 seizures per min of EPC 1 (7 Hz Full ADMES, post) does not fit the pooled 0.18 of Table 2, where 0.22 would.",
 'about':'paper','notebook':'reproduce_connolly_2024.ipynb','output':'claim:epc-sessions-blocks'})
GIN="No GIN recordings and no seizure marks (cells 7, 8)."
T2="Cell 8 lists every dataset kind, and none holds seizure times. The claims file requires the authors' marks because the paper gives no detection rule. One of two animals is also missing."
R={
'epc-sessions-blocks':"Only one of two EPC animals is published, so 16 sessions, 2 animals and 48 blocks cannot be checked. For the female, cell 14 finds 26 blocks on 8 days, 23 with a pulse interval of a paper setting (7 Hz Full 6, 7 Hz Ring 4, 31 Hz 13). This does not contradict the paper. Full and Ring meet the minimum of 3; Wide and Dual Ring are not separated.",
'gin-sessions-blocks':"No file comes from the GIN cohort (two males, 500 Hz). Cells 3 and 7 show one female at 2000 Hz.",
'suppfig1-ring-admes-artifact-fluctuation':"The criterion needs GIN sessions, and none exist in the version or the draft.",
'table1-gin-seizure-metrics':GIN,'table2-epc-seizure-metrics':T2,
'post-stimulation-decrease-both-cohorts':"Both claims it depends on are blocked.",
'no-therapeutic-effect':"It needs the pre against stim tests of both cohorts.",
'pcn-volume':"No injection volume in any dataset or in the version metadata.",
'seizure-behaviour':"No notes or video; session descriptions are empty (cell 8).",
'fig3c-fig4c-electrode-placement':"No histology images; electrode location is \"unknown\" (cell 9)."}
res=[]
for o in d['outcomes']:
    k=o['claim']; r=R.get(k) or ("As for Table 1: "+GIN if 'gin' in k else "As for Table 2: "+T2)
    res.append({'claim':k,'agrees':True,'outcome':'blocked','reason':r,'response':'No change.'})
for r in res:
    if r['claim']=='epc-sessions-blocks': r['response']=(
"No change of outcome or counts. Problem 1, the block finder now searches every period from 9 to 12 s, with a second scan of 4 to 20 s, and the cell on the train period covers all 26 blocks. The analog input ainp1 gives the same 26 files. "
"Problem 2, 2020-10-30-004 is not a missed block, as its trains start every 22 s and change pulse rate from one to the next. Every file with over 3000 pulses is now listed with its train length and spacing. "
"Problem 3, sustained stimulation is found from the line length, which adds 2021-03-01-006 (21.6 min at 144 pulses per s). Problem 4, days with a block standing in for penicillin sessions is stated as an assumption in the notebook and the record. "
"Problem 5, the 7.0 ms blocks are measured at 144 pulses per s and their traces are plotted; what they were is a question for the authors. "
"Problem 6, the contact profiles and the silhouette for two to six groups are printed. They do not fix a number of groups, so the statement that Wide and Dual each have at least 3 blocks is now limited to three or four groups. "
"Problem 7, a setting is now assigned by the pulse rate, which does not depend on equal pulses, and the counts are given for margins of 2, 5 and 10%. Problem 8, the artifact on each of the 24 contacts is printed. "
"Problem 10, the helper now uses the start time of the series. The comparison with the split of blocks implied by Tables 2 and S5, and the plot of the analog inputs, were added.")
    if r['claim']=='pcn-volume': r['response']="No change. Problem 12, the claims file gives expected values with tolerances and no criterion, which docs/protocol.md allows (Reader, step 3)."
    if r['claim']=='table2-epc-seizure-metrics': r['response']="No change. No detector was run, as the report agrees."
d['verifications']=[{'date':'2026-12-28','kind':'agent','by':'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
'reviewed':("The first executed notebook with the conclusion cells and the summary removed, the helper module stimblocks.py and the claims file. The verifier queried the DANDI API for the file list and metadata, and tested the helpers on synthetic trains. It did not stream the raw traces. "
"Its report is transcripts/connolly-2024/verifier-1-report.md. It lists 12 problems, none of which changes an outcome. Those on epc-sessions-blocks and pcn-volume are answered there. The others are these. "
"Problem 9, that the draft's duplicates rested on one chunk per file, is answered by comparing the stored size of every chunk of all 78 pairs and all stored bytes of 10 pairs. "
"Problem 11, that the criterion of epc-sessions-blocks read literally gives not reproduced when only one animal is available, is about the wording of the criterion. The verifier found no misreading of the paper that changes how a claim is judged, so no question was put to a reader. The claim stays blocked, as the verifier also judged."),
'results':res}]
yaml.dump(d,open(p,'w'),sort_keys=False,allow_unicode=True,width=100)
E
python3 $TMPDIR/w/rec.py; git diff --stat; git diff attempts | grep '^-' | head -80 | cut -c1-110
(timeout 3500 python tools/entry.py all entries/connolly-2024 2>&1 | tail -2) & 
(ls tools/*.py; sed -n '/name:/,$p' .github/workflows/pull_request.yml 2>/dev/null | grep -n "run:" ; ls .github/workflows; grep -rhn "python tools/" .github/workflows | sort -u | head -30) & wait; date -u
```

```
attempts/connolly-2024-01.yaml                     | 226 +++++++-
 entries/connolly-2024/README.md                    |  10 +-
 .../connolly-2024/reproduce_connolly_2024.ipynb    | 293 +++++++---
 entries/connolly-2024/stimblocks.py                | 157 +++--
 tools/build_site.py                                | 645 +++++++++++++++------
 tools/site_assets/app.css                          |  38 +-
 tools/site_assets/list.js                          |  31 +-
 7 files changed, 1051 insertions(+), 349 deletions(-)
--- a/attempts/connolly-2024-01.yaml
-    18 recording days. In 23 of them, on the same 8 days, the interval between pulses is that of one of
-    the paper's settings, 6 of 7 Hz Full ADMES, 4 of 7 Hz Ring ADMES and 13 at 31 Hz. The 31 Hz blocks
-    form three groups by contact profile (7, 3 and 3 blocks); which is Wide Ring and which Dual Ring cannot
-    be told without a contact map. If the groups are the two settings, each has at least 3 blocks under
-    any assignment, so that part of the claim is consistent with the data for this animal. The other 3
-    blocks have a 7 ms interval, which none of the paper's EPC settings has. The files do not say which
-    days had penicillin, so the number of sessions cannot be counted, only days with a block. As a variant
-    that decides nothing, the unpublished draft's EPC male has 31 blocks on 10 of 14 days, 22 of them
-    with an interval of the paper's settings. The two animals together have 57 blocks on 18 days, or 45
-    with the paper's intervals, against 48 blocks in 16 sessions, which under the criterion would be partiall
-    reproduced.
[... 98 more lines not kept]
```

**Agent**

The final run passes. Last, a check of record consistency, style rules and leftover text.

**Agent calls Bash**

```bash
python tools/entry.py check entries/connolly-2024 & python tools/claims_check.py claims/connolly-2024.yaml 2>&1 | tail -2 & wait
python3 - <<'E'
import yaml,json,jsonschema,re
d=yaml.safe_load(open('attempts/connolly-2024-01.yaml'),); 
s=json.load(open('schemas/attempt.schema.json'))
print('schema errors',[e.message[:200] for e in jsonschema.Draft202012Validator(s).iter_errors(json.loads(json.dumps(d,default=str)))])
v=d['verifications'][0]['results']; print(len(v),{o['outcome'] for o in d['outcomes']},[r['claim'] for r in v]==[o['claim'] for o in d['outcomes']],len(d['findings']))
nb=json.load(open('entries/connolly-2024/reproduce_connolly_2024.ipynb')); print('outputs left',sum(len(c.get('outputs',[])) for c in nb['cells']))
for f in ['attempts/connolly-2024-01.yaml','entries/connolly-2024/README.md','entries/connolly-2024/stimblocks.py','entries/connolly-2024/reproduce_connolly_2024.ipynb']:
    print(f,re.findall(r'.{20}(?:—|\brather\b|RUNTIME).{10}',open(f).read()))
tags={t for c in nb['cells'] for t in c['metadata'].get('tags',[])}
print([f['output'] for f in d['findings'] if f.get('output') and f['output'] not in tags])
E
python3 $TMPDIR/w/show.py cell-13 cell-14 cell-16 cell-20 | grep -E "same files|blocks on|^[2-6] \[|pulse rates"; git status --short; date -u
```

```
confirmed by reading. Exits non-zero on any problem.

0 error(s)
schema errors []
20 {'blocked'} True 11
outputs left 0
attempts/connolly-2024-01.yaml []
entries/connolly-2024/README.md []
entries/connolly-2024/stimblocks.py []
entries/connolly-2024/reproduce_connolly_2024.ipynb []
[]
Files with 20 or more ainp1 trains: 26 ; the same files as the blocks: True
26 blocks on 8 of 18 recording days; 23 blocks on 8 days have the pulse rate of one of the paper's settings.
2 [10, 3] 0.53
3 [7, 3, 3] 0.71
4 [4, 3, 3, 3] 0.74
5 [4, 3, 3, 2, 1] 0.72
6 [4, 3, 2, 2, 1, 1] 0.74
EPCNHP1 (draft): 31 blocks on 10 of 14 recording days; {'31 Hz Wide or Dual Ring': 14, 'none of the four': 9, '7 Hz Full ADMES': 5, '7 Hz Ring ADMES': 3}
with a pulse rate of the paper's settings: 22 blocks on 9 days
[... 20 more lines not kept]
```

**Agent**

The round-1 revision of `connolly-2024-01` is finished, and no outcome changed: all 20 claims stay blocked as `data_missing`, as the verifier also judged. The final run of the entry passed with 0 errors in 288 s, and the attempt record matches its schema. Nothing is committed.

## Fixes to `epc-sessions-blocks`
The female's counts are the same as before: 26 blocks on 8 days, 23 of them at one of the paper's pulse rates. The evidence behind them is stronger:

- **Train period (problem 1):** the block finder now searches every period from 9 to 12 s, and all 26 blocks come out at 10.5 s. The analog input `ainp1` pulses with the stimulator and independently picks out the same 26 files.
- **2020-10-30-004 (problem 2):** this is not a missed block. Its trains start every 22 s, and the pulse rate changes from train to train.
- **Continuous stimulation (problem 3):** 2021-03-01-006 is now listed, with 21.6 min at 144 pulses per s.
- **Penicillin days (problem 4):** treating a day with a block as a penicillin session is now stated as an assumption.
- **The "7 ms" blocks (problem 5):** they run at 144 pulses per s, which is none of the paper's settings. What they were is a question for the paper's authors.
- **Wide and Dual Ring (problem 6):** I narrowed the earlier statement. Each has at least 3 blocks if the 31 Hz blocks form three or four groups, but the data do not fix the number of groups.
- **Helper code (problems 7, 8 and 10):** settings are now assigned by pulse rate, the artifact is printed for each contact, and the start time of split recordings is handled.

## Other changes
- **Draft duplicates (problem 9, rated critical):** the stored size of every chunk matches in all 78 pairs. All stored bytes match in the 10 pairs I read in full.
- **Comparison with the paper's tables:** they imply 21 to 25 blocks for this animal, and 23 were counted.
- **New finding, number 11:** two headings in Table S5 are swapped, and its value of 2.20 seizures per min does not fit Table 2.
- **Analog inputs:** I added a plot of them, as the report asked.

## Not done
- **No reader question (problems 11 and 12):** these concern how the claims file words its criteria. The verifier found no misreading of the paper that changes how a claim is judged.
- **No seizure detector:** the paper gives no detection rule, and the verifier agreed with leaving it out.
- **Duplicates not read in full:** the other 68 pairs were compared by chunk size, start time and length only.

The changes under `tools/` were there before I started, and I left them alone.

## End of run

30 turns, 31 minutes, $3.06 at API prices, result: success.
