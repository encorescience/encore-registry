# connolly-2024-seizure · author · run 52260948737

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls paper entries claims attempts docs docs/archives tools; wc docs/*.md; cat docs/protocol.md
```

```
<persisted-output>
Output too large (79.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1c32c581-29a0-4649-b8e8-7f3b339957d6/tool-results/btg1woqu6.txt

Preview (first 2KB):
Mon Dec 28 09:04:22 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/connolly-2024-seizure.yaml; cat docs/archives/dandi.md
```

```
<persisted-output>
Output too large (46.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1c32c581-29a0-4649-b8e8-7f3b339957d6/tool-results/bm0ln5ucp.txt

Preview (first 2KB):
# Claims for Connolly et al. (2024), PLOS ONE, doi:10.1371/journal.pone.0307906.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PubMed Central PMC11356443, JATS XML flattened), full text with
# Methods, and the whole supplement (S1 File and S1 to S6 Tables, DOCX). Figures 1 to 6 were read as
# images from the PLOS ONE site, because the stored text has none and S6 Table prints no
# significance marks. The peer review published with the paper was also read; it adds no method.
# The paper links no analysis code, so no code was read. The dataset's title and description on
# the archive were read; its files and data were not.
#
# Data the paper used, as it reports them:
# - Two rhesus macaques, one male and one female, NHP 1 and NHP 2. Focal temporal lobe seizures were
#   induced by penicillin injected in the right hippocampus (HPC), 6,000 to 10,000 I.U. per session,
#   giving multiple seizures over 4 to 6 hours. Injections were at least 2 weeks apart. The number of
#   sessions is not given.
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
wc -c docs/protocol.md; head -c 24000 docs/protocol.md
```

```
50016 docs/protocol.md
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
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 docs/protocol.md | head -c 25000
```

```
sessions, decoding the annotations with the labels shifted in time), and name any
session where this could not be established. A description that a check
supports but does not prove is reported as consistent with the data, not as
shown. Where they disagree, trust the data, say so in the notebook,
and record it as a finding. A check that passed is not a finding: the
notebook shows it, and the entry's README says which checks were made.

Show each problem in the data with code. Give it a cell of its own, tagged
`finding-<short-name>`, that loads only what it needs and prints the values
that show the problem (the two recordings' correlation, the timestamps that
are not seconds, the counts that differ), in a few lines that a reader could
copy and run. The finding in the attempt record names that cell, and the
dataset's page links to it, as a claim's outcome links to the cell that
tests it.

### 3. Write the entry

An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
module.
[... 396 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +49001 docs/protocol.md | head -c 28000
```

```
ome rests on (`assumed`) is stated and reasonable.
2. Check every sentence of the conclusions and the summary against the
   outputs. Quote any that the numbers do not support.
3. Say which of your earlier points are resolved, and list what remains that
   bears on a conclusion.
4. For each finding the record rates `critical`, say whether the notebook's
   outputs show what it states, and whether `critical` is the rating the
   attempt record's rules give it. Where you would rate it otherwise, give
   your rating.

Take counts of claims and outcomes from the attempt record, not from a
report or a summary table.

### Round 3: proposed changes

Run only when the final revision proposed changes of outcome. Review each
proposal and the analysis behind it as in round 1, and say whether you agree
with the proposed outcome. Nothing else is reviewed.

The verifier does not edit the entry. It does not download the dataset or
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 claims/connolly-2024-seizure.yaml
```

```
# Claims for Connolly et al. (2024), PLOS ONE, doi:10.1371/journal.pone.0307906.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record (PubMed Central PMC11356443, JATS XML flattened), full text with
# Methods, and the whole supplement (S1 File and S1 to S6 Tables, DOCX). Figures 1 to 6 were read as
# images from the PLOS ONE site, because the stored text has none and S6 Table prints no
# significance marks. The peer review published with the paper was also read; it adds no method.
# The paper links no analysis code, so no code was read. The dataset's title and description on
# the archive were read; its files and data were not.
#
# Data the paper used, as it reports them:
# - Two rhesus macaques, one male and one female, NHP 1 and NHP 2. Focal temporal lobe seizures were
#   induced by penicillin injected in the right hippocampus (HPC), 6,000 to 10,000 I.U. per session,
#   giving multiple seizures over 4 to 6 hours. Injections were at least 2 weeks apart. The number of
#   sessions is not given.
# - 73 seizures, 14 in NHP 1 and 59 in NHP 2, marked by hand in Spike 2.
# - Local field potential (LFP) from the HPC and the substantia nigra (SN) at the same time, each with
#   a 12-contact electrode (4 rings of 3 segments), sampled at 2 kHz with a Blackrock Cerebus. NHP 2
#   also had a chronic HPC lead (DIXI D08-15AM) and 2 ECoG electrodes over the ipsilateral
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 claims/connolly-2024-seizure.yaml; cat docs/archives/dandi.md
```

```
nferroni
    n: 44 LAF and 18 HAS seizures
  expected:
  - quantity: LAF pre-ictal HPC/SN coherence at 1-7 Hz
    value: 0.56
    tolerance: 0.056
  - quantity: HAS pre-ictal HPC/SN coherence at 1-7 Hz
    value: 0.68
    tolerance: 0.068
  - quantity: LAF pre-ictal HPC/SN coherence at 13-25 Hz
    value: 0.55
    tolerance: 0.055
  - quantity: HAS pre-ictal HPC/SN coherence at 13-25 Hz
    value: 0.63
    tolerance: 0.063
  depends_on:
  - fig4c-onset-patterns
  criterion: Measures and open readings as M1 to M5 and M7 in fig2e-hpc-power-onset, on the pre-ictal
    HPC/SN coherence, pooled over animals, HAS against LAF by a Mann-Whitney Rank Sum test with
    Bonferroni correction (Methods 2.5.3, Figure 4 legend). Reproduced when HAS is higher with
[... 428 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper entries/fouke-2025 executed 2>&1 | head -40; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat papers/datasets/connolly-2024-seizure.yaml; ls papers questions | head -30; ls papers/author-notes entries/connolly* attempts/connolly* questions/connolly*; head -c 9000 attempts/fouke-2025-01.yaml
```

```
ls: cannot access 'executed': No such file or directory
entries/fouke-2025:
total 140
drwxr-xr-x   2 runner runner  4096 Dec 28 08:55 .
drwxr-xr-x 534 runner runner 20480 Dec 28 08:55 ..
-rw-r--r--   1 runner runner  2144 Dec 28 08:55 README.md
-rw-r--r--   1 runner runner   907 Dec 28 08:55 entry.yaml
-rw-r--r--   1 runner runner 16218 Dec 28 08:55 omr.py
-rw-r--r--   1 runner runner 79403 Dec 28 08:55 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Dec 28 08:55 requirements.in
-rw-r--r--   1 runner runner  5989 Dec 28 08:55 requirements.lock.txt

paper:
total 160
drwxr-xr-x  2 runner runner  4096 Dec 28 09:04 .
drwxr-xr-x 20 runner runner  4096 Dec 28 09:04 ..
-rw-r--r--  1 runner runner 14733 Dec 28 09:04 10.1371-journal.pone.0307906.supp-pone.0307906.s001.docx
-rw-r--r--  1 runner runner 15545 Dec 28 09:04 10.1371-journal.pone.0307906.supp-pone.0307906.s002.docx
-rw-r--r--  1 runner runner 14830 Dec 28 09:04 10.1371-journal.pone.0307906.supp-pone.0307906.s003.docx
-rw-r--r--  1 runner runner 16188 Dec 28 09:04 10.1371-journal.pone.0307906.supp-pone.0307906.s004.docx
[... 265 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 14000 README.md; echo; echo =======; head -c 14000 docs/design.md
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
here: the notebooks when it works, and the reason when it does not.

- **For the archive:** evidence of whether each dandiset is complete and
  accurate enough to support the findings of its paper.
- **For analysts:** working notebooks to build new analyses on.

Status: pilot. All eight pilot targets have been attempted and checked by an
independent agent.

**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.

## Reading the outcomes

An outcome says what one attempt could recover from the data in a dandiset,
[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/001069/versions/ ; echo; curl -s https://api.dandiarchive.org/api/dandisets/001069/ ; echo; V=$(curl -s https://api.dandiarchive.org/api/dandisets/001069/ | python3 -c "import json,sys; v=json.load(sys.stdin)['most_recent_published_version']; print(v['version'] if v else 'draft')"); echo $V; curl -s https://api.dandiarchive.org/api/dandisets/001069/versions/$V/ | head -c 6000; echo; curl -s "https://api.dandiarchive.org/api/dandisets/001069/versions/$V/assets/?page_size=200" | python3 -c "
import json,sys
d=json.load(sys.stdin);print(d['count'])
for a in d['results']: print(a['path'],a['size'],a['created'][:10],a['asset_id'])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
head -c 25000 paper/10.1371-journal.pone.0307906.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +25001 paper/10.1371-journal.pone.0307906.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; nproc; which uv python python3; python3 -V; cat .gitignore; mkdir -p $TMPDIR/w; cd $TMPDIR/w && uv venv -q --python 3.12 v && uv pip install -q --python v/bin/python h5py remfile pynwb dandi numpy scipy pandas matplotlib 2>&1 | tail -3; echo $TMPDIR
```

```
Mon Dec 28 09:04:42 UTC 2026
4
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
Python 3.13.18
__pycache__/
*.pyc
.ipynb_checkpoints/
.venv/
.DS_Store
executed/
site/
paper/
targets/local.json

# The protocol, laid over the checkout from encore-protocol at the version protocol.lock names
# (tools/protocol.sh). A file the protocol adds needs a line here; CI checks that laying it leaves the checkout clean.
/.protocol/
/docs/agents/
[... 37 more lines not kept]
```

**Agent**

Now the files: every group, dataset and table column.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > survey.py <<'E'
import h5py, remfile, requests, numpy as np
V="0.240621.2139"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/001069/versions/{V}/assets/?page_size=100&metadata=true").json()["results"]
for i,a in enumerate(sorted(r,key=lambda a:a["path"])):
    m=a["metadata"]; print("=====",a["path"],a["size"], m.get("dateCreated"), m.get("wasAttributedTo"))
    f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),"r")
    def v(n,o):
        if isinstance(o,h5py.Group):
            if i in(0,6): print("G",n,{k:x for k,x in o.attrs.items() if k not in("namespace","object_id")}) if not n.startswith("specifications") else None
            return
        if n.startswith("specifications"): return
        s=""
        if o.size<=400 or o.shape==(): s=o[()]
        at={k:x for k,x in o.attrs.items() if k not in("namespace","object_id")}
        if i in(0,6) or o.size>400 or 'electrodes' not in n: print("D",n,o.shape,o.dtype,at,str(s)[:900].replace("\n"," "))
    f.visititems(v)
E
time v/bin/python survey.py > survey.txt; wc survey.txt; head -c 28000 survey.txt
```

```
real	0m8.135s
user	0m1.261s
sys	0m0.106s
  186  2282 25673 survey.txt
===== sub-Dory/sub-Dory_ses-2021-05-19-001_ecephys.nwb 483493506 None [{'age': {'value': 'P7Y', 'unitText': 'ISO-8601 duration', 'schemaKey': 'PropertyValue', 'valueReference': {'value': 'dandi:BirthReference', 'schemaKey': 'PropertyValue'}}, 'sex': {'name': 'Female', 'schemaKey': 'SexType', 'identifier': 'http://purl.obolibrary.org/obo/PATO_0000383'}, 'species': {'name': 'Macaca mulatta - Rhesus monkey', 'schemaKey': 'SpeciesType', 'identifier': 'http://purl.obolibrary.org/obo/NCBITaxon_9544'}, 'schemaKey': 'Participant', 'identifier': 'Dory'}]
G acquisition {}
G acquisition/ElectricalSeries {'comments': 'no comments', 'description': 'Acquisition traces for the ElectricalSeries.', 'neurodata_type': 'ElectricalSeries'}
D acquisition/ElectricalSeries/channel_conversion (35,) float64 {'axis': np.int32(1)} [  0.25         0.25         0.25         0.25         0.25    0.25         0.25         0.25         0.25         0.25    0.25         0.25         0.25         0.25         0.25    0.25         0.25         0.25         0.25         0.25    0.25         0.25         0.25         0.25         0.25    0.25         0.25         0.25         0.25         0.25  152.59254738 152.59254738 152.59254738 152.59254738 152.59254738]
D acquisition/ElectricalSeries/data (9877738, 35) int16 {'conversion': np.float64(1e-06), 'offset': np.float64(0.0), 'resolution': np.float64(-1.0), 'unit': 'volts'} 
D acquisition/ElectricalSeries/electrodes (35,) int32 {'description': 'electrode_table_region', 'neurodata_type': 'DynamicTableRegion', 'table': <HDF5 object reference>} [ 0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23  24 25 26 27 28 29 30 31 32 33 34]
D acquisition/ElectricalSeries/starting_time () float64 {'rate': np.float64(2000.0), 'unit': 'seconds'} 0.0
G analysis {}
D file_create_date (1,) object {} [b'2024-06-21T16:56:02.330917-04:00']
G general {}
G general/devices {}
G general/devic
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > feat.py <<'E'
import h5py, remfile, requests, numpy as np, time, resource, sys
from scipy import signal
V="0.240621.2139"
r=requests.get(f"https://api.dandiarchive.org/api/dandisets/001069/versions/{V}/assets/?page_size=100").json()["results"]
bands=[(1,7),(8,12),(13,25),(30,55),(65,115)]
out={}
for a in sorted(r,key=lambda a:a["path"]):
    t0=time.time(); k=a["path"].split("ses-")[1][:-13]
    f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),"r")
    d=f["acquisition/ElectricalSeries/data"]; n=d.shape[0]
    names=[x.decode() for x in f["general/extracellular_ephys/electrodes/channel_name"][:]]
    print(k,d.shape,"chunks",d.chunks,d.compression)
    P=[];st=[];rms=[]
    step=2000*300
    for s in range(0,n,step):
        x=d[s:s+step].astype(np.float32)
        nch=sum(c.startswith("chan") for c in names)
        st.append((x.min(0),x.max(0),(np.abs(x)>=32760).sum(0)))
        w=x.shape[0]//500*500
        if w==0: continue
        x=x[:w,:]
        x=x-x.mean(0)
        # 0.25 s bins: 1s hann windows
        fq,t,S=signal.spectrogram(x,fs=2000,window="hann",nperseg=2000,noverlap=1500,axis=0,detrend="constant")
        # S: f, ch, t
        P.append(np.stack([S[(fq>=lo)&(fq<=hi)].mean(0) for lo,hi in bands]).astype(np.float32))
        rms.append(s/2000+t)
    out[k+"_P"]=np.concatenate(P,2); out[k+"_t"]=np.concatenate(rms); out[k+"_ch"]=np.array(names)
    print("  dur min",n/2000/60,"min",np.min([z[0] for z in st],0).astype(int),"max",np.max([z[1] for z in st],0).astype(int),"sat",np.sum([z[2] for z in st],0))
    print("  time",round(time.time()-t0,1),"rss",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,flush=True)
np.savez("feat.npz",**out)
E
time v/bin/python feat.py; date -u
```

**Agent calls Bash**

```bash
for i in 2 3 4; do echo "== s00$i"; python3 - paper/10.1371-journal.pone.0307906.supp-pone.0307906.s00$i.docx <<'E'
import zipfile,re,sys
x=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode()
for row in re.findall(r'<w:tr[ >].*?</w:tr>',x,re.S):
    print(' | '.join(''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>',c)) for c in re.findall(r'<w:tc>.*?</w:tc>',row,re.S)))
print(''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>',re.sub(r'<w:tbl>.*?</w:tbl>','',x,flags=re.S))))
E
done
```

```
2021-05-19-00 (9877738, 35) chunks (142857, 35) gzip
  dur min 82.31448333333333 min [-10380 -32768 -32768  -7229 -12962 -21897 -22344 -28232 -26875 -27024
 -26149 -16401 -16686 -16670 -16769 -17371 -16690 -17025 -26834 -21812
 -26524 -17189 -17451 -16167 -17016 -16567 -16986 -17168 -27154 -17661
    -15    -12  -5606   -106   -104] max [23521 32767 13801 11215 20486 32767 18481 17231 30475 19634 15844 21257
 14537  8863 16221 23561 14773 15899 28072 20658 19320 12134 23224 16863
 21457 13261 17149 21407 18195 20144    12    26  5644   124   127] sat [   0 1166   13    0    0    1    0    0    0    0    0    0    0    0
    0    0    0    0    0    0    0    0    0    0    0    0    0    0
    0    0    0    0    0    0    0]
  time 28.6 rss 1987
2021-05-19-00 (3583624, 35) chunks (142857, 35) gzip
  dur min 29.863533333333333 min [ -1308 -15085  -1927  -7503  -3580  -6240 -22405 -27763 -26712 -24947
 -26925  -8751 -12415 -12766 -11285 -13088 -12800 -13536 -26015 -25379
 -26805 -13217 -12359 -12776 -11976 -11875 -11723 -12836 -25076 -14474
    -13    -12  -5625   -101    -98] max [12109 32767  5039 13631  9414 20088  2756 20819  9343 20772  3710 22084
 22301  4123 13570  6812 16383  9683 11207 14576  2907  3796  9791 19095
 19883 11104 15332  4761 12768  3977    12    12  5621   120   122] sat [0 3 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0]
  time 10.9 rss 1987
2021-05-19-00 (1908606, 35) chunks (142857, 35) gzip
  dur min 15.90505 min [-1150 -4227 -1669 -6960  -463  -631  -414 -2633 -1387 -2783  -405 -4054
[... 48 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent**

The session keys collided, so I'm redoing this with one process per file, in parallel.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > feat.py <<'E'
import os
os.environ["OMP_NUM_THREADS"]="1"
import h5py, remfile, requests, numpy as np, time
from multiprocessing import Pool
from scipy import signal
V="0.240621.2139"
bands=[(1,7),(8,12),(13,25),(30,55),(65,115)]
def one(a):
    k=a["path"].split("ses-")[1].split("_")[0]
    f=h5py.File(remfile.File(f"https://api.dandiarchive.org/api/assets/{a['asset_id']}/download/"),"r")
    d=f["acquisition/ElectricalSeries/data"]; n=d.shape[0]
    names=np.array([x.decode() for x in f["general/extracellular_ephys/electrodes/channel_name"][:]])
    P=[];T=[];low=[];cc=[]
    step=2000*100
    for s in range(0,n,step):
        x=d[s:s+step].astype(np.float32)
        if len(x)<2000: continue
        low.append(x[:len(x)//20*20].reshape(-1,20,x.shape[1]).mean(1))
        cc.append(np.corrcoef(np.diff(low[-1],axis=0).T))
        fq,t,S=signal.spectrogram(x,fs=2000,nperseg=2000,noverlap=1500,window="hann",axis=0,detrend="constant")
        P.append(np.stack([S[(fq>=lo)&(fq<=hi)].mean(0) for lo,hi in bands]).astype(np.float32)); T.append(s/2000+t)
    return k,names,np.concatenate(P,2),np.concatenate(T),np.concatenate(low),np.array(cc)
if __name__=="__main__":
    r=requests.get(f"https://api.dandiarchive.org/api/dandisets/001069/versions/{V}/assets/?page_size=100").json()["results"]
    out={}
    with Pool(4) as p:
        for k,n,P,T,l,c in p.imap_unordered(one,sorted(r,key=lambda a:-a["size"])):
            out.update({k+"_ch":n,k+"_P":P,k+"_t":T,k+"_low":l,k+"_cc":c}); print(k,P.shape,flush=True)
    np.savez("feat.npz",**out)
E
cat > plot.py <<'E'
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
z=np.load("feat.npz"); np.set_printoptions(precision=2,suppress=True,linewidth=260)
ks=sorted({k[:-3] for k in z.files if k.endswith("_ch")})
for k in ks:
    c=z[k+"_cc"]; m=np.nanmedian(c,0); ch=z[k+"_ch"]; n=min(len(ch),30)
    print(k,round(z[k+"_t"][-1]/60,1))
    if k in("2021-05-19-002","2019-07-22-005","2019-10-21-002"):
        for i in range(n): print(ch[i].ljust(7),m[i,:n])
    fig,ax=plt.subplots(n,1,figsize=(26,1.1*n),sharex=True)
    l=z[k+"_low"]; t=np.arange(len(l))/100/60
    for i in range(n):
        y=l[:,i]-np.median(l[:,i]); q=np.percentile(abs(y),99.5)*1.5
        ax[i].plot(t,y,lw=.3); ax[i].set_ylim(-q,q); ax[i].set_ylabel(f"{ch[i]}\n{q*.25:.0f}uV",rotation=0,fontsize=7,labelpad=20)
    ax[-1].set_xlim(0,t[-1]); plt.tight_layout(h_pad=0); plt.savefig(f"ov_{k}.png",dpi=55); plt.close()
E
time v/bin/python feat.py && time v/bin/python plot.py; ls *.png
```

```
2019-10-21-002 (5, 9, 15836)
2019-07-22-005 (5, 9, 16031)
2021-05-19-002 (5, 35, 7113)
2019-07-22-006 (5, 9, 14425)
2021-05-19-004 (5, 35, 4325)
2021-05-19-003 (5, 35, 3787)
2021-05-19-005 (5, 35, 2335)
2021-05-19-006 (5, 35, 1458)
2019-10-21-003 (5, 9, 13068)
2021-05-19-001 (5, 35, 19605)

real	0m37.019s
user	1m21.084s
sys	0m9.102s
2019-07-22-005 67.3
chan33  [ 1.    0.15  0.94  0.14 -0.    0.77  0.11  0.42 -0.01]
chan34  [ 0.15  1.    0.19  0.97  0.    0.11  0.86 -0.06 -0.  ]
chan39  [ 0.94  0.19  1.    0.19  0.    0.82  0.14  0.4  -0.  ]
chan40  [ 0.14  0.97  0.19  1.    0.01  0.12  0.9  -0.03 -0.  ]
chan42  [-0.    0.    0.    0.01  1.   -0.    0.01  0.    0.78]
[... 67 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ov_2019-07-22-005.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ov_2019-10-21-002.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ov_2021-05-19-001.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/ov_2021-05-19-003.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > plot2.py <<'E'
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
z=np.load("feat.npz")
sel={"2019-07-22-005":["chan33","chan51","chan34","chan46"],"2019-07-22-006":["chan33","chan51","chan34","chan46"],"2019-10-21-002":["chan39","chan53","chan34","chan52"],"2019-10-21-003":["chan39","chan53","chan34","chan52"]}
D=["chan5","chan38","chan56","chan39","chan53"]
sets=[[("2019-07-22-005"),("2019-07-22-006"),("2019-10-21-002"),("2019-10-21-003")],["2021-05-19-00%d"%i for i in range(1,7)]]
for j,s in enumerate(sets):
    rows=[(k,c) for k in s for c in sel.get(k,D)]
    fig,ax=plt.subplots(len(rows),1,figsize=(27,1.0*len(rows)))
    for a,(k,c) in zip(ax,rows):
        l=z[k+"_low"]; y=l[:,list(z[k+"_ch"]).index(c)]*.25; y=y-np.median(y); t=np.arange(len(y))/6000
        q=np.percentile(abs(y),99.7)*1.3; a.plot(t,y,lw=.3); a.set_ylim(-q,q); a.set_xlim(0,t[-1]); a.set_ylabel(f"{k[5:]}\n{c}\n{q:.0f}uV",rotation=0,fontsize=7,labelpad=22); a.set_yticks([])
        a.xaxis.set_major_locator(plt.MultipleLocator(5 if t[-1]>20 else 1)); a.tick_params(labelsize=6)
    plt.tight_layout(h_pad=0); plt.savefig(f"sum{j}.png",dpi=60); plt.close()
E
v/bin/python plot2.py
```

```
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sum0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/sum1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > prof.py <<'E'
import numpy as np
from scipy import signal
z=np.load("feat.npz"); np.set_printoptions(precision=0,suppress=True,linewidth=220)
odd=lambda c:int(c[4:])%2
for k,ref in [("2019-07-22-005","chan34"),("2019-07-22-006","chan34"),("2019-10-21-002","chan34"),("2019-10-21-003","chan34"),("2021-05-19-002","chan5"),("2021-05-19-003","chan5"),("2021-05-19-004","chan5"),("2021-05-19-005","chan5"),("2021-05-19-006","chan5")]:
    l=z[k+"_low"]*.25; ch=list(z[k+"_ch"]); P=z[k+"_P"]*.0625
    sos=signal.butter(2,1,"high",fs=100,output="sos"); h=signal.sosfiltfilt(sos,l,axis=0)
    r=h[:,ch.index(ref)]; pk,_=signal.find_peaks(abs(r),height=np.percentile(abs(r),99.5),distance=100)
    pk=pk[(pk>30)&(pk<len(r)-30)]
    w=np.median([h[p-30:p+30] for p in pk],0); amp=np.array([w[np.argmax(abs(w[25:36,i]))+25,i] for i in range(len(ch))])
    print(k,"n spikes",len(pk))
    for o,nm in((1,"odd "),(0,"even")):
        ii=[i for i,c in enumerate(ch) if c.startswith("chan") and int(c[4:])>=33 and odd(c)==o]
        print("  ",nm,[(ch[i][4:],int(amp[i])) for i in ii])
        sz=np.percentile(P[1:3].mean(0)[ii],97,axis=1)**.5; bl=np.percentile(P[1:3].mean(0)[ii],30,axis=1)**.5
        print("       8-25Hz amp p97",sz.round(1),"\n       base",bl.round(1))
    if ref=="chan5": print("   lead/ecog",[(ch[i][4:],int(amp[i])) for i in range(6)])
E
v/bin/python prof.py
```

```
2019-07-22-005 n spikes 625
   odd  [('33', -164), ('39', -155), ('45', -106), ('51', 106)]
       8-25Hz amp p97 [74. 95. 31. 40.] 
       base [9. 7. 3. 2.]
   even [('34', -235), ('40', -228), ('42', 2), ('46', -207), ('52', -2)]
       8-25Hz amp p97 [14. 13.  5. 12.  6.] 
       base [2. 2. 1. 2. 1.]
2019-07-22-006 n spikes 349
   odd  [('33', -103), ('39', -105), ('45', -101), ('51', -111)]
       8-25Hz amp p97 [15. 18. 10. 10.] 
       base [6. 5. 3. 3.]
   even [('34', -114), ('40', -107), ('42', -3), ('46', -71), ('52', -5)]
       8-25Hz amp p97 [6. 6. 4. 5. 5.] 
       base [2. 2. 1. 2. 1.]
2019-10-21-002 n spikes 328
   odd  [('33', -59), ('39', -325), ('45', -579), ('51', -26), ('53', -1160)]
       8-25Hz amp p97 [63. 13. 14. 17. 26.] 
       base [6. 2. 2. 1. 2.]
   even [('34', 920), ('40', 615), ('46', 289), ('52', 216)]
       8-25Hz amp p97 [24. 16.  8.  6.] 
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; cat > det.py <<'E'
import numpy as np
from scipy import signal
z=np.load("feat.npz")
DET=lambda k: "chan5" if k.startswith("2021") else "chan39"
def mark(y,fs,thr,gap=2.0,mind=8.0,binw=0.25):
    sos=signal.butter(3,[5,45],"band",fs=fs,output="sos"); x=signal.sosfiltfilt(sos,y)
    n=int(binw*fs); m=len(x)//n; r=np.sqrt((x[:m*n].reshape(m,n)**2).mean(1)); 
    base=np.median(r); on=r>thr*base
    ev=[];s=None;last=None
    for i,o in enumerate(on):
        if o:
            if s is None: s=i
            elif (i-last-1)*binw>gap: ev.append((s,last+1)); s=i
            last=i
    if s is not None: ev.append((s,last+1))
    # keep dense events
    out=[(a*binw,b*binw,on[a:b].mean()) for a,b in ev if (b-a)*binw>=mind]
    return out,base,r
ks=sorted({k[:-3] for k in z.files if k.endswith("_ch")})
if __name__=="__main__":
  for thr in(3,4,6):
    print("THR",thr)
    for k in ks:
        y=z[k+"_low"][:,list(z[k+"_ch"]).index(DET(k))]*.25
        for gap in (0.75,):
            e,b,r=mark(y,100,thr,gap)
            print(k,"base",round(b,1),"n",len(e),[(round(a,1),round(c-a,1),round(f,2)) for a,c,f in e])
E
v/bin/python det.py
```

```
Mon Dec 28 09:09:36 UTC 2026
THR 3
2019-07-22-005 base 38.5 n 9 [(302.5, 48.0, np.float64(1.0)), (582.0, 28.2, np.float64(0.99)), (1052.0, 41.8, np.float64(1.0)), (1427.5, 42.0, np.float64(0.98)), (1738.2, 49.2, np.float64(0.99)), (2035.5, 55.5, np.float64(1.0)), (2392.8, 30.0, np.float64(1.0)), (2784.8, 53.0, np.float64(0.99)), (3490.5, 45.5, np.float64(0.99))]
2019-07-22-006 base 27.3 n 1 [(791.8, 50.5, np.float64(0.99))]
2019-10-21-002 base 11.5 n 3 [(770.8, 15.8, np.float64(0.37)), (802.8, 18.2, np.float64(0.33)), (1284.0, 9.2, np.float64(0.97))]
2019-10-21-003 base 10.5 n 4 [(730.0, 50.0, np.float64(1.0)), (2244.5, 31.5, np.float64(1.0)), (2750.2, 29.2, np.float64(0.98)), (3237.5, 38.5, np.float64(0.99))]
2021-05-19-001 base 14.9 n 7 [(2430.8, 44.0, np.float64(0.92)), (2790.8, 25.5, np.float64(0.92)), (3481.8, 28.8, np.float64(0.79)), (4168.8, 15.5, np.float64(0.98)), (4247.2, 28.0, np.float64(0.88)), (4556.5, 19.5, np.float64(0.99)), (4863.5, 24.0, np.float64(0.93))]
2021-05-19-002 base 6.7 n 9 [(134.8, 20.8, np.float64(1.0)), (280.2, 24.0, np.float64(0.97)), (527.2, 18.8, np.float64(1.0)), (682.0, 24.8, np.float64(1.0)), (971.5, 26.8, np.float64(0.98)), (1108.5, 25.0, np.float64(1.0)), (1301.2, 36.5, np.float64(0.95)), (1493.8, 22.2, np.float64(1.0)), (1639.2, 34.0, np.float64(0.98))]
2021-05-19-003 base 7.0 n 8 [(34.2, 32.5, np.float64(0.98)), (212.2, 20.2, np.float64(1.0)), (321.5, 36.0, np.float64(0.99)), (462.8, 17.8, np.float64(1.0)), (596.0, 34.2, np.float64(0.99)), (779.8, 22.0, np.float64(0.99)), (819.0, 9.2, np.float64(0.51)), (893.5, 29.2, np.float64(1.0))]
2021-05-19-004 base 8.2 n 11 [(34.5, 22.5, np.float64(1.0)), (178.5, 34.8, np.float64(0.99)), (292.0, 21.2, np.float64(1.0)), (340.2, 12.8, np.float64(0.59)), (485.8, 37.5, np.float64(0.99)), (583.5, 21.8, np.float64(1.0)), (667.5, 24.2, np.float64(1.0)), (710.2, 20.0, np.float64(0.62)), (797.8, 33.5, np.float64(0.99)), (905.5, 23.2, np.float64(0.98)), (1033.8, 31.8, np.float64(0.98))]
2021-05-19
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > zoom.py <<'E'
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from det import *
E={}
for k in ks:
    y=z[k+"_low"][:,list(z[k+"_ch"]).index(DET(k))]*.25
    e,b,r=mark(y,100,4,.75,mind=5); E[k]=[(a,c) for a,c,f in e if f>=.7]
    print(k,len(E[k]),[(a,round(c-a,1)) for a,c in E[k] if c-a<12])
items=[(k,a,c) for k in ks for a,c in E[k]]
print(len(items))
n=len(items); fig,ax=plt.subplots((n+1)//2,4,figsize=(26,.75*((n+1)//2)))
for i,(k,a,c) in enumerate(items):
    y=z[k+"_low"][:,list(z[k+"_ch"]).index(DET(k))]*.25
    for j,t in enumerate((a,c)):
        A=ax[i//2,(i%2)*2+j]; s=int((t-6)*100); q=np.arange(max(s,0),min(s+1200,len(y)))
        A.plot(q/100-t,y[q],lw=.6); A.axvline(0,color="r",lw=.8); A.set_yticks([]); A.set_xlim(-6,6); A.tick_params(labelsize=5)
        if j==0: A.set_ylabel(f"{k[5:]}\n{a:.0f}",rotation=0,fontsize=6,labelpad=16)
plt.tight_layout(h_pad=0,w_pad=.2); plt.savefig("zoom.png",dpi=58)
E
v/bin/python zoom.py
```

**Agent calls Bash**

```bash
cat tools/entry.py | head -c 26000 | grep -nE "def |fail|problem|errors.append|err\(" | head -90; python3 -c "
import yaml,json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s)[:9000])" ; ls schemas
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for i,c in enumerate(nb['cells'][:9]+nb['cells'][-3:]):
    print(i,c['cell_type'],c['metadata'],'\n',''.join(c['source'])[:1800],'\n---')
E
tail -c 5500 attempts/fouke-2025-01.yaml; cat questions/README.md | head -40
```

```
2019-07-22-005 9 []
2019-07-22-006 1 []
2019-10-21-002 1 [(1284.0, 9.2)]
2019-10-21-003 4 []
2021-05-19-001 7 []
2021-05-19-002 9 []
2021-05-19-003 8 [(128.0, 6.5)]
2021-05-19-004 9 []
2021-05-19-005 6 [(361.5, 6.0)]
2021-05-19-006 4 [(360.25, 7.2)]
58
Shell cwd was reset to
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
84:        self.errors.append(f"{where}: {message}")
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
149:    data, problem = _parsed(path.read_text())
150:    if problem:
151:        report.error(path.relative_to(ROOT), problem)
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
[... 10 more lines not kept]
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}}
0 markdown {} 
 # Reproducing Fouke et al. (2025) from dandiset 001453

**Paper.** Fouke KE, He Z, Loring MD, Naumann EA (2025). Neural circuits underlying divergent
visuomotor strategies of zebrafish and *Danionella cerebrum*. *Current Biology*.
[doi:10.1016/j.cub.2025.04.027](https://doi.org/10.1016/j.cub.2025.04.027). This attempt used the
full text of the accepted author manuscript in PubMed Central (PMC12218792); the version of record
is not open access.

**Dandiset.** [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), version
0.250518.1950. The paper cites no DANDI version (its data statement points to a GitLab repository
that holds code only). This is the only published version. The draft holds the same 37 files
(same blobs and sizes); it differs only in metadata added later (authors, keywords, and a
`relatedResource` link to the paper), none of which the analysis uses.

**What the dandiset holds.** Freely swimming tracking of 25 zebrafish (ZF) and 12 *D. cerebrum*
(DC) larvae during the optomotor protocol of Figure 1 and Figure S1. The two-photon imaging and the
head-fixed tail tracking of Figures 2 to 4 are not in it.

[... 344 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/zoom.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 175,470p tools/entry.py; python3 -c "
import json
s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['findings'])[:5000])"
```

```
def code_of(notebook_path: Path) -> str:
    nb = nbformat.read(notebook_path, as_version=4)
    return "\n".join(c.source for c in nb.cells if c.cell_type == "code")


# --- check --------------------------------------------------------------------

def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")

    listed = [n["path"] for n in entry.get("notebooks", [])]
    present = sorted(p.name for p in entry_dir.glob("*.ipynb"))
    for name in sorted(set(present) - set(listed)):
        report.error(rel / name, "notebook is not listed in entry.yaml")
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > live.py <<'E'
import numpy as np
z=np.load("feat.npz"); np.set_printoptions(precision=2,suppress=True,linewidth=200)
for k in sorted({k[:-3] for k in z.files if k.endswith("_ch")}):
    ch=z[k+"_ch"]; m=np.nanmedian(z[k+"_cc"],0)
    for par in(1,0):
        ii=[i for i,c in enumerate(ch) if c.startswith("chan") and int(c[4:])>=33 and int(c[4:])%2==par]
        A=abs(m[np.ix_(ii,ii)]); n=[int(ch[i][4:]) for i in ii]
        for thr in(.4,.5,.6):
            left=set(range(len(ii)));comps=[]
            while left:
                s=[left.pop()];c=set(s)
                while s:
                    a=s.pop()
                    for b in list(left):
                        if A[a,b]>=thr: left.remove(b);c.add(b);s.append(b)
                comps.append(sorted(n[q] for q in c))
            comps.sort(key=len,reverse=True); print(k,"odd " if par else "even",thr,[c for c in comps if len(c)>1])
        if k in("2021-05-19-005","2021-05-19-006","2021-05-19-004") and par==0 or k=="2019-10-21-003": print(n);print(A)
E
v/bin/python live.py; date -u
```

```
2019-07-22-005 odd  0.4 [[33, 39, 45, 51]]
2019-07-22-005 odd  0.5 [[33, 39, 45, 51]]
2019-07-22-005 odd  0.6 [[33, 39, 45, 51]]
2019-07-22-005 even 0.4 [[34, 40, 46], [42, 52]]
2019-07-22-005 even 0.5 [[34, 40, 46], [42, 52]]
2019-07-22-005 even 0.6 [[34, 40, 46], [42, 52]]
2019-07-22-006 odd  0.4 [[33, 39, 45, 51]]
2019-07-22-006 odd  0.5 [[33, 39, 45, 51]]
2019-07-22-006 odd  0.6 [[33, 39, 45, 51]]
2019-07-22-006 even 0.4 [[34, 40, 46], [42, 52]]
2019-07-22-006 even 0.5 [[34, 40, 46], [42, 52]]
2019-07-22-006 even 0.6 [[34, 40, 46], [42, 52]]
2019-10-21-002 odd  0.4 [[39, 45, 53], [33, 51]]
2019-10-21-002 odd  0.5 [[39, 45, 53], [33, 51]]
2019-10-21-002 odd  0.6 [[39, 45, 53], [33, 51]]
2019-10-21-002 even 0.4 [[34, 40, 46, 52]]
2019-10-21-002 even 0.5 [[34, 40, 46, 52]]
2019-10-21-002 even 0.6 [[34, 40, 46, 52]]
2019-10-21-003 odd  0.4 [[33, 39, 45, 53]]
2019-10-21-003 odd  0.5 [[33, 39, 45, 53]]
[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/connolly-2024-seizure; cat > entries/connolly-2024-seizure/seizures.py <<'E'
"""Loading and measures for DANDI:001069 (Connolly et al. 2024, doi:10.1371/journal.pone.0307906).

The files hold raw traces only: no seizure times, no pattern labels, and every electrode location is
"unknown". What the paper's analysis needs beyond the traces is rebuilt here, and each rebuilt part is
an ASSUMPTION of this entry, marked as such below:

- marks: `mark` finds seizures with an explicit rule. The paper marked them by hand "based on
  electrophysiological signal" (Methods 2.5.1) and gives no rule.
- electrodes and rings: `layout` reads them from the channel numbers. The paper describes two electrodes
  of 12 contacts, 4 rings of 3 segments (Methods 2.4).
- which electrode is in the hippocampus (HPC) and which in the substantia nigra (SN): `HPC_PARITY`.

From the paper or the claims file (items M1 to M7 of the criterion of fig2e-hpc-power-onset): the
bipolar signal, the periods, the spectra, the bands and the tests. No random numbers are drawn.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

from multiprocessing import get_context

import h5py
import numpy as np
import remfile
import requests
from scipy import integrate, signal, stats

DANDISET_ID = "001069"
DANDISET_VERSION = "0.240621.2139"
API = "https://api.dandiarchive.org/api"

FS = 2000                                   # Hz, Methods 2.4; checked against the 60 Hz line in the notebook
BANDS = {"1-7": (1, 7), "8-12": (8, 12), "13-25": (13, 25)}      # Hz, Methods 2.5.3
PERIODS = ["pre-ictal", "onset", "offset", "post-ictal"]
PERIOD_S = 3.0                              # s, Methods 2.5.3 and claims item M2
WIN_S, SHIFT_S = 1.0, 0.25                  # s, Methods 2.5.3
TAPERS = {"3/5": (3, 5), "2/3": (2, 3)}     # time-bandwidth / tapers, claims item M3
PAD_S = 4.0                                 # s kept on each side of a mark: a period plus half a window

# ASSUMPTION. sub-KP (male, 9 channels) is NHP 1 and sub-Dory (female, 30 neural channels) is NHP 2: only
# NHP 2 had a chronic lead and ECoG contacts (Methods 2.2), and only sub-Dory has channels beyond 33 to 56.
ANIMAL = {"KP": "NHP 1", "Dory": "NHP 2"}
# ASSUMPTION. Parity of the channel numbers of the HPC electrode, chosen because that electrode has the
# larger ictal signal (penicillin was injected in the HPC). The swapped assignment is always run too.
HPC_PARITY = {"KP": 1, "Dory": 0}
# Contact on which seizures are marked. sub-KP: chan39, the odd-numbered contact that is usable in all four
# recordings. sub-Dory: chan5, the one contact outside the two electrodes that shows the seizures.
MARK_ON = {"KP": "chan39", "Dory": "chan5"}

# ASSUMPTION: the marking rule. RMS of the 5-45 Hz signal in 0.25 s bins; a bin is active above
# `threshold` times the recording's median bin; active bins separated by at most `gap` s are joined; a
# seizure is a joined run of at least `shortest` s with at least 70% active bins. The variants show how the
# results depend on it.
MARKING = {"main": dict(threshold=4.0, shortest=10.0), "threshold 3": dict(threshold=3.0, shortest=10.0),
           "threshold 6": dict(threshold=6.0, shortest=10.0), "shortest 5 s": dict(threshold=4.0, shortest=5.0)}
BIN_S, GAP_S, MIN_ACTIVE = 0.25, 0.75, 0.70
LIVE_R = 0.5                                # correlation that joins two contacts of an electrode (`live_contacts`)


def assets():
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=100"
    reply = requests.get(url, timeout=60)
    reply.raise_for_status()
    return sorted(reply.json()["results"], key=lambda a: a["path"])


def open_nwb(asset):
    return h5py.File(remfile.File(f"{API}/assets/{asset['asset_id']}/download/"), "r")


def text(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def number(name):
    return int(name[4:])


def ring(name):
    """Ring 0 to 3 of a contact of a 12-contact electrode: channels 33 to 56, odd and even numbers being the
    two electrodes, three consecutive contacts of an electrode per ring (ASSUMPTION; sub-KP stores one channel
    in six, one per ring, and correlation falls with ring distance)."""
    return (number(name) - 33) // 6


def mark(trace, fs, threshold, shortest):
    """Seizures of one trace as (start s, end s) and the active fraction of each candidate run."""
    sos = signal.butter(3, [5, 45], "bandpass", fs=fs, output="sos")
    x = signal.sosfiltfilt(sos, trace)
    n = int(BIN_S * fs)
    rms = np.sqrt((x[: len(x) // n * n].reshape(-1, n) ** 2).mean(1))
    active = np.flatnonzero(rms > threshold * np.median(rms))
    if not len(active):
        return [], []
    runs = np.split(active, np.flatnonzero((np.diff(active) - 1) * BIN_S > GAP_S) + 1)
    events, sparse = [], []
    for run in runs:
        start, end = run[0] * BIN_S, (run[-1] + 1) * BIN_S
        if end - start >= shortest:
            fraction = len(run) / (run[-1] - run[0] + 1)
            (events if fraction >= MIN_ACTIVE else sparse).append((float(start), float(end), float(fraction)))
    return events, sparse


def live_contacts(corr, names, parity):
    """Contacts of one electrode that record tissue: the largest group joined by |r| >= LIVE_R."""
    idx = [i for i, c in enumerate(names) if c.startswith("chan") and number(c) >= 33 and number(c) % 2 == parity]
    left, best = set(idx), []
    while left:
        group, todo = set(), [left.pop()]
        while todo:
            a = todo.pop()
            group.add(a)
            near = [b for b in left if abs(corr[a, b]) >= LIVE_R]
            left -= set(near)
            todo += near
        best = max(best, sorted(group), key=len)
    return best


def load_recording(asset):
    """Stream one file and reduce it to its marks, contact statistics and the traces around each mark."""
    f = open_nwb(asset)
    series = f["acquisition/ElectricalSeries"]
    data = series["data"]
    electrodes = f["general/extracellular_ephys/electrodes"]
    names = [text(c) for c in electrodes["channel_name"][:]]
    neural = [i for i, c in enumerate(names) if c.startswith("chan")]
    scale = data.attrs["conversion"] * (series["channel_conversion"][:] if "channel_conversion" in series
                                        else np.ones(len(names)))
    n = data.shape[0]
    x = np.empty((n, len(neural)), np.int16)
    step = data.chunks[0]
    for s in range(0, n, step):
        x[s:s + step] = data[s:s + step][:, neural]
    names_n = [names[i] for i in neural]
    uv = (scale[neural] * 1e6).astype(np.float64)

    slow = np.concatenate([x[s:s + 200000][: len(x[s:s + 200000]) // 20 * 20].reshape(-1, 20, x.shape[1]).mean(1)
                           for s in range(0, n, 200000)])                     # 100 Hz
    blocks = [np.corrcoef(np.diff(slow[s:s + 10000], axis=0).T) for s in range(0, len(slow) - 1000, 10000)]
    corr = np.nanmedian(blocks, 0)
    count, total, square = n, np.zeros(x.shape[1]), np.zeros(x.shape[1])
    for s in range(0, n, 200000):
        b = x[s:s + 200000].astype(np.float64)
        total += b.sum(0)
        square += (b ** 2).sum(0)
    mean = total / count
    sd = np.sqrt(square / count - mean ** 2)

    subject = text(f["general/subject/subject_id"][()])
    trace = slow[:, names_n.index(MARK_ON[subject])]
    marks = {k: mark(trace, 100, **v) for k, v in MARKING.items()}
    cuts, extracts = {}, {}
    pad = int(PAD_S * FS)
    for events, _ in marks.values():
        for start, end, _ in events:
            if start < PAD_S or end + PAD_S > n / FS:
                continue
            for t in (start, end):
                c = int(t * FS)
                cuts[t] = x[c - pad:c + pad].copy()
            own = x[int((start - PERIOD_S) * FS):int((end + PERIOD_S) * FS)].astype(np.float64)
            extracts[(start, end)] = (own.mean(0), own.std(0))
    fq, psd = signal.welch(x[: 100 * FS].astype(np.float32), fs=FS, nperseg=8 * FS, axis=0)
    near = (fq > 55) & (fq < 65)
    line = np.median(fq[near][np.argmax(psd[near], axis=0)])
    return dict(
        path=asset["path"], session=text(f["general/session_id"][()]), subject=subject, animal=ANIMAL[subject],
        sex=text(f["general/subject/sex"][()]), start=text(f["session_start_time"][()]), minutes=n / FS / 60,
        rate=float(series["starting_time"].attrs["rate"]), unit=text(data.attrs["unit"]), all_names=names,
        names=names_n, uv=uv, uv_range=(float((x.min(0) * uv).min()), float((x.max(0) * uv).max())),
        clipped=int((np.abs(x.astype(np.int32)) >= 32767).sum()), line_hz=float(line),
        locations=sorted({text(v) for v in electrodes["location"][:]}),
        electrode_columns=[text(c) for c in electrodes.attrs["colnames"]],
        groups=sorted(k for k in f if k not in ("specifications",)), processing=sorted(f["processing"]),
        intervals="intervals" in f, session_description=text(f["session_description"][()]),
        corr=corr, mean=mean, sd=sd, marks=marks, cuts=cuts, extracts=extracts, slow=slow[:, :].astype(np.float32))


def load_all(processes=4):
    todo = sorted(assets(), key=lambda a: -a["size"])
    with get_context("fork").Pool(processes) as pool:
        out = pool.map(load_recording, todo, chunksize=1)
    return sorted(out, key=lambda r: (r["animal"], r["session"]))


def rings_used(rec, parity, live_only=True):
    """Contacts (column indices) of the top and bottom ring of an electrode: the outermost rings that have a
    live contact, or, with live_only False, rings 0 and 3 with every stored contact."""
    if live_only:
        idx = live_contacts(rec["corr"], rec["names"], parity)
    else:
        idx = [i for i, c in enumerate(rec["names"]) if number(c) >= 33 and number(c) % 2 == parity]
    rings = [ring(rec["names"][i]) for i in idx]
    return ([i for i, r in zip(idx, rings) if r == min(rings)], [i for i, r in zip(idx, rings) if r == max(rings)])


def bipolar(cut, rec, mean, sd, pair):
    """Claims item M1: each contact normalized, a ring's contacts averaged, bottom ring subtracted from top."""
    top, bottom = ((((cut[:, c].astype(np.float64)) - mean[c]) / sd[c]).mean(1) for c in pair)
    return top - bottom


def tapered(x, taper):
    """Chronux mtfftc: DPSS tapers times sqrt(Fs), FFT padded to the next power of two (pad = 0), over Fs."""
    nw, k = TAPERS[taper]
    n = x.shape[-1]
    w = signal.windows.dpss(n, nw, k) * np.sqrt(FS)
    nfft = 2 ** int(np.ceil(np.log2(n)))
    freq = np.fft.rfftfreq(nfft, 1 / FS)
    keep = freq <= 30
    return freq[keep], np.fft.rfft(x[..., None, :] * w, nfft, axis=-1)[..., keep] / FS


def period_windows(cut, first, windows):
    """1 s windows of a period that begins `first` s from the mark. windows: "inside" (9, wholly inside the
    3 s) or "centre" (12, centres in the 3 s), claims item M4."""
    starts = np.arange(0, 2.01, SHIFT_S) if windows == "inside" else np.arange(0, 3, SHIFT_S) - WIN_S / 2
    i0 = [int(round((PAD_S + first + s) * FS)) for s in starts]
    return np.stack([cut[i:i + int(WIN_S * FS)] for i in i0])


def spectra(a, b, taper, windows):
    """Band means for the four periods from the bipolar traces around the start and the end mark.
    a, b: (trace at start, trace at end) of two signals. Returns power a, power b, coherence, each [4, 3]."""
    out = np.empty((3, 4, 3))
    for p, (which, first) in enumerate([(0, -PERIOD_S), (0, 0.0), (1, -PERIOD_S), (1, 0.0)]):
        freq, ja = tapered(period_windows(a[which], first, windows), taper)
        _, jb = tapered(period_windows(b[which], first, windows), taper)
        sa, sb = (np.abs(ja) ** 2).mean(1), (np.abs(jb) ** 2).mean(1)
        coh = np.abs((np.conj(ja) * jb).mean(1)) / np.sqrt(sa * sb)
        for k, (lo, hi) in enumerate(BANDS.values()):
            m = (freq >= lo) & (freq <= hi)
            out[:, p, k] = sa[:, m].mean(), sb[:, m].mean(), coh[:, m].mean()
    return out


def measure(recordings, marking="main", norm="recording", taper="3/5", windows="inside", hpc="electrode",
            swap=False, live_only=True):
    """One row per seizure: animal, session, start, end, and HPC power, SN power and coherence [3, 4, 3]."""
    rows = []
    for rec in recordings:
        parity = HPC_PARITY[rec["subject"]]
        parity = 1 - parity if swap else parity
        pair_h, pair_s = rings_used(rec, parity, live_only), rings_used(rec, 1 - parity, live_only)
        for start, end, _ in rec["marks"][marking][0]:
            if (start, end) not in rec["extracts"]:
                continue
            mean, sd = (rec["mean"], rec["sd"]) if norm == "recording" else rec["extracts"][(start, end)]
            cuts = rec["cuts"][start], rec["cuts"][end]
            sn = [bipolar(c, rec, mean, sd, pair_s) for c in cuts]
            if hpc == "lead" and rec["animal"] == "NHP 2":
                i = rec["names"].index("chan5")     # the only lead contact that can be told from the signal
                h = [(c[:, i].astype(np.float64) - mean[i]) / sd[i] for c in cuts]
            else:
                h = [bipolar(c, rec, mean, sd, pair_h) for c in cuts]
            rows.append((rec["animal"], rec["session"], start, end, spectra(h, sn, taper, windows)))
    return rows


# --- tests (claims items M6 and M7) ---------------------------------------------------------------------

def dunnett_p(q, m, df):
    """Two-sided p of Dunnett's test for |q|, m comparisons with one control in a balanced design, by
    numerical integration (scipy's own function draws random numbers). df = inf for ranks."""
    z = np.linspace(-9, 9, 1201)
    phi = stats.norm.pdf(z)

    def inside(c):
        return integrate.simpson(phi * (stats.norm.cdf(z + np.sqrt(2) * c) - stats.norm.cdf(z - np.sqrt(2) * c)) ** m, x=z)
    q = abs(q)
    if np.isinf(df):
        return float(np.clip(1 - inside(q), 0, 1))
    s = np.linspace(1e-6, 1 + 8 / np.sqrt(2 * df), 401)
    dens = stats.chi.pdf(s * np.sqrt(df), df) * np.sqrt(df)
    return float(np.clip(1 - integrate.simpson(dens * np.array([inside(q * v) for v in s]), x=s), 0, 1))


def friedman(values):
    """values [seizure, 4]: Friedman p, and against pre-ictal the p of Dunnett's test on within-seizure
    ranks and on values, and of Tukey's test on ranks (the variant named in the legends)."""
    n, k = values.shape
    ranks = stats.rankdata(values, axis=1)
    diff = ranks.mean(0)[1:] - ranks.mean(0)[0]
    se = np.sqrt(k * (k + 1) / (6 * n))
    resid = values - values.mean(1, keepdims=True) - values.mean(0) + values.mean()
    df = (n - 1) * (k - 1)
    dv = values.mean(0)[1:] - values.mean(0)[0]
    sev = np.sqrt(2 * (resid ** 2).sum() / df / n)
    return dict(friedman=float(stats.friedmanchisquare(*values.T).pvalue), direction=np.sign(diff), change=dv,
                ranks=np.array([dunnett_p(d / se, k - 1, np.inf) for d in diff]),
                values=np.array([dunnett_p(d / sev, k - 1, df) for d in dv]),
                tukey=np.array([float(stats.studentized_range.sf(abs(d) / se * np.sqrt(2), k, np.inf)) for d in diff]))
E
cat > $TMPDIR/w/t.py <<'E'
import sys,time,pickle; sys.path.insert(0,sys.argv[1]); import seizures as S, numpy as np
from scipy import stats
rng=np.random.default_rng(0)
# checks: Dunnett against scipy; coherence null
print(S.dunnett_p(2.0,3,30),S.dunnett_p(2.35,3,np.inf),"table crit m=3 inf two-sided .05 = 2.35")
t=time.time(); R=S.load_all(); print("load",time.time()-t)
pickle.dump(R,open("R.pkl","wb"))
for r in R:
    print(r["session"],r["animal"],round(r["minutes"],1),"line",r["line_hz"],"clip",r["clipped"],{k:len(v[0]) for k,v in r["marks"].items()},"sparse",[(a,b,round(f,2)) for a,b,f in r["marks"]["main"][1]],len(r["extracts"]),
      "H",[[r["names"][i][4:] for i in p] for p in S.rings_used(r,S.HPC_PARITY[r["subject"]])],"S",[[r["names"][i][4:] for i in p] for p in S.rings_used(r,1-S.HPC_PARITY[r["subject"]])])
t=time.time(); rows=S.measure(R); print("measure",time.time()-t,len(rows))
E
cd $TMPDIR/w && v/bin/python t.py entries/connolly-2024-seizure
```

```
0.13381892191123435 0.049868406810655186 table crit m=3 inf two-sided .05 = 2.35
load 14.421811580657959
2019_07_22_005 NHP 1 67.3 line 60.375 clip 0 {'main': 9, 'threshold 3': 9, 'threshold 6': 9, 'shortest 5 s': 9} sparse [] 25 H [['33'], ['51']] S [['34'], ['46']]
2019_07_22_006 NHP 1 60.6 line 62.125 clip 0 {'main': 1, 'threshold 3': 1, 'threshold 6': 1, 'shortest 5 s': 1} sparse [] 3 H [['33'], ['51']] S [['34'], ['46']]
2019_10_21_002 NHP 1 66.5 line 60.0 clip 306 {'main': 0, 'threshold 3': 0, 'threshold 6': 0, 'shortest 5 s': 1} sparse [] 1 H [['39'], ['53']] S [['34'], ['52']]
2019_10_21_003 NHP 1 54.9 line 60.0 clip 0 {'main': 4, 'threshold 3': 4, 'threshold 6': 4, 'shortest 5 s': 4} sparse [] 5 H [['33'], ['53']] S [['34'], ['52']]
2021_05_19_001 NHP 2 82.3 line 59.125 clip 1177 {'main': 7, 'threshold 3': 7, 'threshold 6': 6, 'shortest 5 s': 7} sparse [] 17 H [['38'], ['52', '54', '56']] S [['39', '41', '43'], ['51', '53']]
2021_05_19_002 NHP 2 29.9 line 58.625 clip 3 {'main': 9, 'threshold 3': 9, 'threshold 6': 9, 'shortest 5 s': 9} sparse [] 11 H [['38'], ['52', '54', '56']] S [['39', '41', '43'], ['51', '53']]
2021_05_19_003 NHP 2 15.9 line 58.5625 clip 0 {'main': 7, 'threshold 3': 7, 'threshold 6': 7, 'shortest 5 s': 8} sparse [] 13 H [['38'], ['52', '54', '56']] S [['39', '41', '43'], ['51', '53']]
2021_05_19_004 NHP 2 18.2 line 57.8125 clip 0 {'main': 9, 'threshold 3': 9, 'threshold 6': 9, 'shortest 5 s': 9} sparse [(340.25, 353.0, 0.55), (719.0, 729.0, 0.57)] 14 H [['38'], ['52', '54', '56']] S [['35'], ['51', '53']]
2021_05_19_005 NHP 2 9.8 line 57.875 clip 0 {'main': 5, 'threshold 3': 5, 'threshold 6': 5, 'shortest 5 s': 6} sparse [] 10 H [['38'], ['52', '54', '56']] S [['35'], ['51', '53']]
2021_05_19_006 NHP 2 6.1 line 60.875 clip 3859 {'main': 3, 'threshold 3': 3, 'threshold 6': 3, 'shortest 5 s': 4} sparse [(143.25, 159.5, 0.48)] 2 H [['38'], ['52', '54', '56']] S [['39', '41', '43'], ['51', '53']]
measure 1.5411341190338135 53
Shell cwd was r
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > grid.py <<'E'
import sys,time,pickle,itertools; sys.path.insert(0,sys.argv[1]); import seizures as S, numpy as np, pandas as pd
from multiprocessing import get_context
print("dunnett crit m3 df30 (2.47 expected .05):",S.dunnett_p(2.47,3,30))
R=pickle.load(open("R.pkl","rb"))
def job(kw):
    rows=S.measure(R,**kw); res={}
    for an in("NHP 1","NHP 2"):
        X=np.stack([r[4] for r in rows if r[0]==an])
        for s,sn in enumerate(("HPC","SN","COH")):
            for b,bn in enumerate(S.BANDS):
                res[an,sn,bn]=(X[:,s,:,b].mean(0),S.friedman(X[:,s,:,b]),len(X))
    return kw,res
jobs=[dict(norm=n,taper=t,windows=w,hpc=h) for n,t,w,h in itertools.product(("recording","extract"),("3/5","2/3"),("inside","centre"),("electrode","lead"))]
jobs+=[dict(marking=m) for m in S.MARKING if m!="main"]+[dict(swap=True),dict(live_only=False)]
t=time.time()
with get_context("fork").Pool(4) as p: out=p.map(job,jobs,chunksize=1)
pickle.dump(out,open("grid.pkl","wb")); print("time",time.time()-t)
f=lambda a:" ".join(f"{x:.3g}" for x in a)
kw,res=out[0]
for key,(m,fr,n) in res.items(): print(*key,n,"|",f(m),"| fr",f"{fr['friedman']:.2g}","dir",fr["direction"].astype(int),"rank",f(fr["ranks"]),"val",f(fr["values"]),"tk",f(fr["tukey"]))
for kw,res in out[1:]:
    print("\n",kw)
    for key,(m,fr,n) in res.items(): print("  ",*key,n,"|",f(m),"| dir",fr["direction"].astype(int),"rank",f(fr["ranks"]),"val",f(fr["values"]))
E
v/bin/python grid.py entries/connolly-2024-seizure > grid.txt; head -c 25000 grid.txt
```

```
dunnett crit m3 df30 (2.47 expected .05): 0.05040995340180654
time 53.38061785697937
NHP 1 HPC 1-7 14 | 0.0889 0.291 0.215 0.00584 | fr 2e-07 dir [ 1  1 -1] rank 0.00367 0.0509 0.103 val 6.72e-05 0.0125 0.136 tk 0.00701 0.0887 0.17
NHP 1 HPC 8-12 14 | 0.0389 0.161 0.21 0.00116 | fr 7.2e-08 dir [ 1  1 -1] rank 0.006 0.000739 0.325 val 3.77e-05 6.25e-08 0.297 tk 0.0114 0.00144 0.46
NHP 1 HPC 13-25 14 | 0.0132 0.0797 0.0908 0.00088 | fr 4.4e-08 dir [ 1  1 -1] rank 0.000228 0.0151 0.325 val 0.000925 0.000126 0.807 tk 0.000449 0.0277 0.46
NHP 1 SN 1-7 14 | 0.0227 0.0265 0.0239 0.00656 | fr 8.9e-05 dir [ 1  1 -1] rank 0.806 0.806 0.00367 val 0.741 0.988 0.0024 tk 0.884 0.884 0.00701
NHP 1 SN 8-12 14 | 0.00342 0.00768 0.00678 0.00115 | fr 1.2e-06 dir [ 1  1 -1] rank 0.0346 0.0731 0.0509 val 0.000945 0.00968 0.106 tk 0.0617 0.124 0.0887
NHP 1 SN 13-25 14 | 0.000725 0.00282 0.00131 0.00037 | fr 1e-06 dir [ 1  1 -1] rank 0.0151 0.325 0.0346 val 0.0105 0.729 0.916 tk 0.0277 0.46 0.0617
NHP 1 COH 1-7 14 | 0.53 0.55 0.536 0.498 | fr 0.67 dir [ 1 -1  0] rank 0.71 0.983 1 val 0.872 0.997 0.629 tk 0.816 0.991 1
NHP 1 COH 8-12 14 | 0.551 0.596 0.628 0.504 | fr 0.018 dir [ 1  1 -1] rank 0.71 0.41 0.252 val 0.454 0.0913 0.396 tk 0.816 0.552 0.373
NHP 1 COH 13-25 14 | 0.516 0.572 0.535 0.458 | fr 0.0026 dir [ 1  1 -1] rank 0.505 0.887 0.0509 val 0.132 0.84 0.121 tk 0.645 0.936 0.0887
NHP 2 HPC 1-7 39 | 0.0209 0.0189 0.0249 0.0138 | fr 7.4e-07 dir [ 1  1 -1] rank 0.00609 0.00131 0.526 val 0.98 0.889 0.581 tk 0.0115 0.00254 0.665
NHP 2 HPC 8-12 39 | 0.00276 0.00842 0.00708 0.0022 | fr 3.5e-12 dir [ 1  1 -1] rank 5.95e-08 9.98e-06 0.988 val 0.00595 0.0473 0.979 tk 1.19e-07 1.99e-05 0.994
NHP 2 HPC 13-25 39 | 0.000657 0.00545 0.00162 0.000434 | fr 8.4e-15 dir [ 1  1 -1] rank 4.33e-11 0.00181 0.914 val 0.00642 0.864 0.998 tk 8.67e-11 0.0035 0.953
NHP 2 SN 1-7 39 | 0.0148 0.0376 0.0265 0.00592 | fr 5.5e-12 dir [ 1  1 -1] rank 0.00337 0.00809 0.00337 val 0.009 0.285 0.508 tk 0.00645 0.0152 0.
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > tally.py <<'E'
import pickle, collections, numpy as np
out=pickle.load(open("grid.pkl","rb")); B=["1-7","8-12","13-25"]; A=["NHP 1","NHP 2"]
EXP=[("NHP 1",0,.50,.05),("NHP 1",1,.55,.055),("NHP 2",0,.53,.053),("NHP 2",1,.62,.062)]
def judge(res,test,mult):
    up=lambda a,s,b,i:(res[a,s,b][1]["change"][i]>0 if test=="values" else res[a,s,b][1]["direction"][i]>0) and res[a,s,b][1][test][i]*mult<.05
    df=lambda a,s,b,i:res[a,s,b][1][test][i]*mult<.05
    o={}
    n=sum(up(a,"HPC",b,0) for a in A for b in B); o["hpc-on"]="R" if n==6 else "P" if n>=4 else "N"
    inc=up("NHP 1","HPC","13-25",1) and up("NHP 2","HPC","13-25",1) and up("NHP 1","HPC","8-12",1)
    low=any(df(a,"HPC","1-7",1) for a in A); o["hpc-off"]="N" if not inc else "P" if low else "R"
    h=[up(a,"SN","8-12",0) and up(a,"SN","13-25",0) for a in A]; ch=any(df(a,"SN","1-7",i) for a in A for i in range(3))
    o["sn-on"]="R" if all(h) and not ch else "P" if any(h) else "N"
    two=up("NHP 2","SN","8-12",1) and up("NHP 2","SN","13-25",1); one=not(df("NHP 1","SN","8-12",1) or df("NHP 1","SN","13-25",1))
    o["sn-off"]="R" if two and one else "P" if two or one else "N"
    c=[up(a,"COH","13-25",0) for a in A]; oth=any(up(a,"COH",b,0) for a in A for b in B[:2]); m=all(abs(res[a,"COH","13-25"][0][i]-v)<=t for a,i,v,t in EXP)
    o["coh"]=("R" if m else "P") if all(c) and not oth else "P" if sum(c)==1 else "N"
    return o
T=collections.defaultdict(collections.Counter)
for i,(kw,res) in enumerate(out):
    for test in("ranks","values"):
        for m in(1,3):
            o=judge(res,test,m)
            if i<16:
                for k,v in o.items(): T[k][v]+=1; T[k,test][v]+=1
            if i==0 or i>=16: print(kw if i else "MAIN",test,m,o, len(A) and [res[a,"SN","1-7"][2] for a in A])
for k,v in T.items(): print(k,dict(v))
for i in range(16,len(out)):
    kw,res=out[i]; print("\n",kw)
    for key,(m,fr,n) in res.items(): print("  ",*key,n,np.round(m,4),"dir",fr["direction"].astype(int),"rank",np.round(fr["ranks"],4))
E
v/bin/python tally.py
```

```
MAIN ranks 1 {'hpc-on': 'R', 'hpc-off': 'P', 'sn-on': 'P', 'sn-off': 'R', 'coh': 'P'} [14, 39]
MAIN ranks 3 {'hpc-on': 'R', 'hpc-off': 'P', 'sn-on': 'P', 'sn-off': 'R', 'coh': 'P'} [14, 39]
MAIN values 1 {'hpc-on': 'P', 'hpc-off': 'N', 'sn-on': 'P', 'sn-off': 'N', 'coh': 'P'} [14, 39]
MAIN values 3 {'hpc-on': 'P', 'hpc-off': 'N', 'sn-on': 'P', 'sn-off': 'N', 'coh': 'P'} [14, 39]
{'marking': 'threshold 3'} ranks 1 {'hpc-on': 'R', 'hpc-off': 'P', 'sn-on': 'P', 'sn-off': 'R', 'coh': 'P'} [14, 39]
{'marking': 'threshold 3'} ranks 3 {'hpc-on': 'R', 'hpc-off': 'P', 'sn-on': 'P', 'sn-off': 'R', 'coh': 'P'} [14, 39]
{'marking': 'threshold 3'} values 1 {'hpc-on': 'P', 'hpc-off': 'N', 'sn-on': 'P', 'sn-off': 'N', 'coh': 'P'} [14, 39]
{'marking': 'threshold 3'} values 3 {'hpc-on': 'P', 'hpc-off': 'N', 'sn-on': 'P', 'sn-off': 'N', 'coh': 'P'} [14, 39]
{'marking': 'threshold 6'} ranks 1 {'hpc-on': 'R', 'hpc-off': 'P', 'sn-on': 'P', 'sn-off': 'R', 'coh': 'P'} [14, 38]
{'marking': 'threshold 6'} ranks 3 {'hpc-on': 'R', 'hpc-off': 'N', 'sn-on': 'P', 'sn-off': 'R', 'coh': 'P'} [14, 38]
{'marking': 'threshold 6'} values 1 {'hpc-on': 'P', 'hpc-off': 'N', 'sn-on': 'P', 'sn-off': 'P', 'coh': 'P'} [14, 38]
{'marking': 'threshold 6'} values 3 {'hpc-on': 'P', 'hpc-off': 'N', 'sn-on': 'P', 'sn-off': 'P', 'coh': 'P'} [14, 38]
{'marking': 'shortest 5 s'} ranks 1 {'hpc-on': 'R', 'hpc-off': 'P', 'sn-on': 'P', 'sn-off': 'R', 'coh': 'P'} [15, 41]
{'marking': 'shortest 5 s'} ranks 3 {'hpc-on': 'R', 'hpc-off': 'P', 'sn-on': 'P', 'sn-off': 'R', 'coh': 'P'} [15, 41]
{'marking': 'shortest 5 s'} values 1 {'hpc-on': 'P', 'hpc-off': 'N', 'sn-on': 'P', 'sn-off': 'P', 'coh': 'P'} [15, 41]
{'marking': 'shortest 5 s'} values 3 {'hpc-on': 'P', 'hpc-off': 'N', 'sn-on': 'P', 'sn-off': 'P', 'coh': 'P'} [15, 41]
{'swap': True} ranks 1 {'hpc-on': 'P', 'hpc-off': 'N', 'sn-on': 'P', 'sn-off': 'P', 'coh': 'P'} [14, 39]
{'swap': True} ranks 3 {'hpc-on': 'P', 'hpc-off': 'N', 'sn-on': 'P', 'sn-off': 'P', 'coh': 'P'} [14
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > side.py <<'E'
import sys,pickle; sys.path.insert(0,sys.argv[1]); import seizures as S, numpy as np
R=pickle.load(open("R.pkl","rb")); sos=S.signal.butter(3,[5,45],"band",fs=S.FS,output="sos")
for r in R:
    ev=[e for e in r["marks"]["main"][0] if (e[0],e[1]) in r["extracts"]]
    if not ev: continue
    pad=int(4*S.FS); amps={}
    for par in(1,0):
        idx=S.live_contacts(r["corr"],r["names"],par); a=[];b=[];g=[]
        p=S.rings_used(r,par)
        for s,e,_ in ev:
            c=r["cuts"][e][pad-3*S.FS:pad].astype(float)*r["uv"]; c0=r["cuts"][s][:pad].astype(float)*r["uv"]
            f=S.signal.sosfiltfilt(sos,c,axis=0)
            a.append(f[:,idx].std(0)); bp=f[:,p[0]].mean(1)-f[:,p[1]].mean(1); b.append(bp.std())
        print(r["session"],"odd " if par else "even",len(ev),"ictal RMS uV per contact",dict(zip([r["names"][i][4:] for i in idx],np.median(a,0).round(1))),"bipolar",np.round(np.median(b),1), "wins" ,)
        amps[par]=np.array(b)
    print("    odd bipolar larger in",(amps[1]>amps[0]).sum(),"of",len(ev))
E
v/bin/python side.py entries/connolly-2024-seizure
cat > side2.py <<'E'
import h5py, remfile, requests, numpy as np, sys
sys.path.insert(0,sys.argv[1]); import seizures as S
a=[x for x in S.assets() if "19-003" in x["path"]][0]; f=S.open_nwb(a); d=f["acquisition/ElectricalSeries/data"]
n=[S.text(c) for c in f["general/extracellular_ephys/electrodes/channel_name"][:]]
x=d[400000:440000]
for i in range(30,35): 
    y=x[:,i]*.1525; print(n[i],"mV range",y.min().round(1),y.max().round(1),"std",y.std().round(2),"unique",len(np.unique(y)))
    fq,p=S.signal.welch(y-y.mean(),fs=2000,nperseg=8000); print("   peak Hz",fq[np.argsort(p)[-3:]])
E
v/bin/python side2.py entries/connolly-2024-seizure
```

```
2019_07_22_005 odd  9 ictal RMS uV per contact {'33': np.float64(328.3), '39': np.float64(423.7), '45': np.float64(218.2), '51': np.float64(195.7)} bipolar 317.8 wins
2019_07_22_005 even 9 ictal RMS uV per contact {'34': np.float64(49.6), '40': np.float64(48.3), '46': np.float64(47.3)} bipolar 14.3 wins
    odd bipolar larger in 9 of 9
2019_07_22_006 odd  1 ictal RMS uV per contact {'33': np.float64(249.5), '39': np.float64(358.6), '45': np.float64(199.7), '51': np.float64(178.6)} bipolar 231.2 wins
2019_07_22_006 even 1 ictal RMS uV per contact {'34': np.float64(46.6), '40': np.float64(48.0), '46': np.float64(48.4)} bipolar 21.8 wins
    odd bipolar larger in 1 of 1
2019_10_21_003 odd  4 ictal RMS uV per contact {'33': np.float64(218.8), '39': np.float64(165.6), '45': np.float64(76.5), '53': np.float64(130.5)} bipolar 240.4 wins
2019_10_21_003 even 4 ictal RMS uV per contact {'34': np.float64(98.3), '40': np.float64(99.8), '46': np.float64(61.6), '52': np.float64(51.0)} bipolar 57.8 wins
    odd bipolar larger in 4 of 4
2021_05_19_001 odd  7 ictal RMS uV per contact {'39': np.float64(36.0), '41': np.float64(40.2), '43': np.float64(35.2), '49': np.float64(34.9), '51': np.float64(34.5), '53': np.float64(35.1)} bipolar 17.1 wins
2021_05_19_001 even 7 ictal RMS uV per contact {'38': np.float64(34.2), '40': np.float64(32.8), '42': np.float64(31.9), '44': np.float64(31.1), '48': np.float64(31.4), '50': np.float64(31.6), '52': np.float64(33.3), '54': np.float64(32.2), '56': np.float64(34.0)} bipolar 10.7 wins
    odd bipolar larger in 7 of 7
2021_05_19_002 odd  9 ictal RMS uV per contact {'39': np.float64(35.9), '41': np.float64(40.2), '43': np.float64(35.2), '49': np.float64(35.7), '51': np.float64(35.8), '53': np.float64(35.8)} bipolar 16.2 wins
2021_05_19_002 even 9 ictal RMS uV per contact {'38': np.float64(55.0), '40': np.float64(42.3), '42': np.float64(40.0), '44': np.float64(45.6), '48': np.float64(37.0), '50': np.float64(40.0), '52': np.float64(39.7), '54': np.flo
[... 24 more lines not kept]
```

**Agent calls Skill**

```json
{
 "skill": "dataviz"
}
```

```
Launching skill: dataviz
```

## Prompt

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/b881a91c3d8bbbbf9f9e88b36a1ee1b0/dataviz

# Data Visualization

A chart is **read by people and executed by you**. This skill turns "make it look
good" into a procedure with checks, so the result is right by construction rather
than by taste.

**The method here is design-system-agnostic.** Nothing in the procedure, the form
heuristic, the six checks, or the mark specs is specific to one product. A design
system supplies a small set of *parameters* (its ramps, a categorical order, a
diverging pair, a status palette, a texture, its surfaces, its filter components);
the method consumes them unchanged. A **validated default palette** is the
reference instance, fully specified in `references/palette.md`. To target your
brand, read that file's structure and substitute its values - touch nothing else.

> The single most important habit: **the color part is computable, so compute it.**
> Never eyeball whether a palette is colorblind-safe - run `scripts/validate_palette.js`.

## The procedure - do these in order

Color comes LAST. Most bad charts pick colors first. In a `show_widget` widget, the chart
module of its `read_me` wins: no validator or table view there.

1. **Pick the form.** What is the data's job - magnitude, identity, polarity, a
   single headline, change-over-time? The job picks the chart type, and sometimes
   the answer is *not a chart* (a stat tile or hero number). -> `references/choosing-a-form.md`
2. **Assign color by the job it does.** Categorical (identity), sequential
   (magnitude), diverging (polarity), or status (state) - each has one rule.
   Assign categorical hues in fixed order, never cycled. -> `references/color-formula.md`
3. **VALIDATE the palette - run the script, don't reason about Delta E.**
   `node scripts/validate_palette.js "<hex,hex,...>" --mode light` (relative to
   this skill's base directory - or load it as `<script type="module">` in the
   chart's own page, where it reads
   `data-palette` off `<body>` and logs a `console.table` report). It returns
   pass/fail on the lightness band, chroma floor, adjacent-pair CVD separation,
   the normal-vision floor, and contrast. Fix anything that FAILs before continuing. Re-run for
   `--mode dark --surface <its surface>`; a static image needs only the run for its own
   background. The
   default slots, in order from the first, are already validated on the default surfaces (at
   most three for scatter, bubble, map or small multiples): `references/palette.md` has the
   results and the relief rule.
4. **Apply mark specs & spacers.** Thin marks, 4px rounded data-ends anchored to
   the baseline, 2px lines, >=8px markers, a 2px surface gap between fills (stacked
   segments and adjacent bars alike) and a 2px surface ring on overlapping marks,
   selective direct labels. -> `references/marks-and-anatomy.md`
5. **Add the hover layer - by default.** An HTML/SVG chart *is* interactive; ship
   a crosshair+tooltip on line/area and a per-mark hover tooltip on bar/dot/cell.
   Only a bare stat tile with no plot, or a static image (PNG, PDF, print), skips it.
   Hit targets bigger than the mark; filters in one row above the charts. -> `references/interaction.md`
6. **Final accessibility pass.** For >= 2 series a legend is present and <= 4
   are also direct-labeled (no legend for one series, or for lines or areas all named
   at ends that sit well apart), so identity is never color-alone; a table view exists; dark mode is **selected** - its own
   steps from the same ramps, validated against the dark surface, not an automatic
   flip; texture is available for the CVD/print/forced-colors case. In a static image,
   the axis and direct labels stand in for the table view, and one mode is enough.
   One exception to direct name labels: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
7. **Render it and look at it.** The validator checks color, not layout - open or
   screenshot the output and eyeball it for label collisions, geometry, and overflow
   before calling it done.

Then check the result against **`references/anti-patterns.md`** - it is the catalog
of what goes wrong. If your chart matches an entry, it's wrong.

## Non-negotiables (true in every design system)

- **Assign categorical hues in fixed order, never cycled.** A 9th series is never a
  generated hue - it folds into "Other," small multiples, or composite encoding.
- **One axis.** Never a dual-axis chart (two y-scales). Two measures of different
  scale -> two charts, small multiples, or indexed to a common base. *(This is the
  #1 chart mistake - see anti-patterns.)*
- **Color follows the entity, never its rank.** A filter that changes the series
  count must not repaint the survivors.
- **Sequential = one hue, light->dark. Diverging = two hues + a neutral gray
  midpoint.** Never a rainbow; never a hue at the diverging midpoint.
- **Run the validator before shipping any categorical palette** that step 3 doesn't call
  validated. CVD Delta E >= 8 is the
  target (OKLab ×100); 6-8 is a floor that is legal ONLY with secondary encoding. A
  normal-vision floor below 15 is a hard FAIL - full-color readers can't tell the
  pair apart; re-step it on the adjacent pairlist (secondary encoding does not excuse
  this one); under `--pairs all` cut series or facet instead - see check 4. A contrast WARN
  obligates visible labels or a table view - it is not dismissable.
- **Thin marks; a legend for >= 2 series (none for one, or for lines or areas all named
  at well-apart ends), with selective direct labels (never a number on every point);
  recessive grid/axes.**
  One exception, legend kept: the tall segmented bar (*Figures* in `references/marks-and-anatomy.md`).
- **Text wears text tokens, never the series color** - values, labels, and legends
  stay in the system's text inks; a colored mark beside them carries identity.
- **Status colors are reserved** (good/warning/serious/critical) and never reused
  for "series 4"; they ship with an icon + label, never color alone.
- **Plot the data you have.** Summary numbers (mean, SD, n, r, a few known points)
  support a summary form; if you simulate points, bins or gaps to fit them, the
  figure itself says "simulated" - a note in chat or a comment does not travel with it.

## Plugging in a design system

The method is invariant; only these parameters change per system. The reference
instance - every value filled in - is `references/palette.md`.

| Parameter | What the system provides |
|---|---|
| **Ramps** | the hue scales (named steps) the palette draws from |
| **Categorical theme** | the fixed hue order (a named theme); default + alternates |
| **Sequential hue** | the default single hue for magnitude |
| **Diverging pair** | two warm/cool poles + a neutral midpoint |
| **Status palette** | good / warning / serious / critical - steps distinct from categorical, except that dark-mode good is the series green |
| **Texture fill** | one directional hand-drawn fill, used at 45° / 135° |
| **Surfaces** | light & dark chart-surface colors (the validator needs these) |
| **Filter controls** | date-range & dimension controls (behavioral spec in `interaction.md`) |

To onboard a new system: fill those rows, feed its ramps to the validator, and let
it snap each slot to the nearest passing step. Structure and rules stay as written.

## Reference files

| File | What it answers |
|------|-----------------|
| `references/choosing-a-form.md` | Which chart type / is it even a chart? |
| `references/color-formula.md` | The four jobs, the six checks, snap-to-passing |
| `references/marks-and-anatomy.md` | Mark specs, spacers, labels, figures, hero number |
| `references/interaction.md` | Tooltips & hover, filters & time ranges |
| `references/components.md` | The pieces a chart is made of - build each in plain HTML |
| `references/anti-patterns.md` | **What goes wrong - check every chart against this** |
| `references/palette.md` | **The reference palette instance** - every parameter, filled in; swap for your brand's |
| `scripts/validate_palette.js` | Runnable six-checks validator (run it; don't eyeball) |

**Agent calls Bash**

```bash
cd entries/connolly-2024-seizure && python3 - <<'E'
p='seizures.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''    fq, psd = signal.welch(x[: 100 * FS].astype(np.float32), fs=FS, nperseg=8 * FS, axis=0)
    near = (fq > 55) & (fq < 65)
    line = np.median(fq[near][np.argmax(psd[near], axis=0)])
''','')
r(''' line_hz=float(line),''','')
r('''        groups=sorted(k for k in f if k not in ("specifications",)), processing=sorted(f["processing"]),
        intervals="intervals" in f, session_description=text(f["session_description"][()]),
''','''        electrode_groups=sorted(k for k in f["general/extracellular_ephys"] if k != "electrodes"),
        acquisition=sorted(f["acquisition"]), processing=sorted(f["processing"]), intervals="intervals" in f,
        session_description=text(f["session_description"][()]),
''')
r('slow=slow[:, :].astype(np.float32))','slow=slow.astype(np.float32))')
r('checked against the 60 Hz line in the notebook','checked against the files\' clock times in the notebook')
r('''            swap=False, live_only=True):''','''            swap=(), live_only=True):''')
r('''    """One row per seizure: animal, session, start, end, and HPC power, SN power and coherence [3, 4, 3]."""''','''    """One row per seizure: animal, session, start, end, and HPC power, SN power and coherence [3, 4, 3].
    swap: the animals for which the HPC and SN electrodes are exchanged."""''')
r('''parity = 1 - parity if swap else parity''','''parity = 1 - parity if rec["animal"] in swap else parity''')
r('''larger ictal signal (penicillin was injected in the HPC). The swapped assignment is always run too.''','''larger ictal signal (penicillin was injected in the HPC). The notebook shows how well that holds, and runs
# the exchanged assignment too.''')
r('''    def inside(c):
        return integrate.simpson(phi * (stats.norm.cdf(z + np.sqrt(2) * c) - stats.norm.cdf(z - np.sqrt(2) * c)) ** m, x=z)
    q = abs(q)
    if np.isinf(df):
        return float(np.clip(1 - inside(q), 0, 1))
''','''    def inside(c):
        c = np.sqrt(2) * np.atleast_1d(c)[:, None]
        return integrate.simpson(phi * (special.ndtr(z + c) - special.ndtr(z - c)) ** m, x=z, axis=1)
    q = abs(q)
    if np.isinf(df):
        return float(np.clip(1 - inside(q)[0], 0, 1))
''')
r('''dens * np.array([inside(q * v) for v in s]), x=s''','''dens * inside(q * s), x=s''')
r('from scipy import integrate, signal, stats','from scipy import integrate, signal, special, stats')
s+='''

SIGNALS = ["HPC", "SN", "HPC/SN"]
_recordings = None


def _one(setting):
    rows = measure(_recordings, **setting)
    out = {}
    for animal in ("NHP 1", "NHP 2"):
        x = np.stack([r[4] for r in rows if r[0] == animal])
        for s, name in enumerate(SIGNALS):
            for b, band in enumerate(BANDS):
                out[animal, name, band] = dict(friedman(x[:, s, :, b]), means=x[:, s, :, b].mean(0),
                                               sem=stats.sem(x[:, s, :, b], axis=0), n=len(x))
    return out


def run(recordings, settings, processes=4):
    """`measure` and `friedman` for each setting (a dict of measure's arguments), in parallel."""
    global _recordings
    _recordings = recordings
    with get_context("fork").Pool(processes) as pool:
        return pool.map(_one, settings, chunksize=1)
'''
open(p,'w').write(s)
E
sed -n 1,5p seizures.py; ls ../../tools | head -30; grep -n "handover" -A40 ../../tools/entry.py | grep -nE "Result|Summary|strip|conclu" | head
```

```
"""Loading and measures for DANDI:001069 (Connolly et al. 2024, doi:10.1371/journal.pone.0307906).

The files hold raw traces only: no seizure times, no pattern labels, and every electrode location is
"unknown". What the paper's analysis needs beyond the traces is rebuilt here, and each rebuilt part is
an ASSUMPTION of this entry, marked as such below:
__pycache__
agent_run.py
api_schemas
archive_transcripts.sh
archives
author_notes.py
authors.py
backfill_summaries.py
blind.sh
build_dryad_targets.py
build_ebrains_targets.py
build_figshare_targets.py
build_openneuro_targets.py
build_osf_targets.py
build_physionet_targets.py
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE "Slot|slot|#[0-9a-f]{6}" /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md | head -14
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/build.py <<'E'
import nbformat as nbf, os, sys
from nbformat.v4 import new_notebook,new_markdown_cell as M,new_code_cell as C
def code(src,*tags):
    c=C(src.strip("\n")); 
    if tags: c.metadata["tags"]=list(tags)
    return c
import importlib.util
sp=importlib.util.spec_from_file_location("txt",os.path.join(os.path.dirname(os.path.abspath(__file__)),"txt.py")); T=importlib.util.module_from_spec(sp); sp.loader.exec_module(T)
cells=[M(T.header),
code('''
import itertools
import time
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import requests
from scipy import stats

import seizures as sz

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 200)
INK, MUTED, BLUE, ORANGE = "#0b0b0b", "#898781", "#2a78d6", "#eb6834"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": MUTED, "font.size": 9})

started = time.time()
recordings = sz.load_all()
print(f"streamed {len(recordings)} files of DANDI:{sz.DANDISET_ID} version {sz.DANDISET_VERSION} in {time.time() - started:.0f} s")
'''),
M("## Data check\n\nEach check of the metadata against the values is stated under its output."),
code('''
info = pd.DataFrame([{
    "session": r["session"], "subject": r["subject"], "sex": r["sex"], "taken as": r["animal"], "start": r["start"][:19],
    "minutes": round(r["minutes"], 1), "Hz": r["rate"], "neural ch.": len(r["names"]),
    "analog ch.": len(r["all_names"]) - len(r["names"]), "min uV": round(r["uv_range"][0]), "max uV": round(r["uv_range"][1]),
    "samples at ADC limit": r["clipped"]} for r in recordings])
print(info.to_string(index=False))
print("\\nstated unit of the traces:", {r["unit"] for r in recordings})
print("minutes per animal:", info.groupby("taken as").minutes.sum().round(1).to_dict())

print("\\nSampling rate: gap between the end of a file (samples / 2000 Hz) and the clock start of the next one of the day")
for a, b in zip(recordings, recordings[1:]):
    if a["session"][:10] == b["session"][:10]:
        gap = (pd.Timestamp(b["start"]) - pd.Timestamp(a["start"])).total_seconds() - a["minutes"] * 60
        print(f"  {a['session']} -> {b['session']}: {gap:.1f} s")

print("\\nRepeated recordings: largest |r| between the first 5 min of any two files of one animal, contact by contact")
for animal in ("NHP 1", "NHP 2"):
    group = [r for r in recordings if r["animal"] == animal]
    worst = 0
    for a, b in itertools.combinations(group, 2):
        for c in set(a["names"]) & set(b["names"]):
            x, y = (np.diff(r["slow"][:30000, r["names"].index(c)]) for r in (a, b))
            worst = max(worst, abs(np.corrcoef(x, y)[0, 1]))
    print(f"  {animal}: {worst:.3f} over {len(group)} files")
''',"sanity"),
M(T.check1),
code('''
import seizures as sz

for asset in sz.assets():
    f = sz.open_nwb(asset)
    print(asset["path"].split("/")[1], "| acquisition:", list(f["acquisition"]), "| processing:", list(f["processing"]),
          "| intervals (epochs, trials):", "intervals" in f, "| session_description:", repr(sz.text(f["session_description"][()])))
''',"finding-no-seizure-annotations"),
code('''
import seizures as sz

for asset in sz.assets():
    f = sz.open_nwb(asset)
    e = f["general/extracellular_ephys/electrodes"]
    print(asset["path"].split("/")[1], "| columns:", [sz.text(c) for c in e.attrs["colnames"]],
          "| locations:", {sz.text(v) for v in e["location"][:]}, "| groups:", {sz.text(v) for v in e["group_name"][:]})
    print("    channels:", " ".join(sz.text(c) for c in e["channel_name"][:]))
''',"finding-electrodes-unlabelled"),
M(T.check2),
code('''
meta = requests.get(f"{sz.API}/dandisets/{sz.DANDISET_ID}/versions/{sz.DANDISET_VERSION}/", timeout=60)
meta.raise_for_status()
meta = meta.json()
print("name:", meta["name"], "\\nrelatedResource:", meta["relatedResource"], "\\ndescription:", meta["description"])
''',"finding-paper-not-linked"),
M("### Electrodes, rings and usable contacts\n\n"+T.layout),
code('''
def label(rec, idx):
    return " ".join(rec["names"][i][4:] for i in idx)

for r in recordings:
    parts = []
    for parity, name in ((1, "odd"), (0, "even")):
        idx = [i for i, c in enumerate(r["names"]) if sz.number(c) >= 33 and sz.number(c) % 2 == parity]
        live = sz.live_contacts(r["corr"], r["names"], parity)
        top, bottom = sz.rings_used(r, parity)
        parts.append(f"{name}: live {label(r, live)} | not live {label(r, [i for i in idx if i not in live]) or 'none'} "
                     f"| pair ({label(r, top)}) - ({label(r, bottom)})")
    print(r["session"], r["animal"], "\\n   ", "\\n    ".join(parts))

print("\\nsub-KP, 2019_07_22_005: |r| between contacts (median over 100 s blocks, 100 Hz differences)")
r = recordings[0]
print(pd.DataFrame(np.abs(r["corr"]), index=r["names"], columns=r["names"]).round(2).to_string())
''',"finding-open-contacts"),
M(T.layout2),
code('''
sos = sz.signal.butter(3, [5, 45], "bandpass", fs=sz.FS, output="sos")
rows = []
for r in recordings:
    events = [e for e in r["marks"]["main"][0] if (e[0], e[1]) in r["extracts"]]
    if not events:
        continue
    row = {"session": r["session"], "animal": r["animal"], "seizures": len(events)}
    bip = {}
    for parity, name in ((1, "odd"), (0, "even")):
        top, bottom = sz.rings_used(r, parity)
        live = sz.live_contacts(r["corr"], r["names"], parity)
        single, pair = [], []
        for start, end, _ in events:
            cut = r["cuts"][end][int((sz.PAD_S - 3) * sz.FS):int(sz.PAD_S * sz.FS)] * r["uv"]
            x = sz.signal.sosfiltfilt(sos, cut, axis=0)
            single.append(np.median(x[:, live].std(0)))
            pair.append((x[:, top].mean(1) - x[:, bottom].mean(1)).std())
        bip[name] = np.array(pair)
        row[f"{name}: contact uV"], row[f"{name}: bipolar uV"] = np.median(single).round(1), np.median(pair).round(1)
    row["odd bipolar larger in"] = int((bip["odd"] > bip["even"]).sum())
    rows.append(row)
side = pd.DataFrame(rows)
print("RMS (5-45 Hz) in the last 3 s of the seizures, median over seizures:")
print(side.to_string(index=False))
print(side.groupby("animal")[["odd bipolar larger in", "seizures"]].sum().to_string())
print("\\nsub-Dory: |r| of chan5 (outside the two electrodes, shows the seizures) with the live contacts, median per electrode")
for r in recordings:
    if r["animal"] == "NHP 2":
        i = r["names"].index("chan5")
        print("  ", r["session"], {n: round(float(np.median([abs(r["corr"][i, j]) for j in sz.live_contacts(r["corr"], r["names"], p)])), 2)
                                  for p, n in ((1, "odd"), (0, "even"))})
''',"sanity"),
M(T.side),
M("### Seizures marked again\n\n"+T.marking),
code('''
rows = []
for r in recordings:
    rows.append({"session": r["session"], "animal": r["animal"], **{k: len(v[0]) for k, v in r["marks"].items()},
                 "used (main)": sum((e[0], e[1]) in r["extracts"] for e in r["marks"]["main"][0]),
                 "runs too sparse (main)": len(r["marks"]["main"][1])})
found = pd.DataFrame(rows)
print("Seizures found per recording, by marking rule:")
print(found.to_string(index=False))
totals = found.drop(columns="session").groupby("animal").sum()
print("\\n", totals.to_string())
print("\\nPaper (Methods 2.5.1): 14 in NHP 1 and 59 in NHP 2")
print("Recording days in the files:", {a: sorted({r["session"][:10] for r in recordings if r["animal"] == a}) for a in ("NHP 1", "NHP 2")})
print("\\nMarks of the main rule (start s, length s; * not used, no full period plus half a window before the start or after the end):")
for r in recordings:
    print("  ", r["session"], ", ".join(f"{s:.1f} ({e - s:.1f}){'' if (s, e) in r['extracts'] else '*'}" for s, e, _ in r["marks"]["main"][0]) or "none")
lengths = {a: [e - s for r in recordings if r["animal"] == a for s, e, _ in r["marks"]["main"][0]] for a in ("NHP 1", "NHP 2")}
print("\\nlength, median and range (s):", {a: (float(np.median(v)), min(v), max(v)) for a, v in lengths.items()})
''',"finding-seizure-count","claim:seizure-counts"),
code('''
fig, axes = plt.subplots(6, 2, figsize=(11, 7.5), sharex="col")
picks = [(0, 0), (0, 4), (3, 1), (5, 2), (6, 2), (8, 1)]
for row, (k, j) in zip(axes, picks):
    r = recordings[k]
    start, end, _ = [e for e in r["marks"]["main"][0] if (e[0], e[1]) in r["extracts"]][j]
    i = r["names"].index(sz.MARK_ON[r["subject"]])
    y = r["slow"][:, i] * r["uv"][i] / 1000
    for ax, t in zip(row, (start, end)):
        s = np.arange(int((t - 6) * 100), min(int((t + 6) * 100), len(y)))
        s = s[s >= 0]
        ax.plot(s / 100 - t, y[s], color=BLUE, lw=0.8)
        ax.axvline(0, color=INK, lw=1)
    row[0].set_ylabel(f"{r['animal']}\\n{r['session'][5:]}\\nmV", fontsize=8)
axes[0, 0].set_title("Around the marked start")
axes[0, 1].set_title("Around the marked end")
for ax in axes[-1]:
    ax.set_xlabel("s from the mark")
fig.suptitle("Six of the seizures on the marking contact, 100 Hz; line, the mark; axes hold every point")
fig.tight_layout()
plt.show()
'''),
M(T.marks2),
M("## Measures and readings\n\n"+T.readings),
code('''
MAIN = dict(norm="recording", taper="3/5", windows="inside", hpc="electrode")
grid = [dict(norm=n, taper=t, windows=w, hpc=h) for n, t, w, h in itertools.product(
    ("recording", "extract"), ("3/5", "2/3"), ("inside", "centre"), ("electrode", "lead"))]
assert grid[0] == MAIN
variants = {"marks: threshold 3": dict(marking="threshold 3"), "marks: threshold 6": dict(marking="threshold 6"),
            "marks: shortest 5 s": dict(marking="shortest 5 s"),
            "electrodes exchanged in NHP 1": dict(swap=("NHP 1",)), "electrodes exchanged in NHP 2": dict(swap=("NHP 2",)),
            "outermost rings, all contacts": dict(live_only=False)}
t0 = time.time()
results = sz.run(recordings, grid + list(variants.values()))
print(f"{len(results)} settings in {time.time() - t0:.0f} s")
main = results[0]
rows_main = sz.measure(recordings, **MAIN)
BANDS, ANIMALS = list(sz.BANDS), ["NHP 1", "NHP 2"]


def table(res, signal, which):
    """Means and SEM in the four periods, and the post hoc p values of period `which` against pre-ictal."""
    out = []
    for a, b in itertools.product(ANIMALS, BANDS):
        f = res[a, signal, b]
        out.append({"animal": a, "n": f["n"], "band Hz": b,
                    **{p: f"{m:.3g} +- {e:.2g}" for p, m, e in zip(sz.PERIODS, f["means"], f["sem"])},
                    "Friedman p": f"{f['friedman']:.2g}", **{f"{sz.PERIODS[i + 1]}: {k}": f"{'+' if d > 0 else '-' if d < 0 else '0'} {f[n][i]:.2g}"
                    for i in which for k, n, d in (("Dunnett ranks", "ranks", f["direction"][i]), ("Dunnett values", "values", f["change"][i]),
                                                    ("Tukey ranks", "tukey", f["direction"][i]))}})
    return pd.DataFrame(out).to_string(index=False)


def differs(res, a, signal, b, period, test, mult):
    return res[a, signal, b][test][period - 1] * mult < 0.05


def higher(res, a, signal, b, period, test, mult):
    f = res[a, signal, b]
    sign = f["change"] if test == "values" else f["direction"]
    return sign[period - 1] > 0 and differs(res, a, signal, b, period, test, mult)


def by_reading(judge):
    """The criterion under every reading: the 16 settings, Dunnett on ranks or values, times 1 or 3."""
    main_outcome = judge(main, "ranks", 1)
    print("main reading:", main_outcome)
    print("main settings, other tests:", {f"{t} x{m}": judge(main, t, m) for t in ("ranks", "values") for m in (1, 3)})
    for t in ("ranks", "values"):
        print(f"16 settings, Dunnett on {t}:", dict(Counter(judge(r, t, m) for r in results[:16] for m in (1, 3))))
    names = ["norm", "taper", "windows", "hpc"]
    for name in names:
        print(f"  ranks, by {name}:", {v: dict(Counter(judge(r, "ranks", m) for g, r in zip(grid, results) if g[name] == v for m in (1, 3)))
                                       for v in dict.fromkeys(g[name] for g in grid)})
    print("variants of this entry's own choices (ranks x1):")
    for name, r in zip(variants, results[16:]):
        print(f"  {name}: {judge(r, 'ranks', 1)}")


def by_recording(signal, bands, period, base=0):
    """In how many seizures of each recording the period is above the base period, main reading."""
    s = sz.SIGNALS.index(signal)
    out = {}
    for a, session, _, _, v in rows_main:
        out.setdefault((a, session), []).append([v[s, period, BANDS.index(b)] > v[s, base, BANDS.index(b)] for b in bands])
    print(f"seizures with {signal} higher in {sz.PERIODS[period]} than {sz.PERIODS[base]}, per recording, bands {bands}:")
    for (a, session), v in out.items():
        print("  ", a, session, [f"{int(c)}/{len(v)}" for c in np.sum(v, 0)])


S1 = {("NHP 1", "HPC"): [(.049, .127, .078, .042), (.010, .060, .070, .038), (.003, .030, .025, .054)],
      ("NHP 2", "HPC"): [(.082, .116, .069, .049), (.008, .020, .018, .010), (.002, .008, .005, .028)]}
print("\\nHPC power, ratio to pre-ictal: this entry and the paper's S1 Table (arbitrary units, so only ratios compare)")
for (a, s), v in S1.items():
    for b, paper in zip(BANDS, v):
        here = main[a, s, b]["means"]
        print(f"  {a} {b} Hz: here {np.round(here / here[0], 2).tolist()} | S1 Table {np.round(np.array(paper) / paper[0], 2).tolist()}")
'''),
code('''
fig, axes = plt.subplots(3, 3, figsize=(10, 7.5), sharex=True)
for i, s in enumerate(sz.SIGNALS):
    for j, b in enumerate(BANDS):
        ax = axes[i, j]
        for a, color, off in (("NHP 1", BLUE, -0.06), ("NHP 2", ORANGE, 0.06)):
            f = main[a, s, b]
            scale = f["means"][0] if s != "HPC/SN" else 1
            ax.errorbar(np.arange(4) + off, f["means"] / scale, f["sem"] / scale, color=color, marker="o", ms=6, lw=2, label=f"{a} (n = {f['n']})")
        ax.set_title(f"{s}, {b} Hz", color=INK)
        ax.set_xticks(range(4), sz.PERIODS, rotation=20)
    axes[i, 0].set_ylabel("coherence" if s == "HPC/SN" else "power / pre-ictal mean")
axes[0, 0].legend(frameon=False)
fig.suptitle("Main reading, mean and SEM over seizures (axes hold every mean and bar)")
fig.tight_layout()
plt.show()
'''),
M(T.c_on),
code('''
print(table(main, "HPC", [0]))


def judge(res, test, mult):
    n = sum(higher(res, a, "HPC", b, 1, test, mult) for a in ANIMALS for b in BANDS)
    return "reproduced" if n == 6 else "partially reproduced" if n >= 4 else "not reproduced"


by_reading(judge)
by_recording("HPC", BANDS, 1)
''',"claim:fig2e-hpc-power-onset"),
M(T.r_on),
M(T.c_off),
code('''
print(table(main, "HPC", [1]))


def judge(res, test, mult):
    rises = [higher(res, a, "HPC", b, 2, test, mult) for a, b in (("NHP 1", "13-25"), ("NHP 2", "13-25"), ("NHP 1", "8-12"))]
    if not all(rises):
        return "not reproduced"
    return "partially reproduced" if any(differs(res, a, "HPC", "1-7", 2, test, mult) for a in ANIMALS) else "reproduced"


by_reading(judge)
by_recording("HPC", BANDS, 2)
print("\\nsettings under which the 1-7 Hz test finds no difference in either animal (ranks x1):")
print("  ", [g for g, r in zip(grid, results) if not any(differs(r, a, "HPC", "1-7", 2, "ranks", 1) for a in ANIMALS)] or "none")
''',"claim:fig2e-hpc-power-offset"),
M(T.r_off),
M(T.c_son),
code('''
print(table(main, "SN", [0]))
print("\\n1-7 Hz, Dunnett on ranks, onset / offset / post-ictal:", {a: [f"{'+' if d > 0 else '-'} {p:.2g}" for p, d in zip(main[a, "SN", "1-7"]["ranks"], main[a, "SN", "1-7"]["direction"])] for a in ANIMALS})


def judge(res, test, mult):
    both = [all(higher(res, a, "SN", b, 1, test, mult) for b in BANDS[1:]) for a in ANIMALS]
    low = any(differs(res, a, "SN", "1-7", p, test, mult) for a in ANIMALS for p in (1, 2, 3))
    return "reproduced" if all(both) and not low else "partially reproduced" if any(both) else "not reproduced"


by_reading(judge)
by_recording("SN", BANDS, 1)
''',"claim:fig2e-sn-power-onset"),
M(T.r_son),
M(T.c_soff),
code('''
print(table(main, "SN", [1]))


def judge(res, test, mult):
    second = all(higher(res, "NHP 2", "SN", b, 2, test, mult) for b in BANDS[1:])
    first = not any(differs(res, "NHP 1", "SN", b, 2, test, mult) for b in BANDS[1:])
    return "reproduced" if second and first else "partially reproduced" if second or first else "not reproduced"


by_reading(judge)
by_recording("SN", BANDS, 2)
''',"claim:fig2e-sn-power-offset"),
M(T.r_soff),
M(T.c_coh),
code('''
print(table(main, "HPC/SN", [0]))
print("\\n13-25 Hz, offset / post-ictal, Dunnett on ranks:", {a: [f"{'+' if d > 0 else '-'} {p:.2g}" for p, d in zip(main[a, "HPC/SN", "13-25"]["ranks"][1:], main[a, "HPC/SN", "13-25"]["direction"][1:])] for a in ANIMALS})
EXPECTED = [("NHP 1", 0, 0.50, 0.05), ("NHP 1", 1, 0.55, 0.055), ("NHP 2", 0, 0.53, 0.053), ("NHP 2", 1, 0.62, 0.062)]
for a, p, value, tol in EXPECTED:
    got = main[a, "HPC/SN", "13-25"]["means"][p]
    print(f"  {a} {sz.PERIODS[p]} 13-25 Hz: {got:.3f}, S2 Table {value} +- {tol}: {'within' if abs(got - value) <= tol else 'outside'}")


def judge(res, test, mult):
    rise = [higher(res, a, "HPC/SN", "13-25", 1, test, mult) for a in ANIMALS]
    other = any(higher(res, a, "HPC/SN", b, 1, test, mult) for a in ANIMALS for b in BANDS[:2])
    means = all(abs(res[a, "HPC/SN", "13-25"]["means"][p] - v) <= t for a, p, v, t in EXPECTED)
    if all(rise) and not other:
        return "reproduced" if means else "partially reproduced"
    return "partially reproduced" if sum(rise) == 1 else "not reproduced"


by_reading(judge)
by_recording("HPC/SN", BANDS, 1)
print("\\nNHP 1 and NHP 2 pre-ictal and onset means at 13-25 Hz by taper (whole-recording z-score, windows inside, 12-contact electrode):")
for g, r in zip(grid, results):
    if g["norm"] == "recording" and g["windows"] == "inside" and g["hpc"] == "electrode":
        print("  ", g["taper"], {a: r[a, "HPC/SN", "13-25"]["means"][:2].round(3).tolist() for a in ANIMALS})
d = np.array([v[2, 1, 2] - v[2, 0, 2] for a, *_, v in rows_main if a == "NHP 1"])
print(f"NHP 1 change at 13-25 Hz: mean {d.mean():.3f}, 95% CI {np.round(stats.t.interval(0.95, len(d) - 1, d.mean(), stats.sem(d)), 3).tolist()}, higher in {(d > 0).sum()} of {len(d)}")
''',"claim:fig3b-hpc-sn-coherence-onset"),
M(T.r_coh),
M(T.blocked),
code('''
print("onset, offset or pattern labels in any file:", any(r["intervals"] or r["processing"] or r["acquisition"] != ["ElectricalSeries"] for r in recordings))
print("electrode locations over all files:", sorted({v for r in recordings for v in r["locations"]}))
r = [r for r in recordings if r["animal"] == "NHP 2"][1]
print("NHP 2 channels outside the two 12-contact electrodes:", [c for c in r["names"] if sz.number(c) < 33],
      "(the chronic lead and the 2 ECoG contacts are not told apart by any field)")
print(f"\\nnotebook time {(time.time() - started) / 60:.1f} min")
''',"claim:labels-absent"),
M(T.summary)]
nb=new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
for i,c in enumerate(nb.cells): c["id"]=f"c{i:02d}"
nbf.write(nb,sys.argv[1])
E
cat > $TMPDIR/w/txt.py <<'E'
header=check1=check2=layout=layout2=side=marking=marks2=readings=c_on=r_on=c_off=r_off=c_son=r_son=c_soff=r_soff=c_coh=r_coh=blocked=summary="TODO"
E
cat > entry.yaml <<'E'
schema_version: 1
name: connolly-2024-seizure
type: reproduction
title: Substantia nigra and hippocampus during temporal lobe seizures in macaques (Connolly et al. 2024)
description: Tests findings of Connolly et al. (2024) on dandiset 001069, raw local field potentials of two
  macaques during penicillin-induced hippocampal seizures. The files hold no seizure times, pattern
  labels or electrode locations, so seizures are marked again with an explicit rule and the electrodes are
  inferred, and power and coherence in the pre-ictal, onset, offset and post-ictal periods are compared
  over all seizures. Findings that need the onset and offset pattern labels are blocked.
license: Apache-2.0
notebooks:
- path: reproduce_connolly_2024.ipynb
  title: Reproducing Connolly et al. (2024) from dandiset 001069
  runtime_minutes: 3
helpers:
- seizures.py
related:
- id: dandi:001069/0.240621.2139
  relation: uses_data
- id: doi:10.1371/journal.pone.0307906
  relation: reproduces
E
printf 'h5py\nmatplotlib\nnumpy\npandas\nremfile\nrequests\nscipy\n' > requirements.in
cd ../..; python3 -c "import nbformat" && python3 $TMPDIR/w/build.py entries/connolly-2024-seizure/reproduce_connolly_2024.ipynb && time python tools/entry.py lock entries/connolly-2024-seizure 2>&1 | tail -4; time python tools/entry.py run entries/connolly-2024-seizure 2>&1 | tail -15; ls executed/connolly-2024-seizure; date -u
```

```
10:Everything below is plain hex. In an HTML chart, **define the slots you use as
18:  --surface-1:      #ffffff;   /* chart surface */
19:  --text-primary:   #191919;
20:  --text-secondary: #666666;
21:  --series-1:       #257de0;   /* categorical slot 1 */
27:    --surface-1:      #191919;
28:    --text-primary:   #efefef;
29:    --text-secondary: #9c9c9c;
30:    --series-1:       #338ced;
35:  --surface-1:      #191919;
36:  --text-primary:   #efefef;
37:  --text-secondary: #9c9c9c;
38:  --series-1:       #338ced;
52:| Slot | Hue | Light | Dark |
wrote connolly-2024-seizure/requirements.lock.txt (Python 3.13, with hashes)

real	0m0.354s
user	0m0.222s
sys	0m0.066s
Installed kernelspec registry-connolly-2024-seizure in executed/connolly-2024-seizure/.venv/share/jupyter/kernels/registry-connolly-2024-seizure
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 50,64p /tmp/claude-1001/bundled-skills/2.1.354/*/dataviz/references/palette.md; mkdir -p $TMPDIR/figs; python3 - <<'E' | sed -E 's/ +$//' > $TMPDIR/out.txt
import nbformat,base64,os
nb=nbformat.read('executed/connolly-2024-seizure/reproduce_connolly_2024.ipynb',4);k=0
for c in nb.cells:
    if c.cell_type!='code': continue
    print('#####',c.metadata.get('tags'))
    for o in c.outputs:
        if 'text' in o: print(o.text)
        elif 'data' in o and 'image/png' in o.data:
            open(f"{os.environ['TMPDIR']}/figs/f{k}.png",'wb').write(base64.b64decode(o.data['image/png'])); k+=1
        else: print(str(o)[:300])
E
wc -c $TMPDIR/out.txt; head -c 28000 $TMPDIR/out.txt
```

```
dark surface, not a separate palette:

| Slot | Hue | Light | Dark |
|------|-----|-------|------|
| 1 | blue | `#257de0` | `#338ced` |
| 2 | orange | `#f47230` | `#e76624` |
| 3 | aqua | `#00b894` | `#00a888` |
| 4 | yellow | `#f2a600` | `#d28e05` |
| 5 | magenta | `#ee7fac` | `#e24d8b` |
| 6 | green | `#008a17` | `#0aac23` |
| 7 | violet | `#6a4ce2` | `#9887ef` |
| 8 | red | `#ec4647` | `#eb6263` |

This order passes every hard gate in both modes on the default *adjacent*
pairlist (stacks, bars, lines): worst adjacent CVD Delta E 11.8 light / 10.1 dark
31014 /tmp/claude-1001/out.txt
##### None
streamed 10 files of DANDI:001069 version 0.240621.2139 in 20 s

##### ['sanity']
[... 351 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27800 $TMPDIR/out.txt; ls $TMPDIR/figs; sed -i 's/#2a78d6/#257de0/; s/#eb6834/#f47230/' $TMPDIR/w/build.py
```

```
+- 0.025 0.535 +- 0.022  0.458 +- 0.014     0.0026               + 0.51                + 0.13             + 0.65
 NHP 2 39     1-7 0.554 +- 0.015 0.561 +- 0.019 0.548 +- 0.015  0.489 +- 0.011      0.005                  + 1                + 0.97                + 1
 NHP 2 39    8-12 0.521 +- 0.018 0.536 +- 0.014 0.528 +- 0.019  0.479 +- 0.015      0.084               + 0.97                + 0.85             + 0.99
 NHP 2 39   13-25 0.483 +- 0.012  0.615 +- 0.02 0.505 +- 0.015 0.449 +- 0.0084    1.9e-09            + 1.7e-06             + 3.8e-10          + 3.4e-06

13-25 Hz, offset / post-ictal, Dunnett on ranks: {'NHP 1': ['+ 0.89', '- 0.051'], 'NHP 2': ['+ 0.41', '- 0.47']}
  NHP 1 pre-ictal 13-25 Hz: 0.516, S2 Table 0.5 +- 0.05: within
  NHP 1 onset 13-25 Hz: 0.572, S2 Table 0.55 +- 0.055: within
  NHP 2 pre-ictal 13-25 Hz: 0.483, S2 Table 0.53 +- 0.053: within
  NHP 2 onset 13-25 Hz: 0.615, S2 Table 0.62 +- 0.062: within
main reading: partially reproduced
main settings, other tests: {'ranks x1': 'partially reproduced', 'ranks x3': 'partially reproduced', 'values x1': 'partially reproduced', 'values x3': 'partially reproduced'}
16 settings, Dunnett on ranks: {'partially reproduced': 32}
16 settings, Dunnett on values: {'partially reproduced': 28, 'reproduced': 2, 'not reproduced': 2}
  ranks, by norm: {'recording': {'partially reproduced': 16}, 'extract': {'partially reproduced': 16}}
  ranks, by taper: {'3/5': {'partially reproduced': 16}, '2/3': {'partially reproduced': 16}}
  ranks, by windows: {'inside': {'partially reproduced': 16}, 'centre': {'partially reproduced': 16}}
  ranks, by hpc: {'electrode': {'partially reproduced': 16}, 'lead': {'partially reproduced': 16}}
variants of this entry's own choices (ranks x1):
  marks: threshold 3: partially reproduced
[... 30 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/f0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/f1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open('build.py').read()
a='''by_recording("HPC", BANDS, 1)
\'\'\',"claim:fig2e-hpc-power-onset"),'''
assert s.count(a)==1
s=s.replace(a,'''by_recording("HPC", BANDS, 1)

print("\\\\nNHP 2, 1-7 Hz: the direction above is that of the mean rank. Mean and median power, and seizures that rise:")
for name, r in (("12-contact electrode, whole-recording z-score", dict(MAIN)), ("12-contact electrode, z-score of the extract", dict(MAIN, norm="extract")),
                ("chronic lead contact, whole-recording z-score", dict(MAIN, hpc="lead"))):
    v = np.array([x[4][0, :2, 0] for x in sz.measure(recordings, **r) if x[0] == "NHP 2"])
    print(f"  {name}: mean {v[:, 0].mean():.4f} -> {v[:, 1].mean():.4f}, median {np.median(v[:, 0]):.4f} -> {np.median(v[:, 1]):.4f}, higher in {(v[:, 1] > v[:, 0]).sum()} of {len(v)}")


def judge_means(res, test, mult):
    n = sum(higher(res, a, "HPC", b, 1, test, mult) and res[a, "HPC", b]["means"][1] > res[a, "HPC", b]["means"][0] for a in ANIMALS for b in BANDS)
    return "reproduced" if n == 6 else "partially reproduced" if n >= 4 else "not reproduced"


print("if the mean must rise as well as the rank: main", judge_means(main, "ranks", 1), "| 16 settings, ranks:",
      dict(Counter(judge_means(r, "ranks", m) for r in results[:16] for m in (1, 3))))
\'\'\',"claim:fig2e-hpc-power-onset"),''').replace('"claim:labels-absent"','"blocked-claims"')
open('build.py','w').write(s)
E
cat > txt.py <<'E'
CAUTION="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
header='''# Reproducing Connolly et al. (2024) from dandiset 001069

**Paper.** Connolly et al. (2024). Seizure onset and offset pattern determine the entrainment of the cortex and substantia nigra in the nonhuman primate model of focal temporal lobe seizures. *PLOS ONE*. [doi:10.1371/journal.pone.0307906](https://doi.org/10.1371/journal.pone.0307906). The claims file was written from the version of record (PMC11356443) and its supplement. The paper links no analysis code.

**Dandiset.** [DANDI:001069](https://dandiarchive.org/dandiset/001069/0.240621.2139), version 0.240621.2139. The claims file gives no version cited by the paper. This is the only published version, so it is pinned.

**What the dandiset holds.** Ten files of raw voltage traces, four from a male (sub-KP) and six from a female (sub-Dory). There are no seizure times, no onset or offset pattern labels, and every electrode location is "unknown".

**What is rebuilt here, as assumptions.** Seizures are marked again with an explicit rule. The two 12-contact electrodes, their rings, and which one is in the hippocampus (HPC) and which in the substantia nigra (SN) are inferred from channel numbers and signals. This is enough to test the findings on all seizures combined. The pattern labels are the judgement of a trained experimenter with no numerical rule, so findings that need them are blocked.

No random numbers are drawn anywhere in this notebook.

| Claim | Status |
|---|---|
| fig2e-hpc-power-onset | tested |
| fig2e-hpc-power-offset | tested |
| fig2e-sn-power-onset | tested |
| fig2e-sn-power-offset | tested |
| fig3b-hpc-sn-coherence-onset | tested |
| seizure-counts | blocked: metadata insufficient (a new count is shown) |
| fig4c-onset-patterns, fig5d-offset-patterns | blocked: metadata insufficient |
| fig4d-sn-power-laf-has, fig4e-coherence-laf-specific, fig4e-preictal-coherence-has-higher | blocked: metadata insufficient |
| fig5e-sn-power-postictal, fig5f-coherence-postictal-increase, fig5f-bs-lower-offset-coherence, fig5f-postictal-coherence-no-difference | blocked: metadata insufficient |
| fig6b-si-power-laf-onset, fig6b-si-power-laf-above-has, fig6c-hpc-si-coherence-onset, fig6d-si-power-postictal, fig6d-si-power-arr-lower, fig6e-hpc-si-coherence-arr-postictal, fig6e-hpc-si-coherence-rhy-higher | blocked: metadata insufficient |
'''
check1='''The stated rate of 2000 Hz agrees with the clock: files that follow each other start 0.7 to 118 s after the previous one ends, and none overlap. All traces of a file are columns of one array, so they share a clock. No two files of an animal hold the same traces. The sexes match the paper (one male, one female). The files do not say which animal is NHP 1. sub-KP is taken as NHP 1 and sub-Dory as NHP 2, because only NHP 2 had a chronic lead and ECoG contacts (Methods 2.2) and only sub-Dory has neural channels outside 33 to 56. The number of seizures found below agrees with this.

The next two cells show what the files say about seizures and electrodes.'''
check2='''Each file has one `ElectricalSeries` and nothing else: no intervals, no processed data, no description. The electrode table has four columns, none of which says where a contact is. The archive's metadata does not name the paper.'''
layout='''The paper describes two 12-contact electrodes, each of 4 rings of 3 segments (Methods 2.4), and subtracts the ventral from the dorsal ring after averaging the segments of a ring (Methods 2.5.1). **Assumption:** channels 33 to 56 are the two electrodes, odd numbers one and even numbers the other, with three consecutive contacts of an electrode per ring. Two things support it: correlations are high within the odd and within the even channels and low between them, and sub-KP stores mostly every sixth channel (33, 39, 45, 51 and 34, 40, 46, 52), which is one contact per ring.

Some contacts do not follow their electrode. A contact is used ("live") when it belongs to the largest group of its electrode's contacts joined by |r| of 0.5 or more. The bipolar signal is the top minus the bottom ring that has a live contact. Which end is dorsal is unknown, and it does not matter, because power and coherence magnitude do not depend on the sign.'''
layout2='''In sub-KP the correlation falls with ring distance (chan33 with 39, 45, 51: 0.94, 0.77, 0.42), as the assumed layout predicts. Contacts 42 and 52 in July 2019 and 33 or 51 in October 2019 do not follow their electrode, and in sub-Dory 8 or 9 of 24 contacts do not. sub-KP has one contact per ring, so the average over three segments cannot be made for that animal.'''
side='''**Assumption: which electrode is in the HPC.** Penicillin was injected in the HPC, so its electrode should have the larger ictal signal. In NHP 1 the odd electrode does in 14 of 14 seizures, by 4 to 22 times in the medians per recording. In NHP 2 the even electrode does in 25 of 39: in all seizures of recordings 002, 003, 005 and 006, and in 2 of 16 in 001 and 004. It also follows chan5, the contact outside both electrodes that shows the seizures, more closely in recordings 001 to 004. The even electrode is taken as the HPC one in NHP 2, with less certainty than in NHP 1. Both assignments are run below. The signal of the even electrode changes during the day (medians of 19 to 82 uV per contact in 001 to 005), so it may have moved.'''
marking='''The paper marked seizures by hand "based on electrophysiological signal" (Methods 2.5.1) and gives no rule. **Assumption:** the rule here is explicit. The RMS of the 5 to 45 Hz signal in 0.25 s bins must exceed 4 times the recording's median, active bins at most 0.75 s apart are joined, and a run of at least 10 s with at least 70% active bins is a seizure. Marks are made on chan39 in sub-KP and on chan5 in sub-Dory, which belongs to neither 12-contact electrode. Thresholds of 3 and 6, and a shortest seizure of 5 s, are variants.'''
marks2='''The rule finds 14 seizures in NHP 1, the paper's number, and 40 in NHP 2, where the paper has 59 (39 to 43 under the variants). With a shortest duration of 5 s NHP 1 has 15. NHP 2 has one recording day in the files. The start and end marks sit where the trace changes. This is a new count and not the authors' marks, so the claim `seizure-counts`, which its criterion rests on those marks, stays blocked.

Of the 40 in NHP 2, one runs from the first sample of its file and has no pre-ictal period, which leaves 39. In NHP 1 all 14 are used.

Marking uses the HPC contact in NHP 1, so a rise of HPC power at onset is partly built into the marks there. That is also true of marks made by eye. It does not apply to SN power or coherence in the same way, nor to NHP 2, whose marks come from a separate contact.'''
readings='''The claims file leaves these open and names the readings, all of which are run: normalization (z-score over the recording, or over the seizure's extract), tapers (3 and 5, or 2 and 3), windows (nine inside the period, or centred in it), the HPC signal of NHP 2 (12-contact electrode or chronic lead), Dunnett's test on within-seizure ranks or on values, and a further factor of 3.

Where they disagree, the **main reading** decides, as an assumption. It was fixed before the tests were run: 
- z-score over the recording, because the Methods (2.5.1) normalize the signal of each contact as a first step, before any seizure is cut out;
- the Chronux defaults, because the Methods name Chronux and no other setting;
- nine windows, which match the nine columns per period of Figure 3A (claims file, M4);
- the 12-contact electrode, which was placed in both animals on each recording day (Methods 2.4);
- Dunnett's test on ranks, because it follows Friedman's rank test, with its own adjustment.

The chronic lead cannot be made bipolar, since its contacts are not identified. chan5 alone stands for it. Dunnett p values come from numerical integration. In the tables, + and - give the direction of the change from pre-ictal, by mean rank or by mean.'''
def q(i,s): return f"## {i}\n\n> {s}"
c_on=q("fig2e-hpc-power-onset","At seizure onset, hippocampal power rises above the pre-ictal level in the 1-7 Hz, 8-12 Hz and 13-25 Hz bands in both animals.")
r_on='''**Result: reproduced**, resting on the marks, the electrode assignment and the test on ranks. All six comparisons are higher at onset with p from 4.3e-11 to 0.0061. This holds in all 32 readings that use ranks. On values, 18 of 32 readings give it and 14 give a partial result, because the change at 1-7 Hz in NHP 2 is not significant (p = 0.98 in the main settings). In that one comparison the mean falls (0.0209 to 0.0189) while 29 of 39 seizures rise. If the mean had to rise too, the main reading would be partially reproduced. On the chronic lead contact the mean rises from 0.047 to 0.131.'''
c_off=q("fig2e-hpc-power-offset","In the offset period, hippocampal power is still above the pre-ictal level at 13-25 Hz in both animals and at 8-12 Hz in NHP 1, while 1-7 Hz power has returned to the pre-ictal level.")
r_off='''**Result: partially reproduced.** The three increases hold: 13-25 Hz in NHP 1 (p = 0.015) and NHP 2 (p = 0.0018), and 8-12 Hz in NHP 1 (p = 0.00074). The return to the pre-ictal level at 1-7 Hz does not hold in NHP 2, where power is still higher (p = 0.0013), and it is close to the threshold in NHP 1 (p = 0.051). Of the 32 readings on ranks, 26 give this and 6 reproduce the claim, all with the chronic lead contact and 3/5 tapers. On values, 10 of 32 readings do not reproduce it. NHP 2 is also higher at 8-12 Hz (p = 1e-05), as in S1 Table.'''
c_son=q("fig2e-sn-power-onset","At seizure onset, power in the substantia nigra rises in the 8-12 Hz and 13-25 Hz bands in both animals, with no change at 1-7 Hz.")
r_son='''**Result: partially reproduced**, under all 64 readings and all variants. The increases hold in both bands in NHP 1 (p = 0.035 and 0.015) and NHP 2 (p = 2.1e-08 and 1.3e-11). The absence of change at 1-7 Hz does not: NHP 2 is higher at onset (p = 0.0034) and offset (p = 0.0081), and both animals are lower after the seizure (p = 0.0037 and 0.0034). In NHP 1 there is no change at 1-7 Hz at onset or offset (p = 0.81 for both).'''
c_soff=q("fig2e-sn-power-offset","The rise in SN power at 8-12 Hz and 13-25 Hz persists into the offset period in NHP 2 but is no longer significant in NHP 1.")
r_soff='''**Result: reproduced**, but only under the assumed normalization and test. NHP 2 is higher at offset in both bands (p = 0.00094 and 0.0018), and NHP 1 is not significant in either (p = 0.073 and 0.33). All 16 rank readings with a z-score over the recording give this. With a z-score over each seizure's extract none does (12 partial, 4 not reproduced), and with Dunnett's test on values none does (12 partial, 20 not reproduced). NHP 1 has 14 seizures and is higher at 8-12 Hz in 11 of them, so the missing significance is not evidence that the rise has gone.'''
c_coh=q("fig3b-hpc-sn-coherence-onset","With all seizures combined, HPC/SN coherence rises at seizure onset only in the 13-25 Hz band, in both animals; in the other bands it falls or does not change.")
r_coh='''**Result: partially reproduced.** At 13-25 Hz coherence rises in NHP 2 (0.483 to 0.615, p = 1.7e-06) and not significantly in NHP 1 (0.516 to 0.572, p = 0.51), where it is higher in 10 of 14 seizures and the 95% interval of the change is -0.018 to 0.13. No other band rises significantly in either animal. All four means are within tolerance of S2 Table. All 32 readings on ranks give this; on values, 28 of 32 do. The electrode assignment does not matter for coherence. With the contacts that do not follow their electrode kept in the outermost rings, neither animal rises and the result is not reproduced. The paper's rise at offset and after the seizure in NHP 1 is not seen (p = 0.89 for offset; lower after the seizure, p = 0.051), nor the difference in NHP 2 (p = 0.41 and 0.47). The levels depend on the tapers: with 2/3 tapers the pre-ictal and onset means are 0.58 to 0.68.'''
blocked='''## Blocked claims

`seizure-counts` rests on the authors' marks, which are not in the files. The new count is above.

The other sixteen blocked claims are the counts of onset and offset patterns, or compare seizures by those patterns. The labels are not in the files. A trained experimenter gave them (Methods 2.5.2) and the paper has no numerical rule, so labels made here would be different labels. The seven claims on the somatosensory cortex (SI) also need its ECoG contacts, which no field identifies.'''
summary=f'''## Summary

{CAUTION}

| Claim | Outcome |
|---|---|
| fig2e-hpc-power-onset | reproduced (rests on assumptions) |
| fig2e-hpc-power-offset | partially reproduced (rests on assumptions) |
| fig2e-sn-power-onset | partially reproduced (rests on assumptions) |
| fig2e-sn-power-offset | reproduced (rests on assumptions) |
| fig3b-hpc-sn-coherence-onset | partially reproduced (rests on assumptions) |
| seizure-counts and the 16 claims on onset and offset patterns | blocked: metadata insufficient |

**How the analysis differs from the paper's.** Seizures are marked by a rule and not by hand. NHP 2 has 39 usable seizures and not 59. The electrodes, rings and structures are inferred. Contacts that do not follow their electrode are left out. NHP 1 has one contact per ring. The normalization, tapers and form of the post hoc test are assumptions, and the results under the other readings are shown.

**What was found about the dandiset.**

- No seizure times and no onset or offset pattern labels.
- No electrode locations: the HPC, SN and SI channels are not identified.
- About 40 of the 59 seizures of NHP 2, from one recording day.
- NHP 1 has 9 neural channels, one per ring of each electrode plus one, of the 24 contacts recorded from.
- Several contacts do not record with their electrode, and nothing marks them.
- The dandiset does not name the paper, and the files do not say which animal is NHP 1.
'''
E
cd - >/dev/null; sed -i 's/runtime_minutes: 3/runtime_minutes: 2/' entries/connolly-2024-seizure/entry.yaml
python3 $TMPDIR/w/build.py entries/connolly-2024-seizure/reproduce_connolly_2024.ipynb
cat > entries/connolly-2024-seizure/README.md <<'E'
# Connolly et al. (2024) from dandiset 001069

Tests the findings of [Connolly et al. (2024)](https://doi.org/10.1371/journal.pone.0307906) that can be
tested on [DANDI:001069](https://dandiarchive.org/dandiset/001069/0.240621.2139), raw local field
potentials of two macaques during seizures induced by penicillin in the hippocampus (HPC).

The files hold no seizure times, no onset or offset pattern labels and no electrode locations. The
seizures are marked again here with an explicit rule, and the HPC and substantia nigra (SN) electrodes are
inferred from the channel numbers and signals. Every tested outcome rests on these assumptions.

| Claim | Outcome |
|---|---|
| HPC power rises at onset in all three bands | Reproduced |
| HPC power at offset: 8-25 Hz still raised, 1-7 Hz back to pre-ictal | Partially reproduced |
| SN power rises at onset at 8-25 Hz, not at 1-7 Hz | Partially reproduced |
| SN power at offset: still raised in NHP 2, not in NHP 1 | Reproduced |
| HPC/SN coherence rises at onset only at 13-25 Hz | Partially reproduced |
| Number of seizures per animal | Blocked: metadata insufficient |
| Counts of onset and offset patterns, and all comparisons by pattern (16 claims) | Blocked: metadata insufficient |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Checks made on the data: the sampling rate against the clock times of consecutive files, repeated
recordings, the range and unit of the traces, which contacts follow their electrode, and the size of the
ictal signal on each electrode. The attempt record is
[`attempts/connolly-2024-seizure-01.yaml`](../../attempts/connolly-2024-seizure-01.yaml).

- `reproduce_connolly_2024.ipynb`: the analysis. It takes about two minutes.
- `seizures.py`: loading, the marking rule, the electrode layout, the multi-taper spectra and coherence,
  and the Friedman and Dunnett tests.
E
python tools/entry.py run entries/connolly-2024-seizure 2>&1 | tail -5
python3 - <<'E'
import nbformat
nb=nbformat.read('executed/connolly-2024-seizure/reproduce_connolly_2024.ipynb',4)
for c in nb.cells:
    if 'claim:fig2e-hpc-power-onset' in c.metadata.get('tags',[]): print(c.outputs[0].text[-900:])
E
```

```
Installed kernelspec registry-connolly-2024-seizure in executed/connolly-2024-seizure/.venv/share/jupyter/kernels/registry-connolly-2024-seizure
pass  reproduce_connolly_2024.ipynb  (56 s)
 this entry's own choices (ranks x1):
  marks: threshold 3: reproduced
  marks: threshold 6: reproduced
  marks: shortest 5 s: reproduced
  electrodes exchanged in NHP 1: partially reproduced
  electrodes exchanged in NHP 2: reproduced
  outermost rings, all contacts: reproduced
seizures with HPC higher in onset than pre-ictal, per recording, bands ['1-7', '8-12', '13-25']:
   NHP 1 2019_07_22_005 ['9/9', '9/9', '9/9']
   NHP 1 2019_07_22_006 ['1/1', '1/1', '1/1']
   NHP 1 2019_10_21_003 ['4/4', '4/4', '4/4']
   NHP 2 2021_05_19_001 ['4/7', '4/7', '7/7']
   NHP 2 2021_05_19_002 ['6/9', '9/9', '9/9']
   NHP 2 2021_05_19_003 ['5/7', '7/7', '7/7']
   NHP 2 2021_05_19_004 ['7/9', '8/9', '8/9']
   NHP 2 2021_05_19_005 ['5/5', '5/5', '5/5']
   NHP 2 2021_05_19_006 ['2/2', '2/2', '2/2']

[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import nbformat
nb=nbformat.read('executed/connolly-2024-seizure/reproduce_connolly_2024.ipynb',4)
for c in nb.cells:
    if 'claim:fig2e-hpc-power-onset' in c.metadata.get('tags',[]):
        t=''.join(o.get('text','') for o in c.outputs); print(t[-800:])
E
sed -i 's/Contacts 42 and 52 in July 2019 and 33 or 51 in October 2019 do not follow their electrode/Contacts 42 and 52 in July 2019, 33 and 51 in the first October 2019 file and 51 in the second do not follow their electrode/' $TMPDIR/w/txt.py
cat > attempts/connolly-2024-seizure-01.yaml <<'E'
schema_version: 3
id: connolly-2024-seizure-01
datasets:
- archive: dandi
  id: "001069"
  version: 0.240621.2139
  doi: 10.48324/dandi.001069/0.240621.2139
  relation: primary
paper: doi:10.1371/journal.pone.0307906
date: 2026-12-28
entry: connolly-2024-seizure
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/52260948737
E
cat > $TMPDIR/w/rec.py <<'E'
import yaml
NB="reproduce_connolly_2024.ipynb"
marks="Assumption, seizure marks. The files hold no seizure times. Seizures are marked again with a rule of this entry (RMS at 5-45 Hz above 4 times the recording's median, runs of at least 10 s with at least 70% active 0.25 s bins), where the paper marked them by hand \"based on electrophysiological signal\" (Methods 2.5.1). Thresholds of 3 and 6 and a shortest seizure of 5 s are run as variants."
elec="Assumption, electrodes. The files name no location. Odd and even channels from 33 to 56 are taken as the two 12-contact electrodes with three consecutive contacts per ring (Methods 2.4), and the electrode with the larger ictal signal as the HPC one, because penicillin was injected there. That is odd in NHP 1 (larger in 14 of 14 seizures) and even in NHP 2 (25 of 39)."
cont="Contacts that do not follow their electrode are left out, and the outermost rings with a usable contact are subtracted. The paper does not mention unusable contacts. NHP 1 has one contact per ring in the files, so the average over three segments (Methods 2.5.1) is not made there."
sub="39 seizures of NHP 2 from one recording day, where the paper has 59. All 14 found in NHP 1 are used."
read="Assumption, open methods. The main reading is a z-score over the recording (Methods 2.5.1 normalize each contact as the first step), the Chronux default tapers (Methods 2.5.3 name Chronux and no setting), nine windows inside each period (Figure 3A, as read in the claims file), the 12-contact electrode in NHP 2 (Methods 2.4) and Dunnett's test on within-seizure ranks with its own adjustment (Methods 2.5.3, after Friedman's test). It was fixed before the tests were run, and every reading the criterion names is shown."
q=" Question for the authors, in the findings. How was each contact normalized, which tapers were used, and was Dunnett's test run on ranks or on values?"
nhp="sub-KP is taken as NHP 1 and sub-Dory as NHP 2, because only NHP 2 had a chronic lead and ECoG contacts (Methods 2.2) and only sub-Dory has neural channels outside 33 to 56."
def t(claim,outcome,notes,extra=(),measured=None):
    d=dict(claim=claim,outcome=outcome,notebook=NB,output="claim:"+claim)
    if measured: d["measured"]=measured
    d.update(assumed=True,notes=notes+q,deviations=[marks,elec,read,sub,cont,nhp,*extra]); return d
def b(claim,notes,out=None):
    d=dict(claim=claim,outcome="blocked",blocked_by="metadata_insufficient",notes=notes)
    d.update(notebook=NB,output=out or "blocked-claims"); return d
lab="The test groups seizures by the authors' {} labels, given by a trained experimenter (Methods 2.5.2). No file holds them, and the paper gives no numerical rule to remake them. The seizure times and the electrode locations are also missing."
si=" The claim also needs the ECoG contacts over the somatosensory cortex, and no field says which of chan1, 3, 4, 5, 7 and 9 of sub-Dory they are."
O=[b("seizure-counts","The criterion rests on the authors' own marks, which no file holds. A new count with an explicit rule finds 14 seizures in NHP 1 (paper 14) and 40 in NHP 2 (paper 59). Thresholds of 3 and 6 give 14 and 14, and 40 and 39. A shortest seizure of 5 s gives 15 and 43. The files of NHP 2 cover one recording day (162 min), so about 19 of its seizures seem not to be deposited.","claim:seizure-counts"),
b("fig4c-onset-patterns","The claim counts the authors' onset labels. No file holds them, and the paper gives no numerical rule to remake them (Methods 2.5.2). About 19 of the 59 seizures of NHP 2 also seem not to be deposited."),
b("fig5d-offset-patterns","The claim counts the authors' offset labels. No file holds them, and the paper gives no numerical rule to remake them (Methods 2.5.2). About 19 of the 59 seizures of NHP 2 also seem not to be deposited."),
t("fig2e-hpc-power-onset","reproduced","All six animal and band pairs are higher at onset (Dunnett on ranks, NHP 1 p = 0.0037, 0.006 and 0.00023, NHP 2 p = 0.0061, 6e-08 and 4.3e-11 for 1-7, 8-12 and 13-25 Hz). All 32 readings on ranks reproduce the claim. On values 18 of 32 do and 14 are partial, because 1-7 Hz in NHP 2 is not significant (p = 0.98). In that pair 29 of 39 seizures rise but the mean falls (0.0209 to 0.0189), so the main reading would be partial if the mean had to rise too. On the chronic lead contact the mean rises from 0.047 to 0.131. Exchanging the electrodes of NHP 1 gives a partial result, and those of NHP 2 the same result.",["In NHP 1 the seizures are marked on an HPC contact, so a rise of HPC power is partly built into the marks. In NHP 2 they are marked on chan5, outside the two 12-contact electrodes."]),
t("fig2e-hpc-power-offset","partially_reproduced","The three increases hold (13-25 Hz p = 0.015 in NHP 1 and 0.0018 in NHP 2, 8-12 Hz p = 0.00074 in NHP 1). At 1-7 Hz NHP 2 is still higher than pre-ictal (p = 0.0013) and NHP 1 is not (p = 0.051). On ranks 26 of 32 readings are partial and 6 reproduce the claim, all with the chronic lead contact and 3/5 tapers. On values 22 are partial and 10 not reproduced. NHP 2 is also higher at 8-12 Hz (p = 1e-05), as in S1 Table."),
t("fig2e-sn-power-onset","partially_reproduced","SN power rises at 8-12 and 13-25 Hz in NHP 1 (p = 0.035 and 0.015) and NHP 2 (p = 2.1e-08 and 1.3e-11). At 1-7 Hz NHP 2 is higher at onset (p = 0.0034) and offset (p = 0.0081), and both animals are lower after the seizure (p = 0.0037 and 0.0034), where the claim has no change. All 64 readings and all variants give a partial result."),
t("fig2e-sn-power-offset","reproduced","NHP 2 is higher at offset at 8-12 and 13-25 Hz (p = 0.00094 and 0.0018), and NHP 1 is not significant (p = 0.073 and 0.33). The outcome depends on the assumed reading. All 16 readings on ranks with a z-score over the recording reproduce the claim. With a z-score over each seizure's extract 12 are partial and 4 not reproduced, and on values 12 are partial and 20 not reproduced. NHP 1 is higher at 8-12 Hz in 11 of 14 seizures, so the missing significance does not show that the rise has gone. Exchanging the electrodes of NHP 1 gives a partial result."),
t("fig3b-hpc-sn-coherence-onset","partially_reproduced","At 13-25 Hz coherence rises in NHP 2 (0.483 to 0.615, p = 1.7e-06) and not significantly in NHP 1 (0.516 to 0.572, p = 0.51, higher in 10 of 14 seizures, 95% interval of the change -0.018 to 0.13). No increase is significant at 1-7 or 8-12 Hz. All four means are within tolerance. All 32 readings on ranks are partial, and on values 28 are partial, 2 reproduce the claim and 2 do not. Which electrode is in which structure does not matter here. With every stored contact kept in the outermost rings neither animal rises. The paper's rises in NHP 1 at offset and after the seizure are not seen (p = 0.89, and lower with p = 0.051), nor the differences in NHP 2 (p = 0.41 and 0.47). With 2/3 tapers the means are 0.58 to 0.68.",measured=[0.516,0.572,0.483,0.615])]
for c in ("fig4d-sn-power-laf-has","fig4e-coherence-laf-specific","fig4e-preictal-coherence-has-higher"): O.append(b(c,lab.format("onset pattern")))
for c in ("fig5e-sn-power-postictal","fig5f-coherence-postictal-increase","fig5f-bs-lower-offset-coherence","fig5f-postictal-coherence-no-difference"): O.append(b(c,lab.format("offset pattern")))
for c in ("fig6b-si-power-laf-onset","fig6b-si-power-laf-above-has","fig6c-hpc-si-coherence-onset"): O.append(b(c,lab.format("onset pattern")+si))
for c in ("fig6d-si-power-postictal","fig6d-si-power-arr-lower","fig6e-hpc-si-coherence-arr-postictal","fig6e-hpc-si-coherence-rhy-higher"): O.append(b(c,lab.format("offset pattern")+si))
def f(kind,sev,out,s): return dict(kind=kind,about="data",severity=sev,notebook=NB,output=out,statement=s)
F=[f("metadata_insufficient","major","finding-no-seizure-annotations","No file holds the seizure start and end times or the onset and offset pattern labels (LAF, HAS, ARR, RHY, BS) that the paper's analysis rests on. Each file has one ElectricalSeries and no intervals, events or processed data. Seventeen of the paper's 22 claims cannot be tested for lack of them."),
f("metadata_insufficient","major","finding-electrodes-unlabelled","The location of every electrode is \"unknown\", all channels are in one electrode group, and there is no description of the channels. The files do not say which channels are in the hippocampus, the substantia nigra or over the somatosensory cortex, which belong to the chronic lead, or which ring and segment a contact is."),
f("data_missing","major","finding-seizure-count","The files of sub-Dory (taken as NHP 2) cover one recording day, 2021-05-19, and a new count with an explicit rule finds 40 seizures (39 to 43 under variants), where the paper reports 59. About 19 seizures seem not to be deposited. For sub-KP (taken as NHP 1) the same rule finds the paper's 14."),
f("data_missing","minor","finding-electrodes-unlabelled","The files of sub-KP hold 9 neural channels where the paper describes two 12-contact electrodes. The channel numbers fit one contact per ring of each electrode plus one, so the average over the three segments of a ring (Methods 2.5.1) cannot be repeated for this animal."),
f("metadata_insufficient","minor","finding-open-contacts","Some channels do not record with the other contacts of their electrode, and nothing marks them as unusable. In sub-KP they are chan42 and chan52 in the 2019-07-22 files, chan33 and chan51 in 2019-10-21-002 and chan51 in 2019-10-21-003. In sub-Dory they are 8 or 9 of the 24 channels from chan33 to chan56, among them chan33, 34, 36, 37, 45, 46, 47 and 55 in every file."),
f("identifier_missing","minor","finding-paper-not-linked","The dandiset's metadata lists no related resource, so it does not name the paper. The files have empty session descriptions, and nothing says which subject is NHP 1 and which NHP 2."),
dict(kind="methods_unavailable",about="paper",statement="The paper does not say how each contact was normalized, which tapers the Chronux analysis used, or whether Dunnett's test was run on ranks or on values, and it links no code. The outcome for SN power at offset changes with the normalization and the test, and the level of coherence with the tapers. Question for the authors. Was each contact normalized over the whole recording or over each seizure, which time-bandwidth product and number of tapers were used, and how was Dunnett's test applied after Friedman's?"),
dict(kind="methods_unavailable",about="paper",statement="The paper marks seizures by hand and gives no rule for the start and the end, and it does not say whether unusable contacts were left out or which rings were subtracted then. Question for the authors. Can the seizure times, the pattern labels and the channel map be shared, and which contacts were used in each session?"),
dict(kind="paper_inconsistency",about="paper",statement="The post hoc test after Friedman's is Dunnett's in the Methods (2.5.3) and in the captions of S1 and S2 Tables, and Tukey's in the legends of Figures 2 and 3.")]
yaml.SafeDumper.ignore_aliases=lambda *a:True
open("attempts/connolly-2024-seizure-01.yaml","a").write(yaml.safe_dump(dict(outcomes=O,findings=F),sort_keys=False,width=100,allow_unicode=True))
E
python3 $TMPDIR/w/rec.py
python3 $TMPDIR/w/build.py entries/connolly-2024-seizure/reproduce_connolly_2024.ipynb
python tools/entry.py all entries/connolly-2024-seizure 2>&1 | tail -8; python tools/entry.py handover entries/connolly-2024-seizure 2>&1 | tail -4
grep -nE "—|\brather\b" -r entries/connolly-2024-seizure/{README.md,seizures.py,entry.yaml,*.ipynb} attempts/connolly-2024-seizure-01.yaml; git status --short; ls executed/connolly-2024-seizure/handover; date -u
```

```
['6/9', '9/9', '9/9']
   NHP 2 2021_05_19_003 ['5/7', '7/7', '7/7']
   NHP 2 2021_05_19_004 ['7/9', '8/9', '8/9']
   NHP 2 2021_05_19_005 ['5/5', '5/5', '5/5']
   NHP 2 2021_05_19_006 ['2/2', '2/2', '2/2']

NHP 2, 1-7 Hz: the direction above is that of the mean rank. Mean and median power, and seizures that rise:
  12-contact electrode, whole-recording z-score: mean 0.0209 -> 0.0189, median 0.0081 -> 0.0132, higher in 29 of 39
  12-contact electrode, z-score of the extract: mean 0.0116 -> 0.0162, median 0.0065 -> 0.0120, higher in 30 of 39
  chronic lead contact, whole-recording z-score: mean 0.0474 -> 0.1314, median 0.0382 -> 0.1336, higher in 38 of 39
if the mean must rise as well as the rank: main partially reproduced | 16 settings, ranks: {'partially reproduced': 4, 'reproduced': 28}

Installed kernelspec registry-connolly-2024-seizure in executed/connolly-2024-seizure/.venv/share/jupyter/kernels/registry-connolly-2024-seizure
0 error(s)
pass  reproduce_connolly_2024.ipynb  (57 s)
wrote executed/connolly-2024-seizure/handover
 M tools/build_site.py
 M tools/site_assets/app.css
 M tools/site_assets/list.js
?? .bash_profile
[... 16 more lines not kept]
```

**Agent**

The attempt on connolly-2024-seizure is finished: 5 of the 22 claims were tested and 17 are blocked. `entry.py all` gives 0 errors, and the handover for the verifier is built. I committed nothing.

## 1. Outcomes

All five tested outcomes rest on assumptions (`assumed: true`).

| Claim | Outcome |
|---|---|
| `fig2e-hpc-power-onset` | reproduced |
| `fig2e-hpc-power-offset` | partially reproduced: 1-7 Hz stays raised in NHP 2 |
| `fig2e-sn-power-onset` | partially reproduced: 1-7 Hz changes too |
| `fig2e-sn-power-offset` | reproduced, but fragile |
| `fig3b-hpc-sn-coherence-onset` | partially reproduced: significant in NHP 2 only, all four means within tolerance |
| `seizure-counts` | blocked, `metadata_insufficient` |
| `fig4c-onset-patterns`, `fig5d-offset-patterns` | blocked, `metadata_insufficient` |
| `fig4d` (1 claim), `fig4e` (2), `fig5e` (1), `fig5f` (3) | blocked, `metadata_insufficient` |
| `fig6b` (2), `fig6c` (1), `fig6d` (2), `fig6e` (2) | blocked, `metadata_insufficient` |

The two reproduced outcomes are the ones to check hardest:
- **SN power at offset:** it holds only with a whole-recording z-score and Dunnett's test on ranks. No reading with the other normalization, or with the test on values, reproduces it.
- **HPC power at onset:** in NHP 2 at 1-7 Hz, 29 of 39 seizures rise but the mean falls slightly. If the mean had to rise too, the outcome would be partial.

## 2. Dataset, assumptions and questions

**Problems found in the data** (version 0.240621.2139, the only published one):
- **No annotations (major):** there are no seizure times and no onset or offset pattern labels.
- **No electrode locations (major):** every location is "unknown".
- **Missing seizures (major):** a new count finds 14 seizures in NHP 1, as in the paper, but 40 of 59 in NHP 2, whose files cover one day.
- **Minor:**
  - NHP 1 has only 9 neural channels.
  - Unusable contacts are not flagged.
  - The dandiset does not name the paper.

**Assumptions:**
- Seizures are marked again with an explicit rule.
- Electrodes and rings are inferred from channel numbers.
- The hippocampal electrode is taken as the one with the larger seizure signal. That holds in 14 of 14 seizures in NHP 1 but only 25 of 39 in NHP 2; swapping the electrodes in NHP 2 changes no outcome.
- The main reading of the open methods was fixed before any test was run, and all the other readings are shown.

**Questions for the paper's authors:**
- How was each contact normalized?
- Which tapers were used?
- Was Dunnett's test run on ranks or on values?
- Can they share the seizure times, pattern labels and channel map?

I asked a reader no questions. The paper also names two different post hoc tests, Dunnett's and Tukey's, which I recorded as a finding.

## 3. Where the protocol was unclear

1. **Rebuilding missing annotations:** step 1.6 covers missing method details, not missing marks or channel labels. I rebuilt both as assumptions for the five all-seizure claims, and blocked the claims that rest on the authors' own labels.
2. **Two reasons to block:** `seizure-counts` lacks both the marks and some recordings. I used `metadata_insufficient` and put the rest in the notes.
3. **Readings multiply:** the open details gave 64 combinations, and the protocol does not say how to choose a main one. I fixed one in advance and tallied the rest.
4. **Direction of a rank test:** neither the protocol nor the criterion says whether "above" means by mean or by rank. I used rank and disclosed the one case where they differ.
5. **Absence claims with several readings:** the protocol says to use the paper's test alone, but that test is itself open here. I applied the main reading.
6. **Findings that rest on an inference:** there is no guidance on rating these. I worded the missing seizures as "seem not to be deposited" and rated the finding major.

## 4. Runtime and failures

The notebook runs in about 1 minute. The work took about 25 minutes of the 5 hours, and no claim was blocked for time. An early exploratory script overwrote some of its own results because of a naming error; I fixed and re-ran it, and it did not affect the entry. No entry run failed.

The changes under `tools/` were there before I started, and I left them alone.

## End of run

47 turns, 17 minutes, $4.30 at API prices, result: success.
