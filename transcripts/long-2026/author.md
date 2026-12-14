# long-2026 · author · run 48480515973

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs entries claims attempts paper | head -50; wc -l docs/protocol.md README.md docs/design.md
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

```
Thu Dec 10 05:46:53 UTC 2026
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
paper
papers
pnpm-lock.yaml
protocol.lock
[... 64 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "README.md"
}
```

```
1	# Encore Science: the registry
2	
3	Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).
4	
5	Agents, and people, try to reproduce the key findings of papers from the open
6	data in public archives, starting with the [DANDI Archive](https://dandiarchive.org), and register the result
7	here: the notebooks when it works, and the reason when it does not.
8	
9	- **For the archive:** evidence of whether each dandiset is complete and
10	  accurate enough to support the findings of its paper.
11	- **For analysts:** working notebooks to build new analyses on.
12	
13	Status: pilot. All eight pilot targets have been attempted and checked by an
14	independent agent.
15	
16	**Site:** <https://encorescience.org/>, with the registry's dashboard at <https://encorescience.org/registry/> and what Encore offers a journal at <https://encorescience.org/journals/>.
17	
18	## Reading the outcomes
19	
20	An outcome says what one attempt could recover from the data in a dandiset,
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/design.md | head -150; ls paper entries/fouke-2025; cat claims/long-2026.yaml; cat papers/datasets/long-2026.yaml; ls questions | grep long; ls papers/author-notes | grep long
```

```
<persisted-output>
Output too large (82KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58a9db6e-2dff-4247-b24c-e00e2a77652e/tool-results/bxyt9em9d.txt

Preview (first 2KB):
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
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper entries/fouke-2025; wc -c paper/*; cat papers/datasets/long-2026.yaml; ls questions | grep long; ls papers/author-notes 2>/dev/null | grep long
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/long-2026.yaml"
}
```

```
1	# Claims for Long, Hughes, Kumar et al. (2026), Nature Communications, "Loss of oxytocin receptor
2	# function disrupts neural signatures of pair bonding and fidelity in the nucleus accumbens",
3	# doi:10.1038/s41467-026-76876-8, tested on DANDI:001700.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
5	# protocol as stated in docs/protocol.md (version pilot-20, Reader).
6	#
7	# Text read. The version of record as open access JATS from Europe PMC (PMC13661945), flattened
8	# to paper/10.1038-s41467-026-76876-8.txt: main text, Table 1, figure legends of Figures 1 to 5,
9	# Methods, Data and Code availability. No PDF was supplied. Not under paper/ and not read: the
10	# Supplementary Information (Supplementary Figures 1 to 12), Supplementary Data 1 / Supplementary
11	# File 1 (the detailed statistics, the behavioral outliers and the transformation applied to each
12	# behavioral data set), the behavior workbook Long_NatComms_BehaviorData.xlsx and the Source
13	# Data. The main findings (Figures 1 to 4) rest on the main text and its legends, which give
14	# their tests. Claims whose only support is a Supplementary Figure are quoted from the Results
15	# sentence that states them and carry no statistics, since those are in the missing supplement;
16	# their criteria use the Methods and code only.
17	#
18	# Code read. github.com/manolilab/Long_et_al_NatComms2026 (named in Code availability), commit
19	# b011f342c34af63369fa1fa9395b61f26fcecf2b (2026-07-28). It holds MATLAB scripts for the neural
20	# panels of Figures 1 to 4 (code/figure_1.m to figure_4.m) and of several Extended Data figures,
[... 744 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/long-2026.yaml",
 "offset": 764,
 "limit": 400
}
```

```
764	  statement: WT and Oxtr 1-/- males do not differ in how chemosensory investigation changes from
765	    the introduction to the reunion or stranger rejection; all males increase side-by-side contact
766	    with the partner at reunion, and NAc activity during non-AG sniffs of the partner is greater
767	    at reunion than at the introduction regardless of genotype.
768	  source: Results, Loss of Oxtr regulates behavioral and neural trajectories of pair bonding,
769	    paragraph 1; Supplementary Fig. 11a to 11n
770	  quote: found no differences between WT and Oxtr 1−/− males (Supplementary Fig. 11a–d ). All males
771	    displayed increased side-by-side contact with the familiar partner upon reunion compared to the
772	    naïve partner during the introduction ... Regardless of Oxtr function, activity in the NAc was
773	    greater during non-anogenital sniffs of female partners upon reunion compared to the
774	    introduction
775	  criterion: Behavior as in supp5-female-reunion-ag-investigation and
776	    supp5d-female-side-by-side-reunion for males; neural activity as in
777	    supp5e-g-female-non-ag-activity-reunion for males. Reproduced when no genotype by assay
778	    interaction in AG or non-AG sniffing has p < 0.05, side-by-side contact is higher at reunion
779	    in each genotype, and non-AG sniff peak or AUC is higher at reunion in each genotype (Sidak
780	    p < 0.05); partially reproduced when two of the three hold.
781	- id: fig4b-mutant-males-more-social-at-intro
782	  statement: At the introduction, Oxtr 1-/- males engage in more social interaction with the new
783	    female than WT males, with no difference between future partner- and stranger-preferring
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/dandi.md; cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; head -c 3000 entries/fouke-2025/README.md; cat attempts/fouke-2025-01.yaml | head -150
```

```
# DANDI

- **Datasets.** A dandiset, identified by six digits (`000003`). Targets are the
  public dandisets whose metadata names a paper (`targets/dandisets.json`, built
  by `tools/build_targets.py` and refreshed daily by the Track DANDI workflow).
- **Versions.** A published version (`0.220126.1855`) is fixed and has a DOI,
  `10.48324/dandi.<id>/<version>`. The draft can change. Pin the version the
  paper cites, or the latest published one. For a draft, record its
  modification time under `dataset: modified` in the attempt.
- **Reading.** List the assets and read metadata with the DANDI REST API
  (`https://api.dandiarchive.org/api/dandisets/<id>/versions/<version>/` and its
  `assets/` endpoint). Read NWB files by streaming them: open each asset's S3
  URL with `remfile` and `h5py`, and read it with `pynwb`. Do not download files
  to disk.
- **In an entry.** The entry names the dataset as `dandi:<id>/<version>` under
  `related`. The helper module keeps the version in one constant.
schema_version: 1
name: fouke-2025
type: reproduction
title: Optomotor swimming of zebrafish and Danionella cerebrum (Fouke et al. 2025)
[... 209 more lines not kept]
```

**Agent**

Starting the dataset survey on DANDI:001700.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s https://api.dandiarchive.org/api/dandisets/001700/ | python -m json.tool | head -40; curl -s "https://api.dandiarchive.org/api/dandisets/001700/versions/" | python -m json.tool | grep -E '"version"|"status"|"created"|"asset_count"|"size"'
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'EOF'
import requests, collections, json
V="0.260729.2330"
url=f"https://api.dandiarchive.org/api/dandisets/001700/versions/{V}/assets/?page_size=1000"
assets=[]
while url:
    r=requests.get(url).json(); assets+=r["results"]; url=r["next"]
json.dump(assets,open("assets.json","w"))
print(len(assets))
ext=collections.Counter(a["path"].rsplit(".",1)[-1] for a in assets); print(ext)
nwb=[a for a in assets if a["path"].endswith(".nwb")]
for a in nwb[:15]: print(a["path"], a["size"]//1e6)
subs=collections.Counter(a["path"].split("/")[0] for a in nwb); print(len(subs))
import re
ses=collections.Counter(re.sub(r".*_ses-","",a["path"]).split("_")[0].split(".")[0] for a in nwb); print(ses.most_common(40))
print(sum(a["size"] for a in nwb)/1e9)
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'requests'
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q env && . env/bin/activate && uv pip install -q requests remfile h5py pynwb pandas numpy scipy statsmodels openpyxl matplotlib 2>&1 | tail -2; python -c "import pynwb; print(pynwb.__version__)"
```

```
4.2.0
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'EOF'
import requests, collections, json, re
V="0.260729.2330"
url=f"https://api.dandiarchive.org/api/dandisets/001700/versions/{V}/assets/?page_size=1000"
assets=[]
while url:
    r=requests.get(url).json(); assets+=r["results"]; url=r["next"]
json.dump(assets,open("assets.json","w"))
print(len(assets))
ext=collections.Counter(a["path"].rsplit(".",1)[-1] for a in assets); print(ext)
nwb=[a for a in assets if a["path"].endswith(".nwb")]
for a in nwb[:15]: print(a["path"], a["size"]//1e6)
subs=collections.Counter(a["path"].split("/")[0] for a in nwb); print(len(subs))
ses=collections.Counter(re.sub(r".*_ses-","",a["path"]).split("_")[0].split(".")[0] for a in nwb); print(ses.most_common(40))
print(sum(a["size"] for a in nwb)/1e9)
print([a["path"] for a in assets if not a["path"].endswith(".nwb")][:10])
EOF
```

```
494
Counter({'nwb': 250, 'avi': 244})
sub-B1627/sub-B1627_ses-20210601T104925_image.nwb 155.0
sub-B1625/sub-B1625_ses-20210601T090212_image.nwb 156.0
sub-B1664/sub-B1664_ses-20210531T101423_image.nwb 159.0
sub-B1661/sub-B1661_ses-20210531T092540_image.nwb 158.0
sub-V2211/sub-V2211_ses-20190218T133223_image.nwb 175.0
sub-V1259/sub-V1259_ses-20181205T134535_image.nwb 253.0
sub-V2210/sub-V2210_ses-20190218T142550_image.nwb 209.0
sub-V3580/sub-V3580_ses-20190724T095033_image.nwb 215.0
sub-V3583/sub-V3583_ses-20190725T095052_image.nwb 177.0
sub-V3812/sub-V3812_ses-20190815T102154_image.nwb 194.0
sub-V3878/sub-V3878_ses-20190903T095240_image.nwb 194.0
sub-V3950/sub-V3950_ses-20190904T140235_image.nwb 240.0
sub-V3974/sub-V3974_ses-20190923T123114_image.nwb 194.0
sub-V3977/sub-V3977_ses-20190919T113224_image.nwb 186.0
sub-V3975/sub-V3975_ses-20190919T103223_image.nwb 177.0
45
[('20191001T140326', 2), ('20191105T160457', 2), ('20200113T115148', 2), ('20190911T132939', 2), ('20190927T121022', 2), ('20201005T152629', 2), ('20210601T104925', 1), ('20210601T090212', 1), ('20210531T101423', 1), ('20210531T092540', 1), ('20190218T133223', 1), ('20181205T134535', 1), ('20190218T142550', 1), ('20190724T095033', 1), ('20190725T095052', 1), ('20190815T102154', 1), ('20190903T095240', 1), ('20190904T140235', 1), ('20190923T123114', 1), ('20190919T113224', 1), ('20190919T103223', 1), ('20190918T100326', 1), ('20191001T074904', 1), ('20190919T093512', 1), ('20191106T095058', 1), ('20191111T095223', 1), ('20191113T090737', 1), ('20200108T092930', 1), ('20200108T102118', 1), ('20200219T100520', 1), ('20200219T123540', 1), ('20200212T132256', 1), ('20200212T122853', 1), ('20200325T102446', 1), ('20200326T101027', 1), ('20200617T103012', 1), ('20200616T104125', 1), ('20200618T091318', 1), ('20200616T114421', 1), ('20200817T101807', 1)]
86.582837966
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'EOF'
import json, collections
a=json.load(open("assets.json"))
nwb=[x for x in a if x["path"].endswith(".nwb")]
suf=collections.Counter(x["path"].rsplit("_",1)[-1] for x in nwb); print(suf)
by=collections.defaultdict(list)
for x in nwb: by[x["path"].split("/")[0]].append((x["path"].split("/")[1], round(x["size"]/1e6)))
for s in sorted(by): print(s, len(by[s]), [p[0].split("_ses-")[1] + f":{p[1]}" for p in sorted(by[s])])
EOF
```

```
Counter({'image.nwb': 250})
sub-B1625 6 ['20210601T090212_image.nwb:157', '20210601T152359_image.nwb:837', '20210603T134850_image.nwb:150', '20210605T121853_image.nwb:363', '20210608T131120_image.nwb:387', '20210610T165444_image.nwb:161']
sub-B1627 6 ['20210601T104925_image.nwb:156', '20210603T153315_image.nwb:166', '20210606T163057_image.nwb:813', '20210608T170620_image.nwb:421', '20210610T140524_image.nwb:392', '20210613T152207_image.nwb:159']
sub-B1661 6 ['20210531T092540_image.nwb:158', '20210531T155412_image.nwb:825', '20210602T131603_image.nwb:153', '20210604T132731_image.nwb:426', '20210607T122703_image.nwb:437', '20210610T160656_image.nwb:166']
sub-B1664 6 ['20210531T101423_image.nwb:160', '20210602T141438_image.nwb:152', '20210605T140531_image.nwb:807', '20210607T141712_image.nwb:420', '20210609T130710_image.nwb:379', '20210611T172316_image.nwb:196']
sub-B1669 6 ['20210601T095529_image.nwb:160', '20210603T144054_image.nwb:157', '20210606T131513_image.nwb:803', '20210608T145510_image.nwb:495', '20210610T122920_image.nwb:376', '20210613T142910_image.nwb:172']
sub-V1259 2 ['20181205T134535_image.nwb:253', '20181207T194651_image.nwb:180']
sub-V1618 2 ['20190110T151636_image.nwb:147', '20190116T141731_image.nwb:377']
sub-V2210 4 ['20190218T142550_image.nwb:209', '20190220T134201_image.nwb:180', '20190223T163756_image.nwb:815', '20190227T154748_image.nwb:407']
sub-V2211 4 ['20190218T133223_image.nwb:175', '20190220T125004_image.nwb:178', '20190223T131227_image.nwb:801', '20190227T141245_image.nwb:383']
sub-V3580 2 ['20190724T095033_image.nwb:216', '20190724T163611_image.nwb:864']
sub-V3582 5 ['20190726T175100_image.nwb:880', '20190728T130601_image.nwb:226', '20190730T131331_image.nwb:437', '20190801T120531_image.nwb:362', '20190805T131923_image.nwb:151']
sub-V3583 5 ['20190725T095052_image.nwb:178', '20190727T132526_image.nwb:229', '20190729T130844_image.nwb:433', '20190731T131621_image.nwb:136', '20190802T135132_image.nwb:141']
sub-V3812 6 ['20190815T102154_imag
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > open.py <<'EOF'
import json, remfile, h5py, pynwb, requests, sys
a={x["path"]:x for x in json.load(open("assets.json"))}
def url(path):
    aid=a[path]["asset_id"]
    r=requests.head(f"https://api.dandiarchive.org/api/assets/{aid}/download/", allow_redirects=False)
    return r.headers["Location"]
def open_nwb(path):
    f=remfile.File(url(path)); h=h5py.File(f,"r")
    io=pynwb.NWBHDF5IO(file=h, load_namespaces=True); return io.read(), io
EOF
python - <<'EOF'
from open import *
nwb,io=open_nwb("sub-V3975/sub-V3975_ses-20190919T103223_image.nwb")
print(nwb)
print(nwb.subject)
print(nwb.session_description, nwb.experiment_description, nwb.session_start_time)
for k,v in nwb.acquisition.items(): print("ACQ",k,v)
for k,m in nwb.processing.items():
    print("PROC",k)
    for n,d in m.data_interfaces.items(): print("  ",n,d)
for k,v in (nwb.intervals or {}).items(): print("INT",k, v.to_dataframe().head(20), v.colnames)
print(nwb.lab_meta_data, nwb.devices, nwb.trials)
EOF
```

```
root pynwb.file.NWBFile at 0x138469936372368
Fields:
  acquisition: {
    GCaMP_response_series <class 'abc.FiberPhotometryResponseSeries'>,
    behavior_video <class 'pynwb.image.ImageSeries'>,
    commanded_voltage_series_GCaMP_excitation <class 'abc.CommandedVoltageSeries'>,
    commanded_voltage_series_tdTomato_excitation <class 'abc.CommandedVoltageSeries'>,
    tdTomato_response_series <class 'abc.FiberPhotometryResponseSeries'>
  }
  device_models: {
    5 port Fluorescence Mini Cube (F1) <class 'abc.BandOpticalFilterModel'>,
    5 port Fluorescence Mini Cube (F2) <class 'abc.BandOpticalFilterModel'>,
    calcium_signal_excitation_source_model <class 'abc.ExcitationSourceModel'>,
    control_signal_excitation_source_model <class 'abc.ExcitationSourceModel'>,
    dichroic_mirror_model_green <class 'abc.DichroicMirrorModel'>,
    dichroic_mirror_model_red <class 'abc.DichroicMirrorModel'>,
    optical_fiber_model <class 'abc.OpticalFiberModel'>,
    photodetector_model <class 'abc.PhotodetectorModel'>
  }
  devices: {
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'EOF'
import time
from open import *
t=time.time()
nwb,io=open_nwb("sub-V3975/sub-V3975_ses-20190924T124843_image.nwb")
m=nwb.lab_meta_data["vole_metadata"]
print({k:getattr(m,k) for k in m.fields})
df=nwb.intervals["raw_manual_behavior_annotations"].to_dataframe()
print(df.columns.tolist(), len(df)); print(df.Behavior.value_counts())
print(df.head(30))
for c in df.columns:
    if c not in ("start_time","stop_time"): print(c, df[c].unique()[:30])
d=nwb.processing["ophys"]["dFF"]
x=d.data[:]; ts=d.timestamps[:]
print(len(x), ts[:3], ts[-1], 1/np.diff(ts).mean() if False else (len(ts)-1)/(ts[-1]-ts[0]))
print(nwb.processing["ophys"]["dFF"].description)
print(time.time()-t)
for n in nwb.intervals: print(n, nwb.intervals[n].colnames, [nwb.intervals[n][c].description for c in nwb.intervals[n].colnames])
EOF
```

```
{'assay_type': 'PPT', 'assay_type__description': 'Implanted animal is allowed to freely move through a 3-chamber apparatus with cohabitating partner tethered in one chamber and a novel opposite-sex stranger tethered in opposite chamber.', 'assay_type__partner_ID': 'V4160', 'assay_type__partner_GT': 'WT', 'assay_type__partner_DOB': '20190726.0', 'assay_type__partner_fam': 'G18', 'assay_type__days_post_pairing': np.int64(5), 'assay_type__stranger_ID': 'V4223', 'assay_type__stranger_GT': 'WT', 'assay_type__stranger_sex': 'F', 'assay_type__stranger_DOB': '20190730', 'assay_type__stranger_fam': 'B4', 'assay_type__PPT_lane': np.int64(1), 'assay_type__partner_chamber': 'right', 'exclude_flag': np.False_, 'duration': np.float64(10800.0)}
['start_time', 'stop_time', 'Behavior'] 628
Behavior
Left              165
Right             104
Center            102
Interact left      79
Interact right     50
Huddle left        49
Huddle right       41
Sniff right        17
Sniff left         12
Intervention        5
Attack left         3
Start assay         1
Name: count, dtype: int64
    start_time  stop_time        Behavior
id                                       
0      991.675    991.675     Start assay
1      991.676    992.775          Center
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; cat > survey.py <<'EOF'
import json, pickle, time, numpy as np
from concurrent.futures import ThreadPoolExecutor
from open import *
paths=sorted(p for p in a if p.endswith(".nwb"))
def one(p):
    for attempt in range(3):
        try:
            nwb,io=open_nwb(p)
            m=nwb.lab_meta_data["vole_metadata"]
            meta={k:getattr(m,k) for k in m.fields}
            meta.update(subject=nwb.subject.subject_id, sex=nwb.subject.sex, genotype=nwb.subject.genotype,
                        age=nwb.subject.age, identifier=nwb.identifier, start=str(nwb.session_start_time), path=p)
            ann=nwb.intervals["raw_manual_behavior_annotations"].to_dataframe()
            d=nwb.processing["ophys"]["dFF"]
            x=d.data[:].astype("float32"); ts=d.timestamps[:]
            g=nwb.acquisition["GCaMP_response_series"]
            meta.update(raw_n=g.data.shape[0], raw_rate=g.rate, vid_n=nwb.acquisition["behavior_video"].timestamps.shape[0])
            return p, dict(meta=meta, ann=ann, dff=x, t0=ts[0], dt=np.diff(ts).mean(), tlast=ts[-1], tsd=np.diff(ts).std())
        except Exception as e:
            err=repr(e)
    return p, dict(error=err)
t=time.time()
with ThreadPoolExecutor(8) as ex: res=dict(ex.map(one, paths))
pickle.dump(res, open("cache.pkl","wb"))
print(time.time()-t, sum('error' in r for r in res.values()))
EOF
time python survey.py
```

```
998.7888188362122 0

real	16m40.094s
user	4m55.074s
sys	0m13.764s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR; . env/bin/activate; python - <<'EOF'
import pickle, pandas as pd, numpy as np, collections
res=pickle.load(open("cache.pkl","rb"))
rows=[r["meta"]|dict(n=len(r["dff"]),dt=r["dt"],tsd=r["tsd"],t0=r["t0"],nann=len(r["ann"])) for r in res.values()]
df=pd.DataFrame(rows)
print(df.columns.tolist())
print(df.groupby(["assay_type"]).size())
print(pd.crosstab(df.assay_type,[df.sex,df.genotype]))
print(df.exclude_flag.value_counts())
print(df[df.exclude_flag==True][["path","assay_type"]])
s=df.drop_duplicates("subject"); print(pd.crosstab(s.sex,s.genotype))
print(df.assay_type__days_post_pairing.value_counts() if "assay_type__days_post_pairing" in df else "")
print(df.dt.describe(), df.tsd.max())
print(df.duration.value_counts())
# labels per assay
for at,g in df.groupby("assay_type"):
    c=collections.Counter()
    for p in g.path: c.update(res[p]["ann"].Behavior.tolist())
    print(at, dict(c))
df.to_pickle("meta.pkl")
EOF
```

```
Thu Dec 10 06:04:55 UTC 2026
['assay_type', 'assay_type__description', 'assay_type__partner_ID', 'assay_type__partner_GT', 'assay_type__partner_DOB', 'assay_type__partner_fam', 'assay_type__days_post_pairing', 'exclude_flag', 'duration', 'subject', 'sex', 'genotype', 'age', 'identifier', 'start', 'path', 'raw_n', 'raw_rate', 'vid_n', 'n', 'dt', 'tsd', 't0', 'nann', 'assay_type__stranger_ID', 'assay_type__stranger_GT', 'assay_type__stranger_sex', 'assay_type__stranger_DOB', 'assay_type__stranger_fam', 'assay_type__PPT_lane', 'assay_type__partner_chamber', 'assay_type__isolation_length']
assay_type
PPT                         44
aggression                  40
control_sociability_test    43
introduction                41
separation_reun             41
timed_mating                41
dtype: int64
sex                        F       M    
genotype                  MU  WT  MU  WT
assay_type                              
PPT                       13  10  11  10
aggression                11   9  10  10
control_sociability_test  12  10  12   9
introduction              11   8  11  11
separation_reun           11   9  12   9
timed_mating              10   8  11  12
exclude_flag
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -E "^(Methods|Results|Discussion|Animals|Behavior|Photometry|Statistics|Markov|Survival|Data availability|Code availability|Table 1|Fig)" 10.1038-s41467-026-76876-8.txt | head -80; wc -l 10.1038-s41467-026-76876-8.txt
```

```
37:Behavior
189:Photometry experiments were conducted with an RZ5P Base Processor and Synapse software (Tucker-Davis Technologies, Alachua, FL). The RZ5P modulated a two-channel LED driver (Doric Lenses), controlling two connectorized LEDs (465 nm and 560 nm, Doric Lenses). The LEDs were coupled to a two-color filter cube system (5-port Fluorescence Mini Cube, Doric Lenses), allowing transmission of 465–480 nm light and 555-570 nm light for excitation of GCaMP and tdTomato, respectively, and capture of 500–540 nm and 580–680 nm light for monitoring brain fluorescence. Light was transmitted to a 1 × 1 fiber-optic rotary joint (Doric Lenses), which coupled to a patch cable (400 μm-diameter silica core, 0.48 NA, with 1.1 mm hytrel protective jacket, Doric Lenses) connected to the animal’s fiber optic cannula with a bronze or zirconia mating sleeve. Emission was filtered by the mini cube and captured by two 2151 Femtowatt Photoreceivers (Newport Corporation, Irvine, CA). The RZ5P recorded raw broadband photoreceiver traces. A USB camera was mounted above the cage and recorded behavior at 20 frames per second. Both photometry and camera recordings were controlled by the Tucker-Davis Technologies Synapse software, with camera frames and photometry samplings time-stamped for later synchronization.
193:Photometry procedures and habituation: All procedures were carried out during the light cycle. Introductions occurred between 08H00 and 12H00, and all other assays occurred between 12H00 and 20H00. To habituate animals to fiber tethering prior to testing, implanted voles were connected to a patch cable, placed in a clean cage, and given 30 min to habituate to fiber tethering at least 24 h before social behavior tests began. On the day of an assay, voles were transferred from the housing room to the procedure room at least half an hour prior to testing. Voles were briefly restrained by the experimenter, and a patch cable was connected to the fiber optic implant. The cable was 
[... 4 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-76876-8.txt",
 "offset": 160,
 "limit": 130
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; . $TMPDIR/env/bin/activate; python -c "
import openpyxl
wb=openpyxl.load_workbook('10.1038-s41467-026-76876-8.supp-41467_2026_76876_MOESM4_ESM.xlsx',read_only=True)
for ws in wb.worksheets:
    print('==',ws.title, ws.max_row, ws.max_column)
    for i,r in enumerate(ws.iter_rows(values_only=True)):
        if i>6: break
        print(r[:14])
"; which pdftotext; pdftotext MOESM3 2>/dev/null; pdftotext 10.1038-s41467-026-76876-8.supp-41467_2026_76876_MOESM3_ESM.pdf - | head -60
```

```
== Figure 1 625 25
('Figure', 'Panel', 'Dependent Variable', 'Transformation applied', 'Test', 'Independent variable(s)', 'Random effect(s)', 'Test Statistic (degrees of freedom)', 'p value', 'Notes', 'Multiple Comparisons', None, None, None)
(None, None, None, None, None, None, None, None, None, None, 'Comparison group 1', None, 'Comparison group 2', None)
(1, 'f', '% of time engaged in social bouts', 'None', '2 way ANOVA', 'Sex x Genotype', 'n/a', 'F (1, 33) = 40.42', 'P<0.0001', None, 'Female', 'WT', 'Female', 'OxtR-/-')
(None, None, None, None, None, 'Sex', None, 'F (1, 33) = 0.9379', 'P=0.3399', None, 'Female', 'WT', 'Male', 'WT')
(None, None, None, None, None, 'Genotype', None, 'F (1, 33) = 0.04213', 'P=0.8386', None, 'Female', 'OxtR-/-', 'Male', 'OxtR-/-')
(None, None, None, None, None, None, None, None, None, None, 'Male', 'WT', 'Male', 'OxtR-/-')
(None, 'g', '% of time engaged in non-AG sniff', 'Log(y)', '2 way ANOVA', 'Sex x Genotype', 'n/a', 'F\xa0(1,\xa033)\xa0=\xa013.62', 'P=0.0008', "Transformation applied due to failure of the assumption of normality of residuals by the D'Agostino-Pearson omnibus (K2) test. Passed after transformation.", 'Female', 'WT', 'Female', 'OxtR-/-')
== Text Results Section 16 21
('Figure', 'Panel', 'Analysis', 'Transformation applied', 'Test', 'Independent variable(s)', 'Random effect(s)', 'Test Statistic', 'p-value', 'Notes', 'Multiple Comparisons', None, None, None)
(None, None, None, None, None, None, None, None, None, None, 'Stratified analysis', 'Independent variables', 'z statistic', None)
('Text: Results section', 'Section 1, last paragraph', 'Mixed effects survival regression of normalized peak NAc activity during a social bout initiated by sniff and latency to the next bout of social interaction', 'Box Cox normalization of peak values', 'Mixed effects Cox regression', 'Sex', 'Vole', 'z = -1.82', 0.0692, 'The significant sex by genotype by peak interaction was followed up with stratified analyses.', 'Females', 'Genotyp
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; . $TMPDIR/env/bin/activate; python -c "
import openpyxl
wb=openpyxl.load_workbook('10.1038-s41467-026-76876-8.supp-41467_2026_76876_MOESM4_ESM.xlsx',read_only=True)
for ws in wb.worksheets:
    print('==',ws.title)
    for r in ws.iter_rows(values_only=True):
        r=[str(x).replace('\xa0',' ') for x in r if x is not None]
        if r: print(' | '.join(r))
" > $TMPDIR/supp1.txt; wc -l $TMPDIR/supp1.txt; grep -n -i "outlier" $TMPDIR/supp1.txt | head -30; sed -n '/Voles utilized/,$p' $TMPDIR/supp1.txt
```

```
644 /tmp/claude-1001/supp1.txt
614:B1669 | M | MU | Excluded. Behavioral outlier. 3.45 scaled median absolute deviations below the median for total % of assay time spent in social bouts.  | Included | Included | Included | Included
615:V3974 | M | MU | Excluded. Behavioral outlier. 3.27 scaled median absolute deviations below the median for total % of assay time spent in social bouts. | Included | Excluded. Experimental equipment failure. Rotary joint placed too high for the first 25 minutes which restricted motion of the animal. 2 severe tangles with the tethered partner. | Included | Included
628:V4011 | F | WT | Included | Included | Excluded. Behavioral outlier. 4.44 scaled median absolute deviations below the median for (partner % of assay time spent in social bouts) - (stranger % of assay time spent in social bouts). During the assay, the animal was picked up and checked to confirm sex. | Included | Included
635:B1661 | F | MU | Included | Included | Excluded. Behavioral outlier. 4.65 scaled median absolute deviations below the median for (partner % of assay time spent in social bouts) - (stranger % of assay time spent in social bouts). Got silicone elastomer on her eye during fiber placement. | Included | Included
638:V4064 | F | MU | Excluded. Behavioral outlier. 3.5 scaled median absolute deviations above the median for total % of assay time spent in social bouts. Significant freezing noted after fiber placement. | Excluded. Poor signal quality. | Included | Included | Included
643:V8546 | F | MU | Excluded. Behavioral outlier. 4.39 scaled median absolute deviations above the median for total % of assay time spent in social bouts. | Included | Included | Included | Included
== Voles utilized
Table 2: Voles utilized in this study
Animal | Sex | Genotype | Intro | Timed Mating | PPT | Separation/Reunification | Stranger Exposure
V1259 | M | WT | Included | Included | Excluded. Experimental failure. Inccorect behavior timeline. | Excluded. Experimental failure
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'EOF'
import pickle, pandas as pd, numpy as np
res=pickle.load(open("cache.pkl","rb")); df=pd.read_pickle("meta.pkl")
dups=df[df.path.str.contains("obj-")]
for p in dups.path: 
    r=res[p]; print(p, r["meta"]["assay_type"], len(r["dff"]), len(r["ann"]), r["meta"]["raw_n"])
pairs=dups.groupby(dups.path.str.split("_obj").str[0]).path.apply(list)
for k,(a,b) in pairs.items():
    x,y=res[a],res[b]
    same=len(x["dff"])==len(y["dff"]) and np.array_equal(x["dff"],y["dff"])
    print(k, same, x["ann"].equals(y["ann"]))
# per subject assay table
t=df.pivot_table(index="subject",columns="assay_type",values="path",aggfunc="count").fillna(0).astype(int)
print(t.to_string())
# start assay times and dff extents
for p in df.path[:5]:
    r=res[p]; a=r["ann"]; print(p, a[a.Behavior.str.contains("ssay")].start_time.values, r["t0"], r["tlast"], r["meta"]["duration"], a.stop_time.max(), r["meta"]["raw_n"]/r["meta"]["raw_rate"])
EOF
```

```
sub-V3878/sub-V3878_ses-20190911T132939_obj-16cayc1_image.nwb control_sociability_test 165535 223 10593792
sub-V3878/sub-V3878_ses-20190911T132939_obj-6k2fn5_image.nwb control_sociability_test 165535 223 10593792
sub-V4011/sub-V4011_ses-20190927T121022_obj-1vm2pdy_image.nwb control_sociability_test 134051 613 8578560
sub-V4011/sub-V4011_ses-20190927T121022_obj-i0laen_image.nwb control_sociability_test 134051 613 8578560
sub-V4058/sub-V4058_ses-20191001T140326_obj-1bl8gsh_image.nwb PPT 1164211 712 74508800
sub-V4058/sub-V4058_ses-20191001T140326_obj-2i9jaq_image.nwb PPT 1164211 712 74508800
sub-V4485/sub-V4485_ses-20191105T160457_obj-11nluil_image.nwb PPT 1117001 580 71487488
sub-V4485/sub-V4485_ses-20191105T160457_obj-hgdkgk_image.nwb PPT 1117001 580 71487488
sub-V5161/sub-V5161_ses-20200113T115148_obj-7ck4nc_image.nwb PPT 1060212 1353 67852800
sub-V5161/sub-V5161_ses-20200113T115148_obj-a076dg_image.nwb PPT 1060212 1353 67852800
sub-V9936/sub-V9936_ses-20201005T152629_obj-2qqi1j_image.nwb control_sociability_test 120793 477 7730176
sub-V9936/sub-V9936_ses-20201005T152629_obj-jdmgb_image.nwb control_sociability_test 69630 477 7730176
sub-V3878/sub-V3878_ses-20190911T132939 True True
sub-V4011/sub-V4011_ses-20190927T121022 True True
sub-V4058/sub-V4058_ses-20191001T140326 True True
sub-V4485/sub-V4485_ses-20191105T160457 True True
sub-V5161/sub-V5161_ses-20200113T115148 True True
sub-V9936/sub-V9936_ses-20201005T152629 False True
assay_type  PPT  aggression  control_sociability_test  introduction  separation_reun  timed_mating
subject                                                                                           
[... 51 more lines not kept]
```

**Agent**

Six sessions are deposited twice: five as exact copies, and one (V9936, control sociability) with identical annotations but a dF/F of different length. I'm writing the h5py loader now.

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'EOF'
import time, h5py, remfile
from open import *
t=time.time()
h=h5py.File(remfile.File(url("sub-V3975/sub-V3975_ses-20190924T124843_image.nwb")),"r")
def show(g,pre=""):
    for k,v in g.items():
        if isinstance(v,h5py.Group):
            if k in("acquisition",): 
                print(pre+k, list(v.keys())); continue
            print(pre+k+"/"); show(v,pre+"  ")
        else: print(pre+k, v.shape, v.dtype)
show(h["general"]); show(h["intervals"]); show(h["processing"])
print(dict(h["general/vole_metadata"].attrs) if "vole_metadata" in h["general"] else "")
print(time.time()-t)
EOF
```

```
devices/
  band_optical_filter_green/
    model/
  band_optical_filter_red/
    model/
  dichroic_mirror_1/
    model/
  dichroic_mirror_2/
    model/
  excitation_source_green/
    model/
  excitation_source_red/
    model/
  models/
    5 port Fluorescence Mini Cube (F1)/
    5 port Fluorescence Mini Cube (F2)/
    calcium_signal_excitation_source_model/
    control_signal_excitation_source_model/
    dichroic_mirror_model_green/
    dichroic_mirror_model_red/
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "Table 1|non-AG sniff|side-by-side contact \(|Huddle|Investigate" 10.1038-s41467-026-76876-8.txt | head -30
```

```
<persisted-output>
Output too large (38.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/58a9db6e-2dff-4247-b24c-e00e2a77652e/tool-results/bgiqa8dbp.txt

Preview (first 2KB):
23:Our recent findings open questions about the precise role of Oxtr function for the formation of a pair bond 10 . To determine how Oxtr function influences social and attachment behaviors and simultaneous neural activity in the NAc during and following pair bonding, we implemented fiber photometry in WT and Oxtr 1−/− voles of both sexes (Fig. 1a ). Specifically, we examined the introduction to a sexually naïve, WT, opposite sex mate (partner); partner preference; mating behavior following estrus induction; acute separation from and reunification with the partner; and exposure to a novel, WT, sexually naïve, opposite sex animal (stranger). Importantly, this sequence allows us to compare dyadic social interactions with novel and familiar animals before and after bond formation 11 . Fig. 1 Loss of Oxtr in naive females disrupts NAc neural responses to novel males. a Timeline of assays. Intro: Introduction, PPT: Partner preference test. b Injection and fiber targeting in the medial NAc (scale bar, 50 um) (ac, anterior commissure). c Photometry setup. d Example GCaMP6m trace at the start of the introduction with behavior events overlaid (anogenital [AG] sniff, orange; non-AG sniff, yellow). Behavior events separated by less than 2 s were considered part of a single social bout. e Introduction procedure. A wild-type (WT) or Oxtr 1−/− prairie vole was placed into a clean cage, and a WT, opposite sex vole was then introduced. f Total percent of assay time engaged in social bouts exhibited by the focal vole (WT Female n = 8 voles, Oxtr 1−/− Female n = 9, WT Male n = 11, Oxtr 1−/− Male n = 9; two-sided two-way ANOVA, Sex by Genotype, F 1,33 = 40.42, p < 0.0001, Sidak post hoc comparisons). g–i Percent of introduction assay time spent engaged in
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -o -E "Table 1 .{0,2500}" 10.1038-s41467-026-76876-8.txt | grep -i "Behavior Definition\|Description\|Non-AG" | head -3 | cut -c1-3000
```

```
31:Table 1 ). We then extracted z-scored GCaMP6m fluorescence traces surrounding individual social bouts (social touch preceded by at least 2 s of no interaction, Fig. 1d and Supplementary Fig. 3 ) and generated peri-event time histograms. Table 1 All behaviors scored during dyadic interactions and their definitions Behavior Description/Criteria Non-anogenital (non-AG) sniff Social touch in which the snout of the implanted animal makes contact with the face or flank, but not the anogenital zone (see below) of the stimulus animal. Anogenital (AG) sniff Social touch in which the snout of the implanted animal makes contact with the anogenital region (closest to the tail and the surrounding hindquarters, excluding the spine and back). Side-by-side contact Social touch in which more than 50% of the implanted animal’s flank is in contact with the stimulus animal. No time threshold was stipulated for side-by-side contact. This behavior, particularly longer bouts, is considered affiliative social behavior. Social bout A sequence of non-AG sniffing, AG sniffing, and/or side-by-side contact separated by less than 2 s of no interaction. Mounting A male vole approaches from behind and places its forequarters on the hindquarters of a female vole. The start of a mount was defined as the moment the male grasps the female’s flank with its forepaws. A mount was scored for a female vole when she received mounting from a male. (Female mounting was extremely rare; we observed one instance out of all females in this study.) Intromission Pelvic thrusting of a male while in the mounting position. Intromission was scored for a female when she received intromission. Strike A lunge, bite, or kick by the experimental vole directed towards the stimulus animal. Defensive strike A lunge or strike by the experimental vole following the receipt of aggression or social touch from a stimulus animal. Tussle A highly aggressive rolling fight in which both voles are biting and/or wrestling. Aggression 
[... 1 more lines not kept]
```

**Agent**

Writing the helper module now.

**Agent calls Bash**

```bash
mkdir -p entries/long-2026
```

```
(Bash completed with no output)
```

**Agent calls Write**

```json
{
 "file_path": "entries/long-2026/voles.py",
 "content": "\"\"\"Loading and measures for DANDI:001700 (Long, Hughes, Kumar et al. 2026, Nature Communications).\n\nEach NWB file is one assay of one focal prairie vole: the processed Delta F/F of the NAc\n(`processing/ophys/dFF`, 95.37 Hz), the hand-scored behavior (`intervals/\nraw_manual_behavior_annotations`) on the same clock, and the assay metadata\n(`general/vole_metadata`). Files are streamed with remfile and h5py; nothing is written to disk.\n\nWhere each parameter comes from:\n- The neural method (events, -2 to 5 s traces z-scored to -2 to 0 s, peak and AUC over 0 to 2 s,\n  AUC as trapz over samples, Box-Cox after adding |min| + 1, removal of traces that are 3 scaled\n  MAD outliers in both peak and AUC, LME with vole as random intercept, effects coding, F tests,\n  pairwise LMEs with Sidak correction): the claims file's opening comment (\"the neural method\"),\n  which cites the Methods (Photometry Analysis; Photometry data) and the paper's code.\n- The 2 s rule for social bouts and for the onsets of social touch: Table 1 and Methods\n  (Photometry Analysis, \"For social touch behaviors, we excluded bouts in which social behavior\n  ... occurred within the 2 s prior\").\n- Which animals enter each assay's analysis: Supplementary File 1, sheet \"Voles utilized\" (Table 2\n  of the paper's supplement), taken from the paper (protocol, author step 1.6).\n- The male preference groups named in the paper's code (makeLfData.m, figure_3.m), as the claims\n  file quotes them.\n- The F test denominator degrees of freedom (N minus the number of fixed effects) is MATLAB\n  fitlme's default residual method, which the paper's code (runLME.m) uses; the fit is by maximum\n  likelihood, fitlme's default. Both are assumptions about the code's defaults, stated here.\n\"\"\"\nfrom __future__ import annotations\n\nimport json\nimport urllib.request\nimport warnings\nfrom concurrent.futures import ThreadPoolExecutor\n\nimport h5py\nimport numpy as np\nimport pandas as pd\nimport remfile\nfrom scipy import stats\n\nDANDISET = \"001700\"\nVERSION = \"0.260729.2330\"\nAPI = \"https://api.dandiarchive.org/api\"\n\n# Assay names in the files and the paper's names for them.\nASSAYS = {\n    \"introduction\": \"intro\",\n    \"timed_mating\": \"mating\",\n    \"PPT\": \"ppt\",\n    \"separation_reun\": \"reunion\",\n    \"aggression\": \"stranger\",\n    \"control_sociability_test\": \"sociability\",\n}\nDURATION = {\"intro\": 1800.0, \"mating\": 1800.0, \"reunion\": 1800.0, \"stranger\": 1200.0, \"ppt\": 10800.0}\n\n# Supplementary File 1, sheet \"Voles utilized\": animals excluded from each assay.\nEXCLUDED = {\n    \"intro\": {\"V1618\", \"B1669\", \"V3974\", \"V4112\", \"V3582\", \"V4485\", \"V4064\", \"V8546\"},\n    \"mating\": {\"V5488\", \"V3580\", \"V4485\", \"V4064\"},\n    \"ppt\": {\"V1259\", \"V1618\", \"V3974\", \"V3977\", \"V5488\", \"V3583\", \"V4011\", \"B1661\"},\n    \"reunion\": {\"V1259\", \"V1618\", \"V2210\", \"V2211\", \"V3580\"},\n    \"stranger\": {\"V1259\", \"V1618\", \"V3977\", \"V4112\", \"V3580\"},\n}\n# Male PPT groups as named in the paper's code (claims file, opening comment).\nSPREF_CODE = {\"V5161\", \"V5168\", \"V5457\"}\nNOPREF_CODE = {\"V3975\"}\n\n# Behavior labels. Dyadic assays: Investigate = non-AG sniff, Sniff = AG sniff, Huddle =\n# side-by-side contact (claims file, opening comment). In the PPT the same three carry a side,\n# with \"Interact\" for the non-AG sniff.\nNONAG, AG, SBS = \"Investigate\", \"Sniff\", \"Huddle\"\nSOCIAL = (NONAG, AG, SBS)\nNOT_BEHAVIOR = {\"No interaction\", \"Start assay\", \"Assay start\", \"Intervention\", \"Don't Score\",\n                \"Left\", \"Right\", \"Center\"}\nPPT_SOCIAL = {\"Interact\": NONAG, \"Sniff\": AG, \"Huddle\": SBS}\n\nFS = 95.367431640625  # Hz, the dFF sampling rate in every file (checked in the notebook)\nPRE, POST, WIN = 2.0, 5.0, 2.0\n\n\n# ----------------------------------------------------------------------------------------------\n# Loading\n\ndef list_assets():\n    url = f\"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000\"\n    out = []\n    while url:\n        with urllib.request.urlopen(url) as r:\n            page = json.load(r)\n        out += page[\"results\"]\n        url = page[\"next\"]\n    return out\n\n\ndef s3_url(asset_id):\n    req = urllib.request.Request(f\"{API}/assets/{asset_id}/download/\", method=\"HEAD\")\n\n    class NoRedirect(urllib.request.HTTPRedirectHandler):\n        def redirect_request(self, *a, **k):\n            return None\n\n    opener = urllib.request.build_opener(NoRedirect)\n    try:\n        opener.open(req)\n    except urllib.error.HTTPError as e:\n        return e.headers[\"Location\"]\n    raise RuntimeError(\"no redirect for asset \" + asset_id)\n\n\ndef _str(x):\n    x = x[()] if hasattr(x, \"shape\") else x\n    return x.decode() if isinstance(x, bytes) else x\n\n\ndef load_session(asset):\n    \"\"\"Read one file: metadata, annotations and dFF (data and timestamps).\"\"\"\n    for attempt in range(4):\n        try:\n            with h5py.File(remfile.File(s3_url(asset[\"asset_id\"])), \"r\") as h:\n                vm = h[\"general/vole_metadata\"]\n                meta = {k: _str(vm[k]) for k in vm.keys()}\n                at = vm[\"assay_type\"]\n                meta.update({k: _str(v) for k, v in at.attrs.items()\n                             if k not in (\"namespace\", \"neurodata_type\", \"object_id\")})\n                sub = h[\"general/subject\"]\n                meta.update(subject=_str(sub[\"subject_id\"]), sex=_str(sub[\"sex\"]),\n                            genotype=_str(sub[\"genotype\"]), path=asset[\"path\"],\n                            identifier=_str(h[\"identifier\"]))\n                ann = h[\"intervals/raw_manual_behavior_annotations\"]\n                ann = pd.DataFrame({\"start\": ann[\"start_time\"][:], \"stop\": ann[\"stop_time\"][:],\n                                    \"label\": [_str(b) for b in ann[\"Behavior\"][:]]})\n                d = h[\"processing/ophys/dFF\"]\n                dff = d[\"data\"][:].astype(np.float64)\n                ts = d[\"timestamps\"][:]\n                meta[\"raw_rate\"] = float(h[\"acquisition/GCaMP_response_series/starting_time\"].attrs[\"rate\"])\n                meta[\"raw_n\"] = h[\"acquisition/GCaMP_response_series/data\"].shape[0]\n                meta[\"dff_unit\"] = _str(d[\"data\"].attrs.get(\"unit\", \"\"))\n            meta[\"assay\"] = ASSAYS[meta[\"assay_type\"]]\n            return dict(meta=meta, ann=ann, dff=dff, ts=ts)\n        except (OSError, KeyError) as e:  # network hiccups: retry, then fail loudly\n            err = e\n    raise RuntimeError(f\"could not read {asset['path']}: {err!r}\")\n\n\ndef load_all(threads=8):\n    \"\"\"Stream every NWB file of the pinned version. Returns (sessions, assets).\"\"\"\n    assets = [a for a in list_assets() if a[\"path\"].endswith(\".nwb\")]\n    assets.sort(key=lambda a: a[\"path\"])\n    with ThreadPoolExecutor(threads) as ex:\n        sessions = list(ex.map(load_session, assets))\n    return sessions, assets\n\n\ndef session_table(sessions):\n    rows = []\n    for i, s in enumerate(sessions):\n        m = s[\"meta\"]\n        rows.append(dict(i=i, subject=m[\"subject\"], sex=m[\"sex\"], genotype=m[\"genotype\"],\n                         assay=m[\"assay\"], path=m[\"path\"], duration=float(m[\"duration\"]),\n                         n_dff=len(s[\"dff\"]), n_ann=len(s[\"ann\"]),\n                         exclude_flag=bool(m[\"exclude_flag\"]),\n                         partner_chamber=m.get(\"assay_type__partner_chamber\"),\n                         days=m.get(\"assay_type__days_post_pairing\")))\n    return pd.DataFrame(rows)\n\n\ndef drop_duplicates(sessions):\n    \"\"\"Keep one copy of each session deposited twice (files named ..._obj-<x>_image.nwb with the\n    same session time and the same annotations). Returns kept sessions and the dropped pairs.\"\"\"\n    keep, seen, dropped = [], {}, []\n    for s in sessions:\n        key = s[\"meta\"][\"path\"].split(\"_obj-\")[0]\n        if key in seen:\n            dropped.append((seen[key][\"meta\"][\"path\"], s[\"meta\"][\"path\"]))\n            continue\n        seen[key] = s\n        keep.append(s)\n    return keep, dropped\n\n\ndef assay_start(ann):\n    st = ann[ann.label.isin([\"Start assay\", \"Assay start\"])].start\n    return float(st.iloc[0])\n\n\ndef included(subject, assay):\n    return subject not in EXCLUDED.get(assay, set())\n\n\n# ----------------------------------------------------------------------------------------------\n# Behavior\n\ndef ppt_side_table(s):\n    \"\"\"PPT annotations with each event's behavior, side and stimulus (partner or stranger).\"\"\"\n    ann = s[\"ann\"].copy()\n    pside = s[\"meta\"][\"assay_type__partner_chamber\"].lower()\n    parts = ann.label.str.rsplit(\" \", n=1)\n    side = parts.str[-1].str.lower().where(parts.str.len() == 2)\n    ann[\"side\"] = np.where(ann.label.isin([\"Left\", \"Right\"]), ann.label.str.lower(), side)\n    ann[\"beh\"] = np.where(parts.str.len() == 2, parts.str[0], ann.label)\n    ann[\"beh\"] = ann.beh.map(lambda b: PPT_SOCIAL.get(b, b))\n    ann[\"stim\"] = np.where(ann.side == pside, \"partner\", np.where(ann.side.isin([\"left\", \"right\"]),\n                                                                    \"stranger\", None))\n    return ann\n\n\ndef window(s):\n    t0 = assay_start(s[\"ann\"])\n    return t0, t0 + DURATION[s[\"meta\"][\"assay\"]]\n\n\ndef clip_events(ann, t0, t1):\n    a = ann[(ann.stop > t0) & (ann.start < t1)].copy()\n    a[\"start\"] = a.start.clip(t0, t1)\n    a[\"stop\"] = a.stop.clip(t0, t1)\n    return a\n\n\ndef behavior_events(ann):\n    \"\"\"Scored behaviors (not no interaction, chamber states, intervention or markers).\"\"\"\n    return ann[~ann.label.isin(NOT_BEHAVIOR) & ~ann.label.isin([\"Left\", \"Right\", \"Center\"])]\n\n\ndef social_bouts(ev, social_labels=SOCIAL, gap=2.0):\n    \"\"\"Social bouts (Table 1): sequences of scored behaviors separated by less than 2 s of no\n    interaction, initiated by non-AG sniff, AG sniff or side-by-side contact. `ev` holds the scored\n    behavior events (columns start, stop, beh). Returns a frame of bouts with first behavior.\"\"\"\n    ev = ev.sort_values(\"start\")\n    bouts, cur = [], None\n    for r in ev.itertuples():\n        if cur is not None and r.start - cur[\"stop\"] < gap:\n            cur[\"stop\"] = max(cur[\"stop\"], r.stop)\n            cur[\"n\"] += 1\n        else:\n            if cur is not None:\n                bouts.append(cur)\n            cur = dict(start=r.start, stop=r.stop, first=r.beh, n=1)\n    if cur is not None:\n        bouts.append(cur)\n    b = pd.DataFrame(bouts, columns=[\"start\", \"stop\", \"first\", \"n\"])\n    return b[b[\"first\"].isin(social_labels)].reset_index(drop=True)\n\n\ndef dyadic_behavior(s):\n    \"\"\"Per-session behavior measures of a dyadic assay, within the assay window.\"\"\"\n    t0, t1 = window(s)\n    dur = t1 - t0\n    a = clip_events(s[\"ann\"], t0, t1)\n    ev = behavior_events(a).rename(columns={\"label\": \"beh\"})\n    b = social_bouts(ev)\n    out = dict(social_pct=100 * (b.stop - b.start).sum() / dur, n_bouts=len(b))\n    for lab in [NONAG, AG, SBS, \"Strike\", \"Mount\", \"Intromission\"]:\n        e = ev[ev.beh == lab]\n        out[f\"{lab}_pct\"] = 100 * (e.stop - e.start).sum() / dur\n        out[f\"{lab}_n\"] = len(e)\n    tot = sum(out[f\"{l}_pct\"] for l in SOCIAL)\n    for lab in SOCIAL:\n        out[f\"{lab}_share\"] = 100 * out[f\"{lab}_pct\"] / tot if tot > 0 else np.nan\n        out[f\"{lab}_init\"] = 100 * (b[\"first\"] == lab).mean() if len(b) else np.nan\n    sb = ev[ev.beh == SBS]\n    out[\"sbs_bout_p95\"] = float(np.percentile(sb.stop - sb.start, 95)) if len(sb) else np.nan\n    return out\n\n\ndef ppt_behavior(s):\n    \"\"\"Per-session PPT measures by stimulus, within the 3 h window.\"\"\"\n    t0, t1 = window(s)\n    dur = t1 - t0\n    a = clip_events(ppt_side_table(s), t0, t1)\n    out = {}\n    for stim in [\"partner\", \"stranger\"]:\n        ev = a[(a.stim == stim) & a.beh.isin(SOCIAL + (\"Attack\", \"Mount/Intromit\"))]\n        b = social_bouts(ev)\n        out[f\"social_{stim}\"] = 100 * (b.stop - b.start).sum() / dur\n        for lab in SOCIAL:\n            e = ev[ev.beh == lab]\n            out[f\"{lab}_{stim}\"] = 100 * (e.stop - e.start).sum() / dur\n            out[f\"{lab}_n_{stim}\"] = len(e)\n    # chamber entries: first event on a side after a Center event\n    ent = ppt_transitions(s)\n    for stim in [\"partner\", \"stranger\"]:\n        out[f\"entries_{stim}\"] = int(((ent.kind == \"entry\") & (ent.stim == stim)).sum())\n    for k, lab in [(\"social\", \"social\"), (\"sbs\", SBS)]:\n        p, q = out[f\"{lab}_partner\"], out[f\"{lab}_stranger\"]\n        out[f\"{k}_index\"] = (p - q) / (p + q) if p + q > 0 else np.nan\n    p, q = out[\"entries_partner\"], out[\"entries_stranger\"]\n    out[\"entry_index\"] = (p - q) / (p + q) if p + q > 0 else np.nan\n    return out\n\n\ndef ppt_transitions(s):\n    \"\"\"Chamber entries (Center to a side; time = onset of the first event on that side) and exits\n    (a side to Center; time = onset of Center), within the 3 h window.\"\"\"\n    t0, t1 = window(s)\n    a = ppt_side_table(s)\n    a = a[(a.start >= t0) & (a.start < t1)]\n    loc = np.where(a.label == \"Center\", \"center\", a.side.fillna(\"\"))\n    rows, prev, prev_stim = [], None, None\n    for t, l, st in zip(a.start.values, loc, a.stim.values):\n        if l == \"\":\n            continue\n        if prev == \"center\" and l in (\"left\", \"right\"):\n            rows.append(dict(t=t, kind=\"entry\", stim=st))\n        elif prev in (\"left\", \"right\") and l == \"center\":\n            rows.append(dict(t=t, kind=\"exit\", stim=prev_stim))\n        if l != prev:\n            prev, prev_stim = l, (st if l in (\"left\", \"right\") else prev_stim)\n    return pd.DataFrame(rows, columns=[\"t\", \"kind\", \"stim\"])\n\n\n# ----------------------------------------------------------------------------------------------\n# Events for the neural analyses\n\ndef in_intervention(ann, t):\n    iv = ann[ann.label == \"Intervention\"]\n    return np.array([((iv.start <= x) & (iv.stop >= x)).any() for x in np.atleast_1d(t)], bool)\n\n\ndef touch_onsets(s, labels, require_clear=True, beh_col=\"label\", ann=None):\n    \"\"\"Onsets of the given behaviors in the assay window, outside intervention. With\n    require_clear, onsets with any scored behavior in the 2 s before are dropped (the 2 s of no\n    interaction of Table 1 and the Methods; a strike in the baseline is thereby also excluded).\"\"\"\n    ann = s[\"ann\"] if ann is None else ann\n    t0, t1 = window(s)\n    if beh_col == \"label\":\n        beh = behavior_events(ann)\n    else:\n        beh = ann[~ann[beh_col].isin(NOT_BEHAVIOR) & ann[beh_col].notna()]\n    ev = beh[beh[beh_col].isin(labels) & (beh.start >= t0) & (beh.start < t1)]\n    keep = []\n    bs, be = beh.start.values, beh.stop.values\n    for r in ev.itertuples():\n        t = r.start\n        if require_clear and ((be > t - PRE) & (bs < t - 1e-9)).any():\n            keep.append(False)\n            continue\n        keep.append(True)\n    ev = ev[np.array(keep, bool)] if len(ev) else ev\n    ev = ev[~in_intervention(ann, ev.start.values)] if len(ev) else ev\n    return ev\n\n\ndef ppt_bout_onsets(s):\n    a = ppt_side_table(s)\n    ev = touch_onsets(s, SOCIAL + (\"Attack\", \"Mount/Intromit\"), ann=a, beh_col=\"beh\")\n    ev = ev[ev.beh.isin(SOCIAL)]\n    return pd.DataFrame({\"t\": ev.start.values, \"stim\": ev.stim.values, \"first\": ev.beh.values})\n\n\ndef transition_onsets(s, kind, rule=\"methods\"):\n    \"\"\"PPT chamber entries or exits. rule 'methods': drop those with a strike or another chamber\n    transition in the 2 s baseline (Methods, Photometry Analysis). rule 'code': keep only those\n    at least 2 s after the previous transition of the same kind (figure_2.m, ieiType\n    'thisBehavior').\"\"\"\n    tr = ppt_transitions(s)\n    a = ppt_side_table(s)\n    strikes = a[a.beh == \"Attack\"].start.values\n    sel = tr[tr.kind == kind]\n    keep = []\n    for r in sel.itertuples():\n        if rule == \"methods\":\n            other = tr.t.values\n            bad = ((other >= r.t - PRE) & (other < r.t - 1e-9)).any() or \\\n                ((strikes >= r.t - PRE) & (strikes < r.t)).any()\n        else:\n            same = sel.t.values\n            bad = ((same >= r.t - PRE) & (same < r.t - 1e-9)).any()\n        keep.append(not bad)\n    sel = sel[np.array(keep, bool)] if len(sel) else sel\n    sel = sel[~in_intervention(a, sel.t.values)] if len(sel) else sel\n    return sel.reset_index(drop=True)\n\n\n# ----------------------------------------------------------------------------------------------\n# Traces\n\ndef traces(s, times, signal=None):\n    \"\"\"z-scored traces from -2 to 5 s around each time, z to the -2 to 0 s mean and SD.\n    Returns (Z, peak, auc, ok); peak is the max of z from 0 to 2 s and auc its trapz over samples\n    (z x samples).\"\"\"\n    x = s[\"dff\"] if signal is None else signal\n    ts = s[\"ts\"]\n    npre, npost = int(round(PRE * FS)), int(round(POST * FS))\n    nwin = int(round(WIN * FS))\n    Z, pk, au, ok = [], [], [], []\n    for t in np.atleast_1d(times):\n        i = int(np.searchsorted(ts, t))\n        if i - npre < 0 or i + npost >= len(x):\n            ok.append(False)\n            continue\n        seg = x[i - npre:i + npost + 1]\n        base = seg[:npre]\n        sd = base.std(ddof=1)\n        if not np.isfinite(seg).all() or sd == 0:\n            ok.append(False)\n            continue\n        z = (seg - base.mean()) / sd\n        Z.append(z)\n        resp = z[npre:npre + nwin + 1]\n        pk.append(resp.max())\n        au.append(np.trapz(resp))\n        ok.append(True)\n    return np.array(Z), np.array(pk), np.array(au), np.array(ok, bool)\n\n\nTRACE_T = np.arange(-int(round(PRE * FS)), int(round(POST * FS)) + 1) / FS\n\n\n# ----------------------------------------------------------------------------------------------\n# Statistics\n\ndef boxcox_shift(x):\n    x = np.asarray(x, float)\n    y, lam = stats.boxcox(x + abs(x.min()) + 1)\n    return y, lam\n\n\ndef mad_outlier(x):\n    \"\"\"MATLAB isoutlier default: more than 3 scaled MAD from the median.\"\"\"\n    med = np.median(x)\n    mad = 1.4826 * np.median(np.abs(x - med))\n    return np.abs(x - med) > 3 * mad\n\n\ndef prepare(df):\n    \"\"\"Box-Cox transform peak and AUC pooled over the table, and drop traces that are outliers\n    in both. Returns the kept table with columns peak_bc and auc_bc, and the number dropped.\"\"\"\n    df = df.copy()\n    df[\"peak_bc\"], _ = boxcox_shift(df.peak)\n    df[\"auc_bc\"], _ = boxcox_shift(df.auc)\n    out = mad_outlier(df.peak_bc.values) & mad_outlier(df.auc_bc.values)\n    return df[~out].reset_index(drop=True), int(out.sum())\n\n\ndef lme(df, y, factors, group=\"vole\"):\n    \"\"\"LME y ~ factors with all interactions (effects coding) + (1|vole), by ML. Returns a table\n    of F tests per term (F = Wald chi2 / q, denominator df = N - p) and the fit.\"\"\"\n    import statsmodels.formula.api as smf\n    rhs = \"*\".join(f\"C({f}, Sum)\" for f in factors)\n    with warnings.catch_warnings():\n        warnings.simplefilter(\"ignore\")\n        m = smf.mixedlm(f\"{y} ~ {rhs}\", df, groups=df[group]).fit(reml=False)\n    fe = m.fe_params\n    cov = m.cov_params().loc[fe.index, fe.index]\n    names = list(fe.index)\n    n, p = len(df), len(names)\n    rows = []\n    import itertools\n    for k in range(1, len(factors) + 1):\n        for combo in itertools.combinations(factors, k):\n            idx = [i for i, nm in enumerate(names)\n                   if nm != \"Intercept\" and sorted(t.split(\",\")[0][2:] for t in nm.split(\":\")) == sorted(combo)]\n            b = fe.values[idx]\n            V = cov.values[np.ix_(idx, idx)]\n            q = len(idx)\n            F = float(b @ np.linalg.solve(V, b)) / q\n            rows.append(dict(term=\" x \".join(combo), F=F, df1=q, df2=n - p,\n                             p=float(stats.f.sf(F, q, n - p))))\n    return pd.DataFrame(rows), m\n\n\ndef pair_lme(df, y, col, a, b, group=\"vole\"):\n    \"\"\"Pairwise LME between two cells (values of `col`), y ~ cell + (1|vole). Returns the\n    uncorrected p, the F and the medians of a and b.\"\"\"\n    d = df[df[col].isin([a, b])].copy()\n    d[\"cell\"] = (d[col] == a).astype(int)\n    t, _ = lme(d, y, [\"cell\"], group)\n    return dict(a=a, b=b, F=t.F[0], p=t.p[0], med_a=d.loc[d.cell == 1, y].median(),\n                med_b=d.loc[d.cell == 0, y].median(), n_a=int(d.cell.sum()), n_b=int((1 - d.cell).sum()))\n\n\ndef sidak(p, m):\n    return 1 - (1 - np.asarray(p, float)) ** m\n\n\ndef emd_1d(a, b):\n    return stats.wasserstein_distance(a, b)\n\n\ndef perm_test(stat, x, labels, rng, n=10000):\n    \"\"\"Permutation test: shuffle labels n times; p = fraction of null >= observed (two-sided for\n    statistics that are distances or F).\"\"\"\n    obs = stat(x, labels)\n    null = np.array([stat(x, rng.permutation(labels)) for _ in range(n)])\n    return obs, float((null >= obs - 1e-12).mean())\n\n\ndef f_stat(x, labels):\n    groups = [x[labels == g] for g in np.unique(labels)]\n    return stats.f_oneway(*groups).statistic\n\n\ndef t_abs(x, labels):\n    g = np.unique(labels)\n    return abs(stats.ttest_ind(x[labels == g[0]], x[labels == g[1]]).statistic)\n"
}
```

```
File created successfully at: entries/long-2026/voles.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/long-2026; . $TMPDIR/env/bin/activate; python - <<'EOF'
import time, voles
t=time.time(); A=[a for a in voles.list_assets() if a["path"].endswith(".nwb")]; print(len(A), time.time()-t)
t=time.time(); s=voles.load_session([a for a in A if "V3975_ses-20190924" in a["path"]][0]); print(time.time()-t)
print(s["meta"]); print(s["ann"].head())
t=time.time(); s=voles.load_session([a for a in A if "V3975_ses-20190919T103223" in a["path"]][0]); print(time.time()-t)
EOF
```

```
250 0.6958632469177246
4.0670106410980225
{'assay_type': 'PPT', 'duration': np.float64(10800.0), 'exclude_flag': np.False_, 'PPT_lane': np.int64(1), 'days_post_pairing': np.int64(5), 'description': 'Implanted animal is allowed to freely move through a 3-chamber apparatus with cohabitating partner tethered in one chamber and a novel opposite-sex stranger tethered in opposite chamber.', 'partner_DOB': '20190726.0', 'partner_GT': 'WT', 'partner_ID': 'V4160', 'partner_chamber': 'right', 'partner_fam': 'G18', 'stranger_DOB': '20190730', 'stranger_GT': 'WT', 'stranger_ID': 'V4223', 'stranger_fam': 'B4', 'stranger_sex': 'F', 'subject': 'V3975', 'sex': 'M', 'genotype': 'MU', 'path': 'sub-V3975/sub-V3975_ses-20190924T124843_image.nwb', 'identifier': 'V3975_PPT_V3975-190924-124841_all', 'raw_rate': 6103.515625, 'raw_n': 78282752, 'dff_unit': 'au', 'assay': 'ppt'}
     start     stop           label
0  991.675  991.675     Start assay
1  991.676  992.775          Center
2  992.776  992.849           Right
3  992.850  996.350     Sniff right
4  996.650  996.849  Interact right
3.005311965942383
```

**Agent calls Bash**

```bash
cd entries/long-2026; sed -i 's/m.get("assay_type__partner_chamber")/m.get("partner_chamber")/; s/m.get("assay_type__days_post_pairing")/m.get("days_post_pairing")/; s/s\["meta"\]\["assay_type__partner_chamber"\]/s["meta"]["partner_chamber"]/' voles.py; grep -n "partner_chamber\|days_post" voles.py; . $TMPDIR/env/bin/activate; time python -c "
import voles, pickle, time
S,A=voles.load_all(8)
pickle.dump(S, open('$TMPDIR/sessions.pkl','wb'))
"
```

```
159:                         partner_chamber=m.get("partner_chamber"),
160:                         days=m.get("days_post_pairing")))
193:    pside = s["meta"]["partner_chamber"].lower()

real	11m1.880s
user	0m23.051s
sys	0m8.313s
```

**Agent calls Bash**

```bash
date -u; cd entries/long-2026; . $TMPDIR/env/bin/activate; cat > $TMPDIR/dev.py <<'EOF'
import pickle, sys, numpy as np, pandas as pd, warnings
sys.path.insert(0, "entries/long-2026")
import voles as V
warnings.filterwarnings("ignore")
S0=pickle.load(open("/tmp/claude-1001/sessions.pkl","rb"))
S, dropped = V.drop_duplicates(S0)
T = V.session_table(S)
def sess(assay, inc=True):
    out=[]
    for s in S:
        m=s["meta"]
        if m["assay"]==assay and (not inc or V.included(m["subject"],assay)): out.append(s)
    return out
EOF
python - <<'EOF'
exec(open("/tmp/claude-1001/dev.py").read())
print(len(S), dropped)
it=sess("intro")
print(len(it), pd.Series([(s["meta"]["sex"],s["meta"]["genotype"]) for s in it]).value_counts())
# Fig1n AG sniff traces
rows=[]
for s in it:
    ev=V.touch_onsets(s,[V.AG])
    Z,pk,au,ok=V.traces(s, ev.start.values)
    m=s["meta"]
    rows+= [dict(vole=m["subject"],sex=m["sex"],geno=m["genotype"],peak=p,auc=a) for p,a in zip(pk,au)]
df=pd.DataFrame(rows); print(df.groupby(["sex","geno"]).size())
d,nout=V.prepare(df); print(nout, d.groupby(["sex","geno"]).size())
for y in ["peak_bc","auc_bc"]:
    t,m=V.lme(d,y,["sex","geno"]); print(t)
d["cell"]=d.sex+d.geno
for y in ["peak_bc","auc_bc"]:
    for a,b in [("FWT","FMU"),("MWT","MMU")]:
        r=V.pair_lme(d,y,"cell",a,b); print(y,r, V.sidak(r["p"],4))
EOF
```

```
Exit code 1
Thu Dec 10 06:21:08 UTC 2026
244 [('sub-V3878/sub-V3878_ses-20190911T132939_obj-16cayc1_image.nwb', 'sub-V3878/sub-V3878_ses-20190911T132939_obj-6k2fn5_image.nwb'), ('sub-V4011/sub-V4011_ses-20190927T121022_obj-1vm2pdy_image.nwb', 'sub-V4011/sub-V4011_ses-20190927T121022_obj-i0laen_image.nwb'), ('sub-V4058/sub-V4058_ses-20191001T140326_obj-1bl8gsh_image.nwb', 'sub-V4058/sub-V4058_ses-20191001T140326_obj-2i9jaq_image.nwb'), ('sub-V4485/sub-V4485_ses-20191105T160457_obj-11nluil_image.nwb', 'sub-V4485/sub-V4485_ses-20191105T160457_obj-hgdkgk_image.nwb'), ('sub-V5161/sub-V5161_ses-20200113T115148_obj-7ck4nc_image.nwb', 'sub-V5161/sub-V5161_ses-20200113T115148_obj-a076dg_image.nwb'), ('sub-V9936/sub-V9936_ses-20201005T152629_obj-2qqi1j_image.nwb', 'sub-V9936/sub-V9936_ses-20201005T152629_obj-jdmgb_image.nwb')]
37 (M, WT)    11
(F, MU)     9
(M, MU)     9
(F, WT)     8
Name: count, dtype: int64
Traceback (most recent call last):
  File "<stdin>", line 9, in <module>
  File "entries/long-2026/voles.py", line 398, in traces
    au.append(np.trapz(resp))
              ^^^^^^^^
  File "/tmp/claude-1001/env/lib/python3.13/site-packages/numpy/__init__.py", line 769, in __getattr__
    raise AttributeError(f"module {__name__!r} has no attribute {attr!r}")
AttributeError: module 'numpy' has no attribute 'trapz'. Did you mean: 'trace'?
```

**Agent calls Bash**

```bash
cd entries/long-2026; sed -i 's/np.trapz(resp)/np.trapezoid(resp)/' voles.py; . $TMPDIR/env/bin/activate; python - <<'EOF'
exec(open("/tmp/claude-1001/dev.py").read())
it=sess("intro")
rows=[]
for s in it:
    ev=V.touch_onsets(s,[V.AG])
    Z,pk,au,ok=V.traces(s, ev.start.values)
    m=s["meta"]
    rows+= [dict(vole=m["subject"],sex=m["sex"],geno=m["genotype"],peak=p,auc=a) for p,a in zip(pk,au)]
df=pd.DataFrame(rows); print(df.groupby(["sex","geno"]).size())
d,nout=V.prepare(df); print(nout, d.groupby(["sex","geno"]).size())
for y in ["peak_bc","auc_bc"]:
    t,m=V.lme(d,y,["sex","geno"]); print(t)
d["cell"]=d.sex+d.geno
for y in ["peak_bc","auc_bc"]:
    for a,b in [("FWT","FMU"),("MWT","MMU")]:
        r=V.pair_lme(d,y,"cell",a,b); print(y,r, V.sidak(r["p"],4))
EOF
```

```
sex  geno
F    MU      163
     WT      273
M    MU      266
     WT      220
dtype: int64
11 sex  geno
F    MU      160
     WT      270
M    MU      262
     WT      219
dtype: int64
         term             F  df1  df2    p
0         sex -3.311286e-13    1  907  1.0
1        geno -5.778194e-13    1  907  1.0
2  sex x geno -4.456917e-12    1  907  1.0
         term         F  df1  df2         p
0         sex  0.146412    1  907  0.702078
1        geno  0.743777    1  907  0.388682
2  sex x geno  0.496583    1  907  0.481186
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; . $TMPDIR/env/bin/activate; python - <<'EOF'
exec(open("/tmp/claude-1001/dev.py").read())
it=sess("intro")
for lab in [V.AG, V.NONAG, V.SBS]:
    rows=[]
    for s in it:
        ev=V.touch_onsets(s,[lab])
        Z,pk,au,ok=V.traces(s, ev.start.values)
        m=s["meta"]
        rows+= [dict(vole=m["subject"],sex=m["sex"],geno=m["genotype"],peak=p,auc=a) for p,a in zip(pk,au)]
    df=pd.DataFrame(rows); print(lab, df.groupby(["sex","geno"]).size().to_dict())
    print(df.peak.describe().round(2).to_dict(), df.auc.describe().round(1).to_dict())
    y,lam=V.boxcox_shift(df.peak); print("lam peak",lam, np.std(y))
# no 2s rule
for lab in [V.AG, V.NONAG]:
    n=pd.Series({(s["meta"]["sex"],s["meta"]["genotype"]):0 for s in it})
    c={}
    for s in it:
        k=(s["meta"]["sex"],s["meta"]["genotype"]); c[k]=c.get(k,0)+len(V.touch_onsets(s,[lab],require_clear=False))
    print(lab,"no rule",c)
EOF
```

```
Sniff {('F', 'MU'): 163, ('F', 'WT'): 273, ('M', 'MU'): 266, ('M', 'WT'): 220}
{'count': 922.0, 'mean': 2.48, 'std': 3.42, 'min': -4.25, '25%': 0.4, '50%': 1.72, '75%': 3.51, 'max': 31.61} {'count': 922.0, 'mean': 46.8, 'std': 410.7, 'min': -1416.3, '25%': -185.6, '50%': -7.2, '75%': 216.3, 'max': 3428.5}
lam peak -0.2827940396350713 0.2042175967248932
Investigate {('F', 'MU'): 283, ('F', 'WT'): 398, ('M', 'MU'): 439, ('M', 'WT'): 367}
{'count': 1487.0, 'mean': 2.62, 'std': 3.34, 'min': -4.49, '25%': 0.54, '50%': 1.85, '75%': 3.94, 'max': 42.29} {'count': 1487.0, 'mean': 58.3, 'std': 415.9, 'min': -1983.5, '25%': -187.2, '50%': -4.9, '75%': 242.6, 'max': 4953.6}
lam peak -0.2880301967359725 0.19359774589873335
Huddle {('F', 'MU'): 33, ('F', 'WT'): 98, ('M', 'MU'): 175, ('M', 'WT'): 173}
{'count': 479.0, 'mean': 2.46, 'std': 3.37, 'min': -2.41, '25%': 0.58, '50%': 1.63, '75%': 3.48, 'max': 25.95} {'count': 479.0, 'mean': 41.5, 'std': 387.5, 'min': -958.4, '25%': -186.5, '50%': -2.0, '75%': 190.0, 'max': 2381.5}
lam peak -0.07338640211658003 0.4349302739965404
Sniff no rule {('F', 'MU'): 479, ('M', 'MU'): 911, ('M', 'WT'): 692, ('F', 'WT'): 1258}
Investigate no rule {('F', 'MU'): 882, ('M', 'MU'): 1240, ('M', 'WT'): 947, ('F', 'WT'): 1621}
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -o f1.m https://raw.githubusercontent.com/manolilab/Long_et_al_NatComms2026/b011f342c34af63369fa1fa9395b61f26fcecf2b/code/figure_1.m; head -c 300 f1.m; echo; grep -n -i "Investigate\|'Sniff'\|\"Sniff\"\|anogenital\|AG" f1.m | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/manolilab/Long_et_al_NatComms2026/b011f342c34af63369fa1fa9395b61f26fcecf2b; for f in functions/transitionExportV2.m functions/makeLfData.m; do curl -sL -o $(basename $f) $B/$f; wc -l $(basename $f); done; sed -n 1,200p transitionExportV2.m
```

```
0 transitionExportV2.m
0 makeLfData.m
404: Not Found
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.github.com/repos/manolilab/Long_et_al_NatComms2026/git/trees/b011f342c34af63369fa1fa9395b61f26fcecf2b?recursive=1" | python -c "import json,sys; [print(t['path']) for t in json.load(sys.stdin)['tree'] if t['path'].endswith('.m')]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/manolilab/Long_et_al_NatComms2026/b011f342c34af63369fa1fa9395b61f26fcecf2b/code; for f in functions/transitionExportV2.m functions/makeLfData.m functions/runLME.m functions/DataTransformModv2.m functions/convertBehaviors.m; do curl -sL -o $(basename $f) $B/$f; wc -l $(basename $f); done; curl -s "https://api.github.com/repos/manolilab/Long_et_al_NatComms2026/git/trees/b011f342c34af63369fa1fa9395b61f26fcecf2b?recursive=1" | python -c "import json,sys; t=[x['path'] for x in json.load(sys.stdin)['tree']]; v=[p for p in t if 'video' in p]; print(len(v)); print('\n'.join(v[:15])); print([p for p in t if 'intro' in p.lower()][:10])"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -o b1625.csv "https://raw.githubusercontent.com/manolilab/Long_et_al_NatComms2026/b011f342c34af63369fa1fa9395b61f26fcecf2b/data/video/Intro/B1625%20Intro.csv"; head -25 b1625.csv; cat convertBehaviors.m; . env/bin/activate; python - <<'EOF'
import pickle,sys
sys.path.insert(0,"entries/long-2026")
S=pickle.load(open("/tmp/claude-1001/sessions.pkl","rb"))
s=[s for s in S if s["meta"]["subject"]=="B1625" and s["meta"]["assay"]=="intro"][0]
print(s["ann"].head(25))
EOF
```

Result: the fetched text is not kept.

**Agent**

The NWB annotations match the paper's BORIS files exactly, so the labels are not swapped; my event filter must differ from the code's. Reading transitionExportV2.m.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n -i "iei\|anyBehavior\|strike\|removeIei\|interven\|assayLen\|duration" transitionExportV2.m | head -80
```

```
1:function [TransRed,TransRedZd,Trans,TransZd,tstampsFinal,behsFinal,dursFinal,nextTime,prevBeh,prevPrevBeh,ieiPrevBeh,boutStrings,boutTstamps,boutDurs,behsOverTrace,decays]...
2:    = transitionExportV2(theseMetadata,ii,assayName,behavior,preWin,postWin,zWin,singleOrTransition,behaviorTrans1,behaviorTrans2,fromWhich,interEventInterval,ieiType,durationRange,durType,calcCutoff,onOrOffset)
10:interventionVar = sprintf('%s_InterventionTimes',assayName);
11:intervTimes = theseMetadata.(interventionVar){ii};
19:dropPoint = behaviorString=="Strike" | behaviorString=="Defensive strike" | behaviorString=="Assay start" | behaviorString=="Start assay" | behaviorString=="Aggression receipt" | behaviorString=="Ejaculate";  % For a list of state events only, we'll drop all point events
58:    behavBool = behaviorString=="Strike" | behaviorString=="Defensive strike" | behaviorString=="Tussle";
78:    assayLength = 1200;
80:    assayLength = 1800;
82:theseTstampsAll = theseTstampsNoFilt(theseTstampsNoFilt<assayLength & theseTstampsNoFilt>=0);
84:% Filter out events scored during intervention
92:if ~isempty(theseTstamps) & interEventInterval & ~strcmp(behavior,"Random")  % If there are behavior times and an iei is indicated
93:    if ieiType == "thisBehavior"
95:        ieis = [addFirst; diff(theseTstamps)]; % Concatenate with list of ieis
96:        ieiBool = ieis>interEventInterval | ieis==0;  % Find where iei is greater than specified (or first event)
97:        theseTstampsIeiF = theseTstamps(ieiBool); % Filter
107:                    precedingDur = theseTstamps(kk) - behTstampsStatesOnly(thisIdx-1);  % ...calculate the duration of the no interaction
110:                    elseif precedingDur < interEventInterval  % If the duration of the no interaction is less than the specified iei...
118:        theseTstampsIeiF = theseTstamps;
119:        theseTstampsIeiF(idxToDrop) = [];
122:    theseTstampsIeiF = theseTstamps;
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 10,124p transitionExportV2.m
```

```
interventionVar = sprintf('%s_InterventionTimes',assayName);
intervTimes = theseMetadata.(interventionVar){ii};
redVar = sprintf('%s_Raw_Red_FullTrace',assayName');
redData = theseMetadata.(redVar){ii};
neuralDataVar = sprintf('%s_Raw_FullTrace',assayName);
neuralData = theseMetadata.(neuralDataVar){ii};
neuralTstampsVar = sprintf('%s_Raw_RelativeTstamps',assayName);
neuralTstamps = theseMetadata.(neuralTstampsVar){ii};

dropPoint = behaviorString=="Strike" | behaviorString=="Defensive strike" | behaviorString=="Assay start" | behaviorString=="Start assay" | behaviorString=="Aggression receipt" | behaviorString=="Ejaculate";  % For a list of state events only, we'll drop all point events
behaviorStatesOnly = behaviorString;  % Duplicate the behavior string so that point events can be dropped
behaviorStatesOnly(dropPoint) = [];  % Drop point events
behTstampsStatesOnly = behTstamps;
behTstampsStatesOnly(dropPoint) = [];  % Also drop the corresponding behavior time stamps

if strcmp(singleOrTransition,"transition")
    % Behavior transition: Get all behavior transition times
    beh1 = behaviorStatesOnly; % To get the transitions, look at all the first behaviors...
    beh1(end) = [];  % (remove the last)
    beh2 = behaviorStatesOnly;  % ...and the second behaviors...
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 12,125p f1.m
```

```
preWin = 2; % time before behavior onset to extract in seconds
postWin = 5; % time after behavior onset to extract in seconds
zWin = 2; % time from trace beginning with which to z score the signal. If zWin==preWin, the entire preWin period is used. If zWin<preWin, the time from trace beginning to zWin is used.
calcCutoff = 2; % time in seconds after behavior onset from which to calculate max, AUC, etc from the dF/F trace
assayName = "Intro"; % Indicate name of assay.
singleOrTransition = "single"; % Select "single" or "transition"
onOrOffset = "onset";

% For transitions (unused for single behavior)
behaviorTrans1 = [];
behaviorTrans2 = [];
fromWhich = [];   % If using onset of behavior 2, set interEventInterval to 0 (otherwise you will filter out all instances except those that occur immediately following assay start.)

% Filters
interEventInterval = 2; % Time in seconds for inter-event interval filter. Enter 0 for no filter.
ieiType = "anyBehavior"; % thisBehavior = filter for ieis between the specified behavior (eg sniff iei); anyBehavior = filter for ieis between any social time stamp (eg. filter out sniffs preceded by investigate)
durationRange = [0,inf];  % To filter behavior events to those of a certain length, enter a range here. Position 1 = minimum, position 2 = maximum, where entering inf will indicate no maximum (infinity).
durType = "First behavior";  % This is for behavior transitions. For example, collect time stamps of investigate->huddles of 5s or more
removeIeiTraces = "Yes"; % Select yes to remove any trace where something (e.g. a point event) occurs during the preWin period.
outliers = {'B1669';'V3974';'V4064';'V8546'};
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n -i "removeIei\|trapz\|max(\|zscore\|mean(\|std(\|outlier\|95\|isnan" makeLfData.m | head -40; sed -n 1,89p DataTransformModv2.m | grep -v "^\s*%" | head -70
```

```
1:function [lfData,lfDataMale,lfDataFemale] = makeLfData(theseMetadata,groups,groupIDs,outliers,assayName,behavior,preWin,postWin,zWin,singleOrTransition,behaviorTrans1,...
2:    behaviorTrans2,fromWhich,interEventInterval,ieiType,durationRange,durType,calcCutoff,onOrOffset,removeIeiTraces)
29:        if ismember(ID,outliers)
30:            warning(sprintf('%s has been excluded as an outlier.',thisTable.ID{jj}))
90:if removeIeiTraces=="Yes"
113:specFs = 95.3674;  % sampling rate
116:    lfData.('Max')(jj) = max(lfData.theseTransZd(jj,round(preWin*specFs):round((preWin+calcCutoff)*specFs)));
117:    lfData.('AUC')(jj) = trapz(lfData.theseTransZd(jj,round(preWin*specFs):round((preWin+calcCutoff)*specFs)));
123:lfData.('MaxRaw') = max(lfData.theseTransRaw(:,round(preWin*specFs):round((preWin+calcCutoff)*specFs)),[],2);
124:lfData.('AUCRaw') = trapz(lfData.theseTransRaw(:,round(preWin*specFs):round((preWin+calcCutoff)*specFs)),2);
143:lfData.('ProbInvAUC') = trapz((lfData.InvOverTraceFull(:,round(preWin*specFs):round((preWin+calcCutoff)*specFs))),2);
144:lfData.('ProbSniffAUC') = trapz((lfData.SniffOverTraceFull(:,round(preWin*specFs):round((preWin+calcCutoff)*specFs))),2);
145:lfData.('ProbHuddleAUC') = trapz((lfData.HuddleOverTraceFull(:,round(preWin*specFs):round((preWin+calcCutoff)*specFs))),2);
146:lfData.('ProbSocialAUC') = trapz((lfData.AnySocBehOverTraceFull(:,round(preWin*specFs):round((preWin+calcCutoff)*specFs))),2);
147:lfData.('ProbHuddleAUCall') = trapz((lfData.HuddleOverTraceFull(:,round(preWin*specFs):end)),2);
function [NormalityMeasures,NewTbl] = DataTransformModv2(tbl,metrics)

            
NewTbl = tbl;
for ii = 1:length(metrics) % For every metric
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 86,112p makeLfData.m
```

```
lfData.Group = categorical(lfData.Group,{'F WT','F MU','M WT','M MU'});
lfData.InitiatingBeh = categorical(lfData.InitiatingBeh,{'Investigate','Sniff','Huddle'});

% Remove any traces where an event occurs in the baseline z score period
if removeIeiTraces=="Yes"
    lfData(lfData.IeiPreviousBeh < preWin,:) = [];
end

% For partner-preferring and stranger-preferring analyses, label animals
lfData.('BondedComp')(:) = "WT";
lfData.BondedComp(lfData.Genotype=="MU") = "PPref";
lfData.BondedComp(ismember(lfData.Vole,["V5161","V5168",'V5457'])) = "SPref";
lfData.BondedComp = categorical(lfData.BondedComp,{'WT','PPref','SPref'});

% For cross-assay comparisons, label assay and assay color.
lfData.('Assay')(:) = assayName;
if strcmp(assayName,"Intro")
    lfData = addvars(lfData,cell2mat(repelem({[219, 172, 0]/256},height(lfData))'),'NewVariableNames','AssayColor');
elseif strcmp(assayName,"Timed Mating")
    lfData = addvars(lfData,cell2mat(repelem({[1, 148, 11]/256},height(lfData))'),'NewVariableNames','AssayColor');
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; . $TMPDIR/env/bin/activate; python - <<'EOF'
exec(open("/tmp/claude-1001/dev.py").read())
import statsmodels.formula.api as smf
it=sess("intro")
res={}
for lab in [V.AG, V.NONAG]:
    rows=[]
    for s in it:
        ev=V.touch_onsets(s,[lab])
        Z,pk,au,ok=V.traces(s, ev.start.values)
        m=s["meta"]
        rows+= [dict(vole=m["subject"],sex=m["sex"],geno=m["genotype"],peak=p,auc=a) for p,a in zip(pk,au)]
    df=pd.DataFrame(rows); d,nout=V.prepare(df); res[lab]=d
    print(lab, nout, d.groupby(["sex","geno"]).size().to_dict())
    print(d.peak_bc.describe())
    mm=smf.mixedlm("peak_bc ~ C(sex,Sum)*C(geno,Sum)", d, groups=d.vole).fit(reml=False)
    print(mm.summary())
    break
EOF
```

```
/tmp/claude-1001/env/lib/python3.13/site-packages/statsmodels/regression/mixed_linear_model.py:2384: ConvergenceWarning: Maximum Likelihood optimization failed to converge. Check mle_retvals
  rslt = super().fit(
<stdin>:15: ConvergenceWarning: Retrying MixedLM optimization with lbfgs
/tmp/claude-1001/env/lib/python3.13/site-packages/statsmodels/base/model.py:589: SingularMatrixWarning: Random effects covariance is singular
  return -self.score(params, *args) / nobs
/tmp/claude-1001/env/lib/python3.13/site-packages/statsmodels/regression/mixed_linear_model.py:2429: SingularMatrixWarning: The random effects covariance matrix is singular.
  scale = self.get_scale(fe_params, cov_re_unscaled, vcomp_unscaled)
<stdin>:15: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
<stdin>:15: SingularMatrixWarning: The random effects covariance matrix is singular.
<stdin>:15: ConvergenceWarning: The Hessian matrix at the estimated parameter values is not positive definite.
Sniff 11 {('F', 'MU'): 160, ('F', 'WT'): 270, ('M', 'MU'): 262, ('M', 'WT'): 219}
count    911.000000
mean       1.496902
std        0.188143
min        0.888406
25%        1.368436
50%        1.490661
75%        1.613431
max        2.059552
Name: peak_bc, dtype: float64
[... 17 more lines not kept]
```

**Agent**

statsmodels' MixedLM fails to converge on these data, so I'm replacing it with a small exact ML fit for the random-intercept model (a 1-D profile likelihood).

**Agent calls Bash**

```bash
cd entries/long-2026; . $TMPDIR/env/bin/activate; python - <<'EOF'
src=open("voles.py").read()
start=src.index("def lme(df, y, factors, group=\"vole\"):")
end=src.index("def pair_lme(")
new='''def _ri_fit(X, y, g):
    """ML fit of y = X b + u_g + e with a random intercept per group. Profiles the variance ratio
    gamma = var(u) / var(e) on a bounded 1-D search. Returns b, cov(b), sigma2, gamma."""
    from scipy.optimize import minimize_scalar
    groups = [np.flatnonzero(g == k) for k in np.unique(g)]
    N = len(y)
    sx = [X[i].sum(0) for i in groups]
    sy = [y[i].sum() for i in groups]
    XtX, Xty = X.T @ X, X.T @ y
    ns = np.array([len(i) for i in groups], float)

    def solve(gam):
        A, c = XtX.copy(), Xty.copy()
        for n, a, b in zip(ns, sx, sy):
            w = gam / (1 + n * gam)
            A -= w * np.outer(a, a)
            c -= w * a * b
        beta = np.linalg.solve(A, c)
        r = y - X @ beta
        rr = r @ r - sum(gam / (1 + n * gam) * r[i].sum() ** 2 for n, i in zip(ns, groups))
        s2 = rr / N
        nll = 0.5 * (N * np.log(2 * np.pi * s2) + np.log1p(ns * gam).sum() + N)
        return nll, beta, s2, A

    res = minimize_scalar(lambda lg: solve(np.exp(lg))[0], bounds=(-20, 8), method="bounded")
    gam = np.exp(res.x)
    if solve(0.0)[0] <= res.fun:
        gam = 0.0
    nll, beta, s2, A = solve(gam)
    return beta, s2 * np.linalg.inv(A), s2, gam


def lme(df, y, factors, group="vole"):
    """LME y ~ factors with all interactions (effects coding) + (1|vole), by ML. Returns a table
    of F tests per term (F = Wald chi2 / q, denominator df = N - p, MATLAB fitlme's residual
    method) and a dict with the fit."""
    import patsy
    rhs = "*".join(f"C({f}, Sum)" for f in factors)
    X = patsy.dmatrix(rhs, df, return_type="dataframe")
    beta, cov, s2, gam = _ri_fit(X.values, df[y].values.astype(float), df[group].values)
    n, p = X.shape
    rows = []
    di = X.design_info
    for term, sl in di.term_name_slices.items():
        if term == "Intercept":
            continue
        b, Vb = beta[sl], cov[sl, sl]
        q = len(b)
        F = float(b @ np.linalg.solve(Vb, b)) / q
        name = " x ".join(t.split(",")[0][2:] for t in term.split(":"))
        rows.append(dict(term=name, F=F, df1=q, df2=n - p, p=float(stats.f.sf(F, q, n - p))))
    return pd.DataFrame(rows), dict(beta=pd.Series(beta, X.columns), s2=s2, gamma=gam)


'''
open("voles.py","w").write(src[:start]+new+src[end:])
EOF
python - <<'EOF'
exec(open("/tmp/claude-1001/dev.py").read())
it=sess("intro")
for lab in [V.AG, V.NONAG]:
    rows=[]
    for s in it:
        ev=V.touch_onsets(s,[lab])
        Z,pk,au,ok=V.traces(s, ev.start.values)
        m=s["meta"]
        rows+= [dict(vole=m["subject"],sex=m["sex"],geno=m["genotype"],peak=p,auc=a) for p,a in zip(pk,au)]
    df=pd.DataFrame(rows); d,nout=V.prepare(df)
    print(lab, nout, d.groupby(["sex","geno"]).size().to_dict())
    d["cell"]=d.sex+d.geno
    for y in ["peak_bc","auc_bc"]:
        t,m=V.lme(d,y,["sex","geno"]); print(t.round(4).to_string())
        for a,b in [("FWT","FMU"),("MWT","MMU")]:
            r=V.pair_lme(d,y,"cell",a,b); print(y,a,b,round(r["p"],4), round(float(V.sidak(r["p"],4)),4), round(r["med_a"],3), round(r["med_b"],3))
EOF
```

```
Sniff 11 {('F', 'MU'): 160, ('F', 'WT'): 270, ('M', 'MU'): 262, ('M', 'WT'): 219}
         term       F  df1  df2       p
0         sex  0.8583    1  907  0.3545
1        geno  0.0577    1  907  0.8102
2  sex x geno  0.3759    1  907  0.5400
peak_bc FWT FMU 0.8101 0.9987 1.487 1.465
peak_bc MWT MMU 0.5072 0.941 1.508 1.488
         term       F  df1  df2       p
0         sex  0.1505    1  907  0.6982
1        geno  0.7706    1  907  0.3803
2  sex x geno  0.4985    1  907  0.4804
auc_bc FWT FMU 0.2994 0.7591 66.29 66.556
auc_bc MWT MMU 0.8956 0.9999 67.601 67.519
Investigate 6 {('F', 'MU'): 281, ('F', 'WT'): 395, ('M', 'MU'): 438, ('M', 'WT'): 367}
         term       F  df1   df2       p
0         sex  0.4660    1  1477  0.4950
1        geno  0.1468    1  1477  0.7016
2  sex x geno  1.0142    1  1477  0.3141
peak_bc FWT FMU 0.6742 0.9887 1.518 1.509
peak_bc MWT MMU 0.3006 0.7607 1.507 1.523
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; . $TMPDIR/env/bin/activate; python - <<'EOF'
exec(open("/tmp/claude-1001/dev.py").read())
it=sess("intro")
rows=[]; Zs={}
for s in it:
    ev=V.touch_onsets(s,[V.AG])
    Z,pk,au,ok=V.traces(s, ev.start.values)
    m=s["meta"]; k=m["sex"]+m["genotype"]
    Zs.setdefault(k,[]).append(Z)
    rows+= [dict(vole=m["subject"],cell=k,peak=p,auc=a) for p,a in zip(pk,au)]
df=pd.DataFrame(rows)
print(df.groupby("cell")[["peak","auc"]].agg(["mean","median"]).round(2))
pa=df.groupby(["cell","vole"])[["peak","auc"]].mean().round(2); print(pa.groupby("cell").mean())
for k,v in Zs.items():
    Z=np.vstack(v); idx=[0,190,250,381,500,667]; print(k, Z.mean(0)[idx].round(2))
EOF
```

```
peak           auc       
      mean median   mean median
cell                           
FMU   2.71   1.43  75.45 -30.01
FWT   2.34   1.64  19.80 -48.07
MMU   2.51   1.70  62.94   9.19
MWT   2.46   1.91  39.49   5.55
          peak         auc
cell                      
FMU   2.754444   92.757778
FWT   2.273750   14.545000
MMU   2.901111  119.251111
MWT   2.527273   55.630909
FMU [0.2  0.02 0.25 0.79 0.87 1.13]
MMU [0.09 0.01 0.32 0.12 0.36 0.64]
MWT [ 0.02 -0.02  0.08  0.47  0.28  0.37]
FWT [ 0.12 -0.11  0.    0.34  0.25  0.44]
```

**Agent**

The mean responses are weak, so I'm checking alignment. The annotations equal the BORIS media times exactly, so I need to see whether the video starts at time 0 on the photometry clock.

**Agent calls Bash**

```bash
cd entries/long-2026; . $TMPDIR/env/bin/activate; python - <<'EOF'
import voles as V, h5py, remfile, numpy as np
A=[a for a in V.list_assets() if a["path"].endswith(".nwb")]
A.sort(key=lambda a:a["path"])
for a in A[::25]:
    with h5py.File(remfile.File(V.s3_url(a["asset_id"])),"r") as h:
        ts=h["acquisition/behavior_video/timestamps"]
        t=ts[:]
        print(a["path"].split("/")[1][:40], t[:3].round(4), t[-1].round(2), len(t), np.diff(t).mean().round(5), list(ts.attrs.keys()))
EOF
```

```
sub-B1625_ses-20210601T090212_image.nwb [1.1349 1.1826 1.2344] 2118.12 41737 0.05072 ['interval', 'unit']
sub-B1669_ses-20210603T144054_image.nwb [0.8194 0.867  0.9232] 2127.85 42230 0.05037 ['interval', 'unit']
sub-V3583_ses-20190727T132526_image.nwb [0.6473 0.6957 0.7447] 3174.02 63003 0.05037 ['interval', 'unit']
sub-V3974_ses-20190928T183446_image.nwb [0.6604 0.707  0.7555] 11832.85 234896 0.05037 ['interval', 'unit']
sub-V4058_ses-20191005T173228_image.nwb [0.6898 0.7363 0.7859] 2026.58 40222 0.05037 ['interval', 'unit']
sub-V4494_ses-20191115T113427_image.nwb [0.619  0.6637 0.7161] 2263.51 44856 0.05045 ['interval', 'unit']
sub-V5456_ses-20200224T121344_image.nwb [0.7933 0.839  0.8915] 11894.2 235949 0.05041 ['interval', 'unit']
sub-V5673_ses-20200403T142035_image.nwb [0.9527 0.9971 1.0464] 3347.31 66205 0.05055 ['interval', 'unit']
sub-V6080_ses-20200616T114421_image.nwb [0.6439 0.6757 0.734 ] 2030.77 40015 0.05074 ['interval', 'unit']
sub-V8546_ses-20201118T092911_image.nwb [0.7732 0.8194 0.8708] 2191.95 43504 0.05037 ['interval', 'unit']
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/manolilab/Long_et_al_NatComms2026/b011f342c34af63369fa1fa9395b61f26fcecf2b/code/functions; for f in getInterpTimes.m getBehaviorTimesInterp.m getAssayStart.m; do curl -sL $B/$f | grep -v "^\s*$" | head -60; echo ----; done
```

```
function interpTimes = getInterpTimes(times,fps,frameTimes)
% getInterpTimes takes behavioral scoring times, the assumed constant frame
% rate, and the actual frame times from TDT and returns the TDT time at
% which the frame corresponding to the behavior was taken.  This function
% works on the principle that scoring times generated using an inaccurate
% constant frame rate actually provide information about the frame number
% corresponding to the behavior; the real time of that frame number can be
% looked up in the TDT outputs.
%
% INPUTS:
% - times: the times in s of behaviors as recorded by the scoring software
% - fps: the frame rate assumed by the video and scoring software
% - frameTimes: the timestamps generated by TDT corresponding to when
%      frames were recorded
%
% OUTPUTS:
% - interpTimes: a vector of 1xlength(times) giving the interpolated time
%      corresponding to each scored time
% Calculate the frame number, and round 
% Note Boris does not force score times to be on a frame
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; . $TMPDIR/env/bin/activate; python - <<'EOF'
src=open("voles.py").read()
src=src.replace('''                meta["dff_unit"] = _str(d["data"].attrs.get("unit", ""))
            meta["assay"] = ASSAYS[meta["assay_type"]]
            return dict(meta=meta, ann=ann, dff=dff, ts=ts)''','''                meta["dff_unit"] = _str(d["data"].attrs.get("unit", ""))
                vts = h["acquisition/behavior_video/timestamps"][:]
            meta["assay"] = ASSAYS[meta["assay_type"]]
            return dict(meta=meta, ann=to_photometry_clock(ann, vts), ann_raw=ann, dff=dff, ts=ts,
                        vts=vts)''')
src=src.replace('''def load_all(threads=8):''','''BORIS_FPS = 20.0


def media_to_clock(t, vts):
    """BORIS scores in media time at an assumed 20 frames per second. The paper's code
    (getInterpTimes.m) takes the frame number round(t * 20) and looks up that frame's TDT time
    (frameTimes(nrFrames), MATLAB indexing from 1, frame 0 set to 1). The same here."""
    n = np.round(np.asarray(t, float) * BORIS_FPS).astype(int)
    n = np.clip(n, 1, len(vts))
    return vts[n - 1]


def to_photometry_clock(ann, vts):
    a = ann.copy()
    a["start"] = media_to_clock(ann.start.values, vts)
    a["stop"] = media_to_clock(ann.stop.values, vts)
    return a


def load_all(threads=8):''')
open("voles.py","w").write(src)
EOF
time python -c "
import voles, pickle
S,A=voles.load_all(8)
pickle.dump(S, open('$TMPDIR/sessions.pkl','wb'))
"; date -u
```

```
real	12m1.709s
user	0m24.451s
sys	0m8.764s
Thu Dec 10 06:36:24 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/long-2026; . $TMPDIR/env/bin/activate; python - <<'EOF'
exec(open("/tmp/claude-1001/dev.py").read())
it=sess("intro")
for lab in [V.AG, V.NONAG]:
    rows=[]
    for s in it:
        ev=V.touch_onsets(s,[lab])
        Z,pk,au,ok=V.traces(s, ev.start.values)
        m=s["meta"]
        rows+= [dict(vole=m["subject"],sex=m["sex"],geno=m["genotype"],peak=p,auc=a) for p,a in zip(pk,au)]
    df=pd.DataFrame(rows); d,nout=V.prepare(df)
    print(lab, nout, d.groupby(["sex","geno"]).size().to_dict())
    d["cell"]=d.sex+d.geno
    print(d.groupby("cell")[["peak","auc"]].median().round(2).T)
    for y in ["peak_bc","auc_bc"]:
        t,m=V.lme(d,y,["sex","geno"]); print(t.round(4).to_string())
        for a,b in [("FWT","FMU"),("MWT","MMU")]:
            r=V.pair_lme(d,y,"cell",a,b); print(y,a,b,round(r["p"],4), round(float(V.sidak(r["p"],4)),4), round(r["med_a"],3), round(r["med_b"],3))
EOF
```

```
Sniff 10 {('F', 'MU'): 160, ('F', 'WT'): 268, ('M', 'MU'): 259, ('M', 'WT'): 219}
cell    FMU     FWT     MMU     MWT
peak   1.85    2.94    2.39    2.50
auc  -14.14  156.00  107.61  115.06
         term       F  df1  df2       p
0         sex  0.9280    1  902  0.3356
1        geno  1.6526    1  902  0.1989
2  sex x geno  5.7619    1  902  0.0166
peak_bc FWT FMU 0.021 0.0813 1.642 1.458
peak_bc MWT MMU 0.3841 0.8561 1.573 1.555
         term       F  df1  df2       p
0         sex  0.7952    1  902  0.3728
1        geno  1.3310    1  902  0.2489
2  sex x geno  7.7532    1  902  0.0055
auc_bc FWT FMU 0.0056 0.0224 64.521 59.954
auc_bc MWT MMU 0.2363 0.6599 63.452 63.256
Investigate 6 {('F', 'MU'): 276, ('F', 'WT'): 393, ('M', 'MU'): 437, ('M', 'WT'): 361}
cell    FMU    FWT    MMU    MWT
peak   2.43   2.62   2.34   2.25
auc   65.13  77.71  97.78  76.72
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n -E "^(1|None) \| [a-z] \||^[a-z] \|" supp1.txt | head -5; awk 'NR<=120' supp1.txt | cut -c1-260 | grep -v "^None | None | None | None | None | None | None | None" | head -90
```

```
4:1 | f | % of time engaged in social bouts | None | 2 way ANOVA | Sex x Genotype | n/a | F (1, 33) = 40.42 | P<0.0001 | Female | WT | Female | OxtR-/- | 0.0003 | 30.42046765 | 9.316666667 | 12.95 | 28.61962535 | Female | WT | Female | OxtR-/- | 7.962 to 30.81
8:g | % of time engaged in non-AG sniff | Log(y) | 2 way ANOVA | Sex x Genotype | n/a | F (1, 33) = 13.62 | P=0.0008 | Transformation applied due to failure of the assumption of normality of residuals by the D'Agostino-Pearson omnibus (K2) test. Passed after transformation. | Female | WT | Female | OxtR-/- | 0.0259 | 7.378300675 | 2.41983333 | 3.20433333 | 5.17777778 | Female | WT | Female | OxtR-/- | Transformed values: 0.03910 to 0.8065
12:h | % of time engaged in AG sniff | Rank transform | 2 way ANOVA | Sex x Genotype | n/a | F (1, 33) = 28.05 | P<0.0001 | Transformation applied due to failure of the assumption of normality of residuals by the D'Agostino-Pearson omnibus (K2) test.  Passed with rank transformation. | Female | WT | Female | OxtR-/- | 0.0003 | 7.29838889 | 2.572 | 1.90083333 | 4.488 | Female | WT | Female | OxtR-/- | Transformed values: 7.265 to 27.35
16:i | % of time engaged in side-by-side contact | Log(y) | 2 way ANOVA | Sex x Genotype | n/a | F (1, 33) = 21.58 | P<0.0001 | Transformation applied due to failure of the assumption of normality of residuals by the D'Agostino-Pearson omnibus (K2) test. Passed after transformation. | Female | WT | Female | OxtR-/- | 0.0015 | 7.45661111 | 0.24627778 | 6.45083333 | 13.6979097 | Female | WT | Female | OxtR-/- | Transformed values: 0.3393 to 1.693
20:j | % of social contact spent in non-AG sniff, AG sniff, or side-by-side contact | None | Linear mixed effects model | Sex | Vole | 1.334e-31 | 1 | The 3 way interaction was followed up with separate 2-way RM ANOVAs to test whether there was a Genotype x Behavior interaction in each sex.  | Female Genotype x Behavior | 0.073209 | 0.1411
== Figure 1
Figure | Panel | Dependent Variable | Transformation a
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; cat >> voles.py <<'EOF'


# ----------------------------------------------------------------------------------------------
# Tables and behavior statistics

def neural_rows(sessions, onsets, **labels):
    """Run `onsets(s)` (a frame with column t and optional label columns) on each session and
    return one row per kept trace with vole, sex, genotype, peak, auc and the label columns."""
    rows, Zs = [], []
    for s in sessions:
        ev = onsets(s)
        if len(ev) == 0:
            continue
        Z, pk, au, ok = traces(s, ev.t.values)
        ev = ev[ok].reset_index(drop=True)
        m = s["meta"]
        d = ev.drop(columns="t").assign(vole=m["subject"], sex=m["sex"], geno=m["genotype"],
                                        peak=pk, auc=au, **labels)
        rows.append(d)
        Zs.append(Z)
    return pd.concat(rows, ignore_index=True), (np.vstack(Zs) if Zs else np.zeros((0, len(TRACE_T))))


def onsets_of(labels, require_clear=True):
    def f(s):
        ev = touch_onsets(s, labels, require_clear)
        return pd.DataFrame({"t": ev.start.values, "beh": ev.label.values})
    return f


def anova2(df, y, a, b):
    """Two-way ANOVA with interaction, type III sums of squares with effects coding (Prism's
    choice for unbalanced designs)."""
    import statsmodels.formula.api as smf
    from statsmodels.stats.anova import anova_lm
    m = smf.ols(f"{y} ~ C({a}, Sum)*C({b}, Sum)", df).fit()
    t = anova_lm(m, typ=3).drop(index="Intercept")
    t.index = [i.replace("C(", "").replace(", Sum)", "").replace(":", " x ") for i in t.index]
    return t, m


def posthoc_pooled(df, y, cell, pairs, mse, dfres):
    """Sidak post hoc tests between cell means with the pooled ANOVA error (Prism's Sidak
    multiple comparisons after a two-way ANOVA)."""
    rows = []
    for a, b in pairs:
        xa, xb = df.loc[df[cell] == a, y], df.loc[df[cell] == b, y]
        se = np.sqrt(mse * (1 / len(xa) + 1 / len(xb)))
        t = (xa.mean() - xb.mean()) / se
        p = 2 * stats.t.sf(abs(t), dfres)
        rows.append(dict(a=a, b=b, diff=xa.mean() - xb.mean(), t=t, p=p))
    r = pd.DataFrame(rows)
    r["p_sidak"] = sidak(r.p, len(pairs))
    return r


def rm_anova_2x2(wide, between, w1, w2):
    """Two-way repeated measures ANOVA, one between factor and a within factor of two levels
    (columns w1 and w2 of `wide`). Uses the identity that with two within levels the within main
    effect and the interaction are the tests on the per-animal difference. Returns F and p for
    the between factor, the within factor and the interaction."""
    d = wide[w1] - wide[w2]
    s = (wide[w1] + wide[w2]) / 2
    g = wide[between].values
    levels = np.unique(g)
    k, n = len(levels), len(d)
    # interaction: one-way ANOVA of the differences across groups
    Fi = stats.f_oneway(*[d[g == l] for l in levels])
    # within main effect: unweighted mean of group means of d against 0, with the pooled error
    means = np.array([d[g == l].mean() for l in levels])
    ns = np.array([(g == l).sum() for l in levels])
    sse = sum(((d[g == l] - d[g == l].mean()) ** 2).sum() for l in levels)
    mse = sse / (n - k)
    est = means.mean()
    se = np.sqrt(mse * (1 / ns).sum() / k ** 2)
    Fw = (est / se) ** 2
    Fb = stats.f_oneway(*[s[g == l] for l in levels])
    return pd.DataFrame([
        dict(term=between, F=Fb.statistic, df1=k - 1, df2=n - k, p=Fb.pvalue),
        dict(term="within", F=Fw, df1=1, df2=n - k, p=stats.f.sf(Fw, 1, n - k)),
        dict(term=f"{between} x within", F=Fi.statistic, df1=k - 1, df2=n - k, p=Fi.pvalue)])


def genpoisson(df, formula):
    """Generalized Poisson GLM (statsmodels GeneralizedPoisson, p=1). Returns the fit."""
    import statsmodels.formula.api as smf
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return smf.genpoisson(formula, df, p=1).fit(disp=0, maxiter=500)


def markov(s, t_len=1800.0):
    """Transition probabilities between no interaction, non-AG sniff, AG sniff and side-by-side
    contact in the introduction (Methods, Markov chains; makeMarkov.m as the claims file gives
    it): intervention, markers and point events removed, other states dropped, self transitions
    set to zero, rows normalised."""
    t0, t1 = window(s)
    a = s["ann"]
    a = a[(a.start >= t0) & (a.start < t1)]
    states = ["No interaction", NONAG, AG, SBS]
    seq = [l for l in a.label if l in states]
    M = np.zeros((4, 4))
    for x, y in zip(seq[:-1], seq[1:]):
        M[states.index(x), states.index(y)] += 1
    np.fill_diagonal(M, 0)
    rs = M.sum(1, keepdims=True)
    return np.divide(M, rs, out=np.full_like(M, np.nan), where=rs > 0)
EOF
. $TMPDIR/env/bin/activate; python -c "import voles"
```

```
(Bash completed with no output)
```

**Agent**

Writing the notebook cells for the introduction claims now, to test against the cached data.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/nb; cat > $TMPDIR/nb/c01_setup.py <<'EOF'
## code setup
import zlib, time, resource, warnings
import numpy as np, pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
import voles as V
warnings.filterwarnings("ignore")
pd.set_option("display.width", 200)
PAPER = "long-2026"
def rng_for(claim, k=0, extra=0):
    return np.random.default_rng(zlib.crc32(f"{PAPER}/{claim}".encode()) + k + extra)
SEEDS_EXTRA = [0, 1000, 2000, 3000, 4000]
## code load
t_start = time.time()
S_all, assets = V.load_all(threads=8)
S, dropped = V.drop_duplicates(S_all)
T = V.session_table(S)
print(f"{len(S_all)} NWB files streamed from DANDI:{V.DANDISET}/{V.VERSION} in {time.time()-t_start:.0f} s; "
      f"{len(dropped)} duplicate copies set aside, {len(S)} sessions kept")
def sess(assay, included=True):
    return [s for s in S if s["meta"]["assay"] == assay and (not included or V.included(s["meta"]["subject"], assay))]
EOF
cat > $TMPDIR/nb/c02_sanity.py <<'EOF'
## code sanity
subj = T.drop_duplicates("subject")
print("Subjects by sex and genotype (subject metadata):"); print(pd.crosstab(subj.sex, subj.genotype))
print("\nSessions by assay, sex and genotype (all kept files):"); print(pd.crosstab(T.assay, [T.sex, T.genotype]))
inc = T[[V.included(r.subject, r.assay) if r.assay in V.EXCLUDED else False for r in T.itertuples()]]
print("\nSessions entering the paper's analyses (Supplementary File 1, 'Voles utilized'):")
print(pd.crosstab(inc.assay, [inc.sex, inc.genotype]))
print("\nexclude_flag set in any file:", T.exclude_flag.any())
print("assay durations in metadata (s):", sorted(T.duration.unique()))
dt = np.array([np.diff(s["ts"]).mean() for s in S]); dts = np.array([np.diff(s["ts"]).std() for s in S])
print(f"dFF sampling interval: {dt.min():.7f} to {dt.max():.7f} s ({1/dt.mean():.4f} Hz), within-file SD at most {dts.max():.2e} s")
raw = np.array([s["meta"]["raw_rate"] for s in S]); print("raw photoreceiver rate (Hz):", np.unique(raw))
x = np.concatenate([s["dff"][::50] for s in S]); print(f"dFF values (every 50th sample): 1st-99th percentile {np.percentile(x,1):.3f} to {np.percentile(x,99):.3f}, unit '{S[0]['meta']['dff_unit']}' (a fraction)")
vfr = np.array([np.median(np.diff(s["vts"])) for s in S]); print(f"video frame interval on the photometry clock: {vfr.min():.4f} to {vfr.max():.4f} s (median {np.median(vfr):.4f}; nominal 0.05)")
v0 = np.array([s["vts"][0] for s in S]); print(f"first video frame at {v0.min():.2f} to {v0.max():.2f} s on the photometry clock")
labs = pd.concat([s["ann"].assign(assay=s["meta"]["assay"]) for s in S]).groupby(["assay","label"]).size()
print("\nAnnotation labels per assay:"); print(labs.unstack(0).fillna(0).astype(int).to_string())
missing_start = [s["meta"]["path"] for s in S if not s["ann"].label.isin(["Start assay","Assay start"]).any()]
print("files without an assay start marker:", missing_start)
ppt_sides = T[T.assay=="ppt"].partner_chamber.value_counts(); print("PPT partner chamber:", ppt_sides.to_dict())
EOF
cat > $TMPDIR/nb/c03_findings.py <<'EOF'
## code finding-duplicates
for a, b in dropped:
    sa = next(s for s in S_all if s["meta"]["path"] == a); sb = next(s for s in S_all if s["meta"]["path"] == b)
    same_dff = len(sa["dff"]) == len(sb["dff"]) and np.array_equal(sa["dff"], sb["dff"])
    print(f"{a.split('/')[1]} / {b.split('/')[1].split('_obj-')[1]}: assay {sa['meta']['assay_type']}, "
          f"annotations identical {sa['ann_raw'].equals(sb['ann_raw'])}, dFF identical {same_dff} "
          f"(lengths {len(sa['dff'])} and {len(sb['dff'])}), raw samples {sa['meta']['raw_n']} and {sb['meta']['raw_n']}")
## code finding-clock
# The annotations are BORIS media times at an assumed 20 frames/s; the video frames are timestamped
# on the photometry clock at about 19.85 frames/s. Difference between an annotation taken as a
# session time and the time of its frame (the paper's getInterpTimes.m), at the last annotation:
rows = []
for s in S:
    a = s["ann_raw"]; t = a.start.max()
    rows.append(dict(path=s["meta"]["path"].split("/")[1], assay=s["meta"]["assay"], last_annotation_s=t,
                     frame_time_s=V.media_to_clock([t], s["vts"])[0]))
d = pd.DataFrame(rows); d["offset_s"] = d.frame_time_s - d.last_annotation_s
print(d.groupby("assay").offset_s.describe()[["count","min","50%","max"]].round(2))
# Effect on the AG sniff response of WT females in the introduction (mean z from 0 to 2 s):
for name, key in [("annotation times as stored", "ann_raw"), ("converted to frame times", "ann")]:
    vals = []
    for s in [s for s in S if s["meta"]["assay"]=="intro" and s["meta"]["sex"]=="F" and s["meta"]["genotype"]=="WT"]:
        ev = V.touch_onsets(s, [V.AG], ann=s[key])
        Z, pk, au, ok = V.traces(s, ev.start.values)
        if len(Z): vals.append(Z[:, (V.TRACE_T >= 0) & (V.TRACE_T <= 2)].mean())
    print(f"{name}: mean z 0-2 s over WT female sessions = {np.mean(vals):.3f}")
EOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/c04_intro.py <<'EOF'
## code clockcheck
# Clock check: response at AG sniff and non-AG sniff onsets of the introduction against the same
# onsets shifted by 20 to 60 s (per session, mean z from 0 to 2 s), with frame times.
true_v, shift_v = [], []
r = np.random.default_rng(zlib.crc32(b"long-2026/clock-check"))
for s in sess("intro"):
    ev = V.touch_onsets(s, [V.AG, V.NONAG])
    if len(ev) < 5: continue
    Z, *_ = V.traces(s, ev.start.values)
    Zs, *_ = V.traces(s, ev.start.values + r.uniform(20, 60, len(ev)))
    w = (V.TRACE_T >= 0) & (V.TRACE_T <= 2)
    true_v.append(Z[:, w].mean()); shift_v.append(Zs[:, w].mean())
true_v, shift_v = np.array(true_v), np.array(shift_v)
print(f"{len(true_v)} sessions: mean z true {true_v.mean():.3f}, shifted {shift_v.mean():.3f}; true > shifted in "
      f"{(true_v > shift_v).sum()} of {len(true_v)}; Wilcoxon p = {stats.wilcoxon(true_v, shift_v).pvalue:.2g}")
## code claim:dataset-groups-link
intro = sess("intro")
IB = pd.DataFrame([dict(vole=s["meta"]["subject"], sex=s["meta"]["sex"], geno=s["meta"]["genotype"],
                        **V.dyadic_behavior(s)) for s in intro])
IB["cell"] = IB.sex + IB.geno
print("Introduction voles in the dataset after the paper's exclusions:"); print(IB.groupby(["sex","geno"]).size())
print("Introduction files in the dataset before exclusions:", T[T.assay=="intro"].groupby(["sex","genotype"]).size().to_dict())
AGt, AGZ = V.neural_rows(intro, V.onsets_of([V.AG]))
AGt["cell"] = AGt.sex + AGt.geno
AGd, AG_out = V.prepare(AGt)
paper_n = {"FWT": 393, "FMU": 272, "MWT": 358, "MMU": 435}
paper_n_swapped = {"FWT": 269, "FMU": 160, "MWT": 219, "MMU": 257}
NAt, NAZ = V.neural_rows(intro, V.onsets_of([V.NONAG])); NAt["cell"] = NAt.sex + NAt.geno
NAd, NA_out = V.prepare(NAt)
cmp = pd.DataFrame({"AG sniff traces": AGd.cell.value_counts(), "legend 1n": pd.Series(paper_n),
                    "non-AG sniff traces": NAd.cell.value_counts(), "legend 1q": pd.Series(paper_n_swapped)})
cmp["AG vs legend 1n (%)"] = 100 * (cmp["AG sniff traces"] / cmp["legend 1n"] - 1)
cmp["AG vs legend 1q (%)"] = 100 * (cmp["AG sniff traces"] / cmp["legend 1q"] - 1)
cmp["non-AG vs legend 1n (%)"] = 100 * (cmp["non-AG sniff traces"] / cmp["legend 1n"] - 1)
print(cmp.round(1)); print(f"AG traces total {len(AGd)} ({AG_out} outliers removed); non-AG {len(NAd)} ({NA_out} removed)")
print("Paper's F denominator df: 901 for Fig. 1o (N = 905 with 4 fixed effects), 1454 for Fig. 1r (N = 1458)")
print("Per-group medians of percent time in social bouts (Supplementary File 1 prints FWT 30.4, FMU 9.3, MWT 12.95, MMU 28.6):")
print(IB.groupby("cell").social_pct.median().round(2))
## code claim:fig1f-social-time-sex-by-genotype
pairs = [("FWT","FMU"), ("FWT","MWT"), ("FMU","MMU"), ("MWT","MMU")]
def behav_2way(df, col, label):
    out = {}
    for reading, f in [("raw", lambda x: x), ("log", lambda x: np.log10(x + (1e-3 if (x <= 0).any() else 0))),
                       ("rank", lambda x: x.rank())]:
        d = df.assign(y=f(df[col]))
        t, m = V.anova2(d, "y", "sex", "geno")
        ph = V.posthoc_pooled(d, "y", "cell", pairs, m.mse_resid, m.df_resid)
        out[reading] = (t, ph)
        print(f"--- {label}, {reading}: interaction F({t.loc['sex x geno','df']:.0f},{m.df_resid:.0f}) = "
              f"{t.loc['sex x geno','F']:.2f}, p = {t.loc['sex x geno','PR(>F)']:.2g}")
        print(ph[["a","b","diff","p","p_sidak"]].round(4).to_string(index=False))
    return out
print(IB.groupby("cell").social_pct.agg(["count","mean","median","min","max"]).round(2))
mad_flag = IB.groupby("sex").social_pct.transform(lambda x: V.mad_outlier(x.values))
print("3 scaled MAD outliers among the included voles on percent social time:", IB.vole[V.mad_outlier(IB.social_pct.values)].tolist())
F1F = behav_2way(IB, "social_pct", "percent time in social bouts")
## code claim:fig1g-i-behaviors-sex-by-genotype
F1G = {}
for lab, name in [(V.NONAG, "non-AG sniff"), (V.AG, "AG sniff"), (V.SBS, "side-by-side")]:
    print(IB.groupby("cell")[f"{lab}_pct"].median().round(2).to_dict())
    F1G[lab] = behav_2way(IB, f"{lab}_pct", f"percent time {name}")
## code claim:fig1j-contact-breakdown
L = IB.melt(id_vars=["vole","sex","geno","cell"], value_vars=[f"{l}_share" for l in V.SOCIAL], var_name="beh", value_name="share")
print(L.groupby(["cell","beh"]).share.mean().unstack().round(1))
for reading in ["raw", "boxcox"]:
    d = L.copy()
    d["y"] = d.share if reading == "raw" else V.boxcox_shift(d.share)[0]
    t, _ = V.lme(d, "y", ["sex","geno","beh"])
    print(f"--- {reading}"); print(t.round(4).to_string(index=False))
## code claim:fig1k-bout-initiation-no-interaction
L = IB.melt(id_vars=["vole","sex","geno","cell"], value_vars=[f"{l}_init" for l in V.SOCIAL], var_name="beh", value_name="init")
print(L.groupby(["cell","beh"]).init.mean().unstack().round(1))
t, fit = V.lme(L, "init", ["sex","geno","beh"]); print(t.round(4).to_string(index=False))
EOF
cat > $TMPDIR/runcells.py <<'EOF'
import sys, re, time
sys.path.insert(0, "entries/long-2026")
files = sys.argv[1:]
src = open("/tmp/claude-1001/nb/c01_setup.py").read()
src = src.replace("S_all, assets = V.load_all(threads=8)", "import pickle; S_all = pickle.load(open('/tmp/claude-1001/sessions.pkl','rb')); assets=None")
g = {}
exec(compile(src, "setup", "exec"), g)
for f in files:
    code = open(f).read()
    for block in re.split(r"^## ", code, flags=re.M):
        if not block.strip(): continue
        head, body = block.split("\n", 1)
        if not head.startswith("code"): continue
        t = time.time(); print(f"\n===== {head}")
        exec(compile(body, head, "exec"), g)
        print(f"[{time.time()-t:.1f} s]")
EOF
cd $TMPDIR; . env/bin/activate; python runcells.py nb/c03_findings.py nb/c04_intro.py 2>&1 | tail -150
```

```
Introduction files in the dataset before exclusions: {('F', 'MU'): 11, ('F', 'WT'): 8, ('M', 'MU'): 11, ('M', 'WT'): 11}
     AG sniff traces  ...  non-AG vs legend 1n (%)
FMU              160  ...                      1.5
FWT              268  ...                      0.0
MMU              259  ...                      0.5
MWT              219  ...                      0.8

[4 rows x 7 columns]
AG traces total 906 (10 outliers removed); non-AG 1467 (6 removed)
Paper's F denominator df: 901 for Fig. 1o (N = 905 with 4 fixed effects), 1454 for Fig. 1r (N = 1458)
Per-group medians of percent time in social bouts (Supplementary File 1 prints FWT 30.4, FMU 9.3, MWT 12.95, MMU 28.6):
cell
FMU     9.90
FWT    28.59
MMU    28.09
MWT    13.19
Name: social_pct, dtype: float64
[1.2 s]

===== code claim:fig1f-social-time-sex-by-genotype
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/c05_intro2.py <<'EOF'
## code claim:fig1m-markov-ag-to-side-by-side
states = ["No interaction", "non-AG sniff", "AG sniff", "side-by-side"]
MK = np.array([V.markov(s) for s in intro])
cells = IB.cell.values
def inter_F(Y, lab):
    """Two-way ANOVA (type III) F of the sex x genotype interaction for each column of Y, labels
    in lab (cell names FWT, FMU, MWT, MMU). Vectorised over columns."""
    ms, ns, sse = {}, {}, 0
    for c in ["FWT","FMU","MWT","MMU"]:
        y = Y[lab == c]; ms[c] = y.mean(0); ns[c] = len(y); sse = sse + ((y - ms[c]) ** 2).sum(0)
    con = ms["FWT"] - ms["FMU"] - ms["MWT"] + ms["MMU"]
    ss = con ** 2 / sum(1 / n for n in ns.values())
    return ss / (sse / (len(lab) - 4))
Y = MK.reshape(len(MK), 16)
ok = ~np.isnan(Y).any(0) & (np.nanstd(Y, 0) > 0)
print("animals with a row of no transitions (NaN):", int(np.isnan(Y).any(1).sum()))
Yf = np.nan_to_num(Y)
def markov_perm(seed_extra):
    r = rng_for("fig1m-markov-ag-to-side-by-side", extra=seed_extra)
    obs = inter_F(Yf, cells)
    null = np.array([inter_F(Yf, r.permutation(cells)) for _ in range(10000)])
    p = ((null >= obs - 1e-12).sum(0)) / 10000
    return obs, p
obs, p = markov_perm(0)
idx = [i for i in range(16) if i // 4 != i % 4]
m = int(sum(p[i] > 0 for i in idx))
tab = pd.DataFrame([dict(transition=f"{states[i//4]} -> {states[i%4]}", F=obs[i], p_perm=p[i], p_sidak=V.sidak(p[i], m)) for i in idx])
print(tab.round(4).to_string(index=False)); print("Sidak over", m, "transitions with nonzero p")
k = states.index("AG sniff") * 4 + states.index("side-by-side")
print("Mean AG sniff -> side-by-side probability by group:", pd.Series(Yf[:, k]).groupby(cells).mean().round(3).to_dict())
ph = []
for a, b in [("FWT","FMU"), ("FWT","MWT"), ("FMU","MMU"), ("MWT","MMU")]:
    t = stats.ttest_ind(Yf[cells == a, k], Yf[cells == b, k]); ph.append(dict(a=a, b=b, t=t.statistic, p=t.pvalue))
ph = pd.DataFrame(ph); ph["p_sidak"] = V.sidak(ph.p, 4); print(ph.round(4).to_string(index=False))
seed_p = [V.sidak(markov_perm(e)[1][k], m) for e in SEEDS_EXTRA[1:]]
print("AG sniff -> side-by-side corrected permutation p over the other four seeds:", np.round(seed_p, 4))
## code claim:fig1n-p-ag-sniff-female-activity-lower
def neural_2x2(d, a="sex", b="geno", cellpairs=(("FWT","FMU"), ("MWT","MMU"), ("FWT","MWT"), ("FMU","MMU")), m=4):
    out = {}
    for y in ["peak_bc", "auc_bc"]:
        t, _ = V.lme(d, y, [a, b])
        ph = pd.DataFrame([V.pair_lme(d, y, "cell", x, z) for x, z in cellpairs]); ph["p_sidak"] = V.sidak(ph.p, m)
        print(f"--- {y}"); print(t.round(4).to_string(index=False)); print(ph[["a","b","n_a","n_b","med_a","med_b","p","p_sidak"]].round(4).to_string(index=False))
        out[y] = (t, ph)
    return out
print(AGd.groupby("cell")[["peak","auc"]].agg(["count","median","min","max"]).round(2))
N1 = neural_2x2(AGd)
print("Per-animal mean AUC (Box-Cox) by group:"); print(AGd.groupby(["cell","vole"]).auc_bc.mean().groupby("cell").agg(["count","mean"]).round(2))
## code claim:fig1q-s-non-ag-sniff-no-difference
print(NAd.groupby("cell")[["peak","auc"]].agg(["count","median"]).round(2))
N2 = neural_2x2(NAd)
## code claim:fig1-side-by-side-bouts-no-difference
SBt, SBZ = V.neural_rows(intro, V.onsets_of([V.SBS])); SBt["cell"] = SBt.sex + SBt.geno
SBd, SB_out = V.prepare(SBt); print(SBd.groupby("cell")[["peak","auc"]].agg(["count","median"]).round(2), "outliers", SB_out)
N3 = neural_2x2(SBd)
## code claim:supp4e-k-mutant-males-no-strikes
M = IB[IB.sex == "M"].copy()
print(M.groupby("geno").Strike_n.describe()); print("MU males with any strike:", int((M[M.geno=="MU"].Strike_n > 0).sum()), "of", int((M.geno=="MU").sum()),
      "; WT males with any strike:", int((M[M.geno=="WT"].Strike_n > 0).sum()), "of", int((M.geno=="WT").sum()))
M["mu"] = (M.geno == "MU").astype(int)
try:
    gp = V.genpoisson(M, "Strike_n ~ mu"); print(f"(a) generalized Poisson GLM, genotype: z = {gp.tvalues['mu']:.2f}, p = {gp.pvalues['mu']:.3g}, converged {gp.mle_retvals['converged']}")
except Exception as e:
    print("(a) generalized Poisson GLM failed:", repr(e))
k_wt, n_wt = int((M[M.geno=="WT"].Strike_n > 0).sum()), int((M.geno=="WT").sum()); k_mu, n_mu = int((M[M.geno=="MU"].Strike_n > 0).sum()), int((M.geno=="MU").sum())
bt = stats.binomtest(k_mu, n_mu, k_wt / n_wt); print(f"(b) binomial test of the MU proportion {k_mu}/{n_mu} against the WT proportion {k_wt}/{n_wt}: p = {bt.pvalue:.3g}")
fe = stats.fisher_exact([[k_wt, n_wt-k_wt], [k_mu, n_mu-k_mu]]); print(f"variant, Fisher exact test: p = {fe.pvalue:.3g}")
## code claim:survival-auc-predicts-latency-wt-males
from statsmodels.duration.hazard_regression import PHReg
def bout_table(s, first_labels):
    t0, t1 = V.window(s)
    a = V.clip_events(s["ann"], t0, t1)
    ev = V.behavior_events(a).rename(columns={"label": "beh"})
    b = V.social_bouts(ev)
    b = b[~V.in_intervention(s["ann"], b.start.values)].reset_index(drop=True)
    b["next"] = list(b.start.values[1:]) + [np.nan]
    b = b[b["first"].isin(first_labels)].copy()
    Z, pk, au, ok = V.traces(s, b.start.values)
    b = b[ok].assign(peak=pk, auc=au, vole=s["meta"]["subject"], sex=s["meta"]["sex"], geno=s["meta"]["genotype"], t1=t1)
    return b
SURV = {}
for sniff_name, labs in [("(a) AG sniff", [V.AG]), ("(b) AG or non-AG sniff", [V.AG, V.NONAG])]:
    bt_ = pd.concat([bout_table(s, labs) for s in intro], ignore_index=True)
    bt_["peak_bc"], _ = V.boxcox_shift(bt_.peak); bt_["auc_bc"], _ = V.boxcox_shift(bt_.auc)
    bt_ = bt_[~(V.mad_outlier(bt_.peak_bc.values) & V.mad_outlier(bt_.auc_bc.values))].copy()
    bt_["event"] = bt_.next.notna().astype(int)
    for lat_name, ref in [("(i) onset to next onset", "start"), ("(ii) end to next onset", "stop")]:
        bt_["lat"] = np.where(bt_.event == 1, bt_.next, bt_.t1) - bt_[ref]
        d = bt_[bt_.lat > 0].copy(); d["f"] = (d.sex == "F").astype(float) - 0.5; d["mu"] = (d.geno == "MU").astype(float) - 0.5
        d["x"] = (d.auc_bc - d.auc_bc.mean()) / d.auc_bc.std()
        X = np.column_stack([d.x, d.x*d.f, d.x*d.mu, d.x*d.f*d.mu])
        r3 = PHReg(d.lat.values, X, status=d.event.values, strata=d.vole.values).fit()
        line = f"{sniff_name}, {lat_name}: n = {len(d)}; sex x genotype x AUC z = {r3.tvalues[3]:.2f}, p = {r3.pvalues[3]:.3g}"
        res = {"3way_p": r3.pvalues[3]}
        for g in ["WT", "MU"]:
            dm = d[(d.sex == "M") & (d.geno == g)]
            rg = PHReg(dm.lat.values, dm[["x"]].values, status=dm.event.values, strata=dm.vole.values).fit()
            res[g] = (np.exp(rg.params[0]), rg.pvalues[0], float(V.sidak(rg.pvalues[0], 2)))
            line += f"; male {g} AUC HR = {res[g][0]:.3f}, p = {rg.pvalues[0]:.3g} (Sidak {res[g][2]:.3g})"
        dm = d[d.sex == "M"]; Xm = np.column_stack([dm.x, dm.x*dm.mu]); rm_ = PHReg(dm.lat.values, Xm, status=dm.event.values, strata=dm.vole.values).fit()
        line += f"; males genotype x AUC p = {rm_.pvalues[1]:.3g}"
        df_ = d[d.sex == "F"]; rf = PHReg(df_.lat.values, np.column_stack([df_.x, df_.x*df_.mu]), status=df_.event.values, strata=df_.vole.values).fit()
        line += f"; females genotype x AUC p = {rf.pvalues[1]:.3g}, AUC p = {rf.pvalues[0]:.3g}"
        print(line); SURV[(sniff_name, lat_name)] = res
EOF
cd $TMPDIR; . env/bin/activate; python runcells.py nb/c04_intro.py nb/c05_intro2.py 2>&1 | sed -n '/fig1m/,$p' | tail -120
```

```
FWT MWT  2.3763 0.0295   0.1129
FMU MMU -2.9595 0.0092   0.0364
MWT MMU -1.2914 0.2129   0.6162
AG sniff -> side-by-side corrected permutation p over the other four seeds: [0.0155 0.0096 0.0096 0.0096]
[4.4 s]

===== code claim:fig1n-p-ag-sniff-female-activity-lower
      peak                       auc                          
     count median   min    max count  median      min      max
cell                                                          
FMU    160   1.85 -1.57  16.55   160  -14.14 -1097.89  1484.60
FWT    268   2.94 -1.86  15.52   268  156.00  -953.61  1820.22
MMU    259   2.39 -1.85  16.58   259  107.61  -844.89  2050.53
MWT    219   2.50 -1.24  13.22   219  115.06 -1023.10  1294.30
--- peak_bc
      term      F  df1  df2      p
       sex 0.9280    1  902 0.3356
      geno 1.6526    1  902 0.1989
sex x geno 5.7619    1  902 0.0166
  a   b  n_a  n_b  med_a  med_b      p  p_sidak
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; python - <<'EOF'
src=open("voles.py").read()
src=src.replace('''    import statsmodels.formula.api as smf
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return smf.genpoisson(formula, df, p=1).fit(disp=0, maxiter=500)''','''    from statsmodels.discrete.discrete_model import GeneralizedPoisson
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return GeneralizedPoisson.from_formula(formula, df, p=1).fit(disp=0, maxiter=500)''')
open("voles.py","w").write(src)
EOF
grep -n "S5\|^S6\|S7 \|S8 \|S9 \|S11" $TMPDIR/supp1.txt | head; sed -n '/^== Figure S5/,/^== Figure S9/p' $TMPDIR/supp1.txt | cut -c1-230 | head -120
```

```
265:== Figure S5
268:S5 | b | % of assay spent non-AG sniffing | None | LME | Genotype | Vole | F (1, 19) = 0.9512 | 0.3417 | WT | Intro | MU | Intro | 0.0504 | Intro | 7.378300678286346 | 2.419833333333263 |   WT:Intro vs. OxtR-/-:Intro | -0.004938 to 9.321
340:S6 | b | Proportion of females displaying mating behavior | None | Binomial test | Genotype | n/a | n/a | 0.1195
365:S7 | a | % of assay length spent non-anogenital sniffing | None | 2 way RM ANOVA | Genotype x Stim | None | F (1, 16) = 0.06982 | P=0.7950 | 0.9488009259259358 | 0.7008888888888808 | 0.7458815252910418 | 0.2484782991909762 | WT Partner to Oxtr-/- Partner: -0.4317 to 0.7860
396:S8 | a | % of time engaged in social bouts | None | T Test | Genotype | None | t(21) = 1.331 | 0.1975 | 44.34 | 54.11 | -5.828 to 26.55
415:S9 | a | % of assay time spent non-AG sniffing | None | 2 Way RM ANOVA | Genotype*Stim | Subject | F (1, 17) = 6.463 | P=0.0210 | WT | Partner | OxtR-/- | Partner | 0.7566 | WT | 0.8325 | 0.6733 |   WT:Partner vs. OxtR-/-:Partner | -0.5213 to 1.223
464:== Figure S11
467:S11 | a | % of assay spent non-AG sniffing | None | LME | Group | Vole | F (2, 15) = 1.305 | 0.3003 | Intro | 2.79113888888884 | 6.055891526013694 | 4.007782966422051
== Figure S5
Figure | Panel | Dependent Variable | Transformation applied | Test | Independent variable(s) | Random effect(s) | Test Statistic | p-value | Notes | Multiple Comparisons | Median category (if applicable) | Median WT | Median OxtR
Comparison group 1 | Comparison group 2 | Unadjusted p value | Sidak corrected p
S5 | b | % of assay spent non-AG sniffing | None | LME | Genotype | Vole | F (1, 19) = 0.9512 | 0.3417 | WT | Intro | MU | Intro | 0.0504 | Intro | 7.378300678286346 | 2.419833333333263 |   WT:Intro vs. OxtR-/-:Intro | -0.004938 t
Assay | F (2, 32) = 1.971 | 0.1559 | WT | Reunion | MU | Reunion | >0.9999 | Reunion | 3.386217982055006 | 5.028498022379218 |   WT:Reu vs. OxtR-/-:Reu | -4.994 to 3.649
Genotype x Assay | F (2, 32) = 4.616 |
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/c06_female.py <<'EOF'
## code tables
def beh_table(assay):
    return pd.DataFrame([dict(vole=s["meta"]["subject"], sex=s["meta"]["sex"], geno=s["meta"]["genotype"], assay=assay,
                              **V.dyadic_behavior(s)) for s in sess(assay)])
BEH = {a: beh_table(a) for a in ["intro", "mating", "reunion", "stranger"]}
for a, d in BEH.items(): print(a, d.groupby(["sex","geno"]).size().to_dict())
def neural_table(assays, labels, sex=None, require_clear=True):
    out = []
    for a in assays:
        ss = [s for s in sess(a) if sex is None or s["meta"]["sex"] == sex]
        d, _ = V.neural_rows(ss, V.onsets_of(labels, require_clear), assay=a)
        out.append(d)
    return pd.concat(out, ignore_index=True)
def rm_2x2(df, col, sex, a1, a2):
    """Per animal of one sex with both assays: two-way RM ANOVA genotype x assay on col, Sidak
    post hoc (paired t within genotype, unpaired t between genotypes within assay; m = 4)."""
    d = df[(df.sex == sex) & df.assay.isin([a1, a2])].pivot_table(index=["vole","geno"], columns="assay", values=col).dropna().reset_index()
    t = V.rm_anova_2x2(d, "geno", a1, a2)
    ph = []
    for g in ["WT", "MU"]:
        x = d[d.geno == g]; r = stats.ttest_rel(x[a1], x[a2]); ph.append(dict(cmp=f"{g} {a1} vs {a2}", n=len(x), mean_a=x[a1].mean(), mean_b=x[a2].mean(), p=r.pvalue))
    for a in [a1, a2]:
        r = stats.ttest_ind(d[d.geno == "WT"][a], d[d.geno == "MU"][a]); ph.append(dict(cmp=f"WT vs MU at {a}", n=len(d), mean_a=d[d.geno=="WT"][a].mean(), mean_b=d[d.geno=="MU"][a].mean(), p=r.pvalue))
    ph = pd.DataFrame(ph); ph["p_sidak"] = V.sidak(ph.p, 4)
    print(t.round(4).to_string(index=False)); print(ph.round(4).to_string(index=False))
    return t, ph, d
def lme_assays(df, col, sex, assays):
    d = df[(df.sex == sex) & df.assay.isin(assays)].copy()
    t, _ = V.lme(d, col, ["geno", "assay"]); print(f"variant, LME genotype x assay + (1|vole) over {assays} (Supplementary File 1's test):"); print(t.round(4).to_string(index=False))
    return t
BALL = pd.concat(BEH.values(), ignore_index=True)
## code claim:supp5-female-reunion-ag-investigation
S5b = rm_2x2(BALL, f"{V.AG}_pct", "F", "intro", "reunion")
_ = lme_assays(BALL, f"{V.AG}_pct", "F", ["intro", "reunion", "stranger"])
## code claim:supp5d-female-side-by-side-reunion
S5d = rm_2x2(BALL, f"{V.SBS}_pct", "F", "intro", "reunion")
_ = lme_assays(BALL, f"{V.SBS}_pct", "F", ["intro", "reunion", "stranger"])
## code claim:supp5c-female-stranger-ag-investigation
S5c = rm_2x2(BALL, f"{V.AG}_pct", "F", "intro", "stranger")
## code claim:supp5e-g-female-non-ag-activity-reunion
def neural_assay_model(labels, sex, assays, wanted_pairs):
    d = neural_table(assays, labels, sex=sex)
    d, nout = V.prepare(d); d["cell"] = d.geno + " " + d.assay
    print(f"assays {assays}: traces", d.groupby("cell").size().to_dict(), "outliers removed", nout)
    res = {}
    for y in ["peak_bc", "auc_bc"]:
        t, _ = V.lme(d, y, ["geno", "assay"])
        allpairs = [(f"{g} {a}", f"{g} {b}") for g in ["WT","MU"] for i, a in enumerate(assays) for b in assays[i+1:]] + \
                   [(f"WT {a}", f"MU {a}") for a in assays]
        ph = pd.DataFrame([V.pair_lme(d, y, "cell", a, b) for a, b in allpairs]); ph["p_sidak"] = V.sidak(ph.p, len(allpairs))
        print(f"--- {y}"); print(t.round(4).to_string(index=False)); print(ph[["a","b","n_a","n_b","med_a","med_b","p","p_sidak"]].round(4).to_string(index=False))
        res[y] = (t, ph)
    return res, d
S5e2, _ = neural_assay_model([V.NONAG], "F", ["intro", "reunion"], None)
S5e3, _ = neural_assay_model([V.NONAG], "F", ["intro", "reunion", "stranger"], None)
## code claim:supp5h-q-female-activity-similar-after-bonding
S5h = {}
for lab, name in [(V.AG, "AG sniff"), (V.NONAG, "non-AG sniff")]:
    for assays in [["intro", "reunion"], ["intro", "reunion", "stranger"], ["reunion", "stranger"]]:
        if lab == V.NONAG and assays != ["reunion", "stranger"]:
            src = S5e2 if len(assays) == 2 else S5e3
        else:
            print(f"=== {name}"); src, _ = neural_assay_model([lab], "F", assays, None)
        for y in ["peak_bc", "auc_bc"]:
            ph = src[y][1]
            for a in ["reunion", "stranger"]:
                r = ph[(ph.a == f"WT {a}") & (ph.b == f"MU {a}")]
                if len(r): S5h[(name, tuple(assays), y, a)] = float(r.p_sidak.iloc[0])
print(pd.Series(S5h).round(4).to_string())
## code claim:supp6-female-mating-no-genotype-difference
def genotype_tests(df, cols, counts):
    rows = []
    for c in cols:
        a, b = df[df.geno == "WT"][c], df[df.geno == "MU"][c]
        rows.append(dict(measure=c, med_WT=a.median(), med_MU=b.median(), p_t=stats.ttest_ind(a, b).pvalue, p_welch=stats.ttest_ind(a, b, equal_var=False).pvalue,
                         p_mw=stats.mannwhitneyu(a, b).pvalue))
    for c in counts:
        d = df.assign(mu=(df.geno == "MU").astype(int))
        try:
            g = V.genpoisson(d, f"{c} ~ mu"); p = g.pvalues["mu"]
        except Exception as e:
            p = np.nan
        rows.append(dict(measure=c, med_WT=d[d.mu==0][c].median(), med_MU=d[d.mu==1][c].median(), p_gp=p))
    r = pd.DataFrame(rows); print(r.round(4).to_string(index=False)); return r
FM = BEH["mating"][BEH["mating"].sex == "F"]
print(FM.groupby("geno").size().to_dict())
S6 = genotype_tests(FM, ["Mount_pct", "Intromission_pct", f"{V.NONAG}_pct", f"{V.AG}_pct", f"{V.SBS}_pct", "social_pct"],
                    ["Mount_n", "Intromission_n", f"{V.NONAG}_n", f"{V.AG}_n", f"{V.SBS}_n", "n_bouts"])
## code claim:supp6g-l-mounting-activity-decrease
def mount_onsets(require_clear):
    def f(s):
        ev = V.touch_onsets(s, ["Mount"], require_clear)
        beh = V.behavior_events(s["ann"]).sort_values("start")
        nxt = [beh[beh.start > t].label.iloc[0] if (beh.start > t).any() else None for t in ev.start.values]
        return pd.DataFrame({"t": ev.start.values, "kind": ["intromission" if n == "Intromission" else "no intromission" for n in nxt]})
    return f
for clear in [False, True]:
    ss = [s for s in sess("mating") if s["meta"]["sex"] == "F"]
    d, Z = V.neural_rows(ss, mount_onsets(clear))
    print(f"=== mounts, 2 s clear baseline required: {clear}; traces by kind", d.kind.value_counts().to_dict(), "voles", d.groupby("kind").vole.nunique().to_dict())
    for lo, hi in [(0, 2), (0, 5)]:
        w = (V.TRACE_T >= lo) & (V.TRACE_T <= hi)
        d["mean_z"] = Z[:, w].mean(1); d["auc_w"] = np.trapezoid(Z[:, w], axis=1)
        dd = d.copy(); dd["y"] = V.boxcox_shift(dd.auc_w)[0]
        t, _ = V.lme(dd, "y", ["kind"])
        print(f"window {lo}-{hi} s: mean z by kind", d.groupby("kind").mean_z.mean().round(3).to_dict(),
              "; AUC median", d.groupby("kind").auc_w.median().round(1).to_dict(), f"; LME kind F = {t.F[0]:.2f}, p = {t.p[0]:.3g}")
## code claim:supp6m-x-female-mating-side-by-side-activity
def genotype_neural(assay, sex, labs):
    out = {}
    for lab in labs:
        d = neural_table([assay], [lab], sex=sex); d, nout = V.prepare(d)
        r = {}
        for y in ["peak_bc", "auc_bc"]:
            t, _ = V.lme(d, y, ["geno"]); r[y] = (t.F[0], t.p[0], d[d.geno=="WT"][y].median(), d[d.geno=="MU"][y].median())
        print(f"{assay} {sex} {lab}: traces {d.groupby('geno').size().to_dict()}, outliers {nout}; " +
              "; ".join(f"{y} F = {v[0]:.2f}, p = {v[1]:.3g}, median WT {v[2]:.3f} MU {v[3]:.3f}" for y, v in r.items()))
        out[lab] = r
    return out
S6m = genotype_neural("mating", "F", [V.SBS, V.NONAG, V.AG])
EOF
cd $TMPDIR; . env/bin/activate; python runcells.py nb/c04_intro.py nb/c06_female.py 2>&1 | sed -n '/===== code tables/,$p' | tail -170
```

```
WT stranger MU stranger  167  241 1.5862 1.5728 0.1605   0.7928
--- auc_bc
        term       F  df1  df2      p
        geno  1.5037    1 1758 0.2203
       assay 12.1388    2 1758 0.0000
geno x assay  3.2309    2 1758 0.0398
          a           b  n_a  n_b    med_a    med_b      p  p_sidak
   WT intro  WT reunion  395  327 286.6794 293.0900 0.0254   0.2069
   WT intro WT stranger  395  167 286.6794 287.4188 0.3863   0.9876
 WT reunion WT stranger  327  167 293.0900 287.4188 0.2886   0.9533
   MU intro  MU reunion  276  358 285.9807 294.2752 0.0002   0.0016
   MU intro MU stranger  276  241 285.9807 284.8086 0.2610   0.9343
 MU reunion MU stranger  358  241 294.2752 284.8086 0.0000   0.0001
   WT intro    MU intro  395  276 286.6794 285.9807 0.5237   0.9987
 WT reunion  MU reunion  327  358 293.0900 294.2752 0.3791   0.9863
WT stranger MU stranger  167  241 287.4188 284.8086 0.0128   0.1099
[1.5 s]

===== code claim:supp5h-q-female-activity-similar-after-bonding
=== AG sniff
[... 151 more lines not kept]
```

**Agent**

Female mating side-by-side activity gives 402 traces, the same count as the supplement, with p = 0.044 for peak and 0.0145 for AUC (supplement 0.041 and 0.022). Next: the PPT and male claims.

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/nb/c07_ppt.py <<'EOF'
## code ppt-tables
ppt = sess("ppt")
PB = pd.DataFrame([dict(vole=s["meta"]["subject"], sex=s["meta"]["sex"], geno=s["meta"]["genotype"], **V.ppt_behavior(s)) for s in ppt])
print("PPT voles after the paper's exclusions:", PB.groupby(["sex","geno"]).size().to_dict())
multi = T[T.assay == "ppt"].groupby("subject").size(); print("subjects with more than one PPT file after removing duplicates:", multi[multi > 1].to_dict())
def emd_perm(df, col, claim, extra=0):
    x = df[col].values; g = (df.geno == "MU").values
    stat = lambda x, lab: V.emd_1d(x[lab], x[~lab])
    return V.perm_test(stat, x, g, rng_for(claim, extra=extra))
def ppt_neural(sex, onsets, groupcol="geno"):
    ss = [s for s in ppt if s["meta"]["sex"] == sex]
    d, Z = V.neural_rows(ss, onsets)
    return d, Z
def neural_2xstim(d, gcol, groups, ypairs_extra=()):
    d = d.copy(); d["cell"] = d[gcol] + " " + d.stim
    res = {}
    for y in ["peak_bc", "auc_bc"]:
        t, _ = V.lme(d, y, [gcol, "stim"])
        pairs = [(f"{g} partner", f"{g} stranger") for g in groups] + [(f"{a} {s}", f"{b} {s}") for s in ["partner","stranger"] for i, a in enumerate(groups) for b in groups[i+1:]]
        ph = pd.DataFrame([V.pair_lme(d, y, "cell", a, b) for a, b in pairs]); ph["p_sidak"] = V.sidak(ph.p, len(pairs))
        print(f"--- {y}"); print(t.round(4).to_string(index=False)); print(ph[["a","b","n_a","n_b","med_a","med_b","p","p_sidak"]].round(4).to_string(index=False))
        res[y] = (t, ph)
    return res
def ph_get(res, y, a, b):
    ph = res[y][1]; r = ph[(ph.a == a) & (ph.b == b)]
    return r.iloc[0]
## code claim:fig2b-female-partner-preference
FP = PB[PB.sex == "F"].copy()
print(FP.groupby("geno")[["social_partner","social_stranger"]].median().round(2))
F2b = V.rm_anova_2x2(FP, "geno", "social_partner", "social_stranger"); print(F2b.round(4).to_string(index=False))
for g in ["WT", "MU"]:
    x = FP[FP.geno == g]; p = stats.ttest_rel(x.social_partner, x.social_stranger).pvalue
    print(f"{g}: partner > stranger in {(x.social_partner > x.social_stranger).sum()} of {len(x)}, paired t p = {p:.3g}, Sidak (4) {float(V.sidak(p, 4)):.3g}")
## code claim:fig2c-female-side-by-side-index-no-difference
print(FP.groupby("geno").sbs_index.describe().round(3))
for e in SEEDS_EXTRA:
    obs, p = emd_perm(FP, "sbs_index", "fig2c-female-side-by-side-index-no-difference", e); print(f"seed +{e}: EMD = {obs:.4f}, permutation p = {p:.4f}")
## code claim:fig2d-e-female-stranger-chamber-entries
print(FP.groupby("geno")[["entries_partner","entries_stranger"]].describe().round(1).T)
L = FP.melt(id_vars=["vole","geno"], value_vars=["entries_partner","entries_stranger"], var_name="chamber", value_name="n")
L["mu"] = (L.geno == "MU").astype(int); L["str"] = (L.chamber == "entries_stranger").astype(int)
gp = V.genpoisson(L, "n ~ mu * str"); print(f"generalized Poisson GLM, genotype x chamber: z = {gp.tvalues['mu:str']:.3f}, p = {gp.pvalues['mu:str']:.4g}")
for g in ["WT", "MU"]:
    x = L[L.geno == g]; gg = V.genpoisson(x, "n ~ str"); print(f"{g} stranger vs partner entries: z = {gg.tvalues['str']:.2f}, p = {gg.pvalues['str']:.3g}, Sidak (4) {float(V.sidak(gg.pvalues['str'], 4)):.3g}")
FP["entry_diff"] = FP.entries_partner - FP.entries_stranger
d2 = FP.assign(y=FP.entry_diff + abs(FP.entry_diff.min()), mu=(FP.geno=="MU").astype(int)); g2 = V.genpoisson(d2, "y ~ mu")
print(f"variant (Supplementary File 1's test): GLM on partner - stranger entries + |min|, genotype z = {g2.tvalues['mu']:.3f}, p = {g2.pvalues['mu']:.4g}")
print(FP.groupby("geno").entry_index.describe().round(3))
for e in SEEDS_EXTRA:
    obs, p = emd_perm(FP, "entry_index", "fig2d-e-female-stranger-chamber-entries", e); print(f"seed +{e}: entry index EMD = {obs:.4f}, permutation p = {p:.4f}")
## code claim:supp7c-female-stranger-side-by-side-avoidance
def sbs_bouts_stranger(s):
    t0, t1 = V.window(s); a = V.clip_events(V.ppt_side_table(s), t0, t1)
    return int(((a.beh == V.SBS) & (a.stim == "stranger")).sum())
FP["sbs_n_stranger"] = [sbs_bouts_stranger(s) for s in ppt if s["meta"]["sex"] == "F"]
print(FP[["vole","geno","sbs_n_stranger"]].sort_values("geno").to_string(index=False))
gg = V.genpoisson(FP.assign(mu=(FP.geno=="MU").astype(int)), "sbs_n_stranger ~ mu"); print(f"generalized Poisson GLM, genotype: z = {gg.tvalues['mu']:.2f}, p = {gg.pvalues['mu']:.3g}")
k_wt = int((FP[FP.geno=="WT"].sbs_n_stranger > 0).sum()); k_mu = int((FP[FP.geno=="MU"].sbs_n_stranger > 0).sum())
print(f"any side-by-side with stranger: WT {k_wt}/{(FP.geno=='WT').sum()}, MU {k_mu}/{(FP.geno=='MU').sum()}")
## code claim:fig2f-h-female-stranger-activity-lower
F2t, F2Z = ppt_neural("F", V.ppt_bout_onsets); F2d, nout = V.prepare(F2t)
print("traces", F2d.groupby(["geno","stim"]).size().to_dict(), "outliers", nout, "(legend: WT partner 539, WT stranger 444, MU partner 732, MU stranger 304)")
F2 = neural_2xstim(F2d, "geno", ["WT", "MU"])
## code claim:fig2i-k-partner-chamber-entry-auc
F2I = {}
for rule in ["methods", "code"]:
    d, _ = ppt_neural("F", lambda s, r=rule: V.transition_onsets(s, "entry", r)); d, nout = V.prepare(d)
    print(f"=== entries, rule {rule}: traces", d.groupby(["geno","stim"]).size().to_dict(), "outliers", nout, "(legend: 184, 182, 160, 115)")
    F2I[rule] = neural_2xstim(d, "geno", ["WT", "MU"])
## code claim:fig2l-n-mutant-female-stranger-exit-activity
F2L = {}
for rule in ["methods", "code"]:
    d, _ = ppt_neural("F", lambda s, r=rule: V.transition_onsets(s, "exit", r)); d, nout = V.prepare(d)
    print(f"=== exits, rule {rule}: traces", d.groupby(["geno","stim"]).size().to_dict(), "outliers", nout, "(legend: 187, 195, 150, 121)")
    F2L[rule] = neural_2xstim(d, "geno", ["WT", "MU"])
EOF
cd $TMPDIR; . env/bin/activate; python runcells.py nb/c07_ppt.py 2>&1 | grep -v "^\s*$" | cut -c1-200 | head -230
```

```
Thu Dec 10 06:41:08 UTC 2026
250 NWB files streamed from DANDI:001700/0.260729.2330 in 1 s; 6 duplicate copies set aside, 244 sessions kept
===== code ppt-tables
PPT voles after the paper's exclusions: {('F', 'MU'): 11, ('F', 'WT'): 8, ('M', 'MU'): 9, ('M', 'WT'): 10}
subjects with more than one PPT file after removing duplicates: {'V6413': 2}
[0.8 s]
===== code claim:fig2b-female-partner-preference
      social_partner  social_stranger
geno                                 
MU             44.54             0.34
WT             67.41             4.22
         term       F  df1  df2      p
         geno  1.2868    1   17 0.2724
       within 95.6062    1   17 0.0000
geno x within  0.9287    1   17 0.3487
WT: partner > stranger in 8 of 8, paired t p = 4.16e-05, Sidak (4) 0.000166
MU: partner > stranger in 11 of 11, paired t p = 0.000129, Sidak (4) 0.000514
[0.0 s]
===== code claim:fig2c-female-side-by-side-index-no-difference
      count   mean    std    min    25%    50%   75%    max
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; . env/bin/activate; python - <<'EOF'
import pickle
S=pickle.load(open("sessions.pkl","rb"))
for s in S:
    if s["meta"]["subject"]=="V6413":
        a=s["ann"]; m=s["meta"]
        print(m["path"], m["assay"], m.get("partner_chamber"), m.get("partner_ID"), m.get("stranger_ID"), m["duration"], m["identifier"], len(s["dff"])*0.0104858, a.start.min(), a.stop.max(), a[a.label.str.contains("ssay")].start.values, len(a))
EOF
```

```
sub-V6413/sub-V6413_ses-20200818T100722_image.nwb intro None V6367 None 1800.0 V6413_introduction 2079.5753134 56.82069504 2077.38585088 [228.18062336] 189
sub-V6413/sub-V6413_ses-20200818T161042_image.nwb ppt left V6367 V6349 10800.0 V6413_PPT_V6413-200818-161040_all 6508.2424576 193.04398848 6508.14980096 [193.04398848] 291
sub-V6413/sub-V6413_ses-20200818T182746_image.nwb ppt left V6367 V6349 10800.0 V6413_PPT_V6413-200818-182739_all 2911.4138274 2.64749056 2911.34078976 [2.64749056] 57
sub-V6413/sub-V6413_ses-20200820T125500_image.nwb mating None V6367 None 1800.0 V6413_timed_mating 2034.6331746 155.13075712 2034.5585664 [163.14662912] 740
sub-V6413/sub-V6413_ses-20200823T140215_image.nwb reunion None V6367 None 1800.0 V6413_separation_reun 6266.5342818 4325.68549376 6266.4466432 [4326.53418496] 1089
sub-V6413/sub-V6413_ses-20200825T132316_image.nwb stranger None V6367 None 1200.0 V6413_aggression 5256.2064802 3828.99372032 5104.28086272 [3828.99372032] 107
sub-V6413/sub-V6413_ses-20200827T134713_image.nwb sociability None None None 1800.0 V6413_TCT_V6413-200827-134710_all 2270.5531888 1125.39697152 2270.48259584 [1125.39697152] 339
Shell cwd was reset to
```

**Agent**

V6413's PPT is split across two files (6315 s and 2909 s, both with an assay start marker). I'll pool the two as one animal and record it as a minor finding.

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'EOF'
p="/tmp/claude-1001/nb/c07_ppt.py"
s=open(p).read()
s=s.replace('''PB = pd.DataFrame([dict(vole=s["meta"]["subject"], sex=s["meta"]["sex"], geno=s["meta"]["genotype"], **V.ppt_behavior(s)) for s in ppt])
''','''PB0 = pd.DataFrame([dict(vole=s["meta"]["subject"], sex=s["meta"]["sex"], geno=s["meta"]["genotype"], **V.ppt_behavior(s)) for s in ppt])
# V6413's PPT is in two files (finding-split-ppt); its times and counts are summed over both, as
# percents of the 3 h assay, and the indices recomputed.
num = [c for c in PB0.columns if c not in ("vole","sex","geno") and not c.endswith("_index")]
PB = PB0.groupby(["vole","sex","geno"], as_index=False)[num].sum()
for k, (p_, q_) in {"social_index": ("social_partner","social_stranger"), "sbs_index": (f"{V.SBS}_partner", f"{V.SBS}_stranger"),
                    "entry_index": ("entries_partner","entries_stranger")}.items():
    PB[k] = (PB[p_] - PB[q_]) / (PB[p_] + PB[q_])
''')
s=s.replace('''FP["sbs_n_stranger"] = [sbs_bouts_stranger(s) for s in ppt if s["meta"]["sex"] == "F"]''','''cnt = pd.Series([sbs_bouts_stranger(s) for s in ppt], index=[s["meta"]["subject"] for s in ppt]).groupby(level=0).sum()
FP["sbs_n_stranger"] = FP.vole.map(cnt)''')
open(p,"w").write(s)
EOF
cat >> $TMPDIR/nb/c03_findings.py <<'EOF'
## code finding-split-ppt
for s in [s for s in S if s["meta"]["subject"] == "V6413" and s["meta"]["assay"] == "ppt"]:
    a = s["ann"]; st = V.assay_start(a)
    print(f"{s['meta']['path'].split('/')[1]}: identifier {s['meta']['identifier']}, assay start marker at {st:.1f} s, "
          f"last annotation at {a.stop.max():.1f} s ({a.stop.max()-st:.0f} s after its start), duration in metadata {s['meta']['duration']:.0f} s")
EOF
cd $TMPDIR; . env/bin/activate; python runcells.py nb/c07_ppt.py 2>&1 | grep -v "^\s*$" | cut -c1-200 | sed -n '/ppt-tables/,/fig2d/p' | head -40
```

```
===== code ppt-tables
PPT voles after the paper's exclusions: {('F', 'MU'): 10, ('F', 'WT'): 8, ('M', 'MU'): 9, ('M', 'WT'): 10}
subjects with more than one PPT file after removing duplicates: {'V6413': 2}
[0.8 s]
===== code claim:fig2b-female-partner-preference
      social_partner  social_stranger
geno                                 
MU             54.71             0.60
WT             67.41             4.22
         term        F  df1  df2      p
         geno   0.4361    1   16 0.5184
       within 107.1053    1   16 0.0000
geno x within   0.2806    1   16 0.6036
WT: partner > stranger in 8 of 8, paired t p = 4.16e-05, Sidak (4) 0.000166
MU: partner > stranger in 10 of 10, paired t p = 0.000107, Sidak (4) 0.000428
[0.0 s]
===== code claim:fig2c-female-side-by-side-index-no-difference
      count   mean    std    min    25%    50%   75%    max
geno                                                       
MU     10.0  0.857  0.266  0.330  0.914  0.997  1.00  1.000
[... 9 more lines not kept]
```

**Agent**

Fig. 2b now gives F(1,16) = 107.1 (paper 109.4), with WT partner median 67.41% (supplement 67.58%). Writing the male cells.

**Agent calls Bash**

```bash
date -u; cat > $TMPDIR/nb/c08_male.py <<'EOF'
## code claim:supp8-male-mating-no-difference
MM = BEH["mating"][BEH["mating"].sex == "M"]; print(MM.groupby("geno").size().to_dict())
S8 = genotype_tests(MM, ["Mount_pct", "Intromission_pct", f"{V.NONAG}_pct", f"{V.AG}_pct", f"{V.SBS}_pct", "social_pct"],
                    ["Mount_n", "Intromission_n", f"{V.NONAG}_n", f"{V.AG}_n", f"{V.SBS}_n", "n_bouts"])
S8n = genotype_neural("mating", "M", ["Mount", V.NONAG, V.AG, V.SBS])
## code claim:fig3b-male-partner-preference-disrupted
MP = PB[PB.sex == "M"].copy()
MP["grp_code"] = np.where(MP.geno == "WT", "WT", np.where(MP.vole.isin(V.SPREF_CODE), "SPref", np.where(MP.vole.isin(V.NOPREF_CODE), "none", "PPref")))
print(MP.groupby("geno")[["social_partner","social_stranger"]].median().round(2))
F3b = V.rm_anova_2x2(MP, "geno", "social_partner", "social_stranger"); print(F3b.round(4).to_string(index=False))
for g in ["WT", "MU"]:
    x = MP[MP.geno == g]; p = stats.ttest_rel(x.social_partner, x.social_stranger).pvalue
    print(f"{g}: partner > stranger in {(x.social_partner > x.social_stranger).sum()} of {len(x)}, paired t p = {p:.3g}, Sidak (4) {float(V.sidak(p, 4)):.3g}")
## code claim:fig3c-male-preference-index-distribution
print(MP.groupby("geno")[["social_index","sbs_index"]].describe().round(3).T)
for col in ["social_index", "sbs_index"]:
    for e in SEEDS_EXTRA:
        obs, p = emd_perm(MP, col, "fig3c-male-preference-index-distribution", e + (0 if col == "social_index" else 1)); print(f"{col} seed +{e}: EMD = {obs:.4f}, p = {p:.4f}")
## code claim:fig3c-male-preference-subgroups
print(MP[["vole","geno","grp_code","sbs_index","social_index"]].sort_values(["geno","sbs_index"]).round(3).to_string(index=False))
mu = MP[MP.geno == "MU"]; wt = MP[MP.geno == "WT"]
print(f"MU males with side-by-side index > 0.5: {(mu.sbs_index > 0.5).sum()} of {len(mu)} ({100*(mu.sbs_index > 0.5).mean():.1f}%); "
      f"< -0.5: {(mu.sbs_index < -0.5).sum()} ({100*(mu.sbs_index < -0.5).mean():.1f}%); WT > 0.5: {(wt.sbs_index > 0.5).sum()} of {len(wt)}, WT min {wt.sbs_index.min():.3f}")
MP["grp_data"] = np.where(MP.geno == "WT", "WT", np.where(MP.sbs_index > 0.5, "PPref", np.where(MP.sbs_index < -0.5, "SPref", "none")))
print("groups from the data agree with the code's names:", (MP.grp_data == MP.grp_code).all())
GRP = dict(zip(MP.vole, MP.grp_code))
## code claim:supp9c-f-male-chamber-transitions
S9 = {}
for kind in ["entry", "exit"]:
    for rule in ["methods", "code"]:
        d, _ = ppt_neural("M", lambda s, r=rule, k=kind: V.transition_onsets(s, k, r))
        d["grp"] = d.vole.map(GRP); d = d[d.grp != "none"]
        d, nout = V.prepare(d)
        for gcol, groups in [("grp", ["WT","PPref","SPref"]), ("geno", ["WT","MU"])]:
            print(f"=== {kind}, rule {rule}, grouping {gcol}: traces", d.groupby([gcol,"stim"]).size().to_dict())
            for y in ["peak_bc", "auc_bc"]:
                t, _ = V.lme(d, y, [gcol, "stim"]); med = d.groupby("stim")[y].median()
                S9[(kind, rule, gcol, y)] = (t.set_index("term").p.to_dict(), med.to_dict())
                print(f"{y}: " + "; ".join(f"{r.term} F = {r.F:.2f} p = {r.p:.3g}" for r in t.itertuples()) + f"; median partner {med['partner']:.3f} stranger {med['stranger']:.3f}")
## code claim:fig3f-h-partner-activity-greater-wt-ppref
M3t, M3Z = ppt_neural("M", V.ppt_bout_onsets); M3t["grp"] = M3t.vole.map(GRP)
M3t = M3t[M3t.grp != "none"]; M3d, nout = V.prepare(M3t)
print("traces", M3d.groupby(["grp","stim"]).size().to_dict(), "outliers", nout, "(legend: WT 932/1193, PPref 296/500, SPref 111/821)")
F3 = neural_2xstim(M3d, "grp", ["WT", "PPref", "SPref"])
## code claim:fig3f-h-spref-minimal-difference
for y in ["peak_bc", "auc_bc"]:
    a = ph_get(F3, y, "SPref partner", "SPref stranger"); b = ph_get(F3, y, "PPref partner", "SPref partner")
    print(f"{y}: SPref partner vs stranger corrected p = {a.p_sidak:.3g} (medians {a.med_a:.3f}, {a.med_b:.3f}); PPref vs SPref partner corrected p = {b.p_sidak:.3g} (medians {b.med_a:.3f}, {b.med_b:.3f})")
## code claim:fig3i-spref-smaller-difference-trend
pa = M3d.groupby(["vole","grp","stim"])[["peak_bc","auc_bc"]].mean().unstack("stim")
DIFF = pd.DataFrame({y: pa[(y, "partner")] - pa[(y, "stranger")] for y in ["peak_bc","auc_bc"]}).reset_index()
print(DIFF.groupby("grp")[["peak_bc","auc_bc"]].agg(["count","mean"]).round(4))
for y in ["peak_bc", "auc_bc"]:
    for e in SEEDS_EXTRA:
        obs, p = V.perm_test(V.f_stat, DIFF[y].values, DIFF.grp.values, rng_for("fig3i-spref-smaller-difference-trend", extra=e + (0 if y == "peak_bc" else 1)))
        print(f"{y} seed +{e}: F = {obs:.3f}, permutation p = {p:.4f}")
## code claim:fig3j-k-mutant-auc-difference-predicts-interaction
pa_all = M3t.copy(); pa_all["auc_bc"] = V.boxcox_shift(pa_all.auc)[0]
d_all, _ = V.prepare(ppt_neural("M", V.ppt_bout_onsets)[0])
pm = d_all.groupby(["vole","stim"]).auc_bc.mean().unstack(); pm["diff"] = pm.partner - pm.stranger
J = MP.set_index("vole").join(pm["diff"])
for label, sub in [("MU, all 9", J[J.geno == "MU"]), ("MU without V3975", J[(J.geno == "MU") & (J.index != "V3975")]), ("WT", J[J.geno == "WT"])]:
    for col in ["social_partner", "social_stranger"]:
        r = stats.pearsonr(sub["diff"], sub[col]); print(f"{label}, AUC difference vs {col}: n = {len(sub)}, r = {r.statistic:.3f}, p = {r.pvalue:.3g}")
print("(the 9-male table is transformed and cleaned over all male PPT traces, V3975 included; the 8-male variant uses the same values)")
EOF
cd $TMPDIR; . env/bin/activate; python runcells.py nb/c04_intro.py nb/c05_intro2.py nb/c06_female.py nb/c07_ppt.py nb/c08_male.py 2>&1 | grep -v "^\s*$" | cut -c1-220 | sed -n '/supp8-male/,$p' | head -230
```

```
Thu Dec 10 06:42:34 UTC 2026
===== code claim:supp8-male-mating-no-difference
{'MU': 11, 'WT': 12}
         measure   med_WT   med_MU    p_t  p_welch   p_mw   p_gp
       Mount_pct   0.8384   0.0107 0.3043   0.2993 0.4799    NaN
Intromission_pct   0.0000   0.0000 0.5703   0.5668 0.6699    NaN
 Investigate_pct   3.6508   2.8207 0.4610   0.4521 0.4417    NaN
       Sniff_pct   4.4601   7.6831 0.5914   0.5944 0.5181    NaN
      Huddle_pct  25.2509  38.9088 0.2275   0.2296 0.2815    NaN
      social_pct  47.1055  61.1626 0.2618   0.2612 0.4060    NaN
         Mount_n   4.0000   1.0000    NaN      NaN    NaN 0.6050
  Intromission_n   0.0000   0.0000    NaN      NaN    NaN 0.6455
   Investigate_n 124.5000 110.0000    NaN      NaN    NaN 0.2772
         Sniff_n 108.0000 116.0000    NaN      NaN    NaN 0.0164
        Huddle_n 126.0000 124.0000    NaN      NaN    NaN 0.0467
         n_bouts  60.0000  64.0000    NaN      NaN    NaN 0.7885
Traceback (most recent call last):
  File "/tmp/claude-1001/runcells.py", line 15, in <module>
    exec(compile(body, head, "exec"), g)
    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'EOF'
p="/tmp/claude-1001/nb/c06_female.py"
s=open(p).read()
s=s.replace('''def genotype_neural(assay, sex, labs):
    out = {}
    for lab in labs:
        d = neural_table([assay], [lab], sex=sex); d, nout = V.prepare(d)''','''def genotype_neural(assay, sex, labs, require_clear=True):
    out = {}
    for lab in labs:
        d = neural_table([assay], [lab], sex=sex, require_clear=require_clear)
        if d.geno.nunique() < 2 or len(d) < 10:
            print(f"{assay} {sex} {lab}: traces {d.groupby('geno').size().to_dict()}; too few to test"); continue
        d, nout = V.prepare(d)''')
open(p,"w").write(s)
p="/tmp/claude-1001/nb/c08_male.py"
s=open(p).read()
s=s.replace('''S8n = genotype_neural("mating", "M", ["Mount", V.NONAG, V.AG, V.SBS])''','''S8n = genotype_neural("mating", "M", [V.NONAG, V.AG, V.SBS])
print("mounts, with the 2 s rule:"); S8m = genotype_neural("mating", "M", ["Mount"])
print("mounts, without the 2 s rule:"); S8m2 = genotype_neural("mating", "M", ["Mount"], require_clear=False)''')
open(p,"w").write(s)
EOF
cd $TMPDIR; . env/bin/activate; python runcells.py nb/c04_intro.py nb/c05_intro2.py nb/c06_female.py nb/c07_ppt.py nb/c08_male.py 2>&1 | grep -v "^\s*$" | cut -c1-220 | sed -n '/supp8-male/,$p' | sed -n '15,300p'
```

```
n_bouts  60.0000  64.0000    NaN      NaN    NaN 0.7885
mating M Investigate: traces {'MU': 325, 'WT': 401}, outliers 6; peak_bc F = 0.05, p = 0.822, median WT 1.842 MU 1.864; auc_bc F = 0.02, p = 0.889, median WT 62.586 MU 64.094
mating M Sniff: traces {'MU': 137, 'WT': 163}, outliers 3; peak_bc F = 0.04, p = 0.845, median WT 1.784 MU 1.781; auc_bc F = 0.54, p = 0.464, median WT 185.467 MU 185.902
mating M Huddle: traces {'MU': 179, 'WT': 220}, outliers 1; peak_bc F = 2.06, p = 0.152, median WT 1.669 MU 1.786; auc_bc F = 1.24, p = 0.267, median WT 88.865 MU 90.053
mounts, with the 2 s rule:
mating M Mount: traces {'MU': 1, 'WT': 1}; too few to test
mounts, without the 2 s rule:
mating M Mount: traces {'MU': 114, 'WT': 303}, outliers 5; peak_bc F = 0.26, p = 0.612, median WT 1.688 MU 1.652; auc_bc F = 0.02, p = 0.88, median WT 233.874 MU 231.459
[1.2 s]
===== code claim:fig3b-male-partner-preference-disrupted
      social_partner  social_stranger
geno                                 
MU             39.40             9.44
WT             54.32             3.25
         term       F  df1  df2      p
         geno  2.6551    1   17 0.1216
       within 32.0590    1   17 0.0000
geno x within  4.7350    1   17 0.0439
WT: partner > stranger in 10 of 10, paired t p = 9.39e-08, Sidak (4) 3.75e-07
MU: partner > stranger in 6 of 9, paired t p = 0.125, Sidak (4) 0.415
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^== Figure 4/,/^== Figure S4/p' $TMPDIR/supp1.txt | cut -c1-200 | head -50
```

```
== Figure 4
Figure | Panel | Dependent Variable | Transformation applied | Test | Independent variable(s) | Random effect(s) | Test Statistic | p-value | Notes | Multiple Comparisons | Median WT | Median Ppref Ox
Comparison group 1 | Comparison group 2 | Unadjusted p value | Sidak corrected p
4 | b | % time spent in social bouts during the intro | None | t test | Genotype | None | t(15) = 3.619 | 0.0028 | 13.25 | 28.62 | 27.34 | 28.12 | 6.641 to 25.96
c | % of social contact spent in non-AG sniff, AG sniff, or side-by-side contact | None | 2 way RM ANOVA with Geisser-Greenhouse correction | Genotype x Behavior | Vole | F (4, 26) = 2.146 | P=0.1036
Genotype | F (2, 13) = 1.133 | P=0.3518
Behavior | F (1.167, 15.16) = 10.37 | P=0.0043
Vole | F (13, 26) = 2.054e-018 | P>0.9999
d | Left = WT; Pearson correlations between intro behavior (% of social contact) and PPT side-by-side contact | None | Pearson correlation | Intro Non-AG sniff % vs. PPT Partner side-by-side | n/a | r
Intro AG sniff % vs. PPT Partner side-by-side | n/a | r = -0.259088860096925 | 0.469780021848804
Intro side-by-side % vs. PPT Partner side-by-side | n/a | r = 0.268601335606747 | 0.453021975612118
Intro Non-AG sniff % vs. PPT Stranger side-by-side | n/a | r = 0.445349117231156 | 0.197110273222662
Intro AG sniff % vs. PPT Stranger side-by-side | n/a | r = 0.0527829986310332 | 0.884858337691407
Intro side-by-side % vs. PPT Stranger side-by-side | n/a | r = -0.237610642018951 | 0.508591771403596
Right = OxtR-/-; Pearson correlations between intro behavior and PPT side-by-side contact | None | Pearson correlation | Intro Non-AG sniff % vs. PPT Partner side-by-side | n/a | r = 0.58237266892227 
Intro AG sniff % vs. PPT Partner side-by-side | n/a | r = 0.921368200517741 | 0.0090313512035957
Intro side-by-side % vs. PPT Partner side-by-side | n/a | r = -0.87985358183197 | 0.0207855762050214
Intro Non-AG sniff % vs. PPT Stranger side-by-side | n/a | r = -0.830552779829332 | 0.0406359258061945
Intro AG sniff
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/c09_fig4.py <<'EOF'
## code fig4-tables
F4_DROP = {"V3974", "V3975", "V3977", "V5488", "V1259"}  # figure_4.m, as the claims file quotes it
MI = IB[IB.sex == "M"].copy(); MI["grp"] = MI.vole.map(GRP)
both17 = MI[MI.grp.notna()].copy(); both16 = both17[both17.grp != "none"].copy()
print("males with introduction and PPT:", both17.groupby("grp").size().to_dict())
intro_m4 = [s for s in intro if s["meta"]["sex"] == "M" and s["meta"]["subject"] not in F4_DROP]
print("males in the Figure 4 neural analyses:", pd.Series([GRP.get(s["meta"]["subject"]) for s in intro_m4]).value_counts().to_dict())
def group_lme(d, label):
    d = d.copy(); d["grp"] = d.vole.map(GRP); d, nout = V.prepare(d)
    print(f"{label}: traces", d.groupby("grp").size().to_dict(), "outliers", nout)
    res = {}
    for y in ["peak_bc", "auc_bc"]:
        t, _ = V.lme(d, y, ["grp"])
        ph = pd.DataFrame([V.pair_lme(d, y, "grp", a, b) for a, b in [("WT","PPref"), ("WT","SPref"), ("PPref","SPref")]]); ph["p_sidak"] = V.sidak(ph.p, 3)
        print(f"--- {y}: group F({t.df1[0]},{t.df2[0]}) = {t.F[0]:.3f}, p = {t.p[0]:.4g}; medians", d.groupby("grp")[y].median().round(3).to_dict())
        print(ph[["a","b","n_a","n_b","p","p_sidak"]].round(4).to_string(index=False))
        res[y] = (t, ph)
    return res, d
## code claim:fig4b-mutant-males-more-social-at-intro
for label, d in [("16 listed", both16), ("17 with V3975", both17)]:
    a, b = d[d.geno == "WT"].social_pct, d[d.geno == "MU"].social_pct
    r = stats.ttest_ind(b, a); print(f"{label}: WT mean {a.mean():.2f} (n {len(a)}), MU mean {b.mean():.2f} (n {len(b)}); t({len(a)+len(b)-2}) = {r.statistic:.3f}, p = {r.pvalue:.4f}")
mu3 = both16[both16.geno == "MU"]
for e in SEEDS_EXTRA:
    obs, p = V.perm_test(V.f_stat, both16.social_pct.values, both16.grp.values, rng_for("fig4b-mutant-males-more-social-at-intro", extra=e))
    obs2, p2 = V.perm_test(V.t_abs, mu3.social_pct.values, mu3.grp.values, rng_for("fig4b-mutant-males-more-social-at-intro", k=1, extra=e))
    print(f"seed +{e}: three-group permutation F = {obs:.3f}, p = {p:.4f}; PPref vs SPref permutation |t| = {obs2:.3f}, p = {p2:.4f}, Sidak (3) {float(V.sidak(p2, 3)):.4f}")
print("group means:", both16.groupby("grp").social_pct.mean().round(2).to_dict())
## code claim:fig4c-intro-behavior-breakdown
L = both16.melt(id_vars=["vole","grp"], value_vars=[f"{l}_share" for l in V.SOCIAL], var_name="beh", value_name="share")
print(L.groupby(["grp","beh"]).share.mean().unstack().round(1))
W = L.pivot(index="vole", columns="beh", values="share")
# repeated measures: behavior main effect with Greenhouse-Geisser correction, groups as between factor
Y = W.values; n, k = Y.shape; g = both16.set_index("vole").loc[W.index, "grp"].values
resid = Y - np.array([Y[g == x].mean(0) for x in g])  # remove group-by-behavior cell means
S_ = np.cov(resid.T, ddof=len(np.unique(g))) ; C = np.eye(k) - 1 / k
Sc = C @ S_ @ C; eps = np.trace(Sc) ** 2 / ((k - 1) * np.trace(Sc @ Sc))
gm = Y.mean(1, keepdims=True); cm = np.array([Y[g == x].mean(0) for x in np.unique(g)])
ss_beh = sum((g == x).sum() * ((cm[i] - cm[i].mean()) ** 2).sum() for i, x in enumerate(np.unique(g)))
beh_means_w = sum((g == x).sum() * cm[i] for i, x in enumerate(np.unique(g))) / n
ss_b = n * ((beh_means_w - beh_means_w.mean()) ** 2).sum()
ss_err = ((resid - resid.mean(1, keepdims=True)) ** 2).sum()
df_b, df_err = k - 1, (k - 1) * (n - len(np.unique(g)))
Fb = (ss_b / df_b) / (ss_err / df_err); pb = stats.f.sf(Fb, df_b * eps, df_err * eps)
print(f"behavior main effect: F({df_b*eps:.3f}, {df_err*eps:.2f}) = {Fb:.2f}, p = {pb:.4f} (Greenhouse-Geisser epsilon {eps:.3f})")
for lab in [V.SBS, V.AG]:
    x = mu3.set_index("grp")[f"{lab}_share"] if False else mu3.groupby("grp")[f"{lab}_share"].mean()
    print(f"{lab} share means, PPref {x['PPref']:.1f}, SPref {x['SPref']:.1f}; t test PPref vs SPref p = {stats.ttest_ind(mu3[mu3.grp=='PPref'][f'{lab}_share'], mu3[mu3.grp=='SPref'][f'{lab}_share']).pvalue:.3f}")
## code claim:fig4e-intro-behavior-predicts-ppt
J4 = both17[both17.geno == "MU"].set_index("vole").join(MP.set_index("vole")[[f"{V.SBS}_partner"]])
print(J4[[f"{V.AG}_share", f"{V.SBS}_share", f"{V.AG}_pct", f"{V.SBS}_pct", f"{V.SBS}_partner"]].round(2))
def ols(x, y):
    r = stats.linregress(x, y); return r.slope, r.rvalue ** 2, r.pvalue
F4E = []
for xname in [f"{V.AG}_share", f"{V.SBS}_share", f"{V.AG}_pct", f"{V.SBS}_pct"]:
    sl, r2, p = ols(J4[xname], J4[f"{V.SBS}_partner"]); F4E.append(dict(x=xname, set="all 7", slope=sl, R2=r2, p=p))
    for drop in J4.index:
        sub = J4.drop(index=drop); sl, r2, p = ols(sub[xname], sub[f"{V.SBS}_partner"]); F4E.append(dict(x=xname, set=f"without {drop}", slope=sl, R2=r2, p=p))
F4E = pd.DataFrame(F4E); print(F4E.round(4).to_string(index=False))
## code claim:fig4f-h-intro-non-ag-no-difference
F4F, _ = group_lme(V.neural_rows(intro_m4, V.onsets_of([V.NONAG]))[0], "non-AG sniff")
## code claim:fig4i-k-intro-ag-activity-spref-higher
F4I, F4Id = group_lme(V.neural_rows(intro_m4, V.onsets_of([V.AG]))[0], "AG sniff")
## code claim:fig4l-m-intro-ag-activity-predicts-ppt-huddling
x_auc = F4Id.groupby("vole").auc_bc.mean()
J5 = MP.set_index("vole").join(x_auc.rename("intro_auc"), how="inner")
for g in ["MU", "WT"]:
    sub = J5[J5.geno == g]
    for col in [f"{V.SBS}_partner", f"{V.SBS}_stranger"]:
        sl, r2, p = ols(sub.intro_auc, sub[col]); print(f"{g} (n {len(sub)}): intro AG AUC vs {col}: slope {sl:.3f}, R2 = {r2:.3f}, p = {p:.4g}")
## code claim:fig4n-o-intro-activity-predicts-ppt-activity
pm3 = M3d.groupby(["vole","stim"]).auc_bc.mean().unstack()
J6 = J5.join(pm3, how="inner")
for g in ["MU", "WT"]:
    sub = J6[J6.geno == g]
    for col in ["partner", "stranger"]:
        sl, r2, p = ols(sub.intro_auc, sub[col]); print(f"{g} (n {len(sub)}): intro AG AUC vs PPT {col} bout AUC: slope {sl:.4f}, R2 = {r2:.3f}, p = {p:.4g}")
## code claim:side-by-side-preceded-by-sniffs
def preceded(s, within_bout):
    t0, t1 = V.window(s); a = V.clip_events(s["ann"], t0, t1)
    st = a[~a.label.isin(["Start assay","Assay start","Strike","Defensive strike","Aggression receipt","Ejaculate"])].sort_values("start").reset_index(drop=True)
    n = k = 0
    for i in np.flatnonzero(st.label.values == V.SBS):
        if i == 0: continue
        prev = st.label.values[i-1]
        if not within_bout:
            n += 1; k += prev in (V.NONAG, V.AG)
        else:
            if prev in (V.NONAG, V.AG): n += 1; k += 1; continue
            if prev == "No interaction" and (st.stop.values[i-1] - st.start.values[i-1]) < 2 and i >= 2:
                n += 1; k += st.label.values[i-2] in (V.NONAG, V.AG); continue
            n += 1
    return k, n
for rname, ss in [("(a) all introductions", intro), ("(b) male introductions", [s for s in intro if s["meta"]["sex"] == "M"]), ("(c) males of Figure 4", intro_m4)]:
    for wname, wb in [("(i) directly preceding", False), ("(ii) within the bout", True)]:
        kn = np.array([preceded(s, wb) for s in ss]).sum(0); print(f"{rname}, {wname}: {kn[0]} of {kn[1]} = {100*kn[0]/kn[1]:.1f}%")
## code claim:fig4p-q-spref-more-side-by-side-at-intro
print(both16.groupby("grp")[[f"{V.SBS}_pct", f"{V.SBS}_n", "sbs_bout_p95"]].agg(["mean","median"]).round(2))
for e in SEEDS_EXTRA:
    r = rng_for("fig4p-q-spref-more-side-by-side-at-intro", extra=e)
    obs, p = V.perm_test(V.f_stat, both16[f"{V.SBS}_pct"].values, both16.grp.values, r)
    phs = []
    for a, b in [("WT","PPref"), ("WT","SPref"), ("PPref","SPref")]:
        sub = both16[both16.grp.isin([a, b])]
        o2, p2 = V.perm_test(V.t_abs, sub[f"{V.SBS}_pct"].values, sub.grp.values, rng_for("fig4p-q-spref-more-side-by-side-at-intro", k=1, extra=e))
        phs.append(f"{a}-{b} p {p2:.4f} Sidak {float(V.sidak(p2, 3)):.4f}")
    print(f"seed +{e}: permutation F = {obs:.3f}, p = {p:.4f}; " + "; ".join(phs))
## code claim:fig4r-t-transition-activity-spref-higher
def trans_onsets(s):
    t0, t1 = V.window(s); a = s["ann"]
    st = a[~a.label.isin(["Start assay","Assay start","Strike","Defensive strike","Aggression receipt","Ejaculate"])].sort_values("start").reset_index(drop=True)
    idx = [i for i in range(len(st) - 1) if st.label[i] in (V.NONAG, V.AG) and st.label[i+1] == V.SBS and t0 <= st.start[i] < t1]
    t = st.start.values[idx]; t = t[~V.in_intervention(a, t)] if len(t) else t
    return pd.DataFrame({"t": t})
F4R, F4Rd = group_lme(V.neural_rows(intro_m4, trans_onsets)[0], "sniff to side-by-side transitions")
## code claim:supp11y-bb-transition-activity-predicts-preference
for y in ["peak_bc", "auc_bc"]:
    xm = F4Rd.groupby("vole")[y].mean()
    J7 = MP.set_index("vole").join(xm.rename("x"), how="inner")
    for g in ["MU", "WT"]:
        sub = J7[J7.geno == g]
        for col in [f"{V.SBS}_partner", f"{V.SBS}_stranger"]:
            sl, r2, p = ols(sub.x, sub[col]); print(f"{y}, {g} (n {len(sub)}): transition mean vs {col}: slope {sl:.3f}, R2 = {r2:.3f}, p = {p:.4g}")
EOF
cd $TMPDIR; . env/bin/activate; python runcells.py nb/c04_intro.py nb/c06_female.py nb/c07_ppt.py nb/c08_male.py nb/c09_fig4.py 2>&1 | grep -v "^\s*$" | cut -c1-220 | sed -n '/fig4-tables/,$p' | head -230
```

```
===== code fig4-tables
males with introduction and PPT: {'PPref': 3, 'SPref': 3, 'WT': 10, 'none': 1}
males in the Figure 4 neural analyses: {'WT': 10, 'PPref': 3, 'SPref': 3}
[0.0 s]
===== code claim:fig4b-mutant-males-more-social-at-intro
16 listed: WT mean 15.11 (n 10), MU mean 30.78 (n 6); t(14) = 3.451, p = 0.0039
17 with V3975: WT mean 15.11 (n 10), MU mean 33.32 (n 7); t(15) = 3.890, p = 0.0015
seed +0: three-group permutation F = 5.663, p = 0.0135; PPref vs SPref permutation |t| = 0.378, p = 1.0000, Sidak (3) 1.0000
seed +1000: three-group permutation F = 5.663, p = 0.0128; PPref vs SPref permutation |t| = 0.378, p = 1.0000, Sidak (3) 1.0000
seed +2000: three-group permutation F = 5.663, p = 0.0138; PPref vs SPref permutation |t| = 0.378, p = 1.0000, Sidak (3) 1.0000
seed +3000: three-group permutation F = 5.663, p = 0.0121; PPref vs SPref permutation |t| = 0.378, p = 1.0000, Sidak (3) 1.0000
seed +4000: three-group permutation F = 5.663, p = 0.0114; PPref vs SPref permutation |t| = 0.378, p = 1.0000, Sidak (3) 1.0000
group means: {'PPref': 29.38, 'SPref': 32.18, 'WT': 15.11}
[69.6 s]
===== code claim:fig4c-intro-behavior-breakdown
beh    Huddle_share  Investigate_share  Sniff_share
grp                                                
PPref          39.7               26.0         34.3
SPref          73.0               17.3          9.7
WT             49.1               26.2         24.7
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd entries/long-2026; . $TMPDIR/env/bin/activate; python - <<'EOF'
import voles as V, h5py, remfile, time, numpy as np
A=[a for a in V.list_assets() if a["path"].endswith(".nwb")]
a=[x for x in A if "V3975_ses-20190919T103223" in x["path"]][0]
t=time.time()
with h5py.File(remfile.File(V.s3_url(a["asset_id"])),"r") as h:
    d=h["acquisition/tdTomato_response_series/data"]; print(d.shape, d.chunks, d.compression)
    x=d[:6103*120]
print("120 s read in", time.time()-t, "s")
EOF
```

```
Thu Dec 10 06:51:06 UTC 2026
(14946816,) (14597,) gzip
120 s read in 2.3884658813476562 s
```

**Agent**

The tdTomato channel streams at about 50 s per introduction file, so all 37 take about 4 min with 8 threads. I'll demodulate it rather than block the claim. Writing the remaining cells.

**Agent calls Bash**

```bash
cat > $TMPDIR/nb/c10_rest.py <<'EOF'
## code claim:supp11-male-chemoinvestigation-trajectories
print("AG and non-AG sniffing, genotype x assay (RM ANOVA, males with both assays):")
S11 = {}
for lab in [V.AG, V.NONAG]:
    for a2 in ["reunion", "stranger"]:
        print(f"=== {lab} percent, intro vs {a2}"); S11[(lab, a2)] = rm_2x2(BALL, f"{lab}_pct", "M", "intro", a2)
print("=== side-by-side percent, intro vs reunion"); S11["sbs"] = rm_2x2(BALL, f"{V.SBS}_pct", "M", "intro", "reunion")
print("=== non-AG sniff activity, males"); S11n2, _ = neural_assay_model([V.NONAG], "M", ["intro", "reunion"], None)
S11n3, _ = neural_assay_model([V.NONAG], "M", ["intro", "reunion", "stranger"], None)
## code claim:supp12a-e-rest-activity-decrease
def rest_rows(s):
    t0, t1 = V.window(s); a = s["ann"]
    r = a[(a.label == "No interaction") & (a.stop - a.start >= 30) & (a.start >= t0) & (a.start < t1)]
    rows = []
    for t in r.start.values:
        i = np.searchsorted(s["ts"], t); n = int(round(30 * V.FS))
        if i - n < 0 or i + n >= len(s["dff"]): continue
        rows.append(dict(vole=s["meta"]["subject"], pre=np.median(s["dff"][i-n:i]), post=np.median(s["dff"][i:i+n])))
    return rows
RS = {}
for name, ss in [("introduction", intro), ("all five assays", [s for a in ["intro","mating","ppt","reunion","stranger"] for s in sess(a)])]:
    R = pd.DataFrame([r for s in ss for r in rest_rows(s)]); R["trace"] = np.arange(len(R))
    L = R.melt(id_vars=["vole","trace"], value_vars=["pre","post"], var_name="time", value_name="y")
    L["y_bc"] = V.boxcox_shift(L.y)[0]
    t_tr, fit_tr = V.lme(L, "y_bc", ["time"], group="trace")
    t_vo, _ = V.lme(L, "y_bc", ["time"], group="vole")
    ch = (R.post - R.pre).groupby(R.vole).mean(); tt = stats.ttest_1samp(ch, 0)
    print(f"{name}: {len(R)} rest onsets from {R.vole.nunique()} voles; median dFF pre {R.pre.median():.4f}, post {R.post.median():.4f}; post lower in {(R.post < R.pre).mean()*100:.1f}% of traces")
    print(f"  LME time, random intercept per trace: F({t_tr.df1[0]},{t_tr.df2[0]}) = {t_tr.F[0]:.1f}, p = {t_tr.p[0]:.3g}; per vole: F = {t_vo.F[0]:.1f}, p = {t_vo.p[0]:.3g}")
    print(f"  per-animal mean change {ch.mean():.4f}, t({len(ch)-1}) = {tt.statistic:.2f}, p = {tt.pvalue:.3g}")
    RS[name] = (t_tr, t_vo, ch, tt)
## code claim:supp12f-m-assay-start-increase
step = int(round(V.FS))  # one sample per second
offs = np.arange(-10, 181)
P = []
for a in ["intro", "mating", "ppt", "reunion", "stranger"]:
    for s in sess(a):
        st = V.assay_start(s["ann"]); i0 = np.searchsorted(s["ts"], st)
        idx = i0 + (offs * V.FS).round().astype(int)
        if idx[0] < 0 or idx[-1] >= len(s["dff"]): continue
        P.append(dict(vole=s["meta"]["subject"], assay=a, trace=s["dff"][idx]))
PM = np.array([p["trace"] for p in P]); voles_ = np.array([p["vole"] for p in P])
base = PM[:, offs < 0].mean(); print(f"{len(P)} animal-assay PETHs; mean raw dFF from -10 to 0 s = {base:.4f} (paper 0.0237)")
from statsmodels.stats.multitest import multipletests
def start_test(const):
    ps, est = [], []
    for j in range(len(offs)):
        y = np.append(PM[:, j], const); yb, _ = V.boxcox_shift(y)
        d = pd.DataFrame({"y": yb[:-1] - yb[-1], "vole": voles_, "one": 1})
        X = np.ones((len(d), 1)); b, cov, _, _ = V._ri_fit(X, d.y.values, d.vole.values)
        F = b[0] ** 2 / cov[0, 0]; ps.append(stats.f.sf(F, 1, len(d) - 1)); est.append(b[0])
    rej, padj, _, _ = multipletests(ps, method="fdr_by"); return np.array(est), padj
for name, c in [("this data's pre-assay mean", base), ("the paper's constant 0.0237", 0.0237)]:
    est, padj = start_test(c); sig_up = (padj < 0.05) & (est > 0) & (offs > 0)
    last = offs[sig_up].max() if sig_up.any() else None
    first_nonsig = next((o for o in offs[offs > 0] if not sig_up[offs == o][0]), None)
    print(f"against {name}: significantly above at {sig_up.sum()} of 180 post-start seconds; first non-significant second {first_nonsig}; last significant second {last}")
    print("  mean dFF at 0, 10, 30, 60, 100, 150 s:", [round(PM[:, offs == o].mean(), 4) for o in [0, 10, 30, 60, 100, 150]])
EOF
cd $TMPDIR; . env/bin/activate; python runcells.py nb/c04_intro.py nb/c06_female.py nb/c10_rest.py 2>&1 | grep -v "^\s*$" | cut -c1-220 | sed -n '/supp11-male/,$p' | grep -v "^ *WT\|^ *MU\|^ *a  \|^  *term\|^ *geno\|^ *assay" | head -80
```

```
===== code claim:supp11-male-chemoinvestigation-trajectories
AG and non-AG sniffing, genotype x assay (RM ANOVA, males with both assays):
=== Sniff percent, intro vs reunion
       within 0.1421    1   15 0.7115
                cmp  n  mean_a  mean_b      p  p_sidak
=== Sniff percent, intro vs stranger
       within 2.7374    1   16 0.1175
                 cmp  n  mean_a  mean_b      p  p_sidak
=== Investigate percent, intro vs reunion
       within  5.5788    1   15 0.0321
                cmp  n  mean_a  mean_b      p  p_sidak
=== Investigate percent, intro vs stranger
       within 0.6612    1   16 0.4281
                 cmp  n  mean_a  mean_b      p  p_sidak
=== side-by-side percent, intro vs reunion
       within 76.4761    1   15 0.0000
                cmp  n  mean_a  mean_b      p  p_sidak
=== non-AG sniff activity, males
--- peak_bc
--- auc_bc
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; cat >> voles.py <<'EOF'


def load_red(asset, ts):
    """Stream the raw tdTomato photoreceiver channel of one file and demodulate it to the dFF
    time base. The paper's lock-in (preprocessData_withTrimming.m, as the claims file gives it:
    FFT band around the 320 Hz modulation, low-pass at 100 Hz) is replaced by a standard
    quadrature lock-in: the modulation frequency is the spectral peak between 250 and 400 Hz in
    the first 60 s, the signal is mixed with it, averaged over blocks of 64 raw samples (the dFF
    step, 95.37 Hz) and its magnitude taken. An assumption about a detail that should not change
    a z-scored trace much; stated in the notebook."""
    with h5py.File(remfile.File(s3_url(asset["asset_id"])), "r") as h:
        d = h["acquisition/tdTomato_response_series"]
        fs = float(d["starting_time"].attrs["rate"])
        x = d["data"][:].astype(np.float32)
    seg = x[: int(60 * fs)] - x[: int(60 * fs)].mean()
    f = np.fft.rfftfreq(len(seg), 1 / fs); P = np.abs(np.fft.rfft(seg))
    band = (f > 250) & (f < 400)
    f0 = f[band][np.argmax(P[band])]
    n = np.arange(len(x), dtype=np.float64)
    m = len(x) // 64
    I = (x * np.cos(2 * np.pi * f0 * n / fs).astype(np.float32))[: m * 64].reshape(m, 64).mean(1)
    Q = (x * np.sin(2 * np.pi * f0 * n / fs).astype(np.float32))[: m * 64].reshape(m, 64).mean(1)
    amp = 2 * np.hypot(I, Q)
    t = (np.arange(m) * 64 + 32) / fs
    return np.interp(ts, t, amp), f0
EOF
cat > $TMPDIR/nb/c11_red.py <<'EOF'
## code claim:supp12o-r-tdtomato-no-motion-artifact
from concurrent.futures import ThreadPoolExecutor
t_red = time.time()
amap = {a["path"]: a for a in (assets if assets is not None else V.list_assets())}
def red_one(s):
    sig, f0 = V.load_red(amap[s["meta"]["path"]], s["ts"]); return sig, f0
with ThreadPoolExecutor(8) as ex: REDS = list(ex.map(red_one, intro))
print(f"tdTomato channel of {len(intro)} introductions streamed and demodulated in {time.time()-t_red:.0f} s; modulation peaks at",
      sorted(set(round(f0, 1) for _, f0 in REDS)), "Hz")
def strike_onsets(s):
    t0, t1 = V.window(s); a = s["ann"]
    st = a[(a.label == "Strike") & (a.start >= t0) & (a.start < t1)].start.values
    keep = [t for t in st if not ((st >= t - 2) & (st < t - 1e-9)).any()]
    keep = np.array(keep); keep = keep[~V.in_intervention(a, keep)] if len(keep) else keep
    return keep
RED = []
for s, (sig, _) in zip(intro, REDS):
    for name, times in [("AG sniff", V.touch_onsets(s, [V.AG]).start.values), ("non-AG sniff", V.touch_onsets(s, [V.NONAG]).start.values), ("strike", strike_onsets(s))]:
        if len(times) == 0: continue
        _, pg, ag, okg = V.traces(s, times); _, pr, ar, okr = V.traces(s, times, signal=sig)
        ok = okg & okr
        RED.append(pd.DataFrame({"beh": name, "vole": s["meta"]["subject"], "gcamp_peak": pg[ok[okg]], "red_peak": pr[ok[okr]], "gcamp_auc": ag[ok[okg]], "red_auc": ar[ok[okr]]}))
RED = pd.concat(RED, ignore_index=True)
summ = RED.groupby("beh").agg(n=("vole","size"), voles=("vole","nunique"), gcamp_peak=("gcamp_peak","mean"), red_peak=("red_peak","mean"),
                              gcamp_auc=("gcamp_auc","mean"), red_auc=("red_auc","mean"))
summ["red/gcamp peak"] = summ.red_peak / summ.gcamp_peak
print(summ.round(3).to_string())
print("Peak of z for a trace with no response is positive by construction (max of noise); per behavior, median tdTomato peak:", RED.groupby("beh").red_peak.median().round(3).to_dict())
EOF
cd $TMPDIR; . env/bin/activate; python runcells.py nb/c04_intro.py nb/c11_red.py 2>&1 | grep -v "^\s*$" | cut -c1-220 | sed -n '/supp12o/,$p'
```

```
===== code claim:supp12o-r-tdtomato-no-motion-artifact
tdTomato channel of 37 introductions streamed and demodulated in 150 s; modulation peaks at [np.float64(314.0), np.float64(320.0), np.float64(359.8), np.float64(359.9), np.float64(360.0), np.float64(360.2)] Hz
                 n  voles  gcamp_peak  red_peak  gcamp_auc  red_auc  red/gcamp peak
beh                                                                                
AG sniff       916     37       3.263     1.913    161.295    0.183           0.586
non-AG sniff  1473     37       3.261     1.909    157.225   -1.164           0.585
strike         389     20       5.000     1.779    383.928   -3.576           0.356
Peak of z for a trace with no response is positive by construction (max of noise); per behavior, median tdTomato peak: {'AG sniff': 1.734, 'non-AG sniff': 1.736, 'strike': 1.731}
[151.5 s]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/long-2026; python - <<'EOF'
src=open("voles.py").read()
src=src.replace('''def f_stat(x, labels):
    groups = [x[labels == g] for g in np.unique(labels)]
    return stats.f_oneway(*groups).statistic''','''def f_stat(x, labels):
    """One-way ANOVA F (the same value as scipy.stats.f_oneway, computed directly for speed)."""
    x = np.asarray(x, float)
    gs = np.unique(labels)
    m = x.mean()
    ssb = sse = 0.0
    for g in gs:
        xg = x[labels == g]
        mg = xg.mean()
        ssb += len(xg) * (mg - m) ** 2
        sse += ((xg - mg) ** 2).sum()
    return (ssb / (len(gs) - 1)) / (sse / (len(x) - len(gs)))''')
open("voles.py","w").write(src)
EOF
cd $TMPDIR; . env/bin/activate; time python runcells.py nb/c03_findings.py nb/c02_sanity.py nb/c04_intro.py nb/c05_intro2.py nb/c06_female.py nb/c07_ppt.py nb/c08_male.py nb/c09_fig4.py nb/c10_rest.py > full.log 2>&1; grep -n "Error\|Traceback" full.log | head; grep "^\[" full.log | tr '\n' ' '
```

```
real	3m56.186s
user	3m55.374s
sys	0m1.412s
[0.0 s] [0.2 s] [0.0 s] [0.7 s] [0.8 s] [4 rows x 7 columns] [1.2 s] [0.2 s] [0.1 s] [0.1 s] [0.0 s] [4.5 s] [0.1 s] [0.1 s] [0.4 s] [0.0 s] [5.6 s] [1.2 s] [0.0 s] [0.0 s] [0.0 s] [1.5 s] [2.0 s] [0.1 s] [0.7 s] [0.7 s] [0.8 s] [0.0 s] [1.3 s] [1.4 s] [0.3 s] [0.8 s] [1.0 s] [1.0 s] [1.1 s] [0.0 s] [2.7 s] [0.0 s] [2.9 s] [1.4 s] [0.0 s] [5.3 s] [1.2 s] [0.0 s] [45.9 s] [0.0 s] [0.0 s] [0.3 s] [0.2 s] [0.0 s] [0.0 s] [0.6 s] [131.8 s] [0.4 s] [0.0 s] [1.6 s] [0.7 s] [9.9 s]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '1,/claim:fig1f/p' full.log | cut -c1-250 | head -150
```

```
250 NWB files streamed from DANDI:001700/0.260729.2330 in 1 s; 6 duplicate copies set aside, 244 sessions kept

===== code finding-duplicates
sub-V3878_ses-20190911T132939_obj-16cayc1_image.nwb / 6k2fn5_image.nwb: assay control_sociability_test, annotations identical True, dFF identical True (lengths 165535 and 165535), raw samples 10593792 and 10593792
sub-V4011_ses-20190927T121022_obj-1vm2pdy_image.nwb / i0laen_image.nwb: assay control_sociability_test, annotations identical True, dFF identical True (lengths 134051 and 134051), raw samples 8578560 and 8578560
sub-V4058_ses-20191001T140326_obj-1bl8gsh_image.nwb / 2i9jaq_image.nwb: assay PPT, annotations identical True, dFF identical True (lengths 1164211 and 1164211), raw samples 74508800 and 74508800
sub-V4485_ses-20191105T160457_obj-11nluil_image.nwb / hgdkgk_image.nwb: assay PPT, annotations identical True, dFF identical True (lengths 1117001 and 1117001), raw samples 71487488 and 71487488
sub-V5161_ses-20200113T115148_obj-7ck4nc_image.nwb / a076dg_image.nwb: assay PPT, annotations identical True, dFF identical True (lengths 1060212 and 1060212), raw samples 67852800 and 67852800
sub-V9936_ses-20201005T152629_obj-2qqi1j_image.nwb / jdmgb_image.nwb: assay control_sociability_test, annotations identical True, dFF identical False (lengths 120793 and 69630), raw samples 7730176 and 7730176
[0.0 s]

===== code finding-clock
             count    min    50%     max
assay                                   
intro         41.0  13.87  17.60   42.24
mating        41.0  14.16  16.62   30.07
ppt           41.0  14.97  82.10  120.85
reunion       41.0   9.27  42.69   69.77
sociability   40.0   8.91  14.82   52.65
stranger      40.0   9.96  38.16   51.29
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/claim:fig1m-markov/,/claim:fig1n-p/p' full.log | head -30; sed -n '/claim:supp11-male/,/claim:supp12a/p' full.log | head -140 | cut -c1-160
```

```
===== code claim:fig1m-markov-ag-to-side-by-side
animals with a row of no transitions (NaN): 0
                    transition       F  p_perm  p_sidak
No interaction -> non-AG sniff  0.6196  0.4338   0.9989
    No interaction -> AG sniff  0.0249  0.8742   1.0000
No interaction -> side-by-side  0.5103  0.4847   0.9996
non-AG sniff -> No interaction  7.8684  0.0093   0.1061
      non-AG sniff -> AG sniff  6.7326  0.0143   0.1587
  non-AG sniff -> side-by-side  4.6017  0.0442   0.4187
    AG sniff -> No interaction  6.3259  0.0163   0.1790
      AG sniff -> non-AG sniff  0.6663  0.4154   0.9984
      AG sniff -> side-by-side 14.2023  0.0008   0.0096
side-by-side -> No interaction  0.0932  0.7796   1.0000
  side-by-side -> non-AG sniff  1.7733  0.2098   0.9407
      side-by-side -> AG sniff  5.3418  0.0284   0.2923
Sidak over 12 transitions with nonzero p
Mean AG sniff -> side-by-side probability by group: {'FMU': 0.036, 'FWT': 0.144, 'MMU': 0.114, 'MWT': 0.081}
  a   b       t      p  p_sidak
FWT FMU  4.0370 0.0011   0.0043
FWT MWT  2.3763 0.0295   0.1129
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n '/claim:supp5-female-reunion/,/claim:supp5h-q/p' full.log | grep -v "^\s*$" | head -120 | cut -c1-150
```

```
===== code claim:supp5-female-reunion-ag-investigation
         term       F  df1  df2      p
         geno 14.2576    1   14 0.0020
       within 26.6316    1   14 0.0001
geno x within 22.7861    1   14 0.0003
                cmp  n  mean_a  mean_b      p  p_sidak
WT intro vs reunion  7  7.3526  2.2984 0.0002   0.0006
MU intro vs reunion  9  2.7240  2.5271 0.8021   0.9985
  WT vs MU at intro 16  7.3526  2.7240 0.0001   0.0003
WT vs MU at reunion 16  2.2984  2.5271 0.7513   0.9962
variant, LME genotype x assay + (1|vole) over ['intro', 'reunion', 'stranger'] (Supplementary File 1's test):
        term       F  df1  df2      p
        geno  6.7231    1   51 0.0124
       assay 14.5622    2   51 0.0000
geno x assay 14.6729    2   51 0.0000
[0.0 s]
===== code claim:supp5d-female-side-by-side-reunion
         term       F  df1  df2      p
         geno  2.2743    1   14 0.1538
       within 52.7128    1   14 0.0000
[... 79 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; python - <<'EOF'
import yaml
c=yaml.safe_load(open("claims/long-2026.yaml"))
ids=[x["id"] for x in c["claims"]]; print(len(ids)); print(ids)
EOF
ls tools; python tools/entry.py --help 2>&1 | head -20
```

```
Thu Dec 10 07:00:38 UTC 2026
50
['dataset-groups-link', 'fig1f-social-time-sex-by-genotype', 'fig1g-i-behaviors-sex-by-genotype', 'fig1j-contact-breakdown', 'fig1k-bout-initiation-no-interaction', 'fig1m-markov-ag-to-side-by-side', 'fig1n-p-ag-sniff-female-activity-lower', 'fig1q-s-non-ag-sniff-no-difference', 'fig1-side-by-side-bouts-no-difference', 'supp4e-k-mutant-males-no-strikes', 'survival-auc-predicts-latency-wt-males', 'supp5-female-reunion-ag-investigation', 'supp5d-female-side-by-side-reunion', 'supp5e-g-female-non-ag-activity-reunion', 'supp5h-q-female-activity-similar-after-bonding', 'supp5c-female-stranger-ag-investigation', 'supp6-female-mating-no-genotype-difference', 'supp6g-l-mounting-activity-decrease', 'supp6m-x-female-mating-side-by-side-activity', 'fig2b-female-partner-preference', 'fig2c-female-side-by-side-index-no-difference', 'fig2d-e-female-stranger-chamber-entries', 'supp7c-female-stranger-side-by-side-avoidance', 'fig2f-h-female-stranger-activity-lower', 'fig2i-k-partner-chamber-entry-auc', 'fig2l-n-mutant-female-stranger-exit-activity', 'supp8-male-mating-no-difference', 'fig3b-male-partner-preference-disrupted', 'fig3c-male-preference-index-distribution', 'fig3c-male-preference-subgroups', 'supp9c-f-male-chamber-transitions', 'fig3f-h-partner-activity-greater-wt-ppref', 'fig3f-h-spref-minimal-difference', 'fig3i-spref-smaller-difference-trend', 'fig3j-k-mutant-auc-difference-predicts-interaction', 'supp11-male-chemoinvestigation-trajectories', 'fig4b-mutant-males-more-social-at-intro', 'fig4c-intro-behavior-breakdown', 'fig4e-intro-behavior-predicts-ppt', 'fig4f-h-intro-non-ag-no-difference', 'fig4i-k-intro-ag-activity-spref-higher', 'fig4l-m-intro-ag-activity-predicts-ppt-huddling', 'fig4n-o-intro-activity-predicts-ppt-activity', 'side-by-side-preceded-by-sniffs', 'fig4p-q-spref-more-side-by-side-at-intro', 'fig4r-t-transition-activity-spref-higher', 'supp11y-bb-transition-activity-predicts-preference', 'supp12a-e-rest-activity-decreas
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/nb; python - <<'EOF'
s=open("c02_sanity.py").read()
s=s.replace('vfr = np.array([np.median(np.diff(s["vts"])) for s in S]); print(f"video frame interval on the photometry clock: {vfr.min():.4f} to {vfr.max():.4f} s (median {np.median(vfr):.4f}; nominal 0.05)")',
 'vfr = np.array([(s["vts"][-1] - s["vts"][0]) / (len(s["vts"]) - 1) for s in S]); print(f"mean video frame interval on the photometry clock: {vfr.min():.5f} to {vfr.max():.5f} s ({1/vfr.max():.2f} to {1/vfr.min():.2f} frames/s; BORIS assumed 20)")')
open("c02_sanity.py","w").write(s)
s=open("c01_setup.py").read()
s=s.replace('pd.set_option("display.width", 200)','pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)')
open("c01_setup.py","w").write(s)
s=open("c06_female.py").read()
s=s.replace('for assays in [["intro", "reunion"], ["intro", "reunion", "stranger"], ["reunion", "stranger"]]:','for assays in [["intro", "reunion"], ["intro", "reunion", "stranger"], ["reunion", "stranger"]]:  # the last is an extra variant, not a reading of the criterion')
open("c06_female.py","w").write(s)
EOF
grep -n "sbs_n_stranger\|genpoisson" c05_intro2.py | head -3
```

```
62:    gp = V.genpoisson(M, "Strike_n ~ mu"); print(f"(a) generalized Poisson GLM, genotype: z = {gp.tvalues['mu']:.2f}, p = {gp.pvalues['mu']:.3g}, converged {gp.mle_retvals['converged']}")
Shell cwd was reset to
```

**Agent**

Writing the notebook generator with the per-claim conclusions.

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/build_nb.py",
 "content": "import re, yaml, nbformat as nbf\n\nC = {c[\"id\"]: c for c in yaml.safe_load(open(\"claims/long-2026.yaml\"))[\"claims\"]}\nFILES = [\"c01_setup.py\", \"c02_sanity.py\", \"c04_intro.py\", \"c03_findings.py\", \"c05_intro2.py\", \"c06_female.py\",\n         \"c07_ppt.py\", \"c08_male.py\", \"c09_fig4.py\", \"c10_rest.py\", \"c11_red.py\"]\nblocks = {}\norder = []\nfor f in FILES:\n    for b in re.split(r\"^## \", open(f\"/tmp/claude-1001/nb/{f}\").read(), flags=re.M):\n        if not b.strip():\n            continue\n        head, body = b.split(\"\\n\", 1)\n        tag = head.split(\" \", 1)[1].strip()\n        blocks[tag] = body.rstrip()\n        order.append(tag)\n\nR = yaml.safe_load(open(\"/tmp/claude-1001/results.yaml\"))\nOUT = {k: v for k, v in R[\"outcomes\"].items()}\nNOTE = R[\"conclusions\"]\n\nLABEL = {\"reproduced\": \"Reproduced\", \"partially_reproduced\": \"Partially reproduced\", \"not_reproduced\": \"Not reproduced\",\n         \"blocked\": \"Blocked\"}\n\nnb = nbf.v4.new_notebook()\ncells = []\nmd = lambda s: cells.append(nbf.v4.new_markdown_cell(s))\ndef code(tag, src=None):\n    c = nbf.v4.new_code_cell(src if src is not None else blocks[tag])\n    c.metadata[\"tags\"] = [tag]\n    cells.append(c)\n\nrows = \"\\n\".join(f\"| `{cid}` | {LABEL[OUT[cid]['outcome']]}{' (rests on an assumption)' if OUT[cid].get('assumed') else ''}\"\n                 f\"{(': ' + OUT[cid]['blocked_by'].replace('_', ' ')) if OUT[cid].get('blocked_by') else ''} |\" for cid in C)\nmd(R[\"header\"] + \"\\n\\n| Claim | Outcome |\\n|---|---|\\n\" + rows)\ncode(\"setup\"); code(\"load\")\nmd(\"## Data check\\n\\n\" + R[\"datacheck\"])\ncode(\"sanity\")\nmd(R[\"clock_md\"])\ncode(\"clockcheck\")\nmd(\"### Findings about the dataset\\n\\nEach cell below loads only what it needs and prints the values that show one problem.\")\nfor t in [\"finding-clock\", \"finding-duplicates\", \"finding-split-ppt\"]:\n    md(R[\"finding_md\"][t]); code(t)\nmd(\"## Claims\\n\\nShared tables are built in cells of their own before the claims that use them.\")\nshared = {\"tables\": \"supp5-female-reunion-ag-investigation\", \"ppt-tables\": \"fig2b-female-partner-preference\",\n          \"fig4-tables\": \"fig4b-mutant-males-more-social-at-intro\"}\nclaim_order = list(C)\n# claims in notebook order (the order of the code blocks)\nnb_claims = [t.split(\":\", 1)[1] for t in order if t.startswith(\"claim:\")]\nfor cid in nb_claims:\n    for sh, before in shared.items():\n        if before == cid:\n            md(f\"Shared tables ({sh}).\"); code(sh)\n    c = C[cid]\n    md(f\"### `{cid}`\\n\\n> {c['statement']}\\n\\nSource: {c['source']}.\\n\\n\" + R[\"method_md\"].get(cid, \"\"))\n    code(\"claim:\" + cid)\n    md(NOTE[cid])\nmd(\"## Summary\\n\\n\" + R[\"summary_md\"] + \"\\n\\n| Claim | Outcome |\\n|---|---|\\n\" + rows)\nnb[\"cells\"] = cells\nnb.metadata[\"kernelspec\"] = {\"name\": \"python3\", \"display_name\": \"Python 3\", \"language\": \"python\"}\nnbf.write(nb, \"entries/long-2026/reproduce_long_2026.ipynb\")\nprint(len(cells), \"cells\")\n"
}
```

```
File created successfully at: /tmp/claude-1001/build_nb.py (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/results.yaml",
 "content": "header: |\n  # Long, Hughes, Kumar et al. (2026) on DANDI:001700\n\n  Paper: Long, Hughes, Kumar et al. (2026), \"Loss of oxytocin receptor function disrupts neural signatures of pair bonding and fidelity in the nucleus accumbens\", Nature Communications, doi:10.1038/s41467-026-76876-8.\n\n  Dataset: DANDI:001700, version 0.260729.2330 (doi:10.48324/dandi.001700/0.260729.2330). The paper cites the dandiset without a version; 0.260729.2330 is its only published version, and the draft has the same 494 assets, so it is pinned.\n\n  Text: the claims file was written from the version of record (Europe PMC JATS) and its Methods, without the supplement. This attempt also read Supplementary File 1 (the workbook `MOESM4`, with the per-test statistics and the table of animals used, \"Voles utilized\"), which is under `paper/`, and took method details from it where the claims file left them open; each is cited where it is used.\n\n  Each NWB file is one assay of one focal vole: the processed Delta F/F (`processing/ophys/dFF`), the raw photoreceiver channels, the behavior video timestamps, the hand-scored behavior (`intervals/raw_manual_behavior_annotations`) and the assay metadata. The analysis uses the processed Delta F/F, the annotations, the video timestamps and, for one claim, the raw tdTomato channel.\n\n  One correction is applied to all analyses: the annotations are BORIS media times at an assumed 20 frames/s, not times on the photometry clock; they are converted to the timestamp of their video frame as the paper's code does (`getInterpTimes.m`). Without it the behavior and the neural signal drift apart by 9 to 121 s by the end of a session (finding-clock).\n\n  A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.\ndatacheck: |\n  The cell below prints the counts of subjects, sessions and labels, and the ranges and units of the variables used. Checks of the metadata against the data:\n\n  - 45 subjects (21 females, 24 males; 23 Oxtr 1-/- and 22 WT), as the paper's 76 animals less 31 rejected. The per-assay counts after the paper's exclusions (Supplementary File 1, \"Voles utilized\") give the introduction groups of Fig. 1f (WT female 8, MU female 9, WT male 11, MU male 9).\n  - The Delta F/F is sampled at 95.3674 Hz in every file, the rate the paper's code uses (`specFs = 95.3674`), and is a fraction (unit \"au\").\n  - `exclude_flag` is False in every file; the exclusions come from the supplement's table.\n  - The video frames are timestamped on the photometry clock at about 19.85 frames/s, not the 20 frames/s the scoring assumed (finding-clock).\n  - Six sessions are deposited twice (finding-duplicates), and one PPT is split over two files (finding-split-ppt).\n  - The files also hold a \"control sociability test\" assay that the paper does not describe; it is not used.\nclock_md: |\n  ### Clock check\n\n  With the annotations converted to frame times, the response at sniff onsets of the introduction is compared with the response at the same onsets shifted by 20 to 60 s. The scored behavior and the Delta F/F share a clock after the conversion when the true onsets give the larger response in most sessions.\nfinding_md:\n  finding-clock: |\n    **The annotation times are not on the photometry clock.** They equal the BORIS scoring times, media time at an assumed 20 frames/s; the video frames were taken at about 19.85 frames/s and start 0.5 to 5 s into the recording. The cell prints the difference between each file's last annotation taken as a session time and the time of its frame, by assay, and the mean AG sniff response of WT females under each.\n  finding-duplicates: |\n    **Six sessions are deposited twice**, as files whose names differ only in an `obj-` suffix. Five pairs are identical; the V9936 pair has identical annotations and raw data but a Delta F/F of different length.\n  finding-split-ppt: |\n    **V6413's PPT is split over two files**, each with an assay start marker and a duration of 10800 s in its metadata, together covering about 9200 s.\nmethod_md:\n  dataset-groups-link: \"The trace counts are those of the neural method, after the Box-Cox outlier removal.\"\n  fig1f-social-time-sex-by-genotype: \"Supplementary File 1 lists no transformation for this panel; the criterion's readings (raw, log) are run, with the rank transform as a variant. The behavioral outliers are the animals the supplement excludes (B1669, V3974, V4064, V8546).\"\n  fig1g-i-behaviors-sex-by-genotype: \"Supplementary File 1 gives the transforms: log for non-AG sniffing and side-by-side contact, rank for AG sniffing.\"\n  fig1m-markov-ag-to-side-by-side: \"Point events, markers and states other than the four are dropped from each sequence before counting transitions.\"\n  supp4e-k-mutant-males-no-strikes: \"\"\n  survival-auc-predicts-latency-wt-males: \"The paper's model is a mixed-effects Cox regression in R (coxme), which cannot be run in this entry's Python environment. The cell shows a Cox regression stratified by vole (each vole its own baseline hazard; the sex and genotype main effects are absorbed) for every reading; it is not the paper's model and does not decide the outcome.\"\n  supp6g-l-mounting-activity-decrease: \"Mount onsets are run with and without the 2 s clear baseline; a mount is followed by intromission when the next scored behavior is an intromission.\"\n  fig2i-k-partner-chamber-entry-auc: \"Entries are the first event on a side after a Center event.\"\n  fig3c-male-preference-subgroups: \"\"\n  fig4e-intro-behavior-predicts-ppt: \"Supplementary File 1 gives the x of Fig. 4e as the percent of the introduction (not of contact time); it is run as a variant.\"\n  supp12a-e-rest-activity-decrease: \"The paper's model has random effects of vole and trace; the fit here takes one random intercept, per trace (the pairing) and per vole, each shown. The paper's t(36) implies 37 animals, the number in the introduction.\"\n  supp12f-m-assay-start-increase: \"One time point per second from -10 to 180 s, over all five assays.\"\n  supp12o-r-tdtomato-no-motion-artifact: \"The raw tdTomato channel is demodulated with a quadrature lock-in at its modulation frequency, an assumption in place of the paper's FFT band method (see the helper).\"\nsummary_md: |\n  The outcomes are in the table below and in the attempt record, with the numbers behind each.\n\n  How the analysis differs from the paper's: the processed Delta F/F in the files is used as it is; the annotations are converted to frame times as the paper's code does; the LME is a random-intercept model fit by maximum likelihood with F tests on N minus p degrees of freedom (MATLAB fitlme's defaults); the Prism behavioral tests are reimplemented (type III two-way ANOVA with pooled-error Sidak tests, two-way repeated measures ANOVA on animals with both assays, paired and unpaired t tests for its post hoc comparisons); the generalized Poisson GLM is statsmodels' GeneralizedPoisson; the mixed-effects Cox regression could not be run; the tdTomato channel is demodulated with a standard lock-in.\n\n  What was found about the dataset: the behavior annotations are stored in video media time, not on the photometry clock, so that a user who takes them as session times misaligns behavior and Delta F/F by up to two minutes; six sessions are deposited twice; one PPT is split over two files without a note; and the exclusions the paper applied are not marked in the files (`exclude_flag` is False everywhere). With the clock corrected, the dataset rebuilds the paper's trace counts to within a few traces and most of its statistics closely.\n\n  A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.\noutcomes:\n  dataset-groups-link: {outcome: partially_reproduced}\n  fig1f-social-time-sex-by-genotype: {outcome: reproduced}\n  fig1g-i-behaviors-sex-by-genotype: {outcome: reproduced}\n  fig1j-contact-breakdown: {outcome: reproduced}\n  fig1k-bout-initiation-no-interaction: {outcome: reproduced}\n  fig1m-markov-ag-to-side-by-side: {outcome: reproduced}\n  fig1n-p-ag-sniff-female-activity-lower: {outcome: partially_reproduced}\n  fig1q-s-non-ag-sniff-no-difference: {outcome: reproduced}\n  fig1-side-by-side-bouts-no-difference: {outcome: reproduced}\n  supp4e-k-mutant-males-no-strikes: {outcome: reproduced}\n  survival-auc-predicts-latency-wt-males: {outcome: blocked, blocked_by: not_runnable}\n  supp5-female-reunion-ag-investigation: {outcome: reproduced}\n  supp5d-female-side-by-side-reunion: {outcome: reproduced}\n  supp5e-g-female-non-ag-activity-reunion: {outcome: partially_reproduced}\n  supp5h-q-female-activity-similar-after-bonding: {outcome: reproduced}\n  supp5c-female-stranger-ag-investigation: {outcome: reproduced}\n  supp6-female-mating-no-genotype-difference: {outcome: not_reproduced}\n  supp6g-l-mounting-activity-decrease: {outcome: reproduced, assumed: true}\n  supp6m-x-female-mating-side-by-side-activity: {outcome: reproduced}\n  fig2b-female-partner-preference: {outcome: reproduced}\n  fig2c-female-side-by-side-index-no-difference: {outcome: partially_reproduced}\n  fig2d-e-female-stranger-chamber-entries: {outcome: not_reproduced}\n  supp7c-female-stranger-side-by-side-avoidance: {outcome: reproduced}\n  fig2f-h-female-stranger-activity-lower: {outcome: partially_reproduced}\n  fig2i-k-partner-chamber-entry-auc: {outcome: not_reproduced}\n  fig2l-n-mutant-female-stranger-exit-activity: {outcome: partially_reproduced}\n  supp8-male-mating-no-difference: {outcome: not_reproduced}\n  fig3b-male-partner-preference-disrupted: {outcome: reproduced}\n  fig3c-male-preference-index-distribution: {outcome: reproduced}\n  fig3c-male-preference-subgroups: {outcome: reproduced}\n  supp9c-f-male-chamber-transitions: {outcome: reproduced}\n  fig3f-h-partner-activity-greater-wt-ppref: {outcome: partially_reproduced}\n  fig3f-h-spref-minimal-difference: {outcome: reproduced}\n  fig3i-spref-smaller-difference-trend: {outcome: reproduced}\n  fig3j-k-mutant-auc-difference-predicts-interaction: {outcome: reproduced}\n  supp11-male-chemoinvestigation-trajectories: {outcome: not_reproduced}\n  fig4b-mutant-males-more-social-at-intro: {outcome: reproduced}\n  fig4c-intro-behavior-breakdown: {outcome: reproduced}\n  fig4e-intro-behavior-predicts-ppt: {outcome: reproduced}\n  fig4f-h-intro-non-ag-no-difference: {outcome: reproduced}\n  fig4i-k-intro-ag-activity-spref-higher: {outcome: not_reproduced}\n  fig4l-m-intro-ag-activity-predicts-ppt-huddling: {outcome: reproduced}\n  fig4n-o-intro-activity-predicts-ppt-activity: {outcome: partially_reproduced}\n  side-by-side-preceded-by-sniffs: {outcome: not_reproduced}\n  fig4p-q-spref-more-side-by-side-at-intro: {outcome: partially_reproduced}\n  fig4r-t-transition-activity-spref-higher: {outcome: reproduced}\n  supp11y-bb-transition-activity-predicts-preference: {outcome: partially_reproduced}\n  supp12a-e-rest-activity-decrease: {outcome: not_reproduced, assumed: true}\n  supp12f-m-assay-start-increase: {outcome: reproduced}\n  supp12o-r-tdtomato-no-motion-artifact: {outcome: partially_reproduced, assumed: true}\nconclusions:\n  dataset-groups-link: \"**Result: partially reproduced.** Every introduction group of Fig. 1f is present (9, 8, 9 and 11 voles after the paper's exclusions). The AG sniff trace counts (FWT 268, FMU 160, MWT 219, MMU 259) are far from the legend's 393, 272, 358 and 435; the non-AG sniff counts match those within 1.5%, and the AG counts match the legend of Fig. 1q. The paper's own F tests (denominator df 901 for Fig. 1o, 1454 for Fig. 1r) fit 905 AG and 1458 non-AG traces, so the legend's two lists of n are swapped, and the dataset rebuilds both trace sets (906 and 1467).\"\n  fig1f-social-time-sex-by-genotype: \"**Result: reproduced.** Sex by genotype F(1,33) = 37.85, p = 6.2e-07 on the raw percentages (paper 40.42); MU females below WT females (Sidak p = 0.0004) and MU males above WT males (Sidak p = 0.0005). The log and rank readings agree. No included vole is a 3 scaled MAD outlier.\"\n  fig1g-i-behaviors-sex-by-genotype: \"**Result: reproduced.** The interaction holds for non-AG sniffing (raw p = 0.0011), AG sniffing (raw p = 7.3e-05; rank F = 28.05, the paper's value) and side-by-side contact (raw p = 0.00018), and under every reading. MU females have the lower mean in each. Among males, MU exceed WT significantly only for side-by-side contact (Sidak p = 0.001 raw) and AG sniffing on ranks (p = 0.027).\"\n  fig1j-contact-breakdown: \"**Result: reproduced.** The sex by genotype by behavior term of the LME has p = 0.0044 on raw percentages (paper 0.0045) and p = 0.0012 after Box-Cox.\"\n  fig1k-bout-initiation-no-interaction: \"**Result: reproduced.** The sex by genotype by behavior term has F(2,99) = 0.45, p = 0.64 (paper 0.65); behavior main effect p < 0.0001.\"\n  fig1m-markov-ag-to-side-by-side: \"**Result: reproduced.** For AG sniff to side-by-side contact, sex by genotype F = 14.20 (the paper's value), permutation p = 0.0008, Sidak corrected over 12 transitions p = 0.0096 (0.0096 to 0.0155 over the five seeds). The mean probability is 0.144 in WT and 0.036 in MU females; WT against MU females t test Sidak p = 0.0043 (the paper's value).\"\n  fig1n-p-ag-sniff-female-activity-lower: \"**Result: partially reproduced.** For AUC, sex by genotype F(1,902) = 7.75, p = 0.0055, MU females below WT females (median Box-Cox 59.95 against 64.52, Sidak p = 0.022) and males not different (Sidak p = 0.66). For peak, the interaction holds (p = 0.017) but the female comparison does not (Sidak p = 0.081). Raw medians (peak 2.94, 1.85, 2.50, 2.39) are close to the supplement's (2.77, 1.84, 2.55, 2.40); the supplement prints AUC F(1,901) = 13.08, p = 0.0003, different from the legend's copied value.\"\n  fig1q-s-non-ag-sniff-no-difference: \"**Result: reproduced.** The sex by genotype term has p = 0.64 for peak and p = 0.64 for AUC (paper 0.47 and 0.30); no within-sex genotype comparison has Sidak p below 0.96.\"\n  fig1-side-by-side-bouts-no-difference: \"**Result: reproduced.** The sex by genotype term has p = 0.97 (peak) and 0.80 (AUC); the smallest within-sex genotype Sidak p is 0.74.\"\n  supp4e-k-mutant-males-no-strikes: \"**Result: reproduced.** No MU male strikes (0 of 9); 6 of 11 WT males do (mean 1.09 strikes). The binomial test of 0/9 against the WT proportion gives p = 0.0008 (Fisher's test, a variant, p = 0.014); the generalized Poisson GLM is shown above.\"\n  survival-auc-predicts-latency-wt-males: \"**Result: blocked (not runnable).** The mixed-effects Cox regression (R coxme) cannot be run in this Python entry. The stratified Cox regression shown is not the paper's model; under it the sex by genotype by AUC term has p = 0.46 to 0.80 across the four readings, and the WT male AUC term has hazard ratios 0.85 to 0.88.\"\n  supp5-female-reunion-ag-investigation: \"**Result: reproduced.** WT females AG sniff less at reunion than at the introduction (7.35% to 2.30%, Sidak p = 0.0006), MU females do not change (2.72% to 2.53%, p = 0.9985), and the genotypes do not differ at reunion (p = 0.996). Genotype by assay F(1,14) = 22.79, p = 0.0003.\"\n  supp5d-female-side-by-side-reunion: \"**Result: reproduced.** Side-by-side contact rises from introduction to reunion in WT (6.7% to 42.0%, Sidak p = 0.0075) and MU females (1.9% to 33.3%, p = 0.0039).\"\n  supp5e-g-female-non-ag-activity-reunion: \"**Result: partially reproduced.** MU females have higher non-AG sniff activity at reunion (AUC Sidak p = 0.0005 in the two-assay model, 0.0016 in the three-assay model; peak 0.016 in the two-assay model). WT females do not reach significance (AUC Sidak p = 0.12 and 0.21; peak 0.999 and 1.0).\"\n  supp5h-q-female-activity-similar-after-bonding: \"**Result: reproduced.** In the criterion's models (introduction and reunion; introduction, reunion and stranger), no WT against MU comparison at reunion or stranger rejection has a Sidak p below 0.11, for AG or non-AG sniffs, peak or AUC. An extra model of reunion and stranger alone, not a reading of the criterion, gives p = 0.048 for non-AG AUC at stranger rejection.\"\n  supp5c-female-stranger-ag-investigation: \"**Result: reproduced.** WT females AG sniff less at stranger rejection than at the introduction (7.35% to 2.58%, Sidak p = 0.030); MU females do not change (2.72% to 2.68%, p = 1.0).\"\n  supp6-female-mating-no-genotype-difference: \"**Result: not reproduced.** No percent-time measure differs (t test p = 0.38 to 0.82), but the generalized Poisson GLM finds fewer side-by-side events in MU females (median 79.5 against 120.5, p = 0.040); the other counts have p = 0.14 to 0.90. The supplement's tests do not include that count.\"\n  supp6g-l-mounting-activity-decrease: \"**Result: reproduced, resting on an assumption.** Without the 2 s baseline rule (mounts are usually reached from other contact; the code's tables are of mounts and transitions to mounts), the mean z is below zero for both kinds and lower for mounts followed by intromission, over 0 to 2 s (-0.77 against -0.46; LME p = 0.0065) and 0 to 5 s (-1.12 against -0.41; p = 2.3e-05). With the rule, few mounts remain (9 with intromission) and the difference holds over 0 to 5 s (p = 0.0021) but not 0 to 2 s (p = 0.30).\"\n  supp6m-x-female-mating-side-by-side-activity: \"**Result: reproduced.** During mating, MU females have higher side-by-side activity (402 traces, the supplement's count; peak p = 0.044, AUC p = 0.0145, medians higher in MU); non-AG (p = 0.53, 0.72) and AG sniffs (p = 0.57, 0.66) do not differ.\"\n  fig2b-female-partner-preference: \"**Result: reproduced.** Stimulus main effect F(1,16) = 107.1, p < 0.0001 (paper 109.4); partner exceeds stranger in all 8 WT and all 10 MU females (Sidak p = 0.0002 and 0.0004).\"\n  fig2c-female-side-by-side-index-no-difference: \"**Result: partially reproduced.** The genotypes do not differ (EMD permutation p = 0.44, 0.44 to 0.44 over the five seeds) and both medians are above 0 (WT 0.93, MU 0.997), but the EMD is 0.095, outside 0.079 +/- 0.0079.\"\n  fig2d-e-female-stranger-chamber-entries: \"**Result: not reproduced.** The genotype by chamber term of the generalized Poisson GLM has p = 0.70; MU females enter the stranger chamber about as often as the partner's (mean 13.8 against 14.7, Sidak p = 0.999). The entry index EMD is 0.092 with permutation p = 0.53 (0.53 over the five seeds). The supplement's test on the partner minus stranger difference gives p = 0.17.\"\n  supp7c-female-stranger-side-by-side-avoidance: \"**Result: reproduced.** All 8 WT females have at least 2 side-by-side events with the stranger (2 to 127); 5 of 10 MU females have none, and the generalized Poisson GLM gives fewer in MU (p = 0.0022).\"\n  fig2f-h-female-stranger-activity-lower: \"**Result: partially reproduced.** Trace counts match the legend within 4 (537, 444, 730, 308). The interaction holds for peak (p = 0.030) and AUC (p = 0.011), MU stranger is below MU partner (Sidak p = 0.0022 and 0.0001) and WT and MU partner do not differ (p = 1.0 and 0.97), but MU stranger is not below WT stranger (Sidak p = 0.37 and 0.56).\"\n  fig2i-k-partner-chamber-entry-auc: \"**Result: not reproduced.** Under the Methods' filter (the criterion's reading), AUC has a stimulus effect (p = 0.0053, partner higher) but also a genotype by stimulus interaction (p = 0.0145). Under the code's filter, a variant whose trace counts (185, 197, 159, 120) match the legend's (184, 182, 160, 115), the stimulus effect holds (p < 0.0001) without an interaction (p = 0.12).\"\n  fig2l-n-mutant-female-stranger-exit-activity: \"**Result: partially reproduced.** The peak interaction holds under both filters (p = 0.022 Methods, 0.012 code), but MU stranger exits do not exceed WT stranger exits (Sidak p = 0.71 and 0.61 for peak); the code filter's counts (190, 201, 153, 124) are near the legend's (187, 195, 150, 121).\"\n  supp8-male-mating-no-difference: \"**Result: not reproduced.** No percent-time measure (t test p = 0.23 to 0.59) and no neural measure (p = 0.15 to 0.89) differs by genotype, but the generalized Poisson GLM finds differences in the counts of AG sniffs (p = 0.016) and side-by-side events (p = 0.047).\"\n  fig3b-male-partner-preference-disrupted: \"**Result: reproduced.** Genotype by stimulus F(1,17) = 4.74, p = 0.044 (paper 4.93, 0.040); WT males prefer the partner (10 of 10, Sidak p < 0.0001), MU males do not (6 of 9, Sidak p = 0.42).\"\n  fig3c-male-preference-index-distribution: \"**Result: reproduced.** Social index EMD = 0.660, p = 0.013 (paper 0.64, 0.014); side-by-side index EMD = 0.655, p = 0.017 (0.014 to 0.019 over the five seeds). The paper's 0.068 for the second is likely a misprint of a value near 0.65.\"\n  fig3c-male-preference-subgroups: \"**Result: reproduced.** 5 of 9 MU males (55.6%) have a side-by-side index above 0.5 and 3 (33.3%) below -0.5; all 10 WT males are above 0.5 (minimum 0.83). The groups from the data are those the code names.\"\n  supp9c-f-male-chamber-transitions: \"**Result: reproduced.** Under every reading (Methods or code filter, groups by preference or genotype), AUC is higher at partner chamber entries (stimulus p = 0.0019 for the Methods filter by preference) and at stranger chamber exits (p = 0.030), with no group by stimulus interaction (p = 0.22 to 0.93).\"\n  fig3f-h-partner-activity-greater-wt-ppref: \"**Result: partially reproduced.** Group by stimulus p = 0.0003 (peak) and 0.0001 (AUC); partner exceeds stranger in WT (AUC Sidak p < 0.0001) and PPref (p < 0.0001); but PPref partner AUC does not exceed WT partner AUC after correction (Sidak p = 0.17, uncorrected 0.021).\"\n  fig3f-h-spref-minimal-difference: \"**Result: reproduced.** SPref partner and stranger do not differ (Sidak p = 0.89 peak, 1.0 AUC); SPref partner is below PPref partner (Sidak p = 0.0045 peak, 0.013 AUC).\"\n  fig3i-spref-smaller-difference-trend: \"**Result: reproduced.** SPref has the smallest mean partner minus stranger difference (peak -0.043, against 0.143 PPref and 0.036 WT); permutation p = 0.046 for peak (0.046 to 0.053 over the five seeds, all below 0.07) and 0.084 for AUC (paper 0.064 and 0.077).\"\n  fig3j-k-mutant-auc-difference-predicts-interaction: \"**Result: reproduced.** In all 9 MU males, r = 0.854 (p = 0.0034) with partner and r = -0.915 (p = 0.0005) with stranger interaction, both within tolerance; WT r = 0.25 (p = 0.49) and 0.06 (p = 0.87). Without V3975, r = 0.920 and -0.915.\"\n  supp11-male-chemoinvestigation-trajectories: \"**Result: not reproduced.** Side-by-side contact rises at reunion in both genotypes (Sidak p = 0.0003 WT, 0.0045 MU), but non-AG sniffing has a genotype by assay interaction from introduction to reunion (p = 0.0055; MU fall from 5.4% to 2.3%), and non-AG sniff activity rises at reunion only in WT males (AUC Sidak p = 0.0025; MU p = 0.86).\"\n  fig4b-mutant-males-more-social-at-intro: \"**Result: reproduced.** With V3975, MU males (33.3%) exceed WT males (15.1%), t(15) = 3.89, p = 0.0015 (paper t(15) = 3.62, p = 0.0028); with the 16 listed, t(14) = 3.45, p = 0.0039. PPref and SPref do not differ (permutation p = 1.0).\"\n  fig4c-intro-behavior-breakdown: \"**Result: reproduced.** Behavior main effect F(1.175, 15.28) = 11.48, p = 0.0029 (paper F(1.167, 15.16) = 10.37, p = 0.0043); SPref spend 73.0% of contact in side-by-side contact against 39.7% in PPref, and PPref 34.3% in AG sniffing against 9.7% (t tests p = 0.085 and 0.083).\"\n  fig4e-intro-behavior-predicts-ppt: \"**Result: reproduced.** With all 7 MU males, AG sniff share predicts PPT side-by-side with the partner positively (R2 = 0.844, p = 0.0034) and side-by-side share negatively (R2 = 0.759, p = 0.011), both within tolerance. With the supplement's x (percent of the introduction), R2 = 0.70 and 0.51.\"\n  fig4f-h-intro-non-ag-no-difference: \"**Result: reproduced.** 599 traces, as the paper's F(2,596) implies; group p = 0.34 for peak and 0.34 for AUC.\"\n  fig4i-k-intro-ag-activity-spref-higher: \"**Result: not reproduced.** 358 traces, as the paper's F(2,355) implies, but the AUC group effect has F = 2.57, p = 0.078 (paper 3.40, 0.035). SPref has the highest median and exceeds PPref at uncorrected p = 0.018 (Sidak 0.053).\"\n  fig4l-m-intro-ag-activity-predicts-ppt-huddling: \"**Result: reproduced.** In the 6 MU males, introduction AG sniff AUC predicts PPT side-by-side with the partner negatively (R2 = 0.896, p = 0.0042) and with the stranger positively (R2 = 0.689, p = 0.041), both within tolerance; in WT males p = 0.69 and 0.19.\"\n  fig4n-o-intro-activity-predicts-ppt-activity: \"**Result: partially reproduced.** In MU males the relation to PPT partner bout AUC is negative and significant (p = 0.023) but R2 = 0.762 is outside 0.88 +/- 0.088; in WT males p = 0.085.\"\n  side-by-side-preceded-by-sniffs: \"**Result: not reproduced.** No reading reaches 73.8% +/- 7.4: directly preceded 42.4% (all introductions), 33.4% (males), 32.3% (males of Fig. 4); within the bout 60.6%, 51.5% and 50.2%.\"\n  fig4p-q-spref-more-side-by-side-at-intro: \"**Result: partially reproduced.** Group permutation F = 8.63, p = 0.0059 (paper F = 8.63, p = 0.0062), with SPref highest (19.7%); SPref exceeds WT (Sidak p = 0.017) but not PPref (Sidak p = 0.27). The 95th percentile of side-by-side bout durations is 19.0 s in SPref, 6.8 s in PPref and 9.5 s in WT.\"\n  fig4r-t-transition-activity-spref-higher: \"**Result: reproduced.** 276 traces (paper 277); peak group F(2,273) = 4.96, p = 0.0077 (paper 4.34, 0.014), SPref highest median and above PPref (Sidak p = 0.0051; paper 0.0074).\"\n  supp11y-bb-transition-activity-predicts-preference: \"**Result: partially reproduced.** In MU males, transition peak predicts PPT side-by-side with the partner (R2 = 0.944, p = 0.0012) and stranger (p = 0.015); but in WT males the regressions on stranger side-by-side also reach p < 0.05 (peak p = 0.034, AUC p = 0.0098).\"\n  supp12a-e-rest-activity-decrease: \"**Result: not reproduced, resting on an assumption.** In the introduction (37 voles, the paper's t(36)), the median Delta F/F does not fall after the onset of 30 s or longer periods of no interaction (LME p = 0.41; per-animal change -0.0005, p = 0.66). Over all five assays (45 voles) it does (LME p = 0.0008; change -0.0033, p = 0.005).\"\n  supp12f-m-assay-start-increase: \"**Result: reproduced.** The pre-assay mean is 0.0229 (paper 0.0237); the signal is above it from the start of the assay, and the last significant second is 100 s. Against the paper's constant 0.0237 the last significant second is 87 s, outside the tolerance.\"\n  supp12o-r-tdtomato-no-motion-artifact: \"**Result: partially reproduced, resting on an assumption.** The mean z-scored tdTomato peak is 0.36 of the GCaMP peak at strikes but 0.59 at AG and 0.59 at non-AG sniffs, above the criterion's half. The tdTomato AUC is near 0 (0.18, -1.16, -3.58) against 161, 157 and 384 for GCaMP; the peak of a z-scored trace without a response is about 1.7 by construction.\"\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/long-2026; cat > requirements.in <<'EOF'
h5py
matplotlib
numpy
pandas
patsy
remfile
scipy
statsmodels
EOF
cat > entry.yaml <<'EOF'
schema_version: 1
name: long-2026
type: reproduction
title: Oxytocin receptor loss and NAc activity in pair-bonding prairie voles (Long et al. 2026)
description: Tests the findings of Long, Hughes, Kumar et al. (2026) on dandiset 001700, which holds
  NAc fiber photometry and hand-scored behavior of 45 wild-type and Oxtr 1-/- prairie voles across the
  introduction, mating, partner preference, reunion and stranger assays. It rebuilds the behavior
  statistics, the Markov transitions, the peri-event photometry comparisons and the per-animal
  regressions of Figures 1 to 4 and the supplement, after converting the behavior annotations from
  video media time to the photometry clock.
license: Apache-2.0
notebooks:
- path: reproduce_long_2026.ipynb
  title: Reproducing Long et al. (2026) from dandiset 001700
  runtime_minutes: 25
helpers:
- voles.py
related:
- id: dandi:001700/0.260729.2330
  relation: uses_data
- id: doi:10.1038/s41467-026-76876-8
  relation: reproduces
EOF
cd $TMPDIR; . env/bin/activate; uv pip install -q nbformat pyyaml 2>&1|tail -1; python build_nb.py && cd  && python tools/entry.py lock entries/long-2026 2>&1 | tail -5 && python tools/entry.py check entries/long-2026 2>&1 | tail -20
```

```
172 cells
wrote long-2026/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
```

**Agent**

The entry passes the check. Running the full notebook from a clean environment now (estimated 25 min).

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py run entries/long-2026 2>&1 | tail -20; date -u
```

```
Thu Dec 10 07:03:01 UTC 2026
Installed kernelspec registry-long-2026 in executed/long-2026/.venv/share/jupyter/kernels/registry-long-2026
pass  reproduce_long_2026.ipynb  (1101 s)

real	18m24.057s
user	4m57.233s
sys	0m16.529s
Thu Dec 10 07:21:25 UTC 2026
```

**Agent**

The notebook ran in 18 min. Checking the executed outputs against the conclusions.

**Agent calls Bash**

```bash
cd  ls executed/long-2026/; python - <<'EOF' > $TMPDIR/exec.txt
import nbformat
nb=nbformat.read("executed/long-2026/reproduce_long_2026.ipynb",4)
for c in nb.cells:
    if c.cell_type!="code": continue
    print("=====", c.metadata.get("tags"))
    for o in c.get("outputs",[]):
        if o.output_type=="stream": print(o.text)
        elif o.output_type=="error": print("ERROR", o.ename, o.evalue)
        elif "text/plain" in o.get("data",{}): print(o.data["text/plain"])
EOF
grep -c "" $TMPDIR/exec.txt; grep -n "ERROR" $TMPDIR/exec.txt; diff <(grep -v "^\[" $TMPDIR/full.log | grep -v "^=====" ) <(grep -v "^=====" $TMPDIR/exec.txt) | head -60
```

```
reproduce_long_2026.ipynb
result.json
1372
1,22c1
< 250 NWB files streamed from DANDI:001700/0.260729.2330 in 1 s; 6 duplicate copies set aside, 244 sessions kept
< 
< sub-V3878_ses-20190911T132939_obj-16cayc1_image.nwb / 6k2fn5_image.nwb: assay control_sociability_test, annotations identical True, dFF identical True (lengths 165535 and 165535), raw samples 10593792 and 10593792
< sub-V4011_ses-20190927T121022_obj-1vm2pdy_image.nwb / i0laen_image.nwb: assay control_sociability_test, annotations identical True, dFF identical True (lengths 134051 and 134051), raw samples 8578560 and 8578560
< sub-V4058_ses-20191001T140326_obj-1bl8gsh_image.nwb / 2i9jaq_image.nwb: assay PPT, annotations identical True, dFF identical True (lengths 1164211 and 1164211), raw samples 74508800 and 74508800
< sub-V4485_ses-20191105T160457_obj-11nluil_image.nwb / hgdkgk_image.nwb: assay PPT, annotations identical True, dFF identical True (lengths 1117001 and 1117001), raw samples 71487488 and 71487488
< sub-V5161_ses-20200113T115148_obj-7ck4nc_image.nwb / a076dg_image.nwb: assay PPT, annotations identical True, dFF identical True (lengths 1060212 and 1060212), raw samples 67852800 and 67852800
< sub-V9936_ses-20201005T152629_obj-2qqi1j_image.nwb / jdmgb_image.nwb: assay control_sociability_test, annotations identical True, dFF identical False (lengths 120793 and 69630), raw samples 7730176 and 7730176
< 
<              count    min    50%     max
< assay                                   
< intro         41.0  13.87  17.60   42.24
< mating        41.0  14.16  16.62   30.07
< ppt           41.0  14.97  82.10  120.85
< reunion       41.0   9.27  42.69   69.77
< sociability   40.0   8.91  14.82   52.65
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; diff <(grep -v "^\[" full.log | grep -v "^=====" | grep -v "^\s*$") <(grep -v "^=====" exec.txt | grep -v "^\s*$") | sed -n '60,400p' | grep "^[<>]" | head -80; sed -n '/supp4e-k/,/survival/p' exec.txt | head -20; sed -n "/supp12o-r/,\$p" exec.txt
```

```
>                  n  voles  gcamp_peak  red_peak  gcamp_auc  red_auc  red/gcamp peak
> beh                                                                                
> AG sniff       916     37       3.263     1.913    161.295    0.183           0.586
> non-AG sniff  1473     37       3.261     1.909    157.225   -1.164           0.585
> strike         389     20       5.000     1.779    383.928   -3.576           0.356
> Peak of z for a trace with no response is positive by construction (max of noise); per behavior, median tdTomato peak: {'AG sniff': 1.734, 'non-AG sniff': 1.736, 'strike': 1.731}
===== ['claim:supp4e-k-mutant-males-no-strikes']
      count      mean       std  min  25%  50%  75%  max
geno                                                    
MU      9.0  0.000000  0.000000  0.0  0.0  0.0  0.0  0.0
WT     11.0  1.090909  1.758098  0.0  0.0  1.0  1.0  6.0
MU males with any strike: 0 of 9 ; WT males with any strike: 6 of 11
(a) generalized Poisson GLM, genotype: z = -0.00, p = 1, converged True
(b) binomial test of the MU proportion 0/9 against the WT proportion 6/11: p = 0.000828
variant, Fisher exact test: p = 0.0141

===== ['claim:survival-auc-predicts-latency-wt-males']
===== ['claim:supp12o-r-tdtomato-no-motion-artifact']
tdTomato channel of 37 introductions streamed and demodulated in 150 s; modulation peaks at [np.float64(314.0), np.float64(320.0), np.float64(359.8), np.float64(359.9), np.float64(360.0), np.float64(360.2)] Hz

[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls questions | head; f=$(ls questions/*.yaml | head -1); head -40 $f; ls schemas; grep -n "findings\|severity\|notebook\|output\|versions" attempts/fouke-2025-01.yaml | head -20
```

```
README.md
adams-2017.yaml
allen-2026.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
asari-2009.yaml
ashworth-2025.yaml
athalye-2023.yaml
bech-2026.yaml
bellvila-2026.yaml
# Questions from attempt adams-2017-01 (author revision after verifier round 1, 2026-12-03) about
# the claims file claims/adams-2017.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: physionet:tappy
paper: doi:10.1371/journal.pone.0188226
questions:
- claim: fig9-group-b-probabilities
  asked: 2026-12-03
  question: The criterion lets the Welch ANOVA group the Group B subjects by (a) true status or (b)
    predicted class, and counts a match under either. The Results sentence speaks of "the
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json; s=json.load(open('schemas/attempt.schema.json'))
print(json.dumps(s['properties']['findings'],indent=0)[:2500]); print(list(s['properties'].keys())); print(s.get('required'))
print(json.dumps(s['properties']['provenance'],indent=0)[:1500])
"; grep -n "finding" -A12 attempts/fouke-2025-01.yaml | sed -n '1,40p' | grep -v "^--$" | tail -30
```

```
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
"methods_unavailable",
"format_error",
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json; s=json.load(open('schemas/attempt.schema.json'))
o=s['properties']['outcomes']['items']; print(o.get('required')); print(list(o['properties'].keys()))
print(json.dumps(o['properties']['measured'])[:600])
i=s['properties']['inputs']['items']; print(i.get('required'), list(i['properties'].keys()))
d=s['properties']['datasets']['items']; print(d.get('required'), list(d['properties'].keys()))
f=s['properties']['findings']['items']['properties']; print(list(f.keys()))
"
```

```
['claim', 'outcome']
['claim', 'outcome', 'blocked_by', 'notes', 'notebook', 'output', 'measured', 'deviations', 'assumed', 'seed_sensitive', 'proposed']
{"description": "The values obtained, for claims with expected values: one number, or one per expected value, in the same order.", "oneOf": [{"type": "number"}, {"type": "array", "minItems": 1, "items": {"type": "number"}}]}
['what', 'source'] ['what', 'source']
['archive', 'id', 'version', 'relation'] ['archive', 'id', 'version', 'modified', 'doi', 'relation']
['kind', 'statement', 'found', 'about', 'severity', 'datasets', 'versions', 'fixed_in', 'notebook', 'output']
```

**Agent calls Bash**

```bash
grep -n "Side-by-side preference index\|side-by-side contact preference\|EM Distance" $TMPDIR/supp1.txt | cut -c1-250
```

```
88:c | Partner preference index | None | Permutation test on Earth-Movers Distance | Genotype | None | Observed EM Distance = 0.0791788831 | 0.5227 | 10000 iterations | WT: 0.93097401 | Oxtr-/-: 0.997973439
93:e | Chamber preference index | None | Permutation test on Earth-Movers Distance | Genotype | None | Observed EM Distance = 0.143044993 | 0.0175 | 10000 iterations | WT: 0.000575209 | Oxtr-/-: 0.192028986
125:c | Social preference index | None | Permutation test on Earth-Movers Distance | Genotype | None | Observed EM Distance = 0.63768867 | 0.0138 | 10000 iterations | 0.919537040086615 | 0.606860968609701
126:Side-by-side preference index | None | Permutation test on Earth-Movers Distance | Genotype | None | Observed EM Distance = 0.6753827 | 0.0191 | 10000 iterations | 0.95205226305135 | 0.801206287724254
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/make_record.py",
 "content": "import yaml\n\nR = yaml.safe_load(open(\"/tmp/claude-1001/results.yaml\"))\nNB = \"reproduce_long_2026.ipynb\"\n\nCLOCK = (\"Annotation times are converted from BORIS media time to the timestamp of their video frame, as the paper's code \"\n         \"does (getInterpTimes.m); the files store the media times (finding 1).\")\nLME = (\"The LME is a random-intercept model per vole fit by maximum likelihood, with F tests on N minus p denominator \"\n       \"degrees of freedom, MATLAB fitlme's defaults for the paper's runLME.m; an assumption about the code's settings.\")\nPRISM = (\"The paper's Prism tests are reimplemented: type III two-way ANOVA with Sidak post hoc tests on the pooled \"\n         \"error; two-way repeated measures ANOVA on the animals with both conditions, with paired and unpaired t tests \"\n         \"Sidak corrected over four comparisons as its post hoc tests.\")\nEXCL = (\"Animals are excluded per assay as Supplementary File 1, sheet 'Voles utilized', lists (a method detail from the \"\n        \"paper's supplement, author step 1.6).\")\n\nnotes = {\n \"dataset-groups-link\": (\"Introduction voles after the exclusions: WT female 8, MU female 9, WT male 11, MU male 9, as Fig. 1f. \"\n   \"AG sniff traces 268, 160, 219, 259 (FWT, FMU, MWT, MMU), 31% to 41% below the legend's 393, 272, 358, 435. Non-AG \"\n   \"sniff traces 393, 276, 361, 437, within 1.5% of those. The paper's F denominator df (901 for Fig. 1o, 1454 for \"\n   \"Fig. 1r) imply 905 AG and 1458 non-AG traces, against 906 and 1467 here; so the legend's n lists for 1n and 1q \"\n   \"are swapped (finding 6), and with that the counts match. Asked as a question to a reader. Per-group median \"\n   \"percent social time 28.6, 9.9, 13.2, 28.1 against the supplement's 30.4, 9.3, 13.0, 28.6.\"),\n \"fig1f-social-time-sex-by-genotype\": (\"Raw: interaction F(1,33) = 37.85, p = 6.2e-07; Sidak FWT > FMU p = 0.0004, \"\n   \"MMU > MWT p = 0.0005. Log: F = 32.89, p = 2.1e-06. Rank: F = 41.03. Paper F = 40.42. No included vole is a 3 MAD outlier.\"),\n \"fig1g-i-behaviors-sex-by-genotype\": (\"Interaction p: non-AG 0.0011 raw, 0.00089 log (supplement's transform, F = 13.34 \"\n   \"against 13.62); AG 7.3e-05 raw, rank F = 28.05 (the supplement's transform and value); side-by-side 0.00018 raw, \"\n   \"log F = 21.61 against 21.58. MU females have the lower mean in each. Male MU over WT: side-by-side raw Sidak p = 0.001, \"\n   \"AG rank p = 0.027, non-AG not significant.\"),\n \"fig1j-contact-breakdown\": \"Three-way term p = 0.0044 raw (paper 0.0045), 0.0012 Box-Cox; sex by behavior p < 0.0001.\",\n \"fig1k-bout-initiation-no-interaction\": \"Three-way term F(2,99) = 0.45, p = 0.64 (paper 0.65); behavior p < 0.0001.\",\n \"fig1m-markov-ag-to-side-by-side\": (\"AG sniff to side-by-side: F = 14.20, permutation p = 0.0008, Sidak over 12 \"\n   \"transitions p = 0.0096; over the five seeds 0.0096 to 0.0155. Means 0.144 WT female, 0.036 MU female; WT against MU \"\n   \"female t test Sidak p = 0.0043, the supplement's value.\"),\n \"fig1n-p-ag-sniff-female-activity-lower\": (\"906 traces. AUC: interaction F(1,902) = 7.75, p = 0.0055; FWT > FMU Sidak \"\n   \"p = 0.022 (Box-Cox medians 64.52, 59.95); MWT vs MMU Sidak p = 0.66. Peak: interaction p = 0.017; FWT vs FMU Sidak \"\n   \"p = 0.081; males 0.86. Holds for AUC only.\"),\n \"fig1q-s-non-ag-sniff-no-difference\": \"1467 traces; interaction p = 0.64 (peak) and 0.64 (AUC); F = 0.22 and 0.22.\",\n \"fig1-side-by-side-bouts-no-difference\": \"470 traces; interaction p = 0.97 (peak), 0.80 (AUC); within-sex Sidak p at least 0.74.\",\n \"supp4e-k-mutant-males-no-strikes\": (\"0 of 9 MU males strike; 6 of 11 WT (mean 1.09). Reading (b), binomial test of 0/9 \"\n   \"against 6/11: p = 0.0008. Reading (a), generalized Poisson GLM: z = 0, p = 1, degenerate since every MU count is 0. \"\n   \"Fisher's exact test, a variant: p = 0.014.\"),\n \"survival-auc-predicts-latency-wt-males\": (\"The paper's mixed-effects Cox regression (R coxme) cannot be installed in the \"\n   \"entry's locked Python environment; statsmodels and lifelines fit no frailty Cox model. The notebook shows a Cox \"\n   \"regression stratified by vole for the four readings, which is not the paper's model: three-way term p = 0.46 to \"\n   \"0.80; WT male AUC hazard ratio 0.85 to 0.88.\"),\n \"supp5-female-reunion-ag-investigation\": (\"Females with both assays (WT 7, MU 9). Interaction F(1,14) = 22.79, p = 0.0003. \"\n   \"WT 7.35% to 2.30%, Sidak p = 0.0006; MU 2.72% to 2.53%, p = 0.9985; WT vs MU at reunion p = 0.996. The supplement's \"\n   \"LME over three assays, a variant: interaction p < 0.0001.\"),\n \"supp5d-female-side-by-side-reunion\": \"WT 6.7% to 42.0% (Sidak p = 0.0075); MU 1.9% to 33.3% (p = 0.0039).\",\n \"supp5e-g-female-non-ag-activity-reunion\": (\"Two-assay model: MU reunion > intro AUC Sidak p = 0.0005, peak 0.016; WT \"\n   \"AUC 0.12, peak 0.999. Three-assay model: MU AUC 0.0016, peak 0.071; WT AUC 0.21, peak 1.0. Holds in MU only under \"\n   \"both readings.\"),\n \"supp5h-q-female-activity-similar-after-bonding\": (\"WT vs MU Sidak p at reunion and stranger rejection, AG and non-AG, \"\n   \"peak and AUC, in the two- and three-assay models: 0.11 to 1.0. An extra reunion and stranger model, not a reading \"\n   \"of the criterion, gives 0.048 for non-AG AUC at stranger rejection.\"),\n \"supp5c-female-stranger-ag-investigation\": \"WT 7.35% to 2.58% (Sidak p = 0.030); MU 2.72% to 2.68% (p = 1.0); interaction p = 0.0028.\",\n \"supp6-female-mating-no-genotype-difference\": (\"WT 8, MU 10 females. Percent time t tests p = 0.38 to 0.82 (Welch and \"\n   \"Mann-Whitney similar). Generalized Poisson GLM on counts: side-by-side events p = 0.040 (medians 120.5 WT, 79.5 MU); \"\n   \"other counts p = 0.14 to 0.90. The supplement tests no side-by-side count; without it the claim would hold.\"),\n \"supp6g-l-mounting-activity-decrease\": (\"Without the 2 s rule (729 mounts, 245 followed by intromission): 0 to 2 s mean z \"\n   \"-0.77 vs -0.46, LME on Box-Cox AUC p = 0.0065; 0 to 5 s -1.12 vs -0.41, p = 2.3e-05. With the 2 s rule (135 mounts, \"\n   \"9 followed by intromission): 0 to 2 s p = 0.30; 0 to 5 s p = 0.0021.\"),\n \"supp6m-x-female-mating-side-by-side-activity\": (\"Side-by-side: 402 traces (the supplement's F(1,402) count is 404 less \"\n   \"2), peak F = 4.08, p = 0.044; AUC F = 6.03, p = 0.0145 (supplement 0.041 and 0.022), higher in MU. Non-AG p = 0.53 \"\n   \"and 0.72; AG p = 0.57 and 0.66.\"),\n \"fig2b-female-partner-preference\": (\"WT 8, MU 10 (V6413's two files pooled). Stimulus F(1,16) = 107.1 (paper 109.4); \"\n   \"partner > stranger in 8/8 WT (Sidak p = 0.0002) and 10/10 MU (p = 0.0004). WT partner median 67.4% (supplement 67.6%).\"),\n \"fig2c-female-side-by-side-index-no-difference\": (\"EMD = 0.095 (expected 0.079 +/- 0.0079), permutation p = 0.443 \"\n   \"(0.437 to 0.443 over five seeds). Median index WT 0.93, MU 0.997 (supplement 0.931 and 0.998). Absence holds; the \"\n   \"EMD is outside tolerance.\"),\n \"fig2d-e-female-stranger-chamber-entries\": (\"Entries WT partner 24.0, stranger 27.1; MU 14.7, 13.8 (means). GLM genotype \"\n   \"by chamber z = -0.38, p = 0.70; MU stranger vs partner Sidak p = 0.999. Supplement's GLM on the difference: p = 0.17. \"\n   \"Entry index EMD 0.092, p = 0.525 to 0.534 over five seeds (supplement EMD 0.143, p = 0.0175, median index WT 0.0006, \"\n   \"MU 0.19, against -0.035 and 0.071 here). Entries are counted as the first event on a side after a Center event.\"),\n \"supp7c-female-stranger-side-by-side-avoidance\": (\"WT counts 2 to 127 (all 8 at least 2); 5 of 10 MU have 0; GLM p = 0.0022.\"),\n \"fig2f-h-female-stranger-activity-lower\": (\"Traces 537, 444, 730, 308 (legend 539, 444, 732, 304). Peak: interaction \"\n   \"p = 0.030; MU str < MU partner Sidak 0.0022; MU str vs WT str 0.37; WT vs MU partner 1.0. AUC: interaction p = 0.011; \"\n   \"0.0001; 0.56; 0.97. Two of the three post hoc results hold for both measures.\"),\n \"fig2i-k-partner-chamber-entry-auc\": (\"Methods filter: AUC stimulus F = 7.84, p = 0.0053, partner higher; genotype by \"\n   \"stimulus p = 0.0145 (peak 0.28). Traces 112, 147, 102, 76. Code filter (variant): traces 185, 197, 159, 120 against \"\n   \"the legend's 184, 182, 160, 115; AUC stimulus p < 0.0001, interaction p = 0.12, peak interaction 0.71 (paper 0.76). \"\n   \"The paper's counts fit the code's filter, under which the claim holds.\"),\n \"fig2l-n-mutant-female-stranger-exit-activity\": (\"Methods filter: peak interaction p = 0.022, AUC 0.098; MU vs WT \"\n   \"stranger Sidak p = 0.71 (peak), 0.48 (AUC). Code filter: traces 190, 201, 153, 124 (legend 187, 195, 150, 121); \"\n   \"peak interaction 0.012, AUC 0.047; MU vs WT stranger 0.61 and 0.31. Medians of MU stranger exits are the highest.\"),\n \"supp8-male-mating-no-difference\": (\"WT 12, MU 11. Percent time t tests p = 0.23 to 0.59. Counts: AG sniffs p = 0.016, \"\n   \"side-by-side p = 0.047, others 0.28 to 0.79. Neural (non-AG, AG, side-by-side, mount without the 2 s rule): \"\n   \"p = 0.15 to 0.89; with the rule, 2 mounts remain. The supplement tests percent time, bouts and neural measures only.\"),\n \"fig3b-male-partner-preference-disrupted\": (\"WT 10, MU 9. Interaction F(1,17) = 4.74, p = 0.044; WT 10/10 partner > \"\n   \"stranger, Sidak p < 0.0001; MU 6/9, p = 0.42.\"),\n \"fig3c-male-preference-index-distribution\": (\"Social index EMD 0.660, p = 0.013 (0.012 to 0.013 over five seeds); \"\n   \"side-by-side index EMD 0.655, p = 0.017 (0.014 to 0.019). Supplement: 0.638 and 0.675.\"),\n \"fig3c-male-preference-subgroups\": (\"Side-by-side index above 0.5 in 5 of 9 MU (55.6%), below -0.5 in 3 (33.3%: V5161, \"\n   \"V5168, V5457, the code's SPref); V3975 at 0.08; all 10 WT above 0.5 (0.83 to 0.999).\"),\n \"supp9c-f-male-chamber-transitions\": (\"Every reading reproduces. Methods filter, groups by preference: entries AUC \"\n   \"stimulus p = 0.0019 (partner higher), interaction 0.93; exits AUC stimulus p = 0.030 (stranger higher), interaction \"\n   \"0.22. Interactions over all readings p = 0.087 to 0.93.\"),\n \"fig3f-h-partner-activity-greater-wt-ppref\": (\"Traces 946/1210, 299/502, 105/827 (legend 932/1193, 296/500, 111/821). \"\n   \"Interaction p = 0.0003 (peak), 0.0001 (AUC). Partner > stranger: WT Sidak 0.0038 (peak), < 0.0001 (AUC); PPref \"\n   \"< 0.0001 both. PPref partner > WT partner AUC: uncorrected p = 0.021, Sidak 0.17.\"),\n \"fig3f-h-spref-minimal-difference\": \"SPref partner vs stranger Sidak 0.89 (peak), 1.0 (AUC); PPref > SPref partner 0.0045 and 0.013.\",\n \"fig3i-spref-smaller-difference-trend\": (\"Mean differences peak: SPref -0.043, PPref 0.143, WT 0.036. Permutation p \"\n   \"peak 0.046 (0.046 to 0.053 over five seeds), AUC 0.084 (0.078 to 0.089).\"),\n \"fig3j-k-mutant-auc-difference-predicts-interaction\": (\"MU 9: r = 0.854 (p = 0.0034) partner, -0.915 (p = 0.0005) \"\n   \"stranger. MU 8 without V3975: 0.920 and -0.915. WT: 0.248 (p = 0.49), 0.058 (p = 0.87).\"),\n \"supp11-male-chemoinvestigation-trajectories\": (\"Genotype by assay, intro to reunion: AG p = 0.21, non-AG p = 0.0055 \"\n   \"(MU 5.4% to 2.3%, Sidak 0.0056); intro to stranger: AG 0.46, non-AG 0.80. Side-by-side up at reunion: WT Sidak \"\n   \"0.0003, MU 0.0045. Non-AG activity reunion > intro: WT AUC Sidak 0.0025 (two-assay), 0.0020 (three-assay); MU 0.86 \"\n   \"and 0.99. One of the three parts holds.\"),\n \"fig4b-mutant-males-more-social-at-intro\": (\"17 males (V3975 included): t(15) = 3.89, p = 0.0015; 16: t(14) = 3.45, \"\n   \"p = 0.0039. Means WT 15.1%, PPref 29.4%, SPref 32.2%. PPref vs SPref permutation p = 1.0 (all five seeds); \"\n   \"three-group F = 5.66, p = 0.011 to 0.014.\"),\n \"fig4c-intro-behavior-breakdown\": (\"Behavior F(1.175, 15.28) = 11.48, p = 0.0029; side-by-side share SPref 73.0%, \"\n   \"PPref 39.7%; AG share PPref 34.3%, SPref 9.7%.\"),\n \"fig4e-intro-behavior-predicts-ppt\": (\"All 7 MU with both assays: AG share slope 1.34, R2 = 0.844, p = 0.0034; \"\n   \"side-by-side share slope -0.91, R2 = 0.759, p = 0.011. Leave-one-out side-by-side R2 0.50 to 0.87. With the \"\n   \"supplement's x (percent of the introduction): R2 = 0.70 and 0.51.\"),\n \"fig4f-h-intro-non-ag-no-difference\": \"599 traces (WT 339, PPref 137, SPref 123); group F(2,596) = 1.09, p = 0.34; AUC F = 1.08, p = 0.34.\",\n \"fig4i-k-intro-ag-activity-spref-higher\": (\"358 traces (WT 187, PPref 129, SPref 42, the legend's counts). AUC group \"\n   \"F(2,355) = 2.57, p = 0.078; peak F = 1.61, p = 0.20. SPref > PPref AUC uncorrected p = 0.018, Sidak 0.053.\"),\n \"fig4l-m-intro-ag-activity-predicts-ppt-huddling\": (\"MU (6): partner slope -6.0, R2 = 0.896, p = 0.0042; stranger \"\n   \"slope 1.8, R2 = 0.689, p = 0.041. WT (10): R2 = 0.022 (p = 0.69) and 0.205 (p = 0.19).\"),\n \"fig4n-o-intro-activity-predicts-ppt-activity\": (\"MU partner slope -0.94, R2 = 0.762, p = 0.023; MU stranger R2 = 0.105, \"\n   \"p = 0.53; WT partner R2 = 0.326, p = 0.085; WT stranger p = 0.47.\"),\n \"side-by-side-preceded-by-sniffs\": (\"(a)(i) 42.4%, (a)(ii) 60.6%, (b)(i) 33.4%, (b)(ii) 51.5%, (c)(i) 32.3%, (c)(ii) \"\n   \"50.2%; none within 73.8 +/- 7.38.\"),\n \"fig4p-q-spref-more-side-by-side-at-intro\": (\"Means WT 6.2%, PPref 8.7%, SPref 19.7%. Permutation F = 8.63, p = 0.0059 \"\n   \"(0.0059 to 0.0066 over five seeds); SPref vs WT Sidak 0.017 (0.017 to 0.022), vs PPref 0.27. Bout 95th percentile \"\n   \"SPref 19.0 s, PPref 6.8 s, WT 9.5 s (no test in the legend).\"),\n \"fig4r-t-transition-activity-spref-higher\": (\"276 traces (WT 96, PPref 98, SPref 82; legend 97, 98, 82). Peak F(2,273) \"\n   \"= 4.96, p = 0.0077; SPref > PPref Sidak 0.0051; SPref vs WT 0.27. AUC p = 0.047.\"),\n \"supp11y-bb-transition-activity-predicts-preference\": (\"MU (6): peak vs partner R2 = 0.944, p = 0.0012; vs stranger \"\n   \"p = 0.015; AUC p = 0.0069 and 0.041. WT (10): peak vs stranger R2 = 0.45, p = 0.034; AUC vs stranger R2 = 0.59, \"\n   \"p = 0.0098; vs partner p = 0.69 and 0.73.\"),\n \"supp12a-e-rest-activity-decrease\": (\"Introduction: 419 rest onsets, 37 voles; median dFF pre -0.0040, post -0.0040; \"\n   \"LME p = 0.41 (per trace), 0.57 (per vole); per-animal change -0.0005, t(36) = -0.44, p = 0.66. All five assays: 1181 \"\n   \"onsets, 45 voles; LME p = 0.0008; change -0.0033, t(44) = -2.95, p = 0.005. The paper's t(36) and F(1,1118) imply 37 \"\n   \"animals and about 560 onsets.\"),\n \"supp12f-m-assay-start-increase\": (\"194 animal-assay PETHs. Pre-assay mean 0.0229. Mean dFF 0.067 at 0 s, 0.076 at 10 s, \"\n   \"0.054 at 30 s, 0.037 at 60 s, 0.038 at 100 s. Above the data's constant: significant at 82 of 180 s, first gap at \"\n   \"59 s, last significant 100 s. Against 0.0237: last significant 87 s.\"),\n \"supp12o-r-tdtomato-no-motion-artifact\": (\"tdTomato/GCaMP mean peak: AG 0.586, non-AG 0.585, strike 0.356. Mean AUC \"\n   \"tdTomato 0.18, -1.16, -3.58 against GCaMP 161, 157, 384. Modulation peaks at 314 to 360 Hz across files.\"),\n}\n\nmeasured = {\n \"fig2c-female-side-by-side-index-no-difference\": 0.0949,\n \"fig3c-male-preference-subgroups\": [55.6, 33.3],\n \"fig3j-k-mutant-auc-difference-predicts-interaction\": [0.854, -0.915],\n \"fig4e-intro-behavior-predicts-ppt\": [0.844, 0.759],\n \"fig4l-m-intro-ag-activity-predicts-ppt-huddling\": [0.896, 0.689],\n \"fig4n-o-intro-activity-predicts-ppt-activity\": 0.762,\n \"side-by-side-preceded-by-sniffs\": 42.4,\n \"supp12f-m-assay-start-increase\": 100,\n}\n\ndevs = {\n \"dataset-groups-link\": [\"The criterion's expected counts are the legend's for Fig. 1n; the paper's F df and its code say these belong to the non-AG panel. Tested as written; the other reading shown.\"],\n \"fig1f-social-time-sex-by-genotype\": [EXCL, PRISM],\n \"fig1g-i-behaviors-sex-by-genotype\": [EXCL, PRISM, \"Supplementary File 1 (sheet Figure 1) gives log for g and i and a rank transform for h; all three are shown.\"],\n \"fig1j-contact-breakdown\": [LME],\n \"fig1k-bout-initiation-no-interaction\": [LME],\n \"fig1m-markov-ag-to-side-by-side\": [\"States other than the four, point events and markers are dropped from each sequence before transitions are counted; the claims file's reading of makeMarkov.m.\", \"Group labels are shuffled among animals for the permutation; the interaction F is the type III 2 x 2 contrast.\"],\n \"fig1n-p-ag-sniff-female-activity-lower\": [CLOCK, LME, \"Onsets with any scored behavior in the 2 s before are dropped, the code's rule (transitionExportV2.m, preceding state 'No interaction' of at least 2 s, and removeIeiTraces) in a form that counts point events and states alike.\"],\n \"survival-auc-predicts-latency-wt-males\": [\"Not run with the paper's model; a stratified Cox model is shown and does not decide the outcome.\"],\n \"supp5-female-reunion-ag-investigation\": [PRISM, \"Supplementary File 1 gives an LME over three assays for this panel; shown as a variant.\"],\n \"supp5d-female-side-by-side-reunion\": [PRISM],\n \"supp5c-female-stranger-ag-investigation\": [PRISM],\n \"supp5e-g-female-non-ag-activity-reunion\": [LME, \"Supplementary File 1 settles the open reading: the paper's model had three assays (introduction, reunion, stranger).\"],\n \"supp6-female-mating-no-genotype-difference\": [\"Student t, Welch and Mann-Whitney tests are all shown; the generalized Poisson GLM is statsmodels' GeneralizedPoisson (p = 1).\"],\n \"supp6g-l-mounting-activity-decrease\": [\"Assumed: mount onsets without the 2 s clear baseline, as the code's saved tables are of 'Mounts and Trans to Mounts'; the other reading is shown and agrees over 0 to 5 s only.\", \"A mount is followed by intromission when the next scored behavior is an intromission.\"],\n \"fig2b-female-partner-preference\": [\"V6413's PPT in two files is pooled: times summed as percent of the 3 h assay.\", PRISM],\n \"fig2c-female-side-by-side-index-no-difference\": [\"EMD is the one-dimensional Wasserstein distance between the two genotypes' index values.\"],\n \"fig2d-e-female-stranger-chamber-entries\": [\"The generalized Poisson GLM has no random effect, as the criterion reads it.\"],\n \"fig2i-k-partner-chamber-entry-auc\": [\"Entries are the first event on a side after a Center event; the time is that event's onset.\"],\n \"fig2l-n-mutant-female-stranger-exit-activity\": [\"Exits are the first Center event after a side event.\"],\n \"supp8-male-mating-no-difference\": [\"Mount onsets are taken without the 2 s rule for the neural test (2 remain with it).\"],\n \"fig3f-h-partner-activity-greater-wt-ppref\": [LME, \"Sidak correction over the 9 pairwise comparisons that share a level.\"],\n \"fig3j-k-mutant-auc-difference-predicts-interaction\": [\"Per-animal AUC means come from the male PPT table transformed and cleaned with V3975 included.\"],\n \"fig4c-intro-behavior-breakdown\": [\"The Greenhouse-Geisser epsilon is computed from the within-group covariance of the behavior shares.\"],\n \"fig4e-intro-behavior-predicts-ppt\": [\"Supplementary File 1 gives the x as the percent of the introduction; shown as a variant (R2 0.70 and 0.51).\"],\n \"side-by-side-preceded-by-sniffs\": [\"Point events and markers are dropped before finding the preceding state.\"],\n \"supp12a-e-rest-activity-decrease\": [\"Assumed: the introduction, whose 37 animals match the paper's t(36); the all-assay reading is shown.\", \"One random intercept (per trace, and per vole, each shown) in place of the paper's two crossed random effects.\"],\n \"supp12f-m-assay-start-increase\": [\"One time point per second; the constant is the data's own pre-assay mean, as the criterion defines it, with the paper's 0.0237 shown.\"],\n \"supp12o-r-tdtomato-no-motion-artifact\": [\"Assumed: a quadrature lock-in at the spectral peak between 250 and 400 Hz, block-averaged over 64 samples, in place of the paper's FFT band method; the z-scored traces of a control signal should not depend much on it.\", \"Strike onsets are kept when no other strike falls in the 2 s before (Methods).\"],\n}\n\nouts = []\nfor cid, o in R[\"outcomes\"].items():\n    d = {\"claim\": cid, \"outcome\": o[\"outcome\"]}\n    if o.get(\"blocked_by\"):\n        d[\"blocked_by\"] = o[\"blocked_by\"]\n    d[\"notebook\"] = NB\n    d[\"output\"] = \"claim:\" + cid\n    if cid in measured:\n        d[\"measured\"] = measured[cid]\n    d[\"notes\"] = notes[cid]\n    dv = list(devs.get(cid, []))\n    if o[\"outcome\"] != \"blocked\" and CLOCK not in dv and cid not in (\"fig1f-social-time-sex-by-genotype\",):\n        dv = [CLOCK] + dv\n    if dv:\n        d[\"deviations\"] = dv\n    if o.get(\"assumed\"):\n        d[\"assumed\"] = True\n    outs.append(d)\n\nrec = {\n \"schema_version\": 3,\n \"id\": \"long-2026-01\",\n \"datasets\": [{\"archive\": \"dandi\", \"id\": \"001700\", \"version\": \"0.260729.2330\", \"doi\": \"10.48324/dandi.001700/0.260729.2330\", \"relation\": \"primary\"}],\n \"paper\": \"doi:10.1038/s41467-026-76876-8\",\n \"date\": \"2026-12-10\",\n \"entry\": \"long-2026\",\n \"provenance\": {\"kind\": \"agent\", \"accountable\": {\"name\": \"CatalystNeuro\"},\n                \"agent\": {\"harness\": \"Claude Code\", \"model\": \"claude-opus-5-5\", \"protocol\": \"pilot-20\"},\n                \"runner\": {\"platform\": \"GitHub Actions\", \"url\": \"https://github.com/encorescience/encore-registry/actions/runs/48480515973\"}},\n \"inputs\": [{\"what\": (\"Method details only, no data: the conversion of BORIS times to video frame times (getInterpTimes.m), \"\n                      \"the event filter (transitionExportV2.m) and the panel settings of figure_1.m, read to settle details \"\n                      \"the claims file leaves open.\"),\n             \"source\": \"https://github.com/manolilab/Long_et_al_NatComms2026 at commit b011f342c34af63369fa1fa9395b61f26fcecf2b\"}],\n \"outcomes\": outs,\n \"findings\": [\n  {\"kind\": \"metadata_error\", \"about\": \"data\", \"severity\": \"critical\",\n   \"statement\": (\"The behavior annotations (intervals/raw_manual_behavior_annotations) are not on the photometry clock. \"\n                 \"They equal the BORIS scoring times, media time at an assumed 20 frames/s, while the video frames, \"\n                 \"timestamped in the same files, were taken at 19.43 to 19.85 frames/s and start 0.5 to 5 s into the \"\n                 \"recording. Taken as session times, the annotations lag the Delta F/F by 9 to 42 s at the end of an \"\n                 \"introduction and by up to 121 s in a PPT; the mean AG sniff response of WT females is 0.075 z with the \"\n                 \"stored times and 1.375 z with frame times. Nothing in the files says the times are media times; the \"\n                 \"paper's code converts them through the frame timestamps.\"),\n   \"notebook\": NB, \"output\": \"finding-clock\", \"versions\": [\"0.260729.2330\"]},\n  {\"kind\": \"other\", \"about\": \"data\", \"severity\": \"critical\",\n   \"statement\": (\"Six sessions are deposited twice, as files that differ only by an obj- suffix: three PPTs (V4058, \"\n                 \"V4485, V5161) and three control sociability tests (V3878, V4011, V9936). Five pairs are identical; \"\n                 \"the V9936 pair has the same annotations and raw data but Delta F/F series of 120793 and 69630 samples. \"\n                 \"An analysis over files counts these animals twice.\"),\n   \"notebook\": NB, \"output\": \"finding-duplicates\", \"versions\": [\"0.260729.2330\"]},\n  {\"kind\": \"metadata_insufficient\", \"about\": \"data\", \"severity\": \"minor\",\n   \"statement\": (\"V6413's PPT is split over two files (6315 s and 2909 s after their assay start markers), each with a \"\n                 \"duration of 10800 s in its metadata and nothing linking them.\"),\n   \"notebook\": NB, \"output\": \"finding-split-ppt\", \"versions\": [\"0.260729.2330\"]},\n  {\"kind\": \"selection_undocumented\", \"about\": \"data\", \"severity\": \"minor\",\n   \"statement\": (\"The files carry exclude_flag False everywhere, while the paper excluded animals per assay for \"\n                 \"behavioral outliers, poor signal and equipment failure (Supplementary File 1, 'Voles utilized'); \"\n                 \"the dataset holds those sessions without marking them, and a user needs the supplement to form the \"\n                 \"paper's groups. The files also hold a control sociability test the paper does not describe.\"),\n   \"notebook\": NB, \"output\": \"sanity\", \"versions\": [\"0.260729.2330\"]},\n  {\"kind\": \"paper_inconsistency\",\n   \"statement\": (\"The trace counts printed in the Fig. 1 legend for the AG sniff panels (393, 272, 358, 435) and the \"\n                 \"non-AG panels (269, 160, 219, 257) are swapped: the F tests of the same legend have 901 and 1454 \"\n                 \"denominator df, which fit 905 and 1458 traces, and the paper's code takes AG sniffs as 'Sniff', whose \"\n                 \"counts here are 906, against 1467 for non-AG.\")},\n  {\"kind\": \"paper_inconsistency\",\n   \"statement\": (\"The Fig. 1 legend prints the same statistic for peak and AUC (F 1,901 = 7.14, p = 0.0077); \"\n                 \"Supplementary File 1 gives F = 13.08, p = 0.0003 for AUC. The Fig. 3c legend prints EMD = 0.068 for \"\n                 \"the side-by-side index, where Supplementary File 1 gives 0.675.\")},\n  {\"kind\": \"code_mismatch\",\n   \"statement\": (\"For PPT chamber entries and exits, the Methods exclude events with a strike or chamber transition in \"\n                 \"the 2 s baseline, while the code keeps all events 2 s apart from the previous one of the same kind. \"\n                 \"The legend's trace counts for Fig. 2i to 2n fit the code's rule (185, 197, 159, 120 here against 184, \"\n                 \"182, 160, 115), not the Methods' (112, 147, 102, 76), and the outcome of fig2i-k depends on the choice.\")},\n  {\"kind\": \"methods_unavailable\",\n   \"statement\": (\"Questions for the authors. (1) Supp. Fig. 12a to e: how was quiet rest scored, and which assays \"\n                 \"entered? Read here as no interaction lasting 30 s or more in the introduction (37 animals, as t(36)); \"\n                 \"over all assays the decrease holds, in the introduction it does not. (2) Supp. Fig. 6g to l: were \"\n                 \"mount onsets required to have 2 s without other behavior? Assumed not, from the code's table names. \"\n                 \"(3) Results, last paragraph of the section on trajectories: how was the 73.8% of side-by-side events \"\n                 \"preceded by sniffs computed? No reading tried gives more than 61%. (4) The survival regressions' R \"\n                 \"code is not released, nor which bouts count as initiated by sniffing.\")},\n ],\n}\nyaml.safe_dump(rec, open(\"attempts/long-2026-01.yaml\", \"w\"),\n               sort_keys=False, width=100, allow_unicode=True)\nprint(\"ok\", len(outs))\n"
}
```

```
File created successfully at: /tmp/claude-1001/make_record.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR; python - <<'EOF'
p="results.yaml"; s=open(p).read()
rep=[("the generalized Poisson GLM is shown above.\"","the generalized Poisson GLM (reading a) is degenerate, z = 0 and p = 1, since every MU count is 0.\""),
("(402 traces, the supplement's count;","(402 traces, 2 fewer than the supplement's F(1,402) implies;"),
("(EMD permutation p = 0.44, 0.44 to 0.44 over the five seeds)","(EMD permutation p = 0.443, 0.437 to 0.443 over the five seeds)"),
("with permutation p = 0.53 (0.53 over the five seeds)","with permutation p = 0.525 (0.525 to 0.534 over the five seeds)"),
("with no group by stimulus interaction (p = 0.22 to 0.93)","with no group by stimulus interaction (p = 0.087 to 0.93 over the readings)")]
for a,b in rep:
    assert a in s, a; s=s.replace(a,b)
open(p,"w").write(s)
p="make_record.py"; s=open(p).read()
s=s.replace(' and cid not in ("fig1f-social-time-sex-by-genotype",)','')
s=s.replace("Side-by-side: 402 traces (the supplement's F(1,402) count is 404 less \"\n   \"2)","Side-by-side: 402 traces (the supplement's F(1,402) implies 404)")
open(p,"w").write(s)
EOF
grep -n "402 traces" make_record.py; . env/bin/activate; python make_record.py && python build_nb.py && cd  && python tools/entry.py check entries/long-2026 2>&1 | tail -20
```

```
63: "supp6m-x-female-mating-side-by-side-activity": ("Side-by-side: 402 traces (the supplement's F(1,402) implies 404), peak F = 4.08, p = 0.044; AUC F = 6.03, p = 0.0145 (supplement 0.041 and 0.022), higher in MU. Non-AG p = 0.53 "
ok 50
172 cells
0 error(s)
```

**Agent**

Record written and the check passes. Next: the question for a reader and the README, then the final run.

**Agent calls Bash**

```bash
cd  date -u; cat > questions/long-2026.yaml <<'EOF'
# Questions from attempt long-2026-01 (author, 2026-12-10) about the claims file
# claims/long-2026.yaml, asked under docs/protocol.md, author step 1.6. The attempt tested the
# claims as the file has them and showed the other reading as a variant.
dataset: '001700'
paper: doi:10.1038/s41467-026-76876-8
questions:
- claim: dataset-groups-link
  asked: 2026-12-10
  question: The criterion takes the AG sniff trace counts from the Fig. 1 legend (393, 272, 358 and
    435 for panels n to p). The same legend's F tests give 901 denominator df for the AG sniff
    peak (panel o) and 1454 for the non-AG sniff peak (panel r); with four fixed effects these fit
    905 and 1458 traces, the sums of the counts printed for the non-AG panels (269, 160, 219, 257)
    and for the AG panels respectively. Supplementary File 1, sheet Figure 1, prints the same df.
    Should the expected AG sniff counts be 269, 160, 219 and 257, the counts printed for panels q
    to s?
  passage: Fig. 1 legend, panels n to s, "WT Female n = 393 traces ... F 1,901 = 7.14" and "WT
    Female n = 269 ... F 1,1454 = 0.53"; Supplementary File 1, sheet Figure 1, rows o and r.
  why: The dataset gives 906 AG sniff traces (268, 160, 219, 259) and 1467 non-AG traces (393, 276,
    361, 437). Against the counts in the criterion the link is partially reproduced; against the
    swapped counts every group is within 2% and it is reproduced.
EOF
cat > entries/long-2026/README.md <<'EOF'
# Long, Hughes, Kumar et al. (2026) from dandiset 001700

Tests the findings of [Long, Hughes, Kumar et al. (2026)](https://doi.org/10.1038/s41467-026-76876-8)
on [DANDI:001700](https://dandiarchive.org/dandiset/001700/0.260729.2330), which holds the NAc fiber
photometry, hand-scored behavior and behavior videos of 45 wild-type and Oxtr 1-/- prairie voles in
the introduction, mating, partner preference test, reunion and stranger assays.

Of 50 claims, 28 are reproduced, 12 partially reproduced, 9 not reproduced and 1 blocked (the
mixed-effects survival regression, whose R model cannot be run here). The outcomes and the numbers
behind them are in the attempt record,
[`attempts/long-2026-01.yaml`](../../attempts/long-2026-01.yaml), and in the notebook's summary.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning
and the differences from the paper's method.

The behavior annotations in the files are BORIS media times, not times on the photometry clock;
the notebook converts them to the timestamps of their video frames, as the paper's code does.
Without this the behavior and the Delta F/F drift apart by up to two minutes within a session.
Six sessions are deposited twice and one partner preference test is split over two files. The
animals the paper excluded are listed only in its Supplementary File 1, which the helper copies.

Checks made in the notebook: counts of subjects, sessions and groups against the paper; the
sampling rate and unit of the Delta F/F; the video frame rate against the rate the scoring
assumed; the clock of the behavior against the Delta F/F (responses at true against shifted sniff
onsets); duplicate recordings; and the trace counts and F test degrees of freedom against the
paper's legends and Supplementary File 1.

- `reproduce_long_2026.ipynb`: the analysis. It takes about 20 minutes, most of it streaming the
  250 files (about 12 minutes) and the tdTomato channel of the introductions (about 3 minutes).
- `voles.py`: loading with the clock conversion, the events and traces of the paper's neural
  method, the behavior measures, the random-intercept LME and the paper's exclusions. Other
  notebooks on this dandiset can import it.
EOF
python - <<'EOF'
import yaml
r=yaml.safe_load(open("attempts/long-2026-01.yaml"))
from collections import Counter; print(Counter(o["outcome"] for o in r["outcomes"]))
EOF
```

```
Thu Dec 10 07:24:35 UTC 2026
Counter({'reproduced': 30, 'partially_reproduced': 11, 'not_reproduced': 8, 'blocked': 1})
```

**Agent calls Bash**

```bash
cd  sed -i 's/Of 50 claims, 28 are reproduced, 12 partially reproduced, 9 not reproduced and 1 blocked/Of 50 claims, 30 are reproduced, 11 partially reproduced, 8 not reproduced and 1 blocked/' entries/long-2026/README.md; sed -i 's/runtime_minutes: 25/runtime_minutes: 19/' entries/long-2026/entry.yaml; python tools/entry.py check entries/long-2026 2>&1 | tail -5; date -u; time python tools/entry.py run entries/long-2026 2>&1 | tail -5; date -u
```

```
0 error(s)
Thu Dec 10 07:24:54 UTC 2026
Installed kernelspec registry-long-2026 in executed/long-2026/.venv/share/jupyter/kernels/registry-long-2026
pass  reproduce_long_2026.ipynb  (1107 s)

real	18m30.626s
user	4m55.827s
sys	0m16.934s
Thu Dec 10 07:43:24 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'EOF' > $TMPDIR/exec2.txt
import nbformat
nb=nbformat.read("executed/long-2026/reproduce_long_2026.ipynb",4)
for c in nb.cells:
    if c.cell_type!="code": continue
    print("=====", c.metadata.get("tags"))
    for o in c.get("outputs",[]):
        if o.output_type=="stream": print(o.text)
        elif o.output_type=="error": print("ERROR", o.ename, o.evalue)
        elif "text/plain" in o.get("data",{}): print(o.data["text/plain"])
EOF
diff $TMPDIR/exec.txt $TMPDIR/exec2.txt; python tools/entry.py all entries/long-2026 2>&1 | tail -4; python tools/entry.py handover entries/long-2026 2>&1 | tail -4; ls executed/long-2026/handover; git status --short | head -20
```

```
3c3
< 250 NWB files streamed from DANDI:001700/0.260729.2330 in 706 s; 6 duplicate copies set aside, 244 sessions kept
---
> 250 NWB files streamed from DANDI:001700/0.260729.2330 in 712 s; 6 duplicate copies set aside, 244 sessions kept
333d332
< 
492d490
< 
654d651
< 
655a653
> 
1045a1044
> 
1053d1051
< 
1057a1056
> 
1328d1326
< 
[... 25 more lines not kept]
```

**Agent**

## Report: long-2026-01 (DANDI:001700, pinned at 0.260729.2330)

Steps 1 to 5 of the Author section are done and the handover is built (step 6); I did not verify my own work. The entry passes `check`, and a clean `run` passed in 18.5 min, with outputs identical between two runs apart from timings. Nothing is committed. I pinned 0.260729.2330 because the paper cites no version and it is the only published one; the draft holds the same 494 assets.

### 1. Outcomes (50 claims)

| Outcome | Count | Claims |
|---|---|---|
| Reproduced | 30 | fig1f, fig1g-i, fig1j, fig1k, fig1m, fig1q-s, fig1 side-by-side bouts, supp4e-k, supp5, supp5d, supp5c, supp5h-q, supp6g-l (assumed), supp6m-x, fig2b, supp7c, fig3b, fig3c distribution, fig3c subgroups, supp9c-f, fig3f-h SPref, fig3i, fig3j-k, fig4b, fig4c, fig4e, fig4f-h, fig4l-m, fig4r-t, supp12f-m |
| Partially reproduced | 11 | dataset-groups-link, fig1n-p (holds for AUC only), supp5e-g, fig2c, fig2f-h, fig2l-n, fig3f-h WT/PPref, fig4n-o, fig4p-q, supp11y-bb, supp12o-r (assumed) |
| Not reproduced | 8 | supp6, fig2d-e, fig2i-k, supp8, supp11, fig4i-k, side-by-side-preceded-by-sniffs, supp12a-e (assumed) |
| Blocked | 1 | survival regression (`not_runnable`: the paper's mixed-effects Cox model is R coxme, which can't be installed in the entry's Python environment) |

Where the trace counts and statistics can be compared, they mostly land within a few traces of the paper's. Three examples:
- Fig. 1h rank F = 28.05 (paper 28.05).
- Markov AG sniff → side-by-side: F = 14.20 and Sidak p = 0.0043 (both the paper's values).
- Fig. 4f-h: 599 traces, as the paper's F(2,596) implies.

### 2. Dataset findings, assumptions and questions

**About the data:**
- **Critical: the annotations are not on the photometry clock.** They are BORIS media times at an assumed 20 frames/s, but the video ran at 19.4 to 19.85 frames/s on the photometry clock. Taken as session times they lag the dF/F by up to 121 s. The mean AG-sniff response of WT females is 0.075 z with the stored times and 1.375 z after conversion. I applied the paper's own conversion (`getInterpTimes.m`) throughout.
- **Critical: six sessions are deposited twice** (three PPTs, three sociability tests). One pair (V9936) has different dF/F lengths.
- **Minor:** V6413's PPT is split over two files with nothing linking them.
- **Minor:** `exclude_flag` is False in every file. The paper's exclusions are listed only in Supplementary File 1.
- No other dataset by the paper's authors was found.

**About the paper:**
- The Fig. 1 legend's trace counts for the AG and non-AG panels are swapped; the legend's own F-test degrees of freedom show it.
- The Fig. 1p AUC statistic is a copy of the peak statistic, and the Fig. 3c EMD of 0.068 is a misprint; Supplementary File 1 gives 0.0003 and 0.675.
- Code mismatch: for PPT chamber entries and exits, the legend's counts fit the code's event filter, not the Methods' filter that the criterion makes the main reading.

**Assumptions** (outcomes marked `assumed: true`):
- supp6g-l: mount onsets taken without the 2 s clear-baseline rule.
- supp12a-e: rest analysed in the introduction only, because its 37 animals match the paper's t(36). Over all five assays the decrease holds.
- supp12o-r: the tdTomato channel demodulated with a standard lock-in instead of the paper's FFT-band method.

**Questions for the authors** (recorded as a `methods_unavailable` finding): how rest was scored and which assays entered; whether mounts needed a clear 2 s baseline; how the 73.8% figure was computed (no reading tried gives more than 61%); and the survival regression's code and its definition of a sniff-initiated bout.

**Question to a reader** (`questions/long-2026.yaml`): whether the link claim's expected counts should be the swapped legend values. Under those counts the link claim would be reproduced.

### 3. Where the protocol was unclear or missing something

1. Supplementary File 1 was under `paper/`, though the claims file says it was missing. The protocol doesn't say how to handle supplement content the readers never saw. I took method details from it with citations and still ran every reading the criteria name.
2. The link claim's expected values come from a legend that contradicts itself. It isn't clear whether that is a misreading by the claims file or a paper inconsistency, so I did both: a question to a reader and a paper finding.
3. The protocol has no rule for applying a correction to the data's clock. I applied the paper's code's conversion, recorded it as a deviation on every claim, and filed the critical finding.
4. For software that can't be installed (R coxme), I wasn't sure whether to block or substitute a model. I blocked the claim and showed a stratified Cox model that doesn't decide the outcome.
5. The severity table rates "one session deposited as two" critical, even when the file names hint at it. I rated it critical; the verifier reviews it in round 2.
6. The criterion's main reading (the Methods' filter) is contradicted by the paper's own counts, which fit the code. I followed the criterion and reported the code's reading as a variant.
7. Seeds are only defined for claims. For the clock check, which is not a claim, I used `crc32("long-2026/clock-check")`.
8. Some criteria define no partial outcome even when part of the claim holds (supp11y-bb). I used `partially_reproduced` and gave the reason.
9. The per-assay exclusion list from the supplement is embedded in the helper as a cited constant. I treated it as a method detail, not embedded data.

### 4. Runtime and failures

- **Runtime:** the session took about 2 h 10 min (05:35 to 07:45 UTC). The notebook takes about 18.5 min: 12 min streaming the 250 files, 2.5 min for the tdTomato channel, and the rest analysis.
- **Failures fixed during development:**
  - statsmodels' MixedLM failed to converge, so I replaced it with an exact maximum-likelihood random-intercept fit.
  - `np.trapz` no longer exists in the NumPy version used; switched to `np.trapezoid`.
  - The generalized Poisson GLM call needed a different import.
- **Not done:** peak memory was not measured on a subset, as the protocol asks.
- **Git status:** apart from my three paths, it shows untracked dotfiles (`.bashrc`, `.idea`, etc.) and a `scripts` directory that predate my work. I left them alone.

## End of run

88 turns, 118 minutes, $9.11 at API prices, result: success.
