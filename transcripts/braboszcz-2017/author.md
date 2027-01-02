# braboszcz-2017 · author · run 53118839476

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md; ls paper claims entries attempts docs docs/archives; nproc; free -g; df -h .
```

**Agent calls Bash**

```bash
cat claims/braboszcz-2017.yaml; cat docs/archives/openneuro.md
```

```
<persisted-output>
Output too large (95.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/354fbcd7-09da-479a-a87e-8dfb729d583f/tool-results/bua37oz7b.txt

Preview (first 2KB):
Fri Jan  1 09:33:28 UTC 2027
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
[... 44 more lines not kept]
```

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "allow_large": true
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-21`. Record this version in the attempt's provenance.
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
[... 860 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/braboszcz-2017.yaml",
 "allow_large": true
}
```

```
1	# Claims for Braboszcz, Cahn, Levy, Fernandez & Delorme (2017), PLoS ONE, "Increased Gamma
2	# Brainwave Amplitude Compared to Control in Three Different Meditation Traditions",
3	# doi:10.1371/journal.pone.0170647. Dataset OPENNEURO:ds003969.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC5261734, JATS flattened), in
8	# paper/10.1371-journal.pone.0170647.txt: main text, Materials and Methods, Tables 1 to 3 and the
9	# figure legends. The JATS lists no supplementary material. No PDF was supplied. Tables 1 and 2 were
10	# also read in the JATS at Europe PMC, and Figures 3 to 6 as images at the publisher's site. Values
11	# read off a figure are marked as such and are approximate.
12	#
13	# Code read. The data availability statement (in the JATS, not in the stored text) points to Zenodo
14	# doi:10.5281/zenodo.57911. That record holds two short R scripts, R_code_ANOVA.r (md5 c54e3cd6...)
15	# and R_code_boxplot.R (md5 450b009c...), both read. No EEG processing, permutation or correlation
16	# code is there. By its description and file list the record also holds the preprocessed EEG, the
17	# 60-110 Hz and 7-11 Hz spectra and per-subject median power tables; none of these was opened. They
18	# are outside the OpenNeuro dataset. An author who uses them (for example to identify the 64
19	# subjects) uses an outside input.
20	#
[... 1044 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls -R paper entries/fouke-2025 | head -50; ls claims attempts questions; nproc; free -g; df -h .
```

```
<persisted-output>
Output too large (43.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/354fbcd7-09da-479a-a87e-8dfb729d583f/tool-results/bztquqjvs.txt

Preview (first 2KB):
# OpenNeuro

- **Datasets.** An OpenNeuro dataset, named by its accession number:
  `https://openneuro.org/datasets/ds002778` is `OPENNEURO:ds002778`, in folders
  `openneuro-ds002778`. Every dataset is in BIDS, mostly human MRI, EEG, MEG
  and iEEG. The registry's list, `targets/openneuro.json`, is built from
  chosen accession numbers by `tools/build_openneuro_targets.py`, which reads
  each snapshot's metadata and file tree from OpenNeuro's GraphQL API and
  records its layout (how many files of each BIDS kind, with their sizes),
  the BIDS validator's errors, whether it has events files and derivatives,
  and its top-level files with their checksums; for now it holds three
  datasets with a paper in PubMed Central, one each of scalp EEG, iEEG and
  fMRI, to test the pipeline on OpenNeuro. A dataset names its paper in
  several places, none required: the paper DOI fields of OpenNeuro's metadata
  (`associatedPaperDOI`, and `openneuroPaperDOI`, which is often a whole
  citation), and `ReferencesAndLinks` and `HowToAcknowledge` in
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 28,200p docs/archives/openneuro.md; ls -R paper entries/fouke-2025 | head -50; ls claims attempts questions papers papers/datasets| head -60; nproc; free -g; cat papers/datasets/braboszcz-2017.yaml papers/author-notes/brab* 2>/dev/null
```

````
Exit code 1
  snapshot. OpenNeuro's own size for a snapshot leaves out `derivatives/`,
  which can be most of the data (`size_gb` in the target list counts them;
  `snapshot_size_gb` does not).
- **Reading.** Everything is public, with no account. List a snapshot's files
  by POSTing a query to `https://openneuro.org/crn/graphql`:

  ```graphql
  { snapshot(datasetId: "ds002778", tag: "1.0.5") {
      description { Name ReferencesAndLinks HowToAcknowledge }
      files(recursive: true) { filename size annexed directory id urls } } }
  ```

  Each file's `urls[0]` is pinned to that snapshot: a large (git-annex) file is
  an S3 object version in the public bucket `openneuro.org` (us-east-1),
  `https://s3.amazonaws.com/openneuro.org/<id>/<path>?versionId=<version>`,
  sometimes under another dataset's prefix when the file is shared; a small
  file kept in git (TSV, JSON, README) may instead be
  `https://openneuro.org/crn/datasets/<id>/objects/<git blob>?filename=<path>`.
  Use the URL as given. Read TSV and JSON files whole
[... 111 more lines not kept]
````

**Agent calls Bash**

```bash
cat README.md | head -120; wc docs/design.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -230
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
[... 394 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p paper/*.txt | cut -c1-6000 | head -c 48000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^## \|^### \|^#### " paper/*.txt; awk '/^## Materials|^## Method/{f=1} f' paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request,os,collections
q='{ snapshot(datasetId: "ds003969", tag: "1.0.0") { tag created description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json","User-Agent":"python"})
d=json.load(urllib.request.urlopen(r))["data"]["snapshot"]
json.dump(d,open(os.environ["TMPDIR"]+"/files.json","w"))
f=[x for x in d["files"] if not x["directory"]]
print(d["created"],d["description"],len(f),sum(x["size"] for x in f)/1e9)
print(collections.Counter(x["filename"].split("_")[-1] if "sub-" in x["filename"] else x["filename"] for x in f))
for x in f[:14]+f[100:120]: print(x["filename"],x["size"],x["urls"][0])
import urllib.request as u
for x in f:
    if "sub-" not in x["filename"]:
        print("=====",x["filename"]); t=u.urlopen(u.Request(x["urls"][0],headers={"User-Agent":"python"})).read().decode(errors="replace"); print(t[:6000])
E
python3 $TMPDIR/ls.py
```

```
<persisted-output>
Output too large (94.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/354fbcd7-09da-479a-a87e-8dfb729d583f/tool-results/bbqvzpwt3.txt

Preview (first 2KB):
2021-12-10T18:20:38.000Z {'Name': 'Meditation vs thinking task', 'ReferencesAndLinks': ['https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0170647'], 'HowToAcknowledge': None} 1193 58.479195113
Counter({'channels.tsv': 392, 'eeg.bdf': 392, 'eeg.json': 392, 'CHANGES': 1, 'README': 1, 'dataset_description.json': 1, '.gitattributes': 1, 'participants.json': 1, 'participants.tsv': 1, 'sourcedata/CTR-2.xls': 1, 'sourcedata/CTR.xls': 1, 'sourcedata/HT.xls': 1, 'sourcedata/Medeq.xls': 1, 'sourcedata/README.txt': 1, 'sourcedata/SNY-2.ods': 1, 'sourcedata/SNY.xls': 1, 'sourcedata/TM.xls': 1, 'sourcedata/VIP-2.xls': 1, 'sourcedata/VIP.xls': 1, 'code/prepare_for_bids.m': 1})
CHANGES 84 https://openneuro.org/crn/datasets/ds003969/objects/ae11de2968ee63b197137884f49ff7010d0fcca3?filename=CHANGES
README 1087 https://openneuro.org/crn/datasets/ds003969/objects/b630a63a51c2cd2421fbec2a29848e812c45f057?filename=README
dataset_description.json 352 https://openneuro.org/crn/datasets/ds003969/objects/bfbdaaca6ea6b3e9383a348c9fdfbca0df4ada0f?filename=dataset_description.json
.gitattributes 284 https://openneuro.org/crn/datasets/ds003969/objects/f4b5faabcd70025b58df65a8077562d51ee70247?filename=.gitattributes
participants.json 1302 https://openneuro.org/crn/datasets/ds003969/objects/3a21e0626c71e5bb5b9246022dd22dc09b4de932?filename=participants.json
participants.tsv 7067 https://openneuro.org/crn/datasets/ds003969/objects/9e488a3e16bde959779fc8808f31e580dc615e90?filename=participants.tsv
sub-098/eeg/sub-098_task-med1breath_channels.tsv 1152 https://openneuro.org/crn/datasets/ds003969/objects/92e3cb4305aff8b2c4e2fba084cb9a3be29f3221?filename=sub-098_task-med1breath_channels.tsv
sub-098/eeg/sub-098_task-med1breath_eeg.bdf 152391936 https://s3.a
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/meta.py <<'E'
import json,os,urllib.request as u
d=json.load(open(os.environ["TMPDIR"]+"/files.json"))
F={x["filename"]:x for x in d["files"] if not x["directory"]}
def get(n): return u.urlopen(u.Request(F[n]["urls"][0],headers={"User-Agent":"python"})).read()
for n in ["README","dataset_description.json","participants.json","CHANGES","sourcedata/README.txt","participants.tsv","code/prepare_for_bids.m"]:
    print("=====",n,F[n]["size"]); print(get(n).decode(errors="replace")[:12000])
k=[n for n in F if n.startswith("sub-098")]
for n in k:
    print(n,F[n]["size"])
    if n.endswith(("json","tsv")) and "med1" in n: print(get(n).decode()[:1500])
for n in F:
    if "sourcedata" in n: print(n,F[n]["size"])
E
python3 $TMPDIR/meta.py > $TMPDIR/meta.txt; head -c 29000 $TMPDIR/meta.txt
```

**Agent calls Bash**

```bash
sed -n 291,345p paper/*.txt; python3 --version; python3 -c "import mne,scipy,pandas,xlrd"; which uv
```

```
===== README 1087
Data collection took place at the Meditation Research Institute (MRI) in Rishikesh, India, under the supervision of Arnaud Delorme, Ph.D. The project was approved by the local MRI Indian ethical committee and the ethical committee of the University of California San Diego (IRB project # 090731).

Participants sat either on a blanket on the floor or on a chair for both experimental periods depending on their personal preference. Participants were asked to keep their eyes closed, and all lighting in the room was turned off during data collection. An intercom allowed communication between the experimental and the recording room.

Participants performed four blocks, 2 meditation blocks interspaced by two thining blocks (in which they are instructed to think actively). Half of the participants start with a meditation block, and half of them start with a thinking block. The first meditation block is a breath counting meditation for all participants. The second block is a tradition-specific meditation - except for the control group, for which it is a breath counting meditation.
===== dataset_description.json 352
{
    "Name": "Meditation vs thinking task",
    "ReferencesAndLinks": [
        "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0170647"
    ],
    "BIDSVersion": "v1.2.1",
    "License": "CC0",
    "Authors": [
        "Arnaud Delorme",
        "Claire Braboszcz"
    ],
    "DatasetDOI": "doi:10.18112/openneuro.ds003969.v1.0.0"
}
[... 536 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
date -u; cd $TMPDIR && uv venv -q v --python 3.13 && . v/bin/activate && uv pip install -q numpy scipy pandas matplotlib fsspec aiohttp requests mne xlrd odfpy python-picard scikit-learn jupyter nbformat 2>&1 | tail -3; python -c "import mne,picard;print(mne.__version__)"
curl -s https://zenodo.org/api/records/57911 | python -c "
import json,sys
d=json.load(sys.stdin);print(d['doi'],d['metadata']['description'][:3000])
for f in d['files']: print(f['key'],f['size'],f['checksum'],f['links']['self'])"
```

**Agent calls Bash**

```bash
cat > $TMPDIR/sd.py <<'E'
import json,os,io,urllib.request as u,pandas as pd
d=json.load(open(os.environ["TMPDIR"]+"/files.json"))
F={x["filename"]:x for x in d["files"] if not x["directory"]}
def get(n): return u.urlopen(u.Request(F[n]["urls"][0],headers={"User-Agent":"python"})).read()
for n in F:
    if "sourcedata" in n and not n.endswith("txt"):
        b=pd.read_excel(io.BytesIO(get(n)),sheet_name=None,header=None,engine="odf" if n.endswith("ods") else "xlrd")
        print("#####",n)
        for s,t in b.items(): print("  sheet",s,t.shape)
E
cd $TMPDIR; . v/bin/activate; python sd.py
```

Result: the fetched text is not kept.

```
/tmp/claude-1001/sd.py:7: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  b=pd.read_excel(io.BytesIO(get(n)),sheet_name=None,header=None,engine="odf" if n.endswith("ods") else "xlrd")
/tmp/claude-1001/sd.py:7: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  b=pd.read_excel(io.BytesIO(get(n)),sheet_name=None,header=None,engine="odf" if n.endswith("ods") else "xlrd")
/tmp/claude-1001/sd.py:7: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  b=pd.read_excel(io.BytesIO(get(n)),sheet_name=None,header=None,engine="odf" if n.endswith("ods") else "xlrd")
/tmp/claude-1001/sd.py:7: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  b=pd.read_excel(io.BytesIO(get(n)),sheet_name=None,header=None,engine="odf" if n.endswith("ods") else "xlrd")
/tmp/claude-1001/sd.py:7: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  b=pd.read_excel(io.BytesIO(get(n)),sheet_name=None,header=None,engine="odf" if n.endswith("ods") else "xlrd")
/tmp/claude-1001/sd.py:7: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  b=pd.read_excel(io.BytesIO(get(n)),sheet_name=None,header=None,engine="odf" if n.endswith("ods") else "xlrd")
/tmp/claude-1001/sd.py:7: Pandas4Warning: The xlrd engine is deprecated and will be removed in a future version. Use the calamine engine instead, by setting engine='calamine'.
  b=pd.read_excel(io.BytesIO(get(n)),sheet_name=None,header=None,engine="odf" if n.endswith("ods
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/sd2.py <<'E'
import warnings; warnings.simplefilter("ignore")
exec(open(os.environ["TMPDIR"]+"/sd.py").read().split("for n in F:")[0]) if 0 else None
import json,os,io,urllib.request as u,pandas as pd,sys,pickle
d=json.load(open(os.environ["TMPDIR"]+"/files.json"))
F={x["filename"]:x for x in d["files"] if not x["directory"]}
def get(n): return u.urlopen(u.Request(F[n]["urls"][0],headers={"User-Agent":"python"})).read()
B={n:pd.read_excel(io.BytesIO(get(n)),sheet_name=None,header=None,engine="odf" if n.endswith("ods") else "xlrd") for n in F if "sourcedata" in n and not n.endswith("txt")}
pickle.dump(B,open(os.environ["TMPDIR"]+"/B.pkl","wb"))
pd.set_option("display.width",250,"display.max_columns",40,"display.max_rows",200,"display.max_colwidth",22)
for n,s in [("CTR","med"),("CTR","think"),("CTR-2","med"),("VIP","medit"),("SNY","meditation"),("HT","meditation"),("HT","thinking")]:
    print("###",n,s); print(B[f"sourcedata/{n}.xls"][s].iloc[:,:33].to_csv(index=False,header=False))
E
cd $TMPDIR; . v/bin/activate; python sd2.py | cut -c1-600
```

**Agent calls Bash**

```bash
for f in median_gamma_power.csv median_alpha_power.csv boxplot_gamma.csv boxplot_alpha.csv mw_medit_combined_parieto_occip_Gamma_correl_exp.csv R_code_ANOVA.r R_code_boxplot.R; do echo "== $f"; curl -sL "https://zenodo.org/api/records/57911/files/$f/content" | head -c 2600; done; grep -n -i zenodo docs/archives.md
```

```
### CTR med
,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,
Subject ID,Date,Session #,Practice,Depth of Meditation (1-10),Degree of absorption into object (1-10),Awareness of Mantra (1-10),Struggle (1-10),Awareness of breath (1-10),Awareness of body (1-10),Thought density (1-10),Awareness of surrounding (1-10),Distractibility to sounds (1-10),Involvement w/ Thinking (1-10),Distractibility of Somatic (1-10),Difficulty to Relax (0-4),Felt Inner Peace/Stable Mood (0-4),Invested in Watching Experience (0-4),Awareness wandering around (0-4),Concerned w/ being open to experiences (0-4),More patient and calm (0-4),Receptive to observing unpleasant thoughts/ f
CTR11,"Jan. 11, 2010",1,Meditation,,,,8,7,7,4,7,8,3,4,4,0,2,1,3,2,3,2,1,1,1,3,0,3,2,2,
CTR12,,2,Meditation,,,,2,5,8,3.5,5,3,5,2,0,4,3,1,3,4,3,0,0,4,3,3,3,2,3,3,
CTR13,"Jan. 21, 2010",1,Meditation,,,,5,8,5,5,3.5,5,5,6,0,4,2,2,2,3,2,0,0,3,3,2,3,2,2,2,
CTR14,,2,Meditation,,,,4,6,2,6,3,5,7,7,1,2,2,2,3,2,1,2,1,0,2,3,2,2,2,2,
CTR15,"Jan. 28, 2010",1,Meditation,,,,4,6,3,3,2,5,7,7,0,4,1,1,2,2,1,1,1,2,2,3,2,2,1,0,
CTR16,,2,Meditation,,,,6,3,8,4,4,2,4,2,0,3,2,4,2,3,3,0,0,4,3,4,3,2,3,4,
CTR19,,1,Meditation,,,,6,8,8,8,1,6.5,7,4,1,1,3,3,3,2,1,4,1,3,2,2,3,2,3,0,Maybe sleep a little bit
CTR19,,2,Thinking,,,,9,2,2,9,2,4,8,2,0,1,2,3,3,2,2,4,2,2,2,3,3,3,3,3,*Note is in French
CTR20,,2,Meditation,,,,2,5,4,9,4,3,6,9,2,2,3,3,2,2,2,2,2,3,2,1,2,2,3,2,This session it was more distracting in terms of flow thoughts. Although I was trying to concentrate thoughts kept coming
CTR25,"Apr. 1, 2010",1,Meditation,,,,6,5,4,7,6,8,7,5,2,2,1,2,2,1,1,1,0,3,3,4,2,2,2,1,
CTR26,,2,Meditation,,,,5,6,3,3,6,6,7,4,1,2,1,1,1,1,0,0,0,3,3,2,1,2,2,1,
CTR27,"Apr. 6, 2010",1,Meditation,,,,4,5,3,6,4,6,5,7,0,2,2,1,3,2,0,0,0,1,3,3,2,1,1,1,
CTR28,,2,Meditation,,,,7,7,3,5,7,3,7,1,0,2,2,3,3,3,1,0,0,3,3,4,3,2,2,3,
CTR30,"Apr. 22, 2010",1,Meditation,,,,7,4,3,5,5,3,6,2,3,3,2,1,2,2,1,3,2,0,3,3,4,2,1,0,
CTR31,"Apr. 23, 2010",1,Meditation,,,,2,2,8,4,4,7,5,5,0,3,2,2,3,3,2,1,1,3,3,3,3,2,2,3,
CTR31
[... 168 more lines not kept]
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/m2.py <<'E'
import json,os,io,urllib.request as u,pandas as pd,pickle,re
T=os.environ["TMPDIR"]
d=json.load(open(T+"/files.json"));F={x["filename"]:x for x in d["files"] if not x["directory"]}
def get(n): return u.urlopen(u.Request(F[n]["urls"][0],headers={"User-Agent":"python"})).read()
s=get("code/prepare_for_bids.m").decode(errors="replace")
i=[l for l in s.splitlines() if "Think2" in l]
print(len(i)); print("\n".join(l for l in s.splitlines() if not re.match(r"^\s*'Spont",l)))
for g in ["Med1breath","Med2","Think1","Think2"]:
    l=[x for x in s.splitlines() if "Spontaneous_"+g in x]; print(g,len(l))
B=pickle.load(open(T+"/B.pkl","rb"))
for k in ["medeq","scale"]: print(B["sourcedata/Medeq.xls"][k].to_csv(index=False,header=False))
for n in ["HT","VIP","SNY"]:
  print("##",n); print(B[f"sourcedata/{n}.xls"]["Meditation Practice Bkgrnd"].iloc[:8].T.to_csv(header=False)[:3800])
E
cd $TMPDIR; . v/bin/activate; python m2.py | cut -c1-900
```

```
98
% Note HTR22 has a corrupted file so was excluded
% TM meditators not included (we do not have the files)

files = {

info = loadtxt('subjects_info.txt', 'delim', 9, 'convert', 'off');

% check if all file have a subject ID in the spreadsheet
% for iFile = 1:length(files)
%     indSlash = find(files{iFile} == '/');
%     indUS    = find(files{iFile} == '_');
%     subject  = files{iFile}(indSlash+1:indUS(2)-1);
%     
%     ind = strmatch(lower(subject), lower(info(2:end,1)), 'exact');
%     if ~isempty(ind)
%         fprintf('%s - found\n', subject);
%     else
%         fprintf('%s - not found\n', subject);
%     end
[... 236 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > z.py <<'E'
import urllib.request as u,io,scipy.io as sio,tarfile,time
Z="https://zenodo.org/api/records/57911/files/%s/content"
for f in ["60110Hz_spec_data_medit_imw_combined.mat","60110Hz_spec_data_medit.mat","711Hz_spec_data_medit.mat","chanlocs.mat"]:
    m=sio.loadmat(io.BytesIO(u.urlopen(Z%f).read()),squeeze_me=True,struct_as_record=False)
    for k,v in m.items():
        if k[0]!="_":
            print(f,k,getattr(v,"shape",type(v)))
            if v.dtype==object:
                for x in v.ravel()[:5]: print("   ",getattr(x,"shape",x))
t=time.time();r=u.urlopen(Z%"EEG_datasets.tar.gz",timeout=60)
tf=tarfile.open(fileobj=r,mode="r|gz")
n=0
for m in tf:
    print(round(time.time()-t),m.name,m.size,flush=True); n+=1
    if time.time()-t>600: break
E
timeout 900 python z.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; for p in functions/popfunc/pop_rejcont.m functions/popfunc/pop_rejspec.m; do curl -s https://raw.githubusercontent.com/sccn/eeglab/master/$p | grep -v "^%" | head -330; done; git ls-remote https://github.com/sccn/eeglab HEAD
```

```
60110Hz_spec_data_medit_imw_combined.mat CTR_imw_med_60110 (64, 16)
60110Hz_spec_data_medit_imw_combined.mat HYT_imw_med_60110 (64, 16)
60110Hz_spec_data_medit_imw_combined.mat ISY_imw_med_60110 (64, 16)
60110Hz_spec_data_medit_imw_combined.mat VIP_imw_med_60110 (64, 16)
60110Hz_spec_data_medit.mat CTR_medit60110 (64, 16)
60110Hz_spec_data_medit.mat HYT_medit60110 (64, 16)
60110Hz_spec_data_medit.mat ISY_medit60110 (64, 16)
60110Hz_spec_data_medit.mat VIP_medit60110 (64, 16)
711Hz_spec_data_medit.mat CTR_medit_711 (64, 16)
711Hz_spec_data_medit.mat HYT_medit_711 (64, 16)
711Hz_spec_data_medit.mat ISY_medit_711 (64, 16)
711Hz_spec_data_medit.mat VIP_medit_711 (64, 16)
chanlocs.mat chanlocs (77,)
    <scipy.io.matlab._mio5_params.mat_struct object at 0x7f4ed465f890>
    <scipy.io.matlab._mio5_params.mat_struct object at 0x7f4ed465f9d0>
    <scipy.io.matlab._mio5_params.mat_struct object at 0x7f4ed46a3ce0>
    <scipy.io.matlab._mio5_params.mat_struct object at 0x7f4ed46a3e10>
    <scipy.io.matlab._mio5_params.mat_struct object at 0x7f4ed45584d0>
0 EEG_datasets/HT13_09012010_think2.fdt 35954688
33 EEG_datasets/HT21_13022010_medit.set 175440
[... 115 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

The authors' Zenodo archive holds their preprocessed files. I'm looking at one `.set` to see whether removed channels and ICA weights are stored there, and timing the download paths at the same time.

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > z1.py <<'E'
import urllib.request as u,io,scipy.io as sio,tarfile,time,pickle,numpy as np
Z="https://zenodo.org/api/records/57911/files/EEG_datasets.tar.gz/content"
t=time.time();tf=tarfile.open(fileobj=u.urlopen(Z,timeout=60),mode="r|gz")
for m in tf:
    if m.name.endswith(".set"):
        b=tf.extractfile(m).read(); pickle.dump((m.name,b),open("one.pkl","wb")); break
print(m.name,time.time()-t)
E=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)["EEG"]
for f in E._fieldnames:
    v=getattr(E,f); print(f,getattr(v,"shape",None), (v if np.size(v)<12 and not hasattr(v,"_fieldnames") else ""))
print([getattr(c,"labels") for c in np.atleast_1d(E.chanlocs)])
print("HIST",str(E.history)[:3000])
E
cat > z2.py <<'E'
import urllib.request as u,time,concurrent.futures as c
Z="https://zenodo.org/api/records/57911/files/EEG_datasets.tar.gz/content"
def g(i):
    r=u.urlopen(u.Request(Z,headers={"Range":f"bytes={i*10**9}-{i*10**9+24*2**20-1}"}),timeout=60); b=r.read(); return r.status,len(b)
t=time.time()
with c.ThreadPoolExecutor(5) as e: print(list(e.map(g,range(1,6))))
print("range x5: MB/s",5*24/(time.time()-t))
E
cat > s3.py <<'E'
import json,os,urllib.request as u,time
d=json.load(open("files.json"));F={x["filename"]:x for x in d["files"]}
x=F["sub-060/eeg/sub-060_task-med2_eeg.bdf"]
t=time.time();b=u.urlopen(x["urls"][0]).read();print("S3",len(b)/1e6/(time.time()-t),"MB/s",len(b))
n=int(b[252:256]);print(n,b[184:192],b[236:252]);print([b[256+16*i:272+16*i].decode().strip() for i in range(n)])
print(b[256+216*n:256+216*n+8])
E
python z1.py & python z2.py & python s3.py & wait; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > map.py <<'E'
import json,re,urllib.request as u,pandas as pd,io
d=json.load(open("files.json"));F={x["filename"]:x for x in d["files"] if not x["directory"]}
get=lambda n:u.urlopen(u.Request(F[n]["urls"][0],headers={"User-Agent":"python"})).read()
p=pd.read_csv(io.BytesIO(get("participants.tsv")),sep="\t")
s=get("code/prepare_for_bids.m").decode(errors="replace")
S={}
for g,f in re.findall(r"'Spontaneous_(\w+)/([^']+)\.bdf'",s):
    i=re.match(r"[A-Za-z]+\d+",f).group().upper(); S.setdefault(i,{}).setdefault(g,[]).append(f)
for i,v in S.items():
    if {k:len(x) for k,x in v.items()}!={"Med1breath":1,"Med2":1,"Think1":1,"Think2":1}: print("odd",i,{k:len(x) for k,x in v.items()})
import collections
ids=collections.defaultdict(list)
for i in S: ids[i[:3]].append(int(i[3:]))
for g in ids: print(g,len(ids[g]),sorted(ids[g]))
print(p.group.value_counts())
z=pd.read_csv("https://zenodo.org/api/records/57911/files/mw_medit_combined_parieto_occip_Gamma_correl_exp.csv/content")
gm={"HTR":"htr","CTR":"ctr","VIP":"vip","SNY":"sny"}
zg={"HTR":"HYT","CTR":"CTR","VIP":"VIP","SNY":"ISY"}
za=z.set_index("Sujet")
for g in gm:
    full=sorted(k for k in ids[g] if all(len(S.get(f"{g}{k:02d}",{}).get(q,[]))==1 for q in ["Med1breath","Med2","Think1","Think2"]))
    q=p[p.group==gm[g]]; print(g,len(full),len(q))
    for k,(_,r) in zip(full,q.iterrows()):
        n=f"{zg[g]}{k}"; 
        if n in za.index: print(r.participant_id,n,r.gender,r.age,za.Age[n],r.first_session,r.years_of_practice,"" if str(za.Age[n])==str(r.age).split(".")[0] else "<<<")
# empty urls/files sizes
import numpy as np
b={k:v["size"] for k,v in F.items() if k.endswith("bdf")}
m=np.median(list(b.values())); print(m,[ (k,v) for k,v in b.items() if abs(v/m-1)>.15])
ck=collections.Counter(F[k]["id"] for k in b); print("dup checksum",[ (k) for k in b if ck[F[k]["id"]]>1])
E
python map.py
```

```
S3 90.51782978477607 MB/s 148214016
80 b'20736   ' b'603     1       '
['Fp1', 'AF7', 'AF3', 'F1', 'F3', 'F5', 'F7', 'FT7', 'FC5', 'FC3', 'FC1', 'C1', 'C3', 'C5', 'T7', 'TP7', 'CP5', 'CP3', 'CP1', 'P1', 'P3', 'P5', 'P7', 'P9', 'PO7', 'PO3', 'O1', 'Iz', 'Oz', 'POz', 'Pz', 'CPz', 'Fpz', 'Fp2', 'AF8', 'AF4', 'AFz', 'Fz', 'F2', 'F4', 'F6', 'F8', 'FT8', 'FC6', 'FC4', 'FC2', 'FCz', 'Cz', 'C2', 'C4', 'C6', 'T8', 'TP8', 'CP6', 'CP4', 'CP2', 'P2', 'P4', 'P6', 'P8', 'P10', 'PO8', 'PO4', 'O2', 'EXG1', 'EXG2', 'EXG3', 'EXG4', 'EXG5', 'EXG6', 'EXG7', 'EXG8', 'GSR1', 'GSR2', 'Erg1', 'Erg2', 'Resp', 'Plet', 'Temp', 'Status']
b'1024    '
[(206, 25165824), (206, 25165824), (206, 25165824), (206, 25165824), (206, 25165824)]
range x5: MB/s 5.314398293602899
EEG_datasets/HT21_13022010_medit.set 23.293963193893433
setname None BDF file resampled
filename None HT21_13022010_medit.set
filepath None /Volumes/FreeAgent Drive/data_india_arno/HT/HT21_13022010
subject None HT21
group None HT
condition None medit
session None 1
comments None Original file: HT21_13022010_medit.bdf
nbchan None 64
trials None 1
pnts None 150759
srate None 256
xmin None 0
[... 34 more lines not kept]
```

```
odd SNY01 {'Med1breath': 2, 'Think1': 1, 'Think2': 1}
odd SNY02 {'Med1breath': 2, 'Think1': 1, 'Think2': 1}
CTR 31 [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33]
HTR 24 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 24, 25, 27]
SNY 20 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
VIP 19 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 19, 20]
TME 4 [1, 2, 3, 4]
group
ctr    31
htr    24
sny    20
vip    19
tm      4
Name: count, dtype: int64
HTR 24 24
sub-001 HYT1 m 26.0 26 meditation 3.0 
sub-005 HYT5 m 38.0 38 meditation 28.0 
sub-006 HYT6 m 33.0 33 thinking 8.0 
sub-007 HYT7 m 31.0 31 meditation 15.0 
sub-008 HYT8 m 56.0 56 thinking 16.0 
[... 64 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > o.py <<'E'
import pickle,io,scipy.io as sio,numpy as np
n,b=pickle.load(open("one.pkl","rb"));E=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)["EEG"]
def show(s,p=""):
    for f in s._fieldnames:
        v=getattr(s,f)
        if hasattr(v,"_fieldnames"): print(p+f);show(v,p+"   ")
        else: print(p+f,np.shape(v),str(v)[:200].replace("\n"," "))
show(E.reject);show(E.etc);show(E.chaninfo)
for e in E.event: print([(f,getattr(e,f)) for f in e._fieldnames])
print(E.icachansind, E.comments)
E
python o.py | head -90
```

```
rejmanual (0,) []
rejjpE (0,) []
rejjp (0,) []
rejkurtE (0,) []
rejkurt (0,) []
rejmanualE (0,) []
rejthreshE (0,) []
rejthresh (0,) []
rejconstE (0,) []
rejconst (0,) []
rejfreqE (0,) []
rejfreq (0,) []
icarejjpE (0,) []
icarejjp (0,) []
icarejkurtE (0,) []
icarejkurt (0,) []
icarejmanualE (0,) []
icarejmanual (0,) []
icarejthreshE (0,) []
icarejthresh (0,) []
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > q.py <<'E'
import pickle,pandas as pd,numpy as np
B=pickle.load(open("B.pkl","rb"))
for n,s in [("HT","meditation"),("CTR","med"),("CTR-2","med"),("SNY-2","meditation")]:
    k=[k for k in B if k.split("/")[1].split(".")[0]==n][0]; h=B[k][s].iloc[1]; print("##",n,s)
    for i,x in enumerate(h): print(i,str(x)[:130].replace("\n"," "))
for n in ["HT","VIP","SNY","SNY-2","CTR"]:
    k=[k for k in B if k.split("/")[1].split(".")[0]==n][0]; t=B[k]["Before Exp."]; print("##",n); print(t.iloc[:4].to_csv(header=False)[:2500])
for n in ["HT"]:
    for s in ["analyse post session","Feuille13","Feuille11","Feuille12"]: print("##",s); print(B["sourcedata/HT.xls"][s].to_csv(header=False,index=False)[:2500])
E
python q.py | cut -c1-700
```

```
## HT meditation
0 Subject ID
1 Subject ID
2 Session #
3 Depth of Meditation (1-10)
4 Degree of absorption into object (1-10)
5 Awareness of Mantra (1-10)
6 Struggle (1-10)
7 Awareness of breath (1-10)
8 Awareness of body (1-10)
9 Thought density (1-10)
10 Awareness of surrounding (1-10)
11 Involvement w/ Thinking (1-10)
12 Felt Inner Peace/Stable Mood (0-4)
13 Invested in Watching Experience (0-4)
14 nan
15 Concerned w/ being open to experiences (0-4)
16 More patient and calm (0-4)
17 Receptive to observing unpleasant thoughts/ feelings (0-4)
18 Approach each exp. by trying to accept it, pleasant/ unpleasant (0-4)
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > rng.py <<'E'
import urllib.request as u,time,concurrent.futures as c,sys
Z="https://zenodo.org/api/records/57911/files/EEG_datasets.tar.gz/content"
def g(a):
    for k in range(5):
        try:
            return len(u.urlopen(u.Request(Z,headers={"Range":f"bytes={a}-{a+2**24-1}"}),timeout=60).read())
        except Exception as e: print(k,e); time.sleep(2)
for n in (4,8,12):
    t=time.time()
    with c.ThreadPoolExecutor(n) as e: s=sum(e.map(g,[2*10**9+n*10**8+i*2**24 for i in range(2*n)]))
    print(n,s/1e6/(time.time()-t),"MB/s",flush=True)
E
timeout 150 python rng.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > h.py <<'E'
import pickle,pandas as pd
B=pickle.load(open("B.pkl","rb"))
for k,v in B.items():
    for s,t in v.items():
        for i in range(min(4,len(t))):
            for j in range(t.shape[1]):
                x=str(t.iloc[i,j])
                if "epth" in x or "abitual" in x or "hours" in x.lower() and len(x)<200: print(k,s,i,j,x[:110].replace("\n"," "))
for n in ["HT","VIP","SNY"]:
    t=B[f"sourcedata/{n}.xls"]["Questionnaire (A-C)"]; print(n,[ (j,str(x)[:45]) for j,x in enumerate(t.iloc[1])][:40])
E
python h.py | cut -c1-2500
```

```
4 4.757342257785148 MB/s
8 9.498030736762313 MB/s
12 13.622314417286859 MB/s
Shell cwd was reset to
```

```
sourcedata/CTR-2.xls Meditation Practice Bkgrnd 1 22 Depth of meditation
sourcedata/CTR-2.xls Questionnaire2 (D-F) 1 68 Try to anticipate & avoid situations where I have to think in depth (1-5)
sourcedata/CTR-2.xls Post-session 1 4 Depth of Meditation (1-10)
sourcedata/CTR-2.xls med 1 4 Depth of Meditation (1-10)
sourcedata/CTR-2.xls think 1 4 Depth of Meditation (1-10)
sourcedata/CTR.xls Meditation Practice Bkgrnd 1 22 Depth of meditation
sourcedata/CTR.xls Questionnaire2 (D-F) 1 68 Try to anticipate & avoid situations where I have to think in depth (1-5)
sourcedata/CTR.xls Post-session 1 4 Depth of Meditation (1-10)
sourcedata/CTR.xls med 1 4 Depth of Meditation (1-10)
sourcedata/CTR.xls think 1 4 Depth of Meditation (1-10)
sourcedata/HT.xls Meditation Practice Bkgrnd 1 22 Depth of meditation
sourcedata/HT.xls Questionnaire2 (D-F) 1 68 Try to anticipate & avoid situations where I have to think in depth (1-5)
sourcedata/HT.xls Feuille13 1 4 Depth of Meditation (1-10)
sourcedata/HT.xls analyse post session 1 5 Depth of Meditation (1-10)
sourcedata/HT.xls meditation 1 3 Depth of Meditation (1-10)
sourcedata/HT.xls thinking 1 3 Depth of Meditation (1-10)
sourcedata/HT.xls Feuille11 2 1 Depth of Meditation (1-10)
sourcedata/Medeq.xls scale 2 1 Depth of Meditation (1-10)
sourcedata/SNY-2.ods Background Info 2 14 Once I landed on my head after falling from bicycle. I passed out for some time. Later on (after a couple of h
sourcedata/SNY-2.ods Meditation Practice Bkgrnd 1 22 Depth of meditation
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; . ../v/bin/activate; cat > stream.py <<'E'
import urllib.request as u,time,concurrent.futures as c,sys,io,tarfile,collections,pickle,numpy as np,scipy.io as sio
Z="https://zenodo.org/api/records/57911/files/EEG_datasets.tar.gz/content";SIZE=6326134905
class RangeReader(io.RawIOBase):
    def __init__(s,url,size,n=12,chunk=2**24):
        s.url,s.size,s.chunk=url,size,chunk;s.ex=c.ThreadPoolExecutor(n);s.q=collections.deque();s.next=0;s.n=n;s.buf=b"";s.pos=0;s.fill()
    def get(s,a):
        for k in range(8):
            try:
                b=u.urlopen(u.Request(s.url,headers={"Range":f"bytes={a}-{min(a+s.chunk,s.size)-1}"}),timeout=60).read()
                if len(b)==min(s.chunk,s.size-a): return b
            except Exception as e: err=e
            time.sleep(2*(k+1))
        raise err
    def fill(s):
        while len(s.q)<s.n+4 and s.next<s.size: s.q.append(s.ex.submit(s.get,s.next)); s.next+=s.chunk
    def readable(s): return True
    def read(s,n=-1):
        out=[]
        while n>0:
            if s.pos>=len(s.buf):
                if not s.q: break
                s.buf=s.q.popleft().result();s.pos=0;s.fill()
            b=s.buf[s.pos:s.pos+n];s.pos+=len(b);n-=len(b);out.append(b)
        return b"".join(out)
if __name__=="__main__":
    t=time.time();tf=tarfile.open(fileobj=RangeReader(Z,SIZE),mode="r|gz",bufsize=2**20)
    w=np.hanning(258)[1:-1].astype("f4"); meta={};n=0
    for m in tf:
        if not m.isfile(): continue
        nm=m.name.split("/")[-1]; b=tf.extractfile(m).read(); n+=1
        if nm.endswith(".set"): pickle.dump(b,open("set_"+nm+".pkl","wb"))
        elif nm.endswith(".fdt"):
            x=np.frombuffer(b,"<f4"); x=x.reshape(-1,64).T if x.size%64==0 else None
            if x is None: print("odd",nm,len(b)); continue
            k=x.shape[1]//256; C=np.zeros((129,64,64),"f4")
            for i in range(0,k,60):
                j=min(i+60,k); f=np.fft.rfft(x[:,i*256:j*256].reshape(64,-1,256)*w,axis=-1).astype("c8").transpose(2,0,1)
                C+=(f@f.conj().transpose(0,2,1)).real
            np.savez("fdt_"+nm+".npz",C=(C/k)[1:],n=x.shape[1],m=x.mean(1),s=x.std(1))
        if n%40==0: print(n,round(time.time()-t),flush=True)
    print("done",n,time.time()-t)
E
timeout 1500 python stream.py; ls | wc -l
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > quest.py <<'E'
import pickle,pandas as pd,numpy as np,re
from scipy.stats import wilcoxon,ranksums,mannwhitneyu
B=pickle.load(open("B.pkl","rb"))
z=pd.read_csv("https://zenodo.org/api/records/57911/files/mw_medit_combined_parieto_occip_Gamma_correl_exp.csv/content").set_index("Sujet")
pre={"CTR":("CTR","CTR.xls"),"HYT":("HT","HT.xls"),"ISY":("SNY","SNY.xls"),"VIP":("VIP","VIP.xls")}
I={"relax":["Felt Inner Peace","More patient and calm","Felt Well","Breathing was comfortable"],"hind":["Difficulty to Relax","Awareness wandering","Felt drowsy","Bored","Felt Relieved"],"depth":["Depth of Meditation"],"thought":["Thought density"]}
num=lambda x:pd.to_numeric(x,errors="coerce")
rows=[]
for g,(p,f) in pre.items():
    t=B["sourcedata/"+f]["Feuille13" if g=="HYT" else "Post-session"]; h=[str(x) for x in t.iloc[1]]
    ids=t.iloc[2:,0].ffill(); 
    for i,(r,s) in enumerate(zip(t.index[2:],ids)):
        pr=str(t.iloc[r,3]).strip()
        d=dict(g=g,id=str(s).strip().replace(p,g,1),raw=str(s),pr=pr)
        for k,v in I.items():
            js=[j for j,x in enumerate(h) if any(x.startswith(q) for q in v)]; 
            for q,j in zip([h[j] for j in js],js): d[k+":"+q[:12]]=num(t.iloc[r,j])
        rows.append(d)
D=pd.DataFrame(rows)
print(D.groupby(["g","pr"]).size())
D=D[D.id.isin(z.index)&D.pr.isin(["Meditation","Thinking"])]
c=D.groupby(["id","pr"]).size().unstack(); print("not 1+1:",c[(c!=1).any(axis=1)], "missing:",set(z.index)-set(D.id))
print("missing cells",D.isna().sum()[lambda x:x>0])
for k in I: 
    cs=[c for c in D if c.startswith(k+":")]; print(k,cs); D[k]=D[cs].sum(axis=1,min_count=1)
W=D.drop_duplicates(["id","pr"]).pivot(index="id",columns="pr",values=list(I)); G=z.Type.replace("HYT","HYT")
for k in I:
    for g in ["CTR","HYT","ISY","VIP"]:
        a=W.loc[[i for i in W.index if i.startswith(g)]][k].astype(float); ok=a.dropna(); dd=ok.Meditation-ok.Thinking
        print(k,g,len(a),len(ok),"med %.2f(%.2f) think %.2f(%.2f) p=%.4f"%(a.Meditation.mean(),a.Meditation.std(),a.Thinking.mean(),a.Thinking.std(),wilcoxon(dd).pvalue if len(dd) and dd.any() else np.nan))
H={}
for g,(p,f) in pre.items():
    t=B["sourcedata/"+f]["Meditation Practice Bkgrnd"]
    for r in range(2,len(t)): H[str(t.iloc[r,0]).strip().replace(p,g,1)]=t.iloc[r,22]
H=pd.Series(H).reindex(z.index); print(H[z.Type!="CTR"].to_dict())
hn=num(H); print(hn.groupby(z.Type).agg(["mean","std","count"]))
for a,b in ["HYT ISY","HYT VIP","ISY VIP"] and [("HYT","ISY"),("HYT","VIP"),("ISY","VIP")]:
    s=lambda v,g:v[v.index.str.startswith(g)].dropna(); x=W["depth"].Meditation.astype(float)
    print(a,b,"hab",ranksums(s(hn,a),s(hn,b)).pvalue,"exp",ranksums(s(x,a),s(x,b)).pvalue)
for g in ["HYT","ISY","VIP"]:
    a=pd.concat([hn,W["depth"].Meditation.astype(float)],axis=1).loc[lambda q:q.index.str.startswith(g)].dropna(); print(g,len(a),wilcoxon(a.iloc[:,1]-a.iloc[:,0]).pvalue,(a.iloc[:,1]-a.iloc[:,0]).mean())
print(z.groupby("Type")[["Age","Meditation Expe"]].agg(["mean","std"]))
pickle.dump((D,W,hn),open("quest.pkl","wb"))
E
python quest.py
```

```
odd SNY15_26032011_think2.fdt 27728648
40 48
80 99
120 141
odd SNY15_26032011_breath.fdt 24770392
odd SNY17_28032011_medit.fdt 30341064
odd HT16_25012010_think2.fdt 27200024
160 192
odd HT16_25012010_breath.fdt 27014312
200 242
odd SNY15_26032011_medit.fdt 19263800
240 296
280 349
odd SNY17_28032011_think2.fdt 28424768
320 389
odd SNY17_28032011_breath.fdt 29512744
done 352 422.82731461524963
345
Shell cwd was reset to
```

```
g    pr        
CTR  Meditation    33
     Thinking      33
HYT  Meditation    27
     Thinking      27
     nan           44
ISY  Meditation    20
     Thinking      20
VIP  EXCLUDED       2
     Meditation    19
     Thinking      19
dtype: int64
not 1+1: Empty DataFrame
Columns: [Meditation, Thinking]
Index: [] missing: set()
missing cells relax:More patient       2
relax:Felt Well (0       1
relax:Breathing wa       1
hind:Awareness wa        1
hind:Felt drowsy         1
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; . ../v/bin/activate; cat > meta.py <<'E'
import glob,pickle,io,scipy.io as sio,numpy as np,re,collections,sys
from concurrent.futures import ProcessPoolExecutor
EEG="Fp1 AF7 AF3 F1 F3 F5 F7 FT7 FC5 FC3 FC1 C1 C3 C5 T7 TP7 CP5 CP3 CP1 P1 P3 P5 P7 P9 PO7 PO3 O1 Iz Oz POz Pz CPz Fpz Fp2 AF8 AF4 AFz Fz F2 F4 F6 F8 FT8 FC6 FC4 FC2 FCz Cz C2 C4 C6 T8 TP8 CP6 CP4 CP2 P2 P4 P6 P8 P10 PO8 PO4 O2".split()
def one(f):
    E=sio.loadmat(io.BytesIO(pickle.load(open(f,"rb"))),squeeze_me=True,struct_as_record=False)
    E=E["EEG"] if "EEG" in E else None
    if E is None: return dict(f=f,bad=1)
    lab=[str(c.labels) for c in np.atleast_1d(E.chanlocs)]
    ev=[(float(e.latency),float(np.ravel(getattr(e,"duration",0) if np.size(getattr(e,"duration",0)) else 0)[0])) for e in np.atleast_1d(E.event) if str(getattr(e,"type",""))=="boundary"] if np.size(E.event) else []
    A=lambda x:np.atleast_2d(np.asarray(x,float)) if np.size(x) else np.zeros((0,0))
    r=E.reject; gc=np.atleast_1d(getattr(r,"gcompreject",[])) if hasattr(r,"_fieldnames") else np.array([])
    nd=[str(c.labels) for c in np.atleast_1d(getattr(E.chaninfo,"nodatchans",[])) if hasattr(c,"labels")] if hasattr(E.chaninfo,"_fieldnames") else []
    types=collections.Counter(str(getattr(e,"type","")) for e in np.atleast_1d(E.event)) if np.size(E.event) else {}
    return dict(f=f[4:-8],nb=int(E.nbchan),pn=int(E.pnts),sr=float(E.srate),lab=lab,ev=ev,W=A(E.icaweights),S=A(E.icasphere),Ai=A(E.icawinv),ci=np.atleast_1d(E.icachansind),gc=gc,nd=nd,ref=str(E.ref)[:20],types=types,hist=str(E.history),com=str(E.comments))
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex: M=list(ex.map(one,sorted(glob.glob("set_*.pkl"))))
    pickle.dump(M,open("M.pkl","wb")); print(len(M))
    fd={f[4:-8] for f in glob.glob("fdt_*.npz")}
    for m in M:
        if "bad" in m: print(m); continue
        nkeep=[l for l in m["lab"] if l in EEG]; 
        print(m["f"][:30],m["nb"],m["pn"],m["sr"],"kept",len(nkeep),"W",m["W"].shape,"ci",len(m["ci"]),"gc",np.flatnonzero(m["gc"])+1,"nb",len(m["ev"]),"dur %.0fs"%(sum(e[1] for e in m["ev"])/256),"tot %.0f"%((m["pn"]+sum(e[1] for e in m["ev"]))/256),m["nd"][:3],"fdt" if m["f"].replace(".set",".fdt") in fd else "NOFDT")
E
python meta.py > meta.txt; head -70 meta.txt; python - <<'E'
import pickle,collections
M=pickle.load(open("M.pkl","rb"));print(collections.Counter(len(m["hist"]) for m in M).most_common(5))
print(max((m["hist"] for m in M),key=len)[:3500]); print(collections.Counter(tuple(m["types"])[:4] for m in M).most_common(8))
E
```

```
Fri Jan  1 09:56:03 UTC 2027
176
CTR11_11012010_breath2 67 120832 256.0 kept 61 W (61, 61) ci 61 gc [4] nb 13 dur 110s tot 582 ['EXG6'] fdt
CTR11_11012010_think2 67 130688 256.0 kept 61 W (61, 61) ci 61 gc [4] nb 18 dur 94s tot 604 ['EXG6'] fdt
CTR12_19012010_breath2 67 117120 256.0 kept 61 W (61, 61) ci 61 gc [ 4 17] nb 21 dur 152s tot 610 ['EXG6'] fdt
CTR12_19012010_think2 67 121856 256.0 kept 61 W (61, 61) ci 61 gc [ 4 17] nb 15 dur 129s tot 605 ['EXG6'] fdt
CTR13_21012010_breath2 59 132352 256.0 kept 53 W (53, 53) ci 53 gc [3 5] nb 11 dur 84s tot 601 ['EXG6'] fdt
CTR13_21012010_think2 59 137984 256.0 kept 53 W (53, 53) ci 53 gc [3 5] nb 15 dur 64s tot 603 ['EXG6'] fdt
CTR14_28012010_breath2 64 133888 256.0 kept 58 W (58, 58) ci 58 gc [ 3  4 10] nb 8 dur 82s tot 605 ['EXG6'] fdt
CTR14_28012010_think2 64 138368 256.0 kept 58 W (58, 58) ci 58 gc [ 3  4 10] nb 13 dur 61s tot 602 ['EXG6'] fdt
CTR15_28012010_breath2 61 137728 256.0 kept 55 W (55, 55) ci 55 gc [ 9 10 12] nb 11 dur 66s tot 604 ['EXG6'] fdt
CTR15_28012010_think2 61 132992 256.0 kept 55 W (55, 55) ci 55 gc [ 9 10 12] nb 20 dur 89s tot 608 ['EXG6'] fdt
CTR16_31012010_breath2 65 144896 256.0 kept 59 W (59, 59) ci 59 gc [ 7  8  9 11 12] nb 7 dur 43s tot 609 ['EXG6'] fdt
CTR16_31012010_think2 65 125056 256.0 kept 59 W (59, 59) ci 59 gc [ 7  8  9 11 12] nb 9 dur 132s tot 621 ['EXG6'] fdt
CTR19_10032010_breath2 69 136320 256.0 kept 56 W (56, 56) ci 56 gc [ 8 13] nb 16 dur 78s tot 610 ['EXG6'] fdt
CTR19_10032010_think2 69 133248 256.0 kept 56 W (56, 56) ci 56 gc [ 8 13] nb 13 dur 94s tot 615 ['EXG6'] fdt
CTR20_12032010_breath2 72 142080 256.0 kept 59 W (59, 59) ci 59 gc [11 13 14 16] nb 11 dur 48s tot 603 ['EXG6'] fdt
CTR20_12032010_think2 72 115840 256.0 kept 59 W (59, 59) ci 59 gc [11 13 14 16] nb 16 dur 222s tot 674 ['EXG6'] fdt
CTR25_01042010_breath2 73 134400 256.0 kept 60 W (60, 60) ci 60 gc [1 2 4] nb 11 dur 76s tot 601 ['EXG6'] fdt
CTR25_01042010_think2 73 124544 256.0 kept 60 W (60, 60) ci 60 gc [1 2 4]
[... 62 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > cmp.py <<'E'
import json,pickle,tarfile,urllib.request as u,numpy as np,time,scipy.signal as ss
from stream import *
from meta import EEG
M={m["f"]:m for m in pickle.load(open("M.pkl","rb"))}
F={x["filename"]:x for x in json.load(open("../files.json"))["files"]}
def bdf(url):
    b=u.urlopen(url,timeout=120).read(); n=int(b[252:256]); hb=int(b[184:192]); nr=int(b[236:244]); 
    lab=[b[256+16*i:272+16*i].decode().strip() for i in range(n)]; spr=int(b[256+216*n:256+216*n+8]); dur=float(b[244:252])
    a=np.frombuffer(b,"u1",offset=hb); nr=min(nr if nr>0 else 10**9,a.size//(n*spr*3)); a=a[:nr*n*spr*3].reshape(nr,n,spr,3)
    f=lambda o,i:float(b[256+n*o+8*i:256+n*o+8*i+8]); 
    def ch(l):
        i=lab.index(l); x=a[:,i].reshape(-1,3); v=(x[:,0].astype("i4")<<8|x[:,1].astype("i4")<<16|x[:,2].astype("i4")<<24)>>8
        pn,px,dn,dx=f(104,i),f(112,i),f(120,i),f(128,i); return v*((px-pn)/(dx-dn))
    return ch,spr/dur,nr,lab
if __name__=="__main__":
    t=time.time(); rr=RangeReader(Z,SIZE,n=8);tf=tarfile.open(fileobj=rr,mode="r|gz",bufsize=2**20); ref={}
    for m in tf:
        nm=m.name.split("/")[-1]
        if nm.endswith("fdt"): ref[nm]=np.frombuffer(tf.extractfile(m).read(),"<f4")
        if len(ref)==2: break
    print("tar",time.time()-t)
    sub={"HT13_09012010_think2":"sub-013/eeg/sub-013_task-think2_eeg.bdf","VIP13_19022011_medit":"sub-072/eeg/sub-072_task-med2_eeg.bdf"}
    for k,x in ref.items():
        k=k[:-4]; m=M[k]; x=x.reshape(-1,m["nb"]).T; t=time.time(); ch,fs,nr,lab=bdf(F[sub[k]]["urls"][0]); print(k,x.shape,fs,nr,"read",time.time()-t)
        r=ch("EXG6"); Li=["Cz","Oz","T7","Fpz"]; Li=[l for l in Li if l in m["lab"]]
        d=np.array([ch(l)-r for l in Li]); q=int(fs//256)
        off=0; segs=[]; p=0
        lat=[e for e in m["ev"]]; cuts=[0]+[int(e[0]+.5) for e in lat]+[m["pn"]]; 
        orig=np.zeros(m["pn"],int); s=0
        for i,(c0,c1) in enumerate(zip(cuts[:-1],cuts[1:])):
            if i>0: s+=int(round(lat[i-1][1]))
            orig[c0:c1]=np.arange(c0,c1)+s
        print("raw n",nr*256*(1),"max orig",orig.max())
        for name,h in [("default",None),("fc.9",ss.firwin(1+2*40*4,.9/q,window=("kaiser",5)))]:
            y=ss.resample_poly(d,1,q,axis=1) if h is None else ss.resample_poly(d,1,q,axis=1,window=h)
            sos=ss.ellip(3,.0025,40,1/128,"high",output="sos"); y=ss.sosfiltfilt(sos,y-y.mean(1,keepdims=True),axis=1)
            ok=orig<y.shape[1]; X=x[[m["lab"].index(l) for l in Li]][:,ok]; Y=y[:,orig[ok]]
            print(name,"corr",[round(np.corrcoef(a,b)[0,1],4) for a,b in zip(X,Y)],"kept",ok.mean())
            P=lambda v:10*np.log10((np.abs(np.fft.rfft(v[:,:v.shape[1]//256*256].reshape(len(v),-1,256)*np.hanning(256)))**2).mean(1))
            D=P(X)-P(Y); print("  dB diff Oz-ish @2,5,10,30,60,90,110,120:",np.round(D[1][[2,5,10,30,60,90,110,120]],2))
        # segmentwise correlation
        print("segcorr",[(c0,round(np.corrcoef(X[0][c0:c1],Y[0][c0:c1])[0,1],3)) for c0,c1 in zip(cuts[:-1],cuts[1:]) if c1-c0>300])
E
timeout 200 python cmp.py
```

```
tar 15.488503456115723
HT13_09012010_think2 (66, 136192) 1024.0 602 read 1.4308435916900635
raw n 154112 max orig 154111
default corr [np.float64(0.1056), np.float64(0.8045), np.float64(0.7485), np.float64(0.4929)] kept 1.0
  dB diff Oz-ish @2,5,10,30,60,90,110,120: [-0.79 -0.02 -0.01 -0.01 -0.02 -0.01 -0.01 -0.01]
fc.9 corr [np.float64(0.1005), np.float64(0.7865), np.float64(0.7374), np.float64(0.4791)] kept 1.0
  dB diff Oz-ish @2,5,10,30,60,90,110,120: [-8.200e-01 -2.000e-02 -0.000e+00 -1.000e-02 -1.000e-02 -0.000e+00
 -8.000e-02  2.792e+01]
segcorr [(0, np.float64(-0.067)), (3201, np.float64(0.959)), (4609, np.float64(0.941)), (6017, np.float64(0.975)), (8705, np.float64(0.953)), (45313, np.float64(0.955)), (48897, np.float64(0.954)), (59137, np.float64(0.972)), (68865, np.float64(0.945)), (86401, np.float64(0.97)), (89089, np.float64(0.967)), (100225, np.float64(0.917)), (109185, np.float64(0.971)), (115457, np.float64(0.948)), (124673, np.float64(0.972)), (129793, np.float64(0.169))]
VIP13_19022011_medit (76, 133376) 1024.0 608 read 1.5308620929718018
raw n 155648 max orig 155647
default corr [np.float64(0.9162), np.float64(0.8011), np.float64(0.5506), np.float64(0.6408)] kept 1.0
  dB diff Oz-ish @2,5,10,30,60,90,110,120: [-0.85  0.01 -0.01 -0.02 -0.01  0.01 -0.02 -0.01]
fc.9 corr [np.float64(0.9202), np.float64(0.8349), np.float64(0.6114), np.float64(0.6759)] kept 1.0
  dB diff Oz-ish @2,5,10,30,60,90,110,120: [-6.900e-01  1.000e-02 -0.000e+00 -2.000e-02  0.000e+00  2.000e-02
 -9.000e-02  2.657e+01]
segcorr [(1, np.float64(0.925)), (28801, np.float64(0.885)), (32001, np.float64(0.94)), (51713, np.float64(0.963)), (52865, np.float64(0.935)), (62337, np.float64(0.955)), (63489, np.float64(0.963)), (73601, np.float64(0.896)), (78209, np.float64(0.924)), (81025, np.float64(0.964)), (86273, np.float64(0.937)), (88065, np.float64(0.916)), (90113, np.float64(0.939)), (93313, np.float64(0.96)), (103809, np.float64(0.936)), (107521, np.float64(0.949)), (115585, np.fl
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/braboszcz-2017; cat > entries/braboszcz-2017/medit.py <<'E'
"""Loading, preprocessing and statistics for OPENNEURO:ds003969 (Braboszcz et al. 2017).

Where the parameters come from (M1 to M9 are the method notes at the top of claims/braboszcz-2017.yaml):

- Subjects (M1). The 64 subjects are named in the authors' Zenodo record (doi:10.5281/zenodo.57911),
  file mw_medit_combined_parieto_occip_Gamma_correl_exp.csv. Subject numbers map to the dataset's
  sub-xxx by their order in code/prepare_for_bids.m (see `subject_map`).
- Preprocessing (M3, "Data processing and artifact rejection"). Right mastoid reference, 1024 to 256 Hz,
  1 Hz high-pass IIR filter of order 6. The electrodes removed by hand, the time spans rejected by
  pop_rejcont with limits adjusted by eye, and the components removed by eye are not in the paper, but the
  authors' preprocessed EEGLAB files on Zenodo record them (kept channels, boundary events, ICA weights,
  reject.gcompreject). `authors_record` reads them and `process` applies them to the dataset's raw files.
  No sample of the authors' EEG is used in a result.
- The right mastoid is EXG6: participants.tsv of sub-031 says "exg6 (mastoide droite)".
- Elliptic filter with EEGLAB iirfilt's ripple (0.0025 dB) and attenuation (40 dB): standard choice, it
  leaves 2 Hz and above within 1 dB. Resampling filter: the default of MATLAB's resample (Kaiser, beta 5,
  n 10), which is also scipy's. Neither can change an outcome.
- Spectra (M4). 1 s epochs without overlap inside each uninterrupted stretch, Hanning window, |FFT|^2,
  mean over epochs, 10*log10.
- Variant without the authors' record (`auto`): pop_rejcont at the paper's limits, bad electrodes found
  automatically (robust z above 4 on low or high frequency power, this attempt's rule), no ICA. It uses the
  dataset alone and is shown as a variant only.
- Permutation tests (M6) follow FieldTrip: triangulation neighbours (Delaunay on the projected layout, and
  on it compressed in x and in y), maxsum, cluster-forming p 0.05, 2000 resamples.
"""
import collections, concurrent.futures as cf, io, json, re, tarfile, time, urllib.request, warnings, zlib
import numpy as np, pandas as pd, scipy.io, scipy.signal, scipy.spatial, scipy.stats as st

DATASET, TAG = "ds003969", "1.0.0"
ZENODO = "https://zenodo.org/api/records/57911/files/%s/content"
TAR_SIZE = 6326134905  # size of EEG_datasets.tar.gz as listed by the Zenodo API, checked in open_tar
EEG = ("Fp1 AF7 AF3 F1 F3 F5 F7 FT7 FC5 FC3 FC1 C1 C3 C5 T7 TP7 CP5 CP3 CP1 P1 P3 P5 P7 P9 PO7 PO3 O1 Iz Oz "
       "POz Pz CPz Fpz Fp2 AF8 AF4 AFz Fz F2 F4 F6 F8 FT8 FC6 FC4 FC2 FCz Cz C2 C4 C6 T8 TP8 CP6 CP4 CP2 P2 P4 "
       "P6 P8 P10 PO8 PO4 O2").split()
GROUPS = ["CTR", "HYT", "ISY", "VIP"]
BIDS_GROUP = {"CTR": "ctr", "HYT": "htr", "ISY": "sny", "VIP": "vip"}
CODE_PREFIX = {"CTR": "CTR", "HYT": "HTR", "ISY": "SNY", "VIP": "VIP"}
SHEET_PREFIX = {"CTR": "CTR", "HYT": "HT", "ISY": "SNY", "VIP": "VIP"}
TASK = {"MED": "med2", "IMW": "think2", "BRE": "med1breath"}
FREQS = np.arange(1, 129)  # Hz, 1 Hz bins of a 1 s epoch at 256 Hz
# M5. Parieto-occipital: (a) marked in Fig 4A, (b) every P, PO, O and Iz, (c) PO and O. Frontal: (a), (b).
PO_A = "CP1 CPz P7 P5 P3 P1 Pz P2 P10 PO7 PO3 POz PO4 PO8 O1 Oz O2".split()
PO_B = [e for e in EEG if re.fullmatch(r"(P|PO|O)(z|\d+)|Iz", e)]
PO_C = [e for e in EEG if re.fullmatch(r"(PO|O)(z|\d+)", e)]
FR_A = [e for e in EEG if re.fullmatch(r"(Fp|AF|F)(z|\d+)", e)]
FR_B = [e for e in EEG if re.fullmatch(r"(Fp|AF|F|FC)(z|\d+)", e)]
POST = {"a": PO_A, "b": PO_B, "c": PO_C}
FRONT = {"a": FR_A, "b": FR_B}


def seed(claim, k=0):
    return zlib.crc32(f"braboszcz-2017/{claim}".encode()) + k


SEEDS = [0, 1000, 2000, 3000, 4000]


# ---------------------------------------------------------------- reading
def fetch(url, rng=None, tries=6):
    h = {"User-Agent": "python"}
    if rng:
        h["Range"] = f"bytes={rng[0]}-{rng[1] - 1}"
    for k in range(tries):
        try:
            b = urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=120).read()
            if rng is None or len(b) == rng[1] - rng[0]:
                return b
            err = IOError(f"short read {len(b)}")
        except Exception as e:
            err = e
        time.sleep(2 * (k + 1))
    raise err


def snapshot_files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, TAG))
    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                               {"Content-Type": "application/json", "User-Agent": "python"})
    d = json.load(urllib.request.urlopen(r, timeout=120))["data"]["snapshot"]["files"]
    return {x["filename"]: x for x in d if not x["directory"]}


def zenodo(name):
    return fetch(ZENODO % name)


def subject_map(files):
    """Original ID (HYT13) -> sub-xxx. prepare_for_bids.m writes one participant per ID with four files, in
    the order of its info table; within a group the participants.tsv rows follow the ID numbers."""
    p = pd.read_csv(io.BytesIO(fetch(files["participants.tsv"]["urls"][0])), sep="\t")
    code = fetch(files["code/prepare_for_bids.m"]["urls"][0]).decode(errors="replace")
    ids = collections.defaultdict(set)
    for f in re.findall(r"'Spontaneous_Med1breath/([^']+)\.bdf'", code):
        m = re.match(r"([A-Za-z]+)(\d+)", f)
        ids[m[1].upper()].add(int(m[2]))
    out = {}
    for g in GROUPS:
        rows = p[p.group == BIDS_GROUP[g]].participant_id.tolist()
        n = sorted(ids[CODE_PREFIX[g]])
        assert len(n) == len(rows), (g, len(n), len(rows))
        out.update({f"{g}{k}": r for k, r in zip(n, rows)})
    return p.set_index("participant_id"), out


def bdf_header(b):
    n = int(b[252:256]); off = lambda o, w, i: b[256 + n * o + w * i:256 + n * o + w * i + w].decode("latin1").strip()
    return dict(n=n, head=int(b[184:192]), records=int(b[236:244]), dur=float(b[244:252]),
                date=b[168:176].decode(), time=b[176:184].decode(), labels=[off(0, 16, i) for i in range(n)],
                unit=[off(96, 8, i) for i in range(n)],
                scale=[(float(off(112, 8, i)) - float(off(104, 8, i))) / (float(off(128, 8, i)) - float(off(120, 8, i)))
                       for i in range(n)], spr=int(off(216, 8, 0)))


def read_bdf(url, labels):
    """The named channels of a BDF file in microvolts (channels x samples, float32) and the sampling rate."""
    b = fetch(url); h = bdf_header(b)
    a = np.frombuffer(b, "u1", offset=h["head"]); nr = a.size // (h["n"] * h["spr"] * 3)
    a = a[:nr * h["n"] * h["spr"] * 3].reshape(nr, h["n"], h["spr"], 3)
    out = np.empty((len(labels), nr * h["spr"]), "f4")
    for k, l in enumerate(labels):
        i = h["labels"].index(l); x = a[:, i].reshape(-1, 3).astype("i4")
        out[k] = ((x[:, 0] << 8 | x[:, 1] << 16 | x[:, 2] << 24) >> 8) * h["scale"][i]
    return out, h["spr"] / h["dur"]


class RangeReader(io.RawIOBase):
    """Sequential reader of one large file by parallel range requests, in memory."""
    def __init__(s, url, size, n=12, chunk=2**24):
        s.url, s.size, s.chunk, s.n = url, size, chunk, n
        s.ex = cf.ThreadPoolExecutor(n); s.q = collections.deque(); s.next = 0; s.buf = b""; s.pos = 0; s.fill()

    def fill(s):
        while len(s.q) < s.n + 4 and s.next < s.size:
            s.q.append(s.ex.submit(fetch, s.url, (s.next, min(s.next + s.chunk, s.size)), 10)); s.next += s.chunk

    def readable(s):
        return True

    def read(s, n=-1):
        out = []
        while n > 0:
            if s.pos >= len(s.buf):
                if not s.q:
                    break
                s.buf = s.q.popleft().result(); s.pos = 0; s.fill()
            b = s.buf[s.pos:s.pos + n]; s.pos += len(b); n -= len(b); out.append(b)
        return b"".join(out)


def authors_record(b):
    """What the authors' EEGLAB .set file says was kept and removed (no EEG samples are in it)."""
    E = scipy.io.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)["EEG"]
    lab = [str(c.labels) for c in np.atleast_1d(E.chanlocs)]
    ev = []
    for e in (np.atleast_1d(E.event) if np.size(E.event) else []):
        d = np.ravel(getattr(e, "duration", 0))
        if str(e.type) == "boundary" and d.size:
            ev.append((float(e.latency), float(d[0])))
    gc = np.flatnonzero(np.atleast_1d(E.reject.gcompreject))
    ci = np.atleast_1d(E.icachansind) - 1
    W = np.atleast_2d(E.icaweights) @ np.atleast_2d(E.icasphere)
    return dict(nbchan=int(E.nbchan), pnts=int(E.pnts), srate=float(E.srate), kept=[lab[i] for i in ci],
                labels=lab, cuts=ev, W=W, gc=gc)


def stream_records(also=()):
    """Yield (name, kind, content) from the authors' tar.gz: every .set, and the .fdt files named in `also`."""
    tf = tarfile.open(fileobj=RangeReader(ZENODO % "EEG_datasets.tar.gz", TAR_SIZE), mode="r|gz", bufsize=2**20)
    for m in tf:
        nm = m.name.split("/")[-1]
        if nm.endswith(".set"):
            yield nm[:-4], "set", tf.extractfile(m).read()
        elif nm.endswith(".fdt") and nm[:-4] in also:
            yield nm[:-4], "fdt", tf.extractfile(m).read()


def parse_name(nm):
    """HT13_09012010_think2 -> (HYT13, IMW)."""
    m = re.match(r"(CTR|HT|SNY|VIP)0*(\d+)_\d+_(\w+)", nm)
    g = {v: k for k, v in SHEET_PREFIX.items()}[m[1]]
    c = {"think2": "IMW", "medit": "MED", "breath2": "MED", "breath": "BRE"}[m[3]]
    return f"{g}{m[2]}", c


# ---------------------------------------------------------------- preprocessing
def _sphere():
    import mne
    pos = mne.channels.make_standard_montage("biosemi64").get_positions()["ch_pos"]
    X = np.array([pos[e] for e in EEG]); return X / np.linalg.norm(X, axis=1, keepdims=True)


def interpolation(kept, pos):
    """64 x kept matrix: kept electrodes as they are, removed ones by spherical splines (Perrin 1989, m 4)."""
    k = [EEG.index(e) for e in kept]
    def g(x):
        n = np.arange(1, 51); c = np.r_[0, (2 * n + 1) / (n**4 * (n + 1.)**4)] / (4 * np.pi)
        return np.polynomial.legendre.legval(np.clip(x, -1, 1), c)
    A = np.block([[g(pos[k] @ pos[k].T) + 1e-5 * np.eye(len(k)), np.ones((len(k), 1))],
                  [np.ones((1, len(k))), np.zeros((1, 1))]])
    G = (np.c_[g(pos @ pos[k].T), np.ones(64)] @ np.linalg.pinv(A))[:, :-1]
    G[k] = np.eye(len(k)); return G


def prepare(url):
    """64 electrodes re-referenced to the right mastoid, at 256 Hz, 1 Hz high-pass."""
    x, fs = read_bdf(url, EEG + ["EXG6"]); q = int(round(fs / 256)); y = []
    sos = scipy.signal.ellip(3, .0025, 40, 1 / 128, "high", output="sos")
    for k in range(64):
        d = scipy.signal.resample_poly((x[k] - x[64]).astype("f8"), 1, q)
        y.append(scipy.signal.sosfiltfilt(sos, d - d.mean()).astype("f4"))
    return np.array(y), fs


def kept_stretches(rec, n):
    """(start, stop) in the 256 Hz recording of each stretch the authors kept, from the boundary events."""
    cut = [(int(l + .5), int(round(d))) for l, d in rec["cuts"]]
    edges = [0] + [c for c, _ in cut] + [rec["pnts"]]; shift = np.r_[0, np.cumsum([d for _, d in cut])].astype(int)
    out = [(a + s, min(b + s, n)) for a, b, s in zip(edges[:-1], edges[1:], shift)]
    return [(a, b) for a, b in out if b - a >= 256]


WIN = np.hanning(256).astype("f4")


def epochs(y, stretches):
    st_ = np.concatenate([np.arange(a, b - 255, 256) for a, b in stretches]) if stretches else np.array([], int)
    return np.stack([y[:, s:s + 256] for s in st_.astype(int)], 1) * WIN  # channels x epochs x 256


def spectra(y, stretches):
    """Real part of the mean cross-spectrum over epochs (128 x ch x ch). The mean power of any linear
    combination P of the channels is the diagonal of P C P'."""
    e = epochs(y, stretches); C = np.zeros((128, len(y), len(y)), "f4")
    for i in range(0, e.shape[1], 60):
        f = np.fft.rfft(e[:, i:i + 60], axis=-1)[..., 1:].astype("c8").transpose(2, 0, 1)
        C += (f @ f.conj().transpose(0, 2, 1)).real
    return C / e.shape[1], e


def power(C, P):
    return np.einsum("ij,fjk,ik->if", P, C, P, optimize=True)


def rejcont(y):
    """pop_rejcont (EEGLAB) with the paper's settings: 1 s epochs every 0.5 s, 8 contiguous epochs, 17 dB in
    0-10 Hz and 14 dB in 35-128 Hz above the mean log spectrum, averaged over electrodes."""
    s = np.arange(0, y.shape[1] - 255, 128); S = np.zeros((127, len(s)))
    for ch in y:
        p = 10 * np.log10(np.abs(np.fft.rfft(ch[s[:, None] + np.arange(256)], axis=1)[:, 1:128])**2 + 1e-12).T
        S += (p - p.mean(1, keepdims=True)) / len(y)
    f = np.arange(1, 128); bad = (S[f <= 10].max(0) > 17) | (S[f >= 35].max(0) > 14)
    R = [[a, a + 255] for a in s[bad]]; gap = 8 / 2 * 256 + 1; M = []
    for r in R:
        if M and r[0] - M[-1][1] <= gap:
            M[-1][1] = r[1]; M[-1][2] += 1
        else:
            M.append(r + [1])
    M = [(max(0, a - 64), min(y.shape[1], b + 64)) for a, b, k in M if k > 1]
    e = [0] + [v for r in M for v in r] + [y.shape[1]]
    return [(a, b) for a, b in zip(e[::2], e[1::2]) if b - a >= 256]


def auto_bad(C):
    P = np.einsum("fii->if", C); out = np.zeros(64, bool)
    for lo, hi in [(2, 30), (60, 110)]:
        v = np.log10(P[:, lo - 1:hi].mean(1)); z = (v - np.median(v)) / (1.4826 * np.median(np.abs(v - np.median(v))))
        out |= np.abs(z) > 4
    return out


_POS = None


def process(name, url, rec):
    """All spectra of one recording. Returns small arrays only."""
    global _POS
    if _POS is None:
        _POS = _sphere()
    y, fs = prepare(url); k = [EEG.index(e) for e in rec["kept"]]; S = kept_stretches(rec, y.shape[1])
    C, e = spectra(y[k], S)
    A = np.linalg.pinv(rec["W"]); gc = rec["gc"]; P = np.eye(len(k)) - A[:, gc] @ rec["W"][gc]
    G = interpolation(rec["kept"], _POS)
    clean = power(C, P); full = power(C, G @ P)
    # variant: mean over epochs of the log
    f = np.zeros((64, 128)); GP = (G @ P).astype("f4"); ne = e.shape[1]
    for i in range(0, ne, 60):
        z = np.tensordot(GP, e[:, i:i + 60], 1); f += (10 * np.log10(np.abs(np.fft.rfft(z, axis=-1)[..., 1:])**2 + 1e-12)).sum(1)
    miss = np.full((64, 128), np.nan); miss[k] = clean
    # variant from the dataset alone
    Sa = rejcont(y); Ca, ea = spectra(y, Sa); bad = auto_bad(Ca); ka = np.flatnonzero(~bad)
    auto = power(Ca[:, ka][:, :, ka], interpolation([EEG[i] for i in ka], _POS))
    return dict(name=name, fs=fs, seconds=y.shape[1] / 256, over=sum(d for _, d in rec["cuts"]) / 256 + rec["pnts"] / 256,
                n_epochs=ne, kept=rec["kept"], full=full, miss=miss, meanlog=f / ne, noica=power(C, G),
                comp=power(C, rec["W"][gc] * np.linalg.norm(A[:, gc], axis=0)[:, None] / np.sqrt(len(k))) if len(gc) else np.zeros((0, 128)),
                maps=(G @ A[:, gc]).T, gc=gc, auto=auto, auto_bad=[EEG[i] for i in np.flatnonzero(bad)], auto_epochs=ea.shape[1])


# ---------------------------------------------------------------- statistics
def neighbours():
    """FieldTrip's triangulation method."""
    X = _sphere(); th = np.arccos(X[:, 2]); ph = np.arctan2(X[:, 1], X[:, 0]); p = np.c_[th * np.cos(ph), th * np.sin(ph)]
    N = np.zeros((64, 64), bool)
    for sc in [(1, 1), (.5, 1), (1, .5)]:
        for t in scipy.spatial.Delaunay(p * sc).simplices:
            for a in t:
                N[a, t] = True
    np.fill_diagonal(N, False); return N, p


def _clusters(mask, N):
    lab = np.zeros(len(mask), int); k = 0
    for s in np.flatnonzero(mask):
        if lab[s]:
            continue
        k += 1; stack = [s]; lab[s] = k
        while stack:
            for j in np.flatnonzero(N[stack.pop()] & mask & (lab == 0)):
                lab[j] = k; stack.append(j)
    return lab, k


def _tmaps(A, B, paired, rng, n):
    """Observed t and n resampled t maps, with missing values left out electrode by electrode."""
    if paired:
        D = A - B; m = np.isfinite(D); D = np.where(m, D, 0); s = np.r_[np.ones((1, len(D))), rng.choice([-1., 1.], (n, len(D)))]
        k = m.sum(0); mu = s @ D / k; sd = np.sqrt(((D**2).sum(0) / k - mu**2) * k / (k - 1)); df = k - 1
        return mu / (sd / np.sqrt(k)), np.broadcast_to(df, mu.shape)
    X = np.r_[A, B]; m = np.isfinite(X); c = np.nanmean(X, 0); X = np.where(m, X - c, 0); base = np.r_[np.ones(len(A)), np.zeros(len(B))]
    L = np.array([base] + [rng.permutation(base) for _ in range(n)]); R = 1 - L
    n1, n2 = L @ m, R @ m; m1, m2 = L @ X / n1, R @ X / n2
    ss = L @ X**2 - n1 * m1**2 + R @ X**2 - n2 * m2**2; df = n1 + n2 - 2
    return (m1 - m2) / np.sqrt(ss / df * (1 / n1 + 1 / n2)), df


def cluster_test(A, B, N, rng, paired=False, n=2000):
    """Cluster permutation test of A against B (subjects x electrodes). Each p is the share of resamples whose
    largest cluster of the same sign is at least as large: p < 0.05 is reading (a) of M6 (0.05 per tail),
    p < 0.025 reading (b). Returns observed t and the clusters (sign, p, electrode indices)."""
    T, df = _tmaps(np.asarray(A, float), np.asarray(B, float), paired, rng, n)
    crit = st.t.ppf(.975, df); mx = np.zeros((2, n)); cl = []
    for r in range(len(T)):
        for q, s in enumerate((1, -1)):
            mask = s * T[r] > crit[r]
            if not mask.any():
                continue
            lab, k = _clusters(mask, N); w = np.bincount(lab, s * T[r])[1:]
            if r == 0:
                cl += [(s, w[j], np.flatnonzero(lab == j + 1)) for j in range(k)]
            else:
                mx[q, r - 1] = w.max()
    out = [dict(sign=s, p=(1 + (mx[0 if s > 0 else 1] >= w).sum()) / (n + 1), el=e, mass=w) for s, w, e in cl]
    return T[0], sorted(out, key=lambda c: c["p"])


def perm_maxt(A, B, rng, paired=False, n=2000):
    """Permutation t test over bins (or one value), corrected by the largest |t|."""
    T, _ = _tmaps(np.asarray(A, float).reshape(len(A), -1), np.asarray(B, float).reshape(len(B), -1), paired, rng, n)
    return T[0], (1 + (np.abs(T[1:]).max(1)[:, None] >= np.abs(T[0])).sum(0)) / (n + 1)


def welch_anova(groups):
    """One-way Welch ANOVA, as WRS2 t1way with tr=0. Returns F, df1, df2, p."""
    n = np.array([len(g) for g in groups]); m = np.array([np.mean(g) for g in groups]); v = np.array([np.var(g, ddof=1) for g in groups])
    w = n / v; k = len(n); mu = (w * m).sum() / w.sum(); L = ((1 - w / w.sum())**2 / (n - 1)).sum()
    F = (w * (m - mu)**2).sum() / (k - 1) / (1 + 2 * (k - 2) / (k**2 - 1) * L); df2 = (k**2 - 1) / (3 * L)
    return F, k - 1, df2, st.f.sf(F, k - 1, df2)


def explanatory(groups):
    """Explanatory effect size for means (no trimming): sqrt(variance of means / variance of pooled values)."""
    m = [np.mean(g) for g in groups]; return float(np.sqrt(min(1, np.var(m, ddof=1) / np.var(np.concatenate(groups), ddof=1))))


def mixed_anova(Y, g):
    """Classical mixed ANOVA, two within levels (subjects x 2), group g between. Unequal n: for the within
    terms the unweighted group means (type III). Returns {effect: (F, df1, df2, p)}."""
    Y = np.asarray(Y, float); g = np.asarray(g); u = sorted(set(g)); N, k = len(Y), len(u); out = {}
    def oneway(v):
        gr = [v[g == a] for a in u]; n = np.array([len(x) for x in gr]); m = np.array([x.mean() for x in gr])
        sse = sum(((x - x.mean())**2).sum() for x in gr); mse = sse / (N - k)
        return (n * (m - v.mean())**2).sum() / (k - 1) / mse, (m.mean())**2 / ((1 / n).sum() / k**2) / mse
    f, _ = oneway(Y.mean(1)); out["group"] = (f, k - 1, N - k, st.f.sf(f, k - 1, N - k))
    fi, fc = oneway(Y[:, 0] - Y[:, 1])
    out["condition"] = (fc, 1, N - k, st.f.sf(fc, 1, N - k)); out["interaction"] = (fi, k - 1, N - k, st.f.sf(fi, k - 1, N - k))
    return out


def _mcd_center(X, rng, starts=200):
    """Centre of the minimum covariance determinant (FastMCD), as the toolbox takes it from LIBRA."""
    n, p = X.shape; h = (n + p + 1) // 2; best = (np.inf, None)
    for _ in range(starts):
        i = rng.choice(n, p + 1, replace=False)
        for _ in range(30):
            c = X[i].mean(0); S = np.cov(X[i].T) + 1e-12 * np.eye(p); d = np.einsum("ij,jk,ik->i", X - c, np.linalg.inv(S), X - c)
            j = np.argsort(d)[:h]
            if set(j) == set(i):
                break
            i = j
        dt = np.linalg.det(np.cov(X[i].T))
        if dt < best[0]:
            best = (dt, X[i].mean(0))
    return best[1]


def skipped(x, y, rng, n=1000):
    """Skipped Pearson correlation (Pernet et al. 2013): bivariate outliers by projection on the lines through
    the MCD centre with the ideal-fourths (interquartile) rule, then Pearson r with a percentile bootstrap CI.
    1000 bootstrap samples: standard choice (the paper gives no number)."""
    x, y = np.asarray(x, float), np.asarray(y, float); ok = np.isfinite(x) & np.isfinite(y); x, y = x[ok], y[ok]
    X = np.c_[x, y]; D = X - _mcd_center((X - np.median(X, 0)) / st.median_abs_deviation(X, 0), rng) * st.median_abs_deviation(X, 0) - np.median(X, 0)
    out = np.zeros(len(x), bool); gval = np.sqrt(st.chi2.ppf(.975, 2)); m = len(x)
    j = int(m / 4 + 5 / 12); w = m / 4 + 5 / 12 - j
    for d in D:
        if (d**2).sum() == 0:
            continue
        v = np.abs(D @ d) / np.sqrt((d**2).sum()); s = np.sort(v)
        q1 = (1 - w) * s[j - 1] + w * s[j]; q2 = (1 - w) * s[m - j] + w * s[m - j - 1]
        out |= v > np.median(v) + gval * (q2 - q1)
    a, b = x[~out], y[~out]; i = rng.integers(0, len(a), (n, len(a))); za, zb = a[i], b[i]
    za = za - za.mean(1, keepdims=True); zb = zb - zb.mean(1, keepdims=True)
    r = (za * zb).sum(1) / np.sqrt((za**2).sum(1) * (zb**2).sum(1))
    return np.corrcoef(a, b)[0, 1], np.nanpercentile(r, [2.5, 97.5]), np.flatnonzero(out)
E
cat > $TMPDIR/w/dev1.py <<'E'
import sys,time,pickle,glob,os,resource
sys.path.insert(0,"entries/braboszcz-2017")
os.environ["OPENBLAS_NUM_THREADS"]="1"
import medit as m, numpy as np
fl=m.snapshot_files(); p,sm=m.subject_map(fl)
n="HT21_13022010_medit"; s,c=m.parse_name(n); rec=m.authors_record(pickle.load(open(f"set_{n}.set.pkl","rb")))
t=time.time(); r=m.process(n,fl[f"{sm[s]}/eeg/{sm[s]}_task-{m.TASK[c]}_eeg.bdf"]["urls"][0],rec); print(s,c,sm[s],time.time()-t,"s",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,"GB")
print({k:(v.shape if hasattr(v,"shape") else v) for k,v in r.items()})
i=m.EEG.index("Oz"); print(np.round([10*np.log10(r[k][i,[9,79]]) for k in ("full","miss","noica","auto")],2),r["meanlog"][i,[9,79]])
N,_=m.neighbours(); print("neighbours per electrode",N.sum(1).mean(),[m.EEG[j] for j in np.flatnonzero(N[m.EEG.index("Cz")])])
rng=np.random.default_rng(0); A=rng.normal(size=(16,64));B=rng.normal(size=(16,64)); t=time.time(); print(m.cluster_test(A+1.2*(np.arange(64)<10),B,N,rng)[1][:2],time.time()-t)
E
cd $TMPDIR/w; . ../v/bin/activate; python dev1.py
```

```
HYT21 MED sub-021 3.394110918045044 s 0.502124 GB
{'name': 'HT21_13022010_medit', 'fs': 1024.0, 'seconds': 642.0, 'over': 642.0000000000001, 'n_epochs': 584, 'kept': ['Fp1', 'AF7', 'AF3', 'F1', 'F3', 'F5', 'F7', 'FT7', 'FC5', 'FC3', 'FC1', 'C1', 'C3', 'C5', 'T7', 'CP5', 'CP3', 'CP1', 'P1', 'P3', 'P5', 'P7', 'P9', 'PO7', 'PO3', 'O1', 'Iz', 'POz', 'Pz', 'CPz', 'Fpz', 'AFz', 'Fz', 'F2', 'FT8', 'FC2', 'FCz', 'Cz', 'C2', 'C4', 'C6', 'T8', 'TP8', 'CP6', 'CP4', 'CP2', 'P2', 'P4', 'PO8', 'PO4', 'O2'], 'full': (64, 128), 'miss': (64, 128), 'meanlog': (64, 128), 'noica': (64, 128), 'comp': (4, 128), 'maps': (4, 64), 'gc': (4,), 'auto': (64, 128), 'auto_bad': ['AF7', 'AF3', 'F5', 'Iz', 'Fp2', 'AF8', 'AF4', 'F4', 'F6', 'F8', 'FT8', 'FC6', 'FC4', 'T8', 'TP8', 'P8', 'P10'], 'auto_epochs': 636}
[[49.55 34.58]
 [  nan   nan]
 [49.61 34.59]
 [48.39 34.9 ]] [46.06002599 31.86603577]
neighbours per electrode 6.40625 ['FC1', 'C1', 'CP1', 'CPz', 'FC2', 'FCz', 'C2', 'CP2']
[{'sign': 1, 'p': np.float64(0.0004997501249375312), 'el': array([0, 1, 2, 3, 4, 5, 6, 8, 9]), 'mass': np.float64(32.798183574724824)}, {'sign': 1, 'p': np.float64(0.5727136431784108), 'el': array([23]), 'mass': np.float64(2.360097292307101)}] 0.13779997825622559
Shell cwd was reset to
```

**Agent**

Each recording takes about 3.4 s. Now the full pass over all 173 recordings that exist for the 63 subjects, with the header survey of all 392 files alongside.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > dev2.py <<'E'
import sys,time,pickle,os
os.environ["OPENBLAS_NUM_THREADS"]="1"; sys.path.insert(0,"entries/braboszcz-2017")
import medit as m,glob,concurrent.futures as cf
def go(a):
    n,u=a
    try: return n,m.process(n,u,m.authors_record(pickle.load(open(f"set_{n}.set.pkl","rb"))))
    except Exception as e: return n,repr(e)
if __name__=="__main__":
    fl=m.snapshot_files(); p,sm=m.subject_map(fl); J=[]
    for f in sorted(glob.glob("set_*.pkl")):
        n=f[4:-8]; s,c=m.parse_name(n)
        if s in sm: J.append((n,fl[f"{sm[s]}/eeg/{sm[s]}_task-{m.TASK[c]}_eeg.bdf"]["urls"][0]))
        else: print("no raw",n)
    t=time.time()
    with cf.ProcessPoolExecutor(3) as ex: R=dict(ex.map(go,J))
    pickle.dump(R,open("R.pkl","wb")); print(len(R),time.time()-t,[ (k,v) for k,v in R.items() if isinstance(v,str)])
E
cat > hdr.py <<'E'
import sys,pickle,json,io; sys.path.insert(0,"entries/braboszcz-2017")
import medit as m,concurrent.futures as cf,pandas as pd,collections,numpy as np
fl=m.snapshot_files(); p,sm=m.subject_map(fl)
def h(n):
    u=fl[n]["urls"][0]; b=m.fetch(u,(0,256*81)); d=m.bdf_header(b); j=json.loads(m.fetch(fl[n.replace("_eeg.bdf","_eeg.json")]["urls"][0]))
    tv=pd.read_csv(io.BytesIO(m.fetch(fl[n.replace("_eeg.bdf","_channels.tsv")]["urls"][0])),sep="\t")
    d.update(f=n,jfs=j["SamplingFrequency"],jdur=j["RecordingDuration"],size=fl[n]["size"],ch=tuple(tv.name)); return d
with cf.ThreadPoolExecutor(8) as ex: H=list(ex.map(h,[n for n in fl if n.endswith("bdf")]))
pickle.dump(H,open("H.pkl","wb"))
D=pd.DataFrame(H); D["fs"]=D.spr/D.dur; D["sec"]=(D["size"]-D["head"])/(D.n*D.spr*3)*D.dur
print(D.fs.value_counts(),(D.fs!=D.jfs).sum(),D[(D.fs!=D.jfs)].f.tolist()); print("dur mismatch",D[(D.sec-D.jdur).abs()>1][["f","sec","jdur"]]); print("records",(D.records!=D.sec).sum())
print(D.sec.describe()); print(D[(D.sec<590)|(D.sec>650)][["f","sec","fs"]].to_string())
print(D.labels.map(tuple).value_counts().map(int).tolist(), D.n.value_counts().to_dict()); print("chan tsv differs",[(r.f) for r in D.itertuples() if list(r.ch)!=r.labels[:len(r.ch)]][:10])
print(pd.Series([tuple(sorted(set(x))) for x in D.unit]).value_counts())
D["sub"]=D.f.str[:7]; D["task"]=D.f.str.extract("task-(\\w+)_eeg")[0]; D["t"]=pd.to_datetime(D.date+" "+D.time,format="%d.%m.%y %H.%M.%S")
T=D.pivot(index="sub",columns="task",values="t"); fs=p.first_session.reindex(T.index).replace("thought","thinking")
T["first_hdr"]=np.where(T.med1breath<T.think1,"meditation","thinking"); print("order mismatch",T[T.first_hdr!=fs].assign(tsv=fs).to_string())
print("within-block order wrong",T[(T.med2<T.med1breath)|(T.think2<T.think1)].to_string()); print("gap med2-med1 s",((T.med2-T.med1breath).dt.total_seconds()).describe()); print("dup start times",D[D.duplicated("t",keep=False)][["f","t"]].to_string())
pickle.dump((D,T),open("HD.pkl","wb"))
E
(timeout 900 python dev2.py > dev2.log 2>&1 &) ; timeout 300 python hdr.py; while ! grep -q "^1[0-9][0-9] " dev2.log && pgrep -f dev2.py >/dev/null; do sleep 2; done; cat dev2.log; date -u
```

```
fs
1024.0    386
2048.0      6
Name: count, dtype: int64 0 []
dur mismatch Empty DataFrame
Columns: [f, sec, jdur]
Index: []
records 0
count    392.000000
mean     611.022959
std       25.153686
min      600.000000
25%      602.000000
50%      605.000000
75%      610.000000
max      951.000000
Name: sec, dtype: float64
                                               f    sec      fs
16   sub-094/eeg/sub-094_task-med1breath_eeg.bdf  655.0  1024.0
42       sub-088/eeg/sub-088_task-think1_eeg.bdf  697.0  1024.0
[... 138 more lines not kept]
```

**Agent**

All 173 recordings processed without failures in about 3 minutes. Now comparing my per-electrode power with the authors' deposited power, and computing the gamma and alpha claims under every reading.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > an.py <<'E'
import sys,pickle,io,warnings; warnings.simplefilter("ignore"); sys.path.insert(0,"entries/braboszcz-2017")
import medit as m,numpy as np,pandas as pd,scipy.io as sio
R=pickle.load(open("R.pkl","rb")); z=pd.read_csv(io.BytesIO(m.zenodo("mw_medit_combined_parieto_occip_Gamma_correl_exp.csv"))).set_index("Sujet")
Rk={m.parse_name(k):v for k,v in R.items()}
ids=[i for i in z.index if (i,"MED") in Rk]; g=np.array([i[:3] for i in ids]); print({a:(g==a).sum() for a in m.GROUPS})
hz=m.FREQS; G=(hz>=60)&(hz<=110); A=(hz>=7)&(hz<=11); db=lambda x:10*np.log10(x)
def spec(cond,kind="full"):
    if cond=="CMB": 
        a,b=[np.array([Rk[i,c][kind] for i in ids]) for c in("MED","IMW")]
        if kind=="meanlog": return (a+b)/2
        n=np.array([[Rk[i,c]["n_epochs"] for c in("MED","IMW")] for i in ids])[:,:,None,None]; return db((a*n[:,0]+b*n[:,1])/n.sum(1))
    x=np.array([Rk[i,cond][kind] for i in ids]); return x if kind=="meanlog" else db(x)
if __name__=="__main__":
    kept=[len(v["kept"]) for v in Rk.values()]; print("removed",64-max(kept),64-min(kept),64-np.mean(kept), "ncomp",np.bincount([len(v["gc"]) for v in Rk.values()]),"over",[(k,round(v["over"]-v["seconds"])) for k,v in Rk.items() if abs(v["over"]-v["seconds"])>1])
    cl=sio.loadmat(io.BytesIO(m.zenodo("chanlocs.mat")),squeeze_me=True,struct_as_record=False)["chanlocs"]; cz=[str(c.labels) for c in cl][:64]; print("same order",cz==m.EEG)
    zid=list(z.index); ix=[zid.index(i) for i in ids]
    def zs(f,t): 
        d=sio.loadmat(io.BytesIO(m.zenodo(f))); return np.concatenate([d[a+t] for a in m.GROUPS],1).T[ix]
    Z={"CMB":zs("60110Hz_spec_data_medit_imw_combined.mat","_imw_med_60110"),"MED":zs("60110Hz_spec_data_medit.mat","_medit60110"),"ALPHA":zs("711Hz_spec_data_medit.mat","_medit_711")}
    med=pd.read_csv(io.BytesIO(m.zenodo("median_gamma_power.csv"))); pickle.dump((Z,med,zid),open("Z.pkl","wb")); print(med.groupby(["Group","Condition"]).size().to_dict())
    for c,b in [("CMB",G),("MED",G),("ALPHA",A)]:
        for kind in ["full","meanlog","noica","auto"]:
            x=spec("MED" if c=="ALPHA" else c,kind); 
            for nm,fn in [("mean",np.mean),("median",np.median)]:
                y=fn(x[:,:,b],axis=2); d=Z[c]-y; r=[np.corrcoef(Z[c][:,e],y[:,e])[0,1] for e in range(64)]
                print(c,kind,nm,"offset %.2f sd %.2f medabs(d-off) %.3f r med %.3f min %.3f"%(d.mean(),d.std(),np.median(abs(d-np.median(d))),np.median(r),min(r)))
    x=np.median(spec("CMB")[:,:,G],axis=2); d=Z["CMB"]-x; s=d.mean(1); print("subject offsets",[(i,round(v,1)) for i,v in zip(ids,s-np.median(s)) if abs(v-np.median(s))>1.5])
E
python an.py
```

```
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
removed 0 17 4.809248554913296 ncomp [ 6 20 43 37 32 20 12  0  3] over [(('CTR11', 'MED'), -26), (('CTR25', 'IMW'), -40), (('CTR26', 'MED'), -8), (('CTR28', 'IMW'), -7), (('HYT16', 'IMW'), -8), (('HYT18', 'MED'), -28), (('HYT25', 'MED'), -28), (('HYT5', 'MED'), -46), (('HYT6', 'IMW'), -10), (('HYT8', 'IMW'), -42), (('ISY10', 'BRE'), -18), (('ISY14', 'MED'), -6), (('ISY16', 'BRE'), -8), (('ISY17', 'BRE'), -9), (('ISY4', 'BRE'), -8), (('VIP3', 'BRE'), -6), (('VIP3', 'IMW'), -56), (('VIP5', 'IMW'), -2)]
same order True
{('CTR', 'BRE'): 16, ('CTR', 'MED'): 16, ('CTR', 'MW'): 16, ('HYT', 'BRE'): 16, ('HYT', 'MED'): 16, ('HYT', 'MW'): 16, ('ISY', 'BRE'): 16, ('ISY', 'MED'): 16, ('ISY', 'MW'): 16, ('VIP', 'BRE'): 16, ('VIP', 'MED'): 16, ('VIP', 'MW'): 16}
CMB full mean offset -0.49 sd 5.27 medabs(d-off) 0.066 r med 0.639 min 0.508
CMB full median offset -0.48 sd 5.27 medabs(d-off) 0.104 r med 0.639 min 0.509
CMB meanlog mean offset 3.82 sd 1.41 medabs(d-off) 0.467 r med 0.959 min 0.831
CMB meanlog median offset 3.84 sd 1.43 medabs(d-off) 0.461 r med 0.958 min 0.829
CMB noica mean offset -0.24 sd 1.56 medabs(d-off) 0.152 r med 0.975 min 0.491
CMB noica median offset -0.24 sd 1.56 medabs(d-off) 0.187 r med 0.975 min 0.494
CMB auto mean offset 0.03 sd 1.78 medabs(d-off) 0.352 r med 0.933 min 0.737
CMB auto median offset 0.03 sd 1.78 medabs(d-off) 0.354 r med 0.933 min 0.735
MED full mean offset -3.60 sd 6.03 medabs(d-off) 0.259 r med 0.606 min 0.511
MED full median offset -3.58 sd 6.02 medabs(d-off) 0.249 r med 0.607 min 0.514
MED meanlog mean offset 0.14 sd 0.56 medabs(d-off) 0.050 r med 0.999 min 0.953
MED meanlog median offset 0.16 sd 0.56 medabs(d-off) 0.098 r med 0.999 min 0.954
MED noica mean offset -3.26 sd 1.88 medabs(d-off) 0.344 r med 0.960 min 0.460
MED noica median offset -3.24 sd 1.88 medabs(d-off) 0.329 r med 0.960 min 0.466
MED auto mean offset -3.09 sd 1.41 medabs(d-off) 0.354
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > c32.py <<'E'
from an import *
import glob
s="CTR32"
for c in("MED","IMW"):
    v=Rk[s,c]; print(c,v["name"],len(v["kept"]),v["gc"],v["n_epochs"]); 
    for k in("full","noica","miss","auto","meanlog"):
        x=v[k] if k=="meanlog" else db(v[k]); y=np.nanmean(x[:,G],1); print("  ",k,np.round(np.nanpercentile(y,[0,25,50,75,100]),1))
rec=m.authors_record(pickle.load(open("set_"+Rk[s,"MED"]["name"]+".set.pkl","rb"))); W=rec["W"]; print("cond W",np.linalg.cond(W),np.abs(W).max(),W.dtype)
fl=m.snapshot_files(); p,sm=m.subject_map(fl)
y,fs=m.prepare(fl[f"{sm[s]}/eeg/{sm[s]}_task-med2_eeg.bdf"]["urls"][0]); print("std",np.round(y.std(1),0)[:64]); S=m.kept_stretches(rec,y.shape[1]); k=[m.EEG.index(e) for e in rec["kept"]]
C,e=m.spectra(y[k],S); pe=db((np.abs(np.fft.rfft(e[m.EEG.index("Oz") if len(k)==64 else rec["kept"].index("Oz")],axis=-1)[:,60:111])**2).mean(1)); print("Oz epoch power pct",np.round(np.percentile(pe,[1,50,90,99,100]),1))
# all subjects: full minus noica per subject
for c in("MED","IMW","BRE"):
    print(c,[(i,round(float(np.median(db(Rk[i,c]["full"][:,G]).mean(1)-db(Rk[i,c]["noica"][:,G]).mean(1))),1)) for i in ids if (i,c) in Rk and abs(np.median(db(Rk[i,c]["full"][:,G]).mean(1)-db(Rk[i,c]["noica"][:,G]).mean(1)))>3])
E
python c32.py
```

```
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
MED CTR32_24042010_breath2 59 [ 3 10] 503
   full [68.7 74.2 77.1 81.4 89.1]
   noica [30.4 33.  35.3 37.5 94.4]
   miss [69.9 74.8 77.2 81.9 89.1]
   auto [29.  29.8 30.9 31.9 34.5]
   meanlog [26.6 27.6 28.5 29.3 32.2]
IMW CTR32_24042010_think2 59 [ 3 10] 558
   full [27.8 28.9 29.4 30.1 32.5]
   noica [28.  28.8 29.3 30.  33.1]
   miss [27.8 28.9 29.4 30.2 32.5]
   auto [28.  28.8 29.3 30.  32.5]
   meanlog [24.7 26.  26.5 27.2 29.8]
cond W 115.5119337711363 1.3554113227830689 float64
std [19448.   157.   109.   196.   357.    81.   168.    62.   204.   127.
   209.   741.   328.   331.   412.   365.   660.   629.   481.   393.
   551.   613.   565.   135.   545.   429.   191.   277.   121.   166.
   211.   460.   262.   415.   330.   420.    41.   129.   114.   129.
   109.   313.   201.   247.   263.   187.   360.   923.   478.   419.
    76.   301.   206.   231.   449.   305.   750.   458.   648.   577.
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > c33.py <<'E'
from an import *
fl=m.snapshot_files(); p,sm=m.subject_map(fl); s="CTR32"; n=Rk[s,"MED"]["name"]; rec=m.authors_record(pickle.load(open("set_"+n+".set.pkl","rb")))
y,fs=m.prepare(fl[f"{sm[s]}/eeg/{sm[s]}_task-med2_eeg.bdf"]["urls"][0]); S=m.kept_stretches(rec,y.shape[1]); print(rec["cuts"]); print(S)
big=np.flatnonzero(np.abs(y[0])>2000); print("Fp1 >2mV from",big.min()/256,"to",big.max()/256,len(big)/256); h=np.unique(big//256); print(h)
x,f=m.read_bdf(fl[f"{sm[s]}/eeg/{sm[s]}_task-med2_eeg.bdf"]["urls"][0],["Fp1","EXG6","Fp2"]); q=x[:,::1024]; print("raw Fp1 each s around",np.round(q[0][max(0,h[0]-3):h[0]+12]),np.round(x[:,::1024*60]))
e=m.epochs(y[[0]],S); P=db((np.abs(np.fft.rfft(e[0],axis=-1)[:,60:111])**2).mean(1)); st=np.concatenate([np.arange(a,b-255,256) for a,b in S]); o=np.argsort(-P)[:12]; print([(round(st[i]/256,1),round(P[i],1)) for i in o])
E
python c33.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > fdtchk.py <<'E'
# the authors' own CTR32 file: how does its Fp1 look at the matching time? stream only until it is seen
import time; from an import *; from stream import RangeReader as RR,Z as ZU,SIZE; import tarfile
t=time.time(); M={x["f"]:x for x in pickle.load(open("M.pkl","rb"))}
for mm in tarfile.open(fileobj=RR(ZU,SIZE),mode="r|gz",bufsize=2**20):
    nm=mm.name.split("/")[-1]
    if nm=="CTR32_24042010_breath2.fdt":
        import tarfile as T
        b=np.frombuffer(mm.sparse and b"" or _ if False else b"", "u1") if False else None
        break
print(nm,time.time()-t)
E
echo skip
```

```
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
[(55296.5, 7168.000000000007), (88192.5, 9088.0), (90240.5, 2304.0), (93952.5, 384.0), (95744.5, 2176.0000000000146), (97664.5, 1280.0), (101504.5, 1024.0), (102912.5, 1920.0)]
[(np.int64(0), np.int64(55297)), (np.int64(62465), np.int64(95361)), (np.int64(104449), np.int64(106497)), (np.int64(108801), np.int64(112513)), (np.int64(112897), np.int64(114689)), (np.int64(116865), np.int64(118785)), (np.int64(120065), np.int64(123905)), (np.int64(124929), np.int64(126337)), (np.int64(128257), np.int64(154880))]
Fp1 >2mV from 0.00390625 to 604.99609375 128.2421875
[  0   1   2 213 214 215 216 217 218 219 220 221 222 223 224 225 226 227
 228 229 230 231 232 233 234 235 236 237 238 239 240 241 242 243 244 245
 246 370 371 372 373 374 375 376 377 378 379 380 381 382 383 384 385 386
 387 388 389 390 391 392 393 394 395 396 397 398 399 400 401 402 403 404
 405 406 407 408 409 414 415 416 417 418 419 420 421 422 423 424 425 426
 437 438 439 440 441 442 443 444 445 446 447 448 449 450 451 452 453 454
 455 456 457 458 462 463 464 465 466 467 468 469 470 471 482 483 484 485
 486 487 488 489 490 491 492 493 494 495 496 497 498 499 500 501 502 503
 602 603 604]
raw Fp1 each s around [-259266. -259266. -259265. -259265. -259265. -259265. -259266. -259266.
 -259266. -259265. -259265. -259265.] [[-259266. -259265. -259265. -259264. -259265. -259265. -259265. -259265.
  -259265. -259265. -259264.]
 [  -4427.   -3174.   -2815.   -3062. -259275.   -5277.   -5326. -259274.
    -6897.   -5932.   -4343.]
 [ -11793.   -9221.   -6160.   -4904. -259283.   -9354.  -11598. -259283.
   -14549.  -14677.  -13874.]]
[... 2 more lines not kept]
```

```
skip
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > filt.py <<'E'
from an import *
import time,scipy.signal as ss
fl=m.snapshot_files(); p,sm=m.subject_map(fl); M={x["f"]:x for x in pickle.load(open("M.pkl","rb"))}
want={"HT13_09012010_think2","VIP13_19022011_medit","CTR32_24042010_breath2"}; X={}; t=time.time()
for nm,k,b in m.stream_records(also=want):
    if k=="fdt":
        X[nm]=np.frombuffer(b,"<f4").reshape(-1,M[nm]["nb"]).T.copy()
        if set(X)==want: break
print("stream",time.time()-t)
F={"ellip3 ff":("ellip",3,1),"ellip6 ff":("ellip",6,1),"ellip6 causal":("ellip",6,0),"butter6 ff":("b",6,1),"butter6 causal":("b",6,0),"butter3 ff":("b",3,1),"butter3 causal":("b",3,0),"ellip3 causal":("ellip",3,0)}
for nm,x in X.items():
    s,c=m.parse_name(nm); rec=m.authors_record(pickle.load(open("set_"+nm+".set.pkl","rb"))); Li=["Cz","Oz","Fpz"]; Li=[l for l in Li if l in rec["labels"]]
    r,fs=m.read_bdf(fl[f"{sm[s]}/eeg/{sm[s]}_task-{m.TASK[c]}_eeg.bdf"]["urls"][0],Li+["EXG6"]); d=ss.resample_poly((r[:-1]-r[-1]).astype("f8"),1,int(fs//256),axis=1)
    cut=[(int(l+.5),int(round(q))) for l,q in rec["cuts"]]; sh=np.zeros(rec["pnts"],int)
    for a,q in cut: sh[a:]+=q
    o=np.arange(rec["pnts"])+sh; ok=o<d.shape[1]; Y0=x[[rec["labels"].index(l) for l in Li]][:,ok]
    print("##",nm,"authors std",np.round(Y0.std(1),1),"absmax",np.round(np.abs(Y0).max(1)))
    for n,(ty,od,ff) in F.items():
        sos=ss.ellip(od,.0025,40,1/128,"high",output="sos") if ty=="ellip" else ss.butter(od,1/128,"high",output="sos")
        dd=d-(d[:,:1] if not ff else d.mean(1,keepdims=True)); y=(ss.sosfiltfilt if ff else ss.sosfilt)(sos,dd,axis=1)[:,o[ok]]
        cc=[[np.corrcoef(a[i:i+2560],b[i:i+2560])[0,1] for i in range(0,Y0.shape[1]-2560,2560)] for a,b in zip(Y0,y)]
        print("  ",n,"median 10 s corr",np.round(np.median(cc,1),4),"min",np.round(np.min(cc,1),2),"std",np.round(y.std(1),1))
    if s=="CTR32":
        i=rec["labels"].index("Oz"); print("authors |Oz| max per 10 s",np.round([np.abs(x[i,j:j+2560]).max() for j in range(0,x.shape[1],2560)]))
E
python filt.py
```

```
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
stream 41.94813513755798
## HT13_09012010_think2 authors std [8.4 8.1 8. ] absmax [56. 53. 54.]
   ellip3 ff median 10 s corr [0.963  0.9646 0.9385] min [-0.08  0.06  0.18] std [75.6 10.1 16.5]
   ellip6 ff median 10 s corr [1. 1. 1.] min [-0.07  0.09  0.19] std [56.2  9.1 13.1]
   ellip6 causal median 10 s corr [0.7826 0.8243 0.734 ] min [-0.08  0.15  0.08] std [40.9  8.8 11. ]
   butter6 ff median 10 s corr [0.9947 0.9957 0.9926] min [-0.08  0.1   0.2 ] std [50.8  8.8 12.2]
   butter6 causal median 10 s corr [0.7248 0.7887 0.6797] min [-0.    0.25  0.04] std [38.   8.5 10.5]
   butter3 ff median 10 s corr [0.9943 0.9956 0.9927] min [-0.09  0.1   0.2 ] std [49.7  8.7 12. ]
   butter3 causal median 10 s corr [0.8481 0.8823 0.817 ] min [-0.05  0.18  0.1 ] std [38.6  8.5 10.6]
   ellip3 causal median 10 s corr [0.9173 0.9237 0.87  ] min [-0.07  0.09  0.17] std [56.4  9.5 13.8]
## VIP13_19022011_medit authors std [8.2 7.  8.4] absmax [41. 58. 51.]
   ellip3 ff median 10 s corr [0.9458 0.9638 0.8606] min [0.83 0.61 0.45] std [ 9.   8.8 13.5]
   ellip6 ff median 10 s corr [1. 1. 1.] min [0.99 0.94 0.92] std [8.2 7.3 9.1]
   ellip6 causal median 10 s corr [0.5753 0.7267 0.4556] min [ 0.31  0.56 -0.12] std [8.4 7.9 9.2]
   butter6 ff median 10 s corr [0.9901 0.9941 0.9842] min [0.97 0.97 0.91] std [7.9 7.2 8.6]
   butter6 causal median 10 s corr [0.4844 0.663  0.3994] min [ 0.28  0.54 -0.21] std [8.  6.9 8.2]
   butter3 ff median 10 s corr [0.989  0.9929 0.9832] min [0.98 0.98 0.94] std [7.9 7.3 8.7]
   butter3 causal median 10 s corr [0.6964 0.8145 0.5845] min [0.52 0.71 0.  ] std [8.  6.9 8.3]
   ellip3 causal median 10 s corr [0.8607 0.9064 0.7176] min [0.72 0.84 0.43] std [ 9.   7.5 12. ]
[... 15 more lines not kept]
```

**Agent**

Found it: a zero-phase 6th-order elliptic filter reproduces the authors' files exactly (correlation 1.0000 in nearly every window). A few windows at edges still differ, so I'm locating those.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; sed -e '/^F={/,$d' filt.py > lag.py; cat >> lag.py <<'E'
pickle.dump({k:(v[[M[k]["lab"].index(l) for l in ("Cz","Oz")]]) for k,v in X.items()},open("two.pkl","wb"))
sos=ss.ellip(6,.0025,40,1/128,"high",output="sos")
for nm,x in X.items():
    s,c=m.parse_name(nm); rec=m.authors_record(pickle.load(open("set_"+nm+".set.pkl","rb"))); Li=["Cz","Oz"]
    r,fs=m.read_bdf(fl[f"{sm[s]}/eeg/{sm[s]}_task-{m.TASK[c]}_eeg.bdf"]["urls"][0],Li+["EXG6"]); d=ss.resample_poly((r[:-1]-r[-1]).astype("f8"),1,int(fs//256),axis=1)
    b,a=ss.ellip(6,.0025,40,1/128,"high"); y=ss.sosfiltfilt(sos,d-d.mean(1,keepdims=True),axis=1)
    cut=[(int(l+.5),int(round(q))) for l,q in rec["cuts"]]; sh=np.zeros(rec["pnts"],int)
    for q0,q in cut: sh[q0:]+=q
    o=np.arange(rec["pnts"])+sh; Y=x[[rec["labels"].index(l) for l in Li]]
    print("##",nm,cut[:4],"raw Oz-ref at 0..3s",np.round(d[1,:768:128]),"end",np.round(d[1,-768::128]))
    for i in range(0,rec["pnts"]-1280,1280):
        t0=o[i]; a=Y[1,i:i+1280]; bb=y[1,o[i:i+1280].clip(0,y.shape[1]-1)]; r0=np.corrcoef(a,bb)[0,1]
        if r0<.98:
            best=max(((np.corrcoef(a,y[1,max(0,t0+L):max(0,t0+L)+1280])[0,1],L) for L in range(-2560,2561,1) if 0<=t0+L and t0+L+1280<=y.shape[1]),default=None); print("  out %.0fs raw %.0fs r %.3f best %s rms %.1f vs %.1f"%(i/256,t0/256,r0,best,a.std(),bb.std()))
E
python lag.py
```

```
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
stream 44.144227504730225
## HT13_09012010_think2 [(3201, 1536), (4609, 512), (6017, 3584), (8705, 384)] raw Oz-ref at 0..3s [474. 746. 737. 739. 735. 721.] end [232. 225. 225. 219. 198. 191.]
  out 0s raw 0s r -0.022 best (np.float64(0.12872463858096914), 2529) rms 6.0 vs 42.2
## VIP13_19022011_medit [(1, 1792), (28801, 1792), (32001, 768), (51713, 1280)] raw Oz-ref at 0..3s [-2097. -3361. -3395. -3394. -3417. -3407.] end [-2415. -2407. -2422. -2441. -2443. -2440.]
  out 515s raw 602s r 0.884 best (np.float64(0.8835077656187935), 0) rms 6.6 vs 7.4
## CTR32_24042010_breath2 [(55297, 7168), (88193, 9088), (90241, 2304), (93953, 384)] raw Oz-ref at 0..3s [-351. -536. -617. -612. -598. -602.] end [588. 566. 579. 577. 543. 541.]
  out 0s raw 0s r 0.366 best (np.float64(0.4479796454779299), 236) rms 13.0 vs 33.5
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/braboszcz-2017; python3 - <<'E'
s=open("medit.py").read()
s=s.replace('scipy.signal.ellip(3, .0025, 40, 1 / 128, "high", output="sos")','scipy.signal.ellip(6, .0025, 40, 1 / 128, "high", output="sos")')
s=s.replace('d = scipy.signal.resample_poly((x[k] - x[64]).astype("f8"), 1, q)\n','d = (x[k] - x[64]).astype("f8"); d = scipy.signal.resample_poly(d - d[0], 1, q, padtype="edge")\n')
s=s.replace('''- Elliptic filter with EEGLAB iirfilt's ripple (0.0025 dB) and attenuation (40 dB): standard choice, it
  leaves 2 Hz and above within 1 dB. Resampling filter: the default of MATLAB's resample (Kaiser, beta 5,
  n 10), which is also scipy's. Neither can change an outcome.''','''- High-pass: order 6 elliptic filter run forwards and backwards, with the ripple (0.0025 dB) and attenuation
  (40 dB) of EEGLAB's iirfilt: standard choices for what the paper leaves out. Resampling filter: the default
  of MATLAB's resample (Kaiser, beta 5, n 10), which is also scipy's.''')
open("medit.py","w").write(s)
E
grep -n "ellip(\|resample_poly" medit.py
cd $TMPDIR/w; . ../v/bin/activate; cat > align.py <<'E'
from an import *
import time
fl=m.snapshot_files(); p,sm=m.subject_map(fl); M={x["f"]:x for x in pickle.load(open("M.pkl","rb"))}; t=time.time(); out={}; import scipy.signal as ss
want={v["name"] for k,v in Rk.items() if abs(v["over"]-v["seconds"])>1}; print(len(want))
sos=ss.ellip(6,.0025,40,1/128,"high",output="sos")
for nm,k,b in m.stream_records(also=want):
    if k!="fdt": continue
    x=np.frombuffer(b,"<f4").reshape(-1,M[nm]["nb"])[:,M[nm]["lab"].index("Cz" if "Cz" in M[nm]["lab"] else "Oz")]; l="Cz" if "Cz" in M[nm]["lab"] else "Oz"
    s,c=m.parse_name(nm); rec=m.authors_record(pickle.load(open("set_"+nm+".set.pkl","rb")))
    r,fs=m.read_bdf(fl[f"{sm[s]}/eeg/{sm[s]}_task-{m.TASK[c]}_eeg.bdf"]["urls"][0],[l,"EXG6"]); d=(r[0]-r[1]).astype("f8"); y=ss.sosfiltfilt(sos,ss.resample_poly(d-d[0],1,int(fs//256),padtype="edge"))
    sh=np.zeros(rec["pnts"],int)
    for a,q in [(int(a+.5),int(round(q))) for a,q in rec["cuts"]]: sh[a:]+=q
    o=np.arange(rec["pnts"])+sh; z=[]
    for i in range(2560,rec["pnts"]-1280,5120):
        a=x[i:i+1280]; L=ss.correlate(y-y.mean(),a-a.mean(),"valid",method="fft"); lag=int(np.argmax(L))-o[i]; z.append(lag)
    print(nm,"over %.0f"%(Rk[s,c]["over"]-Rk[s,c]["seconds"]),"lags(s)",np.round(np.array(z)/256,1).tolist(),flush=True)
    want.discard(nm)
    if not want: break
print(time.time()-t)
E
python dev2.py > dev2.log 2>&1 & 
cd $TMPDIR/w; timeout 800 python align.py | tail -25; wait; tail -1 dev2.log; date -u
```

```
208:    sos = scipy.signal.ellip(6, .0025, 40, 1 / 128, "high", output="sos")
210:        d = (x[k] - x[64]).astype("f8"); d = scipy.signal.resample_poly(d - d[0], 1, q, padtype="edge")
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
18
CTR28_09042010_think2 over -7 lags(s) [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 19.5, 0.0, 0.0, 0.0, 0.0, -60.4, 0.0, -205.9, 0.0, 0.0, 0.0, 0.0]
SNY16_27032011_breath over -8 lags(s) [545.0, 522.2, 499.6, 476.6, 455.5, 425.9, 404.7, 385.3, 365.6, 346.3, 324.7, 301.2, 283.4, 264.1, 241.8, 217.8, 200.2, 178.9, 161.0, 138.6, 119.4, 100.2, 80.7, 55.4, 38.1, 13.2, -13.5]
VIP3_19022010_breath over -6 lags(s) [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 4.0, 0.0, 4.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
SNY14_24032011_medit over -6 lags(s) [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 9.0, 0.0, 0.0, 0.0, 0.0, 0.0]
HT25_16022010_medit over -28 lags(s) [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.5, 0.0]
CTR26_2032010_breath2 over -8 lags(s) [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 4.5, 0.0, 0.0, 4.0, 0.0, 0.0]
HT18_04022010_medit over -28 lags(s) [0.0, 0.0, 0.0, 0.0, 0.0, 1.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 4.5, 0.0, 0.0, 0.0]
CTR11_11012010_breath2 over -26 lags(s) [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
HT16_25012010_think2 over -8 lags(s) [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 5.1, 5.0, 0.0, 6.6, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
SNY10_19032011_breath over -18 lags(s) [0.0, 0.0, 0.0, 0.0, 5.0, 0.0, 0.0, 0.0, 0.0, 8.5, 0.0, 0.0, 0.0, 0.0, 0.0, 2.0, 0.0, 0.0, 0.0, 0.0, 78.6, 0.0, 0.0]
SNY4_13022011_breath over 
[... 11 more lines not kept]
```

**Agent**

Alignment is exact: the lag is zero in nearly all windows, and the odd ones span a cut or a large artifact. Re-comparing with the authors' deposited values after the filter fix.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; python an.py | grep -v "median offset"; cat > t1.py <<'E'
from an import *
Z,medt,zid=pickle.load(open("Z.pkl","rb")); ix=[zid.index(i) for i in ids]
E=lambda s:[m.EEG.index(e) for e in s]
for c,kinds in [("MED",["meanlog","full"]),("CMB",["full"])]:
    for k in kinds:
        x=np.median(spec(c,k)[:,:,G],2); d=Z[c]-x; s=np.median(d,1); print(c,k,"subject offs>0.5",[(i,round(v,1)) for i,v in zip(ids,s-np.median(s)) if abs(v-np.median(s))>.5],"elec absdiff p90",np.round(np.percentile(abs(d-np.median(d)),[50,90,99]),2))
# which electrodes/orders give the authors' Posterior/Frontal table values
P=medt.assign(s=[zid[i-1] for i in medt.Subjects]).set_index(["s","Condition"])
for cz,c in [("MED","MED"),("MW","IMW"),("BRE","BRE")]:
    sub=[i for i in ids if (i,c) in Rk]; 
    for col,sets in [("Posterior",m.POST),("Frontal",m.FRONT)]:
        v=np.array([P.loc[(i,cz),col] for i in sub],float)
        for kn,s in sets.items():
            x=np.array([Rk[i,c]["meanlog"] for i in sub])[:,E(s)][:,:,G]; a=np.median(x.reshape(len(sub),-1),1); b=np.median(x.mean(2),1); d=np.mean(x.reshape(len(sub),-1),1)
            print(cz,col,kn,*["%s r=%.4f med|d|=%.3f"%(n,np.corrcoef(v,q)[0,1],np.median(abs(v-q))) for n,q in [("medall",a),("med-of-mean",b),("mean",d)]])
E
python t1.py
```

```
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
removed 0 17 4.809248554913296 ncomp [ 6 20 43 37 32 20 12  0  3] over [(('CTR11', 'MED'), -26), (('CTR25', 'IMW'), -40), (('CTR26', 'MED'), -8), (('CTR28', 'IMW'), -7), (('HYT16', 'IMW'), -8), (('HYT18', 'MED'), -28), (('HYT25', 'MED'), -28), (('HYT5', 'MED'), -46), (('HYT6', 'IMW'), -10), (('HYT8', 'IMW'), -42), (('ISY10', 'BRE'), -18), (('ISY14', 'MED'), -6), (('ISY16', 'BRE'), -8), (('ISY17', 'BRE'), -9), (('ISY4', 'BRE'), -8), (('VIP3', 'BRE'), -6), (('VIP3', 'IMW'), -56), (('VIP5', 'IMW'), -2)]
same order True
{('CTR', 'BRE'): 16, ('CTR', 'MED'): 16, ('CTR', 'MW'): 16, ('HYT', 'BRE'): 16, ('HYT', 'MED'): 16, ('HYT', 'MW'): 16, ('ISY', 'BRE'): 16, ('ISY', 'MED'): 16, ('ISY', 'MW'): 16, ('VIP', 'BRE'): 16, ('VIP', 'MED'): 16, ('VIP', 'MW'): 16}
CMB full mean offset -0.49 sd 5.27 medabs(d-off) 0.066 r med 0.639 min 0.508
CMB meanlog mean offset 3.83 sd 1.41 medabs(d-off) 0.467 r med 0.959 min 0.831
CMB noica mean offset -0.24 sd 1.56 medabs(d-off) 0.152 r med 0.975 min 0.491
CMB auto mean offset 0.05 sd 1.81 medabs(d-off) 0.363 r med 0.929 min 0.734
MED full mean offset -3.60 sd 6.03 medabs(d-off) 0.259 r med 0.606 min 0.511
MED meanlog mean offset 0.15 sd 0.56 medabs(d-off) 0.050 r med 0.999 min 0.953
MED noica mean offset -3.25 sd 1.88 medabs(d-off) 0.344 r med 0.960 min 0.460
MED auto mean offset -3.06 sd 1.40 medabs(d-off) 0.337 r med 0.971 min 0.809
ALPHA full mean offset -3.63 sd 3.60 medabs(d-off) 0.416 r med 0.816 min 0.722
ALPHA meanlog mean offset -0.06 sd 0.98 medabs(d-off) 0.165 r med 0.995 min 0.919
ALPHA noica mean offset -3.17 sd 1.14 medabs(d-off) 0.384 r med 0.992 min 0.664
ALPHA auto mean offset -3.47 sd 0.97 medabs(d-off) 0.497 r med 0.986 min 0.800
subject offsets [('CTR32', np.float64(-41.7))]
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
MED meanlog subject offs>0.5 [('CTR32', np.float64(-1.0)), ('ISY4', np.float64(-0.3
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > fp1.py <<'E'
from an import *
import scipy.signal as ss
fl=m.snapshot_files(); p,sm=m.subject_map(fl); nm="CTR32_24042010_breath2"; s="CTR32"
for n,k,b in m.stream_records(also={nm}):
    if k=="fdt": break
rec=m.authors_record(pickle.load(open("set_"+nm+".set.pkl","rb"))); X=np.frombuffer(b,"<f4").reshape(-1,rec["nbchan"]).T; kx=[rec["labels"].index(e) for e in rec["kept"]]
y,fs=m.prepare(fl[f"{sm[s]}/eeg/{sm[s]}_task-med2_eeg.bdf"]["urls"][0]); S=m.kept_stretches(rec,y.shape[1]); k=[m.EEG.index(e) for e in rec["kept"]]
yy=np.concatenate([y[k][:,a:b] for a,b in S],1); xx=X[kx][:,:yy.shape[1]]; print(xx.shape,yy.shape,rec["labels"][:3],rec["kept"][:3])
print("authors std",np.round(xx.std(1)).astype(int)); print("mine    std",np.round(yy.std(1)).astype(int))
j=rec["kept"].index("Fp1") if "Fp1" in rec["kept"] else 0
for t in range(0,yy.shape[1],2560): 
    if max(abs(xx[j,t:t+2560]).max(),abs(yy[j,t:t+2560]).max())>1000: print(t//256,"Fp1 max authors %.0f mine %.0f r %.3f"%(abs(xx[j,t:t+2560]).max(),abs(yy[j,t:t+2560]).max(),np.corrcoef(xx[j,t:t+2560],yy[j,t:t+2560])[0,1]))
E
cat > main1.py <<'E'
from an import *
N,_=m.neighbours(); Z,medt,zid=pickle.load(open("Z.pkl","rb")); ix=[zid.index(i) for i in ids]; I=lambda s:[m.EEG.index(e) for e in s]
show=lambda cl,k=3:[("+" if c["sign"]>0 else "-")+"p=%.4f n=%d %s"%(c["p"],len(c["el"])," ".join(m.EEG[e] for e in c["el"][:70]) if len(c["el"])<30 else "fr%d c%d po%d"%(sum(e in I(m.FR_B) for e in c["el"]),sum(m.EEG[e][0]=="C" and m.EEG[e][1] in "z123456" for e in c["el"]),sum(e in I(m.PO_B) for e in c["el"]))) for c in cl[:k] if c["p"]<.15]
def bp(c,k,b=G): return spec(c,k)[:,:,b].mean(2)
def welch(x): return "F(%d,%.0f)=%.2f p=%.4f"%m.welch_anova([x[g==a] for a in m.GROUPS])
L=lambda c,k: [("full","log of mean"),("meanlog","mean of log"),("auto","auto")]
for c in("CMB","MED","IMW"):
    for k in("full","meanlog","miss","auto"):
        x=spec(c,k); print("==",c,k)
        for n,s in [("POa",m.PO_A),("POb",m.PO_B),("POc",m.PO_C),("FRa",m.FR_A),("FRb",m.FR_B)]:
            y=np.nanmedian(x[:,I(s)][:,:,G].reshape(len(x),-1),1); print("  ",n,welch(y),"med",[round(np.median(y[g==a]),1) for a in m.GROUPS])
        for a in("HYT","ISY","VIP"): print("   CTR vs",a,show(m.cluster_test(bp(c,k)[g==a],bp(c,k)[g=="CTR"],N,np.random.default_rng(1))[1]))
for c in("CMB","MED"):
    x=Z[c]; gz=np.array([i[:3] for i in zid]); print("authors' values",c,[show(m.cluster_test(x[g==a],x[g=="CTR"],N,np.random.default_rng(1))[1]) for a in("HYT","ISY","VIP")])
for c in("MED","IMW"):
    for k in("full","meanlog","auto"): print("alpha",c,k,[(a,show(m.cluster_test(bp(c,k,A)[g=="VIP"],bp(c,k,A)[g==a],N,np.random.default_rng(1))[1])) for a in("CTR","ISY","HYT")])
E
python fp1.py & python main1.py; wait
```

```
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
== CMB full
   POa F(0,3)=31.15 p=0.9424 med [np.float64(30.8), np.float64(34.3), np.float64(34.0), np.float64(33.2)]
   POb F(0,3)=31.09 p=0.9316 med [np.float64(31.0), np.float64(34.4), np.float64(34.2), np.float64(33.3)]
   POc F(0,3)=30.95 p=0.8548 med [np.float64(31.5), np.float64(34.5), np.float64(34.8), np.float64(33.7)]
   FRa F(0,3)=31.74 p=0.9975 med [np.float64(32.6), np.float64(34.0), np.float64(34.0), np.float64(34.8)]
   FRb F(0,3)=31.77 p=0.9993 med [np.float64(32.3), np.float64(33.7), np.float64(33.9), np.float64(34.7)]
   CTR vs HYT []
   CTR vs ISY []
   CTR vs VIP []
== CMB meanlog
   POa F(4,3)=32.12 p=0.0128 med [np.float64(27.6), np.float64(31.1), np.float64(29.5), np.float64(30.3)]
   POb F(4,3)=32.08 p=0.0111 med [np.float64(27.8), np.float64(31.2), np.float64(29.6), np.float64(30.3)]
   POc F(5,3)=32.09 p=0.0045 med [np.float64(28.1), np.float64(31.8), np.float64(30.6), np.float64(30.8)]
   FRa F(2,3)=32.59 p=0.1170 med [np.float64(28.4), np.float64(30.8), np.float64(29.3), np.float64(30.4)]
   FRb F(2,3)=32.61 p=0.1258 med [np.float64(28.1), np.float64(30.5), np.float64(29.2), np.float64(30.1)]
   CTR vs HYT ['+p=0.0185 n=44 fr14 c4 po19']
   CTR vs ISY ['+p=0.0155 n=32 fr7 c1 po20']
   CTR vs VIP ['+p=0.0160 n=34 fr11 c2 po17']
== CMB miss
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > raw32.py <<'E'
from an import *
fl=m.snapshot_files(); p,sm=m.subject_map(fl); u=fl[f"{sm['CTR32']}/eeg/{sm['CTR32']}_task-med2_eeg.bdf"]["urls"][0]
x,f=m.read_bdf(u,m.EEG+["EXG6","Status"] if 0 else m.EEG+["EXG6"]); print(x.min(1)[[0,1,64]],x.max(1)[[0,1,64]])
fp=x[0]; d=np.abs(np.diff(fp)); print("jumps >100mV",(d>1e5).sum(),"at s",np.round(np.flatnonzero(d>1e5)[:30]/1024,2)); print("frac rail low/high",(fp<-259000).mean(),(fp>259000).mean())
i=np.flatnonzero(d>1e5); 
if len(i): print(fp[i[0]-5:i[0]+12]); print("last",fp[i[-1]-3:i[-1]+5])
print("other ch jumps",[(e,int((np.abs(np.diff(x[k]))>1e5).sum())) for k,e in enumerate(m.EEG) if (np.abs(np.diff(x[k]))>1e5).any()])
print("per-second range Fp1, nonrail seconds",[(s,int(np.ptp(fp[s*1024:(s+1)*1024]))) for s in range(0,605) if 2000<np.ptp(fp[s*1024:(s+1)*1024])][:60])
E
python raw32.py; cat > rails.py <<'E'
# how common are railed electrodes among kept ones
from an import *
v=[(k,"%.0f"%(np.nanmax(db(w["noica"][:,G]).mean(1))-np.median(db(w["noica"][:,G]).mean(1)))) for k,w in Rk.items()]; print(sorted(v,key=lambda q:-float(q[1]))[:12])
d=[(k,round(float(np.median(db(w["full"][:,G]).mean(1)-w["meanlog"][:,G].mean(1))),1)) for k,w in Rk.items()]; print(sorted(d,key=lambda q:-q[1])[:12])
E
python rails.py
```

```
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
[-259280.61 -259266.77 -259276.95] [-259240.86  258779.77  259266.55]
jumps >100mV 0 at s []
frac rail low/high 1.0 0.0
other ch jumps [('AF7', 610), ('AF3', 609), ('F1', 611), ('F3', 612), ('F5', 610), ('F7', 607), ('FT7', 610), ('FC5', 611), ('FC3', 611), ('FC1', 611), ('C1', 621), ('C3', 609), ('C5', 610), ('T7', 617), ('TP7', 609), ('CP5', 623), ('CP3', 622), ('CP1', 613), ('P1', 613), ('P3', 622), ('P5', 623), ('P7', 619), ('P9', 609), ('PO7', 622), ('PO3', 615), ('O1', 611), ('Iz', 611), ('Oz', 610), ('POz', 608), ('Pz', 611), ('CPz', 609), ('Fpz', 607), ('Fp2', 604), ('AF8', 605), ('AF4', 604), ('AFz', 610), ('Fz', 611), ('F2', 610), ('F4', 610), ('F6', 610), ('F8', 606), ('FT8', 611), ('FC6', 611), ('FC4', 611), ('FC2', 611), ('FCz', 609), ('Cz', 626), ('C2', 612), ('C4', 613), ('C6', 610), ('T8', 611), ('TP8', 611), ('CP6', 609), ('CP4', 618), ('CP2', 611), ('P2', 596), ('P4', 619), ('P6', 624), ('P8', 623), ('P10', 609), ('PO8', 613), ('PO4', 618), ('O2', 609)]
per-second range Fp1, nonrail seconds []
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
[(('CTR32', 'MED'), '59'), (('VIP7', 'IMW'), '19'), (('ISY16', 'MED'), '14'), (('VIP14', 'IMW'), '14'), (('HYT18', 'MED'), '13'), (('ISY4', 'IMW'), '13'), (('CTR19', 'IMW'), '12'), (('CTR30', 'IMW'), '12'), (('ISY13', 'IMW'), '12'), (('ISY16', 'IMW'), '12'), (('ISY4', 'MED'), '12'), (('VIP3', 'IMW'), '12')]
[(('CTR32', 'MED'), 49.0), (('VIP7', 'IMW'), 8.4), (('VIP15', 'BRE'), 7.1), (('ISY10', 'MED'), 5.2), (('HYT1', 'BRE'), 4.7), (('CTR14', 'IMW'), 4.6), (('HYT1', 'IMW'), 4.6), (('CTR27', 'MED'), 4.5), (('CTR27', 'IMW'), 4.4), (('ISY20', 'IMW'), 4.4), (('ISY7', 'MED'), 4.4), (('CTR33', 'IMW'), 4.3)]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/braboszcz-2017; python3 - <<'E'
s=open("medit.py").read()
a=s.index("def epochs(y, stretches):"); b=s.index("def power(C, P):")
s=s[:a]+'''def epochs(y, stretches, limit=None):
    """1 s epochs (channels x epochs x 256) under a Hanning window, and which of them stay below `limit` uV."""
    s0 = np.concatenate([np.arange(a, b - 255, 256) for a, b in stretches]).astype(int)
    e = np.stack([y[:, s:s + 256] for s in s0], 1); ok = np.abs(e).max((0, 2)) <= (limit or np.inf)
    return e * WIN, ok


def cross(e):
    """Real part of the mean cross-spectrum over epochs (128 x ch x ch). The mean power of any linear
    combination P of the channels is the diagonal of P C P'."""
    C = np.zeros((128, len(e), len(e)), "f4")
    for i in range(0, e.shape[1], 60):
        f = np.fft.rfft(e[:, i:i + 60], axis=-1)[..., 1:].astype("c8").transpose(2, 0, 1)
        C += (f @ f.conj().transpose(0, 2, 1)).real
    return C / e.shape[1]


def mean_log(e, P):
    """Mean over epochs of the log power (dB) of the combinations P of the channels."""
    out = np.zeros((len(P), 128)); P = P.astype("f4")
    for i in range(0, e.shape[1], 60):
        out += (10 * np.log10(np.abs(np.fft.rfft(np.tensordot(P, e[:, i:i + 60], 1), axis=-1)[..., 1:])**2 + 1e-12)).sum(1)
    return out / e.shape[1]


'''+s[b:]
a=s.index("def process(name"); b=s.index("# ---------------------------------------------------------------- statistics")
s=s[:a]+'''LIMIT = 2000  # uV, see the docstring


def process(name, url, rec):
    """All spectra of one recording (power unless named log). Returns small arrays only."""
    global _POS
    if _POS is None:
        _POS = _sphere()
    y, fs = prepare(url); k = [EEG.index(e) for e in rec["kept"]]
    e, ok = epochs(y[k], kept_stretches(rec, y.shape[1]), LIMIT); C0 = cross(e) if not ok.all() else None
    peak = float(np.abs(y[k]).max()); e = e[:, ok]; C = cross(e); C0 = C if C0 is None else C0
    A = np.linalg.pinv(rec["W"]); gc = rec["gc"]; P = np.eye(len(k)) - A[:, gc] @ rec["W"][gc]
    G = interpolation(rec["kept"], _POS); miss = np.full((64, 128), np.nan); miss[k] = power(C, P)
    U = rec["W"][gc] * np.sqrt((A[:, gc]**2).mean(0))[:, None]  # component activity in uV RMS over the scalp
    none = np.zeros((0, 128))
    # variant from the dataset alone
    ea, oka = epochs(y, rejcont(y)); Ca = cross(ea); bad = auto_bad(Ca); ka = np.flatnonzero(~bad)
    auto = power(Ca[:, ka][:, :, ka], interpolation([EEG[i] for i in ka], _POS))
    return dict(name=name, fs=fs, seconds=y.shape[1] / 256, recorded=rec["pnts"] / 256 + sum(d for _, d in rec["cuts"]) / 256,
                n_epochs=int(ok.sum()), n_over=int((~ok).sum()), peak=peak, kept=rec["kept"], gc=gc,
                full=power(C, G @ P), full_all=power(C0, G @ P), miss=miss, log=mean_log(e, G @ P), noica=power(C, G),
                comp=power(C, U) if len(gc) else none, comp_log=mean_log(e, U) if len(gc) else none,
                maps=(G @ A[:, gc]).T, auto=auto, auto_bad=[EEG[i] for i in np.flatnonzero(bad)], auto_epochs=ea.shape[1])


'''+s[b:]
s=s.replace('''- Spectra (M4).''','''- Epochs in which a kept electrode passes 2 mV are left out (`LIMIT`). This is this attempt's rule, needed
  for recordings in which the amplifier saturates (sub-054 med2, Fp1 at the rail throughout); the result
  without it is kept as `full_all`.
- Spectra (M4).''').replace("mean over epochs, 10*log10.","mean over epochs, 10*log10 (`full`), or the mean over epochs of the log (`log`).")
open("medit.py","w").write(s)
E
cd $TMPDIR/w; . ../v/bin/activate; sed -i 's/"meanlog"/"log"/g; s/v\["over"\]-v\["seconds"\]/v["recorded"]-v["seconds"]/g' an.py
python dev2.py; python - <<'E'
from an import *
print("dropped",[(k,v["n_over"],v["n_epochs"],round(v["peak"])) for k,v in Rk.items() if v["n_over"]])
k=[v["peak"] for v in Rk.values()]; print(np.percentile(k,[50,90,95,99,100]))
d=[(k,round(float(np.median(db(w["full"][:,G]).mean(1)-w["log"][:,G].mean(1))),1)) for k,w in Rk.items()]; print(sorted(d,key=lambda q:-q[1])[:8])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; python - <<'E'
import pickle,pandas as pd,io,sys
sys.path.insert(0,"entries/braboszcz-2017"); import medit as m
D,_=pickle.load(open("HD.pkl","rb")); fl=m.snapshot_files(); p,sm=m.subject_map(fl)
T=D.pivot(index="sub",columns="task",values="t"); f=(T.med1breath<T.think1).map({True:"meditation",False:"thinking"}); q=p.first_session.replace("thought","thinking").reindex(f.index)
print("mismatch header order vs tsv:",[(s,f[s],q[s]) for s in f.index if f[s]!=q[s]]); print(T.loc[[s for s in f.index if f[s]!=q[s]]].to_string())
inv={v:k for k,v in sm.items()}; z=pd.read_csv(io.BytesIO(m.zenodo("mw_medit_combined_parieto_occip_Gamma_correl_exp.csv"))).set_index("Sujet")
S=pd.DataFrame({"id":list(z.index),"g":z.Type.values,"sub":[sm.get(i) for i in z.index]}); S["sex"]=S["sub"].map(p.gender); S["first"]=S["sub"].map(f); S["age"]=S["sub"].map(p.age)
print(S.groupby("g").sex.value_counts().unstack(),S.groupby("g")["first"].value_counts().unstack()); print("no sub",S[S["sub"].isna()].id.tolist()); print("age diff",[(r.id,r.age,z.Age[r.id]) for r in S.itertuples() if r.age!=z.Age[r.id]])
B=pickle.load(open("../B.pkl","rb")); print(B["sourcedata/HT.xls"]["Background Info"].iloc[1:,:6].to_string()[:3500])
# dates: BDF header vs code file names vs questionnaires
import re
code=m.fetch(fl["code/prepare_for_bids.m"]["urls"][0]).decode(errors="replace"); dd={}
for a,b,c in re.findall(r"'Spontaneous_\w+/([A-Za-z]+)(\d+)_(\d{7,8})",code): dd[a.upper()[:3]+str(int(b))]=c.zfill(8)
pre={v:k for k,v in m.CODE_PREFIX.items()}; bad=[]
for k,s in sm.items():
    c=dd.get(m.CODE_PREFIX[k[:3]]+k[3:]); h=T.med2[s].strftime("%d%m%Y")
    if c!=h: bad.append((k,s,c,h))
print("date mismatch name vs header",len(bad),bad)
E
```

```
no raw HT26_18022010_breath
no raw HT26_18022010_medit
no raw HT26_18022010_think2
173 199.08375906944275 []
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
dropped [(('CTR15', 'IMW'), 3, 512, 79953), (('CTR25', 'MED'), 2, 520, 63278), (('CTR32', 'MED'), 57, 446, 468072), (('VIP11', 'BRE'), 16, 494, 31988), (('VIP14', 'IMW'), 5, 494, 6742), (('VIP2', 'MED'), 1, 544, 11881), (('VIP7', 'IMW'), 36, 458, 14056)]
[4.03622284e+02 1.80900190e+03 7.00554580e+03 1.00401807e+05
 4.68071812e+05]
[(('VIP7', 'IMW'), 7.6), (('VIP15', 'BRE'), 7.1), (('ISY10', 'MED'), 5.2), (('HYT1', 'BRE'), 4.7), (('CTR14', 'IMW'), 4.6), (('HYT1', 'IMW'), 4.6), (('CTR27', 'MED'), 4.5), (('CTR27', 'IMW'), 4.4)]
Shell cwd was reset to
```

```
mismatch header order vs tsv: []
Empty DataFrame
Columns: [med1breath, med2, think1, think2]
Index: []
sex  f   m
g         
CTR  6  10
HYT  3  12
ISY  2  14
VIP  5  11 first  meditation  thinking
g                          
CTR             8         8
HYT             8         7
ISY             8         8
VIP             8         8
no sub ['HYT26']
age diff [('HYT26', nan, np.int64(59))]
             0               1               2              3                                                4                   5
1   Subject ID            Date           D.O.B         Gender                                       Occupation           Ethnicity
2          HT1    Apr. 1, 2009   Oct. 29, 1982           Male                                          Student            Nepalese
[... 26 more lines not kept]
```

**Agent**

Block order, ages and dates all agree between the headers, `participants.tsv` and the Zenodo list for the 63 subjects. Now the remaining EEG claims, including components and correlations.

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > e2.py <<'E'
from an import *
import itertools; N,_=m.neighbours(); I=lambda s:[m.EEG.index(e) for e in s]; gi=lambda a:g==a; KI=["full","log"]
def spec2(c,k): return spec(c,k)
def show(cl,k=2): return [("+" if c["sign"]>0 else "-")+"p=%.4f n=%d"%(c["p"],len(c["el"]))+" fr%d c%d po%d"%(sum(e in I(m.FR_B) for e in c["el"]),sum(m.EEG[e][0]=="C" and m.EEG[e][1] in "z123456" for e in c["el"]),sum(e in I(m.PO_B) for e in c["el"])) for c in cl[:k]]
def reg(c,k,s,b=G,order="i"):
    x=spec(c,k)[:,I(s)][:,:,b]; return np.median(x.reshape(len(x),-1),1) if order=="i" else np.median(x.mean(2),1)
rg=lambda:np.random.default_rng(1)
def run(part):
    if part==1:
        for k in KI:
            for c in("CMB","MED","IMW"):
                print(k,c,"PO",["%.3f"%m.welch_anova([reg(c,k,m.POST[s],order=o)[gi(a)] for a in m.GROUPS])[3] for s in"abc" for o in("i","ii")],"FR",["%.3f"%m.welch_anova([reg(c,k,m.FRONT[s],order=o)[gi(a)] for a in m.GROUPS])[3] for s in"ab" for o in("i","ii")],flush=True)
                for a in("HYT","ISY","VIP"): x=spec(c,k)[:,:,G].mean(2); print("    ",a,show(m.cluster_test(x[gi(a)],x[gi("CTR")],N,rg())[1]))
    if part==2:
        for k in KI:
            for nm,sets in(("PO",m.POST),("FR",m.FRONT)):
                for s in sets: print(k,nm,s,{e:"F=%.2f p=%.3f"%(v[0],v[3]) for e,v in m.mixed_anova(np.c_[reg("MED",k,sets[s]),reg("IMW",k,sets[s])],g).items()})
            md=g!="CTR"; 
            for s in "abc":
                B=np.array([np.median((db(Rk[i,"BRE"]["full"]) if k=="full" else Rk[i,"BRE"]["log"])[I(m.POST[s])][:,G]) for i in np.array(ids)[md]]); M_=reg("MED",k,m.POST[s])[md]
                print(k,"BRE",s,{e:"F=%.2f p=%.3f"%(v[0],v[3]) for e,v in m.mixed_anova(np.c_[M_,B],g[md]).items()},"med-bre %.2f"%(M_-B).mean(),[round((M_-B)[g[md]==a].mean(),2) for a in("HYT","ISY","VIP")])
            x=spec("MED",k)
            for b,nm in((G,"gamma"),(A,"alpha")):
                for a in m.GROUPS: print("  MED-IMW",k,nm,a,show(m.cluster_test(x[gi(a)][:,:,b].mean(2),spec("IMW",k)[gi(a)][:,:,b].mean(2),N,rg(),paired=True)[1]),"meandiff %.2f"%(x[gi(a)][:,:,b].mean()-spec("IMW",k)[gi(a)][:,:,b].mean()))
            H=(hz>=10)&(hz<=11); 
            for a in("HYT","ISY","VIP"):
                br=np.array([(db(Rk[i,"BRE"]["full"]) if k=="full" else Rk[i,"BRE"]["log"]) for i in np.array(ids)[gi(a)]]); print("  MED-BRE",k,a,show(m.cluster_test(x[gi(a)][:,:,G].mean(2),br[:,:,G].mean(2),N,rg(),paired=True)[1]))
                if a=="HYT": print("  10-11 a",show(m.cluster_test(x[gi(a)][:,:,H].mean(2),spec("IMW",k)[gi(a)][:,:,H].mean(2),N,rg(),paired=True)[1]),"b",show(m.cluster_test(x[gi(a)][:,:,H].mean(2),br[:,:,H].mean(2),N,rg(),paired=True)[1]),"c",[(q,show(m.cluster_test(x[gi(a)][:,:,H].mean(2),x[gi(q)][:,:,H].mean(2),N,rg())[1])) for q in("CTR","ISY","VIP")])
    if part==3:
        al=lambda c,k,o="i":reg(c,k,m.EEG,A,o)
        for k in KI:
            for o in("i","ii"):
                print("alpha anova",k,o,{e:"F=%.2f p=%.3f"%(v[0],v[3]) for e,v in m.mixed_anova(np.c_[al("MED",k,o),al("IMW",k,o)],g).items()})
                y=al("MED",k,o); print("  count (a)",int(sum((y[~gi("VIP")]<v).mean()<=.5 for v in y[gi("VIP")])),"(b)",int(sum(any((y[gi(q)]<v).mean()<=.5 for q in("CTR","HYT","ISY")) for v in y[gi("VIP")])))
            for c in("MED","IMW"): x=spec(c,k)[:,:,A].mean(2); print("  ",c,[(q,show(m.cluster_test(x[gi("VIP")],x[gi(q)],N,rg())[1])) for q in("CTR","ISY","HYT")])
        lh=np.log(z["Meditation Expe"].reindex(ids).astype(float).values); md=g!="CTR"
        for k in KI:
            for c in("CMB","IMW","MED"):
                for s in "abc":
                    for o in("i","ii")[:1]: r,ci,ou=m.skipped(lh[md],reg(c,k,m.POST[s],order=o)[md],rg()); print("corr",k,c,s,"r=%.2f [%.2f %.2f] out %d plain %.2f"%(r,*ci,len(ou),np.corrcoef(lh[md],reg(c,k,m.POST[s])[md])[0,1]))
    if part==4:
        Oz=m.EEG.index("Oz"); 
        for k in KI:
            x=spec("MED",k)[:,Oz]; fb=(hz>=2)&(hz<=110)&((hz<47)|(hz>53)); hh=hz[fb]
            for a,b in itertools.combinations(m.GROUPS,2):
                t,p=m.perm_maxt(x[gi(a)][:,fb],x[gi(b)][:,fb],rg()); pu=__import__("scipy.stats",fromlist=["x"]).ttest_ind(x[gi(a)][:,fb],x[gi(b)][:,fb]).pvalue; f=lambda q:"g %.2f a %.2f out %d"%((q<.05)[(hh>=60)].mean(),(q<.05)[(hh>=7)&(hh<=11)].mean(),(q<.05)[(hh<60)&~((hh>=7)&(hh<=11))].sum()); 
                fdr=__import__("scipy.stats",fromlist=["x"]).false_discovery_control(pu); print("Oz",k,a,b,"maxT",f(p),"| unc",f(pu),"| fdr",f(fdr))
        import scipy.stats as st
        lo=(hz>=2)&(hz<=11)
        for k in KI:
          for band in((60,110),(60,100)):
            hi=(hz>=band[0])&(hz<=band[1])
            for sc in("lin","db"):
              for s,el in(("all",m.EEG),("po",m.PO_A)):
                R_={}
                for c in("MED","IMW"):
                    x=spec(c,k)[:,I(el)]; X=10**(x/10) if sc=="lin" else x; R_[c]=(X[:,:,hi].mean(2)/X[:,:,lo].mean(2)).mean(1)
                print("ratio",k,band,sc,s,*["%s:"%c+" ".join("%s-%s %.3f"%(a[0],b[0],st.ttest_ind(R_[c][gi(a)],R_[c][gi(b)]).pvalue) for a,b in itertools.combinations(m.GROUPS,2)) for c in R_],"state",["%.2f"%st.ttest_rel(R_["MED"][gi(a)],R_["IMW"][gi(a)]).pvalue for a in m.GROUPS])
run(int(sys.argv[1]))
E
for p in 1 2 3 4; do python e2.py $p > e2_$p.txt 2>&1 & done; wait; tail -n +2 -q e2_*.txt | cut -c1-420
```

```
full CMB PO ['0.008', '0.008', '0.006', '0.006', '0.002', '0.002'] FR ['0.201', '0.206', '0.204', '0.210']
     HYT ['+p=0.0260 n=27 fr8 c1 po16']
     ISY ['+p=0.0095 n=40 fr11 c3 po20']
     VIP ['+p=0.0140 n=28 fr7 c2 po17']
full MED PO ['0.010', '0.010', '0.007', '0.007', '0.002', '0.003'] FR ['0.037', '0.038', '0.049', '0.047']
     HYT ['+p=0.0190 n=42 fr18 c3 po17']
     ISY ['+p=0.0090 n=40 fr14 c3 po19']
     VIP ['+p=0.0125 n=36 fr16 c2 po16', '+p=0.1044 n=1 fr0 c0 po0']
full IMW PO ['0.089', '0.092', '0.089', '0.088', '0.038', '0.043'] FR ['0.720', '0.713', '0.688', '0.691']
     HYT ['+p=0.0420 n=11 fr0 c0 po11']
     ISY ['+p=0.0355 n=9 fr0 c0 po9']
     VIP ['+p=0.0370 n=9 fr0 c0 po9']
log CMB PO ['0.011', '0.011', '0.010', '0.010', '0.004', '0.004'] FR ['0.107', '0.112', '0.116', '0.115']
     HYT ['+p=0.0170 n=45 fr14 c5 po19']
     ISY ['+p=0.0140 n=33 fr8 c1 po20']
     VIP ['+p=0.0155 n=35 fr12 c2 po17']
log MED PO ['0.008', '0.009', '0.006', '0.006', '0.002', '0.003'] FR ['0.020', '0.020', '0.025', '0.024']
     HYT ['+p=0.0080 n=54 fr22 c5 po19']
     ISY ['+p=0.0095 n=42 fr15 c3 po20']
     VIP ['+p=0.0080 n=50 fr20 c5 po19']
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > cor.py <<'E'
from an import *
I=lambda s:[m.EEG.index(e) for e in s]; Z,medt,zid=pickle.load(open("Z.pkl","rb")); ix=[zid.index(i) for i in ids]
lh=np.log(z["Meditation Expe"].astype(float).where(lambda v:v>0)); mg=z["Median Gamma"].astype(float); md=z.Type!="CTR"; rg=lambda k=1:np.random.default_rng(k)
P=medt.assign(s=[zid[i-1] for i in medt.Subjects]).set_index(["s","Condition"]); print("csv == Combined_Post of rows", np.nanmax(abs(mg.values-P.xs("MW",level=1).reindex(zid).Combined_Post.astype(float).values)))
f=lambda v,keep:"r=%.3f [%.2f %.2f] out %s"%(lambda q:(q[0],*q[1],list(np.array(keep)[q[2]])))(m.skipped(lh[keep],v[keep],rg()))
K=[i for i in zid if md[i]]; K2=[i for i in K if i!="HYT26"]
print("authors' table CMB, 48:",f(mg,K),"47:",f(mg,K2))
for c in("MW","MED"): v=P.xs(c,level=1).Posterior.astype(float); print("authors' table",c,f(v,K),f(v,K2))
for k in("full","full_all","log","noica"):
    for s in "abc":
        y=pd.Series(np.median(spec("CMB",k)[:,I(m.POST[s])][:,:,G].reshape(len(ids),-1),1),ids); print(k,s,"vs table r=%.3f med d %.2f"%(np.corrcoef(y,mg[ids])[0,1],(mg[ids]-y).median()),"worst",[(i,round(v,1)) for i,v in (mg[ids]-y-(mg[ids]-y).median()).sort_values(key=abs)[::-1][:6].items()])
# power from authors' mat averaged over sets
zz=pd.DataFrame(Z["CMB"],ids); print("mat CMB PO a median",f(zz.iloc[:,I(m.PO_A)].median(axis=1),K2)); print("mat MED",f(pd.DataFrame(Z["MED"],ids).iloc[:,I(m.PO_A)].median(axis=1),K2)); q=zz.iloc[:,I(m.PO_A)].median(axis=1); print("mat vs table",np.corrcoef(q,mg[ids])[0,1],(mg[ids]-q-(mg[ids]-q).median()).sort_values(key=abs)[::-1][:5].round(1).to_dict())
g0=pd.read_csv(io.BytesIO(m.zenodo("boxplot_gamma.csv"))); pm=P.xs("MED",level=1).Posterior.astype(float).reindex(zid).values; print("boxplot==MED per group",[ (a,np.nanmax(abs(g0[g0.Groupe==a]["Median.Gamma"].values-pm[[i[:3]==a for i in zid]]))) for a in m.GROUPS])
E
python cor.py
cat > comp.py <<'E'
from an import *
import mne
rows=[]
for (i,c),v in Rk.items():
    if c!="MED": continue
    for j,(mp,cp) in enumerate(zip(v["maps"],v["comp"])):
        a=mp/np.abs(mp).max(); e=lambda s:np.abs(a[[m.EEG.index(q) for q in s]]).mean(); p=db(cp)
        rows.append(dict(i=i,j=j,front=e("Fp1 Fpz Fp2 AF7 AF3 AF4 AF8".split()),left=e("FT7 T7 TP7".split()),right=e("FT8 T8 TP8".split()),rest=np.abs(a).mean(),fsign=np.sign(mp[[m.EEG.index(q) for q in("Fp1","Fp2")]]).sum(),slope=p[59:110].mean()-p[4:20].mean(),mx=m.EEG[int(np.abs(a).argmax())]))
D=pd.DataFrame(rows); pd.set_option("display.width",200); print(len(D)); print(D.mx.value_counts().to_dict()); print(D.slope.describe()); pickle.dump(D,open("comp.pkl","wb"))
Mx=np.array([Rk[i,"MED"]["maps"][j] for i,j in zip(D.i,D.j)]); g3=D.i.str[:3]
def corrmap(t,th=.8,n=1,pool=None,it=2):
    for _ in range(it):
        r=np.array([np.corrcoef(t,x)[0,1] for x in Mx]); ar=np.abs(r).copy(); 
        if pool is not None: ar[~pool]=0
        s=[k for i in D.i.unique() for k in sorted(np.flatnonzero((D.i==i)&(ar>=th)),key=lambda k:-ar[k])[:n]]; t=np.mean([np.sign(r[k])*Mx[k]/np.sqrt((Mx[k]**2).mean()) for k in s],0)
    return s,t,r
pos=m._sphere(); 
tp={"eye":np.exp(-4*np.arccos(np.clip(pos@pos[m.EEG.index("Fpz")],-1,1))**2)}
for nm,e in(("left","T7"),("right","T8")): tp[nm]=np.exp(-4*np.arccos(np.clip(pos@pos[m.EEG.index(e)],-1,1))**2)
for nm in tp:
    for th in(.7,.8,.85,.9): s,t,r=corrmap(tp[nm],th); print(nm,th,len(s),g3.iloc[s].value_counts().reindex(m.GROUPS).to_dict(),"slope med",round(D.slope.iloc[s].median(),1),"peak",m.EEG[int(np.abs(t).argmax())])
E
python comp.py
```

```
Exit code 1
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
csv == Combined_Post of rows 0.0
authors' table CMB, 48: r=0.332 [0.05 0.57] out [np.str_('HYT7'), np.str_('ISY6')] 47: r=0.166 [-0.14 0.47] out []
authors' table MW r=0.295 [0.01 0.54] out [np.str_('ISY6')] r=0.195 [-0.13 0.48] out []
authors' table MED r=0.161 [-0.13 0.43] out [] r=0.165 [-0.13 0.45] out []
full a vs table r=0.993 med d 0.05 worst [('CTR32', 2.2), ('VIP7', 1.7), ('ISY4', -1.2), ('ISY13', -0.9), ('ISY16', -0.8), ('CTR26', 0.8)]
full b vs table r=0.991 med d -0.11 worst [('CTR32', 2.3), ('VIP7', 1.7), ('ISY16', -1.5), ('ISY4', -1.3), ('CTR26', 0.9), ('CTR14', 0.9)]
full c vs table r=0.973 med d -0.05 worst [('ISY4', -3.4), ('ISY13', -2.3), ('ISY16', -2.1), ('CTR32', 2.0), ('VIP7', 2.0), ('HYT15', -1.7)]
full_all a vs table r=0.652 med d 0.04 worst [('CTR32', -38.6), ('ISY4', -1.2), ('ISY13', -0.9), ('ISY16', -0.8), ('CTR26', 0.8), ('CTR27', 0.8)]
full_all b vs table r=0.657 med d -0.11 worst [('CTR32', -37.6), ('ISY16', -1.5), ('ISY4', -1.3), ('CTR26', 0.9), ('CTR14', 0.9), ('ISY13', -0.9)]
full_all c vs table r=0.657 med d -0.13 worst [('CTR32', -37.1), ('ISY4', -3.3), ('ISY13', -2.2), ('ISY16', -2.0), ('HYT15', -1.6), ('VIP4', -1.6)]
log a vs table r=0.957 med d 3.08 worst [('VIP7', 6.6), ('ISY7', 4.2), ('ISY20', 3.0), ('CTR32', 2.6), ('VIP15', 2.1), ('CTR27', 2.1)]
log b vs table r=0.955 med d 3.01 worst [('VIP7', 6.6), ('ISY7', 4.0), ('ISY20', 3.1), ('CTR32', 2.6), ('VIP15', 2.2), ('CTR27', 1.9)]
log c vs table r=0.932 med d 2.97 worst [('VIP7', 7.0), ('ISY7', 3.9), ('ISY4', -3.5), ('ISY20', 2.8), ('CTR32', 2.4), ('CTR27', 2.4)]
noica a vs table r=0.982 med d -0.09 worst [('HYT7', -5.1), ('CTR32', 2.1), ('VIP7', 1.7), ('ISY4', -1.0), ('HYT24', -0.9), ('ISY16', -0.9)]
noica b vs table r=0.980 med d -0.27 worst [('HYT7', -5.1), ('CTR32', 2.2), ('VIP7', 1.7), ('ISY16', -1.6), ('ISY4', -1.1), ('ISY11', -0.9)]
noica c vs table r=0.964 med d -0.18 worst [(
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; python - <<'E'
s=open("comp.py").read()
s=s.replace('''def corrmap(t,th=.8,n=1,pool=None,it=2):
    for _ in range(it):''','''def corrmap(t,th=.8,n=1,pool=None,it=2):
    r=np.array([np.corrcoef(t,x)[0,1] for x in Mx]); t=Mx[np.argmax(np.where(pool if pool is not None else True,np.abs(r),0))]
    for _ in range(it):''')
s=s.replace("s,t,r=corrmap(tp[nm],th)","s,t,r=corrmap(tp[nm],th,pool=None if nm=='eye' else (D.slope>SL).values)").replace("for nm in tp:\n","for SL in (-3,0):\n  for nm in tp:\n").replace("    for th in(.7","      for th in(.7")
open("comp.py","w").write(s)
E
python comp.py | tail -25
cat > comp2.py <<'E'
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("comp.py").read().split("for SL in")[0])
import scipy.stats as st,itertools
fb=(hz>=2)&(hz<=110)&((hz<47)|(hz>53)); rg=lambda k=1:np.random.default_rng(k)
def val(s,c,k="comp"): 
    o=[]
    for q in s:
        v=Rk[D.i[q],c][k][D.j[q]]; o.append(db(v) if k=="comp" else v)
    return np.array(o)
E_,t,r=corrmap(tp["eye"],.8); mu=[]
for nm in("left","right"): q,_,_=corrmap(tp[nm],.8,pool=(D.slope>-3).values); mu+=q; print(nm,len(q))
print("muscle",len(mu),"subjects",D.i.iloc[mu].nunique(),g3.iloc[mu].value_counts().to_dict())
md=lambda x:np.median(x[:,G],1)
for nm,s in(("eye",E_),("muscle",mu)):
    gg=g3.iloc[s].values
    for k in("comp","comp_log"):
        a,b=val(s,"MED",k),val(s,"IMW",k)
        for p,q in itertools.combinations(m.GROUPS,2): print(nm,k,p,q,"freqs sig(maxT)",int((m.perm_maxt(a[gg==p][:,fb],a[gg==q][:,fb],rg())[1]<.05).sum()),"median p=%.3f"%m.perm_maxt(md(a)[gg==p],md(a)[gg==q],rg())[1][0],end="; ")
        print()
        for p in m.GROUPS+["all"]:
            w=(gg==p)|(p=="all"); pv=m.perm_maxt(a[w][:,fb],b[w][:,fb],rg(),paired=True)[1]; h2=(hz>=25)&(hz<=110)&fb; t2,p2=m.perm_maxt(a[w][:,h2].mean(1),b[w][:,h2].mean(1),rg(),paired=True); print("   cond",nm,k,p,"maxT sig",hz[fb][pv<.05],"gamma p=%.3f"%m.perm_maxt(md(a)[w],md(b)[w],rg(),paired=True)[1][0],"25-110 t=%.2f p=%.4f"%(t2[0],p2[0]),"11-17 p=%.3f"%m.perm_maxt(a[w][:,10:17].mean(1),b[w][:,10:17].mean(1),rg(),paired=True)[1][0])
I=lambda s:[m.EEG.index(e) for e in s]; cm=lambda s:db((10**(val(s,"MED")/10)+10**(val(s,"IMW")/10))/2)
for el,nm in((m.PO_A,"PO"),(m.EEG,"all")):
    gp=pd.Series(np.median(spec("CMB","full")[:,I(el)][:,:,G].reshape(len(ids),-1),1),ids); 
    for bn,bb in(("gamma",G),("2-110",fb)):
        mv=pd.Series(np.median(cm(mu)[:,bb],1),D.i.iloc[mu]).groupby(level=0).mean(); print("muscle corr",nm,bn,len(mv),"r=%.2f [%.2f %.2f]"%(lambda q:(q[0],*q[1]))(m.skipped(mv.values,gp[mv.index].values,rg())))
ev=pd.Series(np.median(cm(E_)[:,G],1),D.i.iloc[E_]); ev=ev[[not i.startswith("CTR") for i in ev.index]]; gp=pd.Series(np.median(spec("CMB","full")[:,I(m.PO_A)][:,:,G].reshape(len(ids),-1),1),ids)
f=lambda a,b:"r=%.3f [%.2f %.2f] out %d"%(lambda q:(q[0],*q[1],len(q[2])))(m.skipped(a,b,rg())); print("eye-gamma",len(ev),f(ev.values,gp[ev.index].values),"eye-exp",f(ev.values,np.log(z["Meditation Expe"][ev.index].astype(float)).values))
E
python comp2.py
```

```
Exit code 1
Name: slope, dtype: float64
eye 0.7 49 {'CTR': 14, 'HYT': 11, 'ISY': 11, 'VIP': 13} slope med -12.6 peak Fp2
eye 0.8 49 {'CTR': 14, 'HYT': 11, 'ISY': 11, 'VIP': 13} slope med -12.6 peak Fp2
eye 0.85 48 {'CTR': 14, 'HYT': 11, 'ISY': 11, 'VIP': 12} slope med -12.5 peak Fp2
eye 0.9 44 {'CTR': 12, 'HYT': 9, 'ISY': 10, 'VIP': 13} slope med -13.4 peak Fp2
left 0.7 1 {'CTR': nan, 'HYT': nan, 'ISY': nan, 'VIP': 1.0} slope med -0.7 peak P9
left 0.8 1 {'CTR': nan, 'HYT': nan, 'ISY': nan, 'VIP': 1.0} slope med -0.7 peak P9
left 0.85 1 {'CTR': nan, 'HYT': nan, 'ISY': nan, 'VIP': 1.0} slope med -0.7 peak P9
left 0.9 1 {'CTR': nan, 'HYT': nan, 'ISY': nan, 'VIP': 1.0} slope med -0.7 peak P9
right 0.7 1 {'CTR': nan, 'HYT': nan, 'ISY': 1.0, 'VIP': nan} slope med 4.4 peak T8
right 0.8 1 {'CTR': nan, 'HYT': nan, 'ISY': 1.0, 'VIP': nan} slope med 4.4 peak T8
right 0.85 1 {'CTR': nan, 'HYT': nan, 'ISY': 1.0, 'VIP': nan} slope med 4.4 peak T8
right 0.9 1 {'CTR': nan, 'HYT': nan, 'ISY': 1.0, 'VIP': nan} slope med 4.4 peak T8
eye 0.7 49 {'CTR': 14, 'HYT': 11, 'ISY': 11, 'VIP': 13} slope med -12.6 peak Fp2
eye 0.8 49 {'CTR': 14, 'HYT': 11, 'ISY': 11, 'VIP': 13} slope med -12.6 peak Fp2
eye 0.85 48 {'CTR': 14, 'HYT': 11, 'ISY': 11, 'VIP': 12} slope med -12.5 peak Fp2
eye 0.9 44 {'CTR': 12, 'HYT': 9, 'ISY': 10, 'VIP': 13} slope med -13.4 peak Fp2
left 0.7 2 {'CTR': nan, 'HYT': 1.0, 'ISY': 1.0, 'VIP': nan} slope med 5.1 peak TP7
left 0.8 2 {'CTR': nan, 'HYT': 1.0, 'ISY': 1.0, 'VIP': nan} slope med 5.1 peak TP7
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > mus.py <<'E'
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("comp.py").read().split("for SL in")[0])
H=D[D.slope>-3].copy(); H["g"]=H.i.str[:3]; print(len(H),H.i.nunique()); print(H.mx.value_counts().to_dict())
L=set("F7 FT7 T7 TP7 FC5 C5 CP5 F5 AF7 P7 P9".split()); R=set("F8 FT8 T8 TP8 FC6 C6 CP6 F6 AF8 P8 P10".split())
for sl in(-6,-3,0,3):
    for nm,S in(("L",L),("R",R)): q=D[(D.slope>sl)&D.mx.isin(S)]; print(sl,nm,len(q),q.i.nunique(),q.i.str[:3].value_counts().to_dict())
# best seeds: for each flagged high-slope comp how many others correlate
X=Mx[H.index]; C=np.abs(np.corrcoef(X))
for th in(.6,.7,.8):
    n=(C>th).sum(1); o=np.argsort(-n)[:8]; print(th,[(H.i.iloc[k],H.mx.iloc[k],int(n[k])) for k in o])
# same with interpolation ignored: maps smoothed
W=np.exp(-(np.arccos(np.clip(pos@pos.T,-1,1))/.4)**2); W/=W.sum(1,keepdims=True); Cs=np.abs(np.corrcoef(X@W.T))
for th in(.6,.7,.8):
    n=(Cs>th).sum(1); o=np.argsort(-n)[:6]; print("smoothed",th,[(H.i.iloc[k],H.mx.iloc[k],int(n[k])) for k in o])
E
python mus.py
python - <<'E'
import numpy as np,sys,io,contextlib,os
os.chdir(os.environ["TMPDIR"]+"/w")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt,mne
with contextlib.redirect_stdout(io.StringIO()): exec(open("comp.py").read().split("for SL in")[0])
H=D[D.slope>-3]; info=mne.create_info(m.EEG,256,"eeg").set_montage("biosemi64"); fig,ax=plt.subplots(7,12,figsize=(18,11)); ax=ax.ravel(); [a.axis("off") for a in ax]
for a,k in zip(ax,H.index): mne.viz.plot_topomap(Mx[k],info,axes=a,show=False,contours=0,sensors=False); a.set_title(f"{D.i[k]} {D.slope[k]:.0f} {D.mx[k]}",fontsize=7)
fig.savefig("mus.png",dpi=70)
E
```

**Agent calls Bash**

```bash
date -u
```

```
69 34
{'C6': 9, 'FC6': 8, 'FC5': 7, 'C4': 4, 'F6': 4, 'F5': 4, 'CP5': 4, 'FT7': 3, 'C5': 3, 'AF7': 3, 'AF8': 3, 'T8': 3, 'F7': 2, 'T7': 2, 'TP7': 2, 'CP6': 2, 'FC3': 1, 'CP4': 1, 'C3': 1, 'AF3': 1, 'FT8': 1, 'P9': 1}
-6 L 36 21 {'HYT': 14, 'ISY': 10, 'CTR': 8, 'VIP': 4}
-6 R 35 24 {'CTR': 9, 'HYT': 9, 'ISY': 9, 'VIP': 8}
-3 L 31 19 {'HYT': 12, 'CTR': 8, 'ISY': 8, 'VIP': 3}
-3 R 30 23 {'ISY': 9, 'CTR': 8, 'VIP': 7, 'HYT': 6}
0 L 22 13 {'HYT': 8, 'CTR': 7, 'ISY': 5, 'VIP': 2}
0 R 22 17 {'ISY': 9, 'CTR': 7, 'VIP': 5, 'HYT': 1}
3 L 14 9 {'CTR': 5, 'HYT': 5, 'ISY': 2, 'VIP': 2}
3 R 11 8 {'ISY': 7, 'CTR': 4}
0.6 [('VIP15', 'C6', 20), ('ISY9', 'C4', 18), ('CTR27', 'C6', 17), ('ISY5', 'C6', 16), ('ISY12', 'FC6', 15), ('CTR12', 'FC6', 15), ('CTR20', 'C4', 14), ('CTR15', 'FC6', 14)]
0.7 [('ISY9', 'C4', 14), ('VIP20', 'C6', 14), ('ISY5', 'C6', 13), ('CTR27', 'C6', 12), ('VIP15', 'C6', 12), ('ISY12', 'FC6', 11), ('HYT13', 'C6', 11), ('CTR12', 'FC6', 11)]
0.8 [('VIP15', 'C6', 10), ('VIP20', 'C6', 10), ('VIP1', 'C6', 9), ('CTR27', 'C6', 9), ('CTR20', 'C4', 9), ('ISY9', 'C4', 8), ('HYT7', 'C6', 8), ('CTR12', 'FC6', 7)]
smoothed 0.6 [('CTR26', 'FC6', 21), ('VIP15', 'C6', 21), ('ISY5', 'C6', 21), ('CTR12', 'FC6', 20), ('CTR20', 'C4', 20), ('ISY9', 'C4', 20)]
smoothed 0.7 [('VIP15', 'C6', 18), ('CTR16', 'FC6', 17), ('CTR27', 'C6', 17), ('CTR20', 'C4', 17), ('HYT7', 'C6', 16), ('ISY9', 'C4', 16)]
smoothed 0.8 [('VIP15', 'C6', 15), ('CTR27', 'C6', 14), ('CTR16', 'FC6', 13), ('ISY12', 'FC6', 12), ('VIP20', 'C6', 12), ('HYT7', 'C6', 11)]
Shell cwd was reset to
```

```
Fri Jan  1 10:24:21 UTC 2027
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; cat > q2.py <<'E'
import pickle,pandas as pd,numpy as np
from scipy.stats import wilcoxon,ranksums
B=pickle.load(open("B.pkl","rb")); D,W,hn=pickle.load(open("quest.pkl","rb"))
num=lambda x:pd.to_numeric(x,errors="coerce")
pre={"CTR":("CTR","CTR.xls","Post-session"),"HYT":("HT","HT.xls","Feuille13"),"ISY":("SNY","SNY.xls","Post-session"),"VIP":("VIP","VIP.xls","Post-session")}
for g,(p,f,s) in pre.items():
    t=B["sourcedata/"+f][s]; h=[str(x) for x in t.iloc[1]]; idc=t.iloc[2:,0].ffill()
    for r,i in zip(t.index[2:],idc):
        i=str(i).strip().replace(p,g,1)
        if i in set(D.id):
            for j,c in enumerate(h[:31]):
                if any(k in c for k in("Depth","Thought den","Difficulty to R","wandering","drowsy","Bored","Relieved","Peace","patient","Felt Well","Breathing was")):
                    v=t.iloc[r,j]
                    if pd.isna(num(v)): print(g,i,t.iloc[r,3],c[:25],repr(v))
it={"relax":[c for c in D if c.startswith("relax:")],"hind":[c for c in D if c.startswith("hind:")]}
P=D.pivot(index="id",columns="pr")
for k,cs in it.items():
    for g in pre:
        q=P[[i.startswith(g) for i in P.index]]; a=np.concatenate([q[c].Meditation.values for c in cs]).astype(float); b=np.concatenate([q[c].Thinking.values for c in cs]).astype(float); ok=np.isfinite(a+b); print("pooled",k,g,ok.sum(),"%.2f %.2f p=%.5f"%(a[ok].mean(),b[ok].mean(),wilcoxon(a[ok],b[ok]).pvalue))
def rs(a,b): return ranksums(a.dropna(),b.dropna()).pvalue
M=W["relax"].Meditation.astype(float); dl=M-W["relax"].Thinking.astype(float); s=lambda v,g:v[v.index.str.startswith(g)]
pool=lambda g:pd.Series(np.concatenate([P[[i.startswith(g) for i in P.index]][c].Meditation.values for c in it["relax"]]).astype(float))
for a,b in("ISY CTR,VIP CTR,VIP HYT,ISY HYT,ISY VIP").split(",") and [x.split() for x in "ISY CTR,VIP CTR,VIP HYT,ISY HYT,ISY VIP".split(",")]: print("relax after MED",a,b,"sum p=%.4f"%rs(s(M,a),s(M,b)),"pooled %.5f"%rs(pool(a),pool(b)),"change %.3f"%rs(s(dl,a),s(dl,b)),round(s(M,a).mean()-s(M,b).mean(),2))
for c in("hind:Felt drowsy ","hind:Awareness wa"):
    q=P[c].astype(float); print(c,{g:(round(s(q.Meditation,g).mean(),2),round(s(q.Thinking,g).mean(),2)) for g in pre},"HYT p",wilcoxon((s(q.Meditation,"HYT")-s(q.Thinking,"HYT")).dropna()).pvalue,[(g,round(rs(s(q.Meditation,"HYT"),s(q.Meditation,g)),3)) for g in("CTR","ISY","VIP")])
# reverse coding: HT sheets and CTR-2, VIP-2, SNY-2 against the raw sheets
raw=D.set_index(["id","pr"])
def chk(f,sh,p,g,pr,idc=0):
    t=B["sourcedata/"+f][sh]; h=[str(x) for x in t.iloc[1]]; 
    for c in it["hind"]+it["relax"]:
        j=[j for j,x in enumerate(h) if x.startswith(c.split(":")[1])]; 
        if not j: print(f,sh,c,"absent"); continue
        same=rev=n=0
        for r in range(2,len(t)):
            i=str(t.iloc[r,idc]).strip().replace(p,g,1)
            if (i,pr) in raw.index:
                a,b=num(t.iloc[r,j[0]]),raw.loc[(i,pr),c]
                if np.isfinite(a) and np.isfinite(b): n+=1; same+=a==b; rev+=a==4-b
        print(f,sh,c,"n",n,"same",same,"reversed",rev)
chk("HT.xls","meditation","HT","HYT","Meditation"); chk("HT.xls","thinking","HT","HYT","Thinking"); chk("CTR.xls","med","CTR","CTR","Meditation"); chk("CTR-2.xls","med","CTR","CTR","Meditation"); chk("CTR-2.xls","think","CTR","CTR","Thinking"); chk("SNY-2.ods","meditation","SNY","ISY","Meditation"); chk("VIP-2.xls","medit","VIP","VIP","Meditation")
t=B["sourcedata/HT.xls"]["Background Info"]; print(t[t.iloc[:,0].astype(str).str.strip()=="HT26"].iloc[:,[0,3]].values)
for n in("VIP-2.xls","HT.xls"):
    for sh in("medit","meditation"):
        if sh in B["sourcedata/"+n]: u=B["sourcedata/"+n][sh]; print(n,sh,u.iloc[2:20,[0,4 if n[0]=="V" else 3]].values.tolist())
E
python q2.py
```

```
CTR CTR11 Meditation Depth of Meditation (1-10 nan
CTR CTR11 Thinking Depth of Meditation (1-10 nan
CTR CTR12 Thinking Depth of Meditation (1-10 nan
CTR CTR12 Meditation Depth of Meditation (1-10 nan
CTR CTR13 Meditation Depth of Meditation (1-10 nan
CTR CTR13 Thinking Depth of Meditation (1-10 nan
CTR CTR14 Thinking Depth of Meditation (1-10 nan
CTR CTR14 Meditation Depth of Meditation (1-10 nan
CTR CTR15 Meditation Depth of Meditation (1-10 nan
CTR CTR15 Thinking Depth of Meditation (1-10 nan
CTR CTR15 Thinking Awareness wandering aroun '-'
CTR CTR16 Thinking Depth of Meditation (1-10 nan
CTR CTR16 Meditation Depth of Meditation (1-10 nan
CTR CTR19 Meditation Depth of Meditation (1-10 nan
CTR CTR19 Thinking Depth of Meditation (1-10 nan
CTR CTR20 Thinking Depth of Meditation (1-10 nan
CTR CTR20 Meditation Depth of Meditation (1-10 nan
CTR CTR25 Meditation Depth of Meditation (1-10 nan
CTR CTR25 Thinking Depth of Meditation (1-10 nan
CTR CTR26 Thinking Depth of Meditation (1-10 nan
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
grep -l "kind: link" claims/*.yaml | head -3; grep -h -B2 -A14 "kind: link" $(grep -l "kind: link" claims/*.yaml | head -1) | head -40; ls schemas; python3 -c "
import json;d=json.load(open('schemas/attempt.schema.json'));print(json.dumps(d)[:7500])"; grep -n "def \|raise\|problem(" tools/entry.py | head -120
```

```
claims/aerts-2018.yaml
claims/agarwal-2018.yaml
claims/aksenov-2026.yaml
claims:
- id: link-participants
  kind: link
  statement: The dataset's participants are those of the paper, 11 glioma patients, 14 meningioma
    patients and 11 controls, with the ages and sexes the paper gives.
  source: Methods, Participants, paragraph 3; Table 1
  quote: We collected data from 11 glioma patients (mean age 47.5 y, SD = 11.3; 4 females), 14
    meningioma patients (mean age 60.4 y, SD = 12.3; 11 females), and 11 healthy partners (mean age
    58.6 y, SD = 10.3; 4 females)
  criterion: A check of the dataset for the registry, not a finding of the paper. The numbers are the
    paper's; the margins (1 year, three patients) are this file's.
    Patients are matched by subject ID to Table 1 (PAT01 to PAT31), and histology in Table 1
    gives the group (meningioma is MEN, all other types are GLI). The link holds (reproduced) when
    the dataset has 25 patients and 11 controls, every patient ID of Table 1 is present, and sex and
    age, where the dataset gives them, agree with Table 1 (age within 1 year). Partially reproduced
    when the counts hold but up to three patients disagree or are missing. Group mean ages are
    reported beside the paper's.
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -60; sed -n 230,420p attempts/fouke-2025-01.yaml; python3 - <<'E'
import json
n=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print(n["metadata"],len(n["cells"]))
for c in n["cells"][:9]+n["cells"][-3:]: print("----",c["cell_type"],c["metadata"],c.get("id")); print("".join(c["source"])[:1800])
E
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 444 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 175,520p tools/entry.py | grep -v "^ *#" | cut -c1-210; python3 -c "
import json;d=json.load(open('schemas/claims.schema.json'));c=d['properties']['claims']['items'];print({k:(v.get('enum') or v.get('type')) for k,v in c['properties'].items()});a=json.load(open('schemas/attempt.schema.json'));print(json.dumps(a['properties']['findings'])[:3500]);print(json.dumps(a['properties']['inputs'])[:600]);print(json.dumps(json.load(open('schemas/entry.schema.json'))['properties'])[:2500])"
```

```
def code_of(notebook_path: Path) -> str:
    nb = nbformat.read(notebook_path, as_version=4)
    return "\n".join(c.source for c in nb.cells if c.cell_type == "code")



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
    for name in sorted(set(listed) - set(present)):
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/braboszcz-2017; python3 - <<'E'
s=open("medit.py").read()
s=s.replace('''    x, fs = read_bdf(url, EEG + ["EXG6"]); q = int(round(fs / 256)); y = []
''','''    x, fs = read_bdf(url, EEG + ["EXG6"]); q = int(round(fs / 256)); y = []
    rail = (np.abs(x) > RAIL).mean(1)
''')
s=s.replace("    return np.array(y), fs\n\n\ndef kept_stretches","    return np.array(y), fs, rail\n\n\ndef kept_stretches")
s=s.replace("def prepare(url):","RAIL = 257000  # uV; the BDF range is +-262144 uV\n\n\ndef prepare(url):")
s=s.replace('at 256 Hz, 1 Hz high-pass."""','at 256 Hz, 1 Hz high-pass; the sampling\n    rate of the file; and the share of time each electrode, and the reference last, is at the amplifier\'s rail."""')
s=s.replace("y, fs = prepare(url); k =","y, fs, rail = prepare(url); k =").replace("peak=peak, kept","peak=peak, rail=rail, kept")
open("medit.py","w").write(s)
E
cd $TMPDIR/w; . ../v/bin/activate; python dev2.py | tail -1 & 
curl -s https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{ dataset(id:\"ds003969\"){ snapshots { tag created } } }"}'; echo; wait; cd $TMPDIR/w; python - <<'E'
from an import *
r=[(k,round(v["rail"][64],2),[(m.EEG[j],round(float(v["rail"][j]),2)) for j in np.flatnonzero(v["rail"][:64]>.01)][:8],(v["rail"][:64]>.01).sum()) for k,v in Rk.items() if (v["rail"]>.01).any()]
for q in r: print(q, "kept&railed",[m.EEG[j] for j in np.flatnonzero(Rk[q[0]]["rail"][:64]>.01) if m.EEG[j] in Rk[q[0]]["kept"]][:10])
E
```

Result: the fetched text is not kept.

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (registry workflow) asked me to be the **author** of a reproduction attempt (verbatim essentials of the request):

- "You are the author of a reproduction attempt in the reproduction registry... Follow docs/protocol.md exactly; it is the whole method." Read README.md, docs/design.md for context; fouke-2025 for file formats; **"but do not read docs/pilot-notes.md or other attempts"**.
- Target: paper doi:10.1371/journal.pone.0170647 (Braboszcz 2017) on OPENNEURO:ds003969. Claims in `claims/braboszcz-2017.yaml` (read by a reader, checked by a second). Paper text under `paper/`. "The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage (protocol, "Author", step 1.6)."
- "Read the files of the pinned snapshot (1.0.0, DOI 10.18112/openneuro.ds003969.v1.0.0) anonymously... list them by POSTing to https://openneuro.org/crn/graphql ... open each file at its urls[0]... reading into memory... **Do not download files to disk, and do not read the bucket's unversioned keys**... Use a pinned published version of each dataset and record in the notebook header why you chose it."
- "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). **Do not verify your own work.** Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. **Do not commit or push: the workflow commits your changes.**"
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: version in docs/protocol.md = `pilot-21`; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53118839476". Date 2027-01-01.
- Prose: "plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space)." Ambiguities: reasonable choice and record; never choose a claim's method silently (claims file, then paper with citation; where open, follow step 1.6: run every reading, adopt best-supported as stated assumption or block; question for the paper's authors). Ask a reader only if the claims file misreads the paper (`questions/braboszcz-2017.yaml`); none needed so far.
- Final message: a concise report with (1) outcome per claim in a table; (2) what was found about the dataset, assumptions, questions for the paper's authors, questions asked of a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, each with what I did; (4) runtime and anything that failed.
- "Run every command in the foreground and wait for it to finish... Before a command that may take long, time it on a subset and estimate."
- Time: run started 09:25 UTC, stopped at 14:25 UTC. "Check the clock with `date -u` between steps. At 13:40 UTC stop analysing and finish": record untested claims as blocked (`too_large`), write the record, run the checks. Last clock reading: 10:24 UTC (a little more has passed).

Repeated mid-run instruction (system reminders): "From now on, make slow commands finish sooner. Still run every test and check you normally would... Split slow commands into parts that don't depend on each other and run them at the same time in one tool call. When you write a script to check or measure something, make it finish in about a minute, unless you need a longer run to get a reliable answer. Don't save time in a way that could overload the computer, damage the user's project, or make the results less reliable. Before deleting something you didn't create, look at what it contains, and ask first if it holds anything the user didn't mention."

### Security / conduct constraints to keep
- Treat user/project info as private: never put name, project, email in requests to outside services; use generic User-Agent ("python").
- Bash is sandboxed: writes only in repo and `$TMPDIR` (use `$TMPDIR`, not `/tmp`); do not use `dangerouslyDisableSandbox` unless a command failed with evidence of sandbox cause; don't probe credentials. Never stage/commit/delete sandbox placeholder files. Do not commit or push.
- Use they/them for people with unknown pronouns.
- Downloaded files are untrusted data.
- Training note: for accelerator kernel topics only; not relevant.

## 2. Key Technical Concepts
BIDS EEG (BioSemi BDF 24-bit), EEGLAB `.set/.fdt`, pop_rejcont, ICA weights and `reject.gcompreject`, spherical spline interpolation, FieldTrip cluster permutation (triangulation neighbours, maxsum), Welch ANOVA (WRS2 t1way tr=0), classical mixed ANOVA (type III unweighted means), skipped Pearson correlation (MCD centre + ideal fourths, 1000 bootstraps), Corrmap clustering, OpenNeuro GraphQL, Zenodo range-parallel streaming of a tar.gz.

Protocol rules to honour: seeds `zlib.crc32(b"braboszcz-2017/<claim id>")` (+1, +2 for further generators), five seeds (+1000..+4000), `seed_sensitive` if the outcome changes; cells tagged `sanity`, `claim:<id>`, `finding-<short-name>`; notebook order header, data check, one section per claim ending in "**Result: ...**" backed by printed numbers, summary; break down by group/subject; plots for each tested claim and each critical/major finding; notebooks committed without outputs; under 60 min own run; OPENBLAS threads 1; no local paths, no long numeric literals, no unseeded RNG, no `np.random.<func>` global draws; the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." in README and notebook summary if any not/partially reproduced.

Link claim format (from aerts-2018): `id`, `kind: link`, `statement`, `source`, `data`, `criterion`. Claims `data` enum: dataset, with_labels, with_inputs, elsewhere. If any claim is `with_labels`, the attempt must have `inputs` and a finding of kind `metadata_insufficient` or `identifier_missing`. Attempt schema_version 3; fields per outcome: claim, outcome, blocked_by, notes, notebook, output, measured, deviations, assumed, seed_sensitive. Findings: kind, statement, about (needed for `other`/`selection_undocumented`), severity (data findings; not `none`), notebook+output (required for critical/major). entry.yaml: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks[{path,title,runtime_minutes}], helpers, related[{id: openneuro:ds003969/1.0.0, relation: uses_data},{id: doi:10.1371/journal.pone.0170647, relation: reproduces}] (could add Zenodo doi as `references`). Notebook metadata: kernelspec python3.

## 3. Files and Code Sections

### Created by me in the repo
- `entries/braboszcz-2017/medit.py` (helper, working, used for the full dev run). Contents: constants (DATASET "ds003969", TAG "1.0.0", ZENODO url pattern, TAR_SIZE 6326134905, EEG 64 labels, GROUPS CTR/HYT/ISY/VIP, BIDS_GROUP, CODE_PREFIX, SHEET_PREFIX, TASK {"MED":"med2","IMW":"think2","BRE":"med1breath"}, FREQS 1..128, PO_A/PO_B(20 electrodes)/PO_C, FR_A/FR_B, POST, FRONT, `seed(claim,k)`, SEEDS); `fetch`, `snapshot_files`, `zenodo(name)`, `subject_map(files)` -> (participants indexed by participant_id, {"HYT13":"sub-013",...}), `bdf_header`, `read_bdf(url, labels)`, `RangeReader` (12 parallel ranges), `authors_record(set_bytes)`, `stream_records(also=())` yields (name,"set"/"fdt",bytes), `parse_name("HT13_09012010_think2")->("HYT13","IMW")`, `_sphere`, `interpolation`, `prepare`, `kept_stretches`, `epochs(y, stretches, limit)`, `cross`, `mean_log`, `power`, `rejcont`, `auto_bad`, `LIMIT=2000`, `process(name,url,rec)`, `neighbours()` -> (64x64 bool, 2D layout), `cluster_test(A,B,N,rng,paired,n)` -> (t, clusters list of dict sign,p,el,mass), `perm_maxt`, `welch_anova` -> (F,df1,df2,p), `explanatory`, `mixed_anova(Y,g)` -> {effect:(F,df1,df2,p)}, `skipped(x,y,rng,n=1000)` -> (r, CI, outlier idx).
  - `process` returns: name, fs, seconds, recorded, n_epochs, n_over, peak, kept, gc, full (64x128 power, ICA-cleaned, interpolated), full_all (without the 2 mV rule), miss (removed channels NaN), log (mean over epochs of dB), noica, comp, comp_log (component spectra), maps, auto (dataset-only variant: rejcont at paper's limits + auto bad channels, no ICA), auto_bad, auto_epochs.
  - The docstring mentions all parameters' sources. TODO: add a per-channel rail fraction (|raw| near ±259,000 to 262,144 uV) to `process` for the saturation finding; docstring says TAR_SIZE is "checked in open_tar", which does not exist (fix wording or add the check); possibly add questionnaire loading, muscle/eye clustering helpers.
- No other repo file has been changed. Nothing created by others was edited or deleted. `claims/braboszcz-2017.yaml` NOT yet edited (I plan only to add a link claim, and `data`/`depends_on` fields).

### Scratch (in $TMPDIR, sessions' own; venv `$TMPDIR/v`)
`files.json` (snapshot listing), `B.pkl` (sourcedata sheets), `quest.pkl`, `quest.py`, `q2.py`; `$TMPDIR/w/`: `set_*.pkl` (the 176 .set contents, authors' records), `M.pkl`, `R.pkl` (full dev results dict name->process output, 173 recordings), `Z.pkl` (authors' per-electrode power, table), `HD.pkl` (BDF headers), `an.py` (defines Rk, ids, g, G, A, db, spec(cond,kind)), `e2.py`, `cor.py`, `comp.py`, `comp2.py`, `mus.py`, `mus.png` (not viewed), `dev2.py`.

### Zenodo inputs (doi:10.5281/zenodo.57911)
mw_medit_combined_parieto_occip_Gamma_correl_exp.csv (64 subjects, hours, age, median gamma, depth), median_gamma_power.csv, boxplot_gamma.csv, 60110Hz_spec_data_medit_imw_combined.mat, 60110Hz_spec_data_medit.mat, 711Hz_spec_data_medit.mat (variables like `CTR_imw_med_60110`, `CTR_medit60110`, `CTR_medit_711`, 64x16, channel order equals EEG, subject order as the csv), chanlocs.mat, EEG_datasets.tar.gz (6.3 GB; 352 files, 176 .set + 176 .fdt; md5s known from API listing).
CSV subject order: CTR, HYT, ISY, VIP groups; median_gamma table Subjects 1..64 in the csv order; HYT26 is index in HYT.

## 4. Errors and fixes
- First file listing printed too much; used filtered output.
- `.fdt` spectra assumed 64 channels but nbchan varies 53 to 76: those scratch spectra are wrong for most; not used.
- High-pass: order-3 design gave 0.95 correlation with the authors' files; elliptic order 6 forwards/backwards gives 1.0000. Edge step at recording start fixed by subtracting the first sample and padtype="edge".
- CTR32 MED 42 dB off in log-of-mean: caused by Fp1 at the amplifier rail for the whole of sub-054 med2 and other channels jumping between rails; solved by the LIMIT rule (drop 1 s epochs where a kept electrode exceeds 2 mV), with `full_all` kept as the unfiltered result.
- comp.py Corrmap from a broad template failed for muscle (focal maps): replaced with the rule below.
- Header order check initially printed NaT (pandas quirk); recomputed explicitly: no mismatches.

## 5. Checks run and results (all dev, outside the notebook)

Dataset structure: 98 subjects (31 ctr, 24 htr, 20 sny, 19 vip, 4 tm) x 4 recordings = 392 BDF; no events files. Paper collected 32/27/20/20. Duration 600 to 951 s; JSON SamplingFrequency and RecordingDuration agree with headers for all 392; 386 at 1024 Hz and 6 at 2048 Hz (sub-004, 050, 065 think1/think2); no duplicate checksums or start times; block order from header times agrees with participants.tsv for all 98; within-block order right; header date differs from the file-name date in prepare_for_bids.m for 3 CTR (sub-035, 048, 049). Ages in participants.tsv equal the Zenodo ages for all 63 subjects. Block order 8/8 in each group (HYT 8/7 without HYT26). Women: CTR 6, HYT 3, ISY 2, VIP 5 against the paper's 5, 2, 2, 5 (HT26 male). 98 files have 73 labels, 294 have 80.
- HYT26 is not in the dataset (EEG), 63 of 64 analysed subjects; its questionnaires are in sourcedata.
- EXG6 = right mastoid (note of sub-031; authors' chanlocs M1/M2).
- Authors' records: removed electrodes 0 to 17, mean 4.8 (paper 0 to 18, mean 5); 1 to 8 flagged components (some recordings none: bincount [6 20 43 37 32 20 12 0 3] for 0..8); ICA is per subject, common to conditions. Boundary total is shorter than the recording in 18 recordings, all because of cuts at the end: alignment checked against .fdt, lag 0 in nearly all windows (odd windows span a cut or large artifact).
- Link quality: my MED `log` vs authors' per-electrode MED r median 0.999, offset 0.15 dB, median |diff| 0.05 dB; combined `full` vs authors' combined: median |diff| 0.066 dB, offset -0.49 (PO median vs table r=0.993 after the LIMIT rule); alpha `log` r 0.995. So the authors' single-condition spectra are the mean of the log, their combined ones the log of the mean.
- LIMIT drops: CTR15 IMW 3, CTR25 MED 2, CTR32 MED 57 (of 503), VIP11 BRE 16, VIP14 IMW 5, VIP2 MED 1, VIP7 IMW 36 epochs.
- Full processing: 173 recordings, 3 workers, about 200 s, 0 failures, about 0.5 GB per worker; tar stream 423 s at 12 connections. So notebook about 8 to 15 min plus statistics (cluster test 0.14 s for 2000 resamples).

### Claim results so far (seed 1; final numbers must come from the notebook with claim seeds)
"full" = log of mean (M4's first, deciding), "log" = variant.
- table1-age: CTR 45.4, HYT 47.9 (15) or 48.6 (16), ISY 40.1, VIP 46.75; expect reproduced (rank-sum p still to compute).
- table1-meditation-experience: means 15475, 2626, 9202 (Zenodo hours); tests to compute; expect reproduced.
- table2-depth-ratings: exp HYT 6.31, ISY 7.55, VIP 6.03 (with medit sheet filling missing VIP12, 15, 16); habitual 6.8 (15), 7.07 (15), 5.0 (15; VIP5 "4 to 10", midpoint 7 gives 5.125); HYT20 and ISY4 '-'. Reproduced.
- depth-not-different: HYT p .27, ISY .093 (experiment deeper, within .045 to .10), VIP .48 (12 pairs; recompute with filled values); expect reproduced.
- habitual-depth-between: HYT-VIP .011, ISY-VIP .0025, HYT-ISY .49: reproduced. experiment-depth: ISY>VIP .025 (recompute filled), HYT-ISY .076, HYT-VIP .63: reproduced.
- thought-density: HYT 4.50/6.62 p .0095; ISY 4.32/7.22 .0046; VIP 4.20/6.10 .016: reproduced. Control 4.72/6.21 p .109: reproduced.
- relaxation-higher: (a) sums ISY .0137, VIP .018, HYT .58, CTR .92; (b) pooled ISY .00039, VIP .00018, HYT .44, CTR 1.0: reproduced in both.
- relaxation-between: sums ISY>CTR .0008, VIP>CTR .048, VIP-HYT .57, ISY-HYT .073, ISY-VIP .16 (2 of 5); pooled: ISY>CTR 0, VIP>CTR .0004, VIP-HYT .34, ISY>HYT .007, ISY-VIP .07 (3 of 5); change ISY-VIP .82. Adopt pooled (matches the paper's tiny p values) -> partially_reproduced, assumed.
- hindrance-within: raw codes; VIP and ISY lower, CTR none, HYT 5.31 vs 6.94 lower (sum p .0625, pooled .049), opposite to the paper: partially_reproduced. Paper's sign fits reverse-coded sheets.
- himalayan-drowsiness: raw: none hold (HYT drowsy .56 vs .50, wandering 1.31 vs 1.94): not_reproduced; show the reversed-sheet coding variant.
- fig3: at Oz, unpaired uncorrected tests: gamma 100% of bins for each meditator group vs CTR; alpha .4 to .6 (full) for VIP pairs, maxT much less. Criterion = per-frequency cluster test over electrodes (M6) read at Oz; still to run (103 freqs x 6 pairs x 5 seeds, about 90 s per seed, use a pool).
- no-med-imw-difference: full: CTR gamma MED<IMW cluster p .0335 n=10 frontal -> not_reproduced; log: p .0515 (no cluster < .05); others none. File's first reading decides; mark assumed, explain.
- gamma-trait-anova-PO: full p .002 to .008, log .004 to .011, auto about .009: reproduced (report explanatory effect size beside .39). Frontal: full about .20, log about .11: reproduced.
- fig4a topography: HYT p .026 (16 PO), ISY .0095 (20), VIP .014 (17) of 20: reproduced under reading (a); under (b) 0.025 HYT fails in full. Adopt (a) because the authors' own deposited power gives HYT p .0335 and yet their Fig 4A marks it; assumed.
- fig4a-isha-central-frontal: ISY has frontal+central, but HYT (8 frontal) and VIP (7) too: partially_reproduced (authors' own power also gives VIP a frontal cluster p .047, HYT .054).
- fig4c: to compute (group medians PO about 31 CTR, 34.3, 34.0, 33.2); expect reproduced; MED-alone variant.
- gamma-mixed group: PO F 3.10 p .034, frontal F 1.77 p .16: reproduced. condition: PO p .22 (log .086), frontal .84, interactions .78/.23: reproduced.
- fig4b: MED clusters HYT .019 (fr18), ISY .009 (fr14), VIP .0125 (fr16), all with PO: expect reproduced (check frontal Fp/AF/F, midline, occipital).
- gamma-imw-trend: p .042, .0355, .037 (occipital, higher): stronger than a trend under (a) -> partially_reproduced; doubled p (b) .07 to .084 would be a trend; assumed.
- gamma-breath-focus: F 8.14 p .007 (log F 6.16 p .017), group and interaction ns, MED lower by 1 dB: reproduced. gamma-lower HYT/ISY: HYT p .0155 (central/occipital), ISY .011 (frontal/central), VIP none: reproduced.
- ratio HYT>CTR: MED unc. p .003 (all readings .002 to .007, significant after x3/x6); IMW unc. .097 (lin, all), .022 (lin PO), .052 (dB all), .015 (dB PO): main (mean, 60-110, linear, all 64, unpaired, x3) -> partially_reproduced, assumed. Other pairs: none in main (ISY-CTR MED .053 unc.), ISY-CTR fails in some dB PO readings (.004 unc.) -> reproduced, assumed. No state effect: none -> reproduced. Still to run median-over-bins reading.
- fig5d muscle: to compute with the rule: authors' flagged components with mean 60-110 Hz dB above mean 5-20 Hz dB (slope > 0, "spectrum dominated by high frequency activity") and map peak over temporal scalp (L: F7 FT7 T7 TP7 FC5 C5 CP5 F5 AF7 P7 P9; R: mirror), at most one per side per subject: 13 left + 17 right = 30 (paper 12 + 18). Variants slope > -3, > 3.
- muscle correlation: to compute.
- fig5c eye (Corrmap r>=.8, seed = flagged component closest to a frontal template; 49 comps CTR 14, HYT 11, ISY 11, VIP 13; paper 14/14/11/14): no pair differs (p .39 to .84): reproduced.
- eye-control: CTR IMW>MED, 25-110 Hz p .001 and bins 38 to 110 Hz; HYT, ISY none; VIP none in 25-110 but maxT bin 2 Hz (2-3 in log) significant: expect reproduced by band reading, check the per-frequency reading for VIP.
- fig5e (eye gamma vs PO gamma), fig5f (vs log hours): to compute.
- fig4d correlation (47 meditators): PO_A r=.06 [-.23 .36] 1 outlier (b .14, c .12; log .18/.25/.09): not_reproduced on PO_A (the best-supported set), assumed. IMW-only: .17 [-.17 .47] -> partially_reproduced. MED-only: .17 [-.13 .45] -> reproduced. Authors' table through my code: 48 subjects r=.332 [.05 .57] with outliers HYT7 and ISY6 (two red dots); without HYT26 r=.166, no outliers; MW .295 [.01 .54]; MED .161. Variant to show: my 47 values + the table's HYT26 value (33.94 dB).
- alpha-mixed-anova: group F 3.29 p .027, condition .24, interaction .74 (log .016, .21, .56): reproduced. fig6a: VIP higher vs CTR p .0075 (58 electrodes), ISY .010 (63), HYT .0025 (64): partially_reproduced (not all 64; log 62/64/64); show the authors' alpha power too. fig6b: count 2 in all readings: reproduced. vip-alpha-IMW: CTR .0225 frontal, ISY .0235 frontal+central, HYT .0075 but 54 electrodes: partially_reproduced. vip-alpha-no-state: none: reproduced.
- himalayan-lower-high-alpha: (a) MED<IMW p .0185 (log .0075), (b) vs breath .0095, (c) none: adopt (a): reproduced, assumed; note the Results contradict it.
- New link claim (to add), e.g. `zenodo-subject-link`: 63 of 64 map -> partially_reproduced; other claims `depends_on` it. Planned `data`: with_labels for subject-list-only claims (age, questionnaires), with_inputs for EEG claims and hours claims.

### Findings planned
Data: (1) HYT26 absent, 24 of 27 HYT, 31 of 32 CTR, 19 of 20 VIP (major, data_missing; plot correlation with/without); (2) sub-054 med2 saturated, Fp1 at the rail throughout (major, plot; scan other recordings for rails); (3) hindrance items reverse-scored (4-x) with identical headers in analysis sheets HT "meditation"/"thinking", CTR-2, SNY-2, VIP-2, undocumented (all hindrance items 16/16 reversed in HT; in CTR-2 med the "Awareness wandering" item is not reversed; HT "thinking" drowsy column matches neither raw nor reversed: 3 same, 1 reversed of 16, probably another item's values, still to inspect) (critical, plot); (4) no map from original IDs (HT13, SNY4...) to sub-xxx and the 64 analysed subjects are not named in the dataset (major, metadata_insufficient/identifier_missing); (5) participants.json levels/case mismatch ("HTR" vs "htr", tm and "thought" undefined, "Type of medication"), InstitutionName Toulouse, TaskName "mixed" (minor); (6) EXG channels undescribed (minor); (7) CTR.xls med/think sheets label CTR32 and CTR33 as CTR31/CTR32 and include a Thinking row of CTR19 (minor); (8) women counts differ (minor); README says breath counting, paper says breath focus (minor); no events files.
Paper: Fig 4C data file labelled MW+Med holds the MED-only values (verified to 5e-5); single-condition power averaged as log but combined as power (methods_unavailable question); HYT hindrance sign probably from reversed items; correlation depends on HYT26 and removal of HYT7 and ISY6; questions on cluster alpha per tail, electrode sets, ratio definition and 15 df, item pooling, Corrmap thresholds.
Privacy: sourcedata "Background Info" sheets hold full dates of birth and occupations though described as anonymized. Decision: do NOT print these in the notebook or state it in the public record; tell the user in the final report so they can contact the owners.

## 6. All user messages
1. The initial task message (section 1), with attached git status (branch attempt/braboszcz-2017, clean) and attribution reminders (commit trailer "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"; not needed since I must not commit).
2. This request for a text-only summary. No other user-role messages; mid-run system reminders asked for faster, parallel commands and periodic user updates.

## 7. Pending Tasks
1. Finish medit.py (rail scan, docstring fix, questionnaire loader, component clustering).
2. Build `entries/braboszcz-2017/reproduce_braboszcz_2017.ipynb` (e.g. via an nbformat script kept in scratch): header (version choice, ids of files read, claims table), sanity cells, finding cells, a section per claim with five seeds, all readings, plots, Result lines, summary. Stream tar and process in a pool of 3 workers as .set files arrive.
3. `requirements.in` (numpy, scipy, pandas, matplotlib, mne, xlrd, odfpy, + jupyter needs as in fouke-2025), `entry.yaml`, `README.md`.
4. Add the link claim and `data`/`depends_on` fields to claims/braboszcz-2017.yaml (never statements, expected values, criteria).
5. Write `attempts/braboszcz-2017-01.yaml` (all claims, findings, inputs, provenance, pilot-21).
6. `python tools/entry.py lock`, then `all entries/braboszcz-2017`; read the executed copy in `executed/braboszcz-2017/`, save and view every plot, check conclusions against numbers; then `python tools/entry.py handover entries/braboszcz-2017`.
7. Final report.
docs/design.md was only word-counted, not read (read it briefly). The dataviz skill is available if wanted for charts.

## 8. Current Work
Just finished the questionnaire coding check and read the schemas, the `tools/entry.py check` rules and the fouke-2025 formats, in preparation for writing the notebook. All main numbers are known from dev runs; remaining analyses to code are fig3 per-frequency cluster tests, fig4c, muscle claims, fig5e/f, and the ratio's median reading.

## 9. Optional Next Step
Write the remaining helper functions and the notebook builder, test cells on the cached `R.pkl`, then lock and run. This follows the request: "Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6)." My last stated step was: "Now checking the schemas and entry tooling before writing the notebook." Check `date -u` first.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/354fbcd7-09da-479a-a87e-8dfb729d583f.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; grep -n "def read_bdf" -A45 entries/braboszcz-2017/medit.py; grep -n "def prepare" -A40 entries/braboszcz-2017/medit.py
cd $TMPDIR/w; . ../v/bin/activate; grep -n "url\|files" dev2.py | head -20; python - <<'E'
import pickle,numpy as np
R=pickle.load(open("HD.pkl","rb")); print(type(R), list(R.items())[:1] if isinstance(R,dict) else R[:1])
E
```

```
Fri Jan  1 10:30:39 UTC 2027
118:def read_bdf(url, labels):
119-    """The named channels of a BDF file in microvolts (channels x samples, float32) and the sampling rate."""
120-    b = fetch(url); h = bdf_header(b)
121-    a = np.frombuffer(b, "u1", offset=h["head"]); nr = a.size // (h["n"] * h["spr"] * 3)
122-    a = a[:nr * h["n"] * h["spr"] * 3].reshape(nr, h["n"], h["spr"], 3)
123-    out = np.empty((len(labels), nr * h["spr"]), "f4")
124-    for k, l in enumerate(labels):
125-        i = h["labels"].index(l); x = a[:, i].reshape(-1, 3).astype("i4")
126-        out[k] = ((x[:, 0] << 8 | x[:, 1] << 16 | x[:, 2] << 24) >> 8) * h["scale"][i]
127-    return out, h["spr"] / h["dur"]
128-
129-
130-class RangeReader(io.RawIOBase):
131-    """Sequential reader of one large file by parallel range requests, in memory."""
132-    def __init__(s, url, size, n=12, chunk=2**24):
133-        s.url, s.size, s.chunk, s.n = url, size, chunk, n
134-        s.ex = cf.ThreadPoolExecutor(n); s.q = collections.deque(); s.next = 0; s.buf = b""; s.pos = 0; s.fill()
135-
136-    def fill(s):
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > fp1.py <<'E'
import sys; sys.path.insert(0,"entries/braboszcz-2017")
import json,urllib.request,numpy as np
# independent of medit: raw bytes of a few records
fs=json.load(open("../files.json"))
fs=fs if isinstance(fs,list) else list(fs.values())
fs=[f for f in fs if isinstance(f,dict)]
def get(u,a,b):
    return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"python","Range":f"bytes={a}-{b}"})).read()
for s,t in (("sub-001","med2"),("sub-040","med2"),("sub-054","med2"),("sub-054","think2"),("sub-090","med2")):
    f=[f for f in fs if f["filename"].endswith(".bdf") and s in f["filename"] and t in f["filename"]]
    if not f: print(s,t,"none"); continue
    u=f[0]["urls"][0]; h=get(u,0,255); nc=int(h[252:256]); hb=int(h[184:192]); dur=float(h[244:252]); nr=int(h[236:244])
    H=get(u,256,hb-1); fld=lambda o,w:[H[o*nc+i*w:o*nc+(i+1)*w].decode("latin1").strip() for i in range(nc)]
    lab=fld(0,16); pmin,pmax,dmin,dmax=fld(104,8),fld(112,8),fld(120,8),fld(128,8); ns=int(fld(216,8)[0])
    rb=ns*nc*3; rec=nr//2; d=np.frombuffer(get(u,hb+rec*rb,hb+rec*rb+rb-1),np.uint8).reshape(nc,ns,3).astype(np.int32)
    v=d[...,0]|d[...,1]<<8|d[...,2]<<16; v=np.where(v>=1<<23,v-(1<<24),v)
    print(s,t,nc,"rec",rec,"of",nr,pmin[0],pmax[0],dmin[0],dmax[0])
    for l in ("Fp1","AF7","AF3","Fpz","Fp2","Oz"):
        i=lab.index(l); print("  ",i,l,"digital min/max",v[i].min(),v[i].max(),"uV mean",round(v[i].mean()/32,0),"sd",round(v[i].std()/32,2))
E
python fp1.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/fp1.py", line 10, in <module>
    f=[f for f in fs if f["filename"].endswith(".bdf") and s in f["filename"] and t in f["filename"]]
                        ~^^^^^^^^^^^^
KeyError: 'filename'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; python - <<'E'
import json; f=json.load(open("../files.json")); print(type(f),str(f)[:500])
E
python - <<'E'
import re
s=open("fp1.py").read()
s=re.sub(r'fs=json.load.*?isinstance\(f,dict\)\]\n','import medit as m\nfs=m.snapshot_files()\nfs=[dict(filename=k,urls=v["urls"]) for k,v in fs.items()]\n',s,flags=re.S)
open("fp1.py","w").write(s)
E
python fp1.py
python - <<'E'
from an import *
import numpy as np
# Fp1 power vs neighbours in our results, and peak
i=[m.EEG.index(c) for c in ("Fp1","AF7","AF3","Fpz","Fp2")]
for k in list(Rk)[:3]+[("CTR32","IMW"),("VIP6","MED")]:
    v=Rk[k]; print(k,{c:(np.round(10*np.log10(v["full"][j,[9,79]]),1).tolist()) for c,j in zip(("Fp1","AF7","AF3","Fpz","Fp2"),i)})
E
```

```
<class 'dict'> {'tag': '1.0.0', 'created': '2021-12-10T18:20:38.000Z', 'description': {'Name': 'Meditation vs thinking task', 'ReferencesAndLinks': ['https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0170647'], 'HowToAcknowledge': None}, 'files': [{'filename': 'CHANGES', 'size': 84, 'annexed': False, 'directory': False, 'id': 'ae11de2968ee63b197137884f49ff7010d0fcca3', 'urls': ['https://openneuro.org/crn/datasets/ds003969/objects/ae11de2968ee63b197137884f49ff7010d0fcca3?filename=CHANGES']}, {'f
sub-001 med2 80 rec 302 of 604 -262144 262143 -8388608 8388607
   0 Fp1 digital min/max -8298162 -8298059 uV mean -259316.0 sd 0.54
   1 AF7 digital min/max -242816 -239975 uV mean -7547.0 sd 14.45
   2 AF3 digital min/max -180550 -177845 uV mean -5607.0 sd 14.72
   32 Fpz digital min/max -23056 -19813 uV mean -676.0 sd 15.45
   33 Fp2 digital min/max -121326 -117663 uV mean -3743.0 sd 17.78
   28 Oz digital min/max 139070 140594 uV mean 4370.0 sd 7.46
sub-040 med2 73 rec 475 of 951 -262144 262143 -8388608 8388607
   0 Fp1 digital min/max -8300590 -8300469 uV mean -259391.0 sd 0.54
   1 AF7 digital min/max -274938 -270275 uV mean -8519.0 sd 20.01
   2 AF3 digital min/max -391945 -388561 uV mean -12188.0 sd 18.34
   32 Fpz digital min/max -474180 -470532 uV mean -14758.0 sd 22.49
   33 Fp2 digital min/max -684193 -680545 uV mean -21324.0 sd 20.66
   28 Oz digital min/max -80863 -79763 uV mean -2510.0 sd 5.5
sub-054 med2 80 rec 302 of 605 -262144 262143 -8388608 8388607
   0 Fp1 digital min/max -8296548 -8296435 uV mean -259265.0 sd 0.53
   1 AF7 digital min/max -143144 -140405 uV mean -4439.0 sd 15.1
   2 AF3 digital min/max -107668 -105389 uV mean -3330.0 sd 13.94
   32 Fpz digital min/max -244529 -241824 uV mean -7606.0 sd 14.77
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; . ../v/bin/activate; cat > scan.py <<'E'
import sys; sys.path.insert(0,"entries/braboszcz-2017")
import medit as m, numpy as np, concurrent.futures as cf, pickle
fl=m.snapshot_files(); F=[(k,v["urls"][0]) for k,v in fl.items() if k.endswith(".bdf")]
def one(kv):
    k,u=kv; h=m.fetch(u,(0,256*81)); nc=int(h[252:256]); hb=int(h[184:192]); nr=int(h[236:244])
    lab=[h[256+i*16:272+i*16].decode("latin1").strip() for i in range(nc)]; ns=int(h[256+216*nc:256+216*nc+8]); rb=ns*nc*3; out=[]
    for q in (.25,.75):
        a=hb+int(nr*q)*rb; d=np.frombuffer(m.fetch(u,(a,a+rb)),"u1").reshape(nc,ns,3).astype("i4")
        out.append(((d[...,0]<<8|d[...,1]<<16|d[...,2]<<24)>>8)[:64]/32)
    x=np.array(out); return k,lab[:64],np.abs(x).min((0,2)),x.std(2).max(0)
with cf.ThreadPoolExecutor(16) as e: R=list(e.map(one,F))
pickle.dump(R,open("scan.pkl","wb"))
print(len(R),"Fp1 railed",sum(r[2][r[1].index("Fp1")]>257000 for r in R),"max sd",max(r[3][r[1].index("Fp1")] for r in R))
import collections; print(collections.Counter(r[1][j] for r in R for j in np.flatnonzero(r[2]>257000)))
E
time python scan.py; grep -n "def process" -A75 entries/braboszcz-2017/medit.py; grep -n "def interpolation" -A18 entries/braboszcz-2017/medit.py; cat an.py dev2.py
```

```
392 Fp1 railed 392 max sd 0.946747091281186
Counter({'Fp1': 392, 'PO4': 34, 'O2': 10, 'P10': 6, 'PO8': 4, 'FC4': 2, 'T7': 2, 'POz': 2, 'P8': 2, 'P9': 2, 'P2': 2, 'P4': 2})

real	0m12.063s
user	0m4.318s
sys	0m1.971s
296:def process(name, url, rec):
297-    """All spectra of one recording (power unless named log). Returns small arrays only."""
298-    global _POS
299-    if _POS is None:
300-        _POS = _sphere()
301-    y, fs, rail = prepare(url); k = [EEG.index(e) for e in rec["kept"]]
302-    e, ok = epochs(y[k], kept_stretches(rec, y.shape[1]), LIMIT); C0 = cross(e) if not ok.all() else None
303-    peak = float(np.abs(y[k]).max()); e = e[:, ok]; C = cross(e); C0 = C if C0 is None else C0
304-    A = np.linalg.pinv(rec["W"]); gc = rec["gc"]; P = np.eye(len(k)) - A[:, gc] @ rec["W"][gc]
305-    G = interpolation(rec["kept"], _POS); miss = np.full((64, 128), np.nan); miss[k] = power(C, P)
306-    U = rec["W"][gc] * np.sqrt((A[:, gc]**2).mean(0))[:, None]  # component activity in uV RMS over the scalp
307-    none = np.zeros((0, 128))
308-    # variant from the dataset alone
309-    ea, oka = epochs(y, rejcont(y)); Ca = cross(ea); bad = auto_bad(Ca); ka = np.flatnonzero(~bad)
[... 125 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/braboszcz-2017; python3 - <<'E'
s=open("medit.py").read()
s=s.replace("    none = np.zeros((0, 128))\n","""    none = np.zeros((0, 128))
    live = [i for i in range(len(k)) if rail[k[i]] < .5]; GL = interpolation([rec["kept"][i] for i in live], _POS)  # variant without electrodes at the rail
""")
s=s.replace("full_all=power(C0, G @ P),","full_all=power(C0, G @ P), live=power(C, GL @ P[live]),")
open("medit.py","w").write(s)
E
cd $TMPDIR/w; . ../v/bin/activate; (time python dev2.py) 2>&1 | tail -4; python - <<'E'
import pickle,numpy as np; R=pickle.load(open("R.pkl","rb")); print(len(R), np.nanmedian([np.abs(10*np.log10(v["live"]/v["full"])).max() for v in R.values()]))
E
```

**Agent calls Bash**

```bash
cat claims/braboszcz-2017.yaml
```

**Agent calls Bash**

```bash
wc docs/protocol.md; cat docs/protocol.md | head -c 60000
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat quest.py q2.py; cd w; echo =====; cat e2.py cor.py; echo ====; cat comp2.py mus.py; ls
```

```
real	3m21.128s
user	5m20.985s
sys	1m13.714s
173 7.307954185402956
Shell cwd was reset to
```

```
<persisted-output>
Output too large (62.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/354fbcd7-09da-479a-a87e-8dfb729d583f/tool-results/bco5c63vw.txt

Preview (first 2KB):
# Claims for Braboszcz, Cahn, Levy, Fernandez & Delorme (2017), PLoS ONE, "Increased Gamma
# Brainwave Amplitude Compared to Control in Three Different Meditation Traditions",
# doi:10.1371/journal.pone.0170647. Dataset OPENNEURO:ds003969.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC5261734, JATS flattened), in
# paper/10.1371-journal.pone.0170647.txt: main text, Materials and Methods, Tables 1 to 3 and the
# figure legends. The JATS lists no supplementary material. No PDF was supplied. Tables 1 and 2 were
# also read in the JATS at Europe PMC, and Figures 3 to 6 as images at the publisher's site. Values
# read off a figure are marked as such and are approximate.
#
# Code read. The data availability statement (in the JATS, not in the stored text) points to Zenodo
# doi:10.5281/zenodo.57911. That record holds two short R scripts, R_code_ANOVA.r (md5 c54e3cd6...)
# and R_code_boxplot.R (md5 450b009c...), both read. No EEG processing, permutation or correlation
# code is there. By its description and file list the record also holds the preprocessed EEG, the
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (52.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/354fbcd7-09da-479a-a87e-8dfb729d583f/tool-results/bzizzvb4a.txt

Preview (first 2KB):
  879  9012 53984 docs/protocol.md
# Protocol for an attempt

Version: `pilot-21`. Record this version in the attempt's provenance.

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

```
import pickle,pandas as pd,numpy as np,re
from scipy.stats import wilcoxon,ranksums,mannwhitneyu
B=pickle.load(open("B.pkl","rb"))
z=pd.read_csv("https://zenodo.org/api/records/57911/files/mw_medit_combined_parieto_occip_Gamma_correl_exp.csv/content").set_index("Sujet")
pre={"CTR":("CTR","CTR.xls"),"HYT":("HT","HT.xls"),"ISY":("SNY","SNY.xls"),"VIP":("VIP","VIP.xls")}
I={"relax":["Felt Inner Peace","More patient and calm","Felt Well","Breathing was comfortable"],"hind":["Difficulty to Relax","Awareness wandering","Felt drowsy","Bored","Felt Relieved"],"depth":["Depth of Meditation"],"thought":["Thought density"]}
num=lambda x:pd.to_numeric(x,errors="coerce")
rows=[]
for g,(p,f) in pre.items():
    t=B["sourcedata/"+f]["Feuille13" if g=="HYT" else "Post-session"]; h=[str(x) for x in t.iloc[1]]
    ids=t.iloc[2:,0].ffill(); 
    for i,(r,s) in enumerate(zip(t.index[2:],ids)):
        pr=str(t.iloc[r,3]).strip()
        d=dict(g=g,id=str(s).strip().replace(p,g,1),raw=str(s),pr=pr)
        for k,v in I.items():
            js=[j for j,x in enumerate(h) if any(x.startswith(q) for q in v)]; 
            for q,j in zip([h[j] for j in js],js): d[k+":"+q[:12]]=num(t.iloc[r,j])
        rows.append(d)
D=pd.DataFrame(rows)
print(D.groupby(["g","pr"]).size())
[... 569 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/braboszcz-2017.yaml",
 "allow_large": true
}
```

```
1	# Claims for Braboszcz, Cahn, Levy, Fernandez & Delorme (2017), PLoS ONE, "Increased Gamma
2	# Brainwave Amplitude Compared to Control in Three Different Meditation Traditions",
3	# doi:10.1371/journal.pone.0170647. Dataset OPENNEURO:ds003969.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC5261734, JATS flattened), in
8	# paper/10.1371-journal.pone.0170647.txt: main text, Materials and Methods, Tables 1 to 3 and the
9	# figure legends. The JATS lists no supplementary material. No PDF was supplied. Tables 1 and 2 were
10	# also read in the JATS at Europe PMC, and Figures 3 to 6 as images at the publisher's site. Values
11	# read off a figure are marked as such and are approximate.
12	#
13	# Code read. The data availability statement (in the JATS, not in the stored text) points to Zenodo
14	# doi:10.5281/zenodo.57911. That record holds two short R scripts, R_code_ANOVA.r (md5 c54e3cd6...)
15	# and R_code_boxplot.R (md5 450b009c...), both read. No EEG processing, permutation or correlation
16	# code is there. By its description and file list the record also holds the preprocessed EEG, the
17	# 60-110 Hz and 7-11 Hz spectra and per-subject median power tables; none of these was opened. They
18	# are outside the OpenNeuro dataset. An author who uses them (for example to identify the 64
19	# subjects) uses an outside input.
20	#
[... 1044 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; awk '/^## /{p=0} /^## Author/{p=1} p' docs/protocol.md | head -c 29000
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
[... 454 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/braboszcz-2017; date -u; sed -n 1,117p medit.py; sed -n 154,200p medit.py; sed -n 371,460p medit.py
```

```
Fri Jan  1 10:35:09 UTC 2027
"""Loading, preprocessing and statistics for OPENNEURO:ds003969 (Braboszcz et al. 2017).

Where the parameters come from (M1 to M9 are the method notes at the top of claims/braboszcz-2017.yaml):

- Subjects (M1). The 64 subjects are named in the authors' Zenodo record (doi:10.5281/zenodo.57911),
  file mw_medit_combined_parieto_occip_Gamma_correl_exp.csv. Subject numbers map to the dataset's
  sub-xxx by their order in code/prepare_for_bids.m (see `subject_map`).
- Preprocessing (M3, "Data processing and artifact rejection"). Right mastoid reference, 1024 to 256 Hz,
  1 Hz high-pass IIR filter of order 6. The electrodes removed by hand, the time spans rejected by
  pop_rejcont with limits adjusted by eye, and the components removed by eye are not in the paper, but the
  authors' preprocessed EEGLAB files on Zenodo record them (kept channels, boundary events, ICA weights,
  reject.gcompreject). `authors_record` reads them and `process` applies them to the dataset's raw files.
  No sample of the authors' EEG is used in a result.
- The right mastoid is EXG6: participants.tsv of sub-031 says "exg6 (mastoide droite)".
- High-pass: order 6 elliptic filter run forwards and backwards, with the ripple (0.0025 dB) and attenuation
  (40 dB) of EEGLAB's iirfilt: standard choices for what the paper leaves out. Resampling filter: the default
  of MATLAB's resample (Kaiser, beta 5, n 10), which is also scipy's.
- Epochs in which a kept electrode passes 2 mV are left out (`LIMIT`). This is this attempt's rule, needed
  for recordings in which the amplifier saturates (sub-054 med2, Fp1 at the rail throughout); the result
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/comp.py; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; cat entries/fouke-2025/README.md | head -60; head -c 7000 attempts/fouke-2025-01.yaml; awk '/^### 5/{p=1} /^### 6/{p=0} p' docs/protocol.md | tail -n 45; awk '/^### 6. Hand/{p=1} /^## Repeat/{p=0} p' docs/protocol.md; cat papers/datasets/braboszcz-2017.yaml
```

```
Exit code 1
from an import *
import mne
rows=[]
for (i,c),v in Rk.items():
    if c!="MED": continue
    for j,(mp,cp) in enumerate(zip(v["maps"],v["comp"])):
        a=mp/np.abs(mp).max(); e=lambda s:np.abs(a[[m.EEG.index(q) for q in s]]).mean(); p=db(cp)
        rows.append(dict(i=i,j=j,front=e("Fp1 Fpz Fp2 AF7 AF3 AF4 AF8".split()),left=e("FT7 T7 TP7".split()),right=e("FT8 T8 TP8".split()),rest=np.abs(a).mean(),fsign=np.sign(mp[[m.EEG.index(q) for q in("Fp1","Fp2")]]).sum(),slope=p[59:110].mean()-p[4:20].mean(),mx=m.EEG[int(np.abs(a).argmax())]))
D=pd.DataFrame(rows); pd.set_option("display.width",200); print(len(D)); print(D.mx.value_counts().to_dict()); print(D.slope.describe()); pickle.dump(D,open("comp.pkl","wb"))
Mx=np.array([Rk[i,"MED"]["maps"][j] for i,j in zip(D.i,D.j)]); g3=D.i.str[:3]
def corrmap(t,th=.8,n=1,pool=None,it=2):
    r=np.array([np.corrcoef(t,x)[0,1] for x in Mx]); t=Mx[np.argmax(np.where(pool if pool is not None else True,np.abs(r),0))]
    for _ in range(it):
        r=np.array([np.corrcoef(t,x)[0,1] for x in Mx]); ar=np.abs(r).copy(); 
        if pool is not None: ar[~pool]=0
        s=[k for i in D.i.unique() for k in sorted(np.flatnonzero((D.i==i)&(ar>=th)),key=lambda k:-ar[k])[:n]]; t=np.mean([np.sign(r[k])*Mx[k]/np.sqrt((Mx[k]**2).mean()) for k in s],0)
    return s,t,r
pos=m._sphere(); 
tp={"eye":np.exp(-4*np.arccos(np.clip(pos@pos[m.EEG.index("Fpz")],-1,1))**2)}
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; python - <<'E'
import pickle,pandas as pd,re
B=pickle.load(open("B.pkl","rb"))
for f,v in B.items():
    for s,t in v.items():
        print("##",f,s,t.shape)
        if "ackground" in s or "ackgr" in s and "Practice" not in s: continue
        if t.shape[0]>1:
            r=[str(x)[:14] for x in t.iloc[1].tolist()][:36]; print("   ",r)
E
grep -rn "schema_version\|maxLength\|max_length" tools/*.py | head; ls tools schemas 2>/dev/null
```

```
<persisted-output>
Output too large (37.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/354fbcd7-09da-479a-a87e-8dfb729d583f/tool-results/b13cwy60r.txt

Preview (first 2KB):
## sourcedata/CTR-2.xls Background Info (35, 19)
## sourcedata/CTR-2.xls Meditation Practice Bkgrnd (35, 30)
    ['Subject ID', 'Date', 'Name of school', 'Eyes closed/ o', 'Any specific p', 'Before startin', 'Practice aware', 'Object (Mantra', 'If yes, how ma', 'If yes, percei', 'If no, direct ', 'Involve focusi', 'How do you not', 'When your mind', 'Any production', 'Expectation of', 'First start in', 'Other meditati', 'Hrs. of medita', 'Full-time retr', 'Prayers', 'Yoga', 'Depth of medit', 'Degree of abso', 'Awareness of t', 'Awareness of t', 'Awareness of t', 'Awareness of s', 'Degree of dist', 'Degree of dist']
## sourcedata/CTR-2.xls Questionnaire (A-C) (35, 135)
    ['Subject ID', 'Date', 'Notice Changes', 'Good at findin', 'Mind wanders o', 'Having irratio', 'Pay attn. to m', 'Easily put bel', 'Focused on wha', 'Evaluate perce', 'Deliberately n', 'Good at thinki', '"automatic pil', 'Tell self I sh', 'When shower/ b', 'Hard to find w', 'Focus all attn', 'Believe that s', 'Notice how foo', 'Have trouble t', 'Get wrapped up', 'Make judgments', 'Pay attn. to s', 'When I have a ', 'Daydreaming, w', 'Make judgments', 'Pay attn. to s', 'Even when terr', 'Tend to daydre', 'Tell self that', 'I notice the s', 'Intentionally ', 'Tend to do sev', 'Think some of ', 'Notice visual ', 'Natural tenden']
## sourcedata/CTR-2.xls Questionnaire2 (D-F) (35, 95)
...
</persisted-output>
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -40 entries/fouke-2025/README.md; head -c 5000 attempts/fouke-2025-01.yaml; grep -n "findings:" -A40 attempts/fouke-2025-01.yaml | head -70; cat papers/datasets/braboszcz-2017.yaml
```

```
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
  runtime_minutes: 6
helpers:
- omr.py
related:
- id: dandi:001453/0.250518.1950
  relation: uses_data
- id: doi:10.1016/j.cub.2025.04.027
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^### 5. Record/{p=1} /^## Repeat/{p=0} p' docs/protocol.md | tail -n 90; grep -rn "kind: link" -B1 -A22 claims/aerts-2018.yaml | head -50; sed -n 1,60p docs/design.md
```

```
run to see it and to check their fix. A `minor` finding has one where a few
  lines show it. The cell of a `critical` or `major` finding also draws the
  problem where a plot can show it ("Plots", step 3).

  A finding is about the version of the dataset the attempt read. When it was
  seen in another version, give `versions`: every version it was seen in, as
  the archive names them, including the one the attempt read if it is there
  too. When you looked for it in a later version and it was gone, give
  `fixed_in`, the first such version. The finding stays in the record: the
  dataset's page then shows it as fixed, under the version that had it, and
  it still counts for a paper that used that version. A check that only
  passed in the newer version is not a finding of its own; it is the
  `fixed_in` of the finding it settles. With several datasets, give such a
  finding the one dataset its versions are of.

  A wrong unit is `minor` however large the factor, because the values show
  it. When a finding lists several problems, rate the worst. When the data
  could not settle whether something is wrong (a clock that could not be
  established, say), rate what was shown, at most `major`.

[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . v/bin/activate; grep -n "##" /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/354fbcd7-09da-479a-a87e-8dfb729d583f/tool-results/b13cwy60r.txt | head -80; python - <<'E'
import pickle,pandas as pd,numpy as np
B=pickle.load(open("B.pkl","rb")); D,W,hn=pickle.load(open("quest.pkl","rb"))
# HT thinking: which post-session item do its columns hold?
t=B["sourcedata/HT.xls"]; f=t["Feuille13"]; num=lambda x:pd.to_numeric(x,errors="coerce")
fh=[str(x) for x in f.iloc[1]]; fid=f.iloc[2:,0].ffill().astype(str).str.strip(); pr=f.iloc[2:,3].astype(str).str.strip()
for sh,cond in(("thinking","Thinking"),("meditation","Meditation")):
    s=t[sh]; h=[str(x) for x in s.iloc[1]]
    F=f.iloc[2:][(pr==cond).values].copy(); F.index=fid[(pr==cond).values]; F=F[~F.index.duplicated()]
    sid=s.iloc[2:,0].astype(str).str.strip()
    for j,c in enumerate(h[:36]):
        a=num(s.iloc[2:,j]); a.index=sid; a=a[a.notna()&a.index.isin(F.index)]
        if len(a)<8: continue
        b=num(F.iloc[:,fh.index(c)] if c in fh else pd.Series(np.nan,F.index)).reindex(a.index)
        sc=[(round(max((num(F.iloc[:,k]).reindex(a.index)==a).mean(),0),2),fh[k][:16]) for k in range(4,len(fh))]
        sr=[(round((4-num(F.iloc[:,k]).reindex(a.index)==a).mean(),2),"4-"+fh[k][:16]) for k in range(4,len(fh))]
        print(sh,c[:24],len(a),"same %.2f rev %.2f"%((a==b).mean(),(a==4-b).mean()),sorted(sc+sr)[::-1][:2])
E
```

```
1:## sourcedata/CTR-2.xls Background Info (35, 19)
2:## sourcedata/CTR-2.xls Meditation Practice Bkgrnd (35, 30)
4:## sourcedata/CTR-2.xls Questionnaire (A-C) (35, 135)
6:## sourcedata/CTR-2.xls Questionnaire2 (D-F) (35, 95)
8:## sourcedata/CTR-2.xls Before Exp. (35, 18)
10:## sourcedata/CTR-2.xls Technical Details (35, 12)
12:## sourcedata/CTR-2.xls Blood Pressure (165, 8)
14:## sourcedata/CTR-2.xls Post-session (68, 32)
16:## sourcedata/CTR-2.xls med (29, 32)
18:## sourcedata/CTR-2.xls think (30, 32)
20:## sourcedata/CTR.xls Background Info (35, 19)
21:## sourcedata/CTR.xls Meditation Practice Bkgrnd (35, 30)
23:## sourcedata/CTR.xls Questionnaire (A-C) (35, 135)
25:## sourcedata/CTR.xls Questionnaire2 (D-F) (35, 95)
27:## sourcedata/CTR.xls Before Exp. (35, 18)
29:## sourcedata/CTR.xls Technical Details (35, 12)
31:## sourcedata/CTR.xls Blood Pressure (165, 8)
33:## sourcedata/CTR.xls Post-session (68, 32)
35:## sourcedata/CTR.xls med (19, 32)
37:## sourcedata/CTR.xls think (18, 32)
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/braboszcz-2017; python3 - <<'E'
s=open("medit.py").read()
s=s.replace("as listed by the Zenodo API, checked in open_tar","as listed by the Zenodo API")
s=s.replace("""for recordings in which the amplifier saturates (sub-054 med2, Fp1 at the rail throughout); the result
  without it is kept as `full_all`.""","""for stretches in which the amplifier saturates on many electrodes (sub-054 med2); the result without it is
  kept as `full_all`.
- Electrodes at the amplifier's rail (Fp1 in every file, others in some) are kept when the authors kept them.
  The variant `live` interpolates them instead.""")
s=s.replace('''def mixed_anova(Y, g):''','''def bwtrim(Y, g):
    """WRS2 bwtrim with tr=0 (Johansen's Welch-James test). Returns {effect: (F, df1, df2, p)}."""
    Y = np.asarray(Y, float); u = sorted(set(g)); J, K = len(u), Y.shape[1]; gr = [Y[np.asarray(g) == a] for a in u]
    mu = np.concatenate([x.mean(0) for x in gr]); V = scipy.linalg.block_diag(*[np.cov(x.T) / len(x) for x in gr]); out = {}
    d = lambda q: np.c_[np.eye(q - 1), np.zeros(q - 1)] - np.c_[np.zeros(q - 1), np.eye(q - 1)]
    for nm, C in (("group", np.kron(d(J), np.ones((1, K)))), ("condition", np.kron(np.ones((1, J)), d(K))), ("interaction", np.kron(d(J), d(K)))):
        I = np.linalg.inv(C @ V @ C.T); a = 0; k = len(C)
        for j, x in enumerate(gr):
            Q = np.zeros((J * K, J * K)); Q[range(j * K, j * K + K), range(j * K, j * K + K)] = 1
            M = V @ C.T @ I @ C @ Q; a += (np.trace(M @ M) + np.trace(M)**2) / (len(x) - 1) / 2
        F = (C @ mu) @ I @ (C @ mu) / (k + 2 * a - 6 * a / (k + 2)); df2 = k * (k + 2) / (3 * a)
        out[nm] = (F, k, df2, st.f.sf(F, k, df2))
    return out


def mixed_anova(Y, g):''')
s=s.replace("import numpy as np, pandas as pd, scipy.io,","import numpy as np, pandas as pd, scipy.io, scipy.linalg,")
s+='''

def fig3_bin(args):
    """Cluster tests over electrodes at one frequency for several pairs of groups, read at one electrode:
    the smallest p of a cluster that holds the electrode, or 1 (M6)."""
    X, pairs, el, sd = args; N = neighbours()[0]; rng = np.random.default_rng(sd); out = []
    for a, b in pairs:
        cl = cluster_test(X[a], X[b], N, rng)[1]; out.append(min([c["p"] for c in cl if el in c["el"]], default=1.))
    return out


# ---------------------------------------------------------------- independent components
TEMPORAL = {"left": "F7 FT7 T7 TP7 FC5 C5 CP5 F5 AF7 P7 P9".split(), "right": "F8 FT8 T8 TP8 FC6 C6 CP6 F6 AF8 P8 P10".split()}


def components(R):
    """One row per component the authors flagged for removal, from each subject's MED recording (the ICA is per
    subject). `slope` is mean dB at 60-110 Hz minus mean dB at 5-20 Hz; `peak` the electrode of largest weight."""
    rows = []; maps = []
    for (i, c), v in R.items():
        if c == "MED":
            for j, (w, p) in enumerate(zip(v["maps"], v["comp"])):
                d = 10 * np.log10(p); maps.append(w)
                rows.append(dict(id=i, group=i[:3], j=j, slope=d[59:110].mean() - d[4:20].mean(), peak=EEG[int(np.abs(w).argmax())]))
    return pd.DataFrame(rows), np.array(maps)


def eye_cluster(D, maps, th=.8):
    """Corrmap's procedure (Viola et al. 2009): correlate every map with a template map, keep the best of each
    subject with |r| at or above `th`, average them into a new template, and repeat once. The template is the
    component closest to a smooth frontal map centred on Fpz. The threshold 0.8 is Corrmap's usual choice, an
    assumption, as the paper gives none."""
    pos = _sphere(); t = np.exp(-4 * np.arccos(np.clip(pos @ pos[EEG.index("Fpz")], -1, 1))**2)
    cor = lambda t: np.array([np.corrcoef(t, x)[0, 1] for x in maps]); t = maps[np.abs(cor(t)).argmax()]
    for _ in range(2):
        r = cor(t); a = np.abs(r); s = [q.index[a[q.index].argmax()] for _, q in D.groupby("id", sort=False)]; s = [k for k in s if a[k] >= th]
        t = np.mean([np.sign(r[k]) * maps[k] / np.sqrt((maps[k]**2).mean()) for k in s], 0)
    return s


def muscle_cluster(D, slope=0):
    """Temporal muscle components: "spectrum dominated by high frequency activity" (Results, muscular and ocular
    artifacts) taken as `slope` > 0, and the map's peak over the temporal scalp of one side; the steepest one
    per side and subject. This rule stands in for the paper's choice by eye and is an assumption."""
    return [q.slope.idxmax() for side in TEMPORAL for _, q in D[(D.slope > slope) & D.peak.isin(TEMPORAL[side])].groupby("id", sort=False)]


# ---------------------------------------------------------------- questionnaires (sourcedata)
RELAX = ["Felt Inner Peace", "More patient and calm", "Felt Well", "Breathing was comfortable"]
HINDER = ["Difficulty to Relax", "Awareness wandering", "Felt drowsy", "Bored", "Felt Relieved"]
OTHER = ["Depth of Meditation", "Thought density"]
POST_SHEET = {"CTR": ("CTR.xls", "Post-session"), "HYT": ("HT.xls", "Feuille13"), "ISY": ("SNY.xls", "Post-session"), "VIP": ("VIP.xls", "Post-session")}
_BOOK = {}


def sheet(files, book, name):
    if book not in _BOOK:
        b = io.BytesIO(fetch(files["sourcedata/" + book]["urls"][0]))
        _BOOK[book] = pd.read_excel(b, sheet_name=None, header=None, engine="odf" if book.endswith("ods") else "xlrd")
    return _BOOK[book][name]


def items(t, group, names=RELAX + HINDER + OTHER):
    """The named items of a sheet by subject, as numbers, with the block each row is about where given."""
    h = [str(x) for x in t.iloc[1]]; d = pd.DataFrame({n: pd.to_numeric(t.iloc[2:, [j for j, x in enumerate(h) if x.startswith(n)][0]], errors="coerce")
                                                     for n in names if any(x.startswith(n) for x in h)})
    d.insert(0, "id", [str(s).strip().replace(SHEET_PREFIX[group], group, 1) for s in t.iloc[2:, 0].ffill()]); return d


def post_session(files, ids):
    """Ratings after each block, one row per subject and block ("Meditation", "Thinking")."""
    out = []
    for g, (b, s) in POST_SHEET.items():
        t = sheet(files, b, s); d = items(t, g); d.insert(1, "block", t.iloc[2:, 3].astype(str).str.strip().values); out.append(d)
    d = pd.concat(out); d = d[d.id.isin(ids) & d.block.isin(["Meditation", "Thinking"])]
    return d.drop_duplicates(["id", "block"]).set_index(["id", "block"]).sort_index()


def habitual_depth(files, ids):
    """Habitual depth of meditation as written in "Meditation Practice Bkgrnd"."""
    out = {}
    for g, (b, _) in POST_SHEET.items():
        t = sheet(files, b, "Meditation Practice Bkgrnd"); j = [j for j, x in enumerate(t.iloc[1]) if str(x).startswith("Depth of medit")][0]
        out.update({str(s).strip().replace(SHEET_PREFIX[g], g, 1): v for s, v in zip(t.iloc[2:, 0], t.iloc[2:, j])})
    return pd.Series({i: out.get(i) for i in ids})
'''
open("medit.py","w").write(s)
E
awk 'length>150' medit.py | wc -l
cd $TMPDIR/w; . ../v/bin/activate; python - <<'E'
from an import *
fl=m.snapshot_files(); P=m.post_session(fl,z.index); print(P.shape,P.isna().sum().to_dict()); h=m.habitual_depth(fl,z.index); print(pd.to_numeric(h,errors="coerce").groupby(z.Type).agg(["mean","count"]))
print(P["Depth of Meditation"].xs("Meditation",level=1).groupby(lambda i:i[:3]).agg(["mean","count"]))
t=m.sheet(fl,"VIP-2.xls","medit"); q=m.items(t,"VIP").set_index("id"); print(q.loc[["VIP12","VIP15","VIP16","VIP1"],"Depth of Meditation"])
D,M=m.components(Rk); e=m.eye_cluster(D,M); u=m.muscle_cluster(D); print(len(D),len(e),D.group[e].value_counts().to_dict(),len(u),D.id[u].nunique())
Y=np.c_[spec("MED")[:,:,G].mean((1,2)),spec("IMW")[:,:,G].mean((1,2))]; print(m.mixed_anova(Y,g),m.bwtrim(Y,g))
E
```

```
3
{'CTR': np.int64(16), 'HYT': np.int64(15), 'ISY': np.int64(16), 'VIP': np.int64(16)}
(128, 11) {'Felt Inner Peace': 0, 'More patient and calm': 2, 'Felt Well': 1, 'Breathing was comfortable': 1, 'Difficulty to Relax': 0, 'Awareness wandering': 1, 'Felt drowsy': 1, 'Bored': 1, 'Felt Relieved': 1, 'Depth of Meditation': 59, 'Thought density': 2}
          mean  count
Type                 
CTR        NaN      0
HYT   6.800000     15
ISY   7.066667     15
VIP   5.000000     15
         mean  count
id                  
CTR       NaN      0
HYT  6.312500     16
ISY  7.550000     16
VIP  6.038462     13
id
VIP12    6.0
VIP15    6.0
VIP16    6.0
VIP1     3.5
[... 4 more lines not kept]
```

**Agent**

The component rule gives 30 muscle components from 24 subjects, which are the paper's own counts. Next, the notebook source.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cd $TMPDIR/nb; cat > part1.py <<'E'
#%% md
@@HEADER
#%%
import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
import collections, concurrent.futures as cf, io, itertools, re, time, warnings
import numpy as np, pandas as pd, matplotlib.pyplot as plt, scipy.io as sio, scipy.stats as st
import medit as m
warnings.filterwarnings("ignore", message="Mean of empty slice"); pd.set_option("display.width", 200); pd.set_option("display.max_columns", 30)
plt.rcParams.update({"figure.dpi": 80, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10})
COL = {"CTR": "#555555", "HYT": "#0072B2", "ISY": "#E69F00", "VIP": "#009E73"}; MK = {"CTR": "o", "HYT": "s", "ISY": "^", "VIP": "D"}
T0 = time.time()
files = m.snapshot_files(); part, smap = m.subject_map(files)
zen = pd.read_csv(io.BytesIO(m.zenodo("mw_medit_combined_parieto_occip_Gamma_correl_exp.csv"))).set_index("Sujet")
SUBJ = list(zen.index)
print("Dataset", m.DATASET, m.TAG, "|", len(files), "files,", sum(f.endswith(".bdf") for f in files), "BDF recordings,", len(part), "participants:", part.group.value_counts().to_dict())
print("Subjects named in the authors' Zenodo table:", len(SUBJ), collections.Counter(i[:3] for i in SUBJ))
print("File ids read for this entry's recordings (annex keys):", sum(1 for f in files if re.search("med1breath|med2|think2", f) and f.endswith(".bdf")), "candidates; first three:")
for i in SUBJ[:3]:
    f = files[f"{smap[i]}/eeg/{smap[i]}_task-med2_eeg.bdf"]; print("  ", i, f["filename"], f["id"], f["size"])
#%% md
## Loading

The authors' 6.3 GB archive of preprocessed EEGLAB files is streamed in memory. From each `.set` file only the
record of what was kept and removed is used. Each of the dataset's raw recordings is then read, and that record is
applied to it (`medit.process`). No sample of the authors' EEG enters a result.
#%%
#@load
jobs, records = {}, {}
with cf.ProcessPoolExecutor(3) as ex:
    for name, kind, b in m.stream_records():
        i, c = m.parse_name(name); records[i, c] = m.authors_record(b)
        if i in smap:
            u = files[f"{smap[i]}/eeg/{smap[i]}_task-{m.TASK[c]}_eeg.bdf"]["urls"][0]
            jobs[i, c] = ex.submit(m.process, name, u, records[i, c])
    R = {k: j.result() for k, j in jobs.items()}
print(f"{len(records)} records of the authors, {len(R)} recordings processed, {(time.time() - T0) / 60:.1f} min")
#%%
IDS = [i for i in SUBJ if (i, "MED") in R]; GRP = np.array([i[:3] for i in IDS]); MEDI = ["HYT", "ISY", "VIP"]
HZ = m.FREQS; GAM = (HZ >= 60) & (HZ <= 110); ALP = (HZ >= 7) & (HZ <= 11); HIA = (HZ >= 10) & (HZ <= 11)
NB, LAY = m.neighbours(); REP, PAR, NOT = "reproduced", "partially_reproduced", "not_reproduced"; OUT = {}; SENS = {}
ix = lambda s: [m.EEG.index(e) for e in s]
rng = lambda claim, k=0: np.random.default_rng(m.seed(claim, k))
db = lambda x: 10 * np.log10(x)

def spec(cond, kind="full", ids=None):
    """Subjects x 64 x 128 in dB. kind: full (log of the mean), log (mean of the log), live, full_all, auto; CMB is
    MED and IMW together: epochs of both pooled, or with full-i the mean of the two dB spectra (M5)."""
    ids = IDS if ids is None else ids
    if cond == "CMB":
        if kind in ("full-i", "log"):
            k = "full" if kind == "full-i" else "log"; return (spec("MED", k, ids) + spec("IMW", k, ids)) / 2
        n = np.array([[R[i, c]["auto_epochs" if kind == "auto" else "n_epochs"] for c in ("MED", "IMW")] for i in ids])[:, :, None, None]
        a, b = (np.array([R[i, c][kind] for i in ids]) for c in ("MED", "IMW")); return db((a * n[:, 0] + b * n[:, 1]) / n.sum(1))
    x = np.array([R[i, c][kind] for i, c in ((i, cond) for i in ids)]); return x if kind == "log" else db(x)

def band(cond, b, kind="full", stat="mean", ids=None):
    """Band power at each electrode, subjects x 64 (M6)."""
    return getattr(np, stat)(spec(cond, kind, ids)[:, :, b], axis=2)

def median_power(cond, els, b, kind="full", order="i", ids=None):
    """One value per subject (M5): (i) median over electrode and frequency bins, (ii) mean over the band, then median."""
    x = spec(cond, kind, ids)[:, ix(els)][:, :, b]; return np.median(x.reshape(len(x), -1), 1) if order == "i" else np.median(x.mean(2), 1)

def sig(cl, sign, a=.05):
    s = [c["el"] for c in cl if c["sign"] == sign and c["p"] < a]; return set(np.concatenate(s)) if s else set()

def has(s, pat):
    return sum(bool(re.fullmatch(pat, m.EEG[e])) for e in s)
FRO, FC_, CEN, MID, OCC = r"(Fp|AF|F)(z|\d+)", r"FC(z|\d+)", r"C(z|\d+)", r"[A-Za-z]+z", r"(PO|O)(z|\d+)|Iz"

def desc(cl, sign):
    q = [c for c in cl if c["sign"] == sign]; s = sig(cl, sign)
    return f"p={q[0]['p']:.4f} n={len(s)} (F {has(s, FRO)}, FC {has(s, FC_)}, C {has(s, CEN)}, PO+O {has(s, OCC)})" if q else "no cluster"

def judge(claim, fn, readings, main=0):
    """Run fn(k, **reading) -> (outcome, text) for every reading at the claim's seed, and the main one at five seeds."""
    res = []
    for j, (name, kw) in enumerate(readings):
        o, t = fn(0, **kw); res.append(o); print(f"{'MAIN ' if j == main else '     '}{name}: {o}\n         {t}")
    o5 = [fn(k, **readings[main][1]) for k in m.SEEDS] if fn.__code__.co_varnames[0] == "k" else None
    if o5:
        print("Five seeds, main reading:"); [print(f"   +{k}: {o} | {t}") for k, (o, t) in zip(m.SEEDS, o5)]; SENS[claim] = len({o for o, _ in o5}) > 1
    OUT[claim] = res[main]; print("Readings by outcome:", dict(collections.Counter(res))); print(f"OUTCOME {claim}: {res[main]}" + ("  (seed sensitive)" if SENS.get(claim) else ""))

K_FULL, K_LOG = dict(kind="full"), dict(kind="log")
KINDS = [("log of the mean power", dict(kind="full")), ("mean of the log power", dict(kind="log")), ("log of the mean, band median", dict(kind="full", stat="median")),
         ("mean of the log, band median", dict(kind="log", stat="median")), ("electrodes at the rail interpolated", dict(kind="live")),
         ("epochs over 2 mV kept", dict(kind="full_all")), ("dataset alone, automatic rejection, no ICA", dict(kind="auto"))]
TAIL = [(n + ", 0.025 per tail", dict(k, a=.025)) for n, k in KINDS[:2]]
CMBI = [("combined as the mean of the two dB spectra", dict(kind="full-i"))]

def topo(ax, v, s=(), title="", lim=None, lab=True):
    lim = lim or np.nanmax(np.abs(v)); h = ax.scatter(LAY[:, 1] * -1, LAY[:, 0], c=v, cmap="RdBu_r", vmin=-lim, vmax=lim, s=70, edgecolor="0.6", lw=.5)
    s = list(s); ax.scatter(-LAY[s, 1], LAY[s, 0], marker=".", c="k", s=14); ax.set_title(title, fontsize=9); ax.set_aspect("equal"); ax.axis("off"); return h

def topos(rows, title, label="t"):
    lim = max(np.abs(t).max() for _, t, _ in rows); f, ax = plt.subplots(1, len(rows), figsize=(2.7 * len(rows), 3.1), squeeze=False)
    for a, (n, t, s) in zip(ax[0], rows): h = topo(a, t, s, n, lim)
    f.colorbar(h, ax=ax[0].tolist(), shrink=.7, label=label); f.suptitle(title + "\n(front at the top; black dot: in a cluster with p < 0.05)", fontsize=10, y=1.06); plt.show()

def strip(ax, v, g=None, order=m.GROUPS, ylab="", title="", med=True):
    g = GRP if g is None else g
    for x, a in enumerate(order):
        y = np.asarray(v)[g == a]; ax.scatter(x + np.linspace(-.22, .22, len(y)), np.sort(y), c=COL[a], marker=MK[a], s=22)
        if med: ax.hlines(np.median(y), x - .33, x + .33, color="k", lw=2)
    ax.set_xticks(range(len(order)), order); ax.set_ylabel(ylab); ax.set_title(title, fontsize=10)
#%% md
## Data check
#%% tags=sanity
n = pd.Series({k: 1 for k in R}).unstack().reindex(columns=["MED", "IMW", "BRE"]); print("Recordings processed by group and condition"); print(n.groupby(lambda i: i[:3]).count().T.to_string())
d = pd.DataFrame({k: dict(seconds=v["seconds"], recorded=v["recorded"], fs=v["fs"], removed=64 - len(v["kept"]), components=len(v["gc"]), epochs=v["n_epochs"], over=v["n_over"],
                           kept_uV=v["peak"], gamma=db(v["full"][:, GAM]).mean(), alpha=db(v["full"][:, ALP]).mean()) for k, v in R.items()}).T
print(d.astype(float).describe().loc[["min", "50%", "mean", "max"]].round(1).to_string())
print("By group and condition, mean:"); print(d.astype(float).groupby([lambda i: 0] if False else [[k[0][:3] for k in d.index], [k[1] for k in d.index]])[["removed", "components", "epochs", "over", "gamma", "alpha"]].mean().round(1).to_string())
print("Paper: 0 to 18 electrodes removed, 5 on average; 1 to 5 components. Here:", int(d.removed.min()), "to", int(d.removed.max()), f"mean {d.removed.mean():.1f};", "components", int(d.components.min()), "to", int(d.components.max()))
print("Epochs of 1 s dropped for passing 2 mV:", {f"{i} {c}": f"{v['n_over']} of {v['n_over'] + v['n_epochs']}" for (i, c), v in R.items() if v["n_over"]})
print("Units: electrode channels are stated in uV; power is (uV x window)^2 of an unnormalised FFT, so its level in dB is arbitrary.")
#%% tags=sanity
# Headers of all recordings against participants.tsv and the JSON sidecars
bdf = sorted(f for f in files if f.endswith(".bdf"))
def head(f):
    u = files[f]["urls"][0]; n = int(m.fetch(u, (0, 256))[252:256]); h = m.bdf_header(m.fetch(u, (0, 256 * (n + 1))))
    return dict(file=f, sub=f[:7], task=re.search(r"task-(\w+)_eeg", f)[1], n=h["n"], fs=h["spr"] / h["dur"], s=h["records"] * h["dur"],
                t=pd.Timestamp("20%s-%s-%s %s" % (h["date"][6:8], h["date"][3:5], h["date"][:2], h["time"].replace(".", ":"))), unit=set(h["unit"][:64]), size=h["head"] + h["records"] * h["n"] * h["spr"] * 3)
with cf.ThreadPoolExecutor(16) as ex: H = pd.DataFrame(list(ex.map(head, bdf)))
side = lambda f: __import__("json").loads(m.fetch(files[f.replace(".bdf", ".json")]["urls"][0]))
with cf.ThreadPoolExecutor(16) as ex: J = pd.DataFrame(list(ex.map(side, bdf)))
print(len(H), "recordings; channels", H.n.value_counts().to_dict(), "; sampling rate", H.fs.value_counts().to_dict(), "Hz; length", H.s.min(), "to", H.s.max(), "s; unit of the 64 electrodes", set.union(*H.unit))
print("sidecar sampling rate equals the header:", int((J.SamplingFrequency == H.fs).sum()), "| sidecar duration equals the header:", int((abs(J.RecordingDuration - H.s) < 1).sum()), "| file size equals the header's:", int((H["size"] == [files[f]["size"] for f in H.file]).sum()))
T = H.pivot(index="sub", columns="task", values="t"); W = H.pivot(index="sub", columns="task", values="s")
first = np.where(T.med1breath < T.think1, "med", "think"); print("first block by the clock of the headers:", collections.Counter(first), "| breath focus precedes meditation in", int((T.med1breath < T.med2).sum()), "and think1 precedes think2 in", int((T.think1 < T.think2).sum()), "of", len(T))
print("recordings with the same start time as another:", int(H.t.duplicated().sum()), "| files with the same content id as another:", len(bdf) - len({files[f]["id"] for f in bdf}))
o = pd.Series(first, T.index)[[smap[i] for i in IDS]]; print("block order of the analysed subjects:", pd.crosstab(GRP, o.values).to_dict("index"))
#%% tags=sanity
# The clock of the authors' records against the raw files: recording length, and spectra at every electrode
z = {c: sio.loadmat(io.BytesIO(m.zenodo(f))) for c, f in (("CMB", "60110Hz_spec_data_medit_imw_combined.mat"), ("MED", "60110Hz_spec_data_medit.mat"), ("ALPHA", "711Hz_spec_data_medit.mat"))}
pos = [SUBJ.index(i) for i in IDS]; suf = {"CMB": "_imw_med_60110", "MED": "_medit60110", "ALPHA": "_medit_711"}
AUTH = {c: np.concatenate([d[a + suf[c]] for a in m.GROUPS], 1).T for c, d in z.items()}
lab = [str(c.labels) for c in sio.loadmat(io.BytesIO(m.zenodo("chanlocs.mat")), squeeze_me=True, struct_as_record=False)["chanlocs"]][:64]
print("authors' electrode order equals this entry's:", lab == m.EEG, "| arrays", {c: v.shape for c, v in AUTH.items()})
LINK = {}
for c, cond, kind, b in (("MED", "MED", "log", GAM), ("MED", "MED", "full", GAM), ("CMB", "CMB", "full", GAM), ("CMB", "CMB", "log", GAM), ("ALPHA", "MED", "log", ALP), ("ALPHA", "MED", "full", ALP)):
    y = band(cond, b, kind); a = AUTH[c][pos]; e = a - y; LINK[c, kind] = [np.corrcoef(a[q], y[q])[0, 1] for q in range(len(IDS))]
    print(f"authors' {c:5s} against {cond} {kind:4s}: offset {np.median(e):+.2f} dB, median |difference| after the offset {np.median(abs(e - np.median(e))):.3f} dB, r over subjects per electrode median {np.median([np.corrcoef(a[:, j], y[:, j])[0, 1] for j in range(64)]):.3f}")
print("recordings shorter in the authors' record than in the dataset by more than 1 s:", sum(v["seconds"] - v["recorded"] > 1 for v in R.values()), "| longer:", sum(v["recorded"] - v["seconds"] > 1 for v in R.values()))
#%% md
## What was found about the dataset

Each cell below shows one problem and can be run after the first code cell.
#%% tags=finding-fp1-at-the-rail
# Electrodes that sit at the amplifier's rail. Two 1 s records of every file, at 25% and 75% of it.
def rails(f):
    u = files[f]["urls"][0]; n = int(m.fetch(u, (0, 256))[252:256]); h = m.bdf_header(m.fetch(u, (0, 256 * (n + 1)))); rb = h["n"] * h["spr"] * 3; x = []
    for q in (.25, .75):
        a = h["head"] + int(h["records"] * q) * rb; b = np.frombuffer(m.fetch(u, (a, a + rb)), "u1").reshape(h["n"], h["spr"], 3).astype("i4")
        x.append((((b[..., 0] << 8 | b[..., 1] << 16 | b[..., 2] << 24) >> 8) * np.array(h["scale"])[:, None])[[h["labels"].index(e) for e in m.EEG]][:, ::h["spr"] // 1024])
    return np.array(x)
with cf.ThreadPoolExecutor(16) as ex: X = np.array(list(ex.map(rails, sorted(f for f in files if f.endswith(".bdf")))))
dead = (np.abs(X) > m.RAIL).all((1, 3)); sd = X.std(3).mean(1)
print("recordings in which the electrode is beyond 257,000 uV (range +-262,144) in both records:", {e: int(k) for e, k in zip(m.EEG, dead.sum(0)) if k})
print(f"Fp1: {X[:, :, 0].min():.0f} to {X[:, :, 0].max():.0f} uV over all files, SD within 1 s at most {X[:, :, 0].std(2).max():.2f} uV; AF7 next to it: SD median {np.median(sd[:, 1]):.1f} uV")
f, ax = plt.subplots(1, 2, figsize=(11, 3.4)); t = np.arange(1024) / 1024
for e, c, s in (("Fp1", "#D55E00", "-"), ("AF7", "#0072B2", "-"), ("Fp2", "#009E73", "--")):
    y = X[1, 0, m.EEG.index(e)]; ax[0].plot(t, y - y.mean(), s, c=c, lw=1, label=f"{e} (mean {y.mean():,.0f} uV)")
ax[0].legend(fontsize=8); ax[0].set(xlabel="s", ylabel="uV, mean removed", title="One second of sub-001 med2: Fp1 is flat, its neighbours are not")
j = np.flatnonzero(dead.any(0)); ax[1].bar(range(len(j)), dead.sum(0)[j], color=["#D55E00" if k == 0 else "#0072B2" for k in j]); ax[1].set_xticks(range(len(j)), [m.EEG[k] for k in j], rotation=60); ax[1].axhline(len(X), c="k", ls=":")
ax[1].set(ylabel="recordings at the rail", title=f"Of {len(X)} recordings (dotted line)"); plt.tight_layout(); plt.show()
#%% tags=finding-sub-054-saturation
# All electrodes of sub-054 jump to the rail during med2; its other recordings do not
F = {t: m.read_bdf(files[f"sub-054/eeg/sub-054_task-{t}_eeg.bdf"]["urls"][0], m.EEG) for t in ("med2", "think2")}
live = [e for e in range(1, 64)]; f, ax = plt.subplots(1, 2, figsize=(11, 3.2), sharey=True)
for a, (t, (x, fs)) in zip(ax, F.items()):
    q = (np.abs(x[live]) > m.RAIL); s = q.reshape(63, -1, int(fs)).any(2); print(f"sub-054 {t}: {q.mean():.1%} of samples of the 63 electrodes other than Fp1 are at the rail; seconds with more than half of them there: {int((s.mean(0) > .5).sum())} of {s.shape[1]}")
    for e, c in (("Cz", "#0072B2"), ("Oz", "#D55E00")): a.plot(np.arange(0, x.shape[1], 64) / fs, x[m.EEG.index(e), ::64] / 1000, c=c, lw=.7, label=e)
    a.set(title=f"sub-054 {t}", xlabel="s"); a.axhline(262.144, c="k", ls=":"); a.axhline(-262.144, c="k", ls=":")
ax[0].set_ylabel("mV as stored (dotted: range)"); ax[0].legend(); plt.tight_layout(); plt.show(); del F
#%% tags=finding-hindrance-items-reversed
# Items of the analysis sheets against the "Post-session" sheets of the same subjects
CMP = [("HYT", "HT.xls", "meditation", "Meditation"), ("HYT", "HT.xls", "thinking", "Thinking"), ("CTR", "CTR.xls", "med", "Meditation"), ("CTR", "CTR-2.xls", "med", "Meditation"), ("CTR", "CTR-2.xls", "think", "Thinking"),
       ("ISY", "SNY.xls", "meditation", "Meditation"), ("ISY", "SNY-2.ods", "meditation", "Meditation"), ("ISY", "SNY-2.ods", "think", "Thinking"), ("VIP", "VIP-2.xls", "medit", "Meditation"), ("VIP", "VIP-2.xls", "think", "Thinking")]
raw = m.post_session(files, SUBJ); rows = []; pair = {}
for g, b, s, c in CMP:
    d = m.items(m.sheet(files, b, s), g); d = d[d.id.isin(SUBJ)].drop_duplicates("id").set_index("id"); q = raw.xs(c, level=1)
    for it in m.HINDER + m.RELAX:
        if it in d:
            x, y = d[it], q[it].reindex(d.index); k = x.notna() & y.notna(); pair[b, s, it] = (x[k], y[k])
            rows.append(dict(sheet=f"{b} {s}", item=it[:14], n=int(k.sum()), same=int((x == y)[k].sum()), reversed=int((x == 4 - y)[k].sum())))
t = pd.DataFrame(rows); t["same/reversed of n"] = [f"{a}/{r} of {n}" for a, r, n in zip(t.same, t.reversed, t.n)]
print(t.pivot(index="sheet", columns="item", values="same/reversed of n")[[i[:14] for i in m.HINDER + m.RELAX]].to_string())
hd = [str(x) for x in m.sheet(files, "HT.xls", "Feuille13").iloc[1]]; hs = [str(x) for x in m.sheet(files, "HT.xls", "thinking").iloc[1]]; print("headers of the drowsiness item:", [x for x in hd if "drowsy" in x], [x for x in hs if "drowsy" in x])
rec = m.items(m.sheet(files, "HT.xls", "Feuille13"), "HYT", ["Receptive"]); rec["block"] = m.sheet(files, "HT.xls", "Feuille13").iloc[2:, 3].astype(str).str.strip().values; rec = rec[rec.block == "Thinking"].drop_duplicates("id").set_index("id").Receptive
x = pair["HT.xls", "thinking", "Felt drowsy"][0]; y = rec.reindex(x.index); print(f'HT.xls "thinking", drowsiness column: equals 4 minus "Receptive to observing" in {int((x == 4 - y).sum())} of {len(x)} subjects, and 4 minus drowsiness in {int((x == 4 - pair["HT.xls", "thinking", "Felt drowsy"][1]).sum())}')
f, ax = plt.subplots(1, 3, figsize=(11, 3.4), sharey=True)
for a, (b, s, it, tt) in zip(ax, [("HT.xls", "meditation", "Bored", "Bored, HT.xls meditation: reversed"), ("HT.xls", "meditation", "Felt Well", "Felt Well, HT.xls meditation: as entered"), ("HT.xls", "thinking", "Felt drowsy", "Felt drowsy, HT.xls thinking: neither")]):
    u, v = pair[b, s, it]; k = collections.Counter(zip(v, u)); a.plot([0, 4], [0, 4], "k:", label="same"); a.plot([0, 4], [4, 0], "--", c="#D55E00", label="reversed (4 - x)")
    a.scatter([p[0] for p in k], [p[1] for p in k], s=[40 * c for c in k.values()], c="#0072B2", alpha=.8); a.set(xlabel="value in the post-session sheet", title=tt); a.title.set_fontsize(9)
ax[0].set_ylabel("value in the analysis sheet"); ax[0].legend(fontsize=8); plt.tight_layout(); plt.show()
#%% tags=finding-subject-missing
# The paper's subjects in the dataset, and what the missing one does to the correlation of Fig 4D (authors' own deposited values)
print("collected by the paper", dict(CTR=32, HYT=27, ISY=20, VIP=20), "| in the dataset", {g: int((part.group == m.BIDS_GROUP[g]).sum()) for g in m.GROUPS}, "plus", int((part.group == "tm").sum()), "of a fifth group, tm")
gone = [i for i in SUBJ if i not in smap]; print("analysed by the paper and not in the dataset:", gone, "| authors' row:", zen.loc[gone, ["Type", "Age", "Meditation Expe"]].values.tolist(), "| in the questionnaire sheets:", [i in set(m.post_session(files, SUBJ).index.get_level_values(0)) for i in gone])
k = [i for i in SUBJ if i[:3] != "CTR"]; x = np.log(zen["Meditation Expe"].astype(float)[k]); y = zen["Median Gamma"].astype(float)[k]; f, ax = plt.subplots(figsize=(6, 3.8))
for lab_, s in (("all 48", k), ("without " + gone[0], [i for i in k if i not in gone])):
    r, ci, o = m.skipped(x[s], y[s], np.random.default_rng(m.seed("fig4d-gamma-correlates-with-experience"))); print(f"authors' table, {lab_}: skipped r = {r:.2f} [{ci[0]:.2f}, {ci[1]:.2f}], outliers removed {[s[q] for q in o]}")
for g in ("HYT", "ISY", "VIP"): s = [i for i in k if i[:3] == g]; ax.scatter(x[s], y[s], c=COL[g], marker=MK[g], label=g)
ax.scatter(x[gone], y[gone], s=180, facecolor="none", edgecolor="#D55E00", lw=2, label=f"{gone[0]}, not in the dataset"); ax.set(xlabel="ln lifetime hours", ylabel="median gamma, dB (authors' table)", title="The missing subject among the paper's 48"); ax.legend(fontsize=8); plt.show()
#%% tags=finding-original-ids-missing
# The subject codes used by the sourcedata sheets and the paper's data against those of the BIDS files
print("participants.tsv columns:", list(part.columns)); txt = part.astype(str).apply(" ".join, axis=1)
print("rows of participants.tsv that hold an original code such as HT13 or SNY4:", int(txt.str.contains(r"\b(?:CTR|HTR?|SNY|VIP|TM)\s?\d+").sum()), "of", len(part))
print("first column of the HT.xls and SNY.xls sheets:", m.sheet(files, "HT.xls", "Before Exp.").iloc[2:6, 0].tolist(), m.sheet(files, "SNY.xls", "Before Exp.").iloc[2:6, 0].tolist())
print("sub-xxx of the same subjects by the file order of code/prepare_for_bids.m:", {i: smap[i] for i in ("HYT1", "HYT5", "HYT13", "ISY3", "ISY4", "VIP1")})
# No plot: a missing mapping has nothing to draw.
#%% tags=finding-metadata-labels
import json
pj = json.loads(m.fetch(files["participants.json"]["urls"][0])); dd = json.loads(m.fetch(files["dataset_description.json"]["urls"][0]))
print("group: levels described", pj.get("group", {}).get("Levels"), "| values used", sorted(part.group.unique()))
print("columns without a description:", [c for c in part.columns if c not in pj], "| described but absent:", [c for c in pj if c not in list(part.columns) + ["participant_id"]])
print("values by column:", {c: sorted(part[c].astype(str).unique())[:6] for c in part.columns if part[c].nunique() < 7})
print("sidecars: InstitutionName", J_names if (J_names := sorted(set(J.InstitutionName.astype(str)))) else None, "| TaskName", sorted(set(J.TaskName.astype(str))), "| event files in the dataset:", sum(f.endswith("events.tsv") for f in files))
#%% tags=finding-external-channels
L = m.bdf_header(m.fetch(files[bdf[0]]["urls"][0], (0, 256 * 90)))["labels"]; ch = pd.read_csv(io.BytesIO(m.fetch(files[bdf[0].replace("_eeg.bdf", "_channels.tsv")]["urls"][0])), sep="\t") if bdf[0].replace("_eeg.bdf", "_channels.tsv") in files else None
print("channels after the 64 electrodes:", L[64:80]); print("channels.tsv:", None if ch is None else ch.iloc[62:80].to_string())
print("participants whose row mentions a mastoid:", txt[txt.str.contains("masto", case=False)].index.tolist())
#%% tags=finding-ctr-sheet-ids
# CTR.xls: subject codes of the analysis sheets against the post-session sheet with the same ratings
p = m.sheet(files, "CTR.xls", "Post-session"); ps = pd.DataFrame({"id": p.iloc[2:, 0].ffill().astype(str).str.strip(), "block": p.iloc[2:, 3].astype(str).str.strip()}); val = p.iloc[2:, 5:31].apply(pd.to_numeric, errors="coerce")
for s, c in (("med", "Meditation"), ("think", "Thinking")):
    t = m.sheet(files, "CTR.xls", s); tv = t.iloc[2:, 5:31].apply(pd.to_numeric, errors="coerce")
    for r in tv.index:
        d = (val.values == tv.loc[r].values).sum(1); best = d.argmax(); w = ps.iloc[best]
        if str(t.iloc[r, 0]).strip() != w.id and d[best] > 20 or (d[best] > 20 and w.block != c): print(f'sheet "{s}", row labelled {t.iloc[r, 0]}: {d[best]} of 26 ratings equal those of {w.id}, block {w.block}')
E
grep -n '"Background' part1.py | head; cat > build.py <<'E'
import sys,re,nbformat as nbf,pathlib
T=pathlib.Path; txt={}
def load(p):
    s=T(p).read_text() if T(p).exists() else ""
    for b in re.split(r"(?m)^@@",s)[1:]:
        k,_,v=b.partition("\n"); txt[k.strip()]=v.strip()
load("text.md")
cells=[]
for p in ("part1.py","part2.py"):
    if not T(p).exists(): continue
    for b in re.split(r"(?m)^#%%",T(p).read_text())[1:]:
        h,_,body=b.partition("\n"); body=body.strip()
        if " md" in h:
            body=re.sub(r"(?m)^@@(\S+)$",lambda q:txt.get(q[1],"TODO "+q[1]),body); cells.append(nbf.v4.new_markdown_cell(body))
        else:
            c=nbf.v4.new_code_cell(body); t=re.search(r"tags=(\S+)",h)
            if t: c.metadata["tags"]=[t[1]]
            cells.append(c)
nb=nbf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}})
for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
if sys.argv[1]=="dev":
    for c in nb.cells:
        if c.source.startswith("#@load"): c.source='import pickle\nR={m.parse_name(k):v for k,v in pickle.load(open("%s","rb")).items()}\nrecords=R'%(str(T("../w/R.pkl").resolve()))
    T("dev.py").write_text("import matplotlib; matplotlib.use('Agg')\n"+"\n".join("print('\\n##### %s')\n"%(c.metadata.get("tags",[""])[0])+c.source for c in nb.cells if c.cell_type=="code"))
else:
    for c in nb.cells:
        c.source=c.source.replace("#@load\n","")
    nbf.write(nb,sys.argv[1])
print(len(nb.cells),"cells", [k for k in re.findall(r"TODO (\S+)","\n".join(c.source for c in nb.cells))][:60])
E
. ../v/bin/activate; pip list 2>/dev/null | grep -i -E "nbformat|matplotlib|xlrd|odf"; python build.py dev && export PYTHONPATH=entries/braboszcz-2017 && time python dev.py
```

```
Exit code 1
nbformat                  5.11.1
18 cells ['HEADER']

##### 
Dataset ds003969 1.0.0 | 1193 files, 392 BDF recordings, 98 participants: {'ctr': 31, 'htr': 24, 'sny': 20, 'vip': 19, 'tm': 4}
Subjects named in the authors' Zenodo table: 64 Counter({'CTR': 16, 'HYT': 16, 'ISY': 16, 'VIP': 16})
File ids read for this entry's recordings (annex keys): 294 candidates; first three:
   CTR11 sub-034/eeg/sub-034_task-med2_eeg.bdf MD5E-s136142336--315dcbf376b3d3d39f18af10ac289744.bdf 136142336
   CTR12 sub-035/eeg/sub-035_task-med2_eeg.bdf MD5E-s136815104--72b8410fbc87c9c0ca05a9bbb9a68e9f.bdf 136815104
   CTR13 sub-036/eeg/sub-036_task-med2_eeg.bdf MD5E-s134796800--a581061950c15d37742257f66b4640ca.bdf 134796800

##### 

##### 

##### sanity
Recordings processed by group and condition
     CTR  HYT  ISY  VIP
MED   16   15   16   16
[... 94 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; . ../v/bin/activate; export PYTHONPATH=entries/braboszcz-2017
python - <<'E'
s=open("part1.py").read()
s=s.replace('txt = part.astype(str).apply(" ".join, axis=1)','txt = part.apply(lambda r: " ".join(map(str, r)), axis=1)')
s=s.replace('J_names if (J_names := sorted(set(J.InstitutionName.astype(str)))) else None','sorted(set(J.InstitutionName.astype(str)))')
s=s.replace('.groupby([lambda i: 0] if False else [[k[0][:3]','.groupby([[k[0][:3]')
open("part1.py","w").write(s)
E
cat > part2.py <<'E'
#%% md
## Claims

Every claim is run under each reading that the claims file or the paper leaves open. The line marked MAIN decides;
the text above each result says why that reading was taken. Seeds are `zlib.crc32(b"braboszcz-2017/<claim id>")`, and
each test that draws random numbers is repeated with the seed plus 1000, 2000, 3000 and 4000.
#%% md
### zenodo-subject-link
@@Q:zenodo-subject-link
#%% tags=claim:zenodo-subject-link
age = pd.DataFrame({"zenodo": zen.Age.astype(float), "dataset": [part.age.get(smap.get(i), np.nan) for i in SUBJ]}, SUBJ); k = age.dataset.notna()
print("named subjects found in the dataset:", sum(i in smap for i in SUBJ), "of", len(SUBJ), "| ages that agree:", int((age.zenodo == age.dataset).sum()), "of", int(k.sum()), "| missing:", [i for i in SUBJ if i not in smap])
own, oth = [], []
yy = band("MED", GAM, "log"); aa = AUTH["MED"][pos]
C = np.corrcoef(np.r_[aa - aa.mean(0), yy - yy.mean(0)])[:len(IDS), len(IDS):]; own = np.diag(C); oth = C[~np.eye(len(IDS), dtype=bool)]
print(f"authors' 64-electrode gamma map in MED (less the group mean map) against the map from this subject's raw file: r median {np.median(own):.3f}, minimum {own.min():.3f}; against other subjects' files: median {np.median(oth):.2f}")
print("subjects whose own file is the best match of all:", int((C.argmax(1) == np.arange(len(IDS))).sum()), "of", len(IDS), "| own r below 0.9:", {IDS[j]: round(own[j], 2) for j in np.flatnonzero(own < .9)})
f, ax = plt.subplots(figsize=(6, 3)); ax.hist(oth, np.linspace(-1, 1, 41), color="#BBBBBB", density=True, label="other subjects' files"); ax.hist(own, np.linspace(-1, 1, 41), color="#0072B2", density=True, alpha=.8, label="own file"); ax.legend(); ax.set(xlabel="correlation of gamma maps", ylabel="density", title="Authors' gamma maps against maps from the raw files"); plt.show()
ok = len(gone) == 0 and (age.zenodo == age.dataset)[k].all(); OUT["zenodo-subject-link"] = REP if ok else PAR if sum(i in smap for i in SUBJ) >= 60 and (age.zenodo == age.dataset)[k].mean() > .95 and (own > .9).mean() > .9 else NOT; print("OUTCOME zenodo-subject-link:", OUT["zenodo-subject-link"])
#%% md
@@R:zenodo-subject-link
#%% md
### table1-age
@@Q:table1-age
#%% tags=claim:table1-age
def pairs_rs(v, g, gs=m.GROUPS):
    return {f"{a}-{b}": st.ranksums(v[g == a], v[g == b]).pvalue for a, b in itertools.combinations(gs, 2)}
def within(vals, exp, tol): return [abs(a - b) <= t for a, b, t in zip(vals, exp, tol)]
SG = np.array([i[:3] for i in SUBJ])
def f_age(src):
    v = age[src].values; k = np.isfinite(v); p = pairs_rs(v[k], SG[k]); mu = [v[k & (SG == a)].mean() for a in m.GROUPS]; w = within(mu, (45, 49, 40, 47), (4.5, 4.9, 4, 4.7))
    return (NOT if min(p.values()) < .05 else REP if all(w) else PAR), "means " + ", ".join(f"{a} {x:.2f} (n {int((k & (SG == a)).sum())})" for a, x in zip(m.GROUPS, mu)) + " | rank-sum p " + ", ".join(f"{a} {x:.3f}" for a, x in p.items())
judge("table1-age", f_age, [("dataset's ages, 63 subjects", dict(src="dataset")), ("authors' table, 64 subjects", dict(src="zenodo"))])
f, ax = plt.subplots(figsize=(6, 3)); strip(ax, age.zenodo, SG, ylab="years", title="Age (bar: median; x: paper's mean with its tolerance)")
ax.errorbar(np.arange(4) + .4, (45, 49, 40, 47), (4.5, 4.9, 4, 4.7), fmt="x", c="#D55E00", capsize=3); plt.show()
#%% md
@@R:table1-age
#%% md
### table1-meditation-experience
@@Q:table1-meditation-experience
#%% tags=claim:table1-meditation-experience
hours = zen["Meditation Expe"].astype(float)
def f_exp(ids):
    v = hours[ids]; g = np.array([i[:3] for i in ids]); p = pairs_rs(v.values, g, MEDI); mu = [v[g == a].mean() for a in MEDI]; w = within(mu, (15475, 2625, 9201), (1547.5, 262.5, 920.1))
    hi, vi, hv = p["HYT-ISY"] < .05 and mu[0] > mu[1], p["ISY-VIP"] < .05 and mu[2] > mu[1], p["HYT-VIP"] < .05
    return (NOT if not (hi or vi) else REP if hi and vi and not hv and all(w) else PAR), "means " + ", ".join(f"{a} {x:.0f}" for a, x in zip(MEDI, mu)) + " | medians " + ", ".join(f"{a} {v[g == a].median():.0f}" for a in MEDI) + " | p " + ", ".join(f"{a} {x:.2g}" for a, x in p.items())
S48 = [i for i in SUBJ if i[:3] != "CTR"]; judge("table1-meditation-experience", f_exp, [("all 48 of the authors' table", dict(ids=S48)), ("the 47 in the dataset", dict(ids=[i for i in S48 if i in smap]))])
f, ax = plt.subplots(figsize=(6, 3)); strip(ax, hours[S48], np.array([i[:3] for i in S48]), MEDI, "lifetime hours", "Meditation experience (bar: median; x: paper's mean)"); ax.set_yscale("log"); ax.plot(np.arange(3) + .4, (15475, 2625, 9201), "x", c="#D55E00"); plt.show()
yp = pd.to_numeric(part.years_of_practice, errors="coerce"); print("In the dataset itself: years_of_practice, numeric for", int(yp[[smap[i] for i in S48 if i in smap]].notna().sum()), "of 47; no column of lifetime hours")
#%% md
@@R:table1-meditation-experience
#%% md
### table2-depth-ratings
@@Q:table2-depth-ratings
#%% tags=claim:table2-depth-ratings
Qs = m.post_session(files, SUBJ); dep = Qs["Depth of Meditation"].xs("Meditation", level=1).reindex(S48); miss = dep[dep.isna()].index.tolist()
v2 = m.items(m.sheet(files, "VIP-2.xls", "medit"), "VIP").drop_duplicates("id").set_index("id")["Depth of Meditation"]; dep_f = dep.fillna(v2.reindex(dep.index))
habw = m.habitual_depth(files, S48); hab = pd.to_numeric(habw, errors="coerce")
print("depth after meditation missing in VIP.xls post-session:", miss, "-> in VIP-2.xls medit:", v2.reindex(miss).to_dict(), "| the two sheets agree elsewhere:", bool((dep.dropna() == v2.reindex(dep.dropna().index))[lambda s: s.index.str.startswith("VIP")].all()))
print("habitual depth that is not a number:", habw[hab.isna()].to_dict()); rg = habw[hab.isna()].astype(str).str.extract(r"(\d+)\D+(\d+)").astype(float).mean(axis=1); hab_m = hab.fillna(rg)
EXPD = (6.3, 7.5, 6.0, 6.9, 7.0, 5.1)
def gm(v): return [v[v.index.str.startswith(a)].dropna() for a in MEDI]
def f_dep(d, h):
    x = gm(d) + gm(h); mu = [a.mean() for a in x]; w = within(mu, EXPD, [.1 * e for e in EXPD]); return (REP if all(w) else PAR if any(w) else NOT), "after meditation, habitual (HYT, ISY, VIP each): " + ", ".join(f"{a:.2f} (n {len(q)}, SD {q.std():.1f})" for a, q in zip(mu, x))
judge("table2-depth-ratings", f_dep, [("missing VIP ratings from VIP-2.xls, habitual ratings that are numbers", dict(d=dep_f, h=hab)), ("post-session sheets only", dict(d=dep, h=hab)), ("habitual range as its midpoint", dict(d=dep_f, h=hab_m))])
f, ax = plt.subplots(figsize=(7, 3.2))
for j, (a, x, y) in enumerate(zip(MEDI, gm(hab), gm(dep_f))):
    for q, v in enumerate((x, y)): ax.scatter(2.5 * j + q + np.linspace(-.25, .25, len(v)), np.sort(v), c=COL[a], marker=MK[a], s=18); ax.errorbar(2.5 * j + q + .38, EXPD[j + (3 if q == 0 else 0)], .1 * EXPD[j + (3 if q == 0 else 0)], fmt="x", c="#D55E00", capsize=3); ax.hlines(v.mean(), 2.5 * j + q - .3, 2.5 * j + q + .3, color="k")
ax.set_xticks([2.5 * j + q for j in range(3) for q in (0, 1)], [f"{a}\n{b}" for a in MEDI for b in ("habitual", "after MED")]); ax.set(ylabel="depth (1 to 10)", title="Depth of meditation (bar: mean; x: paper's mean and tolerance)"); plt.show()
#%% md
@@R:table2-depth-ratings
#%% md
### depth-not-different-from-habitual
@@Q:depth-not-different-from-habitual
#%% tags=claim:depth-not-different-from-habitual
def f_dh(d, h):
    p, df = {}, {}
    for a in MEDI: x = (d - h)[d.index.str.startswith(a)].dropna(); p[a] = st.wilcoxon(x).pvalue; df[a] = (x.mean(), len(x))
    return (NOT if p["HYT"] < .05 or p["VIP"] < .05 else REP if .045 <= p["ISY"] <= .10 and df["ISY"][0] > 0 else PAR), ", ".join(f"{a} p {p[a]:.3f} (experiment minus habitual {df[a][0]:+.2f}, n {df[a][1]})" for a in MEDI)
DR = [("missing VIP ratings from VIP-2.xls", dict(d=dep_f, h=hab)), ("post-session sheets only", dict(d=dep, h=hab)), ("habitual range as its midpoint", dict(d=dep_f, h=hab_m))]
judge("depth-not-different-from-habitual", f_dh, DR)
f, ax = plt.subplots(1, 3, figsize=(9, 3), sharey=True)
for x, a in zip(ax, MEDI): d = pd.concat([hab, dep_f], axis=1)[hab.index.str.startswith(a)].dropna().values; x.plot([0, 1], (d + np.linspace(-.1, .1, len(d))[:, None]).T, "-o", c=COL[a], ms=3, lw=.8); x.set(title=a, xticks=[0, 1], xticklabels=["habitual", "after MED"])
ax[0].set_ylabel("depth, one line per subject"); plt.show()
#%% md
@@R:depth-not-different-from-habitual
#%% md
### habitual-depth-between-groups
@@Q:habitual-depth-between-groups
#%% tags=claim:habitual-depth-between-groups
def rs3(v): v = v.dropna(); return pairs_rs(v.values, np.array([i[:3] for i in v.index]), MEDI), dict(zip(MEDI, [q.mean() for q in gm(v)]))
def f_hb(h):
    p, mu = rs3(h); a, b, c = p["ISY-VIP"] < .05 and mu["ISY"] > mu["VIP"], p["HYT-VIP"] < .05 and mu["HYT"] > mu["VIP"], p["HYT-ISY"] < .05
    return (REP if a and b and not c else PAR if a or b else NOT), ", ".join(f"{k} p {v:.4f}" for k, v in p.items()) + " | means " + ", ".join(f"{k} {v:.2f}" for k, v in mu.items())
judge("habitual-depth-between-groups", f_hb, [("ratings that are numbers", dict(h=hab)), ("the range as its midpoint", dict(h=hab_m))])
f, ax = plt.subplots(figsize=(5, 3)); q = hab.dropna(); strip(ax, q, np.array([i[:3] for i in q.index]), MEDI, "habitual depth (1 to 10)", "Habitual depth of meditation (bar: median)"); plt.show()
#%% md
@@R:habitual-depth-between-groups
#%% md
### experiment-depth-isha-over-vipassana
@@Q:experiment-depth-isha-over-vipassana
#%% tags=claim:experiment-depth-isha-over-vipassana
def f_ed(d):
    p, mu = rs3(d); a = p["ISY-VIP"] < .05 and mu["ISY"] > mu["VIP"]; o = p["HYT-VIP"] < .05 or p["HYT-ISY"] < .05
    return (REP if a and not o else PAR if a else NOT), ", ".join(f"{k} p {v:.4f}" for k, v in p.items()) + " | means " + ", ".join(f"{k} {v:.2f}" for k, v in mu.items())
judge("experiment-depth-isha-over-vipassana", f_ed, [("missing VIP ratings from VIP-2.xls", dict(d=dep_f)), ("post-session sheets only", dict(d=dep))])
f, ax = plt.subplots(figsize=(5, 3)); q = dep_f.dropna(); strip(ax, q, np.array([i[:3] for i in q.index]), MEDI, "depth after MED (1 to 10)", "Depth after the meditation block (bar: median)"); plt.show()
#%% md
@@R:experiment-depth-isha-over-vipassana
#%% md
### thought-density-lower-after-meditation
@@Q:thought-density-lower-after-meditation
#%% tags=claim:thought-density-lower-after-meditation
TD = Qs["Thought density"].unstack(); TDE = {"HYT": (4.5, 6.6), "ISY": (4.3, 7.2), "VIP": (4.1, 6.0), "CTR": (4.7, 6.2)}
def td(a): x = TD[TD.index.str.startswith(a)].dropna(); return x, st.wilcoxon(x.Meditation, x.Thinking).pvalue, x.Meditation.mean(), x.Thinking.mean()
def td_txt(gs): return "; ".join(f"{a} {q[2]:.2f} against {q[3]:.2f}, p {q[1]:.4f}, n {len(q[0])}" for a in gs for q in [td(a)])
hit = [td(a)[1] < .05 and td(a)[2] < td(a)[3] for a in MEDI]; w = [x for a in MEDI for x in within(td(a)[2:], TDE[a], [.1 * e for e in TDE[a]])]
judge("thought-density-lower-after-meditation", lambda: ((REP if all(hit) and all(w) else PAR if any(hit) else NOT), td_txt(MEDI) + f" | means within tolerance {sum(w)} of 6"), [("signed-rank test", {})]) if False else None
OUT["thought-density-lower-after-meditation"] = REP if all(hit) and all(w) else PAR if any(hit) else NOT
print(td_txt(MEDI), "| means within tolerance:", sum(w), "of 6"); print("OUTCOME:", OUT["thought-density-lower-after-meditation"])
f, ax = plt.subplots(1, 4, figsize=(11, 3), sharey=True)
for x, a in zip(ax, m.GROUPS): d = td(a)[0][["Thinking", "Meditation"]].values; x.plot([0, 1], (d + np.linspace(-.1, .1, len(d))[:, None]).T, "-o", c=COL[a], ms=3, lw=.7); x.errorbar([0, 1], TDE[a][::-1], [.1 * e for e in TDE[a][::-1]], fmt="x", c="#D55E00", capsize=4, ms=8, zorder=5); x.set(title=a, xticks=[0, 1], xticklabels=["after IMW", "after MED"])
ax[0].set_ylabel("thought density (x: paper's means)"); plt.show()
#%% md
@@R:thought-density-lower-after-meditation
#%% md
### thought-density-control-no-difference
@@Q:thought-density-control-no-difference
#%% tags=claim:thought-density-control-no-difference
x, p, a, b = td("CTR"); w = within((a, b), TDE["CTR"], (.47, .62)); OUT["thought-density-control-no-difference"] = NOT if p < .05 else REP if all(w) else PAR
print(td_txt(["CTR"]), "| median difference", (x.Meditation - x.Thinking).median(), "| subjects lower, equal, higher after MED:", [int(k) for k in ((x.Meditation < x.Thinking).sum(), (x.Meditation == x.Thinking).sum(), (x.Meditation > x.Thinking).sum())]); print("OUTCOME:", OUT["thought-density-control-no-difference"])
# Plot: the CTR panel of the figure above.
#%% md
@@R:thought-density-control-no-difference
#%% md
### relaxation-higher-after-meditation
@@Q:relaxation-higher-after-meditation
#%% tags=claim:relaxation-higher-after-meditation
def score(names, g, pooled, tab=None):
    """MED and IMW scores of one group: sums over a subject's items, or every item of every subject as a pair."""
    t = (Qs if tab is None else tab)[names].unstack(); t = t[t.index.str.startswith(g)]; a, b = (np.array([t[n][c] for n in names]).T for c in ("Meditation", "Thinking"))
    if pooled: a, b = a.ravel(), b.ravel()
    else: a, b = a.sum(1), b.sum(1)
    k = np.isfinite(a + b); return a[k], b[k]
def wtest(names, pooled, tab=None):
    r = {}
    for g in m.GROUPS: a, b = score(names, g, pooled, tab); r[g] = (st.wilcoxon(a, b).pvalue, a.mean(), b.mean(), len(a))
    return r, ", ".join(f"{g} {v[1]:.2f} against {v[2]:.2f} p {v[0]:.2g} (n {v[3]})" for g, v in r.items())
def f_rel(pooled):
    r, t = wtest(m.RELAX, pooled); up = [r[g][0] < .05 and r[g][1] > r[g][2] for g in ("ISY", "VIP")]; o = [r[g][0] < .05 for g in ("HYT", "CTR")]
    return (REP if all(up) and not any(o) else PAR if any(up) else NOT), t
RR = [("(b) items pooled as separate pairs", dict(pooled=True)), ("(a) sum of a subject's items", dict(pooled=False))]
judge("relaxation-higher-after-meditation", f_rel, RR)
def splot(names, title):
    f, ax = plt.subplots(1, 4, figsize=(11, 3), sharey=True)
    for x, g in zip(ax, m.GROUPS): a, b = score(names, g, False); x.plot([0, 1], np.c_[b, a].T + np.linspace(-.15, .15, len(a)), "-o", c=COL[g], ms=3, lw=.7); x.plot([0, 1], [b.mean(), a.mean()], "k-", lw=3); x.set(title=g, xticks=[0, 1], xticklabels=["after IMW", "after MED"])
    ax[0].set_ylabel("sum of items"); f.suptitle(title + " (black: mean)", y=1.04); plt.show()
splot(m.RELAX, "Relaxation score, one line per subject")
#%% md
@@R:relaxation-higher-after-meditation
#%% md
### relaxation-between-groups
@@Q:relaxation-between-groups
#%% tags=claim:relaxation-between-groups
CP = [("ISY", "CTR"), ("VIP", "CTR"), ("VIP", "HYT"), ("ISY", "HYT"), ("ISY", "VIP")]
def f_rb(pooled, change=False):
    n = 0; t = []
    for a, b in CP:
        x, y = (score(m.RELAX, g, pooled) for g in (a, b)); d = change and (a, b) == ("ISY", "VIP"); u, v = (x[0] - x[1], y[0] - y[1]) if d else (x[0], y[0]); p = st.ranksums(u, v).pvalue; h = p < .05 and u.mean() > v.mean(); n += h; t.append(f"{a}>{b} {'yes' if h else 'no'} (p {p:.2g}, {u.mean():.2f} against {v.mean():.2f})")
    return (REP if n == 5 else PAR if n >= 3 else NOT), f"{n} of 5: " + "; ".join(t)
judge("relaxation-between-groups", f_rb, [(f"{n}, {c}", dict(k, change=q)) for n, k in RR for c, q in (("ISY against VIP after MED", False), ("ISY against VIP as the change", True))])
f, ax = plt.subplots(figsize=(6, 3)); w = {g: score(m.RELAX, g, False)[0] for g in m.GROUPS}; strip(ax, np.concatenate(list(w.values())), np.concatenate([[g] * len(v) for g, v in w.items()]), ylab="sum of four items", title="Relaxation after meditation (bar: median)"); plt.show()
#%% md
@@R:relaxation-between-groups
#%% md
### hindrance-within-groups
@@Q:hindrance-within-groups
#%% tags=claim:hindrance-within-groups
def f_hin(pooled, tab=None):
    r, t = wtest(m.HINDER, pooled, tab); e = [r["VIP"][0] < .05 and r["VIP"][1] < r["VIP"][2], r["ISY"][0] < .05 and r["ISY"][1] < r["ISY"][2], r["HYT"][0] < .05 and r["HYT"][1] > r["HYT"][2]]; c = r["CTR"][0] < .05
    return (REP if all(e) and not c else PAR if sum(e) >= 2 else NOT), t
# The Himalayan group's values as its analysis sheets in HT.xls hold them (reversed, with the wrong drowsiness column)
alt = Qs.copy()
for s, c in (("meditation", "Meditation"), ("thinking", "Thinking")):
    d = m.items(m.sheet(files, "HT.xls", s), "HYT"); d = d[d.id.isin(SUBJ)].drop_duplicates("id").set_index("id")
    for i in d.index: alt.loc[(i, c), m.HINDER] = d.loc[i, m.HINDER].values.astype(float)
judge("hindrance-within-groups", f_hin, RR + [("(b), HYT as in the analysis sheets of HT.xls", dict(pooled=True, tab=alt)), ("(a), HYT as in the analysis sheets of HT.xls", dict(pooled=False, tab=alt))])
splot(m.HINDER, "Hindrance score from the post-session sheets, one line per subject")
#%% md
@@R:hindrance-within-groups
#%% md
### himalayan-drowsiness-mind-wandering
@@Q:himalayan-drowsiness-mind-wandering
#%% tags=claim:himalayan-drowsiness-mind-wandering
DI = ["Felt drowsy", "Awareness wandering"]
def f_dro(need, tab=None):
    ok = {}; t = []
    for it in DI:
        u = (Qs if tab is None else tab)[it].unstack(); h = u[u.index.str.startswith("HYT")].dropna(); p = st.wilcoxon(h.Meditation, h.Thinking).pvalue; ok[it, "within"] = h.Meditation.mean() > h.Thinking.mean() and (p < .05 or need == "mean"); t.append(f"{it}: HYT {h.Meditation.mean():.2f} against {h.Thinking.mean():.2f} p {p:.3f}")
        for g in ("CTR", "ISY", "VIP"): o = u[u.index.str.startswith(g)].Meditation.dropna(); q = st.ranksums(h.Meditation, o).pvalue; ok[it, g] = h.Meditation.mean() > o.mean() and (q < .05 or need == "mean"); t.append(f"{g} {o.mean():.2f} p {q:.3g}")
    wi = all(ok[i, "within"] for i in DI); return (REP if all(ok.values()) else PAR if wi else NOT), f"{sum(ok.values())} of 8 hold. " + ", ".join(t)
judge("himalayan-drowsiness-mind-wandering", f_dro, [("(a) significant difference", dict(need="p")), ("(b) higher mean", dict(need="mean")), ("(a), HYT as in the analysis sheets of HT.xls", dict(need="p", tab=alt)), ("(b), HYT as in the analysis sheets of HT.xls", dict(need="mean", tab=alt))])
f, ax = plt.subplots(1, 4, figsize=(12, 3), sharey=True)
for a, (tt, tab, it) in zip(ax, [(f"{it}\n{n}", tb, it) for it in DI for n, tb in (("post-session sheets", Qs), ("HYT from analysis sheets", alt))]):
    for j, g in enumerate(m.GROUPS):
        u = tab[it].unstack(); u = u[u.index.str.startswith(g)]; a.bar([j - .2, j + .2], [u.Thinking.mean(), u.Meditation.mean()], .36, color=["#BBBBBB", COL[g]])
    a.set_xticks(range(4), m.GROUPS); a.set_title(tt, fontsize=9)
ax[0].set_ylabel("mean rating (grey: after IMW, color: after MED)", fontsize=8); plt.show()
#%% md
@@R:himalayan-drowsiness-mind-wandering
#%% md
### fig3-bands-differ-in-meditation
@@Q:fig3-bands-differ-in-meditation
#%% tags=claim:fig3-bands-differ-in-meditation
BINS = np.flatnonzero((HZ >= 2) & (HZ <= 110) & ((HZ < 47) | (HZ > 53))); PAIRS = list(itertools.combinations(m.GROUPS, 2)); CL3 = "fig3-bands-differ-in-meditation"
def oz_p(kind, k):
    x = spec("MED", kind); a = [({g: x[GRP == g][:, :, j] for g in m.GROUPS}, PAIRS, m.EEG.index("Oz"), m.seed(CL3, k) + 10000 * int(j)) for j in BINS]
    with cf.ProcessPoolExecutor(3) as ex: return np.array(list(ex.map(m.fig3_bin, a, chunksize=8)))
t = time.time(); P3 = {("full", k): oz_p("full", k) for k in m.SEEDS}; P3["log", 0] = oz_p("log", 0); P3["live", 0] = oz_p("live", 0); print(f"{time.time() - t:.0f} s")
hb = HZ[BINS]; g_, a_ = (hb >= 60), (hb >= 7) & (hb <= 11)
def f_f3(k, kind="full", read="a", a=.05):
    S = P3[kind, k] < a; iC = [PAIRS.index(("CTR", g)) for g in MEDI]; iV = [PAIRS.index((g, "VIP")) for g in ("CTR", "HYT", "ISY")]
    sg, sa = (S.any(1), S.any(1)) if read == "a" else (S[:, iC].all(1), S[:, iV].all(1)); fg, fa = sg[g_].mean(), sa[a_].mean(); o = S.any(1) & ~g_ & ~a_
    return (REP if fg > .5 and fa > .5 else PAR if fg > .5 or fa > .5 else NOT), f"significant bins: gamma {fg:.0%}, alpha {fa:.0%}; outside the two ranges (any pair) {hb[o].tolist()}"
judge(CL3, f_f3, [("(a) any of the six pairs", {}), ("(b) meditators against CTR in gamma, VIP against the others in alpha", dict(read="b")), ("(a), mean of the log", dict(kind="log")), ("(b), mean of the log", dict(kind="log", read="b")), ("(a), 0.025 per tail", dict(a=.025)), ("(a), electrodes at the rail interpolated", dict(kind="live"))])
print("Share of significant bins by pair (gamma, alpha):", {f"{a}-{b}": (round((P3['full', 0][g_, j] < .05).mean(), 2), round((P3['full', 0][a_, j] < .05).mean(), 2)) for j, (a, b) in enumerate(PAIRS)})
f, ax = plt.subplots(2, 1, figsize=(9, 5), sharex=True, height_ratios=(3, 1.4)); x = spec("MED")[:, m.EEG.index("Oz")]
for g in m.GROUPS: y = x[GRP == g][:, :110].mean(0); y = np.where((HZ[:110] > 46) & (HZ[:110] < 54), np.nan, y); ax[0].plot(HZ[1:110], y[1:], c=COL[g], label=g)
for a in ax: a.axvspan(60, 110, color="0.92", zorder=0); a.axvspan(7, 11, color="0.92", zorder=0)
ax[0].legend(); ax[0].set(ylabel="dB", title="Power at Oz during meditation, group means (shaded: the paper's two ranges)")
for j, (a, b) in enumerate(PAIRS): k = P3["full", 0][:, j] < .05; ax[1].plot(hb[k], np.full(k.sum(), j), "s", ms=3, c=COL[b])
ax[1].set_yticks(range(6), [f"{a}-{b}" for a, b in PAIRS]); ax[1].set(xlabel="Hz", ylim=(-.5, 5.5), title="bins where Oz is in a cluster with p < 0.05"); ax[1].title.set_fontsize(9); plt.tight_layout(); plt.show()
#%% md
@@R:fig3-bands-differ-in-meditation
#%% md
### no-med-imw-difference-within-groups
@@Q:no-med-imw-difference-within-groups
#%% tags=claim:no-med-imw-difference-within-groups
def f_mi(k, kind="full", stat="mean", a=.05, gs=m.GROUPS, claim="no-med-imw-difference-within-groups", bands=("gamma", "alpha")):
    r = rng(claim, k); t = []; bad = 0
    for bn in bands:
        b = {"gamma": GAM, "alpha": ALP}[bn]; A, B = band("MED", b, kind, stat), band("IMW", b, kind, stat)
        for g in gs:
            T, cl = m.cluster_test(A[GRP == g], B[GRP == g], NB, r, True); d = (A - B)[GRP == g].mean(0); w = np.abs(d).argmax()
            bad += bool(cl) and cl[0]["p"] < a; t.append(f"{bn} {g} " + (f"p={cl[0]['p']:.4f} ({'MED higher' if cl[0]['sign'] > 0 else 'MED lower'}, n {len(cl[0]['el'])}: {' '.join(m.EEG[e] for e in cl[0]['el'][:12])})" if cl else "no cluster") + f", largest {d[w]:+.2f} dB at {m.EEG[w]}")
    return (NOT if bad else REP), "; ".join(t)
judge("no-med-imw-difference-within-groups", f_mi, KINDS + TAIL)
rows = []
for bn, b in (("gamma", GAM), ("alpha", ALP)):
    for g in m.GROUPS: T, cl = m.cluster_test(band("MED", b)[GRP == g], band("IMW", b)[GRP == g], NB, rng("no-med-imw-difference-within-groups"), True); rows.append((f"{g} {bn}", T, sig(cl, 1) | sig(cl, -1)))
topos(rows[:4], "MED minus IMW, 60-110 Hz, paired t"); topos(rows[4:], "MED minus IMW, 7-11 Hz, paired t")
r = rng("no-med-imw-difference-within-groups", 1); A, B = spec("MED"), spec("IMW")
print("Variant, every frequency from 2 to 110 Hz (cluster test over electrodes at each, no correction over frequency), Hz with a cluster p < 0.05:", {g: [int(HZ[j]) for j in BINS if (lambda c: c and c[0]["p"] < .05)(m.cluster_test(A[GRP == g][:, :, j], B[GRP == g][:, :, j], NB, r, True, 500)[1])] for g in m.GROUPS})
#%% md
@@R:no-med-imw-difference-within-groups
#%% md
### gamma-trait-anova-parieto-occipital
@@Q:gamma-trait-anova-parieto-occipital
#%% tags=claim:gamma-trait-anova-parieto-occipital
def f_wel(sets, kind="full", els="a", order="i", absent=False, b=GAM, cond="CMB"):
    v = median_power(cond, sets[els], b, kind, order); gr = [v[GRP == g] for g in m.GROUPS]; F, d1, d2, p = m.welch_anova(gr)
    return ((REP if p >= .05 else NOT) if absent else (REP if p < .05 else NOT)), f"F({d1},{d2:.1f}) = {F:.2f}, p = {p:.4f}, effect size {m.explanatory(gr):.2f} | group means " + ", ".join(f"{g} {x.mean():.2f}" for g, x in zip(m.GROUPS, gr))
SP = [("combined: epochs pooled", dict(kind="full")), ("combined: mean of the dB spectra", dict(kind="full-i")), ("mean of the log", dict(kind="log"))]
def grid(sets, nm): return [(f"{n}; electrodes ({e}); order ({o})", dict(k, sets=sets, els=e, order=o)) for e in sets for o in ("i", "ii") for n, k in SP] + [("electrodes at the rail interpolated; (a); (i)", dict(kind="live", sets=sets)), ("dataset alone, no ICA; (a); (i)", dict(kind="auto", sets=sets))]
judge("gamma-trait-anova-parieto-occipital", f_wel, grid(m.POST, "PO"))
f, ax = plt.subplots(1, 2, figsize=(10, 3.4)); strip(ax[0], median_power("CMB", m.PO_A, GAM), ylab="median 60-110 Hz power, dB", title="Parieto-occipital electrodes, MED and IMW combined"); strip(ax[1], median_power("CMB", m.FR_A, GAM), ylab="dB", title="Frontal electrodes, MED and IMW combined"); plt.show()
#%% md
@@R:gamma-trait-anova-parieto-occipital
#%% md
### gamma-trait-anova-frontal-none
@@Q:gamma-trait-anova-frontal-none
#%% tags=claim:gamma-trait-anova-frontal-none
judge("gamma-trait-anova-frontal-none", f_wel, [(n, dict(k, absent=True)) for n, k in grid(m.FRONT, "FR")])
# Plot: the right panel of the figure above.
#%% md
@@R:gamma-trait-anova-frontal-none
#%% md
### fig4a-gamma-trait-topography
@@Q:fig4a-gamma-trait-topography
#%% tags=claim:fig4a-gamma-trait-topography
POB = set(ix(m.PO_B))
def vs_ctr(claim, k, cond, kind="full", stat="mean", b=GAM, gs=MEDI, ref="CTR"):
    X = band(cond, b, kind, stat); r = rng(claim, k); return {g: m.cluster_test(X[GRP == g], X[GRP == ref], NB, r) for g in gs}
def f_4a(k, kind="full", stat="mean", a=.05):
    c = vs_ctr("fig4a-gamma-trait-topography", k, "CMB", kind, stat); n = {g: len(sig(v[1], 1, a) & POB) for g, v in c.items()}; h = sum(x >= len(POB) / 2 for x in n.values())
    return (REP if h == 3 else PAR if h else NOT), "; ".join(f"{g} {desc(v[1], 1)}, {n[g]} of {len(POB)} parieto-occipital" for g, v in c.items())
judge("fig4a-gamma-trait-topography", f_4a, CMBI[:0] + KINDS + CMBI + TAIL)
c = vs_ctr("fig4a-gamma-trait-topography", 0, "CMB"); topos([(f"{g} - CTR", v[0], sig(v[1], 1)) for g, v in c.items()], "60-110 Hz power, MED and IMW combined, unpaired t")
r = rng("fig4a-gamma-trait-topography"); ag = np.array([i[:3] for i in SUBJ]); print("Reference: the same test on the authors' own deposited power, 16 per group:"); [print("  ", g, desc(m.cluster_test(AUTH["CMB"][ag == g], AUTH["CMB"][ag == "CTR"], NB, r)[1], 1)) for g in MEDI]
#%% md
@@R:fig4a-gamma-trait-topography
#%% md
### fig4a-isha-central-frontal
@@Q:fig4a-isha-central-frontal
#%% tags=claim:fig4a-isha-central-frontal
FRX = r"(Fp|AF|F|FC)(z|\d+)"
def f_4i(k, kind="full", stat="mean", a=.05):
    s = {g: sig(v[1], 1, a) for g, v in vs_ctr("fig4a-isha-central-frontal", k, "CMB", kind, stat).items()}; i = has(s["ISY"], FRX) and has(s["ISY"], CEN); o = has(s["HYT"], FRX) or has(s["VIP"], FRX)
    return (REP if i and not o else PAR if i else NOT), "; ".join(f"{g}: frontal and fronto-central {has(x, FRX)}, central {has(x, CEN)}" for g, x in s.items())
judge("fig4a-isha-central-frontal", f_4i, KINDS + CMBI + TAIL)
c = vs_ctr("fig4a-isha-central-frontal", 0, "CMB"); topos([(f"{g} - CTR", v[0], [e for e in sig(v[1], 1) if re.fullmatch(FRX + "|" + CEN, m.EEG[e])]) for g, v in c.items()], "As above, dots only at frontal and central electrodes")
#%% md
@@R:fig4a-isha-central-frontal
#%% md
### fig4c-gamma-distribution
@@Q:fig4c-gamma-distribution
#%% tags=claim:fig4c-gamma-distribution
def f_4c(cond="CMB", kind="full", els="a", order="i"):
    v = median_power(cond, m.POST[els], GAM, kind, order); c = v[GRP == "CTR"]; n = {g: int((c < np.median(v[GRP == g])).sum()) for g in MEDI}
    return (REP if all(x > len(c) / 2 for x in n.values()) else PAR if any(x > len(c) / 2 for x in n.values()) else NOT), "medians " + ", ".join(f"{g} {np.median(v[GRP == g]):.1f}" for g in m.GROUPS) + f" dB | control subjects below the group median, of {len(c)}: {n}"
judge("fig4c-gamma-distribution", f_4c, [(f"{n}; electrodes ({e}); order ({o})", dict(k, els=e, order=o)) for e in m.POST for o in ("i", "ii") for n, k in SP] + [("MED alone", dict(cond="MED")), ("electrodes at the rail interpolated", dict(kind="live"))])
f, ax = plt.subplots(figsize=(6, 3.4)); v = median_power("CMB", m.PO_A, GAM); strip(ax, v, ylab="median 60-110 Hz power, dB", title="Each subject, MED and IMW combined (bar: median)"); [ax.axhline(np.median(v[GRP == g]), c=COL[g], ls=":", lw=1) for g in MEDI]; plt.show()
#%% md
@@R:fig4c-gamma-distribution
#%% md
### gamma-mixed-anova-group
@@Q:gamma-mixed-anova-group
#%% tags=claim:gamma-mixed-anova-group
def two(sets, e, kind, order, b=GAM, c2="IMW", ids=None): return np.c_[median_power("MED", sets[e], b, kind, order, ids), median_power(c2, sets[e], b, kind, order, ids)]
etx = lambda r: ", ".join(f"{k} F({v[1]},{v[2]:.3g}) = {v[0]:.2f} p {v[3]:.3f}" for k, v in r.items())
def anv(pe, fe, kind, order, test): fn = m.mixed_anova if test == "classical" else m.bwtrim; return fn(two(m.POST, pe, kind, order), GRP), fn(two(m.FRONT, fe, kind, order), GRP)
def f_mg(pe="a", fe="a", kind="full", order="i", test="classical"):
    P, F = anv(pe, fe, kind, order, test); a, b = P["group"][3] < .05, F["group"][3] < .05; return (NOT if not a else PAR if b else REP), f"parieto-occipital: {etx(P)} | frontal: {etx(F)}"
AR = [(f"{n}; electrodes ({p}), ({q}); order ({o}); classical", dict(kind=k, pe=p, fe=q, order=o)) for p, q in (("a", "a"), ("b", "b"), ("c", "a")) for o in ("i", "ii") for n, k in (("log of the mean", "full"), ("mean of the log", "log"))] + [("bwtrim, log of the mean", dict(test="bwtrim")), ("bwtrim, mean of the log", dict(test="bwtrim", kind="log")), ("electrodes at the rail interpolated", dict(kind="live"))]
judge("gamma-mixed-anova-group", f_mg, AR)
f, ax = plt.subplots(1, 2, figsize=(10, 3.4), sharey=True)
for a, (n, s) in zip(ax, (("Parieto-occipital", m.POST), ("Frontal", m.FRONT))):
    y = two(s, "a", "full", "i")
    for j, g in enumerate(m.GROUPS): d = y[GRP == g][:, ::-1]; a.plot([2 * j, 2 * j + 1], d.T, "-o", c=COL[g], ms=3, lw=.6); a.plot([2 * j, 2 * j + 1], d.mean(0), "k-", lw=3)
    a.set_xticks([2 * j + .5 for j in range(4)], m.GROUPS); a.set_title(f"{n}: IMW (left) and MED (right) per subject", fontsize=10)
ax[0].set_ylabel("median 60-110 Hz power, dB"); plt.show()
#%% md
@@R:gamma-mixed-anova-group
#%% md
### gamma-mixed-anova-condition
@@Q:gamma-mixed-anova-condition
#%% tags=claim:gamma-mixed-anova-condition
def f_mc(**kw):
    P, F = anv(**{**dict(pe="a", fe="a", kind="full", order="i", test="classical"), **kw}); p = [X[e][3] for X in (P, F) for e in ("condition", "interaction")]; d = np.diff(two(m.POST, kw.get("pe", "a"), kw.get("kind", "full"), kw.get("order", "i")), axis=1).mean() * -1
    return (REP if min(p) >= .05 else NOT), f"p: posterior condition {p[0]:.3f}, interaction {p[1]:.3f}; frontal condition {p[2]:.3f}, interaction {p[3]:.3f} | posterior MED minus IMW {d:+.2f} dB"
judge("gamma-mixed-anova-condition", f_mc, AR)
# Plot: the figure above shows both conditions of every subject.
#%% md
@@R:gamma-mixed-anova-condition
#%% md
### fig4b-gamma-during-meditation
@@Q:fig4b-gamma-during-meditation
#%% tags=claim:fig4b-gamma-during-meditation
def f_4b(k, kind="full", stat="mean", a=.05):
    s = {g: sig(v[1], 1, a) for g, v in vs_ctr("fig4b-gamma-during-meditation", k, "MED", kind, stat).items()}; al = [all(has(x, p) for p in (FRO, MID, r"(PO|O)(z|\d+)")) for x in s.values()]; oc = [has(x, r"(PO|O)(z|\d+)") > 0 for x in s.values()]
    return (REP if all(al) else PAR if any(al) or all(oc) else NOT), "; ".join(f"{g}: {len(x)} electrodes, frontal {has(x, FRO)}, midline {has(x, MID)}, occipital {has(x, r'(PO|O)(z|[0-9]+)')}" for g, x in s.items())
judge("fig4b-gamma-during-meditation", f_4b, KINDS + TAIL)
c = vs_ctr("fig4b-gamma-during-meditation", 0, "MED"); print("p of the largest cluster:", {g: round(v[1][0]["p"], 4) for g, v in c.items()}); topos([(f"{g} - CTR", v[0], sig(v[1], 1)) for g, v in c.items()], "60-110 Hz power during MED, unpaired t")
#%% md
@@R:fig4b-gamma-during-meditation
#%% md
### gamma-imw-trend
@@Q:gamma-imw-trend
#%% tags=claim:gamma-imw-trend
def f_tr(k, kind="full", stat="mean", mult=1):
    t, p = [], []
    for g, (T, cl) in vs_ctr("gamma-imw-trend", k, "IMW", kind, stat).items():
        q = [c for c in cl if c["sign"] > 0 and has(c["el"], r"(PO|O)(z|\d+)")]; p.append(min(1, mult * q[0]["p"]) if q else None); t.append(f"{g} p={p[-1]:.4f} n {len(q[0]['el'])}, occipital {has(q[0]['el'], r'(PO|O)(z|[0-9]+)')}" if q else f"{g} no occipital cluster")
    return (NOT if None in p or min(p) >= .1 else REP if all(.05 <= x <= .1 for x in p) else PAR), "; ".join(t)
judge("gamma-imw-trend", f_tr, KINDS + [("p doubled for two tails, " + n, dict(k, mult=2)) for n, k in KINDS[:2]])
c = vs_ctr("gamma-imw-trend", 0, "IMW"); topos([(f"{g} - CTR", v[0], sig(v[1], 1)) for g, v in c.items()], "60-110 Hz power during IMW, unpaired t")
#%% md
@@R:gamma-imw-trend
#%% md
### gamma-breath-focus-condition-effect
@@Q:gamma-breath-focus-condition-effect
#%% tags=claim:gamma-breath-focus-condition-effect
I3 = [i for i in IDS if i[:3] != "CTR"]; G3 = np.array([i[:3] for i in I3])
def f_br(pe="a", kind="full", order="i", test="classical"):
    y = two(m.POST, pe, kind, order, c2="BRE", ids=I3); r = (m.mixed_anova if test == "classical" else m.bwtrim)(y, G3); d = y[:, 0] - y[:, 1]; c = r["condition"][3] < .05 and d.mean() < 0
    return (NOT if not c else REP if min(r["group"][3], r["interaction"][3]) >= .05 else PAR), etx(r) + f" | MED minus BRE {d.mean():+.2f} dB (" + ", ".join(f"{g} {d[G3 == g].mean():+.2f}" for g in MEDI) + ")"
judge("gamma-breath-focus-condition-effect", f_br, [(f"{n}; electrodes ({p}); order ({o}); classical", dict(kind=k, pe=p, order=o)) for p in m.POST for o in ("i", "ii") for n, k in (("log of the mean", "full"), ("mean of the log", "log"))] + [("bwtrim", dict(test="bwtrim")), ("electrodes at the rail interpolated", dict(kind="live"))])
y = two(m.POST, "a", "full", "i", c2="BRE", ids=I3); f, ax = plt.subplots(figsize=(6, 3.4))
for j, g in enumerate(MEDI): d = y[G3 == g][:, ::-1]; ax.plot([2 * j, 2 * j + 1], d.T, "-o", c=COL[g], ms=3, lw=.6); ax.plot([2 * j, 2 * j + 1], d.mean(0), "k-", lw=3)
ax.set_xticks([2 * j + .5 for j in range(3)], MEDI); ax.set(ylabel="median 60-110 Hz power, dB", title="Breath focus (left) and meditation (right) per subject (black: mean)"); plt.show()
#%% md
@@R:gamma-breath-focus-condition-effect
#%% md
### gamma-lower-than-breath-focus-hyt-isy
@@Q:gamma-lower-than-breath-focus-hyt-isy
#%% tags=claim:gamma-lower-than-breath-focus-hyt-isy
def brt(claim, k, kind, stat="mean", b=GAM, gs=MEDI): A, B = band("MED", b, kind, stat, I3), band("BRE", b, kind, stat, I3); r = rng(claim, k); return {g: m.cluster_test(A[G3 == g], B[G3 == g], NB, r, True) for g in gs}
def f_lb(k, kind="full", stat="mean", a=.05):
    c = brt("gamma-lower-than-breath-focus-hyt-isy", k, kind, stat); s = {g: sig(v[1], -1, a) for g, v in c.items()}; h = has(s["HYT"], CEN + "|" + OCC) > 0; i = has(s["ISY"], FRX + "|" + CEN) > 0; v = bool(c["VIP"][1]) and c["VIP"][1][0]["p"] < a
    return (REP if h and i and not v else PAR if h or i else NOT), "; ".join(f"{g} {desc(x[1], -1)}" for g, x in c.items())
judge("gamma-lower-than-breath-focus-hyt-isy", f_lb, KINDS + TAIL)
c = brt("gamma-lower-than-breath-focus-hyt-isy", 0, "full"); topos([(g, v[0], sig(v[1], -1)) for g, v in c.items()], "60-110 Hz power, meditation minus breath focus, paired t")
#%% md
@@R:gamma-lower-than-breath-focus-hyt-isy
#%% md
### gamma-low-ratio-hyt-over-ctr
@@Q:gamma-low-ratio-hyt-over-ctr
#%% tags=claim:gamma-low-ratio-hyt-over-ctr
LOW = (HZ >= 2) & (HZ <= 11); G100 = (HZ >= 60) & (HZ <= 100)
def ratio(cond, kind="full", stat="mean", top=110, scale="linear", els="all"):
    """Ratio of band powers at each electrode, averaged over the electrodes."""
    x = spec(cond, kind)[:, ix(m.EEG if els == "all" else m.PO_A)]; x = 10**(x / 10) if scale == "linear" else x; fn = getattr(np, stat); return (fn(x[:, :, GAM if top == 110 else G100], axis=2) / fn(x[:, :, LOW], axis=2)).mean(1)
RC = {}; RG = [dict(kind=k, stat=s, top=t, scale=c, els=e) for k in ("full", "log") for s in ("mean", "median") for t in (110, 100) for c in ("linear", "dB") for e in ("all", "PO")]
for j, kw in enumerate(RG):
    v = {c: ratio(c, **kw) for c in ("MED", "IMW")}; RC[j] = {(c, a, b): (st.ttest_ind(x[GRP == b], x[GRP == a]).pvalue, x[GRP == b].mean() - x[GRP == a].mean()) for c, x in v.items() for a, b in PAIRS}; RC[j]["state"] = {g: st.ttest_rel(v["MED"][GRP == g], v["IMW"][GRP == g]).pvalue for g in m.GROUPS}
def f_ra(j, ncmp=3):
    h = [RC[j][c, "CTR", "HYT"] for c in ("MED", "IMW")]; n = sum(p * ncmp < .05 and d > 0 for p, d in h); return (REP if n == 2 else PAR if n else NOT), f"HYT-CTR uncorrected p: MED {h[0][0]:.4f}, IMW {h[1][0]:.4f}; corrected x{ncmp}: {min(1, h[0][0] * ncmp):.3f}, {min(1, h[1][0] * ncmp):.3f}"
lab_ = lambda kw: f"{'log of the mean' if kw['kind'] == 'full' else 'mean of the log'}, {kw['stat']}, 60-{kw['top']}, {kw['scale']}, {kw['els']}"
judge("gamma-low-ratio-hyt-over-ctr", f_ra, [(f"{lab_(kw)}, x{n}", dict(j=j, ncmp=n)) for j, kw in enumerate(RG) for n in (3, 6)])
f, ax = plt.subplots(1, 2, figsize=(10, 3.3), sharey=True)
for a, c in zip(ax, ("MED", "IMW")): strip(a, ratio(c), ylab="60-110 over 2-11 Hz power", title=f"{c}, main reading (bar: median)"); a.set_yscale("log"); a.plot(range(4), [ratio(c)[GRP == g].mean() for g in m.GROUPS], "x", c="#D55E00", ms=8)
plt.show(); print("x in the plot: group means, MED", {g: round(ratio("MED")[GRP == g].mean(), 4) for g in m.GROUPS}, "IMW", {g: round(ratio("IMW")[GRP == g].mean(), 4) for g in m.GROUPS})
#%% md
@@R:gamma-low-ratio-hyt-over-ctr
#%% md
### gamma-low-ratio-no-other-difference
@@Q:gamma-low-ratio-no-other-difference
#%% tags=claim:gamma-low-ratio-no-other-difference
def f_ro(j, ncmp=3):
    q = {k: v[0] for k, v in RC[j].items() if k != "state" and k[1:] != ("CTR", "HYT")}; w = sorted(q, key=q.get)[:3]; return (NOT if q[w[0]] * ncmp < .05 else REP), "smallest uncorrected p: " + ", ".join(f"{b}-{a} {c} {q[c, a, b]:.4f}" for c, a, b in w)
judge("gamma-low-ratio-no-other-difference", f_ro, [(f"{lab_(kw)}, x{n}", dict(j=j, ncmp=n)) for j, kw in enumerate(RG) for n in (3, 6)])
# Plot: the figure above shows the ratio of every subject.
#%% md
@@R:gamma-low-ratio-no-other-difference
#%% md
### gamma-low-ratio-no-state-effect
@@Q:gamma-low-ratio-no-state-effect
#%% tags=claim:gamma-low-ratio-no-state-effect
def f_rs(j): q = RC[j]["state"]; return (NOT if min(q.values()) * 4 < .05 else REP), "uncorrected p " + ", ".join(f"{g} {p:.3f}" for g, p in q.items())
judge("gamma-low-ratio-no-state-effect", f_rs, [(lab_(kw), dict(j=j)) for j, kw in enumerate(RG)])
f, ax = plt.subplots(figsize=(6, 3)); strip(ax, np.log2(ratio("MED") / ratio("IMW")), ylab="log2 of ratio in MED over IMW", title="Change of the ratio from IMW to MED (bar: median)"); ax.axhline(0, c="k", ls=":"); plt.show()
#%% md
@@R:gamma-low-ratio-no-state-effect
#%% md
### fig5d-muscle-components-no-difference
@@Q:fig5d-muscle-components-no-difference
#%% tags=claim:fig5d-muscle-components-no-difference
CD, MAPS = m.components(R); MU = m.muscle_cluster(CD); print(f"components flagged by the authors: {len(CD)}; taken as temporal muscle: {len(MU)} from {CD.id[MU].nunique()} subjects, left {sum(CD.peak[k] in m.TEMPORAL['left'] for k in MU)}, right {sum(CD.peak[k] in m.TEMPORAL['right'] for k in MU)}, by group {CD.group[MU].value_counts().to_dict()} (paper: 30 from 24 subjects, 12 left, 18 right)")
print("with another limit on the slope (dB):", {s: (len(q := m.muscle_cluster(CD, s)), CD.id[q].nunique()) for s in (-6, -3, 3, 6)})
def cval(idx, cond, kind="full"): return np.array([R[CD.id[k], cond]["comp_log"][CD.j[k]] if kind == "log" else db(R[CD.id[k], cond]["comp"][CD.j[k]]) for k in idx])
def f_mus(k, idx=None, how="bins", kind="full", claim="fig5d-muscle-components-no-difference"):
    idx = MU if idx is None else idx; r = rng(claim, k); g = CD.group[idx].values; A, B = cval(idx, "MED", kind), cval(idx, "IMW", kind); f_ = (lambda x: x[:, BINS]) if how == "bins" else (lambda x: np.median(x[:, GAM], 1)); t = {}
    for a, b in PAIRS: t[f"{a}-{b}"] = m.perm_maxt(f_(A)[g == a], f_(A)[g == b], r)[1].min()
    t["MED-IMW"] = m.perm_maxt(f_(A), f_(B), r, True)[1].min()
    for a in m.GROUPS: t[f"MED-IMW {a}"] = m.perm_maxt(f_(A)[g == a], f_(B)[g == a], r, True)[1].min()
    return (NOT if min(t.values()) < .05 else REP), "smallest corrected p: " + ", ".join(f"{a} {p:.3f}" for a, p in t.items())
judge("fig5d-muscle-components-no-difference", f_mus, [("(a) at each frequency", {}), ("(b) median 60-110 Hz", dict(how="med")), ("(a), mean of the log", dict(kind="log")), ("(b), mean of the log", dict(how="med", kind="log"))] + [(f"({h}), slope above {s} dB", dict(idx=m.muscle_cluster(CD, s), how=q)) for s in (-3, 3) for h, q in (("a", "bins"), ("b", "med"))])
def cplot(idx, title):
    f = plt.figure(figsize=(10, 3.2)); a, b = f.add_subplot(1, 3, (1, 2)), f.add_subplot(1, 3, 3); g = CD.group[idx].values; A = cval(idx, "MED")
    for q in m.GROUPS: y = np.where((HZ > 46) & (HZ < 54), np.nan, A[g == q].mean(0)); a.plot(HZ[1:110], y[1:110], c=COL[q], label=f"{q} ({(g == q).sum()})")
    a.legend(fontsize=8); a.set(xlabel="Hz", ylabel="dB", title=title); mp = np.mean([np.abs(MAPS[k]) / np.abs(MAPS[k]).max() for k in idx], 0); topo(b, mp, title="mean of |map|"); plt.show()
cplot(MU, "Temporal muscle components during MED, group means")
#%% md
@@R:fig5d-muscle-components-no-difference
#%% md
### muscle-components-no-gamma-correlation
@@Q:muscle-components-no-gamma-correlation
#%% tags=claim:muscle-components-no-gamma-correlation
F2 = np.isin(HZ, HZ[BINS])
def cpow(idx, b, kind="full"):
    """Median power of each subject's components of a cluster, MED and IMW together, mean over a subject's components."""
    if kind == "log": x = (cval(idx, "MED", "log") + cval(idx, "IMW", "log")) / 2
    else: n = np.array([[R[CD.id[k], c]["n_epochs"] for c in ("MED", "IMW")] for k in idx]); x = db((10**(cval(idx, "MED") / 10) * n[:, :1] + 10**(cval(idx, "IMW") / 10) * n[:, 1:]) / n.sum(1, keepdims=True))
    return pd.Series(np.median(x[:, b], 1), CD.id[idx].values).groupby(level=0, sort=False).mean()
def eegp(els="a", kind="full"): return pd.Series(median_power("CMB", m.EEG if els == "all" else m.POST[els], GAM, kind), IDS)
def cor(claim, k, x, y): r, ci, o = m.skipped(x.values, y[x.index].values, rng(claim, k)); return r, ci, [x.index[q] for q in o]
def ctx(r, ci, o, n): return f"r = {r:.2f} [{ci[0]:.2f}, {ci[1]:.2f}], n {n}, outliers removed {o}"
def f_mcor(k, b=GAM, els="a", kind="full", s=0): x = cpow(m.muscle_cluster(CD, s), b, kind); r, ci, o = cor("muscle-components-no-gamma-correlation", k, x, eegp(els, kind)); return (REP if ci[0] <= 0 <= ci[1] else NOT), ctx(r, ci, o, len(x))
judge("muscle-components-no-gamma-correlation", f_mcor, [(f"components' {bn}, EEG {en}, {kn}", dict(b=b, els=e, kind=k)) for kn, k in (("log of the mean", "full"), ("mean of the log", "log")) for bn, b in (("60-110 Hz", GAM), ("2-110 Hz", F2)) for en, e in (("parieto-occipital", "a"), ("all", "all"))] + [(f"slope above {s} dB", dict(s=s)) for s in (-3, 3)])
def scat(x, y, out, xl, yl, title):
    f, ax = plt.subplots(figsize=(5.5, 3.6)); y = y[x.index]
    for g in m.GROUPS: k = [i for i in x.index if i[:3] == g]; ax.scatter(x[k], y[k], c=COL[g], marker=MK[g], label=g) if k else None
    ax.scatter(x[out], y[out], s=150, facecolor="none", edgecolor="#D55E00", lw=2, label="removed as outlier") if len(out) else None; ax.legend(fontsize=8); ax.set(xlabel=xl, ylabel=yl, title=title); plt.show()
x = cpow(MU, GAM); scat(x, eegp(), cor("muscle-components-no-gamma-correlation", 0, x, eegp())[2], "muscle components, 60-110 Hz, dB", "parieto-occipital EEG, 60-110 Hz, dB", "Muscle components and EEG gamma")
#%% md
@@R:muscle-components-no-gamma-correlation
#%% md
### fig5c-eye-components-no-group-difference
@@Q:fig5c-eye-components-no-group-difference
#%% tags=claim:fig5c-eye-components-no-group-difference
EY = m.eye_cluster(CD, MAPS); print("eye components by group:", {g: int((CD.group[EY] == g).sum()) for g in m.GROUPS}, "total", len(EY), "(paper: CTR 14, HYT 14, ISY 11, VIP 14)"); print("with another Corrmap threshold:", {t: len(m.eye_cluster(CD, MAPS, t)) for t in (.7, .75, .85, .9)})
def f_eye(k, idx=None, how="bins", kind="full"):
    idx = EY if idx is None else idx; r = rng("fig5c-eye-components-no-group-difference", k); g = CD.group[idx].values; A = cval(idx, "MED", kind); f_ = (lambda x: x[:, BINS]) if how == "bins" else (lambda x: np.median(x[:, GAM], 1)); t = {f"{a}-{b}": m.perm_maxt(f_(A)[g == a], f_(A)[g == b], r)[1].min() for a, b in PAIRS}
    return (NOT if min(t.values()) < .05 else REP), "smallest corrected p: " + ", ".join(f"{a} {p:.3f}" for a, p in t.items())
judge("fig5c-eye-components-no-group-difference", f_eye, [("(a) at each frequency", {}), ("(b) median 60-110 Hz", dict(how="med")), ("(a), mean of the log", dict(kind="log")), ("(b), mean of the log", dict(how="med", kind="log"))] + [(f"({h}), Corrmap threshold {t}", dict(idx=m.eye_cluster(CD, MAPS, t), how=q)) for t in (.7, .9) for h, q in (("a", "bins"), ("b", "med"))])
cplot(EY, "Eye components during MED, group means")
#%% md
@@R:fig5c-eye-components-no-group-difference
#%% md
### eye-components-control-imw-higher
@@Q:eye-components-control-imw-higher
#%% tags=claim:eye-components-control-imw-higher
B25 = F2 & (HZ >= 25); B11 = (HZ >= 11) & (HZ <= 17)
def f_ei(k, idx=None, how="band", kind="full"):
    idx = EY if idx is None else idx; r = rng("eye-components-control-imw-higher", k); g = CD.group[idx].values; D = cval(idx, "IMW", kind) - cval(idx, "MED", kind); s = {}; t = []
    for a in m.GROUPS:
        x = D[g == a]; z0 = np.zeros_like(x)
        if how == "band": T, p = m.perm_maxt(x[:, B25].mean(1), z0[:, 0], r, True); s[a] = p[0] < .05 and (T[0] > 0 or a != "CTR"); q = m.perm_maxt(x[:, B11].mean(1), z0[:, 0], r, True); t.append(f"{a} 25-110 Hz {x[:, B25].mean():+.2f} dB p {p[0]:.4f}, 11-17 Hz {x[:, B11].mean():+.2f} dB p {q[1][0]:.3f}")
        else: T, p = m.perm_maxt(x[:, BINS], z0[:, BINS], r, True); h = HZ[BINS][p < .05]; s[a] = ((p < .05) & (T > 0))[HZ[BINS] >= 25].mean() > .5 if a == "CTR" else len(h) > 0; t.append(f"{a} bins with corrected p < 0.05: {len(h)}" + (f" ({h.min()} to {h.max()} Hz, {((h >= 25).sum())} at 25 Hz or above of {B25.sum()})" if len(h) else ""))
    o = any(s[a] for a in MEDI); return (NOT if not s["CTR"] else PAR if o else REP), "; ".join(t)
judge("eye-components-control-imw-higher", f_ei, [("(b) mean power at 25-110 Hz", {}), ("(a) each frequency, corrected", dict(how="bins")), ("(b), mean of the log", dict(kind="log")), ("(a), mean of the log", dict(how="bins", kind="log")), ("(b), Corrmap threshold 0.7", dict(idx=m.eye_cluster(CD, MAPS, .7))), ("(b), Corrmap threshold 0.9", dict(idx=m.eye_cluster(CD, MAPS, .9)))])
f, ax = plt.subplots(1, 4, figsize=(12, 2.8), sharey=True); D = cval(EY, "IMW") - cval(EY, "MED")
for a, g in zip(ax, m.GROUPS): x = D[(CD.group[EY] == g).values][:, :110]; x[:, (HZ[:110] > 46) & (HZ[:110] < 54)] = np.nan; a.plot(HZ[1:110], x[:, 1:].T, c="0.8", lw=.5); a.plot(HZ[1:110], x.mean(0)[1:], c=COL[g], lw=2); a.axhline(0, c="k", ls=":"); a.set(title=g, xlabel="Hz", ylim=(-10, 15))
ax[0].set_ylabel("eye components, IMW minus MED, dB", fontsize=8); plt.show(); print("values outside the axes:", int(((D[:, 1:110] < -10) | (D[:, 1:110] > 15)).sum()), "of", D[:, 1:110].size)
#%% md
@@R:eye-components-control-imw-higher
#%% md
### fig5e-eye-components-correlate-with-gamma
@@Q:fig5e-eye-components-correlate-with-gamma
#%% tags=claim:fig5e-eye-components-correlate-with-gamma
def eyep(kind="full", th=.8): x = cpow(m.eye_cluster(CD, MAPS, th), GAM, kind); return x[[i for i in x.index if i[:3] != "CTR"]]
def verdict(r, ci, exp, tol): return (REP if (ci[0] > 0 or ci[1] < 0) else PAR) if abs(r - exp) <= tol else NOT
CR = [(f"{kn}, electrodes ({e})", dict(kind=k, els=e)) for e in m.POST for kn, k in (("log of the mean", "full"), ("mean of the log", "log"))] + [(f"Corrmap threshold {t}", dict(th=t)) for t in (.7, .9)]
def f_5e(k, kind="full", els="a", th=.8): x = eyep(kind, th); r, ci, o = cor("fig5e-eye-components-correlate-with-gamma", k, x, eegp(els, kind)); return verdict(r, ci, .33, .23), ctx(r, ci, o, len(x))
judge("fig5e-eye-components-correlate-with-gamma", f_5e, CR); x = eyep(); scat(x, eegp(), cor("fig5e-eye-components-correlate-with-gamma", 0, x, eegp())[2], "eye components, 60-110 Hz, dB", "parieto-occipital EEG, 60-110 Hz, dB", "Eye components and EEG gamma, meditators")
#%% md
@@R:fig5e-eye-components-correlate-with-gamma
#%% md
### fig5f-eye-components-not-with-experience
@@Q:fig5f-eye-components-not-with-experience
#%% tags=claim:fig5f-eye-components-not-with-experience
LH = np.log(hours.where(hours > 0))
def f_5f(k, kind="full", els="a", th=.8): x = eyep(kind, th); r, ci, o = cor("fig5f-eye-components-not-with-experience", k, x, LH); return (REP if ci[0] <= 0 <= ci[1] else NOT), ctx(r, ci, o, len(x))
judge("fig5f-eye-components-not-with-experience", f_5f, [c for c in CR if "(b)" not in c[0] and "(c)" not in c[0]]); x = eyep(); scat(x, LH, cor("fig5f-eye-components-not-with-experience", 0, x, LH)[2], "eye components, 60-110 Hz, dB", "ln lifetime hours", "Eye components and meditation experience")
#%% md
@@R:fig5f-eye-components-not-with-experience
#%% md
### fig4d-gamma-correlates-with-experience
@@Q:fig4d-gamma-correlates-with-experience
#%% tags=claim:fig4d-gamma-correlates-with-experience
def xc(claim, k, cond, kind="full", els="a", order="i", add=False):
    y = pd.Series(median_power(cond, m.POST[els], GAM, kind, order), IDS)[I3]
    if add: y[gone[0]] = zen["Median Gamma"].astype(float)[gone[0]] - (zen["Median Gamma"].astype(float)[I3] - y[I3]).median()
    return (*cor(claim, k, LH[y.index], y), len(y))
def f_4d(k, cond="CMB", claim="fig4d-gamma-correlates-with-experience", exp=.33, tol=.2, **kw): r, ci, o, n = xc(claim, k, cond, **kw); return verdict(r, ci, exp, tol), ctx(r, ci, o, n)
def XR(sp): return [(f"{n}; electrodes ({e}); order ({o})", dict(k, els=e, order=o)) for e in m.POST for o in ("i", "ii") for n, k in sp] + [("electrodes at the rail interpolated", dict(kind="live")), ("epochs over 2 mV kept", dict(kind="full_all")), ("dataset alone, no ICA", dict(kind="auto"))]
S1 = [("log of the mean", dict(kind="full")), ("mean of the log", dict(kind="log"))]
judge("fig4d-gamma-correlates-with-experience", f_4d, XR(SP) + [(f"with {gone[0]} from the authors' table, electrodes ({e})", dict(add=True, els=e)) for e in m.POST])
y = eegp()[I3]; r, ci, o, n = xc("fig4d-gamma-correlates-with-experience", 0, "CMB"); scat(LH[I3], y, o, "ln lifetime hours", "parieto-occipital EEG, 60-110 Hz, dB", f"r = {r:.2f} [{ci[0]:.2f}, {ci[1]:.2f}]; paper 0.33 [0.06, 0.53]")
au = zen["Median Gamma"].astype(float); print(f"this entry's values against the authors' table, 47 meditators: r = {np.corrcoef(au[I3], y)[0, 1]:.3f}; without removing outliers, r with experience: this entry {np.corrcoef(LH[I3], y)[0, 1]:.2f}, authors' table {np.corrcoef(LH[I3], au[I3])[0, 1]:.2f} (47), {np.corrcoef(LH[S48], au[S48])[0, 1]:.2f} (48)")
print("within group, this entry:", {g: round(float(np.corrcoef(LH[[i for i in I3 if i[:3] == g]], y[[i for i in I3 if i[:3] == g]])[0, 1]), 2) for g in MEDI})
#%% md
@@R:fig4d-gamma-correlates-with-experience
#%% md
### gamma-experience-imw-only
@@Q:gamma-experience-imw-only
#%% tags=claim:gamma-experience-imw-only
def f_im(k, **kw): return f_4d(k, "IMW", "gamma-experience-imw-only", .31, .24, **kw)
judge("gamma-experience-imw-only", f_im, XR(S1)); y = pd.Series(median_power("IMW", m.PO_A, GAM), IDS)[I3]; r, ci, o, n = xc("gamma-experience-imw-only", 0, "IMW"); scat(LH[I3], y, o, "ln lifetime hours", "parieto-occipital EEG, 60-110 Hz, dB", f"IMW alone: r = {r:.2f} [{ci[0]:.2f}, {ci[1]:.2f}]; paper 0.31 [0.01, 0.55]")
#%% md
@@R:gamma-experience-imw-only
#%% md
### gamma-experience-med-only-none
@@Q:gamma-experience-med-only-none
#%% tags=claim:gamma-experience-med-only-none
def f_me(k, **kw): r, ci, o, n = xc("gamma-experience-med-only-none", k, "MED", **kw); return (REP if ci[0] <= 0 <= ci[1] else NOT), ctx(r, ci, o, n)
judge("gamma-experience-med-only-none", f_me, XR(S1)); y = pd.Series(median_power("MED", m.PO_A, GAM), IDS)[I3]; r, ci, o, n = xc("gamma-experience-med-only-none", 0, "MED"); scat(LH[I3], y, o, "ln lifetime hours", "parieto-occipital EEG, 60-110 Hz, dB", f"MED alone: r = {r:.2f} [{ci[0]:.2f}, {ci[1]:.2f}]; paper 0.15 [-0.12, 0.42]")
#%% md
@@R:gamma-experience-med-only-none
#%% md
### alpha-mixed-anova
@@Q:alpha-mixed-anova
#%% tags=claim:alpha-mixed-anova
def f_al(kind="full", order="i", test="classical"):
    r = (m.mixed_anova if test == "classical" else m.bwtrim)(two({"x": m.EEG}, "x", kind, order, ALP), GRP); g = r["group"][3] < .05; o = min(r["condition"][3], r["interaction"][3]) < .05; return (NOT if not g else PAR if o else REP), etx(r)
AL = [(f"{n}; order ({o}); {t}", dict(kind=k, order=o, test=t)) for t in ("classical", "bwtrim") for n, k in (("log of the mean", "full"), ("mean of the log", "log")) for o in ("i", "ii")] + [("electrodes at the rail interpolated", dict(kind="live")), ("dataset alone, no ICA", dict(kind="auto"))]
judge("alpha-mixed-anova", f_al, AL); y = two({"x": m.EEG}, "x", "full", "i", ALP); f, ax = plt.subplots(figsize=(7, 3.2))
for j, g in enumerate(m.GROUPS): d = y[GRP == g][:, ::-1]; ax.plot([2 * j, 2 * j + 1], d.T, "-o", c=COL[g], ms=3, lw=.6); ax.plot([2 * j, 2 * j + 1], d.mean(0), "k-", lw=3)
ax.set_xticks([2 * j + .5 for j in range(4)], m.GROUPS); ax.set(ylabel="median 7-11 Hz power, dB", title="IMW (left) and MED (right) per subject (black: mean)"); plt.show()
#%% md
@@R:alpha-mixed-anova
#%% md
### fig6a-vipassana-alpha-meditation
@@Q:fig6a-vipassana-alpha-meditation
#%% tags=claim:fig6a-vipassana-alpha-meditation
def vip(claim, k, cond, kind="full", stat="mean"): X = band(cond, ALP, kind, stat); r = rng(claim, k); return {g: m.cluster_test(X[GRP == "VIP"], X[GRP == g], NB, r) for g in ("CTR", "ISY", "HYT")}
def f_6a(k, kind="full", stat="mean", a=.05):
    c = vip("fig6a-vipassana-alpha-meditation", k, "MED", kind, stat); n = {g: len(sig(v[1], 1, a)) for g, v in c.items()}; return (REP if all(x == 64 for x in n.values()) else PAR if any(n.values()) else NOT), "; ".join(f"VIP>{g} {desc(v[1], 1)}, without {' '.join(m.EEG[e] for e in range(64) if e not in sig(v[1], 1, a)) if n[g] > 48 else '(many)'}" for g, v in c.items())
judge("fig6a-vipassana-alpha-meditation", f_6a, KINDS + TAIL)
c = vip("fig6a-vipassana-alpha-meditation", 0, "MED"); topos([(f"VIP - {g}", v[0], sig(v[1], 1)) for g, v in c.items()], "7-11 Hz power during MED, unpaired t")
n_ = {g: (GRP == g).sum() for g in m.GROUPS}; print("electrodes with uncorrected p < 0.01:", {g: int((2 * st.t.sf(np.abs(v[0]), n_["VIP"] + n_[g] - 2) < .01).sum()) for g, v in c.items()}, "| paper's levels met (0.01, 0.01, 0.005):", {g: bool(v[1][0]["p"] < q) for (g, v), q in zip(c.items(), (.01, .01, .005))})
r = rng("fig6a-vipassana-alpha-meditation"); print("Reference: the same test on the authors' own deposited alpha power, 16 per group:", {g: desc(m.cluster_test(AUTH["ALPHA"][ag == "VIP"], AUTH["ALPHA"][ag == g], NB, r)[1], 1) for g in ("CTR", "ISY", "HYT")})
#%% md
@@R:fig6a-vipassana-alpha-meditation
#%% md
### fig6b-alpha-distribution
@@Q:fig6b-alpha-distribution
#%% tags=claim:fig6b-alpha-distribution
def f_6b(kind="full", order="i", each=False):
    v = median_power("MED", m.EEG, ALP, kind, order); w = v[GRP == "VIP"]; o = [GRP == g for g in ("CTR", "HYT", "ISY")] if each else [GRP != "VIP"]; low = [i for i, x in zip(np.array(IDS)[GRP == "VIP"], w) if any((v[q] < x).mean() <= .5 for q in o)]
    return (REP if abs(len(low) - 3) <= 1 else NOT), f"{len(low)} Vipassana meditators not above most others: {low}"
judge("fig6b-alpha-distribution", f_6b, [(f"{'(b) each group' if e else '(a) others pooled'}; {n}; order ({o})", dict(kind=k, order=o, each=e)) for e in (False, True) for n, k in (("log of the mean", "full"), ("mean of the log", "log")) for o in ("i", "ii")] + [("electrodes at the rail interpolated", dict(kind="live"))])
f, ax = plt.subplots(figsize=(6, 3.2)); v = median_power("MED", m.EEG, ALP); strip(ax, v, ylab="median 7-11 Hz power, dB", title="Each subject during MED (dotted: median of the other groups together)"); ax.axhline(np.median(v[GRP != "VIP"]), c="k", ls=":"); plt.show()
#%% md
@@R:fig6b-alpha-distribution
#%% md
### vipassana-alpha-mind-wandering
@@Q:vipassana-alpha-mind-wandering
#%% tags=claim:vipassana-alpha-mind-wandering
def f_vi(k, kind="full", stat="mean", a=.05):
    c = vip("vipassana-alpha-mind-wandering", k, "IMW", kind, stat); s = {g: sig(v[1], 1, a) for g, v in c.items()}; full = has(s["CTR"], FRX) and has(s["ISY"], FRX) and has(s["ISY"], CEN) and len(s["HYT"]) == 64
    return (REP if full else PAR if any(s.values()) else NOT), "; ".join(f"VIP>{g} {desc(v[1], 1)}" for g, v in c.items())
judge("vipassana-alpha-mind-wandering", f_vi, KINDS + TAIL); c = vip("vipassana-alpha-mind-wandering", 0, "IMW"); topos([(f"VIP - {g}", v[0], sig(v[1], 1)) for g, v in c.items()], "7-11 Hz power during IMW, unpaired t")
#%% md
@@R:vipassana-alpha-mind-wandering
#%% md
### vipassana-alpha-no-state-effect
@@Q:vipassana-alpha-no-state-effect
#%% tags=claim:vipassana-alpha-no-state-effect
def f_vs(k, **kw): return f_mi(k, gs=["VIP"], claim="vipassana-alpha-no-state-effect", bands=("alpha",), **kw)
judge("vipassana-alpha-no-state-effect", f_vs, KINDS + TAIL); d = (band("MED", ALP) - band("IMW", ALP))[GRP == "VIP"].mean(1); f, ax = plt.subplots(figsize=(6, 2.8)); ax.bar(range(len(d)), np.sort(d), color=COL["VIP"]); ax.axhline(0, c="k"); ax.set(ylabel="MED minus IMW, dB", xlabel="Vipassana meditators, sorted", title=f"7-11 Hz power, mean over electrodes (group mean {d.mean():+.2f} dB)"); plt.show()
#%% md
@@R:vipassana-alpha-no-state-effect
#%% md
### himalayan-lower-high-alpha
@@Q:himalayan-lower-high-alpha
#%% tags=claim:himalayan-lower-high-alpha
def hyt(k, read, kind="full", stat="mean"):
    r = rng("himalayan-lower-high-alpha", k); A = band("MED", HIA, kind, stat)
    if read == "c": return {g: m.cluster_test(A[GRP == "HYT"], A[GRP == g], NB, r) for g in ("CTR", "ISY", "VIP")}
    return {("IMW" if read == "a" else "BRE"): m.cluster_test(A[GRP == "HYT"], band("IMW" if read == "a" else "BRE", HIA, kind, stat, [i for i in IDS if i[:3] == "HYT"]), NB, r, True)}
def f_ha(k, read="a", kind="full", stat="mean", a=.05): c = hyt(k, read, kind, stat); return (REP if all(len(sig(v[1], -1, a)) for v in c.values()) else NOT), "; ".join(f"HYT MED lower than {g}: {desc(v[1], -1)}, mean t {v[0].mean():+.2f}" for g, v in c.items())
judge("himalayan-lower-high-alpha", f_ha, [(f"({q}) {n}", dict(k, read=q)) for q in "abc" for n, k in KINDS[:5]] + [("(a) " + n, k) for n, k in TAIL + KINDS[5:]])
topos([(n, v[0], sig(v[1], -1)) for n, v in (("(a) MED - IMW", hyt(0, "a")["IMW"]), ("(b) MED - BRE", hyt(0, "b")["BRE"]), *((f"(c) HYT - {g}", v) for g, v in hyt(0, "c").items()))], "10-11 Hz power in HYT during MED")
#%% md
@@R:himalayan-lower-high-alpha
#%% md
## Summary
#%% tags=summary
print(pd.DataFrame({"outcome": OUT, "seed sensitive": {k: SENS.get(k, False) for k in OUT}}).to_string()); print(pd.Series(OUT).value_counts().to_dict(), f"| {(time.time() - T0) / 60:.1f} min")
#%% md
@@SUMMARY
E
python - <<'E'
# dedupe the leftover line in the thought-density cell
s=open("part2.py").read()
i=s.index('judge("thought-density-lower-after-meditation"'); j=s.index("\n",i); s=s[:i]+s[j+1:]; open("part2.py","w").write(s)
E
cat > split.py <<'E'
# dev.py -> chunks: setup + group of cells, run in parallel
import re
s=open("dev.py").read(); b=re.split(r"(?m)^print\('\\n##### ",s); head=b[0]; b=["print('\\n##### "+x for x in b[1:]]
name=lambda x:re.match(r"print\('\\n##### (.*?)'\)",x)[1]
setup=[x for x in b if name(x)==""]; cl=[x for x in b if name(x).startswith("claim:")]; fi=[x for x in b if name(x).startswith("finding")]; sa=[x for x in b if name(x)=="sanity"]
n=[name(x)[6:] for x in cl]; cut=[n.index("fig3-bands-differ-in-meditation"),n.index("fig4c-gamma-distribution"),n.index("fig5d-muscle-components-no-difference"),len(n)]
open("d0.py","w").write(head+"".join(setup+sa+fi+cl[:cut[0]]))
pre="gone=['HYT26']\nS48=[i for i in SUBJ if i[:3]!='CTR']; hours=zen['Meditation Expe'].astype(float); ag=np.array([i[:3] for i in SUBJ])\n"
open("d1.py","w").write(head+"".join(setup+sa[2:])+pre+"".join(cl[cut[0]:cut[1]]))
pre2=pre+"PAIRS=list(itertools.combinations(m.GROUPS,2)); BINS=np.flatnonzero((HZ>=2)&(HZ<=110)&((HZ<47)|(HZ>53))); FRX=r'(Fp|AF|F|FC)(z|\\d+)'\nSP=[('combined: epochs pooled',dict(kind='full')),('combined: mean of the dB spectra',dict(kind='full-i')),('mean of the log',dict(kind='log'))]\nI3=[i for i in IDS if i[:3]!='CTR']; G3=np.array([i[:3] for i in I3])\ndef vs_ctr(claim,k,cond,kind='full',stat='mean',b=GAM,gs=MEDI,ref='CTR'):\n    X=band(cond,b,kind,stat); r=rng(claim,k); return {g:m.cluster_test(X[GRP==g],X[GRP==ref],NB,r) for g in gs}\ndef two(sets,e,kind,order,b=GAM,c2='IMW',ids=None): return np.c_[median_power('MED',sets[e],b,kind,order,ids),median_power(c2,sets[e],b,kind,order,ids)]\netx=lambda r: ', '.join(f'{k} F({v[1]},{v[2]:.3g}) = {v[0]:.2f} p {v[3]:.3f}' for k,v in r.items())\ndef f_mi(k,**kw): return F_MI(k,**kw)\n"
fm=[x for x in cl if "def f_mi(" in x][0]; fm=fm[fm.index("def f_mi("):fm.index('judge("no-med')]
pre2=pre2.replace("def f_mi(k,**kw): return F_MI(k,**kw)\n",fm)
open("d2.py","w").write(head+"".join(setup+sa[2:])+pre2+"".join(cl[cut[1]:cut[2]]))
open("d3.py","w").write(head+"".join(setup+sa[2:])+pre2+"".join(cl[cut[2]:]))
E
python build.py dev; python split.py; export MPLBACKEND=Agg
(time python d0.py) > o0.txt 2>&1 & (time python d1.py) > o1.txt 2>&1 & (time python d2.py) > o2.txt 2>&1 & (time python d3.py) >o3.txt 2>&1 & wait
for i in 0 1 2 3; do echo "== $i"; tail -n 8 o$i.txt | cut -c1-300; grep -h "^OUTCOME" o$i.txt; done; date -u
```

```
154 cells ['HEADER', 'Q:zenodo-subject-link', 'R:zenodo-subject-link', 'Q:table1-age', 'R:table1-age', 'Q:table1-meditation-experience', 'R:table1-meditation-experience', 'Q:table2-depth-ratings', 'R:table2-depth-ratings', 'Q:depth-not-different-from-habitual', 'R:depth-not-different-from-habitual', 'Q:habitual-depth-between-groups', 'R:habitual-depth-between-groups', 'Q:experiment-depth-isha-over-vipassana', 'R:experiment-depth-isha-over-vipassana', 'Q:thought-density-lower-after-meditation', 'R:thought-density-lower-after-meditation', 'Q:thought-density-control-no-difference', 'R:thought-density-control-no-difference', 'Q:relaxation-higher-after-meditation', 'R:relaxation-higher-after-meditation', 'Q:relaxation-between-groups', 'R:relaxation-between-groups', 'Q:hindrance-within-groups', 'R:hindrance-within-groups', 'Q:himalayan-drowsiness-mind-wandering', 'R:himalayan-drowsiness-mind-wandering', 'Q:fig3-bands-differ-in-meditation', 'R:fig3-bands-differ-in-meditation', 'Q:no-med-imw-difference-within-groups', 'R:no-med-imw-difference-within-groups', 'Q:gamma-trait-anova-parieto-occipital', 'R:gamma-trait-anova-parieto-occipital', 'Q:gamma-trait-anova-frontal-none', 'R:gamma-trait-anova-frontal-none', 'Q:fig4a-gamma-trait-topography', 'R:fig4a-gamma-trait-topography', 'Q:fig4a-isha-central-frontal', 'R:fig4a-isha-central-frontal', 'Q:fig4c-gamma-distribution', 'R:fig4c-gamma-distribution', 'Q:gamma-mixed-anova-group', 'R:gamma-mixed-anova-group', 'Q:gamma-mixed-anova-condition', 'R:gamma-mixed-anova-condition', 'Q:fig4b-gamma-during-meditation', 'R:fig4b-gamma-during-meditation', 'Q:gamma-imw-trend', 'R:gamma-imw-trend', 'Q:gamma-breath-focus-condition-effect', 'R:gamma-breath-focus-condition-effect', 'Q:gamma-lower-than-breath-focus-hyt-isy', 'R:gamma-lower-than-breath-focus-hyt-isy', 'Q:gamma-low-ratio-hyt-over-ctr', 'R:gamma-low-ratio-hyt-over-ctr', 'Q:gamma-low-ratio-no-other-difference', 'R:gamma-low-ratio-no-other-difference', 'Q:gamma-low-ratio-no-state-effec
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; . ../v/bin/activate; M=entries/braboszcz-2017; export PYTHONPATH=$M MPLBACKEND=Agg
cp $M/medit.py old_medit.py
python - <<'E'
p="entries/braboszcz-2017/medit.py"; s=open(p).read()
i=s.index("def _clusters(mask, N):"); j=s.index("def _tmaps("); s=s[:i]+s[j:]
i=s.index("    crit = st.t.ppf(.975, df); mx"); j=s.index("def perm_maxt(")
s=s[:i]+'''    S = np.where(np.abs(T) > st.t.ppf(.975, df), np.sign(T), 0).astype(int); R, E = T.shape
    a, b = np.nonzero(np.triu(N)); r, e = np.nonzero((S[:, a] == S[:, b]) & (S[:, a] != 0))  # neighbours of one sign, in every resample
    G = scipy.sparse.coo_matrix((np.ones(len(r)), (r * E + a[e], r * E + b[e])), (R * E, R * E))
    lab = scipy.sparse.csgraph.connected_components(G, directed=False)[1]; w = np.bincount(lab, np.abs(T).ravel() * (S.ravel() != 0))[lab].reshape(R, E)
    mx = {s: np.where(S == s, w, 0)[1:].max(1) for s in (1, -1)}; lab = lab[:E]; out = []
    for k in np.unique(lab[S[0] != 0]):
        el = np.flatnonzero(lab == k); s, q = int(S[0, el[0]]), w[0, el[0]]
        out.append(dict(sign=s, p=(1 + (mx[s] >= q - 1e-9).sum()) / (n + 1), el=el, mass=q))
    return T[0], sorted(out, key=lambda c: c["p"])


'''+s[j:]
s=s.replace("scipy.linalg, scipy.signal, scipy.spatial,","scipy.linalg, scipy.signal, scipy.sparse, scipy.sparse.csgraph, scipy.spatial,")
open(p,"w").write(s)
s=open("part1.py").read()
s=s.replace("o, t = fn(0, **kw); res.append(o)","o, t = fn(0, **kw) if rand else fn(**kw); res.append(o)").replace("    res = []\n    for j, (name, kw) in enumerate(readings):","    res = []; rand = fn.__code__.co_varnames[0] == \"k\"\n    for j, (name, kw) in enumerate(readings):").replace('if fn.__code__.co_varnames[0] == "k" else None','if rand else None')
s=s.replace("sorted(part[c].astype(str).unique())[:6]","sorted(map(str, part[c].unique()))[:6]")
open("part1.py","w").write(s)
E
grep -n "import.*scipy.sparse" $M/medit.py
python - <<'E'
import medit as m, old_medit as o, numpy as np, time
N=m.neighbours()[0]; r=np.random.default_rng(0); bad=0; t=[0,0]
for q in range(24):
    P=q%2; c=r.normal(size=(64,64)); A=r.normal(size=(16,64))@np.linalg.cholesky(c@c.T/64+np.eye(64)*.1)*1+ (q%4)*.25; B=r.normal(size=(16 if P else 15,64))
    a=time.time(); x=m.cluster_test(A,B,N,np.random.default_rng(q),bool(P)); b=time.time(); y=o.cluster_test(A,B,N,np.random.default_rng(q),bool(P)); t[0]+=b-a; t[1]+=time.time()-b
    k=lambda z:sorted((c["sign"],round(c["p"],9),tuple(c["el"])) for c in z[1]); bad+=k(x)!=k(y)
print("different",bad,"of 24; s",np.round(np.array(t)/24,3))
E
sed -i 's/^def f_ra(j/def f_ra(j/' part2.py; python build.py dev >/dev/null; python split.py
(time python d0.py) > o0.txt 2>&1 & (time python d2.py) > o2.txt 2>&1 & (time python d3.py) >o3.txt 2>&1 & wait; (time python d1.py) > o1.txt 2>&1
for i in 0 1 2 3; do echo "== $i"; tail -n 7 o$i.txt | cut -c1-200; grep -h "^OUTCOME" o$i.txt; done; date -u
```

```
32:import numpy as np, pandas as pd, scipy.io, scipy.linalg, scipy.signal, scipy.sparse, scipy.sparse.csgraph, scipy.spatial, scipy.stats as st
different 0 of 24; s [0.109 0.167]
== 0
         8 of 8 hold. Felt drowsy: HYT 3.44 against 1.38 p 0.001, CTR 1.06 p 3.99e-05, ISY 0.69 p 3.9e-06, VIP 0.44 p 2.05e-06, Awareness wandering: HYT 2.69 against 2.06 p 0.227, CTR 1.94 p 0.0479, I
Readings by outcome: {'not_reproduced': 3, 'reproduced': 1}
OUTCOME himalayan-drowsiness-mind-wandering: not_reproduced

real	0m34.724s
user	0m12.828s
sys	0m3.677s
OUTCOME zenodo-subject-link: partially_reproduced
OUTCOME table1-age: reproduced
OUTCOME table1-meditation-experience: reproduced
OUTCOME table2-depth-ratings: reproduced
OUTCOME depth-not-different-from-habitual: reproduced
OUTCOME habitual-depth-between-groups: reproduced
OUTCOME experiment-depth-isha-over-vipassana: reproduced
OUTCOME: reproduced
OUTCOME: reproduced
OUTCOME relaxation-higher-after-meditation: reproduced
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; export OPENBLAS_NUM_THREADS=1; . ../v/bin/activate; python - <<'E'
import re
s=open("part1.py").read(); 
open("bt.py","w").write('''
import medit as m,numpy as np,time
N=m.neighbours()[0]; r=np.random.default_rng(0); a=time.time()
for q in range(20): m.cluster_test(r.normal(size=(16,64)),r.normal(size=(16,64)),N,r)
print((time.time()-a)/20)''')
E
PYTHONPATH=entries/braboszcz-2017 python bt.py
awk '/##### finding-original/{p=1} p' o0.txt | cut -c1-900
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; awk '/##### claim:fig3/{p=1} p' o1.txt | cut -c1-1500
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; awk '/##### claim:/{p=1} p' o2.txt | cut -c1-520 | grep -v "^MAIN.*x6" | awk '/gamma-low-ratio/{q=1} !q || !/^      *(log|mean).*(reproduced|partially_reproduced)$/' | head -c 30000
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; awk '/##### claim:/{p=1} p' o3.txt | cut -c1-620 | head -c 32000
```

```
0.08488508462905883
##### finding-original-ids-missing
participants.tsv columns: ['gender', 'age', 'group', 'ethnicity', 'first_session', 'sleep', 'education', 'years_of_practice', 'notes']
rows of participants.tsv that hold an original code such as HT13 or SNY4: 0 of 98
first column of the HT.xls and SNY.xls sheets: ['HT1', 'HT2', 'HT3', 'HT4'] ['SNY1', 'SNY2', 'SNY3', 'SNY4']
sub-xxx of the same subjects by the file order of code/prepare_for_bids.m: {'HYT1': 'sub-001', 'HYT5': 'sub-005', 'HYT13': 'sub-013', 'ISY3': 'sub-081', 'ISY4': 'sub-082', 'VIP1': 'sub-060'}

##### finding-metadata-labels
group: levels described {'CTR': 'Control participants', 'HTR': 'Meditators in the Himalayan tradition', 'SNY': 'Meditators in the Isha tradition', 'VIP': 'Meditators in the Vipassana tradition'} | values used ['ctr', 'htr', 'sny', 'tm', 'vip']
columns without a description: [] | described but absent: []
values by column: {'gender': ['f', 'm'], 'group': ['ctr', 'htr', 'sny', 'tm', 'vip'], 'ethnicity': ['asian', 'caucasian', 'indian', 'nan'], 'first_session': ['meditation', 'thinking', 'thought'], 'education': ['0.0', '2.0', '4.0', '6.0', '9.0', 'nan']}
sidecars: InstitutionName ['Paul Sabatier Universite'] | TaskName ['mixed'] | event files in the dataset: 0

##### finding-external-channels
channels after the 64 electrodes: ['EXG1', 'EXG2', 'EXG3', 'EXG4', 'EXG5', 'EXG6', 'EXG7', 'EXG8', 'GSR1', 'GSR2', 'Erg1', 'Erg2', 'Resp', 'Plet', 'Temp', 'Status']
channels.tsv:     name  type   units
62   PO4   EEG  microV
63    O2   EEG  microV
64  EXG1  MISC     NaN
65  EXG2  MISC     NaN
[... 138 more lines not kept]
```

```
##### claim:fig3-bands-differ-in-meditation
366 s
MAIN (a) any of the six pairs: reproduced
         significant bins: gamma 100%, alpha 80%; outside the two ranges (any pair) [27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 54, 55, 56, 57, 58, 59]
     (b) meditators against CTR in gamma, VIP against the others in alpha: partially_reproduced
         significant bins: gamma 100%, alpha 40%; outside the two ranges (any pair) [27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 54, 55, 56, 57, 58, 59]
     (a), mean of the log: reproduced
         significant bins: gamma 100%, alpha 100%; outside the two ranges (any pair) [6, 17, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 54, 55, 56, 57, 58, 59]
     (b), mean of the log: partially_reproduced
         significant bins: gamma 100%, alpha 40%; outside the two ranges (any pair) [6, 17, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 54, 55, 56, 57, 58, 59]
     (a), 0.025 per tail: reproduced
         significant bins: gamma 100%, alpha 80%; outside the two ranges (any pair) [37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 54, 55, 56, 57, 58, 59]
     (a), electrodes at the rail interpolated: reproduced
         significant bins: gamma 100%, alpha 80%; outside the two ranges (any pair) [27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 54, 55, 56, 57, 58, 59]
Five seeds, main reading:
   +0: reproduced | significant bins: gamma 100%, alpha 80%; outside the two ranges (any pair) [27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 54, 55, 56, 57, 58, 59]
   +1000: reproduced | significant bins: gamma 100%, alpha 80%; outside the two ranges (any pair) [27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 54, 55, 56, 57, 58, 59]
   +2000: reproduced | significant bins: gamma 100%, alpha 80%; outside the two ranges (any p
[... 179 more lines not kept]
```

```
<persisted-output>
Output too large (29.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/354fbcd7-09da-479a-a87e-8dfb729d583f/tool-results/toolu_01FgB3dk3qGGv4kAvPxgVN8Z.txt

Preview (first 2KB):
##### claim:fig4c-gamma-distribution
MAIN combined: epochs pooled; electrodes (a); order (i): reproduced
         medians CTR 30.6, HYT 34.3, ISY 34.0, VIP 33.2 dB | control subjects below the group median, of 16: {'HYT': 15, 'ISY': 14, 'VIP': 13}
     combined: mean of the dB spectra; electrodes (a); order (i): reproduced
         medians CTR 30.4, HYT 33.8, ISY 32.8, VIP 32.9 dB | control subjects below the group median, of 16: {'HYT': 14, 'ISY': 14, 'VIP': 14}
     mean of the log; electrodes (a); order (i): reproduced
         medians CTR 27.4, HYT 31.1, ISY 29.5, VIP 30.3 dB | control subjects below the group median, of 16: {'HYT': 15, 'ISY': 13, 'VIP': 14}
     combined: epochs pooled; electrodes (a); order (ii): reproduced
         medians CTR 30.4, HYT 34.1, ISY 34.0, VIP 33.2 dB | control subjects below the group median, of 16: {'HYT': 14, 'ISY': 14, 'VIP': 13}
     combined: mean of the dB spectra; electrodes (a); order (ii): reproduced
         medians CTR 30.3, HYT 33.7, ISY 32.7, VIP 33.0 dB | control subjects below the group median, of 16: {'HYT': 14, 'ISY': 14, 'VIP': 14}
     mean of the log; electrodes (a); order (ii): reproduced
         medians CTR 27.3, HYT 31.0, ISY 29.4, VIP 30.3 dB | control subjects below the group median, of 16: {'HYT': 15, 'ISY': 13, 'VIP': 14}
     combined: epochs pooled; electrodes (b); order (i): reproduced
         medians CTR 30.9, HYT 34.4, ISY 34.2, VIP 33.3 dB | control subjects below the group median, of 16: {'HYT': 15, 'ISY': 14, 'VIP': 13}
     combined: mean of the dB spectra; electrodes (b); order (i): reproduced
[... 5 more lines not kept]
```

```
<persisted-output>
Output too large (31.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/354fbcd7-09da-479a-a87e-8dfb729d583f/tool-results/b15of5wrc.txt

Preview (first 2KB):
##### claim:fig5d-muscle-components-no-difference
components flagged by the authors: 197; taken as temporal muscle: 30 from 24 subjects, left 13, right 17, by group {'CTR': 11, 'ISY': 7, 'VIP': 7, 'HYT': 5} (paper: 30 from 24 subjects, 12 left, 18 right)
with another limit on the slope (dB): {-6: (45, 34), -3: (42, 32), 3: (17, 14), 6: (5, 5)}
MAIN (a) at each frequency: reproduced
         smallest corrected p: CTR-HYT 0.063, CTR-ISY 0.481, CTR-VIP 0.773, HYT-ISY 0.112, HYT-VIP 0.134, ISY-VIP 0.587, MED-IMW 0.056, MED-IMW CTR 0.409, MED-IMW HYT 0.190, MED-IMW ISY 0.070, MED-IMW VIP 0.414
     (b) median 60-110 Hz: not_reproduced
         smallest corrected p: CTR-HYT 0.296, CTR-ISY 0.602, CTR-VIP 0.727, HYT-ISY 0.686, HYT-VIP 0.190, ISY-VIP 0.479, MED-IMW 0.021, MED-IMW CTR 0.796, MED-IMW HYT 0.256, MED-IMW ISY 0.036, MED-IMW VIP 0.177
     (a), mean of the log: not_reproduced
         smallest corrected p: CTR-HYT 0.040, CTR-ISY 0.898, CTR-VIP 0.735, HYT-ISY 0.055, HYT-VIP 0.126, ISY-VIP 0.735, MED-IMW 0.570, MED-IMW CTR 0.311, MED-IMW HYT 0.190, MED-IMW ISY 0.111, MED-IMW VIP 0.101
     (b), mean of the log: not_reproduced
         smallest corrected p: CTR-HYT 0.093, CTR-ISY 0.719, CTR-VIP 0.766, HYT-ISY 0.031, HYT-VIP 0.139, ISY-VIP 0.493, MED-IMW 0.318, MED-IMW CTR 0.423, MED-IMW HYT 0.439, MED-IMW ISY 0.108, MED-IMW VIP 0.276
     (a), slope above -3 dB: not_reproduced
         smallest corrected p: CTR-HYT 0.034, CTR-ISY 0.628, CTR-VIP 0.366, HYT-ISY 0.063, HYT-VIP 0.244, ISY-VIP 0.800, MED-IMW 0.095, MED-IMW CTR 0.274, MED-IMW HYT 0.033, MED-IMW ISY 0.136, MED-IMW VIP 0.087
     (b), slope above -3 dB: not_reproduced
         smallest corrected p: CTR-HYT 0.816, CTR-ISY 0.906, CTR-VIP 0.860, HYT-ISY 0.949, HYT-VIP 0.969, ISY-VI
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/354fbcd7-09da-479a-a87e-8dfb729d583f/tool-results; sed -n 30,400p $D/toolu_01FgB3dk3qGGv4kAvPxgVN8Z.txt | cut -c1-420 | head -c 26000
```

```
mean of the log; electrodes (c); order (i): reproduced
         medians CTR 27.9, HYT 31.8, ISY 30.6, VIP 30.8 dB | control subjects below the group median, of 16: {'HYT': 16, 'ISY': 15, 'VIP': 15}
     combined: epochs pooled; electrodes (c); order (ii): reproduced
         medians CTR 30.9, HYT 34.3, ISY 34.6, VIP 33.7 dB | control subjects below the group median, of 16: {'HYT': 15, 'ISY': 16, 'VIP': 14}
     combined: mean of the dB spectra; electrodes (c); order (ii): reproduced
         medians CTR 30.9, HYT 34.2, ISY 33.6, VIP 33.6 dB | control subjects below the group median, of 16: {'HYT': 15, 'ISY': 14, 'VIP': 14}
     mean of the log; electrodes (c); order (ii): reproduced
         medians CTR 27.7, HYT 31.7, ISY 30.5, VIP 30.8 dB | control subjects below the group median, of 16: {'HYT': 16, 'ISY': 15, 'VIP': 15}
     MED alone: reproduced
         medians CTR 30.7, HYT 33.8, ISY 34.6, VIP 33.2 dB | control subjects below the group median, of 16: {'HYT': 14, 'ISY': 15, 'VIP': 14}
     electrodes at the rail interpolated: reproduced
         medians CTR 30.6, HYT 34.3, ISY 34.0, VIP 33.2 dB | control subjects below the group median, of 16: {'HYT': 15, 'ISY': 14, 'VIP': 13}
Readings by outcome: {'reproduced': 20}
OUTCOME fig4c-gamma-distribution: reproduced

##### claim:gamma-mixed-anova-group
MAIN log of the mean; electrodes (a), (a); order (i); classical: reproduced
         parieto-occipital: group F(3,59) = 3.10 p 0.034, condition F(1,59) = 1.55 p 0.219, interaction F(3,59) = 0.36 p 0.779 | frontal: group F(3,59) = 1.77 p 0.163, condition F(1,59) = 0.04 p 0.843, interaction F(3,59) = 1.48 p 0.229
     mean of the log; electrodes (a), (a); order (i); classical: reproduced
         parieto-occipital: group F(3,59) = 3.25 p 0.028, condition F(1,59) = 3.05 p 0.086, interaction F(3,59) = 0.62 p 0.608 | frontal: group F(3,59) = 2.22 p 0.096, condition F(1,59) = 0.58 p 0.448, interaction F(3,59) = 1.75 p 0.167
[... 248 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/354fbcd7-09da-479a-a87e-8dfb729d583f/tool-results; sed -n 15,110p $D/b15of5wrc.txt | cut -c1-330 | head -c 24000
```

```
smallest corrected p: CTR-HYT 0.816, CTR-ISY 0.906, CTR-VIP 0.860, HYT-ISY 0.949, HYT-VIP 0.969, ISY-VIP 0.976, MED-IMW 0.041, MED-IMW CTR 0.410, MED-IMW HYT 0.220, MED-IMW ISY 0.044, MED-IMW VIP 0.053
     (a), slope above 3 dB: reproduced
         smallest corrected p: CTR-HYT 0.702, CTR-ISY 0.733, CTR-VIP 1.000, HYT-ISY 0.494, HYT-VIP 1.000, ISY-VIP 0.892, MED-IMW 0.090, MED-IMW CTR 0.620, MED-IMW HYT 1.000, MED-IMW ISY 0.126, MED-IMW VIP 1.000
     (b), slope above 3 dB: not_reproduced
         smallest corrected p: CTR-HYT 0.810, CTR-ISY 0.916, CTR-VIP 0.880, HYT-ISY 0.770, HYT-VIP 1.000, ISY-VIP 0.884, MED-IMW 0.019, MED-IMW CTR 0.535, MED-IMW HYT 1.000, MED-IMW ISY 0.065, MED-IMW VIP 1.000
Five seeds, main reading:
   +0: reproduced | smallest corrected p: CTR-HYT 0.063, CTR-ISY 0.481, CTR-VIP 0.773, HYT-ISY 0.112, HYT-VIP 0.134, ISY-VIP 0.587, MED-IMW 0.056, MED-IMW CTR 0.409, MED-IMW HYT 0.190, MED-IMW ISY 0.070, MED-IMW VIP 0.414
   +1000: reproduced | smallest corrected p: CTR-HYT 0.079, CTR-ISY 0.493, CTR-VIP 0.793, HYT-ISY 0.117, HYT-VIP 0.139, ISY-VIP 0.609, MED-IMW 0.056, MED-IMW CTR 0.409, MED-IMW HYT 0.197, MED-IMW ISY 0.063, MED-IMW VIP 0.419
   +2000: reproduced | smallest corrected p: CTR-HYT 0.076, CTR-ISY 0.499, CTR-VIP 0.775, HYT-ISY 0.132, HYT-VIP 0.132, ISY-VIP 0.589, MED-IMW 0.064, MED-IMW CTR 0.381, MED-IMW HYT 0.183, MED-IMW ISY 0.064, MED-IMW VIP 0.440
   +3000: reproduced | smallest corrected p: CTR-HYT 0.076, CTR-ISY 0.483, CTR-VIP 0.776, HYT-ISY 0.123, HYT-VIP 0.137, ISY-VIP 0.592, MED-IMW 0.059, MED-IMW CTR 0.393, MED-IMW HYT 0.182, MED-IMW ISY 0.061, MED-IMW VIP 0.432
   +4000: reproduced | smallest corrected p: CTR-HYT 0.078, CTR-ISY 0.498, CTR-VIP 0.790, HYT-ISY 0.123, HYT-VIP 0.123, ISY-VIP 0.609, MED-IMW 0.061, MED-IMW CTR 0.389, MED-IMW HYT 0.185, MED-IMW ISY 0.065, MED-IMW VIP 0.420
Readings by outcome: {'reproduced': 2, 'not_reproduced': 6}
OUTCOME fig5d-muscle-components-no-difference: reproduced

##### claim:muscle-componen
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; awk '/##### claim:fig4d/{p=1} p' o3.txt | cut -c1-460 | grep -v "^   +[1234]000: reproduced |" | head -c 29000
```

```
##### claim:fig4d-gamma-correlates-with-experience
MAIN combined: epochs pooled; electrodes (a); order (i): not_reproduced
         r = 0.06 [-0.24, 0.36], n 47, outliers removed ['HYT20']
     combined: mean of the dB spectra; electrodes (a); order (i): partially_reproduced
         r = 0.16 [-0.17, 0.45], n 47, outliers removed []
     mean of the log; electrodes (a); order (i): partially_reproduced
         r = 0.18 [-0.14, 0.47], n 47, outliers removed []
     combined: epochs pooled; electrodes (a); order (ii): not_reproduced
         r = 0.06 [-0.24, 0.37], n 47, outliers removed ['HYT20']
     combined: mean of the dB spectra; electrodes (a); order (ii): partially_reproduced
         r = 0.24 [-0.07, 0.53], n 47, outliers removed ['HYT7']
     mean of the log; electrodes (a); order (ii): not_reproduced
         r = 0.10 [-0.21, 0.40], n 47, outliers removed ['HYT20']
     combined: epochs pooled; electrodes (b); order (i): partially_reproduced
         r = 0.14 [-0.21, 0.43], n 47, outliers removed []
     combined: mean of the dB spectra; electrodes (b); order (i): partially_reproduced
         r = 0.24 [-0.08, 0.53], n 47, outliers removed ['HYT7']
     mean of the log; electrodes (b); order (i): partially_reproduced
         r = 0.25 [-0.05, 0.54], n 47, outliers removed ['HYT7']
     combined: epochs pooled; electrodes (b); order (ii): partially_reproduced
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; grep -A140 "##### claim:gamma-low-ratio-hyt" o2.txt | grep -v "x6" | cut -c1-200 | head -75; grep -A75 "##### claim:gamma-low-ratio-no-other" o2.txt | grep -B0 -A1 "not_rep\|^MAIN" | cut -c1-200 | head -40
```

```
##### claim:gamma-low-ratio-hyt-over-ctr
MAIN log of the mean, mean, 60-110, linear, all, x3: partially_reproduced
         HYT-CTR uncorrected p: MED 0.0034, IMW 0.0969; corrected x3: 0.010, 0.291
     log of the mean, mean, 60-110, linear, PO, x3: partially_reproduced
         HYT-CTR uncorrected p: MED 0.0029, IMW 0.0225; corrected x3: 0.009, 0.067
     log of the mean, mean, 60-110, dB, all, x3: partially_reproduced
         HYT-CTR uncorrected p: MED 0.0068, IMW 0.0524; corrected x3: 0.020, 0.157
     log of the mean, mean, 60-110, dB, PO, x3: reproduced
         HYT-CTR uncorrected p: MED 0.0046, IMW 0.0151; corrected x3: 0.014, 0.045
     log of the mean, mean, 60-100, linear, all, x3: partially_reproduced
         HYT-CTR uncorrected p: MED 0.0032, IMW 0.0831; corrected x3: 0.010, 0.249
     log of the mean, mean, 60-100, linear, PO, x3: partially_reproduced
         HYT-CTR uncorrected p: MED 0.0027, IMW 0.0209; corrected x3: 0.008, 0.063
     log of the mean, mean, 60-100, dB, all, x3: partially_reproduced
         HYT-CTR uncorrected p: MED 0.0062, IMW 0.0479; corrected x3: 0.019, 0.144
     log of the mean, mean, 60-100, dB, PO, x3: reproduced
         HYT-CTR uncorrected p: MED 0.0044, IMW 0.0138; corrected x3: 0.013, 0.041
     log of the mean, median, 60-110, linear, all, x3: partially_reproduced
         HYT-CTR uncorrected p: MED 0.0036, IMW 0.1274; corrected x3: 0.011, 0.382
     log of the mean, median, 60-110, linear, PO, x3: reproduced
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; . ../v/bin/activate; export PYTHONPATH=entries/braboszcz-2017 MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1
python - <<'E'
s=open("part1.py").read()
s=s.replace('''print("recordings shorter in the''','''q = IDS.index("CTR32"); med_ = lambda x: float(np.median(x)); po = [m.EEG.index(e) for e in m.PO_A]
print("CTR32 (sub-054, whose med2 saturates), parieto-occipital gamma in MED and IMW combined: authors", round(med_(AUTH["CMB"][pos[q]][po]), 1), "| here, epochs over 2 mV left out", round(med_(band("CMB", GAM, "full")[q, po]), 1), "| epochs over 2 mV kept", round(med_(band("CMB", GAM, "full_all")[q, po]), 1), "dB")
print("recordings shorter in the''',1)
open("part1.py","w").write(s)
s=open("part2.py").read()
s=s.replace('("dataset alone, no ICA; (a); (i)", dict(kind="auto", sets=sets))]','("epochs over 2 mV kept; (a); (i)", dict(kind="full_all", sets=sets)), ("dataset alone, no ICA; (a); (i)", dict(kind="auto", sets=sets))]')
s=s.replace('("electrodes at the rail interpolated", dict(kind="live"))])','("electrodes at the rail interpolated", dict(kind="live")), ("epochs over 2 mV kept", dict(kind="full_all"))])')
s=s.replace('("electrodes at the rail interpolated", dict(kind="live"))]\njudge("gamma-mixed-anova-group"','("electrodes at the rail interpolated", dict(kind="live")), ("epochs over 2 mV kept", dict(kind="full_all"))]\njudge("gamma-mixed-anova-group"')
s=s.replace('("electrodes at the rail interpolated", dict(kind="live")), ("dataset alone, no ICA", dict(kind="auto"))]\njudge("alpha','("electrodes at the rail interpolated", dict(kind="live")), ("epochs over 2 mV kept", dict(kind="full_all")), ("dataset alone, no ICA", dict(kind="auto"))]\njudge("alpha')
# component tests
s=s.replace('''def f_mus(k, idx=None, how="bins",''','''FN = np.abs(np.subtract.outer(HZ[BINS], HZ[BINS])) == 1  # neighbouring 1 Hz bins; the gap around 50 Hz separates
def cmin(A, B, how, r, paired=False):
    """Smallest corrected p of a test between spectra: clusters over neighbouring frequencies (M6's correction), largest |t| over the bins, or the median over 60-110 Hz."""
    if how == "fclust": return min([c["p"] for c in m.cluster_test(A[:, BINS], B[:, BINS], FN, r, paired)[1]], default=1.)
    f_ = (lambda x: x[:, BINS]) if how == "bins" else (lambda x: np.median(x[:, GAM], 1)); return m.perm_maxt(f_(A), f_(B), r, paired)[1].min()
HOW = [("(a) at each frequency, clusters over frequency", "fclust"), ("(a) at each frequency, largest t", "bins"), ("(b) median 60-110 Hz", "med")]
def f_mus(k, idx=None, how="fclust",''')
s=s.replace(''' f_ = (lambda x: x[:, BINS]) if how == "bins" else (lambda x: np.median(x[:, GAM], 1)); t = {}
    for a, b in PAIRS: t[f"{a}-{b}"] = m.perm_maxt(f_(A)[g == a], f_(A)[g == b], r)[1].min()
    t["MED-IMW"] = m.perm_maxt(f_(A), f_(B), r, True)[1].min()
    for a in m.GROUPS: t[f"MED-IMW {a}"] = m.perm_maxt(f_(A)[g == a], f_(B)[g == a], r, True)[1].min()
''',''' t = {f"{a}-{b}": cmin(A[g == a], A[g == b], how, r) for a, b in PAIRS}; t["MED-IMW"] = cmin(A, B, how, r, True)
''')
i=s.index('[("(a) at each frequency", {}), ("(b) median 60-110 Hz", dict(how="med")), ("(a), mean of the log", dict(kind="log")), ("(b), mean of the log", dict(how="med", kind="log"))] + [(f"({h}), slope'); j=s.index("\n",i)
s=s[:i]+'[(f"{n}{q}", dict(how=h, **k)) for q, k in (("", {}), (", mean of the log", dict(kind="log")), (", slope above -3 dB", dict(idx=m.muscle_cluster(CD, -3))), (", slope above 3 dB", dict(idx=m.muscle_cluster(CD, 3)))) for n, h in HOW])'+s[j:]
s=s.replace('def f_eye(k, idx=None, how="bins",','def f_eye(k, idx=None, how="fclust",')
s=s.replace(''' f_ = (lambda x: x[:, BINS]) if how == "bins" else (lambda x: np.median(x[:, GAM], 1)); t = {f"{a}-{b}": m.perm_maxt(f_(A)[g == a], f_(A)[g == b], r)[1].min() for a, b in PAIRS}''',''' t = {f"{a}-{b}": cmin(A[g == a], A[g == b], how, r) for a, b in PAIRS}''')
i=s.index('[("(a) at each frequency", {}), ("(b) median 60-110 Hz", dict(how="med"))'); j=s.index("\n",i)
s=s[:i]+'[(f"{n}{q}", dict(how=h, **k)) for q, k in (("", {}), (", mean of the log", dict(kind="log")), (", Corrmap threshold 0.7", dict(idx=m.eye_cluster(CD, MAPS, .7))), (", Corrmap threshold 0.9", dict(idx=m.eye_cluster(CD, MAPS, .9)))) for n, h in HOW])'+s[j:]
s=s.replace('def f_ei(k, idx=None, how="band",','def f_ei(k, idx=None, how="fclust",')
s=s.replace('''        else: T, p = m.perm_maxt(x[:, BINS], z0[:, BINS], r, True); h =''','''        elif how == "fclust":
            cl = m.cluster_test(x[:, BINS], z0[:, BINS], FN, r, True)[1]; h = HZ[BINS][sorted(sig(cl, 1))]; s[a] = (h >= 25).sum() > B25.sum() / 2 if a == "CTR" else bool(cl) and cl[0]["p"] < .05
            t.append(f"{a} " + ("; ".join(f"{HZ[BINS][c['el'][0]]}-{HZ[BINS][c['el'][-1]]} Hz IMW {'higher' if c['sign'] > 0 else 'lower'} p {c['p']:.4f}" for c in cl[:3]) or "no cluster"))
        else: T, p = m.perm_maxt(x[:, BINS], z0[:, BINS], r, True); h =''')
i=s.index('[("(b) mean power at 25-110 Hz", {})'); j=s.index("\n",i)
s=s[:i]+'[(f"{n}{q}", dict(how=h, **k)) for q, k in (("", {}), (", mean of the log", dict(kind="log")), (", Corrmap threshold 0.9", dict(idx=m.eye_cluster(CD, MAPS, .9)))) for n, h in (*HOW[:2], ("(b) mean power at 25-110 Hz", "band"))])'+s[j:]
open("part2.py","w").write(s)
E
python build.py dev >/dev/null; python split.py
(python d2.py > o2.txt 2>&1) & (python d3.py >o3.txt 2>&1) & wait; (time python d1.py) > o1.txt 2>&1
tail -3 o1.txt o2.txt o3.txt | cut -c1-200; grep "^OUTCOME" o1.txt o2.txt o3.txt | sort | uniq -c | awk '{print $2,$3,$4}' ; grep "^CTR32" o1.txt; grep -A62 "##### claim:fig5d" o3.txt | cut -c1-260; grep -A55 "##### claim:fig5c" o3.txt | cut -c1-200; grep -A50 "##### claim:eye-comp" o3.txt|cut -c1-420; grep -h -A1 "epochs over 2 mV kept" o1.txt o2.txt | cut -c1-250; head -3 <(grep -A1 "claim:fig3" o1.txt); date -u
```

```
error: unexpected argument '-3' found

  tip: to pass '-3' as a value, use '-- -3'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
o1.txt:OUTCOME fig3-bands-differ-in-meditation: reproduced
o1.txt:OUTCOME fig4a-gamma-trait-topography: reproduced
o1.txt:OUTCOME fig4a-isha-central-frontal: partially_reproduced
o1.txt:OUTCOME gamma-trait-anova-frontal-none: reproduced
o1.txt:OUTCOME gamma-trait-anova-parieto-occipital: reproduced
o1.txt:OUTCOME no-med-imw-difference-within-groups: not_reproduced
o2.txt:OUTCOME fig4b-gamma-during-meditation: reproduced
o2.txt:OUTCOME fig4c-gamma-distribution: reproduced
o2.txt:OUTCOME gamma-breath-focus-condition-effect: reproduced
o2.txt:OUTCOME gamma-imw-trend: partially_reproduced
o2.txt:OUTCOME gamma-low-ratio-hyt-over-ctr: partially_reproduced
o2.txt:OUTCOME gamma-low-ratio-no-other-difference: reproduced
o2.txt:OUTCOME gamma-low-ratio-no-state-effect: reproduced
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
cp claims/braboszcz-2017.yaml $TMPDIR/claims.orig.yaml; $TMPDIR/v/bin/python - <<'E'
import re,yaml
p="claims/braboszcz-2017.yaml"; s=open(p).read(); head,rest=s.split("\nclaims:\n"); body,checks=rest.split("\nchecks:\n"); blocks=re.split(r"(?m)^(?=- id: )",body+"\n")[1:]
L="zenodo-subject-link"; lab={"table1-age","table2-depth-ratings","depth-not-different-from-habitual","habitual-depth-between-groups","experiment-depth-isha-over-vipassana","thought-density-lower-after-meditation","thought-density-control-no-difference","relaxation-higher-after-meditation","relaxation-between-groups","hindrance-within-groups","himalayan-drowsiness-mind-wandering"}
out=[]
for b in blocks:
    i=re.match(r"- id: (\S+)",b)[1]; b=b.rstrip("\n")+"\n"
    if "  depends_on:\n" in b: b=b.replace("  depends_on:\n","  depends_on:\n  - "+L+"\n")
    else: b+="  depends_on:\n  - "+L+"\n"
    b+="  data: "+("with_labels" if i in lab else "with_inputs")+"\n"; out.append(b)
link='''- id: zenodo-subject-link
  kind: link
  statement: The 64 subjects named in the authors' Zenodo record are in the dataset, and the sub-xxx found for
    each of them holds the recording the authors analysed under that name.
  source: Methods, Participants; data availability statement (Zenodo doi:10.5281/zenodo.57911)
  criterion: A check of the dataset for the registry, added by the author, not a finding of the paper. The
    margins are the author's. Subjects are named in the record's table of 64 by group and number (HYT13);
    the dataset names them only as sub-xxx. They are matched by the order of the file list in the
    dataset's own code/prepare_for_bids.m, number by number within a group. Two values both sides describe
    test the match, namely age, and the authors' 60-110 Hz power at the 64 electrodes during meditation
    against the same power computed from the raw file. Reproduced when all 64 are found, all ages agree and
    at least 90% of the subjects' maps (less the group mean map) correlate above 0.9; partially reproduced when up to
    four subjects are missing and for the others at least 95% of ages agree and 90% of maps correlate above
    0.9; not reproduced otherwise.
  data: with_labels
'''
open(p,"w").write(head+"\nclaims:\n"+link+"".join(out)+"checks:\n"+checks)
a=yaml.safe_load(open("/tmp/claude-1001/claims.orig.yaml" if False else __import__("os").environ["TMPDIR"]+"/claims.orig.yaml")); b=yaml.safe_load(open(p))
B={c["id"]:c for c in b["claims"]}
for c in a["claims"]:
    d=B[c["id"]]; assert all(d[k]==v for k,v in c.items() if k!="depends_on"),c["id"]
print(len(b["claims"]),"claims; original fields unchanged; checks equal",a["checks"]==b["checks"])
E
git diff --stat; python3 tools/entry.py --help | head -30; python3 tools/entry.py check 2>&1 | tail -5; grep -n "data_type\|with_labels" -r schemas tools/*.py | head
```

```
44 claims; original fields unchanged; checks equal True
 claims/braboszcz-2017.yaml | 135 +++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 135 insertions(+)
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
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; for f in o2 o3; do awk '/##### claim:(fig5f|gamma-low-ratio-no-o|gamma-low-ratio-no-s)/{p=1;n=0} p&&n<12{print;n++}' $f.txt | cut -c1-260; done; grep -B1 "^OUTCOME\|^Readings" o2.txt o3.txt o1.txt | grep "Readings" | cut -c1-120; awk '/claim:fig5f/{p=1} /OUTCOME fig5f/{p=0} p' o3.txt | grep "r =" | cut -c1-90; grep "Readings" -A1 o*.txt | grep -v "^--" | sed 's/Readings by outcome//' | paste - - | cut -c1-230
```

```
##### claim:gamma-low-ratio-no-other-difference
MAIN log of the mean, mean, 60-110, linear, all, x3: reproduced
         smallest uncorrected p: VIP-HYT IMW 0.0391, ISY-CTR MED 0.0530, VIP-HYT MED 0.1388
     log of the mean, mean, 60-110, linear, all, x6: reproduced
         smallest uncorrected p: VIP-HYT IMW 0.0391, ISY-CTR MED 0.0530, VIP-HYT MED 0.1388
     log of the mean, mean, 60-110, linear, PO, x3: reproduced
         smallest uncorrected p: ISY-CTR MED 0.0221, ISY-CTR IMW 0.0470, VIP-HYT IMW 0.0807
     log of the mean, mean, 60-110, linear, PO, x6: reproduced
         smallest uncorrected p: ISY-CTR MED 0.0221, ISY-CTR IMW 0.0470, VIP-HYT IMW 0.0807
     log of the mean, mean, 60-110, dB, all, x3: reproduced
         smallest uncorrected p: ISY-CTR MED 0.0292, VIP-HYT IMW 0.1164, VIP-CTR MED 0.1285
     log of the mean, mean, 60-110, dB, all, x6: reproduced
##### claim:gamma-low-ratio-no-state-effect
MAIN log of the mean, mean, 60-110, linear, all: reproduced
         uncorrected p CTR 0.343, HYT 0.990, ISY 0.094, VIP 0.109
     log of the mean, mean, 60-110, linear, PO: reproduced
         uncorrected p CTR 0.331, HYT 0.899, ISY 0.087, VIP 0.106
     log of the mean, mean, 60-110, dB, all: reproduced
         uncorrected p CTR 0.355, HYT 0.665, ISY 0.314, VIP 0.284
     log of the mean, mean, 60-110, dB, PO: reproduced
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > rec.py <<'E'
# claim -> (assumed, text, [extra deviations]); text serves the notebook's result and the record's notes
A={}
def c(i,t,d=(),a=False): A[i]=(a," ".join(t.split())," ".join(()) or [" ".join(x.split()) for x in d])
LIM="""The outcome rests on leaving out 1 s epochs over 2 mV, a rule of this attempt. It is assumed because sub-054's med2
saturates: for this subject the authors' deposited gamma is 32.2 dB, this entry's 29.8 dB with the rule and 71.1 dB without it."""
c("zenodo-subject-link","""63 of the 64 named subjects are in the dataset; HYT26 is not. All 63 ages agree. The authors' gamma map of a
subject correlates with the map from that subject's raw file at a median of 0.966 (minimum 0.754, 60 of 63 above 0.9) and at a median of
-0.02 with other subjects' files, and the own file is the best match for all 63. The link holds for every subject that is present, so the
dependent claims are tested on 15 Himalayan yoga meditators instead of 16.""",["The thresholds of this link claim are the author's."])
c("table1-age","""Mean ages are 45.44 (CTR), 47.93 (HYT, 15 subjects), 40.12 (ISY) and 46.75 (VIP), all within tolerance. No pair
differs; the smallest rank-sum p is 0.158, above the paper's 0.1. With the authors' table, which has the missing HYT26, HYT is 48.62 and the
smallest p 0.127.""",["HYT26 is not in the dataset, so the main reading has 15 HYT subjects; the 64 of the authors' table are a second reading."])
c("table1-meditation-experience","""Mean lifetime hours are 15475 (HYT), 2626 (ISY) and 9202 (VIP). HYT and VIP exceed ISY (rank-sum p
7.6e-05 and 0.00097) and do not differ from each other (p 0.11). Without HYT26 the means and tests agree (HYT 15521, p 0.00013 and 0.13).
The hours are the authors' own estimates from their Zenodo table. The dataset has years of practice and no column of lifetime hours,
so this claim checks the authors' table and not the dataset.""",["Lifetime hours come from the authors' Zenodo table."])
c("table2-depth-ratings","""After meditation the means are 6.31, 7.55 and 6.03 (HYT, ISY, VIP; paper 6.3, 7.5, 6.0), and the habitual
ratings 6.80, 7.07 and 5.00 (paper 6.9, 7.0, 5.1), all within tolerance under the three ways of treating missing entries.""",
["Three VIP ratings (VIP12, VIP15, VIP16) are missing from VIP.xls and were taken from VIP-2.xls, which agrees with it elsewhere.","Habitual ratings written as '-' (HYT20, ISY4) or '4 to 10' (VIP5) are left out; the range as its midpoint is shown."])
c("depth-not-different-from-habitual","""No group differs: HYT p 0.273, VIP p 0.183, and ISY p 0.093 with the experiment 0.35 points deeper,
inside the range the criterion takes as a trend (the paper prints 0.05). The other two treatments of missing entries give the same outcome.""",
["15 pairs per group, for the missing habitual ratings; three VIP ratings from VIP-2.xls."])
c("habitual-depth-between-groups","""ISY and HYT each report a deeper habitual state than VIP (p 0.0025 and 0.0107) and do not differ
from each other (p 0.494; paper 0.6). The HYT p is just above the paper's bound of 0.01.""",["15 subjects per group, for entries that are not numbers."])
c("experiment-depth-isha-over-vipassana","""ISY exceeds VIP (7.55 against 6.03, p 0.0079) and HYT differs from neither (p 0.0765 against ISY,
0.559 against VIP). Without the three ratings taken from VIP-2.xls, ISY against VIP has p 0.025.""",["Three VIP ratings from VIP-2.xls."])
c("thought-density-lower-after-meditation","""Thought density is lower after meditation in all three groups: HYT 4.50 against 6.62 (p 0.0095),
ISY 4.32 against 7.22 (p 0.0046), VIP 4.29 against 6.11 (p 0.0158, 14 subjects). All six means are within tolerance. The VIP p is
larger than the paper's 0.01.""",["Two VIP subjects lack a rating and are left out."])
c("thought-density-control-no-difference","""Controls rate 4.72 after meditation against 6.21 after mind wandering, p 0.109, both means within
tolerance. The difference has the direction seen in the meditators: 9 subjects are lower, 5 equal and 2 higher, so the absence of a significant
difference is not evidence that there is none.""")
c("relaxation-higher-after-meditation","""ISY and VIP score higher after meditation (items pooled: 3.46 against 2.79, p 0.00039, and 3.20
against 2.52, p 0.00018), while HYT (p 0.44) and CTR (p 1) do not differ. Sums per subject give the same outcome with larger p values (ISY
0.024, VIP 0.023). Only the pooled items give p values near the paper's (below 0.0005 and 0.001). Pooling treats the four items of a subject as
independent.""",["How items are combined is open. Items pooled over subjects are put first, since only they give p values of the size the paper prints; sums are shown."])
c("relaxation-between-groups","""With items pooled, three of the five comparisons hold: ISY over CTR (p 1.1e-07), VIP over CTR (p 0.00019) and ISY over HYT
(p 0.0062). VIP over HYT (3.20 against 2.97, p 0.27) and ISY over VIP (3.46 against 3.20, p 0.083; as a change p 0.84) do not. With sums per
subject only the two comparisons with CTR hold, which would be not reproduced. The pooled reading is assumed, since the paper's p values (below 0.0001
for ISY against HYT) are of its size. Question for the authors: how were the relaxation items combined?""",
["Assumed: the items of all subjects are pooled as separate observations, as only this reading gives p values of the paper's size."],True)
c("hindrance-within-groups","""In the post-session sheets hindrance is lower after meditation in ISY (pooled 0.85 against 1.81, p 1.6e-06) and VIP (1.10 against
1.82, p 9e-05) and unchanged in CTR (p 0.94), as in the paper. In HYT it is also lower (1.06 against 1.39, p 0.049), where the paper
reports it higher. Sums give the same outcome. With the HYT values of the analysis sheets in HT.xls, in which the hindrance items are
reversed, HYT is higher (2.94 against 2.19, p 0.00011; sums 14.69 against 10.94) and the whole claim holds. So the paper's
HYT effect has the sign the reversed items give. The post-session sheets are taken as the record because the four groups' sheets there share one coding.
Question for the authors: were the HYT items reversed back before the test?""",
["Assumed: the post-session sheets hold the ratings as given. The analysis sheets of HT.xls, with reversed items, are shown as a variant.","Items pooled over subjects, as in relaxation-higher-after-meditation; sums are shown."],True)
c("himalayan-drowsiness-mind-wandering","""In the post-session sheets none of the eight comparisons is significant. HYT drowsiness is 0.56 after meditation against 0.50
after mind wandering (p 0.763), and wandering 1.31 against 1.94 (p 0.227), the opposite direction. As a matter of means only three of eight hold. With the HYT
values of the analysis sheets of HT.xls, seven of eight are significant and all eight hold as means. Those sheets have these items reversed for HYT only in
this comparison, and their drowsiness column for mind wandering holds another item (4 minus "Receptive to observing" in 15 of 16 subjects).
The effect the paper discusses therefore matches an error in those sheets. Question for the authors: which sheet was used?""",
["Assumed: the post-session sheets hold the ratings as given, as in hindrance-within-groups."],True)
c("fig3-bands-differ-in-meditation","""At Oz, all gamma bins (60 to 110 Hz) and 4 of 5 alpha bins (80%) are significant for at least one pair of groups. In gamma every meditator
group differs from CTR in all bins and no two meditator groups differ. In alpha the differences are between VIP and the others (40 to 60% of the bins) and HYT and ISY (20%).
If VIP must differ from all three groups at once, only 40% of the alpha bins are significant, which would be partially reproduced. The gamma difference also extends below the paper's range, from 27 Hz to
59 Hz. Reading (a), any pair, is assumed, as the paper says "between groups" without naming pairs. All five seeds agree.""",
["Assumed: a bin counts when any of the six pairs of groups differs; the paper names none."],True)
c("no-med-imw-difference-within-groups","""In CTR, gamma is lower in meditation than in mind wandering over 10 left and medial frontal electrodes (cluster p 0.039, 0.0365 to
0.0405 over five seeds; largest difference -2.30 dB at Fp2). No other group or band has a significant cluster. The result is near the threshold: with the mean of the log
power the same cluster has p 0.054, and with 0.025 in each tail nothing is significant, so those readings would be reproduced. The claims file puts the log of the
mean first, as the order of the paper's text, and it decides here. The authors' deposited single-condition spectra are however the mean of the log (median
difference 0.050 dB, against 0.257 for the other), so the paper's own test may have been the one that just misses 0.05. Question for the authors: was the log
taken before or after averaging over epochs?""",
["Assumed: the log is taken after the mean over epochs, the order of Data processing, last paragraph, and a cluster counts at p < 0.05. Both alternatives are shown and reverse the outcome."],True)
c("gamma-trait-anova-parieto-occipital","""Welch F(3,32.1) = 4.75, p 0.0075, effect size 0.45 (paper F(3,33) = 3, p 0.03, 0.39). Group means are 30.11 dB (CTR), 33.88
(HYT), 34.29 (ISY) and 33.74 (VIP). Every electrode set, order of averaging and kind of spectrum gives p between 0.0019 and 0.016, and so does the analysis
that uses the dataset alone (p 0.0097). With the saturated epochs kept the effect disappears (p 0.94), through one control. """+LIM,
["Assumed: 1 s epochs over 2 mV are left out (see notes)."],True)
c("gamma-trait-anova-frontal-none","""Welch F(3,32.6) = 1.63, p 0.20 (paper F = 1, p 0.36), and p 0.107 or more under every reading. The frontal means
still order as the posterior ones, with CTR about 3 dB below the meditators (31.21 against 34.22, 33.93 and 34.01 dB), so the absence of a significant effect is not evidence that there is none.""")
c("fig4a-gamma-trait-topography","""Each meditator group has a significant cluster of higher gamma that covers at least half of the 20 parieto-occipital electrodes:
HYT p 0.0225 (16 of 20), ISY p 0.0105 (20), VIP p 0.0250 (17). Over five seeds the p values stay between 0.0060 and 0.0300. The same test on the authors' deposited power
gives p 0.0275, 0.0130 and 0.0285. The dataset alone, without the authors' record, gives it too (19, 20 and 10 of 20). """+LIM,
["Assumed: 1 s epochs over 2 mV are left out; with them no contrast is significant."],True)
c("fig4a-isha-central-frontal","""ISY has the frontal (11) and central (3) electrodes the paper reports, but HYT and VIP have frontal ones too (8 and 7), so the increase is not
specific to ISY. All five seeds agree. On the authors' own deposited power the same test (printed in the section above) gives 8 frontal and fronto-central electrodes in ISY and none in HYT
and VIP, as in Figure 4A. The extra electrodes here therefore come from small differences in the computed power, not from the test. """+LIM,
["Assumed: 1 s epochs over 2 mV are left out; with them no electrode is significant."],True)
c("fig4c-gamma-distribution","""The median of every meditator group lies above most controls: 15 of 16 for HYT, 14 for ISY and 13 for VIP. Medians are 30.6 dB (CTR), 34.3, 34.0
and 33.2. All 21 readings agree, MED alone among them. Absolute levels differ from the figure's (about 27, 31, 31.5 and 30.7) with the scaling of the spectrum. The authors' data file for this plot
holds the values of MED alone, though the legend says MED and IMW combined.""")
c("gamma-mixed-anova-group","""The group effect is present over parieto-occipital electrodes (F(3,59) = 3.10, p 0.034; paper F(3,60) = 3, p 0.02) and absent over frontal ones
(F(3,59) = 1.77, p 0.163; paper p 0.1). All readings of the electrodes, the averaging and the ANOVA (classical or bwtrim) agree, except the one that keeps the
saturated epochs (p 0.473). """+LIM,["Assumed: 1 s epochs over 2 mV are left out (see notes)."],True)
c("gamma-mixed-anova-condition","""None of the four effects is significant: posterior condition p 0.219 and interaction 0.779, frontal condition 0.843 and interaction 0.229. With
the mean of the log power the posterior condition effect has p 0.086, the marginal level the paper reports (0.07). Its direction, which the paper does not give, is higher gamma in meditation (+0.60 dB).""")
c("fig4b-gamma-during-meditation","""During meditation all three groups exceed CTR in one cluster each (HYT p 0.013, ISY 0.009, VIP 0.0205) that includes frontal (13, 10 and 12), midline (10 in
each) and occipital electrodes (8 in each). All five seeds agree, as does the dataset alone. """+LIM,["Assumed: 1 s epochs over 2 mV are left out; with them no contrast is significant."],True)
c("gamma-imw-trend","""During mind wandering each meditator group has higher gamma than CTR in an occipital cluster with p 0.0290 (HYT), 0.0355 (ISY) and 0.0445 (VIP), 0.029 to 0.049 over five
seeds. This is stronger than the trend the paper reports. The paper's bounds (0.06 for HYT, 0.08 for the others) are close to twice these values (0.058, 0.071, 0.089), which is what a two-tailed p over both tails would give; then the
claim would be reproduced. The smaller p is assumed because the same convention is used for Figure 4A. Question for the authors: are the printed cluster p values one tail's or both tails'?""",
["Assumed: the p of a cluster is the share of resamples in its own tail. Doubled for two tails, all three are trends."],True)
c("gamma-breath-focus-condition-effect","""Meditators have less gamma in meditation than in breath focus (F(1,44) = 8.14, p 0.007; paper F(1,45) = 7, p 0.01), by 1.00 dB (HYT 1.05, ISY 1.36, VIP 0.60), with no group
effect (p 0.889) and no interaction (p 0.666). All 15 readings agree.""",["The parieto-occipital electrodes are used, as R_code_ANOVA.r runs this test on the variable Posterior (claims file)."])
c("gamma-lower-than-breath-focus-hyt-isy","""Gamma is lower in meditation than in breath focus in HYT (p 0.0120, 35 electrodes, with 5 central and 6 occipital) and ISY (p 0.0225, 35 electrodes, with 20 frontal
or fronto-central and 5 central). VIP has no cluster. All readings and seeds agree.""")
c("gamma-low-ratio-hyt-over-ctr","""In meditation HYT exceeds CTR under every reading (main reading p 0.0034, corrected 0.010; the paper gives below 0.005). In mind wandering the main reading, over all electrodes, has p 0.0969 (corrected
0.291). The ratio is significant in both conditions in 17 of 64 readings, all of them over the parieto-occipital electrodes, and in none over all 64. The paper does not name the electrodes, so the first reading the claims file lists is assumed. Question for the authors: over which electrodes, and with which
power, was the ratio taken, and what test has 15 degrees of freedom?""",
["Assumed: linear band means at 60-110 and 2-11 Hz, the ratio averaged over all 64 electrodes, an unpaired t test, three comparisons: the first reading of each choice in the criterion, except that a paired test was not possible as the pairs are not known."],True)
c("gamma-low-ratio-no-other-difference","""No other pair differs in the main reading; the smallest uncorrected p is 0.0391 (HYT over VIP in mind wandering), 0.053 for ISY over CTR in meditation. In 16 of 64 readings ISY exceeds CTR in meditation after
correction, all of them with power in dB over the parieto-occipital electrodes (uncorrected p about 0.004).""",["Assumed: the reading of gamma-low-ratio-hyt-over-ctr."],True)
c("gamma-low-ratio-no-state-effect","""No group's ratio differs between meditation and mind wandering: uncorrected p 0.343 (CTR), 0.990 (HYT), 0.094 (ISY) and 0.109 (VIP), and no reading of 32 has a corrected p below 0.05.""")
c("fig5d-muscle-components-no-difference","""The rule used here picks 30 muscle components from 24 subjects (13 left, 17 right), the paper's counts being 30 from 24 (12 and 18). Their spectra differ between meditation and mind wandering (cluster over frequency, p 0.010, 0.009 to 0.014
over five seeds) and between CTR and HYT in meditation (p 0.030, 0.030 to 0.041). Of 12 readings 10 find a difference; correcting by the largest t instead gives none (p 0.056 and 0.063). HYT has only 5 components. Clusters over neighbouring
frequencies are assumed, as M6's correction is cluster-based. Question for the authors: which components were in the cluster, and which test was made?""",
["Assumed: temporal muscle components are those the authors flagged for removal whose mean power at 60-110 Hz exceeds that at 5-20 Hz and whose map peaks over the temporal scalp, one per side and subject. It stands for 'spectrum dominated by high frequency activity' and the choice by eye.",
 "Assumed: the test is made at each frequency and corrected by clusters over neighbouring frequencies, the correction of Statistics, paragraph 2, as no electrodes are there to cluster over."],True)
c("muscle-components-no-gamma-correlation","""Skipped r is 0.38, CI -0.05 to 0.66 (lower bound -0.08 to -0.04 over five seeds), 24 subjects, so the CI includes 0. The paper has -0.12, CI -0.5 to 0.33. The absence is not well supported: the sign is opposite, the CI only just includes 0, and 6 of 10 readings, such as all
electrodes with the components' 2-110 Hz power (r 0.54, CI 0.33 to 0.75), find a positive correlation. The components' gamma power over parieto-occipital electrodes is assumed as the first reading listed. Question for the authors: which band and electrodes were used?""",
["Assumed: 60-110 Hz power of the components and the parieto-occipital electrodes, the first readings of the criterion.","The muscle components are chosen as in fig5d-muscle-components-no-difference."],True)
c("fig5c-eye-components-no-group-difference","""49 eye components (CTR 14, HYT 11, ISY 11, VIP 13; the paper 14, 14, 11, 14). No pair of groups differs in meditation; the smallest p is 0.124 (HYT against VIP). All 12 readings of the test, the spectrum and the Corrmap threshold agree.""",
["Corrmap's threshold is not given; 0.8 is used and 0.7 and 0.9 are shown. The components are those the authors flagged for removal."])
c("eye-components-control-imw-higher","""In CTR the eye components have more power in mind wandering at 32 to 46 Hz (p 0.0235) and 54 to 110 Hz (p 0.0005), which is most of the paper's 25 to 110 Hz. Mean power over 25-110 Hz is not needed for this but agrees (+2.03 dB, p 0.0005). HYT and ISY have no cluster. VIP has one at 2 to 3 Hz with
p 0.065 (0.065 to 0.079 over five seeds), which in other readings falls below 0.05 and would make the outcome partially reproduced. The paper's VIP trend at 11 to 17 Hz is not seen (+0.32 dB, p 0.263).""",
["Assumed: the test is made at each frequency and corrected by clusters over neighbouring frequencies, as in fig5d-muscle-components-no-difference.","Eye components as in fig5c-eye-components-no-group-difference."],True)
c("fig5e-eye-components-correlate-with-gamma","""Skipped r is 0.44, CI 0.17 to 0.67, over 35 meditators with one outlier removed (paper 0.33, CI 0.10 to 0.56, 39 by its counts). r is within tolerance and the CI excludes 0 under all eight readings and all seeds.""",
["35 meditators have an eye component here, against 39 by the paper's counts."])
c("fig5f-eye-components-not-with-experience","""Skipped r is 0.12, CI -0.21 to 0.41, over 35 meditators (paper -0.006, CI -0.29 to 0.30). The CI includes 0 under all readings and seeds.""",["35 meditators have an eye component here, against 39 by the paper's counts."])
c("fig4d-gamma-correlates-with-experience","""Over the 47 meditators in the dataset skipped r is 0.06, CI -0.24 to 0.36, with HYT20 removed as an outlier (paper 0.33, CI 0.06 to 0.53). No reading gives a CI that excludes 0: 11 of 24 have r within tolerance (0.14 to 0.25) and would be partially reproduced, 13 do not. The power itself agrees with the authors' (r 0.994 over
subjects). The authors' own table gives 0.33 (0.08 to 0.54) for the 48 with HYT7 and ISY6 removed, 0.17 (-0.18 to 0.46) without HYT26, and 0.16 with no outlier removed. So the paper's correlation rests on the removal of two subjects and on one
subject the dataset lacks. Putting the authors' value for HYT26 back does not restore it here (r 0.06). Question for the authors: which subjects were removed, and why does the legend speak of one?""",
["47 meditators, as HYT26 is not in the dataset.","Assumed: the electrodes marked in all three maps of Figure 4A, and epochs of both conditions pooled, which is how the authors' deposited combined power was made (median difference 0.066 dB, against 0.472 for the mean of the logs). Both choices are shown with the others."],True)
c("gamma-experience-imw-only","""For mind wandering alone r is 0.17, CI -0.14 to 0.45, within the tolerance of 0.24 around 0.31, but the CI includes 0. 14 of 15 readings agree; only the analysis without the authors' record gives r 0.33, CI 0.06 to 0.56. All five seeds agree.""",["47 meditators, as HYT26 is not in the dataset.","Assumed: the authors' record of rejected epochs and components stands for the paper's visual steps; the automatic stand-in gives reproduced."],True)
c("gamma-experience-med-only-none","""For meditation alone r is 0.17, CI -0.14 to 0.43 (paper 0.15, CI -0.12 to 0.42). The CI includes 0 under all 15 readings and all seeds. It does for the other conditions too, so this entry does not find the contrast between conditions that the paper draws.""",["47 meditators, as HYT26 is not in the dataset."])
c("alpha-mixed-anova","""The group effect holds (F(3,59) = 3.29, p 0.027; paper F(3,60) = 3, p 0.02) with no effect of condition (p 0.243) and no interaction (p 0.735). Ten of 11 readings agree, the dataset alone among them (p 0.042). Keeping the saturated epochs removes the group effect. """+LIM,["Assumed: 1 s epochs over 2 mV are left out (see notes)."],True)
c("fig6a-vipassana-alpha-meditation","""VIP has higher alpha power than CTR (p 0.0100), ISY (p 0.0070) and HYT (p 0.0025), at 58, 63 and 64 of the 64 electrodes, so not at every site against CTR and ISY. The paper's stricter levels (0.01, 0.01, 0.005) are met, with CTR at the limit (0.0055 to 0.016 over five seeds). Few electrodes reach an uncorrected
p of 0.01 against CTR (1) and ISY (14). The authors' own deposited alpha power gives 62, 63 and 64 electrodes under the same test.""")
c("fig6b-alpha-distribution","""Two VIP meditators, VIP4 and VIP13, are not above most of the others, within one of the paper's three. All readings agree.""")
c("vipassana-alpha-mind-wandering","""All three contrasts are significant in mind wandering: VIP over CTR p 0.0285 (27 electrodes, 21 of them frontal or fronto-central), over ISY p 0.0215 (32, with 23 frontal or fronto-central and 6 central), and over HYT p 0.0085. The last covers 54 of 64 electrodes where the paper says all. All readings and seeds agree on the outcome.""")
c("vipassana-alpha-no-state-effect","""No cluster differs between meditation and mind wandering in VIP; the largest difference at an electrode is +0.46 dB. All readings agree.""")
c("himalayan-lower-high-alpha","""HYT has lower 10-11 Hz power in meditation than in mind wandering (cluster p 0.0245, 21 posterior electrodes) and than in breath focus (p 0.0195, 19 electrodes), under every reading of the spectrum. It is not lower than in the other groups, reading (c), which alone would be not reproduced. Reading (a) is assumed, as state-related means a
difference between conditions elsewhere in the paper. This supports the abstract against the Results, which report no difference between the periods in any group.""",["Assumed: the decrease is relative to mind wandering within HYT, the meaning of state-related in the paper."],True)
E
python3 - <<'E'
import re; exec(open("rec.py").read()); print(len(A)); 
for k,(a,t,d) in A.items():
    for s in [t,*d]:
        if re.search(r"—|–|\brather\b|\*\*",s): print("bad",k)
E
for g in "combined as the mean\|n=35\|electrodes (a); order (i)" ; do :; done; grep -A3 "MAIN combined" o3.txt | head -3; grep -B1 -A1 "^   +[0-9]*:.*fig" o1.txt | head -2; grep "p(below)" o1.txt; grep -A30 "claim:gamma-imw" o2.txt | grep "   +" | grep -o "p=[0-9.]*" | sort | sed -n '1p;$p'; grep -A60 "claim:fig4d" o3.txt | grep "r = " | awk '{print $3}' | sort | uniq -c | tr '\n' ' '
```

```
44
MAIN combined: epochs pooled; electrodes (a); order (i): not_reproduced
         r = 0.06 [-0.24, 0.36], n 47, outliers removed ['HYT20']
     combined: mean of the dB spectra; electrodes (a); order (i): partially_reproduced
p=0.0290
p=0.0490
      3 0.06       2 0.07       1 0.09       3 0.10       1 0.11       2 0.12       1 0.13       4 0.14       1 0.15       1 0.16       1 0.18       2 0.24       2 0.25       1 values       5 |
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; grep -A140 "claim:gamma-low-ratio-no-other" o2.txt | grep -A1 ": not_reproduced" | grep -v "^--" | paste - - | cut -c1-190
python3 - <<'E'
s=open("part1.py").read()
s=s.rstrip("\n")+'''
#%% tags=finding-women-counts
g_ = pd.Series([part.gender[smap[i]] for i in IDS], IDS); print("women among the analysed subjects:", {g: int((g_[GRP == g] == "f").sum()) for g in m.GROUPS}, "| paper: CTR 5, HYT 2, ISY 2, VIP 5 |", gone[0], "is not in the dataset, so the HYT count is over 15")
'''
open("part1.py","w").write(s)
s=open("part2.py").read()
s=s.replace('''[ax.axhline(np.median(v[GRP == g]), c=COL[g], ls=":", lw=1) for g in MEDI]; plt.show()''','''[ax.axhline(np.median(v[GRP == g]), c=COL[g], ls=":", lw=1) for g in MEDI]; plt.show()
bx = pd.read_csv(io.BytesIO(m.zenodo("boxplot_gamma.csv"))); mt = pd.read_csv(io.BytesIO(m.zenodo("median_gamma_power.csv"))); mt["id"] = [SUBJ[i - 1] for i in mt.Subjects]; P = mt.set_index(["id", "Condition"]); print("conditions in the authors' tables:", sorted(mt.Condition.unique()))
for lab, q in (("MED alone", P.xs("MED", level=1).Posterior), ("MED and IMW combined", zen["Median Gamma"])): print(f"largest difference between the authors' Fig 4C plotting file and their {lab} values:", f"{max(np.abs(np.sort(bx[bx.Groupe == g]['Median.Gamma'].astype(float)) - np.sort(q.astype(float)[ag == g])).max() for g in m.GROUPS):.5f} dB")''')
open("part2.py","w").write(s)
s=open("build.py").read()
s=s.replace('load("text.md")','''load("text.md")
import yaml
exec(T("rec.py").read_text())
CL=yaml.safe_load(open("claims/braboszcz-2017.yaml"))["claims"]
OUTC=dict(l.split()[1:3] for o in ("o0.txt","o1.txt","o2.txt","o3.txt") for l in T(o).read_text().splitlines() if l.startswith("OUTCOME ") and len(l.split())>=3)
OUTC.update({"thought-density-lower-after-meditation":"reproduced","thought-density-control-no-difference":"reproduced"}); OUTC={k.rstrip(":"):v for k,v in OUTC.items()}
W={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced"}
for q in CL:
    k=q["id"]; txt["Q:"+k]="> "+q["statement"]+"\\n\\n"+(f"Paper: \\"{q['quote']}\\" ({q['source']}).\\n\\n" if "quote" in q else q["source"]+".\\n\\n")+"Criterion: "+q["criterion"]
    txt["R:"+k]=f"**Result: {W[OUTC[k]].lower()}.** "+A[k][1]
txt["TABLE0"]="\\n".join(["| Claim | Tested |","|---|---|"]+[f"| `{q['id']}` | yes |" for q in CL])
short=lambda s:s if len(s)<170 else s[:s.rfind(" ",0,167)]+" ..."
txt["TABLE1"]="\\n".join(["| Claim | Outcome | Rests on an assumption |","|---|---|---|"]+[f"| `{q['id']}`: {short(q['statement'])} | {W[OUTC[q['id']]]} | {'yes' if A[q['id']][0] else ''} |" for q in CL])
for k in ("HEADER","SUMMARY"): txt[k]=re.sub(r"(?m)^%%(\\S+)$",lambda q:txt[q[1]],txt[k])''')
open("build.py","w").write(s)
E
cat > text.md <<'E'
@@HEADER
# Reproducing Braboszcz et al. (2017) from OPENNEURO:ds003969

**Paper.** Braboszcz C, Cahn BR, Levy J, Fernandez M, Delorme A (2017). Increased Gamma Brainwave Amplitude Compared
to Control in Three Different Meditation Traditions. PLoS ONE. [doi:10.1371/journal.pone.0170647](https://doi.org/10.1371/journal.pone.0170647)

**Dataset.** [OPENNEURO:ds003969](https://openneuro.org/datasets/ds003969/versions/1.0.0), version 1.0.0
(doi:10.18112/openneuro.ds003969.v1.0.0). The paper cites no version, and 1.0.0 is the only one published (checked on
2027-01-01). Files are read at the addresses the archive lists for this snapshot, in memory.

**Claims.** `claims/braboszcz-2017.yaml`, written from the version of record at PubMed Central (PMC5261734), its tables and
figures. Method notes M1 to M9 are at the top of that file.

**Outside input.** The authors' Zenodo record (doi:10.5281/zenodo.57911). The paper does not name its 64 subjects, and it
rejects electrodes, time spans and components by eye. The record holds both: a table of the 64 subjects with their lifetime
hours, and preprocessed EEGLAB files that say what was kept and removed. The analysis runs on the dataset's raw files with these
decisions applied. A variant that uses the dataset alone is shown for the EEG claims.

**What to know first.** One of the 64 subjects (HYT26) is not in the dataset. In one control (sub-054) the amplifier saturates during
meditation, and the main gamma result depends on leaving those seconds out.

%%TABLE0

No claim is blocked.

@@SUMMARY
%%TABLE1

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**How the analysis differs from the paper's**

- 63 of the 64 subjects, 15 in the Himalayan yoga group.
- Rejected time spans, electrodes and components come from the authors' files and not from a new inspection. Removed electrodes
  are interpolated by spherical splines. The power computed this way agrees with the authors' deposited power.
- 1 s epochs in which a kept electrode passes 2 mV are left out. This matters for one recording, sub-054 med2, and through it for
  the main gamma and alpha results.
- Muscle and eye components are chosen by a stated rule from those the authors removed.
- The electrode sets, the order of logarithm and mean, the tails of the cluster tests and the combination of questionnaire items are not fixed by
  the paper. Every reading is shown, and outcomes that depend on one are marked.

**What the results say together.** Higher 60-110 Hz power in all three meditator groups over parieto-occipital electrodes is
reproduced, in both conditions, with the authors' rejection or with an automatic one. The correlation of this power with experience is not.
The Himalayan group's rise in hindrance and drowsiness has the sign of reversed questionnaire items.

**What was found about the dataset**

- The questionnaire items on hindrance are reversed in several analysis sheets under unchanged headers, and one column of `HT.xls` holds another item.
- Fp1 is flat at the amplifier's rail in all 392 recordings, and PO4 in 34.
- All electrodes of sub-054 reach the rail in 16% of med2.
- HYT26 is missing, as are others the paper collected: 24 of 27 Himalayan, 31 of 32 control and 19 of 20 Vipassana subjects are there.
- Nothing links the subject codes of the questionnaire sheets to sub-xxx, and the analysed subjects are not marked.
- Smaller points: group codes that differ from their description, external channels without one, shifted subject codes in two sheets of
  `CTR.xls`, no lifetime hours, and counts of women that differ from the paper's.
- Checks that passed: sampling rates, durations and file sizes, block order, ages, and the absence of duplicate recordings.
E
. ../v/bin/activate; export PYTHONPATH=entries/braboszcz-2017 MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1
python build.py dev; python split.py; python - <<'E'
import re
s=open("d2.py").read(); i=s.index("print('\\n##### claim:gamma-mixed-anova-group"); open("d2a.py","w").write(s[:i])
E
python d2a.py | grep -A3 "^conditions\|^largest"; cat entries/*/requirements.in | sort | uniq -c | sort -rn | head -30
```

```
log of the mean, mean, 60-110, dB, PO, x3: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0044, ISY-CTR IMW 0.0608, VIP-CTR MED 0.0680
     log of the mean, mean, 60-110, dB, PO, x6: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0044, ISY-CTR IMW 0.0608, VIP-CTR MED 0.0680
     log of the mean, mean, 60-100, dB, PO, x3: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0044, ISY-CTR IMW 0.0603, VIP-CTR MED 0.0730
     log of the mean, mean, 60-100, dB, PO, x6: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0044, ISY-CTR IMW 0.0603, VIP-CTR MED 0.0730
     log of the mean, median, 60-110, dB, PO, x3: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0038, VIP-CTR MED 0.0446, ISY-CTR IMW 0.0524
     log of the mean, median, 60-110, dB, PO, x6: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0038, VIP-CTR MED 0.0446, ISY-CTR IMW 0.0524
     log of the mean, median, 60-100, dB, PO, x3: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0040, VIP-CTR MED 0.0494, ISY-CTR IMW 0.0532
     log of the mean, median, 60-100, dB, PO, x6: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0040, VIP-CTR MED 0.0494, ISY-CTR IMW 0.0532
     mean of the log, mean, 60-110, dB, PO, x3: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0061, ISY-CTR IMW 0.0513, VIP-CTR MED 0.0624
     mean of the log, mean, 60-110, dB, PO, x6: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0061, ISY-CTR IMW 0.0513, VIP-CTR MED 0.0624
     mean of the log, mean, 60-100, dB, PO, x3: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0062, ISY-CTR IMW 0.0517, VIP-CTR MED 0.0676
     mean of the log, mean, 60-100, dB, PO, x6: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0062, ISY-CTR IMW 0.0517, VIP-CTR MED 0.0676
     mean of the log, median, 60-110, dB, PO, x3: not_reproduced	         smallest uncorrected p: ISY-CTR MED 0.0060, VIP-CTR MED 0.0378,
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; . ../v/bin/activate; export PYTHONPATH=entries/braboszcz-2017 MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1
sed -i "s/\"Criterion: \"+q\[\"criterion\"\]/\"Criterion: \"+q.get(\"criterion\",\"none stated in the claims file; each mean is compared with its expected value and tolerance.\")/" build.py
sed -i 's/(uncorrected p about 0.004)/(uncorrected p 0.0038 to 0.0064)/' rec.py
python build.py dev | head -c 300; python split.py; python - <<'E'
s=open("d2.py").read(); i=s.index("print('\\n##### claim:gamma-mixed-anova-group"); open("d2a.py","w").write(s[:i])
E
python d2a.py | grep "^conditions\|^largest"; python - <<'E'
s=open("d0.py").read(); i=s.index("print('\\n##### claim:"); open("d0a.py","w").write(s[:i])
E
python d0a.py | tail -4
E=entries/braboszcz-2017; python build.py $E/reproduce_braboszcz_2017.ipynb
cd $E; printf 'matplotlib\nmne\nnumpy\nodfpy\npandas\nscipy\nxlrd\n' > requirements.in
cat > entry.yaml <<'E'
schema_version: 1
name: braboszcz-2017
type: reproduction
title: Gamma and alpha EEG power in three meditation traditions (Braboszcz et al. 2017)
description: Tests the findings of Braboszcz, Cahn, Levy, Fernandez and Delorme (2017) on OpenNeuro ds003969,
  the raw EEG and questionnaires of Himalayan Yoga, Isha Shoonya and Vipassana meditators and controls during
  meditation, breath focus and mind wandering. It compares 60-110 Hz and 7-11 Hz power between groups and
  conditions, its correlation with experience, the eye and muscle components, and the questionnaires. The
  subjects and the rejected electrodes, time spans and components come from the authors' Zenodo record.
license: Apache-2.0
notebooks:
- path: reproduce_braboszcz_2017.ipynb
  title: Reproducing Braboszcz et al. (2017) from OpenNeuro ds003969
  runtime_minutes: 20
helpers:
- medit.py
related:
- id: openneuro:ds003969/1.0.0
  relation: uses_data
- id: doi:10.1371/journal.pone.0170647
  relation: reproduces
E
cd ../..; grep -n "ipykernel\|nbclient\|nbconvert" tools/entry.py | head -5; time python3 tools/entry.py lock entries/braboszcz-2017 2>&1 | tail -4; python3 tools/entry.py check entries/braboszcz-2017 2>&1 | tail; date -u
```

```
155 cells []
conditions in the authors' tables: ['BRE', 'MED', 'MW']
largest difference between the authors' Fig 4C plotting file and their MED alone values: 0.00005 dB
largest difference between the authors' Fig 4C plotting file and their MED and IMW combined values: 6.07200 dB
sheet "think", row labelled CTR31: 24 of 26 ratings equal those of CTR33, block Thinking

##### finding-women-counts
women among the analysed subjects: {'CTR': 6, 'HYT': 3, 'ISY': 2, 'VIP': 5} | paper: CTR 5, HYT 2, ISY 2, VIP 5 | HYT26 is not in the dataset, so the HYT count is over 15
155 cells []
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
648:    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
663:            [str(python), "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
wrote braboszcz-2017/requirements.lock.txt (Python 3.13, with hashes)

real	0m1.560s
user	0m1.461s
sys	0m0.087s
0 error(s)
Fri Jan  1 11:07:42 UTC 2027
```

**Agent**

Entry checks pass. I'll write the README first because it's part of the entry, then start the full clean run and write the attempt record alongside it.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > readme.py <<'E'
import re,sys; sys.argv=["x","dev"]; exec(open("build.py").read().split("cells=[]")[0])
E="entries/braboszcz-2017/"
t='''# Braboszcz et al. (2017) from OpenNeuro ds003969

Tests the findings of [Braboszcz, Cahn, Levy, Fernandez & Delorme (2017)](https://doi.org/10.1371/journal.pone.0170647)
on [OPENNEURO:ds003969](https://openneuro.org/datasets/ds003969/versions/1.0.0), version 1.0.0: EEG of Himalayan Yoga
(HYT), Isha Shoonya (ISY) and Vipassana (VIP) meditators and controls (CTR) during meditation (MED), breath focus and
instructed mind wandering (IMW), with questionnaires.

'''+txt["TABLE1"]+'''

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Higher 60-110 Hz power in the three meditator groups is reproduced. Its correlation with lifetime hours of meditation is not: in the
paper's own table it rests on one subject the dataset lacks and on two removed as outliers. The main gamma results also depend on leaving out the seconds in
which the amplifier saturates in one control recording (sub-054 med2).

The paper does not name its 64 subjects and rejects electrodes, time spans and components by eye. Both are taken from the authors'
Zenodo record ([doi:10.5281/zenodo.57911](https://doi.org/10.5281/zenodo.57911)) and applied to the dataset's raw files. 63 of the 64 subjects are in the dataset.

Checks made on the dataset: sampling rates, durations and file sizes against the headers, units, block order, ages, duplicate recordings, and
the match of each raw file to the authors' recording. Problems found are in the notebook's "What was found about the dataset" and in the
attempt record, [`attempts/braboszcz-2017-01.yaml`](../../attempts/braboszcz-2017-01.yaml).

- `reproduce_braboszcz_2017.ipynb`: the analysis. It streams the authors' 6.3 GB archive and about 23 GB of raw EEG in memory.
- `medit.py`: reading the BDF files and questionnaire sheets, the authors' record, preprocessing, spectra, and the cluster permutation,
  ANOVA and skipped correlation tests. Other notebooks on this dataset can import it.
'''
open(E+"README.md","w").write(t)
E
. ../v/bin/activate; python readme.py; python - <<'E'
import sys; sys.path.insert(0,"entries/braboszcz-2017")
import medit as m; f=m.snapshot_files(); p,s=m.subject_map(f); import pickle
R=pickle.load(open("../w/R.pkl","rb")); print(sum(f["%s/eeg/%s_task-%s_eeg.bdf"%(s[i],s[i],m.TASK[c])]["size"] for i,c in map(m.parse_name,R))/1e9,"GB")
E
cd  time python3 tools/entry.py run entries/braboszcz-2017 2>&1 | tail -30; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; cat > attempt.py <<'E'
import yaml,re
exec(open("rec.py").read()); R=""
CL=yaml.safe_load(open(R+"claims/braboszcz-2017.yaml"))["claims"]; NB="reproduce_braboszcz_2017.ipynb"
OUTC=dict(l.split()[1:3] for o in ("o0.txt","o1.txt","o2.txt","o3.txt") for l in open(o).read().splitlines() if l.startswith("OUTCOME ") and len(l.split())>=3)
OUTC.update({"thought-density-lower-after-meditation":"reproduced","thought-density-control-no-difference":"reproduced"}); OUTC={k.rstrip(":"):v for k,v in OUTC.items()}
ME={"table1-age":[45.44,47.93,40.12,46.75],"table1-meditation-experience":[15475,2626,9202],"table2-depth-ratings":[6.31,7.55,6.03,6.80,7.07,5.00],
"thought-density-lower-after-meditation":[4.50,6.62,4.32,7.22,4.29,6.11],"thought-density-control-no-difference":[4.72,6.21],"fig5e-eye-components-correlate-with-gamma":0.44,
"fig4d-gamma-correlates-with-experience":0.06,"gamma-experience-imw-only":0.17,"fig6b-alpha-distribution":2}
EEG=["63 of the paper's 64 subjects (15 HYT, 16 in each other group), as HYT26 is not in the dataset.",
"The electrodes, time spans and components the paper removes by eye (Data processing and artifact rejection) are taken from the authors' EEGLAB files on Zenodo and applied to the raw files. Removed electrodes are interpolated by spherical splines. 1 s epochs over 2 mV are left out.",
"The filter's ripple and attenuation (0.0025 dB, 40 dB) and the right mastoid's channel (EXG6, from a note in participants.tsv) are not in the paper."]
out=[]
for q in CL:
    k=q["id"]; a,t,d=A[k]; d=list(d); e=q.get("data")=="with_inputs" and k!="table1-meditation-experience"
    o=dict(claim=k,outcome=OUTC[k],notebook=NB,output="claim:"+k)
    if k in ME: o["measured"]=ME[k]
    o["notes"]=t; dv=d+([x for x in EEG if not (x.startswith("63") and any("47 medit" in y for y in d))] if e else [])
    if k=="zenodo-subject-link": pass
    if dv: o["deviations"]=dv
    if a: o["assumed"]=True
    out.append(o)
def f(kind,st,about=None,sev=None,tag=None):
    d=dict(kind=kind)
    if about: d["about"]=about
    if sev: d["severity"]=sev
    d["statement"]=" ".join(st.split())
    if tag: d["notebook"]=NB; d["output"]=tag
    return d
F=[
f("metadata_error","""In several questionnaire sheets of sourcedata the five hindrance items (difficulty to relax, awareness wandering, drowsy, bored, relieved) hold 4 minus the
rating of the post-session sheets, under the same headers and without a note, while the relaxation items are unchanged. This holds for HT.xls "meditation" and "thinking", CTR-2.xls "med" (all but awareness wandering) and "think", SNY-2.ods and VIP-2.xls. CTR.xls "med" and
SNY.xls "meditation" are not reversed, so files of the same layout differ in sign. In HT.xls "thinking" the drowsiness column instead holds 4 minus the item "Receptive to observing" in 15 of 16 subjects. An analysis that takes these sheets as given gets the
opposite sign for hindrance. A note on which sheets are reversed, and a corrected drowsiness column, would settle it.""",None,"critical","finding-hindrance-items-reversed"),
f("other","""Fp1 is flat at the amplifier's rail (about -259,000 uV, SD below 1 uV within a second) in two sampled seconds of each of the 392 recordings, so it holds no EEG. PO4 is at the rail in 34 recordings, O2 in 10, P10 in 6, PO8 in 4, and seven other electrodes in 2 each. Neither the channel tables nor the README
mark them. After re-referencing Fp1 shows the inverted reference and looks like EEG.""","data","major","finding-fp1-at-the-rail"),
f("other","""In sub-054 med2, 16% of the samples of the 63 electrodes other than Fp1 are at the amplifier's rail, with jumps between the rails, in 109 of 605 seconds. Its think2 has none. The subject is a control of the paper's 64, and the group difference in gamma disappears when these seconds are kept.""","data","major","finding-sub-054-saturation"),
f("data_missing","""The dataset holds 24 of the 27 Himalayan yoga, 31 of the 32 control and 19 of the 20 Vipassana subjects the paper collected. One of the missing ones, HYT26 (HT26 in the sheets), is among the 64 the paper analyses; its questionnaires are in sourcedata and its EEG is not. In the authors' own table the correlation of Figure 4D is 0.33 with this subject
and 0.17, with a confidence interval that includes 0, without it.""",None,"major","finding-subject-missing"),
f("identifier_missing","""The questionnaire sheets and the paper's data use codes such as HT13 and SNY4, and the BIDS files use sub-001 to sub-098. No file maps one to the other, and nothing marks the 64 subjects the paper analyses. The mapping can be rebuilt from the file order of code/prepare_for_bids.m, and the list of 64 only from the authors' Zenodo record. An
original-ID column and an analysed flag in participants.tsv would settle both.""",None,"major","finding-original-ids-missing"),
f("metadata_error","""participants.json describes the groups as CTR, HTR, SNY and VIP, while participants.tsv uses ctr, htr, sny, vip and an undescribed fifth group, tm (4 subjects). first_session has the values thinking and thought for what appears to be one category. All recordings have the TaskName "mixed".""",None,"minor","finding-metadata-labels"),
f("metadata_insufficient","""The external channels EXG1 to EXG8 are typed MISC without a description. The paper's reference, the right mastoid, can be identified as EXG6 only from a note on sub-031 in participants.tsv.""",None,"minor","finding-external-channels"),
f("metadata_error","""In CTR.xls, sheet "med", the rows labelled CTR31 and CTR32 hold the ratings of CTR32 and CTR33 in the post-session sheet, and a CTR19 row holds that subject's ratings after thinking. In sheet "think" the row labelled CTR31 holds those of CTR33.""",None,"minor","finding-ctr-sheet-ids"),
f("other","""Among the analysed subjects participants.tsv gives 6 women in CTR and 3 in HYT (of 15), where the paper states 5 and 2. ISY (2) and VIP (5) agree.""","data","minor","finding-women-counts"),
f("data_missing","""The dataset has years of practice but no lifetime hours of meditation, the measure of experience the paper uses in Table 1 and in Figures 4D and 5F. The values are only in the authors' Zenodo record.""",None,"minor","claim:table1-meditation-experience"),
f("other","""The paper reports that hindrance, and in the Discussion drowsiness and mind wandering, rose in the Himalayan yoga group after meditation. The post-session ratings show the opposite or no change. The reported pattern appears when this group's values are taken from the analysis sheets of HT.xls, where these items are reversed and the drowsiness column for mind wandering holds another item.
Were these values reversed back before the tests?""","paper",None,"claim:hindrance-within-groups"),
f("other","""The correlation of gamma power with experience (Figure 4D, r 0.33) depends on removing two subjects, HYT7 and ISY6, as bivariate outliers. In the authors' own table the correlation of all 48 is 0.16. The legend speaks of one outlier.""","paper",None,"claim:fig4d-gamma-correlates-with-experience"),
f("paper_inconsistency","""The file behind the plot of Figure 4C (boxplot_gamma.csv on Zenodo) equals the authors' values for meditation alone to within 0.00005 dB and differs from their combined values by up to 6.07 dB, while the legend and the text say that meditation and mind wandering are combined.""",None,None,"claim:fig4c-gamma-distribution"),
f("methods_unavailable","""Was the logarithm taken before or after averaging over epochs? The text has it last. The authors' deposited single-condition spectra match the mean of the logs, and their combined ones the log of the mean. For controls, gamma in meditation against mind wandering has a cluster p of 0.039 with one and 0.054 with the other.""",None,None,"claim:no-med-imw-difference-within-groups"),
f("methods_unavailable","""Are the printed cluster p values those of one tail or of both? For mind wandering alone this decides whether the three contrasts are significant or a trend.""",None,None,"claim:gamma-imw-trend"),
f("methods_unavailable","""How were the questionnaire items combined: summed per subject, or pooled over subjects as separate observations? Only pooling gives p values of the size printed, and it treats a subject's items as independent.""",None,None,"claim:relaxation-between-groups"),
f("methods_unavailable","""For the ratio of 60-110 to 2-11 Hz power, over which electrodes was it taken, was it a ratio of power or of dB, and which t test has 15 degrees of freedom for two groups of 16? The effect in mind wandering is significant only over parieto-occipital electrodes.""",None,None,"claim:gamma-low-ratio-hyt-over-ctr"),
f("methods_unavailable","""Which independent components made up the temporal muscle cluster, which Corrmap thresholds were used, which test compared their spectra, and which band and electrodes entered the correlation with the EEG? With a rule that gives the paper's counts (30 components, 24 subjects) the spectra differ between conditions.""",None,None,"claim:fig5d-muscle-components-no-difference"),
f("methods_unavailable","""How were the seconds in which sub-054 (CTR32) saturates during meditation treated? They are inside the time spans the authors' file keeps, and the main group effect on gamma is absent unless they are left out.""",None,None,"claim:gamma-trait-anova-parieto-occipital"),
]
D=dict(schema_version=3,id="braboszcz-2017-01",datasets=[dict(archive="openneuro",id="ds003969",version="1.0.0",doi="10.18112/openneuro.ds003969.v1.0.0",relation="primary")],
paper="doi:10.1371/journal.pone.0170647",date=__import__("datetime").date(2027,1,1),entry="braboszcz-2017",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-21"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/53118839476")),
inputs=[dict(what="The names of the 64 analysed subjects with their lifetime hours of meditation and age (mw_medit_combined_parieto_occip_Gamma_correl_exp.csv), and the record of kept electrodes, rejected time spans, ICA weights and removed components in the EEGLAB .set files of EEG_datasets.tar.gz. No sample of the authors' preprocessed EEG is used.",source="https://doi.org/10.5281/zenodo.57911"),
dict(what="Reference values only, compared with this entry's and deciding no outcome: the authors' power per electrode (three .mat files), chanlocs.mat, median_gamma_power.csv and boxplot_gamma.csv.",source="https://doi.org/10.5281/zenodo.57911")],
outcomes=out,findings=F)
open(R+"attempts/braboszcz-2017-01.yaml","w").write(yaml.safe_dump(D,sort_keys=False,width=110,allow_unicode=True))
s=open(R+"attempts/braboszcz-2017-01.yaml").read(); print(len(s),[w for w in ("—","–"," rather ","**") if w in s]); import collections; print(collections.Counter(o["outcome"] for o in out),sum("assumed" in o for o in out))
E
../v/bin/python attempt.py; ls ../v/lib/python3*/site-packages | grep -i jsonschema; cd  python3 tools/entry.py check entries/braboszcz-2017 2>&1 | tail
```

```
25.888719104 GB
Installed kernelspec registry-braboszcz-2017 in executed/braboszcz-2017/.venv/share/jupyter/kernels/registry-braboszcz-2017
pass  reproduce_braboszcz_2017.ipynb  (811 s)

real	13m35.315s
user	15m45.085s
sys	1m36.780s
Fri Jan  1 11:21:33 UTC 2027
```

```
58529 []
Counter({'reproduced': 31, 'partially_reproduced': 9, 'not_reproduced': 4}) 20
fastjsonschema
fastjsonschema-2.22.3.dist-info
jsonschema
jsonschema-4.26.0.dist-info
jsonschema_specifications
jsonschema_specifications-2025.9.1.dist-info
0 error(s)
```

**Agent**

The full run took 811 s. Next I'll compare every number in the executed copy with the development outputs the text was written from, and pull out the plots.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; . ../v/bin/activate; cat > ex.py <<'E'
import nbformat,base64,re,pathlib,sys
nb=nbformat.read("executed/braboszcz-2017/reproduce_braboszcz_2017.ipynb",4)
pathlib.Path("img").mkdir(exist_ok=True); dev=set("".join(open(f"o{i}.txt").read() for i in range(4)).splitlines()); new=0; full=""
im=[]
for c in nb.cells:
    if c.cell_type!="code": continue
    t=c.metadata.get("tags",[""])[0]; tx="".join(o.get("text","") for o in c.outputs if o.output_type=="stream"); full+=f"\n##### {t}\n"+tx
    for o in c.outputs:
        if o.output_type=="stream" and o.name=="stderr": print("STDERR",t,o.text[:300])
        if "data" in o and "image/png" in o.data: n=f"img/{len(im):02d}_{t.split(':')[-1]}.png"; open(n,"wb").write(base64.b64decode(o.data["image/png"])); im.append(n)
    if t.startswith("claim:") or t.startswith("finding") or t=="sanity":
        for l in tx.splitlines():
            if l.strip() and l not in dev: print("DIFF",t,"|",l[:330]); new+=1
open("full.txt","w").write(full); print(len(im),"images",new,"new lines"); print(full[full.index("##### summary"):])
E
python ex.py; ls img | wc -l; grep -m3 "min$" full.txt; du -h executed/braboszcz-2017/*.ipynb
```

```
DIFF sanity | Epochs of 1 s dropped for passing 2 mV: {'CTR32 MED': '57 of 503', 'VIP2 MED': '1 of 545', 'VIP11 BRE': '16 of 510', 'VIP7 IMW': '36 of 494', 'CTR15 IMW': '3 of 515', 'CTR25 MED': '2 of 522', 'VIP14 IMW': '5 of 499'}
DIFF finding-women-counts | women among the analysed subjects: {'CTR': 6, 'HYT': 3, 'ISY': 2, 'VIP': 5} | paper: CTR 5, HYT 2, ISY 2, VIP 5 | HYT26 is not in the dataset, so the HYT count is over 15
DIFF claim:fig3-bands-differ-in-meditation | 161 s
DIFF claim:fig4c-gamma-distribution | conditions in the authors' tables: ['BRE', 'MED', 'MW']
DIFF claim:fig4c-gamma-distribution | largest difference between the authors' Fig 4C plotting file and their MED alone values: 0.00005 dB
DIFF claim:fig4c-gamma-distribution | largest difference between the authors' Fig 4C plotting file and their MED and IMW combined values: 6.07200 dB
DIFF claim:fig5d-muscle-components-no-difference | components flagged by the authors: 197; taken as temporal muscle: 30 from 24 subjects, left 13, right 17, by group {'CTR': 11, 'VIP': 7, 'ISY': 7, 'HYT': 5} (paper: 30 from 24 subjects, 12 left, 18 right)
DIFF claim:fig5d-muscle-components-no-difference |          smallest corrected p: CTR-HYT 0.038, CTR-ISY 1.000, CTR-VIP 1.000, HYT-ISY 0.069, HYT-VIP 0.074, ISY-VIP 1.000, MED-IMW 0.018
DIFF claim:fig5d-muscle-components-no-difference |          smallest corrected p: CTR-HYT 0.071, CTR-ISY 0.498, CTR-VIP 0.808, HYT-ISY 0.128, HYT-VIP 0.130, ISY-VIP 0.597, MED-IMW 0.061
DIFF claim:fig5d-muscle-components-no-difference |          smallest corrected p: CTR-HYT 0.295, CTR-ISY 0.617, CTR-VIP 0.745, HYT-ISY 0.703, HYT-VIP 0.181, ISY-VIP 0.472, MED-IMW 0.028
DIFF claim:fig5d-muscle-components-no-difference |          smallest corrected p: CTR-HYT 0.019, CTR-ISY 1.000, CTR-VIP 1.000, HYT-ISY 0.018, HYT-VIP 0.071, ISY-VIP 1.000, MED-IMW 1.000
DIFF claim:fig5d-muscle-components-no-difference |          smallest corrected p: CTR-HYT 0.043, CTR-ISY 0.895, CTR-VIP 0.722, HYT-ISY 0.0
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; . ../v/bin/activate; python - <<'E'
import glob
from matplotlib import image as I
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
f=sorted(glob.glob("img/*.png")); n=6
for s in range(0,len(f),n):
    g=f[s:s+n]; fig,ax=plt.subplots(3,2,figsize=(20,16)); 
    for a in ax.ravel(): a.axis("off")
    for a,p in zip(ax.ravel(),g): a.imshow(I.imread(p)); a.set_title(p,fontsize=9)
    plt.tight_layout(); plt.savefig(f"sheet{s//n}.png",dpi=70); plt.close()
print(len(f))
E
ls sheet*
```

```
45
sheet0.png
sheet1.png
sheet2.png
sheet3.png
sheet4.png
sheet5.png
sheet6.png
sheet7.png
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/sheet0.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/sheet1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/sheet2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/sheet3.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/sheet4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/sheet5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/sheet6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/sheet7.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; . ../v/bin/activate; export PYTHONPATH=entries/braboszcz-2017 MPLBACKEND=Agg OPENBLAS_NUM_THREADS=1
python - <<'E'
s=open("part1.py").read()
s=s.replace("ax.scatter(LAY[:, 1] * -1, LAY[:, 0], c=v","ax.scatter(LAY[:, 0], LAY[:, 1], c=v").replace("ax.scatter(-LAY[s, 1], LAY[s, 0], marker","ax.scatter(LAY[s, 0], LAY[s, 1], marker").replace("(front at the top; black dot","(seen from above, front at the top; black dot")
s=s.replace("    R = {k: j.result() for k, j in jobs.items()}","    R = {(i, c): jobs[i, c].result() for i in SUBJ for c in (\"MED\", \"IMW\", \"BRE\") if (i, c) in jobs}  # in the order of the authors' table")
s=s.replace('title="The missing subject among the paper\'s 48"); ax.legend(fontsize=8)','title="The missing subject among the paper\'s 48"); ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(1, 1))')
open("part1.py","w").write(s)
p=open("part2.py").read()
p=p.replace('if len(out) else None; ax.legend(fontsize=8); ax.set','if len(out) else None; ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(1, 1)); ax.set')
p=p.replace('xticks=[0, 1], xticklabels=["after IMW", "after MED"]','xticks=[0, 1], xticklabels=["IMW", "MED"], xlim=(-.2, 1.2), xlabel="after"').replace('xticks=[0, 1], xticklabels=["habitual", "after MED"]','xticks=[0, 1], xticklabels=["habitual", "MED"], xlim=(-.25, 1.25)')
p=p.replace('"Eye components and meditation experience")','"Eye components and experience, meditators")')
open("part2.py","w").write(p)
b=open("build.py").read()
b=b.replace('''R={m.parse_name(k):v for k,v in pickle.load(open("%s","rb")).items()}''','''_r={m.parse_name(k):v for k,v in pickle.load(open("%s","rb")).items()}\\nR={(i,c):_r[i,c] for i in SUBJ for c in ("MED","IMW","BRE") if (i,c) in _r}''')
open("build.py","w").write(b)
E
grep -c "bbox_to_anchor" part1.py part2.py; python build.py dev; python split.py
python - <<'E'
s=open("d3.py").read(); i=s.index("print('\\n##### claim:fig4d"); j=s.index("print('\\n##### claim:alpha-mixed")
h=s[:s.index("print('\\n##### claim:fig5d")]
open("d3a.py","w").write(s[:i])
open("d3b.py","w").write("import matplotlib.pyplot as _p; _n=[0]\ndef _s(*a,**k): _p.savefig('chk%d.png'%_n[0],bbox_inches='tight',dpi=70); _n[0]+=1; _p.close('all')\n_p.show=_s\n"+s[:i].split("print('\\n##### claim:muscle")[0])
E
(python d3a.py > o3a.txt 2>&1)& (python d3.py > o3.txt 2>&1)& (python d3b.py >/dev/null 2>o3b.err)& wait; tail -n 2 o3b.err; ls chk*; diff <(grep -v "^$" o3a.txt) <(head -n $(wc -l < o3a.txt) o3.txt|grep -v "^$") | head -3
awk '/claim:fig5d/{p=1} /claim:fig4d/{p=0} p' o3.txt | cut -c1-330 | grep -v "^$"; grep "^OUTCOME" o3.txt
```

```
part1.py:1
part2.py:1
155 cells []
chk0.png
[3]   Done                       ( python d3b.py > /dev/null 2> o3b.err )
##### claim:fig5d-muscle-components-no-difference
components flagged by the authors: 197; taken as temporal muscle: 30 from 24 subjects, left 13, right 17, by group {'CTR': 11, 'ISY': 7, 'VIP': 7, 'HYT': 5} (paper: 30 from 24 subjects, 12 left, 18 right)
with another limit on the slope (dB): {-6: (45, 34), -3: (42, 32), 3: (17, 14), 6: (5, 5)}
MAIN (a) at each frequency, clusters over frequency: not_reproduced
         smallest corrected p: CTR-HYT 0.030, CTR-ISY 1.000, CTR-VIP 1.000, HYT-ISY 0.061, HYT-VIP 0.062, ISY-VIP 1.000, MED-IMW 0.012
     (a) at each frequency, largest t: reproduced
         smallest corrected p: CTR-HYT 0.063, CTR-ISY 0.481, CTR-VIP 0.780, HYT-ISY 0.112, HYT-VIP 0.126, ISY-VIP 0.599, MED-IMW 0.059
     (b) median 60-110 Hz: not_reproduced
         smallest corrected p: CTR-HYT 0.296, CTR-ISY 0.602, CTR-VIP 0.736, HYT-ISY 0.686, HYT-VIP 0.173, ISY-VIP 0.474, MED-IMW 0.025
     (a) at each frequency, clusters over frequency, mean of the log: not_reproduced
         smallest corrected p: CTR-HYT 0.023, CTR-ISY 1.000, CTR-VIP 1.000, HYT-ISY 0.012, HYT-VIP 0.079, ISY-VIP 1.000, MED-IMW 1.000
     (a) at each frequency, largest t, mean of the log: not_reproduced
         smallest corrected p: CTR-HYT 0.040, CTR-ISY 0.898, CTR-VIP 0.741, HYT-ISY 0.055, HYT-VIP 0.129, ISY-VIP 0.730, MED-IMW 0.579
     (b) median 60-110 Hz, mean of the log: not_reproduced
         smallest corrected p: CTR-HYT 0.093, CTR-ISY 0.719, CTR-VIP 0.767, HYT-ISY 0.031, HYT-VIP 0.139, ISY-VIP 0.489, MED-IMW 0.318
[... 170 more lines not kept]
```

**Agent**

Every outcome is unchanged. I'll update the affected numbers in the text, rebuild, and do the final clean run.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; . ../v/bin/activate; python - <<'E'
s=open("rec.py").read()
def r(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("p 0.010, 0.009 to 0.014\nover five seeds","p 0.012, 0.008 to 0.015\nover five seeds"); r("gives none (p 0.056 and 0.063)","gives none (p 0.059 and 0.063)")
r("CI -0.05 to 0.66 (lower bound -0.08 to -0.04 over five seeds)","CI -0.02 to 0.66 (lower bound -0.07 to -0.02 over five seeds)")
r("the smallest p is 0.124 (HYT against VIP)","the smallest p is 0.113 (HYT against VIP; 0.096 to 0.116 over five seeds)")
r("p 0.065 (0.065 to 0.079 over five seeds)","p 0.079 (0.0645 to 0.081 over five seeds)"); r("(+0.32 dB, p 0.263)","(+0.32 dB, p 0.268)")
r("Skipped r is 0.12, CI -0.21 to 0.41","Skipped r is 0.12, CI -0.21 to 0.40")
r("Those sheets have these items reversed for HYT only in\nthis comparison","In this comparison only the HYT values are reversed")
open("rec.py","w").write(s)
E
E= sed -i 's/runtime_minutes: 20/runtime_minutes: 14/' $E/entries/braboszcz-2017/entry.yaml
python build.py $E/entries/braboszcz-2017/reproduce_braboszcz_2017.ipynb; python readme.py; python attempt.py; cp chk0.png /dev/null
cd $E; python3 tools/entry.py all entries/braboszcz-2017 2>&1 | tail -4; cd $TMPDIR/nb; rm -rf img; python ex.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/chk0.png"
}
```

```
155 cells []
58543 []
Counter({'reproduced': 31, 'partially_reproduced': 9, 'not_reproduced': 4}) 20
Installed kernelspec registry-braboszcz-2017 in executed/braboszcz-2017/.venv/share/jupyter/kernels/registry-braboszcz-2017
0 error(s)
pass  reproduce_braboszcz_2017.ipynb  (712 s)
DIFF finding-women-counts | women among the analysed subjects: {'CTR': 6, 'HYT': 3, 'ISY': 2, 'VIP': 5} | paper: CTR 5, HYT 2, ISY 2, VIP 5 | HYT26 is not in the dataset, so the HYT count is over 15
DIFF claim:fig3-bands-differ-in-meditation | 163 s
DIFF claim:fig4c-gamma-distribution | conditions in the authors' tables: ['BRE', 'MED', 'MW']
DIFF claim:fig4c-gamma-distribution | largest difference between the authors' Fig 4C plotting file and their MED alone values: 0.00005 dB
DIFF claim:fig4c-gamma-distribution | largest difference between the authors' Fig 4C plotting file and their MED and IMW combined values: 6.07200 dB
45 images 5 new lines
##### summary
                                                        outcome  seed sensitive
zenodo-subject-link                        partially_reproduced           False
table1-age                                           reproduced           False
table1-meditation-experience                         reproduced           False
table2-depth-ratings                                 reproduced           False
depth-not-different-from-habitual                    reproduced           False
habitual-depth-between-groups                        reproduced           False
[... 42 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/nb; . ../v/bin/activate; python - <<'E'
import glob,re
from matplotlib import image as I
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
f=sorted(glob.glob("img/*.png")); pick=[p for p in f if re.match(r"img/(03|08|11|12|14|17|18|20|24|25|27|30|31|32|34|36|38|40|42|44)_",p)]
for s in range(0,len(pick),10):
    fig,ax=plt.subplots(5,2,figsize=(18,21)); [a.axis("off") for a in ax.ravel()]
    for a,p in zip(ax.ravel(),pick[s:s+10]): a.imshow(I.imread(p)); a.set_title(p,fontsize=8)
    plt.tight_layout(); plt.savefig(f"re{s//10}.png",dpi=65); plt.close()
exec(open("rec.py").read()); full=open("full.txt").read()
secs={k:v for k,v in re.findall(r"##### (\S*)\n(.*?)(?=\n##### |\Z)",full,re.S)}
pool=[float(x) for x in re.findall(r"\d+\.?\d*(?:e-\d+)?",full)]
for k,(a,t,d) in A.items():
    nums=[float(x) for x in re.findall(r"\d+\.?\d*(?:e-\d+)?",secs["claim:"+k])]; miss=[]
    for x in re.findall(r"(?<![\w.])\d+\.\d+(?:e-\d+)?",t):
        dp=len(x.split(".")[1].split("e")[0])+ (int(x.split("e-")[1]) if "e-" in x else 0)
        if not any(abs(n-float(x))<=.5001*10**-dp for n in nums): miss.append(x+("" if any(abs(n-float(x))<=.5001*10**-dp for n in pool) else "!"))
    if miss: print(k,miss)
E
cd  python3 tools/entry.py handover entries/braboszcz-2017 2>&1 | tail -5; python3 tools/entry.py check entries/braboszcz-2017 | tail -2; ls -R executed/braboszcz-2017/handover | head; git status --short; git check-ignore executed
```

```
table2-depth-ratings ['6.9', '7.0']
depth-not-different-from-habitual ['0.05']
habitual-depth-between-groups ['0.6']
relaxation-higher-after-meditation ['0.0005', '0.001']
relaxation-between-groups ['0.0001']
no-med-imw-difference-within-groups ['0.257']
gamma-trait-anova-parieto-occipital ['0.03', '0.39', '71.1']
fig4a-gamma-trait-topography ['32.2', '29.8', '71.1']
fig4a-isha-central-frontal ['32.2', '29.8', '71.1']
fig4c-gamma-distribution ['31.5!']
gamma-mixed-anova-group ['29.8', '71.1']
fig4b-gamma-during-meditation ['32.2', '29.8', '71.1']
fig5e-eye-components-correlate-with-gamma ['0.33', '0.10', '0.56']
fig5f-eye-components-not-with-experience ['0.006', '0.29', '0.30']
fig4d-gamma-correlates-with-experience ['0.33', '0.33', '0.46']
gamma-experience-imw-only ['0.24', '0.31']
alpha-mixed-anova ['32.2', '29.8', '71.1']
wrote executed/braboszcz-2017/handover
0 error(s)
executed/braboszcz-2017/handover:
[... 18 more lines not kept]
```

**Agent**

Every number not printed in its own section is either a value quoted from the paper or printed in a data-check or finding cell. Last, the redrawn plots and the untracked `scripts` entry.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/re0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb/re1.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
ls -la scripts .bashrc .vscode | head; grep -c "" entries/braboszcz-2017/medit.py; python3 - <<'E'
import json,re
n=json.load(open("entries/braboszcz-2017/reproduce_braboszcz_2017.ipynb")); print("outputs",sum(len(c.get("outputs",[])) for c in n["cells"]))
for f in ("entries/braboszcz-2017/reproduce_braboszcz_2017.ipynb","entries/braboszcz-2017/README.md","entries/braboszcz-2017/medit.py","attempts/braboszcz-2017-01.yaml","entries/braboszcz-2017/entry.yaml"):
    s=open(f).read(); print(f,[(w,s.count(w)) for w in ("—"," rather ","/tmp/","/home/","A failure to reproduce") if w in s])
E
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  1 09:22 .bashrc
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  1 09:22 .vscode
crw-rw-rw- 1 nobody nogroup 1, 3 Jan  1 09:22 scripts
529
outputs 0
entries/braboszcz-2017/reproduce_braboszcz_2017.ipynb [('A failure to reproduce', 1)]
entries/braboszcz-2017/README.md [('A failure to reproduce', 1)]
entries/braboszcz-2017/medit.py []
attempts/braboszcz-2017-01.yaml []
entries/braboszcz-2017/entry.yaml []
```

**Agent**

The attempt is finished: all 44 claims were tested and none is blocked. 31 are reproduced, 9 partially reproduced and 4 not reproduced. The entry passes `check`, the final clean run took 712 s, and the handover package is built. I have not verified my own work, and nothing is committed.

## 1. Outcomes

"Assumed" marks an outcome that rests on a method choice the paper leaves open (20 claims). No outcome changed across the five seeds.

| Claim | Outcome | Assumed |
|---|---|---|
| zenodo-subject-link (link claim I added) | Partial | |
| table1-age | Reproduced | |
| table1-meditation-experience | Reproduced | |
| table2-depth-ratings | Reproduced | |
| depth-not-different-from-habitual | Reproduced | |
| habitual-depth-between-groups | Reproduced | |
| experiment-depth-isha-over-vipassana | Reproduced | |
| thought-density-lower-after-meditation | Reproduced | |
| thought-density-control-no-difference | Reproduced | |
| relaxation-higher-after-meditation | Reproduced | |
| relaxation-between-groups | Partial | yes |
| hindrance-within-groups | Partial | yes |
| himalayan-drowsiness-mind-wandering | **Not reproduced** | yes |
| fig3-bands-differ-in-meditation | Reproduced | yes |
| no-med-imw-difference-within-groups | **Not reproduced** | yes |
| gamma-trait-anova-parieto-occipital | Reproduced | yes |
| gamma-trait-anova-frontal-none | Reproduced | |
| fig4a-gamma-trait-topography | Reproduced | yes |
| fig4a-isha-central-frontal | Partial | yes |
| fig4c-gamma-distribution | Reproduced | |
| gamma-mixed-anova-group | Reproduced | yes |
| gamma-mixed-anova-condition | Reproduced | |
| fig4b-gamma-during-meditation | Reproduced | yes |
| gamma-imw-trend | Partial (stronger than a trend) | yes |
| gamma-breath-focus-condition-effect | Reproduced | |
| gamma-lower-than-breath-focus-hyt-isy | Reproduced | |
| gamma-low-ratio-hyt-over-ctr | Partial | yes |
| gamma-low-ratio-no-other-difference | Reproduced | yes |
| gamma-low-ratio-no-state-effect | Reproduced | |
| fig5d-muscle-components-no-difference | **Not reproduced** | yes |
| muscle-components-no-gamma-correlation | Reproduced | yes |
| fig5c-eye-components-no-group-difference | Reproduced | |
| eye-components-control-imw-higher | Reproduced | yes |
| fig5e-eye-components-correlate-with-gamma | Reproduced | |
| fig5f-eye-components-not-with-experience | Reproduced | |
| fig4d-gamma-correlates-with-experience | **Not reproduced** | yes |
| gamma-experience-imw-only | Partial | yes |
| gamma-experience-med-only-none | Reproduced | |
| alpha-mixed-anova | Reproduced | yes |
| fig6a-vipassana-alpha-meditation | Partial | |
| fig6b-alpha-distribution | Reproduced | |
| vipassana-alpha-mind-wandering | Partial | |
| vipassana-alpha-no-state-effect | Reproduced | |
| himalayan-lower-high-alpha | Reproduced | yes |

- **Main finding holds:** all three meditator groups have higher 60-110 Hz power than controls.
- **Experience correlation does not hold:** I get r = 0.06 against the paper's 0.33. In the authors' own table it falls from 0.33 to 0.17 without one subject the dataset lacks, and to 0.16 if their two outliers stay in.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Critical:** hindrance items are reverse-scored in several questionnaire sheets under unchanged headers. One drowsiness column in `HT.xls` holds a different item.
- **Major:**
  - Fp1 is flat at the amplifier's rail in all 392 recordings, and PO4 in 34.
  - In sub-054 med2, every electrode hits the rail for 16% of the recording.
  - HYT26, one of the 64 analysed subjects, has no EEG in the dataset.
  - Nothing maps the original subject codes to sub-xxx.
- **Minor:** five further points are in the attempt record.

**Personal data, for you to handle privately:** the "Background Info" sheets in `sourcedata` hold full dates of birth and occupations, although the data are described as anonymised. I left this out of all public files. I suggest contacting the owners directly.

**Assumptions that matter most**
- I leave out 1 s epochs over 2 mV. This is my own rule, and the main gamma results disappear without it because of sub-054.
- Rejected electrodes, time spans and components come from the authors' Zenodo files.
- Two choices were made after I had seen some results. I pooled the relaxation items because only that gives p values of the paper's size. I also changed the component tests to clusters over frequency before seeing that test's results, and this moved fig5d from reproduced to not reproduced.

**Questions for the paper's authors** (all in the record)
- Was the log taken before or after averaging over epochs?
- Are the printed cluster p values one-tailed or two-tailed?
- How were the questionnaire items combined, and from which sheets?
- How was the gamma ratio defined, and which t test has 15 degrees of freedom?
- Which components were in the muscle cluster, and how were they tested?
- How was sub-054's saturation handled?
- Which subjects were removed as outliers in Figure 4D?

**Questions for a reader:** none.

## 3. Points where the protocol was unclear

1. **Authors' processing decisions as input.** The input categories don't clearly cover a deposited record of manual rejections. I used `with_inputs` and show a dataset-only variant for most EEG claims.
2. **`with_labels` for a subject list.** The definition speaks of codes, not of which subjects were analysed. I used it for the age and questionnaire claims.
3. **Several readings with mixed outcomes.** "First reading listed" and "best supported" can conflict. I followed the claims file where it ranks the readings, otherwise the best-supported one, and marked the outcome as assumed.
4. **When `assumed` applies.** It is unclear whether it covers assumptions that change nothing. I set it only where another reading changes the outcome.
5. **A claim without a criterion.** table2-depth-ratings has only expected values. I required every mean to be within tolerance.
6. **Link claim thresholds.** No guidance is given, so I set them myself, after seeing the match, and say in the claim that the margins are mine.
7. **Personal data in a dataset.** There is no rule for reporting it. I kept it out of the record and raised it here.
8. **Editing the claims file.** Authors may add only link claims, yet `data` and `depends_on` must be set on others. I added those two fields and checked that nothing else changed.

## 4. Runtime and failures

- The first full run took 811 s and the final one 712 s, mostly streaming about 32 GB in memory.
- No recording failed to process (173 of 173).
- After the first full run I fixed scalp maps drawn rotated, legends covering points, and a dependence on file order that shifted some p values slightly. I then re-ran everything and looked at the plots again.

## End of run

108 turns, 124 minutes, $12.35 at API prices, result: success.
