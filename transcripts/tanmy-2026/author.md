# tanmy-2026 · author · run 48952833749

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls; ls entries claims attempts paper docs docs/archives tools
```

```
<persisted-output>
Output too large (72.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e26b4694-09cd-46bc-80ce-c31ef0366743/tool-results/bnzctpoj2.txt

Preview (first 2KB):
Sat Dec 12 08:38:17 UTC 2026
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e26b4694-09cd-46bc-80ce-c31ef0366743/tool-results/bnzctpoj2.txt"
}
```

```
1	Sat Dec 12 08:38:17 UTC 2026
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
[... 1048 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025 docs docs/archives tools; cat claims/tanmy-2026.yaml; cat papers/datasets/tanmy-2026.yaml; ls questions | grep tanmy; ls entries | grep tanmy; ls attempts | grep tanmy
```

```
<persisted-output>
Output too large (41.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e26b4694-09cd-46bc-80ce-c31ef0366743/tool-results/byzyph96c.txt

Preview (first 2KB):
docs:
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
protocol.md
[... 92 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/tanmy-2026.yaml"
}
```

```
1	# Claims for Tanmy, Wang & Lu (2026), "Development of Calcium Signaling in Postsynaptic Neurons
2	# of the Medial Nucleus of the Trapezoid Body in the Mouse", J Assoc Res Otolaryngol,
3	# doi:10.1007/s10162-026-01066-8, on DANDI 002058.
4	#
5	# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub
6	# Actions"), 2026-12-08, protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
7	#
8	# Text read. The version of record, open access JATS from Europe PMC (PMC13679670), in
9	# paper/10.1007-s10162-026-01066-8.txt: structured abstract, Introduction, Materials and
10	# Methods, Results, figure legends of Figures 1 to 7, Tables 1 to 3, Discussion, Data and Code
11	# Availability. The paper has no supplement. No PDF was supplied, so no figure was read; values
12	# shown only in a figure (Fig. 5B AP probabilities, Fig. 6B-C GABA/glycine amplitudes and areas,
13	# the pairwise stars of every bar plot) are not available, and the claims rest on the numbers
14	# the text and Tables 1 to 3 print.
15	#
16	# Code read. None. Code Availability says "Not applicable"; analyses were done in Micromanager,
17	# ImageJ (Time Series Analyzer V2.0 plugin) and GraphPad Prism 10. No method detail below is
18	# settled by code.
19	#
20	# Data the paper used. Acute coronal brainstem slices (200 to 250 um) from GlyT2-Cre x
[... 709 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; cat papers/datasets/tanmy-2026.yaml; ls papers/author-notes | grep tanmy; ls questions | grep -i tanmy; wc -c paper/*; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in;
```

Result: not kept, because it reads the paper's text.

**Agent**

Now the dataset listing.

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/002058/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/002058/versions/" | python -m json.tool | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/002058/versions/0.261204.1934/" > meta.json; python -c "
import json;m=json.load(open('meta.json'));print(m.get('description'));print(m.get('relatedResource'));print(m.get('assetsSummary'));print(m.get('citation'))"
curl -s "https://api.dandiarchive.org/api/dandisets/002058/versions/0.261204.1934/assets/?page_size=1000" > assets.json; python -c "
import json;a=json.load(open('assets.json'));print(a['count'])
for x in a['results']: print(x['path'], round(x['size']/1e9,2))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python -c "import h5py, remfile, pynwb, numpy; print(pynwb.__version__)"; which uv python; python --version; date -u
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import h5py, remfile, pynwb, numpy; print(pynwb.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'h5py'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
Python 3.13.18
Sat Dec 12 08:38:35 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q venv && . venv/bin/activate && uv pip install -q h5py remfile pynwb numpy scipy pandas matplotlib dandi jupyter nbconvert ipykernel 2>&1 | tail -2; python -c "import pynwb;print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent**

Let me write a quick inspector for a few representative files.

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > insp.py <<'EOF'
import json, sys, h5py, remfile, requests
a=json.load(open('assets.json'))['results']
byp={x['path']:x for x in a}
def url(p):
    aid=byp[p]['asset_id']
    r=requests.get(f"https://api.dandiarchive.org/api/assets/{aid}/")
    return [u for u in r.json()['contentUrl'] if 's3' in u][0], r.json()
def walk(f):
    def v(n,o):
        if isinstance(o,h5py.Dataset):
            s=''
            if o.size<20: 
                try: s=o[()]
                except: pass
            print(' D',n,o.shape,o.dtype,o.chunks,o.compression,s, dict(o.attrs) if len(o.attrs)<6 else list(o.attrs))
        else:
            print(' G',n,{k:o.attrs[k] for k in o.attrs if k not in ('namespace','object_id')})
    f.visititems(v)
for p in sys.argv[1:]:
    u,meta=url(p); print('=====',p); print({k:meta.get(k) for k in ['wasAttributedTo','wasGeneratedBy']})
    f=h5py.File(remfile.File(u),'r'); walk(f)
EOF
python insp.py "sub-22-008-3/sub-22-008-3_ses-2--Sub-22-008-3--22-008-3--1sep--DHPG.nwb" 2>&1 | head -120
```

```
<persisted-output>
Output too large (201.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e26b4694-09cd-46bc-80ce-c31ef0366743/tool-results/byclh4cmz.txt

Preview (first 2KB):
===== sub-22-008-3/sub-22-008-3_ses-2--Sub-22-008-3--22-008-3--1sep--DHPG.nwb
{'wasAttributedTo': [{'age': {'value': 'P7DT57600S', 'unitText': 'ISO-8601 duration', 'schemaKey': 'PropertyValue', 'valueReference': {'value': 'dandi:BirthReference', 'schemaKey': 'PropertyValue'}}, 'sex': {'name': 'Unknown', 'schemaKey': 'SexType'}, 'species': {'name': 'Mus musculus - House mouse', 'schemaKey': 'SpeciesType', 'identifier': 'http://purl.obolibrary.org/obo/NCBITaxon_10090'}, 'genotype': 'GlyT2Cre-GCaMP6f', 'schemaKey': 'Participant', 'identifier': '22-008-3'}], 'wasGeneratedBy': [{'name': '2._Sub-22-008-3__22-008_3._1sep._DHPG', 'schemaKey': 'Session', 'startDate': '2022-09-01T15:00:00-05:00', 'identifier': '2._Sub-22-008-3__22-008_3._1sep._DHPG', 'description': 'Recordings from 2. Sub-22-008-3/22-008_3. 1sep. DHPG'}, {'id': 'urn:uuid:119d9aab-450e-4fdb-b2ab-3d3aec643a40', 'name': 'Metadata generation', 'endDate': '2026-11-30T11:52:51.147170-05:00', 'schemaKey': 'Activity', 'startDate': '2026-11-30T11:52:51.146650-05:00', 'description': 'Metadata generated by DANDI cli', 'wasAssociatedWith': [{'url': 'https://github.com/dandi/dandi-cli', 'name': 'DANDI Command Line Interface', 'version': '0.83.0', 'schemaKey': 'Software', 'identifier': 'RRID:SCR_019009'}]}]}
 G acquisition {}
 G analysis {}
 D file_create_date (1,) object None None [b'2026-11-30T11:18:24.576329-05:00'] {}
 G general {}
 D general/notes () object None None b'File/sweep/movie time axes are local; cross-file synchronization is unspecified. ' {}
 D general/session_id () object None None b'2._Sub-22-008-3__22-008_3._1sep._DHPG' {}
 G general/subject {'neurodata_type': 'Subject'}
 D general/subject/age () object None None b'P7D' {'reference': 'birth'}
 D general/subject/date_of_bir
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e26b4694-09cd-46bc-80ce-c31ef0366743/tool-results/byclh4cmz.txt; grep -v "^ D .*/data (" $F | cut -c1-300 | awk '{print}' | head -80; grep -c "" $F
```

```
===== sub-22-008-3/sub-22-008-3_ses-2--Sub-22-008-3--22-008-3--1sep--DHPG.nwb
{'wasAttributedTo': [{'age': {'value': 'P7DT57600S', 'unitText': 'ISO-8601 duration', 'schemaKey': 'PropertyValue', 'valueReference': {'value': 'dandi:BirthReference', 'schemaKey': 'PropertyValue'}}, 'sex': {'name': 'Unknown', 'schemaKey': 'SexType'}, 'species': {'name': 'Mus musculus - House mouse'
 G acquisition {}
 G analysis {}
 D file_create_date (1,) object None None [b'2026-11-30T11:18:24.576329-05:00'] {}
 G general {}
 D general/notes () object None None b'File/sweep/movie time axes are local; cross-file synchronization is unspecified. ' {}
 D general/session_id () object None None b'2._Sub-22-008-3__22-008_3._1sep._DHPG' {}
 G general/subject {'neurodata_type': 'Subject'}
 D general/subject/age () object None None b'P7D' {'reference': 'birth'}
 D general/subject/date_of_birth () object None None b'2022-08-25T00:00:00-04:00' {}
 D general/subject/genotype () object None None b'GlyT2Cre-GCaMP6f' {}
 D general/subject/sex () object None None b'U' {}
 D general/subject/species () object None None b'Mus musculus' {}
 D general/subject/subject_id () object None None b'22-008-3' {}
 D identifier () object None None b'a4dd7cda-e036-4a42-ab34-d74cb8c6941d' {}
 G processing {}
 G scratch {}
 D scratch/conversion_metadata () object None None b'{"folder": "2. Sub-22-008-3/22-008_3. 1sep. DHPG", "subject_id": "22-008-3", "species": "Mus musculus", "sex": "U", "age": "P7D", "date_of_birth": "2022-08-25T00:00:00-04:00", "genotype": "GlyT2Cre-GCaMP6f", "session_id": "2._Sub-22-008-3__22-008_
 D scratch/excel_tables_0 () object None None b'{"Sheet1": {"columns": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "index": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 4
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > ex.py <<'EOF'
import json, sys, h5py, remfile, requests
a=json.load(open('assets.json'))['results']
byp={x['path']:x for x in a}
def url(p):
    aid=byp[p]['asset_id']
    return f"https://api.dandiarchive.org/api/assets/{aid}/download/"
p=sys.argv[1]
r=requests.head(url(p),allow_redirects=True); u=r.url
f=h5py.File(remfile.File(u),'r')
s=f['scratch']
for k in s:
    if k.startswith('supporting') or k.startswith('excel'): 
        print(k, dict(s[k].attrs).get('notes'))
print(s['source_files'][()].decode()[:3000])
print(s['session_metadata'][()].decode()[:2000])
import pandas as pd
for k in s:
    if k.startswith('excel'):
        d=json.loads(s[k][()])
        for sh,t in d.items():
            df=pd.DataFrame(t['data'],index=t['index'],columns=t['columns'])
            print('---',k,sh,df.shape); print(df.head(12).to_string()[:3000])
EOF
python ex.py "sub-22-008-3/sub-22-008-3_ses-2--Sub-22-008-3--22-008-3--1sep--DHPG.nwb"
```

```
excel_tables_0 01sep22-03.xlsx: generic sheet tables
supporting_file_0 Original 01sep22-03.xlsx; MD5: d23b909d2e1d5b2b7a38bcf1eb55d50c
supporting_file_1 Original 22-008_3-P7- DHPG.prism; MD5: f9e0d5ec4d4af148fbfcb6a93b7dd98a
[{"original_name": "01sep22-03.xlsx", "original_path": "[removed: a home directory path]/Documents/2. Sub-22-008-3/22-008_3. 1sep. DHPG/01sep22-03.xlsx", "format_category": "Excel workbook", "source_md5": "d23b909d2e1d5b2b7a38bcf1eb55d50c", "action": "excel_tables_and_original_embedded", "nwb_objects": "/scratch/supporting_file_0; /scratch/excel_tables_0"}, {"original_name": "22-008_3-P7- DHPG.prism", "original_path": "[removed: a home directory path]/Documents/2. Sub-22-008-3/22-008_3. 1sep. DHPG/22-008_3-P7- DHPG.prism", "format_category": "Prism project", "source_md5": "f9e0d5ec4d4af148fbfcb6a93b7dd98a", "action": "original_file_embedded", "nwb_objects": "/scratch/supporting_file_1"}]
{"n_traces": 0, "n_samples": 0, "channels": "", "sampling_rates_hz": "", "n_movies": 0, "total_stored_frames": 0, "n_excel_sheets": 3, "timing_sources": "", "subject_id": "22-008-3", "species": "Mus musculus", "sex": "U", "age": "P7D", "date_of_birth": "2022-08-25", "session_start_time": "2022-09-01T15:00:00-05:00"}
--- excel_tables_0 Sheet1 (401, 16)
     0           1           2           3           4           5     6     7     8     9     10    11    12    13    14          15
0   NaN        b: 1        b: 2        b: 3        b: 4        b: 5  None  None  None  None  None  None  None  None  None  100.819148
1   0.0  100.220513  100.424077  102.809913  100.819148  100.760485  None  None  None  None  None  None  None  None  None  100.473642
2   NaN  100.548718  100.294509  101.812174  100.473642  100.540661  None  None  None  None  None  None  None  None  None  100.547338
3   NaN  100.958974  100.470881  101.474783  100.547338  100.760011  None  None  None  None  None  None  None  None  None  100.193201
4   NaN  100.179487  100.234806     101.032  100.193201  100.374515  None  None  None  None  None 
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > survey.py <<'EOF'
import json, sys, h5py, remfile, requests, time
from concurrent.futures import ThreadPoolExecutor
a=json.load(open('assets.json'))['results']
def one(x):
    for attempt in range(3):
        try:
            u=f"https://api.dandiarchive.org/api/assets/{x['asset_id']}/download/"
            u=requests.head(u,allow_redirects=True).url
            f=h5py.File(remfile.File(u),'r')
            out={'path':x['path'],'size':x['size'],'url':u}
            objs=[]
            def v(n,o):
                if n.startswith('specifications'): return
                if isinstance(o,h5py.Dataset):
                    objs.append((n,o.shape,str(o.dtype)))
                else:
                    objs.append((n,o.attrs.get('neurodata_type',b'') if isinstance(o.attrs.get('neurodata_type',''),str) else str(o.attrs.get('neurodata_type'))))
            f.visititems(v)
            out['objs']=[list(map(str,o)) for o in objs]
            s=f['scratch'] if 'scratch' in f else {}
            for k in ['source_files','session_metadata','conversion_metadata']:
                if k in s: out[k]=s[k][()].decode()
            notes={}
            for k in s:
                notes[k]=str(s[k].attrs.get('notes',''))
            out['scratch_notes']=notes
            out['age']=f['general/subject/age'][()].decode() if 'general/subject/age' in f else None
            out['session_description']=f['session_description'][()].decode()
            return out
        except Exception as e:
            err=repr(e); time.sleep(2)
    return {'path':x['path'],'error':err}
with ThreadPoolExecutor(16) as ex:
    res=list(ex.map(one,a))
json.dump(res,open('survey.json','w'))
print(sum('error' in r for r in res))
EOF
time python survey.py
```

```
0

real	10m38.750s
user	0m27.620s
sys	0m2.936s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python -c "
import json,collections
r=json.load(open('survey.json'))
cats=collections.Counter()
for x in r:
    sf=json.loads(x.get('source_files','[]'))
    kinds=collections.Counter(s['format_category'] for s in sf)
    acq=[o[0] for o in x['objs'] if o[0].startswith('acquisition/') and o[0].count('/')==1]
    proc=[o[0] for o in x['objs'] if o[0].startswith('processing/') and o[0].count('/')<=2]
    print(x['path'].split('/')[1][:70], x['age'], round(x['size']/1e9,2), dict(kinds), len(acq), acq[:3], proc[:4])
" | head -260; date -u
```

```
<persisted-output>
Output too large (49.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e26b4694-09cd-46bc-80ce-c31ef0366743/tool-results/blge2z6qw.txt

Preview (first 2KB):
sub-24-006_ses-25-014_ophys.nwb P8D 0.16 {'Excel workbook': 1, 'Prism project': 1, 'TIFF movie': 1} 1 ['acquisition/movie_2_series_0_channel_0_plane_0'] []
sub-25-014-1_ses-100--Sub-25-014-1--25-014--4mar_ophys.nwb P21D 4.85 {'TIFF movie': 3, 'Prism project': 1, 'Excel workbook': 1} 3 ['acquisition/movie_0_series_0_channel_0_plane_0', 'acquisition/movie_1_series_0_channel_0_plane_0', 'acquisition/movie_4_series_0_channel_0_plane_0'] []
sub-22-008-3_ses-2--Sub-22-008-3--22-008-3--1sep--DHPG.nwb P7D 0.0 {'Excel workbook': 1, 'Prism project': 1} 0 [] []
sub-22-008-1_ses-1--Sub-22-008-1--22-008-1--1sep--DHPG.nwb P14D 0.0 {'Excel workbook': 1, 'Prism project': 1} 0 [] []
sub-22-012-1_ses-3--Sub-22-012--1--22-012-1--12oct--DHPG.nwb P7D 0.0 {'Excel workbook': 1, 'Prism project': 1} 0 [] []
sub-22-013-1_ses-4--Sub-22-013--1--22-013-NMDA--19oct.nwb P14D 0.0 {'Prism project': 1, 'Excel workbook': 1} 0 [] []
sub-22-012-2_ses-3--Sub-22-012--2--22-012-1--12oct--GABA.nwb P7D 0.0 {'Excel workbook': 1, 'Prism project': 1} 0 [] []
sub-22-017-2_ses-7--Sub-22-017--22-017-2--18-may--AMPA.nwb P14D 0.0 {'Excel workbook': 1, 'Prism project': 1} 0 [] []
sub-22-017-1_ses-7--Sub-22-017--1--22-017-1--18-nov--AMPA.nwb P14D 0.0 {'Prism project': 1, 'Excel workbook': 1} 0 [] []
sub-22-013-2_ses-4--Sub-22-013--2--22-013-1--19oct--DHPG.nwb P14D 0.0 {'Prism project': 1, 'Excel workbook': 1} 0 [] []
sub-22-014-2_ses-5--Sub-22-014--22-014-2--3nov-NMDA.nwb P7D 0.0 {'Prism project': 1, 'Excel workbook': 1} 0 [] []
sub-22-014-1_ses-5--Sub-22-014--22-014-1--3nov-NMDA.nwb P7D 0.0 {'Prism project': 1, 'Excel workbook': 1} 0 [] []
sub-22-018-2_ses-9--Sub-22-018--2--22-018-2--21nov--AMPA.nwb P21D 0.0 {'Prism project': 1, 'Excel workbook': 1} 0 [] []
sub-22-018-1_ses-9--Sub-22-01
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python -c "
import json,collections,re
r=json.load(open('survey.json'))
cnt=collections.Counter()
for x in r:
    sf=json.loads(x.get('source_files','[]'))
    kinds=tuple(sorted(collections.Counter(s['format_category'] for s in sf).items()))
    cnt[kinds]+=1
for k,v in cnt.most_common(): print(v,k)
allcats=collections.Counter(s['format_category'] for x in r for s in json.loads(x.get('source_files','[]')))
print(allcats)
exts=collections.Counter(s['original_name'].rsplit('.',1)[-1].lower() for x in r for s in json.loads(x.get('source_files','[]')))
print(exts)
"; date -u
```

```
180 (('Excel workbook', 1), ('Prism project', 1), ('TIFF movie', 1))
37 (('Excel workbook', 1), ('Prism project', 1), ('TIFF movie', 3))
12 (('Excel workbook', 1), ('Prism project', 1))
10 (('Excel workbook', 1), ('Prism project', 1), ('TIFF movie', 2))
2 (('AxoGraph/axgd', 19),)
2 (('AxoGraph/axgd', 30),)
1 (('Excel workbook', 1), ('TIFF movie', 1))
1 (('Prism project', 2), ('TIFF movie', 3))
1 (('AxoGraph/axgd', 16), ('AxoGraph/axgx', 2))
1 (('AxoGraph/axgd', 36), ('AxoGraph/axgx', 6))
1 (('AxoGraph/axgd', 45), ('AxoGraph/axgx', 8))
1 (('AxoGraph/axgd', 27), ('AxoGraph/axgx', 1))
1 (('AxoGraph/axgd', 48), ('AxoGraph/axgx', 5))
1 (('AxoGraph/axgd', 50), ('AxoGraph/axgx', 7))
Counter({'AxoGraph/axgd': 320, 'TIFF movie': 315, 'Prism project': 241, 'Excel workbook': 240, 'AxoGraph/axgx': 29})
Counter({'axgd': 320, 'tif': 315, 'prism': 241, 'xlsx': 240, 'axgx': 29})
Sat Dec 12 08:49:58 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > pull.py <<'EOF'
import json, h5py, remfile, os, pickle
from concurrent.futures import ThreadPoolExecutor
r=json.load(open('survey.json'))
os.makedirs('cache',exist_ok=True)
def one(x):
    if 'excel_tables_0' not in x['scratch_notes'] and not any(k.startswith('excel') for k in x['scratch_notes']): return None
    for t in range(3):
        try:
            f=h5py.File(remfile.File(x['url']),'r'); s=f['scratch']; out={'path':x['path']}
            for k in s:
                if k.startswith('excel'): out[k]=s[k][()].decode()
                if k.startswith('supporting'):
                    out[k]=(str(s[k].attrs.get('notes')), s[k][()].tobytes())
            pickle.dump(out,open('cache/'+x['path'].split('/')[1]+'.pkl','wb')); return 1
        except Exception as e: err=e
    print('ERR',x['path'],err)
with ThreadPoolExecutor(16) as ex: print(sum(1 for v in ex.map(one,r) if v))
EOF
time python pull.py; du -sh cache
```

```
240

real	2m9.582s
user	0m7.695s
sys	0m1.105s
127M	cache
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python -c "
import pickle,zipfile,io,glob
f=sorted(glob.glob('cache/*DHPG*'))[0]; d=pickle.load(open(f,'rb'))
for k,v in d.items():
    if k.startswith('supporting'):
        print(k,v[0]); b=v[1]
        if b[:2]==b'PK':
            z=zipfile.ZipFile(io.BytesIO(b)); 
            for n in z.namelist(): print('  ',n, z.getinfo(n).file_size)
"
```

```
supporting_file_0 Original 01sep22-01.xlsx; MD5: a4e0630c1a98bd857a417a549b14efaa
   [Content_Types].xml 2468
   _rels/.rels 588
   xl/_rels/workbook.xml.rels 1113
   xl/workbook.xml 2199
   xl/theme/theme1.xml 7127
   xl/styles.xml 1618
   xl/sharedStrings.xml 510
   xl/drawings/drawing1.xml 3255
   xl/charts/chart1.xml 373840
   xl/charts/chart2.xml 15898
   xl/charts/style1.xml 9863
   xl/charts/colors1.xml 878
   xl/worksheets/sheet3.xml 962
   xl/charts/style2.xml 9863
   xl/charts/colors2.xml 878
   xl/charts/chart3.xml 15987
   xl/charts/_rels/chart3.xml.rels 399
   xl/charts/_rels/chart2.xml.rels 399
   xl/worksheets/sheet2.xml 962
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python -c "
import pickle,zipfile,io,glob,json
f=sorted(glob.glob('cache/*DHPG*'))[0]; d=pickle.load(open(f,'rb'))
b=d['supporting_file_1'][1]; z=zipfile.ZipFile(io.BytesIO(b))
for n in z.namelist():
    if n.endswith(('.json','.csv')) and not n.startswith('media'):
        print('##',n); print(z.read(n).decode('utf-8','replace')[:1500])
"
```

```
## info/B91D00E5-A0AD-4296-9037-7EB2AA60365C/sheet.json
{
	"@class": "InfoSheet",
	"$id": "sheets/info_sheet/info_sheet.schema.json",
	"uid": "B91D00E5-A0AD-4296-9037-7EB2AA60365C",
	"fenID": 2,
	"title": "Project info 1",
	"experimentDate": "2024-01-02",
	"notesText": "",
	"uiState": {
		"columnNamesWidth": 0.5,
		"columnValuesWidth": 0.5,
		"constantPanelProportion": 0.4000000059604645
	},
	"selectedCellsRange": {
		"endCell": {
			"row": 0,
			"column": 0
		},
		"startCell": {
[... 1344 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > ov.py <<'EOF'
import pickle,zipfile,io,glob,json,re
import pandas as pd
surv={x['path'].split('/')[1]:x for x in json.load(open('survey.json'))}
rows=[]
for f in sorted(glob.glob('cache/*.pkl')):
    d=pickle.load(open(f,'rb')); name=f[6:-4]; s=surv[name]
    ex=[]
    for k,v in d.items():
        if k.startswith('excel'):
            for sh,t in json.loads(v).items():
                if len(t['data']): ex.append(f"{sh}:{len(t['data'])}x{len(t['columns'])}:{[c for c in t['data'][0] if c is not None][:6]}")
    pr=[]
    for k,v in d.items():
        if k.startswith('supporting') and '.prism' in v[0]:
            z=zipfile.ZipFile(io.BytesIO(v[1]))
            titles=[json.loads(z.read(n))['title'] for n in z.namelist() if n.startswith('data/sheets/') and n.endswith('sheet.json')]
            pr.append(titles)
    acq=[o for o in s['objs'] if o[0].startswith('acquisition/') and o[0].endswith('/data')]
    print(name[:75], s['age'], [ (a[0].split('/')[1][:12],a[1]) for a in acq], '|', ex, '|', pr)
EOF
python ov.py > ov.txt; wc -l ov.txt; head -60 ov.txt | cut -c1-600
```

```
240 ov.txt
sub-22-008-1_ses-1--Sub-22-008-1--22-008-1--1sep--DHPG.nwb P14D [] | ["Sheet1:401x22:['b: 1', 'b: 2', 'b: 3', 'b: 4', 'b: 5', 'b: 6']"] | [['DHPG-normalized 1', 'DHPG-area', 'AUC of DHPG-area', 'AUC of DHPG-normalized 1']]
sub-22-008-3_ses-2--Sub-22-008-3--22-008-3--1sep--DHPG.nwb P7D [] | ["Sheet1:401x16:['b: 1', 'b: 2', 'b: 3', 'b: 4', 'b: 5', 100.8191475236]"] | [['DHPG-area', 'AUC of DHPG-area', 'AUC of DHPG-normalized 3', 'DHPG-normalized 3']]
sub-22-012-1_ses-3--Sub-22-012--1--22-012-1--12oct--DHPG.nwb P7D [] | ["Sheet1:263x6:['b: 1', 'b: 2', 'b: 3', 'b: 4', 'b: 5']"] | [['DHPG-normalized 1', 'DHPG-area', 'AUC of DHPG-area', 'AUC of DHPG-normalized 1']]
sub-22-012-2_ses-3--Sub-22-012--2--22-012-1--12oct--GABA.nwb P7D [] | ["Sheet1:273x6:['b: 1', 'b: 2', 'b: 3', 'b: 4', 'b: 5']"] | [['GABA-Gly normalized', 'GABA-gly average', 'AUC of NMDA-area']]
sub-22-013-1_ses-4--Sub-22-013--1--22-013-NMDA--19oct.nwb P14D [] | ["Sheet1:401x21:['b: 1', 'b: 2', 'b: 3', 'b: 4', 'b: 5', 'b: 6']"] | [['NMDA-original', 'AUC of NMDA-area', 'AUC of NMDA-original']]
sub-22-013-2_ses-4--Sub-22-013--2--22-013-1--19oct--DHPG.nwb P14D [] | ["Sheet1:401x21:['b: 1', 'b: 2', 'b: 3', 'b: 4', 'b: 5', 'b: 6']"] | [['DHPG-original', 'AUC of NMDA-area', 'AUC of DHPG-original']]
sub-22-014-1_ses-5--Sub-22-014--22-014-1--3nov-NMDA.nwb P7D [] | ["Sheet1:401x6:['b: 1', 'b: 2', 'b: 3', 'b: 4', 'b: 5']"] | [['NMDA-1-NORMALIZED', 'AUC of NMDA-area', 'AUC of NMDA-1-NORMALIZED']]
sub-22-014-2_ses-5--Sub-22-014--22-014-2--3nov-NMDA.nwb P7D [] | ["Sheet1:401x19:['b: 1', 'b: 2', 'b: 3', 'b: 4', 'b: 5', 'b: 6']"] | [['AUC of NMDA-area', 'NMDA- 2 NORMALIZED', 'AUC of NMDA- 2 NORMALIZED']]
sub-22-017-1_ses-7--Sub-22-017--1--22-017-1--18-nov--AMPA.nwb P14D [] | ['Sheet1:500x10:[2, 0.1, 100.2075471698, 101.4172771673, 100.4792134231, 100.2575894199]'] | [['AMPA-Normalized', 'AMPA Normalized-area', 'AUC of NMDA-area', 'AUC of AMPA Normalized-area', 'DNQX-Normalized', 'AUC of DNQX-Normalized', 'AMPA-DNQ
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > prism.py <<'EOF'
import zipfile, io, json, csv
import numpy as np
def parse_prism(b):
    z=zipfile.ZipFile(io.BytesIO(b)); names=set(z.namelist())
    sheets={}
    for n in names:
        if n.startswith('data/sheets/') and n.endswith('sheet.json'):
            s=json.loads(z.read(n)); t=s.get('table',{})
            if t.get('format')!='xy': continue
            p=f"data/tables/{t['uid']}/data.csv"
            if p not in names: continue
            rows=list(csv.reader(io.StringIO(z.read(p).decode('utf-8','replace'))))
            ncol=max(len(r) for r in rows) if rows else 0
            arr=np.full((len(rows),ncol),np.nan)
            for i,r in enumerate(rows):
                for j,v in enumerate(r):
                    try: arr[i,j]=float(v)
                    except: pass
            titles=[]
            for ds in t.get('dataSets',[]):
                q=f"data/sets/{ds}.json"
                tt=json.loads(z.read(q)).get('title','') if q in names else ''
                titles.append(tt['string'] if isinstance(tt,dict) else tt)
            sheets[s['uid']]={'title':s.get('title'),'arr':arr,'ytitles':titles}
    aucs=[]
    for n in names:
        if n.startswith('analyses/') and n.endswith('/sheet.json'):
            s=json.loads(z.read(n))
            if s.get('analysisClass')!='AREA_UNDER_CURVE': continue
            base=n.rsplit('/',1)[0]
            try:
                res=json.loads(z.read(base+'/results.json'))['content']['samples']
                par=json.loads(z.read(base+'/parameters.json'))['content']['calc']['baseline']
            except Exception: continue
            for k,v in res.items():
                if v['value'].get('status')!='VALID': continue
                sm=v['value']['summary']; pk=v['value'].get('peaks',{})
                aucs.append({'title':s['title'],'input':[x['title'] for x in s.get('inputSheets',[])],
                  'col':v['id']['col']['title'] if 'col' in v['id'] else '', 'baseline':sm['baseline'],'baseline_par':par,
                  'totalArea':sm['totalArea'],'totalPeakArea':sm['totalPeakArea'],
                  'peakY':max([p['peakY'] for p in pk.values()],default=np.nan)})
    return sheets,aucs
EOF
cat > ov2.py <<'EOF'
import pickle,glob,json
from prism import parse_prism
import numpy as np
for f in sorted(glob.glob('cache/*.pkl')):
    d=pickle.load(open(f,'rb')); name=f[6:-4]
    for k,v in d.items():
        if k.startswith('supporting') and '.prism' in v[0]:
            sh,au=parse_prism(v[1])
            print('==',name[:80])
            for s in sh.values(): 
                a=s['arr']; print('   S',s['title'],a.shape,s['ytitles'][:4],np.round(a[:2,:3],3).tolist())
            for x in au: print('   A',x['title'],x['input'],x['col'],round(x['baseline'],2),x['baseline_par']['useSpecificValue'],round(x['totalArea'],3),round(x['totalPeakArea'],3),x['peakY'])
EOF
python ov2.py > ov2.txt; wc -l ov2.txt; head -150 ov2.txt | cut -c1-250
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/ov2.py", line 8, in <module>
    sh,au=parse_prism(v[1])
          ~~~~~~~~~~~^^^^^^
  File "/tmp/claude-1001/prism.py", line 39, in parse_prism
    'col':v['id']['col']['title'] if 'col' in v['id'] else '', 'baseline':sm['baseline'],'baseline_par':par,
          ~~~~~~~~~~~~~~^^^^^^^^^
KeyError: 'title'
35 ov2.txt
== sub-22-008-1_ses-1--Sub-22-008-1--22-008-1--1sep--DHPG.nwb
   S DHPG-normalized 1 (206, 2) ['F (AU)'] [[0.05, 100.0], [0.1, 99.949]]
   S DHPG-area (205, 3) ['F (AU)', ''] [[0.05, 12089.81, nan], [0.1, 12086.12, nan]]
   A AUC of DHPG-normalized 1 ['DHPG-normalized 1'] F (AU) 99.0 True 9.4 8.032 102.2008
   A AUC of DHPG-area ['DHPG-area'] F (AU) 11676.17 False 4072.173 3747.817 12662.07
== sub-22-008-3_ses-2--Sub-22-008-3--22-008-3--1sep--DHPG.nwb
   S DHPG-area (205, 3) ['F (AU)', ''] [[0.05, 12089.81, nan], [0.1, 12086.12, nan]]
   S DHPG-normalized 3 (206, 2) ['F (AU)'] [[0.05, 100.819], [0.1, 100.474]]
   A AUC of DHPG-area ['DHPG-area'] F (AU) 11676.17 False 4072.173 3747.817 12662.07
   A AUC of DHPG-normalized 3 ['DHPG-normalized 3'] F (AU) 100.0 True 32.412 21.513 106.4958
== sub-22-012-1_ses-3--Sub-22-012--1--22-012-1--12oct--DHPG.nwb
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && sed -i "s/'col':v\['id'\]\['col'\]\['title'\] if 'col' in v\['id'\] else ''/'col':v['id'].get('col',{}).get('title','')/" prism.py && python ov2.py > ov2.txt; wc -l ov2.txt; grep -c "^==" ov2.txt
```

```
1656 ov2.txt
239
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && sed -n 36,400p ov2.txt | cut -c1-200
```

```
== sub-22-017-1_ses-7--Sub-22-017--1--22-017-1--18-nov--AMPA.nwb
   S AMPA-Normalized (341, 2) ['F (AU)'] [[0.05, 100.377], [0.1, 100.322]]
   S DNQX-Normalized (500, 2) [''] [[nan, nan], [nan, nan]]
   S AMPA-DNQX-Normalized (500, 9) ['F (AU)', '', '', ''] [[0.1, 100.208, 101.417], [0.15, 101.019, 101.027]]
   S AMPA Normalized-area (207, 2) ['F (AU)'] [[nan, nan], [nan, nan]]
   A AUC of DNQX-Normalized ['DNQX-Normalized']  97.21 False 6.393 2.346 99.52432
   A AUC of AMPA Normalized-area ['AMPA Normalized-area'] F (AU) 99.44 True 44.366 41.917 117.848
   A AUC of NMDA-area ['NMDA-area'] F (AU) 42317.63 False 31541.015 10658.523 55587.338
== sub-22-017-2_ses-7--Sub-22-017--22-017-2--18-may--AMPA.nwb
   S DNQX-Normalized (341, 2) ['F (AU)'] [[nan, nan], [nan, nan]]
   S AMPA-Normalized (207, 2) ['F (AU)'] [[0.05, 100.208], [0.1, 101.019]]
   S AMPA Normalized-area (207, 2) ['F (AU)'] [[0.05, 100.208], [0.1, 101.019]]
   S AMPA-DNQX-Normalized (500, 9) ['F (AU)', '', '', ''] [[0.1, 100.208, 101.417], [0.15, 101.019, 101.027]]
   S AMPA-Average normalized (207, 14) ['F (AU)', 'F (AU)', 'F (AU)', 'F (AU)'] [[0.05, 100.208, 101.417], [0.1, 101.019, 101.027]]
   A AUC of AMPA Normalized-area ['AMPA Normalized-area'] F (AU) 98.9 False 34.07 30.93 117.3019
   A AUC of DNQX-Normalized ['DNQX-Normalized'] F (AU) 97.4 True 25.286 15.126 107.7736
   A AUC of NMDA-area ['NMDA-area'] F (AU) 42317.63 False 31541.015 10658.523 55587.338
== sub-22-018-1_ses-9--Sub-22-018--1--22-018-1--21nov--AMPA.nwb
   S AMPA-Normalized (207, 2) ['F (AU)'] [[0.05, 101.434], [0.1, 100.999]]
   S DNQX-Normalized (500, 2) ['F (AU)'] [[nan, nan], [nan, nan]]
[... 346 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && date -u && grep "^   S" ov2.txt | sed 's/ (.*//' | sort | uniq -c | sort -rn | head -70
```

```
Sat Dec 12 08:53:07 UTC 2026
     56    S AMPA-original
     51    S NMDA-Normalized
     49    S NMDA-original
     49    S AMPA-Normalized
     48    S AMPA Normalized-area
     43    S Response Normalized 50 Hz
     43    S Response Normalized 100 Hz
     43    S NMDA-area
     38    S Response Normalized 10 Hz.
     35    S AMPA-Average
     30    S NMDA-Average
     24    S DHPG-original
     24    S AMPA-Normalized response only
     22    S DHPG-Normalized
     21    S DHPG-area
     19    S NMDA-Normalized response only
     16    S Response Normalized 1 Hz
     12    S AMPA-area
     11    S Normalized 100 Hz
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python -c "
import pickle,glob
from prism import parse_prism
import numpy as np
for f in ['cache/sub-24-001-3_ses-14--Sub-24-001--24-001-7--3jan_ophys.nwb.pkl', sorted(glob.glob('cache/sub-25-018-2*'))[0]]:
    d=pickle.load(open(f,'rb'))
    for k,v in d.items():
        if k.startswith('supporting') and '.prism' in v[0]:
            sh,au=parse_prism(v[1])
            for s in sh.values():
                a=s['arr']; ok=~np.isnan(a).all(1); print(s['title'],a.shape, ok.sum(), np.round(a[ok][:3],3).tolist(), np.nanmax(a[:,1:],0) if a.shape[1]>1 else '')
            for x in au: print(x)
"
```

```
Response Normalized 50 Hz (300, 2) 58 [[2.783, 100.04], [2.8, 100.104], [2.817, 100.098]] [109.1503638]
Response Normalized 100 Hz (300, 2) 76 [[3.75, 102.799], [3.767, 102.307], [3.783, 102.696]] [112.8299441]
Response Normalized 10 Hz. (312, 2) 34 [[1.9, 98.949], [1.917, 99.172], [1.933, 99.074]] [100.8666763]
12mar25_3 Normalized 50 Hz (300, 2) 215 [[0.017, 100.0], [0.033, 99.88], [0.05, 99.877]] [100.]
Response Normalized 50 Hz (300, 2) 27 [[2.017, 94.618], [2.033, 95.241], [2.05, 95.945]] [97.03595]
Response Normalized 100 Hz (300, 2) 28 [[2.0, 86.571], [2.017, 86.868], [2.033, 91.338]] [96.73023]
12mar25_5- Normalized 100 Hz (300, 2) 240 [[0.017, 100.0], [0.033, 99.779], [0.05, 99.426]] [100.]
Response Normalized 1 Hz (312, 2) 7 [[2.167, 91.145], [2.183, 92.557], [2.2, 92.346]] [92.55686]
12mar25_2  Normalized 10 Hz (312, 2) 215 [[0.017, 100.0], [0.033, 98.942], [0.05, 98.341]] [100.]
12mar25_1  Normalized 1 Hz (312, 2) 240 [[0.017, 100.0], [0.033, 99.823], [0.05, 99.223]] [100.]
Response Normalized 10 Hz. (312, 2) 14 [[2.033, 90.694], [2.05, 91.06], [2.067, 91.378]] [92.47523]
{'title': 'AUC of Response Normalized 10 Hz.', 'input': ['Response Normalized 10 Hz.'], 'col': 'Normalised Fluo (%)', 'baseline': 90.69, 'baseline_par': {'useSpecificValue': True, 'value': 90.69, 'firstRowsMeanCount': 1, 'lastRowsMeanCount': 0}, 'totalArea': 0.17921656277913692, 'totalPeakArea': 0.17866044659706867, 'peakY': 92.47523}
{'title': 'AUC of Response Normalized 50 Hz', 'input': ['Response Normalized 50 Hz'], 'col': 'Normalised Fluo (%)', 'baseline': 94.62, 'baseline_par': {'useSpecificValue': True, 'value': 94.62, 'firstRowsMeanCount': 1, 'lastRowsMeanCount': 0}, 'totalArea': 0.43457908777557325, 'totalPeakArea': 0.21928583924278552, 'peakY': 97.03595}
{'title': 'AUC of 12mar25_3 Normalized 50 Hz', 'input': ['12mar25_3 Normalized 50 Hz'], 'col': 'Normalised Fluo (%)', 'baseline': 85.66, 'baseline_par': {'useSpecificValue': True, 'value': 85.66, 'firstRowsMeanCount': 1, 'lastR
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper && grep -n -i -E "baseline|normaliz|100%|area|frame|interval|onset|perfus|applied|minute|min\b|stimulat|exposure|ROI|Prism|Kolmogorov|Dunn|slice|animal" 10.1007-s10162-026-01066-8.txt | cut -c1-400 | head -120
```

```
15:Using Ca 2 ⁺ imaging in brain slices from mice genetically expressing the Ca 2 ⁺ indicator GCaMP in glycinergic cells, we studied Ca 2 ⁺ signaling in MNTB neurons from mice of either sex at three developmental milestone stages, in response to both bath-applied agonists of various neurotransmitter receptors and synaptic activation of glutamatergic afferents.
19:Prior to hearing onset at postnatal 7 days (P7), robust Ca 2 ⁺ responses were evoked in MNTB neurons upon activation of glutamate receptors (NMDARs, AMPARs, and group I (Gp-I) mGluRs by 200 μM NMDA, 100 μM AMPA, and 200 μM 3,5-DHPG, respectively), whereas after hearing onset (P14 and P21), responses induced by NMDA and 3,5-DHPG declined markedly while AMPA-induced responses remained relatively 
31:Ca 2+ signaling in neurons receiving glutamatergic inputs is mediated primarily by Ca 2+ -permeable receptor channels such as NMDA receptors (NMDARs) and AMPA receptors (AMPARs), voltage-gated Ca 2+ channels (VGCCs), and release of Ca 2+ from internal stores [ 20 ]. Age-dependent changes in NMDAR expression at the calyx of Held–MNTB synapse have been reported, with receptor levels downregulated
35:## Animals and Ethical Approval
37:Glycine Transporter 2-Cre (GlyT2-Cre, #030730-UCD) mice were originally purchased from the mutant mouse resource and research centers (MMRRC) supported by NIH and were crossed with the reporter line ROSA26-tdTomato/GCaMP6f mice, which were purchased from the Jackson Laboratory (#031968). Genotype was confirmed with standard PCR protocol provided by the Jackson Laboratory, and genotyping was per
39:## Brain Slice Preparation
41:Coronal brainstem slices (200—250 μm in thickness) were prepared from 0–3 weeks old mice of both sexes, as described in our previous publications [ 31 32 ]. Specifically, mice at ages of postnatal (P) 7 and 8 days were defined as the P7 group. The P14 group included mice at ages of P14 and P15, and the P21 group included P21 and P22 mice. Additionally, mice at age
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '45p;55p;59p;63p;65,72p;335p;347p;425p;429p;453p;459p;553p;583p;593p' 10.1007-s10162-026-01066-8.txt
```

```
Coronal brainstem slices were collected from the GlyT2-Cre-tdT/GCaMP6f mice and placed in the microscope recording chamber and secured with a harp made of platinum and nylon strings. The MNTB was identified with a 10 × air objective and imaged with the water-immersion objective at 40 × magnification. Adapting the calcium imaging protocol from a previous study [ 34 ], the neurons were illuminated using a light-emitting diode light source (pE300 ultra LED; CoolLED, UK) filtered for blue light excitation (467–498 nm, beam splitter DM 506 nm, emission BA 515–556 nm) at the lowest intensity setting that provided reasonable signal strength. The presence of green GCaMP expression was confirmed in the MNTB neurons. Epifluorescence was collected using an Andor Zyla 4.1 sCMOS camera (Oxford Instruments, UK) with high sensitivity and low noise. LED and camera were controlled and synchronized with the Micromanager 2.0 software [ 35 ]. For mouse litters that were genotyped, the pups determined as Cre positive by Transnetyx (Cordova, TN) were used. For mouse litters that were not genotyped, the mice with detection of red fluorescence in MNTB neurons under the light excitation (530–550 nm, beam splitter DM 570 nm, emission BA 590 nm) were used because the tdT/GCaMP6f line expresses tdTomato in glycinergic cells besides the green GCaMP signal. The room lights were minimized, and the microscope cage was covered with a black cloth throughout the recording session to prevent the fluorescent signal from bleaching over time. The camera exposure time was set at 100 ms with binning (grouping of camera pixels before camera readout) 1 × 1. After a 15-min stabilization period in the recording chamber, a focal plane was chosen that includes a cluster of multiple fluorescent MNTB cell bodies, which were marked as the region of interest (ROI). Then the multi-dimension acquisitions were performed to record the Ca 2 ⁺ signals. For the experiments of bath application of drugs, 200 images were acqu
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && grep -n -i -E "dandi|data availab|code availab" paper/*.txt | cut -c1-300; python -c "
import json
r=json.load(open('survey.json'))
for x in r:
    if 'AxoGraph' in x.get('source_files',''):
        print(x['path'], x['age'], x['size']); 
        acq=[o for o in x['objs'] if not o[0].startswith('specifications')]
        print(len(acq)); print([o for o in acq][:25]); print(x['session_metadata'][:600]); 
        sf=json.loads(x['source_files']); print([s['original_name'] for s in sf][:60])
        break
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 615,622p paper/*.txt; cd $TMPDIR && . venv/bin/activate && python -c "
import json,collections
r=json.load(open('survey.json'))
for x in r:
    if 'AxoGraph' in x.get('source_files',''):
        ts=[o for o in x['objs'] if o[0].endswith('/data') and o[0].startswith('acquisition')]
        names=[o[0] for o in x['objs'] if o[0].startswith('acquisition') and o[0].count('/')==1]
        files=sorted(set(n.split('/')[1].split('_segment')[0] for n in names))
        print(x['path'], x['age'], len(names), len(files), json.loads(x['session_metadata'])['sampling_rates_hz'])
        print('   ', [o for o in x['objs'] if 'stimulus' in o[0] or 'icephys' in o[0] or 'intracellular' in o[0]][:5])
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import json,h5py,remfile,numpy as np
r=json.load(open('survey.json'))
x=[x for x in r if 'sub-24-0829' in x['path']][0]
f=h5py.File(remfile.File(x['url']),'r')
print(f['scratch'].keys() if 'scratch' in f else None)
for k in list(f['scratch'].keys())[:10]:
    d=f['scratch'][k]; v=d[()]
    print(k, dict(d.attrs).get('notes'), (v.decode()[:1500] if isinstance(v,bytes) else v.shape))
a=f['acquisition']; ks=list(a.keys()); print(len(ks), ks[:5])
for k in ks[:4]:
    g=a[k]; print(k, {kk:g.attrs[kk] for kk in g.attrs}, {kk:(g[kk].attrs.get('unit'),g[kk].attrs.get('conversion'),g[kk].attrs.get('rate')) for kk in g}, g['data'].shape, g['starting_time'][()], dict(g['starting_time'].attrs))
EOF
```

```
<KeysViewHDF5 ['conversion_metadata', 'metadata_review', 'session_metadata', 'source_files', 'source_notes']>
conversion_metadata Normalized input metadata used for export {"folder": "05-29Aug24 P7", "subject_id": "24-0829", "species": "Mus musculus", "sex": "M", "age": "P7D", "date_of_birth": "2024-08-22T00:00:00-04:00", "genotype": "", "session_id": "05-29Aug24_P7", "session_start_time": "2024-08-29T13:42:00-05:00", "session_description": "Recordings from 05-29Aug24 P7", "experiment_description": "", "experimenter": "", "institution": "", "lab": "", "protocol": "", "keywords": "", "notes": "", "axograph_time_unit": "s", "sampling_rate_hz": ""}
metadata_review Workbook rows marked reviewed by the user AxoGraph
session_metadata Session summary for CSV {"n_traces": 667, "n_samples": 157840102, "channels": "I; V", "sampling_rates_hz": "20000.0; 50000.00000000001", "n_movies": 0, "total_stored_frames": 0, "n_excel_sheets": 0, "timing_sources": "", "subject_id": "24-0829", "species": "Mus musculus", "sex": "M", "age": "P7D", "date_of_birth": "2024-08-22", "session_start_time": "2024-08-29T13:42:00-05:00"}
source_files Source paths, categories, actions and MD5 [{"original_name": "29Aug24-01 001.axgd", "original_path": "[removed: a home directory path]/Documents/05-29Aug24 P7/29Aug24-01 001.axgd", "format_category": "AxoGraph/axgd", "source_md5": "6dcbab0fd84d1e29f4c5fbc5b49bd66b", "action": "calibrated_traces_embedded", "nwb_objects": "/acquisition/file_0_segment_0_channel_0; /acquisition/file_0_segment_0_channel_1; /acquisition/file_0_segment_1_channel_0; /acquisition/file_0_segment_1_channel_1; /acquisition/file_0_segment_2_channel_0; /acquisition/file_0_segment_2_channel_1; /acquisition/file_0_segment_3_channel_0; /acquisition/file_0_segment_3_channel_1; /acquisition/file_0_segment_4_channel_0; /acquisition/file_0_segment_4_channel_1; /acquisition/file_0_segment_5_channel_0; /acquisition/file_0_segment_5_channel_1; /acquisition/file_0_segment_6_channel_0; /acquisition/file_0_segment_6_chan
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import json,h5py,remfile
r=json.load(open('survey.json'))
x=[x for x in r if 'sub-24-0829' in x['path']][0]
f=h5py.File(remfile.File(x['url']),'r')
n=json.loads(f['scratch/source_notes'][()])
for k,v in n.items():
    if 'chart' in k: print('##',k); print(v[:700])
sf=json.loads(f['scratch/source_files'][()])
for s in sf:
    if 'chart' in s['original_name']: print(s['original_name'], s['nwb_objects'][:300])
EOF
```

```
## 29Aug24-01 chart 001.axgd
Created : Thu Aug 29 2024  13:44:23
001: Stop at 5 s
002: Start at 38 s
003: Stop at 94 s
004: Start at 100 s
005: Stop at 305 s
## 29Aug24-01 chart 002.axgd
Created : Thu Aug 29 2024  13:53:16
001: Stop at 16 s
## 29Aug24-01 chart 003.axgd
Created : Thu Aug 29 2024  13:53:51
001: Stop at 263 s
## 29Aug24-02 chart 001.axgd
Created : Thu Aug 29 2024  14:26:08
001: Stop at 250 s
## 29Aug24-02 chart 002.axgd
Created : Thu Aug 29 2024  14:30:45
001: Stop at 18 s
## 29Aug24-03 chart 002.axgd
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > proto.py <<'EOF'
import pickle,glob,json,re,hashlib
import numpy as np, pandas as pd
from prism import parse_prism
surv={x['path'].split('/')[1]:x for x in json.load(open('survey.json'))}
rows=[]
for f in sorted(glob.glob('cache/*.pkl')):
    d=pickle.load(open(f,'rb')); name=f[6:-4]; s=surv[name]
    up=name.upper()
    ag=[a for a in ['NMDA','AMPA','DHPG','GABA'] if a in up]
    sheets={};aucs=[]
    for k,v in d.items():
        if k.startswith('supporting') and '.prism' in v[0]:
            sh,au=parse_prism(v[1]); sheets.update({x['title']:x for x in sh.values()}); aucs+=au
    titles=list(sheets)
    stim=any(re.search(r'\d+ ?Hz',t) for t in titles)
    rows.append(dict(name=name,age=s['age'],ag='/'.join(ag),stim=stim,ntitles=len(titles),titles=titles))
df=pd.DataFrame(rows)
print(pd.crosstab(df.ag,df.stim))
print(df[(df.ag=='')&(~df.stim)][['name','age','titles']].to_string())
print(df[(df.ag!='')&(df.stim)][['name','age','titles']].to_string())
df.to_pickle('cls.pkl')
EOF
python proto.py
```

```
stim  False  True 
ag                
          1     51
AMPA     61      0
DHPG     44      0
GABA     23      0
NMDA     60      0
                               name  age                                                       titles
26  sub-24-006_ses-25-014_ophys.nwb  P8D  [GABA/Gly-response, GABA/Gly-original, GABA/Gly-normalized]
Empty DataFrame
Columns: [name, age, titles]
Index: []
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python -c "
import pandas as pd, collections
df=pd.read_pickle('cls.pkl')
for ag in ['NMDA','AMPA','DHPG','GABA']:
    sub=df[df.ag==ag]; print(ag, collections.Counter(sub.age))
    c=collections.Counter(t for ts in sub.titles for t in ts); print('  ',c.most_common())
st=df[df.stim]; print('stim',collections.Counter(st.age))
"
```

```
NMDA Counter({'P14D': 20, 'P7D': 17, 'P21D': 15, 'P8D': 5, 'P15D': 2, 'P22D': 1})
   [('NMDA-Normalized', 51), ('NMDA-original', 49), ('NMDA-area', 43), ('NMDA-Average', 30), ('NMDA-Normalized response only', 19), ('DHPG-area', 4), ('NMDA-AP5-original', 4), ('NMDA-average', 3), ('NMDA-AP5-normalized', 2), ('NMDA-AUC', 2), ('NMDA-normalized', 2), ('NMDA-AP5-response', 2), ('NMDA-response', 2), ('NMDA-AREA calculation', 2), ('NMDA-1-NORMALIZED', 1), ('NMDA- 2 NORMALIZED', 1), ('Area Calc', 1), ('NMDA 1', 1), ('baseline', 1), ('NMDA-corrected', 1), ('NMDA-AP5 response', 1), ('NMDA-AP5-Normalized', 1), ('NMDA-AP5-NORMALIZED', 1), ('NMDA-NORMALIZED', 1), ('New NMDA', 1), ('New AP5', 1), ('NMDA-Normalized NEW data', 1), ('NMDA-HL-response', 1)]
AMPA Counter({'P21D': 22, 'P14D': 19, 'P7D': 13, 'P8D': 4, 'P13D': 2, 'P15D': 1})
   [('AMPA-original', 56), ('AMPA-Normalized', 49), ('AMPA Normalized-area', 48), ('AMPA-Average', 35), ('AMPA-Normalized response only', 24), ('AMPA-area', 12), ('AMPA-normalized', 11), ('AMPA-DNQX-Normalized', 4), ('DNQX-Normalized', 4), ('AMPA-Average normalized', 3), ('AMPA-average', 2), ('AMPA-normalized new', 1)]
DHPG Counter({'P7D': 16, 'P14D': 12, 'P21D': 11, 'P13D': 2, 'P8D': 2, 'P22D': 1})
   [('DHPG-original', 24), ('DHPG-Normalized', 22), ('DHPG-area', 17), ('DHPG-normalized', 11), ('DHPG Normalized-area', 7), ('DHPG-average', 5), ('DHPG response', 4), ('DHPG-corrected', 3), ('baseline', 3), ('DHPG only', 3), ('DHPG-normalized 1', 2), ('DHPG-normalized area', 2), ('DHPG-Average', 2), ('DHPG-normalized new', 2), ('DHPG-Normalized AUC', 2), ('DHPG average', 2), ('DHPG-normalized 3', 1), ('DHPG-area NORM', 1), ('DHPG-Area', 1), ('DHPG corrected', 1), ('DHPG', 1)]
GABA Counter({'P2D': 7, 'P3D': 6, 'P1D': 5, 'P7D': 2, 'P21D': 1, 'P8D': 1, 'P14D': 1})
   [('GABA/Gly-original', 9), ('GABA/Gly-Normalized', 7), ('GABA-gly average', 5), ('GABA-Gly normalized', 5), ('GABA-Gly-normalized', 4), ('GABA-Gly-response', 4), ('GABA/Gly-Norm', 3), ('GABA-Gly
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . venv/bin/activate && python -c "
import json,glob,os
r=json.load(open('survey.json'))
have=set(os.path.basename(f)[:-4] for f in glob.glob('cache/*.pkl'))
for x in r:
    n=x['path'].split('/')[1]
    if n not in have and 'AxoGraph' not in x.get('source_files',''): print(n, x['scratch_notes'], x['source_files'][:500])
"
```

```
Sat Dec 12 08:54:34 UTC 2026
sub-25-040-1_ses-127--Sub-25-040--25-040-4--8may_ophys.nwb {'conversion_metadata': 'Normalized input metadata used for export', 'metadata_review': 'Workbook rows marked reviewed by the user', 'ome_xml_0': '1. 1 Hz_1_MMStack_Default.ome.tif', 'ome_xml_3': '3. 50 Hz_1_MMStack_Default.ome.tif', 'ome_xml_4': '4. 100 Hz_1_MMStack_Default.ome.tif', 'session_metadata': 'Session summary for CSV', 'source_files': 'Source paths, categories, actions and MD5', 'supporting_file_1': 'Original 25-040-4. All.prism; MD5: b49f038444cec5131e1e21408593b670', 'supporting_file_2': 'Original 25-040-4_All.prism; MD5: 46c3f5f011ac9c7c269a48141f58219c'} [{"original_name": "1. 1 Hz_1_MMStack_Default.ome.tif", "original_path": "[removed: a home directory path]/Documents/127. Sub-25-040/25-040-4. 8may/1. 1 Hz_1_MMStack_Default.ome.tif", "format_category": "TIFF movie", "source_md5": "07506c9633dfaa2fd80080a97c07679a", "action": "movie_pixels_embedded", "nwb_objects": "/acquisition/movie_0_series_0_channel_0_plane_0"}, {"original_name": "25-040-4. All.prism", "original_path": "[removed: a home directory path]/Documents/127. Sub-25-040/25-040-4. 8may/25-040-4. All.prism", "format_category": "
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/tanmy-2026; cd $TMPDIR && . venv/bin/activate && python -c "
import pandas as pd
df=pd.read_pickle('cls.pkl')
st=df[df.stim]
for _,r in st.iterrows(): print(r['name'][:40], r.age, r.titles)
" | head -60
```

```
sub-24-001-1_ses-14--Sub-24-001--24-001- P7D ['Response Normalized 50 Hz', 'Response Normalized 100 Hz', 'Response Normalized 10 Hz.']
sub-24-001-2_ses-14--Sub-24-001---24-001 P7D ['Normalized 50 Hz', 'Normalized 10 Hz', 'Normalized 100 Hz']
sub-24-001-3_ses-14--Sub-24-001--24-001- P7D ['Response Normalized 50 Hz', 'Response Normalized 100 Hz', 'Response Normalized 10 Hz.']
sub-24-002_ses-17--Sub-24-002--24-002-1- P14D ['Response Normalized 50 Hz', 'Response Normalized 100 Hz', 'Response Normalized 10 Hz.']
sub-24-003-3_ses-18--Sub-24-003--3--24-0 P8D ['Response Normalized 50 Hz', 'Response Normalized 100 Hz', 'Response Normalized 10 Hz.']
sub-24-058_ses-77--Sub-24-058--24-058--1 P21D ['Response Normalized 50 Hz', 'Response Normalized 100 Hz', 'Response Normalized 10 Hz.']
sub-24-059-1_ses-78--Sub-24-059--24-059- P14D ['Normalized 50 Hz', 'Normalized 10 Hz', 'Normalized 100 Hz']
sub-24-059-2_ses-78--Sub-24-059--24-059- P14D ['Normalized 50 Hz', 'Normalized 10 Hz', 'Normalized 100 Hz']
sub-24-060-1_ses-80--Sub-24-060--24-060- P14D ['Response Normalized 50 Hz', 'Response Normalized 100 Hz', 'Response Normalized 10 Hz.']
sub-24-060-2_ses-80--Sub-24-060--24-060- P14D ['Response Normalized 50 Hz', 'Response Normalized 100 Hz', 'Response Normalized 10 Hz.']
sub-24-061-2_ses-83--Sub-24-061--24-061- P14D ['Response Normalized 50 Hz', 'Response Normalized 100 Hz', 'Response Normalized 10 Hz.']
sub-24-062-2_ses-84--Sub-24-062--24-062- P14D ['*5dec24_5 Normalized 50 Hz', '5dec24_1  Normalized 1 Hz', '*5dec24_2  Normalized 10 Hz', '5dec24_5 Normalized 50 Hz', '*5dec24_4- Normalized 100 Hz', '5dec24_2-10 Hz (original)', '*5dec24_1  Normalized 1 Hz', '5dec24_1-1 Hz (original)', '5dec24_5-50 Hz (original)', '5dec24_4-100 Hz (original)', '5dec24_4- Normalized 100 Hz', '5dec24_2  Normalized 10 Hz']
sub-24-063_ses-85--Sub-24-063--24-063--5 P15D ['Response Normalized 50 Hz', 'Response Normalized 100 Hz', 'Response Normalized 10 Hz.']
sub-25-001_ses-86--Sub-25-001--25-001--2 P14D ['Res
[... 38 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/tanmy-2026/tanmy.py",
 "content": "\"\"\"Loading and measures for Tanmy, Wang & Lu (2026) on DANDI 002058.\n\nThe dandiset holds, per slice, an NWB file with the raw GCaMP6f movie (no ROIs, no\ntraces) and, under /scratch, the authors' own analysis files: the Excel workbook of the\nTime Series Analyzer output and the GraphPad Prism project (a zip archive) in which the\nROI-averaged trace was normalized and its area under the curve computed. Ten further\nfiles hold whole-cell recordings (AxoGraph) without stimulus labels.\n\nWhere each parameter comes from:\n- VERSION: the only published version of the dandiset (the paper cites none).\n- FRAME_MIN: 0.05 min per frame for bath application, \"200 images were acquired at the\n  interval of 3 s\" (Methods, Calcium Imaging); 1/60 min for stimulation, \"the frame rate\n  was increased to 1 Hz\" (same passage). The Prism sheets' x columns use these steps.\n- Normalization: \"normalized by setting the initial response at 100%\" (Methods, Data\n  Analyses). Baseline reading (a), the first frame, follows that sentence; reading (b),\n  the mean of the first N_PRE frames, is a standard choice (claims file, D1); N_PRE = 10\n  frames (30 s) is a standard choice: the drug arrival time is not recorded in the files.\n- Area: \"from the response onset to the time point where the response returned to the\n  baseline\" (Methods, Data Analyses). Reading (a): the contiguous segment around the\n  peak above baseline; reading (b): the same with a baseline + 2 SD threshold (claims\n  file, D2). Units: percent times minutes is what the authors' Prism AUC analyses\n  compute (x in minutes); the claims file's readings (fraction x s, percent x s,\n  percent x frames) are also returned (D3).\n- Group ages: P7 group P7-P8, P14 group P14-P15, P21 group P21-P22 (Methods, Brain\n  Slice Preparation).\n\"\"\"\nfrom __future__ import annotations\n\nimport csv\nimport io\nimport json\nimport re\nimport time\nimport zipfile\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nimport requests\n\nDANDISET = \"002058\"\nVERSION = \"0.261204.1934\"\nAPI = \"https://api.dandiarchive.org/api\"\nFRAME_MIN_BATH = 0.05\nFRAME_MIN_STIM = 1 / 60\nN_PRE = 10\nAGONISTS = [\"NMDA\", \"AMPA\", \"DHPG\", \"GABA\"]\nAGE_GROUP = {7: \"P7\", 8: \"P7\", 14: \"P14\", 15: \"P14\", 21: \"P21\", 22: \"P21\"}\n\n\n# ---------------------------------------------------------------- archive access\ndef list_assets() -> pd.DataFrame:\n    url = f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000\"\n    out = []\n    while url:\n        r = requests.get(url, timeout=60).json()\n        out += r[\"results\"]\n        url = r.get(\"next\")\n    return pd.DataFrame(out)[[\"asset_id\", \"path\", \"size\"]]\n\n\ndef _s3_url(asset_id: str) -> str:\n    r = requests.head(f\"{API}/assets/{asset_id}/download/\", allow_redirects=True, timeout=60)\n    return r.url\n\n\ndef read_scratch(asset_id: str, path: str) -> dict:\n    \"\"\"Stream one NWB file and return its metadata and the authors' analysis files.\n\n    Reads only /general/subject, /session_description and /scratch (the embedded Excel\n    tables and Prism projects); the movie and the electrophysiology are not read.\"\"\"\n    for attempt in range(4):\n        try:\n            f = h5py.File(remfile.File(_s3_url(asset_id)), \"r\")\n            rec = {\"path\": path, \"asset_id\": asset_id}\n            g = f[\"general/subject\"]\n            rec[\"subject_id\"] = g[\"subject_id\"][()].decode()\n            rec[\"age\"] = g[\"age\"][()].decode() if \"age\" in g else None\n            rec[\"dob\"] = g[\"date_of_birth\"][()].decode() if \"date_of_birth\" in g else None\n            rec[\"session_start\"] = f[\"session_start_time\"][()].decode()\n            rec[\"session_description\"] = f[\"session_description\"][()].decode()\n            s = f[\"scratch\"] if \"scratch\" in f else {}\n            rec[\"source_files\"] = json.loads(s[\"source_files\"][()]) if \"source_files\" in s else []\n            rec[\"excel\"], rec[\"prism\"] = [], []\n            for k in s:\n                notes = str(s[k].attrs.get(\"notes\", \"\"))\n                if k.startswith(\"excel_tables\"):\n                    rec[\"excel\"].append(json.loads(s[k][()]))\n                elif k.startswith(\"supporting_file\") and \".prism\" in notes:\n                    rec[\"prism\"].append((notes, s[k][()].tobytes()))\n            acq = f[\"acquisition\"] if \"acquisition\" in f else {}\n            rec[\"acquisition\"] = {k: (acq[k][\"data\"].shape if \"data\" in acq[k] else None) for k in acq}\n            f.close()\n            return rec\n        except Exception as e:  # network hiccups\n            err = e\n            time.sleep(3 * (attempt + 1))\n    raise RuntimeError(f\"{path}: {err!r}\")\n\n\ndef load_all(assets: pd.DataFrame, n_jobs: int = 12) -> list[dict]:\n    with ThreadPoolExecutor(n_jobs) as ex:\n        return list(ex.map(lambda r: read_scratch(r.asset_id, r.path), assets.itertuples()))\n\n\n# ---------------------------------------------------------------- Prism projects\ndef parse_prism(b: bytes) -> tuple[list[dict], list[dict]]:\n    \"\"\"Return the XY data sheets (title, array of rows) and the area-under-curve results\n    of a Prism (.prism, zip) project.\"\"\"\n    z = zipfile.ZipFile(io.BytesIO(b))\n    names = set(z.namelist())\n    sheets = []\n    for n in sorted(names):\n        if not (n.startswith(\"data/sheets/\") and n.endswith(\"sheet.json\")):\n            continue\n        s = json.loads(z.read(n))\n        t = s.get(\"table\", {})\n        p = f\"data/tables/{t.get('uid')}/data.csv\"\n        if t.get(\"format\") != \"xy\" or p not in names:\n            continue\n        rows = list(csv.reader(io.StringIO(z.read(p).decode(\"utf-8\", \"replace\"))))\n        ncol = max((len(r) for r in rows), default=0)\n        arr = np.full((len(rows), ncol), np.nan)\n        for i, r in enumerate(rows):\n            for j, v in enumerate(r):\n                try:\n                    arr[i, j] = float(v)\n                except ValueError:\n                    pass\n        sheets.append({\"title\": s.get(\"title\", \"\"), \"arr\": arr})\n    aucs = []\n    for n in sorted(names):\n        if not (n.startswith(\"analyses/\") and n.endswith(\"/sheet.json\")):\n            continue\n        s = json.loads(z.read(n))\n        if s.get(\"analysisClass\") != \"AREA_UNDER_CURVE\":\n            continue\n        base = n.rsplit(\"/\", 1)[0]\n        try:\n            res = json.loads(z.read(base + \"/results.json\"))[\"content\"][\"samples\"]\n        except (KeyError, json.JSONDecodeError):\n            continue\n        for v in res.values():\n            val = v.get(\"value\", {})\n            if val.get(\"status\") != \"VALID\":\n                continue\n            sm = val[\"summary\"]\n            pk = val.get(\"peaks\", {})\n            aucs.append({\"input\": [x[\"title\"] for x in s.get(\"inputSheets\", [])],\n                         \"baseline\": sm[\"baseline\"], \"totalArea\": sm[\"totalArea\"],\n                         \"peakY\": max([p[\"peakY\"] for p in pk.values()], default=np.nan)})\n    return sheets, aucs\n\n\ndef trace_of(sheet: dict, frame_min: float) -> tuple[np.ndarray, np.ndarray]:\n    \"\"\"x (min) and y of the first Y column of an XY sheet, rows with no y dropped.\n    Missing x values are filled from the frame interval.\"\"\"\n    a = sheet[\"arr\"]\n    if a.shape[1] < 2:\n        return np.array([]), np.array([])\n    x, y = a[:, 0].copy(), a[:, 1].copy()\n    keep = ~np.isnan(y)\n    x, y = x[keep], y[keep]\n    if np.isnan(x).any():\n        x = np.arange(len(y)) * frame_min\n    return x, y\n\n\n# ---------------------------------------------------------------- classification\ndef age_days(rec: dict) -> int | None:\n    m = re.match(r\"P(\\d+)D\", rec[\"age\"] or \"\")\n    return int(m.group(1)) if m else None\n\n\ndef kind_of(rec: dict) -> str:\n    \"\"\"'ephys', 'stim', an agonist name, or 'other'. The agonist is taken from the file\n    name (the authors' folder name); stimulation sessions from the Prism sheet titles.\"\"\"\n    if any(s[\"format_category\"].startswith(\"AxoGraph\") for s in rec[\"source_files\"]):\n        return \"ephys\"\n    up = rec[\"path\"].upper()\n    ag = [a for a in AGONISTS if a in up]\n    if len(ag) == 1:\n        return ag[0]\n    titles = [s[\"title\"] for _, b in rec[\"prism\"] for s in parse_prism(b)[0]]\n    if any(re.search(r\"\\d+\\s*Hz\", t) for t in titles):\n        return \"stim\"\n    ag = [a for a in AGONISTS if any(a in t.upper() for t in titles)]\n    return ag[0] if len(set(ag)) == 1 else \"other\"\n\n\n_EXCLUDE = re.compile(r\"response only|area|auc|ap5|dnqx|flatten|average|corrected\", re.I)\n\n\ndef pick_bath_sheet(rec: dict, agonist: str) -> dict | None:\n    \"\"\"The authors' normalized, ROI-averaged trace for the agonist: the Prism XY sheet\n    named '<agonist>...normalized' (or '...Norm'), excluding windows cut for the area,\n    antagonist sheets and per-cell tables. When several qualify, the one starting\n    closest to 100% (the normalization of the Methods) and longest is used.\"\"\"\n    key = \"GABA\" if agonist == \"GABA\" else agonist\n    cands = []\n    for _, b in rec[\"prism\"]:\n        for s in parse_prism(b)[0]:\n            t = s[\"title\"]\n            if key in t.upper() and re.search(r\"norm\", t, re.I) and not _EXCLUDE.search(t):\n                x, y = trace_of(s, FRAME_MIN_BATH)\n                if len(y) >= 20:\n                    cands.append((abs(y[0] - 100), -len(y), t, s))\n    if not cands:\n        return None\n    cands.sort(key=lambda c: (c[0] > 5, c[1]))\n    return cands[0][3]\n\n\ndef pick_stim_sheets(rec: dict) -> dict:\n    \"\"\"Per frequency (10, 50, 100 Hz), the authors' 'Response Normalized <f> Hz' sheet\n    (the response window they cut for measurement) and, separately, a full\n    'Normalized <f> Hz' trace when present.\"\"\"\n    out = {}\n    for _, b in rec[\"prism\"]:\n        for s in parse_prism(b)[0]:\n            t = s[\"title\"].strip()\n            m = re.search(r\"(\\d+)\\s*Hz\", t)\n            if not m or int(m.group(1)) not in (10, 50, 100):\n                continue\n            f = int(m.group(1))\n            kind = \"response\" if t.lower().startswith(\"response\") else \"full\"\n            if kind == \"full\" and \"original\" in t.lower():\n                continue\n            out.setdefault((f, kind), []).append(s)\n    return out\n\n\n# ---------------------------------------------------------------- measures\ndef baseline_value(y: np.ndarray, mode: str) -> float:\n    \"\"\"D1: 'first' = the first frame (reading a); 'pre' = mean of the first N_PRE frames\n    (reading b).\"\"\"\n    return float(y[0]) if mode == \"first\" else float(np.mean(y[:N_PRE]))\n\n\ndef amplitude(y: np.ndarray, mode: str = \"first\") -> float:\n    \"\"\"Normalized peak amplitude (%): the maximal percent change from the baseline,\n    with the trace re-expressed so that the baseline is 100% (Methods, Data Analyses).\"\"\"\n    b = baseline_value(y, mode)\n    return float((np.max(y) - b) / b * 100)\n\n\ndef area(x: np.ndarray, y: np.ndarray, base_mode: str = \"first\", end_mode: str = \"cross\",\n         unit: str = \"pct_min\") -> float:\n    \"\"\"Area under the normalized trace above the baseline, from response onset to the\n    return to baseline, around the peak (Methods, Data Analyses).\n\n    end_mode 'cross' (D2 reading a): the contiguous run of frames above the baseline that\n    contains the peak (or to the end of the recording); 'sd' (D2 reading b): the run\n    above baseline + 2 SD of the first N_PRE frames, integrated above the baseline.\n    unit (D3): 'pct_min' (percent x minutes, as the authors' Prism analyses), 'pct_s',\n    'pct_frame', 'frac_s'.\"\"\"\n    yb = y / baseline_value(y, base_mode) * 100 - 100  # percent change\n    thr = 0.0 if end_mode == \"cross\" else 2 * float(np.std(yb[:N_PRE], ddof=1))\n    ip = int(np.argmax(yb))\n    if yb[ip] <= thr:\n        return 0.0\n    i0 = ip\n    while i0 > 0 and yb[i0 - 1] > thr:\n        i0 -= 1\n    i1 = ip\n    while i1 < len(yb) - 1 and yb[i1 + 1] > thr:\n        i1 += 1\n    seg = np.clip(yb[i0:i1 + 1], 0, None)\n    xs = x[i0:i1 + 1]\n    a = float(np.trapezoid(seg, xs)) if len(seg) > 1 else 0.0\n    dt = float(np.median(np.diff(x))) if len(x) > 1 else 1.0\n    return {\"pct_min\": a, \"pct_s\": a * 60, \"pct_frame\": a / dt, \"frac_s\": a * 60 / 100}[unit]\n\n\ndef response_window_measures(x: np.ndarray, y: np.ndarray) -> tuple[float, float]:\n    \"\"\"Amplitude (% points above the window's first value) and area (% x min of the\n    positive part above that value) of an authors' cut 'Response' window, as the\n    authors' Prism AUC analyses of these sheets set the baseline to the first value.\"\"\"\n    b = float(y[0])\n    seg = np.clip(y - b, 0, None)\n    return float(np.max(y) - b), float(np.trapezoid(seg, x)) if len(y) > 1 else 0.0\n\n\ndef trace_hash(y: np.ndarray) -> str:\n    return str(hash(tuple(np.round(y[:60], 3))))\n"
}
```

```
File created successfully at: entries/tanmy-2026/tanmy.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev_load.py <<'EOF'
import sys, time, pickle, resource
sys.path.insert(0,'entries/tanmy-2026')
import tanmy
t=time.time()
A=tanmy.list_assets(); print(len(A))
recs=tanmy.load_all(A)
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,'GB')
pickle.dump(recs,open('recs.pkl','wb'))
EOF
python dev_load.py
```

```
251
190.20822191238403 0.498556 GB
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev1.py <<'EOF'
import sys, pickle, collections
sys.path.insert(0,'entries/tanmy-2026')
import tanmy, numpy as np, pandas as pd
recs=pickle.load(open('recs.pkl','rb'))
rows=[]
for r in recs:
    k=tanmy.kind_of(r); d=tanmy.age_days(r)
    row=dict(path=r['path'].split('/')[1][:60],kind=k,age=d,group=tanmy.AGE_GROUP.get(d))
    if k in tanmy.AGONISTS:
        s=tanmy.pick_bath_sheet(r,k)
        if s is None: row['sheet']=None
        else:
            x,y=tanmy.trace_of(s,tanmy.FRAME_MIN_BATH)
            row.update(sheet=s['title'],n=len(y),y0=y[0],amp_a=tanmy.amplitude(y,'first'),amp_b=tanmy.amplitude(y,'pre'),
              area_a=tanmy.area(x,y,'first','cross'),area_b=tanmy.area(x,y,'pre','sd'),h=tanmy.trace_hash(y), dur=x[-1])
    rows.append(row)
df=pd.DataFrame(rows); df.to_pickle('bath.pkl')
print(df.kind.value_counts())
b=df[df.kind.isin(tanmy.AGONISTS)]
print(b[b.sheet.isna()])
dup=b[b.h.duplicated(keep=False)&b.h.notna()].sort_values('h'); print(dup[['path','kind','age','sheet','amp_a','h']].to_string())
pd.set_option('display.width',250)
print(b.groupby(['kind','group'])[['amp_a','amp_b','area_a','area_b']].agg(['mean','sem','count']).round(2))
EOF
python dev1.py
```

```
kind
AMPA     61
NMDA     60
stim     52
DHPG     44
GABA     24
ephys    10
Name: count, dtype: int64
                                                  path  kind  ...    h  dur
5    sub-22-013-1_ses-4--Sub-22-013--1--22-013-NMDA...  NMDA  ...  NaN  NaN
9    sub-22-013-2_ses-4--Sub-22-013--2--22-013-1--1...  DHPG  ...  NaN  NaN
14   sub-23-005_ses-12-Sub-23-005--1--23-005-1--20d...  DHPG  ...  NaN  NaN
15   sub-23-008-2_ses-13--Sub-23-008--2--23-008-3--...  NMDA  ...  NaN  NaN
16   sub-23-008-1_ses-13--Sub-23-008--1--23-008-1--...  DHPG  ...  NaN  NaN
18   sub-23-002-1_ses-11--Sub-23-002--1--23-002-8--...  DHPG  ...  NaN  NaN
19   sub-23-002-2_ses-11--Sub-23-002--2--23-002-9--...  NMDA  ...  NaN  NaN
37   sub-24-015-1_ses-34-Sub-24-015--1--24-015-1--1...  NMDA  ...  NaN  NaN
226  sub-25-079_ses-176--Sub-25-079--25-079-1--27oc...  DHPG  ...  NaN  NaN
231  sub-25-083-2_ses-183--Sub-25-083--25-083-2--11...  GABA  ...  NaN  NaN
234  sub-25-082_ses-182--Sub-25-082--25-082-3--26no...  DHPG  ...  NaN  NaN
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev2.py <<'EOF'
import sys, pickle
sys.path.insert(0,'entries/tanmy-2026')
import tanmy, numpy as np, pandas as pd
recs=pickle.load(open('recs.pkl','rb'))
def excel_mats(r):
    out=[]
    for wb in r['excel']:
        for sh,t in wb.items():
            if not t['data']: continue
            df=pd.DataFrame(t['data'],columns=t['columns']).apply(pd.to_numeric,errors='coerce')
            out.append((sh,df))
    return out
def raw_cols(df):
    cols=[]
    for c in df.columns:
        v=df[c].dropna().values
        if len(v)>=100 and np.median(v)>150 and np.std(np.diff(v))>0 and not np.allclose(np.diff(v[:50]),np.diff(v[:50]).mean()):
            cols.append(c)
    return cols
for r in recs[:60]:
    k=tanmy.kind_of(r)
    if k not in tanmy.AGONISTS: continue
    for sh,df in excel_mats(r):
        rc=raw_cols(df)
        if not rc: print(r['path'][:50],sh,df.shape,'no raw'); continue
        M=df[rc].values; 
        print(r['path'].split('/')[1][:45],k,sh,df.shape,len(rc),np.round(np.nanmedian(M,0)[:12]).tolist())
EOF
python dev2.py 2>&1 | head -70
```

```
sub-24-006_ses-25-014_ophys.nwb GABA Sheet1 (205, 10) 2 [28085.0, 844.0]
sub-22-008-3/sub-22-008-3_ses-2--Sub-22-008-3--22- Sheet1 (401, 16) no raw
sub-22-008-1/sub-22-008-1_ses-1--Sub-22-008-1--22- Sheet1 (401, 22) no raw
sub-22-012-1/sub-22-012-1_ses-3--Sub-22-012--1--22 Sheet1 (263, 6) no raw
sub-22-013-1/sub-22-013-1_ses-4--Sub-22-013--1--22 Sheet1 (401, 21) no raw
sub-22-012-2/sub-22-012-2_ses-3--Sub-22-012--2--22 Sheet1 (273, 6) no raw
sub-22-017-2/sub-22-017-2_ses-7--Sub-22-017--22-01 Sheet1 (202, 10) no raw
sub-22-017-1/sub-22-017-1_ses-7--Sub-22-017--1--22 Sheet1 (500, 10) no raw
sub-22-013-2/sub-22-013-2_ses-4--Sub-22-013--2--22 Sheet1 (401, 21) no raw
sub-22-014-2/sub-22-014-2_ses-5--Sub-22-014--22-01 Sheet1 (401, 19) no raw
sub-22-014-1/sub-22-014-1_ses-5--Sub-22-014--22-01 Sheet1 (401, 6) no raw
sub-22-018-2/sub-22-018-2_ses-9--Sub-22-018--2--22 Sheet1 (500, 10) no raw
sub-22-018-1/sub-22-018-1_ses-9--Sub-22-018--1--22 Sheet1 (500, 7) no raw
sub-23-005_ses-12-Sub-23-005--1--23-005-1--20 DHPG Sheet1 (205, 15) 4 [27741.0, 27662.0, 31388.0, 31388.0]
sub-23-008-2_ses-13--Sub-23-008--2--23-008-3- NMDA Sheet1 (205, 8) 3 [21207.0, 21207.0, 32086.0]
sub-23-008-1_ses-13--Sub-23-008--1--23-008-1- DHPG Sheet1 (205, 8) 3 [1426.0, 1425.0, 1585.0]
sub-23-002-1_ses-11--Sub-23-002--1--23-002-8- DHPG Sheet1 (205, 5) 2 [936.0, 973.0]
sub-23-002-2_ses-11--Sub-23-002--2--23-002-9- NMDA Sheet1 (205, 9) 3 [601.0, 640.0, 601.0]
sub-24-003-2_ses-18--Sub-24-003--2--24-003-14 AMPA Sheet1 (207, 19) 2 [39099.0, 39099.0]
sub-24-003-1_ses-18--Sub-24-003--1--24-003-8j NMDA Sheet1 (205, 17) 10 [35279.0, 35009.0, 38305.0, 43783.0, 38537.0, 29725.0, 26880.0, 42551.0, 31734.0, 35279.0]
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import sys, pickle
sys.path.insert(0,'entries/tanmy-2026')
import tanmy, numpy as np
recs=pickle.load(open('recs.pkl','rb'))
names=['22-013-1_','22-013-2_','23-005_','23-008-2','23-008-1','23-002-1','23-002-2','24-015-1','25-079_ses','25-083-2','25-082_','25-083-1']
for r in recs:
    if any(n in r['path'] for n in names) and tanmy.kind_of(r) in tanmy.AGONISTS:
        print('==',r['path'].split('/')[1][:60], len(r['prism']))
        for _,b in r['prism']:
            for s in tanmy.parse_prism(b)[0]:
                x,y=tanmy.trace_of(s,0.05); print('   ',s['title'],len(y), np.round(y[:3],2).tolist() if len(y) else '', round(float(np.max(y)),2) if len(y) else '')
EOF
```

```
== sub-22-013-1_ses-4--Sub-22-013--1--22-013-NMDA--19oct.nwb 1
    NMDA-original 240 [97.78, 97.98, 97.91] 129.12
== sub-22-013-2_ses-4--Sub-22-013--2--22-013-1--19oct--DHPG.nwb 1
    DHPG-original 164 [98.51, 98.86, 98.82] 104.49
== sub-23-005_ses-12-Sub-23-005--1--23-005-1--20dec--DHPG_ophys 1
    DHPG-area NORM 72 [100.95, 100.7, 100.63] 104.92
    DHPG-original 198 [31150.66, 30805.16, 31333.65] 31337.31
    DHPG-area 200 [100.0, 99.01, 100.83] 104.92
    baseline 34 [31337.31, 31186.02, 31103.67] 31337.31
    DHPG-corrected 200 [31188.88, 30881.59, 31448.3] 32723.41
== sub-23-008-2_ses-13--Sub-23-008--2--23-008-3--27dec--NMDA_op 1
    baseline 34 [30480.02, 30438.83, 30419.5] 30480.02
    NMDA-corrected 192 [30058.98, 30392.42, 30562.14] 37550.19
    NMDA-original 200 [29949.98, 30174.42, 30235.14] 30509.84
    NMDA-area 72 [30058.98, 30392.42, 30562.14] 31874.86
== sub-23-008-1_ses-13--Sub-23-008--1--23-008-1--27dec--DHPG_op 1
    DHPG-original 198 [1571.65, 1568.92, 1564.11] 1571.65
    DHPG-area 98 [1573.22, 1572.05, 1568.8] 1586.52
    baseline 32 [1556.2, 1548.98, 1550.49] 1556.2
    DHPG-corrected 198 [1573.22, 1572.05, 1568.8] 1679.25
[... 26 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/tanmy-2026/tanmy.py",
 "old_string": "def pick_bath_sheet(rec: dict, agonist: str) -> dict | None:\n    \"\"\"The authors' normalized, ROI-averaged trace for the agonist: the Prism XY sheet\n    named '<agonist>...normalized' (or '...Norm'), excluding windows cut for the area,\n    antagonist sheets and per-cell tables. When several qualify, the one starting\n    closest to 100% (the normalization of the Methods) and longest is used.\"\"\"\n    key = \"GABA\" if agonist == \"GABA\" else agonist\n    cands = []\n    for _, b in rec[\"prism\"]:\n        for s in parse_prism(b)[0]:\n            t = s[\"title\"]\n            if key in t.upper() and re.search(r\"norm\", t, re.I) and not _EXCLUDE.search(t):\n                x, y = trace_of(s, FRAME_MIN_BATH)\n                if len(y) >= 20:\n                    cands.append((abs(y[0] - 100), -len(y), t, s))\n    if not cands:\n        return None\n    cands.sort(key=lambda c: (c[0] > 5, c[1]))\n    return cands[0][3]",
 "new_string": "def pick_bath_sheet(rec: dict, agonist: str) -> tuple[dict | None, str]:\n    \"\"\"The authors' ROI-averaged trace for the agonist, and the tier it was found by.\n\n    Tier 1: the Prism XY sheet named '<agonist>...normalized' (or '...Norm'), excluding\n    windows cut for the area, antagonist sheets and per-cell tables. Tier 2: a\n    bleach-corrected ROI-average ('<agonist>-corrected'). Tier 3: any other single-trace\n    sheet named for the agonist ('-original', 'only', the bare name), not an area window,\n    a baseline fit or an average table. Within a tier, the sheet starting closest to 100%\n    and then the longest is used. A raw (not normalized) trace is normalized by the\n    measures below, so tiers differ only in which of the authors' sheets is read.\"\"\"\n    key = agonist\n    sheets = [s for _, b in rec[\"prism\"] for s in parse_prism(b)[0]]\n    tiers = [\n        lambda t: re.search(r\"norm\", t, re.I) and not _EXCLUDE.search(t),\n        lambda t: re.search(r\"corrected\", t, re.I) is not None,\n        lambda t: not re.search(r\"area|auc|baseline|average|response|ap5|dnqx|regression\", t, re.I),\n    ]\n    for tier, ok in enumerate(tiers, start=1):\n        cands = []\n        for s in sheets:\n            t = s[\"title\"]\n            if key in t.upper() and ok(t):\n                x, y = trace_of(s, FRAME_MIN_BATH)\n                if len(y) >= 100:\n                    cands.append((abs(y[0] - 100) > 5, -len(y), s))\n        if cands:\n            cands.sort(key=lambda c: (c[0], c[1]))\n            return cands[0][2], f\"prism tier {tier}\"\n    return None, \"none\"\n\n\ndef excel_cells(rec: dict) -> np.ndarray | None:\n    \"\"\"Per-cell raw fluorescence columns of the authors' Excel workbook (Time Series\n    Analyzer output): numeric columns of at least 100 frames with median above 150 AU\n    that are not a time or frame axis. Returns frames x cells, or None.\"\"\"\n    best = None\n    for wb in rec[\"excel\"]:\n        for t in wb.values():\n            if not t[\"data\"]:\n                continue\n            df = pd.DataFrame(t[\"data\"], columns=t[\"columns\"]).apply(pd.to_numeric, errors=\"coerce\")\n            cols = []\n            for c in df.columns:\n                v = df[c].dropna().values\n                if len(v) >= 100 and np.median(v) > 150:\n                    d = np.diff(v[:50])\n                    if not np.allclose(d, d.mean()):\n                        cols.append(c)\n            if cols and (best is None or len(cols) > best.shape[1]):\n                best = df[cols].dropna().values\n    return best"
}
```

```
The file entries/tanmy-2026/tanmy.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev3.py <<'EOF'
import sys, pickle, importlib
sys.path.insert(0,'entries/tanmy-2026')
import tanmy, numpy as np, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
recs=pickle.load(open('recs.pkl','rb'))
rows=[]
for r in recs:
    k=tanmy.kind_of(r)
    if k not in tanmy.AGONISTS: continue
    d=tanmy.age_days(r); s,src=tanmy.pick_bath_sheet(r,k)
    row=dict(path=r['path'].split('/')[1][:50],subj=r['subject_id'],kind=k,age=d,src=src)
    if s is not None:
        x,y=tanmy.trace_of(s,tanmy.FRAME_MIN_BATH)
    else:
        M=tanmy.excel_cells(r); y=M.mean(1); x=np.arange(len(y))*0.05; row['src']='excel'
    row.update(sheet=s['title'] if s else None,n=len(y),y0=round(y[0],1),amp=tanmy.amplitude(y),area=tanmy.area(x,y),h=tanmy.trace_hash(y/y[0]))
    M=tanmy.excel_cells(r)
    if M is not None and M.shape[1]>=3 and s is not None:
        m=M.mean(1); n=min(len(m),len(y)); row['xl_ncell']=M.shape[1]
        row['xl_r']=np.corrcoef(m[:n],y[:n])[0,1]; row['xl_amp']=tanmy.amplitude(m)
    rows.append(row)
df=pd.DataFrame(rows); df.to_pickle('bath.pkl')
print(df.src.value_counts())
print(df[['path','kind','age','src','sheet','n','y0','amp','area','xl_ncell','xl_r','xl_amp']].round(2).to_string())
EOF
python dev3.py
```

```
<persisted-output>
Output too large (30.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e26b4694-09cd-46bc-80ce-c31ef0366743/tool-results/bjaha1agw.txt

Preview (first 2KB):
src
prism tier 1    165
prism tier 3     12
excel             8
prism tier 2      4
Name: count, dtype: int64
                                                   path  kind  age           src                           sheet    n       y0    amp    area  xl_ncell  xl_r  xl_amp
0                       sub-24-006_ses-25-014_ophys.nwb  GABA    8  prism tier 1             GABA/Gly-normalized  200    100.0   4.71   26.29       NaN   NaN     NaN
1    sub-22-008-3_ses-2--Sub-22-008-3--22-008-3--1sep--  DHPG    7  prism tier 1               DHPG-normalized 3  192    100.8   5.63   17.89       NaN   NaN     NaN
2    sub-22-008-1_ses-1--Sub-22-008-1--22-008-1--1sep--  DHPG   14  prism tier 1               DHPG-normalized 1  206    100.0   2.20    2.31       NaN   NaN     NaN
3    sub-22-012-1_ses-3--Sub-22-012--1--22-012-1--12oct  DHPG    7  prism tier 1               DHPG-normalized 1  124    100.8  24.99   47.45       NaN   NaN     NaN
4    sub-22-013-1_ses-4--Sub-22-013--1--22-013-NMDA--19  NMDA   14  prism tier 3                   NMDA-original  240     97.8  32.05  145.37       NaN   NaN     NaN
5    sub-22-012-2_ses-3--Sub-22-012--2--22-012-1--12oct  GABA    7  prism tier 1             GABA-Gly normalized  160    101.4   1.84    0.00       NaN   NaN     NaN
6    sub-22-017-2_ses-7--Sub-22-017--22-017-2--18-may--  AMPA   14  prism tier 1                 AMPA-Normalized  151    100.2  17.06   26.10       NaN   NaN     NaN
7    sub-22-017-1_ses-7--Sub-22-017--1--22-017-1--18-no  AMPA   14  prism tier 1                 AMPA-Normalized  154    100.4  17.41   37.84       NaN   NaN     NaN
8    sub-22-013-2_ses-4--Sub-22-013--2--22-013-1--19oct  DHPG   14  prism tier 3                   DHPG-original  164     98.5   6.07   14.60       NaN   NaN     
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python -c "
import pandas as pd; pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
df=pd.read_pickle('bath.pkl')
print(df[df.src=='excel'][['path','kind','age','n','y0','amp','area']])
print(df[df.xl_r.notna()].xl_r.describe())
print(df[(df.xl_r<0.9)][['path','kind','age','sheet','amp','xl_ncell','xl_r','xl_amp']].round(2))
print(df[df.xl_r.notna()&((df.amp-df.xl_amp).abs()>3)][['path','kind','age','sheet','amp','xl_ncell','xl_r','xl_amp']].round(2))
"
```

```
path  ...        area
31   sub-24-015-1_ses-34-Sub-24-015--1--24-015-1--1...  ...   35.023966
94   sub-25-010-1_ses-96--Sub-25-010--25-010-1--18f...  ...  138.413818
98   sub-25-025_ses-111--Sub-25-025--25-025-1--9apr...  ...    0.216505
99   sub-25-027-2_ses-112--Sub-25-027--25-027-3--16...  ...    0.035112
103  sub-25-029_ses-115--Sub-25-029--25-029-1--16ap...  ...    0.005314
104  sub-25-028-2_ses-113--Sub-25-028-1--25-028-2--...  ...    0.000000
105  sub-25-033-1_ses-119--Sub-25-033-2--25-033-5--...  ...    0.000000
124  sub-25-049-1_ses-139--Sub-25-049--25-049-1--29...  ...    0.000000

[8 rows x 7 columns]
count    108.000000
mean       0.888483
std        0.307817
min       -0.820912
25%        0.991421
50%        0.999996
75%        1.000000
max        1.000000
Name: xl_r, dtype: float64
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import sys, pickle
sys.path.insert(0,'entries/tanmy-2026')
import tanmy, numpy as np
recs=pickle.load(open('recs.pkl','rb'))
for n in ['25-010-1_','25-025_','25-027-2_','25-029_','25-028-2_ses-113','25-033-1_ses-119','25-049-1_']:
    for r in recs:
        if n in r['path']:
            print('==',r['path'].split('/')[1][:60], tanmy.kind_of(r), len(r['prism']), [p[0][:60] for p in r['prism']])
            for _,b in r['prism']:
                for s in tanmy.parse_prism(b)[0]:
                    x,y=tanmy.trace_of(s,0.05); print('   ',repr(s['title']),s['arr'].shape,len(y), np.round(y[:3],2).tolist() if len(y) else '')
EOF
```

```
== sub-25-010-1_ses-96--Sub-25-010--25-010-1--18feb--DHPG_ophys DHPG 1 ['Original 25-010_1-P7- DHPG.prism; MD5: 63c370aa19137f6ed6ca7']
    'DHPG-normalized' (205, 2) 48 [118.99, 118.37, 118.08]
    'DHPG-area' (205, 3) 199 [12089.81, 12086.12, 12059.62]
== sub-25-025_ses-111--Sub-25-025--25-025-1--9apr--DHPG_ophys.n DHPG 1 ['Original 25-025_1 DHPG.prism; MD5: a7227da4ef956cca61c30b2b6']
    'DHPG-Normalized' (200, 2) 62 [98.45, 98.46, 98.5]
    'DHPG Normalized-area' (200, 2) 162 [99.38, 99.85, 99.16]
== sub-25-027-2_ses-112--Sub-25-027--25-027-3--16apr--DHPG_ophy DHPG 1 ['Original 25-027_3 DHPG.prism; MD5: 5b74bd6fb38e181539c5d7483']
    'DHPG-Normalized' (200, 2) 42 [95.71, 95.88, 95.56]
== sub-25-029_ses-115--Sub-25-029--25-029-1--16apr--GABA_ophys. GABA 1 ['Original 25-029_1-P2-GABA-gly.prism; MD5: 06cef4d808771d569e']
    'GABA/Gly-Normalized' (205, 2) 25 [92.6, 93.13, 93.47]
== sub-25-028-2_ses-113--Sub-25-028-1--25-028-2--16apr--DHPG_op DHPG 1 ['Original 25-028_2 DHPG.prism; MD5: bace1c97ef80b8ff2c36c3fa9']
    'DHPG-Normalized' (200, 2) 33 [93.53, 93.8, 93.28]
== sub-25-033-1_ses-119--Sub-25-033-2--25-033-5--24apr--DHPG_op DHPG 1 ['Original 25-033_5 DHPG.prism; MD5: ff798b8034d5c21c7a86e67ef']
    'DHPG-Normalized' (200, 2) 31 [91.55, 91.46, 91.61]
== sub-25-049-1_ses-139--Sub-25-049--25-049-1--29-may--AMPA_oph AMPA 1 ['Original 25-049_1 AMPA.prism; MD5: 19a238be3aa4a76c72e12147d']
    'AMPA-Normalized' (200, 2) 63 [86.54, 86.13, 86.15]
    'AMPA Normalized-area' (200, 2) 200 [100.0, 100.11, 99.91]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/tanmy-2026 && python - <<'EOF'
p='tanmy.py'; s=open(p).read()
s=s.replace('''_EXCLUDE = re.compile(r"response only|area|auc|ap5|dnqx|flatten|average|corrected", re.I)''','''_EXCLUDE = re.compile(r"response only|auc|ap5|dnqx|flatten|average|corrected", re.I)''')
old=s[s.index('    Tier 1: the Prism XY sheet'):s.index('    return None, "none"')]
new='''    Tier 1: a Prism XY sheet named for the agonist and 'normalized' (or 'Norm'),
    including the '-area' copies, excluding the 'response only' windows, area-under-curve
    outputs, antagonist sheets and per-cell tables, of at least 100 frames. Tier 2: a
    bleach-corrected ROI average ('<agonist>-corrected'). Tier 3: any other single-trace
    sheet named for the agonist ('-original', 'only', the bare name), not an area window,
    a baseline fit or an average table. Tier 4: a tier 1 sheet of 20 to 99 frames (a
    window the authors cut). Within a tier, the sheet starting within 5% of 100 is
    preferred, then the longest. A raw (not normalized) trace is normalized by the
    measures below, so tiers differ only in which of the authors' sheets is read."""
    key = agonist
    sheets = [s for _, b in rec["prism"] for s in parse_prism(b)[0]]
    norm = lambda t: re.search(r"norm", t, re.I) and not _EXCLUDE.search(t)
    tiers = [
        (norm, 100),
        (lambda t: re.search(r"corrected", t, re.I) is not None, 100),
        (lambda t: not re.search(r"area|auc|baseline|average|response|ap5|dnqx|regression", t, re.I), 100),
        (norm, 20),
    ]
    for tier, (ok, nmin) in enumerate(tiers, start=1):
        cands = []
        for s in sheets:
            t = s["title"]
            if key in t.upper() and ok(t):
                x, y = trace_of(s, FRAME_MIN_BATH)
                if len(y) >= nmin:
                    cands.append((abs(y[0] - 100) > 5, -len(y), s))
        if cands:
            cands.sort(key=lambda c: (c[0], c[1]))
            return cands[0][2], f"prism tier {tier}"
'''
s=s.replace(old,new); open(p,'w').write(s)
EOF
cd $TMPDIR && . venv/bin/activate && python dev3.py > /dev/null && python -c "
import pandas as pd; pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
df=pd.read_pickle('bath.pkl')
print(df.src.value_counts()); print(df[df.src!='prism tier 1'][['path','kind','age','src','sheet','n','y0','amp','area']].round(2))
df['group']=df.age.map({7:'P7',8:'P7',14:'P14',15:'P14',21:'P21',22:'P21'})
print(df.groupby(['kind','group'])[['amp','area']].agg(['mean','sem','count']).round(2))
"
```

```
src
prism tier 1    168
prism tier 3     11
prism tier 4      5
prism tier 2      4
excel             1
Name: count, dtype: int64
                                                  path  ...    area
4    sub-22-013-1_ses-4--Sub-22-013--1--22-013-NMDA...  ...  145.37
8    sub-22-013-2_ses-4--Sub-22-013--2--22-013-1--1...  ...   14.60
13   sub-23-005_ses-12-Sub-23-005--1--23-005-1--20d...  ...    3.75
14   sub-23-008-2_ses-13--Sub-23-008--2--23-008-3--...  ...   98.23
15   sub-23-008-1_ses-13--Sub-23-008--1--23-008-1--...  ...   16.62
16   sub-23-002-1_ses-11--Sub-23-002--1--23-002-8--...  ...    3.31
17   sub-23-002-2_ses-11--Sub-23-002--2--23-002-9--...  ...  273.49
31   sub-24-015-1_ses-34-Sub-24-015--1--24-015-1--1...  ...   35.02
80   sub-24-051_ses-70--Sub-24-051--24-051-6--12sep...  ...    2.09
94   sub-25-010-1_ses-96--Sub-25-010--25-010-1--18f...  ...    4.41
99   sub-25-027-2_ses-112--Sub-25-027--25-027-3--16...  ...    0.52
103  sub-25-029_ses-115--Sub-25-029--25-029-1--16ap...  ...    2.27
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . venv/bin/activate && cat > dev4.py <<'EOF'
import sys, pickle, re
sys.path.insert(0,'entries/tanmy-2026')
import tanmy, numpy as np, pandas as pd
pd.set_option('display.width',250)
recs=pickle.load(open('recs.pkl','rb'))
rows=[]
for r in recs:
    k=tanmy.kind_of(r)
    if k not in tanmy.AGONISTS: continue
    aucs=[a for _,b in r['prism'] for a in tanmy.parse_prism(b)[1]]
    # authors' AUC on a sheet named for the agonist with 'norm' or 'area' (not raw-intensity baselines)
    good=[a for a in aucs if a['input'] and k in a['input'][0].upper() and a['baseline']<200 and not re.search('ap5|dnqx|response only',a['input'][0],re.I)]
    rows.append(dict(path=r['path'],kind=k,age=tanmy.age_days(r),n_auc=len(good),
        auth_area=max([a['totalArea'] for a in good],default=np.nan),
        auth_amp=max([a['peakY']-100 for a in good],default=np.nan),
        auth_amp_b=max([a['peakY']-a['baseline'] for a in good],default=np.nan)))
df=pd.DataFrame(rows)
df['group']=df.age.map(tanmy.AGE_GROUP)
print(df.n_auc.value_counts())
print(df.groupby(['kind','group'])[['auth_amp','auth_amp_b','auth_area']].agg(['mean','sem','count']).round(2))
EOF
python dev4.py
```

```
Sat Dec 12 09:00:06 UTC 2026
n_auc
1    115
2     48
0     22
3      3
4      1
Name: count, dtype: int64
           auth_amp              auth_amp_b  ...       auth_area              
               mean    sem count       mean  ... count      mean     sem count
kind group                                   ...                              
AMPA P14      16.31   2.43    20      26.27  ...    20     72.72    9.35    20
     P21       6.62   3.03    20      17.98  ...    20     48.28   12.27    20
     P7       13.99   3.37    17      18.79  ...    17     84.52   21.49    17
DHPG P14       5.26   1.14    11       6.45  ...    11     27.63    5.19    12
     P21      -2.50   1.17     9       5.72  ...     9     29.09   18.28     9
     P7       10.32   2.33    13       9.11  ...    13     28.00    5.08    13
GABA P14       1.09    NaN     1       1.16  ...     1      3.06     NaN     1
     P21        NaN    NaN     0        NaN  ...     0       NaN     NaN     0
     P7        2.25   1.23     3       1.32  ...     3     13.84   10.58     3
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev5.py <<'EOF'
import sys, pickle, re, json
sys.path.insert(0,'entries/tanmy-2026')
import tanmy, numpy as np, pandas as pd
recs=pickle.load(open('recs.pkl','rb'))
targets={'NMDA':[34109,37961,39931,34248,29585,26341,41903,32127],'AMPA':[9910,10118,9514,10336,10629,10510,10464,9215,9844,9464,9518],'DHPG':[8665,8963,9212,9271,8333,8663,8951,8495,9343]}
for r in recs:
    k=tanmy.kind_of(r)
    vals=[]
    for wb in r['excel']:
        for t in wb.values():
            for row in t['data']:
                for v in row:
                    if isinstance(v,(int,float)) and v>1000: vals.append(v)
    for _,b in r['prism']:
        for s in tanmy.parse_prism(b)[0]:
            a=s['arr']; vals+=list(a[np.isfinite(a)&(a>1000)])
    vals=np.array(vals)
    for ag,tv in targets.items():
        hits=sum(np.any(np.abs(vals-t)<1) for t in tv) if len(vals) else 0
        if hits>=3: print(r['path'].split('/')[1][:70],k,ag,hits)
    t=' '.join([s['title'] for _,b in r['prism'] for s in tanmy.parse_prism(b)[0]]+[json.dumps(r['source_files'])[:0]])
    if re.search('LY|MPEP|antag',t,re.I) or re.search('LY|MPEP',r['path']): print('ANT',r['path'], t[:200])
EOF
python dev5.py
```

```
ANT sub-24-006/sub-24-006_ses-25-014_ophys.nwb GABA/Gly-original GABA/Gly-normalized GABA/Gly-response 
sub-25-014-1_ses-100--Sub-25-014-1--25-014--4mar_ophys.nwb stim DHPG 4
ANT sub-22-012-2/sub-22-012-2_ses-3--Sub-22-012--2--22-012-1--12oct--GABA.nwb GABA-gly average GABA-Gly normalized 
ANT sub-24-006-1/sub-24-006-1_ses-19-Sub-24-006--3--24-006-1--12jan-GABA_ophys.nwb GABA/Gly-original GABA/Gly-normalized GABA/Gly-response 
ANT sub-24-006-2/sub-24-006-2_ses-19-Sub-24-006--4--24-006-2--12jan--GABA_ophys.nwb GABA/Gly-original GABA/Gly-Normalized 
sub-24-001-3_ses-14--Sub-24-001--24-001-7--3jan_ophys.nwb stim DHPG 3
ANT sub-24-009-1/sub-24-009-1_ses-24--Sub-24-009--24-009-1--17jan--GABA_ophys.nwb GABA/Gly-original GABA/Gly-Norm 
ANT sub-24-007-2/sub-24-007-2_ses-21--Sub-24-007--24-007-2--14jan--GABA_ophys.nwb GABA-Gly-response GABA-Gly-normalized 
ANT sub-24-009-2/sub-24-009-2_ses-24--Sub-24-009--1--24-009-3--17jan--GABA_ophys.nwb GABA/Gly-original GABA/Gly-Norm GABA/Gly-area 
ANT sub-24-010-1/sub-24-010-1_ses-26--Sub-24-010---24-010-1--18jan--GABA_ophys.nwb GABA/Gly-Norm GABA/Gly-original GABA/Gly-Response 
ANT sub-24-010-2/sub-24-010-2_ses-26--Sub-24-010--24-010-3--18jan--GABA_ophys.nwb GABA-Gly-response GABA-Gly-normalized 
ANT sub-24-007-1/sub-24-007-1_ses-21--Sub-24-007--24-007-1--14jan--GABA_ophys.nwb GABA/Gly-original GABA-Gly-response GABA-Gly-normalized 
ANT sub-24-008/sub-24-008_ses-23--Sub-24-008--6--24-008-1--15jan--GABA_ophys.nwb GABA/Gly-original GABA-Gly-response GABA-Gly-normalized 
ANT sub-24-015-2/sub-24-015-2_ses-34-Sub-24-015--2--24-015-2--18-apr--AMPA_ophys.nwb AMPA-Normalized response only AMPA-Average AMPA-original AMPA-Normalized AMPA Normalized-area 
ANT sub-24-016-1/sub-24-016-1_ses-35-Sub-24-016--1--24-016-1--19apr--NMDA_ophys.nwb NMDA-Normalized response only NMDA-Average NMDA-original NMDA-Normalized NEW data NMDA-Normalized NMDA-area 
ANT sub-24-016-2/sub-24-016-2_ses-35-Sub-24-016--2--24-016-2--19-apr--AMPA_ophys.nwb AMPA-Normalized re
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import sys, pickle
sys.path.insert(0,'entries/tanmy-2026')
import tanmy, numpy as np
recs=pickle.load(open('recs.pkl','rb'))
for n in ['24-013-1_','24-013-2_','24-014-1_','24-014-2_','22-017-1_','22-017-2_','22-018-1_','22-018-2_','25-079_ses-176--Sub-25-079--25-079-1','25-082_','25-083-1_']:
    for r in recs:
        if n in r['path']:
            print('==',r['path'].split('/')[1][:60], tanmy.age_days(r))
            for _,b in r['prism']:
                for s in tanmy.parse_prism(b)[0]:
                    x,y=tanmy.trace_of(s,0.05)
                    if len(y)<20 or y.max()>1000: continue
                    print('   %-28s n=%d x0=%.2f x1=%.2f'%(s['title'][:28],len(y),x[0],x[-1]), np.round(y[::max(1,len(y)//30)],0).astype(int).tolist())
EOF
```

```
== sub-24-013-1_ses-30-Sub-24-013--24-013-1--28mar-NMDA-AP5_oph 7
   NMDA-AP5-normalized          n=600 x0=0.05 x1=30.00 [100, 96, 93, 116, 142, 133, 126, 121, 112, 108, 103, 98, 90, 89, 85, 83, 78, 84, 92, 87, 82, 76, 71, 68, 68, 68, 66, 66, 66, 66]
   NMDA-AP5 response            n=254 x0=16.05 x1=28.70 [78, 73, 80, 87, 91, 92, 92, 89, 86, 84, 82, 80, 79, 77, 75, 71, 72, 72, 69, 69, 68, 68, 68, 68, 64, 66, 66, 66, 66, 65, 66, 66]
   NMDA-AUC                     n=81 x0=1.00 x1=5.00 [560, 560, 559, 560, 560, 560, 559, 560, 555, 559, 559, 560, 562, 564, 568, 577, 585, 596, 613, 641, 657, 662, 661, 653, 650, 643, 638, 633, 627, 622, 613, 611, 610, 605, 603, 602, 600, 594, 595, 594, 587]
   NMDA-normalized              n=240 x0=0.05 x1=12.00 [100, 98, 95, 95, 94, 93, 91, 105, 130, 142, 142, 139, 134, 132, 129, 126, 124, 122, 120, 118, 112, 112, 107, 106, 105, 103, 99, 99, 97, 95]
== sub-24-013-2_ses-30-Sub-24-013--24-013-2--28mar-NMDA_ophys.n 7
   NMDA-AP5-original            n=600 x0=0.05 x1=30.00 [555, 559, 560, 660, 613, 590, 578, 569, 558, 553, 547, 537, 538, 534, 531, 526, 523, 520, 519, 520, 515, 515, 511, 507, 504, 499, 500, 498, 497, 493]
   NMDA-Normalized              n=240 x0=0.05 x1=12.00 [100, 101, 101, 101, 101, 101, 103, 113, 118, 115, 110, 108, 107, 106, 105, 104, 103, 103, 102, 101, 101, 100, 100, 99, 99, 98, 98, 97, 97, 97]
   NMDA-AP5-response            n=76 x0=18.00 x1=21.75 [94, 93, 93, 93, 93, 93, 93, 93, 94, 93, 94, 94, 94, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 93, 92, 92, 92, 92, 92]
   NMDA-AP5-Normalized          n=600 x0=0.05 x1=30.00 [100, 101, 101, 119, 110, 106, 104, 102, 101, 100, 98, 97, 97, 96, 96, 95, 94, 94, 94, 94, 93, 93, 92, 91, 91, 90, 90, 90, 89, 89]
== sub-24-014-1_ses-32-Sub-24-014--24-014-1--1apr-NMDA-AP5_ophy 8
   NMDA-NORMALIZED              n=200 x0=0.05 x1=10.00 [100, 99, 98, 97, 97, 97, 96, 96, 96, 101, 105, 106, 105, 103, 101, 99, 98, 97, 96, 94, 94, 93, 92, 91, 90, 90, 89, 89, 88,
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && cat > dev6.py <<'EOF'
import sys, pickle, re
sys.path.insert(0,'entries/tanmy-2026')
import tanmy, numpy as np, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
recs=pickle.load(open('recs.pkl','rb'))
rows=[]
for r in recs:
    k=tanmy.kind_of(r)
    m=re.search(r'Sub-(\d\d-\d{3})',r['path']); folder=m.group(1) if m else None
    animal=re.match(r'(\d\d-\d{3,4})',r['subject_id']).group(1)
    rows.append(dict(path=r['path'].split('/')[1][:55],subj=r['subject_id'],animal=animal,folder=folder,kind=k,age=tanmy.age_days(r),start=r['session_start'][:10],dob=(r['dob'] or '')[:10]))
df=pd.DataFrame(rows)
print(df[(df.folder.notna())&(df.folder!=df.animal)])
g=df[df.kind!='ephys'].groupby(['animal','kind']).size(); print(g[g>1])
# same animal different ages?
a=df.groupby('animal').age.nunique(); print(df[df.animal.isin(a[a>1].index)].sort_values('animal'))
EOF
python dev6.py
```

```
path  ...         dob
58   sub-24-029-1_ses-47-Sub-24-030--24-030-1--19-j...  ...  2024-06-12
60   sub-24-029-2_ses-47-Sub-24-030--24-030-2--19ju...  ...  2024-06-12
121  sub-25-009_ses-104--Sub-25-017--25-017--7mar_o...  ...  2025-02-21

[3 rows x 8 columns]
animal  kind
22-008  DHPG    2
22-014  NMDA    2
22-017  AMPA    2
22-018  AMPA    2
24-001  stim    3
24-006  GABA    3
24-007  GABA    2
24-009  GABA    2
24-010  GABA    2
24-011  DHPG    2
24-013  NMDA    2
24-014  NMDA    2
24-029  NMDA    2
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat entries/fouke-2025/README.md | head -50; python - <<'EOF'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'])
for c in nb['cells'][:4]: print(c['cell_type'], c.get('metadata'), ''.join(c['source'])[:1500])
EOF
```

```
Sat Dec 12 09:01:22 UTC 2026
# Fouke, He, Loring & Naumann (2025) from dandiset 001453

Tests the findings of [Fouke et al. (2025)](https://doi.org/10.1016/j.cub.2025.04.027) that can be
tested on [DANDI:001453](https://dandiarchive.org/dandiset/001453/0.250518.1950), which holds the
freely swimming tracking of 25 zebrafish and 12 *Danionella cerebrum* larvae (Figure 1 and Figure
S1). The imaging and head-fixed tail tracking of Figures 2 to 4 are not in it.

| Claim | Outcome |
|---|---|
| The stimulus codes can be linked to the paper's stimuli through its code | Reproduced |
| DC swim faster than ZF, over all stimulus codes | Reproduced |
| Median speed over whole-field stimuli, DC 9.8 and ZF 6.4 mm/s | Reproduced |
| ZF are faster to forward motion than to a static grating (8.8 against 5.0 mm/s) | Reproduced |
| DC do not modulate speed with stimulus direction | Not reproduced |
| DC are faster than ZF for oblique stimuli | Reproduced |
| Both species turn in the direction of motion | Partially reproduced |
| ZF have higher angular acceleration than DC | Not reproduced |
| DC turn less than ZF to monocular stimuli | Reproduced |
| ZF swim in bouts, DC continuously | Reproduced |
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cat >> entries/tanmy-2026/tanmy.py <<'EOF'


# ---------------------------------------------------------------- tables
def bath_table(recs: list[dict]) -> pd.DataFrame:
    """One row per bath-application file: the agonist, age, the trace used, and the
    measures under each reading of D1 (baseline), D2 (area limits) and D3 (area units)."""
    rows = []
    for r in recs:
        k = kind_of(r)
        if k not in AGONISTS:
            continue
        s, src = pick_bath_sheet(r, k)
        if s is not None:
            x, y = trace_of(s, FRAME_MIN_BATH)
            title = s["title"]
        else:
            m = excel_cells(r)
            if m is None:
                continue
            y = m.mean(axis=1)
            x = np.arange(len(y)) * FRAME_MIN_BATH
            src, title = "excel mean of cells", ""
        d = age_days(r)
        row = {"path": r["path"], "subject_id": r["subject_id"], "agonist": k, "age": d,
               "group": AGE_GROUP.get(d), "source": src, "sheet": title, "frames": len(y),
               "dt_min": float(np.median(np.diff(x))) if len(x) > 1 else np.nan,
               "y_first": float(y[0]), "hash": trace_hash(y / y[0]),
               "x": x, "y": y}
        for bm in ("first", "pre"):
            row[f"amp_{bm}"] = amplitude(y, bm)
            for em in ("cross", "sd"):
                for u in ("pct_min", "pct_s", "pct_frame", "frac_s"):
                    row[f"area_{bm}_{em}_{u}"] = area(x, y, bm, em, u)
        rows.append(row)
    return pd.DataFrame(rows)


def stim_table(recs: list[dict]) -> pd.DataFrame:
    """One row per stimulation file and frequency (10, 50, 100 Hz). Uses the authors'
    'Response Normalized <f> Hz' window when present (amplitude and area above its first
    value), and otherwise the full 'Normalized <f> Hz' trace (amplitude and area above
    its first frame, D1 reading a)."""
    rows = []
    for r in recs:
        if kind_of(r) != "stim":
            continue
        sheets = pick_stim_sheets(r)
        d = age_days(r)
        for f in (10, 50, 100):
            for kind in ("response", "full"):
                cands = [s for s in sheets.get((f, kind), []) if len(trace_of(s, FRAME_MIN_STIM)[1]) >= 5]
                if not cands:
                    continue
                s = max(cands, key=lambda s: len(trace_of(s, FRAME_MIN_STIM)[1]))
                x, y = trace_of(s, FRAME_MIN_STIM)
                if kind == "response":
                    amp, ar = response_window_measures(x, y)
                else:
                    amp, ar = amplitude(y, "first"), area(x, y, "first", "cross", "pct_min")
                rows.append({"path": r["path"], "subject_id": r["subject_id"], "age": d,
                             "group": AGE_GROUP.get(d), "freq": f, "source": kind,
                             "sheet": s["title"], "frames": len(y), "amp": amp, "area": ar,
                             "hash": trace_hash(y)})
                break
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- statistics
def omnibus(groups: list[np.ndarray]) -> dict:
    """Methods, Data Analyses: normality by Kolmogorov-Smirnov (Lilliefors form, mean and
    SD estimated, per group; D5), parametric one-way ANOVA when every group passes at
    0.05, otherwise Kruskal-Wallis. Both tests are returned."""
    from scipy import stats
    from statsmodels.stats.diagnostic import lilliefors
    groups = [np.asarray(g, float) for g in groups]
    ks = []
    for g in groups:
        if len(g) >= 4 and np.std(g) > 0:
            ks.append(float(lilliefors(g, dist="norm")[1]))
        else:
            ks.append(np.nan)
    normal = all((p > 0.05) for p in ks if not np.isnan(p))
    pa = float(stats.f_oneway(*groups).pvalue)
    pk = float(stats.kruskal(*groups).pvalue)
    return {"ks_p": ks, "normal": normal, "anova_p": pa, "kruskal_p": pk,
            "test": "ANOVA" if normal else "Kruskal-Wallis", "p": pa if normal else pk}


def dunn(groups: list[np.ndarray], i: int, j: int) -> float:
    """Dunn's test between groups i and j on the ranks of all groups, with the tie
    correction, Bonferroni-adjusted for all pairs (as GraphPad Prism reports it)."""
    from scipy import stats
    allv = np.concatenate(groups)
    ranks = stats.rankdata(allv)
    n = len(allv)
    idx = np.cumsum([0] + [len(g) for g in groups])
    rbar = [ranks[idx[k]:idx[k + 1]].mean() for k in range(len(groups))]
    _, counts = np.unique(allv, return_counts=True)
    tie = np.sum(counts ** 3 - counts) / (12 * (n - 1))
    se = np.sqrt((n * (n + 1) / 12 - tie) * (1 / len(groups[i]) + 1 / len(groups[j])))
    z = abs(rbar[i] - rbar[j]) / se
    k = len(groups) * (len(groups) - 1) / 2
    return float(min(1.0, 2 * stats.norm.sf(z) * k))


def tukey(groups: list[np.ndarray], i: int, j: int) -> float:
    from scipy import stats
    return float(stats.tukey_hsd(*groups).pvalue[i, j])


def summary(df: pd.DataFrame, col: str, order=("P7", "P14", "P21"), by: str = "group") -> pd.DataFrame:
    g = df.groupby(by)[col]
    out = pd.DataFrame({"mean": g.mean(), "sem": g.sem(), "n": g.count()})
    return out.reindex([o for o in order if o in out.index])
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && uv pip install -q statsmodels && cat > dev7.py <<'EOF'
import sys, pickle, time
sys.path.insert(0,'entries/tanmy-2026')
import tanmy, numpy as np, pandas as pd
pd.set_option('display.width',250); pd.set_option('display.max_rows',300)
recs=pickle.load(open('recs.pkl','rb'))
t=time.time(); B=tanmy.bath_table(recs); S=tanmy.stim_table(recs); print(time.time()-t)
B.drop(columns=['x','y']).to_pickle('B.pkl'); S.to_pickle('S.pkl')
print(S.groupby(['freq','source']).size())
dup=S[S.hash.duplicated(keep=False)]; print(dup[['path','age','freq','sheet','amp']].sort_values('amp'))
for f in (10,50,100):
    s=S[S.freq==f]
    print(f, tanmy.summary(s,'amp').round(2).to_dict('index'), tanmy.summary(s,'area').round(2).to_dict('index'))
print(S.groupby(['group']).path.nunique())
EOF
python dev7.py
```

```
1.1384479999542236
freq  source  
10    full         8
      response    43
50    full         8
      response    44
100   full         8
      response    44
dtype: int64
                                                  path  ...        amp
24   sub-24-060-1/sub-24-060-1_ses-80--Sub-24-060--...  ...   0.000000
27   sub-24-060-2/sub-24-060-2_ses-80--Sub-24-060--...  ...   0.000000
126  sub-25-038-2/sub-25-038-2_ses-124--Sub-25-038-...  ...   0.000000
120  sub-25-037-2/sub-25-037-2_ses-123--Sub-25-037-...  ...   0.000000
66   sub-25-011/sub-25-011_ses-97--Sub-25-011--25-0...  ...   0.341010
123  sub-25-036/sub-25-036_ses-122--Sub-25-036--15-...  ...   0.341010
29   sub-24-060-2/sub-24-060-2_ses-80--Sub-24-060--...  ...   0.353160
26   sub-24-060-1/sub-24-060-1_ses-80--Sub-24-060--...  ...   0.353160
154  sub-25-061-1/sub-25-061-1_ses-157--Sub-25-061-...  ...   0.523280
38   sub-24-061-2/sub-24-061-2_ses-83--Sub-24-061--...  ...   0.523280
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import pandas as pd, numpy as np
B=pd.read_pickle('B.pkl')
d=B[B.hash.duplicated(keep=False)].sort_values('hash')
print(d[['path','agonist','age','sheet','amp_first']].to_string())
EOF
```

```
Sat Dec 12 09:01:54 UTC 2026
                                                                                 path agonist  age                 sheet  amp_first
61         sub-24-033/sub-24-033_ses-50--Sub-24-033--24-033-1--21-jun--AMPA_ophys.nwb    AMPA    8       AMPA-Normalized  22.602900
129   sub-25-053-2/sub-25-053-2_ses-143--Sub-25-053--25-053-3--25-jun--AMPA_ophys.nwb    AMPA   14  AMPA Normalized-area  22.602900
126   sub-25-051-2/sub-25-051-2_ses-141--Sub-25-051--25-051-2--23-jun--AMPA_ophys.nwb    AMPA    7  AMPA Normalized-area  22.602900
124   sub-25-049-1/sub-25-049-1_ses-139--Sub-25-049--25-049-1--29-may--AMPA_ophys.nwb    AMPA   21  AMPA Normalized-area  22.602900
157   sub-25-066-2/sub-25-066-2_ses-163--Sub-25-066--25-066-3--29july--NMDA_ophys.nwb    NMDA   22       NMDA-Normalized   0.000000
82      sub-24-052-1/sub-24-052-1_ses-71--Sub-24-052--24-052-3--24oct--NMDA_ophys.nwb    NMDA   21       NMDA-Normalized   0.000000
150       sub-25-062/sub-25-062_ses-159--Sub-25-062--25-062-1--17july--NMDA_ophys.nwb    NMDA   21       NMDA-Normalized   0.000000
148       sub-25-063/sub-25-063_ses-160--Sub-25-063--25-063-1--17july--NMDA_ophys.nwb    NMDA   21       NMDA-Normalized   0.000000
111  sub-25-039-1/sub-25-039-1_ses-125--Sub-25-039-1--25-039-1--8-may--AMPA_ophys.nwb    AMPA   21       AMPA-Normalized   0.057100
97    sub-25-027-1/sub-25-027-1_ses-112--Sub-25-027--25-027-1--16-apr--AMPA_ophys.nwb    AMPA   21       AMPA-Normalized   0.057100
0                                          sub-24-006/sub-24-006_ses-25-014_ophys.nwb    GABA    8   GABA/Gly-normalized   4.713300
20     sub-24-006-1/sub-24-006-1_ses-19-Sub-24-006--3--24-006-1--12jan-GABA_ophys.nwb    GABA    1   GABA/Gly-normalized   4.713300
69     sub-24-042-2/sub-24-042-2_ses-59--Sub-24-042--24-043-1--31july--DHPG_image.nwb    DHPG   14       DHPG-normalized   9.524600
68     sub-24-042-1/sub-24-042-1_ses-59--Sub-24-042--24-042-1--31july--DHPG_image.nwb    DHPG   14       DHPG-Normalized   
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/tanmy-2026 && python - <<'EOF'
p='tanmy.py'; s=open(p).read()
s=s.replace('''    tiers = [
        (norm, 100),
        (lambda t: re.search(r"corrected", t, re.I) is not None, 100),''','''    tiers = [
        (lambda t: norm(t) and not re.search(r"area", t, re.I), 100),
        (lambda t: norm(t) and re.search(r"area", t, re.I), 100),
        (lambda t: re.search(r"corrected", t, re.I) is not None, 100),''')
s=s.replace('''    Tier 1: a Prism XY sheet named for the agonist and 'normalized' (or 'Norm'),
    including the '-area' copies, excluding the 'response only' windows, area-under-curve
    outputs, antagonist sheets and per-cell tables, of at least 100 frames. Tier 2: a
    bleach-corrected ROI average ('<agonist>-corrected'). Tier 3: any other single-trace
    sheet named for the agonist ('-original', 'only', the bare name), not an area window,
    a baseline fit or an average table. Tier 4: a tier 1 sheet of 20 to 99 frames (a
    window the authors cut).''','''    Tier 1: a Prism XY sheet named for the agonist and 'normalized' (or 'Norm'),
    excluding the 'response only' windows, area-under-curve outputs, antagonist sheets
    and per-cell tables, of at least 100 frames. Tier 2: the same named '...-area'.
    Tier 3: a bleach-corrected ROI average ('<agonist>-corrected'). Tier 4: any other
    single-trace sheet named for the agonist ('-original', 'only', the bare name), not an
    area window, a baseline fit or an average table. Tier 5: a tier 1 or 2 sheet of 20
    to 99 frames (a window the authors cut).''')
open(p,'w').write(s)
EOF
cd $TMPDIR && . venv/bin/activate && python dev7.py >/dev/null && python - <<'EOF'
import pandas as pd, numpy as np
B=pd.read_pickle('B.pkl')
print(B.source.value_counts())
d=B[B.hash.duplicated(keep=False)].sort_values('hash')
print(d[['path','agonist','age','sheet','amp_first']].to_string())
EOF
```

```
source
prism tier 1           165
prism tier 4            11
prism tier 5             5
prism tier 3             4
prism tier 2             3
excel mean of cells      1
Name: count, dtype: int64
                                                                                 path agonist  age                 sheet  amp_first
61         sub-24-033/sub-24-033_ses-50--Sub-24-033--24-033-1--21-jun--AMPA_ophys.nwb    AMPA    8       AMPA-Normalized  22.602900
129   sub-25-053-2/sub-25-053-2_ses-143--Sub-25-053--25-053-3--25-jun--AMPA_ophys.nwb    AMPA   14  AMPA Normalized-area  22.602900
124   sub-25-049-1/sub-25-049-1_ses-139--Sub-25-049--25-049-1--29-may--AMPA_ophys.nwb    AMPA   21  AMPA Normalized-area  22.602900
157   sub-25-066-2/sub-25-066-2_ses-163--Sub-25-066--25-066-3--29july--NMDA_ophys.nwb    NMDA   22       NMDA-Normalized   0.000000
82      sub-24-052-1/sub-24-052-1_ses-71--Sub-24-052--24-052-3--24oct--NMDA_ophys.nwb    NMDA   21       NMDA-Normalized   0.000000
150       sub-25-062/sub-25-062_ses-159--Sub-25-062--25-062-1--17july--NMDA_ophys.nwb    NMDA   21       NMDA-Normalized   0.000000
148       sub-25-063/sub-25-063_ses-160--Sub-25-063--25-063-1--17july--NMDA_ophys.nwb    NMDA   21       NMDA-Normalized   0.000000
111  sub-25-039-1/sub-25-039-1_ses-125--Sub-25-039-1--25-039-1--8-may--AMPA_ophys.nwb    AMPA   21       AMPA-Normalized   0.057100
97    sub-25-027-1/sub-25-027-1_ses-112--Sub-25-027--25-027-1--16-apr--AMPA_ophys.nwb    AMPA   21       AMPA-Normalized   0.057100
0                                          sub-24-006/sub-24-006_ses-25-014_ophys.nwb    GABA    8   GABA/Gly-normalized   4.713300
20     sub-24-006-1/sub-24-006-1_ses-19-Sub-24-006--3--24-006-1--12jan-GABA_ophys.nwb    GABA    1   GABA/Gly-normalized   4.713300
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Sat Dec 12 09:02:17 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/mknb.py",
 "content": "\"\"\"Build an .ipynb from a percent-format script: '# %% [markdown]' and '# %% tags=a,b'.\"\"\"\nimport json, sys, re\nsrc = open(sys.argv[1]).read()\ncells = []\nfor block in re.split(r\"^# %%\", src, flags=re.M)[1:]:\n    head, _, body = block.partition(\"\\n\")\n    body = body.strip(\"\\n\")\n    if head.strip().startswith(\"[markdown]\"):\n        text = \"\\n\".join(l[2:] if l.startswith(\"# \") else l.lstrip(\"#\") for l in body.split(\"\\n\"))\n        cells.append({\"cell_type\": \"markdown\", \"metadata\": {}, \"source\": text.splitlines(True)})\n    else:\n        m = re.search(r\"tags=(\\S+)\", head)\n        meta = {\"tags\": m.group(1).split(\",\")} if m else {}\n        cells.append({\"cell_type\": \"code\", \"metadata\": meta, \"execution_count\": None, \"outputs\": [],\n                      \"source\": body.splitlines(True)})\nnb = {\"cells\": cells, \"metadata\": {\"kernelspec\": {\"display_name\": \"Python 3\", \"language\": \"python\", \"name\": \"python3\"},\n      \"language_info\": {\"name\": \"python\"}}, \"nbformat\": 4, \"nbformat_minor\": 5}\njson.dump(nb, open(sys.argv[2], \"w\"), indent=1)\nprint(len(cells), \"cells\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/mknb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "entries/tanmy-2026/nb_src.py",
 "content": "# %% [markdown]\n# # Reproducing Tanmy, Wang & Lu (2026) from dandiset 002058\n#\n# **Paper.** Tanmy TA, Wang Y, Lu Y (2026). Development of calcium signaling in postsynaptic\n# neurons of the medial nucleus of the trapezoid body in the mouse. *J Assoc Res Otolaryngol*.\n# [doi:10.1007/s10162-026-01066-8](https://doi.org/10.1007/s10162-026-01066-8). The claims file\n# (`claims/tanmy-2026.yaml`) was written from the open access version of record (Europe PMC,\n# PMC13679670), main text, Methods, legends and Tables 1 to 3; the paper has no supplement and\n# no code.\n#\n# **Dandiset.** [DANDI:002058](https://dandiarchive.org/dandiset/002058/0.261204.1934), version\n# 0.261204.1934. The paper cites no version (its data statement says the data are available on\n# request). This is the only published version and the newest; the draft lists the same 251\n# assets with the same total size.\n#\n# **What the dandiset holds.** 241 imaging files, one per slice recording: the raw GCaMP6f movie\n# (no ROIs, no segmentation, no fluorescence traces, no drug or stimulus times) and, under\n# `/scratch`, the authors' own analysis files: the Excel workbook of the ImageJ Time Series\n# Analyzer output and the GraphPad Prism project in which the ROI-averaged trace was normalized and\n# its area computed. The agonist is named in the file name; stimulation sessions are recognised by\n# their Prism sheets (\"Normalized 10 Hz\" and so on). Ten further files hold whole-cell current-clamp\n# recordings (AxoGraph) with no labels for stimulation frequency, agonist or cell.\n#\n# **How the measures are made.** The ROIs the paper drew are not in the files, so the movies cannot\n# be measured as the paper did. Every measure here is computed from the authors' ROI-averaged traces\n# in the Prism projects (the normalized trace of the agonist; for stimulation, the authors'\n# response window at each frequency), read and measured by `tanmy.py`.\n#\n# | Claim | Tested here |\n# |---|---|\n# | table1-percent-change-consistent | tested (example ROIs searched for) |\n# | fig1h-ap5-blocks-nmda | tested |\n# | fig1j-nmda-amplitude, fig1k-nmda-area | tested |\n# | fig1-nmda-p7-p14-area-not-amplitude | tested |\n# | fig2b-dnqx-blocks-ampa | tested |\n# | fig2d-ampa-amplitude, fig2e-ampa-area, fig2-ampa-pairwise, fig2-ampa-residual-p21 | tested |\n# | fig3b-mglur-antagonists-block-dhpg | blocked: no file is labelled as DHPG with LY367385 and MPEP |\n# | fig3d-dhpg-amplitude, fig3e-dhpg-area, fig3-dhpg-p7-to-p14 | tested |\n# | fig4-relative-contributions, ampa-declines-less-than-nmda-dhpg | tested |\n# | fig5b-ap-probability-no-age-difference, fig5-ap-probability-bimodal | blocked: electrophysiology without stimulus labels |\n# | fig5c-frequency-dependence, table3-synaptic-10hz, -50hz, -100hz, fig5-synaptic-developmental-decline | tested |\n# | fig6-gaba-glycine-neonatal, fig6de-gaba-glycine-regression | tested |\n# | agonist-spike-probability | blocked: electrophysiology without agonist labels |\n\n# %%\nimport re\nimport time\nimport warnings\n\nimport numpy as np\nimport pandas as pd\nfrom scipy import stats\n\nimport tanmy\n\npd.set_option(\"display.width\", 220)\npd.set_option(\"display.max_columns\", 40)\npd.set_option(\"display.max_rows\", 300)\nwarnings.filterwarnings(\"ignore\", category=RuntimeWarning)\n\nstarted = time.time()\nassets = tanmy.list_assets()\nrecs = tanmy.load_all(assets)\nprint(f\"streamed metadata and /scratch of {len(recs)} files from dandiset {tanmy.DANDISET} \"\n      f\"version {tanmy.VERSION} in {time.time() - started:.0f} s\")\n\n# %% [markdown]\n# ## Data check\n\n# %% tags=sanity\ninfo = pd.DataFrame([{\n    \"path\": r[\"path\"], \"subject_id\": r[\"subject_id\"], \"kind\": tanmy.kind_of(r), \"age\": tanmy.age_days(r),\n    \"n_excel\": len(r[\"excel\"]), \"n_prism\": len(r[\"prism\"]),\n    \"movie_frames\": [v[0] for k, v in r[\"acquisition\"].items() if k.startswith(\"movie\") and v],\n    \"n_ephys_series\": sum(k.startswith(\"file_\") for k in r[\"acquisition\"])} for r in recs])\ninfo[\"group\"] = info.age.map(tanmy.AGE_GROUP)\nprint(\"Files by kind:\")\nprint(info.kind.value_counts().to_string())\nprint(\"\\nFiles by kind and age in days (from the NWB subject age):\")\nprint(pd.crosstab(info.kind, info.age).to_string())\nprint(\"\\nFiles without a Prism project:\", info[info.n_prism == 0].path.tolist()[:20])\nprint(\"Files without an Excel workbook:\", info[(info.n_excel == 0) & (info.kind != \"ephys\")].path.tolist())\nprint(\"\\nPaper, Table 2 animals P7/P14/P21: NMDA 22/23/16, AMPA 19/21/22, DHPG 16/16/12; \"\n      \"Table 3: 20/18/16; Fig. 6: P1 6, P2 6, P3 8, P7 5; Fig. 5B cells 29/20/16.\")\nprint(\"Ages outside the paper's groups (P7-8, P14-15, P21-22) among the bath files of the glutamate agonists:\")\nprint(info[info.kind.isin([\"NMDA\", \"AMPA\", \"DHPG\"]) & info.group.isna()][[\"path\", \"age\"]].to_string(index=False))\n\nB_all = tanmy.bath_table(recs)\nS_all = tanmy.stim_table(recs)\nprint(\"\\nBath traces by the sheet tier they were read from (tanmy.pick_bath_sheet):\")\nprint(B_all.source.value_counts().to_string())\nprint(\"Frame interval of the bath traces (min):\", B_all.dt_min.round(4).value_counts().to_dict(),\n      \"; Methods: 3 s = 0.05 min.\")\nprint(\"Stimulation windows by source:\", S_all.groupby([\"freq\", \"source\"]).size().to_dict())\nprint(\"Stimulation sheet frame interval (min):\",\n      sorted({round(float(np.median(np.diff(tanmy.trace_of(s, tanmy.FRAME_MIN_STIM)[0]))), 4)\n              for r in recs if tanmy.kind_of(r) == \"stim\" for v in tanmy.pick_stim_sheets(r).values() for s in v\n              if len(tanmy.trace_of(s, tanmy.FRAME_MIN_STIM)[0]) > 2}),\n      \"; Methods: 1 frame/s = 0.0167 min.\")\nmf = info[info.kind.isin(tanmy.AGONISTS)].set_index(\"path\").movie_frames\nlens = B_all.set_index(\"path\").frames\ncmp = pd.DataFrame({\"movie_frames\": mf.reindex(lens.index), \"trace_frames\": lens})\ncmp[\"match\"] = [tf in (m or []) for m, tf in zip(cmp.movie_frames, cmp.trace_frames)]\nprint(\"\\nBath files whose trace length equals the frame count of a movie in the same file:\",\n      int(cmp.match.sum()), \"of\", len(cmp), \"; files with no movie:\", int((cmp.movie_frames.str.len() == 0).sum()))\nprint(\"Movie frame counts in bath files:\", pd.Series([m for v in mf for m in v]).value_counts().to_dict())\nprint(\"\\nAmplitude (%, first-frame baseline) range:\", B_all.amp_first.min().round(2), \"to\", B_all.amp_first.max().round(2))\nprint(\"NWB notes: 'File/sweep/movie time axes are local; cross-file synchronization is unspecified.'\")\n\n# %% [markdown]\n# Checks of the description against the data:\n#\n# - The frame interval of the authors' traces is 0.05 min (3 s) for bath application and 1/60 min\n#   (1 s) for stimulation, as the Methods state.\n# - The counts of files per agonist and age are close to the paper's N but not equal (shown per claim).\n# - No file records when a drug was applied or a stimulus train delivered, so the clock of the drug\n#   and stimulus events relative to the imaging could not be established for any session; the\n#   response is located from the trace itself (the peak) and the authors' cut windows.\n# - Whether each trace belongs to the movie in its file can be checked only through the trace\n#   length; the movie pixels were not measured (no ROIs).\n\n# %% tags=finding-duplicate-traces\ndups = B_all[B_all.hash.duplicated(keep=False)].sort_values([\"hash\", \"path\"])\nfor h, g in dups.groupby(\"hash\"):\n    print(f\"identical normalized trace in {len(g)} files (first 60 frames equal to 3 decimals):\")\n    for _, r in g.iterrows():\n        print(f\"   {r.path:95s} {r.agonist:5s} P{r.age:<3d} sheet '{r.sheet}'  amplitude {r.amp_first:.2f}%\")\n    i, j = g.index[0], g.index[1]\n    n = min(len(B_all.y[i]), len(B_all.y[j]))\n    print(\"   max abs difference over the common length:\", float(np.max(np.abs(B_all.y[i][:n] - B_all.y[j][:n]))))\n\n# %% tags=finding-stim-duplicate-windows\nsd = S_all[S_all.hash.duplicated(keep=False)].sort_values([\"hash\", \"path\"])\nprint(\"stimulation response windows shared by more than one file:\", sd.hash.nunique(),\n      \"windows, in\", sd.path.nunique(), \"of\", S_all.path.nunique(), \"stimulation files\")\nfor h, g in list(sd.groupby(\"hash\"))[:12]:\n    print(f\"  {g.freq.iloc[0]:>3d} Hz amplitude {g.amp.iloc[0]:.3f}:\",\n          [f\"{p.split('/')[0]} (P{a})\" for p, a in zip(g.path, g.age)])\n\n# %% tags=finding-subject-ids\nrows = []\nfor r in recs:\n    m = re.search(r\"Sub-(\\d\\d-\\d{3})\", r[\"path\"])\n    rows.append({\"path\": r[\"path\"], \"subject_id\": r[\"subject_id\"], \"folder_subject\": m.group(1) if m else None,\n                 \"dob\": (r[\"dob\"] or \"\")[:10], \"session_start\": r[\"session_start\"][:10], \"age\": r[\"age\"]})\nids = pd.DataFrame(rows)\nbad = ids[ids.folder_subject.notna() & ~ids.apply(lambda r: str(r.subject_id).startswith(str(r.folder_subject)), axis=1)]\nprint(\"files whose subject_id does not start with the animal named in the authors' folder name:\")\nprint(bad.to_string(index=False))\nmulti = ids.groupby(\"subject_id\").dob.nunique()\nprint(\"\\nsubject_ids with more than one date of birth:\")\nprint(ids[ids.subject_id.isin(multi[multi > 1].index)].sort_values(\"subject_id\").to_string(index=False))\nneg = ids[pd.to_datetime(ids.dob, errors=\"coerce\") > pd.to_datetime(ids.session_start, errors=\"coerce\")]\nprint(\"\\nfiles whose date of birth is after the session:\", neg.to_string(index=False))\n\n# %% tags=finding-prism-template-sheets\nfrom collections import defaultdict\nseen = defaultdict(set)\nfor r in recs:\n    for _, b in r[\"prism\"]:\n        for s in tanmy.parse_prism(b)[0]:\n            a = s[\"arr\"]\n            if a.shape[0] > 20 and a.shape[1] > 1:\n                seen[(s[\"title\"], tanmy.trace_hash(np.nan_to_num(a[:, 1])))].add(r[\"path\"].split(\"/\")[0])\nshared = sorted(((t, len(v)) for (t, h), v in seen.items() if len(v) >= 4), key=lambda x: -x[1])\nprint(\"Prism data sheets present, identical, in 4 or more subjects' projects (title, number of subjects):\")\nfor t, n in shared[:15]:\n    print(f\"   {t!r}: {n}\")\n\n# %% tags=finding-ephys-unlabelled\nep = [r for r in recs if tanmy.kind_of(r) == \"ephys\"]\nfor r in ep:\n    names = [s[\"original_name\"] for s in r[\"source_files\"]]\n    cells = sorted({n.split(\" \")[0] for n in names})\n    print(f\"{r['path']:60s} age {r['age']:5s} files {len(names):3d} cell prefixes {len(cells):3d}\")\nprint(\"\\nTotal cell prefixes (one per recorded cell, from AxoGraph file names):\",\n      sum(len({s['original_name'].split(' ')[0] for s in r['source_files']}) for r in ep))\nr0 = ep[0]\ndesc = {k: v for k, v in list(r0[\"acquisition\"].items())[:2]}\nprint(\"example series:\", desc, \"; no stimulus series, no stimulation frequency, agonist or cell label is stored.\")\n\n# %% [markdown]\n# ## Analysis tables\n#\n# Each bath file is one slice. The paper used \"only one slice per animal to report one data point\n# for each drug (N = number of animals)\" (Methods, Drugs). Readings of the unit (claims file, D4,\n# and protocol, count each recording once):\n#\n# - **dedup** (main): each recording once. Where the same trace is filed under different labels\n#   (agonist or age group), it is dropped from both, since the data cannot say which label is right;\n#   where it is filed twice under the same label, it is kept once.\n# - **deposited**: every file as deposited.\n# - **subject mean**: dedup, then the mean over files of the same DANDI subject_id and agonist.\n#\n# Age groups follow the Methods (P7-8, P14-15, P21-22); the files aged P13 are outside them and are\n# shown as a variant counted in P14.\n\n# %%\ndef dedup(df, label_cols):\n    keep = []\n    for h, g in df.groupby(\"hash\", sort=False):\n        if len(g) == 1:\n            keep.append(g.index[0])\n        elif len(g[label_cols].drop_duplicates()) == 1:\n            keep.append(g.index[0])\n    return df.loc[sorted(keep)]\n\nB_dep = B_all.copy()\nB_ded = dedup(B_all, [\"agonist\", \"group\"])\nB_sub = (B_ded.groupby([\"subject_id\", \"agonist\", \"group\"], as_index=False)\n         .mean(numeric_only=True))\nB_p13 = B_ded.copy()\nB_p13.loc[B_p13.age == 13, \"group\"] = \"P14\"\nUNITS = {\"dedup\": B_ded, \"deposited\": B_dep, \"subject mean\": B_sub, \"dedup, P13 in P14\": B_p13}\nfor k, v in UNITS.items():\n    print(f\"{k:18s}\", {a: v[v.agonist == a].groupby(\"group\").size().reindex([\"P7\", \"P14\", \"P21\"]).fillna(0).astype(int).tolist()\n                         for a in [\"NMDA\", \"AMPA\", \"DHPG\"]})\nprint(\"dropped by dedup:\", sorted(set(B_dep.path) - set(B_ded.path)))\n\nAMP = {\"D1a first frame\": \"amp_first\", \"D1b mean of first 10 frames\": \"amp_pre\"}\nAREA = {f\"D1{b[0]} D2{e[0]} {u}\": f\"area_{bn}_{en}_{u}\"\n        for b, bn in ((\"a\", \"first\"), (\"b\", \"pre\")) for e, en in ((\"a\", \"cross\"), (\"b\", \"sd\"))\n        for u in (\"pct_min\", \"pct_s\", \"pct_frame\", \"frac_s\")}\n\ndef group_arrays(df, agonist, col, order=(\"P7\", \"P14\", \"P21\")):\n    d = df[df.agonist == agonist]\n    return [d[d.group == g][col].dropna().values for g in order]\n\ndef table_means(agonist, col, units=UNITS):\n    out = []\n    for un, df in units.items():\n        gs = group_arrays(df, agonist, col)\n        om = tanmy.omnibus(gs)\n        out.append({\"unit\": un, **{f\"{g} mean\": np.mean(a) for g, a in zip((\"P7\", \"P14\", \"P21\"), gs)},\n                    **{f\"{g} sem\": stats.sem(a) for g, a in zip((\"P7\", \"P14\", \"P21\"), gs)},\n                    **{f\"{g} n\": len(a) for g, a in zip((\"P7\", \"P14\", \"P21\"), gs)},\n                    \"KS normal\": om[\"normal\"], \"ANOVA p\": om[\"anova_p\"], \"Kruskal p\": om[\"kruskal_p\"],\n                    \"omnibus\": om[\"test\"], \"p\": om[\"p\"]})\n    return pd.DataFrame(out)\n\ndef judge(row, expected, tol):\n    means = [row[\"P7 mean\"], row[\"P14 mean\"], row[\"P21 mean\"]]\n    within = [abs(m - e) <= t for m, e, t in zip(means, expected, tol)]\n    return within\n\ndef show_claim(agonist, colmap, expected, tol, label):\n    res = []\n    for rn, col in colmap.items():\n        t = table_means(agonist, col)\n        t.insert(0, \"reading\", rn)\n        t[\"within\"] = [judge(r, expected, tol) for _, r in t.iterrows()]\n        t[\"order P7>P14>P21\"] = (t[\"P7 mean\"] > t[\"P14 mean\"]) & (t[\"P14 mean\"] > t[\"P21 mean\"])\n        res.append(t)\n    res = pd.concat(res, ignore_index=True)\n    print(f\"{label}: expected {expected} +/- {tol}\")\n    cols = [\"reading\", \"unit\", \"P7 mean\", \"P7 sem\", \"P7 n\", \"P14 mean\", \"P14 sem\", \"P14 n\", \"P21 mean\", \"P21 sem\",\n            \"P21 n\", \"omnibus\", \"p\", \"ANOVA p\", \"Kruskal p\", \"within\", \"order P7>P14>P21\"]\n    print(res[cols].round(4).to_string(index=False))\n    return res\n\n# %% [markdown]\n# ## table1-percent-change-consistent\n#\n# > In example ROIs, raw baseline fluorescence varies substantially across individual MNTB neurons,\n# > but the percent change to the same agonist is similar across them (averages 61.3% for NMDA over 8\n# > cells, 19.9% for AMPA over 11 cells, 10.4% for DHPG over 9 cells).\n#\n# The example ROIs are searched for, as the criterion says, by agonist, cell count and mean raw\n# baseline (34526, 9957 and 8877 AU), among the per-cell columns of the authors' Excel workbooks\n# (`tanmy.excel_cells`). A file is taken as the example when it has the agonist, the cell count\n# (allowing one extra column, as some workbooks repeat a cell or add an average) and a mean\n# first-frame value within 5% of the Table 1 baseline.\n\n# %% tags=claim:table1-percent-change-consistent\nT1 = {\"NMDA\": (8, 34526, 61.3, 6.1), \"AMPA\": (11, 9957, 19.9, 2.0), \"DHPG\": (9, 8877, 10.4, 1.0)}\ncand_rows = []\nfor r in recs:\n    k = tanmy.kind_of(r)\n    if k not in T1:\n        continue\n    m = tanmy.excel_cells(r)\n    if m is None:\n        continue\n    n, base, _, _ = T1[k]\n    # columns repeated exactly are one cell\n    _, ui = np.unique(np.round(m[:5].T, 3), axis=0, return_index=True)\n    mu = m[:, sorted(ui)]\n    cand_rows.append({\"path\": r[\"path\"], \"agonist\": k, \"age\": tanmy.age_days(r), \"cells\": mu.shape[1],\n                      \"mean_first\": mu[0].mean(), \"m\": mu})\ncand = pd.DataFrame(cand_rows)\nfound = {}\nfor k, (n, base, exp, tol) in T1.items():\n    c = cand[(cand.agonist == k) & (cand.cells.between(n, n + 1)) & ((cand.mean_first / base - 1).abs() < 0.05)]\n    print(f\"{k}: candidates (cell count {n} or {n+1}, mean first frame within 5% of {base}):\",\n          c[[\"path\", \"age\", \"cells\", \"mean_first\"]].round(1).to_dict(\"records\"))\n    if len(c):\n        found[k] = c.iloc[0]\nfor k, c in found.items():\n    m = c.m\n    for rn, base_v in ((\"D1a first frame\", m[0]), (\"D1b mean of first 10 frames\", m[:10].mean(0))):\n        peak = m.max(0)\n        pc = (peak / base_v - 1) * 100\n        print(f\"\\n{k} {c.path} ({rn}): cells {m.shape[1]}\")\n        print(\"   baseline per cell:\", np.round(base_v).astype(int).tolist())\n        print(\"   % change per cell:\", np.round(pc, 1).tolist())\n        print(f\"   mean baseline {base_v.mean():.0f} +/- {stats.sem(base_v):.0f}; mean peak {peak.mean():.0f}; \"\n              f\"% change of the means {(peak.mean() / base_v.mean() - 1) * 100:.1f} (expected {T1[k][2]} +/- {T1[k][3]})\")\n        print(f\"   CV across cells: raw baseline {base_v.std(ddof=1) / base_v.mean():.3f}, % change {pc.std(ddof=1) / pc.mean():.3f}\")\nprint(\"\\nNot identified:\", [k for k in T1 if k not in found])\n\n# %% [markdown]\n# ## fig1h-ap5-blocks-nmda\n#\n# > The NMDAR antagonist AP5 (50 uM) almost completely abolishes NMDA-evoked Ca2+ transients, so the\n# > response is mediated by NMDARs.\n#\n# The recordings with AP5 are the four files whose names or Prism sheets name AP5 (30-min\n# recordings, as the Methods describe for agonist and antagonist). The files do not record when\n# AP5 or the second NMDA application arrived. The NMDA amplitude is the first-frame-baseline\n# amplitude of the NMDA trace; the amplitude under AP5 is measured in the authors' own AP5 window\n# (the sheet named for AP5 with \"response\", or \"New AP5\"): its maximum over its first value, in %\n# of that value. That the window is NMDA under AP5 is an assumption from its name.\n\n# %% tags=claim:fig1h-ap5-blocks-nmda\ndef window_amp(s, frame_min):\n    x, y = tanmy.trace_of(s, frame_min)\n    return float((np.max(y) - y[0]) / y[0] * 100), len(y), float(x[0]), float(x[-1])\n\nap5 = []\nfor r in recs:\n    sh = [s for _, b in r[\"prism\"] for s in tanmy.parse_prism(b)[0]]\n    ap = [s for s in sh if re.search(r\"AP5\", s[\"title\"]) and re.search(r\"response|new\", s[\"title\"], re.I)]\n    if tanmy.kind_of(r) != \"NMDA\" or not ap:\n        continue\n    nm = [s for s in sh if re.fullmatch(r\"(new )?nmda[- ]normali[sz]ed\", s[\"title\"].strip(), re.I)]\n    s_n = max(nm, key=lambda s: len(tanmy.trace_of(s, 0.05)[1]))\n    x, y = tanmy.trace_of(s_n, 0.05)\n    a_n = tanmy.amplitude(y, \"first\")\n    s_a = max(ap, key=lambda s: len(tanmy.trace_of(s, 0.05)[1]))\n    a_a, n_a, x0, x1 = window_amp(s_a, 0.05)\n    ap5.append({\"path\": r[\"path\"], \"age\": tanmy.age_days(r), \"NMDA sheet\": s_n[\"title\"], \"NMDA amp %\": a_n,\n                \"AP5 sheet\": s_a[\"title\"], \"AP5 window min\": f\"{x0:.2f}-{x1:.2f}\", \"AP5 amp %\": a_a,\n                \"ratio\": a_a / a_n})\nap5 = pd.DataFrame(ap5)\nap5[\"(a) < 0.5\"] = ap5.ratio < 0.5\nap5[\"(b) <= 0.2\"] = ap5.ratio <= 0.2\nprint(ap5.round(3).to_string(index=False))\nprint(\"\\nrecordings:\", len(ap5), \"; reading (a) met in\", int(ap5[\"(a) < 0.5\"].sum()), \"; reading (b) met in\", int(ap5[\"(b) <= 0.2\"].sum()))\n\n# %% [markdown]\n# ## fig1j-nmda-amplitude\n#\n# > NMDA-evoked Ca2+ peak amplitude declines with age, 32.7 +/- 4.0% at P7 (N = 22), 19.0 +/- 2.0% at\n# > P14 (N = 23) and 2.7 +/- 1.0% at P21 (N = 16), with an overall ANOVA p < 0.0001.\n\n# %% tags=claim:fig1j-nmda-amplitude\nr1j = show_claim(\"NMDA\", AMP, [32.7, 19.0, 2.7], [4.0, 2.0, 1.0], \"NMDA amplitude (%)\")\n\n# %% [markdown]\n# ## fig1k-nmda-area\n#\n# > The area of NMDA-evoked Ca2+ responses declines with age, 81.91 +/- 12.47 AU at P7, 36.68 +/- 6.23\n# > at P14 and 2.08 +/- 0.39 at P21, with an overall ANOVA p < 0.0001.\n#\n# Units (D3): the criterion takes the reading that brings the P7 mean within tolerance and uses it for\n# every area claim. The authors' Prism area analyses integrate the percent trace over minutes; that\n# reading, percent x minutes, is listed with the claims file's three.\n\n# %% tags=claim:fig1k-nmda-area\np7 = {rn: table_means(\"NMDA\", col).iloc[0][\"P7 mean\"] for rn, col in AREA.items()}\nprint(\"P7 NMDA area mean (dedup) under each reading:\")\nfor rn, v in p7.items():\n    print(f\"   {rn:28s} {v:10.2f}  within 81.91 +/- 12.47: {abs(v - 81.91) <= 12.47}\")\nunits_ok = sorted({rn.split()[-1] for rn, v in p7.items() if abs(v - 81.91) <= 12.47})\nprint(\"units readings that bring the P7 mean within tolerance:\", units_ok)\nUNIT = \"pct_min\" if \"pct_min\" in units_ok else (units_ok[0] if units_ok else \"pct_min\")\nAREA_U = {rn: col for rn, col in AREA.items() if rn.endswith(UNIT)}\nprint(\"units used for every area claim:\", UNIT)\nr1k = show_claim(\"NMDA\", AREA_U, [81.91, 36.68, 2.08], [12.47, 6.23, 0.39], \"NMDA area\")\n\n# %% [markdown]\n# ## fig1-nmda-p7-p14-area-not-amplitude\n#\n# > Between P7 and P14 the NMDA response area falls significantly, while the fall in peak amplitude is\n# > not significant.\n\n# %% tags=claim:fig1-nmda-p7-p14-area-not-amplitude\ndef pair_table(agonist, colmap, pairs, units=UNITS):\n    out = []\n    for rn, col in colmap.items():\n        for un, df in units.items():\n            gs = group_arrays(df, agonist, col)\n            for (i, j) in pairs:\n                d = np.mean(gs[i]) - np.mean(gs[j])\n                out.append({\"reading\": rn, \"unit\": un, \"pair\": f\"{('P7','P14','P21')[i]}-{('P7','P14','P21')[j]}\",\n                            \"diff of means\": d, \"Dunn p\": tanmy.dunn(gs, i, j), \"Tukey p\": tanmy.tukey(gs, i, j)})\n    return pd.DataFrame(out)\n\npa = pair_table(\"NMDA\", AMP, [(0, 1)])\npr = pair_table(\"NMDA\", AREA_U, [(0, 1)])\nprint(\"Amplitude, P7 against P14:\"); print(pa.round(4).to_string(index=False))\nprint(\"\\nArea, P7 against P14:\"); print(pr.round(4).to_string(index=False))\n\n# %% [markdown]\n# ## fig2b-dnqx-blocks-ampa\n#\n# > The AMPAR antagonist DNQX (50 uM) largely abolishes AMPA-evoked Ca2+ responses.\n#\n# The recordings with DNQX are the files with a Prism sheet \"DNQX-Normalized\" (the authors' window\n# after DNQX). The amplitude under DNQX is the window's maximum over its first value, in % of it; the\n# AMPA amplitude is that of the AMPA trace (first-frame baseline).\n\n# %% tags=claim:fig2b-dnqx-blocks-ampa\ndn = []\nfor r in recs:\n    sh = [s for _, b in r[\"prism\"] for s in tanmy.parse_prism(b)[0]]\n    dq = [s for s in sh if s[\"title\"].strip().lower() == \"dnqx-normalized\" and len(tanmy.trace_of(s, 0.05)[1]) > 5]\n    if tanmy.kind_of(r) != \"AMPA\" or not dq:\n        continue\n    row = B_all[B_all.path == r[\"path\"]].iloc[0]\n    a_d, n_d, x0, x1 = window_amp(dq[0], 0.05)\n    dn.append({\"path\": r[\"path\"], \"age\": row.age, \"AMPA sheet\": row.sheet, \"AMPA amp %\": row.amp_first,\n               \"DNQX window min\": f\"{x0:.2f}-{x1:.2f}\", \"DNQX amp %\": a_d, \"ratio\": a_d / row.amp_first,\n               \"DNQX hash\": tanmy.trace_hash(tanmy.trace_of(dq[0], 0.05)[1])})\ndn = pd.DataFrame(dn)\ndn[\"(a) < 0.5\"] = dn.ratio < 0.5\ndn[\"(b) <= 0.2\"] = dn.ratio <= 0.2\nprint(dn.round(3).to_string(index=False))\nprint(\"\\nrecordings:\", len(dn), \"; distinct DNQX windows:\", dn[\"DNQX hash\"].nunique(),\n      \"; reading (a) met in\", int(dn[\"(a) < 0.5\"].sum()), \"; reading (b) met in\", int(dn[\"(b) <= 0.2\"].sum()))\n\n# %% [markdown]\n# ## fig2d-ampa-amplitude\n#\n# > AMPA-evoked Ca2+ peak amplitude declines with age, 23.0 +/- 4.0% at P7 (N = 19), 18.6 +/- 2.0% at\n# > P14 (N = 21) and 9.1 +/- 2.0% at P21 (N = 22), with an overall ANOVA p = 0.0003.\n\n# %% tags=claim:fig2d-ampa-amplitude\nr2d = show_claim(\"AMPA\", AMP, [23.0, 18.6, 9.1], [4.0, 2.0, 2.0], \"AMPA amplitude (%)\")\n\n# %% [markdown]\n# ## fig2e-ampa-area\n#\n# > The area of AMPA-evoked Ca2+ responses declines with age, 42.68 +/- 9.89 AU at P7, 37.72 +/- 5.41\n# > at P14 and 11.49 +/- 3.63 at P21, with an overall ANOVA p = 0.0002.\n\n# %% tags=claim:fig2e-ampa-area\nr2e = show_claim(\"AMPA\", AREA_U, [42.68, 37.72, 11.49], [9.89, 5.41, 3.63], \"AMPA area\")\n\n# %% [markdown]\n# ## fig2-ampa-pairwise\n#\n# > AMPA-evoked amplitude and area fall significantly from P7 to P21 and from P14 to P21, while the\n# > decline in response magnitude from P7 to P14 is modest and not significant.\n\n# %% tags=claim:fig2-ampa-pairwise\npa2 = pair_table(\"AMPA\", AMP, [(0, 2), (1, 2), (0, 1)])\npr2 = pair_table(\"AMPA\", AREA_U, [(0, 2), (1, 2), (0, 1)])\nprint(\"Amplitude:\"); print(pa2.round(4).to_string(index=False))\nprint(\"\\nArea:\"); print(pr2.round(4).to_string(index=False))\n\n# %% [markdown]\n# ## fig2-ampa-residual-p21\n#\n# > At P21 a residual AMPA-evoked Ca2+ signal remains detectable, in contrast to the near absence of\n# > NMDA-evoked signals at that age.\n\n# %% tags=claim:fig2-ampa-residual-p21\nfrom statsmodels.stats.diagnostic import lilliefors\nfor un, df in UNITS.items():\n    for rn, col in AMP.items():\n        a = df[(df.agonist == \"AMPA\") & (df.group == \"P21\")][col].values\n        n = df[(df.agonist == \"NMDA\") & (df.group == \"P21\")][col].values\n        ksp = lilliefors(a, dist=\"norm\")[1]\n        p = stats.ttest_1samp(a, 0).pvalue if ksp > 0.05 else stats.wilcoxon(a).pvalue\n        print(f\"{un:18s} {rn:28s} P21 AMPA mean {a.mean():6.2f} (n {len(a)}), P21 NMDA mean {n.mean():6.2f} (n {len(n)}); \"\n              f\"KS p {ksp:.3f}; one-sample {'t' if ksp > 0.05 else 'Wilcoxon'} p = {p:.2e}\")\n\n# %% [markdown]\n# ## fig3b-mglur-antagonists-block-dhpg\n#\n# Blocked. No file name, Prism sheet or Excel workbook names LY367385 or MPEP, and the files record\n# no drug times (see the data check), so no recording can be identified as DHPG with the antagonists.\n\n# %% tags=claim:fig3b-mglur-antagonists-block-dhpg\nhits = [r[\"path\"] for r in recs if re.search(r\"LY36|MPEP\", r[\"path\"] + \" \".join(\n    s[\"title\"] for _, b in r[\"prism\"] for s in tanmy.parse_prism(b)[0]))]\nprint(\"files naming LY367385 or MPEP in their name or Prism sheets:\", hits)\nprint(\"DHPG files and their Prism sheet titles with 'only' (possible antagonist protocols):\",\n      [r[\"path\"] for r in recs if tanmy.kind_of(r) == \"DHPG\" and any(\"only\" in s[\"title\"].lower()\n       for _, b in r[\"prism\"] for s in tanmy.parse_prism(b)[0])])\n\n# %% [markdown]\n# ## fig3d-dhpg-amplitude\n#\n# > DHPG-evoked Ca2+ peak amplitude declines with age, 9.3 +/- 2.0% at P7 (N = 16), 7.3 +/- 1.0% at P14\n# > (N = 16) and 1.7 +/- 0.4% at P21 (N = 12), with an overall ANOVA p < 0.0001.\n\n# %% tags=claim:fig3d-dhpg-amplitude\nr3d = show_claim(\"DHPG\", AMP, [9.3, 7.3, 1.7], [2.0, 1.0, 0.4], \"DHPG amplitude (%)\")\n\n# %% [markdown]\n# ## fig3e-dhpg-area\n#\n# > The area of DHPG-evoked Ca2+ responses declines with age, 21.48 +/- 2.75 AU at P7, 15.90 +/- 2.40\n# > at P14 and 1.30 +/- 0.26 at P21, with an overall ANOVA p < 0.0001.\n\n# %% tags=claim:fig3e-dhpg-area\nr3e = show_claim(\"DHPG\", AREA_U, [21.48, 15.90, 1.30], [2.75, 2.40, 0.26], \"DHPG area\")\n\n# %% [markdown]\n# ## fig3-dhpg-p7-to-p14\n#\n# > Both DHPG amplitude and area decline from P7 to P14, and responses are nearly absent at P21.\n\n# %% tags=claim:fig3-dhpg-p7-to-p14\nfor lab, res in ((\"amplitude\", r3d), (\"area\", r3e)):\n    for _, r in res.iterrows():\n        print(f\"{lab:9s} {r.reading:28s} {r.unit:18s} P7 {r['P7 mean']:7.2f} P14 {r['P14 mean']:7.2f} \"\n              f\"P21 {r['P21 mean']:6.2f}; P14 < P7: {r['P14 mean'] < r['P7 mean']}; \"\n              f\"P21/P7 = {r['P21 mean'] / r['P7 mean']:.3f} (< 0.25: {r['P21 mean'] / r['P7 mean'] < 0.25})\")\nprint(\"\\nP7 against P14 post hoc:\")\nprint(pd.concat([pair_table(\"DHPG\", AMP, [(0, 1)]).assign(measure=\"amplitude\"),\n                 pair_table(\"DHPG\", AREA_U, [(0, 1)]).assign(measure=\"area\")]).round(4).to_string(index=False))\n\n# %% [markdown]\n# ## fig4-relative-contributions\n#\n# > Across receptor types, NMDA gives the strongest Ca2+ response at P7, NMDA and AMPA responses become\n# > comparable at P14, AMPA responses are the largest at P21, and DHPG gives the smallest response at\n# > all three ages, for both amplitude and area.\n\n# %% tags=claim:fig4-relative-contributions\ndef fig4(df, col):\n    rows = []\n    for g in (\"P7\", \"P14\", \"P21\"):\n        d = df[df.group == g]\n        m = d.groupby(\"agonist\")[col].mean()\n        s = d.groupby(\"agonist\")[col].sem()\n        gs = [d[d.agonist == a][col].values for a in (\"NMDA\", \"AMPA\", \"DHPG\")]\n        rows.append({\"group\": g, **{f\"{a} mean\": m[a] for a in (\"NMDA\", \"AMPA\", \"DHPG\")},\n                     **{f\"{a} sem\": s[a] for a in (\"NMDA\", \"AMPA\", \"DHPG\")}, \"within-age omnibus p\": tanmy.omnibus(gs)[\"p\"]})\n    t = pd.DataFrame(rows).set_index(\"group\")\n    checks = {\n        \"P7 NMDA largest\": t.loc[\"P7\", \"NMDA mean\"] > max(t.loc[\"P7\", \"AMPA mean\"], t.loc[\"P7\", \"DHPG mean\"]),\n        \"P14 NMDA and AMPA within each other's SEM\": abs(t.loc[\"P14\", \"NMDA mean\"] - t.loc[\"P14\", \"AMPA mean\"])\n            <= min(t.loc[\"P14\", \"NMDA sem\"], t.loc[\"P14\", \"AMPA sem\"]),\n        \"P21 AMPA largest\": t.loc[\"P21\", \"AMPA mean\"] > max(t.loc[\"P21\", \"NMDA mean\"], t.loc[\"P21\", \"DHPG mean\"]),\n        \"DHPG smallest at every age\": all(t.loc[g, \"DHPG mean\"] < min(t.loc[g, \"NMDA mean\"], t.loc[g, \"AMPA mean\"]) for g in t.index),\n    }\n    return t, checks\n\nfor un, df in UNITS.items():\n    for lab, cmap in ((\"amplitude\", AMP), (\"area\", AREA_U)):\n        for rn, col in cmap.items():\n            t, ch = fig4(df, col)\n            print(f\"--- {un} / {lab} / {rn}\")\n            print(t.round(3).to_string())\n            print(\"   \", ch)\n\n# %% [markdown]\n# ## ampa-declines-less-than-nmda-dhpg\n#\n# > After hearing onset NMDA- and DHPG-evoked Ca2+ signaling declines markedly, while AMPA-evoked\n# > signaling declines much less and remains relatively strong at P21.\n\n# %% tags=claim:ampa-declines-less-than-nmda-dhpg\nfor un, df in UNITS.items():\n    for lab, cmap in ((\"amplitude\", AMP), (\"area\", AREA_U)):\n        for rn, col in cmap.items():\n            rat = {a: df[(df.agonist == a) & (df.group == \"P21\")][col].mean() / df[(df.agonist == a) & (df.group == \"P7\")][col].mean()\n                   for a in (\"NMDA\", \"AMPA\", \"DHPG\")}\n            print(f\"{un:18s} {lab:9s} {rn:28s} P21/P7: \" + \", \".join(f\"{a} {v:.3f}\" for a, v in rat.items())\n                  + f\"; AMPA largest: {rat['AMPA'] > max(rat['NMDA'], rat['DHPG'])}\")\nprint(\"\\nDerived from Table 2 (amplitude): NMDA 0.083 +/- 0.0083, AMPA 0.40 +/- 0.040, DHPG 0.18 +/- 0.018; \"\n      \"area: NMDA 0.025, AMPA 0.27, DHPG 0.061.\")\n\n# %% [markdown]\n# ## Synaptic stimulation\n#\n# Per stimulation file and frequency, the authors' response window (\"Response Normalized <f> Hz\")\n# gives the amplitude (maximum over the window's first value, in % points of the normalized trace)\n# and the area (% x min above that value), as the authors' Prism area analyses of those windows\n# set their baseline to the first value. Files without a window use their full \"Normalized <f> Hz\"\n# trace with the first-frame baseline (D1a). The amplitude reading of the Results (\"normalized to\n# the peak amplitude of electrically evoked Ca2+ responses\") is read as the Methods' normalized\n# amplitude (reading a of the criterion); the files document no other normalization (reading b).\n#\n# Units: dedup (each window once: a window filed under more than one animal is dropped from all of\n# them, since the data cannot say whose it is), deposited (every file), and subject mean.\n\n# %%\nS_dep = S_all.copy()\nS_ded = S_all[~S_all.hash.duplicated(keep=False)]\nS_sub = S_ded.groupby([\"subject_id\", \"group\", \"freq\"], as_index=False).mean(numeric_only=True)\nS_UNITS = {\"dedup\": S_ded, \"deposited\": S_dep, \"subject mean\": S_sub}\nfor un, df in S_UNITS.items():\n    print(f\"{un:14s}\", {f: df[df.freq == f].groupby(\"group\").size().reindex([\"P7\", \"P14\", \"P21\"]).fillna(0).astype(int).tolist()\n                         for f in (10, 50, 100)})\n\nT3 = {10: ([2.7, 2.4, 8.0], [0.4, 0.2, 0.2], [0.34, 0.25, 0.25], [0.06, 0.03, 0.05], (True, False)),\n      50: ([9.7, 6.5, 2.7], [2.0, 1.0, 0.4], [1.99, 1.34, 1.07], [0.42, 0.18, 0.12], (True, False)),\n      100: ([14.6, 12.6, 10.7], [2.0, 2.0, 2.0], [1.38, 1.07, 0.44], [0.13, 0.10, 0.07], (False, True))}\n\ndef stim_claim(f):\n    ea, ta, er, tr, sig = T3[f]\n    out = []\n    for un, df in S_UNITS.items():\n        d = df[df.freq == f]\n        for meas, e, t, s in ((\"amp\", ea, ta, sig[0]), (\"area\", er, tr, sig[1])):\n            gs = [d[d.group == g][meas].values for g in (\"P7\", \"P14\", \"P21\")]\n            om = tanmy.omnibus(gs)\n            ms = [np.mean(g) for g in gs]\n            out.append({\"unit\": un, \"measure\": meas, **{f\"{g} mean\": m for g, m in zip((\"P7\", \"P14\", \"P21\"), ms)},\n                        **{f\"{g} sem\": stats.sem(x) for g, x in zip((\"P7\", \"P14\", \"P21\"), gs)},\n                        **{f\"{g} n\": len(x) for g, x in zip((\"P7\", \"P14\", \"P21\"), gs)},\n                        \"omnibus\": om[\"test\"], \"p\": om[\"p\"], \"ANOVA p\": om[\"anova_p\"], \"Kruskal p\": om[\"kruskal_p\"],\n                        \"paper significant\": s, \"significance agrees\": (om[\"p\"] < 0.05) == s,\n                        \"within\": [abs(m - x) <= tt for m, x, tt in zip(ms, e, t)]})\n    t = pd.DataFrame(out)\n    print(t.round(4).to_string(index=False))\n    if f == 10:\n        for un, df in S_UNITS.items():\n            p21 = df[(df.freq == 10) & (df.group == \"P21\")][\"amp\"].mean()\n            print(f\"{un}: 10 Hz P21 amplitude {p21:.2f}; reading (a) 8.0 +/- 0.2: {abs(p21 - 8.0) <= 0.2}; \"\n                  f\"reading (b) 0.8 +/- 0.2: {abs(p21 - 0.8) <= 0.2}\")\n    return t\n\n# %% [markdown]\n# ## table3-synaptic-10hz\n#\n# > At 10 Hz stimulation the Ca2+ amplitude is 2.7 +/- 0.4% at P7 (N = 20), 2.4 +/- 0.2% at P14 (N = 18)\n# > and 8.0 +/- 0.2% at P21 (N = 15), ANOVA p < 0.0001; the area is 0.34 +/- 0.06, 0.25 +/- 0.03 and\n# > 0.25 +/- 0.05 AU, ANOVA p = 0.7346.\n\n# %% tags=claim:table3-synaptic-10hz\nt10 = stim_claim(10)\n\n# %% [markdown]\n# ## table3-synaptic-50hz\n#\n# > At 50 Hz stimulation the Ca2+ amplitude is 9.7 +/- 2.0% at P7 (N = 20), 6.5 +/- 1.0% at P14 (N = 18)\n# > and 2.7 +/- 0.4% at P21 (N = 16), ANOVA p = 0.0023; the area is 1.99 +/- 0.42, 1.34 +/- 0.18 and\n# > 1.07 +/- 0.12 AU, ANOVA p = 0.3324.\n\n# %% tags=claim:table3-synaptic-50hz\nt50 = stim_claim(50)\n\n# %% [markdown]\n# ## table3-synaptic-100hz\n#\n# > At 100 Hz stimulation the Ca2+ amplitude is 14.6 +/- 2.0% at P7 (N = 20), 12.6 +/- 2.0% at P14\n# > (N = 18) and 10.7 +/- 2.0% at P21 (N = 16), ANOVA p = 0.3653; the area is 1.38 +/- 0.13, 1.07 +/-\n# > 0.10 and 0.44 +/- 0.07 AU, ANOVA p < 0.0001.\n\n# %% tags=claim:table3-synaptic-100hz\nt100 = stim_claim(100)\n\n# %% [markdown]\n# ## fig5c-frequency-dependence\n#\n# > Synaptically evoked Ca2+ responses increase with stimulation frequency, and in most cases appear to\n# > saturate at 50 Hz.\n\n# %% tags=claim:fig5c-frequency-dependence\nfor un, df in S_UNITS.items():\n    w = df.pivot_table(index=[\"subject_id\", \"group\"] if un == \"subject mean\" else [\"path\", \"group\"],\n                       columns=\"freq\", values=\"amp\").dropna()\n    for g in ([\"P7\"], [\"P7\", \"P14\", \"P21\"]):\n        d = w[w.index.get_level_values(\"group\").isin(g)]\n        m = d.mean()\n        sat_a = (d[100] <= d[50]).mean()\n        sat_b = ((d[100] - d[50]) < (d[50] - d[10])).mean()\n        print(f\"{un:14s} {'+'.join(g):11s} n {len(d):3d}; mean amp 10/50/100 Hz {m[10]:.2f}/{m[50]:.2f}/{m[100]:.2f}; \"\n              f\"rise 10->50 {m[50] > m[10]}, 10->100 {m[100] > m[10]}; (a) 100<=50 in {sat_a:.2f}; (b) smaller second step in {sat_b:.2f}\")\n\n# %% [markdown]\n# ## fig5-synaptic-developmental-decline\n#\n# > Regardless of stimulation frequency, synaptically evoked Ca2+ responses are strongest at P7, reduced\n# > at P14 and weakest at P21, in both amplitude and area.\n\n# %% tags=claim:fig5-synaptic-developmental-decline\nfor un, df in S_UNITS.items():\n    n_order, n_sig = 0, 0\n    for f in (10, 50, 100):\n        for meas in (\"amp\", \"area\"):\n            d = df[df.freq == f]\n            gs = [d[d.group == g][meas].values for g in (\"P7\", \"P14\", \"P21\")]\n            ms = [np.mean(g) for g in gs]\n            order = ms[0] >= ms[1] >= ms[2] and ms[2] < ms[0]\n            pd_, pt = tanmy.dunn(gs, 0, 2), tanmy.tukey(gs, 0, 2)\n            n_order += order\n            n_sig += pd_ < 0.05\n            print(f\"{un:14s} {f:3d} Hz {meas:4s} means {ms[0]:.3f}/{ms[1]:.3f}/{ms[2]:.3f} order {order}; P7-P21 Dunn p {pd_:.4f}, Tukey p {pt:.4f}\")\n    print(f\"   {un}: series in order {n_order} of 6; P7-P21 Dunn significant in {n_sig} of 6\")\n\n# %% [markdown]\n# ## GABA/glycine\n#\n# Ages from the NWB subject age; the P7 group of the Methods includes P8. Files of other ages\n# (P14, P21) are outside Fig. 6 and are left out.\n\n# %%\nG_all = B_all[B_all.agonist == \"GABA\"].copy()\nG_all[\"gage\"] = G_all.age.map({1: 1, 2: 2, 3: 3, 7: 7, 8: 7})\nprint(\"GABA files by age (days):\", G_all.age.value_counts().sort_index().to_dict())\nG_UNITS = {\"dedup\": dedup(G_all, [\"gage\"]), \"deposited\": G_all}\nG_UNITS[\"subject mean\"] = G_UNITS[\"dedup\"].groupby([\"subject_id\", \"gage\"], as_index=False).mean(numeric_only=True)\nfor k in G_UNITS:\n    G_UNITS[k] = G_UNITS[k][G_UNITS[k].gage.notna()]\n    print(k, G_UNITS[k].groupby(\"gage\").size().to_dict())\nAREA_G = {rn: col for rn, col in AREA_U.items()}\n\n# %% [markdown]\n# ## fig6-gaba-glycine-neonatal\n#\n# > Co-application of GABA (100 uM) and glycine (200 uM) evokes small Ca2+ transients in MNTB neurons at\n# > P1, smaller and less frequent at P2, further reduced at P3 and absent at P7, with significant\n# > differences between P1 and P3/P7 by one-way ANOVA (P1 N = 6, P2 N = 6, P3 N = 8, P7 N = 5).\n\n# %% tags=claim:fig6-gaba-glycine-neonatal\nfor un, df in G_UNITS.items():\n    for lab, cmap in ((\"amplitude\", AMP), (\"area\", AREA_G)):\n        for rn, col in cmap.items():\n            gs = [df[df.gage == a][col].values for a in (1, 2, 3, 7)]\n            om = tanmy.omnibus(gs)\n            ms = [np.mean(g) for g in gs]\n            print(f\"{un:13s} {lab:9s} {rn:28s} means P1/P2/P3/P7 {ms[0]:.2f}/{ms[1]:.2f}/{ms[2]:.2f}/{ms[3]:.2f} \"\n                  f\"(n {[len(g) for g in gs]}); {om['test']} p {om['p']:.4f} (ANOVA {om['anova_p']:.4f}, KW {om['kruskal_p']:.4f}); \"\n                  f\"P1-P3 Dunn {tanmy.dunn(gs, 0, 2):.4f} Tukey {tanmy.tukey(gs, 0, 2):.4f}; \"\n                  f\"P1-P7 Dunn {tanmy.dunn(gs, 0, 3):.4f} Tukey {tanmy.tukey(gs, 0, 3):.4f}\")\n\n# %% [markdown]\n# ## fig6de-gaba-glycine-regression\n#\n# > Ca2+ response to GABA/glycine correlates negatively with age over P1 to P7, R = -0.616 (p = 0.001)\n# > for peak amplitude and R = -0.732 (p < 0.0001) for area.\n\n# %% tags=claim:fig6de-gaba-glycine-regression\nfor un, df in G_UNITS.items():\n    for lab, cmap in ((\"amplitude\", AMP), (\"area\", AREA_G)):\n        for rn, col in cmap.items():\n            for agecol in (\"gage\", \"age\"):\n                if agecol not in df:\n                    continue\n                r_, p_ = stats.pearsonr(df[agecol], df[col])\n                print(f\"{un:13s} {lab:9s} {rn:28s} age as {'group day' if agecol == 'gage' else 'own day':9s} \"\n                      f\"n {len(df)} R {r_:.3f} p {p_:.4f}\")\n\n# %% [markdown]\n# ## Electrophysiology claims (blocked)\n#\n# fig5b-ap-probability-no-age-difference, fig5-ap-probability-bimodal and agonist-spike-probability\n# need, for each cell, which sweeps or chart segments were trains at 10, 50 or 100 Hz, or which were\n# recorded during an agonist. The ten AxoGraph files store current and voltage series with only\n# their source file name, channel and segment (output of `finding-ephys-unlabelled`); no stimulus\n# series, frequency, agonist or cell label is stored, so the trains and the agonist periods cannot\n# be identified without guessing.\n\n# %% [markdown]\n# ## Summary\n"
}
```

```
File created successfully at: entries/tanmy-2026/nb_src.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && E=entries/tanmy-2026 && sed 's#^recs = tanmy.load_all(assets)#import pickle; recs = pickle.load(open("/tmp/claude-1001/recs.pkl","rb"))#' $E/nb_src.py > dev_nb.py && python mknb.py dev_nb.py dev.ipynb && cp $E/tanmy.py . && time jupyter nbconvert --to notebook --execute dev.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=1200 --allow-errors 2>&1 | tail -3
python - <<'EOF'
import json
nb=json.load(open('/tmp/claude-1001/dev_out.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    print('#####', c['metadata'].get('tags'))
    for o in c['outputs']:
        if o['output_type']=='stream': print(''.join(o['text'])[:6000])
        elif o['output_type']=='error': print('ERROR', o['ename'], o['evalue'])
EOF
```

```
<persisted-output>
Output too large (82.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e26b4694-09cd-46bc-80ce-c31ef0366743/tool-results/b47h7cso6.txt

Preview (first 2KB):
64 cells
  _validate(nbdict, ref, version, version_minor, relax_add_props)
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 162465 bytes to dev_out.ipynb

real	0m22.739s
user	0m22.333s
sys	0m0.515s
##### None
streamed metadata and /scratch of 251 files from dandiset 002058 version 0.261204.1934 in 0 s

##### ['sanity']
Files by kind:
kind
AMPA     61
NMDA     60
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 30,200p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e26b4694-09cd-46bc-80ce-c31ef0366743/tool-results/b47h7cso6.txt | cut -c1-260
```

```
stim    0   0   0  18   1   0  17   2  14   0

Files without a Prism project: ['sub-24-015-1/sub-24-015-1_ses-34-Sub-24-015--1--24-015-1--18apr-NMDA_ophys.nwb', 'sub-24-0903/sub-24-0903_ses-06-3Sep24-P15.nwb', 'sub-24-0905/sub-24-0905_ses-07-5Sep24-P14.nwb', 'sub-24-0829/sub-24-0829_ses-05-29Aug24-P7.nwb',
Files without an Excel workbook: ['sub-25-040-1/sub-25-040-1_ses-127--Sub-25-040--25-040-4--8may_ophys.nwb']

Paper, Table 2 animals P7/P14/P21: NMDA 22/23/16, AMPA 19/21/22, DHPG 16/16/12; Table 3: 20/18/16; Fig. 6: P1 6, P2 6, P3 8, P7 5; Fig. 5B cells 29/20/16.
Ages outside the paper's groups (P7-8, P14-15, P21-22) among the bath files of the glutamate agonists:
                                                                           path  age
sub-25-045-2/sub-25-045-2_ses-134--Sub-25-045--25-045-2--23-may--AMPA_ophys.nwb   13
sub-25-045-1/sub-25-045-1_ses-134--Sub-25-045--25-045-1--23-may--AMPA_ophys.nwb   13
 sub-25-045-3/sub-25-045-3_ses-134--Sub-25-045--25-045-3--23may--DHPG_ophys.nwb   13
 sub-25-045-4/sub-25-045-4_ses-134--Sub-25-045--25-045-4--23may--DHPG_ophys.nwb   13


Bath traces by the sheet tier they were read from (tanmy.pick_bath_sheet):
source
prism tier 1           165
prism tier 4            11
prism tier 5             5
prism tier 3             4
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import sys, pickle
sys.path.insert(0,'.')
import tanmy, numpy as np
recs=pickle.load(open('recs.pkl','rb'))
T={'DHPG':([8665,8963,9212,9271,8333,8663,8951,8495,9343],[9571,9719,10663,10268,8983,9275,9875,9512,10305]),'AMPA':([9910,10118,9514,10336,10629,10510,10464,9215,9844,9464,9518],[11653,12219,11625,12755,12449,12636,12713,10715,11630,11439,11532])}
for n,k in (('sub-24-020-1_','DHPG'),('sub-24-038_','AMPA'),('sub-24-042-1_','DHPG')):
    r=[r for r in recs if n in r['path']][0]
    m=tanmy.excel_cells(r); print(n, m.shape)
    print(' first', np.round(m[0]).astype(int).tolist())
    print(' mean10', np.round(m[:10].mean(0)).astype(int).tolist())
    print(' min', np.round(m.min(0)).astype(int).tolist())
    print(' max', np.round(m.max(0)).astype(int).tolist())
    print(' T base', T[k][0]); print(' T peak', T[k][1])
    for wb in r['excel']:
        for sh,t in wb.items():
            if t['data']: print(sh, len(t['data']), t['data'][0][:20])
EOF
```

```
sub-24-020-1_ (200, 8)
 first [8474, 8590, 7568, 8852, 7811, 8667, 9358, 8474]
 mean10 [8445, 8553, 7538, 8822, 7778, 8639, 9339, 8445]
 min [8388, 8407, 7485, 8757, 7720, 8543, 9196, 8388]
 max [9513, 9753, 8709, 9967, 8841, 9557, 10571, 9513]
 T base [8665, 8963, 9212, 9271, 8333, 8663, 8951, 8495, 9343]
 T peak [9571, 9719, 10663, 10268, 8983, 9275, 9875, 9512, 10305]
Sheet1 207 [1, 0.05, 8474.234, 8590.188, 7567.693, 8851.509, 7810.893, 8666.929, 9358.191, None, None, 0.05, 8474.234, 100.0, None, None]
sub-24-038_ (200, 13)
 first [9976, 9951, 10169, 9579, 10365, 10632, 10475, 10463, 9211, 9840, 9513, 9535, 9976]
 mean10 [9958, 9927, 10144, 9549, 10344, 10615, 10466, 10444, 9203, 9833, 9494, 9518, 9958]
 min [9874, 9828, 9700, 9440, 10207, 10194, 10389, 10156, 9142, 9759, 9374, 9430, 9874]
 max [11942, 11653, 12219, 11625, 12755, 12449, 12636, 12713, 10715, 11630, 11439, 11532, 11942]
 T base [9910, 10118, 9514, 10336, 10629, 10510, 10464, 9215, 9844, 9464, 9518]
 T peak [11653, 12219, 11625, 12755, 12449, 12636, 12713, 10715, 11630, 11439, 11532]
Sheet1 207 [1, 0.05, 9975.613, 9950.929, 10168.63, 9579.247, 10364.521, 10631.939, 10474.58, 10463.245, 9211.204, 9840.357, 9512.551, 9534.541, None, 0.05, 9975.613, 100.0, None]
sub-24-042-1_ (200, 11)
 first [8857, 8616, 8886, 9210, 9249, 8334, 8637, 8933, 8502, 9342, 8857]
 mean10 [8855, 8639, 8897, 9197, 9250, 8327, 8638, 8929, 8489, 9333, 8855]
 min [8535, 8193, 8597, 8821, 8929, 8071, 8373, 8779, 8149, 8851, 8535]
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 200,420p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e26b4694-09cd-46bc-80ce-c31ef0366743/tool-results/b47h7cso6.txt | cut -c1-250; date -u
```

```
AMPA sub-24-038/sub-24-038_ses-55--Sub-24-038--24-038-1--10-jul--AMPA_image.nwb (D1a first frame): cells 12
   baseline per cell: [9976, 9951, 10169, 9579, 10365, 10632, 10475, 10463, 9211, 9840, 9513, 9535]
   % change per cell: [19.7, 17.1, 20.2, 21.4, 23.1, 17.1, 20.6, 21.5, 16.3, 18.2, 20.3, 20.9]
   mean baseline 9976 +/- 131; mean peak 11942; % change of the means 19.7 (expected 19.9 +/- 2.0)
   CV across cells: raw baseline 0.046, % change 0.105

AMPA sub-24-038/sub-24-038_ses-55--Sub-24-038--24-038-1--10-jul--AMPA_image.nwb (D1b mean of first 10 frames): cells 12
   baseline per cell: [9958, 9927, 10144, 9549, 10344, 10615, 10466, 10444, 9203, 9833, 9494, 9518]
   % change per cell: [19.9, 17.4, 20.5, 21.7, 23.3, 17.3, 20.7, 21.7, 16.4, 18.3, 20.5, 21.2]
   mean baseline 9958 +/- 131; mean peak 11942; % change of the means 19.9 (expected 19.9 +/- 2.0)
   CV across cells: raw baseline 0.046, % change 0.106

DHPG sub-24-042-1/sub-24-042-1_ses-59--Sub-24-042--24-042-1--31july--DHPG_image.nwb (D1a first frame): cells 10
   baseline per cell: [8857, 8616, 8886, 9210, 9249, 8334, 8637, 8933, 8502, 9342]
   % change per cell: [9.5, 11.1, 9.4, 15.8, 11.0, 7.8, 7.4, 10.5, 11.9, 10.3]
   mean baseline 8857 +/- 107; mean peak 9787; % change of the means 10.5 (expected 10.4 +/- 1.0)
   CV across cells: raw baseline 0.038, % change 0.224

DHPG sub-24-042-1/sub-24-042-1_ses-59--Sub-24-042--24-042-1--31july--DHPG_image.nwb (D1b mean of first 10 frames): cells 10
   baseline per cell: [8855, 8639, 8897, 9197, 9250, 8327, 8638, 8929, 8489, 9333]
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import sys,pickle
sys.path.insert(0,'.')
import tanmy, pandas as pd, numpy as np
pd.set_option('display.width',250)
recs=pickle.load(open('recs.pkl','rb'))
B=tanmy.bath_table(recs)
d=B[(B.agonist=='AMPA')&(B.group=='P7')]
for _,r in d.iterrows():
    y=r.y; print(f"{r.path.split('/')[0]:14s} {r.sheet[:22]:22s} n{len(y):4d} amp {r.amp_first:6.2f} area {r.area_first_cross_pct_min:7.2f}", np.round(y[::10]).astype(int).tolist())
EOF
```

```
sub-24-003-2   AMPA-normalized        n 200 amp  36.23 area  133.73 [100, 99, 99, 98, 98, 98, 122, 136, 132, 129, 126, 124, 120, 117, 114, 112, 110, 109, 108, 107]
sub-24-020-3   AMPA-Normalized        n 198 amp  15.08 area   35.60 [100, 99, 99, 97, 97, 97, 105, 114, 115, 112, 108, 106, 104, 103, 102, 101, 100, 99, 98, 97]
sub-24-028-1   AMPA-Normalized        n 200 amp  15.30 area   41.29 [100, 100, 99, 99, 99, 99, 110, 115, 113, 110, 108, 107, 106, 105, 103, 103, 102, 101, 100, 99]
sub-24-029-1   AMPA-Normalized        n 198 amp   5.52 area    6.78 [100, 99, 95, 93, 90, 89, 101, 105, 104, 103, 99, 96, 92, 88, 87, 84, 83, 81, 79, 77]
sub-24-032-1   AMPA-Normalized        n 199 amp  14.92 area   27.75 [100, 100, 99, 98, 97, 96, 109, 115, 113, 108, 104, 104, 102, 100, 99, 98, 97, 95, 94, 93]
sub-24-031-1   AMPA-Normalized        n 186 amp  42.66 area  118.20 [105, 106, 107, 109, 124, 150, 144, 137, 133, 126, 123, 121, 117, 113, 111, 107, 104, 103, 100]
sub-24-033     AMPA-Normalized        n 200 amp  22.60 area   86.08 [100, 101, 101, 101, 102, 104, 122, 120, 117, 114, 113, 112, 111, 109, 108, 108, 107, 107, 106, 105]
sub-24-039     AMPA-Normalized        n 176 amp  12.46 area   10.37 [100, 99, 99, 98, 97, 109, 109, 104, 101, 98, 97, 96, 95, 94, 93, 92, 92, 91]
sub-24-053-2   AMPA-normalized        n 200 amp   0.00 area    0.00 [100, 92, 88, 80, 75, 79, 94, 80, 68, 68, 62, 55, 47, 41, 36, 33, 27, 20, 16, 9]
sub-25-040-2   AMPA-Normalized        n 200 amp   0.00 area    0.00 [100, 93, 91, 86, 81, 85, 84, 94, 86, 82, 79, 77, 75, 71, 69, 72, 69, 67, 64, 64]
sub-25-047     AMPA-Normalized        n 108 amp   2.98 area    0.76 [99, 97, 96, 95, 98, 99, 95, 94, 93, 94, 94]
sub-25-048-1   AMPA-Normalized        n 180 amp   3.34 area    0.96 [100, 99, 99, 98, 98, 103, 99, 96, 95, 95, 94, 94, 93, 92, 91, 91, 90, 90]
sub-25-048-2   AMPA-Normalized        n 114 amp  17.15 area   22.88 [100, 100, 101, 101, 103, 103, 114, 108, 105, 105, 102, 100]
sub-25-051-2   AMPA-Normalized     
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/tanmy-2026 && python - <<'EOF'
p='tanmy.py'; s=open(p).read()
old=s[s.index('def baseline_value'):s.index('def amplitude')]
new='''def baseline_value(y: np.ndarray, mode: str) -> float:
    """D1: 'first' = the first frame (reading a, "normalized by setting the initial
    response at 100%"); 'pre' = the level just before the response (reading b, the frames
    before drug or stimulus onset). The files do not record the onset, so it is taken
    from the trace: the lowest frame in the PRE_WIN frames before the peak, and the
    baseline is the mean of N_ONSET frames ending there (a standard choice)."""
    if mode == "first":
        return float(y[0])
    ip = int(np.argmax(y))
    lo = max(0, ip - PRE_WIN)
    if ip == 0:
        return float(y[0])
    im = lo + int(np.argmin(y[lo:ip]))
    return float(np.mean(y[max(0, im - N_ONSET + 1):im + 1]))


'''
s=s.replace(old,new)
s=s.replace('N_PRE = 10\n','N_PRE = 10\nPRE_WIN = 40\nN_ONSET = 5\n')
s=s.replace('''  Analyses). Baseline reading (a), the first frame, follows that sentence; reading (b),
  the mean of the first N_PRE frames, is a standard choice (claims file, D1); N_PRE = 10
  frames (30 s) is a standard choice: the drug arrival time is not recorded in the files.''','''  Analyses). Baseline reading (a), the first frame, follows that sentence; reading (b),
  the level before the response (claims file, D1), is taken as the mean of N_ONSET = 5
  frames ending at the lowest frame within PRE_WIN = 40 frames before the peak, since the
  files do not record when the drug or stimulus arrived (a standard choice). N_PRE = 10
  frames gives the SD for the area threshold of D2 reading (b) (a standard choice).''')
s=s.replace('''    contains the peak (or to the end of the recording); 'sd' (D2 reading b): the run
    above baseline + 2 SD of the first N_PRE frames, integrated above the baseline.''','''    contains the peak (or to the end of the recording); 'sd' (D2 reading b): the run
    above baseline + 2 SD of the first N_PRE frames, integrated above the baseline.
    With base_mode 'pre' the run starts no earlier than the onset frame.''')
open(p,'w').write(s)
EOF
grep -n "yb = y / baseline_value" -A 12 tanmy.py
```

```
312:    yb = y / baseline_value(y, base_mode) * 100 - 100  # percent change
313-    thr = 0.0 if end_mode == "cross" else 2 * float(np.std(yb[:N_PRE], ddof=1))
314-    ip = int(np.argmax(yb))
315-    if yb[ip] <= thr:
316-        return 0.0
317-    i0 = ip
318-    while i0 > 0 and yb[i0 - 1] > thr:
319-        i0 -= 1
320-    i1 = ip
321-    while i1 < len(yb) - 1 and yb[i1 + 1] > thr:
322-        i1 += 1
323-    seg = np.clip(yb[i0:i1 + 1], 0, None)
324-    xs = x[i0:i1 + 1]
```

**Agent calls Bash**

```bash
sed -i 's/AMP = {"D1a first frame": "amp_first", "D1b mean of first 10 frames": "amp_pre"}/AMP = {"D1a first frame": "amp_first", "D1b pre-response level": "amp_pre"}/' nb_src.py && grep -n '"D1b' nb_src.py
```

```
220:AMP = {"D1a first frame": "amp_first", "D1b pre-response level": "amp_pre"}
300:    for rn, base_v in (("D1a first frame", m[0]), ("D1b mean of first 10 frames", m[:10].mean(0))):
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='nb_src.py'; s=open(p).read()
a=s.index('T1 = {"NMDA": (8, 34526')
b=s.index('print("\\nNot identified:", [k for k in T1 if k not in found])')
new='''T1 = {"NMDA": (8, 34526, 61.3, 6.1), "AMPA": (11, 9957, 19.9, 2.0), "DHPG": (9, 8877, 10.4, 1.0)}
# Table 1 per-cell peaks (AU), used only to confirm an identification.
T1_PEAKS = {"NMDA": [55716, 60512, 62579, 57720, 50901, 43323, 64264, 50499],
            "AMPA": [11653, 12219, 11625, 12755, 12449, 12636, 12713, 10715, 11630, 11439, 11532],
            "DHPG": [9571, 9719, 10663, 10268, 8983, 9275, 9875, 9512, 10305]}

def cells_only(m):
    """Drop repeated columns and a column equal to the mean of the others (an average)."""
    _, ui = np.unique(np.round(m[:5].T, 3), axis=0, return_index=True)
    m = m[:, sorted(ui)]
    keep = [j for j in range(m.shape[1])
            if not np.allclose(m[:, j], np.delete(m, j, axis=1).mean(1), rtol=2e-3)]
    return m[:, keep]

cand_rows = []
for r in recs:
    k = tanmy.kind_of(r)
    if k not in T1:
        continue
    m = tanmy.excel_cells(r)
    if m is None:
        continue
    mu = cells_only(m)
    n_peak = sum(any(abs(mu[:, j].max() - p) < 1 for j in range(mu.shape[1])) for p in T1_PEAKS[k])
    cand_rows.append({"path": r["path"], "agonist": k, "age": tanmy.age_days(r), "cells": mu.shape[1],
                      "mean_first10": mu[:10].mean(), "table1_peaks_found": n_peak, "m": mu})
cand = pd.DataFrame(cand_rows)
found = {}
for k, (n, base, exp, tol) in T1.items():
    c = cand[(cand.agonist == k) & (cand.cells == n) & ((cand.mean_first10 / base - 1).abs() < 0.05)]
    print(f"{k}: files with {n} cells and a mean baseline within 5% of {base}:")
    print(c[["path", "age", "cells", "mean_first10", "table1_peaks_found"]].round(1).to_string(index=False) if len(c) else "   none")
    best = cand[cand.agonist == k].sort_values("table1_peaks_found", ascending=False).head(2)
    print("   most Table 1 per-cell peaks found (within 1 AU):",
          best[["path", "cells", "table1_peaks_found"]].to_dict("records"))
    c = c[c.table1_peaks_found >= n - 1]
    if len(c):
        found[k] = c.iloc[0]
for k, c in found.items():
    m = c.m
    for rn, base_v in (("first frame", m[0]), ("mean of first 10 frames", m[:10].mean(0))):
        peak = m.max(0)
        pc = (peak / base_v - 1) * 100
        print(f"\\n{k} {c.path} (baseline: {rn}): cells {m.shape[1]}, Table 1 peaks found {c.table1_peaks_found}")
        print("   baseline per cell:", np.round(base_v).astype(int).tolist())
        print("   peak per cell:    ", np.round(peak).astype(int).tolist())
        print("   % change per cell:", np.round(pc, 1).tolist())
        print(f"   mean baseline {base_v.mean():.0f} +/- {stats.sem(base_v):.0f}; mean peak {peak.mean():.0f} +/- {stats.sem(peak):.0f}; "
              f"% change of the means {(peak.mean() / base_v.mean() - 1) * 100:.1f} (expected {T1[k][2]} +/- {T1[k][3]})")
        print(f"   CV across cells: raw baseline {base_v.std(ddof=1) / base_v.mean():.3f}, % change {pc.std(ddof=1) / pc.mean():.3f}")
'''
s=s[:a]+new+s[b:]
s=s.replace('''# baseline (34526, 9957 and 8877 AU), among the per-cell columns of the authors' Excel workbooks
# (`tanmy.excel_cells`). A file is taken as the example when it has the agonist, the cell count
# (allowing one extra column, as some workbooks repeat a cell or add an average) and a mean
# first-frame value within 5% of the Table 1 baseline.''','''# baseline (34526, 9957 and 8877 AU), among the per-cell columns of the authors' Excel workbooks
# (`tanmy.excel_cells`, with repeated and average columns removed). A file is taken as the example
# when it has the agonist, the cell count and a mean baseline (first 10 frames) within 5% of the
# Table 1 value, and the identification is confirmed when the per-cell peaks of Table 1 are found
# among its cells (all but at most one, within 1 AU).''')
open(p,'w').write(s)
EOF
date -u
```

```
Sat Dec 12 09:06:40 UTC 2026
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && E=entries/tanmy-2026 && cat > rundev.sh <<'EOF'
E=entries/tanmy-2026
sed 's#^recs = tanmy.load_all(assets)#import pickle; recs = pickle.load(open("/tmp/claude-1001/recs.pkl","rb"))#' $E/nb_src.py > dev_nb.py && python mknb.py dev_nb.py dev.ipynb >/dev/null && cp $E/tanmy.py . && jupyter nbconvert --to notebook --execute dev.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=1200 --allow-errors >/dev/null 2>&1
python - "$@" <<'PY'
import json,sys
nb=json.load(open('/tmp/claude-1001/dev_out.ipynb'))
want=sys.argv[1:] 
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=c['metadata'].get('tags',[None])[0]
    if want and not any(w in str(t) for w in want): continue
    print('#####', t)
    for o in c['outputs']:
        if o['output_type']=='stream': print(''.join(o['text'])[:8000])
        elif o['output_type']=='error': print('ERROR', o['ename'], o['evalue'])
PY
EOF
chmod +x rundev.sh && ./rundev.sh table1 fig1j fig1k fig1- fig2d fig2e 2>&1 | cut -c1-230
```

```
##### claim:table1-percent-change-consistent
NMDA: files with 8 cells and a mean baseline within 5% of 34526:
                                                                         path  age  cells  mean_first10  table1_peaks_found
sub-24-003-1/sub-24-003-1_ses-18--Sub-24-003--1--24-003-8jan-3-NMDA_ophys.nwb    8      8       35199.5                   8
sub-24-035-1/sub-24-035-1_ses-52--Sub-24-035--24-035-1--25jun--NMDA_image.nwb   14      8       33210.4                   0
   most Table 1 per-cell peaks found (within 1 AU): [{'path': 'sub-24-003-1/sub-24-003-1_ses-18--Sub-24-003--1--24-003-8jan-3-NMDA_ophys.nwb', 'cells': 8, 'table1_peaks_found': 8}, {'path': 'sub-23-008-2/sub-23-008-2_ses-13--Sub-2
AMPA: files with 11 cells and a mean baseline within 5% of 9957:
                                                                      path  age  cells  mean_first10  table1_peaks_found
sub-24-038/sub-24-038_ses-55--Sub-24-038--24-038-1--10-jul--AMPA_image.nwb   15     11        9957.9                  11
   most Table 1 per-cell peaks found (within 1 AU): [{'path': 'sub-24-038/sub-24-038_ses-55--Sub-24-038--24-038-1--10-jul--AMPA_image.nwb', 'cells': 11, 'table1_peaks_found': 11}, {'path': 'sub-24-020-3/sub-24-020-3_ses-38--Sub-24
DHPG: files with 9 cells and a mean baseline within 5% of 8877:
                                                                          path  age  cells  mean_first10  table1_peaks_found
sub-24-042-1/sub-24-042-1_ses-59--Sub-24-042--24-042-1--31july--DHPG_image.nwb   14      9        8855.4                   9
sub-24-042-2/sub-24-042-2_ses-59--Sub-24-042--24-043-1--31july--DHPG_image.nwb   14      9        8855.4                   9
   most Table 1 per-cell peaks found (within 1 AU): [{'path': 'sub-24-042-1/sub-24-042-1_ses-59--Sub-24-042--24-042-1--31july--DHPG_image.nwb', 'cells': 9, 'table1_peaks_found': 9}, {'path': 'sub-24-042-2/sub-24-042-2_ses-59--Sub-

NMDA sub-24-003-1/sub-24-003-1_ses-18--Sub-24-003--1--24-003-8jan-3-NMDA_ophys
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF' | cut -c1-240
import json
nb=json.load(open('/tmp/claude-1001/dev_out.ipynb'))
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=str(c['metadata'].get('tags',[None])[0])
    if not any(w in t for w in ['fig2-ampa-pairwise','residual','fig3','ampa-declines','fig5','table3','fig6','None']): continue
    print('#####', t)
    for o in c['outputs']:
        if o['output_type']=='stream':
            txt=''.join(o['text'])
            if 'fig2-ampa-pairwise' in t or 'fig3-dhpg' in t: txt='\n'.join(l for l in txt.split('\n') if 'dedup ' in l or 'P7-P14' in l[:5] or ':' in l[:12])
            print(txt[:5000])
        elif o['output_type']=='error': print('ERROR', o['ename'], o['evalue'])
EOF
```

```
##### None
streamed metadata and /scratch of 251 files from dandiset 002058 version 0.261204.1934 in 0 s

##### None
dedup              {'NMDA': [22, 21, 14], 'AMPA': [16, 19, 20], 'DHPG': [16, 10, 12]}
deposited          {'NMDA': [22, 22, 16], 'AMPA': [17, 20, 22], 'DHPG': [18, 12, 12]}
subject mean       {'NMDA': [22, 21, 14], 'AMPA': [16, 19, 20], 'DHPG': [15, 10, 12]}
dedup, P13 in P14  {'NMDA': [22, 21, 14], 'AMPA': [16, 21, 20], 'DHPG': [16, 12, 12]}
dropped by dedup: ['sub-24-006-1/sub-24-006-1_ses-19-Sub-24-006--3--24-006-1--12jan-GABA_ophys.nwb', 'sub-24-006/sub-24-006_ses-25-014_ophys.nwb', 'sub-24-011-1/sub-24-011-1_ses-28-Sub-24-011--24-011-1--5mar--DHPG_ophys.nwb', 'sub-24-033/su

##### claim:fig2-ampa-pairwise
Amplitude:
       D1a first frame             dedup  P7-P21         6.1367  0.2202   0.3590
       D1a first frame             dedup P14-P21        12.4685  0.0006   0.0135
       D1a first frame             dedup  P7-P14        -6.3318  0.2511   0.3448
D1b pre-response level             dedup  P7-P21         5.7394  0.3293   0.4748
D1b pre-response level             dedup P14-P21        14.7659  0.0008   0.0073
D1b pre-response level             dedup  P7-P14        -9.0264  0.1869   0.1723
Area:
D1a D2a pct_min             dedup  P7-P21        15.4581  0.2101   0.5030
[... 264 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF' | head -60
import json
nb=json.load(open('/tmp/claude-1001/dev_out.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code' and 'fig4' in str(c['metadata'].get('tags')):
        txt=''.join(o['text'] for o in c['outputs'] if o['output_type']=='stream')
        blocks=txt.split('--- ')
        for b in blocks:
            if b.startswith('dedup /'): print('--- '+b)
EOF
date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 5, in <module>
TypeError: sequence item 0: expected str instance, list found
Sat Dec 12 09:07:56 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF' | head -70
import json
nb=json.load(open('/tmp/claude-1001/dev_out.ipynb'))
for c in nb['cells']:
    if c['cell_type']=='code' and 'fig4' in str(c['metadata'].get('tags')):
        txt=''.join(''.join(o['text']) for o in c['outputs'] if o['output_type']=='stream')
        for b in txt.split('--- '):
            if b.startswith('dedup /'): print('--- '+b)
EOF
```

```
--- dedup / amplitude / D1a first frame
       NMDA mean  AMPA mean  DHPG mean  NMDA sem  AMPA sem  DHPG sem  within-age omnibus p
group                                                                                     
P7        26.268     12.189      7.522     4.200     3.175     1.713                 0.001
P14       13.439     18.521      5.170     2.092     3.583     1.090                 0.002
P21        3.109      6.053      1.621     1.832     2.481     0.613                 0.524
    {'P7 NMDA largest': np.True_, "P14 NMDA and AMPA within each other's SEM": np.False_, 'P21 AMPA largest': np.True_, 'DHPG smallest at every age': True}

--- dedup / amplitude / D1b pre-response level
       NMDA mean  AMPA mean  DHPG mean  NMDA sem  AMPA sem  DHPG sem  within-age omnibus p
group                                                                                     
P7        32.984     15.732      6.381     4.853     3.226     1.577                 0.000
P14       19.311     24.758      7.420     2.728     3.383     2.602                 0.001
P21        1.750      9.992      1.331     0.716     3.505     0.455                 0.095
    {'P7 NMDA largest': np.True_, "P14 NMDA and AMPA within each other's SEM": np.False_, 'P21 AMPA largest': np.True_, 'DHPG smallest at every age': True}

--- dedup / area / D1a D2a pct_min
       NMDA mean  AMPA mean  DHPG mean  NMDA sem  AMPA sem  DHPG sem  within-age omnibus p
group                                                                                     
P7        73.427     26.770     18.607    16.214    10.303     4.514                 0.002
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='entries/tanmy-2026/nb_src.py'; s=open(p).read()
anchor='''# %% tags=claim:fig1j-nmda-amplitude
r1j = show_claim("NMDA", AMP, [32.7, 19.0, 2.7], [4.0, 2.0, 1.0], "NMDA amplitude (%)")
'''
add='''
# %% [markdown]
# Which baseline did the authors measure from? Their Prism area analyses of the same normalized
# traces record the baseline they set. The cell below compares it with the first frame (100%,
# D1 reading a) and with the pre-response level of reading (b).

# %% tags=claim:fig1j-nmda-amplitude
ev = []
for r in recs:
    k = tanmy.kind_of(r)
    if k not in ("NMDA", "AMPA", "DHPG"):
        continue
    s, _ = tanmy.pick_bath_sheet(r, k)
    if s is None:
        continue
    x, y = tanmy.trace_of(s, tanmy.FRAME_MIN_BATH)
    for _, b in r["prism"]:
        for a in tanmy.parse_prism(b)[1]:
            if a["input"] and a["input"][0] == s["title"] and a["baseline"] < 200:
                ev.append({"agonist": k, "authors_baseline": a["baseline"], "first": y[0],
                           "pre": tanmy.baseline_value(y, "pre")})
ev = pd.DataFrame(ev)
ev["closer to"] = np.where((ev.authors_baseline - ev["first"]).abs() < (ev.authors_baseline - ev["pre"]).abs(), "first frame", "pre-response level")
print("authors' area analyses of the traces used here:", len(ev))
print("baseline equal to the first frame (within 0.5):", int(((ev.authors_baseline - ev["first"]).abs() < 0.5).sum()))
print("closer to the first frame or to the pre-response level:", ev["closer to"].value_counts().to_dict())
print("median |authors' baseline - first frame| =", round(float((ev.authors_baseline - ev["first"]).abs().median()), 2),
      "; median |authors' baseline - pre-response level| =", round(float((ev.authors_baseline - ev["pre"]).abs().median()), 2))
'''
s=s.replace(anchor, anchor+add)
open(p,'w').write(s)
EOF
cd $TMPDIR && . venv/bin/activate && ./rundev.sh fig1j 2>&1 | tail -6
```

```
##### claim:fig1j-nmda-amplitude
authors' area analyses of the traces used here: 74
baseline equal to the first frame (within 0.5): 18
closer to the first frame or to the pre-response level: {'pre-response level': 48, 'first frame': 26}
median |authors' baseline - first frame| = 2.06 ; median |authors' baseline - pre-response level| = 1.7
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/results.py <<'EOF'
R = {
"table1-percent-change-consistent": """**Result: reproduced.** The three example ROIs are in the dandiset: NMDA in sub-24-003-1 (8 cells), AMPA in sub-24-038 (11 cells) and DHPG in sub-24-042-1 (9 cells), each confirmed by all of its Table 1 per-cell peaks. The % change of the mean is 57.0% (first-frame baseline) or 58.2% (mean of the first 10 frames) for NMDA against 61.3 +/- 6.1, 19.7% or 19.9% for AMPA against 19.9 +/- 2.0, and 10.6% for DHPG against 10.4 +/- 1.0. As description: the coefficient of variation across cells is 0.15, 0.05 and 0.04 for the raw baseline and 0.11, 0.11 and 0.23 for the % change, so the % change is not less variable than the baseline for AMPA and DHPG; the paper gives no criterion for that part. The NMDA per-cell baselines differ from Table 1 (35252 against 34109 for the first cell) while the peaks are identical.""",
"fig1h-ap5-blocks-nmda": """**Result: reproduced (resting on the assumption that the authors' AP5 windows are NMDA under AP5).** In all 4 recordings with AP5 the amplitude in the AP5 window is below half of the NMDA amplitude (ratios 0.44, 0.009, 0.11 and 0.10); reading (b), at most 20%, holds in 3 of 4.""",
"fig1j-nmda-amplitude": """**Result: reproduced, resting on the assumption that the amplitude is measured from the pre-response level (D1 reading b).** Under that reading, with each recording counted once (dedup), the means are 33.0 +/- 4.9% (N 22), 19.3 +/- 2.7% (N 21) and 1.75 +/- 0.72% (N 14), all within the paper's SEMs, in the order P7 > P14 > P21, with Kruskal-Wallis p < 0.0001 (K-S normality failed). From the first frame (reading a) the means are 26.3, 13.4 and 3.1%, so P7 and P14 fall outside tolerance and the claim would be partially reproduced. The authors' own area analyses of these traces set their baseline closer to the pre-response level in 48 of 74 cases. The dandiset has 22, 22 and 16 NMDA files at the three ages; 2 duplicate traces are counted once.""",
"fig1k-nmda-area": """**Result: partially reproduced.** Percent times minutes is the only units reading that brings the P7 mean within tolerance, and it is used for every area claim. Under the adopted baseline (D1b) the means are 100.8, 41.2 and 2.17 (dedup): P14 and P21 are within tolerance, P7 is not (81.91 +/- 12.47). From the first frame they are 73.4, 25.3 and 9.4: P7 within, P14 and P21 not. Under every reading the order is P7 > P14 > P21 and the Kruskal-Wallis p is below 0.0001.""",
"fig1-nmda-p7-p14-area-not-amplitude": """**Result: reproduced.** The P7 to P14 area difference is significant by Tukey (p = 0.009 under D1b, 0.012 under D1a) but not by Dunn's (p 0.05 to 0.14), so the area part holds under a reading. The amplitude part, judged on Dunn's test, holds: P7 against P14 amplitude p = 0.23 (D1b) and 0.15 (D1a); the Tukey variant would call it significant (p = 0.02 and 0.01), with a difference of 13.7 points.""",
"fig2b-dnqx-blocks-ampa": """**Result: reproduced.** In all 4 recordings with a DNQX window the amplitude under DNQX is below half the AMPA amplitude (ratios 0.006, 0.11, 0.28 and 0.42); at most 20% in 2 of 4. Two of these files (sub-22-017-1 and -2) share an identical "AMPA-DNQX-Normalized" sheet, but their DNQX windows differ.""",
"fig2d-ampa-amplitude": """**Result: partially reproduced.** Under D1b (dedup) the means are 15.7, 24.8 and 10.0% (N 16, 19, 20): only P21 is within tolerance, P14 is above P7, and the Kruskal-Wallis p is 0.0013. From the first frame they are 12.2, 18.5 and 6.1%: only P14 within. The response is significantly lower at P21 under every reading, but the P7 mean is about half the paper's 23.0%.""",
"fig2e-ampa-area": """**Result: partially reproduced.** Under D1b (dedup) the means are 36.3, 52.5 and 23.9 (P7 within tolerance, P14 and P21 not), Kruskal-Wallis p = 0.0012; under D1a they are 26.8, 37.3 and 11.3 (P14 and P21 within, P7 not), p = 0.0012. P14 is above P7 under every reading.""",
"fig2-ampa-pairwise": """**Result: partially reproduced.** Of the four comparisons the legend calls significant, P14 against P21 is significant for amplitude (Dunn p = 0.0008) and area (Dunn p = 0.0008) under D1b, but P7 against P21 is not for amplitude (Dunn 0.33, Tukey 0.47) or area (Dunn 0.31, Tukey 0.74). The absence of a P7 to P14 amplitude difference holds (Dunn p = 0.19), though the P14 mean is the higher one.""",
"fig2-ampa-residual-p21": """**Result: reproduced.** At P21 the AMPA mean amplitude (9.99% under D1b, 6.05% under D1a, N 20) exceeds the NMDA mean (1.75% and 3.11%, N 14), and the AMPA amplitudes are above zero (Wilcoxon signed-rank p = 0.00066, normality rejected).""",
"fig3d-dhpg-amplitude": """**Result: partially reproduced.** Under D1b (dedup) the means are 6.4, 7.4 and 1.3% (N 16, 10, 12): P14 and P21 within tolerance, P7 not, ANOVA p = 0.039 (normality passed), P14 above P7. Under D1a they are 7.5, 5.2 and 1.6%: P7 and P21 within, P14 not, ANOVA p = 0.014, in the order P7 > P14 > P21. The decline to P21 is significant under every reading.""",
"fig3e-dhpg-area": """**Result: partially reproduced.** Under D1b (dedup) the means are 13.4, 25.3 and 1.72 and none is within tolerance (Kruskal-Wallis p = 0.0043); under D1a they are 18.6, 13.2 and 3.3, none within (p = 0.0089). As deposited (without removing duplicates) D1a gives 20.5 and 14.5, within tolerance at P7 and P14. The decline to P21 is significant under every reading.""",
"fig3-dhpg-p7-to-p14": """**Result: not reproduced (resting on the D1b assumption).** Under D1b the P14 means (7.42% and 25.3) are above the P7 means (6.38% and 13.4), while P21 is below 25% of P7 for both (0.21 and 0.13). From the first frame (D1a) all parts hold: P14 below P7 (5.17 against 7.52%, 13.2 against 18.6) and P21/P7 = 0.22 and 0.18. No P7 to P14 post hoc test is significant (Dunn p = 1.0, Tukey 0.40 to 0.90).""",
"fig4-relative-contributions": """**Result: not reproduced.** Under every reading NMDA is the largest at P7, AMPA the largest at P21 and DHPG the smallest at every age, for amplitude and area; but at P14 NMDA and AMPA are not within each other's SEM (amplitude 19.3 +/- 2.7 against 24.8 +/- 3.4 under D1b; area 41.2 against 52.5), so the criterion holds for neither measure. Three of its four conditions hold for both.""",
"ampa-declines-less-than-nmda-dhpg": """**Result: reproduced.** The P21/P7 ratio is largest for AMPA under every reading, for amplitude (D1b dedup: NMDA 0.053, AMPA 0.64, DHPG 0.21) and area (0.021, 0.66, 0.13). Against the ratios derived from Table 2 with 10% tolerance, none of the measured amplitude ratios is within (0.083, 0.40, 0.18).""",
"table3-synaptic-10hz": """**Result: not reproduced.** With each response window counted once (dedup; windows shared between animals dropped) the 10 Hz amplitudes are 1.15, 2.50 and 0.77% (N 13, 8, 9) and the omnibus test is not significant (p = 0.38) where the paper's is (p < 0.0001); the areas, 0.15, 0.44 and 0.09, are not significant, as in the paper. As deposited the amplitude test is not significant either (p = 0.073). The P21 amplitude (0.77%) matches the misplaced-decimal reading 0.8 +/- 0.2, not 8.0.""",
"table3-synaptic-50hz": """**Result: not reproduced.** Dedup: amplitudes 4.5, 3.2 and 1.2% (p = 0.14, the paper's p = 0.0023) and areas 0.92, 0.48 and 0.12 (p = 0.072, paper 0.33); the amplitude test disagrees with the table. As deposited the amplitude test agrees (p = 0.0010) but the area test does not (p = 0.0021). No mean is within tolerance in dedup.""",
"table3-synaptic-100hz": """**Result: not reproduced.** Dedup: amplitudes 8.1, 5.7 and 3.3% (Kruskal-Wallis p = 0.046, the paper's 0.37) and areas 1.82, 1.57 and 0.47 (p = 0.067, the paper's < 0.0001); both tests disagree with the table, as they do with the files as deposited (p = 0.0038 and 0.072). Only the P21 area (0.47 against 0.44 +/- 0.07) is within tolerance.""",
"fig5c-frequency-dependence": """**Result: reproduced.** At P7 the mean amplitude rises from 10 to 50 and to 100 Hz (dedup 1.44, 4.84 and 8.10%; deposited 1.92, 7.79 and 9.34%). Saturation reading (b), a smaller rise from 50 to 100 than from 10 to 50 Hz, holds in more than half the P7 animals (0.57 dedup, 0.63 deposited) but not over all ages (0.39, 0.43); reading (a) holds in at most 0.32.""",
"fig5-synaptic-developmental-decline": """**Result: partially reproduced.** Dedup: 4 of the 6 series (amplitude and area at 50 and 100 Hz) follow P7 >= P14 >= P21, and the P7 against P21 post hoc is significant in 1 of 6; as deposited 5 of 6 follow the order and 3 of 6 are significant. The 10 Hz series do not follow the order in dedup.""",
"fig6-gaba-glycine-neonatal": """**Result: not reproduced.** The dandiset has 5, 7, 6 and 4 GABA/glycine files at P1, P2, P3 and P7-8 (the paper's N: 6, 6, 8, 5). The means decline from P1 (D1b dedup amplitude 6.2, 3.4, 1.1 and 1.3%), but no omnibus test (p 0.06 to 0.15) and no P1 against P3 or P1 against P7 post hoc test (Dunn and Tukey p >= 0.07) is significant under any reading.""",
"fig6de-gaba-glycine-regression": """**Result: not reproduced.** The correlations with age are negative but weak and not significant: amplitude R = -0.38 (p = 0.10) and area R = -0.41 (p = 0.076) under D1b dedup with the group day, and R between -0.18 and -0.41 under every other reading, against -0.616 and -0.732.""",
}
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
exec(open('results.py').read())
R["fig6de-gaba-glycine-regression"]=R["fig6de-gaba-glycine-regression"].replace("and area R = -0.41 (p = 0.076) under D1b dedup with the group day","and area R = -0.37 (p = 0.11) under D1b, D2a, dedup, with the group day")
R["fig1j-nmda-amplitude"]=R["fig1j-nmda-amplitude"].replace("2 duplicate traces are counted once.","one trace that is also filed as DHPG is dropped, and two traces each filed twice at P21 are counted once. As deposited, the P21 mean (1.53%) falls just outside tolerance.")
R["fig1-nmda-p7-p14-area-not-amplitude"]=R["fig1-nmda-p7-p14-area-not-amplitude"].replace("but not by Dunn's (p 0.05 to 0.14)","but not by Dunn's (p 0.076 to 0.090)")
p='entries/tanmy-2026/nb_src.py'
s=open(p).read()
blocks=s.split('# %%')
out=[blocks[0]]
# find last index per claim
last={}
for i,b in enumerate(blocks):
    head=b.split('\n',1)[0]
    if 'tags=claim:' in head:
        last[head.split('tags=claim:')[1].strip()]=i
for i,b in enumerate(blocks[1:],start=1):
    out.append(b)
    for cid,j in last.items():
        if j==i and cid in R:
            txt=R[cid]
            md='\n'.join('# '+l for l in __import__('textwrap').wrap(txt,98))
            out.append(' [markdown]\n'+md+'\n\n')
s='# %%'.join(out)
open(p,'w').write(s)
print([c for c in R if c not in last])
EOF
grep -c "Result:" entries/tanmy-2026/nb_src.py
```

```
[]
22
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/tanmy-2026/nb_src.py <<'EOF'
#
# | Claim | Outcome |
# |---|---|
# | table1-percent-change-consistent | reproduced |
# | fig1h-ap5-blocks-nmda | reproduced (assumed: the AP5 windows) |
# | fig1j-nmda-amplitude | reproduced (assumed: D1b baseline) |
# | fig1k-nmda-area | partially reproduced |
# | fig1-nmda-p7-p14-area-not-amplitude | reproduced |
# | fig2b-dnqx-blocks-ampa | reproduced |
# | fig2d-ampa-amplitude | partially reproduced |
# | fig2e-ampa-area | partially reproduced |
# | fig2-ampa-pairwise | partially reproduced |
# | fig2-ampa-residual-p21 | reproduced |
# | fig3b-mglur-antagonists-block-dhpg | blocked (metadata insufficient) |
# | fig3d-dhpg-amplitude | partially reproduced |
# | fig3e-dhpg-area | partially reproduced |
# | fig3-dhpg-p7-to-p14 | not reproduced (assumed: D1b baseline) |
# | fig4-relative-contributions | not reproduced |
# | ampa-declines-less-than-nmda-dhpg | reproduced |
# | fig5b-ap-probability-no-age-difference | blocked (metadata insufficient) |
# | fig5-ap-probability-bimodal | blocked (metadata insufficient) |
# | fig5c-frequency-dependence | reproduced |
# | table3-synaptic-10hz | not reproduced |
# | table3-synaptic-50hz | not reproduced |
# | table3-synaptic-100hz | not reproduced |
# | fig5-synaptic-developmental-decline | partially reproduced |
# | fig6-gaba-glycine-neonatal | not reproduced |
# | fig6de-gaba-glycine-regression | not reproduced |
# | agonist-spike-probability | blocked (metadata insufficient) |
#
# A failure to reproduce here may be a failure of this attempt, not of the paper: see the
# reasoning and the differences from the paper's method.
#
# **How the analysis differs from the paper's.** The paper measured ROIs it drew on the movies;
# the ROIs are not deposited, so every measure is taken from the authors' ROI-averaged traces in
# their Prism projects (and, for one file, the mean of the per-cell columns of the Excel
# workbook). Which Prism sheet holds the trace is inferred from its name (`pick_bath_sheet`). The
# baseline of the amplitude and area is not fixed by the paper: the pre-response level (D1b) is
# adopted and the first frame (D1a) shown. Recordings deposited more than once are counted once.
# For stimulation, the response windows are the authors' own cut windows, and those filed under
# more than one animal are dropped. The electrophysiology could not be used.
#
# **What was found about the dataset.** Seven traces are filed under two or more files, three of
# them under different agonists or age groups (`finding-duplicate-traces`); 26 stimulation response
# windows are shared by 28 of the 52 stimulation files, across animals and ages
# (`finding-stim-duplicate-windows`); the Prism projects carry sheets copied from other experiments
# (`finding-prism-template-sheets`); subject identifiers disagree with the authors' folder names
# and with dates of birth (`finding-subject-ids`); the imaging files hold no ROIs, traces or drug
# and stimulus times outside the embedded analysis files; and the whole-cell recordings carry no
# stimulus, agonist or cell labels (`finding-ephys-unlabelled`).
EOF
cd $TMPDIR && . venv/bin/activate && ./rundev.sh XXXX >/dev/null; python - <<'EOF'
import json
nb=json.load(open('/tmp/claude-1001/dev_out.ipynb'))
err=[c for c in nb['cells'] if c['cell_type']=='code' and any(o['output_type']=='error' for o in c['outputs'])]
print('errors',len(err)); print(len(nb['cells']))
EOF
date -u
```

```
errors 0
88
Sat Dec 12 09:10:11 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
sed -i 's/# \*\*What was found about the dataset.\*\* Seven traces are filed under two or more files, three of\n//' entries/tanmy-2026/nb_src.py && python - <<'EOF'
p='entries/tanmy-2026/nb_src.py'; s=open(p).read()
s=s.replace("""# **What was found about the dataset.** Seven traces are filed under two or more files, three of
# them under different agonists or age groups (`finding-duplicate-traces`);""","""# **What was found about the dataset.** Eight bath-application traces are each filed in two or
# three files, four of them under different agonists or age groups (`finding-duplicate-traces`);""")
open(p,'w').write(s)
EOF
python tools/entry.py --help 2>&1 | head -30; ls schemas; sed -n 1,80p entries/fouke-2025/requirements.lock.txt | head -5
```

```
usage: entry.py [-h] [--output-dir OUTPUT_DIR] [--timeout TIMEOUT]
                [--max-minutes MAX_MINUTES] [--fresh] [--python PYTHON]
                [--before BEFORE]
                {lock,check,run,all,handover,upgrade-python,hash}
                entry [entry ...]

Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
requirements.lock.txt with every version pinned.

`check` validates entry.yaml, and the claims and attempt files that mention
the entry, against the schemas, and applies the conventions that keep a result
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
mv entries/tanmy-2026/nb_src.py $TMPDIR/nb_src.py && cd $TMPDIR && sed -i 's#E/nb_src.py#TMP_NB#; s#^E=.*#E=entries/tanmy-2026#' rundev.sh && sed -i 's#\$TMP_NB#/tmp/claude-1001/nb_src.py#; s#TMP_NB#/tmp/claude-1001/nb_src.py#' rundev.sh && head -3 rundev.sh && . venv/bin/activate && python mknb.py nb_src.py entries/tanmy-2026/reproduce_tanmy_2026.ipynb
```

```
E=entries/tanmy-2026
sed 's#^recs = tanmy.load_all(assets)#import pickle; recs = pickle.load(open("/tmp/claude-1001/recs.pkl","rb"))#' /tmp/claude-1001/nb_src.py > dev_nb.py && python mknb.py dev_nb.py dev.ipynb >/dev/null && cp $E/tanmy.py . && jupyter nbconvert --to notebook --execute dev.ipynb --output dev_out.ipynb --ExecutePreprocessor.timeout=1200 --allow-errors >/dev/null 2>&1
python - "$@" <<'PY'
88 cells
Shell cwd was reset to
```

**Agent**

Now entry.yaml, requirements.in, README.

**Agent calls Bash**

```bash
cd entries/tanmy-2026 && cat > requirements.in <<'EOF'
h5py
ipykernel
numpy
pandas
remfile
requests
scipy
statsmodels
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: tanmy-2026
type: reproduction
title: Development of calcium signaling in MNTB neurons (Tanmy, Wang and Lu 2026)
description: Tests the findings of Tanmy, Wang and Lu (2026) on dandiset 002058, which holds the GCaMP6f
  movies of mouse MNTB slices with the authors' own Excel and Prism analysis files embedded, and ten
  whole-cell recordings. It measures the calcium responses to bath NMDA, AMPA, 3,5-DHPG and GABA with
  glycine, and to afferent stimulation at 10, 50 and 100 Hz, across postnatal ages, from the authors'
  ROI-averaged traces, since the ROIs are not deposited. The whole-cell recordings carry no stimulus
  labels and could not be used.
license: Apache-2.0
notebooks:
- path: reproduce_tanmy_2026.ipynb
  title: Reproducing Tanmy, Wang and Lu (2026) from dandiset 002058
  runtime_minutes: 5
helpers:
- tanmy.py
related:
- id: dandi:002058/0.261204.1934
  relation: uses_data
- id: doi:10.1007/s10162-026-01066-8
  relation: reproduces
EOF
cd ../.. && python tools/entry.py lock entries/tanmy-2026 2>&1 | tail -3; date -u
```

```
wrote tanmy-2026/requirements.lock.txt (Python 3.13, with hashes)
Sat Dec 12 09:10:29 UTC 2026
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/tanmy-2026 2>&1 | tail -25; date -u
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-tanmy-2026 in executed/tanmy-2026/.venv/share/jupyter/kernels/registry-tanmy-2026
0 error(s)
pass  reproduce_tanmy_2026.ipynb  (231 s)
Sat Dec 12 09:14:42 UTC 2026
```

**Agent calls Bash**

```bash
ls executed/tanmy-2026/; python - <<'EOF'
import json,glob
a=json.load(open(glob.glob('executed/tanmy-2026/*.ipynb')[0]))
b=json.load(open('/tmp/claude-1001/dev_out.ipynb'))
def outs(nb): return [''.join(''.join(o.get('text','')) for o in c.get('outputs',[]) if o['output_type']=='stream') for c in nb['cells'] if c['cell_type']=='code']
oa,ob=outs(a),outs(b)
print(len(oa),len(ob))
for i,(x,y) in enumerate(zip(oa,ob)):
    if x!=y: print('DIFF cell',i, x[:200].replace('\n','|'), '||', y[:200].replace('\n','|'))
EOF
```

```
reproduce_tanmy_2026.ipynb
result.json
34 34
DIFF cell 0 streamed metadata and /scratch of 251 files from dandiset 002058 version 0.261204.1934 in 205 s| || streamed metadata and /scratch of 251 files from dandiset 002058 version 0.261204.1934 in 0 s|
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && python - <<'EOF'
import json,h5py,remfile,numpy as np,time
r=json.load(open('survey.json'))
x=[x for x in r if 'sub-24-0829' in x['path']][0]
f=h5py.File(remfile.File(x['url']),'r')
sf=json.loads(f['scratch/source_files'][()])
a=f['acquisition']
for s in sf:
    objs=s['nwb_objects'].split('; ')
    shapes=[(o.split('/')[-1], a[o.split('/')[-1]]['data'].shape[0], a[o.split('/')[-1]]['starting_time'].attrs['rate'], a[o.split('/')[-1]].attrs['description'].split(';')[1]) for o in objs[:2]]
    print(s['original_name'], len(objs), shapes)
EOF
```

```
29Aug24-01 001.axgd 50 [('file_0_segment_0_channel_0', 8000, np.float64(20000.0), ' channel: I'), ('file_0_segment_0_channel_1', 8000, np.float64(20000.0), ' channel: V')]
29Aug24-01 002.axgd 50 [('file_1_segment_0_channel_0', 8000, np.float64(20000.0), ' channel: I'), ('file_1_segment_0_channel_1', 8000, np.float64(20000.0), ' channel: V')]
29Aug24-01 chart 001.axgd 1 [('file_2_segment_0_channel_0', 13338645, np.float64(50000.00000000001), ' channel: V')]
29Aug24-01 chart 002.axgd 1 [('file_3_segment_0_channel_0', 822346, np.float64(50000.00000000001), ' channel: V')]
29Aug24-01 chart 003.axgd 1 [('file_4_segment_0_channel_0', 13138688, np.float64(50000.00000000001), ' channel: V')]
29Aug24-02 001.axgd 50 [('file_5_segment_0_channel_0', 8000, np.float64(20000.0), ' channel: I'), ('file_5_segment_0_channel_1', 8000, np.float64(20000.0), ' channel: V')]
29Aug24-02 chart 001.axgd 1 [('file_6_segment_0_channel_0', 12518585, np.float64(50000.00000000001), ' channel: V')]
29Aug24-02 chart 002.axgd 1 [('file_7_segment_0_channel_0', 903557, np.float64(50000.00000000001), ' channel: V')]
29Aug24-03 001.axgd 50 [('file_8_segment_0_channel_0', 8000, np.float64(20000.0), ' channel: I'), ('file_8_segment_0_channel_1', 8000, np.float64(20000.0), ' channel: V')]
29Aug24-03 002.axgd 50 [('file_9_segment_0_channel_0', 8000, np.float64(20000.0), ' channel: I'), ('file_9_segment_0_channel_1', 8000, np.float64(20000.0), ' channel: V')]
29Aug24-03 003.axgd 50 [('file_10_segment_0_channel_0', 8000, np.float64(20000.0), ' channel: I'), ('file_10_segment_0_channel_1', 8000, np.float64(20000.0), ' channel: V')]
29Aug24-03 chart 002.axgd 1 [('file_11_segment_0_channel_0', 742209, np.float64(50000.00000000001), ' channel: V')]
29Aug24-03 chart 003.axgd 1 [('file_12_segment_0_channel_0', 1075772, np.float64(50000.00000000001), ' channel: V')]
29Aug24-03 chart 004.axgd 1 [('file_13_segment_0_channel_0', 664776, np.float64(50000.00000000001), ' channel: V')]
29Aug24-03 chart 005.axgd 1 [('file_
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && timeout 600 python - <<'EOF'
import json,h5py,remfile,numpy as np,time
r=json.load(open('survey.json'))
x=[x for x in r if 'sub-24-0829' in x['path']][0]
f=h5py.File(remfile.File(x['url']),'r')
t=time.time()
d=f['acquisition/file_22_segment_0_channel_0/data']; conv=d.attrs['conversion']; off=d.attrs.get('offset',0)
v=d[:].astype(float)*conv*1000+off*1000; fs=50000
print('load',time.time()-t, v.min(), v.max(), np.median(v))
dv=np.abs(np.diff(v))
art=np.where(dv>np.percentile(dv,99.99))[0]
sec=np.bincount((art//fs).astype(int), minlength=300)
print('high dv per second:', sec.tolist())
up=np.where((v[1:]>-20)&(v[:-1]<=-20))[0]
print('crossings -20mV:',len(up),'per s:',np.bincount((up//fs).astype(int),minlength=300).tolist())
EOF
```

```
load 1.055443525314331 -69.25 124.1875 -53.625
high dv per second: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 10, 10, 10, 10, 10, 10, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 72, 92, 82, 82, 80, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 64, 157, 183, 194, 178, 89, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 7, 26, 43, 49, 28, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
crossings -20mV: 821 per s: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 9, 11, 10, 10, 10, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 25, 50, 51, 51, 51, 28, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 66, 101, 101, 101, 101, 38, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && timeout 600 python - <<'EOF'
import json,h5py,remfile,numpy as np
r=json.load(open('survey.json'))
x=[x for x in r if 'sub-24-0829' in x['path']][0]
f=h5py.File(remfile.File(x['url']),'r')
d=f['acquisition/file_22_segment_0_channel_0/data']; conv=d.attrs['conversion']
v=d[:].astype(float)*conv*1000; fs=50000
print('offset',d.attrs.get('offset'), 'unit', d.attrs.get('unit'))
dv=np.diff(v)
print('dv percentiles', np.percentile(np.abs(dv),[50,99,99.9,99.99,99.999]))
# around the 10 Hz train at ~121 s
i0=121*fs
seg=v[i0:i0+int(0.25*fs)]
big=np.where(np.abs(np.diff(seg))>5)[0]
print('big dv idx', big[:40], np.round(np.diff(seg)[big[:40]],1))
k=big[0]
print('trace around first event (every sample, ms):')
print(np.round(seg[k-5:k+150:2],1).tolist())
EOF
```

```
offset 0.0 unit volts
dv percentiles [ 0.0625      0.21875     2.59375    14.25       20.18750062]
big dv idx [ 5634  5635  5636  5637  5638  5639  5640  5641  5642  5643  5645  5646
  5647  5648  5649  5650  5651 10588 10589 10590 10591 10592 10593 10594
 10595 10596 10597 10598 10599 10600 10601 10602 10603 10604 10605 10606] [ 22.3  21.1  18.9  16.9  15.2  13.9  12.7  11.3  10.2  12.8 -22.5 -17.8
 -14.1 -11.2  -8.9  -7.4  -5.9  16.2  22.3  20.   17.8  15.9  14.4  13.1
  11.8  10.7   9.9   9.9 -19.9 -20.1 -15.7 -12.3 -10.   -8.2  -6.6  -5.3]
trace around first event (every sample, ms):
[-54.4, -54.3, -54.4, -32.3, 7.7, 39.9, 66.5, 88.0, 97.7, 57.4, 32.2, 15.9, 5.4, -0.7, -3.2, -3.9, -3.9, -4.2, -5.6, -7.8, -11.0, -14.7, -18.8, -22.7, -26.5, -30.0, -33.1, -35.9, -38.4, -40.5, -42.2, -43.7, -44.8, -45.9, -46.7, -47.3, -47.9, -48.3, -48.7, -49.1, -49.3, -49.8, -49.9, -50.1, -50.1, -50.2, -50.4, -50.4, -50.5, -50.5, -50.5, -50.4, -50.4, -50.4, -50.4, -50.4, -50.5, -50.5, -50.4, -50.5, -50.5, -50.6, -50.5, -50.7, -50.7, -50.6, -50.7, -50.6, -50.6, -50.6, -50.8, -50.8, -50.9, -50.9, -50.9, -51.0, -51.0, -51.0]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && timeout 900 python - <<'EOF'
import json,h5py,remfile,numpy as np
r=json.load(open('survey.json'))
x=[x for x in r if 'sub-24-0829' in x['path']][0]
f=h5py.File(remfile.File(x['url']),'r')
sf=json.loads(f['scratch/source_files'][()]); fs=50000
for s in sf:
    if 'chart' not in s['original_name']: continue
    k=s['nwb_objects'].split('/')[-1]
    d=f['acquisition'][k]['data']; v=d[:].astype(float)*d.attrs['conversion']*1000
    up=np.where((v[1:]>-20)&(v[:-1]<=-20))[0]
    if len(up)<5: print(s['original_name'],'crossings',len(up)); continue
    # group into trains: gap > 0.5 s
    gaps=np.where(np.diff(up)>0.5*fs)[0]
    starts=np.r_[0,gaps+1]; ends=np.r_[gaps,len(up)-1]
    tr=[]
    for a,b in zip(starts,ends):
        n=b-a+1
        if n<3: continue
        isi=np.median(np.diff(up[a:b+1]))/fs
        # width above -20 of each event (samples)
        w=[]
        for i in up[a:b+1][:50]:
            j=i+1
            while j<len(v) and v[j]>-20: j+=1
            w.append(j-i)
        tr.append(f"n{n} f{1/isi:.0f}Hz dur{(up[b]-up[a])/fs:.1f}s w{np.median(w)/50:.2f}ms")
    print(s['original_name'], len(v)/fs, 's;', tr)
EOF
```

```
29Aug24-01 chart 001.axgd 266.7729 s; ['n51 f10Hz dur5.0s w0.24ms', 'n245 f48Hz dur5.0s w0.24ms', 'n501 f99Hz dur5.0s w0.24ms']
29Aug24-01 chart 002.axgd 16.44692 s; ['n284 f52Hz dur5.0s w0.28ms']
29Aug24-01 chart 003.axgd 262.77376 s; ['n52 f10Hz dur4.9s w0.28ms', 'n296 f52Hz dur5.0s w0.28ms', 'n541 f100Hz dur5.0s w0.28ms']
29Aug24-02 chart 001.axgd 250.3717 s; ['n51 f10Hz dur5.0s w0.16ms', 'n271 f54Hz dur5.0s w0.20ms', 'n520 f103Hz dur5.0s w0.16ms']
29Aug24-02 chart 002.axgd 18.07114 s; ['n257 f51Hz dur5.0s w0.24ms']
29Aug24-03 chart 002.axgd 14.84418 s; ['n257 f51Hz dur5.0s w0.26ms']
29Aug24-03 chart 003.axgd 21.51544 s; ['n257 f51Hz dur5.0s w0.24ms']
29Aug24-03 chart 004.axgd crossings 0
29Aug24-03 chart 005.axgd crossings 0
29Aug24-04 chart 001.axgd 55.45884 s; ['n88 f31Hz dur3.4s w0.04ms']
29Aug24-04 chart 002.axgd 265.14548 s; ['n54 f10Hz dur5.0s w0.22ms', 'n269 f52Hz dur5.0s w0.24ms', 'n513 f101Hz dur5.0s w0.22ms']
29Aug24-04 chart 003.axgd 300.0 s; ['n51 f10Hz dur5.0s w0.16ms', 'n269 f53Hz dur5.0s w0.14ms', 'n517 f101Hz dur5.0s w0.18ms']
29Aug24-05 chart 001.axgd 300.0 s; ['n51 f10Hz dur5.0s w0.72ms', 'n256 f51Hz dur5.0s w0.66ms', 'n508 f101Hz dur5.0s w0.55ms']
29Aug24-06 chart 001.axgd crossings 0
29Aug24-06 chart 002.axgd 300.0 s; ['n358 f102Hz dur4.1s w0.04ms']
29Aug24-07 chart 001.axgd 300.0 s; ['n52 f10Hz dur5.0s w0.06ms', 'n253 f50Hz dur5.0s w0.06ms', 'n500 f99Hz dur5.0s w0.06ms']
29Aug24-07 chart 002.axgd crossings 0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat >> entries/tanmy-2026/tanmy.py <<'EOF'


# ---------------------------------------------------------------- whole-cell recordings
AP_THRESHOLD_MV = -20.0   # Methods, Afferent Stimulation: "threshold at -20 mV"
AP_MIN_WIDTH_MS = 0.1     # standard choice: a crossing must stay above threshold this long,
                          # to reject the stimulus artifacts (about 0.04 ms wide)
ARTIFACT_DV_MV = 8.0      # standard choice: a jump of more than 8 mV in one 20-us sample marks a
                          # stimulus artifact (AP upstrokes rise by less per sample)
TRAIN_GAP_S = 0.5


def chart_events(v: np.ndarray, fs: float) -> dict:
    """Stimulus trains and AP counts in one continuous current-clamp chart (mV).

    Trains are found from the stimulus artifacts and threshold crossings (any event),
    grouped when less than TRAIN_GAP_S apart; a train lasting 4 to 6 s is kept, its
    frequency is the median event rate rounded to 10, 50 or 100 Hz, and its pulse count
    is 5 s times that frequency (Methods: 50, 250 and 500 pulses). APs are upward
    crossings of AP_THRESHOLD_MV that stay above it for at least AP_MIN_WIDTH_MS, within
    the train and up to one interval after it."""
    dv = np.abs(np.diff(v))
    art = np.where(dv > ARTIFACT_DV_MV)[0]
    up = np.where((v[1:] > AP_THRESHOLD_MV) & (v[:-1] <= AP_THRESHOLD_MV))[0] + 1
    ev = np.unique(np.r_[art, up])
    trains = []
    if len(ev) < 3:
        return {"trains": trains}
    # merge samples of one event (within 1 ms)
    ev = ev[np.r_[True, np.diff(ev) > fs * 0.001]]
    gaps = np.where(np.diff(ev) > TRAIN_GAP_S * fs)[0]
    for a, b in zip(np.r_[0, gaps + 1], np.r_[gaps, len(ev) - 1]):
        dur = (ev[b] - ev[a]) / fs
        if not 4.0 <= dur <= 6.0 or b - a < 10:
            continue
        rate = (b - a) / dur
        f = min((10, 50, 100), key=lambda c: abs(np.log(rate / c)))
        if abs(np.log(rate / f)) > np.log(1.3):
            continue
        i0, i1 = ev[a], ev[b] + int(fs / f)
        n_ap = 0
        w_min = int(round(AP_MIN_WIDTH_MS * fs / 1000))
        for i in up[(up >= i0) & (up <= i1)]:
            if np.all(v[i:i + w_min] > AP_THRESHOLD_MV):
                n_ap += 1
        trains.append({"freq": f, "rate": rate, "start_s": i0 / fs, "duration_s": dur,
                       "pulses": 5 * f, "aps": n_ap, "ap_prob": n_ap / (5 * f)})
    return {"trains": trains}


def ephys_cells(asset_id: str, path: str) -> pd.DataFrame:
    """Every stimulation train in the chart (continuous) recordings of one whole-cell
    file, with the cell taken from the AxoGraph file name prefix ('29Aug24-05')."""
    for attempt in range(4):
        try:
            f = h5py.File(remfile.File(_s3_url(asset_id)), "r")
            sf = json.loads(f["scratch/source_files"][()])
            age = f["general/subject/age"][()].decode()
            rows = []
            for s in sf:
                if "chart" not in s["original_name"]:
                    continue
                cell = s["original_name"].split(" ")[0]
                for obj in s["nwb_objects"].split("; "):
                    g = f[obj.strip()]
                    if "channel: V" not in g.attrs["description"]:
                        continue
                    d = g["data"]
                    fs = float(g["starting_time"].attrs["rate"])
                    v = d[:].astype(float) * float(d.attrs["conversion"]) * 1000
                    for t in chart_events(v, fs)["trains"]:
                        rows.append({"path": path, "age": age, "cell": cell, "chart": s["original_name"], **t})
            f.close()
            return pd.DataFrame(rows)
        except OSError as e:
            err = e
            time.sleep(3 * (attempt + 1))
    raise RuntimeError(f"{path}: {err!r}")
EOF
cd $TMPDIR && cp entries/tanmy-2026/tanmy.py . && . venv/bin/activate && timeout 1800 python - <<'EOF'
import tanmy, time, resource, pandas as pd, pickle
A=tanmy.list_assets()
E=A[A.path.str.contains(r'sub-24-0829|sub-24-0912')]
t=time.time()
out=[tanmy.ephys_cells(r.asset_id,r.path) for r in E.itertuples()]
print(time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
df=pd.concat(out); pd.set_option('display.width',200); print(df.drop(columns=['path']).round(3).to_string())
EOF
```

```
22.983969688415527 0.722292
     age        cell                      chart  freq     rate  start_s  duration_s  pulses   aps  ap_prob
0    P7D  29Aug24-01  29Aug24-01 chart 001.axgd    10    9.942  121.330       5.029      50    51    1.020
1    P7D  29Aug24-01  29Aug24-01 chart 001.axgd    50   48.484  191.694       5.033     250   245    0.980
2    P7D  29Aug24-01  29Aug24-01 chart 001.axgd   100   99.322  241.924       5.034     500   501    1.002
3    P7D  29Aug24-01  29Aug24-01 chart 002.axgd    50   52.433    7.772       5.035     250   284    1.136
4    P7D  29Aug24-01  29Aug24-01 chart 003.axgd    10   10.310  120.442       4.947      50    52    1.040
5    P7D  29Aug24-01  29Aug24-01 chart 003.axgd    50   52.810  186.097       5.037     250   296    1.184
6    P7D  29Aug24-01  29Aug24-01 chart 003.axgd   100  102.892  241.497       5.034     500   541    1.082
7    P7D  29Aug24-02  29Aug24-02 chart 001.axgd    10    9.991  123.326       5.004      50    51    1.020
8    P7D  29Aug24-02  29Aug24-02 chart 001.axgd    50   53.663  181.357       5.031     250   271    1.084
9    P7D  29Aug24-02  29Aug24-02 chart 001.axgd   100  103.199  240.505       5.029     500   467    0.934
10   P7D  29Aug24-02  29Aug24-02 chart 002.axgd    50   50.999   10.328       5.020     250   257    1.028
11   P7D  29Aug24-03  29Aug24-03 chart 002.axgd    50   50.999    6.785       5.020     250   257    1.028
12   P7D  29Aug24-03  29Aug24-03 chart 003.axgd    50   50.999   12.652       5.020     250   257    1.028
13   P7D  29Aug24-03  29Aug24-03 chart 005.axgd   100   86.215  242.698       4.825     500     0    0.000
14   P7D  29Aug24-04  29Aug24-04 chart 001.axgd    50   50.624   11.056       4.998     250     0    0.000
15   P7D  29Aug24-04  29Aug24-04 chart 002.axgd    10   10.627  127.478       4.987      50    54    1.080
16   P7D  29Aug24-04  29Aug24-04 chart 002.axgd    50   52.878  180.743       5.030     250   269    1.076
17   P7D  29Aug24-04  29Aug24-04 chart 002.axg
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && timeout 600 python - <<'EOF'
import json,h5py,remfile,numpy as np
r=json.load(open('survey.json'))
x=[x for x in r if 'sub-24-0829' in x['path']][0]
f=h5py.File(remfile.File(x['url']),'r')
a=f['acquisition']
for k in ['file_7_segment_0_channel_0','file_11_segment_0_channel_0','file_12_segment_0_channel_0','file_3_segment_0_channel_0']:
    v=a[k]['data'][:]
    print(k, len(v), v[:5], hash(v[:200000].tobytes()))
sf=json.loads(f['scratch/source_files'][()])
for s in sf:
    if s['original_name'] in ('29Aug24-02 chart 002.axgd','29Aug24-03 chart 002.axgd','29Aug24-03 chart 003.axgd'): print(s['original_name'], s['source_md5'])
EOF
```

```
file_7_segment_0_channel_0 903557 [-1732 -1732 -1731 -1735 -1735] 5845021969449952005
file_11_segment_0_channel_0 742209 [-1805 -1805 -1812 -1813 -1813] -5872445438825054923
file_12_segment_0_channel_0 1075772 [-1717 -1717 -1721 -1723 -1721] -5055913518634612822
file_3_segment_0_channel_0 822346 [-1810 -1810 -1813 -1812 -1809] -277301446589547270
29Aug24-02 chart 002.axgd c9d56ca609a7f10fac084d456c3a6847
29Aug24-03 chart 002.axgd 9351aeef25dcac45765b5d3c13b3d757
29Aug24-03 chart 003.axgd 312addc6e0d61e186e255c3a803b7078
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='nb_src.py'; s=open(p).read()
a=s.index('# %% [markdown]\n# ## Electrophysiology claims (blocked)')
b=s.index('# %% [markdown]\n# ## Summary')
new='''# %% [markdown]
# ## Whole-cell recordings
#
# The ten AxoGraph files store current-clamp voltage series named only by source file, channel and
# segment (`finding-ephys-unlabelled`): no stimulus channel, frequency, agonist or cell label. The
# continuous "chart" recordings do show the 5-s trains, through their stimulus artifacts, so the
# trains and their frequency are recovered from the voltage itself (`tanmy.chart_events`): events
# (artifacts, or -20 mV crossings) closer than 0.5 s form a train; a train of 4 to 6 s is kept and
# its frequency is its event rate rounded to 10, 50 or 100 Hz. APs are -20 mV crossings (Methods)
# that stay above -20 mV for at least 0.1 ms, a standard choice to reject the artifacts (about
# 0.04 ms wide, which also cross -20 mV); the outcome rests on it, so 0.05 and 0.2 ms are shown.
# AP probability is APs over pulses (5 s x frequency: 50, 250, 500; Methods). The cell is the
# AxoGraph file prefix (one per recorded cell); when a cell has several trains at a frequency,
# the first is used (reading a) or their mean (reading b). The ages are the files' ages.

# %%
t0 = time.time()
E = pd.concat([tanmy.ephys_cells(r.asset_id, r.path) for r in assets.itertuples()
               if any(r.path == q["path"] for q in recs if tanmy.kind_of(q) == "ephys")], ignore_index=True)
E["age_d"] = E.age.str.extract(r"P(\\d+)D")[0].astype(int)
E["group"] = E.age_d.map(tanmy.AGE_GROUP)
print(f"read the chart recordings of {E.path.nunique()} files in {time.time() - t0:.0f} s")
print("trains by frequency:", E.freq.value_counts().sort_index().to_dict(),
      "; event rate range per frequency:", E.groupby("freq").rate.agg(["min", "max"]).round(1).to_dict("index"))
print("trains whose detected duration is 4.5 to 5.5 s:", int(E.duration_s.between(4.5, 5.5).sum()), "of", len(E))
cells_all = E.groupby("group").cell.nunique().reindex(["P7", "P14", "P21"])
print("cells with at least one train, by age group:", cells_all.to_dict(), "; paper, Fig. 5B: 29, 20, 16")

def per_cell(E, how):
    g = E.sort_values(["cell", "chart", "start_s"]).groupby(["group", "cell", "freq"])
    return (g.first() if how == "first" else g.mean(numeric_only=True))[["ap_prob"]].reset_index()

# width variants
W = {}
for w in (0.05, 0.1, 0.2):
    tanmy.AP_MIN_WIDTH_MS = w
    W[w] = E if w == 0.1 else pd.concat([tanmy.ephys_cells(r.asset_id, r.path) for r in assets.itertuples()
                                       if any(r.path == q["path"] for q in recs if tanmy.kind_of(q) == "ephys")],
                                      ignore_index=True).assign(group=lambda d: d.age.str.extract(r"P(\\d+)D")[0].astype(int).map(tanmy.AGE_GROUP))
tanmy.AP_MIN_WIDTH_MS = 0.1

# %% [markdown]
# ## fig5b-ap-probability-no-age-difference
#
# > Afferent stimulation at 10, 50 and 100 Hz evokes APs in MNTB neurons with no significant
# > difference in AP probability among P7 (N = 29), P14 (N = 20) and P21 (N = 16), the mean being
# > about 50%.

# %% tags=claim:fig5b-ap-probability-no-age-difference
for w, Ew in W.items():
    for how in ("first", "mean"):
        pc = per_cell(Ew, how)
        print(f"--- AP width >= {w} ms, train per cell: {how}")
        for f in (10, 50, 100):
            d = pc[pc.freq == f]
            gs = [d[d.group == g].ap_prob.values for g in ("P7", "P14", "P21")]
            om = tanmy.omnibus(gs)
            print(f"   {f:3d} Hz: mean % P7/P14/P21 {100*np.mean(gs[0]):.1f}/{100*np.mean(gs[1]):.1f}/{100*np.mean(gs[2]):.1f} "
                  f"(cells {[len(g) for g in gs]}); {om['test']} p {om['p']:.3f} (ANOVA {om['anova_p']:.3f}, KW {om['kruskal_p']:.3f})")
        pooled = pc.groupby(["group", "cell"]).ap_prob.mean().reset_index()
        gs = [pooled[pooled.group == g].ap_prob.values for g in ("P7", "P14", "P21")]
        om = tanmy.omnibus(gs)
        print(f"   pooled over frequencies: mean % P7/P14/P21 {100*np.mean(gs[0]):.1f}/{100*np.mean(gs[1]):.1f}/{100*np.mean(gs[2]):.1f} "
              f"(cells {[len(g) for g in gs]}); {om['test']} p {om['p']:.3f}; overall mean over cells {100*pooled.ap_prob.mean():.1f}%; "
              f"per frequency {[round(100*pc[pc.freq == f].ap_prob.mean(), 1) for f in (10, 50, 100)]}")
        for g in ("P7", "P14", "P21"):
            d = pc[pc.group == g]
            gs = [d[d.freq == f].ap_prob.values for f in (10, 50, 100)]
            print(f"   across frequencies within {g}: {tanmy.omnibus(gs)['test']} p {tanmy.omnibus(gs)['p']:.3f}")
        if how == "first":
            import statsmodels.formula.api as smf
            import statsmodels.api as sm
            mod = smf.ols("ap_prob ~ C(group) * C(freq)", data=pc).fit()
            print("   two-way ANOVA (variant):", sm.stats.anova_lm(mod, typ=2)["PR(>F)"].round(3).to_dict())

# %% [markdown]
# ## fig5-ap-probability-bimodal
#
# > AP probability is bimodal; about half the cells fire with high probability while the others mostly
# > fail to fire (EPSPs only), and some cells fire more than one AP per pulse.

# %% tags=claim:fig5-ap-probability-bimodal
for w, Ew in W.items():
    pc = per_cell(Ew, "first")
    cellp = pc.groupby("cell").ap_prob.mean()
    print(f"AP width >= {w} ms: cells {len(cellp)}; fraction above 50% {np.mean(cellp > 0.5):.2f}; "
          f"below 20% or above 80% {np.mean((cellp < 0.2) | (cellp > 0.8)):.2f}; "
          f"cells above 100% at some frequency {int((pc.groupby('cell').ap_prob.max() > 1).sum())}")
    print("   histogram of per-cell AP probability (bins of 0.2 up to 1.2, then above):",
          np.histogram(np.clip(cellp, 0, 1.3), bins=[0, .2, .4, .6, .8, 1.0, 1.2, 2.5])[0].tolist())

# %% [markdown]
# ## agonist-spike-probability (blocked)
#
# Spikes during bath agonists need to know which chart recordings, and which part of them, were
# made during NMDA or AMPA. Nothing in the files says so (no agonist named in any AxoGraph file
# name, note or series), so this claim is blocked.

'''
s=s[:a]+new+s[b:]
open(p,'w').write(s)
EOF
date -u
```

```
Sat Dec 12 09:17:12 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/tanmy-2026 && python - <<'EOF'
p='tanmy.py'; s=open(p).read()
old=s[s.index('        i0, i1 = ev[a], ev[b] + int(fs / f)'):s.index('    return {"trains": trains}\n\n\ndef ephys_cells')]
new='''        i0, i1 = ev[a], ev[b] + int(fs / f)
        row = {"freq": f, "rate": rate, "start_s": i0 / fs, "duration_s": dur, "pulses": 5 * f}
        cand = up[(up >= i0) & (up <= i1)]
        for w in AP_WIDTHS_MS:
            w_min = int(round(w * fs / 1000))
            n_ap = int(sum(np.all(v[i:i + w_min] > AP_THRESHOLD_MV) for i in cand))
            row[f"ap_prob_w{w}"] = n_ap / (5 * f)
        row["ap_prob"] = row[f"ap_prob_w{AP_MIN_WIDTH_MS}"]
        trains.append(row)
'''
s=s.replace(old,new)
s=s.replace('''TRAIN_GAP_S = 0.5
''','''TRAIN_GAP_S = 0.5
AP_WIDTHS_MS = (0.05, 0.1, 0.2)  # the main width and two variants
''')
s=s.replace('''    crossings of AP_THRESHOLD_MV that stay above it for at least AP_MIN_WIDTH_MS, within
    the train and up to one interval after it."""''','''    crossings of AP_THRESHOLD_MV that stay above it for at least AP_MIN_WIDTH_MS (and, as
    variants, the other AP_WIDTHS_MS), within the train and up to one interval after it."""''')
open(p,'w').write(s)
EOF
cd $TMPDIR && python - <<'EOF'
p='nb_src.py'; s=open(p).read()
a=s.index('# width variants')
b=s.index('tanmy.AP_MIN_WIDTH_MS = 0.1\n')+len('tanmy.AP_MIN_WIDTH_MS = 0.1\n')
s=s[:a]+'''# width variants: the same trains with the AP counted at each minimum width
W = {w: E.assign(ap_prob=E[f"ap_prob_w{w}"]) for w in tanmy.AP_WIDTHS_MS}
'''+s[b:]
open(p,'w').write(s)
EOF
cd $TMPDIR && . venv/bin/activate && cp entries/tanmy-2026/tanmy.py . && sed 's#^recs = tanmy.load_all(assets)#import pickle; recs = pickle.load(open("/tmp/claude-1001/recs.pkl","rb"))#' nb_src.py > dev_nb.py && python - <<'EOF'
# run only the needed parts quickly as a script
src=open('/tmp/claude-1001/dev_nb.py').read()
import re
cells=re.split(r'^# %%.*$',src,flags=re.M)
code=[c for c in cells if not c.strip().startswith('# ') or 'import' in c]
# execute setup cell, then the ephys cells
setup=cells[1]
start=[i for i,c in enumerate(cells) if 't0 = time.time()' in c][0]
g={}
exec(setup,g)
for c in cells[start:start+6]:
    if c.strip().startswith('# ') and 'import' not in c and '=' not in c: continue
    exec(c,g)
g['E'].to_pickle('/tmp/claude-1001/E.pkl')
EOF
date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 13, in <module>
  File "<string>", line 2, in <module>
NameError: name 'time' is not defined. Did you forget to import 'time'?
Sat Dec 12 09:17:24 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && time ./rundev.sh None fig5b bimodal 2>&1 | tail -80 | cut -c1-250
```

```
##### None
dedup          {10: [13, 8, 9], 50: [8, 16, 10], 100: [8, 14, 9]}
deposited      {10: [19, 19, 13], 50: [19, 19, 14], 100: [19, 19, 14]}
subject mean   {10: [13, 8, 9], 50: [8, 16, 10], 100: [8, 14, 9]}

##### None
GABA files by age (days): {1: 5, 2: 7, 3: 6, 7: 2, 8: 2, 14: 1, 21: 1}
dedup {1.0: 4, 2.0: 7, 3.0: 6, 7.0: 3}
deposited {1.0: 5, 2.0: 7, 3.0: 6, 7.0: 4}
subject mean {1.0: 4, 2.0: 7, 3.0: 6, 7.0: 3}

##### None
read the chart recordings of 10 files in 162 s
trains by frequency: {10: 88, 50: 82, 100: 81} ; event rate range per frequency: {10: {'min': 8.1, 'max': 12.8}, 50: {'min': 39.8, 'max': 58.5}, 100: {'min': 78.5, 'max': 129.1}}
trains whose detected duration is 4.5 to 5.5 s: 249 of 251
cells with at least one train, by age group: {'P7': 26, 'P14': 22, 'P21': 13} ; paper, Fig. 5B: 29, 20, 16

##### claim:fig5b-ap-probability-no-age-difference
--- AP width >= 0.05 ms, train per cell: first
    10 Hz: mean % P7/P14/P21 94.4/53.6/84.5 (cells [23, 18, 13]); Kruskal-Wallis p 0.179 (ANOVA 0.121, KW 0.179)
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import textwrap
p='nb_src.py'; s=open(p).read()
R={
"fig5b-ap-probability-no-age-difference":"""**Result: partially reproduced (resting on the 0.1 ms AP width, a standard choice).** The paper's test finds no age difference: with the first train per cell, Kruskal-Wallis p = 0.16, 0.18 and 0.18 at 10, 50 and 100 Hz and 0.14 pooled over frequencies (cells 26, 22 and 13 at P7, P14 and P21 against the paper's 29, 20 and 16), and no test is significant under any width or train reading (the parametric ANOVA, not the test normality selects, gives p = 0.030 to 0.042 at 50 Hz under some readings). The mean is not about 50%: 70.2% over cells pooled over frequencies (77.3, 71.0 and 65.1% at 10, 50 and 100 Hz), 55.8% with the 0.2 ms width. Within each age the probability does not differ across frequencies (p >= 0.26). The two-way ANOVA variant finds an age effect (p = 0.001).""",
"fig5-ap-probability-bimodal":"""**Result: partially reproduced (resting on the 0.1 ms AP width).** The distribution is bimodal (80% of 61 cells below 20% or above 80%) and 33 cells fire more than one AP per pulse at some frequency, but 62% of cells, not about half, are above 50%. With the 0.2 ms width the fraction is 0.54, within the 0.45 to 0.55 of the criterion, and the claim would be reproduced.""",
}
blocks=s.split('# %%'); last={}
for i,b in enumerate(blocks):
    h=b.split('\n',1)[0]
    if 'tags=claim:' in h: last[h.split('tags=claim:')[1].strip()]=i
out=[blocks[0]]
for i,b in enumerate(blocks[1:],start=1):
    out.append(b)
    for cid,j in last.items():
        if j==i and cid in R:
            out.append(' [markdown]\n'+'\n'.join('# '+l for l in textwrap.wrap(R[cid],98))+'\n\n')
s='# %%'.join(out)
s=s.replace("# | fig5b-ap-probability-no-age-difference, fig5-ap-probability-bimodal | blocked: electrophysiology without stimulus labels |","# | fig5b-ap-probability-no-age-difference, fig5-ap-probability-bimodal | tested (trains recovered from the stimulus artifacts) |")
s=s.replace("# | fig5b-ap-probability-no-age-difference | blocked (metadata insufficient) |\n# | fig5-ap-probability-bimodal | blocked (metadata insufficient) |","# | fig5b-ap-probability-no-age-difference | partially reproduced (assumed: AP width) |\n# | fig5-ap-probability-bimodal | partially reproduced (assumed: AP width) |")
s=s.replace("""# recordings (AxoGraph) with no labels for stimulation frequency, agonist or cell.""","""# recordings (AxoGraph) with no labels for stimulation frequency, agonist or cell; the stimulus
# trains are recovered from their artifacts in the voltage.""")
s=s.replace("""# more than one animal are dropped. The electrophysiology could not be used.""","""# more than one animal are dropped. In the whole-cell recordings the trains and their frequency
# are recovered from the stimulus artifacts, and an AP must stay above -20 mV for 0.1 ms; the
# recordings during bath agonists cannot be identified.""")
open(p,'w').write(s)
EOF
grep -n "fig5b\|Electrophysiology" $TMPDIR/nb_src.py | head; date -u
```

```
41:# | fig5b-ap-probability-no-age-difference, fig5-ap-probability-bimodal | tested (trains recovered from the stimulus artifacts) |
977:# ## fig5b-ap-probability-no-age-difference
983:# %% tags=claim:fig5b-ap-probability-no-age-difference
1071:# | fig5b-ap-probability-no-age-difference | partially reproduced (assumed: AP width) |
Sat Dec 12 09:20:48 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='mknb.py'; s=open(p).read()
s=s.replace('cells.append({"cell_type": "markdown", "metadata": {}, "source": text.splitlines(True)})','cells.append({"cell_type": "markdown", "id": f"c{len(cells):03d}", "metadata": {}, "source": text.splitlines(True)})')
s=s.replace('cells.append({"cell_type": "code", "metadata": meta,','cells.append({"cell_type": "code", "id": f"c{len(cells):03d}", "metadata": meta,')
open(p,'w').write(s)
EOF
. venv/bin/activate && python mknb.py nb_src.py entries/tanmy-2026/reproduce_tanmy_2026.ipynb && cd  && sed -i 's/runtime_minutes: 5/runtime_minutes: 8/' entries/tanmy-2026/entry.yaml && (python tools/entry.py all entries/tanmy-2026 > $TMPDIR/run2.log 2>&1; tail -3 $TMPDIR/run2.log)
```

```
96 cells
Installed kernelspec registry-tanmy-2026 in executed/tanmy-2026/.venv/share/jupyter/kernels/registry-tanmy-2026
0 error(s)
pass  reproduce_tanmy_2026.ipynb  (388 s)
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
nb=json.load(open('executed/tanmy-2026/reproduce_tanmy_2026.ipynb'))
for c in nb['cells']:
    t=str(c['metadata'].get('tags'))
    if c['cell_type']=='code' and any(k in t for k in ['fig5b','bimodal','finding-dup','sanity']):
        txt=''.join(''.join(o.get('text','')) for o in c['outputs'] if o['output_type']=='stream')
        print('####',t); print(txt[:1800])
    if c['cell_type']=='code' and any(o['output_type']=='error' for o in c['outputs']): print('ERROR in',t)
EOF
```

```
#### ['sanity']
Files by kind:
kind
AMPA     61
NMDA     60
stim     52
DHPG     44
GABA     24
ephys    10

Files by kind and age in days (from the NWB subject age):
age    1   2   3   7   8   13  14  15  21  22
kind                                         
AMPA    0   0   0  13   4   2  19   1  22   0
DHPG    0   0   0  16   2   2  12   0  11   1
GABA    5   7   6   2   2   0   1   0   1   0
NMDA    0   0   0  17   5   0  20   2  15   1
ephys   0   0   0   2   1   0   2   2   2   1
stim    0   0   0  18   1   0  17   2  14   0

[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p attempts/fouke-2025-01.yaml | head -150; date -u
```

```
schema_version: 3
id: fouke-2025-01
datasets:
- archive: dandi
  id: "001453"
  version: 0.250518.1950
  doi: 10.48324/dandi.001453/0.250518.1950
  relation: primary
paper: doi:10.1016/j.cub.2025.04.027
date: 2026-10-14
entry: fouke-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code (GitHub Actions)
    model: claude-opus-5-5
    protocol: pilot-5
  runner:
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "blocked_by\|assumed\|findings:\|^- about\|  kind:\|severity\|versions\|output:\|questions\|verifications\|missing_datasets\|author_notes" attempts/fouke-2025-01.yaml | head -40; sed -n '/^findings:/,$p' attempts/fouke-2025-01.yaml | head -60; python -c "
import json;s=json.load(open('schemas/attempt.schema.json'));print(list(s['properties'].keys()));print(json.dumps(s['properties']['outcomes']['items'].get('properties',{}).keys().__repr__()))
print(json.dumps(s['properties']['findings'],indent=0)[:2500])"
```

```
13:  kind: agent
39:  output: claim:stimulus-code-link
63:  output: claim:fig1d-dc-faster-all-codes
76:  output: claim:fig1d-median-velocity
94:  output: claim:fig1d-zf-forward-faster-than-static
108:  output: claim:fig1d-dc-no-modulation
130:  output: claim:fig1d-dc-faster-oblique
141:  output: claim:fig1g-follow-direction
152:  output: claim:fig1h-zf-higher-angular-acceleration
177:  output: claim:figs1e-dc-respond-less-monocular
191:  output: claim:fig1c-continuous-vs-bouts
200:  blocked_by: metadata_insufficient
206:  blocked_by: data_missing
212:  blocked_by: data_missing
216:  blocked_by: data_missing
220:  blocked_by: data_missing
224:  blocked_by: data_missing
228:  blocked_by: data_missing
233:  blocked_by: data_missing
237:  blocked_by: data_missing
[... 139 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/attempt.schema.json'))
f=s['properties']['findings']['items']['properties']; print([k for k in f]); print(json.dumps(f.get('notebook'))[:300]); print(json.dumps(f.get('output'))[:300])
print(json.dumps(s['properties']['provenance'])[:2500])
print(json.dumps(s['properties']['datasets'])[:800])
o=s['properties']['outcomes']['items']; print(o.get('required')); print(json.dumps(o['properties']['measured'])[:500]); print(json.dumps(o['properties']['blocked_by'])[:400])
"
```

```
['kind', 'statement', 'found', 'about', 'severity', 'datasets', 'versions', 'fixed_in', 'notebook', 'output']
{"description": "Path of the notebook within the entry whose code shows the finding.", "type": "string", "minLength": 1}
{"description": "Which output of that notebook shows the finding: a cell tag, as for an outcome.", "type": "string", "minLength": 1}
{"type": "object", "additionalProperties": false, "required": ["kind", "accountable"], "properties": {"kind": {"enum": ["agent", "person"]}, "accountable": {"description": "The person or organisation responsible for this attempt.", "type": "object", "additionalProperties": false, "required": ["name"], "properties": {"name": {"type": "string"}, "orcid": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{4}-[0-9]{4}-[0-9]{3}[0-9X]$"}, "ror": {"type": "string"}}}, "agent": {"description": "Required when kind is agent.", "type": "object", "additionalProperties": false, "required": ["harness", "model", "protocol"], "properties": {"harness": {"type": "string"}, "model": {"type": "string"}, "protocol": {"description": "Version of the reproduction protocol the agent followed.", "type": "string"}}}, "runner": {"description": "Where the attempt was run: the platform, and the run that wrote this record. Its other runs (verification rounds, revisions) are linked from their transcripts.", "type": "object", "additionalProperties": false, "required": ["platform"], "properties": {"platform": {"description": "The platform that ran it, e.g. GitHub Actions, or local for a person's machine.", "type": "string", "minLength": 1}, "url": {"description": "The run that wrote the record, e.g. https://github.com/<owner>/<repo>/actions/runs/<id>.", "type": "string", "pattern": "^https://"}}}, "author_notes": {"description": "The notes from the paper's authors that this attempt used (papers/author-notes/<paper>.yaml), each by its issue's address (docs/protocol.md, Author, step 1.6).", "type": "array", "minItems": 1, "uniqueItems": true, "item
[... 4 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "entries/tanmy-2026/README.md",
 "content": "# Tanmy, Wang & Lu (2026) from dandiset 002058\n\nTests the findings of [Tanmy, Wang & Lu (2026)](https://doi.org/10.1007/s10162-026-01066-8) on\n[DANDI:002058](https://dandiarchive.org/dandiset/002058/0.261204.1934), which holds the GCaMP6f\nmovies of mouse MNTB slices, with the authors' Excel and Prism analysis files embedded in each\nNWB file, and ten whole-cell current-clamp recordings. The ROIs the paper drew are not in the\nfiles, so every calcium measure is taken from the authors' ROI-averaged traces in their Prism\nprojects.\n\n| Claim | Outcome |\n|---|---|\n| Example ROIs: % change to NMDA, AMPA and DHPG (Table 1) | Reproduced |\n| AP5 abolishes the NMDA response | Reproduced (assumption) |\n| NMDA amplitude declines with age (32.7, 19.0, 2.7%) | Reproduced (assumption) |\n| NMDA area declines with age | Partially reproduced |\n| P7 to P14, NMDA area falls but amplitude not significantly | Reproduced |\n| DNQX abolishes the AMPA response | Reproduced |\n| AMPA amplitude and area decline with age | Partially reproduced (two claims) |\n| AMPA pairwise comparisons | Partially reproduced |\n| A residual AMPA response remains at P21 | Reproduced |\n| LY367385 with MPEP abolish the DHPG response | Blocked: metadata insufficient |\n| DHPG amplitude and area decline with age | Partially reproduced (two claims) |\n| DHPG declines from P7 to P14 and is nearly absent at P21 | Not reproduced (assumption) |\n| Relative contributions of the receptors at each age (Fig. 4) | Not reproduced |\n| AMPA declines less than NMDA and DHPG | Reproduced |\n| AP probability does not differ with age, mean about 50% | Partially reproduced (assumption) |\n| AP probability is bimodal | Partially reproduced (assumption) |\n| Synaptic responses increase with frequency | Reproduced |\n| Table 3, synaptic amplitude and area at 10, 50 and 100 Hz | Not reproduced (three claims) |\n| Synaptic responses decline with age at every frequency | Partially reproduced |\n| GABA/glycine responses at P1 to P7 differ (Fig. 6B, C) | Not reproduced |\n| GABA/glycine responses correlate with age (Fig. 6D, E) | Not reproduced |\n| Spikes during bath agonists | Blocked: metadata insufficient |\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the\nreasoning and the differences from the paper's method.\n\nThe amplitude and area are measured from the level just before the response, an assumption: the\npaper normalizes to the initial frame and does not say from which level the change is measured;\nthe notebook shows both. The dandiset files several identical traces under different animals,\nagonists or ages, and many stimulation response windows under more than one animal; each\nrecording is counted once, and the files as deposited are shown as a variant. The record, with\nthe reasons and the differences from the paper's method, is\n[`attempts/tanmy-2026-01.yaml`](../../attempts/tanmy-2026-01.yaml).\n\nChecks made: counts by agonist, age and kind against the paper; frame intervals of the traces\nagainst the Methods (3 s and 1 s); trace lengths against the movie frame counts; duplicate traces\nand windows; subject identifiers against the authors' folder names and dates of birth; and the\nstimulus trains in the whole-cell recordings against the Methods' 5-s trains at 10, 50 and 100 Hz.\nNo file records drug or stimulus times, so the clock of these events could not be checked.\n\n- `reproduce_tanmy_2026.ipynb`: the analysis. It takes about seven minutes, most of it streaming\n  the analysis files and the whole-cell recordings.\n- `tanmy.py`: listing and streaming the files, reading the embedded Prism projects and Excel\n  workbooks, choosing each recording's trace, the amplitude and area measures, the statistics of\n  the Methods, and the train and AP detection in the whole-cell recordings. Other notebooks on this\n  dandiset can import it.\n"
}
```

```
File created successfully at: entries/tanmy-2026/README.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "attempts/tanmy-2026-01.yaml",
 "content": "schema_version: 3\nid: tanmy-2026-01\ndatasets:\n- archive: dandi\n  id: \"002058\"\n  version: 0.261204.1934\n  doi: 10.48324/dandi.002058/0.261204.1934\n  relation: primary\npaper: doi:10.1007/s10162-026-01066-8\ndate: 2026-12-12\nentry: tanmy-2026\nprovenance:\n  kind: agent\n  accountable:\n    name: CatalystNeuro\n  agent:\n    harness: Claude Code\n    model: claude-opus-5-5\n    protocol: pilot-20\n  runner:\n    platform: GitHub Actions\n    url: https://github.com/encorescience/encore-registry/actions/runs/48952833749\noutcomes:\n- claim: table1-percent-change-consistent\n  outcome: reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:table1-percent-change-consistent\n  measured:\n  - 57.0\n  - 19.7\n  - 10.6\n  notes: The three example ROIs were identified by agonist, cell count and mean baseline, and\n    confirmed by finding every Table 1 per-cell peak among their cells (NMDA in sub-24-003-1, 8\n    cells, P8; AMPA in sub-24-038, 11 cells, P15; DHPG in sub-24-042-1, 9 cells, P14). The % change\n    of the means is 57.0, 19.7 and 10.6% with the first frame as baseline and 58.2, 19.9 and 10.6%\n    with the mean of the first 10 frames, all within tolerance. The NMDA per-cell baselines are\n    higher than Table 1's (35252 against 34109 for the first cell) while the peaks are identical.\n    The general statement has no criterion from the paper; as description, the coefficient of\n    variation across cells is 0.15, 0.05 and 0.04 for the raw baseline and 0.11, 0.11 and 0.23\n    for the % change.\n  deviations:\n  - The Excel workbooks of the three files are the data used; an average column and repeated\n    columns are removed to leave the cells. The Table 1 per-cell peaks are used to confirm the\n    identification, beyond the criterion's cell count and mean baseline.\n- claim: fig1h-ap5-blocks-nmda\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig1h-ap5-blocks-nmda\n  notes: Four files hold NMDA with AP5 (30-min recordings at P7 and P8). The amplitude in the\n    authors' AP5 window is 0.44, 0.009, 0.11 and 0.10 times the NMDA amplitude, below half in all\n    4 (reading a) and at most 20% in 3 of 4 (reading b).\n  deviations:\n  - The files do not record when AP5 or the second NMDA application arrived. The amplitude under\n    AP5 is measured in the authors' Prism sheet named for the AP5 response (or \"New AP5\"), as the\n    maximum over the window's first value; that this window is NMDA under AP5 is assumed from\n    its name.\n- claim: fig1j-nmda-amplitude\n  outcome: reproduced\n  assumed: true\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig1j-nmda-amplitude\n  measured:\n  - 32.98\n  - 19.31\n  - 1.75\n  notes: Under the adopted pre-response baseline (D1 reading b), with each recording counted once,\n    the means are 32.98 +/- 4.85% (N 22), 19.31 +/- 2.73% (N 21) and 1.75 +/- 0.72% (N 14), all\n    within the paper's SEMs, P7 > P14 > P21, Kruskal-Wallis p < 0.0001 (K-S normality failed).\n    From the first frame (reading a) the means are 26.27, 13.44 and 3.11%, P7 and P14 outside\n    tolerance, which would make the claim partially reproduced. As deposited (no duplicates\n    removed) the reading b means are 32.98, 20.05 and 1.53%, P21 just outside. The dandiset has\n    22, 22 and 16 NMDA files at P7-8, P14-15 and P21-22 (paper 22, 23, 16).\n  deviations:\n  - The paper does not say from which level the peak change is measured. The pre-response level\n    (mean of 5 frames ending at the lowest frame in the 2 min before the peak) is adopted, as the\n    field's standard F0 and because the authors' own Prism area analyses of these traces set their\n    baseline closer to it than to the first frame in 48 of 74 cases; the first frame is shown.\n  - Traces are the authors' ROI-averaged normalized traces from their Prism projects, chosen by\n    sheet name (tanmy.pick_bath_sheet); one file without a Prism project uses the mean of its\n    Excel per-cell columns. The ROIs are not deposited.\n  - Three traces filed twice are counted once, and one trace filed both as NMDA P14 and as DHPG\n    P7 is dropped (finding 1); the files as deposited are shown.\n- claim: fig1k-nmda-area\n  outcome: partially_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig1k-nmda-area\n  measured:\n  - 100.77\n  - 41.22\n  - 2.17\n  notes: Percent times minutes is the only units reading that brings the P7 mean within tolerance\n    (73.4 or 100.8 against 81.91; percent times seconds gives about 4400). Under the adopted\n    baseline (D1b, D2a, dedup) the means are 100.77, 41.22 and 2.17, P14 and P21 within tolerance,\n    P7 not. From the first frame they are 73.43, 25.31 and 9.40, P7 within, P14 and P21 not. Under\n    every reading the order is P7 > P14 > P21 and the Kruskal-Wallis p is below 0.0001; the\n    D2 reading (baseline crossing or baseline + 2 SD) changes the means by less than 2.\n  deviations:\n  - Units of the area (D3) are taken as percent times minutes, the unit of the authors' Prism\n    area analyses (x in minutes) and the only reading that brings the P7 mean within tolerance;\n    the claims file's three readings are shown.\n- claim: fig1-nmda-p7-p14-area-not-amplitude\n  outcome: reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig1-nmda-p7-p14-area-not-amplitude\n  notes: The P7 to P14 area difference is significant by Tukey (p = 0.009 under D1b, 0.012 under\n    D1a), the claims file's reading b of D5, and not by Dunn's (p 0.076 to 0.090). The amplitude\n    difference is not significant by Dunn's test, the Methods' post hoc (p = 0.23 under D1b, 0.15\n    under D1a), although Tukey's would find it (p = 0.020 and 0.011), with a difference of 13.7\n    points.\n  deviations:\n  - The area part holds only under the Tukey reading of D5; Dunn's test, the only post hoc the\n    Methods name, does not find it.\n- claim: fig2b-dnqx-blocks-ampa\n  outcome: reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig2b-dnqx-blocks-ampa\n  notes: Four files have a DNQX window (sub-22-017-1, -2, sub-22-018-1, -2; P14 and P21). The\n    amplitude under DNQX is 0.006, 0.11, 0.28 and 0.42 times the AMPA amplitude, below half in all\n    4 and at most 20% in 2. Two of the files share an identical AMPA-DNQX sheet but their DNQX\n    windows differ.\n  deviations:\n  - The DNQX amplitude is measured in the authors' \"DNQX-Normalized\" window as its maximum over\n    its first value; the time of DNQX arrival is not recorded.\n- claim: fig2d-ampa-amplitude\n  outcome: partially_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig2d-ampa-amplitude\n  measured:\n  - 15.73\n  - 24.76\n  - 9.99\n  notes: Under D1b (dedup) the means are 15.73, 24.76 and 9.99% (N 16, 19, 20), only P21 within\n    tolerance, Kruskal-Wallis p = 0.0013. Under D1a they are 12.19, 18.52 and 6.05%, only P14\n    within. P14 is above P7 under every reading and the P7 mean is about half the paper's. The\n    dandiset has 17, 20 and 22 AMPA files (paper 19, 21, 22) and 2 more at P13; counting the P13\n    files in P14 changes the P14 mean by about 1 point.\n- claim: fig2e-ampa-area\n  outcome: partially_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig2e-ampa-area\n  measured:\n  - 36.33\n  - 52.49\n  - 23.86\n  notes: Under D1b (dedup) 36.33, 52.49 and 23.86, P7 within tolerance, P14 and P21 not,\n    Kruskal-Wallis p = 0.0012. Under D1a 26.77, 37.29 and 11.31, P14 and P21 within, P7 not,\n    p = 0.0012. P14 is above P7 under every reading.\n- claim: fig2-ampa-pairwise\n  outcome: partially_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig2-ampa-pairwise\n  notes: Under D1b (dedup), P14 against P21 is significant for amplitude (Dunn p = 0.0008) and area\n    (Dunn p = 0.0008); P7 against P21 is not, for amplitude (Dunn 0.33, Tukey 0.47) or area (Dunn\n    0.31, Tukey 0.74). Two of the four comparisons hold under every reading. The absence of a P7 to\n    P14 amplitude difference holds (Dunn p = 0.19), the P14 mean being the higher.\n- claim: fig2-ampa-residual-p21\n  outcome: reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig2-ampa-residual-p21\n  notes: At P21 the AMPA mean amplitude is 9.99% under D1b (6.05% under D1a, N 20) against an NMDA\n    mean of 1.75% (3.11%, N 14), and the AMPA amplitudes are above zero (Wilcoxon signed-rank\n    p = 0.00066, K-S normality rejected, p = 0.001).\n- claim: fig3b-mglur-antagonists-block-dhpg\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig3b-mglur-antagonists-block-dhpg\n  notes: No file name, Prism sheet or Excel workbook names LY367385 or MPEP, and no file records\n    drug times. Three DHPG files have a sheet \"DHPG only\" and one (sub-25-079) shows two DHPG-like\n    responses in 20 min, so the antagonist recording may be among them, but nothing says which\n    part, if any, is under the antagonists.\n- claim: fig3d-dhpg-amplitude\n  outcome: partially_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig3d-dhpg-amplitude\n  measured:\n  - 6.38\n  - 7.42\n  - 1.33\n  notes: Under D1b (dedup) 6.38, 7.42 and 1.33% (N 16, 10, 12), P14 and P21 within tolerance, P7\n    not, ANOVA p = 0.039 (normality passed), P14 above P7. Under D1a 7.52, 5.17 and 1.62%, P7 and\n    P21 within, P14 not, ANOVA p = 0.014, P7 > P14 > P21. The dandiset has 18, 12 and 12 DHPG files\n    (paper 16, 16, 12) and 2 more at P13; two P14 traces are also filed elsewhere (finding 1).\n- claim: fig3e-dhpg-area\n  outcome: partially_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig3e-dhpg-area\n  measured:\n  - 13.45\n  - 25.31\n  - 1.72\n  notes: Under D1b (dedup) 13.45, 25.31 and 1.72, none within tolerance, Kruskal-Wallis p = 0.0043;\n    under D1a 18.61, 13.21 and 3.34, none within, p = 0.0089. As deposited D1a gives 20.54 and\n    14.47, within tolerance at P7 and P14. The decline to P21 is significant under every reading.\n- claim: fig3-dhpg-p7-to-p14\n  outcome: not_reproduced\n  assumed: true\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig3-dhpg-p7-to-p14\n  notes: Under the adopted D1b the P14 means (7.42% and 25.31) are above the P7 means (6.38% and\n    13.45); P21 is below 25% of P7 for both (0.21 and 0.13). From the first frame (D1a) every part\n    holds (P14 5.17 against P7 7.52%, area 13.21 against 18.61, P21/P7 0.22 and 0.18), so the\n    outcome rests on the baseline reading. No P7 to P14 post hoc test is significant (Dunn p =\n    1.0, Tukey 0.40 to 0.90).\n  deviations:\n  - The outcome depends on the baseline reading (D1), adopted as for the other bath claims.\n- claim: fig4-relative-contributions\n  outcome: not_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig4-relative-contributions\n  notes: Under every reading NMDA is largest at P7, AMPA largest at P21 and DHPG smallest at every\n    age, for amplitude and area. At P14 NMDA and AMPA are not within each other's SEM (amplitude\n    19.31 +/- 2.73 against 24.76 +/- 3.38 under D1b, 13.44 against 18.52 under D1a; area 41.22\n    against 52.49), so the criterion's four conditions hold for neither measure; three of four\n    hold for both.\n- claim: ampa-declines-less-than-nmda-dhpg\n  outcome: reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:ampa-declines-less-than-nmda-dhpg\n  measured:\n  - 0.053\n  - 0.635\n  - 0.209\n  notes: The P21/P7 ratio is largest for AMPA under every reading, for amplitude (D1b dedup NMDA\n    0.053, AMPA 0.635, DHPG 0.209) and area (0.021, 0.657, 0.128). None of the amplitude ratios is\n    within 10% of the values derived from Table 2 (0.083, 0.40, 0.18).\n- claim: fig5b-ap-probability-no-age-difference\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig5b-ap-probability-no-age-difference\n  measured: 70.2\n  notes: Trains and their frequency were recovered from the stimulus artifacts in the chart\n    recordings (249 of 251 trains last 4.5 to 5.5 s). With the first train per cell and a 0.1 ms\n    AP width, the paper's test finds no age difference (Kruskal-Wallis p = 0.16, 0.18 and 0.18 at\n    10, 50 and 100 Hz, 0.14 pooled; cells 26, 22 and 13 against 29, 20 and 16), and no reading\n    gives a significant test (the parametric ANOVA, not the one normality selects, gives p = 0.030\n    to 0.042 at 50 Hz under some readings). The mean is 70.2% over cells pooled over frequencies\n    (77.3, 71.0 and 65.1% per frequency), not about 50%; 74.1% with a 0.05 ms width and 55.8% with\n    0.2 ms. Within each age the probability does not differ across frequencies (p >= 0.26). The\n    two-way ANOVA variant finds an age effect (p = 0.001).\n  deviations:\n  - The files carry no stimulus channel or labels; trains are found from the artifacts, and an AP\n    must stay above -20 mV for at least 0.1 ms to reject the artifacts, which also cross -20 mV\n    but last about 0.04 ms. The width is a standard choice not in the paper; 0.05 and 0.2 ms are\n    shown and give the same test result but different means.\n  - The cell is the AxoGraph file prefix; ages are the files' ages, which put 26, 22 and 13 cells\n    with trains at P7-8, P14-15 and P21-22.\n- claim: fig5-ap-probability-bimodal\n  outcome: partially_reproduced\n  assumed: true\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig5-ap-probability-bimodal\n  notes: With the 0.1 ms width, 80% of 61 cells are below 20% or above 80% (bimodal) and 33 cells\n    exceed 100% at some frequency, but 62% of cells, not about half, are above 50%. With the 0.2\n    ms width the fraction is 0.54, within the criterion's 0.45 to 0.55, which would make the claim\n    reproduced; with 0.05 ms it is 0.62.\n  deviations:\n  - As for fig5b-ap-probability-no-age-difference; the outcome rests on the AP width.\n- claim: fig5c-frequency-dependence\n  outcome: reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig5c-frequency-dependence\n  notes: At P7 the mean amplitude rises from 10 to 50 and to 100 Hz (dedup 1.44, 4.84 and 8.10%,\n    7 animals with all three; deposited 1.92, 7.79 and 9.34%, 19). Saturation reading (b), a\n    smaller rise from 50 to 100 than from 10 to 50 Hz, holds in more than half the P7 animals (0.57\n    dedup, 0.63 deposited) but not over all ages (0.39, 0.43); reading (a) holds in at most 0.32.\n  deviations:\n  - Amplitudes are measured in the authors' \"Response Normalized\" windows as the maximum over the\n    window's first value (in points of the normalized trace), since the authors' area analyses of\n    these windows set the baseline to the first value; 8 files without windows use their full\n    normalized trace from the first frame. Windows filed under more than one animal are dropped in\n    dedup (finding 2).\n- claim: table3-synaptic-10hz\n  outcome: not_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:table3-synaptic-10hz\n  measured:\n  - 1.15\n  - 2.50\n  - 0.77\n  - 0.15\n  - 0.44\n  - 0.09\n  notes: Dedup amplitudes 1.15, 2.50 and 0.77% (N 13, 8, 9), Kruskal-Wallis p = 0.38, where the\n    paper's test is significant (p < 0.0001); areas 0.15, 0.44 and 0.09, p = 0.53, not significant\n    as in the paper. As deposited (19, 19, 13 files) the amplitude test gives p = 0.073. The P21\n    amplitude (0.77%, 0.68% as deposited) matches the misplaced-decimal reading 0.8 +/- 0.2, not\n    the printed 8.0.\n  deviations:\n  - As for fig5c-frequency-dependence. The response windows are the authors' cut windows; with no\n    stimulus times in the files the window cannot be checked against the stimulus.\n- claim: table3-synaptic-50hz\n  outcome: not_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:table3-synaptic-50hz\n  measured:\n  - 4.52\n  - 3.23\n  - 1.22\n  - 0.92\n  - 0.48\n  - 0.12\n  notes: Dedup amplitudes 4.52, 3.23 and 1.22% (N 8, 16, 10), Kruskal-Wallis p = 0.14 against the\n    paper's 0.0023; areas 0.92, 0.48 and 0.12, p = 0.072 (paper 0.33). No mean is within tolerance.\n    As deposited the amplitude test agrees with the table (p = 0.0010) but the area test does not\n    (p = 0.0021).\n- claim: table3-synaptic-100hz\n  outcome: not_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:table3-synaptic-100hz\n  measured:\n  - 8.07\n  - 5.69\n  - 3.27\n  - 1.82\n  - 1.57\n  - 0.47\n  notes: Dedup amplitudes 8.07, 5.69 and 3.27% (N 8, 14, 9), Kruskal-Wallis p = 0.046 against the\n    paper's 0.37; areas 1.82, 1.57 and 0.47, p = 0.067 against the paper's < 0.0001. Both tests\n    disagree with the table, as they do with the files as deposited (p = 0.0038 and 0.072). Only\n    the P21 area is within tolerance.\n- claim: fig5-synaptic-developmental-decline\n  outcome: partially_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig5-synaptic-developmental-decline\n  notes: Dedup, 4 of 6 series (amplitude and area at 50 and 100 Hz) follow P7 >= P14 >= P21 and the\n    P7 against P21 Dunn test is significant in 1 of 6; as deposited 5 of 6 follow the order and 3\n    of 6 are significant.\n- claim: fig6-gaba-glycine-neonatal\n  outcome: not_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig6-gaba-glycine-neonatal\n  notes: The dandiset has 5, 7, 6 and 4 GABA/glycine files at P1, P2, P3 and P7-8 (paper 6, 6, 8,\n    5), and one each at P14 and P21, left out. The means decline from P1 (D1b dedup amplitude 6.21,\n    3.39, 1.06 and 1.33%), but no omnibus test (p 0.06 to 0.15) and no P1 against P3 or P7 post\n    hoc test (Dunn and Tukey p >= 0.07) is significant under any reading.\n- claim: fig6de-gaba-glycine-regression\n  outcome: not_reproduced\n  notebook: reproduce_tanmy_2026.ipynb\n  output: claim:fig6de-gaba-glycine-regression\n  measured:\n  - -0.383\n  - -0.366\n  notes: Under D1b, D2a, dedup, with the group day, amplitude R = -0.383 (p = 0.095) and area\n    R = -0.366 (p = 0.11), n 20; under every other reading R lies between -0.18 and -0.41 and no\n    p is below 0.05.\n- claim: agonist-spike-probability\n  outcome: blocked\n  blocked_by: metadata_insufficient\n  notes: The whole-cell files name no agonist in any file name, note or series, and record no drug\n    times, so the recordings made during NMDA or AMPA cannot be identified.\nfindings:\n- kind: other\n  about: data\n  severity: critical\n  notebook: reproduce_tanmy_2026.ipynb\n  output: finding-duplicate-traces\n  statement: Eight normalized ROI-averaged traces in the authors' Prism projects are each filed in\n    two or three files. Four of them are filed under different agonists or ages, so at least one\n    label of each is wrong; for example the same trace is NMDA at P14 in sub-25-059-1 and DHPG at\n    P7 in sub-25-081-2, and one AMPA trace appears at P8, P14 and P21 (sub-24-033, sub-25-053-2,\n    sub-25-049-1). Nothing in the files marks them as copies.\n- kind: other\n  about: data\n  severity: critical\n  notebook: reproduce_tanmy_2026.ipynb\n  output: finding-stim-duplicate-windows\n  statement: In the stimulation sessions 26 of the authors' response windows (\"Response Normalized\n    <f> Hz\") are identical across files, in 28 of the 52 stimulation files, across animals and\n    ages (one 100 Hz window is in six animals at P7, P14 and P21). These windows carry the\n    measured synaptic amplitudes and areas; an analysis that reads them as deposited counts other\n    animals' responses.\n- kind: other\n  about: data\n  severity: major\n  notebook: reproduce_tanmy_2026.ipynb\n  output: finding-prism-template-sheets\n  statement: The embedded Prism projects carry data sheets copied from other experiments, for\n    example the same \"DHPG-area\" sheet in 18 subjects' projects, including NMDA and AMPA sessions,\n    and the same \"Normalized 10 Hz\" traces in projects of other dates. Which sheet holds a\n    recording's own trace has to be inferred from sheet names.\n- kind: data_missing\n  severity: major\n  notebook: reproduce_tanmy_2026.ipynb\n  output: sanity\n  statement: The NWB files hold the raw movies but no ROIs, segmentation or fluorescence traces,\n    and no times of drug application or afferent stimulation. The measured traces exist only in\n    Excel and Prism files embedded as opaque bytes and JSON under /scratch, so the paper's\n    measures cannot be repeated from the movies.\n- kind: metadata_error\n  severity: major\n  notebook: reproduce_tanmy_2026.ipynb\n  output: finding-subject-ids\n  statement: Subject identifiers do not identify animals consistently. Eight subject_ids carry two\n    different dates of birth across their files (for example 25-041-2 at P21 and at P7), and three\n    files name in their folder an animal other than their subject_id (sub-24-029-1 and -2 are\n    \"Sub-24-030\", sub-25-009 ses-104 is \"Sub-25-017\"). One file (sub-24-006, ses-25-014) gives a\n    2025 date of birth and age P8 for a recording identical to sub-24-006-1 at P1.\n- kind: metadata_insufficient\n  severity: major\n  notebook: reproduce_tanmy_2026.ipynb\n  output: finding-ephys-unlabelled\n  statement: The ten whole-cell files store voltage and current series named only by source file,\n    channel and segment. No stimulus channel, train frequency, agonist or drug time is stored. The\n    stimulus trains can be recovered from their artifacts in the voltage, but the recordings made\n    during bath agonists cannot be identified.\n- kind: other\n  about: data\n  severity: minor\n  notebook: reproduce_tanmy_2026.ipynb\n  output: sanity\n  statement: The counts differ from the paper's. Bath files per age (P7-8, P14-15, P21-22) are\n    NMDA 22, 22, 16 (paper 22, 23, 16), AMPA 17, 20, 22 (19, 21, 22) and DHPG 18, 12, 12 (16, 16,\n    12), with four more AMPA and DHPG files at P13, outside the paper's groups; GABA/glycine files\n    are 5, 7, 6 and 4 at P1, P2, P3 and P7-8 (6, 6, 8, 5) with one each at P14 and P21; stimulation\n    files 19, 19 and 14 (20, 18, 16); whole-cell cells with trains 26, 22 and 13 (29, 20, 16).\n- kind: methods_unavailable\n  statement: The paper does not say from which level the normalized peak amplitude and the area\n    are measured. \"Normalized by setting the initial response at 100%\" (Methods, Data Analyses)\n    suggests the first frame, but the authors' Prism area analyses set baselines near the level\n    just before the response, and the outcomes differ (NMDA amplitude at P7 26.3% from the first\n    frame, 33.0% from the pre-response level, against 32.7%). Which baseline was used for Tables\n    2 and 3, and over which frames?\n- kind: methods_unavailable\n  statement: The unit of the areas (\"AU\") is not stated. The authors' Prism analyses integrate the\n    percent trace over minutes, and only that unit brings the NMDA P7 mean near 81.91; can the\n    authors confirm percent times minutes?\n- kind: methods_unavailable\n  statement: How were AP5, DNQX and the mGluR antagonists applied (after washout, or with a second\n    agonist application), and which part of each 30-min recording was measured? The files do not\n    record it.\n- kind: paper_inconsistency\n  statement: Table 3 prints the 10 Hz P21 amplitude as 8.0 +/- 0.2%, which contradicts the Results\n    (\"the weakest at P21\") and its own ANOVA pattern; the dandiset's windows give 0.77%, which\n    supports a misplaced decimal (0.8%).\n- kind: selection_undocumented\n  about: paper\n  statement: The paper's age groups are P7-8, P14-15 and P21-22, but the dandiset holds four AMPA\n    and DHPG files at P13 and GABA/glycine files at P14 and P21. Were these excluded, or are their\n    ages misrecorded?\n"
}
```

```
File created successfully at: attempts/tanmy-2026-01.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='nb_src.py'; s=open(p).read()
s=s.replace("for h, g in list(sd.groupby(\"hash\"))[:12]:","for h, g in sd.groupby(\"hash\"):")
s=s.replace("for t, n in shared[:15]:","for t, n in shared[:30]:")
s=s.replace('''    print(f"   {t!r}: {n}")''','''    print(f"   {t!r}: {n}")
dh = [(t, sorted({p.split("/")[0] for p in v})) for (t, h), v in seen.items() if t == "DHPG-area" and len(v) >= 4]
for t, subs in dh:
    kinds = sorted({tanmy.kind_of(r) for r in recs if r["path"].split("/")[0] in subs})
    print(f"   {t!r} identical in subjects {subs}; kinds of those subjects' files: {kinds}")''')
open(p,'w').write(s)
EOF
cd  && python - <<'EOF'
p='attempts/tanmy-2026-01.yaml'; s=open(p).read()
s=s.replace("dandiset has 17, 20 and 22 AMPA files (paper 19, 21, 22) and 2 more at P13; counting the P13\n    files in P14 changes the P14 mean by about 1 point.","dandiset has 17, 20 and 22 AMPA files (paper 19, 21, 22) and 2 more at P13; counting the P13\n    files in P14 lowers the P14 mean by 1.0 to 1.4 points.")
s=s.replace("""    "Sub-24-030", sub-25-009 ses-104 is "Sub-25-017"). One file (sub-24-006, ses-25-014) gives a
    2025 date of birth and age P8 for a recording identical to sub-24-006-1 at P1.""","""    "Sub-24-030", sub-25-009 ses-104 is "Sub-25-017"). One file (sub-24-006, ses-25-014) gives age
    P8 for a recording identical to sub-24-006-1 at P1.""")
open(p,'w').write(s)
EOF
grep -n "1.0 to 1.4\|gives age" attempts/tanmy-2026-01.yaml
```

```
137:    files in P14 lowers the P14 mean by 1.0 to 1.4 points.
399:    "Sub-24-030", sub-25-009 ses-104 is "Sub-25-017"). One file (sub-24-006, ses-25-014) gives age
```

**Agent calls Bash**

```bash
cd $TMPDIR && . venv/bin/activate && ./rundev.sh finding-stim finding-prism 2>&1 | cut -c1-260 | head -60
```

```
##### finding-stim-duplicate-windows
stimulation response windows shared by more than one file: 26 windows, in 28 of 52 stimulation files
  100 Hz amplitude 0.523: ['sub-24-061-2 (P14)', 'sub-25-061-1 (P21)']
  100 Hz amplitude 11.482: ['sub-25-018-1 (P7)', 'sub-25-018-3 (P7)']
   10 Hz amplitude 1.411: ['sub-25-041-2 (P7)', 'sub-25-042-1 (P14)', 'sub-25-051-3 (P7)']
   10 Hz amplitude 1.206: ['sub-25-009 (P14)', 'sub-25-013-2 (P21)']
   10 Hz amplitude 1.962: ['sub-24-059-1 (P14)', 'sub-25-002 (P15)']
  100 Hz amplitude 2.828: ['sub-25-023 (P7)', 'sub-25-039-2 (P7)']
   50 Hz amplitude 1.123: ['sub-25-041-2 (P21)', 'sub-25-042-1 (P14)', 'sub-25-051-3 (P7)']
   50 Hz amplitude 1.078: ['sub-25-037-2 (P21)', 'sub-25-038-2 (P21)']
   50 Hz amplitude 17.488: ['sub-25-010-2 (P7)', 'sub-25-040-1 (P7)']
  100 Hz amplitude 1.473: ['sub-25-041-2 (P21)', 'sub-25-042-1 (P14)', 'sub-25-051-3 (P7)']
  100 Hz amplitude 0.353: ['sub-24-060-1 (P14)', 'sub-24-060-2 (P14)']
  100 Hz amplitude 2.252: ['sub-25-037-2 (P21)', 'sub-25-038-2 (P21)']
  100 Hz amplitude 15.508: ['sub-25-005 (P7)', 'sub-25-006 (P7)', 'sub-25-009 (P14)', 'sub-25-010-2 (P7)', 'sub-25-013-2 (P21)', 'sub-25-040-1 (P7)']
   10 Hz amplitude 0.724: ['sub-24-061-2 (P14)', 'sub-25-061-1 (P21)']
   10 Hz amplitude 3.438: ['sub-25-009 (P14)', 'sub-25-032 (P14)']
   10 Hz amplitude 4.670: ['sub-25-005 (P7)', 'sub-25-006 (P7)']
   10 Hz amplitude 0.000: ['sub-24-060-1 (P14)', 'sub-24-060-2 (P14)']
   10 Hz amplitude 0.341: ['sub-25-011 (P14)', 'sub-25-036 (P14)']
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='nb_src.py'; s=open(p).read()
old='''            a = s["arr"]
            if a.shape[0] > 20 and a.shape[1] > 1:
                seen[(s["title"], tanmy.trace_hash(np.nan_to_num(a[:, 1])))].add(r["path"].split("/")[0])'''
new='''            y = tanmy.trace_of(s, tanmy.FRAME_MIN_BATH)[1]
            if len(y) >= 20:
                seen[(s["title"], tanmy.trace_hash(y))].add(r["path"].split("/")[0])'''
assert old in s
s=s.replace(old,new)
open(p,'w').write(s)
EOF
. venv/bin/activate && ./rundev.sh finding-prism 2>&1 | cut -c1-400 | head -40
```

```
##### finding-prism-template-sheets
Prism data sheets present, identical, in 4 or more subjects' projects (title, number of subjects):
   'DHPG-area': 18
   'NMDA-area': 6
   'Response Normalized 100 Hz': 6
   'AMPA-Normalized response only': 5
   'AMPA-Normalized response only': 5
   'AMPA Normalized-area': 4
   'NMDA-area': 4
   'NMDA-area': 4
   'AMPA-Average': 4
   'DHPG-area' identical in subjects ['sub-22-008-1', 'sub-22-008-3', 'sub-22-012-1', 'sub-24-011-1', 'sub-24-013-1', 'sub-24-013-2', 'sub-24-014-1', 'sub-24-014-2', 'sub-24-018', 'sub-24-020-1', 'sub-24-042-2', 'sub-24-053-2', 'sub-24-054-1', 'sub-25-010-1', 'sub-25-073-1', 'sub-25-074', 'sub-25-081-1', 'sub-25-084']; kinds of those subjects' files: ['AMPA', 'DHPG', 'NMDA']
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/tanmy-2026-01.yaml'; s=open(p).read()
old=s[s.index('  statement: The embedded Prism projects carry data sheets'):s.index('- kind: data_missing\n  severity: major')]
new='''  statement: The embedded Prism projects carry data sheets copied from other experiments, for
    example the same "DHPG-area" raw trace in the projects of 18 subjects, whose files include
    NMDA and AMPA sessions, and identical "NMDA-area", "AMPA-Normalized response only" and 100 Hz
    response sheets in 4 to 6 subjects each. Which sheet holds a recording's own trace has to be
    inferred from sheet names.
'''
s=s.replace(old,new)
open(p,'w').write(s)
EOF
cd $TMPDIR && . venv/bin/activate && python mknb.py nb_src.py entries/tanmy-2026/reproduce_tanmy_2026.ipynb && cd  && python tools/entry.py check entries/tanmy-2026 2>&1 | tail -15
```

```
96 cells
0 error(s)
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/tanmy-2026 > $TMPDIR/run3.log 2>&1; tail -3 $TMPDIR/run3.log; date -u
```

```
Installed kernelspec registry-tanmy-2026 in executed/tanmy-2026/.venv/share/jupyter/kernels/registry-tanmy-2026
0 error(s)
pass  reproduce_tanmy_2026.ipynb  (380 s)
Sat Dec 12 09:43:32 UTC 2026
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
a=json.load(open('executed/tanmy-2026/reproduce_tanmy_2026.ipynb'))
b=json.load(open('/tmp/claude-1001/dev_out.ipynb'))
def outs(nb): return [(str(c['metadata'].get('tags')),''.join(''.join(o.get('text','')) for o in c.get('outputs',[]) if o['output_type']=='stream')) for c in nb['cells'] if c['cell_type']=='code']
oa,ob=outs(a),outs(b)
print(len(oa),len(ob))
for (t,x),(_,y) in zip(oa,ob):
    if x!=y: print('DIFF',t, x[:150].replace('\n','|'), '||', y[:150].replace('\n','|'))
err=[c for c in a['cells'] if c['cell_type']=='code' and any(o['output_type']=='error' for o in c['outputs'])]
print('errors',len(err))
EOF
```

```
37 37
DIFF None streamed metadata and /scratch of 251 files from dandiset 002058 version 0.261204.1934 in 195 s| || streamed metadata and /scratch of 251 files from dandiset 002058 version 0.261204.1934 in 0 s|
DIFF None read the chart recordings of 10 files in 160 s|trains by frequency: {10: 88, 50: 82, 100: 81} ; event rate range per frequency: {10: {'min': 8.1, 'max || read the chart recordings of 10 files in 161 s|trains by frequency: {10: 88, 50: 82, 100: 81} ; event rate range per frequency: {10: {'min': 8.1, 'max
errors 0
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='attempts/tanmy-2026-01.yaml'; s=open(p).read()
old="""  - Three traces filed twice are counted once, and one trace filed both as NMDA P14 and as DHPG
    P7 is dropped (finding 1); the files as deposited are shown."""
new="""  - Two NMDA traces each filed twice at P21 are counted once, and one trace filed both as NMDA
    P14 and as DHPG P7 is dropped (finding 1); the files as deposited are shown."""
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
python tools/entry.py check entries/tanmy-2026 2>&1 | tail -2 && python tools/entry.py handover entries/tanmy-2026 2>&1 | tail -5; ls executed/tanmy-2026/handover; git status --short
```

```
0 error(s)
wrote executed/tanmy-2026/handover
reproduce_tanmy_2026.ipynb
tanmy-2026.yaml
tanmy.py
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
?? attempts/tanmy-2026-01.yaml
?? entries/tanmy-2026/
?? scripts
```

**Agent calls Bash**

```bash
ls -la .bash_profile .bashrc .gitconfig .mcp.json .profile .ripgreprc .zprofile .zshrc scripts .idea .vscode 2>&1 | head -30; git check-ignore -v executed 2>&1
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 08:32 .bash_profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 08:32 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 08:32 .gitconfig
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 08:32 .idea
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 08:32 .mcp.json
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 08:32 .profile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 08:32 .ripgreprc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 08:32 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 08:32 .zprofile
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 08:32 .zshrc
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 12 08:32 scripts
.gitignore:6:executed/	executed
```

**Agent calls Bash**

```bash
grep -n -i "—\|rather\|\*\*[A-Z][a-z]" entries/tanmy-2026/reproduce_tanmy_2026.ipynb entries/tanmy-2026/tanmy.py entries/tanmy-2026/README.md attempts/tanmy-2026-01.yaml | grep -v "Result:" | head; python - <<'EOF'
import yaml
d=yaml.safe_load(open('attempts/tanmy-2026-01.yaml'))
import collections
print(collections.Counter(o['outcome'] for o in d['outcomes']), len(d['outcomes']))
c=yaml.safe_load(open('claims/tanmy-2026.yaml'))
print(set(x['id'] for x in c['claims'])^set(o['claim'] for o in d['outcomes']))
EOF
```

```
entries/tanmy-2026/reproduce_tanmy_2026.ipynb:10:    "**Paper.** Tanmy TA, Wang Y, Lu Y (2026). Development of calcium signaling in postsynaptic\n",
entries/tanmy-2026/reproduce_tanmy_2026.ipynb:17:    "**Dandiset.** [DANDI:002058](https://dandiarchive.org/dandiset/002058/0.261204.1934), version\n",
entries/tanmy-2026/reproduce_tanmy_2026.ipynb:22:    "**What the dandiset holds.** 241 imaging files, one per slice recording: the raw GCaMP6f movie\n",
entries/tanmy-2026/reproduce_tanmy_2026.ipynb:31:    "**How the measures are made.** The ROIs the paper drew are not in the files, so the movies cannot\n",
entries/tanmy-2026/reproduce_tanmy_2026.ipynb:288:    "- **dedup** (main): each recording once. Where the same trace is filed under different labels\n",
entries/tanmy-2026/reproduce_tanmy_2026.ipynb:291:    "- **deposited**: every file as deposited.\n",
entries/tanmy-2026/reproduce_tanmy_2026.ipynb:292:    "- **subject mean**: dedup, then the mean over files of the same DANDI subject_id and agonist.\n",
entries/tanmy-2026/reproduce_tanmy_2026.ipynb:1772:    "**How the analysis differs from the paper's.** The paper measured ROIs it drew on the movies;\n",
entries/tanmy-2026/reproduce_tanmy_2026.ipynb:1783:    "**What was found about the dataset.** Eight bath-application traces are each filed in two or\n",
Counter({'partially_reproduced': 9, 'reproduced': 8, 'not_reproduced': 7, 'blocked': 2}) 26
set()
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
p='nb_src.py'; s=open(p).read()
for a,b in [("**Paper.** ","Paper. "),("**Dandiset.** ","Dandiset. "),("**What the dandiset holds.** ","What the dandiset holds. "),("**How the measures are made.** ","How the measures are made. "),("- **dedup** (main)","- dedup (main)"),("- **deposited**:","- deposited:"),("- **subject mean**:","- subject mean:"),("**How the analysis differs from the paper's.** ","How the analysis differs from the paper's. "),("**What was found about the dataset.** ","What was found about the dataset. ")]:
    assert a in s, a; s=s.replace(a,b)
open(p,'w').write(s)
EOF
. venv/bin/activate && python mknb.py nb_src.py entries/tanmy-2026/reproduce_tanmy_2026.ipynb && cd  && grep -c "\*\*" entries/tanmy-2026/reproduce_tanmy_2026.ipynb && python tools/entry.py all entries/tanmy-2026 > $TMPDIR/run4.log 2>&1; tail -2 $TMPDIR/run4.log; python tools/entry.py handover entries/tanmy-2026 | tail -1; date -u
```

```
96 cells
34
0 error(s)
pass  reproduce_tanmy_2026.ipynb  (381 s)
wrote executed/tanmy-2026/handover
Sat Dec 12 09:51:46 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "\*\*" entries/tanmy-2026/reproduce_tanmy_2026.ipynb | grep -v "Result:" ; python - <<'EOF'
import json
a=json.load(open('executed/tanmy-2026/reproduce_tanmy_2026.ipynb'))
print(sum(1 for c in a['cells'] if c['cell_type']=='code' and any(o['output_type']=='error' for o in c['outputs'])))
EOF
```

```
340:    "        out.append({\"unit\": un, **{f\"{g} mean\": np.mean(a) for g, a in zip((\"P7\", \"P14\", \"P21\"), gs)},\n",
341:    "                    **{f\"{g} sem\": stats.sem(a) for g, a in zip((\"P7\", \"P14\", \"P21\"), gs)},\n",
342:    "                    **{f\"{g} n\": len(a) for g, a in zip((\"P7\", \"P14\", \"P21\"), gs)},\n",
528:    "AP5).** In all 4 recordings with AP5 the amplitude in the AP5 window is below half of the NMDA\n",
607:    "response level (D1 reading b).** Under that reading, with each recording counted once (dedup), the\n",
1103:    "        rows.append({\"group\": g, **{f\"{a} mean\": m[a] for a in (\"NMDA\", \"AMPA\", \"DHPG\")},\n",
1104:    "                     **{f\"{a} sem\": s[a] for a in (\"NMDA\", \"AMPA\", \"DHPG\")}, \"within-age omnibus p\": tanmy.omnibus(gs)[\"p\"]})\n",
1226:    "            out.append({\"unit\": un, \"measure\": meas, **{f\"{g} mean\": m for g, m in zip((\"P7\", \"P14\", \"P21\"), ms)},\n",
1227:    "                        **{f\"{g} sem\": stats.sem(x) for g, x in zip((\"P7\", \"P14\", \"P21\"), gs)},\n",
1228:    "                        **{f\"{g} n\": len(x) for g, x in zip((\"P7\", \"P14\", \"P21\"), gs)},\n",
0
```

**Agent**

I finished steps 1 to 5 of the Author section and ran the handover. The entry passes `check`, and the notebook runs cleanly from a fresh environment in 381 s. Nothing is committed.

## 1. Outcomes (26 claims)

| Claim | Outcome |
|---|---|
| table1-percent-change-consistent | reproduced |
| fig1h-ap5-blocks-nmda | reproduced (assumed) |
| fig1j-nmda-amplitude | reproduced (assumed) |
| fig1k-nmda-area | partially reproduced |
| fig1-nmda-p7-p14-area-not-amplitude | reproduced |
| fig2b-dnqx-blocks-ampa | reproduced |
| fig2d-ampa-amplitude, fig2e-ampa-area | partially reproduced |
| fig2-ampa-pairwise | partially reproduced |
| fig2-ampa-residual-p21 | reproduced |
| fig3b-mglur-antagonists-block-dhpg | blocked: metadata_insufficient |
| fig3d-dhpg-amplitude, fig3e-dhpg-area | partially reproduced |
| fig3-dhpg-p7-to-p14 | not reproduced (assumed) |
| fig4-relative-contributions | not reproduced |
| ampa-declines-less-than-nmda-dhpg | reproduced |
| fig5b-ap-probability-no-age-difference | partially reproduced (assumed) |
| fig5-ap-probability-bimodal | partially reproduced (assumed) |
| fig5c-frequency-dependence | reproduced |
| table3-synaptic-10hz, -50hz, -100hz | not reproduced |
| fig5-synaptic-developmental-decline | partially reproduced |
| fig6-gaba-glycine-neonatal | not reproduced |
| fig6de-gaba-glycine-regression | not reproduced |
| agonist-spike-probability | blocked: metadata_insufficient |

Totals: 8 reproduced, 9 partially reproduced, 7 not reproduced, 2 blocked.

## 2. The dataset, assumptions and questions

**What the dataset holds.** I pinned DANDI:002058 version 0.261204.1934, the only published version; the paper cites none. There are 251 files:
- **241 imaging files.** Each has the raw movie but no ROIs, traces, or drug or stimulus times. The authors' own Excel and Prism analysis files are embedded in each, so every calcium measure comes from their ROI-averaged traces.
- **10 whole-cell recordings.** They have no stimulus, frequency or agonist labels. I recovered the 10, 50 and 100 Hz trains from the stimulus artifacts in the voltage.

**Problems found** (recorded as findings, with a notebook cell for each):
- **Critical:** 8 bath-application traces are each filed in two or three files, 4 of them under a different agonist or age. For example, one trace is NMDA at P14 in one file and DHPG at P7 in another.
- **Critical:** 26 stimulation response windows are identical across 28 of the 52 stimulation files, across animals and ages.
- **Major:**
  - The Prism projects contain data sheets copied from other experiments.
  - The movies have no ROIs, traces or event times, so the paper's measures can't be repeated from them.
  - Subject IDs are inconsistent: 8 IDs have two dates of birth, and 3 disagree with the authors' folder names.
  - The whole-cell recordings are unlabelled.
- **Minor:** counts differ from the paper's. For example, there are four files at P13, outside the paper's age groups.

**Assumptions** (each is a deviation in the record, with the outcome marked as resting on it):
- **Amplitude and area baseline.** I measure from the level just before the response, not the first frame. This follows the field's standard practice, and the authors' own Prism analyses set their baseline closer to that level in 48 of 74 cases. The notebook shows both readings; the choice decides fig1j and fig3-dhpg-p7-to-p14.
- **AP width.** An AP must stay above -20 mV for at least 0.1 ms, to reject artifacts that also cross -20 mV. The notebook shows 0.05 and 0.2 ms too; with 0.2 ms the bimodal claim would be reproduced.
- **Antagonist windows.** I took the authors' AP5 windows to be NMDA under AP5, going by their sheet names.

**Questions for the paper's authors** (recorded as methods_unavailable findings):
- Which baseline was used for Tables 2 and 3, and over which frames?
- Is the area unit percent times minutes?
- How were the antagonists applied, and which part of each 30-min recording was measured?

Also recorded:
- **Table 3 inconsistency (paper):** the 10 Hz P21 amplitude is printed as 8.0%; the data give 0.77%, which points to a misplaced decimal.
- **Age-group question (selection_undocumented):** were the P13 files and the GABA files at P14 and P21 excluded, or are their ages misrecorded?

**Questions to a reader:** none.

## 3. Where the protocol was unclear or didn't fit

1. **Conflicting rules for several readings.** Reader step 3 says a claim is reproduced if it matches under any listed reading. Step 1.6 says that when readings disagree, adopt the best-supported one as an assumption. For the baseline question I followed 1.6.
2. **A missing reading.** The claims file's units readings left out the unit the authors' own files use (percent times minutes). The criterion asks for "the reading that brings P7 within tolerance", so I added it and cited the dataset's Prism analyses.
3. **Analysis files inside the dataset.** The protocol doesn't say whether the authors' embedded Excel and Prism files count as the dataset's data or as derived results. I treated them as data.
4. **"Count each recording once" doesn't say which label to keep.** For copies filed under different labels I dropped both. For copies under the same label I kept one. The files as deposited are shown as a variant.
5. **Clock check not possible.** No file records drug or stimulus times, so I named every session as unchecked, as the protocol allows.
6. **Recovering missing labels from the signal.** The protocol doesn't say whether this is allowed or whether the claim should be blocked as metadata_insufficient. I recovered the trains from the artifacts and marked the AP-width choice as an assumption.
7. **Which reading goes in `measured`.** The protocol says to record "the first reading the criterion lists", which clashes with an adopted assumption. I recorded the adopted reading's values.

## 4. Runtime and failures

Analysis ran from 08:33 to about 09:52 UTC. The notebook takes 381 s: about 195 s streaming the analysis files and 160 s the whole-cell recordings. Nothing failed; the full notebook ran four times with no errors.

The ten files with odd names that git shows as untracked (`.bashrc`, `scripts`, `.mcp.json` and so on) were not made by this run. They are character devices the sandbox created at 08:32, before the run started, and I left them alone.

## End of run

106 turns, 74 minutes, $11.65 at API prices, result: success.
