# miltiadous-2021 · author · run 51933996508

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/miltiadous-2021.yaml; ls -R paper | head -30; wc paper/*; ls . entries attempts claims docs docs/* tools; nproc; free -g
```

```
<persisted-output>
Output too large (48.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/607ef1db-2d72-4ff3-bc26-a58d8187e1f5/tool-results/b2ys6vd0n.txt

Preview (first 2KB):
Sat Dec 26 10:31:35 UTC 2026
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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 420
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/miltiadous-2021.yaml",
 "limit": 420
}
```

```
1	# Claims for Miltiadous et al. (2021), "Alzheimer's Disease and Frontotemporal Dementia: A Robust
2	# Classification Method of EEG Signals and a Comparison of Validation Methods", Diagnostics 11(8),
3	# 1437, doi:10.3390/diagnostics11081437, on OpenNeuro ds004504.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the open access full text served by Europe PMC (PMC8391578, JATS flattened to text):
8	# main text, Methods, Tables 1 to 5 and legends. The paper names no supplement. The flattened text
9	# drops Equations 1 to 4 and the two figures, so these were read from the same article's XML at
10	# Europe PMC and its images at PubMed Central. Equation 1 is accuracy = (TP + TN) / all, Equation 2
11	# sensitivity = TP / (TP + FN), Equation 3 specificity = TN / (TN + FP), and Equation 4 the standard
12	# deviation (SD) with divisor N, not N - 1. Figure 1 is the OpenViBE processing diagram, Figure 2
13	# the TP, TN, FP, FN table.
14	# Code: none linked. The Data Availability Statement says "Not applicable". Neither the OpenViBE
15	# scenario, the Python scripts nor the Weka files are public according to the paper.
16	#
17	# Data the paper used (Section 2.1, Table 1; values in brackets are SD).
18	# - 28 participants from the 2nd Department of Neurology, AHEPA General University Hospital of
19	#   Thessaloniki, one resting-state EEG each, seated, relaxed, eyes closed.
20	#     AD   10 (6 male, 4 female), age 70.5 (7.1), MMSE 19.7 (2.76), CDR 1 (0.54), 24 (9.88) months
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 455
}
```

```
455	The notebook has these parts, in this order:
456	
457	1. **Header.** The paper, the dataset and version, the text the claims file
458	   was written from, and a table of the claims saying which are tested and which blocked.
459	2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
460	   by subject, session and condition, and the ranges and units of every
461	   variable used. State each check of the metadata against the data.
462	3. **One section per tested claim.** Quote the claim. The cells that show the
463	   result carry the tag `claim:<id>`.
464	   - Print the numbers the conclusion rests on; a figure alone is not enough.
465	   - Give the range of every plotted quantity, or say how many points fall
466	     outside the axes.
467	   - When cells or trials come from several animals, break the result down by
468	     animal, or by session when there is one subject.
469	   - When a threshold or criterion is a choice, show how the result changes
470	     with it. Give every number its null or reference where the conclusion
471	     compares it with chance.
472	   - Report how much was dropped: units, trials, features, and fits that
473	     failed, did not converge or had nothing to fit.
474	   - Quote a bound or an effect size for every variant you show, not only the
[... 346 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/miltiadous-2021.yaml",
 "offset": 420
}
```

```
420	  - quantity: mean LOPO accuracy, kNN, AD/CN
421	    value: 60
422	    tolerance: 11.3
423	    unit: "%"
424	  criterion: M1 to M7, kNN, AD/CN, both validations. The tolerance of the LOPO value is the paper's SD, that of
425	    the 10-fold value 10%. Reproduced when both are within tolerance; partially reproduced when 10-fold
426	    exceeds LOPO but a value is out of tolerance; not reproduced otherwise. k is not given; k = 1 (Weka's
427	    default) is used as an assumption, with k = 3 and 5 as variants.
428	checks:
429	- date: 2026-12-26
430	  kind: agent
431	  model: claude-opus-5-6
432	  ready: true
433	  changes:
434	  - Header M1. Reading (m3), all 18 derivations, is now a variant that does not decide an outcome. Section 2.2 paragraph 3 fixes 17 montaged channels and 137 headers, so 18 is not a reading the paper allows.
435	  - Header, tolerances. The rule left out the Table 1 means, whose tolerance is the SD in Table 1; added, to match table1-cohort.
436	  - lopo-adftd-low-accuracy. The bound of 9.9 was said to come from the lowest SD in Table 3. That is 5.8 (decision trees, AD/CN); 9.9 comes from the lowest AD/FTD SD, 11. Wording corrected, bound unchanged.
437	  - lopo-adftd-ftd-called-ad. Reading (c), a tendency without "most", could give reproduced on its own, but Section 4 paragraph 6 says "most FTD cases". It now gives at most partially reproduced. Also added that the Table 2 comparison supports the claim only if AD is the positive class (c1), which the paper does not say.
438	  - Open. Figure 1 could not be opened in this check (PubMed Central asked for a CAPTCHA and the other addresses tried refused the image). What M3 and M5 say of it (filter before resampling, FFT, Spectrum Average) is unchecked. Equations 1 to 4 were checked in the Europe PMC XML and the Weka options and defaults of M6 in Weka's stable 3.8 class pages; both agree with the header.
439	  - Open. M5 puts (e1), read from Figure 1, first, while the text of Section 2.2 paragraph 2 (
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; ls . entries attempts claims docs docs/archives tools questions papers papers/* .github/workflows| head -150; nproc; free -g; java -version; cat docs/archives/openneuro.md; ls entries/fouke-2025; which uv python
```

**Agent calls Bash**

```bash
cat README.md | head -150; cat docs/design.md | cut -c1-1500 | head -200
```

```
total 44
drwxr-xr-x  2 runner runner  4096 Dec 26 10:31 .
drwxr-xr-x 20 runner runner  4096 Dec 26 10:31 ..
-rw-r--r--  1 runner runner 32882 Dec 26 10:31 10.3390-diagnostics11081437.txt
papers/authors.yaml
papers/institutions.yaml
papers/journals.yaml
papers/keys.yaml
papers/manifest.yaml
papers/renamed.yaml
papers/triage.yaml

.:
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
[... 224 more lines not kept]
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
[... 330 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-6000 paper/*.txt | head -170
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/{README.md,entry.yaml,requirements.in}; head -60 entries/fouke-2025/requirements.lock.txt | head -20; cat attempts/fouke-2025-01.yaml
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/607ef1db-2d72-4ff3-bc26-a58d8187e1f5/tool-results/bdtas9yek.txt

Preview (first 2KB):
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
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('entries/fouke-2025/reproduce_fouke_2025.ipynb'))
print(nb['metadata'],nb['nbformat'],nb['nbformat_minor'])
for c in nb['cells'][:14]+nb['cells'][-3:]:
    print('-----',c['cell_type'],c.get('id'),c['metadata']);print(''.join(c['source'])[:1800])
E
wc -l tools/entry.py; ls schemas; cat papers/datasets/miltiadous-2021.yaml; ls papers/author-notes questions | head; ls targets
```

**Agent calls Bash**

```bash
cat tools/entry.py
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
----- markdown 55a2264c {}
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

[... 345 more lines not kept]
```

```
<persisted-output>
Output too large (45.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/607ef1db-2d72-4ff3-bc26-a58d8187e1f5/tool-results/b0tlox3pb.txt

Preview (first 2KB):
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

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
tied to the data:

[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/90%$/,$p' paper/*.txt | tail -n +1 | grep -v '^$' | cut -c1-3500 | head -200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat entries/fouke-2025/entry.yaml entries/fouke-2025/requirements.in; tail -20 entries/fouke-2025/README.md; head -c 9000 attempts/fouke-2025-01.yaml; echo; echo =====; tail -c 9000 attempts/fouke-2025-01.yaml; sed -n 35,420p tools/entry.py
```

```
<persisted-output>
Output too large (42.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/607ef1db-2d72-4ff3-bc26-a58d8187e1f5/tool-results/b3kv4abgf.txt

Preview (first 2KB):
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
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/ls.py <<'E'
import json,urllib.request,sys
def files(tag):
    q='{ snapshot(datasetId: "ds004504", tag: "%s") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed directory id urls } } }'%tag
    r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json","User-Agent":"registry-client"})
    return json.load(urllib.request.urlopen(r,timeout=120))["data"]["snapshot"]
if __name__=="__main__":
    s=files("1.0.9"); json.dump(s,open(sys.argv[1],"w"))
    print(s["description"]); fs=s["files"]; print(len(fs))
    for f in fs[:14]+fs[-6:]: print(f["filename"],f["size"],f["annexed"],f["id"],f["urls"][:1])
    import urllib.request as u
    for f in fs:
        if f["filename"] in("README","dataset_description.json","participants.tsv","participants.json","CHANGES"):
            print("=====",f["filename"]);print(u.urlopen(f["urls"][0]).read().decode())
E
python $TMPDIR/w/ls.py $TMPDIR/w/ls.json; date -u
```

```
{'Name': "A dataset of EEG recordings from: Alzheimer's disease, Frontotemporal dementia and Healthy subjects", 'ReferencesAndLinks': ['Miltiadous, A., Tzimourta, K. D., Afrantou, T., Ioannidis, P., Grigoriadis, N., Tsalikakis, D. G., Angelidis, P., Tsipouras, M. G., Glavas, E., Giannakeas, N., & Tzallas, A. T. (2023). A Dataset of Scalp EEG Recordings of Alzheimer’s Disease, Frontotemporal Dementia and Healthy Subjects from Routine EEG. Data, 8(6), 95. doi: 10.3390/data8060095', 'Miltiadous, A., Gionanidis, E., Tzimourta, K. D., Giannakeas, N., & Tzallas, A. T. (2023). DICE-net: A Novel Convolution-Transformer Architecture for Alzheimer Detection in EEG Signals. IEEE Access, 1–1. doi: 10.1109/ACCESS.2023.3294618', 'Miltiadous, A., Ntetska, A., Aspiotis, V., Moustakli, E., Tsipouras, M. G., Tzallas, A. T., Giannakeas, N., Glavas, E., Angelidis, P., & Tzimourta, K. D. (2026). The AHEPA EEG benchmark: setting the standard for machine learning in dementia diagnosis, a scoping review. Cognitive Neurodynamics, 20(1). https://doi.org/10.1007/s11571-026-10464-w'], 'HowToAcknowledge': 'Please cite:\nData descriptor: 10.3390/data8060095\nFirst study on this dataset: 10.1109/ACCESS.2023.3294618\nComplementary to this dataset, the AHEPA Benchmark paper has been published, reporting the performances of all previous papers published in this dataset (as of September 2025) and providing a Standardized Reporting Checklist for proper usage: 10.1007/s11571-026-10464-w'}
359
CHANGES 500 False 751407321084e62382f8db104ebe887d7b967118 ['https://s3.amazonaws.com/openneuro.org/ds004504/CHANGES?versionId=DTIJgU7ujNnIt8sRzZlnkGpqMePY50J1']
README 4168 False e488148395c2497894f00a5bb26954ba9e961c52 ['https://s3.amazonaws.com/openneuro.org/ds004504/README?versionId=E8T7962iOHTziFLVsN9OwpO8_cVuaR1K']
dataset_description.json 2852 False 489800271fb0d43694758fbd6be6364ce0c5075c ['https://s3.amazonaws.com/openneuro.org/ds004504/dataset_description.json?versionId=t43dyAR6LwQD30W.ITyi9IoyrU95NotC']
[... 221 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv venv -q --python 3.13 v && . v/bin/activate && uv pip install -q numpy scipy pandas numba scikit-learn python-weka-wrapper3 jdk4py jpype1 h5py 2>&1 | tail -20; uv pip list | grep -i -E "weka|jdk|jpype|numba|numpy|h5"; find v -name "weka*.jar" | head; find v -path '*jdk4py*' -name java
cat > look.py <<'E'
import json,io,sys,urllib.request as u,scipy.io as sio,time,numpy as np
fs={f["filename"]:f for f in json.load(open(sys.argv[1]))["files"]}
for n in ["sub-001/eeg/sub-001_task-eyesclosed_eeg.json","sub-001/eeg/sub-001_task-eyesclosed_channels.tsv"]:
    print(u.urlopen(fs[n]["urls"][0]).read().decode())
print([k for k in fs if "sub-001" in k], [k for k in fs if "events" in k][:5])
for n in ["sub-001/eeg/sub-001_task-eyesclosed_eeg.set","derivatives/sub-001/eeg/sub-001_task-eyesclosed_eeg.set"]:
    t=time.time();b=u.urlopen(fs[n]["urls"][0]).read();print(len(b),b[:60],time.time()-t)
    m=sio.loadmat(io.BytesIO(b),squeeze_me=True,struct_as_record=False)
    e=m.get("EEG"); print(m.keys())
    d={k:getattr(e,k) for k in e._fieldnames} if e is not None else m
    for k,v in d.items():
        s=repr(v); print(k,getattr(v,"shape",None),getattr(v,"dtype",None),s[:300])
    ch=d["chanlocs"]; print([c.labels for c in ch])
    x=d["data"]; print(x.std(1),x.mean(1)); 
    if len(np.atleast_1d(d["event"])): print([ (z.type,z.latency) for z in np.atleast_1d(d["event"])[:10]])
E
python -I look.py ls.json
```

```
Using Python 3.13.18 environment at: v
h5py                 3.16.0
jdk4py               25.0.5.1
jpype1               1.8.1
numba                0.68.1
numpy                2.5.5
python-weka-wrapper3 0.3.3
v/lib/python3.13/site-packages/weka/lib/weka.jar
v/lib/python3.13/site-packages/jdk4py/java-runtime/bin/java
{
    "PowerLineFrequency":  50,
    "SoftwareFilters":  {
                            "FilterDescription":  {
                                                      "Description":  "0.4 - 50"
                                                  }
                        },
    "EEGPlacementScheme":  "10-20",
    "EEGReference":  "A1 A2",
    "CapManufacturersModelName":  "EEG 2100",
    "CapManufacturer":  "Nihon Kohden",
[... 185 more lines not kept]
```

**Agent**

Next: how fast Weka runs in-process at the full dataset size.

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && cat > tw.py <<'E'
import jpype,jdk4py,numpy as np,time,glob,sys,os
jar=glob.glob(sys.prefix+"/lib/python*/site-packages/weka/lib/*.jar")
print(jar)
jvm=str(jdk4py.JAVA_HOME/"lib/server/libjvm.so")
jpype.startJVM(jvm,"-Xmx5g","-Djava.awt.headless=true",classpath=jar)
J=jpype.JClass
print(J("weka.core.Version").VERSION, J("java.lang.System").getProperty("java.version"))
A=J("weka.core.Attribute");I=J("weka.core.Instances");D=J("weka.core.DenseInstance");AL=J("java.util.ArrayList")
rng=np.random.default_rng(0)
def mk(n,p=136):
    al=AL(); [al.add(A(f"f{i}")) for i in range(p)]; cl=AL(); cl.add("a");cl.add("b"); al.add(A("class",cl))
    ds=I("d",al,n); ds.setClassIndex(p)
    y=(np.arange(n)>=n//2).astype(float)
    sub=rng.normal(size=(64,p))[(np.arange(n)*64//n)]
    X=np.exp(sub*1.0+0.5*rng.normal(size=(n,p))+0.25*y[:,None]*(np.arange(p)<30))
    M=np.c_[X,y]
    t=time.time()
    for r in M: ds.add(D(1.0,jpype.JArray(jpype.JDouble)(r)))
    print("build",n,time.time()-t); return ds
from jpype import JString
def opt(s): return jpype.JArray(JString)(s.split())
specs={"J48":("weka.classifiers.trees.J48","-R -N 3 -M 2 -Q 1"),"RF8":("weka.classifiers.trees.RandomForest","-depth 8 -S 1"),"RF":("weka.classifiers.trees.RandomForest","-S 1"),
"RFb8":("weka.classifiers.trees.RandomForest","-N 8 -S 1"),"NB":("weka.classifiers.bayes.NaiveBayes",""),"IBk":("weka.classifiers.lazy.IBk","-K 1"),"SMO":("weka.classifiers.functions.SMO",""),
"MLP":("weka.classifiers.functions.MultilayerPerceptron","-N 20")}
E=J("weka.classifiers.Evaluation")
for n in (5000,20000):
    ds=mk(n); te=mk(600)
    for k,(c,o) in specs.items():
        cl=J(c)(); cl.setOptions(opt(o)); t=time.time(); cl.buildClassifier(ds); t1=time.time(); ev=E(ds); ev.evaluateModel(cl,te); print(n,k,round(t1-t,1),round(time.time()-t1,1),flush=True)
E
timeout 1500 python tw.py
```

**Agent calls Bash**

```bash
sed -n 90,420p tools/entry.py
```

```
Exit code 1
Dec 26, 2026 10:33:29 AM com.github.fommil.netlib.ARPACK <clinit>
WARNING: Failed to load implementation from: com.github.fommil.netlib.NativeSystemARPACK
Dec 26, 2026 10:33:29 AM com.github.fommil.netlib.ARPACK <clinit>
WARNING: Failed to load implementation from: com.github.fommil.netlib.NativeRefARPACK
['/tmp/claude-1001/w/v/lib/python3.13/site-packages/weka/lib/arpack_combined.jar', '/tmp/claude-1001/w/v/lib/python3.13/site-packages/weka/lib/python-weka-wrapper.jar', '/tmp/claude-1001/w/v/lib/python3.13/site-packages/weka/lib/weka.jar', '/tmp/claude-1001/w/v/lib/python3.13/site-packages/weka/lib/core.jar', '/tmp/claude-1001/w/v/lib/python3.13/site-packages/weka/lib/mtj.jar', '/tmp/claude-1001/w/v/lib/python3.13/site-packages/weka/lib/python-weka-wrapper-src.jar']
3.9.7 25.0.5.1
build 5000 0.04988837242126465
build 600 0.009176969528198242
Traceback (most recent call last):
  File "J48.java", line 318, in weka.classifiers.trees.J48.buildClassifier
  File "PruneableClassifierTree.java", line 97, in weka.classifiers.trees.j48.PruneableClassifierTree.buildClassifier
  File "ClassifierTree.java", line 205, in weka.classifiers.trees.j48.ClassifierTree.buildTree
  File "C45ModelSelection.java", line 207, in weka.classifiers.trees.j48.C45ModelSelection.selectModel
  File "ModelSelection.java", line 56, in weka.classifiers.trees.j48.ModelSelection.selectModel
Exception: Java Exception

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
[... 4 more lines not kept]
```

```
paper's own claims file (claims/<paper>.yaml) and for an attempt on several datasets."""
    if record.get("datasets"):
        return str(record["datasets"][0]["id"]) if len(record["datasets"]) == 1 else None
    found = (record.get("dataset") or {}).get("id")
    return str(found) if found is not None else None


def dataset_ids(record: dict) -> list[str]:
    """The identifiers of every dataset an attempt record used."""
    return [str(d["id"]) for d in record.get("datasets") or ([record["dataset"]] if record.get("dataset") else [])]


def claims_paths() -> list[Path]:
    """Every claims file: the papers' own (claims/<paper>.yaml), and the per-dataset ones from before the cutover
    to paper-first records (claims/<paper>/<folder>.yaml)."""
    return sorted((ROOT / "claims").glob("*.yaml")) + sorted((ROOT / "claims").glob("*/*.yaml"))


def claims_target(data: dict) -> tuple:
    """How a claims file is looked up: its paper, and its dataset for a per-dataset file."""
[... 311 more lines not kept]
```

**Agent**

`J48 -R` fails in the bundled Weka 3.9.7. I check whether the paper's own version, 3.8.5, can be had, and otherwise an older wrapper release.

**Agent calls Bash**

```bash
cd $TMPDIR/w && curl -sI -m 30 https://repo1.maven.org/maven2/nz/ac/waikato/cms/weka/weka-stable/3.8.5/weka-stable-3.8.5.jar | head -5; curl -s -m 30 https://pypi.org/pypi/python-weka-wrapper3/json | python -c "
import json,sys
d=json.load(sys.stdin)
for v,f in d['releases'].items(): print(v,[(x['filename'],x['size'],x['upload_time'][:10]) for x in f])
print(d['info']['requires_dist'])"; curl -s https://pypi.org/simple/ -m 60 | grep -i weka
```

Result: the fetched text is not kept.

**Agent**

Weka 3.8.5, the version the paper names, is on Maven Central. I'll pin that jar by checksum.

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && mkdir -p jar && curl -s -m 120 -o jar/weka-stable-3.8.5.jar https://repo1.maven.org/maven2/nz/ac/waikato/cms/weka/weka-stable/3.8.5/weka-stable-3.8.5.jar; sha256sum jar/*; curl -s https://repo1.maven.org/maven2/nz/ac/waikato/cms/weka/weka-stable/3.8.5/weka-stable-3.8.5.jar.sha1; echo; sha1sum jar/*.jar
curl -s https://repo1.maven.org/maven2/nz/ac/waikato/cms/weka/weka-stable/3.8.5/weka-stable-3.8.5.pom | grep -A4 '<dependency>'
sed -i 's#^jar=.*#jar=["jar/weka-stable-3.8.5.jar"]#' tw.py
timeout 1500 python tw.py 2>&1 | tail -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && B=https://repo1.maven.org/maven2; for p in nz/ac/waikato/cms/weka/thirdparty/bounce/0.18/bounce-0.18.jar com/googlecode/matrix-toolkits-java/mtj/1.0.4/mtj-1.0.4.jar com/googlecode/netlib-java/netlib-java/1.1/netlib-java-1.1.jar net/sourceforge/f2j/arpack_combined_all/0.1/arpack_combined_all-0.1.jar com/github/vbmacher/java-cup-runtime/11b-20160615/java-cup-runtime-11b-20160615.jar; do curl -s -m 60 -o jar/$(basename $p) $B/$p; done; sha256sum jar/*
sed -i 's#^jar=.*#jar=glob.glob("jar/*.jar")#' tw.py
timeout 1500 python tw.py 2>&1 | tail -40
```

```
9964fb948ef213548a79b23dd480af9d72f1450824fa006bbfea211ac1ffa6dc  jar/arpack_combined_all-0.1.jar
bffff1505335c02256b7ab2ccffbe4aa4d3ac9fe14c17557809b7c9d99d666ca  jar/bounce-0.18.jar
5c01edb6a4371f601a1de816f36cd7da47cb8a34ecc99eac5fe7ed660854b559  jar/java-cup-runtime-11b-20160615.jar
27a53db335bc6af524b30f97ec3fb4b6df65e7648d70e752447c7dd9bc4697c8  jar/mtj-1.0.4.jar
814b9cf2425bd05d836055a7293a227c297c65126bb091fa50230905421b8126  jar/netlib-java-1.1.jar
bc32e44d79a834cf231f81031a4173b373b0bd72970315f4d09e7c83f8bac8a2  jar/weka-stable-3.8.5.jar
WARNING: core mtj jar files are not available as resources to this classloader (jdk.internal.loader.ClassLoaders$AppClassLoader@6659c656)
['jar/bounce-0.18.jar', 'jar/weka-stable-3.8.5.jar', 'jar/mtj-1.0.4.jar', 'jar/netlib-java-1.1.jar', 'jar/arpack_combined_all-0.1.jar', 'jar/java-cup-runtime-11b-20160615.jar']
3.8.5 25.0.5.1
build 5000 0.04471158981323242
build 600 0.006769418716430664
5000 J48 1.7 0.0
5000 RF8 2.7 0.0
5000 RF 2.9 0.0
5000 RFb8 2.5 0.0
5000 NB 0.1 0.0
5000 IBk 0.0 1.1
5000 SMO 1.2 0.0
5000 MLP 12.5 0.0
build 20000 0.12495088577270508
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p entries/miltiadous-2021 && cat > entries/miltiadous-2021/ahepa.py <<'E'
"""Loading and features for OpenNeuro ds004504, for the claims of Miltiadous et al. (2021).

M1 to M7 are the method items in the header of claims/miltiadous-2021.yaml, which cites the paper for each.

- MONTAGE (M1): the double banana of Section 2.1, computed from the referential recordings the dataset holds (a
  difference of two channels does not depend on their common reference). Section 2.2 counts 17 channels
  and does not list them. Readings: m1, the 16 lateral derivations and Fz-Cz; m2, the 16 and Cz-Pz.
- FS_OUT, BAND (M3): 500 to 250 Hz, then a Butterworth band-pass of 0.5 to 48 Hz (Section 2.2, paragraph 1).
  ORDER = 4 and zero phase are standard choices; the paper gives neither.
- EPOCHS (M4): 5 s with 2.5 s overlap; 2 s with 1 s and 10 s with 5 s were also tried (Section 2.2, paragraph 2).
- BANDS and features (M5): mean, variance, interquartile range and five band energies (Section 2.2, paragraph 2).
  How energy is computed is open. e1, mean FFT amplitude in the band; e2, mean FFT power in the band; e3, sum
  of squares after a band-pass filter of the band (same order, zero phase).
- Artifacts (M2): the raw recordings carry no marks, so nothing is removed (a2). The dataset's own cleaned
  recordings (derivatives/) are a variant.
"""
import concurrent.futures
import hashlib
import io
import json
import time
import urllib.request

import numpy as np
import pandas as pd
import scipy.io
import scipy.signal

DATASET = "ds004504"
VERSION = "1.0.9"  # doi:10.18112/openneuro.ds004504.v1.0.9
FS_OUT = 250
BAND = (0.5, 48.0)
ORDER = 4
EPOCHS = {"5s": (5.0, 2.5), "2s": (2.0, 1.0), "10s": (10.0, 5.0)}
BANDS = {"delta": (0.5, 4), "theta": (4, 8), "alpha": (8, 12), "beta": (12, 25), "gamma": (25, 48)}
LATERAL = ["Fp1-F7", "F7-T3", "T3-T5", "T5-O1", "Fp1-F3", "F3-C3", "C3-P3", "P3-O1",
           "Fp2-F8", "F8-T4", "T4-T6", "T6-O2", "Fp2-F4", "F4-C4", "C4-P4", "P4-O2"]
MONTAGE = LATERAL + ["Fz-Cz", "Cz-Pz"]
MONTAGES = {"m1": LATERAL + ["Fz-Cz"], "m2": LATERAL + ["Cz-Pz"], "all18": MONTAGE}
STATS = ["mean", "variance", "iqr"]
FEATURES = STATS + [f"{e}_{b}" for e in ("e1", "e2", "e3") for b in BANDS]


def _get(url, data=None, tries=5):
    headers = {"User-Agent": "registry-client", "Content-Type": "application/json"}
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data, headers), timeout=180) as r:
                return r.read()
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(2 ** k)


def snapshot(tag=VERSION):
    """{path: {size, id, url}} of a snapshot; every url is pinned to it."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size id urls } } }'
             % (DATASET, tag))
    reply = json.loads(_get("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode()))
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0] if f["urls"] else None}
            for f in reply["data"]["snapshot"]["files"]}


def participants(files):
    table = pd.read_csv(io.BytesIO(_get(files["participants.tsv"]["url"])), sep="\t")
    table["Group"] = table.Group.map({"A": "AD", "F": "FTD", "C": "CN"})
    return table


def read_json(files, path):
    return json.loads(_get(files[path]["url"]))


def set_path(subject, derivative=False):
    return ("derivatives/" if derivative else "") + f"{subject}/eeg/{subject}_task-eyesclosed_eeg.set"


def read_set(files, subject, derivative=False):
    """One EEGLAB .set file, read into memory: the EEG structure and whether its checksum is the snapshot's."""
    f = files[set_path(subject, derivative)]
    raw = _get(f["url"])
    ok = hashlib.sha256(raw).hexdigest() == f["id"].split("--")[1].split(".")[0]
    m = scipy.io.loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False)
    if "EEG" in m:
        m = {k: getattr(m["EEG"], k) for k in m["EEG"]._fieldnames}
    return m, ok


def bandpass(x, lo, hi, fs):
    sos = scipy.signal.butter(ORDER, [lo, hi], "bandpass", fs=fs, output="sos")
    return scipy.signal.sosfiltfilt(sos, x, axis=-1)


def preprocess(x, fs, filter_first=False):
    """Bipolar signals at 250 Hz, band-passed (M3). filter_first is the order drawn in the paper's Figure 1."""
    if fs != 2 * FS_OUT:
        raise ValueError(f"sampling rate {fs}")
    if filter_first:
        return scipy.signal.resample_poly(bandpass(x, *BAND, fs), 1, 2, axis=-1)
    return bandpass(scipy.signal.resample_poly(x, 1, 2, axis=-1), *BAND, FS_OUT)


def features(x, length, step, fs=FS_OUT):
    """Epochs x derivations x FEATURES for signals (derivations x samples)."""
    n, h = int(length * fs), int(step * fs)
    cut = lambda s: np.lib.stride_tricks.sliding_window_view(s, n, axis=-1)[:, ::h].swapaxes(0, 1)
    ep = cut(x)
    q75, q25 = np.percentile(ep, [75, 25], axis=-1)
    out = [ep.mean(-1), ep.var(-1), q75 - q25]
    amplitude, f = np.abs(np.fft.rfft(ep, axis=-1)), np.fft.rfftfreq(n, 1 / fs)
    masks = [(f >= lo) & (f < hi) for lo, hi in BANDS.values()]
    out += [amplitude[..., m].mean(-1) for m in masks]
    out += [(amplitude[..., m] ** 2).mean(-1) for m in masks]
    out += [(cut(bandpass(x, lo, hi, fs)) ** 2).sum(-1) for lo, hi in BANDS.values()]
    return np.stack(out, -1)


def load_subject(files, subject, derivative=False):
    """Features of one recording for every epoch setting, and a description of the file."""
    m, ok = read_set(files, subject, derivative)
    names = [str(c.labels).strip() for c in m["chanlocs"]]
    data = np.asarray(m["data"], float)
    fs = float(m["srate"])
    pairs = [d.split("-") for d in MONTAGE]
    bipolar = np.stack([data[names.index(a)] - data[names.index(b)] for a, b in pairs])
    x = preprocess(bipolar, fs)
    info = {"participant_id": subject, "checksum_ok": ok, "srate": fs, "channels": len(names),
            "samples": data.shape[1], "minutes": data.shape[1] / fs / 60, "events": int(np.size(m["event"])),
            "ref": str(m["ref"]).strip(), "subject_field": str(m["subject"]), "group_field": str(m["group"]),
            "original": str(m["comments"]).split("\\")[-1], "sd_uv": float(np.median(data.std(1))),
            "max_uv": float(np.abs(data).max()), "nan": int(np.isnan(data).sum()),
            "flat_channels": int((data.std(1) < 0.1).sum()), "bipolar_sd_uv": float(np.median(x.std(1))),
            "head": data[:, 5000:5000 + 500].astype("float32")}
    feats = {k: features(x, *EPOCHS[k]) for k in EPOCHS}
    if not derivative:
        feats["figure1_order"] = features(preprocess(bipolar, fs, True), *EPOCHS["5s"])
    return info, feats


def load_all(files, subjects, derivative=False, workers=4):
    with concurrent.futures.ThreadPoolExecutor(workers) as pool:
        got = list(pool.map(lambda s: load_subject(files, s, derivative), subjects))
    return pd.DataFrame([g[0] for g in got]), {s: g[1] for s, g in zip(subjects, got)}


def matrix(feats, montage="m1", energy="e1"):
    """Rows of 8 features x channels for one recording."""
    chan = [MONTAGE.index(c) for c in MONTAGES[montage]]
    col = [FEATURES.index(f) for f in STATS + [f"{energy}_{b}" for b in BANDS]]
    return feats[:, chan][:, :, col].reshape(len(feats), -1)
E
cat > $TMPDIR/w/cache.py <<'E'
import sys,pickle,time,resource
sys.path.insert(0,sys.argv[1]); import ahepa
t=time.time(); fs=ahepa.snapshot(); P=ahepa.participants(fs); S=list(P.participant_id)
i,f=ahepa.load_all(fs,S[:4]); print("4 subj",time.time()-t,flush=True)
i,f=ahepa.load_all(fs,S); print("raw",time.time()-t,flush=True)
pickle.dump((P,i,f),open(sys.argv[2]+"/raw.pkl","wb"))
i,f=ahepa.load_all(fs,S,True); print("der",time.time()-t, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump((P,i,f),open(sys.argv[2]+"/der.pkl","wb"))
E
cd $TMPDIR/w && . v/bin/activate && uv pip install -q pandas matplotlib && OMP_NUM_THREADS=1 python cache.py entries/miltiadous-2021 $TMPDIR/w
```

```
4 subj 4.319257497787476
raw 96.7618887424469
der 165.51464080810547 2.536164
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && cat > insp.py <<'E'
import pickle,sys,pandas as pd,numpy as np
pd.set_option("display.width",250,"display.max_columns",40,"display.max_rows",200)
P,i,f=pickle.load(open("raw.pkl","rb")); _,d,g=pickle.load(open("der.pkl","rb"))
i["Group"]=P.Group; i["dermin"]=d.minutes.round(2); i["dersub"]=d.subject_field;i["dergrp"]=d.group_field;i["derorig"]=d.original;i["dersd"]=d.bipolar_sd_uv
i["dmax"]=d.max_uv
print(i.drop(columns=["head","srate","channels","samples"]).round(2).to_string())
print(i[["srate","channels","ref","checksum_ok","events"]].drop_duplicates(), d[["srate","channels","ref","checksum_ok","events"]].drop_duplicates())
print(i.groupby("Group").minutes.describe(), P.groupby("Group")[["Age","MMSE"]].agg(["mean","std"]), P.groupby(["Group","Gender"]).size())
print(P.dtypes)
for n,t in(("raw",i),("der",d)):
    H=np.stack(t["head"]).reshape(88,-1); C=np.corrcoef(H); np.fill_diagonal(C,0); a=np.argwhere(np.triu(C)>.9); print(n,"pairs",a[:9],C.max()); print("dup minutes",t.samples.duplicated().sum())
E
python insp.py
```

```
participant_id  checksum_ok  minutes  events    ref subject_field group_field           original   sd_uv   max_uv  nan  flat_channels  bipolar_sd_uv Group  dermin   dersub dergrp            derorig  dersd     dmax
0         sub-001         True    10.00       0  A1 A2            A1           A     A1_reduced.edf   69.93  2879.64    0              0           5.56    AD   10.00  sub-001      A     A1_reduced.edf   4.69   161.52
1         sub-002         True    13.22       0  A1 A2           A10           A    A10_reduced.edf   64.91   713.28    0              0           6.62    AD   13.22  sub-002      A    A10_reduced.edf   5.67   318.91
2         sub-003         True     5.12       0  A1 A2           A11           A    A11_reduced.edf   88.82   528.27    0              0           7.50    AD    5.10  sub-003      A    A11_reduced.edf   7.40   138.10
3         sub-004         True    11.78       0  A1 A2           A12           A    A12_reduced.edf   73.01  2656.54    0              0           6.89    AD   11.77  sub-004      A    A12_reduced.edf   6.42   230.25
4         sub-005         True    13.40       0  A1 A2           A13           A    A13_reduced.edf  119.18  2117.48    0              0           8.74    AD   13.40  sub-005      A    A13_reduced.edf   6.54   298.66
5         sub-006         True    10.62       0  A1 A2           A14           A    A14_reduced.edf   78.57   602.29    0              0           8.50    AD   10.54  sub-006      A    A14_reduced.edf   7.14   166.47
6         sub-007         True    12.82       0  A1 A2            A2           A     A2_reduced.edf   76.22   538.28    0              0           6.45    AD   12.77  sub-007      A     A2_reduced.edf   5.61   158.17
7         sub-008         True    13.32       0  A1 A2            A3           A     A3_reduced.edf  915.24  6399.90    0              0          29.32    AD   13.22  sub-008      A     A3_reduced.edf  10.71   615.94
8         sub-009         True    10.23       0  A
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && cat > tr.py <<'E'
# timing on real data: held out first pair, train on rest
import pickle,sys,time,glob,numpy as np,jpype,jdk4py
sys.path.insert(0,sys.argv[1]); import ahepa
P,i,f=pickle.load(open("raw.pkl","rb"))
jpype.startJVM(str(jdk4py.JAVA_HOME/"lib/server/libjvm.so"),"-Xmx4g","-Djava.awt.headless=true",classpath=glob.glob("jar/*.jar"))
J=jpype.JClass
A=J("weka.core.Attribute");I=J("weka.core.Instances");D=J("weka.core.DenseInstance");AL=J("java.util.ArrayList")
def mk(M,p=136):
    al=AL(); [al.add(A(f"f{i}")) for i in range(p)]; cl=AL(); cl.add("a");cl.add("b"); al.add(A("class",cl)); ds=I("d",al,len(M)); ds.setClassIndex(p)
    for r in M: ds.add(D(1.0,jpype.JArray(jpype.JDouble)(r)))
    return ds
o=lambda s: jpype.JArray(jpype.JString)(s.split())
specs={"J48":("trees.J48","-R -N 3 -M 2 -Q 1"),"RF8":("trees.RandomForest","-depth 8 -S 1"),"RF":("trees.RandomForest","-S 1"),"NB":("bayes.NaiveBayes",""),"IBk":("lazy.IBk","-K 1"),"SMO":("functions.SMO",""),"MLP":("functions.MultilayerPerceptron","-N 10")}
E=J("weka.classifiers.Evaluation")
for en in sys.argv[2].split(","):
  for a,b in (("AD","CN"),("FTD","CN")):
    X=[np.c_[ahepa.matrix(f[s]["5s"],"m1",en),np.full(len(f[s]["5s"]),float(g==b))] for s,g in zip(P.participant_id,P.Group) if g in(a,b)]
    na=(P.Group==a).sum()
    k0,k1=(0,na) if a=="AD" else (len(X)-1,0)
    tr=mk(np.concatenate([x for k,x in enumerate(X) if k not in(k0,k1)])); te=mk(np.concatenate([X[k0],X[k1]]))
    for k,(c,op) in specs.items():
        cl=J("weka.classifiers."+c)(); cl.setOptions(o(op)); t=time.time(); cl.buildClassifier(tr); t1=time.time(); ev=E(tr); ev.evaluateModel(cl,te); print(en,a,b,tr.numInstances(),k,round(t1-t,1),round(time.time()-t1,1),round(ev.pctCorrect(),1),flush=True)
E
D=entries/miltiadous-2021
(python tr.py $D e1 > t1.txt 2>&1 & python tr.py $D e2 > t2.txt 2>&1 & wait); grep e1 t1.txt; grep e2 t2.txt
```

```
e1 AD CN 20887 J48 5.1 0.0 93.6
e1 AD CN 20887 RF8 14.8 0.0 96.7
e1 AD CN 20887 RF 16.9 0.0 96.5
e1 AD CN 20887 NB 0.5 0.0 56.5
e1 AD CN 20887 IBk 0.0 3.5 82.8
e1 AD CN 20887 SMO 4.4 0.0 97.8
e1 AD CN 20887 MLP 25.5 0.0 56.5
e1 FTD CN 15769 J48 3.0 0.0 47.8
e1 FTD CN 15769 RF8 10.3 0.0 55.0
e1 FTD CN 15769 RF 12.5 0.0 56.5
e1 FTD CN 15769 NB 0.3 0.0 52.2
e1 FTD CN 15769 IBk 0.0 3.2 54.7
e1 FTD CN 15769 SMO 3.0 0.0 53.4
e1 FTD CN 15769 MLP 19.6 0.0 50.7
e2 AD CN 20887 J48 4.5 0.0 93.1
e2 AD CN 20887 RF8 14.6 0.0 98.7
e2 AD CN 20887 RF 16.9 0.0 98.0
e2 AD CN 20887 NB 0.5 0.0 56.1
e2 AD CN 20887 IBk 0.0 3.1 78.2
e2 AD CN 20887 SMO 6.4 0.0 43.5
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && lscpu | grep -E "Model name|Thread|Core|L2|L1d"; curl -s -m 60 -o src.jar https://repo1.maven.org/maven2/nz/ac/waikato/cms/weka/weka-stable/3.8.5/weka-stable-3.8.5-sources.jar; mkdir -p src && cd src && unzip -qo ../src.jar 'weka/classifiers/functions/*' 'weka/classifiers/trees/RandomForest.java' && ls weka/classifiers/functions | head -40; sed -n '/public void buildClassifier/,/^  }/p' weka/classifiers/functions/MultilayerPerceptron.java; cat weka/classifiers/functions/neural/SigmoidUnit.java | sed -n '40,240p'; grep -n -A25 "public double \[\]\|updateWeights\|m_random\b" weka/classifiers/functions/neural/NeuralNode.java | head -150
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && cat > sc.py <<'E'
import pickle,sys,time,glob,numpy as np,jpype,jdk4py,concurrent.futures as cf
sys.path.insert(0,sys.argv[1]); import ahepa
P,i,f=pickle.load(open("raw.pkl","rb"))
jpype.startJVM(str(jdk4py.JAVA_HOME/"lib/server/libjvm.so"),"-Xmx6g",*sys.argv[3:],"-Djava.awt.headless=true",classpath=glob.glob("jar/*.jar"))
J=jpype.JClass
A=J("weka.core.Attribute");I=J("weka.core.Instances");D=J("weka.core.DenseInstance");AL=J("java.util.ArrayList")
def mk(M,p=136):
    al=AL(); [al.add(A(f"f{i}")) for i in range(p)]; cl=AL(); cl.add("a");cl.add("b"); al.add(A("class",cl)); ds=I("d",al,len(M)); ds.setClassIndex(p)
    for r in M: ds.add(D(1.0,jpype.JArray(jpype.JDouble)(r)))
    return ds
o=lambda s: jpype.JArray(jpype.JString)(s.split())
X=[np.c_[ahepa.matrix(f[s]["5s"]),np.full(len(f[s]["5s"]),float(g=="CN"))] for s,g in zip(P.participant_id,P.Group) if g in("FTD","CN")]
tr=mk(np.concatenate(X[1:-1]))
def go(a):
    c,op=a; cl=J("weka.classifiers."+c)(); cl.setOptions(o(op)); t=time.time(); cl.buildClassifier(tr); return time.time()-t
n=int(sys.argv[2])
for w in [("trees.RandomForest","-depth 8 -S 1"),("trees.J48","-R -N 3 -M 2 -Q 1")]:
    t=time.time()
    with cf.ThreadPoolExecutor(n) as p: r=list(p.map(go,[w]*4))
    print(sys.argv[2:],w[0],"4 fits wall",round(time.time()-t,1),np.round(r,1),flush=True)
E
D=entries/miltiadous-2021
python sc.py $D 4 -XX:+UseParallelGC 2>/dev/null; python sc.py $D 4 -XX:+UseSerialGC 2>/dev/null
```

```
WARNING: core mtj jar files are not available as resources to this classloader (jdk.internal.loader.ClassLoaders$AppClassLoader@6659c656)
['4', '-XX:+UseParallelGC'] trees.RandomForest 4 fits wall 14.0 [13.7 13.9 13.6 13.4]
['4', '-XX:+UseParallelGC'] trees.J48 4 fits wall 4.6 [4.4 4.6 4.4 4.4]
WARNING: core mtj jar files are not available as resources to this classloader (jdk.internal.loader.ClassLoaders$AppClassLoader@6659c656)
['4', '-XX:+UseSerialGC'] trees.RandomForest 4 fits wall 14.2 [14.1 13.9 13.9 14. ]
['4', '-XX:+UseSerialGC'] trees.J48 4 fits wall 4.2 [4.2 4.2 4.2 4.1]
Shell cwd was reset to
```

**Agent**

Good throughput: four fits take little longer than one. Now the perceptron port, checked for equality with Weka.

**Agent calls Bash**

```bash
cd $TMPDIR/w/src/weka/classifiers/functions && F=MultilayerPerceptron.java; grep -n "void initializeClassifier\|boolean next()\|void done\|void setEndsToLinear\|void setupInputs\|void setupOutputs\|void setupHiddenLayer\|double calculateErrors\|void updateNetworkWeights\|void resetNetwork\|Instance.* setClassType\|double\[\] distributionForInstance" $F; awk '/public void initializeClassifier/,/^  }/' $F; awk '/public boolean next\(\)/,/^  }/' $F; awk '/private void setupHiddenLayer/,/^  }/' $F; awk '/private double calculateErrors/,/^  }/' $F;  awk '/public double\[\] distributionForInstance/,/^  }/' $F; awk '/private Instances setClassType/,/^  }/' $F; awk '/class NeuralEnd/,/^  }$/' $F | sed -n 1,200p | grep -v '^ *\*' ; awk '/void setupOutputs/,/^  }/' $F; awk '/void setupInputs/,/^  }/' $F; grep -n "errorValue" -A22 neural/NeuralNode.java | head -60
```

```
1468:  private Instances setClassType(Instances inst) throws Exception {
1551:  private void resetNetwork() {
1575:  private double calculateErrors() throws Exception {
1597:  private void updateNetworkWeights(double l, double m) {
1608:  private void setupInputs() throws Exception {
1628:  private void setupOutputs() throws Exception {
1655:  private void setupHiddenLayer() {
1734:  private void setEndsToLinear() {
1797:  @Override public void initializeClassifier(Instances data) throws Exception {
1971:  @Override public boolean next() throws Exception {
2112:  @Override public void done() throws Exception {
2195:  public double[] distributionForInstance(Instance i) throws Exception {
  @Override public void initializeClassifier(Instances data) throws Exception {

    m_numItsPerformed = 0;

    if (m_instances == null || m_instances.numInstances() == 0) {
      // can classifier handle the data?
      getCapabilities().testWithFail(data);

[... 711 more lines not kept]
```

**Agent calls Bash**

```bash
cat > entries/miltiadous-2021/wekafit.py <<'E'
"""Weka's classifiers and the paper's two validations, for the claims of Miltiadous et al. (2021).

The classifiers are Weka 3.8.5's own (Section 2.2, paragraph 3 names that version), run in a Java virtual machine
inside this process. The jars come from Maven Central, checked by SHA-256; the Java runtime is the jdk4py package.

M6 of the claims file (settings of Section 4, paragraph 8; everything else is Weka's default, an assumption):
  J48   reduced error pruning (-R), 3 folds; w3 gives it the 8 folds
  RF    100 trees; w1 maximum depth 8, w2 8 backfitting folds, w3 defaults
  ANN   MultilayerPerceptron: 69 hidden units, rate 0.3, momentum 0.2, 500 passes
  SVM   SMO, linear kernel, C = 1. NB, NaiveBayes. kNN, IBk with k = 1 (3 and 5 are variants).

Weka's MultilayerPerceptron needs about 20 minutes per fit here, so `mlp_fit` is a compiled port of it: same
random numbers, order, normalisation and updates. In double precision it gives Weka's probabilities (the notebook
checks this); the runs use single precision for speed.
"""
import concurrent.futures
import hashlib
import os
import tempfile
import urllib.request

import jdk4py
import jpype
import numba
import numpy as np

WORKERS = 4
MAVEN = "https://repo1.maven.org/maven2/"
JARS = {
    "nz/ac/waikato/cms/weka/weka-stable/3.8.5/weka-stable-3.8.5.jar":
        "bc32e44d79a834cf231f81031a4173b373b0bd72970315f4d09e7c83f8bac8a2",
    "nz/ac/waikato/cms/weka/thirdparty/bounce/0.18/bounce-0.18.jar":
        "bffff1505335c02256b7ab2ccffbe4aa4d3ac9fe14c17557809b7c9d99d666ca",
    "com/googlecode/matrix-toolkits-java/mtj/1.0.4/mtj-1.0.4.jar":
        "27a53db335bc6af524b30f97ec3fb4b6df65e7648d70e752447c7dd9bc4697c8",
    "com/googlecode/netlib-java/netlib-java/1.1/netlib-java-1.1.jar":
        "814b9cf2425bd05d836055a7293a227c297c65126bb091fa50230905421b8126",
    "net/sourceforge/f2j/arpack_combined_all/0.1/arpack_combined_all-0.1.jar":
        "9964fb948ef213548a79b23dd480af9d72f1450824fa006bbfea211ac1ffa6dc",
    "com/github/vbmacher/java-cup-runtime/11b-20160615/java-cup-runtime-11b-20160615.jar":
        "5c01edb6a4371f601a1de816f36cd7da47cb8a34ecc99eac5fe7ed660854b559",
}
SPECS = {
    "J48": ("trees.J48", "-R -N 3 -M 2 -Q {seed}"),
    "J48 w3": ("trees.J48", "-R -N 8 -M 2 -Q {seed}"),
    "RF": ("trees.RandomForest", "-depth 8 -S {seed}"),
    "RF w2": ("trees.RandomForest", "-N 8 -S {seed}"),
    "RF w3": ("trees.RandomForest", "-S {seed}"),
    "SVM": ("functions.SMO", ""),
    "NB": ("bayes.NaiveBayes", ""),
    "kNN": ("lazy.IBk", "-K 1"),
    "kNN k=3": ("lazy.IBk", "-K 3"),
    "kNN k=5": ("lazy.IBk", "-K 5"),
}
NAMES = {"J48": "decision trees", "RF": "random forests", "ANN": "ANN", "SVM": "SVM", "NB": "Naive Bayes", "kNN": "kNN"}


def start():
    if jpype.isJVMStarted():
        return
    folder = tempfile.mkdtemp()
    paths = []
    for path, digest in JARS.items():
        with urllib.request.urlopen(MAVEN + path, timeout=180) as r:
            jar = r.read()
        if hashlib.sha256(jar).hexdigest() != digest:
            raise ValueError(f"checksum of {path}")
        paths.append(os.path.join(folder, path.split("/")[-1]))
        with open(paths[-1], "wb") as out:
            out.write(jar)
    jpype.startJVM(str(jdk4py.JAVA_HOME / "lib" / "server" / "libjvm.so"), "-Xmx6g", "-XX:+UseParallelGC",
                   "-Djava.awt.headless=true", classpath=paths)


def java_seed(seed):
    """Weka takes a Java int; the protocol's seeds are unsigned 32-bit, so the top bit is dropped."""
    return int(seed) & 0x7FFFFFFF


class Table:
    """The epochs of one two-class problem, by participant, as Weka instances. Class 0 is the positive class."""

    def __init__(self, blocks, labels, classes):
        J = jpype.JClass
        self.blocks = [np.asarray(b, float) for b in blocks]
        self.labels, self.classes = np.asarray(labels), classes
        self.y = np.array([classes.index(g) for g in labels])
        attributes = J("java.util.ArrayList")()
        for k in range(self.blocks[0].shape[1]):
            attributes.add(J("weka.core.Attribute")(f"f{k}"))
        values = J("java.util.ArrayList")()
        for c in classes:
            values.add(c)
        attributes.add(J("weka.core.Attribute")("class", values))
        self.empty = J("weka.core.Instances")("epochs", attributes, 0)
        self.empty.setClassIndex(self.blocks[0].shape[1])
        Dense, row = J("weka.core.DenseInstance"), jpype.JArray(jpype.JDouble)
        self.java = []
        for b, y in zip(self.blocks, self.y):
            part = J("weka.core.Instances")(self.empty, len(b))
            for r in np.column_stack([b, np.full(len(b), float(y))]):
                part.add(Dense(1.0, row(r)))
            self.java.append(part)

    def join(self, members):
        out = jpype.JClass("weka.core.Instances")(self.empty, int(sum(len(self.blocks[k]) for k in members)))
        for k in members:
            out.addAll(self.java[k])
        return out


def _classifier(name, seed):
    cls, options = SPECS[name]
    model = jpype.JClass("weka.classifiers." + cls)()
    model.setOptions(jpype.JArray(jpype.JString)(options.format(seed=java_seed(seed)).split()))
    return model


def _confusion(name, train, test, seed):
    model = _classifier(name, seed)
    model.buildClassifier(train)
    ev = jpype.JClass("weka.classifiers.Evaluation")(train)
    ev.evaluateModel(model, test)
    return np.array(ev.confusionMatrix())


# --- the perceptron -----------------------------------------------------------------------------------

@numba.njit(cache=False)
def _java_random(seed, n):
    """Weka's use of java.util.Random(seed): the shuffled order of n rows, and the generator's state after it."""
    mask = (1 << 48) - 1
    s = (seed ^ 0x5DEECE66D) & mask
    order = np.arange(n)
    for j in range(n - 1, 0, -1):
        bound = j + 1
        while True:
            s = (s * 0x5DEECE66D + 0xB) & mask
            bits = s >> 17
            if bound & (bound - 1) == 0:
                value = (bound * bits) >> 31
                break
            value = bits % bound
            if bits - value + bound - 1 < (1 << 31):
                break
        order[j], order[value] = order[value], order[j]
    return order, s


@numba.njit(cache=False)
def _java_doubles(s, n):
    mask = (1 << 48) - 1
    out = np.empty(n)
    for k in range(n):
        s = (s * 0x5DEECE66D + 0xB) & mask
        a = s >> 22
        s = (s * 0x5DEECE66D + 0xB) & mask
        out[k] = ((a << 27) + (s >> 21)) * (1.0 / (1 << 53))
    return out


@numba.njit(fastmath=True, nogil=True, cache=False)
def _mlp_train(X, y, order, W, b, V, c, epochs, rate, momentum):
    n_in, n_hid = X.shape[1], W.shape[0]
    dW, db, dV, dc = np.zeros_like(W), np.zeros_like(b), np.zeros_like(V), np.zeros_like(c)
    h, e, o = np.zeros_like(b), np.zeros_like(b), np.zeros_like(c)
    one = X.dtype.type(1)
    for _ in range(epochs):
        for r in order:
            x = X[r]
            for j in range(n_hid):
                z = b[j]
                wj = W[j]
                for i in range(n_in):
                    z += wj[i] * x[i]
                h[j] = 0 if z < -45 else (1 if z > 45 else one / (one + np.exp(-z)))
            for k in range(2):
                z = c[k]
                for j in range(n_hid):
                    z += V[k, j] * h[j]
                p = 0 if z < -45 else (1 if z > 45 else one / (one + np.exp(-z)))
                o[k] = ((one if y[r] == k else 0) - p) * p * (one - p)
            for j in range(n_hid):
                e[j] = (o[0] * V[0, j] + o[1] * V[1, j]) * h[j] * (one - h[j])
            for k in range(2):
                g = rate * o[k]
                dc[k] = g + momentum * dc[k]
                c[k] += dc[k]
                for j in range(n_hid):
                    dV[k, j] = g * h[j] + momentum * dV[k, j]
                    V[k, j] += dV[k, j]
            for j in range(n_hid):
                g = rate * e[j]
                db[j] = g + momentum * db[j]
                b[j] += db[j]
                wj, dj = W[j], dW[j]
                for i in range(n_in):
                    d = g * x[i] + momentum * dj[i]
                    dj[i] = d
                    wj[i] += d


def mlp_fit(X, y, seed, epochs=500, dtype=np.float32):
    """Weka's MultilayerPerceptron with its defaults; returns a function giving the probability of class 1."""
    n, p = X.shape
    hidden = (p + 2) // 2
    low, high = X.min(0), X.max(0)
    base, span = (high + low) / 2, np.where(high > low, (high - low) / 2, 1.0)
    order, state = _java_random(java_seed(seed), n)
    draws = (_java_doubles(state, 2 + hidden + p * hidden + 2 * hidden) * .1 - .05).astype(dtype)
    c, b = draws[:2].copy(), draws[2:2 + hidden].copy()
    W = np.ascontiguousarray(draws[2 + hidden:2 + hidden + p * hidden].reshape(p, hidden).T)
    V = np.ascontiguousarray(draws[2 + hidden + p * hidden:].reshape(hidden, 2).T)
    scaled = np.ascontiguousarray(((X - base) / span).astype(dtype))
    _mlp_train(scaled, np.asarray(y, np.int64), order, W, b, V, c, epochs, dtype(0.3), dtype(0.2))

    def predict(Z):
        with np.errstate(over="ignore"):
            hid = 1 / (1 + np.exp(-(((Z - base) / span) @ W.T.astype(float) + b)))
            out = 1 / (1 + np.exp(-(hid @ V.T.astype(float) + c)))
        return out[:, 1] / out.sum(1)
    return predict


def _count(truth, guess):
    return np.array([[np.sum((truth == a) & (guess == b)) for b in (0, 1)] for a in (0, 1)])


def _mlp_confusion(Xtr, ytr, Xte, yte, seed, epochs):
    return _count(yte, (mlp_fit(Xtr, ytr, seed, epochs)(Xte) > 0.5).astype(int))


# --- validations (M7) ---------------------------------------------------------------------------------

def pairs_p2(table):
    """One iteration per patient, paired in list order, the smaller class used again when it runs out (p2).
    The first min(n0, n1) of them are the pairs of p3."""
    a, b = np.flatnonzero(table.y == 0), np.flatnonzero(table.y == 1)
    n = len(a) if table.classes[1] == "CN" else max(len(a), len(b))
    return [(a[k % len(a)], b[k % len(b)]) for k in range(n)]


def lopo(table, names, pairs, seeds, epochs=500):
    """{(name, seed): confusion counts, iterations x 2 x 2 (truth, answer)}, all epochs of the pair held out."""
    everyone = range(len(table.blocks))

    def one(pair):
        rest = [k for k in everyone if k not in pair]
        train, test, out = table.join(rest), table.join(pair), {}
        for name in names:
            for seed in seeds[name]:
                if name == "ANN":
                    X, y = np.concatenate([table.blocks[k] for k in rest]), np.concatenate(
                        [np.full(len(table.blocks[k]), table.y[k]) for k in rest])
                    Xt, yt = np.concatenate([table.blocks[k] for k in pair]), np.concatenate(
                        [np.full(len(table.blocks[k]), table.y[k]) for k in pair])
                    out[name, seed] = _mlp_confusion(X, y, Xt, yt, seed, epochs)
                else:
                    out[name, seed] = _confusion(name, train, test, seed)
        return out
    with concurrent.futures.ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(one, pairs))
    return {key: np.stack([d[key] for d in done]) for key in done[0]}


def kfold(table, names, seeds, epochs=500, folds=10):
    """Weka's stratified cross-validation over epochs; confusion counts pooled over folds."""
    J = jpype.JClass

    def split(seed):
        data = table.join(range(len(table.blocks)))
        rng = J("java.util.Random")(java_seed(seed))
        data.randomize(rng)
        data.stratify(folds)
        return data, rng

    shuffled = {seed: split(seed) for seed in sorted({s for n in names for s in seeds[n]})}

    def one(job):
        name, seed, k = job
        data, _ = shuffled[seed]
        train, test = data.trainCV(folds, k, J("java.util.Random")(java_seed(seed) + k)), data.testCV(folds, k)
        if name == "ANN":
            get = lambda d: np.array([np.array(d.attributeToDoubleArray(i)) for i in range(d.numAttributes())]).T
            a, b = get(train), get(test)
            return _mlp_confusion(a[:, :-1], a[:, -1], b[:, :-1], b[:, -1], seed, epochs)
        return _confusion(name, train, test, seed)
    jobs = [(n, s, k) for n in names for s in seeds[n] for k in range(folds)]
    with concurrent.futures.ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(one, jobs))
    out = {}
    for (n, s, _), m in zip(jobs, done):
        out[n, s] = out.get((n, s), 0) + m
    return out


def scores(counts):
    """Accuracy, sensitivity and specificity in % (Equations 1 to 3); class 0 is positive."""
    m = np.asarray(counts, float)
    return (100 * (m[..., 0, 0] + m[..., 1, 1]) / m.sum((-1, -2)), 100 * m[..., 0, 0] / m[..., 0, :].sum(-1),
            100 * m[..., 1, 1] / m[..., 1, :].sum(-1))
E
cat > $TMPDIR/w/mt.py <<'E'
import sys,time,pickle,numpy as np,concurrent.futures as cf
sys.path.insert(0,sys.argv[1]); import ahepa,wekafit as w,jpype
P,i,f=pickle.load(open("raw.pkl","rb")); w.start(); J=jpype.JClass
sel=[(ahepa.matrix(f[s]["5s"]),g) for s,g in zip(P.participant_id,P.Group) if g in("FTD","CN")]
small=[x for x in sel if x[1]=="FTD"][:3]+[x for x in sel if x[1]=="CN"][:3]
t=w.Table([a for a,_ in small],[g for _,g in small],["FTD","CN"])
tr,te=[0,1,3,4],[2,5]
for seed in (7,3000000001):
  m=J("weka.classifiers.functions.MultilayerPerceptron")(); m.setOptions(jpype.JArray(jpype.JString)(["-N","3","-S",str(w.java_seed(seed))])); m.buildClassifier(t.join(tr))
  te_=t.join(te); pw=np.array([m.distributionForInstance(te_.instance(k))[1] for k in range(te_.numInstances())])
  X=np.concatenate([t.blocks[k] for k in tr]);y=np.concatenate([np.full(len(t.blocks[k]),t.y[k]) for k in tr]);Z=np.concatenate([t.blocks[k] for k in te])
  for d in (np.float64,np.float32): print(d.__name__,"max |dp|",np.abs(w.mlp_fit(X,y,seed,3,d)(Z)-pw).max())
X=np.concatenate([a for a,_ in sel]);y=np.concatenate([np.full(len(a),g=="CN") for a,g in sel]).astype(int)
def run(_):
    t0=time.time(); w.mlp_fit(X,y,1,20); return time.time()-t0
print("1 thread, 20 passes",len(X),run(0))
t0=time.time()
with cf.ThreadPoolExecutor(4) as p: print("4 threads",list(p.map(run,range(4))),time.time()-t0)
E
cd $TMPDIR/w && . v/bin/activate && python mt.py entries/miltiadous-2021 2>&1 | grep -v WARN; date -u
```

```
float64 max |dp| 2.398081733190338e-14
float32 max |dp| 1.5124854399584109e-05
float64 max |dp| 2.26929586233382e-13
float32 max |dp| 6.802184164111935e-05
1 thread, 20 passes 16394 0.8796005249023438
4 threads [2.255242109298706, 1.4555177688598633, 1.6224567890167236, 1.493767261505127] 2.2557482719421387
Sat Dec 26 10:45:20 UTC 2026
Shell cwd was reset to
```

**Agent**

The port matches Weka to 1e-13 in double precision and about 5e-5 in single. A full perceptron fit now takes around 40 s. Next: can the paper's 28 participants be identified from Table 1?

**Agent calls Bash**

```bash
cat >> entries/miltiadous-2021/ahepa.py <<'E'


# Table 1 of the paper: men, women, mean age, SD, mean MMSE, SD, and the range of recording lengths (Section 2.1).
TABLE1 = {"AD": (6, 4, 70.5, 7.1, 19.7, 2.76, (11, 17)), "FTD": (6, 4, 67.5, 4.5, 21.5, 1.83, (11, 17)),
          "CN": (4, 4, 68.5, 7.2, 30.0, 0.0, (20, 23))}


def subsets_matching_table1(table, group, minutes=None):
    """How many subsets of a group have the sexes of Table 1 and its means and SDs of age and MMSE as printed
    (SD with divisor N or N - 1). With `minutes`, only participants whose recording length is in the paper's range."""
    men, women, age, age_sd, mmse, mmse_sd, (lo, hi) = TABLE1[group]
    g = table[table.Group == group]
    if minutes is not None:
        g = g[g.participant_id.map(minutes).between(lo, hi)]
    n = men + women

    def sums(sex, k):
        v = g[g.Gender == sex][["Age", "MMSE"]].to_numpy(float)
        if len(v) < k:
            return None
        idx = np.array(list(itertools.combinations(range(len(v)), k)))
        return np.stack([v[idx, 0].sum(1), (v[idx, 0] ** 2).sum(1), v[idx, 1].sum(1), (v[idx, 1] ** 2).sum(1)], 1)
    m, f = sums("M", men), sums("F", women)
    total, both, ages = 0, 0, 0
    if m is None or f is None:
        return {"group": group, "candidates": len(g), "subsets": 0, "age mean matches": 0, "age and MMSE match": 0}
    near = lambda x, value, digits: np.abs(x - value) <= 0.5 * 10.0 ** -digits + 1e-9
    for row in m:
        s = row + f
        am, mm = s[:, 0] / n, s[:, 2] / n
        av, mv = np.maximum(s[:, 1] / n - am ** 2, 0), np.maximum(s[:, 3] / n - mm ** 2, 0)
        sd = lambda v, value, d: near(np.sqrt(v), value, d) | near(np.sqrt(v * n / (n - 1)), value, d)
        a = near(am, age, 1) & sd(av, age_sd, 1)
        total += len(s)
        ages += int(a.sum())
        both += int((a & near(mm, mmse, 1) & sd(mv, mmse_sd, 2)).sum())
    return {"group": group, "candidates": len(g), "subsets": total, "age mean and SD match": ages,
            "age and MMSE match": both}
E
sed -i 's/^import io$/import io\nimport itertools/' entries/miltiadous-2021/ahepa.py
cat > $TMPDIR/w/co.py <<'E'
import sys,pickle,numpy as np,pandas as pd,time
sys.path.insert(0,sys.argv[1]); import ahepa
P,i,f=pickle.load(open("raw.pkl","rb")); mi=dict(zip(i.participant_id,i.minutes))
t=time.time()
for g in("AD","FTD","CN"): print(ahepa.subsets_matching_table1(P,g),time.time()-t); 
for g in("AD","FTD","CN"): print("len",ahepa.subsets_matching_table1(P,g,mi))
P["orig"]=i.original; P["short"]=P.orig.str.extract(r"^[ACF](\d+)_")[0].astype(int)
for g in("AD","FTD","CN"):
    q=P[(P.Group==g)&(P.short<100)]; n=8 if g=="CN" else 10
    for k in (n,99):
        r=q[q.short<=k]; print(g,len(r),"M",(r.Gender=="M").sum(),r.Age.mean().round(2),r.Age.std().round(2),r.MMSE.mean(),r.MMSE.std().round(2),np.round(r.participant_id.map(mi).agg(["min","max","mean"]).values,1))
# sidecar
from concurrent.futures import ThreadPoolExecutor as T
fs=ahepa.snapshot()
side=list(T(8).map(lambda s: ahepa.read_json(fs,f"{s}/eeg/{s}_task-eyesclosed_eeg.json"),P.participant_id))
d=np.array([s["RecordingDuration"] for s in side])-i.minutes*60
print("duration diff",np.abs(d).max(), {str({k:v for k,v in s.items() if k!="RecordingDuration"}) for s in side}.__len__())
ids=[v["id"] for k,v in fs.items() if k.endswith(".set")]; print(len(ids),len(set(ids)))
print(P[P.short<100][["participant_id","orig"]].T.to_string())
E
cd $TMPDIR/w && . v/bin/activate && python co.py entries/miltiadous-2021
python - <<'E'
# reference and spectrum of raw files
import sys,pickle
sys.path.insert(0,"entries/miltiadous-2021"); import ahepa,numpy as np,scipy.signal as ss
fs=ahepa.snapshot()
for s in ("sub-001","sub-040","sub-075"):
    for der in (False,True):
        m,ok=ahepa.read_set(fs,s,der); x=np.asarray(m["data"],float); n=[str(c.labels) for c in m["chanlocs"]]
        f,p=ss.welch(x,500,nperseg=2000); pm=np.median(p,0)
        print(s,der,"Cz sd",x[n.index("Cz")].std().round(1),"psd",{h:float('%.2g'%pm[np.argmin(abs(f-h))]) for h in(.25,.5,1,10,40,48,50,60,70,80,100)}, "mean abs avg-ref", np.abs(x.mean(0)).mean().round(2))
        ev=np.atleast_1d(m["event"]); print([ (getattr(e,"type",None),float(getattr(e,"latency",0)),getattr(e,"duration",None)) for e in ev[:3]])
E
```

```
{'group': 'AD', 'candidates': 36, 'subsets': 9818424, 'age mean and SD match': 1948, 'age and MMSE match': 6} 0.2928781509399414
{'group': 'FTD', 'candidates': 23, 'subsets': 378378, 'age mean and SD match': 31, 'age and MMSE match': 0} 0.43497657775878906
{'group': 'CN', 'candidates': 29, 'subsets': 1009800, 'age mean and SD match': 358, 'age and MMSE match': 358} 0.6021270751953125
len {'group': 'AD', 'candidates': 29, 'subsets': 813960, 'age mean and SD match': 183, 'age and MMSE match': 2}
len {'group': 'FTD', 'candidates': 12, 'subsets': 15, 'age mean and SD match': 0, 'age and MMSE match': 0}
len {'group': 'CN', 'candidates': 0, 'subsets': 0, 'age mean matches': 0, 'age and MMSE match': 0}
AD 10 M 3 68.0 8.86 19.0 4.27 [10.  21.5 13.3]
AD 14 M 5 67.71 7.66 18.571428571428573 4.13 [ 5.1 21.5 12.4]
FTD 10 M 8 68.0 6.51 22.3 2.31 [ 8.  13.2 10.4]
FTD 10 M 8 68.0 6.51 22.3 2.31 [ 8.  13.2 10.4]
CN 8 M 7 68.0 6.68 30.0 0.0 [13.  17.  14.8]
CN 10 M 8 67.7 6.29 30.0 0.0 [13.  17.  14.8]
duration diff 1.1368683772161603e-13 1
176 176
                            0                1                2                3                4                5               6               7               8               9               10              32              34              35              36               37              38              39              40              41              42              61              63              64              65               66              67              68              69              70              71              83              86              87
participant_id         sub-001          sub-002          sub-003          sub-004          sub-005          sub-006         sub-007         sub-008         sub-009         sub-010         sub-011         sub-033         sub-035         sub-036         sub-037          sub-038         sub-039         sub-040         sub-041         sub-042         sub-043         sub-062         sub-0
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/miltiadous-2021 && python - <<'E'
s=open("wekafit.py").read()
s=s.replace('''def _count(truth, guess):''','''def knn_guess(Xtr, ytr, Xte, k=1):
    """The class IBk gives: Euclidean distance on attributes scaled by the training range, majority of k."""
    low, span = Xtr.min(0), np.ptp(Xtr, axis=0)
    span = np.where(span > 0, span, 1.0)
    a, b = (Xtr - low) / span, (Xte - low) / span
    centre = a.mean(0)
    a, b = a - centre, b - centre
    out = np.empty((len(b), len(np.atleast_1d(k))), int)
    norm = (a ** 2).sum(1)
    for s in range(0, len(b), 500):
        part = b[s:s + 500]
        d = norm - 2 * part @ a.T
        near = np.argpartition(d, max(np.atleast_1d(k)), axis=1)[:, :max(np.atleast_1d(k))]
        near = np.take_along_axis(near, np.argsort(np.take_along_axis(d, near, 1), axis=1), 1)
        for c, kk in enumerate(np.atleast_1d(k)):
            out[s:s + 500, c] = ytr[near[:, :kk]].mean(1) > 0.5
    return out if np.ndim(k) else out[:, 0]


def _count(truth, guess):''')
s=s.replace('''Weka's MultilayerPerceptron needs''','''kNN is computed here as IBk does it (`knn_guess`), and checked against IBk in the notebook, because it is faster.
Weka's MultilayerPerceptron needs''')
s=s.replace('''def _mlp_confusion(Xtr, ytr, Xte, yte, seed, epochs):
    return''','''def _array_confusion(name, Xtr, ytr, Xte, yte, seed, epochs):
    if name.startswith("kNN"):
        return _count(yte, knn_guess(Xtr, ytr.astype(int), Xte, int(name.partition("=")[2] or 1)))
    return''')
s=s.replace('''        rest = [k for k in everyone if k not in pair]
        train, test, out = table.join(rest), table.join(pair), {}
''','''        rest = [k for k in everyone if k not in pair]
        train, test, out = table.join(rest), table.join(pair), {}
        (X, y), (Xt, yt) = table.arrays(rest), table.arrays(pair)
''')
a=s.index('                if name == "ANN":\n                    X, y'); b=s.index('                else:\n                    out[name, seed] = _confusion')
s=s[:a]+'''                if name in ("ANN", "kNN", "kNN k=3", "kNN k=5"):
                    out[name, seed] = _array_confusion(name, X, y, Xt, yt, seed, epochs)
'''+s[b:]
s=s.replace('''def _classifier(name''','''def _classifier(name''',1).replace('''        return out


def _classifier''','''        return out

    def arrays(self, members):
        return (np.concatenate([self.blocks[k] for k in members]),
                np.concatenate([np.full(len(self.blocks[k]), self.y[k]) for k in members]))


def _classifier''')
s=s.replace('def kfold(table, names, seeds, epochs=500, folds=10):\n    """Weka\'s stratified cross-validation over epochs; confusion counts pooled over folds."""',
'def kfold(table, names, seeds, epochs=500, folds=10, use=None):\n    """Weka\'s stratified cross-validation over epochs; confusion counts pooled over folds. `use` gives the folds to\n    run for a classifier (all by default)."""')
s=s.replace('if name == "ANN":\n            get','if name in ("ANN", "kNN", "kNN k=3", "kNN k=5"):\n            get').replace("return _mlp_confusion(a[:, :-1], a","return _array_confusion(name, a[:, :-1], a")
s=s.replace("for k in range(folds)]\n","for k in (use or {}).get(n, range(folds))]\n")
s+='''

def summary(counts):
    """Mean and SD (divisor N, Equation 4) over iterations, and the readings of sensitivity and specificity: (a)
    averaged over iterations, (b) from the counts summed over them. `larger` is the mean accuracy of always
    answering the larger class of each test set."""
    acc, sens, spec = scores(counts)
    pooled = scores(counts.sum(0))
    larger = 100 * counts.sum(2).max(1) / counts.sum((1, 2))
    return {"n": len(acc), "mean": acc.mean(), "sd": acc.std(), "min": acc.min(), "max": acc.max(),
            "sens_a": sens.mean(), "spec_a": spec.mean(), "sens_b": pooled[1], "spec_b": pooled[2],
            "larger": larger.mean()}


def spread(pairs, n):
    """n of the pairs, evenly spaced along the list."""
    return [pairs[k] for k in np.unique(np.linspace(0, len(pairs) - 1, n).round().astype(int))]
'''
open("wekafit.py","w").write(s)
E
python - <<'E'
s=open("ahepa.py").read()
s=s.replace("def subsets_matching_table1(table, group, minutes=None):","def subsets_matching_table1(table, group, minutes=None, loosen=1):")
s=s.replace("in the paper's range.\"\"\"","in the paper's range.\n    `loosen` multiplies the rounding error allowed.\"\"\"")
s=s.replace("<= 0.5 * 10.0","<= loosen * 0.5 * 10.0").replace('"age mean matches": 0,','"age mean and SD match": 0,')
open("ahepa.py","w").write(s)
E
cat > $TMPDIR/w/kt.py <<'E'
import sys,pickle,numpy as np,time
sys.path.insert(0,sys.argv[1]); import ahepa,wekafit as w
P,i,f=pickle.load(open("raw.pkl","rb")); w.start()
t=w.Table([ahepa.matrix(f[s]["5s"]) for s in P.participant_id[P.Group!="AD"]],list(P.Group[P.Group!="AD"]),["FTD","CN"])
pr=w.pairs_p2(t)[:4]; print(len(w.pairs_p2(t)))
for n in ("kNN","kNN k=3","kNN k=5"):
    t0=time.time(); a=w.lopo(t,[n],pr,{n:[1]})[n,1]; t1=time.time()
    b=np.stack([w._confusion(n,t.join([k for k in range(52) if k not in p]),t.join(p),1) for p in pr]); print(n,t1-t0,time.time()-t1,np.abs(a-b).max(),a.tolist(),b.tolist())
t0=time.time(); r=w.lopo(t,["J48","RF","SVM","NB","kNN"],pr,{n:[1] for n in w.SPECS}); print("4 pairs",time.time()-t0); [print(k,w.summary(v)) for k,v in r.items()]
E
cd $TMPDIR/w && . v/bin/activate && OPENBLAS_NUM_THREADS=1 python kt.py entries/miltiadous-2021 2>&1 | grep -v WARN
```

```
23
kNN 0.254439115524292 7.574700117111206 9.0 [[[151, 68], [18, 291]], [[72, 184], [46, 310]], [[122, 106], [8, 333]], [[112, 141], [98, 307]]] [[[151.0, 68.0], [18.0, 291.0]], [[72.0, 184.0], [55.0, 301.0]], [[122.0, 106.0], [8.0, 333.0]], [[112.0, 141.0], [98.0, 307.0]]]
kNN k=3 0.24164128303527832 7.668974876403809 6.0 [[[149, 70], [12, 297]], [[70, 186], [33, 323]], [[128, 100], [7, 334]], [[128, 125], [82, 323]]] [[[149.0, 70.0], [11.0, 298.0]], [[70.0, 186.0], [39.0, 317.0]], [[128.0, 100.0], [7.0, 334.0]], [[128.0, 125.0], [82.0, 323.0]]]
kNN k=5 0.24644875526428223 8.504926204681396 5.0 [[[150, 69], [7, 302]], [[68, 188], [27, 329]], [[121, 107], [8, 333]], [[146, 107], [89, 316]]] [[[150.0, 69.0], [7.0, 302.0]], [[68.0, 188.0], [32.0, 324.0]], [[121.0, 107.0], [8.0, 333.0]], [[146.0, 107.0], [89.0, 316.0]]]
4 pairs 23.511656284332275
('J48', 1) {'n': 4, 'mean': np.float64(72.82642495472035), 'sd': np.float64(11.463631390687196), 'min': np.float64(57.765151515151516), 'max': np.float64(88.75379939209726), 'sens_a': np.float64(67.19769565339098), 'spec_a': np.float64(76.64036349190174), 'sens_b': np.float64(67.67782426778243), 'spec_b': np.float64(77.8880226789511), 'larger': np.float64(59.54312877979063)}
('RF', 1) {'n': 4, 'mean': np.float64(85.2739524540529), 'sd': np.float64(11.799361586617104), 'min': np.float64(66.60808435852373), 'max': np.float64(96.96969696969697), 'sens_a': np.float64(68.05557951971797), 'spec_a': np.float64(96.57444527022876), 'sens_b': np.float64(68.41004184100419), 'spec_b': np.float64(96.52728561304039), 'larger': np.float64(59.54312877979063)}
('SVM', 1) {'n': 4, 'mean': np.float64(85.47479578133078), 'sd': np.float64(13.055515647899684), 'min': np.float64(64.67486818980667), 'max': np.float64(98.67424242424242), 'sens_a': np.float64(73.30126002613554), 'spec_a': np.float64(93.78921316869322), 'sens_b': np.float64(73.84937238493724), 'spec_b': np.float64(93.47980155917789), 'larger': np.float64(59.54312877979063)}
('NB', 1) {'
[... 2 more lines not kept]
```

**Agent**

The small kNN difference comes from IBk widening its scaling range with each test epoch it sees. I reproduce that exactly, then write the main notebook.

**Agent calls Bash**

```bash
cd entries/miltiadous-2021 && python - <<'E'
s=open("wekafit.py").read()
a=s.index("def knn_guess"); b=s.index("def _count(truth")
s=s[:a]+'''def knn_guess(Xtr, ytr, Xte, k=1):
    """The class IBk gives each test row: Euclidean distance on attributes scaled by their range, majority of k.
    As in IBk, the range is the training rows' and widens with each test row met."""
    centre = Xtr.mean(0)
    a, b = Xtr - centre, Xte - centre
    low = np.minimum(np.minimum.accumulate(b, 0), a.min(0))
    high = np.maximum(np.maximum.accumulate(b, 0), a.max(0))
    new = np.flatnonzero(((np.diff(low, axis=0) != 0) | (np.diff(high, axis=0) != 0)).any(1)) + 1
    squares, guess = a ** 2, np.empty(len(b), int)
    starts = np.unique(np.r_[0, new, np.arange(0, len(b), 500)])
    for s, e in zip(starts, np.r_[starts[1:], len(b)]):
        span = high[s] - low[s]
        w = np.where(span > 0, 1 / np.where(span > 0, span, 1) ** 2, 0)
        d = squares @ w - 2 * (b[s:e] * w) @ a.T
        near = np.argpartition(d, k, axis=1)[:, :k]
        guess[s:e] = ytr[near].mean(1) > 0.5
    return guess


'''+s[b:]
open("wekafit.py","w").write(s)
E
cd $TMPDIR/w && . v/bin/activate && sed -i 's/^t0=time.time(); r=w.lopo.*$//' kt.py && OPENBLAS_NUM_THREADS=1 python kt.py entries/miltiadous-2021 2>&1 | grep -v WARN | cut -c1-60
```

```
23
kNN 0.2416856288909912 7.4398133754730225 0.0 [[[151, 68], [
kNN k=3 0.22894573211669922 7.680143117904663 0.0 [[[149, 70
kNN k=5 0.2321169376373291 8.573402643203735 0.0 [[[150, 69]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb1.py <<'E'
# builds notebook 1; TEXT holds the conclusions, filled in after the development run
import nbformat as nbf, sys, json, os
from nbformat.v4 import new_markdown_cell as M, new_code_cell as C
out=sys.argv[1]; T=json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else {}
def txt(k): return T.get(k,f"TODO {k}")
cells=[]
def md(s): cells.append(M(s.strip("\n")))
def code(s,*tags): cells.append(C(s.strip("\n"),metadata={"tags":list(tags)} if tags else {}))

md(txt("header1"))
code('''
import os
os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"
import time
import warnings
import zlib

import jpype
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.signal

import ahepa
import wekafit as wf

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()
files = ahepa.snapshot()
people = ahepa.participants(files)
subjects = list(people.participant_id)
info, feats = ahepa.load_all(files, subjects)
info = people.merge(info, on="participant_id")
minutes = dict(zip(info.participant_id, info.minutes))
wf.start()
PROBLEMS = {"AD/CN": ["AD", "CN"], "FTD/CN": ["FTD", "CN"], "AD/FTD": ["AD", "FTD"]}
CLASSIFIERS = ["J48", "RF", "ANN", "SVM", "NB", "kNN"]


def seed(claim, k=0):
    return zlib.crc32(f"miltiadous-2021/{claim}".encode()) + 1000 * k


def table(problem, setting="5s", montage="m1", energy="e1"):
    use = people[people.Group.isin(PROBLEMS[problem])]
    return wf.Table([ahepa.matrix(feats[s][setting], montage, energy) for s in use.participant_id],
                    list(use.Group), PROBLEMS[problem])


print(f"{len(info)} recordings of {ahepa.DATASET} version {ahepa.VERSION} read in {time.time() - started:.0f} s; "
      f"Weka {jpype.JClass('weka.core.Version').VERSION}")
''')
md("## Data check\n\nEach check of the metadata against the values is stated under its output.")
code('''
print("Participants by group and sex:")
print(pd.crosstab(info.Group, info.Gender).to_string())
print("\\nAge, MMSE and recording length (min) by group, mean and SD (N - 1):")
print(info.groupby("Group")[["Age", "MMSE", "minutes"]].agg(["mean", "std", "min", "max"]).round(2).to_string())
print("\\nChecksums equal to the snapshot's:", int(info.checksum_ok.sum()), "of", len(info))
print("Sampling rates:", info.srate.unique(), "; channels:", info.channels.unique(), "; reference field:", info.ref.unique(),
      "; event entries in the raw files:", int(info.events.sum()), "; NaN samples:", int(info.nan.sum()),
      "; flat channels:", int(info.flat_channels.sum()))
print("group field inside the file agrees with participants.tsv:",
      int((info.group_field.map({"A": "AD", "F": "FTD", "C": "CN"}) == info.Group).sum()), "of", len(info))
sidecar = ahepa.read_json(files, f"{subjects[0]}/eeg/{subjects[0]}_task-eyesclosed_eeg.json")
print("sub-001 sidecar: duration", sidecar["RecordingDuration"], "s against", round(minutes[subjects[0]] * 60, 1),
      "s in the file; reference", sidecar["EEGReference"])
epochs = pd.Series({s: len(feats[s]["5s"]) for s in subjects})
print("\\nEpochs of 5 s with 2.5 s overlap, by group:")
print(epochs.groupby(info.set_index("participant_id").Group).agg(["sum", "min", "median", "max"]).to_string())
print("\\nMedian channel SD, raw referential signal (uV):", info.sd_uv.quantile([0, .25, .5, .75, 1]).round(1).tolist())
print("Median derivation SD, bipolar 0.5-48 Hz (uV):   ", info.bipolar_sd_uv.quantile([0, .25, .5, .75, 1]).round(1).tolist())
print("Largest absolute raw value (uV):                ", info.max_uv.quantile([0, .25, .5, .75, 1]).round(0).tolist())
''', "sanity")
md(txt("sanity"))
code('''
# Recordings deposited twice: file checksums, and correlation of a 1 s stretch of all 19 channels from 10 s on.
ids = [files[ahepa.set_path(s)]["id"] for s in subjects]
heads = np.corrcoef(np.stack(info["head"]).reshape(len(info), -1))
np.fill_diagonal(heads, 0)
print("distinct checksums:", len(set(ids)), "of", len(ids), "; largest correlation between two recordings:", heads.max().round(3))

# Do the group labels carry the slowing that dementia is known for? Share of e2 power by band, median of epochs.
share = {}
for s in subjects:
    f = feats[s]["5s"][:, :17][:, :, [ahepa.FEATURES.index(f"e2_{b}") for b in ahepa.BANDS]]
    widths = np.array([hi - lo for lo, hi in ahepa.BANDS.values()])
    p = np.median(f, axis=0).mean(0) * widths
    share[s] = p / p.sum()
share = pd.DataFrame(share, index=list(ahepa.BANDS)).T
share["theta/alpha"] = share.theta / share.alpha
print("\\nBand share of power and theta/alpha ratio, median over participants:")
print(share.groupby(info.set_index("participant_id").Group).median().round(3).to_string())
''', "sanity")
md(txt("sanity2"))
code('''
# finding: the paper's participants. Recording lengths against Section 2.1 of the paper.
import ahepa
files_ = ahepa.snapshot()
listed = ahepa.participants(files_)
length = {s: ahepa.read_json(files_, f"{s}/eeg/{s}_task-eyesclosed_eeg.json")["RecordingDuration"] / 60
          for s in listed.participant_id}
listed["minutes"] = listed.participant_id.map(length)
print(listed.groupby("Group").minutes.agg(["size", "min", "mean", "max"]).round(1).to_string())
print("paper: AD and FTD 11 to 17 min (mean 13), CN 20 to 23 min (mean 21)")
print("CN recordings of 20 min or more:", int((listed[listed.Group == "CN"].minutes >= 20).sum()), "of", int((listed.Group == "CN").sum()))
print("\\nSubsets with the group size, sexes, age and MMSE of the paper's Table 1:")
for g in ("AD", "FTD", "CN"):
    print(ahepa.subsets_matching_table1(listed, g))
''', "finding-paper-sample")
code('''
# finding: durations, MMSE spread and reference in the README against the files.
readme = ahepa._get(files["README"]["url"]).decode(errors="replace")
print([l.strip() for l in readme.splitlines() if "MMSE for the AD" in l or "Each recording lasted" in l or "common reference" in l])
print(info.groupby("Group").minutes.agg(["min", "max", "sum"]).round(1).to_string())
print("SD of MMSE, FTD:", info[info.Group == "FTD"].MMSE.std().round(2), "; SD of age, FTD:", info[info.Group == "FTD"].Age.std().round(2))
m, _ = ahepa.read_set(files, "sub-001")
names = [str(c.labels) for c in m["chanlocs"]]
print("sub-001, SD of channel Cz (uV):", np.asarray(m["data"], float)[names.index("Cz")].std().round(1), "; reference field:", m["ref"])
''', "finding-readme")
code('''
# finding: identifiers of the original recordings kept inside the files.
prefix = info.original.str.replace("_reduced.edf", "")
print(info[prefix != info.subject_field][["participant_id", "subject_field", "original"]].to_string(index=False))
print("files made from a *_reduced.edf:", int(info.original.str.endswith("_reduced.edf").sum()), "of", len(info))
short = prefix.str[1:].astype(int) < 100
print("\\nParticipants whose original name is a short number (A1 to A14, C1 to C10, F1 to F10):")
print(info[short].groupby("Group").agg(n=("Age", "size"), men=("Gender", lambda g: (g == "M").sum()), age=("Age", "mean"),
      age_sd=("Age", "std"), mmse=("MMSE", "mean"), mmse_sd=("MMSE", "std"), min_len=("minutes", "min"), max_len=("minutes", "max")).round(2).to_string())
''', "finding-original-names")
md(txt("findings"))
md("## Checks of the classifiers\\n\\nThe perceptron and kNN are not run through Weka's own classes (`wekafit.py`), so both are compared with them here on a few recordings.".replace("\\\\n","\n").replace("\\n","\n"))
code('''
sample = wf.Table([ahepa.matrix(feats[s]["5s"]) for s in subjects[:3] + subjects[-3:]], ["AD"] * 3 + ["FTD"] * 3, ["AD", "FTD"])
train, test = [0, 1, 3, 4], [2, 5]
(X, y), (Z, yz) = sample.arrays(train), sample.arrays(test)
weka_test = sample.join(test)
model = jpype.JClass("weka.classifiers.functions.MultilayerPerceptron")()
model.setOptions(jpype.JArray(jpype.JString)(["-N", "5", "-S", "11"]))
model.buildClassifier(sample.join(train))
theirs = np.array([model.distributionForInstance(weka_test.instance(k))[1] for k in range(len(Z))])
for kind in (np.float64, np.float32):
    print(f"perceptron, 5 passes, {kind.__name__}: largest difference in probability from Weka",
          f"{np.abs(wf.mlp_fit(X, y, 11, 5, kind)(Z) - theirs).max():.1e} over {len(Z)} epochs")
for k in (1, 3, 5):
    print(f"kNN, k = {k}: counts from Weka's IBk", wf._confusion("kNN" if k == 1 else f"kNN k={k}", sample.join(train), weka_test, 0).astype(int).tolist(),
          "; here", wf._count(yz, wf.knn_guess(X, y, Z, k)).tolist())
''', "sanity")
md(txt("methods"))
code('''
OWNER = {("J48", "AD/CN"): "lopo-adcn-decision-trees", ("RF", "FTD/CN"): "lopo-ftdcn-random-forests"}
RANK = {"AD/CN": "lopo-adcn-ranking", "FTD/CN": "lopo-ftdcn-ranking", "AD/FTD": "lopo-adftd-low-accuracy"}
tables = {p: table(p) for p in PROBLEMS}
pairs = {p: wf.pairs_p2(tables[p]) for p in PROBLEMS}
n3 = {p: int(np.bincount(tables[p].y).min()) for p in PROBLEMS}   # p3: the first n3 pairs
extra = ["kNN k=3", "kNN k=5"]
counts, ann_pairs = {}, {p: pairs[p][::2] for p in PROBLEMS}
for p in PROBLEMS:
    t0 = time.time()
    fast = [c for c in CLASSIFIERS if c != "ANN"] + extra
    got = wf.lopo(tables[p], fast, pairs[p], {c: [seed(OWNER.get((c, p), RANK[p]))] for c in fast})
    counts.update({(p, c): v for (c, _), v in got.items()})
    t1 = time.time()
    counts[p, "ANN"] = next(iter(wf.lopo(tables[p], ["ANN"], ann_pairs[p], {"ANN": [seed(RANK[p])]}).values()))
    print(f"{p}: {len(tables[p].blocks)} participants, {sum(map(len, tables[p].blocks))} epochs, {len(pairs[p])} iterations "
          f"in {t1 - t0:.0f} s; ANN {len(ann_pairs[p])} iterations in {time.time() - t1:.0f} s")
PAPER = pd.DataFrame({"AD/CN": [78.5, 77.07, 73, 68, 63, 60], "FTD/CN": [79.6, 86.3, 69.2, 75, 73.8, 67.3],
                      "AD/FTD": [73, 64, 61, 68, 52, 51]}, index=CLASSIFIERS)
PAPER_SD = pd.DataFrame({"AD/CN": [5.8, 7.1, 9.4, 11.1, 14, 11.3], "FTD/CN": [11.2, 7.1, 14.1, 12.6, 25, 9.8],
                         "AD/FTD": [11, 12.6, 15.89, 18, 21.3, 18.2]}, index=CLASSIFIERS)


def lopo_table(p, names=CLASSIFIERS, pick=slice(None)):
    rows = {c: wf.summary(counts[p, c][pick]) for c in names}
    out = pd.DataFrame(rows).T
    if names == CLASSIFIERS:
        out.insert(3, "paper", PAPER[p])
        out.insert(4, "paper_sd", PAPER_SD[p])
    return out.astype(float).round(1)


for p in PROBLEMS:
    print(f"\\n{p}, leave one patient out (p2), % of epochs; {PROBLEMS[p][0]} positive")
    print(lopo_table(p).to_string())
''')
code('''
fig, axes = plt.subplots(1, 3, figsize=(12, 3.6), sharey=True)
for ax, p in zip(axes, PROBLEMS):
    for k, c in enumerate(CLASSIFIERS):
        acc = wf.scores(counts[p, c])[0]
        ax.plot(np.full(len(acc), k) + np.linspace(-.15, .15, len(acc)), acc, ".", color="0.7", ms=4, label="iteration" if k == 0 else None)
        ax.plot(k, acc.mean(), "o", color="C0", label="mean, here" if k == 0 else None)
        ax.errorbar(k + .25, PAPER.loc[c, p], PAPER_SD.loc[c, p], fmt="s", color="C1", ms=5, label="paper, mean and SD" if k == 0 else None)
    ax.axhline(wf.summary(counts[p, "J48"])["larger"], ls="--", color="0.5", lw=1, label="larger class")
    ax.set_xticks(range(6), CLASSIFIERS)
    ax.set_title(p)
    ax.set_ylim(0, 101)
axes[0].set_ylabel("accuracy (% of epochs)")
axes[0].legend(fontsize=7, loc="lower left")
plt.tight_layout()
plt.show()
print("Range of all plotted accuracies:", round(min(wf.scores(v)[0].min() for v in counts.values()), 1), "to",
      round(max(wf.scores(v)[0].max() for v in counts.values()), 1))
''')

def claim(cid,title,quote,src,*tags): md(f"## {title}\n\n`{cid}`\n\n> {quote}\n\n{src}")
claim("table1-cohort","The paper's 28 participants",'Ten of them were from AD patients, ten from FTD patients, and eight were from healthy age-matched adults that formed the "control" group (CN). The mean ages were 70.5, 67.5, and 68.5 for the AD, FTD, and CN groups, respectively',"The claim is judged only on participants shown to be those 28, so the question here is whether they can be told apart from the 88.")
code('''
for name, lengths in (("all participants", None), ("only recordings as long as the paper says", minutes)):
    print(name)
    print(pd.DataFrame([ahepa.subsets_matching_table1(people, g, lengths) for g in ("AD", "FTD", "CN")]).to_string(index=False))
print("rounding error allowed three times as large")
print(pd.DataFrame([ahepa.subsets_matching_table1(people, g, None, 3) for g in ("AD", "FTD", "CN")]).to_string(index=False))
print("\\nThe 88 participants (not the paper's sample):")
print(info.groupby("Group").agg(n=("Age", "size"), men=("Gender", lambda g: (g == "M").sum()), age=("Age", "mean"), mmse=("MMSE", "mean")).round(1).to_string())
''',"claim:table1-cohort")
md(txt("table1-cohort"))

claim("lopo-adcn-decision-trees","Decision trees, AD against controls","The best classification algorithm for AD/CN classification was decision trees with accuracy of 78.5% and standard deviation (SD) of 5.8","Section 4, paragraph 4; Table 3.")
code('''
def headline(p, c, value, tolerance):
    s = wf.summary(counts[p, c])
    acc = wf.scores(counts[p, c])[0]
    se = acc.std(ddof=1) / np.sqrt(len(acc))
    print(f"{wf.NAMES[c]}, {p}: mean accuracy {s['mean']:.1f}% (SD {s['sd']:.1f}, standard error {se:.1f}) over {s['n']} iterations; "
          f"range {s['min']:.1f} to {s['max']:.1f}")
    print(f"paper {value}% (tolerance {tolerance}): {value - tolerance:.1f} to {value + tolerance:.1f}; within: {abs(s['mean'] - value) <= tolerance}")
    print(f"always answering the larger class: {s['larger']:.1f}%")
    third = wf.summary(counts[p, c][:n3[p]])
    print(f"p3, first {n3[p]} pairs: {third['mean']:.1f}% (SD {third['sd']:.1f})")
    a, b = PROBLEMS[p]
    own = pd.DataFrame({"positive": 100 * counts[p, c][:, 0, 0] / counts[p, c][:, 0].sum(1),
                        "negative": 100 * counts[p, c][:, 1, 1] / counts[p, c][:, 1].sum(1)})
    subject = {}
    use = people[people.Group.isin(PROBLEMS[p])].participant_id.tolist()
    for (i, j), (x, z) in zip(pairs[p], own.to_numpy()):
        subject.setdefault(use[i], []).append(x)
        subject.setdefault(use[j], []).append(z)
    subject = pd.Series({k: np.mean(v) for k, v in subject.items()})
    group = subject.index.map(info.set_index("participant_id").Group)
    print("\\nEpochs of each held-out participant given the right class, %:")
    print(subject.groupby(group).describe().round(1).to_string())
    print("participants with most epochs right:", subject.groupby(group).agg(lambda v: f"{int((v > 50).sum())} of {len(v)}").to_dict())
    print(subject.round(0).astype(int).to_dict())


headline("AD/CN", "J48", 78.5, 5.8)
''',"claim:lopo-adcn-decision-trees")
md(txt("lopo-adcn-decision-trees"))
claim("lopo-ftdcn-random-forests","Random forests, FTD against controls","The best classification algorithm for FTD/CN classification was random forests with 86.3% accuracy and 7.1 SD","Section 4, paragraph 5; Table 3.")
code('headline("FTD/CN", "RF", 86.3, 7.1)',"claim:lopo-ftdcn-random-forests")
md(txt("lopo-ftdcn-random-forests"))
claim("lopo-adcn-ranking","Order of the classifiers, AD against controls","The best classification algorithm for AD/CN classification was decision trees ... The random forests was second-best with 77% accuracy and 7.1 SD. Naïve Bayes and kNN had the worst accuracy with 63% and 60%, respectively","Section 4, paragraph 4; Table 3. The ANN was run on every second pair, so all six are also compared on those pairs.")
code('''
def ranking(p):
    print("all pairs (ANN: every second pair)")
    print(lopo_table(p).sort_values("mean", ascending=False)[["n", "mean", "sd", "paper", "paper_sd", "larger"]].to_string())
    half = {c: wf.scores(counts[p, c] if c == "ANN" else counts[p, c][::2])[0] for c in CLASSIFIERS}
    print("\\nsame pairs as the ANN:", {c: round(v.mean(), 1) for c, v in sorted(half.items(), key=lambda kv: -kv[1].mean())})
    third = {c: wf.scores(counts[p, c][:n3[p]])[0].mean().round(1) for c in CLASSIFIERS if c != "ANN"}
    print("p3:", dict(sorted(third.items(), key=lambda kv: -kv[1])))
    print("kNN with k = 3 and 5:", [round(wf.summary(counts[p, c])["mean"], 1) for c in extra])
    best = wf.scores(counts[p, "J48"])[0]
    for c in ("RF", "SVM", "NB", "kNN"):
        d = wf.scores(counts[p, c])[0] - best
        print(f"{c} minus decision trees, same pairs: {d.mean():+.1f} points, standard error {d.std(ddof=1) / np.sqrt(len(d)):.1f}")


ranking("AD/CN")
''',"claim:lopo-adcn-ranking")
md(txt("lopo-adcn-ranking"))
claim("lopo-ftdcn-ranking","Order of the classifiers, FTD against controls","The best classification algorithm for FTD/CN classification was random forests ... Second-best was decision trees with 79.6% accuracy and 11.2 SD. Worst accuracy was again achieved by kNN algorithm at 69.7%","Section 4, paragraph 5; Table 3.")
code('ranking("FTD/CN")',"claim:lopo-ftdcn-ranking")
md(txt("lopo-ftdcn-ranking"))
claim("lopo-adftd-low-accuracy","AD against FTD","the best classification algorithm for AD/FTD classification was decision trees with 73% accuracy and 11 SD. However, all algorithms in this classification problem achieved low accuracies with high SDs","Section 4, paragraph 6; Table 3.")
code('''
ranking("AD/FTD")
means = pd.DataFrame({p: {c: wf.summary(counts[p, c])["mean"] for c in CLASSIFIERS} for p in PROBLEMS})
sds = pd.Series({c: wf.summary(counts["AD/FTD", c])["sd"] for c in CLASSIFIERS})
print("\\n(i) best classifier:", means["AD/FTD"].idxmax(), "; decision trees", round(means.loc["J48", "AD/FTD"], 1), "against 73 within 11:", abs(means.loc["J48", "AD/FTD"] - 73) <= 11)
print("(ii) mean accuracy over the six:", means.mean().round(1).to_dict(), "(paper 69.9, 75.2, 61.5)")
print("(iii) SDs:", sds.round(1).to_dict(), "; all at least 9.9:", bool((sds >= 9.9).all()))
''',"claim:lopo-adftd-low-accuracy")
md(txt("lopo-adftd-low-accuracy"))
claim("lopo-adftd-ftd-called-ad","Are most FTD cases called AD?","all algorithms had the tendency to classify most FTD cases as AD","Section 4, paragraph 6. Counts are summed over iterations. With p2 each FTD participant is held out once or twice; p3 holds each out once.")
code('''
def called(get, pairs_, blocks):
    rows = {}
    for c in CLASSIFIERS:
        m = get(c)
        ps = pairs_(c)
        by = {}
        for (i, j), k in zip(ps, m):
            by.setdefault(j, []).append(k[1])
        by = np.array([np.sum(v, axis=0) for v in by.values()])
        total = m.sum(0)
        rows[c] = {"FTD epochs called AD %": 100 * total[1, 0] / total[1].sum(), "FTD participants mostly called AD": int((by[:, 0] > by[:, 1]).sum()),
                   "of": len(by), "AD epochs called FTD %": 100 * total[0, 1] / total[0].sum()}
    return pd.DataFrame(rows).T.round(1)


p = "AD/FTD"
print("p2 (ANN: every second pair)")
print(called(lambda c: counts[p, c], lambda c: ann_pairs[p] if c == "ANN" else pairs[p], None).to_string())
print("\\np3")
print(called(lambda c: counts[p, c][:n3[p] if c != "ANN" else (n3[p] + 1) // 2],
             lambda c: ann_pairs[p][:(n3[p] + 1) // 2] if c == "ANN" else pairs[p][:n3[p]], None).to_string())
total = {g: int(sum(len(b) for b, y in zip(tables[p].blocks, tables[p].y) if y == k)) for k, g in enumerate(PROBLEMS[p])}
print("\\nEpochs in the training data:", total, "; share AD:", round(100 * total["AD"] / sum(total.values()), 1), "%")
''',"claim:lopo-adftd-ftd-called-ad")
md(txt("lopo-adftd-ftd-called-ad"))
md("## Sensitivity and specificity with one patient of each class left out\n\nTable 4 of the paper. The counts are those of the runs above. Readings, (a) averaged over iterations, (b) from the counts summed over iterations.")
code('''
def table4(p, c, sens, spec, share=0.1):
    s, third = wf.summary(counts[p, c]), wf.summary(counts[p, c][:n3[p]])
    rows = []
    for name, v in (("p2", s), ("p3", third)):
        for r in "ab":
            rows.append({"pairs": name, "reading": r, "sensitivity": v[f"sens_{r}"], "in": abs(v[f"sens_{r}"] - sens) <= share * sens,
                         "specificity": v[f"spec_{r}"], "in ": abs(v[f"spec_{r}"] - spec) <= share * spec})
    print(f"{p}, {wf.NAMES[c]}: paper sensitivity {sens} ({sens * (1 - share):.1f} to {sens * (1 + share):.1f}), "
          f"specificity {spec} ({spec * (1 - share):.1f} to {spec * (1 + share):.1f})")
    print(pd.DataFrame(rows).round(1).to_string(index=False))


print('> With the AD/CN problem, decision trees achieved a sensitivity of 82.4% and specificity of 74%')
table4("AD/CN", "J48", 82.4, 74)
''',"claim:table4-adcn-decision-trees")
md(txt("table4-adcn-decision-trees"))
code('''
print('> the sensitivity of the random forests algorithm for the FTD/CN problem was 87% and the specificity, 83%')
table4("FTD/CN", "RF", 87, 83)
''',"claim:table4-ftdcn-random-forests")
md(txt("table4-ftdcn-random-forests"))
code('''
print("Table 4: random forests 78.7 and 76 for AD/CN, decision trees 82.2 and 77.45 for FTD/CN")
table4("AD/CN", "RF", 78.7, 76)
table4("FTD/CN", "J48", 82.2, 77.45)
''',"claim:table4-other-pairs")
md(txt("table4-other-pairs"))
md("## Ten-fold cross-validation\n\nWeka's stratified folds over the epochs of all participants of two groups, with the counts pooled over folds. The ANN was run on the first three of the ten folds, for time.")
code('''
t0 = time.time()
KSEED = seed("table2-kfold-accuracies")
ten = {}
for p in PROBLEMS:
    names = CLASSIFIERS + extra
    got = wf.kfold(tables[p], names, {c: [KSEED] for c in names}, use={"ANN": range(3)})
    ten.update({(p, c): v for (c, _), v in got.items()})
print(f"{time.time() - t0:.0f} s")
kf = pd.DataFrame([{"problem": p, "classifier": c, **dict(zip(("accuracy", "sensitivity", "specificity"), map(float, wf.scores(ten[p, c])))),
                    "epochs tested": int(ten[p, c].sum())} for p in PROBLEMS for c in CLASSIFIERS])
T2 = {"accuracy": [96, 99.1, 95, 96.2, 80, 96, 94.2, 98, 98, 97, 77, 97, 93.8, 97.7, 90, 91, 69, 95],
      "sensitivity": [96.6, 98.6, 96, 98, 94, 96, 94.1, 98, 98.5, 97, 98, 98, 95.6, 97.8, 91, 96, 80, 96],
      "specificity": [95, 99, 94, 94.4, 58, 96, 94.4, 98, 95, 97, 62, 99, 91.3, 97.5, 89.1, 86, 54, 94]}
for k, v in T2.items():
    kf["paper " + k] = v
print(kf.round(1).to_string(index=False))
print("kNN with k = 3 and 5, accuracy:", {p: [round(float(wf.scores(ten[p, c])[0]), 1) for c in extra] for p in PROBLEMS})
''')
claim("kfold-mostly-above-90","Are almost all 10-fold results above 90%?","its accuracy, sensitivity and specificity results for almost all classification problems with almost all classification algorithms were above 90%","Section 4, paragraph 3; Table 2.")
code('''
above = {k: int((kf[k] > 90).sum()) for k in ("accuracy", "sensitivity", "specificity")}
print("above 90%:", above, "; in all", sum(above.values()), "of 54 (paper 44: 14, 17 and 13)")
print("by classifier, of 9:", {c: int((kf[kf.classifier == c][["accuracy", "sensitivity", "specificity"]] > 90).sum().sum()) for c in CLASSIFIERS})
print("above 85%:", int((kf[["accuracy", "sensitivity", "specificity"]] > 85).sum().sum()), "; above 80%:", int((kf[["accuracy", "sensitivity", "specificity"]] > 80).sum().sum()))
''',"claim:kfold-mostly-above-90")
md(txt("kfold-mostly-above-90"))
claim("table2-kfold-accuracies","Which classifiers do best and worst in 10-fold?","Table 2: random forests 99.1% (AD/CN), 98% (FTD/CN) and 97.7% (AD/FTD); Naive Bayes 80%, 77% and 69%","The paper states this in Table 2 only.")
code('''
k = kf.pivot(index="classifier", columns="problem", values="accuracy")[list(PROBLEMS)].loc[CLASSIFIERS]
print(k.round(1).to_string())
expected = {("RF", "AD/CN"): 99.1, ("RF", "FTD/CN"): 98, ("RF", "AD/FTD"): 97.7, ("NB", "AD/CN"): 80, ("NB", "FTD/CN"): 77, ("NB", "AD/FTD"): 69}
for (c, p), v in expected.items():
    print(f"{c} {p}: {k.loc[c, p]:.1f} against {v} (10%: {.9 * v:.1f} to {1.1 * v:.1f}); within: {abs(k.loc[c, p] - v) <= .1 * v}")
for p in PROBLEMS:
    print(p, "order:", " > ".join(k[p].sort_values(ascending=False).index), "; random forests", round(k.loc["RF", p] - k[p].max(), 1), "points from the first")
''',"claim:table2-kfold-accuracies")
md(txt("table2-kfold-accuracies"))
claim("kfold-exceeds-lopo","Is 10-fold accuracy far above leave-one-patient-out?","were above 90%, far above the accuracy achieved by leave-one-patient out cross validation. This can be explained by the fact that epochs of the same subject were both in the test set and the training set","Section 4, paragraph 3; Tables 2 and 3.")
code('''
gap = k - means.loc[CLASSIFIERS, list(PROBLEMS)]
print("10-fold minus leave-one-patient-out accuracy, points:")
print(gap.round(1).to_string())
print("positive:", int((gap > 0).sum().sum()), "of 18; mean", gap.to_numpy().mean().round(1), "(paper 23.3; the criterion asks for 11.7)")
''',"claim:kfold-exceeds-lopo")
md(txt("kfold-exceeds-lopo"))
claim("knn-adcn-kfold-inflation","kNN, AD against controls, both validations","Naïve Bayes and kNN had the worst accuracy with 63% and 60%, respectively. It is worth noticing that kNN accuracy with 10-fold was 96%, a fact that can showcase how unfit 10-fold cross validation is for this classification problem","Section 4, paragraph 4.")
code('''
for c in ["kNN"] + extra:
    a, s = float(wf.scores(ten["AD/CN", c])[0]), wf.summary(counts["AD/CN", c])
    print(f"{c}: 10-fold {a:.1f}% (96 within 9.6: {abs(a - 96) <= 9.6}); leave-one-patient-out {s['mean']:.1f}% SD {s['sd']:.1f} (60 within 11.3: {abs(s['mean'] - 60) <= 11.3}); difference {a - s['mean']:.1f}")
print("p3, leave-one-patient-out:", round(wf.summary(counts["AD/CN", "kNN"][:n3["AD/CN"]])["mean"], 1), "; larger class:", round(wf.summary(counts["AD/CN", "kNN"])["larger"], 1))
print(f"\\nnotebook time {(time.time() - started) / 60:.1f} min")
''',"claim:knn-adcn-kfold-inflation")
md(txt("knn-adcn-kfold-inflation"))
md(txt("summary1"))
nb=nbf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
nbf.write(nb,out)
E
cat > $TMPDIR/w/dev.py <<'E'
# run a notebook's code cells with cached features
import sys,pickle,nbformat,time,os
E_=sys.argv[1]; sys.path.insert(0,E_); os.environ["MPLBACKEND"]="Agg"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import ahepa
W=os.path.dirname(os.path.abspath(__file__))
def load_all(files,subjects,derivative=False,workers=4):
    _,i,f=pickle.load(open(W+("/der.pkl" if derivative else "/raw.pkl"),"rb"))
    return i.drop(columns=["Group"],errors="ignore"),f
ahepa.load_all=load_all
g={"__name__":"__main__"}
for c in nbformat.read(sys.argv[2],4).cells:
    if c.cell_type=="code":
        t=time.time(); print("#####",c.metadata.get("tags"),flush=True); exec(compile(c.source,"cell","exec"),g); print(f"[{time.time()-t:.0f} s]",flush=True)
E
D=$PWD/entries/miltiadous-2021; cd $TMPDIR/w && . v/bin/activate && uv pip install -q nbformat && python nb1.py $D/reproduce_miltiadous_2021.ipynb text.json && date -u && python -c "
import nbformat;n=nbformat.read('$D/reproduce_miltiadous_2021.ipynb',4)
k=[i for i,c in enumerate(n.cells) if 'OWNER' in c.source][0]; n.cells=n.cells[:k]; nbformat.write(n,'head.ipynb')" && python dev.py $D head.ipynb 2>&1 | grep -v WARN
```

```
Sat Dec 26 10:50:17 UTC 2026
##### None
88 recordings of ds004504 version 1.0.9 read in 1 s; Weka 3.8.5
[4 s]
##### ['sanity']
Participants by group and sex:
Gender   F   M
Group         
AD      24  12
CN      11  18
FTD      9  14

Age, MMSE and recording length (min) by group, mean and SD (N - 1):
         Age                 MMSE               minutes                    
        mean   std min max   mean   std min max    mean   std    min    max
Group                                                                      
AD     66.39  7.89  49  79  17.75  4.50   4  23   13.61  2.77   5.12  21.52
CN     67.90  5.40  57  78  30.00  0.00  30  30   14.04  1.19  12.52  16.95
FTD    63.65  8.22  44  78  22.17  2.64  18  27   12.14  2.35   7.98  17.12

[... 73 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/nb2.py <<'E'
import nbformat as nbf, sys, json, os
from nbformat.v4 import new_markdown_cell as M, new_code_cell as C
D=sys.argv[1]; T=json.load(open(sys.argv[2])) if os.path.exists(sys.argv[2]) else {}
txt=lambda k: T.get(k,f"TODO {k}")
def save(cells,name):
    nb=nbf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
    for i,c in enumerate(nb.cells): c["id"]=f"c{i:03d}"
    nbf.write(nb,D+"/"+name)
def new():
    cells=[]
    md=lambda s: cells.append(M(s.strip("\n")))
    code=lambda s,*tags: cells.append(C(s.strip("\n"),metadata={"tags":list(tags)} if tags else {}))
    return cells,md,code
SETUP='''
import os
os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"
import time
import warnings
import zlib

import numpy as np
import pandas as pd

import ahepa
import wekafit as wf

pd.set_option("display.width", 220, "display.max_columns", 40, "display.max_rows", 200)
started = time.time()
files = ahepa.snapshot()
people = ahepa.participants(files)
subjects = list(people.participant_id)
info, feats = ahepa.load_all(files, subjects)
wf.start()
PROBLEMS = {"AD/CN": ["AD", "CN"], "FTD/CN": ["FTD", "CN"], "AD/FTD": ["AD", "FTD"]}
FIVE = ["J48", "RF", "SVM", "NB", "kNN"]
OWNER = {("J48", "AD/CN"): "lopo-adcn-decision-trees", ("RF", "FTD/CN"): "lopo-ftdcn-random-forests"}
RANK = {"AD/CN": "lopo-adcn-ranking", "FTD/CN": "lopo-ftdcn-ranking", "AD/FTD": "lopo-adftd-low-accuracy"}


def seed(claim, k=0):
    return zlib.crc32(f"miltiadous-2021/{claim}".encode()) + 1000 * k


def table(problem, source, setting="5s", montage="m1", energy="e1", members=None):
    use = people[people.Group.isin(PROBLEMS[problem])]
    if members is not None:
        use = use[use.participant_id.isin(members)]
    return wf.Table([ahepa.matrix(source[s][setting], montage, energy) for s in use.participant_id],
                    list(use.Group), PROBLEMS[problem])


print(f"{len(info)} recordings of {ahepa.DATASET} version {ahepa.VERSION} read in {time.time() - started:.0f} s")
'''
SANITY='''
print("Participants:", people.Group.value_counts().to_dict(), "; epochs per setting:",
      {k: int(sum(len(feats[s][k]) for s in subjects)) for k in ahepa.EPOCHS})
print("checksums equal to the snapshot's:", int(info.checksum_ok.sum()), "; sampling rates:", info.srate.unique().tolist(),
      "; median derivation SD (uV):", round(float(info.bipolar_sd_uv.median()), 1))
'''
# ---------------- notebook 2: readings and seeds
cells,md,code=new()
md(txt("header2")); code(SETUP); code(SANITY,"sanity")
md(txt("pairs2"))
code('''
def run(source, names=FIVE, k=0, **how):
    """Leave-one-patient-out counts on six pairs per problem; with **how, one detail changed from the main reading."""
    out = {}
    for p in PROBLEMS:
        t = table(p, source, **how)
        got = wf.lopo(t, names, wf.spread(wf.pairs_p2(t), 6), {n: [seed(OWNER.get((n.split(" ")[0], p), RANK[p]), k)] for n in names})
        out.update({(p, n): v for (n, _), v in got.items()})
    return out


def show(results, names, title):
    print(title)
    rows = []
    for label, r in results.items():
        for p in PROBLEMS:
            row = {"problem": p, "reading": label}
            for n in names:
                hit = [v for (q, m), v in r.items() if q == p and m.split(" ")[0] == n]
                row[n] = wf.summary(hit[0])["mean"] if hit else np.nan
            rows.append(row)
    print(pd.DataFrame(rows).sort_values(["problem", "reading"], kind="stable").round(1).to_string(index=False))


t0 = time.time()
main = run(feats)
print(f"{time.time() - t0:.0f} s")
readings = {"main (m1, e1)": main}
for label, how in {"m2 Cz-Pz": {"montage": "m2"}, "e2 FFT power": {"energy": "e2"}, "e3 band-pass energy": {"energy": "e3"}}.items():
    readings[label] = run(feats, **how)
print(f"{time.time() - t0:.0f} s")
show(readings, FIVE, "Mean accuracy (%), six pairs per problem, one detail changed at a time")
''', "readings-features")
code('''
def sens_spec(r, p, n):
    s = wf.summary(next(v for (q, m), v in r.items() if q == p and m.split(" ")[0] == n))
    return [round(s[k], 1) for k in ("sens_a", "spec_a", "sens_b", "spec_b")]


for p in ("AD/CN", "FTD/CN"):
    for n in ("J48", "RF"):
        print(p, wf.NAMES[n], "sensitivity and specificity, (a) then (b):", {k: sens_spec(r, p, n) for k, r in readings.items()})
print("\\nAD/FTD, FTD epochs called AD (%), counts summed over the six pairs:")
print(pd.DataFrame({k: {n: 100 - wf.summary(r["AD/FTD", n])["spec_b"] for n in FIVE} for k, r in readings.items()}).round(1).to_string())
''', "readings-table4")
md(txt("r-features"))
code('''
t0 = time.time()
forest = {"w1 (main) depth 8; J48 3 folds": {k: v for k, v in main.items() if k[1] in ("J48", "RF")},
          "w2 forest 8 backfitting folds": run(feats, ["RF w2"]), "w3 forest defaults; J48 8 folds": run(feats, ["RF w3", "J48 w3"])}
show(forest, ["J48", "RF"], "Mean accuracy (%), the setting called maxFolds")
print(f"{time.time() - t0:.0f} s")
''', "readings-maxfolds")
md(txt("r-maxfolds"))
code('''
t0 = time.time()
clean_info, clean = ahepa.load_all(files, subjects, derivative=True)
print("cleaned recordings (derivatives/), length by group (min):")
print(clean_info.groupby(people.Group).minutes.agg(["min", "max", "sum"]).round(1).to_string())
print("median derivation SD (uV): raw", round(float(info.bipolar_sd_uv.median()), 1), "; cleaned", round(float(clean_info.bipolar_sd_uv.median()), 1))
variants = {"main": {k: v for k, v in main.items() if k[1] in ("J48", "RF")}, "cleaned recordings": run(clean, ["J48", "RF"]),
            "all 18 derivations": run(feats, ["J48"], montage="all18"), "filter before resampling": run(feats, ["J48"], setting="figure1_order")}
show(variants, ["J48", "RF"], "\\nVariants that do not decide an outcome, mean accuracy (%)")
print(f"{time.time() - t0:.0f} s")
''', "variants")
md(txt("r-variants"))
code('''
t0 = time.time()
rows = []
t = table("AD/CN", feats)
got = wf.lopo(t, ["J48"], wf.pairs_p2(t), {"J48": [seed(OWNER["J48", "AD/CN"], k) for k in range(5)]})
values = [wf.summary(v) for v in got.values()]
print("AD/CN decision trees, all 36 pairs, five seeds:")
print(pd.DataFrame(values)[["mean", "sd", "sens_a", "spec_a", "sens_b", "spec_b"]].round(1).to_string(index=False))
seeds = {"seed": {k: v for k, v in main.items() if k[1] in ("J48", "RF")}}
for k in range(1, 5):
    seeds[f"seed + {k}000"] = run(feats, ["J48", "RF"], k)
show(seeds, ["J48", "RF"], "\\nSix pairs per problem, five seeds")
print("\\nsix pairs, sensitivity and specificity (a) then (b), five seeds:")
for p in ("AD/CN", "FTD/CN"):
    for n in ("J48", "RF"):
        print(p, wf.NAMES[n], [sens_spec(r, p, n) for r in seeds.values()])
print(f"{time.time() - t0:.0f} s")
''', "seeds-lopo")
md(txt("r-seeds"))
code('''
t0 = time.time()
KSEED = "table2-kfold-accuracies"
two = {n: range(2) for n in FIVE}


def ten(source, k=0, **how):
    out = {}
    for p in PROBLEMS:
        got = wf.kfold(table(p, source, **how), FIVE, {n: [seed(KSEED, k)] for n in FIVE}, use=two)
        out.update({(p, n): v for (n, _), v in got.items()})
    return out


folds = {"main": ten(feats)}
for k in range(1, 5):
    folds[f"seed + {k}000"] = ten(feats, k)
for label, how in {"m2": {"montage": "m2"}, "e2": {"energy": "e2"}, "e3": {"energy": "e3"}}.items():
    folds[label] = ten(feats, **how)
print("10-fold accuracy (%), first two folds")
print(pd.DataFrame([{"run": k, "problem": p, **{n: float(wf.scores(r[p, n])[0]) for n in FIVE}} for k, r in folds.items() for p in PROBLEMS])
      .sort_values("problem", kind="stable").round(1).to_string(index=False))
print("\\nof the 45 scores of these five classifiers, above 90%:",
      {k: int(sum((np.array(wf.scores(v), float) > 90).sum() for v in r.values())) for k, r in folds.items()})
print(f"{time.time() - t0:.0f} s")
''', "seeds-kfold")
md(txt("r-kfold"))
code('''
t0 = time.time()
LIMITS = {"AD": (6, 4, 70.5, 7.1, 19.7, 2.76), "FTD": (6, 4, 67.5, 4.5, 21.5, 1.83), "CN": (4, 4, 68.5, 7.2, 30, 0)}


def cohort(rng):
    """28 participants with the group sizes and sexes of Table 1 and its mean age and MMSE within one SD."""
    members = []
    for g, (men, women, age, age_sd, mmse, mmse_sd) in LIMITS.items():
        q = people[people.Group == g]
        while True:
            pick = np.r_[rng.choice(q.index[q.Gender == "M"], men, False), rng.choice(q.index[q.Gender == "F"], women, False)]
            if abs(q.Age[pick].mean() - age) <= age_sd and abs(q.MMSE[pick].mean() - mmse) <= mmse_sd:
                break
        members += list(q.participant_id[pick])
    return members


rows = []
for k in range(5):
    members = cohort(np.random.default_rng(seed("table1-cohort", k)))
    row = {"cohort": k}
    for p in PROBLEMS:
        t = table(p, feats, members=members)
        got = wf.lopo(t, FIVE, wf.pairs_p2(t), {n: [seed(OWNER.get((n, p), RANK[p]))] for n in FIVE})
        row.update({f"{p} {n}": wf.summary(v)["mean"] for (n, _), v in got.items()})
        if k == 0 and p != "AD/FTD":
            n = {"AD/CN": "J48", "FTD/CN": "RF"}[p]
            a, b = np.flatnonzero(t.y == 0), np.flatnonzero(t.y == 1)
            every = next(iter(wf.lopo(t, [n], [(i, j) for i in a for j in b], {n: [seed(OWNER[n, p])]}).values()))
            print(f"cohort 0, {p}, {wf.NAMES[n]}: every pair (p1) {len(every)} iterations, mean {wf.summary(every)['mean']:.1f} SD {wf.summary(every)['sd']:.1f}; "
                  f"p2 {wf.summary(got[n, seed(OWNER[n, p])])['mean']:.1f}; p3 {wf.summary(got[n, seed(OWNER[n, p])][:8])['mean']:.1f}")
    rows.append(row)
cohorts = pd.DataFrame(rows).set_index("cohort")
cohorts.columns = pd.MultiIndex.from_tuples([c.split(" ") for c in cohorts.columns])
print("\\nCohorts of the paper's size (10 AD, 10 FTD, 8 CN), mean accuracy (%), p2:")
print(cohorts.round(1).to_string())
print("mean:", cohorts.mean().round(1).to_dict())
print(f"{time.time() - t0:.0f} s; notebook {(time.time() - started) / 60:.1f} min")
''', "cohorts")
md(txt("r-cohorts")); md(txt("summary2"))
save(cells,"readings_miltiadous_2021.ipynb")
# ---------------- notebook 3: epoch length
cells,md,code=new()
md(txt("header3")); code(SETUP); code(SANITY,"sanity")
md("## Epoch length\n\n`epoch-length-5s`\n\n> epochs of 2, 5, and 10 s with 1, 2.5 and 5 s overlap were tested, and the duration of 5 s with 2.5 s overlap was chosen based on accuracy results\n\n"+txt("epoch-plan"))
code('''
CLAIM, SETTINGS = "epoch-length-5s", ["2s", "5s", "10s"]
t0 = time.time()
first, single = {}, {}
for s in SETTINGS:
    for p, n in (("AD/CN", "J48"), ("FTD/CN", "RF")):
        t = table(p, feats, s)
        single[s, p] = next(iter(wf.lopo(t, [n], wf.pairs_p2(t)[::2], {n: [seed(CLAIM)]}).values()))
    print(s, f"{time.time() - t0:.0f} s")
print("(a) leave-one-patient-out accuracy (%), every second pair:")
print(pd.DataFrame({p: {s: wf.summary(single[s, p])["mean"] for s in SETTINGS} for p in ("AD/CN", "FTD/CN")})
      .rename(columns={"AD/CN": "decision trees AD/CN", "FTD/CN": "random forests FTD/CN"}).round(2).to_string())
for p in ("AD/CN", "FTD/CN"):
    for s in ("2s", "10s"):
        d = wf.scores(single["5s", p])[0] - wf.scores(single[s, p])[0]
        print(f"{p}: 5 s minus {s}: {d.mean():+.2f} points, standard error {d.std(ddof=1) / np.sqrt(len(d)):.2f} over {len(d)} pairs")
''', "claim:epoch-length-5s")
code('''
t0 = time.time()
b, c = {}, {}
for s in SETTINGS:
    for p in PROBLEMS:
        t = table(p, feats, s)
        got = wf.lopo(t, FIVE, wf.spread(wf.pairs_p2(t), 6), {n: [seed(CLAIM)] for n in FIVE})
        b.update({(s, p, n): wf.summary(v)["mean"] for (n, _), v in got.items()})
        got = wf.kfold(t, FIVE, {n: [seed(CLAIM)] for n in FIVE}, use={n: range(2) for n in FIVE})
        c.update({(s, p, n): float(wf.scores(v)[0]) for (n, _), v in got.items()})
    print(s, f"{time.time() - t0:.0f} s")
for title, r in (("(b) leave-one-patient-out, six pairs per problem", b), ("(c) 10-fold, first two folds", c)):
    frame = pd.Series(r).unstack(0)[SETTINGS]
    print("\\n" + title + ", accuracy (%):")
    print(frame.round(1).to_string())
    print("mean over the 15 pairs of classifier and problem:", frame.mean().round(2).to_dict(), "; highest:", frame.mean().idxmax())
    print("setting with the highest accuracy, count over the 15:", frame.idxmax(axis=1).value_counts().to_dict())
''', "epoch-length-b-c")
code('''
t0 = time.time()
rows = []
for k in range(5):
    row = {"seed": f"+{k}000"}
    for p, n, m in (("AD/CN", "J48", 6), ("FTD/CN", "RF", 4)):
        for s in SETTINGS:
            t = table(p, feats, s)
            row[f"{n} {p} {s}"] = wf.summary(next(iter(wf.lopo(t, [n], wf.spread(wf.pairs_p2(t), m), {n: [seed(CLAIM, k)]}).values())))["mean"]
    rows.append(row)
print("(a) under five seeds, decision trees on six pairs and random forests on four:")
print(pd.DataFrame(rows).round(2).to_string(index=False))
print(f"{time.time() - t0:.0f} s; notebook {(time.time() - started) / 60:.1f} min")
''', "epoch-length-seeds")
md(txt("epoch-length-5s"))
save(cells,"epoch_length_miltiadous_2021.ipynb")
E
D=$PWD/entries/miltiadous-2021; cd $TMPDIR/w && . v/bin/activate && python nb2.py $D text.json
python dev.py $D $D/reproduce_miltiadous_2021.ipynb > nb1.log 2>&1; date -u; sed -n '/OWNER\|AD\/CN: 65/,$p' nb1.log | tail -330
```

```
Sat Dec 26 11:18:19 UTC 2026
AD/CN: 65 participants, 21434 epochs, 36 iterations in 280 s; ANN 18 iterations in 229 s
FTD/CN: 52 participants, 16394 epochs, 23 iterations in 126 s; ANN 12 iterations in 122 s
AD/FTD: 59 participants, 18374 epochs, 36 iterations in 303 s; ANN 18 iterations in 200 s

AD/CN, leave one patient out (p2), % of epochs; AD positive
        n  mean    sd  paper  paper_sd   min   max  sens_a  spec_a  sens_b  spec_b  larger
J48  36.0  76.0  16.4   78.5       5.8  34.1  97.0    77.7    74.2    76.7    74.3    54.4
RF   36.0  79.9  19.6   77.1       7.1  12.0  99.6    78.2    81.5    77.3    81.7    54.4
ANN  18.0  69.7  21.7   73.0       9.4  26.4  98.0    73.4    66.9    72.0    67.2    55.0
SVM  36.0  71.1  23.6   68.0      11.1   9.6  98.7    81.4    60.0    82.5    60.4    54.4
NB   36.0  52.2   6.7   63.0      14.0  34.9  72.9     5.2    96.6     5.2    96.5    54.4
kNN  36.0  67.8  14.2   60.0      11.3  34.6  94.2    65.6    70.2    64.0    70.6    54.4

FTD/CN, leave one patient out (p2), % of epochs; FTD positive
        n  mean    sd  paper  paper_sd   min   max  sens_a  spec_a  sens_b  spec_b  larger
J48  23.0  69.9  16.6   79.6      11.2  29.7  96.4    57.6    81.4    56.7    81.7    55.4
RF   23.0  77.7  21.6   86.3       7.1   8.7  99.7    61.6    92.0    60.2    92.3    55.4
ANN  12.0  65.5  24.9   69.2      14.1   8.6  99.4    61.6    67.8    61.1    68.0    55.2
SVM  23.0  75.7  19.6   75.0      12.6  31.9  98.7    64.8    85.8    62.9    85.9    55.4
[... 245 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && python - <<'E'
s=open("nb2.py").read()
a=s.index("def run(source, names=FIVE"); b=s.index('t0 = time.time()\nmain = run(feats)')
s=s[:a]+'''SIX = {}


def run(source, names=FIVE, k=0, pairs=6, **how):
    """Leave-one-patient-out counts; with **how, one detail changed from the main reading. The two results the paper
    proposes (OWNER) are run on every pair, the others on `pairs` pairs per problem."""
    out = {}
    for p in PROBLEMS:
        t = table(p, source, **how)
        every = wf.pairs_p2(t)
        SIX[p] = [every.index(q) for q in wf.spread(every, 6)]
        for whole in (True, False):
            group = [n for n in names if ((n.split(" ")[0], p) in OWNER) == whole]
            if group:
                got = wf.lopo(t, group, every if whole else wf.spread(every, pairs),
                              {n: [seed(OWNER.get((n.split(" ")[0], p), RANK[p]), k)] for n in group})
                out.update({(p, n.split(" ")[0]): v for (n, _), v in got.items()})
    return out


def on_six(p, v):
    return v[SIX[p]] if len(v) > 6 else v


def show(results, names, title):
    print(title)
    rows = [{"problem": p, "reading": label, **{n: wf.summary(on_six(p, r[p, n]))["mean"] if (p, n) in r else np.nan for n in names}}
            for label, r in results.items() for p in PROBLEMS]
    print(pd.DataFrame(rows).sort_values("problem", kind="stable").round(1).to_string(index=False))


def proposed(results):
    print("\\\\nThe paper's two proposed results on every pair: mean accuracy, SD, sensitivity and specificity (%)")
    for (n, p), low, high in ((("J48", "AD/CN"), 72.7, 84.3), (("RF", "FTD/CN"), 79.2, 93.4)):
        rows = {label: wf.summary(r[p, n]) for label, r in results.items() if (p, n) in r}
        frame = pd.DataFrame(rows).T[["n", "mean", "sd", "sens_a", "spec_a", "sens_b", "spec_b"]].astype(float)
        frame["in tolerance"] = frame["mean"].between(low, high)
        print(f"{wf.NAMES[n]}, {p} (tolerance {low} to {high})")
        print(frame.round(1).to_string())


'''.replace("\\\\n","\\n")+s[b:]
s=s.replace('''show(readings, FIVE, "Mean accuracy (%), six pairs per problem, one detail changed at a time")
''','''show(readings, FIVE, "Mean accuracy (%), the same six pairs per problem, one detail changed at a time")
proposed(readings)
''')
a=s.index("def sens_spec(r, p, n):"); b=s.index('print("\\nAD/FTD, FTD epochs called AD')
s=s[:a]+'''print("Sensitivity and specificity (%), counts averaged over the same six pairs, (a):")
for p, n in (("AD/CN", "RF"), ("FTD/CN", "J48")):
    print(p, wf.NAMES[n], {k: [round(float(wf.summary(on_six(p, r[p, n]))[c]), 1) for c in ("sens_a", "spec_a")] for k, r in readings.items()})
'''+s[b:]
s=s.replace('100 - wf.summary(r["AD/FTD", n])["spec_b"]','100 - wf.summary(on_six("AD/FTD", r["AD/FTD", n]))["spec_b"]')
s=s.replace('show(forest, ["J48", "RF"], "Mean accuracy (%), the setting called maxFolds")','show(forest, ["J48", "RF"], "Mean accuracy (%), six pairs per problem, the setting called maxFolds")\nproposed(forest)')
s=s.replace('''"cleaned recordings": run(clean, ["J48", "RF"]),
            "all 18''','''"cleaned recordings": run(clean, FIVE + ["ANN"]),
            "all 18''').replace('variants = {"main": {k: v for k, v in main.items() if k[1] in ("J48", "RF")},','variants = {"main": main,')
s=s.replace('show(variants, ["J48", "RF"], "\\nVariants that do not decide an outcome, mean accuracy (%)")','''show(variants, FIVE + ["ANN"], "\\nVariants that do not decide an outcome, mean accuracy (%), six pairs per problem")
proposed(variants)
CLEAN = ["J48", "RF", "ANN", "SVM", "NB", "kNN"]
print("\\n10-fold on the cleaned recordings, first fold: accuracy, sensitivity, specificity (%)")
above = 0
for p in PROBLEMS:
    got = wf.kfold(table(p, clean), CLEAN, {n: [seed("table2-kfold-accuracies")] for n in CLEAN}, use={n: range(1) for n in CLEAN})
    r = {n: [round(float(x), 1) for x in wf.scores(v)] for (n, _), v in got.items()}
    above += sum(x > 90 for v in r.values() for x in v)
    print(p, r)
print("above 90%:", above, "of 54")''')
a=s.index('t0 = time.time()\nrows = []\nt = table("AD/CN", feats)'); b=s.index("''', \"seeds-lopo\")")
s=s[:a]+'''t0 = time.time()
seeds = {"seed": {k: v for k, v in main.items() if k[1] in ("J48", "RF")}}
for k in range(1, 5):
    seeds[f"seed + {k}000"] = run(feats, ["J48", "RF"], k, pairs=4)
seeds["seed"] = {(p, n): v if (n, p) in OWNER else None for (p, n), v in seeds["seed"].items()}
for p in PROBLEMS:   # the main seed on the same four pairs
    t = table(p, feats)
    for n in ("J48", "RF"):
        if seeds["seed"][p, n] is None:
            seeds["seed"][p, n] = next(iter(wf.lopo(t, [n], wf.spread(wf.pairs_p2(t), 4), {n: [seed(RANK[p])]}).values()))
proposed(seeds)
print("\\nThe other results on four pairs per problem, mean accuracy (%):")
print(pd.DataFrame({k: {f"{p} {n}": wf.summary(v)["mean"] for (p, n), v in r.items() if (n, p) not in OWNER} for k, r in seeds.items()}).round(1).to_string())
print("\\nsensitivity and specificity (a) on four pairs, five seeds:")
for p, n in (("AD/CN", "RF"), ("FTD/CN", "J48")):
    print(p, wf.NAMES[n], [[round(float(wf.summary(r[p, n])[c]), 1) for c in ("sens_a", "spec_a")] for r in seeds.values()])
print(f"{time.time() - t0:.0f} s")
'''+s[b:]
s=s.replace("two = {n: range(2) for n in FIVE}","one = {n: range(1) for n in FIVE}").replace("use=two","use=one").replace("first two folds\")\nprint(pd.DataFrame([{\"run\"","first fold\")\nprint(pd.DataFrame([{\"run\"")
s=s.replace('''for k, r in folds.items()})
print(f"{time''','''for k, r in folds.items()})
print("\\nAll ten folds, AD/CN, accuracy (%) under five seeds (random forests are to be within 1 point of the first):")
t = table("AD/CN", feats)
got = wf.kfold(t, ["RF", "kNN"], {n: [seed(KSEED, k) for k in range(5)] for n in ("RF", "kNN")})
for k in range(5):
    x, y = (float(wf.scores(got[n, seed(KSEED, k)])[0]) for n in ("RF", "kNN"))
    print(f"seed + {k}000: random forests {x:.2f}, kNN {y:.2f}, difference {x - y:+.2f}")
print(f"{time''')
s=s.replace("for k in range(5):\n    members = cohort","for k in range(3):\n    members = cohort")
# nb3 trims
s=s.replace("wf.pairs_p2(t)[::2], {n: [seed(CLAIM)]}","wf.pairs_p2(t)[::3], {n: [seed(CLAIM)]}").replace("every second pair:","every third pair:")
s=s.replace("wf.spread(wf.pairs_p2(t), 6), {n: [seed(CLAIM)]","wf.spread(wf.pairs_p2(t), 4), {n: [seed(CLAIM)]").replace("six pairs per problem\", b)","four pairs per problem\", b)").replace("(c) 10-fold, first two folds","(c) 10-fold, first fold").replace("use={n: range(2) for n in FIVE})\n        c.","use={n: range(1) for n in FIVE})\n        c.")
s=s.replace('("AD/CN", "J48", 6), ("FTD/CN", "RF", 4)','("AD/CN", "J48", 4), ("FTD/CN", "RF", 3)').replace("decision trees on six pairs and random forests on four","decision trees on four pairs and random forests on three")
open("nb2.py","w").write(s)
n=open("nb1.py").read()
n=n.replace("{c: round(v.mean(), 1) for c, v in sorted(half","{c: round(float(v.mean()), 1) for c, v in sorted(half").replace("{c: wf.scores(counts[p, c][:n3[p]])[0].mean().round(1) for","{c: round(float(wf.scores(counts[p, c][:n3[p]])[0].mean()), 1) for").replace('[round(wf.summary(counts[p, c])["mean"], 1) for c in extra]','[round(float(wf.summary(counts[p, c])["mean"]), 1) for c in extra]')
n=n.replace('round(k.loc["RF", p] - k[p].max(), 1)','round(float(k.loc["RF", p] - k[p].max()), 2)')
open("nb1.py","w").write(n)
E
D=entries/miltiadous-2021; python nb2.py $D text.json; python nb1.py $D/reproduce_miltiadous_2021.ipynb text.json
python dev.py $D $D/readings_miltiadous_2021.ipynb > nb2.log 2>&1; date -u; cat nb2.log
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate; D=entries/miltiadous-2021; python dev.py $D $D/epoch_length_miltiadous_2021.ipynb > nb3.log 2>&1; date -u; cat nb3.log
```

```
Traceback (most recent call last):
  File "<stdin>", line 49, in <module>
ValueError: substring not found
Sat Dec 26 11:58:31 UTC 2026
##### None
88 recordings of ds004504 version 1.0.9 read in 1 s
[1 s]
##### ['sanity']
Participants: {'AD': 36, 'CN': 29, 'FTD': 23} ; epochs per setting: {'5s': 28101, '2s': 70473, '10s': 13986}
checksums equal to the snapshot's: 88 ; sampling rates: [500.0] ; median derivation SD (uV): 8.3
[0 s]
##### ['readings-features']
WARNING: core mtj jar files are not available as resources to this classloader (jdk.internal.loader.ClassLoaders$AppClassLoader@6659c656)
148 s
598 s
Mean accuracy (%), six pairs per problem, one detail changed at a time
problem             reading  J48   RF  SVM   NB  kNN
  AD/CN        e2 FFT power 81.0 82.7 48.6 51.7 61.0
  AD/CN e3 band-pass energy 86.5 80.5 48.6 51.7 60.9
  AD/CN            m2 Cz-Pz 73.2 79.3 63.3 51.9 66.1
[... 145 more lines not kept]
```

```
Sat Dec 26 12:28:26 UTC 2026
##### None
88 recordings of ds004504 version 1.0.9 read in 1 s
[1 s]
##### ['sanity']
Participants: {'AD': 36, 'CN': 29, 'FTD': 23} ; epochs per setting: {'5s': 28101, '2s': 70473, '10s': 13986}
checksums equal to the snapshot's: 88 ; sampling rates: [500.0] ; median derivation SD (uV): 8.3
[0 s]
##### ['claim:epoch-length-5s']
WARNING: core mtj jar files are not available as resources to this classloader (jdk.internal.loader.ClassLoaders$AppClassLoader@6659c656)
2s 232 s
5s 298 s
10s 324 s
(a) leave-one-patient-out accuracy (%), every second pair:
     decision trees AD/CN  random forests FTD/CN
2s                  70.42                  68.42
5s                  72.96                  69.75
10s                 71.86                  70.33
AD/CN: 5 s minus 2s: +2.54 points, standard error 2.01 over 18 pairs
AD/CN: 5 s minus 10s: +1.10 points, standard error 2.51 over 18 pairs
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && python - <<'E'
s=open("nb2.py").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)>=1,(a[:60],s.count(a)); s=s.replace(a,b)
a=s.index("def run(source, names=FIVE"); b=s.index('t0 = time.time()\nmain = run(feats)')
s=s[:a]+'''SIX = {}


def run(source, names=FIVE, k=0, whole=True, **how):
    """Leave-one-patient-out counts; with **how, one detail changed from the main reading. The two results the paper
    proposes (OWNER) are run on every pair when `whole`, the others on six pairs per problem."""
    out = {}
    for p in PROBLEMS:
        t = table(p, source, **how)
        every = wf.pairs_p2(t)
        SIX[p] = [every.index(q) for q in wf.spread(every, 6)]
        for full in (True, False):
            group = [n for n in names if (whole and (n.split(" ")[0], p) in OWNER) == full]
            if group:
                got = wf.lopo(t, group, every if full else wf.spread(every, 6),
                              {n: [seed(OWNER.get((n.split(" ")[0], p), RANK[p]), k)] for n in group})
                out.update({(p, n.split(" ")[0]): v for (n, _), v in got.items()})
    return out


def headline(name, p, k=0, **how):
    t = table(p, feats, **how)
    return next(iter(wf.lopo(t, [name], wf.pairs_p2(t), {name: [seed(OWNER[name.split(" ")[0], p], k)]}).values()))


def on_six(p, v):
    return v[SIX[p]] if len(v) > 6 else v


def show(results, names, title):
    print(title)
    rows = [{"problem": p, "run": label, **{n: wf.summary(on_six(p, r[p, n]))["mean"] if (p, n) in r else np.nan for n in names}}
            for label, r in results.items() for p in PROBLEMS]
    print(pd.DataFrame(rows).sort_values("problem", kind="stable").round(1).to_string(index=False))


def proposed(name, p, low, high, results):
    frame = pd.DataFrame({k: wf.summary(v) for k, v in results.items()}).T[["n", "mean", "sd", "sens_a", "spec_a", "sens_b", "spec_b"]].astype(float)
    frame["in tolerance"] = frame["mean"].between(low, high)
    print(f"\\n{wf.NAMES[name]}, {p}, every pair (mean accuracy to be {low} to {high})")
    print(frame.round(1).to_string())


'''+s[b:]
rep('show(readings, FIVE, "Mean accuracy (%), six pairs per problem, one detail changed at a time")','show(readings, FIVE, "Mean accuracy (%), the same six pairs per problem, one detail changed at a time")')
a=s.index("def sens_spec(r, p, n):"); b=s.index('print("\\nAD/FTD, FTD epochs called AD')
s=s[:a]+'''print("Sensitivity and specificity (%), averaged over six pairs, (a):")
for p, n in (("AD/CN", "RF"), ("FTD/CN", "J48")):
    print(p, wf.NAMES[n], {k: [round(float(wf.summary(r[p, n])[c]), 1) for c in ("sens_a", "spec_a")] for k, r in readings.items()})
'''+s[b:]
# headline cell replaces maxfolds cell
a=s.index('t0 = time.time()\nforest = {'); b=s.index("''', \"readings-maxfolds\")")
s=s[:a]+'''t0 = time.time()
trees = {k: r["AD/CN", "J48"] for k, r in readings.items()}
trees["w3 pruning with 8 folds"] = headline("J48 w3", "AD/CN")
trees["main, seed + 1000"] = headline("J48", "AD/CN", 1)
proposed("J48", "AD/CN", 72.7, 84.3, trees)
forest = {k: r["FTD/CN", "RF"] for k, r in readings.items()}
forest["w2 8 backfitting folds"] = headline("RF w2", "FTD/CN")
forest["w3 forest defaults"] = headline("RF w3", "FTD/CN")
for k in range(1, 5):
    forest[f"main, seed + {k}000"] = headline("RF", "FTD/CN", k)
proposed("RF", "FTD/CN", 79.2, 93.4, forest)
print(f"{time.time() - t0:.0f} s")
'''+s[b:]
rep('"readings-maxfolds"','"proposed-results"')
a=s.index('variants = {"main"'); b=s.index("''', \"variants\")")
s=s[:a]+'''variants = {"main": main, "cleaned recordings": run(clean, whole=False), "all 18 derivations": run(feats, ["J48"], whole=False, montage="all18"),
            "filter before resampling": run(feats, ["J48"], whole=False, setting="figure1_order")}
show(variants, FIVE, "\\nVariants that do not decide an outcome, mean accuracy (%), six pairs per problem")
CLEAN = ["J48", "RF", "ANN", "SVM", "NB", "kNN"]
print("\\n10-fold on the cleaned recordings, first fold: accuracy, sensitivity, specificity (%)")
above = 0
for p in PROBLEMS:
    got = wf.kfold(table(p, clean), CLEAN, {n: [seed("table2-kfold-accuracies")] for n in CLEAN}, use={n: range(1) for n in CLEAN})
    r = {n: [round(float(x), 1) for x in wf.scores(v)] for (n, _), v in got.items()}
    above += sum(x > 90 for v in r.values() for x in v)
    print(p, r)
print("above 90%:", above, "of 54")
print(f"{time.time() - t0:.0f} s")
'''+s[b:]
# drop seeds-lopo cell
a=s.index("code('''\nt0 = time.time()\nrows = []\nt = table(\"AD/CN\", feats)"); b=s.index('md(txt("r-seeds"))'); s=s[:a]+s[b+len('md(txt("r-seeds"))'):]
rep('''for k, r in folds.items()})
print(f"{time''','''for k, r in folds.items()})
print("AD/CN, random forests minus kNN (points):", {k: round(float(wf.scores(r["AD/CN", "RF"])[0] - wf.scores(r["AD/CN", "kNN"])[0]), 2) for k, r in folds.items()})
print(f"{time''')
rep("for k in range(5):\n    members = cohort","for k in range(3):\n    members = cohort")
# notebook 3: 2 s without the forest in (b), (c); forest seeds
a=s.index("b, c = {}, {}\nfor s in SETTINGS:"); b=s.index("''', \"epoch-length-b-c\")")
s=s[:a]+'''b, c = {}, {}
for s in SETTINGS:
    names = [n for n in FIVE if not (s == "2s" and n == "RF")]   # left out for time
    for p in PROBLEMS:
        t = table(p, feats, s)
        got = wf.lopo(t, names, wf.spread(wf.pairs_p2(t), 6), {n: [seed(CLAIM)] for n in names})
        b.update({(s, p, n): wf.summary(v)["mean"] for (n, _), v in got.items()})
        got = wf.kfold(t, names, {n: [seed(CLAIM)] for n in names}, use={n: range(2) for n in names})
        c.update({(s, p, n): float(wf.scores(v)[0]) for (n, _), v in got.items()})
    print(s, f"{time.time() - t0:.0f} s")
for title, r in (("(b) leave-one-patient-out, six pairs per problem", b), ("(c) 10-fold, first two folds", c)):
    frame = pd.Series(r).unstack(0)[SETTINGS]
    print("\\n" + title + ", accuracy (%):")
    print(frame.round(1).to_string())
    print("mean without random forests (12 pairs of classifier and problem):", frame.dropna().mean().round(2).to_dict())
    print("mean with random forests (15), 5 s and 10 s:", frame[["5s", "10s"]].mean().round(2).to_dict())
'''+s[b:]
a=s.index('t0 = time.time()\nrows = []\nfor k in range(5):\n    row = {"seed"'); b=s.index("''', \"epoch-length-seeds\")")
s=s[:a]+'''t0 = time.time()
rows = []
for k in range(5):
    row = {"seed": f"+{k}000"}
    for s in ("5s", "10s"):
        t = table("FTD/CN", feats, s)
        row[s] = wf.summary(single[s, "FTD/CN"] if k == 0 else next(iter(wf.lopo(t, ["RF"], wf.pairs_p2(t)[::2], {"RF": [seed(CLAIM, k)]}).values())))["mean"]
    rows.append({**row, "5 s minus 10 s": row["5s"] - row["10s"]})
print("(a) random forests FTD/CN under five seeds, every second pair, accuracy (%):")
print(pd.DataFrame(rows).round(2).to_string(index=False))
print(f"{time.time() - t0:.0f} s; notebook {(time.time() - started) / 60:.1f} min")
'''+s[b:]
open("nb2.py","w").write(s)
n=open("nb1.py").read()
n=n.replace("{c: round(v.mean(), 1) for c, v in sorted(half","{c: round(float(v.mean()), 1) for c, v in sorted(half").replace("{c: wf.scores(counts[p, c][:n3[p]])[0].mean().round(1) for","{c: round(float(wf.scores(counts[p, c][:n3[p]])[0].mean()), 1) for").replace('[round(wf.summary(counts[p, c])["mean"], 1) for c in extra]','[round(float(wf.summary(counts[p, c])["mean"]), 1) for c in extra]')
n=n.replace('round(k.loc["RF", p] - k[p].max(), 1)','round(float(k.loc["RF", p] - k[p].max()), 2)')
open("nb1.py","w").write(n)
E
D=entries/miltiadous-2021; python nb2.py $D text.json && python nb1.py $D/reproduce_miltiadous_2021.ipynb text.json
cat > part.py <<'E'
# only the pieces not yet seen
import nbformat,sys,re
D,out=sys.argv[1:]
n=nbformat.read(D+"/readings_miltiadous_2021.ipynb",4); c=[x for x in n.cells if x.cell_type=="code"]
by={(x.metadata.get("tags") or ["setup"])[0]:x for x in c}
f=by["readings-features"]; f.source=f.source.replace("main = run(feats)","main = run(feats, ['J48','RF'])").replace("run(feats, **how)","run(feats, ['J48','RF'], **how)").replace("show(readings, FIVE","show(readings, ['J48','RF']")
f.source=f.source.replace("    for p in PROBLEMS:\n        t = table(p, source","    for p in PROBLEMS:\n        if not OWN_ALL and p=='AD/FTD': continue\n        t = table(p, source").replace("            if group:","            if not OWN_ALL and not full: group=[]\n            if group:")
f.source="OWN_ALL=False\n"+re.sub(r"\nshow\(readings.*","",f.source)
v=by["variants"]; v.source="OWN_ALL=True\n"+v.source.replace('"main": main, ','').replace("run(clean, whole=False)","run(clean, ['SVM','NB','kNN'], whole=False)")
k=nbformat.v4.new_code_cell('''got=wf.kfold(table("AD/CN",feats),["RF","kNN"],{n:[seed("table2-kfold-accuracies")] for n in ("RF","kNN")})
print({k[0]:float(wf.scores(v)[0]) for k,v in got.items()})''')
m=nbformat.read(D+"/epoch_length_miltiadous_2021.ipynb",4); e=[x for x in m.cells if "epoch-length-seeds" in x.metadata.get("tags",[])][0]
e.source='CLAIM="epoch-length-5s"\n'+e.source.replace('single[s, "FTD/CN"] if k == 0 else ','')
n.cells=[by["setup"],f,by["proposed-results"],v,k,e]; nbformat.write(n,out)
E
python part.py $D part.ipynb && python dev.py $D part.ipynb > part.log 2>&1; date -u; cat part.log
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 51, in <module>
ValueError: substring not found
Traceback (most recent call last):
  File "/tmp/claude-1001/w/part.py", line 14, in <module>
    n.cells=[by["setup"],f,by["proposed-results"],v,k,e]; nbformat.write(n,out)
                           ~~^^^^^^^^^^^^^^^^^^^^
KeyError: 'proposed-results'
Sat Dec 26 12:30:01 UTC 2026
cat: part.log: No such file or directory
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && cat > patch.py <<'PATCH'
s=open("nb2.py").read()
def cut(start,end,new):
    global s
    a=s.index(start); b=s.index(end,a); s=s[:a]+new+s[b:]
def rep(a,b):
    global s
    assert a in s,a[:70]; s=s.replace(a,b)
cut("def run(source, names=FIVE",'t0 = time.time()\nmain = run(feats)',r'''SIX = {}


def run(source, names=FIVE, k=0, whole=True, **how):
    """Leave-one-patient-out counts; with **how, one detail changed from the main reading. The two results the paper
    proposes (OWNER) are run on every pair when `whole`, the others on six pairs per problem."""
    out = {}
    for p in PROBLEMS:
        t = table(p, source, **how)
        every = wf.pairs_p2(t)
        SIX[p] = [every.index(q) for q in wf.spread(every, 6)]
        for full in (True, False):
            group = [n for n in names if (whole and (n.split(" ")[0], p) in OWNER) == full]
            if group:
                got = wf.lopo(t, group, every if full else wf.spread(every, 6),
                              {n: [seed(OWNER.get((n.split(" ")[0], p), RANK[p]), k)] for n in group})
                out.update({(p, n.split(" ")[0]): v for (n, _), v in got.items()})
    return out


def headline(name, p, k=0, **how):
    t = table(p, feats, **how)
    return next(iter(wf.lopo(t, [name], wf.pairs_p2(t), {name: [seed(OWNER[name.split(" ")[0], p], k)]}).values()))


def on_six(p, v):
    return v[SIX[p]] if len(v) > 6 else v


def show(results, names, title):
    print(title)
    rows = [{"problem": p, "run": label, **{n: wf.summary(on_six(p, r[p, n]))["mean"] if (p, n) in r else np.nan for n in names}}
            for label, r in results.items() for p in PROBLEMS]
    print(pd.DataFrame(rows).sort_values("problem", kind="stable").round(1).to_string(index=False))


def proposed(name, p, low, high, results):
    frame = pd.DataFrame({k: wf.summary(v) for k, v in results.items()}).T[["n", "mean", "sd", "sens_a", "spec_a", "sens_b", "spec_b"]].astype(float)
    frame["in tolerance"] = frame["mean"].between(low, high)
    print(f"\\n{wf.NAMES[name]}, {p}, every pair (mean accuracy to be {low} to {high})")
    print(frame.round(1).to_string())


''')
rep('show(readings, FIVE, "Mean accuracy (%), six pairs','show(readings, FIVE, "Mean accuracy (%), the same six pairs')
cut("def sens_spec(r, p, n):",r'print("\\nAD/FTD, FTD epochs called AD',r'''print("Sensitivity and specificity (%), averaged over six pairs, (a):")
for p, n in (("AD/CN", "RF"), ("FTD/CN", "J48")):
    print(p, wf.NAMES[n], {k: [round(float(wf.summary(r[p, n])[c]), 1) for c in ("sens_a", "spec_a")] for k, r in readings.items()})
''')
cut('t0 = time.time()\nforest = {',"''', \"readings-maxfolds\")",r'''t0 = time.time()
trees = {k: r["AD/CN", "J48"] for k, r in readings.items()}
trees["w3 pruning with 8 folds"] = headline("J48 w3", "AD/CN")
trees["main, seed + 1000"] = headline("J48", "AD/CN", 1)
proposed("J48", "AD/CN", 72.7, 84.3, trees)
forest = {k: r["FTD/CN", "RF"] for k, r in readings.items()}
forest["w2 8 backfitting folds"] = headline("RF w2", "FTD/CN")
forest["w3 forest defaults"] = headline("RF w3", "FTD/CN")
for k in range(1, 5):
    forest[f"main, seed + {k}000"] = headline("RF", "FTD/CN", k)
proposed("RF", "FTD/CN", 79.2, 93.4, forest)
print(f"{time.time() - t0:.0f} s")
''')
rep('"readings-maxfolds"','"proposed-results"')
cut('variants = {"main"',"''', \"variants\")",r'''variants = {"main": main, "cleaned recordings": run(clean, whole=False), "all 18 derivations": run(feats, ["J48"], whole=False, montage="all18"),
            "filter before resampling": run(feats, ["J48"], whole=False, setting="figure1_order")}
show(variants, FIVE, "\\nVariants that do not decide an outcome, mean accuracy (%), six pairs per problem")
CLEAN = ["J48", "RF", "ANN", "SVM", "NB", "kNN"]
print("\\n10-fold on the cleaned recordings, first fold: accuracy, sensitivity, specificity (%)")
above = 0
for p in PROBLEMS:
    got = wf.kfold(table(p, clean), CLEAN, {n: [seed("table2-kfold-accuracies")] for n in CLEAN}, use={n: range(1) for n in CLEAN})
    r = {n: [round(float(x), 1) for x in wf.scores(v)] for (n, _), v in got.items()}
    above += sum(x > 90 for v in r.values() for x in v)
    print(p, r)
print("above 90%:", above, "of 54")
print(f"{time.time() - t0:.0f} s")
''')
cut("code('''\nt0 = time.time()\nrows = []\nt = table(\"AD/CN\", feats)",'md(txt("r-seeds"))','')
rep('md(txt("r-seeds"))\n','')
rep('''for k, r in folds.items()})
print(f"{time''','''for k, r in folds.items()})
print("AD/CN, random forests minus kNN (points):", {k: round(float(wf.scores(r["AD/CN", "RF"])[0] - wf.scores(r["AD/CN", "kNN"])[0]), 2) for k, r in folds.items()})
print(f"{time''')
rep("for k in range(5):\n    members = cohort","for k in range(3):\n    members = cohort")
cut("b, c = {}, {}\nfor s in SETTINGS:","''', \"epoch-length-b-c\")",r'''b, c = {}, {}
for s in SETTINGS:
    names = [n for n in FIVE if not (s == "2s" and n == "RF")]   # left out for time
    for p in PROBLEMS:
        t = table(p, feats, s)
        got = wf.lopo(t, names, wf.spread(wf.pairs_p2(t), 6), {n: [seed(CLAIM)] for n in names})
        b.update({(s, p, n): wf.summary(v)["mean"] for (n, _), v in got.items()})
        got = wf.kfold(t, names, {n: [seed(CLAIM)] for n in names}, use={n: range(2) for n in names})
        c.update({(s, p, n): float(wf.scores(v)[0]) for (n, _), v in got.items()})
    print(s, f"{time.time() - t0:.0f} s")
for title, r in (("(b) leave-one-patient-out, six pairs per problem", b), ("(c) 10-fold, first two folds", c)):
    frame = pd.Series(r).unstack(0)[SETTINGS]
    print("\\n" + title + ", accuracy (%):")
    print(frame.round(1).to_string())
    print("mean without random forests (12 pairs of classifier and problem):", frame.dropna().mean().round(2).to_dict())
    print("mean with random forests (15), 5 s and 10 s:", frame[["5s", "10s"]].mean().round(2).to_dict())
''')
cut('t0 = time.time()\nrows = []\nfor k in range(5):\n    row = {"seed"',"''', \"epoch-length-seeds\")",r'''t0 = time.time()
rows = []
for k in range(5):
    row = {"seed": f"+{k}000"}
    for s in ("5s", "10s"):
        t = table("FTD/CN", feats, s)
        row[s] = wf.summary(single[s, "FTD/CN"] if k == 0 else next(iter(wf.lopo(t, ["RF"], wf.pairs_p2(t)[::2], {"RF": [seed(CLAIM, k)]}).values())))["mean"]
    rows.append({**row, "5 s minus 10 s": row["5s"] - row["10s"]})
print("(a) random forests FTD/CN under five seeds, every second pair, accuracy (%):")
print(pd.DataFrame(rows).round(2).to_string(index=False))
print(f"{time.time() - t0:.0f} s; notebook {(time.time() - started) / 60:.1f} min")
''')
open("nb2.py","w").write(s)
n=open("nb1.py").read()
for a,b in (("{c: round(v.mean(), 1) for c, v in sorted(half","{c: round(float(v.mean()), 1) for c, v in sorted(half"),("{c: wf.scores(counts[p, c][:n3[p]])[0].mean().round(1) for","{c: round(float(wf.scores(counts[p, c][:n3[p]])[0].mean()), 1) for"),('[round(wf.summary(counts[p, c])["mean"], 1) for c in extra]','[round(float(wf.summary(counts[p, c])["mean"]), 1) for c in extra]'),('round(k.loc["RF", p] - k[p].max(), 1)','round(float(k.loc["RF", p] - k[p].max()), 2)')):
    assert a in n,a; n=n.replace(a,b)
open("nb1.py","w").write(n)
PATCH
D=entries/miltiadous-2021
python patch.py && python nb2.py $D text.json && python nb1.py $D/reproduce_miltiadous_2021.ipynb text.json && python part.py $D part.ipynb && python -c "
import nbformat,glob
for f in glob.glob('$D/*.ipynb'):
    for c in nbformat.read(f,4).cells:
        if c.cell_type=='code': compile(c.source,f,'exec')
print('compiled')" && (python dev.py $D part.ipynb > part.log 2>&1; date -u; cat part.log)
```

```
compiled
Sat Dec 26 12:57:21 UTC 2026
##### None
88 recordings of ds004504 version 1.0.9 read in 1 s
[1 s]
##### ['readings-features']
WARNING: core mtj jar files are not available as resources to this classloader (jdk.internal.loader.ClassLoaders$AppClassLoader@6659c656)
124 s
492 s
[492 s]
##### ['proposed-results']

decision trees, AD/CN, every pair (mean accuracy to be 72.7 to 84.3)
                            n  mean    sd  sens_a  spec_a  sens_b  spec_b  in tolerance
main (m1, e1)            36.0  76.0  16.4    77.7    74.2    76.7    74.3          True
m2 Cz-Pz                 36.0  74.4  16.9    75.4    73.6    74.3    73.7          True
e2 FFT power             36.0  75.5  17.4    73.2    77.8    72.7    77.6          True
e3 band-pass energy      36.0  78.6  15.0    77.6    79.8    76.5    79.6          True
w3 pruning with 8 folds  36.0  73.9  17.0    74.6    72.9    73.9    72.9          True
main, seed + 1000        36.0  76.0  16.4    77.7    74.2    76.7    74.3          True
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && cat > last.py <<'E'
import sys,pickle,zlib,numpy as np
sys.path.insert(0,sys.argv[1]); import ahepa,wekafit as w
P,i,f=pickle.load(open("raw.pkl","rb")); w.start()
sd=lambda c,k=0: zlib.crc32(f"miltiadous-2021/{c}".encode())+1000*k
u=P[P.Group!="AD"]
for m in("m2","m1"):
    t=w.Table([ahepa.matrix(f[s]["5s"],m) for s in u.participant_id],list(u.Group),["FTD","CN"])
    if m=="m2": print("SVM m2",w.summary(w.lopo(t,["SVM"],w.pairs_p2(t),{"SVM":[0]})["SVM",0]))
    else:
        for k in (2,): print("seed",k,w.summary(w.lopo(t,["RF"],w.pairs_p2(t),{"RF":[sd("lopo-ftdcn-random-forests",k)]}).popitem()[1]))
E
OPENBLAS_NUM_THREADS=1 python last.py entries/miltiadous-2021 2>/dev/null; date -u
```

**Agent calls Bash**

```bash
python - <<'E'
import json
s=json.load(open("schemas/attempt.schema.json"));print(json.dumps(s["properties"],indent=0)[:9000])
E
sed -n 1,45p attempts/fouke-2025-01.yaml; grep -n "provenance" -A14 attempts/fouke-2025-01.yaml; grep -n "^findings" -A25 attempts/fouke-2025-01.yaml; grep -n "Result" tools/entry.py | head; ls attempts | grep milti; grep -n "timeout\|max-minutes\|for name in\|nbclient\|execute" tools/entry.py | head -20
```

```
WARNING: core mtj jar files are not available as resources to this classloader (jdk.internal.loader.ClassLoaders$AppClassLoader@6659c656)
SVM m2 {'n': 23, 'mean': np.float64(76.61366613320362), 'sd': np.float64(19.761515055803727), 'min': np.float64(30.634920634920636), 'max': np.float64(99.0530303030303), 'sens_a': np.float64(66.31671356473608), 'spec_a': np.float64(86.13332441191082), 'sens_b': np.float64(64.57177141142942), 'spec_b': np.float64(86.20020693222969), 'larger': np.float64(55.399042651173716)}
seed 2 {'n': 23, 'mean': np.float64(76.1750328232757), 'sd': np.float64(21.166870203306434), 'min': np.float64(11.904761904761905), 'max': np.float64(99.85693848354792), 'sens_a': np.float64(59.18689030792666), 'spec_a': np.float64(91.31622055820294), 'sens_b': np.float64(57.67211639418029), 'spec_b': np.float64(91.56751163993792), 'larger': np.float64(55.399042651173716)}
Sat Dec 26 12:59:41 UTC 2026
Shell cwd was reset to
```

```
{
"schema_version": {
"const": 3
},
"id": {
"type": "string",
"pattern": "^[a-z0-9]+(-[a-z0-9]+)*$"
},
"datasets": {
"description": "Every dataset the attempt used (docs/protocol.md, \"Record the attempt\").",
"type": "array",
"minItems": 1,
"items": {
"description": "A dataset the attempt used: the archive, the dataset's identifier there, the pinned version, and how the paper relates to it.",
"type": "object",
"additionalProperties": false,
"required": [
"archive",
"id",
"version",
[... 581 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && . v/bin/activate && cat > text.py <<'PY'
import json
T={}
FAIL="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
T["header1"]="""# Reproducing Miltiadous et al. (2021) from OpenNeuro ds004504

**Paper.** Miltiadous A, Tzimourta KD, Giannakeas N, et al. (2021). Alzheimer's Disease and Frontotemporal Dementia: A Robust Classification Method of EEG Signals and a Comparison of Validation Methods. *Diagnostics* 11(8), 1437. [doi:10.3390/diagnostics11081437](https://doi.org/10.3390/diagnostics11081437). The claims file was written from the open access full text (PMC8391578).

**Dataset.** [ds004504](https://openneuro.org/datasets/ds004504/versions/1.0.9), snapshot 1.0.9, [doi:10.18112/openneuro.ds004504.v1.0.9](https://doi.org/10.18112/openneuro.ds004504.v1.0.9). The paper cites no dataset, so the most recent published snapshot is pinned. Its change log lists text and citation edits since 1.0.0 and one "Bug fix" (1.0.7) that it does not describe.

**What the dataset holds.** One eyes-closed resting EEG from each of 88 people (36 AD, 23 FTD, 29 controls) recorded at the hospital the paper names, with the same device. The paper used 28 people (10 AD, 10 FTD, 8 controls). They cannot be told apart here, and the FTD and control groups described in the paper do not match what is deposited (`table1-cohort`). The paper asks for a test of its method on "a larger, public dataset" (Section 4). This is such a test: every accuracy below is from all 88 people, and a difference from the paper can come from the people as well as from the method.

**Files read.** `participants.tsv` (id db9f8bf2720030e6b65753c0564cacc1360a7aad), `README` (e488148395c2497894f00a5bb26954ba9e961c52), the `*_eeg.json` sidecars, and the 88 raw `*_eeg.set` files (and, in the second notebook, the 88 cleaned ones under `derivatives/`). The id of each `.set` file holds its SHA-256, which is compared with the bytes read.

**Software.** Weka 3.8.5, the version the paper names, from Maven Central, pinned by checksum (`wekafit.py`).

**Three notebooks.** This one tests all claims but one with the first reading of each detail the paper leaves open. `readings_miltiadous_2021.ipynb` changes those readings and the seeds one at a time. `epoch_length_miltiadous_2021.ipynb` tests the choice of 5 s epochs.

| Claim | Status |
|---|---|
| table1-cohort | blocked: data missing |
| epoch-length-5s | tested, in `epoch_length_miltiadous_2021.ipynb` |
| lopo-adcn-decision-trees, lopo-ftdcn-random-forests | tested |
| lopo-adcn-ranking, lopo-ftdcn-ranking | tested |
| lopo-adftd-low-accuracy, lopo-adftd-ftd-called-ad | tested |
| table4-adcn-decision-trees, table4-ftdcn-random-forests, table4-other-pairs | tested |
| kfold-mostly-above-90, table2-kfold-accuracies, kfold-exceeds-lopo, knn-adcn-kfold-inflation | tested |"""
T["sanity"]="""All 88 files match their checksums, hold 19 channels at 500 Hz, and carry the group that `participants.tsv` gives. The channel units are stated as microvolts. The bipolar 0.5 to 48 Hz signals have a median SD of 8.3 uV (4.5 to 57.5), a plausible size for scalp EEG between neighbouring electrodes, so the unit is consistent with the data. The raw referential signals reach several thousand microvolts in most files, which is movement or electrode artifact. The raw files hold no events, so the artifact marks that the paper removed are not available."""
T["sanity2"]="""No recording is deposited twice. The theta/alpha ratio is highest in AD (1.88), lower in FTD (1.05) and lowest in controls (0.28), the slowing expected in dementia, so the group labels are consistent with the signals. There are no trials or events, so no clock has to be checked."""
T["findings"]="""**Result: findings about the files.** No control recording is as long as the paper's (at most 17.0 min against 20 to 23). No choice of 6 men and 4 women from the 23 FTD participants has the age and MMSE of Table 1. The README gives 8.22 as the SD of the FTD group's MMSE, which is the SD of its age (the MMSE SD is 2.64). Its recording lengths differ from the raw files (AD maximum 21.3 against 21.5 min); the second notebook shows they are those of the cleaned files. It names Cz as the common reference, but channel Cz is not flat and the files name A1 and A2. For sub-083 the subject field and the original file name disagree (F6908 and F6098). Every file was made from a `*_reduced.edf`; what was reduced is not said. The participants with short original numbers, a natural guess for an early sample of ten per group, do not match Table 1 either (8 of 10 FTD are men, against 6)."""
T["methods"]="""## Leave one patient out

The method follows items M1 to M7 of the claims file. The main analysis takes the first reading of each open detail: Fz-Cz as the 17th derivation (m1), nothing removed as artifact (a2, the files hold no marks), mean FFT amplitude as band energy (e1), a maximum depth of 8 for the random forest (w1).

One detail departs from "first reading": the pairing of held-out participants. Holding out every pair (p1) would take 1044, 828 and 667 iterations with 88 people, about 2539 in all. At about 7 s per iteration for five of the classifiers that is about 5 hours, and the ANN would add more. So p2 is used, one iteration per patient paired in list order (36, 23 and 36 iterations). In AD/FTD, where both groups are patients, each AD patient is held out once. The first pairs of p2 are those of p3 (29, 23 and 23), so p3 is shown too. The second notebook runs p1 on a cohort of the paper's size.

The ANN takes about 40 s per fit even in compiled form, so it is run on every second pair.

Seeds are those of the claims. The Table 4 claims use the same fits as the accuracies they belong to."""
T["table1-cohort"]="""**Result: blocked, data missing.** The dataset has no key to the paper's 28 participants. For FTD, 0 of the 378,378 possible groups of 6 men and 4 women have the age and MMSE of Table 1, and 1 has when three times the rounding error is allowed. For controls 358 groups fit, but no control recording is 20 min long. For AD 6 groups fit. The paper's sample is therefore not in the dataset as the paper describes it, and the means of the 88 do not settle the claim."""
T["lopo-adcn-decision-trees"]="""**Result: reproduced.** Decision trees give the right class to 76.0% of epochs on average over 36 iterations, within 5.8 of the paper's 78.5%, and well above the 54.4% of always answering the larger class. With the p3 pairs it is 75.1%. The SD over iterations is 16.4, almost three times the paper's 5.8: the held-out person matters far more here. 29 of 36 AD patients and 23 of 29 controls have most of their epochs right. The second notebook gives 73.9% to 78.6% under the other readings, all within tolerance."""
T["lopo-ftdcn-random-forests"]="""**Result: partially reproduced.** Random forests separate FTD from control epochs with a mean accuracy of 77.7% over 23 iterations, 22 points above always answering the larger class (55.4%), but below the 79.2% that the paper's 86.3% with its SD of 7.1 allows. The effect is present and weaker. The SD is 21.6. Controls are recognised (22 of 23 mostly right), FTD patients less often (14 of 23). The second notebook gives 75.8% to 77.7% under every reading and seed, all below 79.2%."""
T["lopo-adcn-ranking"]="""**Result: partially reproduced.** Random forests (79.9%) and decision trees (76.0%) take the first two places, in the opposite order to the paper, and kNN (67.8%) and Naive Bayes (52.2%) the last two. The three expected values are within tolerance. Random forests lead decision trees by 4.0 points on the same pairs (standard error 1.5). On the pairs the ANN was run on, random forests and decision trees are again first and second, but the SVM falls below kNN. Naive Bayes is no better than answering the larger class."""
T["lopo-ftdcn-ranking"]="""**Result: partially reproduced.** Random forests are first (77.7%), as in the paper. The SVM is second (75.7%) and decision trees third (69.9%), and Naive Bayes, not kNN, is last (62.6%). Decision trees and kNN (67.9%) are within tolerance of 79.6 and 67.3. The lead of random forests over the SVM is 2.0 points. With Cz-Pz as the 17th derivation the SVM is ahead (second notebook), so the outcome rests on the assumption that it is Fz-Cz."""
T["lopo-adftd-low-accuracy"]="""**Result: partially reproduced.** One of the three parts holds: accuracy averaged over the six classifiers is lower for AD/FTD (53.7%) than for AD/CN (69.5%) and FTD/CN (69.9%). Decision trees reach 56.2%, not 73 within 11, and random forests are first by 0.7 points. The SDs of the SVM (6.6) and Naive Bayes (8.8) are below 9.9, because both give nearly every epoch the same class. No classifier is more than 1.4 points above always answering the larger class (55.5%), so the method does not separate AD from FTD in these 59 patients. That is lower than the paper's "low"."""
T["lopo-adftd-ftd-called-ad"]="""**Result: partially reproduced.** Five of the six classifiers call most FTD epochs AD (kNN 60.4%, ANN 61.3%, decision trees 63.4%, random forests 80.1%, SVM 98.0%). Naive Bayes does the reverse (3.8%, and 97.9% of AD epochs called FTD). By participant it is also five of six with p2: the ANN calls most epochs AD in 11 of 18 FTD patients. There are more AD than FTD epochs here (63.7% of them are AD), while the paper's groups had 10 patients each, so part of the tendency can come from the larger class."""
T["table4-adcn-decision-trees"]="""**Result: reproduced.** Sensitivity is 77.7% and specificity 74.2% averaged over iterations, both within 10% of 82.4% and 74%. The counts summed over iterations give 76.7% and 74.3%. With band power in place of amplitude (e2, second notebook) the sensitivity is 73.2%, just outside, so the outcome rests on the reading e1."""
T["table4-ftdcn-random-forests"]="""**Result: not reproduced.** Sensitivity is 61.6% against 87%, and specificity 92.0% against 83% (at most 91.3 allowed), averaged over iterations. The summed counts give 60.2% and 92.3%. The forest misses many FTD epochs and rarely mistakes a control. Under other readings (second notebook) the specificity comes to 90.1% to 90.8%, just inside its range, while the sensitivity stays at 57.7% to 62.2%, far below 78.3%."""
T["table4-other-pairs"]="""**Result: partially reproduced.** Three of the four values are within 10%: random forests for AD/CN have a sensitivity of 78.2% (78.7) and specificity of 81.5% (76), and decision trees for FTD/CN a specificity of 81.4% (77.45). The sensitivity of decision trees for FTD is 57.6% against 82.2%."""
T["kfold-mostly-above-90"]="""**Result: partially reproduced.** 29 of the 54 scores are above 90%, against 44 in Table 2. Decision trees, random forests and kNN account for 25 of their 27. The ANN has none, the SVM one and Naive Bayes three. The paper removed artifacts by eye and these recordings are uncleaned. On the dataset's own cleaned recordings 42 of 54 are above 90% (second notebook, one fold), so the shortfall comes mostly from the artifacts. That cleaning is not the paper's, so it does not decide the outcome. With band power or filtered energy (e2, e3) kNN falls and the count drops further, so the outcome rests on the reading e1."""
T["table2-kfold-accuracies"]="""**Result: not reproduced.** The three random forest accuracies are close to the paper's (96.7%, 97.5% and 93.8% against 99.1, 98 and 97.7), and Naive Bayes is last in all three problems, but at 47.0%, 66.3% and 36.9% it is far below 80, 77 and 69. kNN, not random forests, is first in every problem. The criterion allows a gap of 1 point and it is 1.05 for AD/CN, 1.3 for FTD/CN and 4.9 for AD/FTD, so the order holds in no problem. The AD/CN gap is at the limit: it is under 1 point for some seeds (second notebook), which would make the outcome partially reproduced. The outcome also rests on the reading e1, as kNN falls behind random forests with e2 and e3."""
T["kfold-exceeds-lopo"]="""**Result: partially reproduced.** 10-fold accuracy is higher in 16 of 18 cases, by 16.5 points on average (paper 23.3, and at least 11.7 asked for). The two exceptions are Naive Bayes for AD/CN and AD/FTD, where it is worse than chance in both validations. For the three classifiers that work here, decision trees, random forests and kNN, the gap is 16.8 to 42.3 points, so the paper's warning about 10-fold validation over epochs holds."""
T["knn-adcn-kfold-inflation"]="""**Result: reproduced.** kNN reaches 97.7% with 10-fold cross-validation and 67.8% with leave-one-patient-out, within tolerance of 96% and 60%, a difference of 29.9 points. k = 3 and k = 5 give 28.3 and 27.2 points. The 10-fold value rests on the reading e1: with e2 or e3 it is near 79% (second notebook), which would make the outcome partially reproduced."""
TAB="""| Claim | Outcome |
|---|---|
| table1-cohort | blocked: data missing |
| epoch-length-5s | partially reproduced |
| lopo-adcn-decision-trees | reproduced |
| lopo-ftdcn-random-forests | partially reproduced |
| lopo-adcn-ranking | partially reproduced |
| lopo-ftdcn-ranking | partially reproduced, assumed |
| lopo-adftd-low-accuracy | partially reproduced |
| lopo-adftd-ftd-called-ad | partially reproduced |
| table4-adcn-decision-trees | reproduced, assumed |
| table4-ftdcn-random-forests | not reproduced, assumed |
| table4-other-pairs | partially reproduced |
| kfold-mostly-above-90 | partially reproduced, assumed |
| table2-kfold-accuracies | not reproduced, assumed, seed sensitive |
| kfold-exceeds-lopo | partially reproduced |
| knn-adcn-kfold-inflation | reproduced, assumed |"""
T["summary1"]="## Summary\n\n"+FAIL+"\n\n"+TAB+"""

"Assumed" marks an outcome that another reading of a detail the paper leaves open would change.

**How the analysis differs from the paper's.** It uses 88 people, not the paper's 28. Nothing is removed as artifact, since the marks are not deposited and the visual inspection cannot be repeated. The derivations are computed from referential recordings. Held-out participants are paired in list order (p2), not in every combination. The ANN is a compiled port of Weka's, run on half the pairs and on three of ten folds. Classifier settings the paper does not give are Weka's defaults.

**What was found about the dataset.** The paper's sample cannot be found in it. The device's artifact marks are not in the raw files. The README has a wrong SD, gives the lengths of the cleaned files and names a reference the files contradict. One file has two different original identifiers."""
T["header2"]="""# Miltiadous et al. (2021): readings the paper leaves open, and seeds

A companion to `reproduce_miltiadous_2021.ipynb`, on the same data: OpenNeuro ds004504, snapshot 1.0.9 (doi:10.18112/openneuro.ds004504.v1.0.9). That notebook gives the paper, the choice of version and the outcomes. This one changes one detail of the main analysis at a time, as the header of the claims file asks, and repeats runs under other seeds.

| Open detail (claims file) | Main | Other readings here |
|---|---|---|
| M1, the 17th derivation | m1, Fz-Cz | m2, Cz-Pz |
| M5, energy of a band | e1, mean FFT amplitude | e2, mean FFT power; e3, sum of squares after a band-pass filter |
| M6, "maxFolds" = 8 | w1, forest depth 8 | w2, forest backfitting folds 8; w3, J48 pruning folds 8 |
| M7, pairs of held-out participants | p2 | p1, every pair, on a cohort of the paper's size; p3 is in the main notebook |

The ANN is left out of the readings and seeds, for time. No outcome is decided by it alone."""
T["pairs2"]="""## Readings of the features

The two results the paper proposes (decision trees for AD/CN and random forests for FTD/CN) are run on every pair of held-out participants. The others are run on six pairs per problem, evenly spaced along the list, the same six for every reading, so that a difference between rows is not a difference of people. Six pairs do not give the accuracy itself well; the main notebook gives that."""
T["r-features"]="""**Result: readings of the features.** The derivation (m2) and the energy measure change decision trees and random forests by a few points at most, except decision trees for AD/CN, which gain 10 points with e3 on these six pairs (2.6 on all pairs, below). For AD/CN decision trees and random forests stay the first two. With e2 and e3 the SVM drops from 63.4% to 48.6% for AD/CN, and kNN by 3 to 8 points. For AD/FTD decision trees stay at or below 60.3%, under the 62% the claim needs, and four of the five classifiers call most FTD epochs AD under every reading. For FTD/CN decision trees have a sensitivity of 63.8% to 69.9%, below the 74.0% needed for Table 4, and random forests for AD/CN keep both values in range."""
T["r-maxfolds"]="""**Result: the two proposed results on every pair.** Decision trees for AD/CN are within tolerance under every reading (73.9% to 78.6%). Their seed changes nothing, since Weka uses it only to shuffle. Random forests for FTD/CN are below 79.2% under every reading and every seed (75.8% to 77.7%). Table 4 is less stable. Decision trees for AD/CN have a sensitivity of 73.2% with e2, below the 74.2 needed. Random forests for FTD/CN have a specificity inside its range (at most 91.3) with m2, e2, e3, w2 and w3, and outside it with the main reading under all five seeds. With m2 the SVM reaches 76.6% for FTD/CN and random forests 76.2%, so the order of the first two depends on the derivation."""
T["r-variants"]="""**Result: variants.** The cleaned recordings have the lengths the README gives for the dataset (485.5, 276.5 and 401.8 min in all). On them Naive Bayes for AD/CN rises from 51.9% to 76.8% and the SVM from 63.4% to 80.9% with one patient of each class left out, while decision trees and random forests change by at most 2.3 points. In 10-fold validation the ANN and SVM go above 90% for AD/CN and FTD/CN, and 42 of 54 scores are above 90%, close to the paper's 44. The artifacts in the raw files, whose extreme values set the scale of every feature for the ANN and SVM and the variance for Naive Bayes, explain most of the gap to the paper's Table 2. All 18 derivations, and filtering before resampling, change decision trees by at most 5 points on six pairs."""
T["r-kfold"]="""**Result: seeds and readings in 10-fold validation.** Over five seeds each accuracy moves by at most 2 points. The count above 90% is 29 or 30 of these 45 scores. With e2 and e3 it is 24, because kNN falls to 79% to 82% for AD/CN and AD/FTD, so the claim would not be reproduced under them unless the ANN added three. For AD/CN random forests are 0.5 to 1.4 points behind kNN in these two folds, on both sides of the 1 point that the criterion for Table 2 allows, so that outcome depends on the seed. With e2 and e3 random forests are first in every problem."""
T["r-cohorts"]="""**Result: cohorts of the paper's size.** In a cohort of 10 AD, 10 FTD and 8 controls, holding out every pair (p1, 80 iterations) gives 66.2% for decision trees and 69.6% for random forests, against 69.9% and 71.4% with one iteration per patient. The pairing moves the mean by up to 3.7 points. Between three such cohorts the accuracy of decision trees for AD/CN runs from 64.1% to 69.9%, and of random forests for FTD/CN from 61.7% to 78.8%. A result from 28 people therefore depends heavily on who they are, by more than the SD of 5.8 or 7.1 that the paper gives."""
T["summary2"]="## Summary\n\n"+FAIL+"""

| Outcome that depends on a reading or seed | Main | Otherwise |
|---|---|---|
| lopo-ftdcn-ranking | partially reproduced (m1) | not reproduced with m2 |
| table4-adcn-decision-trees | reproduced (e1) | partially reproduced with e2 |
| table4-ftdcn-random-forests | not reproduced (m1, e1, w1) | partially reproduced with m2, e2, e3, w2 or w3 |
| kfold-mostly-above-90 | partially reproduced (e1) | not reproduced with e2 or e3 |
| table2-kfold-accuracies | not reproduced (e1, seed of the claim) | partially reproduced with e2, e3 or some seeds |
| knn-adcn-kfold-inflation | reproduced (e1) | partially reproduced with e2 or e3 |

The other tested outcomes are the same under every reading run here. The main reading is kept as the assumption: e1 is what Figure 1 of the paper draws (an FFT and a spectrum average per band) according to the claims file, m1 completes the double banana with its first midline derivation, and w1 is the only setting of Weka's random forest that the paper's sentence describes as belonging to the forest and that is in common use."""
T["header3"]="""# Miltiadous et al. (2021): the choice of 5 s epochs

A companion to `reproduce_miltiadous_2021.ipynb`, on the same data: OpenNeuro ds004504, snapshot 1.0.9 (doi:10.18112/openneuro.ds004504.v1.0.9). That notebook gives the paper, the choice of version and the other claims. Tested here: `epoch-length-5s`."""
T["epoch-plan"]="""Section 2.2, paragraph 2. The paper does not say which accuracy decided. Readings: (a) decision trees for AD/CN and random forests for FTD/CN with one patient of each class left out; (b) that validation averaged over classifiers and problems; (c) 10-fold averaged in the same way. For time, (a) uses every second pair of held-out participants, (b) six pairs per problem and (c) two of the ten folds, the same for each setting. The ANN is left out, and random forests are left out of (b) and (c) for 2 s, where they are slowest."""
T["epoch-length-5s"]="""**Result: partially reproduced.** 5 s epochs are the most accurate for one of the two results in (a): decision trees for AD/CN give 73.0%, against 70.4% with 2 s and 71.9% with 10 s. Random forests for FTD/CN are best with 10 s (70.3% against 69.8%), under all five seeds. In (b) and (c) 10 s is ahead of 5 s (65.5 against 64.9 and 83.1 against 82.6). These differences are small: those in (a) are at most 1.3 times their standard error, so the data do not single out any of the three lengths.

## Summary

"""+FAIL+"""

`epoch-length-5s` is partially reproduced. The other claims are in `reproduce_miltiadous_2021.ipynb`. The analysis differs from the paper's as described there, and it leaves out the ANN."""
json.dump(T,open("text.json","w"))
PY
python text.py
python - <<'E'
s=open("nb2.py").read()
a='''proposed("RF", "FTD/CN", 79.2, 93.4, forest)\n'''
assert a in s
s=s.replace(a,a+'''t = table("FTD/CN", feats, montage="m2")
svm = wf.summary(next(iter(wf.lopo(t, ["SVM"], wf.pairs_p2(t), {"SVM": [0]}).values())))   # SMO does not use the seed
print(f"\\\\nm2, FTD/CN, every pair: SVM {svm['mean']:.1f}%, random forests {wf.summary(readings['m2 Cz-Pz']['FTD/CN', 'RF'])['mean']:.1f}%")
''')
s=s.replace('md(txt("epoch-length-5s"))','''r_, s_ = txt("epoch-length-5s").split("\\n\\n## Summary") if "## Summary" in txt("epoch-length-5s") else (txt("epoch-length-5s"), "")
md(r_); md("## Summary" + s_)''')
open("nb2.py","w").write(s)
n=open("nb1.py").read()
a='''md(txt("findings"))'''
n=n.replace(a,"""code('''
# finding: the device's artifact marks are not in the raw files, which hold large artifacts.
print("raw recordings with any event or mark:", int((info.events > 0).sum()), "of", len(info))
print("raw recordings that exceed 1000 uV somewhere:", int((info.max_uv > 1000).sum()), "; largest value (uV):", round(float(info.max_uv.max())))
print([l.strip() for l in readme.splitlines() if "Automatic annotations" in l])
''', "finding-no-artifact-marks")
"""+a)
n=n.replace('row["x"]','')
open("nb1.py","w").write(n)
E
D= E=$D/entries/miltiadous-2021
python nb2.py $E text.json && python nb1.py $E/reproduce_miltiadous_2021.ipynb text.json && grep -l TODO $E/*.ipynb; python -c "
import nbformat,glob
for f in glob.glob('$E/*.ipynb'):
    for c in nbformat.read(f,4).cells:
        if c.cell_type=='code': compile(c.source,f,'exec')
        elif 'TODO' in c.source: print(f,c.source[:50])"
cat > $E/entry.yaml <<'Y'
schema_version: 1
name: miltiadous-2021
type: reproduction
title: Classifying Alzheimer's disease and frontotemporal dementia from resting EEG (Miltiadous et al. 2021)
description: Tests the classification results of Miltiadous et al. (2021) on OpenNeuro ds004504, which holds
  the eyes-closed EEG of 36 people with Alzheimer's disease, 23 with frontotemporal dementia and 29 controls.
  It computes the paper's eight features per bipolar channel in 5 s epochs, runs its six classifiers in Weka
  3.8.5, and compares 10-fold cross-validation over epochs with leaving one patient of each class out. The
  paper's own 28 participants cannot be identified in the dataset.
license: Apache-2.0
notebooks:
- path: reproduce_miltiadous_2021.ipynb
  title: Reproducing Miltiadous et al. (2021) from OpenNeuro ds004504
  runtime_minutes: 30
- path: readings_miltiadous_2021.ipynb
  title: Readings the paper leaves open, and seeds
  runtime_minutes: 42
- path: epoch_length_miltiadous_2021.ipynb
  title: The choice of 5 s epochs
  runtime_minutes: 22
helpers:
- ahepa.py
- wekafit.py
related:
- id: openneuro:ds004504/1.0.9
  relation: uses_data
- id: doi:10.3390/diagnostics11081437
  relation: reproduces
Y
printf 'jdk4py\njpype1\nmatplotlib\nnumba\nnumpy\npandas\nscipy\n' > $E/requirements.in
cd $D && python tools/entry.py lock entries/miltiadous-2021 2>&1 | tail -5; python tools/entry.py check entries/miltiadous-2021 2>&1 | tail; git status --short | head; sed -n '/^def run/,/^def /p' tools/entry.py | head -120; date -u
```

```
Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
Traceback (most recent call last):
  File "tools/entry.py", line 59, in <module>
    import yaml
ModuleNotFoundError: No module named 'yaml'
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
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
E=entries/miltiadous-2021
cat > $E/README.md <<'M'
# Miltiadous et al. (2021) from OpenNeuro ds004504

Tests the findings of [Miltiadous et al. (2021)](https://doi.org/10.3390/diagnostics11081437), who
classified epochs of resting EEG from people with Alzheimer's disease (AD), frontotemporal dementia (FTD)
and controls (CN) with six Weka classifiers, on
[ds004504](https://openneuro.org/datasets/ds004504/versions/1.0.9), snapshot 1.0.9. The dataset holds 88
people from the same hospital. The paper used 28, who cannot be identified in it, so every accuracy here is
a test of the paper's method on more and other people.

| Claim | Outcome |
|---|---|
| The sample is 10 AD, 10 FTD and 8 CN with the ages and MMSE of Table 1 | Blocked: data missing |
| 5 s epochs were chosen for their accuracy | Partially reproduced |
| Leave one patient out, AD/CN: decision trees 78.5% | Reproduced (76.0%) |
| Leave one patient out, FTD/CN: random forests 86.3% | Partially reproduced (77.7%) |
| Order of the classifiers, AD/CN | Partially reproduced |
| Order of the classifiers, FTD/CN | Partially reproduced (assumed) |
| AD/FTD has low accuracies, decision trees best at 73% | Partially reproduced (56.2%) |
| Most FTD cases are called AD | Partially reproduced |
| Decision trees, AD/CN: sensitivity 82.4%, specificity 74% | Reproduced (assumed) |
| Random forests, FTD/CN: sensitivity 87%, specificity 83% | Not reproduced (assumed) |
| The other values of Table 4 | Partially reproduced |
| Almost all 10-fold scores are above 90% | Partially reproduced (assumed) |
| 10-fold: random forests best, Naive Bayes worst | Not reproduced (assumed, seed sensitive) |
| 10-fold accuracy is far above leave one patient out | Partially reproduced |
| kNN, AD/CN: 96% with 10-fold, 60% with leave one patient out | Reproduced (assumed) |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

"Assumed" marks an outcome that another reading of a detail the paper leaves open would change.

Checks made on the data: checksums, sampling rate, channels, recording lengths against the sidecars and the
README, group labels inside the files against `participants.tsv`, recordings deposited twice (none), signal
size, and the slowing of the EEG by group.

- `reproduce_miltiadous_2021.ipynb`: the data checks and all claims but one. About 30 minutes.
- `readings_miltiadous_2021.ipynb`: the other readings of the details the paper leaves open, the seeds, the
  dataset's cleaned recordings, and cohorts of the paper's size. About 45 minutes.
- `epoch_length_miltiadous_2021.ipynb`: the claim on epoch length. About 25 minutes.
- `ahepa.py`: reads the recordings and computes the features.
- `wekafit.py`: Weka 3.8.5 from Python, a compiled port of its perceptron, and the two validations.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/miltiadous-2021-01.yaml`](../../attempts/miltiadous-2021-01.yaml).
M
cat > $TMPDIR/w/rec.py <<'PY'
import yaml,sys,textwrap
R,O,EP="reproduce_miltiadous_2021.ipynb","readings_miltiadous_2021.ipynb","epoch_length_miltiadous_2021.ipynb"
P="The 88 participants of the dataset (36 AD, 23 FTD, 29 CN) are used in place of the paper's 28 (Section 2.1), who cannot be identified in it. Section 4 of the paper asks for a test on a larger, public dataset."
A="Nothing is removed as artifact (reading a2). Section 2.2, paragraph 1 removes the device's artifact marks, which are not in the files, and then electrode movement by visual inspection, for which it gives no rule."
M="The derivations are computed from the referential recordings, and the 17th is Fz-Cz (m1). Section 2.2, paragraph 3 counts 17 montaged channels and does not list them. Cz-Pz (m2) is the other reading."
E="The energy of a band is the mean FFT amplitude in it (e1), as the claims file reads Figure 1. Mean power (e2) and the sum of squares after a band-pass filter (e3), closest to the text of Section 2.2, paragraph 2, are the other readings."
W="maxFolds = 8 (Section 4, paragraph 8) is read as a maximum depth of 8 for the random forest (w1). Weka has no option of that name. Eight backfitting folds (w2) and eight J48 pruning folds with a default forest (w3) are the other readings."
D="Settings the paper does not give are Weka's defaults (SMO with a linear kernel, IBk with k = 1, the default perceptron). The Butterworth filter has order 4 and zero phase, a standard choice."
L="Held-out participants are paired in list order, one iteration per patient (p2), not in every combination (p1), which would take about 2539 iterations and over 5 hours with 88 people. The p3 pairs are the first of the p2 pairs and are shown. p1 was run on one cohort of the paper's size."
N="The ANN is a compiled port of Weka's MultilayerPerceptron, equal to it in double precision and run in single precision. It was run under one seed, on every second pair of held-out participants and on the first three of the ten folds, for time, and not under the other readings."
S10="The other seeds and readings of 10-fold validation were run on one or two of the ten folds and without the ANN, for time."
common=[P,A,M,E]
def o(claim,outcome,notes,dev,meas=None,nb=R,tag=None,**k):
    d={"claim":claim,"outcome":outcome}; d.update({x:y for x,y in k.items() if x=="blocked_by"})
    d["notebook"]=nb; d["output"]=tag or f"claim:{claim}"
    if meas is not None: d["measured"]=meas
    d.update({x:y for x,y in k.items() if x!="blocked_by"}); d["notes"]=notes
    if dev: d["deviations"]=dev
    return d
AS=lambda what: "Assumption. "+what
outs=[
o("table1-cohort","blocked","The dataset gives no key to the paper's 28 participants. None of the 378,378 groups of 6 men and 4 women among the 23 FTD participants has the age and MMSE of Table 1 as printed (1 has with three times the rounding error), and no control recording is as long as the paper's (at most 17.0 min against 20 to 23), though 358 groups of controls fit in age and sex. For AD 6 groups fit. A second reason is metadata_insufficient, as no identifier links the two samples. The 88 participants have mean ages of 66.4 (AD), 63.7 (FTD) and 67.9 (CN) and mean MMSE of 17.8, 22.2 and 30, which do not settle the claim.",None,blocked_by="data_missing"),
o("epoch-length-5s","partially_reproduced","Reading (a), decision trees for AD/CN are most accurate with 5 s (73.0%, against 70.4% with 2 s and 71.9% with 10 s), but random forests for FTD/CN are most accurate with 10 s (70.3%, against 69.8% with 5 s and 68.4% with 2 s). (b) 64.9% with 5 s and 65.5% with 10 s. (c) 82.6% with 5 s and 83.1% with 10 s. 5 s is highest for one of the two results in (a) and in neither (b) nor (c). The differences in (a) are at most 1.3 times their standard error. Over five seeds random forests are 0.5 to 2.5 points better with 10 s than with 5 s; decision trees do not depend on the seed. The seeds of (b) and (c) were not varied.",
 common+[W,D,L,"Reading (a) uses every second pair of held-out participants, (b) six pairs per problem and (c) the first two of the ten folds. The ANN is left out of all, and random forests are left out of (b) and (c) for 2 s, for time, so (b) and (c) are means over 15 pairs of classifier and problem, not 18."],nb=EP),
o("lopo-adcn-decision-trees","reproduced","Mean accuracy 76.0% over 36 iterations (SD 16.4, against the paper's 5.8; standard error 2.8), within 72.7 to 84.3. Always answering the larger class gives 54.4%. p3 gives 75.1%. Other readings, on every pair, give 74.4% (m2), 75.5% (e2), 78.6% (e3) and 73.9% (w3), all within tolerance. The seed only shuffles the training rows in J48 and changes nothing. 29 of 36 AD patients and 23 of 29 controls have most epochs right. In three cohorts of the paper's size it was 64.1% to 69.9%.",common+[W,D,L],76.0),
o("lopo-ftdcn-random-forests","partially_reproduced","Mean accuracy 77.7% over 23 iterations (SD 21.6, against the paper's 7.1; standard error 4.6), below the 79.2% the tolerance allows and above the 55.4% of always answering the larger class. The effect is present and weaker, which is why it is not recorded as not reproduced. Other readings give 76.2% (m2), 75.9% (e2), 75.8% (e3), 77.0% (w2) and 76.3% (w3), and the five seeds 76.0% to 77.7%, all below tolerance. 22 of 23 controls and 14 of 23 FTD patients have most epochs right. In three cohorts of the paper's size it was 61.7% to 78.8%.",common+[W,D,L],77.7),
o("lopo-adcn-ranking","partially_reproduced","Random forests 79.9%, decision trees 76.0%, SVM 71.1%, ANN 69.7%, kNN 67.8%, Naive Bayes 52.2%. The first two and the last two are the paper's, but random forests lead decision trees (by 4.0 points on the same pairs, standard error 1.5). The three expected values are within tolerance. Under the other readings, on six pairs, decision trees and random forests stay the first two of five classifiers. Over the seeds of the forest that were run on six pairs the lead holds. Naive Bayes is below always answering the larger class (54.4%).",common+[W,D,L,N,"The other readings were run on six pairs of held-out participants and without the ANN. The forest's other seeds were not run for this pair of groups in the final notebooks."],[79.9,52.2,67.8]),
o("lopo-ftdcn-ranking","partially_reproduced","Random forests 77.7%, SVM 75.7%, decision trees 69.9%, kNN 67.9%, ANN 65.5% (every second pair), Naive Bayes 62.6%. Random forests are first; decision trees are third and kNN is not last. Both expected values are within tolerance. The other four seeds of the forest give 76.0% to 77.7%, still above the SVM, which has no seed. With Cz-Pz as the 17th derivation (m2) the SVM leads with 76.6% against 76.2%, which would make the outcome not reproduced. The question for the authors is which 17 derivations were used.",
 [P,A,AS(M+" Fz-Cz is assumed because it is the first midline derivation of the double banana; nothing in the paper settles it."),E,W,D,L,N],[69.9,67.9],assumed=True),
o("lopo-adftd-low-accuracy","partially_reproduced","(i) fails, decision trees give 56.2% (62 to 84 needed) and random forests are first with 56.9%. (ii) holds, the mean over the six classifiers is 53.7% for AD/FTD, 69.5% for AD/CN and 69.9% for FTD/CN. (iii) fails, the SDs are 13.9 (decision trees), 14.1 (random forests), 21.2 (ANN), 6.6 (SVM), 8.8 (Naive Bayes) and 11.8 (kNN). Always answering the larger class gives 55.5%, so no classifier separates the groups. Under the other readings, on six pairs, decision trees reach at most 60.3%.",common+[W,D,L,N],56.2),
o("lopo-adftd-ftd-called-ad","partially_reproduced","Share of FTD epochs called AD, decision trees 63.4%, random forests 80.1%, ANN 61.3%, SVM 98.0%, Naive Bayes 3.8%, kNN 60.4%. Reading (a) holds for five of six. Reading (b) also holds for five of six (18, 20, 11 of 18, 23, 1 and 16 of 23 FTD participants). (c) fails for Naive Bayes only. The same four of the five classifiers run hold (a) under the other readings. AD epochs are 63.7% of the epochs here, which can add to the tendency, while the paper's groups had equal numbers of patients. The 10-fold sensitivity is above the specificity for all but Naive Bayes, as in Table 2 if AD is the positive class.",common+[W,D,L,N]),
o("table4-adcn-decision-trees","reproduced","Reading (a) gives sensitivity 77.7% and specificity 74.2%, reading (b) 76.7% and 74.3%, both within 10%. m2, e3 and w3 agree under reading (a). With e2 the sensitivity is 73.2%, below the 74.2% needed, which would make the outcome partially reproduced.",[P,A,M,AS(E+" e1 is adopted as the claims file's first reading, taken from the diagram of the processing the paper ran."),W,D,L],[77.7,74.2],assumed=True),
o("table4-ftdcn-random-forests","not_reproduced","Reading (a) gives sensitivity 61.6% and specificity 92.0%, reading (b) 60.2% and 92.3%, against 78.3 to 95.7 and 74.7 to 91.3. Neither value is within tolerance under any of the five seeds. With m2, e2, e3, w2 or w3 the specificity (90.1% to 90.8%) falls inside its range and the sensitivity (57.7% to 62.2%) does not, which would make the outcome partially reproduced. The missed FTD epochs are the main difference in every case.",[P,A,AS(M),AS(E+" e1 is adopted as the claims file's first reading, taken from the diagram of the processing the paper ran."),AS(W+" w1 is assumed as the sentence speaks of the random forest, and a depth limit is its usual setting."),D,L],[61.6,92.0],assumed=True),
o("table4-other-pairs","partially_reproduced","Random forests for AD/CN, sensitivity 78.2% and specificity 81.5%. Decision trees for FTD/CN, 57.6% and 81.4%. All but the sensitivity of decision trees for FTD are within 10%, in readings (a) and (b). Under the other readings, on six pairs, that sensitivity is 63.8% to 69.9%, still below the 74.0% needed, and both forest values stay in range.",common+[W,D,L],[78.2,81.5,57.6,81.4]),
o("kfold-mostly-above-90","partially_reproduced","29 of 54 scores are above 90% (9 accuracies, 10 sensitivities, 10 specificities), against 44 in Table 2. Decision trees 8 of 9, random forests 8, kNN 9, Naive Bayes 3, SVM 1, ANN 0. Without the ANN, on two folds, five seeds give 29 or 30 of 45. With e2 or e3 the count is 24 of 45, which would be not reproduced unless the ANN added three. On the dataset's own cleaned recordings, a variant that does not decide, 42 of 54 are above 90% in the first fold, so uncleaned artifacts explain most of the shortfall.",[P,A,M,AS(E+" e1 is adopted as the claims file's first reading, taken from the diagram of the processing the paper ran."),W,D,N,S10],assumed=True),
o("table2-kfold-accuracies","not_reproduced","Random forests 96.7%, 97.5% and 93.8%, within 10% of the paper. Naive Bayes 47.0%, 66.3% and 36.9%, all out of tolerance. Naive Bayes is last in every problem, but kNN is first in every problem (97.7%, 98.8%, 98.6%), and random forests are 1.05, 1.3 and 4.9 points behind, more than the 1 point allowed. In the first two folds the AD/CN gap is 0.5 to 1.4 points over five seeds, so under some seeds the order holds in one problem and the outcome would be partially reproduced. With e2 or e3 random forests are first in every problem, also partially reproduced.",[P,A,M,AS(E+" e1 is adopted as the claims file's first reading, taken from the diagram of the processing the paper ran."),W,D,N,S10],[96.7,97.5,93.8,47.0,66.3,36.9],assumed=True,seed_sensitive=True),
o("kfold-exceeds-lopo","partially_reproduced","10-fold accuracy is higher in 16 of 18 pairs of classifier and problem, with a mean difference of 16.5 points (paper 23.3, at least 11.7 needed). Naive Bayes is lower by 5.2 points for AD/CN and 9.5 for AD/FTD. For decision trees, random forests and kNN the difference is 16.8 to 42.3 points.",common+[W,D,L,N]),
o("knn-adcn-kfold-inflation","reproduced","k = 1 gives 97.7% with 10-fold and 67.8% (SD 14.2) with leave-one-patient-out. k = 3 gives 97.2% and 68.9%, k = 5 97.0% and 69.8%. With e2 or e3 the 10-fold accuracy is about 79% (two folds), out of tolerance, which would make the outcome partially reproduced.",[P,A,M,AS(E+" e1 is adopted as the claims file's first reading, taken from the diagram of the processing the paper ran."),"k = 1, Weka's default, is an assumption the claims file makes; k = 3 and 5 give the same outcome.",L,S10],[97.7,67.8],assumed=True)]
F=[
dict(kind="data_missing",severity="major",notebook=R,output="finding-paper-sample",statement="The 28 participants of the paper cannot be found in the dataset. No group of 6 men and 4 women among its 23 FTD participants has the age (67.5, SD 4.5) and MMSE (21.5, SD 1.83) of the paper's Table 1, and every control recording is shorter (12.5 to 17.0 min) than the paper's (20 to 23 min). Nothing in the metadata says which participants earlier papers used."),
dict(kind="data_missing",severity="major",notebook=R,output="finding-no-artifact-marks",statement="The recording device's automatic artifact marks, which the paper used to remove artifacts, are not in the raw files (the README says so), and most raw recordings exceed 1000 uV somewhere. The paper's cleaning cannot be repeated, and classifiers that scale by the range or variance of a feature do much worse on the raw files than on the cleaned ones in derivatives/."),
dict(kind="metadata_error",severity="minor",notebook=R,output="finding-readme",statement="The README gives 8.22 as the SD of the FTD group's MMSE. That is the SD of its age; the MMSE SD is 2.64. The recording lengths it gives are those of the cleaned files in derivatives/, not of the raw files (AD maximum 21.3 against 21.5 min, total 485.5 against 490.1 min)."),
dict(kind="metadata_error",severity="minor",notebook=R,output="finding-readme",statement="The README says the deposited montage uses Cz as the common reference. The files and sidecars give A1 and A2, and channel Cz is not flat, so Cz is not the reference of the deposited signals."),
dict(kind="metadata_error",severity="minor",notebook=R,output="finding-original-names",statement="In sub-083 the subject field inside the raw file is F6908 and the original file name is F6098_reduced.edf. One of the two is a typing error, and the files do not say which."),
dict(kind="metadata_insufficient",severity="minor",notebook=R,output="finding-original-names",statement="Every raw file was made from an original named *_reduced.edf. The README calls the raw recordings unprocessed and does not say what was reduced (length, channels or something else)."),
dict(kind="methods_unavailable",statement="Questions for the paper's authors. Which 17 derivations of the double banana were used (Section 2.2, paragraph 3)? Was the energy of a band the mean of the FFT amplitude, the mean of the FFT power, or the sum of squares of a band-pass filtered signal (Section 2.2, paragraph 2, and Figure 1)? Which Weka option is the maxFolds setting of the random forest (Section 4, paragraph 8)? How were the held-out patients paired, and in how many iterations (Section 3)? The outcomes of lopo-ftdcn-ranking, table4-adcn-decision-trees, table4-ftdcn-random-forests, kfold-mostly-above-90, table2-kfold-accuracies and knn-adcn-kfold-inflation depend on the first three. Assumed here were Fz-Cz with the 16 lateral derivations, mean amplitude, a maximum depth of 8, and one iteration per patient."),
dict(kind="methods_unavailable",statement="Questions for the paper's authors. What rule was used to remove electrode movement by visual inspection (Section 2.2, paragraph 1)? What were the settings of the SVM, ANN and kNN, including k (Section 2.3)? Which class was positive for AD/FTD in Table 2? Which participants of ds004504, if any, are the 28 of the paper?"),
dict(kind="paper_inconsistency",statement="The accuracy of kNN for FTD/CN with leave-one-patient-out is 67.30% in Table 3 and 69.7% in Section 4, paragraph 5. Section 3 describes training sets of nine AD and nine CN subjects, while Table 1 has eight CN subjects, which leaves seven.")]
rec=dict(schema_version=3,id="miltiadous-2021-01",datasets=[dict(archive="openneuro",id="ds004504",version="1.0.9",doi="10.18112/openneuro.ds004504.v1.0.9",relation="primary")],
paper="doi:10.3390/diagnostics11081437",date="@DATE",entry="miltiadous-2021",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-20"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/51933996508")),
inputs=[dict(what="The Weka 3.8.5 software, the version the paper names, and the libraries it loads (bounce, mtj, netlib-java, arpack_combined_all, java-cup-runtime). Software only, no data. Each jar is pinned by SHA-256 in wekafit.py.",source="https://repo1.maven.org/maven2/nz/ac/waikato/cms/weka/weka-stable/3.8.5/")],
outcomes=outs,findings=F)
s=yaml.safe_dump(rec,sort_keys=False,allow_unicode=True,width=110).replace("'@DATE'","2026-12-26")
open(sys.argv[1],"w").write(s)
PY
PY=/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
$PY $TMPDIR/w/rec.py attempts/miltiadous-2021-01.yaml; $PY tools/entry.py lock $E 2>&1 | tail -5; $PY tools/entry.py check $E 2>&1 | tail -20; tail -4 $E/entry.yaml
cat > $TMPDIR/w/smoke.py <<'E'
import sys,os; D=sys.argv[1]; sys.path.insert(0,D); import wekafit as w,numpy as np
w._confusion=lambda n,tr,te,s,_o=w._confusion:_o("NB" ,tr,te,s) if te.numInstances()<0 else np.random.default_rng(1).integers(50,200,(2,2)).astype(float)
w._array_confusion=lambda *a:np.random.default_rng(2).integers(50,200,(2,2))
sys.argv=["dev.py",D,D+"/"+sys.argv[2]]; __file__=os.environ["W"]+"/dev.py"; exec(open(__file__).read())
E
cd $TMPDIR/w; export W=$PWD; for n in reproduce readings epoch_length; do (v/bin/python smoke.py $OLDPWD/$E ${n}_miltiadous_2021.ipynb > smoke_$n.log 2>&1; echo "$n exit $?"; grep -A12 Traceback smoke_$n.log | tail -12); done; grep -A8 "no-artifact" smoke_reproduce.log; date -u; grep -n "max-minutes\|\"--timeout\|default=" $OLDPWD/tools/entry.py | tail -8
```

```
wrote miltiadous-2021/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
- id: openneuro:ds004504/1.0.9
  relation: uses_data
- id: doi:10.3390/diagnostics11081437
  relation: reproduces
reproduce exit 0
readings exit 0
epoch_length exit 0
##### ['finding-no-artifact-marks']
raw recordings with any event or mark: 0 of 88
raw recordings that exceed 1000 uV somewhere: 67 ; largest value (uV): 6400
['Automatic annotations of the Nihon Kohden EEG device marking artifacts (muscle activity, blinking, swallowing) have not been included for language compatibility purposes']
[0 s]
##### ['sanity']
WARNING: core mtj jar files are not available as resources to this classloader (jdk.internal.loader.ClassLoaders$AppClassLoader@6659c656)
perceptron, 5 passes, float64: largest difference in probability from Weka 2.2e-11 over 437 epochs
perceptron, 5 passes, float32: largest difference in probability from Weka 3.2e-03 over 437 epochs
Sat Dec 26 13:03:28 UTC 2026
29:that takes longer than --max-minutes fails, even if it ran without error.
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
PY=/opt/hostedtoolcache/Python/3.13.18/x64/bin/python; E=entries/miltiadous-2021; cd $TMPDIR/w && $PY - <<'E'
def sub(fn,prs):
    s=open(fn).read()
    for a,b in prs:
        assert a in s,(fn,a[:70]); s=s.replace(a,b)
    open(fn,"w").write(s)
sub("text.py",[
("Miltiadous A, Tzimourta KD, Giannakeas N, et al. (2021)","Miltiadous A, et al. (2021)"),
("would take 1044, 828 and 667 iterations","would take 1044, 667 and 828 iterations (AD/CN, FTD/CN, AD/FTD)"),
("The derivation (m2) and the energy measure change decision trees and random forests by a few points at most, except decision trees for AD/CN, which gain 10 points with e3 on these six pairs (2.6 on all pairs, below).","The derivation (m2) and the energy measure change random forests by at most about 3 points on these six pairs. Decision trees move more, by up to 10 points for AD/CN with e3 (2.6 on all pairs, below) and 7 for AD/FTD."),
("each accuracy moves by at most 2 points","each accuracy moves by about 2 points or less"),
("where it is worse than chance in both validations","where it does worse than answering the larger class in both validations"),
("(65.5 against 64.9 and 83.1 against 82.6)","(65.54 against 64.95 and 83.07 against 82.55)"),
("the specificity comes to 90.1% to 90.8%","the specificity comes to 90.1% to 91.1%"),
("A result from 28 people therefore depends heavily on who they are, by more than the SD of 5.8 or 7.1 that the paper gives.","A result from 28 people therefore depends heavily on who they are."),
("so the order of the first two depends on the derivation.\"","so the order of the first two depends on the derivation. For AD/CN the forest stays ahead of decision trees (76.1% on the same six pairs) under all five seeds, at 81.4% to 82.0%.\""),
])
sub("rec.py",[
("Over the seeds of the forest that were run on six pairs the lead holds.","On six pairs the forest gives 81.4% to 82.0% over five seeds, against 76.1% for decision trees, which do not depend on the seed."),
(" The forest's other seeds were not run for this pair of groups in the final notebooks.",""),
("were run on six pairs of held-out participants and without the ANN.","and seeds were run on six pairs of held-out participants and without the ANN."),
("(90.1% to 90.8%)","(90.1% to 91.1%)"),
("(b) 64.9% with 5 s and 65.5% with 10 s. (c) 82.6% with 5 s and 83.1% with 10 s.","(b) 64.95% with 5 s and 65.54% with 10 s. (c) 82.55% with 5 s and 83.07% with 10 s."),
])
s=open("nb2.py").read()
i=s.index('t = table("FTD/CN", feats, montage="m2")\nsvm')
s=s[:i]+'''t = table("AD/CN", feats)
others = [seed(RANK["AD/CN"], k) for k in range(5)]
got = wf.lopo(t, ["RF"], wf.spread(wf.pairs_p2(t), 6), {"RF": others})
print("\\\\nrandom forests, AD/CN, six pairs, five seeds:", [round(float(wf.summary(got["RF", x])["mean"]), 1) for x in others],
      "; decision trees on the same pairs:", round(float(wf.summary(on_six("AD/CN", main["AD/CN", "J48"]))["mean"]), 1))
'''+s[i:]
open("nb2.py","w").write(s)
E
R=$OLDPWD; $PY text.py; v/bin/python nb2.py $R/$E text.json; v/bin/python nb1.py $R/$E/reproduce_miltiadous_2021.ipynb text.json; $PY rec.py $R/attempts/miltiadous-2021-01.yaml; rm -rf $R/$E/__pycache__
W=$PWD v/bin/python smoke.py $R/$E readings_miltiadous_2021.ipynb > s.log 2>&1; echo smoke $?; rm -rf $R/$E/__pycache__; cd $R; date -u; $PY tools/entry.py all $E 2>&1 | tail -30; date -u
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Dangerous rm operation detected in `rm -rf $R/$E/__pycache__`. The target '$R/$E/__pycache__' is a shell variable expansion: when $R or $E is unset or empty it becomes `/`, `/*` or a top-level path. This requires explicit approval and cannot be auto-allowed by permission rules.

This check does not fire on a target that cannot expand to the filesystem root: rewrite it as `"${R:?}"/"${E:?}"/__pycache__`, which makes the shell stop with an error instead of running rm when $R or $E is unset or empty, or use a literal absolute path. Dangerous rm operation on possibly-empty variable path: $R/$E/__pycache__ in `rm -rf $R/$E/__pycache__` (rewrite it as "${R:?}"/"${E:?}"/__pycache__ or use a literal path)
```

**Agent calls Bash**

```bash
export PYTHONDONTWRITEBYTECODE=1; PY=/opt/hostedtoolcache/Python/3.13.18/x64/bin/python; R= E=entries/miltiadous-2021; cd $TMPDIR/w && $PY - <<'E'
def sub(fn,prs):
    s=open(fn).read()
    for a,b in prs:
        assert a in s,(fn,a[:70]); s=s.replace(a,b)
    open(fn,"w").write(s)
sub("text.py",[
("Miltiadous A, Tzimourta KD, Giannakeas N, et al. (2021)","Miltiadous A, et al. (2021)"),
("would take 1044, 828 and 667 iterations","would take 1044, 667 and 828 iterations (AD/CN, FTD/CN, AD/FTD)"),
("The derivation (m2) and the energy measure change decision trees and random forests by a few points at most, except decision trees for AD/CN, which gain 10 points with e3 on these six pairs (2.6 on all pairs, below).","The derivation (m2) and the energy measure change random forests by at most about 3 points on these six pairs. Decision trees move more, by up to 10 points for AD/CN with e3 (2.6 on all pairs, below) and 7 for AD/FTD."),
("each accuracy moves by at most 2 points","each accuracy moves by about 2 points or less"),
("where it is worse than chance in both validations","where it does worse than answering the larger class in both validations"),
("(65.5 against 64.9 and 83.1 against 82.6)","(65.54 against 64.95 and 83.07 against 82.55)"),
("the specificity comes to 90.1% to 90.8%","the specificity comes to 90.1% to 91.1%"),
("A result from 28 people therefore depends heavily on who they are, by more than the SD of 5.8 or 7.1 that the paper gives.","A result from 28 people therefore depends heavily on who they are."),
("so the order of the first two depends on the derivation.\"","so the order of the first two depends on the derivation. For AD/CN the forest stays ahead of decision trees (76.1% on the same six pairs) under all five seeds, at 81.4% to 82.0%.\""),
])
sub("rec.py",[
("Over the seeds of the forest that were run on six pairs the lead holds.","On six pairs the forest gives 81.4% to 82.0% over five seeds, against 76.1% for decision trees, which do not depend on the seed."),
(" The forest's other seeds were not run for this pair of groups in the final notebooks.",""),
("were run on six pairs of held-out participants and without the ANN.","and seeds were run on six pairs of held-out participants and without the ANN."),
("(90.1% to 90.8%)","(90.1% to 91.1%)"),
("(b) 64.9% with 5 s and 65.5% with 10 s. (c) 82.6% with 5 s and 83.1% with 10 s.","(b) 64.95% with 5 s and 65.54% with 10 s. (c) 82.55% with 5 s and 83.07% with 10 s."),
])
s=open("nb2.py").read()
i=s.index('t = table("FTD/CN", feats, montage="m2")\nsvm')
s=s[:i]+'''t = table("AD/CN", feats)
others = [seed(RANK["AD/CN"], k) for k in range(5)]
got = wf.lopo(t, ["RF"], wf.spread(wf.pairs_p2(t), 6), {"RF": others})
print("\\\\nrandom forests, AD/CN, six pairs, five seeds:", [round(float(wf.summary(got["RF", x])["mean"]), 1) for x in others],
      "; decision trees on the same pairs:", round(float(wf.summary(on_six("AD/CN", main["AD/CN", "J48"]))["mean"]), 1))
'''+s[i:]
open("nb2.py","w").write(s)
E
$PY text.py && v/bin/python nb2.py $R/$E text.json && v/bin/python nb1.py $R/$E/reproduce_miltiadous_2021.ipynb text.json && $PY rec.py $R/attempts/miltiadous-2021-01.yaml
W=$PWD v/bin/python smoke.py $R/$E readings_miltiadous_2021.ipynb > s.log 2>&1; echo smoke $?; cd $R; $PY tools/entry.py check $E | tail -3; grep -n "seeds were run\|other readings and" attempts/miltiadous-2021-01.yaml | head; git status --short entries attempts; date -u
```

```
smoke 0
0 error(s)
161:  - The other readings and seeds were run on six pairs of held-out participants and without the ANN.
?? attempts/miltiadous-2021-01.yaml
?? entries/miltiadous-2021/
Sat Dec 26 13:04:49 UTC 2026
```

**Agent**

The corrections are in and the check passes. Now the clean run. Its fits all have to run to give reliable numbers, and they already use all four cores.

**Agent calls Bash**

```bash
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python tools/entry.py all entries/miltiadous-2021 2>&1 | tail -30; date -u; ls -la executed/miltiadous-2021
```

```
Installed kernelspec registry-miltiadous-2021 in executed/miltiadous-2021/.venv/share/jupyter/kernels/registry-miltiadous-2021
0 error(s)
pass  reproduce_miltiadous_2021.ipynb  (1678 s)
pass  readings_miltiadous_2021.ipynb  (2775 s)
pass  epoch_length_miltiadous_2021.ipynb  (1217 s)
Sat Dec 26 14:39:40 UTC 2026
total 216
drwxr-xr-x 3 runner runner   4096 Dec 26 14:39 .
drwxr-xr-x 3 runner runner   4096 Dec 26 13:05 ..
-rw-r--r-- 1 runner runner    675 Dec 26 14:39 .clean-run.json
drwxr-xr-x 5 runner runner   4096 Dec 26 13:05 .venv
-rw-r--r-- 1 runner runner  14511 Dec 26 14:39 epoch_length_miltiadous_2021.ipynb
-rw-r--r-- 1 runner runner  34886 Dec 26 14:19 readings_miltiadous_2021.ipynb
-rw-r--r-- 1 runner runner 146870 Dec 26 13:33 reproduce_miltiadous_2021.ipynb
-rw-r--r-- 1 runner runner    403 Dec 26 14:39 result.json
```

**Agent**

All three passed: 28, 46 and 20 min. I build the handover package and compare the executed outputs with what I wrote.

**Agent calls Bash**

```bash
cd  PY=/opt/hostedtoolcache/Python/3.13.18/x64/bin/python; $PY tools/entry.py handover entries/miltiadous-2021 2>&1 | tail -5
cat > $TMPDIR/w/show.py <<'E'
import nbformat,sys
for f in ("reproduce","readings","epoch_length"):
    print("=========",f)
    for c in nbformat.read(f"executed/miltiadous-2021/{f}_miltiadous_2021.ipynb",4).cells:
        if c.cell_type!="code": continue
        t="".join(o.get("text","") if o.output_type=="stream" else "" for o in c.outputs)
        print("##",c.metadata.get("tags")); print("\n".join(l[:230] for l in t.splitlines() if "WARNING" not in l and "{'sub-001'" not in l))
E
$PY $TMPDIR/w/show.py > $TMPDIR/w/exec.txt; sed -n '/^AD\/CN: 65/,/^Range of all/p' $TMPDIR/w/exec.txt | head -34; grep -A14 "lopo-ftdcn-ranking\|table2-kfold\|kfold-mostly" $TMPDIR/w/exec.txt | head -60; sed -n '/= readings/,$p' $TMPDIR/w/exec.txt; date -u
```

```
wrote executed/miltiadous-2021/handover
AD/CN: 65 participants, 21434 epochs, 36 iterations in 285 s; ANN 18 iterations in 230 s
FTD/CN: 52 participants, 16394 epochs, 23 iterations in 130 s; ANN 12 iterations in 112 s
AD/FTD: 59 participants, 18374 epochs, 36 iterations in 307 s; ANN 18 iterations in 200 s

AD/CN, leave one patient out (p2), % of epochs; AD positive
        n  mean    sd  paper  paper_sd   min   max  sens_a  spec_a  sens_b  spec_b  larger
J48  36.0  76.0  16.4   78.5       5.8  34.1  97.0    77.7    74.2    76.7    74.3    54.4
RF   36.0  79.9  19.6   77.1       7.1  12.0  99.6    78.2    81.5    77.3    81.7    54.4
ANN  18.0  69.7  21.7   73.0       9.4  26.4  98.0    73.4    66.9    72.0    67.2    55.0
SVM  36.0  71.1  23.6   68.0      11.1   9.6  98.7    81.4    60.0    82.5    60.4    54.4
NB   36.0  52.2   6.7   63.0      14.0  34.9  72.9     5.2    96.6     5.2    96.5    54.4
kNN  36.0  67.8  14.2   60.0      11.3  34.6  94.2    65.6    70.2    64.0    70.6    54.4

FTD/CN, leave one patient out (p2), % of epochs; FTD positive
        n  mean    sd  paper  paper_sd   min   max  sens_a  spec_a  sens_b  spec_b  larger
J48  23.0  69.9  16.6   79.6      11.2  29.7  96.4    57.6    81.4    56.7    81.7    55.4
RF   23.0  77.7  21.6   86.3       7.1   8.7  99.7    61.6    92.0    60.2    92.3    55.4
ANN  12.0  65.5  24.9   69.2      14.1   8.6  99.4    61.6    67.8    61.1    68.0    55.2
SVM  23.0  75.7  19.6   75.0      12.6  31.9  98.7    64.8    85.8    62.9    85.9    55.4
[... 258 more lines not kept]
```

**Agent**

Every executed number matches the text and the record. Last look at the final state:

**Agent calls Bash**

```bash
cd  PY=/opt/hostedtoolcache/Python/3.13.18/x64/bin/python; $PY tools/entry.py all entries/miltiadous-2021 | tail -5; git status --short --untracked-files=all entries attempts claims questions; git check-ignore -v entries/miltiadous-2021/__pycache__ executed; ls executed/miltiadous-2021/handover; grep -c "—" entries/miltiadous-2021/* attempts/miltiadous-2021-01.yaml; grep -n -i -w "rather" entries/miltiadous-2021/*.{md,py,ipynb} attempts/miltiadous-2021-01.yaml; $PY -c "
import yaml,collections;r=yaml.safe_load(open('attempts/miltiadous-2021-01.yaml'));print(collections.Counter(o['outcome'] for o in r['outcomes']),len(r['findings']),r['date'])"; date -u
```

```
0 error(s)
pass  reproduce_miltiadous_2021.ipynb  (1678 s, reused)
pass  readings_miltiadous_2021.ipynb  (2775 s, reused)
pass  epoch_length_miltiadous_2021.ipynb  (1217 s, reused)
reused the executed copies of 2026-12-26 14:39 UTC: nothing the run reads has changed since (hash 8ea42778f04e). Nothing was executed and no environment was built; --fresh runs it again.
?? attempts/miltiadous-2021-01.yaml
?? entries/miltiadous-2021/README.md
?? entries/miltiadous-2021/ahepa.py
?? entries/miltiadous-2021/entry.yaml
?? entries/miltiadous-2021/epoch_length_miltiadous_2021.ipynb
?? entries/miltiadous-2021/readings_miltiadous_2021.ipynb
?? entries/miltiadous-2021/reproduce_miltiadous_2021.ipynb
?? entries/miltiadous-2021/requirements.in
?? entries/miltiadous-2021/requirements.lock.txt
?? entries/miltiadous-2021/wekafit.py
.gitignore:1:__pycache__/	entries/miltiadous-2021/__pycache__
.gitignore:6:executed/	executed
ahepa.py
epoch_length_miltiadous_2021.ipynb
miltiadous-2021.yaml
[... 17 more lines not kept]
```

**Agent**

The attempt on miltiadous-2021 is finished: of 15 claims, 3 are reproduced, 9 partially reproduced, 2 not reproduced and 1 blocked. The entry's check passes with 0 errors, all three notebooks ran from a clean environment, and the handover package is built. I did not verify my own work, and nothing is committed.

## 1. Outcomes

The paper's 28 participants cannot be identified in the dataset. Every accuracy below tests the method on all 88 people it holds (36 AD, 23 FTD, 29 controls). "LOPO" is leave one patient of each class out.

| Claim | Outcome | Measured (paper) |
|---|---|---|
| `table1-cohort` | blocked, `data_missing` | no FTD group matches Table 1 |
| `epoch-length-5s` | partially reproduced | 5 s best for one of the two proposed results |
| `lopo-adcn-decision-trees` | reproduced | 76.0% (78.5) |
| `lopo-ftdcn-random-forests` | partially reproduced | 77.7% (86.3, at least 79.2 needed) |
| `lopo-adcn-ranking` | partially reproduced | forests first, trees second |
| `lopo-ftdcn-ranking` | partially reproduced, assumed | forests, SVM, then trees |
| `lopo-adftd-low-accuracy` | partially reproduced | trees 56.2% (73) |
| `lopo-adftd-ftd-called-ad` | partially reproduced | five of six classifiers |
| `table4-adcn-decision-trees` | reproduced, assumed | 77.7 / 74.2 (82.4 / 74) |
| `table4-ftdcn-random-forests` | not reproduced, assumed | 61.6 / 92.0 (87 / 83) |
| `table4-other-pairs` | partially reproduced | three of four values |
| `kfold-mostly-above-90` | partially reproduced, assumed | 29 of 54 (44) |
| `table2-kfold-accuracies` | not reproduced, assumed, seed sensitive | kNN first, not forests |
| `kfold-exceeds-lopo` | partially reproduced | 16 of 18 higher, mean gap 16.5 points (23.3) |
| `knn-adcn-kfold-inflation` | reproduced, assumed | 97.7% and 67.8% (96 and 60) |

"Assumed" means another reading of a detail the paper leaves open would change the outcome.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Paper's sample (major):** none of the 378,378 possible FTD groups with the paper's sexes has its ages and MMSE scores. No control recording exceeds 17.0 min, against 20 to 23 min in the paper.
- **Artifact marks (major):** the device's artifact marks are not in the raw files, so the paper's cleaning cannot be repeated. On the dataset's own cleaned files, 42 of 54 ten-fold scores exceed 90% (one fold), so artifacts explain most of that shortfall.
- **Minor problems:**
  - The README gives a wrong MMSE SD for FTD.
  - The README's recording lengths are those of the cleaned files.
  - The README names Cz as the reference, which the files contradict.
  - `sub-083` carries two different original identifiers.
  - Every file comes from a `*_reduced.edf`, and what was reduced is not explained.

**Assumptions that decide an outcome**
- The 17th derivation is Fz-Cz.
- Band energy is the mean FFT amplitude.
- "maxFolds = 8" is the forest's maximum depth.

**Questions for the paper's authors**
- Which 17 derivations were used, how was band energy computed, and what was the maxFolds option?
- How were held-out patients paired, and by what rule were artifacts removed?
- What were the SVM, ANN and kNN settings, and which class was positive for AD/FTD?
- Which `ds004504` participants, if any, are the 28?

I asked a reader nothing.

## 3. Protocol points

1. **Different participants:** the protocol does not say what to do when a dataset holds the same kind of data from other people. I tested the method on all 88 and recorded it as a deviation; only the cohort claim is blocked.
2. **First reading not affordable:** holding out every pair needs about 2,539 iterations, over 5 hours. I used one iteration per patient, and ran every pair on one cohort of the paper's size.
3. **Seeds and readings against the time limit:** the full set does not fit, so many ran on six pairs or two folds. The ANN ran under one seed, on half the pairs and three of ten folds. The record states each case.
4. **No rule for "partially reproduced":** the random forest claim's criterion gives only a tolerance. I used the protocol's general definition, "present but weaker".
5. **Conflicting readings:** choosing one as an assumption is weakly supported for the 17th derivation. I kept the claims file's first reading and flagged the outcome.
6. **Software from outside the package index:** the protocol does not cover it. Weka 3.8.5 comes from Maven Central, pinned by checksum and listed under `inputs`.
7. **`relation: primary`:** the dataset's README cites a 2023 data descriptor and calls another paper its first study. I kept the listed value, but it deserves a review.
8. **Seeds above Java's integer range:** Weka cannot take them, so I dropped the top bit.

## 4. Runtime and failures

- **Runtime:** the notebooks took 28, 46 and 20 min. `entry.yaml` lists 30, 42 and 22 as estimates; I left them because an edit would force a full re-run.
- **Weka 3.9.7:** the version bundled in the Python package fails on J48 with reduced error pruning, so I used 3.8.5.
- **Perceptron:** Weka's own takes about 20 min per fit. I used a compiled port that matches it to about 1e-11 in double precision; the runs use single precision.
- **Failed edit:** one of my edits did not apply, so a development run used the older notebook. I fixed it and ran the missing parts.
- **Denied command:** one command was refused because it deleted a cache folder. I went on without deleting it; the folder is ignored by git.

## End of run

47 turns, 250 minutes, $10.06 at API prices, result: success.
