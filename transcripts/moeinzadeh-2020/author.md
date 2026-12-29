# moeinzadeh-2020 · author · run 50690488662

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls
```

```
<persisted-output>
Output too large (49.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/112bc1e6-c3a7-4524-ae52-c38517d89b7a/tool-results/bor48g57n.txt

Preview (first 2KB):
Sun Dec 20 22:51:46 UTC 2026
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
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/112bc1e6-c3a7-4524-ae52-c38517d89b7a/tool-results/bor48g57n.txt"
}
```

```
1	Sun Dec 20 22:51:46 UTC 2026
2	# Protocol for an attempt
3	
4	Version: `pilot-20`. Record this version in the attempt's provenance.
5	
6	This is what agents, or people, do to attempt a target and deposit the
7	result. A target is a dataset in a public archive and a paper it names. How
8	each archive's datasets are named, versioned and read is in
9	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
10	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
11	
12	An attempt has three roles, each a separate run with a separate context:
13	
14	- The **reader** reads the paper and writes the claims file: every finding,
15	  and how each is to be tested, taken from the paper. A second reader checks
16	  it against the paper. Readers never see the dataset's data.
17	- The **author** tests the claims on the dataset. It reads the paper to
18	  understand the claims, but the claims file binds it: it cannot change a
19	  claim's statement, expected values or criterion. A method detail the file
20	  lacks it takes from the paper, citing the passage, and it asks a reader
[... 830 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/moeinzadeh-2020.yaml; ls paper; cat docs/archives/physionet.md; cat papers/datasets/moeinzadeh-2020.yaml; ls targets | head; grep -rl wctecgdb targets | head
```

```
<persisted-output>
Output too large (29.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/112bc1e6-c3a7-4524-ae52-c38517d89b7a/tool-results/bdlk0wi01.txt

Preview (first 2KB):
# Claims for Moeinzadeh et al. (2020), Sensors 20(11), 3275, doi:10.3390/s20113275, on PhysioNet
# wctecgdb.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-20, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC7308848, JATS
# flattened to paper/10.3390-s20113275.txt). Sections 1 to 6 (Introduction, Dataset
# Characterization, Lead's Reconstruction, Results and Discussion, Conclusions, Appendix),
# Tables 1 to 4 and the figure legends. The paper has no supplement and no separate Methods
# section; its methods are in Sections 2 to 4. No PDF was supplied, so Figures 1 to 8 were not
# seen, only their legends and the sentences that cite them. The flattened text drops the
# numbered equations. Equations (1) to (4) are stated in words in the Introduction and the
# Glossary (limb leads as differences of the RA, LA and LL potentials; WCT as the mean of the
# three; precordial Vi = UVi - WCT). The Sprague and Geers equations (Section 3) are missing
# from the text and are taken from the cited metric (refs 15, 16), as named under the open
# details below.
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/112bc1e6-c3a7-4524-ae52-c38517d89b7a/tool-results/bdlk0wi01.txt"
}
```

```
1	# Claims for Moeinzadeh et al. (2020), Sensors 20(11), 3275, doi:10.3390/s20113275, on PhysioNet
2	# wctecgdb.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
4	# 2026-12-20, protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC7308848, JATS
7	# flattened to paper/10.3390-s20113275.txt). Sections 1 to 6 (Introduction, Dataset
8	# Characterization, Lead's Reconstruction, Results and Discussion, Conclusions, Appendix),
9	# Tables 1 to 4 and the figure legends. The paper has no supplement and no separate Methods
10	# section; its methods are in Sections 2 to 4. No PDF was supplied, so Figures 1 to 8 were not
11	# seen, only their legends and the sentences that cite them. The flattened text drops the
12	# numbered equations. Equations (1) to (4) are stated in words in the Introduction and the
13	# Glossary (limb leads as differences of the RA, LA and LL potentials; WCT as the mean of the
14	# three; precordial Vi = UVi - WCT). The Sprague and Geers equations (Section 3) are missing
15	# from the text and are taken from the cited metric (refs 15, 16), as named under the open
16	# details below.
17	#
18	# Code read: the paper links no code. The authors used MATLAB (Section 2); the scripts are not
19	# given.
20	#
[... 527 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/10.3390-s20113275.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import json;d=json.load(open('targets/physionet.json'))
t=[x for x in (d if isinstance(d,list) else d.get('targets',d.get('datasets',[]))) if 'wctecgdb' in json.dumps(x)][0]
f=t.pop('files',None); print(json.dumps(t,indent=1)[:4000]); print(len(f)); print(f[:5] if isinstance(f,list) else list(f.items())[:5])
"
```

```
{
 "id": "wctecgdb",
 "name": "Wilson Central Terminal ECG Database",
 "url": "https://physionet.org/content/wctecgdb/1.0.1/",
 "doi": "10.13026/f73z-an96",
 "published_version": "1.0.1",
 "core_doi": "10.13026/2mz7-3v18",
 "versions": [
  "1.0.0",
  "1.0.1"
 ],
 "version_dois": [
  "10.13026/2mz7-3v18",
  "10.13026/wrn5-3v80",
  "10.13026/f73z-an96"
 ],
 "resource_type": "Database",
 "access_policy": "Open",
 "dua": null,
 "published": "2019-11-13",
[... 37 more lines not kept]
```

**Agent**

Paper and claims read. The dataset is 540 WFDB segments (0.32 GB). Next I'm looking at the format of an existing entry.

**Agent calls Bash**

```bash
ls -R entries/fouke-2025 | head -30; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat attempts/fouke-2025-01.yaml | head -150; wc -l attempts/fouke-2025-01.yaml
```

```
entries/fouke-2025:
README.md
entry.yaml
omr.py
reproduce_fouke_2025.ipynb
requirements.in
requirements.lock.txt
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
description: Tests the freely swimming findings of Fouke, He, Loring and Naumann (2025) on dandiset
  001453, which holds the tracking data of 25 zebrafish and 12 Danionella cerebrum larvae during the
  optomotor protocol. It compares swimming speed, turning and angular acceleration between species
  and stimuli, the response to monocular stimuli, and how steady the swimming is. The imaging and
  head-fixed tail tracking of the paper's Figures 2 to 4 are not in the dandiset.
license: Apache-2.0
notebooks:
- path: reproduce_fouke_2025.ipynb
  title: Reproducing Fouke et al. (2025) from dandiset 001453
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 150,330p attempts/fouke-2025-01.yaml; cat entries/fouke-2025/README.md | head -40; python - <<'E'
import json
nb=json.load(open('entries/fouke-2025/'+[f for f in __import__('os').listdir('entries/fouke-2025') if f.endswith('.ipynb')][0]))
for c in nb['cells'][:6]: print(c['cell_type'],c['metadata'],''.join(c['source'])[:1500],'\n----')
E
```

```
outcome: not_reproduced
  notebook: reproduce_fouke_2025.ipynb
  output: claim:fig1h-zf-higher-angular-acceleration
  notes: With angular acceleration as the Methods define it, DC are higher than ZF for all nine
    stimuli (medians 143 to 191 against 55.4 to 66.4 deg/s2, Kruskal-Wallis p below 0.05/9 for
    each), the reverse of the claim. Per-fish medians, and the files at 128 to 171 Hz alone
    (ZF 84.9, DC 178.6 deg/s2, p = 6.3e-05), give the same. The quantity Fig1-S1.ipynb computes
    gives ZF higher with p below 0.05/9 for 7 of 9 stimuli; it divides the heading change per
    frame by the file's mean frame interval, which in DC files is a median 8.73 times the frame
    interval (ZF 1.37), as DC files hold only trial frames. Part of the DC values may be tracking
    noise. In the 3 s stationary phase the DC median is 205 deg/s2, higher than the 171 during
    motion (per fish median ratio 1.24, p = 0.016), but ZF are also higher at rest (66.9 and 60.8,
    ratio 1.07, p = 0.00012), so this does not separate the species. In frames where the fish is
    still (below 1 mm/s) DC are higher than ZF (per-fish medians 72.4 and 34.9 deg/s2, Mann-Whitney
    p = 0.00014), and DC are higher in every speed band (at 5 mm/s or more, 207 and 85.8). The
    outputs cannot say whether the higher values in moving DC are noise or turning during
    continuous swimming. With the heading from the unwrapped `f0_theta` DC are higher still (218
    to 278 against ZF 61.8 to 77.3 deg/s2, 0 of 9). The reversal should not be read as evidence
    against the paper.
  deviations:
[... 296 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c README.md docs/design.md; head -c 5000 docs/design.md; ls schemas tools; python tools/entry.py --help 2>&1 | head -30
```

```
10307 README.md
14077 docs/design.md
24384 total
# Reproduction registry: design

Status: draft for discussion. "Reproduction registry" is a working name.

## Goal

Agents work through the dandisets on the DANDI Archive that have an associated
paper. For each one, an agent tries to reproduce the paper's key findings and
figures from the open data, writes the analysis as a notebook, and registers it
here. People can deposit too, but most deposits are expected to come from
agents.

This serves two purposes:

1. **Check the data.** A finding that can be reproduced shows the dandiset is
   complete and accurate enough to support it. A finding that cannot be
   reproduced, with the reason, tells the data owner and the archive what is
[... 186 more lines not kept]
```

**Agent**

Now the data. Reading RECORDS, a header, and the SHA256SUMS.

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'E'
import fsspec, hashlib
for p in ["RECORDS","patient001/seg01.hea","patient007/seg01.hea","patient008/seg01.hea"]:
    with fsspec.open("https://physionet.org/files/wctecgdb/1.0.1/"+p, block_size=2**20) as f: b=f.read()
    print(p, len(b), hashlib.sha256(b).hexdigest()[:12]); print(b.decode()[:2600] if p!="RECORDS" else b.decode()[:300]+"..."+str(b.decode().count("\n")))
E
python -c "import wfdb;print(wfdb.__version__)"
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'fsspec'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import wfdb;print(wfdb.__version__)
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'wfdb'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q dev && . dev/bin/activate && uv pip install -q wfdb fsspec aiohttp requests numpy scipy pandas matplotlib nbformat nbclient ipykernel 2>&1 | tail -3; python -c "import wfdb;print(wfdb.__version__)"
```

```
6.3.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cd $TMPDIR && python - <<'E'
import fsspec, hashlib
for p in ["RECORDS","patient001/seg01.hea","patient007/seg01.hea","patient008/seg01.hea"]:
    with fsspec.open("https://physionet.org/files/wctecgdb/1.0.1/"+p, block_size=2**20) as f: b=f.read()
    print(p, len(b), hashlib.sha256(b).hexdigest()[:12]); print(b.decode()[:2600] if p!="RECORDS" else b.decode()[:300]+"..."+str(b.decode().count("\n")))
E
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/aiohttp/connector.py", line 1322, in _wrap_create_connection
    sock = await aiohappyeyeballs.start_connection(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<6 lines>...
    )
    ^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/aiohappyeyeballs/impl.py", line 75, in start_connection
    sock = await _connect_sock(
           ^^^^^^^^^^^^^^^^^^^^
    ...<6 lines>...
    )
    ^
  File "/tmp/claude-1001/dev/lib/python3.13/site-packages/aiohappyeyeballs/impl.py", line 210, in _connect_sock
    await loop.sock_connect(sock, address)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/asyncio/selector_events.py", line 643, in sock_connect
    return await fut
           ^^^^^^^^^
asyncio.exceptions.CancelledError
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -I -m 20 https://physionet.org/files/wctecgdb/1.0.1/RECORDS | head; curl -sS -I -m 20 https://physionet-open.s3.amazonaws.com/wctecgdb/1.0.1/RECORDS | head -3
```

Result: the fetched text is not kept.

**Agent**

physionet.org times out from the sandbox while the S3 bucket answers. Checking whether the sandbox is the cause:

**Agent calls Bash**

```bash
curl -sS -I -m 20 https://physionet.org/files/wctecgdb/1.0.1/RECORDS | head -5
```

Result: the fetched text is not kept.

**Agent**

physionet.org is unreachable from this runner, sandbox or not; the S3 bucket it redirects to works. I'll point wfdb's index URL at `physionet-open` (same pinned version path) and record that.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cd $TMPDIR && python - <<'E'
import fsspec, hashlib, wfdb, time
B="https://physionet-open.s3.amazonaws.com/wctecgdb/1.0.1/"
for p in ["SHA256SUMS.txt","RECORDS","patient001/seg01.hea","patient007/seg01.hea","patient008/seg01.hea"]:
    with fsspec.open(B+p, block_size=2**20) as f: b=f.read()
    print(p, len(b), hashlib.sha256(b).hexdigest()[:12]); s=b.decode(); print(s[:2600] if p.endswith('hea') else s[:200]+"... lines "+str(s.count("\n")))
wfdb.io.download.set_db_index_url("https://physionet-open.s3.amazonaws.com/")
t=time.time(); r=wfdb.rdrecord("patient001/seg01",pn_dir="wctecgdb/1.0.1"); print(time.time()-t)
print(r.fs,r.sig_len,r.n_sig,r.sig_name,r.units,r.comments,r.adc_gain[:3],r.fmt[:3])
E
```

```
Exit code 1
SHA256SUMS.txt 93030 dccfe7fe03ea
86c0ad300f6d380591298bc03652e30b81f65954bbf22435812bcfd46812ab06 LICENSE.txt
166cdf6959e0f91d07a34cdac057217abe4a31198d22d5dac50f4b678d922506 RECORDS
314047eede6528766ffab3ef66ced89514b449608a741b8026... lines 1082
RECORDS 9180 166cdf6959e0
patient001/seg01
patient001/seg02
patient001/seg03
patient001/seg04
patient002/seg01
patient002/seg02
patient003/seg01
patient003/seg02
patient003/seg03
patient004/seg01
patient004/seg02
patient005/se... lines 540
patient001/seg01.hea 2258 0bb326aa6fff
Traceback (most recent call last):
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cd $TMPDIR && python - <<'E'
import fsspec, hashlib, wfdb, time
B="https://physionet-open.s3.amazonaws.com/wctecgdb/1.0.1/"
for p in ["patient001/seg01.hea","patient007/seg01.hea","patient008/seg02.hea"]:
    with fsspec.open(B+p, block_size=2**20) as f: b=f.read()
    print(repr(b.decode('latin-1')))
wfdb.io.download.set_db_index_url("https://physionet-open.s3.amazonaws.com/")
t=time.time(); r=wfdb.rdrecord("patient001/seg01",pn_dir="wctecgdb/1.0.1"); print(time.time()-t)
print(r.fs,r.sig_len,r.n_sig,r.sig_name,r.units,r.comments,r.adc_gain,r.fmt,r.baseline)
E
```

```
<stdin>:7: DeprecationWarning: rdrecord is deprecated; use read_record instead (see the migration guide). The legacy name will be removed in a future major release.
<stdin>:7: FutureWarning: pn_dir is deprecated; use 'https://physionet-open.s3.amazonaws.com/wctecgdb/1.0.1/patient001/seg01' as the path instead
'seg01 37 800 8001\nseg01.dat 16 36213.4604(-6137)/mV 0 0 500 -11346 0 I-Raw\nseg01.dat 16 61161.3566(21868)/mV 0 0 -1567 -2707 0 II-Raw\nseg01.dat 16 72789.2818(-1496)/mV 0 0 -348 13815 0 III-Raw\nseg01.dat 16 90823.3021(-17477)/mV 0 0 -1701 -15893 0 V1-Raw\nseg01.dat 16 38998.1778(7186)/mV 0 0 1795 26912 0 V2-Raw\nseg01.dat 16 30460.6285(-8198)/mV 0 0 1132 -21888 0 V3-Raw\nseg01.dat 16 33527.3114(-6546)/mV 0 0 -6744 -4185 0 V4-Raw\nseg01.dat 16 29657.2969(-13589)/mV 0 0 -15267 -20242 0 V5-Raw\nseg01.dat 16 38610.0719(-37908)/mV 0 0 -12636 26626 0 V6-Raw\nseg01.dat 16 12927.9198(40825)/mV 0 0 -21412 12538 0 LA-Raw\nseg01.dat 16 12319.6678(38538)/mV 0 0 -21037 8156 0 RA-Raw\nseg01.dat 16 13828.796(46584)/mV 0 0 -20869 -3707 0 LL-Raw\nseg01.dat 16 12177.8772(29801)/mV 0 0 -16150 -12113 0 UV1-Raw\nseg01.dat 16 11183.2872(30598)/mV 0 0 -18580 10826 0 UV2-Raw\nseg01.dat 16 11115.9984(27935)/mV 0 0 -19004 -8795 0 UV3-Raw\nseg01.dat 16 10673.0914(24804)/mV 0 0 -19868 -21638 0 UV4-Raw\nseg01.dat 16 9947.0183(21778)/mV 0 0 -21446 -18600 0 UV5-Raw\nseg01.dat 16 11996.5019(29380)/mV 0 0 -22493 -3822 0 UV6-Raw\nseg01.dat 16 58298.5314(-11123)/mV 0 0 -12438 -31936 0 I\nseg01.dat 16 96742.6889(-5918)/mV 0 0 -8179 13003 0 II\nseg01.dat 16 78031.5636(2215)/mV 0 0 1891 -22722 0 III\nseg01.dat 16 151511.2362(11625)/mV 0 0 13263 14255 0 V1\nseg01.dat 16 38786.7652(4425)/mV 0 0 4636 22489 0 V2\nseg01.dat 16 33592.4363(-104)/mV 0 0 -262 1642 0 V3\nseg01.dat 16 33243.0493(-5325)/mV 0 0 -5218 11483 0 V4\nseg01.dat 16 34699.2876(-11283)/mV 0 0 -10707 -18371 0 V5\nseg01.dat 16 47684.954(-17007)/mV 0 0 -17436 21824 0 V6\nseg01.dat 16 29376.5539(-18733)/mV 0 0 -16947 10541 0 LA\nseg01.d
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/dev/bin/activate && cd $TMPDIR && python - <<'E'
import fsspec, hashlib, wfdb, time, numpy as np, resource, warnings
from concurrent.futures import ThreadPoolExecutor
warnings.filterwarnings("ignore")
S3="https://physionet-open.s3.amazonaws.com/wctecgdb/"
def get(p, v="1.0.1"):
    with fsspec.open(S3+v+"/"+p, block_size=2**20) as f: return f.read()
s1=dict(l.split(" ",1)[::-1] for l in get("SHA256SUMS.txt").decode().split("\n") if l)
s0=dict(l.split(" ",1)[::-1] for l in get("SHA256SUMS.txt","1.0.0").decode().split("\n") if l)
print(len(s0),len(s1), "only0",sorted(set(s0)-set(s1))[:10],"only1",sorted(set(s1)-set(s0))[:10])
diff=[k for k in s0 if k in s1 and s0[k]!=s1[k]]; print("differ",len(diff),diff[:20])
from collections import Counter
c=Counter(s1.values()); print("dup hashes",[k for k,v in c.items() if v>1][:5])
wfdb.io.download.set_db_index_url("https://physionet-open.s3.amazonaws.com/")
recs=get("RECORDS").decode().split()
def load(r):
    h=get(r+".hea"); d=get(r+".dat")
    rec=wfdb.rdrecord(r,pn_dir="wctecgdb/1.0.1",physical=False)
    ok=np.array_equal(rec.d_signal, np.frombuffer(d,'<i2').reshape(-1,rec.n_sig))
    return r, hashlib.sha256(h).hexdigest()==s1[r+".hea"], hashlib.sha256(d).hexdigest()==s1[r+".dat"], ok
t=time.time()
with ThreadPoolExecutor(8) as ex: out=list(ex.map(load,recs[:40]))
print(time.time()-t, all(all(o[1:]) for o in out), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
```

```
Sun Dec 20 22:54:46 UTC 2026
1082 1082 only0 [] only1 []
differ 1080 ['patient085/seg04.dat', 'patient085/seg03.dat', 'patient085/seg02.hea', 'patient085/seg04.hea', 'patient085/seg02.dat', 'patient085/seg06.dat', 'patient085/seg06.hea', 'patient085/seg07.hea', 'patient085/seg07.dat', 'patient085/seg01.hea', 'patient085/seg03.hea', 'patient085/seg05.dat', 'patient085/seg08.hea', 'patient085/seg05.hea', 'patient085/seg01.dat', 'patient085/seg08.dat', 'patient068/seg09.dat', 'patient068/seg17.dat', 'patient068/seg10.dat', 'patient068/seg14.hea']
dup hashes []
1.738123893737793 True 0.14038
Shell cwd was reset to
```

**Agent**

Loading is fast (40 records in 1.7 s). Every data file differs between 1.0.0 and 1.0.1. Checking which version the paper cites and what changed:

**Agent calls Bash**

```bash
grep -n -i -E "physionet|13026|wctecgdb" paper/10.3390-s20113275.txt | head; . $TMPDIR/dev/bin/activate && cd $TMPDIR && python - <<'E'
import fsspec
S3="https://physionet-open.s3.amazonaws.com/wctecgdb/"
for v in ["1.0.0","1.0.1"]:
    with fsspec.open(S3+v+"/patient001/seg01.hea") as f: print(v, repr(f.read().decode('latin-1')[:300]), "...", repr(f.read()))
    with fsspec.open(S3+v+"/patient001/seg01.hea") as f: print(f.read().decode('latin-1')[-200:])
    for p in ["RECORDS"]:
        with fsspec.open(S3+v+"/"+p) as f: b=f.read(); print(v,p,len(b), b[:60])
E
curl -s -m 20 "https://physionet-open.s3.amazonaws.com/?list-type=2&prefix=wctecgdb/1.0.0/&delimiter=/" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n '/^## References/,$p' paper/10.3390-s20113275.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p entries/moeinzadeh-2020; date -u
```

```
Sun Dec 20 22:55:40 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "entries/moeinzadeh-2020/wct.py",
 "content": "\"\"\"Loading and measures for the Wilson Central Terminal ECG Database (PhysioNet wctecgdb).\n\nThe dataset is read at a pinned version, 1.0.1 (DOI 10.13026/f73z-an96), from PhysioNet's open\nbucket. Every record is a WFDB header (.hea) and a signal file (.dat) with 37 signals at 800 Hz:\n18 raw signals (suffix \"-Raw\"), 18 cleaned ones and the cleaned WCT. Each file is read whole into\nmemory, its SHA-256 is checked against the version's SHA256SUMS.txt, and the record is parsed with\nthe wfdb package (pn_dir=\"wctecgdb/<version>\"). Nothing is written to disk.\n\nWhere each parameter comes from:\n\n- Lead reconstruction, I = LA - RA, II = LL - RA, III = LL - LA, Vi = UVi - WCT, and the raw WCT\n  as the mean of LA-raw, RA-raw and LL-raw: the claims file (table4-correlation), from the\n  paper's Introduction and Glossary (Equations (1), (3), (4)).\n- Pearson correlation over the whole segment: the claims file (a standard choice it names).\n- Sprague and Geers metric, M = sqrt(sum p^2 / sum m^2) - 1, P = arccos(sum m p /\n  sqrt(sum m^2 sum p^2)) / pi, C = sqrt(M^2 + P^2), m recorded, p reconstructed: the claims file\n  (table4-sprague-geers), from the paper's refs 15 and 16.\n- Three beats, peak to peak, relative to lead II: the paper, Section 4, paragraph 3 (\"We measured\n  the peak to peak amplitudes of limbs' potential for three beats and reported the results in\n  respect to lead II\") and the Figure 6 legend (\"The average of three peak to peak amplitudes\").\n  The first three complete beats of a segment, and the full-cycle window from the midpoint of the\n  preceding RR interval to the midpoint of the following one: the claims file.\n- QRS window of R - 60 ms to R + 60 ms (reading (ii) of the claims file): an assumption; the\n  paper gives no QRS width. 120 ms is the usual upper limit of a normal QRS duration.\n- R peak detection on cleaned lead II (`r_peaks`): a standard choice (a band-pass 5 to 20 Hz\n  energy detector with a 250 ms refractory period), checked in the notebook against wfdb's XQRS.\n- PR baseline for the WCT polarity, the median from R - 100 ms to R - 50 ms: a standard choice.\n- P and T wave windows (`pt_waves`): standard choices, stated there; the claims file gives the\n  rule (largest deflection in lead II's P or T window above three times the SD of the WCT in the\n  TP segment).\n\"\"\"\n\nimport hashlib\nimport re\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport fsspec\nimport numpy as np\nimport wfdb\nfrom scipy import signal as sps\n\nSLUG = \"wctecgdb\"\nVERSION = \"1.0.1\"\nDOI = \"10.13026/f73z-an96\"\n# physionet.org/files/<slug>/<version>/ redirects to this bucket; the runner could not reach\n# physionet.org itself, so the bucket is read directly, at the same versioned paths.\nBUCKET = \"https://physionet-open.s3.amazonaws.com/\"\nFS = 800\n\nLIMB = [\"I\", \"II\", \"III\"]\nPRECORDIAL = [\"V1\", \"V2\", \"V3\", \"V4\", \"V5\", \"V6\"]\nLEADS = LIMB + PRECORDIAL\n\n\ndef url(path, version=VERSION):\n    return f\"{BUCKET}{SLUG}/{version}/{path}\"\n\n\ndef read_bytes(path, version=VERSION):\n    with fsspec.open(url(path, version), block_size=2**20) as f:\n        return f.read()\n\n\ndef checksums(version=VERSION):\n    \"\"\"The version's SHA256SUMS.txt as {path: sha256}, and the SHA-256 of the file itself.\"\"\"\n    raw = read_bytes(\"SHA256SUMS.txt\", version)\n    sums = {}\n    for line in raw.decode().splitlines():\n        if line.strip():\n            digest, path = line.split(\" \", 1)\n            sums[path.strip()] = digest\n    return sums, hashlib.sha256(raw).hexdigest()\n\n\ndef parse_comments(comments):\n    \"\"\"Age, sex, diagnosis and the reconstructed-precordials flag from the header comments.\"\"\"\n    out = {\"age\": None, \"sex\": None, \"diagnosis\": None, \"reconstructed\": [], \"comments\": comments}\n    for c in comments:\n        c = c.replace(\"\\xa0\", \" \").strip()\n        key, _, value = c.partition(\":\")\n        key, value = key.strip().lower(), value.strip()\n        if key == \"age\":\n            out[\"age\"] = float(value) if value else None\n        elif key == \"sex\":\n            out[\"sex\"] = value\n        elif key.startswith(\"diagnosis\"):\n            out[\"diagnosis\"] = re.sub(r\"\\s+\", \" \", value)\n        elif key.startswith(\"reconstruct\"):\n            out[\"reconstructed\"] = [s.strip() for s in value.split(\",\") if s.strip()]\n    return out\n\n\ndef _load_one(record, version, sums):\n    hea = read_bytes(record + \".hea\", version)\n    dat = read_bytes(record + \".dat\", version)\n    rec = wfdb.rdrecord(record, pn_dir=f\"{SLUG}/{version}\", physical=False)\n    d = rec.d_signal\n    same_bytes = bool(np.array_equal(d, np.frombuffer(dat, \"<i2\").reshape(-1, rec.n_sig)))\n    gain = np.asarray(rec.adc_gain, float)\n    base = np.asarray(rec.baseline, float)\n    x = ((d - base) / gain).astype(np.float32)\n    info = parse_comments(rec.comments)\n    patient, seg = record.split(\"/\")\n    return {\n        \"record\": record, \"patient\": int(patient.replace(\"patient\", \"\")),\n        \"seg\": int(seg.replace(\"seg\", \"\")), \"fs\": rec.fs, \"n\": rec.sig_len,\n        \"names\": list(rec.sig_name), \"units\": list(rec.units), \"gain\": gain, \"baseline\": base,\n        \"x\": x, \"hea_sha_ok\": hashlib.sha256(hea).hexdigest() == sums.get(record + \".hea\"),\n        \"dat_sha_ok\": hashlib.sha256(dat).hexdigest() == sums.get(record + \".dat\"),\n        \"wfdb_matches_bytes\": same_bytes,\n        \"hea_utf8\": _is_utf8(hea), **info,\n    }\n\n\ndef _is_utf8(b):\n    try:\n        b.decode(\"utf-8\")\n        return True\n    except UnicodeDecodeError:\n        return False\n\n\ndef load_all(version=VERSION, workers=8, records=None):\n    \"\"\"Every record of the version, in RECORDS order, as a list of dicts (signals in mV, float32).\"\"\"\n    wfdb.io.download.set_db_index_url(BUCKET)\n    sums, _ = checksums(version)\n    if records is None:\n        records = read_bytes(\"RECORDS\", version).decode().split()\n    with ThreadPoolExecutor(workers) as ex:\n        return list(ex.map(lambda r: _load_one(r, version, sums), records))\n\n\ndef sig(rec, name):\n    \"\"\"One signal by name; raw signals are named with \"-raw\" as in the paper, \"-Raw\" in files.\"\"\"\n    names = [n.lower() for n in rec[\"names\"]]\n    return rec[\"x\"][:, names.index(name.lower())].astype(np.float64)\n\n\ndef reconstruct(rec, lead, raw=False):\n    \"\"\"Recorded and reconstructed lead (Equations (1) and (4)); raw WCT = mean of raw limbs.\"\"\"\n    s = \"-raw\" if raw else \"\"\n    g = lambda n: sig(rec, n + s)\n    if lead == \"I\":\n        p = g(\"LA\") - g(\"RA\")\n    elif lead == \"II\":\n        p = g(\"LL\") - g(\"RA\")\n    elif lead == \"III\":\n        p = g(\"LL\") - g(\"LA\")\n    else:\n        wct = (g(\"LA\") + g(\"RA\") + g(\"LL\")) / 3 if raw else sig(rec, \"WCT\")\n        p = g(\"U\" + lead) - wct\n    return g(lead), p\n\n\ndef pearson(m, p):\n    m = m - m.mean()\n    p = p - p.mean()\n    return float((m * p).sum() / np.sqrt((m * m).sum() * (p * p).sum()))\n\n\ndef sprague_geers(m, p):\n    \"\"\"Sprague and Geers M, P, C with m the recorded and p the reconstructed signal.\"\"\"\n    smm, spp, smp = (m * m).sum(), (p * p).sum(), (m * p).sum()\n    M = np.sqrt(spp / smm) - 1\n    P = np.arccos(np.clip(smp / np.sqrt(smm * spp), -1, 1)) / np.pi\n    return float(M), float(P), float(np.sqrt(M * M + P * P))\n\n\ndef r_peaks(lead2, fs=FS):\n    \"\"\"R peaks of cleaned lead II: band-pass 5 to 20 Hz, squared derivative, 120 ms moving\n    average, peaks at least 250 ms apart above 30% of the 99th percentile; each peak is then\n    moved to the largest absolute deviation of lead II (from its median) within 80 ms.\"\"\"\n    b, a = sps.butter(2, [5 / (fs / 2), 20 / (fs / 2)], \"band\")\n    y = sps.filtfilt(b, a, lead2)\n    e = np.convolve(np.diff(y, prepend=y[0]) ** 2, np.ones(int(0.12 * fs)) / int(0.12 * fs), \"same\")\n    pk, _ = sps.find_peaks(e, distance=int(0.25 * fs), height=0.3 * np.percentile(e, 99))\n    w = int(0.08 * fs)\n    dev = np.abs(lead2 - np.median(lead2))\n    out = []\n    for k in pk:\n        lo, hi = max(0, k - w), min(len(lead2), k + w + 1)\n        out.append(lo + int(np.argmax(dev[lo:hi])))\n    return np.unique(np.array(out, int))\n\n\ndef beat_windows(r, n, kind, fs=FS, count=3):\n    \"\"\"Windows of the first `count` complete beats: 'cycle' from the midpoint of the preceding RR\n    interval to the midpoint of the following one; 'qrs' R - 60 ms to R + 60 ms. A beat is\n    complete when it has a preceding and a following R peak (and, for 'qrs', the window fits).\"\"\"\n    out = []\n    for k in range(1, len(r) - 1):\n        if kind == \"cycle\":\n            lo, hi = (r[k - 1] + r[k]) // 2, (r[k] + r[k + 1]) // 2\n        else:\n            lo, hi = r[k] - int(0.06 * fs), r[k] + int(0.06 * fs)\n        if lo >= 0 and hi < n:\n            out.append((lo, hi + 1))\n        if len(out) == count:\n            break\n    return out\n\n\ndef p2p(x, windows):\n    return np.array([x[lo:hi].max() - x[lo:hi].min() for lo, hi in windows])\n\n\ndef amplitude_ratios(rec, kind, names=(\"WCT\", \"RA\", \"LA\", \"LL\")):\n    \"\"\"Per segment: peak to peak of each signal over the first three complete beats, the ratio\n    to lead II as (x) mean over mean and (y) mean of per-beat ratios, and the absolute values.\"\"\"\n    ii = sig(rec, \"II\")\n    r = r_peaks(ii)\n    win = beat_windows(r, len(ii), kind)\n    if len(win) < 3:\n        return None\n    pii = p2p(ii, win)\n    out = {\"n_beats\": len(win), \"II_pp\": float(pii.mean())}\n    for nm in names:\n        pp = p2p(sig(rec, nm), win)\n        out[f\"{nm}_pp\"] = float(pp.mean())\n        out[f\"{nm}_x\"] = float(pp.mean() / pii.mean())\n        out[f\"{nm}_y\"] = float(np.mean(pp / pii))\n    return out\n\n\ndef wct_polarity(rec, fs=FS):\n    \"\"\"Positive and negative QRS peaks of the WCT relative to the PR baseline (median of R - 100\n    to R - 50 ms), in lead II's QRS window (R +- 60 ms), averaged over the first three complete\n    beats. Returns (positive, negative) in mV, or None when fewer than three beats.\"\"\"\n    ii, w = sig(rec, \"II\"), sig(rec, \"WCT\")\n    r = r_peaks(ii)\n    win = beat_windows(r, len(ii), \"qrs\")\n    if len(win) < 3:\n        return None\n    pos, neg = [], []\n    for lo, hi in win:\n        rr = lo + int(0.06 * fs)\n        base = np.median(w[rr - int(0.10 * fs): rr - int(0.05 * fs)])\n        seg = w[lo:hi] - base\n        pos.append(seg.max())\n        neg.append(-seg.min())\n    return float(np.mean(pos)), float(np.mean(neg))\n\n\ndef polarity_class(pos, neg, threshold):\n    \"\"\"Neutral when the smaller peak is at least `threshold` of the larger; else the larger's sign.\"\"\"\n    if min(pos, neg) >= threshold * max(pos, neg):\n        return \"neutral\"\n    return \"positive\" if pos > neg else \"negative\"\n\n\ndef pt_waves(rec, fs=FS, names=(\"WCT\", \"II\")):\n    \"\"\"P and T waves in the beat-averaged signal, aligned on lead II's R peaks (standard choices):\n    the template runs from R - 0.45 RR to R + 0.55 RR (RR the median interval); the TP segment is\n    its first 60 ms; lead II's P wave is its largest deflection from the TP mean between\n    max(R - 300 ms, TP end) and R - 80 ms, and its T wave the largest between R + 150 ms and the\n    template's end. The window of each wave is its peak +- 40 ms (P) or +- 80 ms (T). In each\n    window the largest deflection of a signal from its TP mean is compared with three times the\n    SD of the signal's template in the TP segment, and, as a variant, with three times the SD\n    across beats of the signal's mean level in the TP segment.\"\"\"\n    ii = sig(rec, \"II\")\n    r = r_peaks(ii)\n    if len(r) < 3:\n        return None\n    rr = int(np.median(np.diff(r)))\n    pre, post = int(0.45 * rr), int(0.55 * rr)\n    keep = [k for k in r if k - pre >= 0 and k + post < len(ii)]\n    if len(keep) < 2:\n        return None\n    tp = (0, int(0.06 * fs))\n    t_axis = np.arange(-pre, post)\n    p_lo = max(-int(0.30 * fs), -pre + tp[1])\n    p_hi = -int(0.08 * fs)\n    t_lo, t_hi = int(0.15 * fs), post\n    if p_lo >= p_hi or t_lo >= t_hi:\n        return None\n    out = {\"rr_ms\": rr / fs * 1000, \"beats\": len(keep)}\n    tmpl = {}\n    for nm in set(names) | {\"II\"}:\n        x = sig(rec, nm)\n        beats = np.stack([x[k - pre:k + post] for k in keep])\n        tmpl[nm] = (beats.mean(0), beats)\n    m2 = tmpl[\"II\"][0] - tmpl[\"II\"][0][tp[0]:tp[1]].mean()\n    pm = (t_axis >= p_lo) & (t_axis < p_hi)\n    tm = (t_axis >= t_lo) & (t_axis < t_hi)\n    p_peak = t_axis[pm][np.argmax(np.abs(m2[pm]))]\n    t_peak = t_axis[tm][np.argmax(np.abs(m2[tm]))]\n    pw = (t_axis >= p_peak - int(0.04 * fs)) & (t_axis <= p_peak + int(0.04 * fs))\n    tw = (t_axis >= t_peak - int(0.08 * fs)) & (t_axis <= t_peak + int(0.08 * fs))\n    out[\"p_peak_ms\"], out[\"t_peak_ms\"] = p_peak / fs * 1000, t_peak / fs * 1000\n    for nm in names:\n        m, beats = tmpl[nm]\n        base = m[tp[0]:tp[1]].mean()\n        sd_tmpl = m[tp[0]:tp[1]].std()\n        sd_beats = beats[:, tp[0]:tp[1]].mean(1).std()\n        p_def = np.abs(m[pw] - base).max()\n        t_def = np.abs(m[tw] - base).max()\n        out.update({f\"{nm}_P\": p_def, f\"{nm}_T\": t_def, f\"{nm}_sdTP\": sd_tmpl,\n                    f\"{nm}_sdTPbeats\": sd_beats})\n    return out\n"
}
```

```
File created successfully at: entries/moeinzadeh-2020/wct.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/moeinzadeh-2020 && . $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import time, resource, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, wct
t=time.time(); R=wct.load_all(); print("load",time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
df=pd.DataFrame([{k:r[k] for k in ["record","patient","seg","fs","n","age","sex","diagnosis","hea_sha_ok","dat_sha_ok","wfdb_matches_bytes","hea_utf8"]} | {"rec":",".join(r["reconstructed"]),"nsig":len(r["names"])} for r in R])
print(df[["hea_sha_ok","dat_sha_ok","wfdb_matches_bytes","hea_utf8"]].mean())
print(df.patient.nunique(), len(df), df.patient.min(), df.patient.max(), df.groupby("patient").size().agg(["min","max"]).tolist())
pp=df.groupby("patient").agg(age=("age",lambda s:s.unique().tolist()),sex=("sex",lambda s:s.unique().tolist()),dx=("diagnosis",lambda s:s.unique().tolist()))
print(pp[pp.age.map(len)>1]); print(pp[pp.sex.map(len)>1]); print(pp[pp.dx.map(len)>1])
a=df.groupby("patient").age.first(); print(a.mean(), a.std(), a.std(ddof=0), a.isna().sum())
print(df.groupby("patient").sex.first().value_counts())
print(df[df.rec!=""][["record","rec"]])
print(df.groupby("patient").diagnosis.first().value_counts().to_string())
print(set(tuple(r["names"]) for r in R).__len__(), set(r["fs"] for r in R), set(r["n"] for r in R), set(u for r in R for u in r["units"]))
E
```

```
load 21.3174250125885 0.870888 GB
hea_sha_ok            1.000000
dat_sha_ok            1.000000
wfdb_matches_bytes    1.000000
hea_utf8              0.733333
dtype: float64
92 540 1 92 [1, 31]
Empty DataFrame
Columns: [age, sex, dx]
Index: []
Empty DataFrame
Columns: [age, sex, dx]
Index: []
Empty DataFrame
Columns: [age, sex, dx]
Index: []
65.22826086956522 12.129433152070211 12.063332206813632 0
sex
M    65
F    27
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/moeinzadeh-2020 && . $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import time, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, wct
R=wct.load_all()
t=time.time()
rows=[]
for r in R:
    for raw in [False,True]:
        for L in wct.LEADS:
            m,p=wct.reconstruct(r,L,raw)
            M,P,C=wct.sprague_geers(m,p)
            rows.append(dict(patient=r["patient"],seg=r["seg"],raw=raw,lead=L,r=wct.pearson(m,p),M=M,P=P,C=C,flag=L in r["reconstructed"]))
d=pd.DataFrame(rows); print("t",time.time()-t)
for raw in [False,True]:
    x=d[d.raw==raw]
    print("raw",raw); print(x.groupby("lead")[["r","M","P","C"]].mean().T.round(4)[wct.LEADS])
    print(x.assign(aM=x.M.abs()).groupby("lead").aM.mean().round(4)[wct.LEADS].tolist())
    print(x.groupby(["patient","lead"]).r.mean().groupby("lead").mean().round(4)[wct.LEADS].tolist())
    print(x.groupby("lead").r.describe()[["min","25%","50%"]].round(4).T[wct.LEADS])
print(d[d.flag].groupby("raw")[["r","M"]].describe())
# flagged equality
for r in R:
    for L in r["reconstructed"]:
        raw=L.lower().endswith("-raw"); base=L.split("-")[0]
        m,p=wct.reconstruct(r,base,raw)
        res=1/np.array(r["gain"])[[n.lower() for n in r["names"]].index(L.lower())]
        out=[r["record"],L,np.abs(m-p).max(),res]
        if raw:
            p2=wct.sig(r,"U"+base+"-raw")-wct.sig(r,"WCT"); out.append(np.abs(m-p2).max())
        print(out)
E
```

```
Exit code 1
/bin/bash: line 1: cd: entries/moeinzadeh-2020: No such file or directory
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import time, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, wct
R=wct.load_all()
t=time.time()
rows=[]
for r in R:
    for raw in [False,True]:
        for L in wct.LEADS:
            m,p=wct.reconstruct(r,L,raw)
            M,P,C=wct.sprague_geers(m,p)
            rows.append(dict(patient=r["patient"],seg=r["seg"],raw=raw,lead=L,r=wct.pearson(m,p),M=M,P=P,C=C,flag=L in r["reconstructed"]))
d=pd.DataFrame(rows); print("t",time.time()-t)
for raw in [False,True]:
    x=d[d.raw==raw]
    print("raw",raw); print(x.groupby("lead")[["r","M","P","C"]].mean().T.round(4)[wct.LEADS])
    print(x.assign(aM=x.M.abs()).groupby("lead").aM.mean().round(4)[wct.LEADS].tolist())
    print(x.groupby(["patient","lead"]).r.mean().groupby("lead").mean().round(4)[wct.LEADS].tolist())
    print(x.groupby("lead").r.describe()[["min","25%","50%"]].round(4).T[wct.LEADS])
print(d[d.flag].groupby("raw")[["r","M"]].describe())
for r in R:
    for L in r["reconstructed"]:
        raw=L.lower().endswith("-raw"); base=L.split("-")[0]
        m,p=wct.reconstruct(r,base,raw)
        res=1/np.array(r["gain"])[[n.lower() for n in r["names"]].index(L.lower())]
        out=[r["record"],L,np.abs(m-p).max(),res]
        if raw:
            p2=wct.sig(r,"U"+base+"-raw")-wct.sig(r,"WCT"); out.append(np.abs(m-p2).max())
        print(out)
E
```

```
t 0.6805167198181152
raw False
lead       I      II     III      V1      V2      V3      V4      V5      V6
r     0.9992  0.9983  0.9986  0.7419  0.8677  0.8450  0.8314  0.8051  0.7563
M    -0.0051 -0.0040 -0.0090  0.5447  0.1800  0.2131  0.2543  0.3094  0.4303
P     0.0104  0.0132  0.0131  0.2101  0.1432  0.1598  0.1682  0.1824  0.2051
C     0.0126  0.0145  0.0169  0.6162  0.2582  0.2887  0.3303  0.3823  0.5030
[0.0063, 0.0049, 0.0091, 0.5512, 0.1956, 0.2214, 0.2608, 0.3152, 0.4352]
[0.9985, 0.9963, 0.9976, 0.7008, 0.8441, 0.8162, 0.7895, 0.7724, 0.7192]
lead       I      II     III      V1      V2      V3      V4      V5      V6
min   0.9731  0.7840  0.9373  0.1997  0.1993  0.1576  0.2283  0.1477  0.2069
25%   0.9992  0.9991  0.9986  0.5624  0.7975  0.7724  0.7443  0.7102  0.6316
50%   0.9997  0.9994  0.9994  0.8510  0.9181  0.8943  0.8876  0.8208  0.7538
raw True
lead       I      II     III      V1      V2      V3      V4      V5      V6
r     0.9762  0.9772  0.9827  0.5075  0.9721  0.9579  0.9819  0.9831  0.9058
M    -0.0427  0.4416  0.0513  0.8856  0.1421  0.3524  0.4779  0.2105  0.4216
P     0.1897  0.2475  0.1307  0.2589  0.1392  0.1439  0.2103  0.2352  0.1559
C     0.5885  0.9751  0.5397  1.1428  0.5017  0.6509  0.8465  0.7101  0.7184
[0.5252, 0.8709, 0.49, 1.0676, 0.4484, 0.6076, 0.7689, 0.6154, 0.6663]
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, wct
R=wct.load_all(records=None)
rows=[]
for r in R:
    g=lambda n: wct.sig(r,n)
    mean3=(g("LA")+g("RA")+g("LL"))/3; W=g("WCT")
    d=dict(rec=r["record"], r_wct_mean3=wct.pearson(W,mean3), sd_ratio=W.std()/mean3.std())
    for L in ["V1","V3","V6"]:
        V,U=g(L),g("U"+L)
        X=np.c_[U-U.mean(),W-W.mean()]; coef=np.linalg.lstsq(X,V-V.mean(),rcond=None)[0]
        d[L+"_a"],d[L+"_b"]=coef
        d[L+"_r_mean3"]=wct.pearson(V,U-mean3)
        d[L+"_r_rawstyle"]=None
    rows.append(d)
d=pd.DataFrame(rows); print(d.describe().round(3).T)
E
```

```
count   mean    std    min    25%    50%    75%    max
r_wct_mean3  540.0  0.613  0.250  0.084  0.403  0.623  0.839  0.995
sd_ratio     540.0  0.522  0.234  0.087  0.326  0.490  0.715  0.971
V1_a         540.0  0.579  0.311  0.015  0.302  0.653  0.843  1.081
V1_b         540.0 -0.740  0.670 -3.769 -1.168 -0.751 -0.388  1.316
V1_r_mean3   540.0  0.926  0.104  0.467  0.914  0.978  0.990  0.999
V3_a         540.0  0.710  0.234  0.042  0.570  0.739  0.908  1.058
V3_b         540.0 -1.087  0.790 -7.193 -1.292 -1.030 -0.673  1.536
V3_r_mean3   540.0  0.997  0.018  0.682  0.999  1.000  1.000  1.000
V6_a         540.0  0.579  0.274  0.033  0.376  0.552  0.823  1.005
V6_b         540.0 -0.901  0.627 -3.131 -1.218 -0.905 -0.489  0.943
V6_r_mean3   540.0  0.992  0.034  0.632  0.998  0.999  1.000  1.000
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, wct
recs=wct.read_bytes("RECORDS").decode().split()[::12]
A=wct.load_all(records=recs); B=wct.load_all("1.0.0",records=recs)
rows=[]
for a,b in zip(A,B):
    d={"rec":a["record"]}
    for v,r in [("101",a),("100",b)]:
        g=lambda n: wct.sig(r,n); m3=(g("LA")+g("RA")+g("LL"))/3; W=g("WCT")
        d[v+"_r"]=wct.pearson(W,m3)
        x=np.correlate(W-W.mean(),m3-m3.mean(),"full"); lag=np.argmax(np.abs(x))-(len(W)-1); d[v+"_lag"]=lag
        d[v+"_rV2"]=wct.pearson(g("V2"),g("UV2")-W)
        d[v+"_rV2m3"]=wct.pearson(g("V2"),g("UV2")-m3)
    for n in a["names"]:
        d["same_"+n]=wct.pearson(wct.sig(a,n),wct.sig(b,n))
    d["comments_same"]=a["comments"]==b["comments"]
    rows.append(d)
d=pd.DataFrame(rows)
print(d[[c for c in d if not c.startswith("same")]].round(3).to_string())
s=d[[c for c in d if c.startswith("same")]].min(); print(s.round(4).to_string())
E
```

```
rec  101_r  101_lag  101_rV2  101_rV2m3  100_r  100_lag  100_rV2  100_rV2m3  comments_same
0   patient001/seg01  0.464        0    0.859      1.000    1.0        0    0.999      0.999          False
1   patient005/seg02  0.835        0    0.964      0.980    1.0        0    0.974      0.974           True
2   patient007/seg02  0.878        0    1.000      0.881    1.0        0    1.000      1.000          False
3   patient013/seg03  0.375        0    0.674      0.999    1.0        0    0.999      0.999           True
4   patient017/seg01  0.334       -1    0.816      0.807    1.0        0    0.945      0.945           True
5   patient019/seg01  0.685        0    0.879      0.894    1.0        0    0.953      0.953          False
6   patient020/seg08  0.471        0    0.966      1.000    1.0        0    1.000      1.000          False
7   patient022/seg08  0.611        0    0.981      1.000    1.0        0    1.000      1.000           True
8   patient026/seg01  0.660        0    0.904      1.000    1.0        0    1.000      1.000           True
9   patient029/seg03  0.606        0    0.697      0.910    1.0        0    0.952      0.952           True
10  patient030/seg05  0.157        0    0.672      0.999    1.0        0    1.000      1.000           True
11  patient033/seg02  0.417        0    0.876      1.000    1.0        0    1.000      1.000          False
12  patient035/seg02  0.320        0    0.838      0.927    1.0        0    0.941      0.941           True
13  patient038/seg01  0.615        0    0.810      0.966    1.0        0    0.990      0.990          False
14  patient040/seg03  0.157        0    0.936      1.000    1.0        0    1.000      1.000           True
15  patient041/seg05  0.527        0    0.796      1.000    1.0        0    1.000      1.000           True
16  patient044/seg02  0.694        0    0.793      0.857    1.0        0    0.878      0.878           True
17  patient051/seg01  0.213        0    0.673      0.999    1.0        0 
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
for d in 10.13026/wrn5-3v80 10.13026/f73z-an96 10.13026/2mz7-3v18; do curl -s -m 20 "https://api.datacite.org/dois/$d" | python -c "import sys,json;a=json.load(sys.stdin)['data']['attributes'];print(a['doi'],a.get('version'),a['publicationYear'],a.get('dates'),a.get('created'),a.get('registered'),[d.get('description','')[:300] for d in a.get('descriptions',[])][:1])"; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 30 "https://archive.org/wayback/available?url=physionet.org/content/wctecgdb/1.0.1/" ; echo; curl -s -m 30 "https://archive.org/wayback/available?url=physionet.org/content/wctecgdb/"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sL -m 60 "http://web.archive.org/web/20261106155720/https://physionet.org/content/wctecgdb/1.0.1/" | python -c "
import sys,re,html
t=sys.stdin.read(); t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S); t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
for k in ['Published','Version','Release','release notes','Revision','1.0.0','1.0.1','changes','Changes']:
  for m in re.finditer(k,t): print(k,'::',t[max(0,m.start()-200):m.start()+400]); break
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -sL -m 60 "http://web.archive.org/web/20261106155720/https://physionet.org/content/wctecgdb/1.0.1/" | python -c "
import sys,re,html
t=sys.stdin.read(); t=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S); t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
i=t.find('Abstract'); print(t[i:i+6000])
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, wct
from scipy import signal as sps
recs=wct.read_bytes("RECORDS").decode().split()[::12]
A=wct.load_all(records=recs); B=wct.load_all("1.0.0",records=recs)
b,a=sps.butter(2,[1/400,40/400],"band")
f=lambda x: sps.filtfilt(b,a,x)
rows=[]
for x,y in zip(A,B):
    g=lambda r,n: wct.sig(r,n)
    m3=(g(x,"LA")+g(x,"RA")+g(x,"LL"))/3; W=g(x,"WCT"); m3raw=(g(x,"LA-raw")+g(x,"RA-raw")+g(x,"LL-raw"))/3
    m30=(g(y,"LA")+g(y,"RA")+g(y,"LL"))/3; W0=g(y,"WCT")
    rows.append(dict(rec=x["record"], r_bp=wct.pearson(f(W),f(m3)), slope=np.polyfit(f(m3),f(W),1)[0],
      r_raw=wct.pearson(f(W),f(m3raw)), r_W0=wct.pearson(f(W),f(W0)), r_m30=wct.pearson(f(W),f(m30)),
      r_m3_raw=wct.pearson(f(m3),f(m3raw)), r_LA_raw=wct.pearson(f(g(x,"LA")),f(g(x,"LA-raw"))), r_LA0_raw=wct.pearson(f(g(y,"LA")),f(g(y,"LA-raw"))),
      r_II_raw=wct.pearson(f(g(x,"II")),f(g(x,"II-raw"))), r_W_rawII=wct.pearson(f(W), f(g(x,"WCT")))))
print(pd.DataFrame(rows).describe().round(3).T)
x=A[3]; 
for n in ["LA","LA-raw","RA","WCT","UV1","II","V1"]:
    s=wct.sig(x,n); fr,P=sps.welch(s,800,nperseg=4096); print(n, s.min().round(3), s.max().round(3), "power>40Hz frac", (P[fr>40].sum()/P[fr>0.5].sum()).round(4), "50Hz", P[np.argmin(abs(fr-50))].round(8))
E
```

```
count   mean    std    min    25%    50%    75%    max
r_bp        45.0  0.674  0.256  0.091  0.500  0.775  0.880  0.998
slope       45.0  0.466  0.299  0.019  0.208  0.521  0.662  0.973
r_raw       45.0  0.227  0.256 -0.118  0.081  0.142  0.256  0.965
r_W0        45.0  0.975  0.015  0.937  0.966  0.979  0.986  0.996
r_m30       45.0  0.975  0.015  0.937  0.966  0.979  0.986  0.996
r_m3_raw    45.0  0.488  0.168  0.254  0.368  0.463  0.537  0.977
r_LA_raw    45.0  0.499  0.187  0.254  0.385  0.443  0.551  0.976
r_LA0_raw   45.0  0.289  0.240  0.044  0.125  0.219  0.317  0.894
r_II_raw    45.0  0.976  0.036  0.781  0.966  0.990  0.994  0.997
r_W_rawII   45.0  1.000  0.000  1.000  1.000  1.000  1.000  1.000
LA -0.438 1.724 power>40Hz frac 0.0875 50Hz 2.283e-05
LA-raw 4.204 8.493 power>40Hz frac 0.9976 50Hz 5.81564941
RA -0.947 1.712 power>40Hz frac 0.0115 50Hz 2.274e-05
WCT -0.199 0.141 power>40Hz frac 0.0398 50Hz 0.0
UV1 -1.187 1.939 power>40Hz frac 0.0118 50Hz 2.432e-05
II -0.153 0.871 power>40Hz frac 0.0087 50Hz 0.0
V1 -0.784 0.13 power>40Hz frac 0.0043 50Hz 0.0
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import warnings, time; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, wct, wfdb
from wfdb import processing
R=wct.load_all()
t=time.time()
first={}
for r in R:
    first.setdefault(r["patient"], r)
# detector agreement on first segments
agree=[]
t=time.time()
for p,r in list(first.items()):
    ii=wct.sig(r,"II"); a=wct.r_peaks(ii)
    try: x=processing.xqrs_detect(ii,800,verbose=False)
    except Exception as e: x=np.array([])
    m=sum(np.min(np.abs(x-k))<=0.1*800 for k in a) if len(x) else 0
    agree.append((p,len(a),len(x),m, 60/np.median(np.diff(a)/800) if len(a)>1 else np.nan))
print(time.time()-t)
ag=pd.DataFrame(agree,columns=["p","ours","xqrs","matched","hr"]); print(ag.describe().round(2)); print(ag[(ag.ours!=ag.matched)|(ag.xqrs!=ag.ours)].to_string())
E
```

```
Sun Dec 20 22:59:59 UTC 2026
0.1934511661529541
           p   ours   xqrs  matched      hr
count  92.00  92.00  92.00    92.00   92.00
mean   46.50  11.99  10.84    10.29   73.37
std    26.70   2.91   5.41     5.00   16.76
min     1.00   4.00   0.00     0.00   43.98
25%    23.75  10.00  10.00     9.75   61.38
50%    46.50  12.00  11.00    11.00   70.64
75%    69.25  13.00  13.00    13.00   80.69
max    92.00  24.00  25.00    24.00  145.02
     p  ours  xqrs  matched          hr
4    5     7     0        0   43.976180
15  16    13     0        0   80.267559
22  23     6     0        0   60.000000
23  24    10    11       10   63.492063
24  25     4    12        4   69.464544
27  28    12    25       11   70.484581
33  34    10     0        0   60.301508
34  35    10    13       10   69.767442
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import warnings, time; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, wct
from wfdb import processing
from scipy import signal as sps
def rp(lead2, fs=800):
    b, a = sps.butter(2, [5/(fs/2), 20/(fs/2)], "band")
    y = sps.filtfilt(b, a, lead2)
    e = np.convolve(np.diff(y, prepend=y[0])**2, np.ones(int(0.12*fs))/int(0.12*fs), "same")
    sec=[e[i:i+fs].max() for i in range(0,len(e)-fs+1,fs)]
    pk,_=sps.find_peaks(e, distance=int(0.25*fs), height=0.3*np.median(sec))
    w=int(0.08*fs); dev=np.abs(lead2-np.median(lead2))
    return np.unique([max(0,k-w)+int(np.argmax(dev[max(0,k-w):k+w+1])) for k in pk])
recs=wct.read_bytes("RECORDS").decode().split()
import collections
firsts=[r for i,r in enumerate(recs) if r.endswith("seg01")]
R=wct.load_all(records=firsts)
rows=[]
for r in R:
    ii=wct.sig(r,"II"); a=rp(ii); o=wct.r_peaks(ii)
    g=processing.gqrs_detect(ii,800,adc_gain=1000)  # signal in mV
    m=sum(np.min(np.abs(g-k))<=80 for k in a) if len(g) else 0
    rows.append((r["patient"],len(o),len(a),len(g),m, 60/np.median(np.diff(a)/800), np.max(np.diff(a))/np.median(np.diff(a))))
d=pd.DataFrame(rows,columns=["p","old","new","gqrs","matched","hr","maxRR/med"])
print(d.describe().round(2)); print(d[(d.new!=d.matched)|(d.gqrs!=d.new)|(d["maxRR/med"]>1.6)].to_string())
E
```

```
p    old    new   gqrs  matched      hr  maxRR/med
count  92.00  92.00  92.00  92.00    92.00   92.00      92.00
mean   46.50  11.99  12.11  10.62    10.60   73.38       1.12
std    26.70   2.91   2.78   3.13     3.14   16.76       0.21
min     1.00   4.00   7.00   4.00     4.00   43.98       1.00
25%    23.75  10.00  10.00   9.00     9.00   61.38       1.02
50%    46.50  12.00  12.00  10.00    10.00   70.64       1.03
75%    69.25  13.00  13.00  12.00    12.00   80.69       1.09
max    92.00  24.00  24.00  23.00    23.00  145.02       2.41
     p  old  new  gqrs  matched          hr  maxRR/med
0    1   10   10     9        9   60.529634   1.027743
1    2   10   10     9        9   60.301508   1.020101
2    3   12   12    11       11   74.766355   1.018692
3    4   12   12    11       11   73.059361   1.024353
4    5    7    7     6        6   43.976180   1.362345
5    6   12   12     6        6   71.005917   1.085799
6    7    9    9     8        8   50.130548   1.018277
7    8   13   13    12       12   76.494024   1.246215
8    9   10   10     9        9   59.040590   1.051661
9   10    9    9     8        8   53.571429   1.132812
[... 79 more lines not kept]
```

**Agent**

The detector agrees with wfdb's GQRS (GQRS usually skips the first beat), and the per-second threshold fixes patient 25. Updating the helper and computing the amplitude, polarity and P/T measures:

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/moeinzadeh-2020/wct.py",
 "old_string": "    average, peaks at least 250 ms apart above 30% of the 99th percentile; each peak is then\n    moved to the largest absolute deviation of lead II (from its median) within 80 ms.\"\"\"\n    b, a = sps.butter(2, [5 / (fs / 2), 20 / (fs / 2)], \"band\")\n    y = sps.filtfilt(b, a, lead2)\n    e = np.convolve(np.diff(y, prepend=y[0]) ** 2, np.ones(int(0.12 * fs)) / int(0.12 * fs), \"same\")\n    pk, _ = sps.find_peaks(e, distance=int(0.25 * fs), height=0.3 * np.percentile(e, 99))",
 "new_string": "    average, peaks at least 250 ms apart above 30% of the median of the energy's maxima over\n    each second; each peak is then moved to the largest absolute deviation of lead II (from its\n    median) within 80 ms.\"\"\"\n    b, a = sps.butter(2, [5 / (fs / 2), 20 / (fs / 2)], \"band\")\n    y = sps.filtfilt(b, a, lead2)\n    e = np.convolve(np.diff(y, prepend=y[0]) ** 2, np.ones(int(0.12 * fs)) / int(0.12 * fs), \"same\")\n    per_second = [e[i:i + fs].max() for i in range(0, len(e) - fs + 1, fs)]\n    pk, _ = sps.find_peaks(e, distance=int(0.25 * fs), height=0.3 * np.median(per_second))"
}
```

```
The file entries/moeinzadeh-2020/wct.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import warnings, time; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, wct
R=wct.load_all()
t=time.time(); rows=[]
for r in R:
    for kind in ["cycle","qrs"]:
        a=wct.amplitude_ratios(r,kind)
        if a: rows.append(dict(patient=r["patient"],seg=r["seg"],kind=kind,**a))
        else: rows.append(dict(patient=r["patient"],seg=r["seg"],kind=kind))
d=pd.DataFrame(rows); print("t",time.time()-t, d.isna().any(axis=1).sum())
exp={"WCT":(0.11,2.47,0.78),"RA":(0.01,2.7,0.88),"LA":(0.038,6.41,1.61),"LL":(0.007,1.78,0.22)}
for kind in ["cycle","qrs"]:
  x=d[d.kind==kind]
  for segr in ["first","mean"]:
    per=x[x.seg==x.groupby("patient").seg.transform("min")].set_index("patient") if segr=="first" else x.groupby("patient").mean(numeric_only=True)
    for rt in "xy":
        s=f"{kind} {segr} {rt}:"
        for nm,(lo,hi,mu) in exp.items():
            v=per[f"{nm}_{rt}"]; s+=f" {nm} [{v.min():.3f},{v.max():.2f}] {v.mean():.3f} |"
        s+=f" RA>LA {(per[f'RA_{rt}']>per[f'LA_{rt}']).sum()} | p32 WCT {per.loc[32,f'WCT_{rt}']:.2f} | p13 pp RA {per.loc[13,'RA_pp']:.3f} LA {per.loc[13,'LA_pp']:.3f} LL {per.loc[13,'LL_pp']:.3f}"
        print(s)
# variant: WCT as mean of limbs
E
```

```
t 0.7384793758392334 0
cycle first x: WCT [0.146,4.37] 0.650 | RA [0.758,4.95] 1.130 | LA [0.205,5.25] 1.495 | LL [0.098,4.90] 0.607 | RA>LA 32 | p32 WCT 0.70 | p13 pp RA 0.866 LA 0.304 LL 0.190
cycle first y: WCT [0.146,4.38] 0.651 | RA [0.757,4.97] 1.131 | LA [0.204,5.25] 1.495 | LL [0.098,4.92] 0.608 | RA>LA 32 | p32 WCT 0.70 | p13 pp RA 0.866 LA 0.304 LL 0.190
cycle mean x: WCT [0.169,4.37] 0.645 | RA [0.770,4.95] 1.113 | LA [0.244,5.48] 1.498 | LL [0.099,4.90] 0.569 | RA>LA 29 | p32 WCT 0.68 | p13 pp RA 0.878 LA 0.326 LL 0.176
cycle mean y: WCT [0.170,4.38] 0.646 | RA [0.770,4.97] 1.115 | LA [0.243,5.40] 1.501 | LL [0.100,4.92] 0.570 | RA>LA 29 | p32 WCT 0.68 | p13 pp RA 0.878 LA 0.326 LL 0.176
qrs first x: WCT [0.117,1.86] 0.536 | RA [0.740,1.69] 0.979 | LA [0.205,5.25] 1.353 | LL [0.071,1.21] 0.330 | RA>LA 37 | p32 WCT 0.67 | p13 pp RA 0.866 LA 0.300 LL 0.174
qrs first y: WCT [0.117,1.86] 0.535 | RA [0.737,1.67] 0.980 | LA [0.204,5.25] 1.352 | LL [0.071,1.21] 0.331 | RA>LA 37 | p32 WCT 0.67 | p13 pp RA 0.866 LA 0.300 LL 0.174
qrs mean x: WCT [0.133,2.01] 0.537 | RA [0.770,1.47] 0.967 | LA [0.237,5.53] 1.362 | LL [0.079,1.21] 0.314 | RA>LA 31 | p32 WCT 0.67 | p13 pp RA 0.875 LA 0.317 LL 0.142
qrs mean y: WCT [0.134,1.98] 0.538 | RA [0.770,1.47] 0.968 | LA [0.236,5.41] 1.365 | LL [0.081,1.21] 0.315 | RA>LA 31 | p32 WCT 0.67 | p13 pp RA 0.875 LA 0.317 LL 0.142
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import warnings, time; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, wct
t=time.time(); R=wct.load_all("1.0.0"); print("load",time.time()-t)
rows=[]
for r in R:
    for kind in ["cycle","qrs"]:
        a=wct.amplitude_ratios(r,kind)
        rows.append(dict(patient=r["patient"],seg=r["seg"],kind=kind,**(a or {})))
d=pd.DataFrame(rows)
exp={"WCT":(0.11,2.47,0.78),"RA":(0.01,2.7,0.88),"LA":(0.038,6.41,1.61),"LL":(0.007,1.78,0.22)}
for kind in ["cycle","qrs"]:
  x=d[d.kind==kind]
  for segr in ["first","mean"]:
    per=x[x.seg==x.groupby("patient").seg.transform("min")].set_index("patient") if segr=="first" else x.groupby("patient").mean(numeric_only=True)
    for rt in "x":
        s=f"{kind} {segr} {rt}:"
        for nm,(lo,hi,mu) in exp.items():
            v=per[f"{nm}_{rt}"]; s+=f" {nm} [{v.min():.3f},{v.max():.2f}] {v.mean():.3f} |"
        s+=f" RA>LA {(per[f'RA_{rt}']>per[f'LA_{rt}']).sum()} | p32 WCT {per.loc[32,f'WCT_{rt}']:.2f} | p13 pp RA {per.loc[13,'RA_pp']:.3f} LA {per.loc[13,'LA_pp']:.3f} LL {per.loc[13,'LL_pp']:.3f}"
        print(s)
rows=[]
for r in R:
    for raw in [False]:
        for L in wct.LEADS:
            m,p=wct.reconstruct(r,L,raw); M,P,C=wct.sprague_geers(m,p)
            rows.append(dict(patient=r["patient"],lead=L,r=wct.pearson(m,p),M=M,P=P))
c=pd.DataFrame(rows); print(c.groupby("lead")[["r","M","P"]].mean().T.round(4)[wct.LEADS]); print(c.assign(a=c.M.abs()).groupby("lead").a.mean().round(4)[wct.LEADS].tolist())
dx=pd.Series({r["patient"]:r["diagnosis"] for r in R}); print(dx.value_counts().head(8))
E
```

```
load 21.714772939682007
cycle first x: WCT [0.137,2.66] 0.641 | RA [0.601,2.70] 0.940 | LA [0.173,5.17] 1.296 | LL [0.067,2.67] 0.349 | RA>LA 37 | p32 WCT 0.70 | p13 pp RA 0.814 LA 0.270 LL 0.140
cycle mean x: WCT [0.168,2.66] 0.639 | RA [0.629,2.70] 0.934 | LA [0.202,5.56] 1.319 | LL [0.072,2.67] 0.330 | RA>LA 33 | p32 WCT 0.68 | p13 pp RA 0.815 LA 0.275 LL 0.125
qrs first x: WCT [0.119,1.93] 0.566 | RA [0.557,1.57] 0.891 | LA [0.173,5.17] 1.250 | LL [0.054,0.92] 0.218 | RA>LA 38 | p32 WCT 0.68 | p13 pp RA 0.814 LA 0.270 LL 0.135
qrs mean x: WCT [0.139,2.18] 0.571 | RA [0.567,1.30] 0.888 | LA [0.199,5.56] 1.272 | LL [0.063,0.75] 0.216 | RA>LA 34 | p32 WCT 0.68 | p13 pp RA 0.815 LA 0.275 LL 0.115
lead       I      II     III      V1      V2      V3      V4      V5      V6
r     0.9979  0.9958  0.9938  0.9901  0.9939  0.9972  0.9970  0.9970  0.9955
M    -0.0145 -0.0170 -0.0297 -0.0190 -0.0291 -0.0232 -0.0239 -0.0215 -0.0268
P     0.0181  0.0244  0.0293  0.0408  0.0226  0.0187  0.0202  0.0201  0.0221
[0.0149, 0.0179, 0.0299, 0.0217, 0.0316, 0.0234, 0.024, 0.0215, 0.027]
Non ST segment elevation myocardial infarction (NSTEMI)    22
not reported                                               10
Stable angina                                               6
Atypical chest pain                                         4
Atrial fibrillation                                         4
ST segment elevation myocardial infarction (STEMI)          4
Coronary artery disease                                     3
Ventricular tachycardia (VT)                                3
Name: count, dtype: int64
```

**Agent calls Bash**

```bash
date -u; . $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warning
import warnings, time; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, wct
recs=wct.read_bytes("RECORDS").decode().split()
pf={}
for r in recs: pf.setdefault(r.split("/")[0], r)
R=wct.load_all(records=list(pf.values()))
rows=[]
for r in R:
    pol=wct.wct_polarity(r); pt=wct.pt_waves(r)
    rows.append(dict(patient=r["patient"],dx=r["diagnosis"],pos=pol[0],neg=pol[1],**(pt or {})))
d=pd.DataFrame(rows).set_index("patient")
for th in [0.8,0.5]:
    c=d.apply(lambda s: wct.polarity_class(s.pos,s.neg,th),axis=1); print(th, c.value_counts().to_dict(), c.loc[[44,50,67]].tolist())
print(d.loc[[44,50,67],["pos","neg"]])
af=d.dx.str.contains("fibrillation|flutter|AF",case=False)
print("AF",af.sum())
for nm in ["WCT","II"]:
    P=d[f"{nm}_P"]>3*d[f"{nm}_sdTP"]; T=d[f"{nm}_T"]>3*d[f"{nm}_sdTP"]
    P2=d[f"{nm}_P"]>3*d[f"{nm}_sdTPbeats"]; T2=d[f"{nm}_T"]>3*d[f"{nm}_sdTPbeats"]
    print(nm,"P",P[~af].sum(),(~af).sum(),"T",T.sum(),len(d),"| beats-SD P",P2[~af].sum(),"T",T2.sum())
print(d[["rr_ms","beats","p_peak_ms","t_peak_ms","WCT_P","WCT_T","WCT_sdTP","WCT_sdTPbeats"]].describe().round(3))
E
```

```
Sun Dec 20 23:02:08 UTC 2026
0.8 {'positive': 56, 'negative': 29, 'neutral': 7} ['positive', 'negative', 'negative']
0.5 {'positive': 41, 'neutral': 29, 'negative': 22} ['positive', 'negative', 'negative']
              pos       neg
patient                    
44       0.732432 -0.005701
50       0.022165  0.524159
67       0.052222  0.145497
AF 15
WCT P 73 77 T 84 92 | beats-SD P 25 T 31
II P 77 77 T 92 92 | beats-SD P 71 T 80
          rr_ms   beats  p_peak_ms  ...   WCT_T  WCT_sdTP  WCT_sdTPbeats
count    92.000  92.000     92.000  ...  92.000    92.000         92.000
mean    853.859  11.359   -148.179  ...   0.065     0.007          0.052
std     170.067   2.907     38.953  ...   0.055     0.011          0.102
min     413.750   6.000   -252.500  ...   0.008     0.001          0.002
25%     743.438   9.000   -172.812  ...   0.024     0.002          0.012
50%     849.375  11.000   -152.500  ...   0.049     0.004          0.024
75%     977.500  13.000   -127.188  ...   0.085     0.007          0.052
max    1363.750  24.000    -81.250  ...   0.343     0.070          0.872
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "physionet\|names the dataset\|def check_dataset\|related" tools/entry.py | head -40; ls entries | head; ls entries | grep -i -v xxx | wc -l; grep -l physionet entries/*/entry.yaml | head
```

```
grep: tools/entry.py: No such file or directory
ls: cannot access 'entries': No such file or directory
ls: cannot access 'entries': No such file or directory
0
grep: entries/*/entry.yaml: No such file or directory
```

**Agent calls Bash**

```bash
cd  && grep -n -i "physionet\|names the dataset\|uses_data" tools/entry.py | head -40; grep -l physionet entries/*/entry.yaml | head -3
```

```
20:- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
330:        # names the datasets it is about (docs/protocol.md, the attempt record).
entries/adams-2017/entry.yaml
entries/alvarez-estevez-2022/entry.yaml
entries/bhogal-2017/entry.yaml
```

**Agent calls Bash**

```bash
cat entries/adams-2017/entry.yaml; sed -n 300,420p tools/entry.py | grep -n -i "version\|ident\|dataset" | head -30
```

```
schema_version: 1
name: adams-2017
type: reproduction
title: Detecting early Parkinson's disease from typing (Adams 2017)
description: Tests the findings of Adams (2017) on PhysioNet tappy 1.0.0, the Tappy keystroke logs
  of 217 participants with and without Parkinson's disease. It rebuilds the cohort and the analysis
  subset of Table 3, computes the 27 keystroke features of Table 4, and runs the eight-model
  ensemble under every reading of the evaluation details the paper leaves open, on the Tappy subset
  and on the independent neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd 1.0.0).
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_adams_2017.ipynb
  title: Reproducing Adams (2017) from PhysioNet tappy
  runtime_minutes: 14
helpers:
- tappy.py
related:
- id: physionet:tappy/1.0.0
  relation: uses_data
[... 34 more lines not kept]
```

**Agent**

Writing the notebook now. All measures run in under a second on the loaded data, so the full run should take about a minute plus two 22 s loads.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "import nbformat as nbf\n\ncells = []\n\n\ndef md(s, tags=None):\n    c = nbf.v4.new_markdown_cell(s.strip())\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\ndef code(s, tags=None):\n    c = nbf.v4.new_code_cell(s.strip())\n    if tags:\n        c.metadata[\"tags\"] = tags\n    cells.append(c)\n\n\nmd(r\"\"\"\n# Reproducing Moeinzadeh et al. (2020) from PhysioNet wctecgdb\n\n**Paper.** Moeinzadeh H, Gargiulo GD, et al. (2020). WCTECGdb: A 12-Lead Electrocardiography\nDataset Recorded Simultaneously with Raw Exploring Electrodes' Potential Directly Referred to the\nRight Leg. *Sensors* 20(11), 3275. [doi:10.3390/s20113275](https://doi.org/10.3390/s20113275).\nThe claims file (`claims/moeinzadeh-2020.yaml`) was written from the version of record as served by\nEurope PMC (PMC7308848), flattened from JATS; the paper has no supplement and links no code.\n\n**Dataset.** [PhysioNet wctecgdb](https://physionet.org/content/wctecgdb/1.0.1/), version 1.0.1,\nDOI [10.13026/f73z-an96](https://doi.org/10.13026/f73z-an96): 540 WFDB records (a header and a\nsignal file each), `RECORDS`, `LICENSE.txt` and `SHA256SUMS.txt`. Each file is read whole into\nmemory from PhysioNet's open bucket (`physionet-open`, the address `physionet.org/files/wctecgdb/1.0.1/`\nredirects to; physionet.org itself did not answer from the runner), checked against the version's\n`SHA256SUMS.txt` (SHA-256 of that file `dccfe7fe03ea0fc1d8517d56f3ecf99bc12b52e159993f2eb6da9473e5a7a8ff`)\nand parsed with `wfdb` (`pn_dir=\"wctecgdb/1.0.1\"`). The cell after the load prints the SHA-256 check of\nevery file read; the per-file digests are those of the version's `SHA256SUMS.txt`.\n\n**Why 1.0.1.** The paper cites no version. PhysioNet lists two: 1.0.0 (8 March 2019) and 1.0.1\n(13 November 2019), both before the paper (June 2020). 1.0.1 is the latest, and its release notes\nsay its cleaned signals use a 0.05 to 150 Hz band-pass (1.0.0: 0.05 to 20 Hz), which is the cleaning\nthe paper describes (Section 2, \"0.05-149 Hz\"). The release notes also say that 1.0.1 changed\npatient061's diagnosis from NSTEMI to SVT and added the raw reconstructed precordials. Every data\nfile differs between the two versions. Where the difference bears on a claim, 1.0.0 is read too\nand shown as a variant (section \"Version 1.0.0\"); the outcomes are judged on 1.0.1.\n\n**Claims** (`claims/moeinzadeh-2020.yaml`, 16 claims, all `data: dataset`). All are tested:\n\n| Claim | Tested |\n|---|---|\n| dataset-composition | yes |\n| table1-signals | yes |\n| table2-diagnoses | yes |\n| table3-reconstructed-precordials | yes |\n| table4-correlation | yes |\n| table4-sprague-geers | yes |\n| fig7a-wct-amplitude | yes |\n| fig7b-ra-amplitude | yes |\n| fig7c-la-amplitude | yes |\n| fig7d-ll-not-negligible | yes |\n| limb-mean-order | yes |\n| fig6-ra-above-la | yes |\n| fig5-patient13-ra-dominant | yes |\n| fig3-patient32-large-wct | yes |\n| fig4-wct-polarity | yes |\n| wct-p-and-t-waves | yes |\n\nNo analysis uses random draws, so no seed is needed. The helper `wct.py` loads the records and holds\nthe measures, each with where its parameters come from.\n\"\"\")\n\ncode(r\"\"\"\nimport resource\nimport time\nimport warnings\n\nimport matplotlib.pyplot as plt\nimport numpy as np\nimport pandas as pd\nfrom wfdb import processing\n\nimport wct\n\nwarnings.filterwarnings(\"ignore\", category=DeprecationWarning)\nwarnings.filterwarnings(\"ignore\", category=FutureWarning)\npd.set_option(\"display.width\", 220)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 200)\n\nstarted = time.time()\nSUMS, SUMS_SHA = wct.checksums()\nR = wct.load_all()\nprint(f\"PhysioNet {wct.SLUG} version {wct.VERSION} (doi {wct.DOI}): {len(R)} records loaded in \"\n      f\"{time.time() - started:.0f} s; SHA256SUMS.txt sha256 {SUMS_SHA}\")\nprint(\"peak memory so far:\", round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2), \"GB\")\n\"\"\")\n\nmd(\"## Data check\")\n\ncode(r\"\"\"\nmeta = pd.DataFrame([{k: r[k] for k in [\"record\", \"patient\", \"seg\", \"fs\", \"n\", \"age\", \"sex\", \"diagnosis\",\n                                       \"hea_sha_ok\", \"dat_sha_ok\", \"wfdb_matches_bytes\", \"hea_utf8\"]}\n                     | {\"n_signals\": len(r[\"names\"]), \"reconstructed\": \", \".join(r[\"reconstructed\"])} for r in R])\nprint(\"files listed in SHA256SUMS.txt:\", len(SUMS), \"; records in RECORDS:\", len(meta))\nprint(\"headers whose SHA-256 matches the list:\", int(meta.hea_sha_ok.sum()), \"of\", len(meta))\nprint(\"signal files whose SHA-256 matches the list:\", int(meta.dat_sha_ok.sum()), \"of\", len(meta))\nprint(\"records where wfdb's digital samples equal the checked bytes:\", int(meta.wfdb_matches_bytes.sum()), \"of\", len(meta))\nprint(\"other files listed:\", sorted(p for p in SUMS if not p.endswith((\".hea\", \".dat\"))))\nprint(\"\\nsampling rates:\", sorted(meta.fs.unique()), \"Hz; samples per record:\", sorted(meta.n.unique()),\n      \"=\", sorted(meta.n.unique())[0] / 800, \"s\")\nprint(\"signal sets:\", len({tuple(r[\"names\"]) for r in R}), \"distinct; units:\", sorted({u for r in R for u in r[\"units\"]}))\nprint(\"signal names:\", R[0][\"names\"])\nprint(\"\\npatients:\", meta.patient.nunique(), \"numbered\", meta.patient.min(), \"to\", meta.patient.max(),\n      \"; segments per patient\", meta.groupby(\"patient\").size().min(), \"to\", meta.groupby(\"patient\").size().max())\nconsistent = meta.groupby(\"patient\").agg(age=(\"age\", \"nunique\"), sex=(\"sex\", \"nunique\"), dx=(\"diagnosis\", \"nunique\"))\nprint(\"patients whose segments disagree on age, sex or diagnosis:\", int((consistent > 1).any(axis=1).sum()))\nprint(\"age range:\", meta.age.min(), \"to\", meta.age.max(), \"years; sex values:\", sorted(meta.sex.unique()))\nprint(\"header comment keys:\", sorted({c.split(':')[0].strip() for r in R for c in r[\"comments\"]}))\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\nEvery file read matches the version's checksums, and `wfdb` decodes exactly the bytes that were\nchecked. All 540 records hold the same 37 signals in mV at 800 Hz for 8001 samples (10 s), as the\npaper's Table 1 and \"ten second\" segments describe (the paper gives no sampling rate). Age, sex\nand diagnosis are constant within each patient.\n\"\"\")\n\ncode(r\"\"\"\n# Ranges of every signal used, over all records (mV).\nnames = R[0][\"names\"]\nlo = np.min([r[\"x\"].min(0) for r in R], 0)\nhi = np.max([r[\"x\"].max(0) for r in R], 0)\np2p_med = np.median([np.ptp(r[\"x\"], 0) for r in R], 0)\nrng = pd.DataFrame({\"min_mV\": lo, \"max_mV\": hi, \"median_ptp_mV\": p2p_med}, index=names).round(3)\nprint(rng.T.to_string())\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\nThe cleaned signals span a few mV, as ECG potentials in mV should. The raw signals carry DC offsets\nof several mV (the paper's Section 2 mentions large DC drifts at the unipolar potentials), so their\nranges are wider.\n\"\"\")\n\ncode(r\"\"\"\n# Cleaning (paper, Section 2: 0.05-149 Hz band-pass and a notch bank at powerline harmonics):\n# the fraction of power at 50 Hz (+-1 Hz) and above 150 Hz, raw against cleaned, on each patient's first segment.\nfrom scipy import signal as sps\nfirst = {}\nfor r in R:\n    first.setdefault(r[\"patient\"], r)\nrows = []\nfor p, r in first.items():\n    for nm in [\"II\", \"LA\", \"UV3\"]:\n        for raw in [True, False]:\n            x = wct.sig(r, nm + (\"-raw\" if raw else \"\"))\n            f, P = sps.welch(x - x.mean(), wct.FS, nperseg=4096)\n            tot = P[f > 0.5].sum()\n            rows.append({\"patient\": p, \"signal\": nm, \"raw\": raw, \"frac_50Hz\": P[(f > 49) & (f < 51)].sum() / tot,\n                         \"frac_above_150Hz\": P[f > 150].sum() / tot})\nspec = pd.DataFrame(rows).groupby([\"signal\", \"raw\"])[[\"frac_50Hz\", \"frac_above_150Hz\"]].median()\nprint(\"median over 92 patients (first segment):\")\nprint(spec.to_string(float_format=lambda v: f\"{v:.2e}\"))\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\nIn the raw limb and chest potentials most of the power is at the 50 Hz mains frequency; in the\ncleaned ones the 50 Hz share and the share above 150 Hz are orders of magnitude smaller. This is\nconsistent with the band-pass and notch cleaning the paper describes.\n\"\"\")\n\ncode(r\"\"\"\n# One clock: all 37 signals of a record are in one file at one rate. As a check that they are aligned,\n# lead II against LL - RA and V4 against UV4 - mean(LA, RA, LL) at lags of -100 to +100 ms: the\n# correlation should peak at lag 0.\ndef lag_profile(a, b, lags):\n    a = (a - a.mean()) / a.std()\n    b = (b - b.mean()) / b.std()\n    return np.array([np.mean(a[max(0, k):len(a) + min(0, k)] * b[max(0, -k):len(b) - max(0, k)]) for k in lags])\n\nlags = np.arange(-80, 81, 4)\npeak = {\"II vs LL-RA\": [], \"V4 vs UV4-mean(limbs)\": []}\nat0, at100 = [], []\nfor p, r in first.items():\n    g = lambda n: wct.sig(r, n)\n    prof = lag_profile(g(\"II\"), g(\"LL\") - g(\"RA\"), lags)\n    peak[\"II vs LL-RA\"].append(lags[np.argmax(prof)] / wct.FS * 1000)\n    at0.append(prof[lags == 0][0]); at100.append(prof[lags == 80][0])\n    prof = lag_profile(g(\"V4\"), g(\"UV4\") - (g(\"LA\") + g(\"RA\") + g(\"LL\")) / 3, lags)\n    peak[\"V4 vs UV4-mean(limbs)\"].append(lags[np.argmax(prof)] / wct.FS * 1000)\nfor k, v in peak.items():\n    print(f\"{k}: lag of the peak correlation (ms), over 92 patients: {pd.Series(v).value_counts().to_dict()}\")\nprint(f\"II vs LL-RA, median correlation at lag 0: {np.median(at0):.4f}; at +100 ms: {np.median(at100):.4f}\")\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\nThe recorded leads match their reconstruction from the potentials at lag 0 and not at 100 ms, so the\nsignals of a record share one clock. Every analysis below is within a record.\n\"\"\")\n\ncode(r\"\"\"\n# R peaks of cleaned lead II (wct.r_peaks) against wfdb's GQRS detector on each patient's first segment.\nrows = []\nfor p, r in first.items():\n    ii = wct.sig(r, \"II\")\n    ours = wct.r_peaks(ii)\n    g = processing.gqrs_detect(ii, wct.FS, adc_gain=1000)\n    matched = sum(np.min(np.abs(ours - k)) <= 0.1 * wct.FS for k in g) if len(g) else 0\n    rr = np.diff(ours) / wct.FS\n    rows.append({\"patient\": p, \"ours\": len(ours), \"gqrs\": len(g), \"gqrs_matched\": matched,\n                 \"hr_bpm\": 60 / np.median(rr), \"max_rr_over_median\": rr.max() / np.median(rr)})\ndet = pd.DataFrame(rows).set_index(\"patient\")\nprint(f\"GQRS beats matched by ours within 100 ms: {det.gqrs_matched.sum()} of {det.gqrs.sum()}\")\nprint(f\"beats found by ours: {det.ours.sum()}, by GQRS: {det.gqrs.sum()}\")\nprint(\"heart rate (bpm):\", det.hr_bpm.describe()[[\"min\", \"50%\", \"max\"]].round(1).to_dict())\nprint(\"first segments with an RR interval above 1.5 times the median (possible missed beat or pause):\",\n      det[det.max_rr_over_median > 1.5].index.tolist())\nprint(\"first segments with fewer than 5 R peaks (3 complete beats need 5):\", det[det.ours < 5].index.tolist())\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\nEvery beat GQRS finds is also found by the helper's detector, which in most segments finds one more\n(GQRS skips the first beat of the record). Heart rates are physiological. A few segments have a\nlong RR interval; the beat measures below use the first three complete beats, so a long interval\nthere widens the full-cycle window of that beat.\n\"\"\")\n\ncode(r\"\"\"\n# Recordings deposited more than once: identical signal files, and pairs of segments whose cleaned\n# lead II correlates above 0.99 at lag 0 (any two segments of the dataset).\ndat_sums = [SUMS[r[\"record\"] + \".dat\"] for r in R]\nprint(\"distinct signal-file checksums:\", len(set(dat_sums)), \"of\", len(dat_sums))\nX = np.stack([wct.sig(r, \"II\") for r in R])\nX = (X - X.mean(1, keepdims=True)) / X.std(1, keepdims=True)\nC = X @ X.T / X.shape[1]\niu = np.triu_indices(len(R), 1)\nhi_pairs = [(R[i][\"record\"], R[j][\"record\"], round(C[i, j], 4)) for i, j in zip(*iu) if C[i, j] > 0.99]\nprint(\"segment pairs with lead II correlation above 0.99:\", len(hi_pairs), hi_pairs[:10])\nprint(\"largest correlation between segments of different patients:\",\n      round(max(C[i, j] for i, j in zip(*iu) if R[i][\"patient\"] != R[j][\"patient\"]), 3))\ndel X, C\n\"\"\", tags=[\"sanity\"])\n\nmd(r\"\"\"\nNo signal file is deposited twice, and no two segments hold the same lead II trace at lag 0.\n\"\"\")\n\nmd(\"### Findings in the data\")\n\ncode(r\"\"\"\n# finding-wct-not-mean-of-limbs: in 1.0.1 the WCT signal is not the mean of the LA, RA and LL signals stored\n# beside it, while V1:V6 equal UV1:UV6 minus that mean.\nrows = []\nfor r in R:\n    g = lambda n: wct.sig(r, n)\n    mean3 = (g(\"LA\") + g(\"RA\") + g(\"LL\")) / 3\n    row = {\"record\": r[\"record\"], \"r(WCT, mean of LA RA LL)\": wct.pearson(g(\"WCT\"), mean3),\n           \"SD(WCT)/SD(mean)\": g(\"WCT\").std() / mean3.std()}\n    for L in [\"V1\", \"V4\", \"V6\"]:\n        if L not in r[\"reconstructed\"]:\n            row[f\"r({L}, U{L}-mean)\"] = wct.pearson(g(L), g(\"U\" + L) - mean3)\n            row[f\"r({L}, U{L}-WCT)\"] = wct.pearson(g(L), g(\"U\" + L) - g(\"WCT\"))\n    rows.append(row)\nfw = pd.DataFrame(rows)\nprint(\"over the 540 records of version 1.0.1 (median, 5th and 95th percentile):\")\nprint(fw.drop(columns=\"record\").quantile([0.05, 0.5, 0.95]).round(3).to_string())\nprint(\"records with r(WCT, mean) below 0.9:\", int((fw.iloc[:, 1] < 0.9).sum()), \"of\", len(fw))\n\"\"\", tags=[\"finding-wct-not-mean-of-limbs\"])\n\ncode(r\"\"\"\n# finding-header-encoding: header comments with bytes that are not UTF-8.\nbad = meta[~meta.hea_utf8]\nprint(\"headers that are not valid UTF-8:\", len(bad), \"of\", len(meta), \"; patients:\", bad.patient.nunique())\nraw_hdr = wct.read_bytes(bad.record.iloc[0] + \".hea\")\ni = raw_hdr.find(b\"\\xa0\")\nprint(bad.record.iloc[0], \"bytes around the first invalid byte:\", raw_hdr[i - 20:i + 20])\n\"\"\", tags=[\"finding-header-encoding\"])\n\nmd(r\"\"\"\nThe WCT signal of version 1.0.1 is not the average of the limb potentials stored with it\n(median correlation printed above), though the paper and the project page define it as that\naverage (Equation (3)), while the recorded precordials V1 to V6 equal UVi minus that average to\na correlation near 1. Version 1.0.0 is checked in the next section. About a quarter of the\nheaders hold a Latin-1 no-break space (byte 0xA0) in the diagnosis, which is not valid UTF-8.\n\"\"\")\n\nmd(r\"\"\"\n### Version 1.0.0\n\nThe same measures on version 1.0.0, read the same way (its own `SHA256SUMS.txt`), to show where the\nversions differ in what the claims use. Only per-record summaries are kept.\n\"\"\")\n\ncode(r\"\"\"\nstarted = time.time()\nSUMS0, SUMS0_SHA = wct.checksums(\"1.0.0\")\nR0 = wct.load_all(\"1.0.0\")\nprint(f\"version 1.0.0: {len(R0)} records in {time.time() - started:.0f} s; SHA256SUMS.txt sha256 {SUMS0_SHA}; \"\n      f\"headers and signal files matching its list: {sum(r['hea_sha_ok'] for r in R0)}, {sum(r['dat_sha_ok'] for r in R0)}\")\nassert [r[\"record\"] for r in R0] == [r[\"record\"] for r in R]\nsame = pd.DataFrame([{n: wct.pearson(wct.sig(a, n), wct.sig(b, n)) for n in a[\"names\"]} for a, b in zip(R, R0)])\nprint(\"\\ncorrelation of each signal between the versions, 5th percentile and median over records:\")\nprint(same.quantile([0.05, 0.5]).round(3).T.to_string())\nprint(\"\\nr(WCT, mean of LA RA LL) in 1.0.0, 5th percentile and median:\",\n      np.round(np.quantile([wct.pearson(wct.sig(r, \"WCT\"), (wct.sig(r, \"LA\") + wct.sig(r, \"RA\") + wct.sig(r, \"LL\")) / 3) for r in R0], [0.05, 0.5]), 4))\nfrom scipy import signal as sps\nb, a = sps.butter(2, [1 / 400, 40 / 400], \"band\")\nbp = lambda x: sps.filtfilt(b, a, x)\nr_old = [wct.pearson(bp(wct.sig(x, \"WCT\")), bp(wct.sig(y, \"WCT\"))) for x, y in zip(R, R0)]\nr_lim = [wct.pearson(bp(wct.sig(x, \"WCT\")), bp((wct.sig(x, \"LA\") + wct.sig(x, \"RA\") + wct.sig(x, \"LL\")) / 3)) for x in R]\nprint(\"1-40 Hz band: r(WCT 1.0.1, WCT 1.0.0) median\", round(np.median(r_old), 3),\n      \"; r(WCT 1.0.1, mean of 1.0.1 limbs) median\", round(np.median(r_lim), 3))\ndx_changed = [(x[\"record\"], y[\"diagnosis\"], x[\"diagnosis\"]) for x, y in zip(R, R0) if x[\"diagnosis\"] != y[\"diagnosis\"]]\nprint(\"\\nrecords whose diagnosis differs (1.0.0 -> 1.0.1):\", len(dx_changed), sorted({(d[0].split('/')[0], d[1], d[2]) for d in dx_changed}))\nrc_changed = [(x[\"record\"], y[\"reconstructed\"], x[\"reconstructed\"]) for x, y in zip(R, R0) if x[\"reconstructed\"] != y[\"reconstructed\"]]\nprint(\"records whose reconstructed-precordials flag differs:\", rc_changed)\n\"\"\", tags=[\"finding-wct-not-mean-of-limbs-versions\"])\n\nmd(r\"\"\"\nThe raw signals are the same in both versions (except V2-raw where 1.0.1 added the reconstructed\nraw leads); every cleaned signal differs, the limb and chest potentials most. In 1.0.0 the WCT is\nthe mean of the limb potentials; in 1.0.1 it is not, and in the 1 to 40 Hz band it follows the\n1.0.0 WCT more closely than the mean of the 1.0.1 limbs.\n\"\"\")\n\nmd(r\"\"\"\n## dataset-composition\n\n> The dataset holds 540 ten-second segments from 92 patients, 27 of them female, with 1 to 31\n> segments per patient and a mean age of 65.23 years (SD 12.12).\n\nCriterion: counts from the records and their headers; age and gender once per patient; SD as\n(a) sample or (b) population SD.\n\"\"\")\n\ncode(r\"\"\"\nper_patient = meta.groupby(\"patient\").agg(age=(\"age\", \"first\"), sex=(\"sex\", \"first\"), n_seg=(\"seg\", \"size\"),\n                                          diagnosis=(\"diagnosis\", \"first\"))\ncomp = pd.DataFrame([\n    (\"patients\", per_patient.shape[0], 92, 0),\n    (\"segments\", len(meta), 540, 0),\n    (\"female patients\", int((per_patient.sex == \"F\").sum()), 27, 0),\n    (\"fewest segments per patient\", per_patient.n_seg.min(), 1, 0),\n    (\"most segments per patient\", per_patient.n_seg.max(), 31, 0),\n    (\"mean age\", per_patient.age.mean(), 65.23, 0.5),\n    (\"SD of age (a, sample)\", per_patient.age.std(ddof=1), 12.12, 1.212),\n    (\"SD of age (b, population)\", per_patient.age.std(ddof=0), 12.12, 1.212),\n], columns=[\"quantity\", \"measured\", \"paper\", \"tolerance\"])\ncomp[\"within\"] = (comp.measured - comp.paper).abs() <= comp.tolerance + 1e-9\nprint(comp.round(3).to_string(index=False))\nprint(\"\\nsex counts:\", per_patient.sex.value_counts().to_dict(), \"; patients with no age:\", int(per_patient.age.isna().sum()))\n\"\"\", tags=[\"claim:dataset-composition\"])\n\nmd(r\"\"\"\n**Result: reproduced.** 92 patients, 540 segments, 27 women, 1 to 31 segments per patient, mean age\n65.23 years and SD 12.13 (sample) or 12.06 (population), all within tolerance.\n\"\"\")\n\nmd(r\"\"\"\n## table1-signals\n\n> Each segment holds raw and cleaned limb leads I, II, III, precordial leads V1 to V6, limb\n> potentials LA, RA, LL and chest potentials UV1 to UV6, plus the WCT in cleaned form only, with age,\n> gender and diagnosis in the header.\n\nCriterion: every one of the 540 segments holds the 37 signals of Table 1 (18 cleaned, 18 raw, and\nthe cleaned WCT) and its header gives age, gender and diagnosis.\n\"\"\")\n\ncode(r\"\"\"\nbase18 = [\"I\", \"II\", \"III\"] + [f\"V{i}\" for i in range(1, 7)] + [\"LA\", \"RA\", \"LL\"] + [f\"UV{i}\" for i in range(1, 7)]\ntable1 = set(base18) | {n + \"-raw\" for n in base18} | {\"WCT\"}\nmissing = {r[\"record\"]: sorted(table1 - {n.lower() for n in r[\"names\"]} - set()) for r in R}\nlow = {n.lower() for n in table1}\nmissing = {r[\"record\"]: sorted(low - {n.lower() for n in r[\"names\"]}) for r in R}\nextra = {r[\"record\"]: sorted({n.lower() for n in r[\"names\"]} - low) for r in R}\nprint(\"Table 1 signals:\", len(table1), \"(18 cleaned, 18 raw, WCT)\")\nprint(\"records missing a Table 1 signal:\", sum(bool(v) for v in missing.values()), \"; with a signal not in Table 1:\",\n      sum(bool(v) for v in extra.values()))\nprint(\"records with a raw WCT:\", sum(\"wct-raw\" in {n.lower() for n in r[\"names\"]} for r in R))\nprint(\"headers with age:\", int(meta.age.notna().sum()), \"; with sex:\", int(meta.sex.notna().sum()),\n      \"; with a diagnosis:\", int(meta.diagnosis.notna().sum()), \"of\", len(meta))\nprint(\"raw signals are named with '-Raw' in the files, e.g.\", [n for n in R[0][\"names\"] if n.endswith(\"Raw\")][:2])\n\"\"\", tags=[\"claim:table1-signals\"])\n\nmd(r\"\"\"\n**Result: reproduced.** All 540 records hold the 37 signals of Table 1 (no raw WCT) and nothing else,\nand every header gives age, sex and diagnosis. The raw suffix is written \"-Raw\" in the files where the\npaper writes \"-raw\".\n\"\"\")\n\nmd(r\"\"\"\n## table2-diagnoses\n\n> The patients' diagnoses are those of Table 2, with NSTEMI the most common (23 patients) and no\n> diagnosis for 10 patients.\n\nCriterion: one diagnosis per patient from the headers; reproduced when every one of the 32 rows of\nTable 2 matches; partially when NSTEMI 23, atrial fibrillation 9, stable angina 7 and not reported\n10 match but other rows differ. Spelling differences are not differences.\n\nThe headers hold 43 distinct labels for Table 2's 32 rows. Two readings of how a header label maps\nto a row are run: (s) spelling only (case, spacing, punctuation and evident typing errors such as\n\"Atypica\", \"Cardic\", \"Myocaridal infarctoin\"; a label that adds a second diagnosis or a detail stays\napart), and (g) grouped, where a label that extends a row's name is counted in that row (for\nexample \"Atrial fibrillation with rapid ventricular response\" in atrial fibrillation), which is how\nthe 43 labels can fold into 32 rows. The table's rows and counts are the paper's.\n\"\"\")\n\ncode(r\"\"\"\nTABLE2 = {  # the paper's Table 2: row -> count\n    \"Angina\": 1, \"Non-ST segment elevation myocardial infarction (NSTEMI)\": 23, \"Atrial fibrillation\": 9,\n    \"Pulmonary embolism-Atrial fibrillation\": 1, \"Atrial flutter\": 1, \"Pulmonary embolism\": 1,\n    \"Atypical chest pain\": 5, \"Rapid atrial fibrillation with new cardiomyopathy\": 1, \"Cardiomyopathy\": 1,\n    \"Rapid atrial fibrillation-pericarditis\": 1, \"Chest pain\": 1, \"Severe Mitral Stenosis\": 1,\n    \"Complete Heart block\": 1, \"Sinus bradycardia\": 2, \"Congestive cardiac failure (CHF) exacerbation\": 1,\n    \"Slow atrial fibrillation\": 1, \"Congestive cardiac failure (CCF)\": 1,\n    \"ST segment elevation myocardial infarction (STEMI)\": 4, \"Coronary artery disease\": 3, \"Stable angina\": 7,\n    \"Epigastric pain\": 1, \"Supraventricular tachycardia (SVT)\": 2, \"Fall secondary to alcohol intoxication\": 1,\n    \"Syncope\": 3, \"Gastritis (non-cardiac chest pain)\": 1, \"Unstable angina\": 1,\n    \"Hypertrophic obstructive cardiomyopathy\": 1, \"Urosepsis\": 1,\n    \"Inferior ST segment elevation myocardial infarction (STEMI)\": 1, \"Ventricular tachycardia (VT)\": 3,\n    \"Myocardial infarction-Type 2\": 1, \"Not reported\": 10}\nprint(\"Table 2 rows:\", len(TABLE2), \"; total:\", sum(TABLE2.values()))\n\n# Spelling-only map (s): header label -> Table 2 row, for labels that name the same diagnosis.\nSPELLING = {\n    \"Non ST segment elevation myocardial infarction (NSTEMI)\": \"Non-ST segment elevation myocardial infarction (NSTEMI)\",\n    \"not reported\": \"Not reported\", \"Stable angina\": \"Stable angina\", \"Atypical chest pain\": \"Atypical chest pain\",\n    \"Atypica chest pain\": \"Atypical chest pain\", \"Atrial fibrillation\": \"Atrial fibrillation\",\n    \"ST segment elevation myocardial infarction (STEMI)\": \"ST segment elevation myocardial infarction (STEMI)\",\n    \"Coronary artery disease\": \"Coronary artery disease\", \"Ventricular tachycardia (VT)\": \"Ventricular tachycardia (VT)\",\n    \"Supraventricular tachycardia (SVT)\": \"Supraventricular tachycardia (SVT)\", \"sinus bradycardia\": \"Sinus bradycardia\",\n    \"Sinus bradycardia\": \"Sinus bradycardia\", \"Gastritis (non cardiac chest pain)\": \"Gastritis (non-cardiac chest pain)\",\n    \"Angina\": \"Angina\", \"Inferior STEMI (ST segment elevation myocardial infarction)\": \"Inferior ST segment elevation myocardial infarction (STEMI)\",\n    \"Congestive Cardic failure (CCF)\": \"Congestive cardiac failure (CCF)\", \"Chest pain\": \"Chest pain\",\n    \"Cardiomyopathy\": \"Cardiomyopathy\", \"Rapid atrial fibrillation with new cardiomyopathy\": \"Rapid atrial fibrillation with new cardiomyopathy\",\n    \"Type 2 Myocaridal infarctoin\": \"Myocardial infarction-Type 2\",\n    \"Pulmonary embolism-Atrial fibrillation\": \"Pulmonary embolism-Atrial fibrillation\", \"Atrial flutter\": \"Atrial flutter\",\n    \"Unstable angina\": \"Unstable angina\", \"Pulmonary embolism.\": \"Pulmonary embolism\", \"Urosepsis\": \"Urosepsis\",\n    \"Fall secondary to alcohol intoxication\": \"Fall secondary to alcohol intoxication\", \"Complete Heart block\": \"Complete Heart block\",\n    \"Rapid Atrial fibrillation - pericarditis\": \"Rapid atrial fibrillation-pericarditis\", \"Epigastric pain\": \"Epigastric pain\",\n    \"Severe Mitral Stenosis\": \"Severe Mitral Stenosis\", \"Slow AF\": \"Slow atrial fibrillation\",\n    \"Congestive cardiac failure (CHF) exacerbation\": \"Congestive cardiac failure (CHF) exacerbation\",\n    \"Hypertrophic obstructive cardiomyopathy\": \"Hypertrophic obstructive cardiomyopathy\",\n}\n# Grouped map (g): labels that extend a row's name are counted in that row.\nGROUPED = dict(SPELLING) | {\n    \"Atrial fibrillation with rapid ventricular response\": \"Atrial fibrillation\",\n    \"Atrial fibrillation with tachy-brady syndrome-pericarditis\": \"Atrial fibrillation\",\n    \"Atrial fibrillation-heart failure\": \"Atrial fibrillation\",\n    \"Atrial fibrillation-cardiomyopathy\": \"Atrial fibrillation\",\n    \"Stable angina underwent PCI (Percutaneous Coronary Intervention )\": \"Stable angina\",\n    \"Non ST segment elevation myocardial infarction (NSTEMI)- rapid Atrial fibrillation\": \"Non-ST segment elevation myocardial infarction (NSTEMI)\",\n    \"Syncope unknown cause\": \"Syncope\", \"Syncope - Undetermined cause\": \"Syncope\", \"Syncope-cardiomyopathy\": \"Syncope\",\n    \"Supraventricular tachycardia (SVT): Atrioventricular nodal reentry tachycardia (AVNRT)\": \"Supraventricular tachycardia (SVT)\",\n}\n\ndef table2_counts(dx):\n    out = {}\n    for name, mapping in [(\"s\", SPELLING), (\"g\", GROUPED)]:\n        rows = dx.map(lambda d: mapping.get(d, \"[no row] \" + d))\n        out[name] = rows.value_counts()\n    return out\n\ndef compare(dx, label):\n    counts = table2_counts(dx)\n    t = pd.DataFrame({\"paper\": pd.Series(TABLE2)})\n    for k, v in counts.items():\n        t[f\"{label}_{k}\"] = v.reindex(t.index).fillna(0).astype(int)\n    unmatched = {k: v[v.index.str.startswith(\"[no row]\")] for k, v in counts.items()}\n    return t, unmatched\n\ndx101 = per_patient.diagnosis\nprint(\"distinct header labels (one per patient):\", dx101.nunique())\nt101, un101 = compare(dx101, \"v1.0.1\")\ndx100 = pd.Series({r[\"patient\"]: r[\"diagnosis\"] for r in R0}).groupby(level=0).first()\nt100, un100 = compare(dx100, \"v1.0.0\")\ntab = t101.join(t100.drop(columns=\"paper\"))\nprint(tab.to_string())\nfor name, t in [(\"1.0.1\", t101), (\"1.0.0\", t100)]:\n    for k in [\"s\", \"g\"]:\n        col = f\"v{name}_{k}\"\n        diff = t[t[col] != t.paper]\n        four = t.loc[[\"Non-ST segment elevation myocardial infarction (NSTEMI)\", \"Atrial fibrillation\", \"Stable angina\", \"Not reported\"]]\n        print(f\"\\n{name} reading ({k}): rows matching {int((t[col] == t.paper).sum())} of 32; four listed values match: \"\n              f\"{bool((four[col] == four.paper).all())}; differing rows: {diff[[col, 'paper']].to_dict('index')}\")\nprint(\"\\nheader labels with no row under (s), version 1.0.1:\", un101[\"s\"].to_dict())\nprint(\"header labels with no row under (g), version 1.0.1:\", un101[\"g\"].to_dict())\n\"\"\", tags=[\"claim:table2-diagnoses\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** In version 1.0.1, under the grouped reading (g), 30 of the 32 rows of\nTable 2 match, but NSTEMI has 22 patients against the table's 23 and SVT 3 against 2; under the\nspelling-only reading (s) NSTEMI has 21, atrial fibrillation 4 and stable angina 6, and ten header\nlabels have no row of their own. Not reported (10) matches in both. In version 1.0.0, read the\ngrouped way, all 32 rows match: the difference is patient061, whose diagnosis 1.0.1 changed from\nNSTEMI to SVT, so the table was drawn from the earlier version's headers.\n\"\"\")\n\nmd(r\"\"\"\n## table3-reconstructed-precordials\n\n> Precordial leads were synthesized from UVi minus WCT in 8 segments of 5 patients, as listed in\n> Table 3, and flagged in the header.\n\nCriterion: the header flag appears on exactly the segments and leads of Table 3, and the flagged\nleads equal UVi - WCT to within the signal's resolution; for a flagged raw lead, UVi-raw minus (a)\nthe cleaned WCT or (b) the mean of LA-raw, RA-raw and LL-raw. The flags decide the outcome.\n\"\"\")\n\ncode(r\"\"\"\nTABLE3 = {\"patient007/seg01\": [\"V2\", \"V2-raw\"], \"patient007/seg02\": [\"V2\", \"V2-raw\"], \"patient007/seg03\": [\"V1\", \"V1-raw\"],\n          \"patient008/seg01\": [\"V1\", \"V2\", \"V1-raw\", \"V2-raw\"], \"patient008/seg02\": [\"V1\", \"V2\", \"V1-raw\", \"V2-raw\"],\n          \"patient010/seg01\": [\"V2\", \"V2-raw\"], \"patient014/seg01\": [\"V2\", \"V2-raw\"], \"patient031/seg01\": [\"V2\", \"V2-raw\"]}\nflags = {r[\"record\"]: sorted(s.lower() for s in r[\"reconstructed\"]) for r in R if r[\"reconstructed\"]}\nprint(\"flagged segments:\", len(flags), \"; patients:\", len({k.split('/')[0] for k in flags}))\nprint(\"flags equal Table 3 (segments and leads):\", flags == {k: sorted(s.lower() for s in v) for k, v in TABLE3.items()})\nrows = []\nfor r in R:\n    for L in r[\"reconstructed\"]:\n        raw = L.lower().endswith(\"-raw\")\n        lead = L.split(\"-\")[0]\n        rec = wct.sig(r, lead + (\"-raw\" if raw else \"\"))\n        step = 1 / r[\"gain\"][[n.lower() for n in r[\"names\"]].index(L.lower())]\n        row = {\"record\": r[\"record\"], \"lead\": L, \"ADC step (mV)\": step}\n        if raw:\n            row[\"max|L - (UV-raw - WCT)| (a)\"] = np.abs(rec - (wct.sig(r, \"U\" + lead + \"-raw\") - wct.sig(r, \"WCT\"))).max()\n            row[\"max|L - (UV-raw - mean raw limbs)| (b)\"] = np.abs(rec - wct.reconstruct(r, lead, raw=True)[1]).max()\n        else:\n            row[\"max|L - (UV - WCT)|\"] = np.abs(rec - (wct.sig(r, \"U\" + lead) - wct.sig(r, \"WCT\"))).max()\n            row[\"max|L - (UV - mean limbs)|\"] = np.abs(rec - (wct.sig(r, \"U\" + lead) - (wct.sig(r, \"LA\") + wct.sig(r, \"RA\") + wct.sig(r, \"LL\")) / 3)).max()\n        rows.append(row)\nt3 = pd.DataFrame(rows)\nprint(t3.to_string(index=False, float_format=lambda v: f\"{v:.2e}\"))\n\"\"\", tags=[\"claim:table3-reconstructed-precordials\"])\n\nmd(r\"\"\"\n**Result: reproduced.** The header flag (\"Reconstruct Precordials\") is on exactly the 8 segments of\n5 patients and the leads of Table 3. Each flagged cleaned lead equals UVi minus the stored WCT to\nwithin about two quantization steps (largest difference 1.2e-4 mV), and each flagged raw lead equals\nUVi-raw minus the mean of the raw limb potentials (reading (b)) to the same precision; with the\ncleaned WCT (reading (a)) raw leads differ by 5 to 8 mV, the raw DC offset.\n\"\"\")\n\nmd(r\"\"\"\n## table4-correlation\n\n> Limb and precordial leads reconstructed from the unipolar potentials (I = LA - RA, II = LL - RA,\n> III = LL - LA, Vi = UVi - WCT) correlate with the recorded leads above 0.99 for every lead (Table 4,\n> 0.992 to 0.998).\n\nCriterion: Pearson correlation over the whole segment; signals (a) cleaned or (b) raw (raw WCT the\nmean of the raw limbs); averaging (a) over segments, (b) per patient then over patients, (c) first\nsegment per patient; Table 3 segments (i) kept or (ii) left out (the flagged leads only).\nReproduced when, under one reading, every lead's average exceeds 0.99 and all nine values are\nwithin 0.005 of Table 4. For the cleaned signals, Vi = UVi minus the stored WCT signal, as the\nclaims file has it and as the paper does for its own reconstructed leads (Section 2, paragraph 6:\n\"As we recorded the potential of chest electrodes (UV1:UV6) and the WCT signal, we are able to\nreconstruct the missing precordial leads using Equation (4)\").\n\"\"\")\n\ncode(r\"\"\"\nTABLE4_R = dict(zip(wct.LEADS, [0.998, 0.997, 0.995, 0.992, 0.995, 0.998, 0.998, 0.997, 0.996]))\nTABLE4_M = dict(zip(wct.LEADS, [0.012, 0.013, 0.023, 0.017, 0.026, 0.020, 0.019, 0.018, 0.023]))\n\ndef per_segment(records, wct_from_limbs=False):\n    rows = []\n    for r in records:\n        for raw in [False, True]:\n            for L in wct.LEADS:\n                m, p = wct.reconstruct(r, L, raw)\n                if wct_from_limbs and not raw and L.startswith(\"V\"):\n                    p = wct.sig(r, \"U\" + L) - (wct.sig(r, \"LA\") + wct.sig(r, \"RA\") + wct.sig(r, \"LL\")) / 3\n                M, P, Cc = wct.sprague_geers(m, p)\n                rows.append({\"patient\": r[\"patient\"], \"seg\": r[\"seg\"], \"signals\": \"raw\" if raw else \"cleaned\", \"lead\": L,\n                             \"r\": wct.pearson(m, p), \"M\": M, \"absM\": abs(M), \"P\": P, \"C\": Cc,\n                             \"flagged\": any(L.lower() == f.lower().replace(\"-raw\", \"\") and f.lower().endswith(\"-raw\") == raw\n                                            for f in r[\"reconstructed\"])})\n    return pd.DataFrame(rows)\n\ndef readings(d, value):\n    out = {}\n    for sig_r in [\"cleaned\", \"raw\"]:\n        for table3 in [\"kept\", \"left out\"]:\n            x = d[d.signals == sig_r]\n            if table3 == \"left out\":\n                x = x[~x.flagged]\n            firsts = x[x.seg == x.groupby(\"patient\").seg.transform(\"min\")]\n            out[(sig_r, \"segments\", table3)] = x.groupby(\"lead\")[value].mean()\n            out[(sig_r, \"patients\", table3)] = x.groupby([\"patient\", \"lead\"])[value].mean().groupby(\"lead\").mean()\n            out[(sig_r, \"first segment\", table3)] = firsts.groupby(\"lead\")[value].mean()\n    t = pd.DataFrame(out).T[wct.LEADS]\n    t.index.names = [\"signals\", \"averaging\", \"Table 3 segments\"]\n    return t\n\nseg101 = per_segment(R)\ncorr = readings(seg101, \"r\")\ncorr[\"all above 0.99\"] = (corr[wct.LEADS] > 0.99).all(axis=1)\ncorr[\"n within 0.005\"] = (corr[wct.LEADS] - pd.Series(TABLE4_R)).abs().le(0.005 + 1e-12).sum(axis=1)\nprint(\"Version 1.0.1, mean correlation by lead under each reading (Table 4:\", TABLE4_R, \")\")\nprint(corr.round(4).to_string())\nprint(\"\\nreadings meeting the criterion:\", int((corr[\"all above 0.99\"] & (corr[\"n within 0.005\"] == 9)).sum()), \"of\", len(corr))\nprint(\"\\nspread over segments, cleaned (5th percentile, median, minimum):\")\nprint(seg101[seg101.signals == \"cleaned\"].groupby(\"lead\").r.quantile([0.05, 0.5]).unstack().join(\n    seg101[seg101.signals == \"cleaned\"].groupby(\"lead\").r.min().rename(\"min\")).T[wct.LEADS].round(4).to_string())\n\"\"\", tags=[\"claim:table4-correlation\"])\n\ncode(r\"\"\"\n# Variants, not the criterion: (1) version 1.0.1 with the WCT taken as the mean of the cleaned limb potentials\n# (Equation (3)) in place of the stored WCT signal; (2) version 1.0.0, the claim's readings.\nseg101_m3 = per_segment(R, wct_from_limbs=True)\nv1 = readings(seg101_m3, \"r\").loc[[\"cleaned\"]]\nseg100 = per_segment(R0)\nv2 = readings(seg100, \"r\")\nfor name, t in [(\"1.0.1, WCT = mean of cleaned LA, RA, LL\", v1), (\"1.0.0\", v2)]:\n    t = t.copy()\n    t[\"all above 0.99\"] = (t[wct.LEADS] > 0.99).all(axis=1)\n    t[\"n within 0.005\"] = (t[wct.LEADS] - pd.Series(TABLE4_R)).abs().le(0.005 + 1e-12).sum(axis=1)\n    print(f\"\\nvariant {name}:\")\n    print(t.round(4).to_string())\n\"\"\", tags=[\"claim:table4-correlation\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** In version 1.0.1 the limb leads reconstruct as the paper says (cleaned,\naveraged over segments, I 0.9992, II 0.9983, III 0.9986), but the precordial leads reconstructed with\nthe stored WCT correlate with the recorded ones at only 0.74 to 0.87 on average, and no reading puts\nall nine leads above 0.99. With raw signals V1 averages 0.51. Both variants show where this comes\nfrom. With the WCT taken as the mean of the cleaned limb potentials, V3 to V6 rise to about\n0.99 or more, and V1 and V2 stay lower. In version 1.0.0, under reading (a) cleaned, averaged over\nsegments, every lead is above 0.99 and all nine are within 0.005 of Table 4. The stored WCT of\n1.0.1 is not the signal the paper's Table 4 used (finding-wct-not-mean-of-limbs).\n\"\"\")\n\nmd(r\"\"\"\n## table4-sprague-geers\n\n> The Sprague and Geers magnitude error between recorded and reconstructed leads is small (0.012 to\n> 0.026 by lead), the phase error is 0 and the combined error equals the magnitude error.\n\nCriterion: the standard metric (refs 15, 16), m recorded and p reconstructed; M (a) signed or (b)\nabsolute; the readings for signals, averaging and Table 3 segments of table4-correlation. Reproduced\nwhen, under one reading, all nine M are within 10% of Table 4; P and C are reported, and P not 0 to\nthree decimals makes the claim at most partially reproduced. Partially reproduced when every M is\nbelow 0.05 but some are outside tolerance.\n\"\"\")\n\ncode(r\"\"\"\ndef sg_table(d):\n    rows = []\n    for value in [\"M\", \"absM\"]:\n        t = readings(d, value)\n        t[\"M reading\"] = \"signed\" if value == \"M\" else \"absolute\"\n        rows.append(t.set_index(\"M reading\", append=True))\n    t = pd.concat(rows)\n    t[\"n within 10%\"] = (t[wct.LEADS] - pd.Series(TABLE4_M)).abs().le(0.1 * pd.Series(TABLE4_M) + 1e-12).sum(axis=1)\n    t[\"all |M| below 0.05\"] = (t[wct.LEADS].abs() < 0.05).all(axis=1)\n    return t\n\nsg101 = sg_table(seg101)\nprint(\"Version 1.0.1, mean M by lead (Table 4:\", TABLE4_M, \")\")\nprint(sg101.round(4).to_string())\nprint(\"\\nreadings with all nine M within tolerance:\", int((sg101[\"n within 10%\"] == 9).sum()), \"of\", len(sg101),\n      \"; with every |M| below 0.05:\", int(sg101[\"all |M| below 0.05\"].sum()))\nprint(\"\\nP and C, version 1.0.1, averaged over segments:\")\nprint(seg101.groupby([\"signals\", \"lead\"])[[\"P\", \"C\"]].mean().unstack(\"lead\")[[\"P\", \"C\"]].round(4).to_string())\n\"\"\", tags=[\"claim:table4-sprague-geers\"])\n\ncode(r\"\"\"\n# Variant: version 1.0.0, the same readings.\nsg100 = sg_table(seg100)\nprint(\"Version 1.0.0, mean M by lead:\")\nprint(sg100.round(4).to_string())\nprint(\"\\nreadings with all nine M within tolerance:\", int((sg100[\"n within 10%\"] == 9).sum()), \"of\", len(sg100))\nprint(\"P, version 1.0.0, cleaned, averaged over segments:\", seg100[seg100.signals == \"cleaned\"].groupby(\"lead\").P.mean()[wct.LEADS].round(4).to_dict())\n\"\"\", tags=[\"claim:table4-sprague-geers\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** In version 1.0.1 no reading puts all nine M within tolerance: with\ncleaned signals the limb leads' M is near 0.005 (smaller than Table 4's 0.012 to 0.023) and the\nprecordial leads' 0.18 to 0.55; with raw signals M is larger still. P is not 0 (cleaned, 0.010 to\n0.013 for the limb leads, 0.14 to 0.21 for the precordials). In version 1.0.0 the absolute M is 0.015\nto 0.032, nearer the table but above tolerance for most leads, and P is 0.018 to 0.041, not 0, as the\nstandard metric cannot give P = 0 with correlations below 1.\n\"\"\")\n\nmd(r\"\"\"\n## Beat amplitudes (fig7a to fig7d, limb-mean-order, fig6, fig5, fig3)\n\nThe paper: \"We measured the peak to peak amplitudes of limbs' potential for three beats and\nreported the results in respect to lead II\" (Section 4, paragraph 3), and \"The average of three peak\nto peak amplitudes of the RA and the LA are measured respect with lead II\" (Figure 6 legend). The\nclaims file names the readings: segment (a) the patient's first segment or (b) each segment,\naveraged per patient; beats the first three complete beats (a standard choice); window (i) the full\ncycle or (ii) the QRS (taken as R - 60 ms to R + 60 ms, an assumption; the paper gives no width);\nratio (x) mean over mean or (y) mean of per-beat ratios; cleaned signals, lead II as recorded. The\nper-segment measures are computed once here and used by each claim's section.\n\"\"\")\n\ncode(r\"\"\"\ndef beat_table(records):\n    rows = []\n    for r in records:\n        for kind in [\"cycle\", \"qrs\"]:\n            a = wct.amplitude_ratios(r, kind)\n            rows.append({\"patient\": r[\"patient\"], \"seg\": r[\"seg\"], \"window\": kind, **(a or {})})\n    return pd.DataFrame(rows)\n\ndef per_patient_readings(bt):\n    out = {}\n    for kind in [\"cycle\", \"qrs\"]:\n        x = bt[(bt.window == kind) & bt.n_beats.notna()]\n        firsts = x[x.seg == x.groupby(\"patient\").seg.transform(\"min\")].set_index(\"patient\")\n        out[(kind, \"first\")] = firsts\n        out[(kind, \"mean\")] = x.groupby(\"patient\").mean(numeric_only=True)\n    return out\n\nbt101 = beat_table(R)\nprint(\"segments with fewer than three complete beats (left out):\",\n      bt101[bt101.n_beats.isna()].groupby(\"window\").size().to_dict())\nfirst_segment_ok = bt101[bt101.n_beats.notna()].groupby([\"window\", \"patient\"]).seg.min()\nprint(\"patients whose first segment lacked three beats (the next segment is used):\",\n      sorted(set(first_segment_ok[first_segment_ok > 1].index.get_level_values(1))))\nPP101 = per_patient_readings(bt101)\nprint(\"patients per reading:\", {k: len(v) for k, v in PP101.items()})\nprint(\"lead II peak to peak (mV) over the first three beats, first segment, full cycle:\",\n      PP101[(\"cycle\", \"first\")].II_pp.describe()[[\"min\", \"50%\", \"max\"]].round(3).to_dict())\n\ndef ratio_summary(PP, name, expected):\n    rows = []\n    for (kind, segr), t in PP.items():\n        for rt in \"xy\":\n            v = t[f\"{name}_{rt}\"]\n            rows.append({\"window\": kind, \"segment\": segr, \"ratio\": rt, \"min\": v.min(), \"max\": v.max(), \"mean\": v.mean(),\n                         \"n\": v.notna().sum()})\n    s = pd.DataFrame(rows)\n    lo, hi, mu = expected\n    s[\"min ok\"] = (s[\"min\"] - lo).abs() <= 0.1 * lo + 1e-12\n    s[\"max ok\"] = (s[\"max\"] - hi).abs() <= 0.1 * hi + 1e-12\n    s[\"mean ok\"] = (s[\"mean\"] - mu).abs() <= 0.1 * mu + 1e-12\n    return s\n\"\"\")\n\nmd(r\"\"\"\n## fig7a-wct-amplitude\n\n> Across the 92 patients the WCT peak to peak amplitude is 0.11 to 2.47 times that of lead II (mean\n> 0.78), so the WCT can reach 247% of lead II.\n\nCriterion: one ratio per patient; readings for segment, window and ratio; reproduced when, under one\nreading, all three values are within 10%; partially when the mean is within tolerance but a bound is\noutside.\n\"\"\")\n\ncode(r\"\"\"\ns7a = ratio_summary(PP101, \"WCT\", (0.11, 2.47, 0.78))\nprint(\"WCT / lead II, version 1.0.1 (paper: 0.11 to 2.47, mean 0.78):\")\nprint(s7a.round(3).to_string(index=False))\n# Variants: WCT as the mean of the cleaned limb potentials (1.0.1), and version 1.0.0.\nfor r in R:\n    r[\"_m3\"] = (wct.sig(r, \"LA\") + wct.sig(r, \"RA\") + wct.sig(r, \"LL\")) / 3\nrows = []\nfor r in R:\n    for kind in [\"cycle\", \"qrs\"]:\n        ii = wct.sig(r, \"II\"); win = wct.beat_windows(wct.r_peaks(ii), len(ii), kind)\n        if len(win) == 3:\n            rows.append({\"patient\": r[\"patient\"], \"seg\": r[\"seg\"], \"window\": kind, \"n_beats\": 3,\n                         \"M3_x\": wct.p2p(r[\"_m3\"], win).mean() / wct.p2p(ii, win).mean(),\n                         \"M3_y\": np.mean(wct.p2p(r[\"_m3\"], win) / wct.p2p(ii, win))})\nfor r in R:\n    del r[\"_m3\"]\nm3 = per_patient_readings(pd.DataFrame(rows))\nprint(\"\\nvariant, WCT = mean of cleaned LA, RA, LL (1.0.1):\")\nprint(ratio_summary(m3, \"M3\", (0.11, 2.47, 0.78)).round(3).to_string(index=False))\nbt100 = beat_table(R0)\nPP100 = per_patient_readings(bt100)\nprint(\"\\nvariant, version 1.0.0:\")\nprint(ratio_summary(PP100, \"WCT\", (0.11, 2.47, 0.78)).round(3).to_string(index=False))\n\"\"\", tags=[\"claim:fig7a-wct-amplitude\"])\n\ncode(r\"\"\"\nfig, ax = plt.subplots(figsize=(9, 3))\nv = PP101[(\"cycle\", \"first\")].WCT_x.sort_index()\nax.bar(v.index, v.values, color=\"#4a6fa5\")\nax.axhline(0.78, color=\"k\", lw=1, ls=\"--\", label=\"paper's mean 0.78\")\nax.set_xlabel(\"patient\"); ax.set_ylabel(\"WCT / lead II (peak to peak)\")\nax.set_title(\"WCT / lead II, first segment, full-cycle window, ratio (x), version 1.0.1\")\nax.legend(); plt.show()\nprint(\"plotted range:\", round(v.min(), 3), \"to\", round(v.max(), 3), \"; all points within the axes\")\n\"\"\", tags=[\"claim:fig7a-wct-amplitude\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** Under no reading is the mean WCT/lead II ratio within 0.70 to 0.86: it is\n0.65 with full-cycle windows and 0.54 with QRS windows, with ranges of 0.12 to 0.17 up to 1.86 to\n4.38. The QRS readings' bounds are nearest the paper's (0.117 to 1.86 against 0.11 to 2.47) but their\nmean is lower. Neither variant (the WCT as the mean of the cleaned limbs, or version 1.0.0) brings the\nmean within tolerance.\n\"\"\")\n\nmd(r\"\"\"\n## fig7b-ra-amplitude\n\n> The RA potential's peak to peak amplitude is 0.01 to 2.7 times that of lead II across patients,\n> with a mean of 0.88.\n\"\"\")\n\ncode(r\"\"\"\ns7b = ratio_summary(PP101, \"RA\", (0.01, 2.7, 0.88))\nprint(\"RA / lead II, version 1.0.1 (paper: 0.01 to 2.7, mean 0.88):\")\nprint(s7b.round(3).to_string(index=False))\nprint(\"\\nvariant, version 1.0.0:\")\nprint(ratio_summary(PP100, \"RA\", (0.01, 2.7, 0.88)).round(3).to_string(index=False))\n\"\"\", tags=[\"claim:fig7b-ra-amplitude\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** The mean RA/lead II ratio is within tolerance under one reading\n(QRS window, mean over segments, ratio (x): 0.967, limit 0.968; ratio (y) 0.968 is just outside), but\nthe smallest ratio is 0.74 to 0.77 under every reading, against the paper's 0.01, and the largest is\n1.47 to 4.97 against 2.7. The mean holding under a single reading at the edge of tolerance makes this\noutcome fragile.\n\"\"\")\n\nmd(r\"\"\"\n## fig7c-la-amplitude\n\n> The LA potential's peak to peak amplitude is 0.038 to 6.41 times that of lead II across patients,\n> with a mean of 1.61.\n\"\"\")\n\ncode(r\"\"\"\ns7c = ratio_summary(PP101, \"LA\", (0.038, 6.41, 1.61))\nprint(\"LA / lead II, version 1.0.1 (paper: 0.038 to 6.41, mean 1.61):\")\nprint(s7c.round(3).to_string(index=False))\nprint(\"\\nvariant, version 1.0.0:\")\nprint(ratio_summary(PP100, \"LA\", (0.038, 6.41, 1.61)).round(3).to_string(index=False))\n\"\"\", tags=[\"claim:fig7c-la-amplitude\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** With full-cycle windows the mean LA/lead II ratio is 1.50 (within\n1.45 to 1.77), but the smallest ratio is 0.20 to 0.24 against 0.038 and the largest 5.25 to 5.53\nagainst 6.41 (limit 5.77). With QRS windows the mean is 1.35 to 1.37, outside tolerance.\n\"\"\")\n\nmd(r\"\"\"\n## fig7d-ll-not-negligible\n\n> The LL potential is not negligible in every patient; its peak to peak amplitude is 0.007 to 1.78\n> times that of lead II, with a mean of 0.22.\n\"\"\")\n\ncode(r\"\"\"\ns7d = ratio_summary(PP101, \"LL\", (0.007, 1.78, 0.22))\nprint(\"LL / lead II, version 1.0.1 (paper: 0.007 to 1.78, mean 0.22):\")\nprint(s7d.round(3).to_string(index=False))\nprint(\"\\nvariant, version 1.0.0:\")\nprint(ratio_summary(PP100, \"LL\", (0.007, 1.78, 0.22)).round(3).to_string(index=False))\n\"\"\", tags=[\"claim:fig7d-ll-not-negligible\"])\n\nmd(r\"\"\"\n**Result: not reproduced.** Under every reading the mean LL/lead II ratio is 0.31 to 0.61, against\n0.22 (limit 0.242), and the smallest is 0.07 to 0.10 against 0.007. The LL potential is not\nnegligible (largest ratio 1.21 to 4.92), which is the claim's statement, but the values differ. In\nversion 1.0.0 the QRS-window means (0.216, 0.218) are within tolerance, with the bounds still outside.\n\"\"\")\n\nmd(r\"\"\"\n## limb-mean-order\n\n> On average over patients the limb potentials relative to lead II rank LA (1.61) above RA (0.88)\n> above LL (0.22), as the traditional assumption expects.\n\nCriterion: the three means of fig7b, fig7c and fig7d under the same reading; reproduced when, under\none reading, LA > RA > LL.\n\"\"\")\n\ncode(r\"\"\"\nrows = []\nfor (kind, segr), t in PP101.items():\n    for rt in \"xy\":\n        la, ra, ll = t[f\"LA_{rt}\"].mean(), t[f\"RA_{rt}\"].mean(), t[f\"LL_{rt}\"].mean()\n        rows.append({\"window\": kind, \"segment\": segr, \"ratio\": rt, \"LA\": la, \"RA\": ra, \"LL\": ll, \"LA > RA > LL\": la > ra > ll})\nlmo = pd.DataFrame(rows)\nprint(lmo.round(3).to_string(index=False))\nprint(\"readings with LA > RA > LL:\", int(lmo[\"LA > RA > LL\"].sum()), \"of\", len(lmo))\n\"\"\", tags=[\"claim:limb-mean-order\"])\n\nmd(r\"\"\"\n**Result: reproduced.** Under all eight readings the mean ratios rank LA (1.35 to 1.50) above RA\n(0.97 to 1.13) above LL (0.31 to 0.61), the paper's order, though the values differ from the paper's\n(fig7b to fig7d).\n\"\"\")\n\nmd(r\"\"\"\n## fig6-ra-above-la\n\n> The RA potential is larger than the LA potential in 29 patients, against the assumption that the\n> LA dominates.\n\nCriterion: per patient, the average of three peak to peak amplitudes of RA and of LA, each relative\nto lead II, under the readings of fig7a; reproduced when the count is 26 to 31 under one reading.\n\"\"\")\n\ncode(r\"\"\"\nrows = []\nfor (kind, segr), t in PP101.items():\n    for rt in \"xy\":\n        n = int((t[f\"RA_{rt}\"] > t[f\"LA_{rt}\"]).sum())\n        rows.append({\"window\": kind, \"segment\": segr, \"ratio\": rt, \"patients RA > LA\": n, \"of\": len(t), \"within 26 to 31\": 26 <= n <= 31})\nf6 = pd.DataFrame(rows)\nprint(f6.to_string(index=False))\nt = PP101[(\"cycle\", \"mean\")]\nd = (t.RA_x / t.LA_x)\nprint(\"\\nRA/LA ratio per patient (cycle, mean, x): median\", round(d.median(), 3), \"; patients with ratio in 0.9 to 1.1:\",\n      int(((d > 0.9) & (d < 1.1)).sum()))\nprint(\"variant, version 1.0.0:\", {f\"{k[0]} {k[1]}\": int((v.RA_x > v.LA_x).sum()) for k, v in PP100.items()})\n\"\"\", tags=[\"claim:fig6-ra-above-la\"])\n\nmd(r\"\"\"\n**Result: reproduced, resting on the assumed window.** With the full-cycle window and the mean over\nsegments, 29 of 92 patients have RA above LA under both ratio readings, the paper's number; with QRS\nwindows and the mean over segments, 31. With the first segment alone the count is 32 or 37, outside\n26 to 31. So the count depends on the segment reading, and RA exceeds LA in about a third of the\npatients under every reading.\n\"\"\")\n\nmd(r\"\"\"\n## fig5-patient13-ra-dominant\n\n> In patient 13 the RA potential (0.4 mV peak to peak) is far larger than the LA (0.07 mV) and LL\n> (0.04 mV) potentials.\n\nCriterion: readings (a) the mean over three beats as in fig7a, (b) a single beat of any segment, (c)\nthe whole first segment; reproduced when all three are within 10% under one reading; partially when\nRA is the largest but values are outside.\n\"\"\")\n\ncode(r\"\"\"\nP13 = 13\nexp13 = {\"RA\": 0.4, \"LA\": 0.07, \"LL\": 0.04}\nrows = []\nfor (kind, segr), t in PP101.items():\n    rows.append({\"reading\": f\"(a) {kind}, {segr}\", **{k: t.loc[P13, f\"{k}_pp\"] for k in exp13}})\nr13 = [r for r in R if r[\"patient\"] == P13]\nprint(\"patient 13 segments:\", len(r13))\nbest = None\nn_beats = 0\nfor r in r13:\n    ii = wct.sig(r, \"II\")\n    pk = wct.r_peaks(ii)\n    for kind in [\"cycle\", \"qrs\"]:\n        for w in wct.beat_windows(pk, len(ii), kind, count=100):\n            v = {k: float(np.ptp(wct.sig(r, k)[w[0]:w[1]])) for k in exp13}\n            n_beats += 1\n            err = max(abs(v[k] - e) / (0.1 * e) for k, e in exp13.items())\n            if best is None or err < best[0]:\n                best = (err, r[\"record\"], kind, w, v)\nprint(f\"(b) single beats searched: {n_beats}; closest to the paper (largest error in units of the tolerance \"\n      f\"{best[0]:.2f}): {best[1]} {best[2]} samples {best[3]}\")\nrows.append({\"reading\": \"(b) closest single beat\", **best[4]})\nr1 = r13[0]\nrows.append({\"reading\": \"(c) whole first segment\", **{k: float(np.ptp(wct.sig(r1, k))) for k in exp13}})\nt13 = pd.DataFrame(rows)\nfor k, e in exp13.items():\n    t13[f\"{k} ok\"] = (t13[k] - e).abs() <= 0.1 * e + 1e-12\nt13[\"RA largest\"] = (t13.RA > t13.LA) & (t13.RA > t13.LL)\nprint(t13.round(3).to_string(index=False))\nprint(\"lead II peak to peak in patient 13 (first segment, three beats, cycle):\", round(PP101[(\"cycle\", \"first\")].loc[P13, \"II_pp\"], 3), \"mV\")\nprint(\"variant, version 1.0.0 (cycle, first):\", {k: round(PP100[(\"cycle\", \"first\")].loc[P13, f\"{k}_pp\"], 3) for k in exp13})\n\"\"\", tags=[\"claim:fig5-patient13-ra-dominant\"])\n\ncode(r\"\"\"\nr = r13[0]\nt = np.arange(r[\"n\"]) / wct.FS\nfig, ax = plt.subplots(figsize=(9, 3))\nfor k, c in [(\"RA\", \"#c0392b\"), (\"LA\", \"#2c7bb6\"), (\"LL\", \"#7b7b7b\")]:\n    ax.plot(t[:2400], wct.sig(r, k)[:2400], color=c, lw=0.8, label=k)\nax.set_xlabel(\"s\"); ax.set_ylabel(\"mV\"); ax.set_title(\"patient 13, first segment, first 3 s, cleaned limb potentials (1.0.1)\")\nax.legend(); plt.show()\nprint(\"plotted ranges (mV):\", {k: (round(wct.sig(r, k)[:2400].min(), 3), round(wct.sig(r, k)[:2400].max(), 3)) for k in [\"RA\", \"LA\", \"LL\"]})\n\"\"\", tags=[\"claim:fig5-patient13-ra-dominant\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** RA is the largest of the three limb potentials in patient 13 under\nevery reading, as the paper says, but the amplitudes are two to five times the paper's: over three\nbeats RA 0.87, LA 0.30 to 0.33 and LL 0.14 to 0.19 mV, against 0.4, 0.07 and 0.04. No single beat of\nany of the patient's segments comes within tolerance on all three.\n\"\"\")\n\nmd(r\"\"\"\n## fig3-patient32-large-wct\n\n> Patient 32 is an example of a WCT that is large relative to lead II.\n\nCriterion: patient 32's WCT/lead II ratio by the method and readings of fig7a; reproduced when above\n1 under one reading; partially when it only exceeds the mean over patients.\n\"\"\")\n\ncode(r\"\"\"\nrows = []\nfor (kind, segr), t in PP101.items():\n    for rt in \"xy\":\n        v = t.loc[32, f\"WCT_{rt}\"]\n        mean = t[f\"WCT_{rt}\"].mean()\n        rows.append({\"window\": kind, \"segment\": segr, \"ratio\": rt, \"patient 32\": v, \"mean over patients\": mean,\n                     \"above 1\": v > 1, \"above the mean\": v > mean, \"above 0.78\": v > 0.78,\n                     \"rank of 92\": int((t[f\"WCT_{rt}\"] > v).sum()) + 1})\nf3 = pd.DataFrame(rows)\nprint(f3.round(3).to_string(index=False))\n\"\"\", tags=[\"claim:fig3-patient32-large-wct\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** Patient 32's WCT/lead II ratio is 0.67 to 0.70, below 1 under every\nreading; it is above the mean over patients (0.54 to 0.65) under every reading, though below the\npaper's 0.78.\n\"\"\")\n\nmd(r\"\"\"\n## fig4-wct-polarity\n\n> The WCT's QRS deflection is mostly positive, sometimes negative and in a handful of patients\n> neutral; patients 44, 50 and 67 are examples of positive, negative and neutral deflection.\n\nCriterion: per patient, the polarity of the WCT's QRS in the window of lead II's QRS (R +- 60 ms, the\nassumed QRS window), on the first segment, peaks relative to the PR baseline (median of R - 100 to\nR - 50 ms, a standard choice) averaged over the first three beats; neutral when the smaller peak is at\nleast (a) 80% or (b) 50% of the larger. Reproduced when, under one reading, more than 46 patients are\npositive, negative outnumber neutral, neutral are fewer than 9.2, and patients 44, 50 and 67 fall in\nthe legend's classes; partially when the ordering holds but an example patient is classed otherwise.\n\"\"\")\n\ncode(r\"\"\"\ndef polarity_table(records, use_limbs=False):\n    rows = []\n    seen = set()\n    for r in records:\n        if r[\"patient\"] in seen:\n            continue\n        rr = dict(r)\n        if use_limbs:\n            names = list(r[\"names\"])\n            x = r[\"x\"].copy()\n            x[:, [n.lower() for n in names].index(\"wct\")] = ((wct.sig(r, \"LA\") + wct.sig(r, \"RA\") + wct.sig(r, \"LL\")) / 3).astype(np.float32)\n            rr[\"x\"] = x\n        pol = wct.wct_polarity(rr)\n        if pol is None:\n            continue\n        seen.add(r[\"patient\"])\n        rows.append({\"patient\": r[\"patient\"], \"seg\": r[\"seg\"], \"pos\": pol[0], \"neg\": pol[1]})\n    return pd.DataFrame(rows).set_index(\"patient\")\n\ndef polarity_summary(pt, label):\n    out = []\n    for th in [0.8, 0.5]:\n        cls = pt.apply(lambda s: wct.polarity_class(s.pos, s.neg, th), axis=1)\n        c = cls.value_counts()\n        pos, neg, neu = c.get(\"positive\", 0), c.get(\"negative\", 0), c.get(\"neutral\", 0)\n        ex = cls.reindex([44, 50, 67]).tolist()\n        out.append({\"data\": label, \"neutral threshold\": th, \"positive\": pos, \"negative\": neg, \"neutral\": neu,\n                    \"patient 44\": ex[0], \"patient 50\": ex[1], \"patient 67\": ex[2],\n                    \"ordering holds\": pos > len(pt) / 2 and neg > neu and neu < 0.1 * 92,\n                    \"examples match\": ex == [\"positive\", \"negative\", \"neutral\"]})\n    return pd.DataFrame(out)\n\npt101 = polarity_table(R)\nprint(\"patients classified:\", len(pt101), \"; using a later segment:\", pt101[pt101.seg > 1].index.tolist())\nprint(polarity_summary(pt101, \"1.0.1\").to_string(index=False))\nprint(\"\\npeaks of the example patients (mV, relative to the PR baseline):\")\nprint(pt101.loc[[44, 50, 67]].assign(smaller_over_larger=lambda d: d[[\"pos\", \"neg\"]].min(1) / d[[\"pos\", \"neg\"]].max(1)).round(3).to_string())\npt101m = polarity_table(R, use_limbs=True)\npt100 = polarity_table(R0)\nprint(\"\\nvariants:\")\nprint(pd.concat([polarity_summary(pt101m, \"1.0.1, WCT = mean of limbs\"), polarity_summary(pt100, \"1.0.0\")]).to_string(index=False))\nratio = pt101[[\"pos\", \"neg\"]].min(1) / pt101[[\"pos\", \"neg\"]].max(1)\nprint(\"\\nsmaller/larger peak over patients (1.0.1): quantiles\", ratio.quantile([0.1, 0.25, 0.5, 0.75, 0.9]).round(2).to_dict())\n\"\"\", tags=[\"claim:fig4-wct-polarity\"])\n\nmd(r\"\"\"\n**Result: partially reproduced.** With the 80% threshold, 56 of 92 patients are positive, 29\nnegative and 7 neutral, so the ordering holds, and patients 44 and 50 are positive and negative as\nin Figure 4; patient 67 is negative (smaller peak 0.36 of the larger), not neutral. With the 50%\nthreshold only 41 are positive and 29 neutral, so the ordering does not hold. Neither variant makes\npatient 67 neutral.\n\"\"\")\n\nmd(r\"\"\"\n## wct-p-and-t-waves\n\n> The WCT shows standard ECG features such as a P wave and a T wave, and varies across the cardiac\n> cycle.\n\nCriterion: per patient on the first segment, the WCT averaged over beats aligned on lead II's R\npeaks; a P (T) wave is present when the WCT's largest deflection in the window of lead II's P (T)\nwave exceeds three times the SD of the WCT in the TP segment; patients with atrial fibrillation or\nflutter are left out of the P-wave count; reproduced when both are present in most patients. The\nwindows are standard choices stated in `wct.pt_waves`. Lead II itself is given as a reference,\nand, as a stricter variant, the SD across beats of the WCT's level in the TP segment.\n\"\"\")\n\ncode(r\"\"\"\nrows = []\nfor p, r in first.items():\n    o = wct.pt_waves(r)\n    rows.append({\"patient\": p, \"diagnosis\": r[\"diagnosis\"], **(o or {})})\npw = pd.DataFrame(rows).set_index(\"patient\")\naf = pw.diagnosis.str.contains(\"fibrillation|flutter|\\\\bAF\\\\b\", case=False, regex=True)\nprint(\"patients:\", len(pw), \"; with no measure (too few beats):\", int(pw.rr_ms.isna().sum()),\n      \"; with atrial fibrillation or flutter in the diagnosis:\", int(af.sum()))\nres = []\nfor nm in [\"WCT\", \"II\"]:\n    for sd in [\"sdTP\", \"sdTPbeats\"]:\n        P = pw[f\"{nm}_P\"] > 3 * pw[f\"{nm}_{sd}\"]\n        T = pw[f\"{nm}_T\"] > 3 * pw[f\"{nm}_{sd}\"]\n        res.append({\"signal\": nm, \"threshold\": \"3 SD of the template in TP\" if sd == \"sdTP\" else \"3 SD across beats (variant)\",\n                    \"P present\": int(P[~af].sum()), \"of (no AF)\": int((~af).sum()), \"T present\": int(T.sum()), \"of\": len(pw),\n                    \"P most\": P[~af].sum() > (~af).sum() / 2, \"T most\": T.sum() > len(pw) / 2})\nprint(pd.DataFrame(res).to_string(index=False))\nprint(\"\\nWCT deflections (mV): P median\", round(pw.WCT_P[~af].median(), 4), \"; T median\", round(pw.WCT_T.median(), 4),\n      \"; TP SD of the template median\", round(pw.WCT_sdTP.median(), 4), \"; across beats median\", round(pw.WCT_sdTPbeats.median(), 4))\nprint(\"WCT P / (3 SD) median:\", round((pw.WCT_P / (3 * pw.WCT_sdTP))[~af].median(), 2),\n      \"; T / (3 SD) median:\", round((pw.WCT_T / (3 * pw.WCT_sdTP)).median(), 2))\nprint(\"lead II P peak (ms from R):\", pw.p_peak_ms.describe()[[\"min\", \"50%\", \"max\"]].round(0).to_dict(),\n      \"; T peak:\", pw.t_peak_ms.describe()[[\"min\", \"50%\", \"max\"]].round(0).to_dict())\nwct_range = pd.Series({p: np.ptp(wct.sig(r, \"WCT\")) for p, r in first.items()})\nprint(\"WCT peak to peak over the first segment (mV): median\", round(wct_range.median(), 3), \"; min\", round(wct_range.min(), 3))\n\"\"\", tags=[\"claim:wct-p-and-t-waves\"])\n\nmd(r\"\"\"\n**Result: reproduced, resting on the criterion's detection rule.** In the beat-averaged WCT of the\nfirst segment, a P-wave deflection above three times the TP-segment SD is present in 73 of 77\npatients without atrial fibrillation or flutter, and a T-wave deflection in 84 of 92; lead II, as the\nreference, has both in every patient. With the stricter variant (SD across beats) the WCT passes in\nonly 25 and 31 patients, so the outcome depends on how noise in the TP segment is measured.\n\"\"\")\n\nmd(r\"\"\"\n## Summary\n\n| Claim | Outcome |\n|---|---|\n| dataset-composition | reproduced |\n| table1-signals | reproduced |\n| table2-diagnoses | not reproduced (matches version 1.0.0) |\n| table3-reconstructed-precordials | reproduced |\n| table4-correlation | not reproduced (matches version 1.0.0) |\n| table4-sprague-geers | not reproduced |\n| fig7a-wct-amplitude | not reproduced |\n| fig7b-ra-amplitude | partially reproduced |\n| fig7c-la-amplitude | partially reproduced |\n| fig7d-ll-not-negligible | not reproduced |\n| limb-mean-order | reproduced |\n| fig6-ra-above-la | reproduced (assumed) |\n| fig5-patient13-ra-dominant | partially reproduced |\n| fig3-patient32-large-wct | partially reproduced |\n| fig4-wct-polarity | partially reproduced |\n| wct-p-and-t-waves | reproduced (assumed) |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning\nand the differences from the paper's method.\n\n**How the analysis differs from the paper's.** The paper's code is not published. The beat measures\n(which segment, which beats, window and ratio) follow the readings of the claims file, with a QRS\nwindow of R +- 60 ms assumed. The correlation and Sprague and Geers averaging follow the claims\nfile's readings. All outcomes are on version 1.0.1; version 1.0.0 is shown as a variant.\n\n**What was found about the dataset.** In version 1.0.1 the WCT signal is not the mean of the limb\npotentials stored with it, while V1 to V6 equal UVi minus that mean; in 1.0.0 the WCT is that mean.\nSo in 1.0.1 the precordial leads cannot be rebuilt from the stored WCT (Table 4 fails), and\nany WCT measure differs depending on whether the stored signal or the limbs are used. The paper's\nTable 2 and Table 4 match version 1.0.0, while its description of the cleaning matches 1.0.1, and the\npaper names no version. About a quarter of the headers are not valid UTF-8 (a Latin-1 no-break\nspace in the diagnosis). The diagnoses use 43 labels for Table 2's 32 rows.\n\"\"\")\n\ncode(r\"\"\"\nprint(f\"total runtime {time.time() - started:.0f} s since the 1.0.0 load; peak memory \"\n      f\"{resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB\")\n\"\"\")\n\nnb = nbf.v4.new_notebook()\nnb.cells = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, \"entries/moeinzadeh-2020/reproduce_moeinzadeh_2020.ipynb\")\nprint(\"written\", len(cells), \"cells\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -i 's/^started = time.time()\nSUMS, SUMS_SHA/X/' build_nb.py && python - <<'E'
s=open("build_nb.py").read()
s=s.replace('started = time.time()\nSUMS, SUMS_SHA = wct.checksums()','t_all = started = time.time()\nSUMS, SUMS_SHA = wct.checksums()')
s=s.replace('print(f"total runtime {time.time() - started:.0f} s since the 1.0.0 load; peak memory "','print(f"total runtime {time.time() - t_all:.0f} s; peak memory "')
open("build_nb.py","w").write(s)
E
. dev/bin/activate && python build_nb.py && cd entries/moeinzadeh-2020 && date -u && time jupyter nbconvert --to notebook --execute reproduce_moeinzadeh_2020.ipynb --output $TMPDIR/out.ipynb --ExecutePreprocessor.timeout=1800 2>&1 | tail -20
```

```
written 78 cells
Sun Dec 20 23:06:25 UTC 2026
Jupyter: Interactive Computing

positional arguments:
  subcommand     the subcommand to launch

options:
  -h, --help     show this help message and exit
  --version      show the versions of core jupyter packages and exit
  --config-dir   show Jupyter config dir
  --data-dir     show Jupyter data dir
  --runtime-dir  show Jupyter runtime dir
  --paths        show all Jupyter paths. Add --json for machine-readable
                 format.
  --json         output paths as machine-readable json
  --debug        output debug information about paths

Available subcommands: execute kernel kernelspec migrate run troubleshoot
trust
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cd entries/moeinzadeh-2020 && time python - <<'E' 2>&1 | tail -30
import nbformat, os
from nbclient import NotebookClient
nb=nbformat.read("reproduce_moeinzadeh_2020.ipynb",4)
c=NotebookClient(nb,timeout=1800,kernel_name="python3",allow_errors=True,resources={"metadata":{"path":"."}})
c.execute()
nbformat.write(nb, os.environ["TMPDIR"]+"/out.ipynb")
for i,cell in enumerate(nb.cells):
    for o in cell.get("outputs",[]):
        if o.output_type=="error": print("ERR cell",i,o.ename,o.evalue)
E
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.

real	0m51.182s
user	0m25.855s
sys	0m4.743s
```

**Agent**

The notebook runs in 51 s with no errors. Reading the outputs against the conclusions I drafted:

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'E'
import nbformat, os
nb=nbformat.read(os.environ["TMPDIR"]+"/out.ipynb",4)
for i,cell in enumerate(nb.cells):
    if cell.cell_type!="code": continue
    print(f"=== cell {i} {cell.metadata.get('tags','')}")
    for o in cell.get("outputs",[]):
        if o.output_type=="stream": print(o.text[:6000])
        elif o.output_type=="error": print("ERROR",o.ename,o.evalue)
E
```

```
<persisted-output>
Output too large (43.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/112bc1e6-c3a7-4524-ae52-c38517d89b7a/tool-results/bd7af3kc3.txt

Preview (first 2KB):
=== cell 1 
PhysioNet wctecgdb version 1.0.1 (doi 10.13026/f73z-an96): 540 records loaded in 20 s; SHA256SUMS.txt sha256 dccfe7fe03ea0fc1d8517d56f3ecf99bc12b52e159993f2eb6da9473e5a7a8ff
peak memory so far: 0.92 GB

=== cell 3 ['sanity']
files listed in SHA256SUMS.txt: 1082 ; records in RECORDS: 540
headers whose SHA-256 matches the list: 540 of 540
signal files whose SHA-256 matches the list: 540 of 540
records where wfdb's digital samples equal the checked bytes: 540 of 540
other files listed: ['LICENSE.txt', 'RECORDS']

sampling rates: [np.int64(800)] Hz; samples per record: [np.int64(8001)] = 10.00125 s
signal sets: 1 distinct; units: ['mV']
signal names: ['I-Raw', 'II-Raw', 'III-Raw', 'V1-Raw', 'V2-Raw', 'V3-Raw', 'V4-Raw', 'V5-Raw', 'V6-Raw', 'LA-Raw', 'RA-Raw', 'LL-Raw', 'UV1-Raw', 'UV2-Raw', 'UV3-Raw', 'UV4-Raw', 'UV5-Raw', 'UV6-Raw', 'I', 'II', 'III', 'V1', 'V2', 'V3', 'V4', 'V5', 'V6', 'LA', 'RA', 'LL', 'UV1', 'UV2', 'UV3', 'UV4', 'UV5', 'UV6', 'WCT']

patients: 92 numbered 1 to 92 ; segments per patient 1 to 31
[... 9 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/112bc1e6-c3a7-4524-ae52-c38517d89b7a/tool-results/bd7af3kc3.txt",
 "offset": 28
}
```

```
28	median over 92 patients (first segment):
29	              frac_50Hz  frac_above_150Hz
30	signal raw                               
31	II     False   1.93e-04          1.09e-06
32	       True    4.71e-02          8.79e-04
33	LA     False   3.60e-03          7.51e-07
34	       True    9.62e-01          2.22e-04
35	UV3    False   2.35e-03          2.66e-07
36	       True    9.44e-01          2.28e-04
37	
38	=== cell 9 ['sanity']
39	II vs LL-RA: lag of the peak correlation (ms), over 92 patients: {0.0: 92}
40	V4 vs UV4-mean(limbs): lag of the peak correlation (ms), over 92 patients: {0.0: 92}
41	II vs LL-RA, median correlation at lag 0: 0.9993; at +100 ms: -0.0752
42	
43	=== cell 11 ['sanity']
44	GQRS beats matched by ours within 100 ms: 975 of 977
45	beats found by ours: 1114, by GQRS: 977
46	heart rate (bpm): {'min': 44.0, '50%': 70.6, 'max': 145.0}
47	first segments with an RR interval above 1.5 times the median (possible missed beat or pause): [24, 28, 35, 69]
[... 501 more lines not kept]
```

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && python - <<'E' 2>&1 | grep -v Warn
import warnings; warnings.filterwarnings("ignore")
import numpy as np, wct
for v in ["1.0.1","1.0.0"]:
    R=wct.load_all(v)
    bad=[(r["record"],n) for r in R for i,n in enumerate(r["names"]) if np.ptp(r["x"][:,i])==0]
    print(v,len(bad),bad[:20])
    # saturation: fraction of samples at digital extremes
    sat=[(r["record"],n) for r in R for i,n in enumerate(r["names"]) if (np.abs(r["x"][:,i]-r["x"][:,i].max())<1e-9).mean()>0.05 and np.ptp(r["x"][:,i])>0]
    print("flat-topped >5% at max",len(sat),sat[:10])
E
```

```
1.0.1 0 []
flat-topped >5% at max 43 [('patient012/seg01', 'UV3-Raw'), ('patient012/seg01', 'UV6-Raw'), ('patient013/seg01', 'UV6-Raw'), ('patient013/seg02', 'UV6-Raw'), ('patient013/seg03', 'UV6-Raw'), ('patient013/seg04', 'UV6-Raw'), ('patient013/seg05', 'UV6-Raw'), ('patient016/seg01', 'UV1-Raw'), ('patient022/seg01', 'UV3-Raw'), ('patient023/seg01', 'UV3-Raw')]
1.0.0 1 [('patient008/seg01', 'V1-Raw')]
flat-topped >5% at max 43 [('patient012/seg01', 'UV3-Raw'), ('patient012/seg01', 'UV6-Raw'), ('patient013/seg01', 'UV6-Raw'), ('patient013/seg02', 'UV6-Raw'), ('patient013/seg03', 'UV6-Raw'), ('patient013/seg04', 'UV6-Raw'), ('patient013/seg05', 'UV6-Raw'), ('patient016/seg01', 'UV1-Raw'), ('patient022/seg01', 'UV3-Raw'), ('patient023/seg01', 'UV3-Raw')]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'E'
s=open("build_nb.py").read()
rep=[
('''print(rng.T.to_string())
''','''print(rng.T.to_string())
flat = [(r["record"], n) for r in R for i, n in enumerate(r["names"])
        if np.mean(r["x"][:, i] == r["x"][:, i].max()) > 0.05 or np.mean(r["x"][:, i] == r["x"][:, i].min()) > 0.05]
print("\\nrecord-signals with more than 5% of samples at their extreme value (clipped):", len(flat),
      "; raw:", sum(n.endswith("Raw") for _, n in flat), "; e.g.", flat[:4])
'''),
('''The cleaned signals span a few mV, as ECG potentials in mV should. The raw signals carry DC offsets
of several mV (the paper's Section 2 mentions large DC drifts at the unipolar potentials), so their
ranges are wider.''','''The cleaned signals span a few mV, as ECG potentials in mV should. The raw signals carry DC offsets
of several mV and some are clipped at the amplifier's limit (the paper's Section 2 mentions large DC
drifts and saturation of the output amplifier), so their ranges are wider.'''),
('''Every beat GQRS finds is also found by the helper's detector, which in most segments finds one more
(GQRS skips the first beat of the record).''','''All but 2 of the 977 beats GQRS finds are also found by the helper's detector, which in most
segments finds one more (GQRS skips the first beat of the record).'''),
('''NSTEMI to SVT, so the table was drawn from the earlier version's headers.''','''NSTEMI to SVT (the release notes name patient061; the changed header is patient060's), so the
table was drawn from the earlier version's headers.'''),
('''to 0.032, nearer the table but above tolerance for most leads, and P is 0.018 to 0.041, not 0, as the
standard metric cannot give P = 0 with correlations below 1.''','''to 0.032, nearer the table but outside tolerance for every lead under every reading, and P is 0.018
to 0.041, not 0, as the standard metric cannot give P = 0 with correlations below 1.'''),
('''4.38. The QRS readings' bounds are nearest the paper's (0.117 to 1.86 against 0.11 to 2.47) but their
mean is lower. Neither variant (the WCT as the mean of the cleaned limbs, or version 1.0.0) brings the
mean within tolerance.''','''4.38. The QRS readings' bounds are nearest the paper's (0.117 to 1.86 against 0.11 to 2.47) but their
mean is lower. With the WCT taken as the mean of the cleaned limb potentials (a variant), the
full-cycle mean over segments is 0.85, within tolerance, with the bounds (0.27 to 4.91) still outside;
version 1.0.0 gives means of 0.57 to 0.64.'''),
('''1.47 to 4.97 against 2.7. The mean holding under a single reading at the edge of tolerance makes this
outcome fragile.''','''1.47 to 4.97 against 2.7. The mean holding under a single reading at the edge of tolerance makes this
outcome fragile. In version 1.0.0 the mean (0.89 to 0.94) is within tolerance under every reading and
the largest (2.70) under the full-cycle readings, but the smallest is 0.56 to 0.63.'''),
('''patients have RA above LA under both ratio readings, the paper's number; with QRS
windows and the mean over segments, 31. With the first segment alone the count is 32 or 37, outside
26 to 31.''','''patients have RA above LA under both ratio readings, the paper's number; with QRS
windows and the mean over segments, 31. With the first segment alone the count is 32 or 37, outside
26 to 31, and in version 1.0.0 it is 33 to 38.'''),
('''**Result: partially reproduced.** RA is the largest of the three limb potentials in patient 13 under
every reading, as the paper says, but the amplitudes are two to five times the paper's: over three
beats RA 0.87, LA 0.30 to 0.33 and LL 0.14 to 0.19 mV, against 0.4, 0.07 and 0.04. No single beat of
any of the patient's segments comes within tolerance on all three.''','''**Result: partially reproduced.** RA is the largest of the three limb potentials in patient 13 over
three beats (reading (a)) and in the closest single beat (b), as the paper says, but the amplitudes
are two to five times the paper's: over three beats RA 0.87 to 0.88, LA 0.30 to 0.33 and LL 0.14 to
0.19 mV, against 0.4, 0.07 and 0.04. No single beat of any of the patient's segments comes within
tolerance on all three. Over the whole first segment (c) the three are equal (1.80 to 1.81 mV), set
by a deflection common to all three in the first second (plotted range above).'''),
]
for a,b in rep:
    assert a in s, a[:60]
    s=s.replace(a,b)
open("build_nb.py","w").write(s)
E
. dev/bin/activate && python build_nb.py
```

```
written 78 cells
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'E'
s=open("build_nb.py").read()
a="by a deflection common to all three in the first second (plotted range above)."
assert a in s
s=s.replace(a,"by a deflection common to all three (the plotted ranges above are the same for the three).")
open("build_nb.py","w").write(s)
E
. $TMPDIR/dev/bin/activate && python $TMPDIR/build_nb.py; cat attempts/fouke-2025-01.yaml | sed -n '/^verifications/,$p' | head -5; grep -n "verifications\|required" schemas/attempt.schema.json | head -20
```

```
written 78 cells
cat: attempts/fouke-2025-01.yaml: No such file or directory
grep: schemas/attempt.schema.json: No such file or directory
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(s.get('required'));print(list(s['properties']))
print(json.dumps(s['properties']['findings'],indent=0)[:2500])
print(json.dumps(s['properties']['provenance'],indent=0)[:1500])
"; ls questions | head -3; ls attempts | grep moein
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'provenance', 'outcomes']
['schema_version', 'id', 'datasets', 'missing_datasets', 'paper', 'date', 'entry', 'deprecated', 'provenance', 'outcomes', 'verifications', 'findings', 'reconciliation', 'inputs', 'findings_review']
{
"description": "What the attempt found, whatever the outcomes: about the dataset itself (`about: data`, for its owner and the archive, shown on the dataset's page) or about the paper (`about: paper`, shown on the paper's page).",
"type": "array",
"items": {
"type": "object",
"additionalProperties": false,
"required": [
"kind",
"statement"
],
"properties": {
"kind": {
"enum": [
"metadata_error",
"data_missing",
"identifier_missing",
"metadata_insufficient",
"selection_undocumented",
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
o=s['properties']['outcomes']['items'];print(o.get('required'),list(o['properties']))
f=s['properties']['findings']['items'];print(list(f['properties']))
print(json.dumps(o['properties']['measured'])[:600])
print(json.dumps(s['properties']['datasets'])[:800])
"; date -u
```

```
['claim', 'outcome'] ['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed']
['kind', 'statement', 'found', 'about', 'severity', 'datasets', 'versions', 'fixed_in', 'notebook', 'output']
{"description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.", "oneOf": [{"type": "number"}, {"type": "array", "minItems": 1, "items": {"type": "number"}}]}
{"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").", "type": "array", "minItems": 1, "items": {"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.", "type": "object", "additionalProperties": false, "required": ["archive", "id", "version", "relation"], "properties": {"archive": {"description": "The archive that holds the dataset, in lower case: dandi, ebrains, openneuro, dryad, zenodo, figshare and so on.", "type": "string", "pattern": "^[a-z][a-z0-9-]*$"}, "id": {"description": "The dataset's identifier in that archive, e.g. 000003 on DANDI.", "type": "string", "minLength": 1}, "version": {"description": "The version the attempt read, e.g. 0.220127.0436, or dra
Sun Dec 20 23:08:55 UTC 2026
```

**Agent**

Now the entry files.

**Agent calls Bash**

```bash
cd entries/moeinzadeh-2020 && cat > entry.yaml <<'E'
schema_version: 1
name: moeinzadeh-2020
type: reproduction
title: The WCTECGdb dataset of Wilson Central Terminal recordings (Moeinzadeh et al. 2020)
description: Tests the findings of Moeinzadeh et al. (2020) on PhysioNet wctecgdb 1.0.1, 540 ten-second
  recordings from 92 patients holding the 12-lead ECG, the limb and chest electrode potentials referred
  to the right leg, and the Wilson Central Terminal. It checks the dataset's composition, signals,
  diagnoses and reconstructed leads, rebuilds the leads from the potentials (Table 4), and measures the
  WCT and limb amplitudes relative to lead II, the WCT polarity and its P and T waves. Version 1.0.0 is
  read as a variant.
license: Apache-2.0
notebooks:
- path: reproduce_moeinzadeh_2020.ipynb
  title: Reproducing Moeinzadeh et al. (2020) from PhysioNet wctecgdb
  runtime_minutes: 2
helpers:
- wct.py
related:
- id: physionet:wctecgdb/1.0.1
  relation: uses_data
- id: physionet:wctecgdb/1.0.0
  relation: uses_data
- id: doi:10.3390/s20113275
  relation: reproduces
E
printf "aiohttp\nfsspec\nmatplotlib\nnumpy\npandas\nrequests\nscipy\nwfdb\n" > requirements.in
cd ../.. && python tools/entry.py lock entries/moeinzadeh-2020 2>&1 | tail -5
```

```
wrote moeinzadeh-2020/requirements.lock.txt (Python 3.13, with hashes)
```

**Agent calls Write**

```json
{
 "file_path": "entries/moeinzadeh-2020/README.md",
 "content": "# Moeinzadeh et al. (2020) from PhysioNet wctecgdb\n\nTests the findings of [Moeinzadeh et al. (2020)](https://doi.org/10.3390/s20113275) on\n[PhysioNet wctecgdb 1.0.1](https://physionet.org/content/wctecgdb/1.0.1/), the Wilson Central\nTerminal ECG Database: 540 ten-second recordings from 92 patients, each with the 12-lead ECG, the\nlimb and chest electrode potentials referred to the right leg, and the WCT, raw and cleaned. Version\n1.0.0 is read too, as a variant, where it differs in what a claim uses.\n\n| Claim | Outcome |\n|---|---|\n| 540 segments from 92 patients, 27 women, mean age 65.23 years | Reproduced |\n| Each segment holds the 37 signals of Table 1 and age, sex and diagnosis | Reproduced |\n| Diagnoses of Table 2 (NSTEMI 23, not reported 10) | Not reproduced |\n| Reconstructed precordials in 8 segments of 5 patients (Table 3) | Reproduced |\n| Reconstructed leads correlate with recorded ones above 0.99 (Table 4) | Not reproduced |\n| Sprague and Geers errors of Table 4 | Not reproduced |\n| WCT / lead II 0.11 to 2.47, mean 0.78 (Figure 7a) | Not reproduced |\n| RA / lead II 0.01 to 2.7, mean 0.88 (Figure 7b) | Partially reproduced |\n| LA / lead II 0.038 to 6.41, mean 1.61 (Figure 7c) | Partially reproduced |\n| LL / lead II 0.007 to 1.78, mean 0.22 (Figure 7d) | Not reproduced |\n| On average LA > RA > LL relative to lead II | Reproduced |\n| RA above LA in 29 patients (Figure 6) | Reproduced (assumed) |\n| Patient 13, RA 0.4, LA 0.07, LL 0.04 mV (Figure 5) | Partially reproduced |\n| Patient 32's WCT is large relative to lead II (Figure 3) | Partially reproduced |\n| WCT polarity mostly positive; patients 44, 50, 67 (Figure 4) | Partially reproduced |\n| The WCT shows P and T waves | Reproduced (assumed) |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nIn version 1.0.1 the stored WCT signal is not the mean of the limb potentials stored with it (median\ncorrelation 0.62), while V1 to V6 equal UVi minus that mean; in version 1.0.0 the WCT is that mean.\nThe paper's Table 2 and Table 4 match version 1.0.0; its description of the cleaning matches 1.0.1.\nThe attempt record, with the reasons and the differences from the paper's method, is\n[`attempts/moeinzadeh-2020-01.yaml`](../../attempts/moeinzadeh-2020-01.yaml).\n\nChecks of the data made in the notebook: the SHA-256 of every file read against the version's\n`SHA256SUMS.txt`; signal names, units, sampling rate and length; that age, sex and diagnosis are\nconstant within each patient; ranges of every signal and clipping of the raw ones; the power at 50\nHz and above 150 Hz before and after cleaning; that the signals of a record share one clock (recorded\nleads against their reconstruction at lags of -100 to +100 ms); the R-peak detector against wfdb's\nGQRS; recordings deposited twice; and every signal of 1.0.1 against 1.0.0.\n\n- `reproduce_moeinzadeh_2020.ipynb`: the analysis. It takes about a minute, most of it reading the two\n  versions' 1080 files from PhysioNet's open bucket.\n- `wct.py`: reading a version's records with checksum checks, lead reconstruction, the Sprague and\n  Geers metric, R peaks, beat amplitudes, WCT polarity and P and T waves. Other notebooks on this\n  dataset can import it.\n"
}
```

```
File created successfully at: entries/moeinzadeh-2020/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; timeout 3000 python tools/entry.py all entries/moeinzadeh-2020 2>&1 | tail -30
```

```
Sun Dec 20 23:09:15 UTC 2026
Installed kernelspec registry-moeinzadeh-2020 in executed/moeinzadeh-2020/.venv/share/jupyter/kernels/registry-moeinzadeh-2020
0 error(s)
pass  reproduce_moeinzadeh_2020.ipynb  (54 s)
```

**Agent**

The entry passes its checks and runs in 54 s in the locked environment. Checking that the executed copy gives the same numbers:

**Agent calls Bash**

```bash
ls executed/moeinzadeh-2020/; python - <<'E'
import json
nb=json.load(open("executed/moeinzadeh-2020/reproduce_moeinzadeh_2020.ipynb"))
for i in [5,11,20,61,64,71,74,77]:
    c=nb["cells"][i]
    txt="".join("".join(o.get("text","")) for o in c.get("outputs",[]))
    print("==",i,c["metadata"].get("tags"),"\n",txt[-1500:])
E
```

```
reproduce_moeinzadeh_2020.ipynb
result.json
== 5 ['sanity'] 
                I-Raw  II-Raw  III-Raw  V1-Raw  V2-Raw  V3-Raw  V4-Raw  V5-Raw  V6-Raw  LA-Raw  RA-Raw  LL-Raw  UV1-Raw  UV2-Raw  UV3-Raw  UV4-Raw  UV5-Raw  UV6-Raw      I     II    III      V1     V2     V3     V4     V5     V6     LA     RA     LL    UV1    UV2    UV3    UV4    UV5    UV6    WCT
min_mV        -6.529  -9.225   -9.225 -16.513 -14.901  -6.446  -9.225  -7.889  -7.813  -9.225  -9.225  -9.225   -9.225   -9.225   -9.225   -9.225   -9.225   -9.225 -1.069 -1.128 -1.870 -10.678 -3.774 -3.921 -3.014 -2.240 -1.612 -5.319 -5.380 -5.289 -9.529 -5.238 -5.301 -5.361 -5.316 -5.300 -2.924
max_mV         7.058   6.980    9.143   9.225   8.129   9.225   8.149   5.250   9.099   9.225   9.225   9.225    9.225    9.225    9.225    9.225    9.225    9.225  1.821  1.812  2.203   7.775  7.167  2.992  3.466  2.437  2.142  5.304  5.388  5.349  8.200  7.212  5.243  5.465  5.397  5.215  3.509
median_ptp_mV  1.384   1.357    1.484   1.438   2.422   2.202   2.121   1.991   1.724   5.802   5.583   5.042    6.255    6.580    6.372    6.212    6.125    5.675  1.043  0.930  1.062   1.020  1.951  1.787  1.808  1.595  1.322  2.365  2.233  2.082  2.607  3.025  2.755  2.648  2.502  2.376  0.600

record-signals with more than 5% of samples at their extreme value (clipped): 88 ; raw: 88 ; e.g. [('patient005/seg01', 'UV1-Raw'), ('patient005/seg01', 'UV2-Raw'), ('patient006/seg05', 'UV2-Raw'), ('patient006/seg06', 'UV2-Raw')]

== 11 ['sanity'] 
 GQRS beats matched by ours within 100 ms: 975 of 977
beats found by ours: 1114, by GQRS: 977
heart rate (bpm): {'min': 44.0, '50%': 70.6, 'max': 145.0}
first segments with an RR interval above 1.5 times the median (possible missed beat or pause): [24, 28, 35, 69]
first segments with fewer than 5 R peaks (3 complete beats need 5): []

== 20 ['finding-wct-not-mean-of-limbs-versions'] 
 00
V4-Raw   1.000  1.000
[... 101 more lines not kept]
```

**Agent**

Executed numbers match. Before writing the record, two quick checks: whether 1.0.0 headers have the same encoding problem, and a better tag name for the version-comparison cell.

**Agent calls Bash**

```bash
. $TMPDIR/dev/bin/activate && cd entries/moeinzadeh-2020 && python - <<'E' 2>&1 | grep -v Warn
import wct
R0=wct.load_all("1.0.0")
print(sum(not r["hea_utf8"] for r in R0), len(R0))
E
cd $TMPDIR && sed -i 's/tags=\["finding-wct-not-mean-of-limbs-versions"\]/tags=["finding-versions"]/' build_nb.py && grep -c finding-versions build_nb.py && . dev/bin/activate && python build_nb.py
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/112bc1e6-c3a7-4524-ae52-c38517d89b7a/tool-results/bfwkqz399.txt

Preview (first 2KB):
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
  rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
grep -v "rdrecord\|^ *$" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/112bc1e6-c3a7-4524-ae52-c38517d89b7a/tool-results/bfwkqz399.txt | tail -5; grep -c finding-versions entries/moeinzadeh-2020/reproduce_moeinzadeh_2020.ipynb
```

```
0 540
1
written 78 cells
1
```

**Agent**

The encoding problem is new in 1.0.1 (all 1.0.0 headers are valid UTF-8). Writing the attempt record:

**Agent calls Write**

```json
{
 "file_path": "attempts/moeinzadeh-2020-01.yaml",
 "content": "schema_version: 3\nid: moeinzadeh-2020-01\ndatasets:\n- archive: physionet\n  id: wctecgdb\n  version: 1.0.1\n  doi: 10.13026/f73z-an96\n  relation: primary\npaper: doi:10.3390/s20113275\ndate: 2026-12-20\nentry: moeinzadeh-2020\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/50690488662\ninputs:\n- what: Version 1.0.0 of the same dataset (DOI 10.13026/wrn5-3v80), read as a variant where it differs\n    from 1.0.1 in what a claim uses. No outcome rests on it.\n  source: https://physionet.org/content/wctecgdb/1.0.0/ (doi:10.13026/wrn5-3v80)\n- what: The project page's release notes for 1.0.1 (dates of the versions, the change of the cleaning\n    band-pass from 0.05 to 20 Hz to 0.05 to 150 Hz, and the change of one diagnosis), read from the\n    Internet Archive's copy, as physionet.org did not answer from the runner. Used only to choose and\n    describe the version.\n  source: http://web.archive.org/web/20261106155720/https://physionet.org/content/wctecgdb/1.0.1/\noutcomes:\n- claim: dataset-composition\n  outcome: reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:dataset-composition\n  measured: [92, 540, 27, 1, 31, 65.23, 12.13]\n  notes: 92 patients, 540 segments, 27 women and 65 men, 1 to 31 segments per patient, mean age 65.228\n    years, SD 12.129 (sample) or 12.063 (population). Age, sex and diagnosis are the same in every\n    segment of a patient.\n- claim: table1-signals\n  outcome: reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:table1-signals\n  notes: All 540 records hold the 37 signals of Table 1 (18 cleaned, 18 raw, the cleaned WCT) and no\n    others, at 800 Hz for 8001 samples, in mV. Every header gives age, sex and diagnosis. The files name\n    the raw signals with \"-Raw\" where the paper writes \"-raw\".\n- claim: table2-diagnoses\n  outcome: not_reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:table2-diagnoses\n  measured: [22, 9, 7, 10]\n  notes: The headers hold 43 free-text labels for Table 2's 32 rows. Under the grouped reading (g), where\n    a label that extends a row's name counts in that row, 30 of 32 rows match; NSTEMI has 22 patients\n    against 23 and SVT 3 against 2 (measured is this reading). Under the spelling-only reading (s), 28\n    rows match; NSTEMI 21, atrial fibrillation 4, stable angina 6, syncope 0, and ten labels have no row.\n    Not reported is 10 under both. In version 1.0.0, under reading (g), all 32 rows match. The one\n    difference is patient060, whose diagnosis changed from NSTEMI in 1.0.0 to SVT in 1.0.1 (the release\n    notes name patient061). The paper's table therefore matches the earlier version's headers.\n  deviations:\n  - The criterion says spelling differences do not count but does not say how labels that add a detail\n    or a second diagnosis map to Table 2's rows; both readings, spelling only and grouped, are run, and\n    neither matches the table on 1.0.1.\n- claim: table3-reconstructed-precordials\n  outcome: reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:table3-reconstructed-precordials\n  measured: [8, 5]\n  notes: The header flag (\"Reconstruct Precordials\") is on exactly the 8 segments of patients 7, 8, 10,\n    14 and 31 and the leads of Table 3. Each flagged cleaned lead equals UVi minus the stored WCT to at\n    most 1.2e-4 mV, about two quantization steps (3.0e-5 to 8.6e-5 mV). Each flagged raw lead equals\n    UVi-raw minus the mean of LA-raw, RA-raw and LL-raw (reading b) to at most 1.75e-4 mV; with the\n    cleaned WCT (reading a) it differs by 5.2 to 8.1 mV, the raw DC offset.\n- claim: table4-correlation\n  outcome: not_reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:table4-correlation\n  measured: [0.9992, 0.9983, 0.9986, 0.7419, 0.8677, 0.8450, 0.8314, 0.8051, 0.7563]\n  notes: None of the 12 readings meets the criterion. With cleaned signals averaged over segments\n    (measured), the limb leads are within tolerance (I 0.9992, II 0.9983, III 0.9986) but V1 to V6,\n    reconstructed with the stored WCT, average 0.74 to 0.87 (segment medians 0.75 to 0.92). With raw\n    signals V1 averages 0.51 and V6 0.91. Averaging per patient, on the first segment, or leaving out\n    the Table 3 segments changes little. As variants, with the WCT taken as the mean of the cleaned\n    limb potentials, V3 to V6 average 0.992 to 0.998, V2 0.989 and V1 0.926. In version 1.0.0 (cleaned,\n    averaged over segments) all nine leads are above 0.99 and within 0.005 of Table 4 (0.9901 to\n    0.9979). The failure comes from the stored WCT of 1.0.1, which is not the mean of the limb\n    potentials (finding 1).\n  deviations:\n  - For the cleaned precordials the stored WCT signal is used, as the claims file has it and as the\n    paper reconstructs its own missing leads (Section 2, paragraph 6, \"As we recorded the potential of\n    chest electrodes (UV1:UV6) and the WCT signal, we are able to reconstruct the missing precordial\n    leads using Equation (4)\"). The mean of the cleaned limbs is shown as a variant only.\n  - Files read from PhysioNet's open bucket (physionet-open), the address physionet.org/files/wctecgdb/1.0.1/\n    redirects to, at the same versioned path; physionet.org did not answer from the runner.\n- claim: table4-sprague-geers\n  outcome: not_reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:table4-sprague-geers\n  measured: [-0.0051, -0.0040, -0.0090, 0.5447, 0.1800, 0.2131, 0.2543, 0.3094, 0.4303]\n  notes: None of the 24 readings puts all nine M within tolerance, and none has every M below 0.05.\n    Cleaned and averaged over segments with signed M (measured), the limb leads' M is -0.004 to -0.009,\n    smaller than Table 4's 0.012 to 0.023, and the precordials' 0.18 to 0.54; absolute M is 0.005 to\n    0.009 and 0.20 to 0.55. P is 0.010 to 0.013 for the limb leads and 0.14 to 0.21 for the precordials,\n    not 0; C is 0.013 to 0.62. In version 1.0.0 (cleaned, segments) absolute M is 0.015 to 0.032, every\n    lead above Table 4 by more than 10%, and P 0.018 to 0.041.\n- claim: fig7a-wct-amplitude\n  outcome: not_reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:fig7a-wct-amplitude\n  measured: [0.146, 4.366, 0.650]\n  assumed: true\n  notes: Under the eight readings the mean WCT/lead II ratio is 0.535 to 0.651 (tolerance 0.702 to\n    0.858), the smallest 0.117 to 0.170 and the largest 1.86 to 4.38. Measured is the first reading\n    (first segment, full cycle, mean over mean). With QRS windows on the first segment the smallest\n    (0.117) is within tolerance but the mean (0.536) and largest (1.86) are not. As variants, the WCT\n    taken as the mean of the cleaned limbs gives a mean of 0.852 with full-cycle windows over all\n    segments, within tolerance, with bounds 0.27 and 4.91 outside; version 1.0.0 gives means of 0.565\n    to 0.641.\n  deviations:\n  - The paper does not say which segment, which three beats, which window or how the ratio is formed;\n    the claims file's readings are all run, with the first three complete beats (its standard choice).\n  - The QRS window of reading (ii) is taken as R - 60 ms to R + 60 ms, an assumption (120 ms is the\n    usual upper limit of a normal QRS); the paper gives no width.\n  - R peaks are found on cleaned lead II with a band-pass energy detector (a standard choice); it finds\n    975 of the 977 beats wfdb's GQRS finds on the first segments.\n- claim: fig7b-ra-amplitude\n  outcome: partially_reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:fig7b-ra-amplitude\n  measured: [0.770, 1.473, 0.967]\n  assumed: true\n  notes: The mean RA/lead II ratio is within tolerance (0.792 to 0.968) under one reading, QRS window,\n    mean over segments, mean over mean (0.967, measured); under the other seven it is 0.968 to 1.131.\n    The smallest ratio is 0.737 to 0.770 under every reading against 0.01, and the largest 1.47 to 4.97\n    against 2.7. The partial outcome rests on one reading at the edge of tolerance and on the assumed\n    QRS window. In version 1.0.0 the mean is 0.888 to 0.941 under every reading and the largest 2.70\n    with full-cycle windows, but the smallest is 0.555 to 0.630.\n  deviations:\n  - As fig7a-wct-amplitude (readings of the claims file, the assumed QRS window, the R-peak detector).\n- claim: fig7c-la-amplitude\n  outcome: partially_reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:fig7c-la-amplitude\n  measured: [0.205, 5.247, 1.495]\n  assumed: true\n  notes: With full-cycle windows the mean LA/lead II ratio is 1.495 to 1.501, within tolerance (1.449 to\n    1.771); with QRS windows it is 1.352 to 1.365, outside. The smallest ratio is 0.204 to 0.244 against\n    0.038 and the largest 5.25 to 5.53 against 6.41 (lower limit 5.77) under every reading. Version\n    1.0.0 gives means of 1.248 to 1.321.\n  deviations:\n  - As fig7a-wct-amplitude.\n- claim: fig7d-ll-not-negligible\n  outcome: not_reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:fig7d-ll-not-negligible\n  measured: [0.098, 4.903, 0.607]\n  assumed: true\n  notes: The mean LL/lead II ratio is 0.314 to 0.608 under the eight readings, against 0.22 (limit\n    0.242); the smallest is 0.071 to 0.100 against 0.007, the largest 1.21 to 4.92 against 1.78. The LL\n    potential is not negligible in many patients, as the statement says, but the values differ. In\n    version 1.0.0 the QRS-window means (0.216 to 0.218) are within tolerance, with bounds 0.054 to 0.063\n    and 0.74 to 0.93 outside.\n  deviations:\n  - As fig7a-wct-amplitude.\n- claim: limb-mean-order\n  outcome: reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:limb-mean-order\n  assumed: true\n  notes: Under all eight readings the mean ratios rank LA (1.352 to 1.501) above RA (0.967 to 1.131)\n    above LL (0.314 to 0.608). The values themselves differ from the paper's (fig7b to fig7d).\n  deviations:\n  - As fig7a-wct-amplitude.\n- claim: fig6-ra-above-la\n  outcome: reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:fig6-ra-above-la\n  measured: 29\n  assumed: true\n  notes: RA is above LA (relative to lead II) in 29 of 92 patients with full-cycle windows averaged over\n    each patient's segments (both ratio readings), and in 31 with QRS windows averaged over segments;\n    on the first segment alone the count is 32 (full cycle) or 37 (QRS), outside 26 to 31. 17 patients\n    have an RA/LA ratio between 0.9 and 1.1, so the count is sensitive to the method. In version 1.0.0\n    the count is 33 to 38.\n  deviations:\n  - As fig7a-wct-amplitude. The outcome rests on the segment reading (b), each segment averaged per\n    patient.\n- claim: fig5-patient13-ra-dominant\n  outcome: partially_reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:fig5-patient13-ra-dominant\n  measured: [0.866, 0.304, 0.190]\n  assumed: true\n  notes: In patient 13 RA is the largest limb potential over three beats (RA 0.866 to 0.878, LA 0.300 to\n    0.326, LL 0.142 to 0.190 mV) and in the single beat closest to the paper's values (0.866, 0.220,\n    0.124 mV, of 106 beats in 5 segments), but every value is two to five times the paper's 0.4, 0.07\n    and 0.04 mV. Over the whole first segment the three are 1.80 to 1.81 mV, set by a deflection common\n    to all three. Version 1.0.0 gives 0.814, 0.270 and 0.140 mV.\n  deviations:\n  - As fig7a-wct-amplitude. For reading (b) every complete beat of every segment, in full-cycle and QRS\n    windows, was searched for the one closest to the paper's values.\n- claim: fig3-patient32-large-wct\n  outcome: partially_reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:fig3-patient32-large-wct\n  assumed: true\n  notes: Patient 32's WCT/lead II ratio is 0.665 to 0.698 under the eight readings, below 1 under every\n    one, and above the mean over patients (0.535 to 0.651) under every one, ranking 25th to 32nd of 92.\n    It is below the paper's mean of 0.78.\n  deviations:\n  - As fig7a-wct-amplitude.\n- claim: fig4-wct-polarity\n  outcome: partially_reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:fig4-wct-polarity\n  assumed: true\n  notes: With the 80% neutral threshold 56 of 92 patients are positive, 29 negative and 7 neutral, so the\n    ordering holds; patients 44 (positive) and 50 (negative) are classed as in Figure 4, but patient 67\n    is negative (positive peak 0.052, negative 0.145 mV, ratio 0.36), not neutral. With the 50%\n    threshold 41 are positive, 22 negative and 29 neutral, and the ordering fails. With the WCT taken\n    as the mean of the limbs the counts are 56, 28 and 8; in version 1.0.0, 51, 30 and 11; patient 67 is\n    negative in every variant.\n  deviations:\n  - The QRS window is R +- 60 ms (assumed, as in fig7a-wct-amplitude) and the PR baseline the median of\n    R - 100 to R - 50 ms of the WCT, a standard choice; the paper defines neutral only as approximately\n    equal deflections (Section 4, paragraph 1).\n- claim: wct-p-and-t-waves\n  outcome: reproduced\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: claim:wct-p-and-t-waves\n  assumed: true\n  notes: In the beat-averaged WCT of each patient's first segment, a deflection above three times the SD\n    of the averaged WCT in the TP segment is present in lead II's P-wave window in 73 of 77 patients\n    without atrial fibrillation or flutter, and in its T-wave window in 84 of 92. Lead II, as a\n    reference, has both in every patient. The median WCT P and T deflections are 0.048 and 0.049 mV\n    against a median TP SD of 0.0038 mV. With the SD across beats of the WCT's TP level (a stricter\n    variant, median 0.024 mV) only 25 and 31 patients pass, so the outcome rests on the criterion's\n    detection rule.\n  deviations:\n  - The P and T windows (lead II's largest deflection between max(R - 300 ms, the TP end) and R - 80\n    ms, and between R + 150 ms and R + 0.55 RR, +-40 and +-80 ms around it) and the TP segment (the\n    first 60 ms of a template from R - 0.45 RR) are standard choices; the claims file gives the rule\n    and the paper gives no measure.\nfindings:\n- kind: other\n  about: data\n  severity: critical\n  versions: [1.0.1]\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: finding-wct-not-mean-of-limbs\n  statement: In version 1.0.1 the WCT signal is not the mean of the LA, RA and LL signals stored with it,\n    though the paper and the project page define the WCT as that mean. Over the 540 records the\n    correlation of WCT with (LA + RA + LL) / 3 has a median of 0.62 (5th percentile 0.22) and is below\n    0.9 in 440, and its SD is a median 0.49 of the mean's. The recorded precordial leads agree with the\n    limb potentials, not with the WCT signal; V4 correlates with UV4 minus the limb mean at a median of\n    1.000, and with UV4 minus the WCT signal at 0.89. In the 1 to 40 Hz band the 1.0.1 WCT follows the\n    1.0.0 WCT (median r 0.978) more closely than the 1.0.1 limbs (0.804), so the WCT was apparently not\n    rebuilt when 1.0.1 re-cleaned the limb and chest potentials. In version 1.0.0 the WCT is exactly the\n    mean of the limb potentials (r = 1.000). Any use of the 1.0.1 WCT, alone or to rebuild the precordial\n    leads, gives results that disagree with the other signals of the same record, and nothing in the\n    files says so.\n- kind: format_error\n  severity: minor\n  versions: [1.0.1]\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: finding-header-encoding\n  statement: 144 of 540 headers (28 patients) contain the byte 0xA0, a Latin-1 no-break space, in the\n    diagnosis comment, so they are not valid UTF-8 or ASCII text. wfdb reads them, but a reader that\n    decodes the header as UTF-8 fails. The headers of version 1.0.0 are all valid UTF-8.\n- kind: metadata_error\n  severity: minor\n  notebook: reproduce_moeinzadeh_2020.ipynb\n  output: finding-versions\n  statement: The 1.0.1 release notes say that patient061's diagnosis changed from NSTEMI to SVT. In the\n    files, the diagnosis that changed between 1.0.0 and 1.0.1 is patient060's (3 segments); patient061's\n    is the same in both versions.\n- kind: metadata_insufficient\n  severity: minor\n  statement: The diagnoses are free text with 43 distinct labels for the 32 rows of the paper's Table 2,\n    including typing errors (\"Atypica chest pain\", \"Congestive Cardic failure\", \"Type 2 Myocaridal\n    infarctoin\") and combined labels (\"Non ST segment elevation myocardial infarction (NSTEMI)- rapid\n    Atrial fibrillation\"). No coding or mapping to the table's rows is given, so counts by diagnosis\n    depend on how a user groups the labels.\n- kind: other\n  about: paper\n  statement: The paper names no version of the dataset. Its Table 2 counts and Table 4 correlations match\n    version 1.0.0 (all 32 rows of Table 2 under the grouped reading; all nine correlations within 0.005),\n    while its Section 2 describes the 0.05 to 149 Hz cleaning that the release notes give for 1.0.1 (1.0.0\n    was cleaned at 0.05 to 20 Hz). On 1.0.1, the version a user gets today, neither table is reproduced.\n- kind: paper_inconsistency\n  statement: Table 4 gives a Sprague and Geers phase error P of 0 for every lead, with correlations of\n    0.992 to 0.998. Under the metric of the paper's refs 15 and 16, P is arccos of the normalized\n    product over pi and cannot be 0 when the correlation is below 1; the same signals give P of 0.018\n    to 0.041 in version 1.0.0 and 0.010 to 0.21 in 1.0.1. The flattened text lacks the equations, so the\n    form the paper used cannot be checked.\n- kind: methods_unavailable\n  statement: Questions for the paper's authors on Figures 3 to 7. Which segment of each patient, which\n    three beats, and which window (the full cardiac cycle or the QRS, and its width) give the peak to\n    peak amplitudes, and is the ratio to lead II the mean over the three beats or the mean of per-beat\n    ratios? Was the stored WCT signal or the mean of LA, RA and LL used, and on which version? This\n    attempt used the first three complete beats, full-cycle windows and an R +- 60 ms QRS window; RA/LA\n    counts range from 29 to 37 and the WCT/lead II mean from 0.54 to 0.65 across these readings. For\n    Figure 4, what threshold makes a QRS neutral (80% and 50% give 7 and 29 neutral patients), and for\n    the P and T waves, what measure shows that the WCT has them?\n- kind: methods_unavailable\n  statement: Questions for the paper's authors on Table 4. Are the averages \"for 92 patients\" over all\n    540 segments, over patient means, or over one segment per patient, and were the 8 segments with\n    reconstructed precordials included? Were the cleaned or the raw signals compared? The readings\n    differ by up to 0.04 in correlation on version 1.0.0 and do not change the outcome on 1.0.1.\n"
}
```

```
File created successfully at: attempts/moeinzadeh-2020-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
date -u; timeout 3000 python tools/entry.py all entries/moeinzadeh-2020 2>&1 | tail -30
```

```
Sun Dec 20 23:12:14 UTC 2026
error: attempts/moeinzadeh-2020-01.yaml: dataset wctecgdb version '1.0.1' differs from '1.0.0' in entry.yaml
1 error(s)
```

**Agent**

The checker reads the `physionet:wctecgdb/1.0.0` relation as a version conflict. 1.0.0 is listed under `inputs` in the record, so I'm dropping it from entry.yaml:

**Agent calls Bash**

```bash
python - <<'E'
p="entries/moeinzadeh-2020/entry.yaml"; s=open(p).read()
s=s.replace("- id: physionet:wctecgdb/1.0.0\n  relation: uses_data\n","")
open(p,"w").write(s)
E
timeout 3000 python tools/entry.py all entries/moeinzadeh-2020 2>&1 | tail -30
```

```
Installed kernelspec registry-moeinzadeh-2020 in executed/moeinzadeh-2020/.venv/share/jupyter/kernels/registry-moeinzadeh-2020
0 error(s)
pass  reproduce_moeinzadeh_2020.ipynb  (53 s)
```

**Agent**

Run passes. One sentence in the record overstates the Table 4 spread; fixing it, then building the handover:

**Agent calls Bash**

```bash
python - <<'E'
p="attempts/moeinzadeh-2020-01.yaml"; s=open(p).read()
a="""Were the cleaned or the raw signals compared? The readings
    differ by up to 0.04 in correlation on version 1.0.0 and do not change the outcome on 1.0.1."""
assert a in s
s=s.replace(a,"""Were the cleaned or the raw signals compared? On version 1.0.0
    the cleaned readings differ by up to 0.007 in correlation, and only the average over segments puts
    every lead above 0.99; raw signals give V1 near 0.51. No reading changes the outcome on 1.0.1.""")
open(p,"w").write(s)
E
python tools/entry.py check entries/moeinzadeh-2020 2>&1 | tail -3; python tools/entry.py handover entries/moeinzadeh-2020 2>&1 | tail -5; ls executed/moeinzadeh-2020/handover; git status --short; date -u
```

```
0 error(s)
wrote executed/moeinzadeh-2020/handover
moeinzadeh-2020.yaml
reproduce_moeinzadeh_2020.ipynb
wct.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? attempts/moeinzadeh-2020-01.yaml
?? entries/moeinzadeh-2020/
?? scripts
Sun Dec 20 23:13:59 UTC 2026
```

**Agent**

I've done steps 1 to 6 for moeinzadeh-2020 on wctecgdb 1.0.1: the notebook runs in 53 s in a clean environment, `entry.py check` reports no errors, and the handover is built. Of the 16 claims, 6 are reproduced, 5 partially reproduced, 5 not reproduced and none blocked. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| dataset-composition | reproduced |
| table1-signals | reproduced |
| table2-diagnoses | not reproduced (NSTEMI 22 against 23, SVT 3 against 2) |
| table3-reconstructed-precordials | reproduced |
| table4-correlation | not reproduced (V1 to V6 average 0.74 to 0.87) |
| table4-sprague-geers | not reproduced |
| fig7a-wct-amplitude | not reproduced (assumed) |
| fig7b-ra-amplitude | partially reproduced (assumed) |
| fig7c-la-amplitude | partially reproduced (assumed) |
| fig7d-ll-not-negligible | not reproduced (assumed) |
| limb-mean-order | reproduced (assumed) |
| fig6-ra-above-la | reproduced, 29 patients (assumed) |
| fig5-patient13-ra-dominant | partially reproduced (assumed) |
| fig3-patient32-large-wct | partially reproduced (assumed) |
| fig4-wct-polarity | partially reproduced (assumed) |
| wct-p-and-t-waves | reproduced (assumed) |

## 2. What was found

**About the dataset**
- **Critical.** In 1.0.1 the stored WCT signal is not the mean of the LA, RA and LL signals stored beside it (median r 0.62; below 0.9 in 440 of 540 records). The recorded V1 to V6 do equal UVi minus that mean (V4 median r 1.000). The 1.0.1 WCT follows the 1.0.0 WCT, so it was apparently not rebuilt when 1.0.1 re-cleaned the limb and chest signals. In 1.0.0 the WCT is exactly the mean. This is what makes Table 4 fail on 1.0.1.
- **The paper's tables match the older version.** On 1.0.0, Table 2 matches on all 32 rows and the nine Table 4 correlations are within 0.005. Yet the paper's description of the cleaning (0.05 to 149 Hz) matches 1.0.1, and it names no version. The Table 2 difference is one patient whose diagnosis changed between versions. The release notes name patient061, but the header that changed is patient060's.
- **Minor.**
  - 144 of the 1.0.1 headers contain a byte that is not valid UTF-8 (all of 1.0.0's are valid).
  - Diagnoses are free text: 43 labels, some misspelt, for Table 2's 32 rows.
  - Table 4 prints a phase error of 0 for every lead, which the cited metric cannot give with correlations below 1.

**Assumptions.** The QRS window is R ± 60 ms (the paper gives no width). R peaks come from my own detector on lead II; it agrees with wfdb's GQRS on 975 of 977 beats. The PR baseline window and the P/T windows are standard choices. In the cleaned Table 4 reading I used the stored WCT, citing Section 2, paragraph 6; the mean of the limbs is shown only as a variant.

**Questions for the paper's authors** (recorded as two `methods_unavailable` findings): which segments, beats, window and ratio give Figures 3 to 7; the neutral threshold for Figure 4; how P and T waves were judged; how Table 4 was averaged; and which version and which WCT were used.

**Questions for a reader:** none.

## 3. Where the protocol was unclear, wrong or missing something
1. physionet.org timed out from the runner, sandboxed or not. I read the `physionet-open` S3 bucket at the same versioned paths and pointed wfdb's index URL there, then recorded this as a deviation.
2. The protocol gives no way to learn version dates when the archive's page cannot be reached. I read the project page from the Internet Archive and listed it under `inputs`.
3. `entry.py check` rejects a second version of the same dataset under `related`. I removed 1.0.0 from entry.yaml and listed it under `inputs` as a variant.
4. A finding seen in the pinned version but absent from an *earlier* one has no field: `fixed_in` is only for later versions. I gave `versions: [1.0.1]` and said so in the statement.
5. The "measured" rule covers several readings that match, not the case where none matches. I recorded the first listed reading, or the one a partial outcome rests on, and said which in the notes.
6. Table 2's criterion says spelling differences don't count, but not how combined diagnosis labels map to rows. I ran a spelling-only and a grouped reading; neither matches on 1.0.1.

## 4. Runtime and failures
The work took about 28 minutes (22:46 to 23:14 UTC). The notebook runs in 53 s with a peak memory of 1.6 GB, reading both versions (1080 files each). Nothing failed besides the physionet.org connection. Some untracked dotfiles (`.bashrc`, `.idea`, `scripts` and others) appeared in the repository root, I believe from the environment; I did not create or touch them, and the workflow should leave them out of the commit.

Files are in `entries/moeinzadeh-2020/`:
- `reproduce_moeinzadeh_2020.ipynb`
- `wct.py`
- `entry.yaml`
- `README.md`
- `requirements.in`
- `requirements.lock.txt`

The record is `attempts/moeinzadeh-2020-01.yaml`.

## End of run

61 turns, 23 minutes, $5.20 at API prices, result: success.
