# burleigh-2023 · author · run 53157263430

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls docs docs/* paper entries entries/fouke-2025 attempts; wc docs/*.md README.md claims/burleigh-2023.yaml paper/*; nproc; free -g|head -2
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/burleigh-2023.yaml
```

```
<persisted-output>
Output too large (69.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e501362c-3f6a-4328-9604-18933899f632/tool-results/bbtfv7lej.txt

Preview (first 2KB):
# Claims for burleigh-2023, "Fear in the mind's eye: the neural correlates of differential fear
# acquisition to imagined conditioned stimuli", Social Cognitive and Affective Neuroscience,
# doi:10.1093/scan/nsac063, on OpenNeuro ds004393.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The article as served by PubMed Central (PMC10036874, JATS flattened to text), in full,
# with Tables 1 to 3 and the figure legends, and its supplement (scan-22-022-File013.docx), in full,
# including the tables and the map it holds as images. No PDF was supplied and the main figures were
# not seen, so nothing below is read from Figures 1 to 8. The text mentions two supplementary files;
# one was supplied, and it holds every supplementary section the text cites. Every quote is from the
# article. The p-values of the order, vividness, full-sample and "other pairs" claims are from the
# supplement, mostly from tables that are images, so the checker cannot find them in the text; they
# were read from the images.
#
# Code read. None. The paper links no analysis code. The dataset, its page and its files were not opened.
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (52.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e501362c-3f6a-4328-9604-18933899f632/tool-results/bdklpznq3.txt

Preview (first 2KB):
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
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 420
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
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/burleigh-2023.yaml",
 "limit": 420
}
```

```
1	# Claims for burleigh-2023, "Fear in the mind's eye: the neural correlates of differential fear
2	# acquisition to imagined conditioned stimuli", Social Cognitive and Affective Neuroscience,
3	# doi:10.1093/scan/nsac063, on OpenNeuro ds004393.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The article as served by PubMed Central (PMC10036874, JATS flattened to text), in full,
8	# with Tables 1 to 3 and the figure legends, and its supplement (scan-22-022-File013.docx), in full,
9	# including the tables and the map it holds as images. No PDF was supplied and the main figures were
10	# not seen, so nothing below is read from Figures 1 to 8. The text mentions two supplementary files;
11	# one was supplied, and it holds every supplementary section the text cites. Every quote is from the
12	# article. The p-values of the order, vividness, full-sample and "other pairs" claims are from the
13	# supplement, mostly from tables that are images, so the checker cannot find them in the text; they
14	# were read from the images.
15	#
16	# Code read. None. The paper links no analysis code. The dataset, its page and its files were not opened.
17	#
18	# Data the paper used, as it reports them. 31 healthy adults (17 females, 18 to 33 years). All 31 are
19	# in the imaging analyses. 27 are in the self-report and SCR analyses: two non-responders (no
20	# detectable response after a shock) and two with excessive noise in the SCR are left out. Each person
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 420,
 "limit": 420
}
```

```
420	- **Say how much the seed matters.** A result that depends on random draws (a
421	  shuffle or permutation test, a bootstrap, a random split, a random start)
422	  is computed under the claim's seed and under four more: the seed plus 1000,
423	  2000, 3000 and 4000. Give the range of the measured value over the five in
424	  the notes. The outcome is the one under the claim's own seed: the criterion
425	  is applied as it is written. When the five do not all give that outcome,
426	  set `seed_sensitive: true` on the outcome (step 5).
427	- **Set an L2 size when you fix OpenBLAS's processor type.** Some entries set
428	  `OPENBLAS_CORETYPE="Haswell"`, so that every machine rounds the same way.
429	  With OpenBLAS 0.3.34, which numpy 2.5.2 to 2.6.0 include, that setting
430	  alone can crash on AMD Zen 4 and 5 processors, and GitHub sometimes assigns
431	  one. The run then ends in a segmentation fault or a `BrokenProcessPool`
432	  error. Set `OPENBLAS_L2_SIZE="2048"` as well, before numpy is imported, and
433	  leave the processor type as it is. The L2 size has no effect on other
434	  processors. The bug is OpenMathLib/OpenBLAS#6021.
435	- **Put loading and reusable measures in a helper module**, so later notebooks
436	  on the dataset can import it. Say in its docstring where a parameter comes
437	  from: the claim's criterion (which cites the paper or its code), the
438	  passage of the paper it was taken from (author, step 1.6), an assumption
439	  (say what and why), or a standard choice for a detail that cannot change a
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/burleigh-2023.yaml",
 "offset": 420
}
```

```
420	- id: scr-percept-by-phase
421	  statement: The SCR shows an interaction of percept modality and phase, with larger responses for the modality that
422	    is conditioned in the phase.
423	  source: Results, SCR data, paragraph 1; Supplementary Tables S7 and S8
424	  quote: an interaction between percept modality and phase, F (1, 26) = 8.93, P = 0.006
425	  statistics:
426	  - {test: 2 x 2 x 2 repeated measures ANOVA, statistic: "F(1, 26) = 8.93", p: 0.006, n: 27 participants}
427	  criterion: Method S. Reproduced when the interaction has p < 0.05 and imagining minus viewing is larger in the
428	    imagery phase than in the visual phase (the direction is from Table S7). Readings as in
429	    scr-three-way-interaction.
430	- id: scr-cs-main-effect
431	  statement: The SCR is larger for the CS+ than for the CS- overall.
432	  source: Results, SCR data, paragraph 1; Supplementary Table S8
433	  quote: Finally, there was a main effect of CS type, F (1, 26) = 14.68, P < 0.001
434	  statistics:
435	  - {test: 2 x 2 x 2 repeated measures ANOVA, statistic: "F(1, 26) = 14.68", p: 0.001, p_relation: "<", n: 27 participants}
436	  criterion: Method S. Reproduced when the main effect of CS type has p < 0.05 with CS+ above CS-. Readings as in
437	    scr-three-way-interaction. The effects the text calls not significant (percept, phase, CS by percept, CS by
438	    phase) are reported with it.
439	- id: scr-imagery-acquisition
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; ls paper entries/fouke-2025; wc paper/* entries/fouke-2025/* claims/fouke-2025.yaml attempts/fouke-2025-01.yaml README.md docs/design.md; ls papers questions | grep -i burl; ls papers/*/ | grep burl; nproc; free -g
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 835,1000p docs/protocol.md; cat README.md | head -160
```

```
assumption; that
   a detail the paper leaves open, where it could change the outcome, was
   run under every reading the paper allows; that each assumption is
   stated and reasonable, given the paper, the
   methods it cites, the code it links and the field's practice (an
   unreasonable one is a problem that affects a conclusion, and the author
   revises it); that selection, conditions and analysis windows follow the
   claims file; units; leakage between training and test data; the statistics; anything assumed and never
   checked. Test helper functions on synthetic inputs where that is cheap.
3. For each tested claim, decide your own outcome from the notebook's outputs.
4. For each blocked claim, check the archive itself (its file list and
   metadata), not the notebook, and say whether any part could be tested.
5. Report: your outcome and reason for each claim; a list of problems, each
   marked as affecting a conclusion or not; and what you could not check and
   what output would have let you.

### Round 2: with the author's conclusions

1. Say whether you agree with each stated outcome, and whether each
   assumption an outcome rests on (`assumed`) is stated and reasonable.
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | cut -c1-6000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; echo $TMPDIR; cat > ls.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds004393", tag: "1.0.4") { description { Name ReferencesAndLinks HowToAcknowledge } files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r));json.dump(d,open("files.json","w"))
s=d["data"]["snapshot"];print(s["description"]);f=s["files"];print(len(f),sum(x["size"]or 0 for x in f)/1e9)
import re,collections
c=collections.defaultdict(list)
for x in f: c[re.sub(r"\d+","#",x["filename"])].append(x["size"])
for k,v in c.items(): print(len(v),k,min(v),max(v))
E
python3 ls.py
```

```
/tmp/claude-1001
{'Name': "Fear in the mind's eye: the neural correlates of differential fear acquisision to imagined conditioned stimuli", 'ReferencesAndLinks': None, 'HowToAcknowledge': 'tbd'}
2660 12.160463384
1 CHANGES 236 236
1 README 576 576
1 dataset_description.json 537 537
1 .gitattributes 385 385
1 participants.tsv 2888 2888
192 sub-#/func/sub-#_task-ImAcq_acq-hab_run-#_bold.json 776 861
192 sub-#/func/sub-#_task-ImAcq_acq-hab_run-#_bold.nii.gz 11289933 13314701
192 sub-#/func/sub-#_task-ImAcq_acq-task_run-#_bold.json 779 864
192 sub-#/func/sub-#_task-ImAcq_acq-task_run-#_bold.nii.gz 16117599 19933685
192 sub-#/func/sub-#_task-ImAcq_run-#_events.tsv 147 211
192 sub-#/func/sub-#_task-VisAcq_acq-hab_run-#_bold.json 777 862
192 sub-#/func/sub-#_task-VisAcq_acq-hab_run-#_bold.nii.gz 11111842 13503306
192 sub-#/func/sub-#_task-VisAcq_acq-task_run-#_bold.json 780 865
192 sub-#/func/sub-#_task-VisAcq_acq-task_run-#_bold.nii.gz 16416981 19904644
192 sub-#/func/sub-#_task-VisAcq_run-#_events.tsv 147 211
32 sub-#/anat/sub-#_T#w.json 778 831
32 sub-#/anat/sub-#_T#w.nii.gz 84520 8094652
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > m.py <<'E'
import json,urllib.request
f={x["filename"]:x for x in json.load(open("files.json"))["data"]["snapshot"]["files"]}
def g(n): return urllib.request.urlopen(f[n]["urls"][0]).read()
for n in ["README","CHANGES","dataset_description.json","participants.tsv"]: print("==",n);print(g(n).decode())
for n in sorted(f):
    if n.startswith("sub-01/") and (n.endswith("events.tsv") or "physio.json" in n or n.endswith("bold.json") or n.endswith("T1w.json")) and ("run-1" in n or "run-01" in n or "anat" in n or n.endswith("events.tsv")): print("==",n,f[n]["urls"][0]);print(g(n).decode())
E
python3 m.py
```

**Agent calls Bash**

```bash
sed -n 25,330p paper/*.txt | grep -v '^$' | cut -c1-3500 | head -c 28000
```

```
== README
In the behaviour logs the trial types are numeric. The following code was used. 

For session 1 runs:
trial_type: 1=csp shock; 2=csp view; 3=csp imagine; 4=csm view; 5=csm imagine
shock: 1 = on; 2 = off
Orientation: orientation of the gabor being viewed OR imagined

Sub-27 was not included in analyses due to technical issues with shock

3 dummy volumes should be removed at the start of each event file

This dataset is made available under the Public Domain Dedication and License 
v1.0, whose full text can be found at 
http://www.opendatacommons.org/licenses/pddl/1.0/. 

== CHANGES
1.0.4 2023-01-17
  - participant ages
  - rename to bids
[... 311 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

Result: no output.

**Agent calls Bash**

```bash
grep -n -i -E "greening|data avail|openneuro|neurovault|osf" paper/*.txt | cut -c1-500 | tail -30; grep -n "Tables\? 1\|^Table\||" paper/*.txt | head -60 | cut -c1-400; cd $TMPDIR/w; python3 - <<'E'
import zipfile,re
import glob
z=zipfile.ZipFile(glob.glob("paper/*.docx")[0]);t=z.read("word/document.xml").decode()
t=re.sub(r"</w:p>","\n",t);t=re.sub(r"<[^>]+>","",t);t=re.sub(r"\n\s*\n+","\n",t);print(t[:16000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 330,620p paper/*.txt | head -5; grep -n "^## " paper/*.txt | tail -30; cd entries/fouke-2025; cat entry.yaml requirements.in README.md; cat ../../papers/datasets/burleigh-2023.yaml; ls ../../questions | head; which uv python3; python3 -c "import nibabel, scipy" ; for u in https://templateflow.s3.amazonaws.com/ https://neurovault.org/api/collections/?format=json https://www.nature.com https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym; do curl -s -o /dev/null -m 20 -w "%{http_code} $u\n" "$u"; done
```

Result: not kept, because it reads the paper's text.

**Agent**

Checking in parallel: a working environment, whether the Greening et al. (2022) map is public, and how v1.0.0 (the version the paper cites) differs from v1.0.4.

**Agent calls Bash**

```bash
cd $TMPDIR/w && uv venv -q --python 3.13 v && uv pip install -q --python v/bin/python numpy scipy pandas nibabel matplotlib fsspec aiohttp requests scikit-learn statsmodels numba nbformat pyyaml jsonschema 2>&1 | tail -3; v/bin/python -c "import numba,nibabel,sklearn,numpy;print(numpy.__version__,numba.__version__)"
```

**Agent calls WebSearch**

```json
{
 "query": "Greening 2022 \"Mental imagery can generate and regulate acquired differential fear conditioned reactivity\" data availability OpenNeuro NeuroVault right anterior insula map"
}
```

**Agent calls Bash**

```bash
cd $TMPDIR/w && cat > v0.py <<'E'
import json,urllib.request
q='{ snapshot(datasetId: "ds004393", tag: "1.0.0") { files(recursive: true) { filename size annexed id urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
a={x["filename"]:x["id"] for x in json.load(urllib.request.urlopen(r,timeout=100))["data"]["snapshot"]["files"]}
b={x["filename"]:x["id"] for x in json.load(open("files.json"))["data"]["snapshot"]["files"]}
print(len(a),len(b)); print("only old",[k for k in a if k not in b][:12],sum(k not in b for k in a)); print("only new",[k for k in b if k not in a][:12],sum(k not in a for k in b))
sa=set(a.values());print("changed same name",[k for k in a if k in b and a[k]!=b[k]][:20],sum(k in b and a[k]!=b[k] for k in a)); print("new content ids",[k for k in b if b[k] not in sa][:20])
E
python3 v0.py
for q in "greening" "fear+imagery" "mental+imagery+fear"; do curl -s -m 20 "https://neurovault.org/api/collections/?format=json&limit=20&name=$q" | head -c 600; echo; done
```

```
2.5.5 0.68.1
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s -m 30 "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Mental%20imagery%20can%20generate%20and%20regulate%20acquired%20differential%20fear%20conditioned%20reactivity%22&format=json" | python3 -c "
import json,sys
for r in json.load(sys.stdin)['resultList']['result'][:5]: print(r.get('pmcid'),r.get('doi'),r['title'],r.get('pubYear'))"
curl -s -m 20 "https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/&max-keys=1000" | python3 -c "
import sys,re;print('\n'.join(k for k in re.findall('<Key>(.*?)</Key>',sys.stdin.read()) if 'res-02' in k))"
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -s -m 30 "https://neurovault.org/api/collections/5138/images/?format=json&limit=100" > nv.json; python3 - <<'E'
import json
d=json.load(open("nv.json"));print(d["count"])
for r in d["results"]: print(r["id"],r["name"],"|",(r.get("description")or"")[:200],"|",r["map_type"],r["is_thresholded"],r["file"],r["file_size"],r.get("target_template_image"),r.get("modify_date"))
E
curl -s -m 30 "https://neurovault.org/api/collections/5138/?format=json" | head -c 1500; echo
curl -s -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8770773/fullTextXML" > g22.xml; python3 - <<'E'
import re
t=open("g22.xml").read();t=re.sub(r"</(p|title|td|tr)>","\n",t);t=re.sub(r"<[^>]+>"," ",t)
for p in t.split("\n"):
    if re.search(r"overlap|conjunction|insula|NeuroVault|neurovault|OpenNeuro",p): print("*",p.strip()[:2500])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ev.py <<'E'
import json,io,pandas as pd,numpy as np,urllib.request,re
from concurrent.futures import ThreadPoolExecutor
F={x["filename"]:x for x in json.load(open("files.json"))["data"]["snapshot"]["files"]}
def g(n):
    for k in range(4):
        try: return urllib.request.urlopen(F[n]["urls"][0],timeout=60).read()
        except Exception as e: err=e
    raise err
E=sorted(n for n in F if n.endswith("events.tsv"))
with ThreadPoolExecutor(24) as p: B=list(p.map(g,E))
L=[]
for n,b in zip(E,B):
    d=pd.read_csv(io.BytesIO(b),sep="\t");m=re.match(r"sub-(\d+)/func/.*task-(\w+)_run-(\d+)",n);d["sub"],d["task"],d["run"]=int(m[1]),m[2],int(m[3]);L.append(d)
D=pd.concat(L);D.to_pickle("ev.pkl")
print(D.groupby(["sub","task","run"]).size().value_counts(),D.duration.value_counts(),D.onset.groupby(level=0).agg(["min","max"]))
C=D.groupby(["sub","task","run"]).trial_type.agg(lambda x:tuple(x.value_counts().reindex([1,2,3,4,5],fill_value=0)))
print(C.groupby("task").value_counts())
fl=D.groupby(["sub","task","run"]).trial_type.agg(lambda x:(x.iloc[0],x.iloc[-1]));print(fl.groupby("task").value_counts())
print(C[C!=(2,2,2,2,4)])
H={}
for n,b in zip(E,B): H.setdefault(b,[]).append(n)
print("dups",[v for v in H.values() if len(v)>1][:20])
ids={}
for n,x in F.items():
    if n.endswith((".nii.gz","physio.tsv.gz")): ids.setdefault(x["id"],[]).append(n)
print("dup data",[v for v in ids.values() if len(v)>1])
S=sorted(n for n in F if n.endswith("physio.tsv.gz"));c=pd.Series([re.match(r"(sub-\d+)/func/.*task-(\w+)_run",n).groups() for n in S]).value_counts();print(c[c!=6]);print(sorted(set(f"sub-{i:02d}" for i in range(1,33))-set(a for a,b in c.index)))
print(sorted((x["size"],n) for n,x in F.items() if "T1w.nii" in n)[:4])
E
v/bin/python ev.py
```

Result: the fetched text is not kept.

```
12    330
8      54
Name: count, dtype: int64 duration
4    4392
Name: count, dtype: int64            min         max
0     4.000023    4.033144
1    22.016315   22.063502
2    40.018357   40.110895
3    58.019943   58.140529
4    76.021194   76.176723
5    94.022166   94.495403
6   110.424858  112.536779
7   128.446965  130.566134
8   146.469046  148.612862
9   164.491166  166.643291
10  182.529836  184.679405
11  200.551954  202.698489
task    trial_type     
ImAcq   (2, 2, 2, 2, 4)    168
        (0, 2, 2, 2, 2)     24
[... 88 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > r.py <<'E'
import pandas as pd,numpy as np,io,json
from scipy import stats
from ev import g
E
sed -i 's/^E=sorted/if __name__!="__main__": raise SystemExit\nE=sorted/' ev.py
cat > common.py <<'E'
import json,io,pandas as pd,numpy as np,urllib.request,re
F={x["filename"]:x for x in json.load(open("files.json"))["data"]["snapshot"]["files"]}
def g(n):
    for k in range(4):
        try: return urllib.request.urlopen(F[n]["urls"][0],timeout=90).read()
        except Exception as e: err=e
    raise err
E
cat > r.py <<'E'
from common import *
from scipy import stats
p=pd.read_csv(io.BytesIO(g("participants.tsv")),sep="\t");p.to_pickle("p.pkl")
k=~p.participant_ID.isin(["sub-28","sub-30","sub-31","sub-32"]);q=p[k]
c=[x for x in p.columns if "vivid" in x or "effort" in x or "fear" in x]
print(q[c].agg(["mean","std","median"]).T.round(2))
t=lambda a,b:tuple(np.round(stats.ttest_rel(q[a],q[b]),4))
print(t("ImAcq_fear_Cspi","ImAcq_fear_Csmi"),t("VisAcq_fear_Cspv","VisAcq_fear_Csmv"),t("ImAcq_fear_Cspv","ImAcq_fear_Csmv"),t("VisAcq_fear_Cspi","VisAcq_fear_Csmi"))
print(q.Age.mean(),p.Age.agg(["mean","min","max","count"]),p.Gender.value_counts(),q.Set_1.value_counts())
E
v/bin/python r.py
cat > s1.py <<'E'
from common import *
import gzip
for s in ["sub-01/func/sub-01_task-ImAcq_run-01","sub-24/func/sub-24_task-VisAcq_run-01","sub-14/func/sub-14_task-VisAcq_run-03"]:
    b=gzip.decompress(g(s+"_recording-scr_physio.tsv.gz"));print(b[:200]);d=pd.read_csv(io.BytesIO(b),sep="\t",header=None);print(s,d.shape,d.shape[0]/2000);print(d.describe().T.round(4))
E
v/bin/python s1.py
```

```
mean   std  median
ImAcq_vivid_Cspi    5.07  1.59     6.0
ImAcq_vivid_Csmi    5.15  1.35     6.0
ImAcq_effort_Cspi   5.15  1.59     6.0
ImAcq_effort_Csmi   4.81  1.39     5.0
ImAcq_fear_Cspi     4.52  1.78     5.0
ImAcq_fear_Csmi     1.67  1.27     1.0
ImAcq_fear_Cspv     2.44  1.95     1.0
ImAcq_fear_Csmv     1.33  0.88     1.0
VisAcq_vivid_Cspi   4.93  1.59     5.0
VisAcq_vivid_Csmi   5.04  1.58     5.0
VisAcq_effort_Cspi  4.74  1.46     5.0
VisAcq_effort_Csmi  5.15  1.29     5.0
VisAcq_fear_Cspi    2.93  1.84     2.0
VisAcq_fear_Csmi    1.56  1.05     1.0
VisAcq_fear_Cspv    3.96  2.07     4.0
VisAcq_fear_Csmv    1.74  1.23     1.0
(np.float64(7.8182), np.float64(0.0)) (np.float64(5.8683), np.float64(0.0)) (np.float64(2.8504), np.float64(0.0084)) (np.float64(4.2123), np.float64(0.0003))
24.77777777777778 mean     24.310345
min      17.000000
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > b1.py <<'E'
from common import *
import nibabel as nib,gzip,time
for n in ["sub-01/func/sub-01_task-ImAcq_acq-task_run-01_bold.nii.gz","sub-01/func/sub-01_task-ImAcq_acq-hab_run-01_bold.nii.gz","sub-01/anat/sub-01_T1w.nii.gz","sub-23/anat/sub-23_T1w.nii.gz","sub-24/anat/sub-24_T1w.nii.gz"]:
    t=time.time();b=g(n);t1=time.time();i=nib.Nifti1Image.from_bytes(gzip.decompress(b));d=np.asarray(i.dataobj);print(n,len(b),round(t1-t,2),round(time.time()-t1,2),i.shape,i.header.get_zooms(),d.dtype,i.header["slice_code"],i.header["slice_duration"],i.header["descrip"],nib.aff2axcodes(i.affine),d.min(),d.max());print(i.affine.round(2), [round(float(d[...,k].mean()),1) for k in range(6)] if d.ndim==4 else "")
def gi(u): return nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(u,timeout=60).read()))
m=gi("https://neurovault.org/media/images/5138/mask_func-in-anat_conj_R-antIn.nii.gz");d=m.get_fdata();print(m.shape,m.affine,np.unique(d)[:5],(d>0).sum())
inv=np.linalg.inv(m.affine)
for p in [(40,24,6),(38,26,2),(36,26,4),(54,6,6),(34,26,8)]:
    v=np.round(inv@[*p,1])[:3].astype(int);print(p,d[tuple(v)])
x=np.array(np.nonzero(d>0));w=(m.affine@np.vstack([x,np.ones(x.shape[1])]))[:3];print(w.min(1),w.max(1),w.mean(1))
E
v/bin/python b1.py
```

```
Exit code 1
sub-01/func/sub-01_task-ImAcq_acq-task_run-01_bold.nii.gz 18586918 0.48 0.2 (64, 64, 36, 112) (np.float32(3.5), np.float32(3.5), np.float32(3.5000184), np.float32(2.0)) int16 0 0.0 np.bytes_(b'TE=25;Time=120545.000') ('L', 'A', 'S') 0 4543
[[-3.5000e+00 -9.0000e-02  5.0000e-02  1.1479e+02]
 [-9.0000e-02  3.4700e+00 -4.7000e-01 -7.3120e+01]
 [ 4.0000e-02  4.7000e-01  3.4700e+00 -4.8690e+01]
 [ 0.0000e+00  0.0000e+00  0.0000e+00  1.0000e+00]] [438.8, 323.6, 319.0, 317.2, 315.9, 315.8]
sub-01/func/sub-01_task-ImAcq_acq-hab_run-01_bold.nii.gz 12726849 0.37 0.14 (64, 64, 36, 76) (np.float32(3.5), np.float32(3.5), np.float32(3.5000184), np.float32(2.0)) int16 0 0.0 np.bytes_(b'TE=25;Time=114519.000') ('L', 'A', 'S') 0 4669
[[-3.5000e+00 -9.0000e-02  5.0000e-02  1.1479e+02]
 [-9.0000e-02  3.4700e+00 -4.7000e-01 -7.3120e+01]
 [ 4.0000e-02  4.7000e-01  3.4700e+00 -4.8690e+01]
 [ 0.0000e+00  0.0000e+00  0.0000e+00  1.0000e+00]] [447.2, 326.8, 322.4, 321.2, 321.1, 320.8]
Traceback (most recent call last):
  File "/tmp/claude-1001/w/b1.py", line 4, in <module>
    t=time.time();b=g(n);t1=time.time();i=nib.Nifti1Image.from_bytes(gzip.decompress(b));d=np.asarray(i.dataobj);print(n,len(b),round(t1-t,2),round(time.time()-t1,2),i.shape,i.header.get_zooms(),d.dtype,i.header["slice_code"],i.header["slice_duration"],i.header["descrip"],nib.aff2axcodes(i.affine),d.min(),d.max());print(i.affine.round(2), [round(float(d[...,k].mean()),1) for k in range(6)] if d.ndim==4 else "")
                    ~^^^
  File "/tmp/claude-1001/w/common.py", line 7, in g
    raise err
  File "/tmp/claude-1001/w/common.py", line 5, in g
    try: return urllib.request.urlopen(F[n]["urls"][0],timeout=90).read()
                ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ex.py <<'E'
import pandas as pd,numpy as np,itertools
p=pd.read_pickle("p.pkl")
T={"ImAcq_vivid_Cspi":(5.15,1.43),"ImAcq_vivid_Csmi":(5.07,1.49),"ImAcq_effort_Cspi":(5.11,1.58),"ImAcq_effort_Csmi":(4.67,1.64),"ImAcq_fear_Cspi":(4.52,1.78),"ImAcq_fear_Csmi":(1.81,1.42),"ImAcq_fear_Cspv":(2.81,2.13),"ImAcq_fear_Csmv":(1.37,.97),"VisAcq_vivid_Cspi":(4.96,1.45),"VisAcq_vivid_Csmi":(5.11,1.42),"VisAcq_effort_Cspi":(4.89,1.48),"VisAcq_effort_Csmi":(5.19,1.44),"VisAcq_fear_Cspi":(3.15,1.92),"VisAcq_fear_Csmi":(1.85,1.38),"VisAcq_fear_Cspv":(3.93,1.94),"VisAcq_fear_Csmv":(1.89,1.37)}
X=p[list(T)].values.astype(float);ids=[int(s[-2:]) for s in p.participant_ID];m=np.array([v[0] for v in T.values()]);s=np.array([v[1] for v in T.values()])
C=np.array(list(itertools.combinations(range(31),4)))
S=X.sum(0)-X[C].sum(1);Q=(X**2).sum(0)-(X[C]**2).sum(1);M=S/27;D=np.sqrt((Q-27*M**2)/26)
em=np.abs(M-m);es=np.abs(D-s);ok=(em<.0051).sum(1)+(es<.0051).sum(1)
for i in np.argsort(-ok,kind="stable")[:8]: print(ok[i],[ids[j] for j in C[i]],em[i].max().round(3),es[i].max().round(3))
E
v/bin/python ex.py
cat > s2.py <<'E'
from common import *
import gzip
ev=pd.read_pickle("ev.pkl")
for s,t,r in [(1,"ImAcq",1),(1,"VisAcq",2),(24,"VisAcq",1),(14,"VisAcq",3),(14,"ImAcq",1)]:
    d=np.loadtxt(io.BytesIO(gzip.decompress(g(f"sub-{s:02d}/func/sub-{s:02d}_task-{t}_run-{r:02d}_recording-scr_physio.tsv.gz"))),delimiter=",")
    print(s,t,r,d.shape,len(d)/2000,"scr",d[:,0].min().round(2),d[:,0].max().round(2),[np.unique(d[:,c])[:4] for c in range(1,7)])
    for c in range(1,7):
        x=d[:,c]>2.5;on=np.flatnonzero(np.diff(x.astype(int))==1)/2000;of=np.flatnonzero(np.diff(x.astype(int))==-1)/2000
        if len(on)+len(of): print(" col",c,"on",len(on),on[:14].round(3),"off",len(of),of[:6].round(3))
    e=ev[(ev["sub"]==s)&(ev.task==t)&(ev.run==r)];print(e.onset.values.round(2),e.trial_type.values)
E
v/bin/python s2.py
cat > u.py <<'E'
from common import *
from concurrent.futures import ThreadPoolExecutor
import urllib.error
def h(n):
    u=F[n]["urls"]
    for k in range(3):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u[0],method="HEAD"),timeout=60);return (n,r.status,int(r.headers["Content-Length"]),F[n]["size"])
        except urllib.error.HTTPError as e: return (n,e.code,None,u)
        except Exception as e: z=(n,repr(e),None,u)
    return z
N=[n for n in F if n.endswith("nii.gz")]
with ThreadPoolExecutor(32) as p: R=list(p.map(h,N))
bad=[r for r in R if r[1]!=200 or r[2]!=r[3]];print(len(R),len(bad))
for b in bad[:45]: print(b)
E
v/bin/python u.py
```

```
32 [5, 7, 19, 28] 0.005 0.005
22 [5, 7, 21, 28] 0.145 0.181
19 [5, 7, 19, 22] 0.19 0.197
18 [5, 9, 19, 28] 0.147 0.111
18 [5, 19, 26, 28] 0.181 0.111
17 [5, 6, 19, 28] 0.147 0.072
17 [5, 7, 22, 28] 0.153 0.065
16 [4, 5, 19, 28] 0.11 0.179
1 ImAcq 1 (495286, 7) 247.643 scr 5.27 15.03 [array([0., 5.]), array([0., 5.]), array([0., 5.]), array([0., 5.]), array([0.]), array([0., 5.])]
 col 1 on 0 [] off 1 [2.035]
 col 2 on 2 [ 20.048 146.178] off 2 [ 20.254 146.382]
 col 3 on 4 [ 56.097  92.128 110.145 128.162] off 4 [ 56.303  92.334 110.35  128.366]
 col 4 on 6 [  2.036  38.082  74.114 164.21  182.227 200.242] off 6 [  2.238  38.287  74.318 164.416 182.432 200.448]
 col 6 on 2 [ 26.036 152.166] off 2 [ 26.054 152.182]
[  4.03  22.05  40.08  58.1   76.11  94.13 112.14 130.16 148.18 166.21
 184.22 202.24] [5 1 4 3 5 2 3 2 1 5 4 5]
1 VisAcq 2 (440860, 7) 220.43 scr 3.2 10.49 [array([0., 5.]), array([0., 5.]), array([0., 5.]), array([0., 5.]), array([0.]), array([0., 5.])]
 col 1 on 0 [] off 1 [2.027]
 col 2 on 2 [164.17  182.202] off 2 [164.375 182.408]
 col 3 on 4 [ 38.058  74.089 110.122 146.154] off 4 [ 38.262  74.294 110.326 146.359]
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; for u in "https://openneuro.org/crn/datasets/ds004393/snapshots/1.0.4/files/sub-01:anat:sub-01_T1w.nii.gz" "https://openneuro.org/crn/datasets/ds004393/snapshots/1.0.0/files/sub-01:anat:sub-01_T1w.nii.gz"; do curl -s -L -m 40 -o /dev/null -w "%{http_code} %{size_download} %{url_effective}\n" "$u"; done
python3 - <<'E'
import json,urllib.request
q='{ dataset(id:"ds004393"){ snapshots{tag created} } snapshot(datasetId: "ds004393", tag: "1.0.0") { files(recursive: true) { filename urls } } }'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
d=json.load(urllib.request.urlopen(r,timeout=100))["data"];print(d["dataset"]);f=[x for x in d["snapshot"]["files"] if "T1w.nii" in x["filename"]];print(f[:3])
import urllib.error
n=0
for x in f:
    try: urllib.request.urlopen(urllib.request.Request(x["urls"][0],method="HEAD"),timeout=30);n+=1
    except urllib.error.HTTPError as e: pass
print("v1.0.0 T1 readable",n)
E
curl -s "https://s3.amazonaws.com/openneuro.org/ds004393/sub-01/anat/sub-01_T1w.nii.gz?versionId=.3zuQ.RxsqHPafG0SgL.cbYiM_qZjlG_" | head -c 400
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > scr.py <<'E'
from common import *
import gzip,pickle,time
from concurrent.futures import ProcessPoolExecutor
ev=pd.read_pickle("ev.pkl")
def one(a):
    s,t,r=a;n=f"sub-{s:02d}/func/sub-{s:02d}_task-{t}_run-{r:02d}_recording-scr_physio.tsv.gz"
    if n not in F: return None
    d=pd.read_csv(io.BytesIO(gzip.decompress(g(n))),header=None).values
    o={"k":a,"n":len(d),"scr":d[::20,0][:len(d)//20].astype("f4"),"min":d[:,0].min(),"max":d[:,0].max(),"nan":np.isnan(d).sum()}
    for c in range(1,7):
        x=(d[:,c]>2.5).astype(int);o[c]=np.flatnonzero(np.diff(x)==1)/2000;
        if c==1:o["c1off"]=np.flatnonzero(np.diff(x)==-1)/2000
    e=ev[(ev["sub"]==s)&(ev.task==t)&(ev.run==r)];o["on"]=e.onset.values;o["tt"]=e.trial_type.values
    x=d[:,0];m={}
    allon=np.sort(np.r_[o[2],o[3],o[4]]);o["ttl"]=allon
    for nm,ons in (("ev",o["on"]),("cue",o["on"]-2),("ttl2",allon+2)):
        v=[]
        for q in ons:
            i=int(round(q*2000));b=x[max(i,0):i+2000];p=x[i+2000:i+12000]
            v.append(p.max()-b.mean() if len(p)==10000 and len(b) else np.nan)
        m[nm]=np.array(v)
    o["r"]=m;return o
if __name__=="__main__":
    t=time.time();K=[(s,t_,r) for s in range(1,33) for t_ in("ImAcq","VisAcq") for r in range(1,7)]
    with ProcessPoolExecutor(4) as p: R=[x for x in p.map(one,K) if x]
    pickle.dump(R,open("scr.pkl","wb"));print(len(R),time.time()-t)
E
v/bin/python scr.py
```

```
335 29.90925931930542
Shell cwd was reset to
```

**Agent**

The T1 object versions have been deleted from the bucket in every snapshot I checked, so I'll register the EPI directly to the template. Analysing SCR now.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > scr2.py <<'E'
import pickle,numpy as np,pandas as pd
from scipy import stats
R=pickle.load(open("scr.pkl","rb"));HAB={(24,"VisAcq"),(26,"VisAcq"),(29,"ImAcq")}
bad=0;off=[];sh=[];lab=0;nlab=0
for o in R:
    s,t,r=o["k"]
    if o["nan"]: print("nan",o["k"],o["nan"])
    if len(o["ttl"])!=12 or len(o[2])!=2 or len(o[3])!=4 or len(o[6])!=2: print("odd ttl",o["k"],len(o[2]),len(o[3]),len(o[4]),len(o[6]),o["n"]/2000)
    if (s,t) in HAB or (len(o["on"])!=12): continue
    if len(o["ttl"])==12:
        off+=list(o["on"]-o["ttl"]);cls=np.array([2 if x in o[2] else 3 if x in o[3] else 4 for x in o["ttl"]]);ex=np.array([{1:2,2:3,3:3,4:4,5:4}[q] for q in o["tt"]]);lab+=(cls==ex).sum();nlab+=12
        if (cls!=ex).any(): print("label mismatch",o["k"],cls,o["tt"])
    if len(o[6])==2: sh+=list(o[6]-o["on"][o["tt"]==1])
off=np.array(off);sh=np.array(sh);print("offset",np.percentile(off,[0,1,50,99,100]),"shock",np.percentile(sh,[0,1,50,99,100]),lab,nlab)
print("range",min(o["min"] for o in R),max(o["max"] for o in R),"dur",np.percentile([o["n"]/2000 for o in R],[0,50,100]))
rows=[]
for o in R:
    s,t,r=o["k"]
    if len(o["on"])!=12: continue
    tt=o["tt"];c5=np.flatnonzero(tt==5)
    for i in range(12): rows.append(dict(sub=s,task=t,run=r,i=i,tt=tt[i],end=i in(c5[0],c5[-1]),a=o["r"]["ev"][i],b=o["r"]["cue"][i]))
D=pd.DataFrame(rows);D.to_pickle("scrtr.pkl");print(D[["a","b"]].describe(),D[["a","b"]].isna().sum())
per=D[D.tt==1].groupby("sub").a.mean();print(per.round(3).to_dict())
# noise sd of 2nd diff
nz={};
for o in R: nz.setdefault(o["k"][0],[]).append(np.median(np.abs(np.diff(o["scr"],2))))
print({k:round(float(np.mean(v)),4) for k,v in nz.items()})
def cells(D,col="a",ends=True,pre=True,mapv=(3,2)):
    d=D[D.tt!=1];d=d[~d.end] if ends else d
    v=np.where(d[col]>.02,d[col],0);d=d.assign(v=np.sqrt(v) if pre else v)
    # names
    d["c"]=np.where(d.task=="ImAcq",d.tt.map({2:"Im_vp",3:"Im_ip",4:"Im_vm",5:"Im_im"}),d.tt.map({mapv[0]:"Vi_vp",mapv[1]:"Vi_ip",5:"Vi_vm",4:"Vi_im"}))
    m=d.groupby(["sub","c"]).v.mean().unstack();return m if pre else np.sqrt(m)
ex=[5,7,19,28]
for mapv in((3,2),(2,3)):
  for col,ends,pre in(("a",1,1),("b",1,1),("a",0,1),("a",1,0)):
    m=cells(D,col,ends,pre,mapv);m=m[~m.index.isin(ex)];print(mapv,col,ends,pre,len(m),m.mean().round(2).to_dict(),m["Im_ip"].std().round(2))
    for x,y in(("Im_ip","Im_im"),("Vi_vp","Vi_vm"),("Im_vp","Im_vm"),("Vi_ip","Vi_im")):
        q=m[[x,y]].dropna();t=stats.ttest_rel(q[x],q[y]);print("  ",x,y,len(q),round(t.statistic,2),round(t.pvalue,4))
E
v/bin/python scr2.py
```

```
label mismatch (3, 'ImAcq', 2) [4 3 3 3 4 4 2 3 4 2 4 4] [5 1 5 4 3 2 2 1 3 4 5 5]
odd ttl (8, 'VisAcq', 4) 4 8 12 4 441.9375
odd ttl (12, 'VisAcq', 5) 4 8 12 4 445.9275
label mismatch (14, 'VisAcq', 3) [4 4 3 3 4 4 3 2 4 3 2 4] [5 4 4 3 2 2 5 1 3 1 5 5]
odd ttl (23, 'ImAcq', 2) 4 8 12 4 459.051
odd ttl (23, 'ImAcq', 3) 6 12 18 6 686.0195
offset [0.2453585  1.97080675 1.996659   2.05297435 2.4162905 ] shock [ 3.5747095   3.92832557  3.9931595   4.0250784  94.1013675 ] 3668 3684
range -50.022888532845045 49.975585588248705 dur [218.6105 222.1875 686.0195]
                 a            b
count  3732.000000  3732.000000
mean      1.852496     1.768958
std       2.383254     2.379438
min      -0.886993    -1.096350
25%       0.238227     0.215741
50%       0.833485     0.630563
75%       2.393797     2.312109
max      13.671527    13.699257 a    0
b    0
dtype: int64
{1: 1.975, 2: 0.89, 3: 0.849, 4: 6.721, 5: 3.073, 6: 1.463, 7: 8.112, 8: 0.447, 9: 1.341, 10: 1.967, 11: 1.854, 12: 1.709, 13: 4.542, 14: 7.201, 15: 2.554, 16: 0.947, 17: 0.944, 18: 1.357, 19: 3.157, 20: 1.551, 21: 0.936, 22: 1.53, 23: 0.557, 24: 4.603, 25: 0.192, 26: 0.642, 27: 0.339, 29: 2.106}
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > s3.py <<'E'
import pickle,numpy as np,pandas as pd
R=pickle.load(open("scr.pkl","rb"));ev=pd.read_pickle("ev.pkl");M={1:2,2:3,3:3,4:4,5:4}
S={k:(tuple(d.trial_type.map(M)),d.onset.values,d.trial_type.values) for k,d in ev.groupby(["sub","task","run"])}
for o in R:
    k=o["k"];c=np.array([2 if x in o[2] else 3 if x in o[3] else 4 for x in o["ttl"]])
    if len(c)>12 or (S[k][0]!=tuple(c) and len(S[k][0])==12):
        print(k,len(c)//12,"own",S[k][0]);
        for j in range(len(c)//12):
            seg=tuple(c[j*12:j*12+12]);print("  seg",j,seg,round(o["ttl"][j*12],2),"matches",[q for q in S if S[q][0]==seg][:6])
        for o2 in R:
            if o2["k"][0]==k[0] and o2["k"]!=k:
                m=min(len(o["scr"]),len(o2["scr"]),15000)
                if np.allclose(o["scr"][:m],o2["scr"][:m]): print("  same start as",o2["k"],m/100)
E
v/bin/python s3.py
cat > s4.py <<'E'
import pickle,numpy as np
R=pickle.load(open("scr.pkl","rb"))
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
f,a=plt.subplots(6,1,figsize=(14,15))
for x,k in zip(a,[(1,"ImAcq",1),(4,"ImAcq",3),(7,"VisAcq",2),(14,"ImAcq",1),(3,"ImAcq",1),(8,"VisAcq",2)]):
    o=[o for o in R if o["k"]==k][0];x.plot(np.arange(len(o["scr"]))/100,o["scr"],lw=.5);x.set_title(k)
    for q in o["ttl"]: x.axvline(q+2,c="grey",lw=.5)
    for q in o[6]: x.axvline(q,c="r")
plt.tight_layout();plt.savefig("s4.png",dpi=60)
# sub-clock-range saturations
for o in R:
    if o["max"]>45 or o["min"]<-5: print(o["k"],o["min"].round(1),o["max"].round(1))
E
v/bin/python s4.py
```

```
(3, 'ImAcq', 2) 1 own (4, 2, 4, 4, 3, 3, 3, 2, 3, 4, 4, 4)
  seg 0 (np.int64(4), np.int64(3), np.int64(3), np.int64(3), np.int64(4), np.int64(4), np.int64(2), np.int64(3), np.int64(4), np.int64(2), np.int64(4), np.int64(4)) 2.03 matches [(3, 'ImAcq', 3), (4, 'ImAcq', 3), (17, 'ImAcq', 3), (23, 'ImAcq', 3), (25, 'ImAcq', 3), (26, 'ImAcq', 3)]
  same start as (3, 'ImAcq', 3) 150.0
(8, 'VisAcq', 4) 2 own (4, 3, 4, 3, 4, 4, 3, 3, 2, 4, 2, 4)
  seg 0 (np.int64(4), np.int64(3), np.int64(3), np.int64(4), np.int64(4), np.int64(4), np.int64(4), np.int64(3), np.int64(3), np.int64(2), np.int64(2), np.int64(4)) 2.04 matches [(2, 'ImAcq', 3), (3, 'ImAcq', 4), (4, 'ImAcq', 4), (5, 'ImAcq', 3), (6, 'VisAcq', 3), (8, 'VisAcq', 3)]
  seg 1 (np.int64(4), np.int64(3), np.int64(4), np.int64(3), np.int64(4), np.int64(4), np.int64(3), np.int64(3), np.int64(2), np.int64(4), np.int64(2), np.int64(4)) 223.22 matches [(6, 'VisAcq', 4), (8, 'VisAcq', 4), (9, 'VisAcq', 4), (11, 'VisAcq', 4), (12, 'VisAcq', 4), (13, 'VisAcq', 4)]
  same start as (8, 'VisAcq', 3) 150.0
(12, 'VisAcq', 5) 2 own (4, 2, 4, 4, 4, 3, 4, 2, 3, 3, 3, 4)
  seg 0 (np.int64(4), np.int64(3), np.int64(4), np.int64(3), np.int64(4), np.int64(4), np.int64(3), np.int64(3), np.int64(2), np.int64(4), np.int64(2), np.int64(4)) 2.03 matches [(6, 'VisAcq', 4), (8, 'VisAcq', 4), (9, 'VisAcq', 4), (11, 'VisAcq', 4), (12, 'VisAcq', 4), (13, 'VisAcq', 4)]
  seg 1 (np.int64(4), np.int64(2), np.int64(4), np.int64(4), np.int64(4), np.int64(3), np.int64(4), np.int64(2), np.int64(3), np.int64(3), np.int64(3), np.int64(4)) 225.34 matches [(6, 'VisAcq', 5), (9, 'VisAcq', 5), (11, 'VisAcq', 5), (12, 'VisAcq', 5), (20, 'VisAcq', 5), (22, 'VisAcq', 5)]
(14, 'VisAcq', 3) 1 own (4, 4, 4, 3, 3, 3, 4, 2, 3, 2, 4, 4)
  seg 0 (np.int64(4), np.int64(4), np.int64(3), np.int64(3), np.int64(4), np.int64(4), np.int64(3), np.int64(2), np.int64(4), np.int64(3), np.int64(2), np.int64(4)) 2.03 matches [(14, 'VisAcq', 4), (21, 'VisAcq', 4)]
  same start as (14, '
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > seq.py <<'E'
import pickle,numpy as np,pandas as pd
ev=pd.read_pickle("ev.pkl");p=pd.read_pickle("p.pkl");od={int(a[-2:]):b[:3] for a,b in zip(p.participant_ID,p.Set_1)}
S={k:"".join(map(str,d.trial_type)) for k,d in ev.groupby(["sub","task","run"])}
for L in(12,8):
  for t in("ImAcq","VisAcq"):
    for r in range(1,7):
        c={}
        for k,v in S.items():
            if k[1]==t and k[2]==r and len(v)==L: c.setdefault(v,[]).append(f"{k[0]}{od.get(k[0],'?')[0]}")
        print(L,t,r,[(v,len(q),q if len(q)<99 else "") for v,q in sorted(c.items(),key=lambda z:-len(z[1]))][:9])
R=pickle.load(open("scr.pkl","rb"));M={1:2,2:3,3:3,4:4,5:4}
for o in R:
    if len(o["on"])==8:
        c="".join("2" if x in o[2] else "3" if x in o[3] else "4" for x in o["ttl"])
        print(o["k"],c,{S[q]:0 for q in S if q[1]==o["k"][1] and len(S[q])==12 and "".join(str(M[int(z)]) for z in S[q])==c},[q for q in S if q[1]==o["k"][1] and len(S[q])==12 and "".join(str(M[int(z)]) for z in S[q])==c])
E
v/bin/python seq.py | cut -c1-1500
```

```
12 ImAcq 1 [('514232345155', 7, ['3I', '4I', '17I', '23I', '25I', '26V', '28I']), ('515324125345', 6, ['6V', '9V', '11V', '12V', '20V', '22V']), ('514323125545', 4, ['2I', '5I', '10I', '16I']), ('512535432415', 2, ['14V', '21V']), ('514352321545', 1, ['1I']), ('512345143525', 1, ['7V']), ('512543231455', 1, ['8V']), ('512542433155', 1, ['13V']), ('513322514455', 1, ['15I'])]
12 ImAcq 2 [('515432213455', 7, ['3I', '4I', '17I', '23I', '25I', '26V', '28I']), ('553523414215', 6, ['6V', '9V', '11V', '12V', '20V', '22V']), ('512354425315', 4, ['2I', '5I', '10I', '16I']), ('512234315455', 2, ['14V', '21V']), ('522554133415', 1, ['1I']), ('553352114245', 1, ['7V']), ('523424135515', 1, ['8V']), ('542532131455', 1, ['13V']), ('513244315255', 1, ['15I'])]
12 ImAcq 3 [('523344125155', 7, ['3I', '4I', '17I', '23I', '25I', '26V', '28I']), ('545223431515', 6, ['6V', '9V', '11V', '12V', '20V', '22V']), ('532445523115', 4, ['2I', '5I', '10I', '16I']), ('542352314155', 2, ['14V', '21V']), ('524535121345', 1, ['1I']), ('544332125515', 1, ['7V']), ('512432355415', 1, ['8V']), ('523424135515', 1, ['13V']), ('524432131555', 1, ['15I'])]
12 ImAcq 4 [('532445523115', 7, ['3I', '4I', '17I', '23I', '25I', '26V', '28I']), ('515453312425', 6, ['6V', '9V', '11V', '12V', '20V', '22V']), ('535424152135', 4, ['2I', '5I', '10I', '16I']), ('545325324115', 2, ['14V', '21V']), ('545432251315', 1, ['1I']), ('514554332215', 1, ['7V']), ('525544133215', 1, ['8V']), ('513524423155', 1, ['13V']), ('543232145155', 1, ['15I'])]
12 ImAcq 5 [('535424152135', 7, ['3I', '4I', '17I', '23I', '25I', '26V', '28I']), ('542542351315', 6, ['6V', '9V', '11V', '12V', '20V', '22V']), ('514532215435', 4, ['2I', '5I', '10I', '16I']), ('523355411245', 2, ['14V', '21V']), ('554433511225', 1, ['1I']), ('542352314155', 1, ['7V']), ('515533242145', 1, ['8V']), ('514522314355', 1, ['13V']), ('545232435115', 1, ['15I'])]
12 ImAcq 6 [('514532215435', 7, ['3I', '4I', '17I', '23I', '25I', '26V', '28I']), ('532543112455', 6, ['6V', '
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; uv pip install -q --python v/bin/python SimpleITK; cat > fm.py <<'E'
import numpy as np,numba as nb,gzip,nibabel as nib
from scipy import ndimage as ndi
from scipy.special import gammaln
TR=2.0
@nb.njit(fastmath=True,cache=True)
def tri(v,M,idx,out):
    """Trilinear sampling of v at M@(i,j,k,1) for each row of idx; 0 outside."""
    nx,ny,nz=v.shape
    for n in range(idx.shape[0]):
        i,j,k=idx[n,0],idx[n,1],idx[n,2]
        x=M[0,0]*i+M[0,1]*j+M[0,2]*k+M[0,3];y=M[1,0]*i+M[1,1]*j+M[1,2]*k+M[1,3];z=M[2,0]*i+M[2,1]*j+M[2,2]*k+M[2,3]
        x0=int(np.floor(x));y0=int(np.floor(y));z0=int(np.floor(z));fx=x-x0;fy=y-y0;fz=z-z0;s=0.0
        for a in range(2):
            xa=x0+a
            if xa<0 or xa>=nx: continue
            wa=fx if a else 1-fx
            for b in range(2):
                yb=y0+b
                if yb<0 or yb>=ny: continue
                wb=wa*(fy if b else 1-fy)
                for c in range(2):
                    zc=z0+c
                    if zc<0 or zc>=nz: continue
                    s+=wb*(fz if c else 1-fz)*v[xa,yb,zc]
        out[n]=s
def rot(p):
    a,b,c=p[:3];ca,sa,cb,sb,cc,sc=np.cos(a),np.sin(a),np.cos(b),np.sin(b),np.cos(c),np.sin(c)
    R=np.array([[1,0,0],[0,ca,sa],[0,-sa,ca]])@np.array([[cb,0,sb],[0,1,0],[-sb,0,cb]])@np.array([[cc,sc,0],[-sc,cc,0],[0,0,1]])
    M=np.eye(4);M[:3,:3]=R;M[:3,3]=p[3:];return M
def brainmask(m):
    """Brain mask of a mean EPI (in place of BET): Otsu-like threshold on the smoothed image, largest component, filled."""
    s=ndi.gaussian_filter(m,.7);h,e=np.histogram(s,256,(0,np.percentile(s,99.5)));c=(e[1:]+e[:-1])/2
    w=np.cumsum(h);mu=np.cumsum(h*c);W=w[-1];q=(mu[-1]*w/W-mu)**2/(w*(W-w)+1e-9);t=c[np.argmax(q)]*.9
    b=ndi.binary_opening(s>t,iterations=2);l,n=ndi.label(b);b=l==1+np.argmax(np.bincount(l.ravel())[1:]);b=ndi.binary_closing(np.pad(b,4),iterations=3)[4:-4,4:-4,4:-4]
    for k in range(b.shape[2]): b[:,:,k]=ndi.binary_fill_holes(b[:,:,k])
    return b
class Rigid:
    def __init__(s,ref,mask,vox=3.5):
        s.r=ndi.gaussian_filter(ref.astype("f4"),1.0);s.c=np.array(ref.shape)/2-.5
        idx=np.argwhere(ndi.binary_dilation(mask));s.idx=idx.astype("f8")
        g=np.stack(np.gradient(s.r),-1)[tuple(idx.T)];s.v=s.r[tuple(idx.T)]
        d=idx-s.c;J=np.empty((len(idx),7));e=1e-4
        for k in range(6):
            p=np.zeros(6);p[k]=e;dm=(s.M(p)-np.eye(4))/e;dx=idx@dm[:3,:3].T+dm[:3,3];J[:,k]=(g*dx).sum(1)
        J[:,6]=s.v;s.J=J;s.P=np.linalg.solve(J.T@J,J.T);s.o=np.empty(len(idx),"f4")
    def M(s,p):
        T=np.eye(4);T[:3,3]=s.c;U=np.eye(4);U[:3,3]=-s.c;return T@rot(p)@U
    def fit(s,mov,M0=None,it=12):
        m=ndi.gaussian_filter(mov.astype("f4"),1.0,truncate=3);M=np.eye(4) if M0 is None else M0.copy()
        for _ in range(it):
            tri(m,M,s.idx,s.o);o=s.o*(s.v.mean()/s.o.mean());d=s.P@(o-s.v)
            M=M@np.linalg.inv(s.M(d[:6]))
            if np.abs(d[:3]).max()*30<.003 and np.abs(d[3:6]).max()<.003: break
        return M
def params(M,c):
    R=M[:3,:3];t=M[:3,:3]@c+M[:3,3]-c;return np.r_[np.arctan2(R[1,2],R[2,2]),np.arcsin(np.clip(R[0,2],-1,1)),np.arctan2(R[0,1],R[0,0]),t]
def hpmat(T,sig):
    """FSL's highpass (Gaussian-weighted local straight-line fit), as a matrix; sig in volumes."""
    H=np.empty((T,T));t=np.arange(T)
    for i in range(T):
        w=np.exp(-.5*((t-i)/sig)**2);x=t-i;A=w.sum();B=(w*x).sum();C=(w*x*x).sum();H[i]=w*(C-B*x)/(A*C-B*B)
    return np.eye(T)-H
def hrf(dt):
    t=np.arange(0,32,dt)
    g=lambda t,m,s:np.exp((m*m/s/s-1)*np.log(np.maximum(t,1e-9))-t/(s*s/m)-(m*m/s/s)*np.log(s*s/m)-gammaln(m*m/s/s))
    return g(t,6,2.449)-g(t,16,4)/6
def regress(on,dur,T,dt=.05,deriv=False,t0=0.0):
    """Boxcars (height 1) convolved with FSL's double-gamma HRF, sampled at volume times (middle of the TR, as FEAT)."""
    n=int((T*TR+40)/dt);b=np.zeros(n);pre=int(20/dt)
    for o in on: a=int(round((o+20)/dt));b[a:a+max(1,int(round(dur/dt)))]+=1 if dur>=.5 else .5/dt*dt/ .05*1.0
    c=np.convolve(b,hrf(dt))[:n]*dt;ix=pre+np.round((np.arange(T)*TR+t0+TR/2)/dt).astype(int);return c[ix]
def film(Y,X,C,mask3,sm=1.3):
    """GLS with FILM-like prewhitening. Y (T,V) demeaned+filtered, X (T,P), C (K,P). Returns cope, varcope (K,V)."""
    T,P=X.shape;B=np.linalg.pinv(X);pe=B@Y;R=Y-X@pe
    M=int(np.round(np.sqrt(T)));nf=2**int(np.ceil(np.log2(2*T)))
    F=np.fft.rfft(R,nf,axis=0);ac=np.fft.irfft((F.real**2+F.imag**2),nf,axis=0)[:M+1];ac/=ac[0]+1e-20
    vol=np.zeros(mask3.shape,"f4");w=ndi.gaussian_filter(mask3.astype("f4"),sm)
    for l in range(1,M+1): vol[mask3]=ac[l];ac[l]=(ndi.gaussian_filter(vol,sm)/np.maximum(w,1e-3))[mask3]
    tap=.5*(1+np.cos(np.pi*np.arange(M+1)/M));ac*=tap[:,None]
    full=np.zeros((nf,Y.shape[1]),"f4");full[:M+1]=ac;full[-M:]=ac[1:][::-1]
    S=np.maximum(np.fft.rfft(full,axis=0).real,1e-2);W=1/np.sqrt(S)          # whitening filter per voxel
    Yw=np.fft.irfft(np.fft.rfft(Y,nf,axis=0)*W,nf,axis=0)[:T]
    XF=np.fft.rfft(X,nf,axis=0);V=Y.shape[1];Xw=np.empty((P,T,V),"f4")
    for p in range(P): Xw[p]=np.fft.irfft(XF[:,p,None]*W,nf,axis=0)[:T]
    A=np.einsum("ptv,qtv->vpq",Xw,Xw,optimize=True).astype("f8");b=np.einsum("ptv,tv->vp",Xw,Yw,optimize=True).astype("f8")
    A+=np.eye(P)*1e-9*np.trace(A,axis1=1,axis2=2)[:,None,None];iA=np.linalg.inv(A);g=np.einsum("vpq,vq->vp",iA,b)
    s2=((Yw**2).sum(0)-(g*b).sum(1))/(T-P)
    return g@C.T,np.einsum("kp,vpq,kq->vk",C,iA,C)*s2[:,None]
E
cat > t1.py <<'E'
from common import *
from fm import *
import time,sys
ev=pd.read_pickle("ev.pkl")
def prep(s,t,r,kind="task"):
    i=nib.Nifti1Image.from_bytes(gzip.decompress(g(f"sub-{s:02d}/func/sub-{s:02d}_task-{t}_acq-{kind}_run-{r:02d}_bold.nii.gz")))
    return i,np.asarray(i.dataobj).astype("f4")
if __name__=="__main__":
    t0=time.time();i,D=prep(1,"ImAcq",1);print("load",time.time()-t0);D=D[...,3:];T=D.shape[3];ref=D[...,T//2];m=brainmask(D.mean(3));print("mask",m.sum())
    R=Rigid(ref,m);t0=time.time();Ms=[R.fit(D[...,k]) for k in range(T)];print("mc",time.time()-t0);P=np.array([params(M,R.c) for M in Ms]);print(np.abs(P).max(0))
    idx=np.argwhere(np.ones(m.shape)).astype("f8");out=np.empty(len(idx),"f4");Z=np.empty_like(D);t0=time.time()
    for k in range(T): tri(np.ascontiguousarray(D[...,k]),Ms[k],idx,out);Z[...,k]=out.reshape(m.shape)
    print("apply",time.time()-t0,"sd before/after",D[m].std(1).mean(),Z[m].std(1).mean())
    t0=time.time();Y=np.stack([ndi.gaussian_filter(Z[...,k],7/2.3548/3.5)[m] for k in range(T)]);print("smooth",time.time()-t0,Y.shape)
E
v/bin/python t1.py;v/bin/python t1.py
```

```
Fri Jan  1 15:36:36 UTC 2027
load 0.6500129699707031
mask 35919
mc 1.26767897605896
[0.00437144 0.00202939 0.00221854 0.04487044 0.03377623 0.10158786]
apply 0.39604640007019043 sd before/after 16.83277 14.627199
smooth 0.1889810562133789 (109, 35919)
load 0.6088485717773438
mask 35919
mc 0.5168938636779785
[0.00437144 0.00202939 0.00221854 0.04487044 0.03377623 0.10158786]
apply 0.38944149017333984 sd before/after 16.83277 14.627199
smooth 0.18820476531982422 (109, 35919)
Shell cwd was reset to
```

**Agent**

Motion correction takes about 0.5 s a run, so the compute budget is comfortable. Next: registration to MNI, then the clock and code test.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > reg.py <<'E'
from common import *
from fm import *
import SimpleITK as sitk,time,os
TF="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
def gi(u): return nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(u,timeout=90).read()))
def toitk(a,aff):
    im=sitk.GetImageFromArray(np.asarray(a,"f4").transpose(2,1,0));L=np.diag([-1,-1,1,1.])@aff;z=np.sqrt((L[:3,:3]**2).sum(0))
    im.SetSpacing(z.tolist());im.SetDirection((L[:3,:3]/z).ravel().tolist());im.SetOrigin(L[:3,3].tolist());return im
def register(epi,mask,aff,tpl,tmask,taff):
    """12-dof affine, template mm -> EPI mm (Mattes MI, multi-resolution)."""
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    f=toitk(tpl*tmask,taff);m=toitk(epi*mask,aff)
    cf=(taff@np.r_[np.argwhere(tmask).mean(0),1])[:3];cm=(aff@np.r_[np.argwhere(mask).mean(0),1])[:3];L=np.array([-1,-1,1.])
    tx=sitk.AffineTransform(3);tx.SetCenter((cf*L).tolist());tx.SetTranslation(((cm-cf)*L).tolist())
    fm=sitk.GetImageFromArray(ndi.binary_dilation(tmask,iterations=3).astype("u1").transpose(2,1,0));fm.CopyInformation(f)
    def go(tx,sm,sh,lr):
        R=sitk.ImageRegistrationMethod();R.SetMetricAsMattesMutualInformation(40);R.SetMetricFixedMask(fm);R.SetMetricSamplingStrategy(R.REGULAR);R.SetMetricSamplingPercentage(.3)
        R.SetInterpolator(sitk.sitkLinear);R.SetOptimizerAsRegularStepGradientDescent(lr,1e-3,200,.6);R.SetOptimizerScalesFromPhysicalShift();R.SetShrinkFactorsPerLevel(sh);R.SetSmoothingSigmasPerLevel(sm);R.SetSmoothingSigmasAreSpecifiedInPhysicalUnits(True)
        R.SetInitialTransform(tx,True);R.Execute(f,m);return R.GetMetricValue()
    # rigid first
    r=sitk.Euler3DTransform();r.SetCenter(tx.GetCenter());r.SetTranslation(tx.GetTranslation());go(r,[6,3],[4,2],2.)
    tx.SetMatrix(r.GetMatrix());tx.SetTranslation(r.GetTranslation());v=go(tx,[4,2,0],[3,2,1],1.)
    A=np.array(tx.GetMatrix()).reshape(3,3);c=np.array(tx.GetCenter());t=np.array(tx.GetTranslation());G=np.eye(4);G[:3,:3]=A;G[:3,3]=t+c-A@c
    F=np.diag([-1,-1,1,1.]);return F@G@F,v
if __name__=="__main__":
    import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
    from t1 import prep
    from concurrent.futures import ProcessPoolExecutor
    T=gi(TF+"T1w.nii.gz");tb=gi(TF+"desc-brain_mask.nii.gz").get_fdata()>0;ta=T.affine;t=T.get_fdata();print(t.shape,ta)
    def one(s):
        i,D=prep(s,"ImAcq",1);e=D[...,3:].mean(3);m=brainmask(e);t0=time.time();G,v=register(e,m,i.affine,t,tb,ta);dt=time.time()-t0
        idx=np.argwhere(np.ones(t.shape)).astype("f8");o=np.empty(len(idx),"f4");M=np.linalg.inv(i.affine)@G@ta
        tri(e.astype("f4"),M,idx,o);o2=np.empty_like(o);tri(m.astype("f4"),M,idx,o2);o2=o2.reshape(t.shape)>.5
        return s,G,v,dt,o.reshape(t.shape),2*(o2&tb).sum()/(o2.sum()+tb.sum()),m.sum(),i.shape,np.linalg.svd(G[:3,:3])[1]
    import multiprocessing as mp
    S=[x for x in range(1,33) if x!=27]
    with ProcessPoolExecutor(4,mp_context=mp.get_context("fork")) as p: R=list(p.map(one,S))
    f,a=plt.subplots(8,8,figsize=(20,22));a=a.ravel()
    for n,r in enumerate(R):
        print(r[0],r[7],"MI",round(r[2],3),"t",round(r[3],1),"dice",round(r[5],3),"nvox",r[6],r[8].round(2))
        for j,(sl,bl) in enumerate(((r[4][45],tb[45]),(r[4][:,:,38],tb[:,:,38]))):
            a[2*n+j].imshow(sl.T,origin="lower",cmap="gray");a[2*n+j].contour(bl.T,[.5],colors="r",linewidths=.7);a[2*n+j].contour((t[45] if j==0 else t[:,:,38]).T,[5500],colors="c",linewidths=.3);a[2*n+j].axis("off");a[2*n+j].set_title(r[0])
    plt.tight_layout();plt.savefig("reg.png",dpi=50);import pickle;pickle.dump({r[0]:r[1] for r in R},open("G.pkl","wb"))
E
time v/bin/python reg.py
```

```
(91, 109, 91) [[   2.    0.    0.  -90.]
 [   0.    2.    0. -126.]
 [   0.    0.    2.  -72.]
 [   0.    0.    0.    1.]]
1 (64, 64, 36, 112) MI -0.398 t 1.6 dice 0.923 nvox 35919 [1.07 0.97 0.89]
2 (64, 64, 36, 112) MI -0.374 t 2.0 dice 0.909 nvox 27235 [1.01 0.87 0.83]
3 (64, 64, 36, 112) MI -0.404 t 2.2 dice 0.927 nvox 32037 [1.06 0.93 0.85]
4 (64, 64, 36, 112) MI -0.42 t 2.1 dice 0.937 nvox 39833 [1.08 1.02 0.91]
5 (64, 64, 36, 112) MI -0.368 t 1.8 dice 0.917 nvox 35312 [1.05 1.   0.86]
6 (64, 64, 36, 112) MI -0.353 t 2.5 dice 0.917 nvox 32586 [0.99 0.97 0.87]
7 (64, 64, 36, 112) MI -0.391 t 2.6 dice 0.917 nvox 30461 [1.05 0.97 0.79]
8 (64, 64, 36, 112) MI -0.396 t 1.8 dice 0.932 nvox 30883 [0.97 0.95 0.85]
9 (64, 64, 36, 112) MI -0.415 t 2.8 dice 0.939 nvox 38364 [1.06 1.03 0.88]
10 (64, 64, 36, 112) MI -0.401 t 2.0 dice 0.922 nvox 36015 [1.03 1.   0.92]
11 (64, 64, 36, 112) MI -0.39 t 2.2 dice 0.934 nvox 33887 [1.02 0.98 0.86]
12 (64, 64, 36, 112) MI -0.344 t 1.6 dice 0.893 nvox 32584 [1.04 1.01 0.86]
13 (64, 64, 36, 112) MI -0.382 t 2.5 dice 0.925 nvox 31411 [1.01 0.95 0.86]
14 (64, 64, 36, 112) MI -0.371 t 2.3 dice 0.912 nvox 34722 [1.03 1.02 0.87]
15 (64, 64, 36, 112) MI -0.412 t 3.2 dice 0.943 nvox 32056 [0.96 0.95 0.85]
16 (64, 64, 36, 112) MI -0.338 t 9.1 dice 0.914 nvox 32555 [1.04 0.96 0.76]
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/reg.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > clk.py <<'E'
from common import *
from fm import *
from t1 import prep
import pickle,sys,multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor
ev=pd.read_pickle("ev.pkl");GX=pickle.load(open("G.pkl","rb"))
# occipital pole + lingual/calcarine box in MNI mm: x -14..14, y -102..-84, z -12..8
mm=np.array([(x,y,z,1) for x in range(-16,17,3) for y in range(-102,-80,3) for z in range(-10,11,3)],float)
def one(a):
    s,t,r=a;i,D=prep(s,t,r);e=D[...,3:].mean(3);idx=mm.copy();M=np.linalg.inv(i.affine)@GX[s];o=np.empty(len(mm),"f4");ts=[]
    for k in range(D.shape[3]): tri(ndi.gaussian_filter(D[...,k],.85),M,idx[:,:3],o);ts.append(o[o>200].mean())
    return a,np.array(ts),D.shape
if __name__=="__main__":
    K=[(s,t,r) for s in (1,2,3,4,6,8,9,11,12,13,16,17,20) for t in("ImAcq","VisAcq") for r in(1,2)]
    with ProcessPoolExecutor(4,mp_context=mp.get_context("fork")) as p: R=list(p.map(one,K))
    pickle.dump(R,open("clk.pkl","wb"))
    # FIR by TR relative to trial onset, assuming volume k starts at 2k s (t=0 at first stored volume)
    for t in("ImAcq","VisAcq"):
        for c in(2,3,4,5):
            acc=[]
            for (s,tt,r),x,sh in R:
                if tt!=t: continue
                y=x/x[6:].mean()*100-100;y=y-np.polyval(np.polyfit(np.arange(len(y)-6),y[6:],2),np.arange(len(y))-6)
                e=ev[(ev["sub"]==s)&(ev.task==t)&(ev.run==r)]
                for o in e.onset[e.trial_type==c]:
                    k=int(round(o/2));acc.append(y[k:k+12] if k+12<=len(y) else np.full(12,np.nan))
            print(t,c,np.nanmean(acc,0).round(2))
E
time v/bin/python clk.py
```

```
ImAcq 2 [-0.47 -0.08 -0.18  0.19  0.25  0.39  0.48  0.48  0.3   0.09 -0.23  0.01]
ImAcq 3 [-0.11 -0.16 -0.22 -0.23 -0.01  0.08 -0.03 -0.05 -0.13 -0.35 -0.03 -0.14]
ImAcq 4 [-0.24 -0.07 -0.12 -0.18  0.14  0.29  0.26  0.21  0.03 -0.31 -0.3  -0.42]
ImAcq 5 [ 0.33 -0.14 -0.05 -0.03  0.   -0.2  -0.19 -0.1  -0.17 -0.16 -0.16 -0.17]
VisAcq 2 [-0.12 -0.3   0.04 -0.05  0.1   0.18  0.09  0.12  0.08 -0.13 -0.17 -0.05]
VisAcq 3 [ 0.07  0.05  0.02 -0.03 -0.   -0.09 -0.1  -0.03 -0.1  -0.26 -0.21 -0.02]
VisAcq 4 [-0.18 -0.26 -0.1  -0.03  0.08  0.09  0.23  0.02 -0.1  -0.1  -0.07 -0.28]
VisAcq 5 [ 0.15 -0.09 -0.17 -0.11 -0.02 -0.1   0.06  0.04 -0.02 -0.04 -0.04 -0.04]

real	0m15.401s
user	0m33.773s
sys	0m5.242s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > code.py <<'E'
from common import *
from fm import *
from t1 import prep
import pickle,multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor
ev=pd.read_pickle("ev.pkl");GX=pickle.load(open("G.pkl","rb"))
mm=np.array([(x,y,z,1) for x in range(-50,51,4) for y in range(-102,-58,4) for z in range(-18,27,4)],float)
def one(a):
    s,t,r=a;e=ev[(ev["sub"]==s)&(ev.task==t)&(ev.run==r)]
    if len(e)!=12: return None
    i,D=prep(s,t,r);M=np.linalg.inv(i.affine)@GX[s];o=np.empty(len(mm),"f4");ts=[]
    for k in range(3,D.shape[3]): tri(ndi.gaussian_filter(D[...,k],.85),M,mm[:,:3],o);ts.append(o.copy())
    Y=np.array(ts);T=len(Y);ok=Y.mean(0)>200;Y=Y/np.maximum(Y.mean(0),1)*100;H=hpmat(T,25)
    X=np.stack([regress(e.onset[e.trial_type==c].values,4,T) for c in(1,2,3,4,5)],1);X=H@X;Y=H@(Y-Y.mean(0));b=np.linalg.pinv(X)@Y;b[:,~ok]=np.nan;return a,b
if __name__=="__main__":
    K=[(s,t,r) for s in range(1,33) if s!=27 for t in("ImAcq","VisAcq") for r in(1,2,3,4)]
    with ProcessPoolExecutor(4,mp_context=mp.get_context("fork")) as p: R=[x for x in p.map(one,K) if x]
    B={}
    for (s,t,r),b in R: B.setdefault((s,t),[]).append(b)
    pickle.dump(B,open("code.pkl","wb"))
    B={k:np.mean(v,0) for k,v in B.items()}
    L=np.nanmean([v[1]+v[3]-v[2]-v[4] for (s,t),v in B.items() if t=="ImAcq"],0)/2
    sd=np.nanstd([v[1]+v[3]-v[2]-v[4] for (s,t),v in B.items() if t=="ImAcq"],0);z=L/sd*2*5
    q=z>np.nanpercentile(z,93);print("nvox",q.sum(),"mean loc t",np.nanmean(z[q]))
    from scipy import stats
    for t in("ImAcq","VisAcq"):
        a=np.array([np.nanmean(v[:,q],1) for (s,tt),v in B.items() if tt==t]);print(t,len(a),"codes1-5",a.mean(0).round(3),"se",(a.std(0)/len(a)**.5).round(3))
        for n,c in(("2+4-3-5",[0,1,-1,1,-1]),("3+5-2-4 ",[0,-1,1,-1,1]),("2+5-3-4",[0,1,-1,-1,1]),("2+3-4-5",[0,1,1,-1,-1])):
            x=a@np.array(c)/2;print("  ",n,x.mean().round(3),"t",stats.ttest_1samp(x,0)[0].round(2),(x>0).sum())
E
time v/bin/python code.py
```

```
/tmp/claude-1001/w/code.py:22: RuntimeWarning: Mean of empty slice
  L=np.nanmean([v[1]+v[3]-v[2]-v[4] for (s,t),v in B.items() if t=="ImAcq"],0)/2
/tmp/claude-1001/w/v/lib/python3.13/site-packages/numpy/lib/_nanfunctions_impl.py:1998: RuntimeWarning: Degrees of freedom <= 0 for slice.
  var = nanvar(a, axis=axis, dtype=dtype, out=out, ddof=ddof,
/tmp/claude-1001/w/code.py:23: RuntimeWarning: divide by zero encountered in divide
  sd=np.nanstd([v[1]+v[3]-v[2]-v[4] for (s,t),v in B.items() if t=="ImAcq"],0);z=L/sd*2*5
nvox 240 mean loc t inf
ImAcq 28 codes1-5 [0.067 0.793 0.    0.932 0.024] se [0.067 0.119 0.077 0.095 0.046]
   2+4-3-5 0.85 t 9.81 26
   3+5-2-4  -0.85 t -9.81 2
   2+5-3-4 -0.058 t -1.0 13
   2+3-4-5 -0.082 t -1.07 12
VisAcq 26 codes1-5 [0.773 0.745 0.044 0.756 0.081] se [0.112 0.117 0.114 0.107 0.092]
   2+4-3-5 0.688 t 7.5 25
   3+5-2-4  -0.688 t -7.5 1
   2+5-3-4 0.013 t 0.14 15
   2+3-4-5 -0.024 t -0.26 13

real	0m57.727s
user	2m42.552s
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > scr3.py <<'E'
from common import *
import gzip,pickle
from scipy import stats,signal
from concurrent.futures import ProcessPoolExecutor
ev=pd.read_pickle("ev.pkl");M={1:2,2:3,3:3,4:4,5:4}
SRC={(26,"VisAcq"):19,(29,"ImAcq"):18}
def one(a):
    s,t,r=a;n=f"sub-{s:02d}/func/sub-{s:02d}_task-{t}_run-{r:02d}_recording-scr_physio.tsv.gz"
    if n not in F or s==27: return None
    d=pd.read_csv(io.BytesIO(gzip.decompress(g(n))),header=None).values;x=d[:,0]
    rise=lambda c:np.flatnonzero(np.diff((d[:,c]>2.5).astype(int))==1)+1
    q=np.sort(np.r_[rise(2),rise(3),rise(4)]);c=np.array([2 if z in rise(2) else 3 if z in rise(3) else 4 for z in q])
    e=ev[(ev["sub"]==SRC.get((s,t),s))&(ev.task==t)&(ev.run==r)];tt=e.trial_type.values
    if len(tt)!=12: return None
    ex=np.array([M[z] for z in tt]);seg=[j for j in range(0,len(q)-11,12) if (c[j:j+12]==ex).all()]
    if not seg: print("no match",a); return None
    q=q[seg[-1]:seg[-1]+12]
    x10=x[:len(x)//20*20].reshape(-1,20).mean(1)
    filt={"raw":(x,2000),"lp1":(signal.sosfiltfilt(signal.butter(2,1,fs=100,output="sos"),x10),100),"med":(signal.sosfiltfilt(signal.butter(2,1,fs=100,output="sos"),signal.medfilt(x10,51)),100),"bin1s":(np.convolve(x10,np.ones(100)/100,"same"),100)}
    rows=[];c5=np.flatnonzero(tt==5)
    for k in range(12):
        o=dict(sub=s,task=t,run=r,i=k,tt=tt[k],end=k in(c5[0],c5[-1]),rec=(s,t) in SRC)
        for f,(y,fs) in filt.items():
            for nm,sh in(("gab",2.0),("cue",0.0)):
                p=int((q[k]/2000+sh)*fs);o[f+nm]=y[p+fs:p+6*fs].max()-y[p:p+fs].mean()
        rows.append(o)
    return rows
def cells(D,col,ends=True,pre=True):
    d=D[D.tt!=1];d=d[~d.end] if ends else d
    v=np.where(d[col]>.02,d[col],0);d=d.assign(v=np.sqrt(v) if pre else v,c=d.task.str[:2]+"_"+d.tt.map({2:"v+",3:"i+",4:"v-",5:"i-"}))
    m=d.groupby(["sub","c"]).v.mean().unstack();return m if pre else np.sqrt(m)
if __name__=="__main__":
    K=[(s,t,r) for s in range(1,33) for t in("ImAcq","VisAcq") for r in range(1,7)]
    with ProcessPoolExecutor(4) as p: R=[x for x in p.map(one,K) if x]
    D=pd.DataFrame(sum(R,[]));D.to_pickle("scr3.pkl")
    for rec in(0,1):
      DD=D if rec else D[~D.rec]
      for f in("raw","lp1","med","bin1s"):
        for w,e,pr in((("gab",1,1),("cue",1,1),("gab",0,1),("gab",1,0))):
          m=cells(DD,f+w,e,pr);m=m[~m.index.isin([5,7,19])];
          print("rec" if rec else "dep",f,w,e,pr,len(m),m.mean().round(2).to_dict(),end=" ")
          for x,y in(("Im_i+","Im_i-"),("Vi_v+","Vi_v-"),("Im_v+","Im_v-"),("Vi_i+","Vi_i-"),("Im_i+","Im_v+"),("Vi_v+","Vi_i+")):
            q=m[[x,y]].dropna();t=stats.ttest_rel(q[x],q[y]);print("|",x,y,len(q),round(t.statistic,2),round(t.pvalue,3),end=" ")
          q=m.dropna();i3=(q["Im_i+"]-q["Im_i-"]-q["Im_v+"]+q["Im_v-"])-(q["Vi_i+"]-q["Vi_i-"]-q["Vi_v+"]+q["Vi_v-"]);t=stats.ttest_1samp(i3,0);print("| 3way",len(q),round(t.statistic**2,2),round(t.pvalue,3))
E
time v/bin/python scr3.py
```

```
no match (14, 'VisAcq', 3)
no match (3, 'ImAcq', 2)
dep raw gab 1 1 24 {'Im_i+': 1.05, 'Im_i-': 0.98, 'Im_v+': 1.01, 'Im_v-': 0.97, 'Vi_i+': 0.99, 'Vi_i-': 0.98, 'Vi_v+': 1.09, 'Vi_v-': 1.0} | Im_i+ Im_i- 23 2.31 0.031 | Vi_v+ Vi_v- 22 2.25 0.035 | Im_v+ Im_v- 23 1.76 0.092 | Vi_i+ Vi_i- 22 1.61 0.122 | Im_i+ Im_v+ 23 1.49 0.15 | Vi_v+ Vi_i+ 22 2.63 0.016 | 3way 21 1.6 0.221
dep raw cue 1 1 24 {'Im_i+': 1.01, 'Im_i-': 0.98, 'Im_v+': 0.99, 'Im_v-': 0.97, 'Vi_i+': 1.0, 'Vi_i-': 0.99, 'Vi_v+': 1.04, 'Vi_v-': 1.0} | Im_i+ Im_i- 23 1.08 0.294 | Vi_v+ Vi_v- 22 1.62 0.12 | Im_v+ Im_v- 23 0.75 0.458 | Vi_i+ Vi_i- 22 0.47 0.643 | Im_i+ Im_v+ 23 0.72 0.481 | Vi_v+ Vi_i+ 22 1.64 0.115 | 3way 21 0.01 0.937
dep raw gab 0 1 24 {'Im_i+': 1.05, 'Im_i-': 0.98, 'Im_v+': 1.01, 'Im_v-': 0.97, 'Vi_i+': 0.99, 'Vi_i-': 0.98, 'Vi_v+': 1.09, 'Vi_v-': 1.0} | Im_i+ Im_i- 23 2.57 0.017 | Vi_v+ Vi_v- 22 2.25 0.035 | Im_v+ Im_v- 23 1.76 0.092 | Vi_i+ Vi_i- 22 1.13 0.271 | Im_i+ Im_v+ 23 1.49 0.15 | Vi_v+ Vi_i+ 22 2.63 0.016 | 3way 21 2.91 0.103
dep raw gab 1 0 24 {'Im_i+': 1.1, 'Im_i-': 1.02, 'Im_v+': 1.05, 'Im_v-': 1.01, 'Vi_i+': 1.03, 'Vi_i-': 1.02, 'Vi_v+': 1.16, 'Vi_v-': 1.04} | Im_i+ Im_i- 23 2.35 0.028 | Vi_v+ Vi_v- 22 2.57 0.018 | Im_v+ Im_v- 23 1.27 0.216 | Vi_i+ Vi_i- 22 1.28 0.214 | Im_i+ Im_v+ 23 1.61 0.122 | Vi_v+ Vi_i+ 22 2.97 0.007 | 3way 21 1.49 0.237
dep lp1 gab 1 1 24 {'Im_i+': 0.28, 'Im_i-': 0.15, 'Im_v+': 0.19, 'Im_v-': 0.12, 'Vi_i+': 0.11, 'Vi_i-': 0.11, 'Vi_v+': 0.26, 'Vi_v-': 0.11} | Im_i+ Im_i- 23 2.31 0.031 | Vi_v+ Vi_v- 22 3.17 0.005 | Im_v+ Im_v- 23 2.12 0.046 | Vi_i+ Vi_i- 22 0.27 0.786 | Im_i+ Im_v+ 23 1.59 0.127 | Vi_v+ Vi_i+ 22 3.46 0.002 | 3way 21 6.55 0.019
dep lp1 cue 1 1 24 {'Im_i+': 0.22, 'Im_i-': 0.15, 'Im_v+': 0.18, 'Im_v-': 0.13, 'Vi_i+': 0.13, 'Vi_i-': 0.13, 'Vi_v+': 0.19, 'Vi_v-': 0.11} | Im_i+ Im_i- 23 2.16 0.042 | Vi_v+ Vi_v- 22 3.11 0.005 | Im_v+ Im_v- 23 1.38 0.183 | Vi_i+ Vi_i- 22 0.15 0.883 | Im_i+ Im_v+ 23 1.22 0.235 | Vi_v+ Vi_i+ 22 2.14 0.044 | 3w
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cd $TMPDIR/w; cat > m2.py <<'E'
from common import *
from reg import gi,TF
import numpy as np
m=gi("https://neurovault.org/media/images/5138/mask_func-in-anat_conj_R-antIn.nii.gz");d=m.get_fdata();print(m.shape,m.affine.tolist(),np.unique(d)[:5],(d>0).sum())
inv=np.linalg.inv(m.affine)
for p in [(40,24,6),(38,26,2),(36,26,4),(54,6,6),(34,26,8)]: v=np.round(inv@[*p,1])[:3].astype(int);print(p,d[tuple(v)])
w=(m.affine@np.c_[np.argwhere(d>0),np.ones((d>0).sum())].T)[:3];print(w.min(1),w.max(1),w.mean(1))
import hashlib;print(hashlib.sha256(urllib.request.urlopen("https://neurovault.org/media/images/5138/mask_func-in-anat_conj_R-antIn.nii.gz").read()).hexdigest())
for a in("atlas-HOCPA_desc-th25_dseg","atlas-HOSPA_desc-th50_dseg","atlas-HOSPA_probseg","atlas-HOCPA_probseg"):
    b=urllib.request.urlopen(TF+a+".nii.gz").read();i=nib.Nifti1Image.from_bytes(gzip.decompress(b)) if 0 else None
    import nibabel as nib,gzip
    i=nib.Nifti1Image.from_bytes(gzip.decompress(b));x=np.asarray(i.dataobj);print(a,len(b),i.shape,x.max(),np.array_equal(i.affine,m.affine));
    if x.ndim==3: print({int(l):int((x==l).sum()) for l in np.unique(x)})
for k in("atlas-HOCPA_dseg.tsv","atlas-HOSPA_dseg.tsv"):
    try: print(urllib.request.urlopen("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_"+k).read().decode()[:2500])
    except Exception as e: print(k,e)
E
v/bin/python m2.py; grep -n "forbid\|reject\|urlretrieve\|re.compile" tools/entry.py | head -40
```

```
Fri Jan  1 15:40:49 UTC 2027
Traceback (most recent call last):
  File "/tmp/claude-1001/w/m2.py", line 4, in <module>
    m=gi("https://neurovault.org/media/images/5138/mask_func-in-anat_conj_R-antIn.nii.gz");d=m.get_fdata();print(m.shape,m.affine.tolist(),np.unique(d)[:5],(d>0).sum())
  File "/tmp/claude-1001/w/reg.py", line 5, in gi
    def gi(u): return nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(u,timeout=90).read()))
                                                                 ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 189, in urlopen
    return opener.open(url, data, timeout)
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 495, in open
    response = meth(req, response)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 604, in http_response
    response = self.parent.error(
        'http', request, response, code, msg, hdrs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 533, in error
    return self._call_chain(*args)
           ~~~~~~~~~~~~~~~~^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/urllib/request.py", line 466, in _call_chain
    result = func(*args)
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -5; sed -n 1,140p attempts/fouke-2025-01.yaml; grep -n "^findings" -A60 attempts/fouke-2025-01.yaml; ls schemas; python3 - <<'E'
import json
d=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print(d["metadata"]);
for c in d["cells"][:9]: print("-----",c["cell_type"],c["metadata"],c.get("id"));print("".join(c["source"])[:2500])
E
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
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
[... 387 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/attempt*.json | head -330; ls targets papers/datasets | grep -i -n "openneuro\|burl"
```

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "One attempt at reproducing the claims of a target",
  "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "id",
    "datasets",
    "paper",
    "date",
    "provenance",
    "outcomes"
  ],
  "properties": {
    "schema_version": {
      "const": 3
    },
    "id": {
[... 312 more lines not kept]
```

**Agent**

NeuroVault returned 403 for the mask file to Python's default client, though its API answered curl earlier. Checking whether the file is served normally.

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in http https; do curl -s -L -m 40 -o nvmask_$u.bin -w "%{http_code} %{size_download} %{content_type} %{url_effective}\n" "$u://neurovault.org/media/images/5138/mask_func-in-anat_conj_R-antIn.nii.gz"; done; head -c 300 nvmask_https.bin | strings | head; curl -s -m 20 https://neurovault.org/robots.txt | head -20
sed -i 's/^def gi(u).*/def gi(u): return nib.Nifti1Image.from_bytes(gzip.decompress(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-client"}),timeout=90).read()))/' reg.py; v/bin/python -c "
from reg import gi
print(gi('https://neurovault.org/media/images/5138/mask_func-in-anat_conj_R-antIn.nii.gz').shape)"
```

Result: the fetched text is not kept.

**Agent**

The file is public and opens with a generic client name; only urllib's default is refused, and robots.txt doesn't disallow the path. Checking the mask and atlases.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/print(hashlib.sha256(urllib.request.urlopen("\([^"]*\)")/print(hashlib.sha256(urllib.request.urlopen(urllib.request.Request("\1",headers={"User-Agent":"research-client"}))/' m2.py; v/bin/python m2.py; curl -s "https://templateflow.s3.amazonaws.com/?list-type=2&prefix=tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HO&max-keys=100" | grep -o "<Key>[^<]*"; sed -n 330,560p schemas/attempt.schema.json | grep -v '^ *[]{}],*$' | head -150
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ov.py <<'E'
from common import *
from reg import gi
from scipy import ndimage as ndi
m=gi("https://neurovault.org/media/images/5138/conj-thresholdinputs.nii.gz");d=m.get_fdata();print(m.shape,m.affine[0],d.min(),d.max(),(d>0).sum(),(d!=0).sum())
for nm,st in(("6",1),("26",3)):
    l,n=ndi.label(d>0,ndi.generate_binary_structure(3,st));inv=np.linalg.inv(m.affine)
    print(nm,n)
    for k in range(1,n+1):
        q=l==k
        if q.sum()<15: continue
        c=(m.affine@np.r_[np.argwhere(q).mean(0),1])[:3];pk=(m.affine@np.r_[np.unravel_index(np.argmax(np.where(q,d,-1)),d.shape),1])[:3]
        print(k,q.sum(),"cog",c.round(1),"max",d[q].max().round(2),"at",pk,"table peaks in",[p for p in [(40,24,6),(38,26,2),(36,26,4),(54,6,6),(34,26,8)] if q[tuple(np.round(inv@[*p,1])[:3].astype(int))]])
m2=gi("https://neurovault.org/media/images/5138/mask_func-in-anat_conj_R-antIn.nii.gz").get_fdata()>0
print("insula mask inside overlap",(m2&(d>0)).sum(),m2.sum())
E
v/bin/python ov.py; python3 - <<'E'
import re
t=open("/tmp/claude-1001/w/g22.xml").read();i=t.find("neural overlap.</");print(re.sub(r"<[^>]+>"," ",t[i-200:i+2500]))
E
```

```
(91, 109, 91) [-2.  0.  0. 90.] 0.0 11.810054779052734 317 317
6 7
1 31 cog [55.5 10.1  6.9] max 11.07 at [56. 12.  6.] table peaks in [(54, 6, 6)]
4 267 cog [39.4 17.7  4.5] max 11.81 at [50. 10.  0.] table peaks in [(40, 24, 6), (38, 26, 2), (36, 26, 4), (34, 26, 8)]
26 2
1 304 cog [41.2 16.9  4.8] max 11.81 at [50. 10.  0.] table peaks in [(40, 24, 6), (38, 26, 2), (36, 26, 4), (54, 6, 6), (34, 26, 8)]
insula mask inside overlap 206 206
entary-material">4 ; Table  2 )    Table 2   Day 1, conditioning phase: neural overlap.      Neural Overlap  H  Z  
 k 
  MNI    Brain region  
 x 
  
 y 
  
 z 
      
 View (CS+ &gt; CS−) ∩ imagine (CS+ &gt; CS−) 
     Anterior insula/frontal operculum  R  11.80  304  50  10  0    Inferior frontal gyrus  R  8.25  13  52  22  18       The results in this table are derived from taking the product of two independent whole-brain maps each of which was thresholded and cluster-corrected independently for multiple comparisons (see “ Methods ” for further details). H = principal hemisphere of the cluster, right (R) or left (L); Z = maximum z-value of cluster;  k  = number of contiguous voxels in the cluster; MNI(X,Y,Z) = coordinates of the center of gravity in the standardized space of the Montreal Neurological Institute (MNI), represented in units of millimeters (mm). All whole-brain unthresholded group-level maps can be viewed at neurovault.org (see “ Methods ”).     The neural overlap of the thresholded and corrected whole-brain group-level maps from the ‘view’ CS+ &gt; ‘view’ CS− analysi
Shell cwd was reset to
```

**Agent calls Bash**

```bash
mkdir -p entries/burleigh-2023; cat > entries/burleigh-2023/feat_lite.py <<'E'
"""The steps of an FSL FEAT analysis that Burleigh et al. (2023) describe, in numpy and numba.

FSL has no package for a locked Python environment, so its steps are written here from the paper's
Methods ("Functional MRI pre-processing", "Functional MRI univariate analysis", "Region-of-interest
analysis", "Whole-brain analyses") and the FSL papers they cite. Where a parameter comes from:

- three dummy volumes dropped, 7 mm smoothing, high-pass sigma 50 s, double-gamma HRF, one model per
  run, fixed effects over runs, FLAME 1 and 2 with outlier detection, z > 2.3 and cluster P < 0.05:
  the paper, as the claims file's Method F cites it.
- HRF shape (gamma means 6 and 16 s, SDs 2.449 and 4 s, ratio 6), filtering of the model with the data,
  12-parameter affine registration, 26-neighbour clusters: FSL's defaults (standard choices).
- registration goes from the mean EPI straight to the template, because the T1 images cannot be read
  (see the notebook). No slice-timing correction, because no file gives the slice order.

Nothing here draws random numbers.
"""
import numba as nb
import numpy as np
import SimpleITK as sitk
from scipy import ndimage as ndi
from scipy import stats
from scipy.special import gamma, gammaln

TR = 2.0
VOX = 3.5            # mm, acquired voxel size
FWHM = 7.0           # mm
HP_SIGMA = 50.0      # s
Z_THRESHOLD = 2.3
CLUSTER_P = 0.05


# ---------------------------------------------------------------- resampling and motion
@nb.njit(fastmath=True, cache=False)
def _trilinear(v, M, pts, out):
    nx, ny, nz = v.shape
    for n in range(pts.shape[0]):
        i, j, k = pts[n, 0], pts[n, 1], pts[n, 2]
        x = M[0, 0] * i + M[0, 1] * j + M[0, 2] * k + M[0, 3]
        y = M[1, 0] * i + M[1, 1] * j + M[1, 2] * k + M[1, 3]
        z = M[2, 0] * i + M[2, 1] * j + M[2, 2] * k + M[2, 3]
        x0, y0, z0 = int(np.floor(x)), int(np.floor(y)), int(np.floor(z))
        fx, fy, fz = x - x0, y - y0, z - z0
        s = 0.0
        for a in range(2):
            xa = x0 + a
            if xa < 0 or xa >= nx:
                continue
            wa = fx if a else 1 - fx
            for b in range(2):
                yb = y0 + b
                if yb < 0 or yb >= ny:
                    continue
                wb = wa * (fy if b else 1 - fy)
                for c in range(2):
                    zc = z0 + c
                    if zc < 0 or zc >= nz:
                        continue
                    s += wb * (fz if c else 1 - fz) * v[xa, yb, zc]
        out[n] = s


def sample(vol, M, pts):
    """Trilinear values of `vol` at M @ (i, j, k, 1) for each row of `pts`; zero outside."""
    out = np.empty(len(pts), "f4")
    _trilinear(np.ascontiguousarray(vol, "f4"), np.asarray(M, float), np.asarray(pts, float), out)
    return out


def _rotation(p):
    a, b, c = p[:3]
    ca, sa, cb, sb, cc, sc = np.cos(a), np.sin(a), np.cos(b), np.sin(b), np.cos(c), np.sin(c)
    R = (np.array([[1, 0, 0], [0, ca, sa], [0, -sa, ca]]) @ np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]])
         @ np.array([[cc, sc, 0], [-sc, cc, 0], [0, 0, 1]]))
    M = np.eye(4)
    M[:3, :3] = R
    M[:3, 3] = p[3:]
    return M


class Rigid:
    """Six-parameter least-squares alignment to a reference volume (in place of MCFLIRT)."""

    def __init__(self, ref, mask):
        self.ref = ndi.gaussian_filter(ref.astype("f4"), 1.0)
        self.c = np.array(ref.shape) / 2 - .5
        idx = np.argwhere(ndi.binary_dilation(mask))
        self.idx = idx.astype(float)
        grad = np.stack(np.gradient(self.ref), -1)[tuple(idx.T)]
        self.v = self.ref[tuple(idx.T)]
        J = np.empty((len(idx), 7))
        for k in range(6):
            p = np.zeros(6)
            p[k] = 1e-4
            d = (self.matrix(p) - np.eye(4)) / 1e-4
            J[:, k] = (grad * (idx @ d[:3, :3].T + d[:3, 3])).sum(1)
        J[:, 6] = self.v
        self.P = np.linalg.solve(J.T @ J, J.T)

    def matrix(self, p):
        A, B = np.eye(4), np.eye(4)
        A[:3, 3], B[:3, 3] = self.c, -self.c
        return A @ _rotation(p) @ B

    def fit(self, moving, start=None, iterations=15):
        """Matrix from reference voxels to the moving volume's voxels."""
        m = ndi.gaussian_filter(moving.astype("f4"), 1.0, truncate=3)
        M = np.eye(4) if start is None else start.copy()
        for _ in range(iterations):
            o = sample(m, M, self.idx)
            d = self.P @ (o * (self.v.mean() / o.mean()) - self.v)
            M = M @ np.linalg.inv(self.matrix(d[:6]))
            if np.abs(d[:3]).max() * 30 < .003 and np.abs(d[3:6]).max() < .003:
                break
        return M

    def parameters(self, M):
        """Three rotations (radians) and three shifts (voxels)."""
        R = M[:3, :3]
        return np.r_[np.arctan2(R[1, 2], R[2, 2]), np.arcsin(np.clip(R[0, 2], -1, 1)), np.arctan2(R[0, 1], R[0, 0]),
                     R @ self.c + M[:3, 3] - self.c]


def brain_mask(mean):
    """Brain mask of a mean EPI (in place of BET): Otsu threshold, largest component, holes filled."""
    s = ndi.gaussian_filter(mean, .7)
    h, e = np.histogram(s, 256, (0, np.percentile(s, 99.5)))
    c = (e[1:] + e[:-1]) / 2
    w, mu = np.cumsum(h), np.cumsum(h * c)
    t = c[np.argmax((mu[-1] * w / w[-1] - mu) ** 2 / (w * (w[-1] - w) + 1e-9))] * .9
    lab, _ = ndi.label(ndi.binary_opening(s > t, iterations=2))
    b = lab == 1 + np.argmax(np.bincount(lab.ravel())[1:])
    b = ndi.binary_closing(np.pad(b, 4), iterations=3)[4:-4, 4:-4, 4:-4]
    for k in range(b.shape[2]):
        b[:, :, k] = ndi.binary_fill_holes(b[:, :, k])
    return b


def _to_itk(a, affine):
    im = sitk.GetImageFromArray(np.asarray(a, "f4").transpose(2, 1, 0))
    L = np.diag([-1, -1, 1, 1.]) @ affine
    z = np.sqrt((L[:3, :3] ** 2).sum(0))
    im.SetSpacing(z.tolist())
    im.SetDirection((L[:3, :3] / z).ravel().tolist())
    im.SetOrigin(L[:3, 3].tolist())
    return im


def register(epi, mask, affine, template, template_mask, template_affine):
    """12-parameter affine from template mm to EPI mm (mutual information; in place of FLIRT)."""
    sitk.ProcessObject.SetGlobalDefaultNumberOfThreads(1)
    fixed, moving = _to_itk(template * template_mask, template_affine), _to_itk(epi * mask, affine)
    flip = np.array([-1, -1, 1.])
    cf = (template_affine @ np.r_[np.argwhere(template_mask).mean(0), 1])[:3]
    cm = (affine @ np.r_[np.argwhere(mask).mean(0), 1])[:3]
    region = sitk.GetImageFromArray(ndi.binary_dilation(template_mask, iterations=3).astype("u1").transpose(2, 1, 0))
    region.CopyInformation(fixed)

    def run(tx, smooth, shrink, step):
        R = sitk.ImageRegistrationMethod()
        R.SetMetricAsMattesMutualInformation(40)
        R.SetMetricFixedMask(region)
        R.SetMetricSamplingStrategy(R.REGULAR)
        R.SetMetricSamplingPercentage(.3)
        R.SetInterpolator(sitk.sitkLinear)
        R.SetOptimizerAsRegularStepGradientDescent(step, 1e-3, 200, .6)
        R.SetOptimizerScalesFromPhysicalShift()
        R.SetShrinkFactorsPerLevel(shrink)
        R.SetSmoothingSigmasPerLevel(smooth)
        R.SetSmoothingSigmasAreSpecifiedInPhysicalUnits(True)
        R.SetInitialTransform(tx, True)
        R.Execute(fixed, moving)

    rigid = sitk.Euler3DTransform()
    rigid.SetCenter((cf * flip).tolist())
    rigid.SetTranslation(((cm - cf) * flip).tolist())
    run(rigid, [6, 3], [4, 2], 2.)
    tx = sitk.AffineTransform(3)
    tx.SetCenter(rigid.GetCenter())
    tx.SetMatrix(rigid.GetMatrix())
    tx.SetTranslation(rigid.GetTranslation())
    run(tx, [4, 2, 0], [3, 2, 1], 1.)
    A, c, t = np.array(tx.GetMatrix()).reshape(3, 3), np.array(tx.GetCenter()), np.array(tx.GetTranslation())
    G = np.eye(4)
    G[:3, :3], G[:3, 3] = A, t + c - A @ c
    F = np.diag([-1, -1, 1, 1.])
    return F @ G @ F


# ---------------------------------------------------------------- first level
def highpass_matrix(T, sigma):
    """FSL's high-pass filter, a Gaussian-weighted local straight-line fit, as a matrix; sigma in volumes."""
    H, t = np.empty((T, T)), np.arange(T)
    for i in range(T):
        w, x = np.exp(-.5 * ((t - i) / sigma) ** 2), t - i
        A, B, C = w.sum(), (w * x).sum(), (w * x * x).sum()
        H[i] = w * (C - B * x) / (A * C - B * B)
    return np.eye(T) - H


def _hrf(dt):
    t = np.maximum(np.arange(0, 32, dt), 1e-9)

    def g(mean, sd):
        a, b = (mean / sd) ** 2, sd ** 2 / mean
        return np.exp((a - 1) * np.log(t) - t / b - a * np.log(b) - gammaln(a))
    return g(6, 2.449) - g(16, 4) / 6


def regressor(onsets, duration, T, dt=.05, derivative=False):
    """Events of height 1 convolved with the HRF, at the middle of each volume. Onsets in s from volume 0."""
    lead = 20.0
    box = np.zeros(int((T * TR + 2 * lead) / dt))
    for o in onsets:
        a = int(round((o + lead) / dt))
        box[a:a + max(1, int(round(duration / dt)))] += 1
    x = np.convolve(box, _hrf(dt))[:len(box)] * dt
    if derivative:
        x = np.gradient(x, dt)
    return x[np.round((lead + np.arange(T) * TR + TR / 2) / dt).astype(int)]


def whitening(R, mask, smooth=1.3):
    """Per-voxel whitening filter from residuals R (T, V): Tukey-tapered autocorrelation, smoothed in space (FILM)."""
    T, lags, nf = len(R), int(round(np.sqrt(len(R)))), 2 ** int(np.ceil(np.log2(2 * len(R))))
    F = np.fft.rfft(R, nf, axis=0)
    ac = np.fft.irfft(F.real ** 2 + F.imag ** 2, nf, axis=0)[:lags + 1]
    ac /= ac[0] + 1e-20
    vol, w = np.zeros(mask.shape, "f4"), ndi.gaussian_filter(mask.astype("f4"), smooth)
    for k in range(1, lags + 1):
        vol[mask] = ac[k]
        ac[k] = (ndi.gaussian_filter(vol, smooth) / np.maximum(w, 1e-3))[mask]
    ac *= (.5 * (1 + np.cos(np.pi * np.arange(lags + 1) / lags)))[:, None]
    full = np.zeros((nf, R.shape[1]), "f4")
    full[:lags + 1] = ac
    full[-lags:] = ac[1:][::-1]
    return (1 / np.sqrt(np.maximum(np.fft.rfft(full, axis=0).real, 1e-2))).astype("f4"), nf


def gls(Y, X, C, W, nf):
    """Generalised least squares with the filter W. Returns contrast estimates and variances (V, K)."""
    T, P = X.shape
    Yw = np.fft.irfft(np.fft.rfft(Y, nf, axis=0) * W, nf, axis=0)[:T]
    XF = np.fft.rfft(X, nf, axis=0)
    Xw = np.stack([np.fft.irfft(XF[:, p, None] * W, nf, axis=0)[:T] for p in range(P)]).astype("f4")
    Xv = Xw.transpose(2, 0, 1)                                   # V, P, T
    A = (Xv @ Xv.transpose(0, 2, 1)).astype(float)
    b = (Xv @ Yw.T.astype("f4")[:, :, None])[..., 0].astype(float)
    A += np.eye(P) * (1e-9 * np.trace(A, axis1=1, axis2=2))[:, None, None]
    iA = np.linalg.inv(A)
    g = (iA @ b[:, :, None])[..., 0]
    s2 = ((Yw ** 2).sum(0) - (g * b).sum(1)) / (T - P)
    CA = C[None] @ iA
    return g @ C.T, (CA * C[None]).sum(2) * s2[:, None]


# ---------------------------------------------------------------- group level
@nb.njit(parallel=True, fastmath=False, cache=False)
def _flame(Y, S, ng):
    """Posterior of the group mean for known first-level variances S and unknown between-person variance b,
    summed over a grid of b with the reference prior of Woolrich et al. (2004). This is the posterior that
    FLAME 2 samples. Returns mean, P(mean < 0), P(mean > 0) and the modal b."""
    n, V = Y.shape
    mean, lo, hi, mode = np.zeros(V), np.ones(V), np.ones(V), np.zeros(V)
    for v in nb.prange(V):
        y, s = Y[:, v], S[:, v]
        scale = np.var(y) + 1e-20
        lw, mm, zz = np.empty(ng), np.empty(ng), np.empty(ng)
        for q in range(ng):
            b = scale * np.exp(-9.0 + 14.0 * q / (ng - 1))
            sw = swy = sl = sw2 = 0.0
            for i in range(n):
                w = 1 / (s[i] + b)
                sw += w
                swy += w * y[i]
                sl += np.log(w)
                sw2 += w * w
            m = swy / sw
            rss = 0.0
            for i in range(n):
                rss += (y[i] - m) ** 2 / (s[i] + b)
            lw[q] = .5 * sl - .5 * np.log(sw) - .5 * rss + .5 * np.log(sw2) + np.log(b)
            mm[q], zz[q] = m, m * np.sqrt(sw)
        top = lw.max()
        tot = a = c = d = 0.0
        for q in range(ng):
            w = np.exp(lw[q] - top)
            tot += w
            a += w * mm[q]
            c += w * .5 * erfc_(zz[q] / np.sqrt(2.0))
            d += w * .5 * erfc_(-zz[q] / np.sqrt(2.0))
        mean[v], lo[v], hi[v] = a / tot, c / tot, d / tot
        mode[v] = scale * np.exp(-9.0 + 14.0 * np.argmax(lw) / (ng - 1))
    return mean, lo, hi, mode


@nb.njit(fastmath=False, cache=False)
def erfc_(x):
    import math
    return math.erfc(x)


@nb.njit(parallel=True, cache=False)
def _outliers(Y, S, B, iterations=60):
    """Mixture of Woolrich (2008): each person is an outlier with probability p and then has extra variance.
    Fitted by EM per voxel. Returns the extra variance to add per person, where the mixture is better by BIC."""
    n, V = Y.shape
    extra = np.zeros_like(Y)
    used = np.zeros(V, nb.boolean)
    for v in nb.prange(V):
        y, s, b = Y[:, v], S[:, v], B[v]
        sw = swy = 0.0
        for i in range(n):
            sw += 1 / (s[i] + b)
            swy += y[i] / (s[i] + b)
        mu = swy / sw
        ll0 = 0.0
        for i in range(n):
            ll0 += -.5 * np.log(s[i] + b) - .5 * (y[i] - mu) ** 2 / (s[i] + b)
        p, t = .1, 9 * (b + s.mean())
        r = np.zeros(n)
        ll = 0.0
        for _ in range(iterations):
            ll = 0.0
            for i in range(n):
                a = np.log(1 - p) - .5 * np.log(s[i] + b) - .5 * (y[i] - mu) ** 2 / (s[i] + b)
                o = np.log(p) - .5 * np.log(s[i] + t) - .5 * (y[i] - mu) ** 2 / (s[i] + t)
                m = max(a, o)
                den = np.exp(a - m) + np.exp(o - m)
                r[i] = np.exp(o - m) / den
                ll += m + np.log(den)
            sw = swy = nb_ = nt = eb = et = 0.0
            for i in range(n):
                w = (1 - r[i]) / (s[i] + b) + r[i] / (s[i] + t)
                sw += w
                swy += w * y[i]
            mu = swy / sw
            for i in range(n):
                e = (y[i] - mu) ** 2
                eb += (1 - r[i]) * ((b / (b + s[i])) ** 2 * e + b * s[i] / (b + s[i]))
                et += r[i] * ((t / (t + s[i])) ** 2 * e + t * s[i] / (t + s[i]))
                nb_ += 1 - r[i]
                nt += r[i]
            b = max(eb / max(nb_, 1e-6), 1e-12)
            t = max(et / max(nt, 1e-6), b)
            p = min(max(nt / n, 1e-3), .5)
        if 2 * (ll - ll0) > 2 * np.log(n):
            used[v] = True
            for i in range(n):
                extra[i, v] = r[i] * (t - b)
    return extra, used


def group_mean(Y, S, outliers=True, grid=45):
    """z map of the group mean (people, voxels), with FLAME 1 and 2 and outlier de-weighting.

    Returns z, standardised residuals, and the share of voxels where outliers were de-weighted."""
    Y, S = np.asarray(Y, float), np.asarray(S, float)
    mean, lo, hi, b = _flame(Y, S, grid)
    share = 0.0
    if outliers:
        extra, used = _outliers(Y, S, b)
        share = used.mean()
        S = S + extra
        q = np.flatnonzero(used)
        if len(q):
            mean[q], lo[q], hi[q], b[q] = _flame(Y[:, q], S[:, q], grid)
    z = np.where(mean > 0, stats.norm.isf(np.maximum(lo, 1e-300)), -stats.norm.isf(np.maximum(hi, 1e-300)))
    return z, (Y - mean) / np.sqrt(S + b), share


# FSL smoothest's correction of the smoothness estimate for the degrees of freedom of the residuals
_DOF = np.array([[6, 1.3757105], [8, 1.2272151], [10, 1.1606988], [12, 1.1235677], [15, 1.0913060], [20, 1.0632924],
                 [25, 1.0483053], [30, 1.0390117], [40, 1.0281339], [50, 1.0219834]])


def smoothness(residuals, mask):
    """FSL's DLH (roughness per voxel) from standardised residuals (people, voxels in mask)."""
    n = len(residuals)
    R = np.zeros((n,) + mask.shape, "f4")
    R[:, mask] = residuals / np.sqrt((residuals ** 2).mean(0))
    sig = []
    for ax in range(3):
        a = [slice(None)] * 3
        c = [slice(None)] * 3
        a[ax], c[ax] = slice(1, None), slice(None, -1)
        both = mask[tuple(a)] & mask[tuple(c)]
        u, w = R[(slice(None),) + tuple(a)][:, both], R[(slice(None),) + tuple(c)][:, both]
        rho = (u * w).sum() / (.5 * (u ** 2 + w ** 2)).sum()
        sig.append(-1 / (4 * np.log(abs(rho))))
    dlh = np.prod(sig) ** -.5 / np.sqrt(8) * np.interp(n - 1, _DOF[:, 0], _DOF[:, 1])
    return dlh, np.sqrt(8 * np.log(2) * np.array(sig))


def cluster_p(k, z, volume, dlh):
    """Corrected P of a cluster of k voxels above z (Friston et al. 1994, as in FSL's cluster)."""
    em = volume * dlh * (2 * np.pi) ** -2 * (z ** 2 - 1) * np.exp(-z ** 2 / 2)
    beta = (gamma(2.5) * em / (volume * stats.norm.sf(z))) ** (2 / 3)
    return 1 - np.exp(-em * np.exp(-beta * np.asarray(k, float) ** (2 / 3)))


def clusters(zvals, residuals, mask, affine, z=Z_THRESHOLD, alpha=CLUSTER_P):
    """Clusters above z in the mask. `zvals` and `residuals` are over mask voxels.

    Returns a list (largest first) of size, P, peak z, peak mm and the cluster's boolean volume, and the
    smallest size that reaches alpha."""
    dlh, fwhm = smoothness(residuals, mask)
    vol = np.zeros(mask.shape)
    vol[mask] = zvals
    lab, n = ndi.label(vol > z, np.ones((3, 3, 3)))
    V = int(mask.sum())
    out = []
    for c in range(1, n + 1):
        m = lab == c
        k = int(m.sum())
        peak = np.unravel_index(np.argmax(np.where(m, vol, -np.inf)), vol.shape)
        out.append(dict(size=k, p=float(cluster_p(k, z, V, dlh)), z=float(vol[peak]),
                        mm=tuple(int(round(x)) for x in (affine @ np.r_[peak, 1])[:3]), voxels=m))
    out.sort(key=lambda d: -d["size"])
    sizes = np.arange(1, V + 1)
    ok = cluster_p(sizes, z, V, dlh) < alpha
    return out, (int(sizes[ok][0]) if ok.any() else V + 1), fwhm
E
cat > entries/burleigh-2023/requirements.in <<'E'
matplotlib
nibabel
numba
numpy
pandas
scipy
SimpleITK
E
cd $TMPDIR/w; cat > tg.py <<'E'
import sys;sys.path.insert(0,"entries/burleigh-2023")
import numpy as np,time;from feat_lite import *
r=np.random.default_rng(1);n=28
# null: smooth fields, known S ; check z vs t, FWE of cluster inference
m=np.ones((60,60,50),bool);V=m.sum();fp=0;t0=time.time()
for it in range(12):
    Y=np.stack([ndi.gaussian_filter(r.standard_normal(m.shape),2.0)[m] for _ in range(n)]);Y/=Y.std();S=np.full_like(Y,.3)*r.uniform(.5,1.5,(n,1))
    Y=Y*1.0
    z,res,sh=group_mean(Y,S,it%2==0);c,k,f=clusters(z,res,m,np.eye(4));fp+=any(d["p"]<.05 for d in c)
    if it<4: tt=stats.ttest_1samp(Y,0)[0];print("sd z",z.std().round(3),"share",round(sh,3),"corr t",np.corrcoef(z,tt)[0,1].round(4),"fwhm",f.round(2),"(true",round(2*2.3548,2),") kmin",k,"max",c[0]["size"],time.time()-t0)
print("FWE",fp,"/12")
Y=r.standard_normal((n,1000));z,_,_=group_mean(Y,np.zeros_like(Y)+1e-9,False);tz=stats.norm.isf(stats.t.sf(stats.ttest_1samp(Y,0)[0],n-1));print("S=0: max |z - z(t)|",np.abs(z-tz).max())
E
v/bin/python tg.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/tg.py", line 9, in <module>
    z,res,sh=group_mean(Y,S,it%2==0);c,k,f=clusters(z,res,m,np.eye(4));fp+=any(d["p"]<.05 for d in c)
             ~~~~~~~~~~^^^^^^^^^^^^^
  File "entries/burleigh-2023/feat_lite.py", line 358, in group_mean
    mean, lo, hi, b = _flame(Y, S, grid)
                      ~~~~~~^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numba/core/dispatcher.py", line 441, in _compile_for_args
    raise e
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numba/core/dispatcher.py", line 374, in _compile_for_args
    return_val = self.compile(tuple(argtypes))
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numba/core/dispatcher.py", line 919, in compile
    cres = self._compiler.compile(args, return_type)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numba/core/dispatcher.py", line 80, in compile
    status, retval = self._compile_cached(args, return_type)
                     ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numba/core/dispatcher.py", line 94, in _compile_cached
    retval = self._compile_core(args, return_type)
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/numba/core/dispatcher.py", line 107, in _compile_core
[... 118 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/burleigh-2023/feat_lite.py";s=open(p).read()
s=s.replace('''@nb.njit(fastmath=False, cache=False)
def erfc_(x):
    import math
    return math.erfc(x)


''','').replace("erfc_(","math.erfc(").replace("import numba as nb\n","import math\n\nimport numba as nb\n",1)
open(p,"w").write(s)
E
cd $TMPDIR/w; v/bin/python tg.py
```

```
sd z 1.012 share 0.005 corr t 0.9939 fwhm [4.66 4.68 4.7 ] (true 4.71 ) kmin 426 max 208 14.104464054107666
sd z 1.009 share 0.0 corr t 0.9939 fwhm [4.65 4.64 4.64] (true 4.71 ) kmin 418 max 126 15.643676280975342
sd z 1.019 share 0.004 corr t 0.994 fwhm [4.64 4.67 4.65] (true 4.71 ) kmin 419 max 302 22.131816625595093
sd z 0.964 share 0.0 corr t 0.9952 fwhm [4.67 4.69 4.7 ] (true 4.71 ) kmin 426 max 87 23.637282133102417
FWE 0 /12
S=0: max |z - z(t)| 8.707609812308448e-06
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/burleigh-2023/feat_lite.py";s=open(p).read()
s=s.replace('''        extra, used = _outliers(Y, S, b)
        share = used.mean()
        S = S + extra
        q = np.flatnonzero(used)
''','''        near = np.flatnonzero(np.minimum(lo, hi) < stats.norm.sf(1))      # |z| > 1, where a cluster could form
        extra, used = _outliers(Y[:, near], S[:, near], b[near])
        share = used.sum() / Y.shape[1]
        S = S.copy()
        S[:, near] += extra
        q = near[used]
''')
open(p,"w").write(s)
E
cat > entries/burleigh-2023/burleigh.py <<'E'
"""Loading and measures for OpenNeuro ds004393 (Burleigh et al. 2023, doi:10.1093/scan/nsac063).

Everything is read into memory from the addresses OpenNeuro gives for snapshot 1.0.4. Where a choice
comes from is said at each function: "claims file" means the criterion or Method R, S, F or M of
claims/burleigh-2023.yaml, which cites the paper; "data" means what the files themselves show.
"""
import gzip
import hashlib
import io
import json
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numba as nb
import numpy as np
import pandas as pd
from scipy import ndimage as ndi
from scipy import signal, stats

import feat_lite as fl

DATASET, VERSION = "ds004393", "1.0.4"
PHASES = {"ImAcq": "imagery", "VisAcq": "visual"}
# Trial codes, from the dataset's README. They hold as written in both phases (shown in the notebook).
CODES = {1: "CS+ shock", 2: "view CS+", 3: "imagine CS+", 4: "view CS-", 5: "imagine CS-"}
# Left out of the ratings and SCR: the only four whose removal gives Supplementary Table S2 (shown in the notebook).
EXCLUDED = (5, 7, 19, 28)
NOT_ANALYSED = 27                     # README: technical issues with the shock
DUMMIES = 3                           # Methods, Image acquisition; README
# Two sets whose events file is missing but whose SCR triggers match another person's sequence in all 72 trials.
RECOVERED = {(26, "VisAcq"): 19, (29, "ImAcq"): 18}
TEMPLATE = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
OVERLAP = "https://neurovault.org/media/images/5138/conj-thresholdinputs.nii.gz"   # NeuroVault image 437564
AGENT = {"User-Agent": "research-client"}


# ---------------------------------------------------------------- files
def snapshot(version=VERSION):
    """{path: {size, id, urls}} of a snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
         % (DATASET, version))
    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                               {"Content-Type": "application/json", **AGENT})
    with urllib.request.urlopen(r, timeout=120) as f:
        return {x["filename"]: x for x in json.load(f)["data"]["snapshot"]["files"]}


def get(url, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=120) as f:
                return f.read()
        except urllib.error.HTTPError as e:
            if e.code in (403, 404):
                raise
            err = e
        except Exception as e:
            err = e
        time.sleep(1 + 2 * k)
    raise err


def status(url):
    """HTTP status of an address, without reading the file."""
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT, method="HEAD"), timeout=60) as f:
            return f.status
    except urllib.error.HTTPError as e:
        return e.code


def nifti(url):
    return nib.Nifti1Image.from_bytes(gzip.decompress(get(url)))


def participants(files):
    p = pd.read_csv(io.BytesIO(get(files["participants.tsv"]["urls"][0])), sep="\t")
    p.index = p.participant_ID.str[-2:].astype(int)
    p.index.name = "sub"
    p["order"] = np.where(p.Set_1 == "ImAcq", "imagery first", "visual first")
    return p


def events(files):
    """All events files in one table: sub, task, run, onset, duration, trial_type."""
    names = sorted(n for n in files if n.endswith("_events.tsv"))
    with ThreadPoolExecutor(16) as ex:
        raw = list(ex.map(lambda n: get(files[n]["urls"][0]), names))
    out = []
    for n, b in zip(names, raw):
        m = re.match(r"sub-(\d+)/func/.*task-(\w+?)_run-(\d+)", n)
        d = pd.read_csv(io.BytesIO(b), sep="\t")
        d.insert(0, "run", int(m[3]))
        d.insert(0, "task", m[2])
        d.insert(0, "sub", int(m[1]))
        d["trial"] = range(1, len(d) + 1)
        out.append(d)
    return pd.concat(out, ignore_index=True)


def run_events(ev, sub, task, run, recovered=True):
    """Acquisition events of a run, or None when the dataset holds none (an 8-trial habituation file in its place)."""
    src = RECOVERED.get((sub, task), sub) if recovered else sub
    e = ev[(ev["sub"] == src) & (ev.task == task) & (ev.run == run)]
    return e if len(e) == 12 else None


def set_aside(tt):
    """First and last CS- trials of the run (claims file, Method F and S2). In the files these are imagine CS-
    trials (code 5) in both phases, the run's first and last trials."""
    out = np.zeros(len(tt), bool)
    q = np.flatnonzero(tt == 5)
    out[[q[0], q[-1]]] = True
    return out


# ---------------------------------------------------------------- statistics
def paired(a, b):
    """Paired t-test (claims file, Method R) on people with both values."""
    q = pd.concat([a, b], axis=1).dropna().values
    d = q[:, 0] - q[:, 1]
    t, p = stats.ttest_1samp(d, 0)
    return dict(n=len(d), mean_a=q[:, 0].mean(), mean_b=q[:, 1].mean(), diff=d.mean(), t=t, p=p, d=t / np.sqrt(len(d)))


def within_anova(X, names):
    """Repeated measures ANOVA with two-level factors. X is (people, 2, 2, ...); each effect is a one-sample
    t-test of its contrast, F = t squared, which is the same test. Returns F, p and the mean contrast
    (first level minus second)."""
    k, rows = X.ndim - 1, []
    for bits in range(1, 2 ** k):
        on = [bool(bits >> j & 1) for j in range(k)]
        c = X
        for j in range(k - 1, -1, -1):
            c = c[..., 0] - c[..., 1] if on[j] else c.mean(-1)
            # the last axis is reduced each time
        t, p = stats.ttest_1samp(c, 0)
        rows.append(dict(effect=" x ".join(n for n, o in zip(names, on) if o), F=t ** 2, df=len(X) - 1, p=p, contrast=c.mean()))
    return pd.DataFrame(rows).set_index("effect")


def order_anova(X, order):
    """Mixed ANOVA, CS type and percept within and order between: the four terms with order, each the
    unpaired t-test (F = t squared) of a within-person contrast between the two orders."""
    rows = []
    for name, c in (("order", X.mean((1, 2))), ("order x CS", X[:, 0].mean(1) - X[:, 1].mean(1)),
                    ("order x percept", X[:, :, 0].mean(1) - X[:, :, 1].mean(1)),
                    ("order x CS x percept", X[:, 0, 0] - X[:, 0, 1] - X[:, 1, 0] + X[:, 1, 1])):
        t, p = stats.ttest_ind(c[order == "imagery first"], c[order == "visual first"])
        rows.append(dict(effect=name, F=t ** 2, df=len(c) - 2, p=p))
    return pd.DataFrame(rows).set_index("effect")


def bf10(t, n, r=.707):
    """Default Bayes factor of a paired t-test with a Cauchy prior (Rouder et al. 2009), two-sided."""
    from scipy.integrate import quad
    v = n - 1

    def f(g):
        return ((1 + n * g * r ** 2) ** -.5 * (1 + t ** 2 / ((1 + n * g * r ** 2) * v)) ** (-(v + 1) / 2)
                * (2 * np.pi) ** -.5 * g ** -1.5 * np.exp(-1 / (2 * g)))
    return quad(f, 0, np.inf, limit=200)[0] / (1 + t ** 2 / v) ** (-(v + 1) / 2)


# ---------------------------------------------------------------- skin conductance
SCR_HZ = 2000
# Trigger channels of the SCR files, which their sidecar calls unused (shown in the notebook):
# column 3 rises at the cue of CS+ trials with shock, 4 of other CS+ trials, 5 of CS- trials, 7 at the shock.
TRIGGER_GROUP = {1: 2, 2: 3, 3: 3, 4: 4, 5: 4}
FILTERS = ("none", "low-pass 1 Hz", "low-pass 5 Hz", "1 s moving mean")


def scr_name(sub, task, run):
    return f"sub-{sub:02d}/func/sub-{sub:02d}_task-{task}_run-{run:02d}_recording-scr_physio.tsv.gz"


def _rises(x):
    return np.flatnonzero(np.diff((x > 2.5).astype(int)) == 1) + 1


def scr_run(arg):
    """Read one SCR file; returns its triggers, a 20 Hz copy, and each trial's measure under every reading."""
    sub, task, run, url, ev = arg
    d = pd.read_csv(io.BytesIO(gzip.decompress(get(url))), header=None).values
    x, up = d[:, 0], {c: _rises(d[:, c]) for c in range(1, 7)}
    cue = np.sort(np.r_[up[2], up[3], up[4]])
    group = np.array([2 if q in up[2] else 3 if q in up[3] else 4 for q in cue])
    out = dict(sub=sub, task=task, run=run, seconds=len(x) / SCR_HZ, cue=cue / SCR_HZ, group=group, shock=up[6] / SCR_HZ,
               low=x.min(), high=x.max(), trace=x[:len(x) // 100 * 100].reshape(-1, 100).mean(1).astype("f4"),
               start=hashlib.md5(x[:60000].tobytes()).hexdigest(), segment=None, trials=None)
    if ev is None:
        return out
    tt = ev.trial_type.values
    want = np.array([TRIGGER_GROUP[c] for c in tt])
    seg = [j for j in range(0, len(cue) - 11, 12) if np.array_equal(group[j:j + 12], want)]
    if not seg:                                            # the recording belongs to another run
        return out
    out["segment"] = seg[-1] // 12
    gabor = cue[seg[-1]:seg[-1] + 12] + 2 * SCR_HZ         # the Gabor or imagery epoch starts 2 s after the cue (data)
    y = x[:len(x) // 20 * 20].reshape(-1, 20).mean(1)      # 100 Hz
    low = {f: signal.sosfiltfilt(signal.butter(2, f, fs=100, output="sos"), y) for f in (1, 5)}
    sig = {"none": (x, SCR_HZ), "low-pass 1 Hz": (low[1], 100), "low-pass 5 Hz": (low[5], 100),
           "1 s moving mean": (np.convolve(y, np.ones(100) / 100, "same"), 100), "above 1 Hz only": (y - low[1], 100)}
    rows = []
    for k, q in enumerate(gabor):
        row = dict(sub=sub, task=task, run=run, trial=k + 1, code=tt[k], aside=False, recovered=(sub, task) in RECOVERED)
        for name, (s, hz) in sig.items():
            for onset, shift in (("epoch", 0), ("cue", -2)):
                a = int(round((q / SCR_HZ + shift) * hz))
                row[name, onset] = s[a + hz:a + 6 * hz].max() - s[a:a + hz].mean()      # claims file, Method S
        rows.append(row)
    for r, a in zip(rows, set_aside(tt)):
        r["aside"] = a
    out["trials"] = rows
    return out


def scr_cells(trials, filt, onset="epoch", drop_ends=True, root_first=True, recovered=False, exclude=EXCLUDED):
    """Mean SCR per person, phase, percept and CS type (claims file, Method S, readings S1 to S4)."""
    d = trials[(trials.code != 1) & ~trials["sub"].isin(exclude)]
    if drop_ends:
        d = d[~d.aside]
    if not recovered:
        d = d[~d.recovered]
    v = d[(filt, onset)].values
    v = np.where(v > .02, v, 0)
    d = pd.DataFrame(dict(sub=d["sub"].values, v=np.sqrt(v) if root_first else v,
                          cell=[f"{t} {CODES[c]}" for t, c in zip(d.task, d.code)]))
    m = d.groupby(["sub", "cell"]).v.mean().unstack()
    return m if root_first else np.sqrt(m)


# ---------------------------------------------------------------- imaging
class Space:
    """Template, brain mask and regions in the 2 mm MNI space of FSL (TemplateFlow's MNI152NLin6Asym)."""

    def __init__(self):
        t = nifti(TEMPLATE + "T1w.nii.gz")
        self.affine, self.t1 = t.affine, t.get_fdata().astype("f4")
        self.brain = self.load("desc-brain_mask.nii.gz") > 0
        self.cortex = self.load("atlas-HOCPA_desc-th25_dseg.nii.gz").astype(int)          # Harvard-Oxford, 25%
        sub = self.load("atlas-HOSPA_desc-th50_dseg.nii.gz").astype(int)                  # Harvard-Oxford, 50%
        self.amygdala = (sub == 10) | (sub == 20)
        names = pd.read_csv(io.BytesIO(get(TEMPLATE.replace("_res-02_", "_atlas-HOCPA_dseg.tsv"))), sep="\t")
        self.names = dict(zip(names["index"], names["name"]))
        o = nifti(OVERLAP)
        self.overlap = self.to_grid(o.get_fdata(), o.affine)
        lab, n = ndi.label(self.overlap > 0, np.ones((3, 3, 3)))
        sizes = np.bincount(lab.ravel())[1:]
        self.ain = lab == 1 + np.argmax(sizes)              # the right aIn cluster of the overlap map
        self.overlap_sizes = sorted(sizes.tolist(), reverse=True)
        self.x = self.mm(np.argwhere(np.ones(self.brain.shape, bool)))[:, 0].reshape(self.brain.shape)

    def to_grid(self, a, affine):
        """Put a 2 mm map stored in another axis order on this grid (no interpolation)."""
        v = np.rint(np.c_[self.mm(np.argwhere(np.ones(self.t1.shape, bool))), np.ones(self.t1.size)] @ np.linalg.inv(affine).T)
        v = v[:, :3].astype(int)
        ok = ((v >= 0) & (v < a.shape)).all(1)
        out = np.zeros(self.t1.size, a.dtype)
        out[ok] = a[tuple(v[ok].T)]
        return out.reshape(self.t1.shape)

    def load(self, name):
        i = nifti(TEMPLATE + name)
        return self.to_grid(np.asarray(i.dataobj), i.affine) if hasattr(self, "t1") else i.get_fdata()

    def mm(self, vox):
        return np.c_[vox, np.ones(len(vox))] @ self.affine[:3].T

    def voxel(self, mm):
        return tuple(np.rint(np.linalg.inv(self.affine) @ np.r_[mm, 1])[:3].astype(int))


def bold_name(sub, task, run, kind="task"):
    return f"sub-{sub:02d}/func/sub-{sub:02d}_task-{task}_acq-{kind}_run-{run:02d}_bold.nii.gz"


MODELS = ("main", "brief events", "motion regressors", "temporal derivatives")     # claims file, F1 to F3
COLUMNS = ("view CS+", "imagine CS+", "view CS-", "imagine CS-", "CS+ shock", "first and last CS-")
CONTRASTS = {"imagine": [0, 1, 0, -1, 0, 0], "view": [1, 0, -1, 0, 0, 0]}           # CS+ minus CS-
OCC_BOX = np.array([(x, y, z) for x in range(-50, 51, 4) for y in range(-102, -58, 4) for z in range(-18, 27, 4)], float)


def design(onsets, tt, T, model, motion=None):
    aside = set_aside(tt)
    groups = [tt == 2, tt == 3, tt == 4, (tt == 5) & ~aside, tt == 1, aside]
    dur = .1 if model == "brief events" else 4.0
    X = [fl.regressor(onsets[g], dur, T) for g in groups]
    if model == "temporal derivatives":
        X += [fl.regressor(onsets[g], dur, T, derivative=True) for g in groups]
    if model == "motion regressors":
        X += list(motion.T)
    return np.stack(X, 1)


def process(arg):
    """One person and phase: preprocess the acquisition runs, fit every model per run, combine the runs with
    fixed effects in standard space, and read single-trial estimates in the ROIs (claims file, Methods F and M)."""
    sub, task, urls, ev, space = arg
    began = time.time()
    brain = np.argwhere(space.brain)
    mm = space.mm(brain)
    roi_mm = {"aIn": space.mm(np.argwhere(space.ain)), "amygdala": space.mm(np.argwhere(space.amygdala))}
    sums = {m: [np.zeros((len(mm), 2)), np.zeros((len(mm), 2))] for m in MODELS}
    valid = np.ones(len(mm), bool)
    trials, qc, box, fir = [], [], [], []
    G = ref = None
    for run, url in urls:
        im = nib.Nifti1Image.from_bytes(gzip.decompress(get(url)))
        raw = np.asarray(im.dataobj)
        digest = hashlib.md5(raw.tobytes()).hexdigest()
        D = raw[..., DUMMIES:].astype("f4")
        T = D.shape[3]
        mask = fl.brain_mask(D.mean(3))
        R = fl.Rigid(D[..., T // 2], mask)
        every = np.argwhere(np.ones(mask.shape, bool))
        par = np.empty((T, 6))
        for k in range(T):
            M = R.fit(D[..., k])
            par[k] = R.parameters(M)
            D[..., k] = fl.sample(D[..., k], M, every).reshape(mask.shape)
        mean = D.mean(3)
        if G is None:                                      # first run of the phase: registration to the template
            G = fl.register(mean, mask, im.affine, space.t1, space.brain, space.affine)
            ref, ref_affine = fl.Rigid(mean, mask), im.affine
            ref_mask = mask
            # the aIn map in this person's functional space (claims file, M5 variant)
            g = np.argwhere(ref_mask)
            back = np.c_[g, np.ones(len(g))] @ (np.linalg.inv(G) @ ref_affine).T
            v = np.rint(back @ np.linalg.inv(space.affine).T)[:, :3].astype(int)
            ok = ((v >= 0) & (v < space.ain.shape)).all(1)
            ok[ok] = space.ain[tuple(v[ok].T)]
            roi_mm["aIn native"] = back[ok, :3]
            to_run = np.eye(4)
        else:
            to_run = ref.fit(mean, start=np.linalg.inv(im.affine) @ ref_affine)
        A = to_run @ np.linalg.inv(ref_affine) @ G         # template mm to this run's voxels
        sigma = fl.FWHM / 2.3548 / fl.VOX
        weight = ndi.gaussian_filter(mask.astype("f4"), sigma)[mask]
        Y = np.stack([ndi.gaussian_filter(np.where(mask, D[..., k], 0), sigma)[mask] / weight for k in range(T)])
        Y *= 10000 / Y.mean()                              # grand-mean scaling
        level = Y.mean(0)
        H = fl.highpass_matrix(T, fl.HP_SIGMA / fl.TR).astype("f4")
        Y = H @ (Y - level)
        onsets, tt = ev[run].onset.values, ev[run].trial_type.values
        motion = H @ (par - par.mean(0))
        cover = fl.sample(mask, A, mm)
        valid &= cover > .5
        for m in MODELS:
            X = H @ design(onsets, tt, T, m, motion)
            C = np.array([c + [0] * (X.shape[1] - 6) for c in CONTRASTS.values()], float)
            pe = np.linalg.pinv(X) @ Y
            W, nf = fl.whitening(Y - X @ pe, mask)
            cope, var = fl.gls(Y, X, C, W, nf)
            vol = np.zeros(mask.shape, "f4")
            for j in range(2):
                vol[mask] = cope[:, j]
                c = fl.sample(vol, A, mm) / np.maximum(cover, .5)
                vol[mask] = var[:, j]
                s = np.maximum(fl.sample(vol, A, mm) / np.maximum(cover, .5), 1e-6)
                sums[m][0][:, j] += c / s
                sums[m][1][:, j] += 1 / s
            if m == "main":
                pc = np.zeros((6, len(OCC_BOX)))
                bc = fl.sample(mask, A, OCC_BOX)
                for j in range(6):
                    vol[mask] = 100 * pe[j] / level
                    pc[j] = np.where(bc > .5, fl.sample(vol, A, OCC_BOX) / np.maximum(bc, .5), np.nan)
                box.append(pc)
                pole = np.abs(OCC_BOX[:, 0]) <= 16
                pole &= (OCC_BOX[:, 1] <= -82) & (np.abs(OCC_BOX[:, 2]) <= 10)
                series = []
                for k in range(T):
                    vol[mask] = 100 * Y[k] / level
                    series.append(np.mean(fl.sample(vol, A, OCC_BOX[pole & (bc > .5)])))
                fir.append(np.array(series))
        # single trials (M1), in voxels near the ROIs
        near = np.zeros(mask.shape, bool)
        for p in roi_mm.values():
            q = np.rint(np.c_[p, np.ones(len(p))] @ A.T)[:, :3].astype(int)
            q = q[((q >= 0) & (q < mask.shape)).all(1)]
            near[tuple(q.T)] = True
        near = ndi.binary_dilation(near, np.ones((3, 3, 3)), iterations=2) & mask
        Yr = Y[:, near[mask]]
        each = np.stack([fl.regressor(onsets[[k]], 4.0, T) for k in range(12)], 1)
        X = H @ each
        W, nf = fl.whitening(Yr - X @ (np.linalg.pinv(X) @ Yr), near)
        est = {"all trials": fl.gls(Yr, X, np.eye(12), W, nf)}
        groups = [tt == c for c in (1, 2, 3, 4, 5)]
        b, s = [], []
        for k in range(12):
            others = [each[:, g & (np.arange(12) != k)].sum(1) for g in groups if (g & (np.arange(12) != k)).any()]
            X = H @ np.stack([each[:, k]] + others, 1)
            u, w = fl.gls(Yr, X, np.eye(1, X.shape[1]), W, nf)
            b.append(u[:, 0])
            s.append(w[:, 0])
        est["one trial"] = np.stack(b, 1), np.stack(s, 1)
        pat = {}
        cov = {r: fl.sample(near, A, p) for r, p in roi_mm.items()}
        for name, (u, w) in est.items():
            for what, val in (("pe", u), ("t", u / np.sqrt(w))):
                for r, p in roi_mm.items():
                    o = np.empty((12, len(p)), "f4")
                    for k in range(12):
                        vol = np.zeros(mask.shape, "f4")
                        vol[near] = val[:, k]
                        o[k] = np.where(cov[r] > .25, fl.sample(vol, A, p) / np.maximum(cov[r], .25), 0)
                    pat[name, what, r] = o
        trials.append(dict(run=run, code=tt, aside=set_aside(tt), pat=pat))
        mmpar = par * np.r_[50, 50, 50, fl.VOX, fl.VOX, fl.VOX]
        qc.append(dict(sub=sub, task=task, run=run, volumes=raw.shape[3], slices=raw.shape[2], tr=float(im.header.get_zooms()[3]),
                       md5=digest, max_shift_mm=np.abs(par[:, 3:]).max() * fl.VOX,
                       mean_fd_mm=np.abs(np.diff(mmpar, axis=0)).sum(1).mean(), brain_voxels=int(mask.sum())))
    fe = {}
    for m in MODELS:
        with np.errstate(divide="ignore", invalid="ignore"):
            fe[m] = (np.where(valid[:, None], sums[m][0] / sums[m][1], 0).astype("f4"),
                     np.where(valid[:, None], 1 / sums[m][1], 0).astype("f4"))
    on = fl.sample(ref_mask, np.linalg.inv(ref_affine) @ G, mm) > .5
    return dict(sub=sub, task=task, fe=fe, valid=valid, trials=trials, qc=qc, occ=np.nanmean(box, 0), fir=fir,
                dice=2 * on.sum() / (len(mm) + ref_mask.sum() * fl.VOX ** 3 / 8 * abs(np.linalg.det(np.linalg.inv(G)[:3, :3]))),
                seconds=time.time() - began)


# ---------------------------------------------------------------- cross-classification
@nb.njit(cache=False)
def _svm(K, y, C):
    """C-SVM on a precomputed kernel (maximal violating pair, as in LIBSVM). Returns alpha * y and the offset."""
    n = len(y)
    a, g = np.zeros(n), -np.ones(n)
    up = lo = 0.0
    for _ in range(5000):
        i = j = -1
        up, lo = -np.inf, np.inf
        for k in range(n):
            v = -y[k] * g[k]
            if (y[k] > 0 and a[k] < C) or (y[k] < 0 and a[k] > 0):
                if v > up:
                    up, i = v, k
            if (y[k] > 0 and a[k] > 0) or (y[k] < 0 and a[k] < C):
                if v < lo:
                    lo, j = v, k
        if up - lo < 1e-3:
            break
        q = max(K[i, i] + K[j, j] - 2 * K[i, j], 1e-12)
        d = (up - lo) / q
        d = min(d, C - a[i] if y[i] > 0 else a[i])
        d = min(d, a[j] if y[j] > 0 else C - a[j])
        a[i] += y[i] * d
        a[j] -= y[j] * d
        for k in range(n):
            g[k] += y[k] * d * (K[k, i] - K[k, j])
    return a * y, (up + lo) / 2


@nb.njit(parallel=True, cache=False)
def _accuracies(K, Kt, Y, yt, C):
    out = np.empty(len(Y))
    for p in nb.prange(len(Y)):
        w, b = _svm(K, Y[p], C)
        hit = 0
        for t in range(len(yt)):
            s = b
            for k in range(len(w)):
                s += w[k] * Kt[t, k]
            hit += (s > 0) == (yt[t] > 0)
        out[p] = hit / len(yt)
    return out


def kernels(X, Xt):
    """Linear kernels and PyMVPA's default cost, 1 / (mean norm of the training samples) squared (claims file, M4)."""
    X, Xt = X.astype(float), Xt.astype(float)
    return X @ X.T, Xt @ X.T, 1 / np.mean(np.sqrt((X ** 2).sum(1))) ** 2


def patterns(res, roi, percept, estimate="all trials", scaling="z per run"):
    """Trials (people's 12 CS+ and 12 CS-) by voxels for one person, phase and percept, and labels +1 and -1."""
    X, y = [], []
    plus, minus = (3, 5) if percept == "imagine" else (2, 4)
    for r in res["trials"]:
        p = r["pat"][estimate, "t" if scaling == "t value" else "pe", roi]
        if scaling == "z per run":
            sd = p.std(0)
            p = (p - p.mean(0)) / np.where(sd > 0, sd, 1)
        q = ((r["code"] == plus) | (r["code"] == minus)) & ~r["aside"]
        X.append(p[q])
        y.append(np.where(r["code"][q] == plus, 1., -1.))
    return np.concatenate(X), np.concatenate(y)


def crossclassify(pairs, rng, permutations=10000, select=None, top=300):
    """Train on the first and test on the second set of each person. Group mean accuracy and P from permuted
    training labels and a bootstrap over people (claims file, Method M; Stelzer et al. 2013)."""
    acc, null = [], []
    for (X, y), (Xt, yt) in pairs:
        if select:
            s = np.abs(X[y > 0].mean(0) - X[y < 0].mean(0)) if select == "difference" else np.abs(X.mean(0)) \
                if select == "size of mean" else X.mean(0)
            keep = np.argsort(-s, kind="stable")[:top]
            X, Xt = X[:, keep], Xt[:, keep]
        K, Kt, C = kernels(X, Xt)
        acc.append(_accuracies(K, Kt, y[None], yt, C)[0])
        if permutations:
            null.append(_accuracies(K, Kt, rng.permuted(np.tile(y, (permutations, 1)), axis=1), yt, C))
    acc = np.array(acc)
    if not permutations:
        return dict(acc=acc, mean=acc.mean())
    null = np.array(null)
    group = np.zeros(permutations)
    for row in null:
        group += row[rng.integers(0, permutations, permutations)]
    group /= len(null)
    return dict(acc=acc, mean=acc.mean(), p=float((group >= acc.mean() - 1e-12).mean()), null_mean=null.mean(),
                null95=float(np.quantile(group, .95)), group=group)
E
cd $TMPDIR/w; cat > tp.py <<'E'
import sys,time,resource,pickle;sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b,numpy as np
t=time.time();F=b.snapshot();ev=b.events(F);S=b.Space();print("setup",time.time()-t,S.ain.sum(),S.amygdala.sum(),S.overlap_sizes,S.brain.sum())
for p in[(40,24,6),(38,26,2),(36,26,4),(54,6,6),(34,26,8)]: print(p,S.ain[S.voxel(p)],end=" ")
pickle.dump((F,ev,S),open("setup.pkl","wb"))
e={r:b.run_events(ev,1,"ImAcq",r) for r in(1,2)}
for _ in range(2):
    R=b.process((1,"ImAcq",[(r,F[b.bold_name(1,"ImAcq",r)]["urls"][0]) for r in e],e,S));print(R["seconds"],R["dice"],R["valid"].mean(),R["qc"][0],resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
print({k:v.shape for k,v in R["trials"][0]["pat"].items()});print(np.nanmean(R["occ"],1))
z=R["fe"]["main"][0]/np.sqrt(R["fe"]["main"][1]);print("z sd",z[R["valid"]].std(0))
E
v/bin/python tp.py
```

```
entries/burleigh-2023/burleigh.py:424: RuntimeWarning: Mean of empty slice
  return dict(sub=sub, task=task, fe=fe, valid=valid, trials=trials, qc=qc, occ=np.nanmean(box, 0), fir=fir,
/tmp/claude-1001/w/tp.py:10: RuntimeWarning: invalid value encountered in divide
  z=R["fe"]["main"][0]/np.sqrt(R["fe"]["main"][1]);print("z sd",z[R["valid"]].std(0))
setup 4.907104015350342 304 520 [304, 13] 228483
(40, 24, 6) True (38, 26, 2) True (36, 26, 4) True (54, 6, 6) True (34, 26, 8) True 15.416589975357056 0.923935461200591 0.8797897436570773 {'sub': 1, 'task': 'ImAcq', 'run': 1, 'volumes': 112, 'slices': 36, 'tr': 2.0, 'md5': '80c7f37e69a72d82b4aa713a104681b8', 'max_shift_mm': np.float64(0.35555750662103236), 'mean_fd_mm': np.float64(0.12220519495922588), 'brain_voxels': 35919} 2.038968
15.015186309814453 0.9240341425679519 0.8793126840946591 {'sub': 1, 'task': 'ImAcq', 'run': 1, 'volumes': 112, 'slices': 36, 'tr': 2.0, 'md5': '80c7f37e69a72d82b4aa713a104681b8', 'max_shift_mm': np.float64(0.35555750662103236), 'mean_fd_mm': np.float64(0.12220519495922588), 'brain_voxels': 35919} 2.096704
{('all trials', 'pe', 'aIn'): (12, 304), ('all trials', 'pe', 'amygdala'): (12, 520), ('all trials', 'pe', 'aIn native'): (12, 56), ('all trials', 't', 'aIn'): (12, 304), ('all trials', 't', 'amygdala'): (12, 520), ('all trials', 't', 'aIn native'): (12, 56), ('one trial', 'pe', 'aIn'): (12, 304), ('one trial', 'pe', 'amygdala'): (12, 520), ('one trial', 'pe', 'aIn native'): (12, 56), ('one trial', 't', 'aIn'): (12, 304), ('one trial', 't', 'amygdala'): (12, 520), ('one trial', 't', 'aIn native'): (12, 56)}
[0.26651497 0.16817908 0.07536925 0.26312187 0.6339829  0.29799415]
z sd [0.72470415 0.7871624 ]
Shell cwd was reset to
```

**Agent**

About 7.5 s a run, so roughly 15 minutes for all 336 runs on 4 processes. I'll widen the brain mask slightly, as FEAT's own mask is, then run the full set once.

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/burleigh-2023/burleigh.py";s=open(p).read()
s=s.replace('''        R = fl.Rigid(D[..., T // 2], mask)
''','''        R = fl.Rigid(D[..., T // 2], mask)
        tight = mask
''')
s=s.replace('''        if G is None:                                      # first run''','''        # analysis mask: one voxel wider than the brain mask, above 10% of its intensity, as FEAT's is
        mask = ndi.binary_dilation(tight) & (mean > .1 * np.percentile(mean[tight], 98))
        if G is None:                                      # first run''')
s=s.replace("G = fl.register(mean, mask, im","G = fl.register(mean, tight, im").replace("ref, ref_affine = fl.Rigid(mean, mask), im.affine","ref, ref_affine = fl.Rigid(mean, tight), im.affine").replace("ref_mask = mask\n","ref_mask = tight\n")
s=s.replace('''    return dict(sub=sub, task=task, fe=fe, valid=valid, trials=trials, qc=qc, occ=np.nanmean(box, 0), fir=fir,
                dice=2 * on.sum() / (len(mm) + ref_mask.sum() * fl.VOX ** 3 / 8 * abs(np.linalg.det(np.linalg.inv(G)[:3, :3]))),
''','''    warped = ref_mask.sum() * fl.VOX ** 3 * abs(np.linalg.det(np.linalg.inv(G)[:3, :3])) / 8      # in 2 mm voxels
    return dict(sub=sub, task=task, fe=fe, valid=valid, trials=trials, qc=qc, occ=np.mean(box, 0), fir=fir,
                dice=2 * on.sum() / (len(mm) + warped),
''')
open(p,"w").write(s)
E
cd $TMPDIR/w; cat > full.py <<'E'
import os;os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",NUMBA_NUM_THREADS="1")
import sys,time,pickle,multiprocessing as mp;sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b
from concurrent.futures import ProcessPoolExecutor
F,ev,S=pickle.load(open("setup.pkl","rb"));J=[]
for s in range(1,33):
    if s==27: continue
    for t in b.PHASES:
        e={r:b.run_events(ev,s,t,r) for r in range(1,7)}
        if all(v is not None for v in e.values()): J.append((s,t,[(r,F[b.bold_name(s,t,r)]["urls"][0]) for r in e],e,S))
print(len(J));t0=time.time();R=[]
with ProcessPoolExecutor(4,mp_context=mp.get_context("spawn")) as p:
    for r in p.map(b.process,J):
        R.append(r);print(r["sub"],r["task"],round(r["seconds"]),round(r["dice"],3),round(r["valid"].mean(),3),round(max(q["max_shift_mm"] for q in r["qc"]),2),round(time.time()-t0),flush=True)
pickle.dump(R,open("full.pkl","wb"))
E
time v/bin/python full.py 2>&1 | awk 'NR<8||NR%6==0'; date -u
```

```
56
56
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    from multiprocessing.spawn import spawn_main; spawn_main(tracker_fd=9, pipe_handle=13)
                                                  ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/spawn.py", line 122, in spawn_main
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/spawn.py", line 246, in prepare
  File "<frozen runpy>", line 294, in run_path
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 868, in map
          ~~~~~~~~~~~^^^^^^^^^^^
    ~~~~~~~~~~~~~~~~~~~^^
                  ~~~~~~~~~~~^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/multiprocessing/popen_fork.py", line 20, in __init__
    _check_not_importing_main()
RuntimeError: 
        in the main module:
        The "freeze_support()" line can be omitted if the program
56
                                                  ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("full.py").read();i=s.index("F,ev,S=");body=s[i:]
open("full.py","w").write(s[:i]+"if __name__=='__main__':\n"+"".join("    "+l+"\n" for l in body.splitlines()))
E
time v/bin/python full.py 2>&1 | awk 'NR<8||NR%6==0'; date -u
```

```
56
1 ImAcq 64 0.925 0.906 0.8 66
1 VisAcq 63 0.927 0.905 0.76 66
2 ImAcq 52 0.907 0.849 1.16 66
2 VisAcq 53 0.914 0.879 1.43 66
3 ImAcq 56 0.926 0.89 2.28 110
3 VisAcq 57 0.925 0.886 1.33 113
6 ImAcq 57 0.916 0.884 0.79 189
9 ImAcq 69 0.938 0.923 4.2 296
12 ImAcq 58 0.891 0.83 3.0 366
15 ImAcq 59 0.942 0.939 1.42 472
18 ImAcq 68 0.923 0.905 0.36 560
21 ImAcq 58 0.913 0.874 0.59 647
24 ImAcq 64 0.931 0.903 1.91 733
29 ImAcq 62 0.911 0.872 0.67 822

real	14m3.110s
user	46m58.815s
sys	5m5.096s
Fri Jan  1 16:00:50 UTC 2027
[... 1 more lines not kept]
```

**Agent**

All 336 runs took 14 minutes. Group analysis next.

**Agent calls Bash**

```bash
cat >> entries/burleigh-2023/burleigh.py <<'E'


# ---------------------------------------------------------------- group maps
def group_map(results, space, task, contrast, model="main", sign=1, recovered=False, roi=None, outliers=True, minus=None):
    """Group test of a CS+ minus CS- contrast (claims file, Method F): z map and its clusters.

    `contrast` is "imagine" or "view". `minus` = (task, contrast) tests the paired difference within people.
    `roi` masks before thresholding. `sign` = -1 tests CS- above CS+."""
    j = list(CONTRASTS)
    by = {(r["sub"], r["task"]): r for r in results if recovered or (r["sub"], r["task"]) not in RECOVERED}
    people = [s for s, t in by if t == task and (minus is None or (s, minus[0]) in by)]
    Y, V, ok = [], [], np.ones(int(space.brain.sum()), bool)
    for s in people:
        c, v = (a[:, j.index(contrast)].astype(float) for a in by[s, task]["fe"][model])
        ok &= by[s, task]["valid"]
        if minus:
            c2, v2 = (a[:, j.index(minus[1])].astype(float) for a in by[s, minus[0]]["fe"][model])
            c, v = c - c2, v + v2
            ok &= by[s, minus[0]]["valid"]
        Y.append(c)
        V.append(v)
    if roi is not None:
        ok &= roi[space.brain]
    mask = np.zeros(space.brain.shape, bool)
    mask[space.brain] = ok
    z, res, share = fl.group_mean(sign * np.array(Y)[:, ok], np.array(V)[:, ok], outliers)
    cl, kmin, fwhm = fl.clusters(z, res, mask, space.affine)
    vol = np.zeros(mask.shape, "f4")
    vol[mask] = z
    return dict(people=people, n=len(people), z=vol, mask=mask, clusters=cl, kmin=kmin, fwhm_mm=fwhm * 2, outlier_share=share)


def significant(g):
    return [c for c in g["clusters"] if c["p"] < fl.CLUSTER_P]


def regions(space, voxels, side=None, least=1):
    """Harvard-Oxford cortical labels (maximum probability, 25%) of a set of voxels: {name: voxels}."""
    m = voxels if side is None else voxels & ((space.x > 0) if side == "right" else (space.x < 0))
    n = np.bincount(space.cortex[m], minlength=49)
    return {space.names[i]: int(n[i]) for i in np.argsort(-n) if i and n[i] >= least}


def match(space, g, mm, labels, side=None):
    """The two matching rules of Method F: (a) a significant cluster that holds the printed peak or has a local
    maximum within 10 mm of it; (b) a significant cluster with voxels in one of the named regions."""
    a, b, near = False, 0, np.inf
    top = (g["z"] == ndi.maximum_filter(g["z"], size=3)) & (g["z"] > fl.Z_THRESHOLD)
    for c in significant(g):
        a |= bool(c["voxels"][space.voxel(mm)])
        pk = np.argwhere(top & c["voxels"])
        if len(pk):
            near = min(near, np.linalg.norm(space.mm(pk) - np.array(mm), axis=1).min())
        b += sum(v for k, v in regions(space, c["voxels"], side).items() if any(k.startswith(q) for q in labels))
    return dict(peak=bool(a or near <= 10), nearest_mm=near, region_voxels=b, found=bool(a or near <= 10 or b > 0))
E
cd $TMPDIR/w; cat > grp.py <<'E'
import sys,time,pickle;sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b,numpy as np
F,ev,S=pickle.load(open("setup.pkl","rb"));R=pickle.load(open("full.pkl","rb"))
def show(n,g,k=4):
    print(n,"n",g["n"],"V",g["mask"].sum(),"fwhm",g["fwhm_mm"].round(1),"kmin",g["kmin"],"out",round(g["outlier_share"],3),"max z",g["z"].max().round(2),"|",[(c["size"],round(c["p"],4),round(c["z"],2),c["mm"]) for c in g["clusters"][:k]],flush=True)
t0=time.time();P={}
for t,c,nm in(("ImAcq","imagine","imagery acq"),("VisAcq","view","visual acq"),("ImAcq","view","im->view gen"),("VisAcq","imagine","view->im gen")):
    for sg in(1,-1):
        g=b.group_map(R,S,t,c,sign=sg,roi=S.ain);show(f"ROI {nm} {sg}",g,3)
        if nm in("imagery acq","visual acq"):
            g=b.group_map(R,S,t,c,sign=sg);P[nm,sg]=g;show(f"WB {nm} {sg}",g)
            for q in b.significant(g)[:3]: print("    ",dict(list(b.regions(S,q["voxels"]).items())[:12]))
print(time.time()-t0)
pickle.dump(P,open("wb.pkl","wb"))
E
v/bin/python grp.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/w/grp.py", line 2, in <module>
    import burleigh as b,numpy as np
  File "entries/burleigh-2023/burleigh.py", line 17, in <module>
    import nibabel as nib
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/__init__.py", line 41, in <module>
    from . import analyze as ana
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/analyze.py", line 93, in <module>
    from .spatialimages import HeaderDataError, HeaderTypeError, SpatialHeader, SpatialImage
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/spatialimages.py", line 143, in <module>
    from .dataobj_images import DataobjImage
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/dataobj_images.py", line 19, in <module>
    from .filebasedimages import FileBasedHeader, FileBasedImage
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/filebasedimages.py", line 20, in <module>
    from .filename_parser import TypesFilenamesError, _stringify_path, splitext_addext, types_filenames
  File "/tmp/claude-1001/w/v/lib/python3.13/site-packages/nibabel/filename_parser.py", line 14, in <module>
    import pathlib
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/pathlib/__init__.py", line 9, in <module>
    from ._local import *
[... 40 more lines not kept]
```

**Agent**

My script's name shadows the standard library's `grp` module, so I'm renaming it.

**Agent calls Bash**

```bash
cd $TMPDIR/w; mv grp.py group1.py; mv code.py codetest.py; v/bin/python group1.py
```

```
ROI imagery acq 1 n 28 V 304 fwhm [19.  16.  16.6] kmin 1 out 0.0 max z 3.39 | [(216, 0.0046, 3.39, (34, 22, 4))]
WB imagery acq 1 n 28 V 154938 fwhm [14.6 14.3 14.4] kmin 1106 out 0.001 max z 4.11 | [(6958, 0.0, 4.11, (32, 14, -16)), (1002, 0.0711, 3.68, (-30, 14, -16)), (877, 0.1096, 3.57, (58, -46, 42)), (270, 0.8096, 3.38, (48, -2, 48))]
     {'Cingulate Gyrus, anterior division': 923, 'Paracingulate Gyrus': 610, 'Insular Cortex': 549, 'Superior Frontal Gyrus': 422, 'Frontal Orbital Cortex': 401, 'Frontal Pole': 390, 'Inferior Frontal Gyrus, pars opercularis': 273, 'Frontal Operculum Cortex': 254, 'Juxtapositional Lobule Cortex (formerly Supplementary Motor Cortex)': 182, 'Middle Frontal Gyrus': 125, 'Inferior Frontal Gyrus, pars triangularis': 69, 'Temporal Pole': 69}
ROI imagery acq -1 n 28 V 304 fwhm [19.  16.  16.6] kmin 1 out 0.0 max z 0.0 | []
WB imagery acq -1 n 28 V 154938 fwhm [14.6 14.3 14.4] kmin 1106 out 0.001 max z 4.36 | [(1527, 0.013, 4.36, (-48, -16, 32)), (404, 0.5659, 3.33, (12, -18, 68)), (328, 0.7041, 3.26, (-8, -58, 22)), (254, 0.8368, 3.16, (48, -72, -4))]
     {'Postcentral Gyrus': 866, 'Precentral Gyrus': 148, 'Central Opercular Cortex': 85, 'Superior Parietal Lobule': 14, 'Insular Cortex': 10}
ROI visual acq 1 n 26 V 303 fwhm [16.3 16.1 15.9] kmin 1 out 0.003 max z 3.26 | [(138, 0.0069, 3.26, (40, 20, 0)), (1, 0.0205, 2.39, (48, 4, 6))]
WB visual acq 1 n 26 V 156097 fwhm [15.7 15.6 15.7] kmin 1325 out 0.006 max z 3.84 | [(1732, 0.0174, 3.84, (10, 4, 40)), (1457, 0.0352, 3.42, (32, 12, -4)), (654, 0.3292, 3.4, (62, -46, 18)), (374, 0.685, 3.63, (-60, -44, 32))]
     {'Juxtapositional Lobule Cortex (formerly Supplementary Motor Cortex)': 651, 'Cingulate Gyrus, anterior division': 640, 'Superior Frontal Gyrus': 70, 'Paracingulate Gyrus': 46}
     {'Insular Cortex': 378, 'Frontal Orbital Cortex': 201, 'Central Opercular Cortex': 183, 'Frontal Operculum Cortex': 92, 'Precentral Gyrus': 52, 'Planum Polare': 39, 'Inferior Frontal Gyrus, pars op
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > g2.py <<'E'
import sys,time,pickle;sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b,numpy as np
F,ev,S=pickle.load(open("setup.pkl","rb"));R=pickle.load(open("full.pkl","rb"))
def s(g): return f"n{g['n']} k{g['kmin']} "+str([(c["size"],round(c["p"],3),round(c["z"],2),c["mm"]) for c in g["clusters"][:3] if c["p"]<.2])
print("codes per person view-imagine");L=np.mean([r["occ"][[0,2]].mean(0)-r["occ"][[1,3]].mean(0) for r in R if r["task"]=="ImAcq"],0);q=L>=np.nanpercentile(L,93)
for t in b.PHASES: print(t,sorted([(round(float(np.nanmean((r["occ"][[0,2]].mean(0)-r["occ"][[1,3]].mean(0))[q])),2),r["sub"]) for r in R if r["task"]==t])[:5],[(r["sub"],round(float(np.nanmean((r["occ"][[0,2]].mean(0)-r["occ"][[1,3]].mean(0))[q])),2)) for r in R if (r["sub"],r["task"]) in b.RECOVERED])
C=(("ImAcq","imagine"),("VisAcq","view"),("ImAcq","view"),("VisAcq","imagine"))
V=[("main",{})]+[(m,dict(model=m)) for m in b.MODELS[1:]]+[("recovered",dict(recovered=True)),("no outliers",dict(outliers=False))]
for t,c in C:
    for nm,k in V:
        print(t,c,nm,"ROI+",s(b.group_map(R,S,t,c,roi=S.ain,**k)),"| ROI-",s(b.group_map(R,S,t,c,sign=-1,roi=S.ain,**k)),flush=True)
        if (t,c) in C[:2]: print("     WB+",s(b.group_map(R,S,t,c,**k)),"| WB-",s(b.group_map(R,S,t,c,sign=-1,**k)),flush=True)
for nm,k in V:
  for sg in(1,-1): print("diff",nm,sg,"WB",s(b.group_map(R,S,"VisAcq","view",minus=("ImAcq","imagine"),sign=sg,**k)),"ROI",s(b.group_map(R,S,"VisAcq","view",minus=("ImAcq","imagine"),sign=sg,roi=S.ain,**k)))
E
v/bin/python g2.py & cat > mv.py <<'E'
import sys,time,pickle,zlib;sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b,numpy as np
R=pickle.load(open("full.pkl","rb"));by={(r["sub"],r["task"]):r for r in R if (r["sub"],r["task"]) not in b.RECOVERED}
A={"im->vis acq":(("ImAcq","imagine"),("VisAcq","view")),"vis->im acq":(("VisAcq","view"),("ImAcq","imagine")),"im->view gen":(("ImAcq","imagine"),("ImAcq","view")),"view->im gen":(("VisAcq","view"),("VisAcq","imagine"))}
def pairs(a,roi,est="all trials",sc="z per run"):
    (t,p),(t2,p2)=A[a];return [(b.patterns(by[s,t],roi,p,est,sc),b.patterns(by[s,t2],roi,p2,est,sc)) for s in sorted({s for s,_ in by}) if (s,t) in by and (s,t2) in by]
from sklearn.svm import SVC
P=pairs("im->vis acq","aIn");t0=time.time();bad=0
for (X,y),(Xt,yt) in P:
    K,Kt,C=b.kernels(X,Xt);m=SVC(kernel="linear",C=C).fit(X,y);bad+=abs(m.score(Xt,yt)-b._accuracies(K,Kt,y[None],yt,C)[0])>1e-9
print("sklearn disagreements",bad,"of",len(P))
for roi,sel in(("aIn",None),("amygdala","difference"),("amygdala","size of mean"),("aIn native",None)):
  for a in A:
    for est,sc in(("all trials","z per run"),("one trial","z per run"),("all trials","t value"),("all trials","none")):
        t0=time.time();r=b.crossclassify(pairs(a,roi,est,sc),np.random.default_rng(0),2000,select=sel);print(roi,sel,a,est,sc,"n",len(r["acc"]),"acc",round(r["mean"],4),"p",round(r["p"],4),"null",round(r["null_mean"],4),round(time.time()-t0,1),flush=True)
E
NUMBA_NUM_THREADS=2 v/bin/python mv.py > mv.log 2>&1; wait; cat mv.log
```

```
codes per person view-imagine
ImAcq [(-0.17, 5), (0.17, 4), (0.24, 7), (0.4, 20), (0.46, 2)] [(26, 0.94), (29, 1.28)]
VisAcq [(-0.35, 7), (0.16, 30), (0.18, 11), (0.26, 15), (0.28, 19)] [(26, 0.94), (29, 1.28)]
ImAcq imagine main ROI+ n28 k1 [(216, 0.005, 3.39, (34, 22, 4))] | ROI- n28 k1 []
     WB+ n28 k1106 [(6958, 0.0, 4.11, (32, 14, -16)), (1002, 0.071, 3.68, (-30, 14, -16)), (877, 0.11, 3.57, (58, -46, 42))] | WB- n28 k1106 [(1527, 0.013, 4.36, (-48, -16, 32))]
ImAcq imagine brief events ROI+ n28 k1 [(263, 0.004, 3.63, (54, 6, 6))] | ROI- n28 k1 []
     WB+ n28 k1068 [(9694, 0.0, 4.16, (32, 14, -16)), (1391, 0.017, 4.27, (-30, 14, -16))] | WB- n28 k1068 [(953, 0.075, 3.49, (-34, -28, 54))]
ImAcq imagine motion regressors ROI+ n28 k1 [(276, 0.003, 3.89, (32, 24, 2))] | ROI- n28 k1 []
     WB+ n28 k1082 [(6302, 0.0, 4.05, (32, 14, -16)), (2042, 0.002, 4.03, (-30, 26, -10))] | WB- n28 k1082 [(3419, 0.0, 4.26, (-50, -16, 36)), (1076, 0.051, 3.69, (-22, -76, 22))]
ImAcq imagine temporal derivatives ROI+ n28 k1 [(240, 0.004, 3.47, (34, 22, 2))] | ROI- n28 k1 []
     WB+ n28 k1103 [(8321, 0.0, 4.2, (32, 14, -16)), (1212, 0.035, 3.79, (-30, 14, -16)), (963, 0.081, 3.62, (58, -44, 42))] | WB- n28 k1103 [(1632, 0.009, 4.32, (-48, -16, 34))]
ImAcq imagine recovered ROI+ n29 k1 [(272, 0.004, 3.58, (34, 22, 4))] | ROI- n29 k1 []
     WB+ n29 k1116 [(9193, 0.0, 4.24, (32, 14, -16)), (1293, 0.028, 3.76, (-30, 14, -14)), (1126, 0.048, 3.68, (58, -46, 42))] | WB- n29 k1116 [(1593, 0.011, 4.22, (-48, -16, 32))]
ImAcq imagine no outliers ROI+ n28 k1 [(216, 0.005, 3.39, (34, 22, 4))] | ROI- n28 k1 []
     WB+ n28 k1108 [(6964, 0.0, 4.11, (32, 14, -16)), (1002, 0.072, 3.68, (-30, 14, -16)), (877, 0.11, 3.57, (58, -46, 42))] | WB- n28 k1108 [(1527, 0.013, 4.36, (-48, -16, 32))]
VisAcq view main ROI+ n26 k1 [(138, 0.007, 3.26, (40, 20, 0)), (1, 0.021, 2.39, (48, 4, 6))] | ROI- n26 k1 []
     WB+ n26 k1325 [(1732, 0.017, 3.84, (10, 4, 40)), (1457, 0.035, 3.42, (32, 12, -4))] | WB- n2
[... 95 more lines not kept]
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

Base directory for this skill: /tmp/claude-1001/bundled-skills/2.1.354/b0add4a7b5c0ab99f8134fb22a1736e0/dataviz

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
python3 - <<'E'
p="entries/burleigh-2023/burleigh.py";s=open(p).read()
a=s.index("            # the aIn map in this person's functional space");z=s.index("            to_run = np.eye(4)")
s=s[:a]+s[z:]
s=s.replace('''"amygdala": space.mm(np.argwhere(space.amygdala))}
''','''"amygdala": space.mm(np.argwhere(space.amygdala)),
              "aIn 3.5 mm": space.ain_acquired}
''')
s=s.replace('''        self.overlap_sizes = ''','''        # the same map sampled every 3.5 mm, the acquired voxel size (for the M5 variant; one grid for both phases)
        g = np.stack(np.meshgrid(*[np.arange(-90, 91, fl.VOX)] * 3, indexing="ij"), -1).reshape(-1, 3)
        v = np.rint(np.c_[g, np.ones(len(g))] @ np.linalg.inv(self.affine).T)[:, :3].astype(int)
        ok = ((v >= 0) & (v < self.ain.shape)).all(1)
        ok[ok] = self.ain[tuple(v[ok].T)]
        self.ain_acquired = g[ok]
        self.overlap_sizes = ''')
s=s.replace('''def nifti(url):''','''def nifti_shape(url):
    """Shape and voxel size from a compressed NIfTI's header, reading its first bytes only."""
    r = urllib.request.Request(url, headers={**AGENT, "Range": "bytes=0-4095"})
    with urllib.request.urlopen(r, timeout=60) as f:
        h = nib.Nifti1Header(zlib.decompressobj(31).decompress(f.read())[:348])
    return h.get_data_shape(), tuple(float(round(z, 2)) for z in h.get_zooms())


def nifti(url):''').replace("import urllib.request\nfrom","import urllib.request\nimport zlib\nfrom")
open(p,"w").write(s)
E
cd $TMPDIR/w; cat > setup.py <<'E'
import sys,pickle,time;sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b
from concurrent.futures import ThreadPoolExecutor
F=b.snapshot();ev=b.events(F);S=b.Space();pickle.dump((F,ev,S),open("setup.pkl","wb"));print(len(S.ain_acquired))
print("t1",b.nifti_shape(F["sub-23/anat/sub-23_T1w.nii.gz"]["urls"][0]))
n=[x for x in F if x.endswith("bold.nii.gz")];t=time.time()
with ThreadPoolExecutor(16) as p: q=list(p.map(lambda x:b.nifti_shape(F[x]["urls"][0]),n))
import collections;print(time.time()-t,collections.Counter((("hab" if "acq-hab" in a else "task"),)+x for a,x in zip(n,q)))
E
v/bin/python setup.py && v/bin/python full.py 2>&1 | tail -2; date -u
```

```
53
t1 ((176, 256, 256), (1.0, 1.0, 1.0))
8.004560470581055 Counter({('hab', (64, 64, 36, 76), (3.5, 3.5, 3.5, 2.0)): 372, ('task', (64, 64, 36, 112), (3.5, 3.5, 3.5, 2.0)): 372, ('hab', (64, 64, 38, 76), (3.5, 3.5, 3.5, 2.0)): 12, ('task', (64, 64, 38, 112), (3.5, 3.5, 3.5, 2.0)): 12})
30 VisAcq 53 0.933 0.908 0.37 829
32 ImAcq 54 0.928 0.901 1.11 833
Fri Jan  1 16:18:42 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
B=/tmp/claude-1001/bundled-skills/2.1.354/b0add4a7b5c0ab99f8134fb22a1736e0/dataviz; grep -n -i -E "#[0-9a-f]{6}" $B/references/palette.md | head -40
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/cells.py <<'PYEOF'
"""Cells of the notebook: list of (type, tags, source). Conclusions are in texts.py."""
import texts as T
C = []
def md(s, *tags): C.append(("markdown", list(tags), s.strip("\n")))
def code(s, *tags): C.append(("code", list(tags), s.strip("\n")))

md(T.HEADER)
code('''
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")          # many small fits: one linear-algebra thread per process
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import multiprocessing as mp
import time
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from itertools import combinations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import burleigh as b
import feat_lite as fl

warnings.filterwarnings("ignore", category=RuntimeWarning)
pd.set_option("display.width", 200, "display.max_columns", 40, "display.max_rows", 200)
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9, "axes.titlesize": 10,
                     "legend.frameon": False, "axes.edgecolor": "#898781", "figure.facecolor": "white"})
BLUE, ORANGE, GREEN, GREY, INK = "#2a78d6", "#eb6834", "#1baf7a", "#a5a39c", "#333333"
seed = lambda claim: zlib.crc32(f"burleigh-2023/{claim}".encode())
started = time.time()

files = b.snapshot()
people = b.participants(files)
ev = b.events(files)
space = b.Space()
print(f"{b.DATASET} {b.VERSION}: {len(files)} files, {sum(f['size'] or 0 for f in files.values()) / 1e9:.1f} GB")
print("ids of the small files read whole:")
for n in ("participants.tsv", "README", "dataset_description.json"):
    print("  ", n, files[n]["id"])
''')
md(T.LOAD)
code('''
# Skin conductance, every file, and the imaging of every acquisition phase whose events are known.
scr_jobs = [(s, t, r, files[b.scr_name(s, t, r)]["urls"][0], b.run_events(ev, s, t, r) if s != b.NOT_ANALYSED else None)
            for s in range(1, 33) for t in b.PHASES for r in range(1, 7) if b.scr_name(s, t, r) in files]
jobs = []
for s in people.index:
    for t in b.PHASES:
        e = {r: b.run_events(ev, s, t, r) for r in range(1, 7)}
        if all(x is not None for x in e.values()):
            jobs.append((s, t, [(r, files[b.bold_name(s, t, r)]["urls"][0]) for r in e], e, space))
t0 = time.time()
with ProcessPoolExecutor(4, mp_context=mp.get_context("spawn")) as ex:
    scr = list(ex.map(b.scr_run, scr_jobs))
    print(f"{len(scr)} SCR files read in {time.time() - t0:.0f} s")
    t0 = time.time()
    results = list(ex.map(b.process, jobs))
    print(f"{sum(len(r['qc']) for r in results)} BOLD runs of {len(results)} person-phases processed in {time.time() - t0:.0f} s")
trials = pd.DataFrame([row for o in scr if o["trials"] for row in o["trials"]])
''', "imaging")
md("## Data check\n\nWhat was loaded, and each description checked against the values.")
code('''
qc = pd.DataFrame([q for r in results for q in r["qc"]])
n_trials = ev.groupby(["sub", "task", "run"]).size()
bold = sorted(n for n in files if n.endswith("bold.nii.gz"))
with ThreadPoolExecutor(16) as ex:
    shapes = list(ex.map(lambda n: b.nifti_shape(files[n]["urls"][0]), bold))
shape = pd.DataFrame([dict(sub=int(n[4:6]), kind="habituation" if "acq-hab" in n else "acquisition", slices=s[0][2], volumes=s[0][3],
                           voxel=s[1][:3], TR=s[1][3]) for n, s in zip(bold, shapes)])
print("participants.tsv:", len(people), "people (sub-27 is not in it), gender", people.Gender.value_counts(dropna=False).to_dict(),
      f", age {people.Age.min():.0f} to {people.Age.max():.0f}, mean {people.Age.mean():.2f}, given for {people.Age.notna().sum()}")
print("Paper: 31 people, 17 females, 18 to 33 years, mean 24.31")
print("Phase order as written in Set_1:", people.Set_1.value_counts().to_dict())
ratings = [c for c in people if "fear" in c or "effort" in c or "vivid" in c]
print("Ratings run from", people[ratings].min().min(), "to", people[ratings].max().max(), "with", int(people[ratings].isna().sum().sum()), "missing")
print("\\nBOLD files by kind, slices, volumes, voxel size (mm) and TR (s), from every header:")
print(shape.groupby(["kind", "slices", "volumes", "voxel", "TR"]).agg(files=("sub", "size"), people=("sub", "nunique")).to_string())
print("Paper: 76 slices; 73 volumes (habituation) and 109 (acquisition), including three dummy volumes")
print("\\nEvents files:", len(n_trials), "; trials per file:", n_trials.value_counts().to_dict(), "; durations (s):", ev.duration.unique().tolist())
print("SCR files:", len(scr), "; range over all files", round(min(o["low"] for o in scr), 2), "to", round(max(o["high"] for o in scr), 2), "microsiemens")
print("Distinct BOLD recordings among the", len(qc), "runs analysed:", qc.md5.nunique())
print("\\nMotion correction: largest shift in a run, median over runs", round(qc.max_shift_mm.median(), 2), "mm, maximum", round(qc.max_shift_mm.max(), 2),
      "mm; mean framewise displacement, median", round(qc.mean_fd_mm.median(), 3), "mm")
dice = [r["dice"] for r in results]
print("Overlap (Dice) of each person's registered brain mask with the template's:", round(min(dice), 3), "to", round(max(dice), 3))
n_phase = {t: len([r for r in results if r["task"] == t and (r["sub"], t) not in b.RECOVERED]) for t in b.PHASES}
print("People with acquisition events in the dataset:", n_phase, "; with both phases:",
      len({r["sub"] for r in results if r["task"] == "ImAcq" and (r["sub"], "ImAcq") not in b.RECOVERED}
          & {r["sub"] for r in results if r["task"] == "VisAcq" and (r["sub"], "VisAcq") not in b.RECOVERED}))
print("Right aIn cluster of the overlap map:", int(space.ain.sum()), "voxels (Greening et al. print k = 304); Table 1 peaks inside it:",
      [bool(space.ain[space.voxel(p)]) for p in ((40, 24, 6), (38, 26, 2), (36, 26, 4), (54, 6, 6), (34, 26, 8))])
''', "sanity")
md(T.CHECK1)
code('''
# Which clock do the events use, and do the README's codes hold in both phases?
# Mean occipital signal around each trial, for volumes counted after the three dummies.
pole = {}
for r in results:
    for i, run in enumerate(r["trials"]):
        e = b.run_events(ev, r["sub"], r["task"], run["run"])
        for on, c in zip(e.onset, e.trial_type):
            k = int(round(on / fl.TR))
            y = r["fir"][i]
            if k + 9 <= len(y):
                pole.setdefault((r["task"], c), []).append(y[k:k + 9] - y[k:k + 2].mean())
lag = np.arange(9) * fl.TR + fl.TR / 2
hrf = fl.regressor([0], 4.0, 9)
view = np.mean(pole["ImAcq", 2] + pole["ImAcq", 4], 0)
fit = {d: np.corrcoef(view[2:], fl.regressor([d], 4.0, 9)[2:])[0, 1] for d in range(-6, 7)}
best = max(fit, key=fit.get)
print("View trials, imagery phase: occipital response peaks", lag[np.argmax(view)], "s after the event onset when volume 4 is time zero.")
print("Shift of the events that fits the HRF best:", best, "s (r =", round(fit[best], 3), "); r with no shift", round(fit[0], 3),
      "; r if time zero were the first stored volume (shift -6 s)", round(fit[-6], 3))

# Codes: voxels that prefer viewing in the imagery phase, tested in the visual phase
own = [r for r in results if (r["sub"], r["task"]) not in b.RECOVERED]
loc = np.nanmean([r["occ"][[0, 2]].mean(0) - r["occ"][[1, 3]].mean(0) for r in own if r["task"] == "ImAcq"], 0)
sel = loc >= np.nanpercentile(loc, 93)
beta = pd.DataFrame([dict(sub=r["sub"], task=r["task"], **dict(zip(b.COLUMNS, np.nanmean(r["occ"][:, sel], 1)))) for r in own])
print("\\nMean response (% signal) in", int(sel.sum()), "occipital points chosen in the imagery phase:")
print(beta.groupby("task")[list(b.COLUMNS)].mean().round(3).to_string())
for t, d in beta.groupby("task"):
    x = (d["view CS+"] + d["view CS-"] - d["imagine CS+"] - d["imagine CS-"]) / 2
    z = (d["view CS+"] + d["imagine CS-"] - d["imagine CS+"] - d["view CS-"]) / 2
    print(f"{t}: codes 2 and 4 above 3 and 5: t({len(d) - 1}) = {stats.ttest_1samp(x, 0)[0]:.2f}, {int((x > 0).sum())} of {len(d)} people;"
          f" codes 2 and 5 above 3 and 4: t = {stats.ttest_1samp(z, 0)[0]:.2f}")
fig, ax = plt.subplots(1, 2, figsize=(8, 2.9), sharey=True)
for a, (t, name) in zip(ax, b.PHASES.items()):
    for c, col, ls in ((2, BLUE, "-"), (4, BLUE, "--"), (3, ORANGE, "-"), (5, ORANGE, "--")):
        a.plot(lag, np.mean(pole[t, c], 0), color=col, ls=ls, lw=2, label=f"code {c}, {b.CODES[c]}")
    a.axvspan(0, 4, color="#eeeeea", zorder=0)
    a.set(title=f"Occipital pole response, {name} phase", xlabel="Time from event onset (s)")
ax[0].set_ylabel("BOLD change (%)")
ax[1].legend(fontsize=7.5)
fig.tight_layout()
plt.show()
''', "sanity")
md(T.CHECK2)
code('''
# Labels and clock of the events files against the trigger channels of the SCR files
rows, lags, shocks = [], [], []
for o in scr:
    e = ev[(ev["sub"] == o["sub"]) & (ev.task == o["task"]) & (ev.run == o["run"])]
    if len(e) != 12 or o["sub"] == b.NOT_ANALYSED or o["segment"] is None:
        continue
    q = slice(12 * o["segment"], 12 * o["segment"] + 12)
    rows.append((o["group"][q] == [b.TRIGGER_GROUP[c] for c in e.trial_type]).sum())
    if len(o["cue"]) == 12:
        lags += list(e.onset.values - o["cue"])
        if len(o["shock"]) == 2:
            shocks += list(o["shock"] - e.onset.values[e.trial_type.values == 1])
print(f"{len(rows)} runs compared; {sum(rows)} of {12 * len(rows)} trials have the trigger their code calls for")
print("Event onset minus cue trigger (s): median", round(np.median(lags), 3), ", 1st to 99th percentile", np.percentile(lags, [1, 99]).round(3))
print("Shock trigger minus event onset (s): median", round(np.median(shocks), 3), ", 1st to 99th percentile", np.percentile(shocks, [1, 99]).round(3))
''', "sanity")
md(T.CHECK3)

md("## Problems in the dataset\n\nEach cell shows one problem and can be run alone after the first code cell and the loading cell.")
code('''
# Events files of eight person-phases (and sub-27) hold 8 habituation trials; the acquisition events are missing.
wrong = n_trials[n_trials == 8].reset_index()[["sub", "task"]].drop_duplicates()
print("Events files with 8 trials, all six runs of:", [f"sub-{s:02d} {t}" for s, t in wrong.values])
print("Codes in them, trials per file:", ev.merge(wrong).groupby(["sub", "task", "run"]).trial_type.apply(lambda x: tuple(sorted(x))).unique().tolist())
print("Codes in the others:", ev[ev.groupby(["sub", "task", "run"]).trial.transform("size") == 12].groupby(["sub", "task", "run"]).trial_type.apply(lambda x: tuple(sorted(x))).unique().tolist())
print("Paper: habituation runs have 8 trials, 2 per condition, no shock; acquisition runs have 12, 2 of them with shock")
print("Habituation runs with BOLD:", int((shape.kind == "habituation").sum()), "; person-phases with habituation events:", len(wrong), "of 64")
o = next(x for x in scr if (x["sub"], x["task"], x["run"]) == (24, "VisAcq", 1))
e = ev[(ev["sub"] == 24) & (ev.task == "VisAcq") & (ev.run == 1)]
print("sub-24 VisAcq run 1: the SCR recording has", len(o["cue"]), "cues and", len(o["shock"]), "shocks; the events file has", len(e), "trials and", int((e.trial_type == 1).sum()), "with shock")
fig, ax = plt.subplots(figsize=(8, 2))
ax.scatter(o["cue"] + 2, [1] * len(o["cue"]), s=45, color=BLUE, label="trial, from SCR triggers")
ax.scatter(o["shock"], [1] * len(o["shock"]), s=60, marker="x", color=ORANGE, label="shock, from SCR triggers")
ax.scatter(e.onset, [0] * len(e), s=45, color=GREY, label="trial, events file")
ax.set(yticks=[0, 1], yticklabels=["events file", "recording"], ylim=(-.6, 1.6), xlabel="Time in run (s)", title="sub-24, visual acquisition run 1: the events file is not this run's")
ax.legend(fontsize=7.5, ncol=3, loc="center")
fig.tight_layout()
plt.show()
''', "finding-habituation-events")
code('''
# In the visual phase the doubled CS- trials are imagined ones, where the paper says viewed.
per = ev[n_trials.reindex(pd.MultiIndex.from_frame(ev[["sub", "task", "run"]])).values == 12].groupby(["task", "sub", "run"]).trial_type.value_counts().unstack()
print("Trials per acquisition run (the same in every run):")
print(per.groupby("task").agg(["min", "max"]).rename(columns=b.CODES).to_string())
print("Paper, Visual acquisition phase: four CS- view trials and two CS- imagine trials")
v = beta[beta.task == "VisAcq"]
print("Occipital response in the visual phase: code 4", round(v["view CS-"].mean(), 3), ", code 5", round(v["imagine CS-"].mean(), 3),
      f"%; paired t({len(v) - 1}) = {stats.ttest_rel(v['view CS-'], v['imagine CS-'])[0]:.2f}, {int((v['view CS-'] > v['imagine CS-']).sum())} of {len(v)} people")
fig, ax = plt.subplots(figsize=(4.6, 3))
rng_x = np.linspace(-.12, .12, len(v))
for i, (c, col) in enumerate((("view CS+", BLUE), ("imagine CS+", ORANGE), ("view CS-", BLUE), ("imagine CS-", ORANGE))):
    ax.scatter(i + rng_x, v[c], s=14, color=col, alpha=.6)
    ax.plot([i - .25, i + .25], [v[c].mean()] * 2, color=INK, lw=2)
ax.axhline(0, color=GREY, lw=.8)
ax.set(xticks=range(4), xticklabels=["code 2\\nview CS+", "code 3\\nimagine CS+", "code 4\\nview CS-\\n(2 a run)", "code 5\\nimagine CS-\\n(4 a run)"],
       ylabel="Occipital response (%)", title="Visual phase: code 5 is not a viewed stimulus")
fig.tight_layout()
plt.show()
''', "finding-visual-phase-design")
code('''
# Two SCR files hold another run's recording
for s, t, r, other in ((3, "ImAcq", 2, 3), (14, "VisAcq", 3, 4)):
    a, c = (next(o for o in scr if (o["sub"], o["task"], o["run"]) == (s, t, k)) for k in (r, other))
    n = min(len(a["trace"]), len(c["trace"]))
    e = ev[(ev["sub"] == s) & (ev.task == t) & (ev.run == r)]
    print(f"sub-{s:02d} {t} run {r} against run {other}: largest difference {np.abs(a['trace'][:n] - c['trace'][:n]).max():.6f} microsiemens over {n / 20:.0f} s;",
          "shocks in the file at", a["shock"].round(1).tolist(), "s, in run", r, "events (onset + 4 s) at", (e.onset[e.trial_type == 1] + 4).round(1).tolist())
starts = pd.Series([o["start"] for o in scr])
print("Files whose first 30 s are identical to another file's:", [f"sub-{o['sub']:02d} {o['task']} run {o['run']}" for o, d in zip(scr, starts.duplicated(keep=False)) if d])
a, c = (next(o for o in scr if (o["sub"], o["task"], o["run"]) == (3, "ImAcq", k)) for k in (2, 3))
good = next(o for o in scr if (o["sub"], o["task"], o["run"]) == (3, "ImAcq", 4))
fig, ax = plt.subplots(figsize=(8, 2.6))
for o, col, lw, name in ((c, GREY, 5, "run 3"), (a, ORANGE, 1.2, "file of run 2 (identical to run 3)"), (good, BLUE, 1, "run 4, for reference")):
    ax.plot(np.arange(len(o["trace"])) / 20, o["trace"], color=col, lw=lw, label=name)
ax.set(xlabel="Time (s)", ylabel="Skin conductance (µS)", title="sub-03, imagery phase: the SCR file of run 2 holds run 3")
ax.legend(fontsize=7.5)
fig.tight_layout()
plt.show()
''', "finding-scr-duplicates")
code('''
# Four SCR files hold several runs one after another; the named run is the last
for o in scr:
    if o["seconds"] > 300:
        print(f"sub-{o['sub']:02d} {o['task']} run {o['run']}: {o['seconds']:.0f} s, {len(o['cue'])} trials; this run's events match trials {12 * o['segment'] + 1} to {12 * o['segment'] + 12}")
print("All other files:", round(min(o["seconds"] for o in scr)), "to", round(max(o["seconds"] for o in scr if o["seconds"] < 300)), "s")
fig, ax = plt.subplots(figsize=(7, 2.2))
long = [o for o in scr if o["seconds"] > 300] + [next(o for o in scr if (o["sub"], o["task"], o["run"]) == (1, "ImAcq", 2))]
for i, o in enumerate(long):
    for k in range(len(o["cue"])):
        mine = o["segment"] == k // 12
        ax.plot(o["cue"][k], i, "o", ms=4, color=BLUE if mine else GREY)
ax.set(yticks=range(len(long)), yticklabels=[f"sub-{o['sub']:02d} {o['task']} run {o['run']}" for o in long], xlabel="Time in file (s)",
       title="Trials in each file: this run's (blue), another run's (grey). Bottom four: joined files; top: a normal one")
fig.tight_layout()
plt.show()
''', "finding-scr-joined")
code('''
# SCR recordings that are missing. A list; a plot would add nothing.
have = {(s, t, r) for s, t, r, *_ in scr_jobs}
print("People with no SCR file:", [f"sub-{s:02d}" for s in range(1, 33) if not any((s, t, 1) in have for t in b.PHASES)])
print("Other missing runs:", [f"sub-{s:02d} {t} run {r}" for s in range(1, 33) for t in b.PHASES for r in range(1, 7) if (s, t, r) not in have and any((s, t, k) in have for k in range(1, 7))])
print("Of the paper's 27 people (next section), without SCR:", [s for s in people.index if s not in b.EXCLUDED and not any((s, t, 1) in have for t in b.PHASES)])
''', "finding-scr-missing")
code('''
# T1 images that cannot be read: the object version the snapshot points to is gone. A list; a plot would add nothing.
t1 = sorted(n for n in files if n.endswith("T1w.nii.gz"))
with ThreadPoolExecutor(8) as ex:
    now = list(ex.map(lambda n: b.status(files[n]["urls"][0]), t1))
    first = b.snapshot("1.0.0")
    old = list(ex.map(lambda n: b.status(first[n]["urls"][0]), t1))
print("Version 1.0.4, HTTP status of the", len(t1), "T1 images:", pd.Series(now).value_counts().to_dict(), "; readable:", [n[:6] for n, c in zip(t1, now) if c == 200])
print("Version 1.0.0:", pd.Series(old).value_counts().to_dict())
print("Example:", files[t1[0]]["urls"][0])
''', "finding-t1-unreadable")
code('''
# The SCR sidecar calls six columns unused; four of them are triggers.
o = next(x for x in scr if (x["sub"], x["task"], x["run"]) == (1, "ImAcq", 1))
e = ev[(ev["sub"] == 1) & (ev.task == "ImAcq") & (ev.run == 1)]
print(b.get(files["sub-01/func/sub-01_task-ImAcq_run-01_recording-scr_physio.json"]["urls"][0]).decode().replace("\\n", " ")[:330])
print(pd.DataFrame(dict(cue=o["cue"].round(2), trigger_column=o["group"] + 1, onset=e.onset.round(2).values, code=e.trial_type.values,
                        meaning=[b.CODES[c] for c in e.trial_type])).to_string(index=False))
print("Column 7 rises at", o["shock"].round(2), "s, 4 s after the onsets of code 1")
''', "finding-scr-triggers")
code('''
# participants.tsv and README against the paper
print("Set_1 values:", people.Set_1.unique().tolist())
print("Age missing for", people.index[people.Age.isna()].tolist(), "; youngest", int(people.Age.min()), "(paper: 18 to 33)")
print(b.get(files["README"]["urls"][0]).decode()[:560])
print("Columns of the events files:", ev.columns[3:6].tolist())
''', "finding-metadata")

md(T.EXCL_MD)
code('''
# Supplementary Table S2, used only to find which 27 people it describes: mean and SD of each rating
S2 = {"ImAcq_vivid_Cspi": (5.15, 1.43), "ImAcq_vivid_Csmi": (5.07, 1.49), "ImAcq_effort_Cspi": (5.11, 1.58), "ImAcq_effort_Csmi": (4.67, 1.64),
      "ImAcq_fear_Cspi": (4.52, 1.78), "ImAcq_fear_Csmi": (1.81, 1.42), "ImAcq_fear_Cspv": (2.81, 2.13), "ImAcq_fear_Csmv": (1.37, .97),
      "VisAcq_vivid_Cspi": (4.96, 1.45), "VisAcq_vivid_Csmi": (5.11, 1.42), "VisAcq_effort_Cspi": (4.89, 1.48), "VisAcq_effort_Csmi": (5.19, 1.44),
      "VisAcq_fear_Cspi": (3.15, 1.92), "VisAcq_fear_Csmi": (1.85, 1.38), "VisAcq_fear_Cspv": (3.93, 1.94), "VisAcq_fear_Csmv": (1.89, 1.37)}
X = people[list(S2)].values.astype(float)
four = np.array(list(combinations(range(31), 4)))
m = (X.sum(0) - X[four].sum(1)) / 27
sd = np.sqrt(((X ** 2).sum(0) - (X[four] ** 2).sum(1) - 27 * m ** 2) / 26)
want = np.array(list(S2.values()))
hits = (np.abs(m - want[:, 0]) < .0051).sum(1) + (np.abs(sd - want[:, 1]) < .0051).sum(1)
top = np.argsort(-hits, kind="stable")[:3]
print(f"{len(four)} ways to leave out 4 of 31. Printed values matched to rounding, of 32:")
for i in top:
    print("  leaving out", people.index[four[i]].tolist(), ":", hits[i])
print("Used below:", b.EXCLUDED)
kept = people[~people.index.isin(b.EXCLUDED)]
''', "sanity")
md(T.EXCL_TXT)

md("## Self-reported fear")
code('''
def cube(p, what="fear"):
    """People x CS type (+, -) x percept (imagine, view) x phase (imagery, visual)."""
    return np.stack([np.stack([p[[f"{t}_fear_Csp{c}", f"{t}_fear_Csm{c}"]].values for c in "iv"], -1) for t in b.PHASES], -1).astype(float)
readings = {"27 people": kept, "all 31": people}
fear = {k: b.within_anova(cube(p), ["CS type", "percept", "phase"]) for k, p in readings.items()}
for k, a in fear.items():
    print(k)
    print(a.round(4).to_string(), "\\n")
NAMES = {f"{t}_fear_{c}{v}": f"{'imagine' if v == 'i' else 'view'} {'CS+' if c == 'Csp' else 'CS-'}, {b.PHASES[t]} phase" for t in b.PHASES for c in ("Csp", "Csm") for v in "iv"}
def compare(pairs, table=None):
    out = []
    for k, p in (table or readings).items():
        for x, y in pairs:
            out.append(dict(people=k, test=f"{NAMES.get(x, x)} against {NAMES.get(y, y)}", **b.paired(p[x], p[y])))
    return pd.DataFrame(out)
def show(d):
    print(d.round(4).to_string(index=False))
''')
for cid, effect in (("fear-three-way-interaction", "CS type x percept x phase"), ("fear-percept-by-phase", "percept x phase"), ("fear-cs-main-effect", "CS type")):
    md(f"### {cid}\n\n{T.quote(cid)}")
    extra = ""
    if cid == "fear-three-way-interaction":
        extra = '''
fig, ax = plt.subplots(1, 2, figsize=(8, 3), sharey=True)
for a, (t, name) in zip(ax, b.PHASES.items()):
    for i, (v, lab) in enumerate((("i", "imagine"), ("v", "view"))):
        for k, (c, col) in enumerate((("Csp", ORANGE), ("Csm", BLUE))):
            x = kept[f"{t}_fear_{c}{v}"]
            n = x.value_counts()
            pos = i * 2.4 + k
            a.scatter([pos] * len(n), n.index, s=n.values * 9, color=col, alpha=.55, label={"Csp": "CS+", "Csm": "CS-"}[c] if i == 0 else None)
            a.errorbar(pos + .3, x.mean(), x.std() / 27 ** .5 * 2.056, fmt="o", color=INK, ms=4)
            a.plot(pos + .45, S2[f"{t}_fear_{c}{v}"][0], "_", color=GREEN, ms=12, mew=2, label="paper's mean" if i + k == 0 else None)
    a.set(xticks=[.5, 2.9], xticklabels=["imagine", "view"], title=f"Fear ratings, {name} phase (n = 27)", ylim=(.5, 7.6))
ax[0].set_ylabel("Fear of shock (1 to 7)")
ax[0].legend(fontsize=7.5, loc="upper right")
fig.tight_layout()
plt.show()
print("Dot area is the number of people; black, mean and 95% interval; every rating is inside the axes")'''
    code(f'''
for k, p in readings.items():
    a = fear[k].loc["{effect}"]
    x = cube(p)
    d = (x[:, 0] - x[:, 1]).mean(0)
    print(f"{{k}}: {effect}: F(1, {{a.df:.0f}}) = {{a.F:.2f}}, p = {{a.p:.2g}}")
    print("   CS+ minus CS-, mean: conditioned modality", d[0, 0].round(2), "(imagine, imagery phase) and", d[1, 1].round(2), "(view, visual phase); other modality", d[1, 0].round(2), "and", d[0, 1].round(2))
    print("   imagine minus view, mean over CS type: imagery phase", (x[:, :, 0, 0] - x[:, :, 1, 0]).mean().round(2), ", visual phase", (x[:, :, 0, 1] - x[:, :, 1, 1]).mean().round(2),
          "; CS+ mean", x[:, 0].mean().round(2), ", CS- mean", x[:, 1].mean().round(2), f"; main effect of percept p = {{fear[k].p['percept']:.4f}}"){extra}
''', f"claim:{cid}")
    md(T.result(cid))

PAIR = {
 "fear-imagery-acquisition": [("ImAcq_fear_Cspi", "ImAcq_fear_Csmi")], "fear-visual-acquisition": [("VisAcq_fear_Cspv", "VisAcq_fear_Csmv")],
 "fear-imagery-to-view-generalization": [("ImAcq_fear_Cspv", "ImAcq_fear_Csmv")], "fear-view-to-imagery-generalization": [("VisAcq_fear_Cspi", "VisAcq_fear_Csmi")],
 "fear-visual-phase-view-vs-imagine": [("VisAcq_fear_Cspv", "VisAcq_fear_Cspi")],
 "fear-imagery-phase-imagine-above-view": [("ImAcq_fear_Cspi", "ImAcq_fear_Cspv"), ("ImAcq_fear_Csmi", "ImAcq_fear_Csmv")],
 "fear-viewed-stimuli-between-phases": [("VisAcq_fear_Cspv", "ImAcq_fear_Cspv"), ("VisAcq_fear_Csmv", "ImAcq_fear_Csmv")],
 "fear-imagined-csplus-between-phases": [("ImAcq_fear_Cspi", "VisAcq_fear_Cspi")], "fear-generalized-csminus": [("VisAcq_fear_Csmi", "ImAcq_fear_Csmv")],
 "fear-other-pairs-not-different": [("VisAcq_fear_Cspv", "ImAcq_fear_Cspi"), ("VisAcq_fear_Cspi", "ImAcq_fear_Cspv"), ("VisAcq_fear_Csmi", "VisAcq_fear_Csmv"), ("VisAcq_fear_Csmv", "ImAcq_fear_Csmi"), ("ImAcq_fear_Csmi", "VisAcq_fear_Csmi")]}
code('''
def plot_pairs(pairs, title, table=None, names=NAMES, ylab="Difference in rating"):
    """Each person's difference, with the mean and 95% interval; dot area is the number of people."""
    p = kept if table is None else table
    fig, ax = plt.subplots(figsize=(7, .55 * len(pairs) + 1.1))
    for i, (x, y) in enumerate(pairs):
        d = (p[x] - p[y]).dropna()
        n = d.round(3).value_counts()
        ax.scatter(n.index, [i] * len(n), s=n.values * 14, color=BLUE, alpha=.5)
        ax.errorbar(d.mean(), i - .3, xerr=stats.t.ppf(.975, len(d) - 1) * d.std() / len(d) ** .5, fmt="o", color=ORANGE, ms=5)
    ax.axvline(0, color=GREY, lw=1)
    ax.set(yticks=range(len(pairs)), yticklabels=[f"{names.get(x, x)}\\nminus {names.get(y, y)}" for x, y in pairs], ylim=(-.7, len(pairs) - .4), xlabel=ylab, title=title)
    ax.tick_params(axis="y", labelsize=7.5)
    fig.tight_layout()
    plt.show()
''')
for cid, pr in PAIR.items():
    md(f"### {cid}\n\n{T.quote(cid)}")
    code(f'''
pairs = {pr}
show(compare(pairs))
plot_pairs(pairs, "Fear ratings, 27 people: each person's difference, mean and 95% interval")
''', f"claim:{cid}")
    md(T.result(cid))

md(f"### fear-full-sample\n\n{T.quote('fear-full-sample')}")
code('''
a = fear["all 31"].copy()
a["paper p"] = [dict(zip(["CS type", "percept", "phase", "CS type x percept", "CS type x phase", "percept x phase", "CS type x percept x phase"],
                         ["<.001", "(reported, not judged)", ".968", ".107", ".363", "<.001", ".004"]))[i] for i in a.index]
print(a.round(4).to_string())
fig, ax = plt.subplots(figsize=(6, 2.6))
for k, col, dy in (("27 people", GREY, .15), ("all 31", BLUE, -.15)):
    ax.scatter(fear[k].p.clip(1e-7), np.arange(7) + dy, color=col, s=40, label=k)
ax.axvline(.05, color=ORANGE, lw=1.5, label="0.05")
ax.set(xscale="log", yticks=range(7), yticklabels=fear["all 31"].index, xlabel="p", title="ANOVA on fear: the same effects pass 0.05 in both samples")
ax.legend(fontsize=7.5)
fig.tight_layout()
plt.show()
''', "claim:fear-full-sample")
md(T.result("fear-full-sample"))
md(f"### fear-no-order-effect\n\n{T.quote('fear-no-order-effect')}")
code('''
def order_plot(tables, title):
    fig, ax = plt.subplots(figsize=(6, 2))
    for (k, a), col, dy in zip(tables.items(), (ORANGE, BLUE), (.12, -.12)):
        ax.scatter(a.p, np.arange(4) + dy, color=col, s=40, label=k)
    ax.axvline(.05, color=INK, lw=1, ls="--", label="0.05")
    ax.set(xlim=(0, 1), yticks=range(4), yticklabels=a.index, xlabel="p", title=title)
    ax.legend(fontsize=7.5)
    fig.tight_layout()
    plt.show()
for k, p in readings.items():
    tab = {f"{name} phase": b.order_anova(cube(p)[..., i], p.order.values) for i, name in enumerate(b.PHASES.values())}
    print(k, p.order.value_counts().to_dict())
    print(pd.concat(tab).round(4).to_string(), "\\n")
    if k == "27 people":
        order_plot(tab, "Terms with phase order, fear ratings (n = 27)")
''', "claim:fear-no-order-effect")
md(T.result("fear-no-order-effect"))
for cid, pr, vals in (("fear-bayes-acquisition", PAIR["fear-imagery-acquisition"] + PAIR["fear-visual-acquisition"], (9968.59, 429.75)),
                      ("fear-bayes-generalization", PAIR["fear-imagery-to-view-generalization"] + PAIR["fear-view-to-imagery-generalization"], (23.59, 22.02))):
    md(f"### {cid}\n\n{T.quote(cid)}")
    code(f'''
d = compare({pr})
d["BF10"] = [b.bf10(t, n) for t, n in zip(d.t, d.n)]
d["paper"] = {list(vals)} * 2
d["ratio"] = d.BF10 / d.paper
show(d[["people", "test", "n", "t", "BF10", "paper", "ratio"]])
fig, ax = plt.subplots(figsize=(6, 1.8))
for (k, q), col, dy in zip(d.groupby("people", sort=False), (BLUE, GREY), (.12, -.12)):
    ax.scatter(q.BF10, np.arange(2) + dy, s=45, color=col, label=k)
for i, v in enumerate({list(vals)}):
    ax.plot([v * .9, v * 1.1], [i, i], color=ORANGE, lw=8, alpha=.5, label="paper, 10% either way" if i == 0 else None)
ax.set(xscale="log", yticks=[0, 1], yticklabels=[s.split(" against")[0] for s in d.test[:2]], ylim=(-.5, 1.5), xlabel="BF10 (log scale)", title="Bayes factors, fear of CS+ against CS-")
ax.legend(fontsize=7.5)
fig.tight_layout()
plt.show()
''', f"claim:{cid}")
    md(T.result(cid))

md("## Imagery effort and vividness")
md(f"### effort-interaction\n\n{T.quote('effort-interaction')}")
code('''
def square(p, what):
    """People x CS type x phase."""
    return np.stack([p[[f"{t}_{what}_Cspi", f"{t}_{what}_Csmi"]].values for t in b.PHASES], -1).astype(float)
for k, p in readings.items():
    x = square(p, "effort")
    print(k)
    print(b.within_anova(x, ["CS type", "phase"]).round(4).to_string())
    print("CS+ minus CS-: imagery phase", (x[:, 0, 0] - x[:, 1, 0]).mean().round(2), ", visual phase", (x[:, 0, 1] - x[:, 1, 1]).mean().round(2), "\\n")
plot_pairs([("ImAcq_effort_Cspi", "ImAcq_effort_Csmi"), ("VisAcq_effort_Cspi", "VisAcq_effort_Csmi")], "Imagery effort, 27 people", names={})
''', "claim:effort-interaction")
md(T.result("effort-interaction"))
md(f"### effort-pairs-not-different\n\n{T.quote('effort-pairs-not-different')}")
code('''
pairs = list(combinations(["ImAcq_effort_Cspi", "ImAcq_effort_Csmi", "VisAcq_effort_Cspi", "VisAcq_effort_Csmi"], 2))
show(compare(pairs))
plot_pairs(pairs, "Imagery effort, 27 people: all six pairs", names={})
''', "claim:effort-pairs-not-different")
md(T.result("effort-pairs-not-different"))
md(f"### vividness-no-effects\n\n{T.quote('vividness-no-effects')}")
code('''
for k, p in readings.items():
    print(k)
    print(b.within_anova(square(p, "vivid"), ["CS type", "phase"]).round(4).to_string())
    print("means:", p[[c for c in S2 if "vivid" in c]].mean().round(2).to_dict(), "\\n")
plot_pairs([("ImAcq_vivid_Cspi", "ImAcq_vivid_Csmi"), ("VisAcq_vivid_Cspi", "VisAcq_vivid_Csmi"), ("ImAcq_vivid_Cspi", "VisAcq_vivid_Cspi"), ("ImAcq_vivid_Csmi", "VisAcq_vivid_Csmi")], "Imagery vividness, 27 people", names={})
''', "claim:vividness-no-effects")
md(T.result("vividness-no-effects"))
md(f"### vividness-robust\n\n{T.quote('vividness-robust')}")
code('''
cols = [c for c in S2 if "vivid" in c]
for k, p in readings.items():
    print(k, "medians:", p[cols].median().to_dict())
print("paper: 6, 6, 5, 5")
fig, ax = plt.subplots(figsize=(6, 2.6))
for i, c in enumerate(cols):
    n = kept[c].value_counts()
    ax.scatter([i] * len(n), n.index, s=n.values * 14, color=BLUE, alpha=.55)
    ax.plot([i - .3, i + .3], [kept[c].median()] * 2, color=INK, lw=2, label="median" if i == 0 else None)
    ax.plot(i + .38, (6, 6, 5, 5)[i], "<", color=ORANGE, label="paper's median" if i == 0 else None)
ax.axhline(4, color=GREY, lw=.8, ls="--")
ax.set(xticks=range(4), xticklabels=["CS+\\nimagery phase", "CS-\\nimagery phase", "CS+\\nvisual phase", "CS-\\nvisual phase"], ylim=(.5, 7.5), ylabel="Vividness (1 to 7)", title="Imagery vividness, 27 people")
ax.legend(fontsize=7.5, loc="lower left")
fig.tight_layout()
plt.show()
''', "claim:vividness-robust")
md(T.result("vividness-robust"))

md(T.SCR_MD)
code('''
# Is the unfiltered signal usable? The same peak measure on the signal's part above 1 Hz, which holds no skin response.
t = trials[(trials.code != 1) & ~trials["sub"].isin(b.EXCLUDED)]
noise, slow, raw = (t[(f, "epoch")] for f in ("above 1 Hz only", "low-pass 1 Hz", "none"))
print(f"{len(t)} trials of {t['sub'].nunique()} people. Peak measure, median (microsiemens): unfiltered {raw.median():.3f}; above 1 Hz only {noise.median():.3f}; below 1 Hz {slow.median():.3f}")
print(f"Trials above the 0.02 criterion: unfiltered {100 * (raw > .02).mean():.1f}%, above 1 Hz only {100 * (noise > .02).mean():.1f}%, below 1 Hz {100 * (slow > .02).mean():.1f}%")
by_person = pd.DataFrame(dict(sub=t["sub"], raw=raw, noise=noise, slow=slow)).groupby("sub").mean()
print("Across people, the unfiltered mean correlates with the noise measure at r =", round(by_person.raw.corr(by_person.noise), 3), "and with the slow measure at r =", round(by_person.raw.corr(by_person.slow), 3))
S7 = {"ImAcq imagine CS+": (.38, .39), "ImAcq imagine CS-": (.22, .22), "ImAcq view CS+": (.25, .23), "ImAcq view CS-": (.21, .22),
      "VisAcq imagine CS+": (.20, .21), "VisAcq imagine CS-": (.18, .16), "VisAcq view CS+": (.36, .35), "VisAcq view CS-": (.20, .17)}
tab = pd.DataFrame({f: b.scr_cells(trials, f).mean() for f in b.FILTERS})
tab["paper"] = [S7[c][0] for c in tab.index]
tab["paper SE"] = [S7[c][1] / 27 ** .5 for c in tab.index]
print("\\nCondition means (square root of microsiemens):")
print(tab.round(3).to_string())
o = next(x for x in scr if (x["sub"], x["task"], x["run"]) == (3, "ImAcq", 1))
d = pd.read_csv(b.io.BytesIO(b.gzip.decompress(b.get(files[b.scr_name(3, "ImAcq", 1)]["urls"][0]))), header=None)[0].values[20 * 2000:60 * 2000]
fig, ax = plt.subplots(1, 2, figsize=(9, 2.8), width_ratios=[1.5, 1])
ax[0].plot(20 + np.arange(len(d))[::10] / 2000, d[::10], color=GREY, lw=.5, label="as recorded")
from scipy import signal
f = signal.sosfiltfilt(signal.butter(2, 1, fs=100, output="sos"), d.reshape(-1, 20).mean(1))
ax[0].plot(20 + np.arange(len(f)) / 100, f, color=ORANGE, lw=2, label="below 1 Hz")
ax[0].set(xlabel="Time in run (s)", ylabel="Skin conductance (µS)", title="sub-03, imagery phase run 1")
ax[0].legend(fontsize=7.5)
ax[1].errorbar(tab.paper, range(8), xerr=tab["paper SE"], fmt="o", color=INK, ms=4, label="paper, SE")
ax[1].plot(tab["none"], range(8), "s", color=GREY, label="unfiltered")
ax[1].plot(tab["low-pass 1 Hz"], range(8), "o", color=ORANGE, label="below 1 Hz")
ax[1].set(yticks=range(8), yticklabels=tab.index, xlim=(0, 1.3), xlabel="Mean SCR (√µS)", title="Condition means")
ax[1].tick_params(axis="y", labelsize=7)
ax[1].legend(fontsize=7)
fig.tight_layout()
plt.show()
''', "sanity")
md(T.SCR_NOISE)
code('''
F1 = "low-pass 1 Hz"                          # the assumption; the criterion's readings are run around it
SCR = {"main: epoch onset, first and last CS- out, root per trial": {},
       "S1 (b): from the cue": dict(onset="cue"), "S2 (b): first and last CS- kept": dict(drop_ends=False), "S3 (b): root of the mean": dict(root_first=False)}
cells = {k: b.scr_cells(trials, F1, **v) for k, v in SCR.items()}
shown = {"unfiltered": b.scr_cells(trials, "none"), "low-pass 5 Hz": b.scr_cells(trials, "low-pass 5 Hz"), "1 s moving mean": b.scr_cells(trials, "1 s moving mean"),
         "with the two recovered sets": b.scr_cells(trials, F1, recovered=True), "everyone with SCR": b.scr_cells(trials, F1, exclude=())}
main = list(cells)[0]
order = ["ImAcq", "VisAcq"]
def scr_cube(m):
    q = m.dropna()
    return q.index, np.stack([np.stack([q[[f"{t} {c} CS+", f"{t} {c} CS-"]].values for c in ("imagine", "view")], -1) for t in order], -1)
def scr_anova(effect):
    out = []
    for k, m in {**cells, **shown}.items():
        i, x = scr_cube(m)
        a = b.within_anova(x, ["CS type", "percept", "phase"]).loc[effect]
        d = (x[:, 0] - x[:, 1]).mean(0)
        out.append(dict(reading=k, n=len(i), F=a.F, p=a.p, conditioned=(d[0, 0] + d[1, 1]) / 2, other=(d[1, 0] + d[0, 1]) / 2,
                        imagine_minus_view_imagery=(x[:, :, 0, 0] - x[:, :, 1, 0]).mean(), imagine_minus_view_visual=(x[:, :, 0, 1] - x[:, :, 1, 1]).mean()))
    return pd.DataFrame(out)
def scr_pairs(pairs):
    return compare(pairs, {**cells, **shown})
print("People in the main reading:", len(cells[main]), "; with all eight conditions:", len(cells[main].dropna()),
      "; imagery phase", int(cells[main]["ImAcq imagine CS+"].notna().sum()), ", visual phase", int(cells[main]["VisAcq view CS+"].notna().sum()))
print("Runs left out because the file holds another run:", [f"sub-{o['sub']:02d} {o['task']} run {o['run']}" for o in scr if o["trials"] is None and o["sub"] != 27 and (o["sub"], o["task"]) != (24, "VisAcq")])
''')
for cid, effect in (("scr-three-way-interaction", "CS type x percept x phase"), ("scr-percept-by-phase", "percept x phase"), ("scr-cs-main-effect", "CS type")):
    md(f"### {cid}\n\n{T.quote(cid)}")
    extra = ""
    if cid == "scr-three-way-interaction":
        extra = '''
fig, ax = plt.subplots(1, 2, figsize=(8, 3), sharey=True)
m = cells[main]
for a, (t, name) in zip(ax, b.PHASES.items()):
    for i, v in enumerate(("imagine", "view")):
        for k, (c, col) in enumerate((("CS+", ORANGE), ("CS-", BLUE))):
            x = m[f"{t} {v} {c}"].dropna()
            a.scatter(i * 2.4 + k + np.linspace(-.18, .18, len(x)), x, s=14, color=col, alpha=.6, label=c if i == 0 else None)
            a.errorbar(i * 2.4 + k + .35, x.mean(), x.std() / len(x) ** .5 * 2.07, fmt="o", color=INK, ms=4)
            a.plot(i * 2.4 + k + .5, S7[f"{t} {v} {c}"][0], "_", color=GREEN, ms=12, mew=2, label="paper's mean" if i + k == 0 else None)
    a.set(xticks=[.5, 2.9], xticklabels=["imagine", "view"], title=f"SCR, {name} phase (n = {m[t + ' view CS+'].notna().sum()})")
ax[0].set_ylabel("Mean SCR (√µS)")
ax[0].legend(fontsize=7.5)
fig.tight_layout()
plt.show()
print("Largest value plotted", round(m.max().max(), 2), "; none is outside the axes")'''
    if cid == "scr-cs-main-effect":
        extra = '''
i, x = scr_cube(cells[main])
print("\\nAll effects, main reading:")
print(b.within_anova(x, ["CS type", "percept", "phase"]).round(4).to_string())'''
    code(f'''
show(scr_anova("{effect}")){extra}
''' + ("" if cid == "scr-three-way-interaction" else f'''
d = scr_anova("{effect}")
fig, ax = plt.subplots(figsize=(6, 2.6))
ax.scatter(d.p, range(len(d)), s=45, color=[ORANGE] + [BLUE] * 3 + [GREY] * 5)
ax.axvline(.05, color=INK, lw=1, ls="--")
ax.set(xscale="log", yticks=range(len(d)), yticklabels=[r.split(":")[0] for r in d.reading], xlabel="p (dashed: 0.05)", title="{effect}, by reading (orange: main; grey: shown only)")
ax.invert_yaxis()
fig.tight_layout()
plt.show()
'''), f"claim:{cid}")
    md(T.result(cid))
I, V = "ImAcq", "VisAcq"
SP = {
 "scr-imagery-acquisition": [(f"{I} imagine CS+", f"{I} imagine CS-")], "scr-visual-acquisition": [(f"{V} view CS+", f"{V} view CS-")],
 "scr-no-imagery-to-view-generalization": [(f"{I} view CS+", f"{I} view CS-")], "scr-no-view-to-imagery-generalization": [(f"{V} imagine CS+", f"{V} imagine CS-")],
 "scr-conditioned-above-generalized-within-phase": [(f"{I} imagine CS+", f"{I} view CS+"), (f"{V} view CS+", f"{V} imagine CS+")],
 "scr-imagined-csplus-between-phases": [(f"{I} imagine CS+", f"{V} imagine CS+")],
 "scr-other-pairs-not-different": [(f"{V} view CS+", f"{I} imagine CS+"), (f"{V} imagine CS+", f"{I} view CS+"), (f"{V} view CS+", f"{I} view CS+"), (f"{V} view CS-", f"{V} imagine CS-"),
    (f"{I} imagine CS-", f"{I} view CS-"), (f"{V} imagine CS-", f"{I} view CS-"), (f"{V} view CS-", f"{I} view CS-"), (f"{I} imagine CS-", f"{V} imagine CS-"), (f"{V} view CS-", f"{I} imagine CS-")]}
for cid, pr in SP.items():
    md(f"### {cid}\n\n{T.quote(cid)}")
    if cid == "scr-other-pairs-not-different":
        body = '''
d = scr_pairs(pairs)
show(d[d.people == main])
print("\\nPairs with p < 0.05 under the other readings:")
show(d[(d.people != main) & (d.p < .05)])'''
    else:
        body = "\nshow(scr_pairs(pairs))"
        if cid in ("scr-imagery-acquisition", "scr-visual-acquisition"):
            body += '\nprint("paper:", [S7[c] for c in pairs[0]], "(mean, SD); tolerances", [round(S7[c][1] / 27 ** .5, 3) for c in pairs[0]])'
    code(f'''
pairs = {pr}{body}
plot_pairs(pairs, "SCR, main reading: each person's difference, mean and 95% interval", cells[main], {{}}, "Difference in mean SCR (√µS)")
''', f"claim:{cid}")
    md(T.result(cid))
md(f"### scr-no-order-effect\n\n{T.quote('scr-no-order-effect')}")
code('''
for k, m in {**cells, **shown}.items():
    tab = {}
    for t, name in b.PHASES.items():
        q = m[[c for c in m if c.startswith(t)]].dropna()
        x = np.stack([q[[f"{t} {c} CS+", f"{t} {c} CS-"]].values for c in ("imagine", "view")], -1)
        tab[f"{name} phase"] = b.order_anova(x, people.order[q.index].values)
    if k == main:
        print(k)
        print(pd.concat(tab).round(4).to_string())
        order_plot(tab, "Terms with phase order, SCR, main reading")
    else:
        d = pd.concat(tab)
        print(f"{k}: smallest p {d.p.min():.3f} ({' '.join(d.p.idxmin())})")
''', "claim:scr-no-order-effect")
md(T.result("scr-no-order-effect"))
for cid, pr, vals, inv in (("scr-bayes-acquisition", SP["scr-imagery-acquisition"] + SP["scr-visual-acquisition"], [12.56, 8.54], False),
                      ("scr-bayes-generalization", SP["scr-no-imagery-to-view-generalization"] + SP["scr-no-view-to-imagery-generalization"], [2.65, 2.49], True)):
    lab = "BF01" if inv else "BF10"
    md(f"### {cid}\n\n{T.quote(cid)}")
    code(f'''
d = scr_pairs({pr})
d["{lab}"] = [b.bf10(t, n){" ** -1" if inv else ""} for t, n in zip(d.t, d.n)]
d["paper"] = {vals} * (len(d) // 2)
show(d[["people", "test", "n", "t", "{lab}", "paper"]])
fig, ax = plt.subplots(figsize=(6, 1.9))
for i, v in enumerate({vals}):
    ax.plot([v * .9, v * 1.1], [i, i], color=ORANGE, lw=9, alpha=.5, label="paper, 10% either way" if i == 0 else None)
    q = d.iloc[i::2]
    ax.scatter(q["{lab}"][1:4], [i - .15] * 3, color=BLUE, s=30, label="other readings" if i == 0 else None)
    ax.scatter(q["{lab}"][:1], [i + .15], color=INK, s=50, label="main reading" if i == 0 else None)
ax.axvline({1 if inv else 3}, color=GREY, lw=1, ls="--")
ax.set(xscale="log", ylim=(-.5, 1.6), yticks=[0, 1], yticklabels=[s.split(" against")[0] for s in d.test[:2]], xlabel="{lab} (log scale; dashed: the criterion's bound)", title="Bayes factors, SCR to CS+ against CS-")
ax.legend(fontsize=7)
fig.tight_layout()
plt.show()
''', f"claim:{cid}")
    md(T.result(cid))

md(T.IMG_MD)
code('''
def brief(g, k=3):
    c = b.significant(g)
    return "; ".join(f"{x['size']} voxels, z {x['z']:.2f} at {x['mm']}, P {x['p']:.3g}" for x in c[:k]) + (f"; and {len(c) - k} more" if len(c) > k else "") if c else \\
        ("none (largest: " + (f"{g['clusters'][0]['size']} voxels, P {g['clusters'][0]['p']:.2f})" if g["clusters"] else f"no voxel above 2.3, highest z {g['z'][g['mask']].max():.2f})"))
VARIANTS = {"main model": {}, "F1 (b): brief events": dict(model="brief events"), "F2 (b): motion regressors": dict(model="motion regressors"),
            "F3 (b): temporal derivatives": dict(model="temporal derivatives"), "shown: with the recovered set": dict(recovered=True), "shown: no outlier de-weighting": dict(outliers=False)}
def table(task, contrast, sign=1, roi=None, minus=None):
    out = {k: b.group_map(results, space, task, contrast, sign=sign, roi=roi, minus=minus, **v) for k, v in VARIANTS.items()}
    for k, g in out.items():
        print(f"  {k} (n = {g['n']}, {int(g['mask'].sum())} voxels, smallest significant cluster {g['kmin']}): {brief(g)}")
    return out
def roi_values(task, contrast):
    """Each person's CS+ minus CS- in the aIn cluster, main model, % signal."""
    j = list(b.CONTRASTS).index(contrast)
    q = space.ain[space.brain]
    peak = fl.regressor([0], 4.0, 20).max()
    return pd.Series({r["sub"]: r["fe"]["main"][0][q & r["valid"], j].mean() * peak / 100 for r in own if r["task"] == task})
def roi_plot(task, contrast, g, title):
    v = roi_values(task, contrast)
    zz = g["z"][g["mask"]]
    fig, ax = plt.subplots(1, 2, figsize=(8, 2.6), width_ratios=[1, 1.3])
    ax[0].scatter(np.linspace(-.2, .2, len(v)), np.sort(v), color=BLUE, s=18)
    ax[0].errorbar(.35, v.mean(), stats.t.ppf(.975, len(v) - 1) * v.std() / len(v) ** .5, fmt="o", color=INK)
    ax[0].axhline(0, color=GREY, lw=1)
    ax[0].set(xlim=(-.5, .6), xticks=[], ylabel="CS+ minus CS- (% signal)", title=f"Mean of the ROI, {len(v)} people")
    ax[1].hist(zz, 30, color=BLUE)
    ax[1].axvline(fl.Z_THRESHOLD, color=ORANGE, lw=2, label="z = 2.3")
    ax[1].set(xlabel="Group z, voxels of the right aIn ROI", ylabel="Voxels", title=title)
    ax[1].legend(fontsize=7.5)
    fig.tight_layout()
    plt.show()
    t, p = stats.ttest_1samp(v, 0)
    print(f"Mean over the ROI per person: {v.mean():.3f}% signal, t({len(v) - 1}) = {t:.2f}, p = {p:.3f} (not the paper's test)")
''')
ROI = {"roi-imagery-acquisition": (I, "imagine", "248 voxels, z 3.82 at (40, 24, 6)"), "roi-visual-acquisition": (V, "view", "185 voxels, z 3.52 at (36, 26, 4), and 23 voxels, z 2.87 at (54, 6, 6)"),
       "roi-imagery-to-view-generalization": (I, "view", "54 voxels, z 3.02 at (38, 26, 2)"), "roi-view-to-imagery-generalization": (V, "imagine", "17 voxels, z 2.45 at (34, 26, 8)")}
for cid, (t, c, pap) in ROI.items():
    md(f"### {cid}\n\n{T.quote(cid)}")
    whole = f'''
print("Whole brain, main model:", brief(b.group_map(results, space, "{t}", "{c}")))'''
    code(f'''
print("Clusters in the right aIn ROI, {c} CS+ above {c} CS-, {'imagery' if t == I else 'visual'} phase:")
g = table("{t}", "{c}", roi=space.ain)
print("  paper (n = 31): {pap}"){whole}
roi_plot("{t}", "{c}", g["main model"], "{c} CS+ above CS-, {'imagery' if t == I else 'visual'} phase")
''', f"claim:{cid}")
    md(T.result(cid))
md(f"### roi-no-csminus-above-csplus\n\n{T.quote('roi-no-csminus-above-csplus')}")
code('''
fig, ax = plt.subplots(figsize=(6, 2.2))
for i, (t, c) in enumerate((("ImAcq", "imagine"), ("VisAcq", "view"), ("ImAcq", "view"), ("VisAcq", "imagine"))):
    print(f"{c} CS- above {c} CS+, {b.PHASES[t]} phase:")
    g = table(t, c, sign=-1, roi=space.ain)["main model"]
    z = np.sort(-b.group_map(results, space, t, c, roi=space.ain)["z"][g["mask"]])
    ax.plot(z, np.full(len(z), i), "|", color=BLUE, ms=12, alpha=.5)
ax.axvline(2.3, color=ORANGE, lw=2, label="z = 2.3")
ax.set(yticks=range(4), yticklabels=["imagine, imagery phase", "view, visual phase", "view, imagery phase", "imagine, visual phase"], xlabel="Group z for CS- above CS+, voxels of the ROI", title="No voxel of the ROI prefers the CS-")
ax.legend(fontsize=7.5)
fig.tight_layout()
plt.show()
''', "claim:roi-no-csminus-above-csplus")
md(T.result("roi-no-csminus-above-csplus"))

md("## Whole-brain maps")
code('''
def slices(g, cuts, title, peaks=()):
    """Axial slices of the group z map (significant clusters in color) on the template; printed peaks as crosses."""
    fig, ax = plt.subplots(1, len(cuts), figsize=(2.2 * len(cuts), 2.9))
    sig = np.zeros(g["z"].shape, bool)
    for c in b.significant(g):
        sig |= c["voxels"]
    step = np.sign(space.affine[0, 0])
    for a, z in zip(np.atleast_1d(ax), cuts):
        k = space.voxel((0, 0, z))[2]
        bg, zz = (np.where(space.brain, space.t1, np.nan)[:, :, k], np.where(sig, g["z"], np.nan)[:, :, k])
        ext = (-91, 91, -127, 91)
        turn = (lambda q: q.T) if step > 0 else (lambda q: q[::-1].T)
        a.imshow(turn(bg), origin="lower", cmap="gray", extent=ext)
        im = a.imshow(turn(np.where(g["mask"], 0, 1)[:, :, k].astype(float) * np.where(space.brain[:, :, k], 1, np.nan)), origin="lower", cmap="Blues", alpha=.25, extent=ext, vmin=0, vmax=1)
        im = a.imshow(turn(zz), origin="lower", cmap="YlOrRd", vmin=1.5, vmax=4.5, extent=ext)
        for p in peaks:
            if abs(p[2] - z) <= 6:
                a.plot(p[0], p[1], "x", color="#1baf7a", ms=8, mew=2)
        a.set_title(f"z = {z} mm", fontsize=8)
        a.axis("off")
    fig.colorbar(im, ax=ax, shrink=.6, label="z")
    fig.suptitle(title, fontsize=9)
    plt.show()
    print("Right of the image is the right hemisphere; green crosses: the paper's peaks within 6 mm; blue tint: brain not covered in everyone")
def describe(g, k=8):
    for c in b.significant(g):
        print(f"   {c['size']} voxels, z {c['z']:.2f} at {c['mm']}, P {c['p']:.3g}: right", dict(list(b.regions(space, c["voxels"], "right", 10).items())[:k]),
              "; left", dict(list(b.regions(space, c["voxels"], "left", 10).items())[:k]))
''')
md(f"### wholebrain-imagery-acquisition\n\n{T.quote('wholebrain-imagery-acquisition')}")
code('''
print("imagine CS+ above imagine CS-, imagery phase, whole brain:")
g = table("ImAcq", "imagine")
describe(g["main model"])
need = ("Insular Cortex", "Frontal Operculum Cortex", "Inferior Frontal Gyrus")
for k, x in g.items():
    full = [c for c in b.significant(x) if all(any(r.startswith(q) for r in b.regions(space, c["voxels"], "right")) for q in need)]
    m = b.match(space, x, (36, 14, -14), ["Insular"], "right")
    left = sum(b.regions(space, c["voxels"], "left").get("Insular Cortex", 0) for c in b.significant(x))
    print(f"{k}: clusters with right insula, operculum and IFG {len(full)}; nearest local maximum to (36, 14, -14): {m['nearest_mm']:.0f} mm; left insula voxels {left}")
slices(g["main model"], (-16, -4, 4, 14, 40), "Imagine CS+ above CS-, imagery phase (n = 28)", [(36, 14, -14)])
''', "claim:wholebrain-imagery-acquisition")
md(T.result("wholebrain-imagery-acquisition"))
md(f"### wholebrain-imagery-csminus-precentral\n\n{T.quote('wholebrain-imagery-csminus-precentral')}")
code('''
print("imagine CS- above imagine CS+, imagery phase, whole brain:")
g = table("ImAcq", "imagine", sign=-1)
describe(g["main model"])
for k, x in g.items():
    m = b.match(space, x, (-52, -8, 38), ["Precentral"], "left")
    print(f"{k}: nearest local maximum {m['nearest_mm']:.0f} mm from (-52, -8, 38); left precentral voxels {m['region_voxels']}; found {m['found']}")
slices(g["main model"], (26, 32, 38, 50), "Imagine CS- above CS+, imagery phase (n = 28)", [(-52, -8, 38)])
''', "claim:wholebrain-imagery-csminus-precentral")
md(T.result("wholebrain-imagery-csminus-precentral"))
md(f"### wholebrain-visual-acquisition\n\n{T.quote('wholebrain-visual-acquisition')}")
code('''
print("view CS+ above view CS-, visual phase, whole brain:")
g = table("VisAcq", "view")
describe(g["main model"])
PEAKS = {"dACC/dmPFC": ((-2, 6, 38), ["Cingulate Gyrus, anterior", "Paracingulate"], None), "right parietal": ((58, -26, 26), ["Supramarginal", "Parietal Operculum"], "right"),
         "right aIn": ((50, -2, 12), ["Insular"], "right"), "left aIn": ((-62, 6, 6), ["Insular"], "left"), "left parietal": ((-58, -30, 28), ["Supramarginal", "Parietal Operculum"], "left")}
print("\\nPaper's peaks inside the volume covered in everyone:", {n: bool(g["main model"]["mask"][space.voxel(p[0])]) for n, p in PEAKS.items()})
print("z of the main model at the paper's peaks:", {n: round(float(g["main model"]["z"][space.voxel(p[0])]), 2) for n, p in PEAKS.items()})
found = pd.DataFrame({k: {n: b.match(space, x, *p) for n, p in PEAKS.items()} for k, x in g.items()}).T
print("Found (distance in mm to the nearest significant local maximum; voxels in the named region):")
print(found.map(lambda d: f"{'yes' if d['found'] else 'no'} ({d['nearest_mm']:.0f}; {d['region_voxels']})").to_string())
slices(g["main model"], (-4, 8, 26, 38, 44), "View CS+ above CS-, visual phase (n = 26)", [p[0] for p in PEAKS.values()])
''', "claim:wholebrain-visual-acquisition")
md(T.result("wholebrain-visual-acquisition"))
md(f"### wholebrain-visual-no-csminus\n\n{T.quote('wholebrain-visual-no-csminus')}")
code('''
print("view CS- above view CS+, visual phase, whole brain:")
g = table("VisAcq", "view", sign=-1)
x = g["main model"]
fig, ax = plt.subplots(figsize=(5, 2.3))
s = [c["size"] for c in x["clusters"]]
ax.bar(range(1, 11), s[:10], color=BLUE, width=.7)
ax.axhline(x["kmin"], color=ORANGE, lw=2, label="smallest significant size")
ax.set(xlabel="Ten largest clusters above z = 2.3", ylabel="Voxels", title="View CS- above CS+: every cluster is below the size threshold")
ax.legend(fontsize=7.5)
fig.tight_layout()
plt.show()
''', "claim:wholebrain-visual-no-csminus")
md(T.result("wholebrain-visual-no-csminus"))
md(f"### no-difference-visual-vs-imagery-acquisition\n\n{T.quote('no-difference-visual-vs-imagery-acquisition')}")
code('''
g = {}
for sign, name in ((1, "visual above imagery acquisition"), (-1, "imagery above visual acquisition")):
    print(name, ", whole brain:")
    g[name] = table("VisAcq", "view", sign=sign, minus=("ImAcq", "imagine"))["main model"]
    print(name, ", right aIn ROI (variant):")
    table("VisAcq", "view", sign=sign, minus=("ImAcq", "imagine"), roi=space.ain)
fig, ax = plt.subplots(1, 2, figsize=(8, 2.4), sharey=True)
for a, (n, x) in zip(ax, g.items()):
    a.bar(range(1, 11), ([c["size"] for c in x["clusters"]] + [0] * 10)[:10], color=BLUE, width=.7)
    a.axhline(x["kmin"], color=ORANGE, lw=2, label="smallest significant size")
    a.set(xlabel="Ten largest clusters above z = 2.3", title=n)
ax[0].set_ylabel("Voxels")
ax[0].legend(fontsize=7.5)
fig.tight_layout()
plt.show()
''', "claim:no-difference-visual-vs-imagery-acquisition")
md(T.result("no-difference-visual-vs-imagery-acquisition"))

md(T.MVPA_MD)
code('''
by = {(r["sub"], r["task"]): r for r in own}
ROUTES = {"imagery-to-visual-acquisition": (("ImAcq", "imagine"), ("VisAcq", "view")), "visual-to-imagery-acquisition": (("VisAcq", "view"), ("ImAcq", "imagine")),
          "imagery-to-view-generalization": (("ImAcq", "imagine"), ("ImAcq", "view")), "view-to-imagery-generalization": (("VisAcq", "view"), ("VisAcq", "imagine"))}
def sets(route, roi, estimate="all trials", scaling="z per run"):
    (t, p), (t2, p2) = ROUTES[route]
    who = [s for s in people.index if (s, t) in by and (s, t2) in by]
    return [(b.patterns(by[s, t], roi, p, estimate, scaling), b.patterns(by[s, t2], roi, p2, estimate, scaling)) for s in who]
def classify(claim, route, roi):
    start, out = seed(claim), []
    select = None if roi == "aIn" else "difference"
    data = sets(route, roi)
    print(f"{len(data)} people, {len(data[0][0][1])} training and {len(data[0][1][1])} test trials each, {data[0][0][0].shape[1]} voxels" + ("" if select is None else ", the 300 with the largest CS+ against CS- difference in training used"))
    runs = [b.crossclassify(data, np.random.default_rng(start + k), select=select) for k in (0, 1000, 2000, 3000, 4000)]
    m = runs[0]
    out.append(("main model", m))
    print(f"main model: mean accuracy {100 * m['mean']:.2f}%, P = {m['p']:.4f} (five seeds: {', '.join(format(r['p'], '.4f') for r in runs)}); null mean {100 * m['null_mean']:.2f}%, its 95th percentile {100 * m['null95']:.2f}%; {int((m['acc'] > .5).sum())} of {len(m['acc'])} people above 50%")
    other = {"M1 (b): one model per trial": dict(estimate="one trial"), "M2 (b): t values": dict(scaling="t value"), "M2 (c): no scaling": dict(scaling="none")}
    for k, v in other.items():
        out.append((k, b.crossclassify(sets(route, roi, **v), np.random.default_rng(start), select=select)))
    if roi == "aIn":
        out.append(("shown: M5, ROI sampled every 3.5 mm", b.crossclassify(sets(route, "aIn 3.5 mm"), np.random.default_rng(start))))
    else:
        out.append(("M3 (b): largest mean response", b.crossclassify(data, np.random.default_rng(start), select="size of mean")))
    for k, r in out[1:]:
        print(f"{k}: mean accuracy {100 * r['mean']:.2f}%, P = {r['p']:.4f}, null 95th percentile {100 * r['null95']:.2f}%")
    fig, ax = plt.subplots(1, 2, figsize=(8, 2.5))
    n = pd.Series(m["acc"]).round(4).value_counts()
    ax[0].bar(100 * n.index, n.values, width=2.5, color=BLUE)
    ax[0].axvline(50, color=GREY, lw=1, ls="--")
    ax[0].axvline(100 * m["mean"], color=ORANGE, lw=2, label="group mean")
    ax[0].set(xlabel="Accuracy (%), dashed: 50%", ylabel="People", title="Each person, main model")
    ax[0].legend(fontsize=7.5)
    ax[1].hist(100 * m["group"], 40, color=GREY)
    ax[1].axvline(100 * m["mean"], color=ORANGE, lw=2, label="observed mean")
    ax[1].axvline(100 * m["null95"], color=INK, lw=1, ls="--", label="95th percentile of null")
    ax[1].set(xlabel="Group mean accuracy under the null (%)", ylabel="Bootstrap samples", title=f"Null distribution, P = {m['p']:.3f}")
    ax[1].legend(fontsize=7.5)
    fig.tight_layout()
    plt.show()
''')
MV = {"mvpa-ain-imagery-to-visual-acquisition": ("imagery-to-visual-acquisition", "aIn"), "mvpa-ain-visual-to-imagery-acquisition": ("visual-to-imagery-acquisition", "aIn"),
      "mvpa-ain-no-imagery-to-view-generalization": ("imagery-to-view-generalization", "aIn"), "mvpa-ain-no-view-to-imagery-generalization": ("view-to-imagery-generalization", "aIn"),
      "mvpa-amygdala-imagery-to-visual-acquisition": ("imagery-to-visual-acquisition", "amygdala"), "mvpa-amygdala-no-visual-to-imagery-acquisition": ("visual-to-imagery-acquisition", "amygdala"),
      "mvpa-amygdala-imagery-to-view-generalization": ("imagery-to-view-generalization", "amygdala"), "mvpa-amygdala-view-to-imagery-generalization": ("view-to-imagery-generalization", "amygdala")}
for cid, (rt, roi) in MV.items():
    md(f"### {cid}\n\n{T.quote(cid)}")
    code(f'classify("{cid}", "{rt}", "{roi}")', f"claim:{cid}")
    md(T.result(cid))
code('print(f"Notebook time {(time.time() - started) / 60:.1f} minutes")')
md(T.SUMMARY)
PYEOF
cat > $TMPDIR/w/dev.py <<'E'
"""Run the notebook's code cells against cached imaging, to develop."""
import sys,os,pickle,re,textwrap
os.environ.setdefault("OMP_NUM_THREADS","1")
W=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[W,"entries/burleigh-2023"]
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
import cells
if __name__=="__main__":
    only=sys.argv[1:] ;G={"__name__":"nb"};n=[0];os.makedirs(W+"/figs",exist_ok=True);cur=[""]
    def sh():
        for i in plt.get_fignums(): plt.figure(i).savefig(f"{W}/figs/{cur[0]}_{i}.png",dpi=60,bbox_inches="tight")
        plt.close("all")
    plt.show=sh
    for k,(ty,tags,src) in enumerate(cells.C):
        if ty!="code": continue
        tag=tags[0] if tags else ""
        cur[0]=f"{k:03d}_"+tag.replace(":","_")
        if tag=="imaging":
            src=src.replace("    results = list(ex.map(b.process, jobs))","    import pickle; results = pickle.load(open(%r,'rb'))"%(W+"/full.pkl"))
        if only and tag.startswith(("claim:","finding")) and not any(o in tag for o in only): continue
        print("\n=====",k,tags,flush=True);exec(compile(src,f"cell{k}","exec"),G)
E
cat > $TMPDIR/w/texts.py <<'E'
HEADER=LOAD=CHECK1=CHECK2=CHECK3=EXCL_MD=EXCL_TXT=SCR_MD=SCR_NOISE=IMG_MD=MVPA_MD=SUMMARY="x"
quote=result=lambda c:"x"
E
cd $TMPDIR/w; time v/bin/python dev.py > dev.log 2>&1; tail -5 dev.log; date -u
```

```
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
54:| 1 | blue | `#257de0` | `#338ced` |
55:| 2 | orange | `#f47230` | `#e76624` |
56:| 3 | aqua | `#00b894` | `#00a888` |
57:| 4 | yellow | `#f2a600` | `#d28e05` |
58:| 5 | magenta | `#ee7fac` | `#e24d8b` |
59:| 6 | green | `#008a17` | `#0aac23` |
60:| 7 | violet | `#6a4ce2` | `#9887ef` |
61:| 8 | red | `#ec4647` | `#eb6263` |
[... 31 more lines not kept]
```

**Agent**

Everything ran on the first pass. I'm switching to the validated palette values and reading the output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/BLUE, ORANGE, GREEN, GREY, INK = .*/BLUE, ORANGE, GREEN, GREY, INK = "#257de0", "#f47230", "#00b894", "#9c9c9c", "#191919"/; s/"#1baf7a"/GREEN/' cells.py; wc -c dev.log; head -c 27000 dev.log
```

```
73765 dev.log

===== 1 []
ds004393 1.0.4: 2660 files, 12.2 GB
ids of the small files read whole:
   participants.tsv 2fc82a6a16b7d1b2b2e70d334bccf58d971df72c
   README e5fb501be7b07f384dbe9334bfb0dafc156375b9
   dataset_description.json acc3724999b2000b13539e846134597bfbcd5073

===== 3 ['imaging']
335 SCR files read in 35 s
336 BOLD runs of 56 person-phases processed in 0 s

===== 5 ['sanity']
participants.tsv: 31 people (sub-27 is not in it), gender {'Female': 17, 'Male': 12, nan: 2} , age 17 to 33, mean 24.31, given for 29
Paper: 31 people, 17 females, 18 to 33 years, mean 24.31
Phase order as written in Set_1: {'VisImAcqcq': 16, 'ImAcq': 15}
Ratings run from 1 to 7 with 0 missing

BOLD files by kind, slices, volumes, voxel size (mm) and TR (s), from every header:
[... 379 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +27001 dev.log | head -c 29000
```

```
0.0078                    -0.0434
                                            low-pass 5 Hz 21 12.0216 0.0024       0.0906 0.0303                      0.0185                    -0.0649
                                          1 s moving mean 21  9.9025 0.0051       0.0873 0.0308                      0.0190                    -0.0619
                              with the two recovered sets 23  7.9606 0.0099       0.1305 0.0288                      0.0517                    -0.0780
                                        everyone with SCR 24 10.5381 0.0036       0.0915 0.0226                      0.0177                    -0.0574

===== 101 ['claim:scr-cs-main-effect']
                                                  reading  n       F      p  conditioned  other  imagine_minus_view_imagery  imagine_minus_view_visual
main: epoch onset, first and last CS- out, root per trial 21 10.6309 0.0039       0.0904 0.0302                      0.0185                    -0.0639
                                     S1 (b): from the cue 21  9.8902 0.0051       0.0535 0.0223                      0.0096                    -0.0156
                          S2 (b): first and last CS- kept 21  8.4753 0.0086       0.0857 0.0250                      0.0232                    -0.0587
                                 S3 (b): root of the mean 21 13.1773 0.0017       0.1373 0.0302                      0.0213                    -0.1096
                                               unfiltered 21  7.4181 0.0131       0.0516 0.0232                      0.0078                    -0.0434
                                            low-pass 5 Hz 21 10.8148 0.0037       0.0906 0.0303                      0.0185                    -0.0649
                                          1 s moving mean 21 10.6656 0.0039       0.0873 0.0308                      0.0190                    -0.0619
                              with the two recovered sets 23 13.0489 0.0015       0.1305 0.0288                   
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; tail -c +56001 dev.log | head -c 29000
```

```
2.3, highest z 0.85)
  F2 (b): motion regressors (n = 26, 303 voxels, smallest significant cluster 1): none (largest: no voxel above 2.3, highest z 1.75)
  F3 (b): temporal derivatives (n = 26, 303 voxels, smallest significant cluster 1): none (largest: no voxel above 2.3, highest z 0.93)
  shown: with the recovered set (n = 27, 303 voxels, smallest significant cluster 1): none (largest: no voxel above 2.3, highest z 0.79)
  shown: no outlier de-weighting (n = 26, 303 voxels, smallest significant cluster 1): none (largest: no voxel above 2.3, highest z 1.02)

===== 151 []

===== 153 ['claim:wholebrain-imagery-acquisition']
imagine CS+ above imagine CS-, imagery phase, whole brain:
  main model (n = 28, 154855 voxels, smallest significant cluster 1105): 6942 voxels, z 4.13 at (32, 14, -16), P 5.58e-08
  F1 (b): brief events (n = 28, 154855 voxels, smallest significant cluster 1067): 9632 voxels, z 4.17 at (32, 16, -14), P 2.36e-10; 1400 voxels, z 4.24 at (-30, 14, -16), P 0.0162
  F2 (b): motion regressors (n = 28, 154855 voxels, smallest significant cluster 1081): 6308 voxels, z 4.05 at (32, 14, -16), P 1.34e-07; 2005 voxels, z 4.04 at (-30, 26, -10), P 0.00275
  F3 (b): temporal derivatives (n = 28, 154855 voxels, smallest significant cluster 1102): 8322 voxels, z 4.22 at (32, 14, -16), P 4.39e-09; 1224 voxels, z 3.71 at (-30, 14, -16), P 0.0333
  shown: with the recovered set (n = 29, 154722 voxels, smallest significant cluster 1115): 9189 voxels, z 4.24 at (32, 14, -16), P 1.24e-09; 1314 voxels, z 3.70 at (-30, 14, -14), P 0.0261
  shown: no outlier de-weighting (n = 28, 154855 voxels, smallest significant cluster 1107): 6948 voxels, z 4.13 at (32, 14, -16), P 5.69e-08
   6942 voxels, z 4.13 at (32, 14, -16), P 5.58e-08: right {'Cingulate Gyrus, anterior division': 552, 'Insular Cortex': 550, 'Paracingulate Gyrus': 534, 'Frontal Pole': 393, 'Frontal Orbital Cortex': 390, 'Superior Frontal Gyrus': 354, 'Inferior Frontal Gyrus, pars opercularis': 280, 'Frontal Oper
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mot.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b,feat_lite as fl,numpy as np,pandas as pd
R=pickle.load(open("full.pkl","rb"));q=pd.DataFrame([x for r in R for x in r["qc"]]);print(q.sort_values("max_shift_mm").tail(8)[["sub","task","run","max_shift_mm","mean_fd_mm","brain_voxels"]]);print(sorted((round(r["dice"],3),r["sub"],r["task"]) for r in R)[:4])
w=q.sort_values("max_shift_mm").iloc[-1];F=pickle.load(open("setup.pkl","rb"))[0]
im=b.nifti(F[b.bold_name(w["sub"],w.task,w.run)]["urls"][0]);D=np.asarray(im.dataobj)[...,3:].astype("f4");m=fl.brain_mask(D.mean(3));R_=fl.Rigid(D[...,D.shape[3]//2],m)
Ms=[R_.fit(D[...,k]) for k in range(D.shape[3])];P=np.array([R_.parameters(M) for M in Ms]);print((P[:,3:]*3.5).round(1)[::6]);print((P[:,:3]*57.3).round(1)[::6])
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
k=int(np.abs(P[:,3:]).max(1).argmax());al=fl.sample(D[...,k],Ms[k],np.argwhere(np.ones(m.shape))).reshape(m.shape);f,a=plt.subplots(1,3,figsize=(9,3))
for x,v in zip(a,(R_.ref,D[...,k],al)): x.imshow(v[32].T,origin="lower",cmap="gray")
plt.savefig("mot.png",dpi=60);c=lambda u:np.corrcoef(u[m],D[...,D.shape[3]//2][m])[0,1];print("vol",k,"corr before/after",c(D[...,k]),c(al))
E
v/bin/python mot.py
```

```
sub    task  run  max_shift_mm  mean_fd_mm  brain_voxels
101    9   ImAcq    6      4.197860    0.306967         40960
256   22   ImAcq    5      4.208303    0.240016         31068
311   28   ImAcq    6      4.568509    1.031584         31168
59     5  VisAcq    6      4.826178    1.024648         39261
57     5  VisAcq    4      5.135363    0.593808         39739
54     5  VisAcq    1      5.223717    1.047995         39583
262   22  VisAcq    5      6.116694    0.271998         30958
55     5  VisAcq    2     16.878224    1.828767         40189
[(np.float64(0.866), 23, 'VisAcq'), (np.float64(0.891), 12, 'ImAcq'), (np.float64(0.899), 12, 'VisAcq'), (np.float64(0.901), 23, 'ImAcq')]
[[ 2.8  9.3  5.6]
 [ 2.4  9.1  5.5]
 [ 2.9  8.1  5.5]
 [ 2.4  3.8  2. ]
 [ 2.1  4.2  2.9]
 [ 1.9  3.7  2.8]
 [ 0.3  0.  -1.1]
 [ 0.2  0.1 -0.8]
 [ 0.1  0.1 -0.4]
 [-0.  -0.  -0. ]
[... 30 more lines not kept]
```

**Agent**

That motion is real: sub-05 made large head movements, and the alignment follows them. Making the edits and reviewing the figures.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p="entries/burleigh-2023/burleigh.py";s=open(p).read()
s=s.replace('FILTERS = ("none", "low-pass 1 Hz", "low-pass 5 Hz", "1 s moving mean")','FILTERS = ("none", "10 ms means", "low-pass 5 Hz", "low-pass 1 Hz", "1 s moving mean")')
s=s.replace('''    sig = {"none": (x, SCR_HZ), "low-pass 1 Hz": (low[1], 100),''','''    fast = x - np.interp(np.arange(len(x)), np.arange(len(y)) * 20 + 9.5, low[1])          # what the 1 Hz filter removes
    sig = {"none": (x, SCR_HZ), "10 ms means": (y, 100), "low-pass 1 Hz": (low[1], 100),''')
s=s.replace('"above 1 Hz only": (y - low[1], 100)}','"above 1 Hz only": (fast, SCR_HZ)}')
s=s.replace('''"temporal derivatives")     # claims file, F1 to F3
''','''"temporal derivatives",     # claims file, F1 to F3
          "motion and derivatives")     # shown only: the nuisance model of Greening et al. (2022), which the paper follows
''')
s=s.replace('if model == "temporal derivatives":','if model in ("temporal derivatives", "motion and derivatives"):').replace('if model == "motion regressors":','if model in ("motion regressors", "motion and derivatives"):')
open(p,"w").write(s)
W=os.environ["TMPDIR"]+"/w/";c=open(W+"cells.py").read()
c=c.replace('''            "F3 (b): temporal derivatives": dict(model="temporal derivatives"),''','''            "F3 (b): temporal derivatives": dict(model="temporal derivatives"), "shown: motion and derivatives": dict(model="motion and derivatives"),''')
c=c.replace('''"low-pass 5 Hz": b.scr_cells(trials, "low-pass 5 Hz"),''','''"10 ms means": b.scr_cells(trials, "10 ms means"), "low-pass 5 Hz": b.scr_cells(trials, "low-pass 5 Hz"),''').replace("[GREY] * 5)","[GREY] * 6)")
c=c.replace('''; person-phases with habituation events:", len(wrong), "of 64")''','''; person-phases with habituation events:", len(wrong), "of 64, among the 31 people", {b.PHASES[t]: int((wrong[wrong["sub"] != 27].task == t).sum()) for t in b.PHASES})''')
c=c.replace('''pd.Series([o["start"] for o in scr])''','''pd.Series([o["start"] for o in scr])          # includes the joined files of the next cell''')
open(W+"cells.py","w").write(c)
E
cd $TMPDIR/w; cat > mont.py <<'E'
import glob,sys,math;from PIL import Image
f=sorted(glob.glob("figs/*.png"));f=f[int(sys.argv[1]):int(sys.argv[2])];n=int(sys.argv[3]);im=[Image.open(x).convert("RGB") for x in f];w=max(i.width for i in im);rows=math.ceil(len(im)/n);h=max(i.height for i in im)
o=Image.new("RGB",(w*n,h*rows),"white");[o.paste(i,((k%n)*w,(k//n)*h)) for k,i in enumerate(im)];o.save("m.png");print(o.size,[x[5:30] for x in f],len(glob.glob("figs/*.png")))
E
v/bin/python mont.py 0 9 3
```

```
(1446, 531) ['007_sanity_1.png', '012_finding-habituation-e', '013_finding-visual-phase-', '014_finding-scr-duplicate', '015_finding-scr-joined_1.', '026_claim_fear-three-way-', '036_claim_fear-imagery-ac', '039_claim_fear-visual-acq', '042_claim_fear-imagery-to'] 56
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m.png"
}
```

Result: no output.

**Message**

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent

The user (workflow prompt) asked me to be the **author of a reproduction attempt** in the reproduction registry (cwd ` branch `attempt/burleigh-2023`), following `docs/protocol.md` (version **`pilot-21`**) exactly. I do Author steps 1 to 5, then run `python tools/entry.py handover entries/burleigh-2023` (step 6). Key instructions:

- Target: doi:10.1093/scan/nsac063 (Burleigh et al. 2023, "Fear in the mind's eye") on OPENNEURO:ds004393, snapshot **1.0.4**, DOI 10.18112/openneuro.ds004393.v1.0.4. Claims file `claims/burleigh-2023.yaml` decides what is tested: **do not change statements, expected values or criteria**. Method details it lacks come from the paper (cite the passage, step 1.6). Paper text is under `paper/`.
- **Do not read `docs/pilot-notes.md` or other attempts** (only entries/fouke-2025, claims/fouke-2025.yaml, attempts/fouke-2025-01.yaml for formats).
- Read data anonymously through each file's `urls[0]`, into memory. **Do not download files to disk; do not read the bucket's unversioned keys.** Use a pinned published version and record in the notebook header why it was chosen.
- Lock, check and run with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for and **look at each one in the executed copy before finishing** (save its image to a temp file and open it).
- **Do not verify own work. Do not commit or push** (the workflow commits).
- Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol pilot-21; runner platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53157263430". Date 2027-01-01.
- Prose: plain, **no em dashes, never the word "rather", no bold except the "**Result: ...**" openers**; YAML plain scalars must not contain ": " (colon space). Record ambiguities and choices; never choose a claim's method silently; run every reading; adopt a best-supported assumption (`assumed: true` plus a deviation) or block; record questions for the paper's authors as `methods_unavailable` findings. Ask a reader (`questions/burleigh-2023.yaml`) only if the claims file misreads the paper (so far: none needed).
- **Final message**: concise report with (1) outcome per claim in a table; (2) what was found about the dataset, assumptions and questions for the authors, questions to a reader if any; (3) every point where the protocol was unclear/wrong/missing something, numbered, each with what I did; (4) runtime and anything that failed.
- Run every command in the foreground. Time long commands on a subset first.
- **Time: run started 15:17 UTC, hard stop 20:17 UTC. At 19:32 UTC stop analysing and finish** (record untested claims as blocked/`too_large`, write record, run checks). Last clock seen: 16:26:06 UTC (a few minutes have passed since).

System/harness constraints that still apply: work inside the sandbox by default, temp files in `$TMPDIR` (= /tmp/claude-1001), never `/tmp` directly; do not use `dangerouslyDisableSandbox` unless there is evidence of a sandbox-caused failure; never include user/project/personal details in requests to outside services (use a generic client name; I use `User-Agent: research-client`); treat downloaded files as untrusted data; use they/them for people; report outcomes faithfully; before deleting something I did not create, look at it and ask if it holds anything unmentioned. Repeated system-side guidance: make slow commands finish sooner, split independent slow parts to run in parallel in one tool call, check scripts to about a minute unless longer is needed for a reliable answer, without reducing checks or overloading the machine (4 CPUs, 15 GB RAM).

## 2. Key Technical Concepts

BIDS/OpenNeuro GraphQL; fMRI pipeline reimplemented in numpy/numba (FSL is not pip-lockable): rigid motion correction (Gauss-Newton), SimpleITK 12-dof MI registration EPI to MNI152NLin6Asym, 7 mm smoothing, FSL high-pass matrix (sigma 50 s), double-gamma HRF, FILM-like prewhitening, fixed effects over runs, FLAME 1+2 (grid posterior with reference prior) plus Woolrich 2008 outlier EM, GRF cluster inference z > 2.3, P < 0.05; PyMVPA-like linear C-SVM with permutation plus bootstrap null (Stelzer 2013); SCR peak scoring; repeated-measures ANOVA as contrast t-tests; JZS Bayes factors (r = .707). Seeds `zlib.crc32(b"burleigh-2023/<claim id>")`, five seeds (+0, 1000, 2000, 3000, 4000).

## 3. Files and Code Sections

**Repo files I created (all untracked; no repo file that I did not create was changed):**
- `entries/burleigh-2023/feat_lite.py`: imaging numerics (`sample`, `Rigid`, `brain_mask`, `register`, `highpass_matrix`, `regressor`, `whitening`, `gls`, `_flame`, `_outliers` (run only where |z|>1), `group_mean`, `smoothness`, `cluster_p`, `clusters`). Docstring states where each parameter comes from.
- `entries/burleigh-2023/burleigh.py`: loading and measures (`snapshot, get, status, nifti_shape, nifti, participants, events, run_events, set_aside, paired, within_anova, order_anova, bf10, scr_run, scr_cells, Space, design, process, crossclassify, patterns, group_map, significant, regions, match`, constants `CODES, EXCLUDED=(5,7,19,28), NOT_ANALYSED=27, DUMMIES=3, RECOVERED={(26,"VisAcq"):19,(29,"ImAcq"):18}, MODELS, FILTERS, CONTRASTS, COLUMNS, OCC_BOX`, TEMPLATE (TemplateFlow S3), OVERLAP (NeuroVault image 437564)).
- `entries/burleigh-2023/requirements.in`: matplotlib nibabel numba numpy pandas scipy SimpleITK (pyarrow etc. not needed; the notebook runner may need ipykernel/nbclient, check what `tools/entry.py` supplies).

**Dev files in `/tmp/claude-1001/w/`** (venv `v/`): `cells.py` (the notebook as a list `C` of (type, tags, source); md cells use `texts.py`), `texts.py` (currently STUBS: HEADER, LOAD, CHECK1, CHECK2, CHECK3, EXCL_MD, EXCL_TXT, SCR_MD, SCR_NOISE, IMG_MD, MVPA_MD, SUMMARY = "x"; `quote(cid)`, `result(cid)` return "x"), `dev.py` (execs code cells against cached imaging `full.pkl`; args filter claim/finding cells; figures saved to `figs/NNN_tag_fig.png`; note the figs are saved at dpi 60), `full.py` (full imaging pass of 56 person-phases, 336 runs, 14 min with 4 spawn processes, writes `full.pkl`), `setup.py`/`setup.pkl` (F, ev, Space), `dev.log` (last full dev output), `mot.png` (not yet viewed). Palette in cells.py now BLUE #257de0, ORANGE #f47230, GREEN #00b894, GREY #9c9c9c, INK #191919.

**Still to create:** `entries/burleigh-2023/entry.yaml` (format as fouke: schema_version 1, name, type reproduction, title, description, license Apache-2.0, notebooks [path, title, runtime_minutes], helpers [burleigh.py, feat_lite.py], related [`openneuro:ds004393/1.0.4` uses_data, `doi:10.1093/scan/nsac063` reproduces]; `lock` writes python version), `reproduce_burleigh_2023.ipynb` (built from cells.py, no outputs, cell tags, cell ids, kernelspec python3), `README.md`, `attempts/burleigh-2023-01.yaml` (schema_version 3, id burleigh-2023-01, datasets [archive openneuro, id ds004393, version 1.0.4, doi 10.18112/openneuro.ds004393.v1.0.4, relation primary], paper doi:..., date, entry, provenance, inputs, outcomes, findings; check `schemas/attempt.schema.json` and how `about`/`severity`/`notebook`/`output` are laid out). README and summary must carry the sentence: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."

entry.py `check` rejects embedded images/data, long numeric literals, figures read from files, local paths (`"/tmp/..."`, `[removed: a home directory path]`), unseeded `default_rng()`, and global `np.random.*` draws.

## 4. Errors and fixes
- Scripts named `grp.py`/`code.py` shadowed stdlib modules: renamed.
- NeuroVault 403 for urllib's default agent: the file is public, works with a generic User-Agent.
- numba: `import math` inside njit failed: module-level `math.erfc`.
- spawn pool needs a `__main__` guard in scripts (fine in the notebook because workers are in the module).
- "aIn native" variant gave different voxels per phase: replaced by "aIn 3.5 mm" common MNI lattice (53 voxels).
- Brain mask widened by one voxel (analysis mask), tight mask kept for registration.
- Synthetic checks run: with zero first-level variance z equals t-to-z within 1e-5; smoothness recovers the simulated FWHM (4.65 to 4.7 against 4.71 voxels); 0 of 12 false positives in null simulations; SVM agreed with sklearn for 23 of 24 people (1 mismatch, presumably a near-zero decision value).

## 5. Problem Solving / facts established

**Dataset**
- v1.0.0 (cited by the paper) lacks participants.tsv and is otherwise the same content (only CHANGES, README, dataset_description, participants.tsv differ): reason for pinning 1.0.4 (latest of 1.0.0 to 1.0.4).
- 31 people in participants.tsv (sub-27 not analysed per README); 17 F, 12 M, 2 n/a; ages 17 to 33, mean 24.31, missing for sub-28, 30; Set_1 garbled "VisImAcqcq" (16) vs "ImAcq" (15).
- BOLD: 384 acquisition runs of 112 volumes, 384 habituation runs of 76, 36 slices (one person 38), 3.5 mm, TR 2; the paper says 109/73 volumes and 76 slices. No slice timing in the files. All 336 analysed recordings distinct.
- **Events**: 330 files with 12 trials; 54 files (sub-24, 26, 28, 31, 32 VisAcq; sub-27, 29, 30, 31 ImAcq) hold 8 trials, 2 per code 2-5, no shock: the habituation design in place of acquisition events. So acquisition events exist for 28 people (imagery), 26 (visual), 24 (both). Habituation events are missing for everyone else (available only 3 imagery, 5 visual of the 31). sub-24 VisAcq run 1 SCR shows 12 cues and 2 shocks against 8 events.
- Trial sequences are shared between participants; SCR triggers match all 72 trials for sub-26 VisAcq = sub-19 and sub-29 ImAcq = sub-18: "recovered" variant only.
- **Clock**: event time zero is the 4th stored volume (after three dummies): HRF fit r .983 at 0 s shift, .435 at -6 s; response peak 7 s.
- **Codes**: README codes hold in both phases (codes 2, 4 above 3, 5: t(27) = 8.71 in 27/28 and t(25) = 5.92 in 25/26). So in the visual phase the 4-per-run CS- (code 5) is *imagined*, 2 viewed, contrary to the paper (four CS- view). First and last trials of each run are code 5 in both phases and are set aside (data override F4's "view CS-").
- **SCR triggers**: "unused" columns are triggers (col 3 CS+ shock cue, col 4 other CS+, col 5 CS-, col 7 shock); 303 runs, 3636/3636 trials agree; cue 1.996 s before onset; shock 3.994 s after onset.
- SCR duplicates: sub-03 ImAcq run 2 = run 3, sub-14 VisAcq run 3 = run 4 (difference 0). Joined files: sub-08 VisAcq 4, sub-12 VisAcq 5, sub-23 ImAcq 2 (2 runs each), sub-23 ImAcq 3 (3 runs); the named run is last. Missing: sub-28, 30, 31, 32 all; sub-25 ImAcq run 1. SCR range is -50 to +50 µS (rails: sub-04, 07 low; sub-20 near +50).
- **T1**: 31 of 32 images return 404 NoSuchVersion in 1.0.4 and 1.0.0; only sub-23 readable (1 mm, 176x256x256). EPI registered directly to the template (Dice .866 to .943; registrations viewed and look good).
- **Excluded four**: leaving out 5, 7, 19, 28 matches 32/32 printed Table S2 values; next best 22. Of these 27, sub-30, 31, 32 have no SCR.
- **ROI**: paper's right aIn ROI = right cluster (304 voxels, 26-connected) of NeuroVault collection 5138 image 437564 "conj-thresholdinputs" (Greening et al. 2022 print k = 304; contains all five Table 1 peaks). Image 437565 (206-voxel insula-restricted mask) is not it (misses two peaks, smaller than 248). HO amygdala 50% = 520 voxels. Inputs to record: NeuroVault 5138/437564, TemplateFlow tpl-MNI152NLin6Asym (T1w, brain mask, HOCPA th25, HOSPA th50, HOCPA tsv). v1.0.0 snapshot also queried for T1 status.

**SCR decision**: the claims file's S5 says unfiltered is main, filtered is an assumption if noise makes peaks unusable. I decided that the noise makes it unusable (unfiltered condition means about 1.0 against the paper's .18 to .38, 94.8% of trials over 0.02, correlates with noise r = .78), so a **1 Hz low-pass** decides, `assumed: true`, with the unfiltered result stated in every note. Readings S1b, S2b, S3b run around it; unfiltered, 5 Hz, 1 s mean, recovered, everyone shown.

**Results from the last dev run (planned outcomes; recheck after the final run)**
- Fear (exact match to all printed values): reproduced: fear-three-way-interaction (F 7.24, p .012; all 31 9.96), fear-percept-by-phase (17.56), fear-cs-main-effect (39.90), fear-imagery-acquisition (4.52/1.81, t 6.11), fear-visual-acquisition (3.93/1.89, t 4.79), fear-imagery-to-view-generalization (2.81/1.37, t 3.54), fear-view-to-imagery-generalization (3.15/1.85, t 3.51), fear-visual-phase-view-vs-imagine (t 2.03, p .0523; all 31 p .019), fear-imagery-phase-imagine-above-view (4.13, 2.37), fear-viewed-stimuli-between-phases (2.11, 2.48), fear-imagined-csplus-between-phases (3.16), fear-generalized-csminus (2.30 p .030; **all 31 p .078, readings differ, (a) decides, assumed: true per R1**), fear-other-pairs-not-different (none), fear-full-sample (all as printed; percept p .0027), fear-no-order-effect (none at 27, smallest .0522; all 31 .0496), fear-bayes-acquisition (9968.59, 429.75), fear-bayes-generalization (23.59, 22.02), effort-interaction (8.16 p .008), effort-pairs-not-different (smallest .056; CS- direction lower in the imagery phase), vividness-no-effects, vividness-robust (6, 6, 5, 5). Consider whether identifying the 27 through Table S2 needs a deviation (yes, state it).
- SCR (main n: 21 for ANOVA, 23 imagery phase, 22 visual; all assumed: true): three-way F 6.57 p .019 reproduced (S1b p .37; unfiltered .22); percept-by-phase F 10.26 p .0045 reproduced (S1b .18); cs-main-effect F 10.63 p .0039 reproduced (all readings); scr-imagery-acquisition partially (p .031, means .277/.147; no reading has both means in tolerance; S3b .420/.274); scr-visual-acquisition reproduced (p .0046; S3b means .425/.210 both within tolerance); scr-no-imagery-to-view not_reproduced (p .045, d .44; unfiltered .092, recovered .061); scr-no-view-to-imagery reproduced (p .79); scr-conditioned-above-generalized partially (.127 and .0023); scr-imagined-csplus-between-phases reproduced (p .0059; S1b .11; unfiltered .998); scr-other-pairs reproduced (none of nine; S3b one pair .042); scr-no-order-effect reproduced (smallest .133); scr-bayes-acquisition not_reproduced (BF10 1.94 and 9.57); scr-bayes-generalization not_reproduced (BF01 .70 and 4.34).
- ROI: roi-imagery-acquisition reproduced (221 voxels z 3.39 at (34,22,4); all readings); roi-visual-acquisition reproduced, assumed (134 voxels z 3.26; none with brief events); roi-imagery-to-view not_reproduced, assumed (none in main; motion-regressor model gives 160 voxels z 3.66); roi-view-to-imagery not_reproduced (none in any reading); roi-no-csminus reproduced.
- Whole brain: imagery-acquisition reproduced (6942 voxels z 4.13 at (32,14,-16), all three regions in all readings; left insula appears in three variants); csminus-precentral reproduced, assumed (1534 voxels z 4.31 at (-48,-16,32), 138 left precentral voxels; brief events none); visual-acquisition partially, assumed (dACC and right insula found; parietal both and left aIn not; motion-regressor model finds all five; brief events none; left aIn peak outside common coverage); visual-no-csminus reproduced; no-difference reproduced (brief events ROI variant 2 voxels).
- MVPA (n 24/24/28/26): aIn imagery-to-visual not_reproduced (52.26%, P .168; seeds .162 to .171; readings .06 to .10); aIn visual-to-imagery not_reproduced (53.12%, P .110); aIn no-imagery-to-view not_reproduced, assumed (53.42%, P .039, seeds .039 to .0497, M2b .23, M2c .15); aIn no-view-to-imagery reproduced, assumed (51.28%, P .29; M2c .017); amygdala imagery-to-visual not_reproduced (P .287); amygdala no-visual-to-imagery reproduced (P .229); amygdala imagery-to-view not_reproduced (P .51); amygdala view-to-imagery not_reproduced (P .64). No outcome seed-sensitive.
- **Blocked**: habituation-imagery-conjunction (`data_missing`: habituation events absent for 28/31 imagery and 26/31 visual); visual-cortex-imagery-phase and visual-cortex-visual-phase (depend on it, `data_missing`).

**Findings planned** (kind, severity): habituation events filed as acquisition / acquisition events missing (major; cell finding-habituation-events); habituation events missing (data_missing, major); visual-phase design differs, CS- imagine doubled (about data, major; finding-visual-phase-design); two SCR files duplicate another run (critical; finding-scr-duplicates); four joined SCR files (major; finding-scr-joined); missing SCR (major; finding-scr-missing); T1 unreadable (major; finding-t1-unreadable); SCR trigger columns called unused (minor; finding-scr-triggers); metadata: Set_1, ages, README codes only "for session 1", dummy-volume wording, README-described shock/orientation columns absent (minor; finding-metadata); volumes/slices/T1 resolution differ from the paper (minor); slice order missing (metadata_insufficient, minor). Paper findings: methods_unavailable questions (SCR filter; motion regressors/derivatives, since Greening et al. 2022 used six motion parameters, derivatives and censoring and that model fits better; event duration; normalization of trial estimates and voxel-ranking signal; slice order; which four people were excluded/confirm 5, 7, 19, 28; whether visual-phase CS- trials were imagined), paper_inconsistency items listed in the claims file comment.

**Deviations common to imaging**: FSL reimplemented; no T1 step; no slice-timing correction (order unknown); 28/26 people not 31; brain mask in place of BET; exact outlier model approximated.

## 6. All user messages
- The initial workflow prompt (section 1), with injected git status and attribution reminders (commit attribution "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" only if committing; I must not commit).
- "Tool loaded."
- The dataviz skill text (loaded by my Skill call).
- Repeated automated reminders about task tools and about making slow commands faster (quoted in section 1). No other user feedback or changes of intent.

## 7. Pending Tasks
1. Resolve motion correction for large motion (see 8), fix the SCR noise measure, add variants.
2. Re-run imaging (`full.py`, 14 min), then dev run; view figures in `figs/`.
3. Write `texts.py` (header with data version reason, claims table, checks, quotes, **Result: ...** conclusions, summary table with the failure sentence), build the notebook, entry.yaml, README, attempt record.
4. `python tools/entry.py lock entries/burleigh-2023`, then `all` (about 20 min expected; limit 60), view every plot from the executed copy, check conclusions against numbers, then `handover`.
5. Final report.

## 8. Current Work
I was investigating a 16.9 mm motion maximum. Result of `mot.py`: it is sub-05 VisAcq run 2 (mean FD 1.83 mm); others at 4 to 6 mm are sub-05 VisAcq 1, 4, 6, sub-22 VisAcq 5 and ImAcq 5, sub-28 ImAcq 6, sub-09 ImAcq 6. The estimated motion is slow and consistent across volumes (up to 11.5 mm and 10.8 degrees), so it looks like real head movement; but at the worst volume (82) correlation with the reference rises only from .20 to .56 after alignment, so the fit may not have fully converged. `mot.png` has not been looked at. Lowest Dice: sub-23 VisAcq .866, sub-12 .891.

Planned code changes not yet made:
- `process` in burleigh.py: start each volume's rigid fit from its neighbour's matrix (from the middle volume outwards) and allow more iterations (about 30), then recheck the correlation for sub-05 VisAcq run 2.
- Add a shown model "motion regressors and derivatives" (as Greening et al. 2022) to `MODELS`, `design` and `VARIANTS` (shown only, does not decide).
- `scr_run`: compute the noise measure from the full-rate signal minus its 1 Hz low-pass (the current "above 1 Hz only" uses the 100 Hz averaged signal and misses noise above 50 Hz: median .036 against unfiltered .566, below 1 Hz -.004), and add a "10 ms means" filter variant to `FILTERS`/shown.
- Extend finding-habituation-events to print habituation events available per phase (3 imagery, 5 visual of 31).

## 9. Optional Next Step
Make the code changes above, verify the motion fix on sub-05 VisAcq run 2, then re-run `full.py` and `dev.py`. This continues directly from my last statement: "Before writing conclusions I need to check two things: a 16.9 mm motion maximum, and my noise measure, which missed noise above 50 Hz. Adding motion regressors also brings back more of the paper's map, so I'll add Greening et al.'s full model as an extra displayed variant." Check `date -u` first.

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e501362c-3f6a-4328-9604-18933899f632.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
date -u; cd entries/burleigh-2023; grep -n "Rigid\|FILTERS\|MODELS\|motion and deriv" burleigh.py; python3 - <<'E'
import re
s=open("feat_lite.py").read();i=s.index("class Rigid");print(s[i:i+3800])
s=open("burleigh.py").read();i=s.index("def process");print(s[i:i+4500])
E
cat $TMPDIR/w/mot.py
```

```
Fri Jan  1 16:28:09 UTC 2027
183:FILTERS = ("none", "10 ms means", "low-pass 5 Hz", "low-pass 1 Hz", "1 s moving mean")
298:MODELS = ("main", "brief events", "motion regressors", "temporal derivatives",     # claims file, F1 to F3
299:          "motion and derivatives")     # shown only: the nuisance model of Greening et al. (2022), which the paper follows
310:    if model in ("temporal derivatives", "motion and derivatives"):
312:    if model in ("motion regressors", "motion and derivatives"):
326:    sums = {m: [np.zeros((len(mm), 2)), np.zeros((len(mm), 2))] for m in MODELS}
337:        R = fl.Rigid(D[..., T // 2], mask)
350:            ref, ref_affine = fl.Rigid(mean, tight), im.affine
367:        for m in MODELS:
433:    for m in MODELS:
class Rigid:
    """Six-parameter least-squares alignment to a reference volume (in place of MCFLIRT)."""

    def __init__(self, ref, mask):
        self.ref = ndi.gaussian_filter(ref.astype("f4"), 1.0)
        self.c = np.array(ref.shape) / 2 - .5
        idx = np.argwhere(ndi.binary_dilation(mask))
        self.idx = idx.astype(float)
        grad = np.stack(np.gradient(self.ref), -1)[tuple(idx.T)]
[... 175 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mot.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
p="entries/burleigh-2023/burleigh.py";s=open(p).read()
old='''        for k in range(T):
            M = R.fit(D[..., k])
            par[k] = R.parameters(M)
'''
new='''        mid, fits = T // 2, {T // 2: np.eye(4)}
        for k in [*range(mid, T), *range(mid - 1, -1, -1)]:  # from the middle outwards, each from its neighbour's fit
            near_k = k if k == mid else k - 1 if k > mid else k + 1
            M = fits[k] = R.fit(D[..., k], start=fits[near_k], iterations=40)
            par[k] = R.parameters(M)
'''
assert old in s;open(p,"w").write(s.replace(old,new))
E
cd $TMPDIR/w; cat > conv.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b,feat_lite as fl,numpy as np
F=pickle.load(open("setup.pkl","rb"))[0]
for sub,task,run in [(5,"VisAcq",2),(5,"VisAcq",4),(22,"VisAcq",5),(28,"ImAcq",6),(9,"ImAcq",6),(1,"ImAcq",1)]:
    D=np.asarray(b.nifti(F[b.bold_name(sub,task,run)]["urls"][0]).dataobj)[...,3:].astype("f4");T=D.shape[3];mid=T//2
    m=fl.brain_mask(D.mean(3));R=fl.Rigid(D[...,mid],m);pts=np.argwhere(m);h=np.c_[pts,np.ones(len(pts))]
    cold=[R.fit(D[...,k]) for k in range(T)]
    warm={mid:np.eye(4)}
    for k in [*range(mid,T),*range(mid-1,-1,-1)]:
        n=k if k==mid else k-1 if k>mid else k+1
        warm[k]=R.fit(D[...,k],start=warm[n],iterations=40)
    import scipy.ndimage as ndi
    def cost(k,M):
        o=fl.sample(ndi.gaussian_filter(D[...,k],1.0,truncate=3),M,R.idx);return np.corrcoef(o,R.v)[0,1]
    gap=np.array([np.abs(h@(cold[k]-warm[k])[:3].T).max()*3.5 for k in range(T)])
    a=np.array([cost(k,cold[k]) for k in range(T)]);w=np.array([cost(k,warm[k]) for k in range(T)]);u=np.array([cost(k,np.eye(4)) for k in range(T)])
    again=np.array([np.abs(h@(R.fit(D[...,k],start=warm[k],iterations=40)-warm[k])[:3].T).max()*3.5 for k in range(T)])
    print(sub,task,run,"gap mm max/median",gap.max().round(2),np.median(gap).round(3),"vols>.5mm",(gap>.5).sum(),"| min corr raw/cold/warm",u.min().round(3),a.min().round(3),w.min().round(3),"| mean",u.mean().round(4),a.mean().round(4),w.mean().round(4),"| refit moves max",again.max().round(3),"worst vol",int(w.argmin()),flush=True)
E
time v/bin/python conv.py; grep -n "Pool\|processes\|\.process" full.py cells.py
```

```
5 VisAcq 2 gap mm max/median 0.23 0.003 vols>.5mm 0 | min corr raw/cold/warm 0.39 0.831 0.831 | mean 0.7525 0.9286 0.9286 | refit moves max 0.007 worst vol 82
5 VisAcq 4 gap mm max/median 0.0 0.0 vols>.5mm 0 | min corr raw/cold/warm 0.853 0.95 0.95 | mean 0.9732 0.995 0.995 | refit moves max 0.001 worst vol 64
22 VisAcq 5 gap mm max/median 0.0 0.0 vols>.5mm 0 | min corr raw/cold/warm 0.802 0.985 0.985 | mean 0.9515 0.9976 0.9976 | refit moves max 0.0 worst vol 57
28 ImAcq 6 gap mm max/median 0.0 0.0 vols>.5mm 0 | min corr raw/cold/warm 0.87 0.987 0.987 | mean 0.9842 0.997 0.997 | refit moves max 0.001 worst vol 108
9 ImAcq 6 gap mm max/median 0.0 0.0 vols>.5mm 0 | min corr raw/cold/warm 0.881 0.996 0.996 | mean 0.996 0.9992 0.9992 | refit moves max 0.0 worst vol 106
1 ImAcq 1 gap mm max/median 0.0 0.0 vols>.5mm 0 | min corr raw/cold/warm 0.998 0.999 0.999 | mean 0.9994 0.9996 0.9996 | refit moves max 0.0 worst vol 8

real	0m18.126s
user	0m15.912s
sys	0m0.640s
full.py:4:from concurrent.futures import ProcessPoolExecutor
full.py:13:    with ProcessPoolExecutor(4,mp_context=mp.get_context("spawn")) as p:
full.py:14:        for r in p.map(b.process,J):
cells.py:16:from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
cells.py:56:with ProcessPoolExecutor(4, mp_context=mp.get_context("spawn")) as ex:
cells.py:60:    results = list(ex.map(b.process, jobs))
cells.py:69:with ThreadPoolExecutor(16) as ex:
cells.py:249:with ThreadPoolExecutor(8) as ex:
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls figs | wc -l; for i in 0 1 2 3 4; do a=$((9+i*10)); v/bin/python - $a $((a+10)) m$i.png <<'E'
import glob,sys,math;from PIL import Image
f=sorted(glob.glob("figs/*.png"))[int(sys.argv[1]):int(sys.argv[2])];n=3;im=[Image.open(x).convert("RGB") for x in f]
rows=[im[i:i+n] for i in range(0,len(im),n)];W=max(sum(i.width for i in r) for r in rows);H=sum(max(i.height for i in r) for r in rows)
o=Image.new("RGB",(W,H),"white");y=0
for r in rows:
    x=0
    for i in r:o.paste(i,(x,y));x+=i.width
    y+=max(i.height for i in r)
o.save(sys.argv[3]);print(o.size,[x[5:40] for x in f])
E
done; cat full.py
```

**Agent calls Bash**

```bash
cd  cat $TMPDIR/w/cells.py
```

```
56
(1267, 590) ['045_claim_fear-view-to-imagery-gene', '048_claim_fear-visual-phase-view-vs', '051_claim_fear-imagery-phase-imagin', '054_claim_fear-viewed-stimuli-betwe', '057_claim_fear-imagined-csplus-betw', '060_claim_fear-generalized-csminus_', '063_claim_fear-other-pairs-not-diff', '066_claim_fear-full-sample_1.png', '069_claim_fear-no-order-effect_1.pn', '072_claim_fear-bayes-acquisition_1.']
(1308, 728) ['075_claim_fear-bayes-generalization', '079_claim_effort-interaction_1.png', '082_claim_effort-pairs-not-differen', '085_claim_vividness-no-effects_1.pn', '088_claim_vividness-robust_1.png', '091_sanity_1.png', '095_claim_scr-three-way-interaction', '098_claim_scr-percept-by-phase_1.pn', '101_claim_scr-cs-main-effect_1.png', '104_claim_scr-imagery-acquisition_1']
(1257, 725) ['107_claim_scr-visual-acquisition_1.', '110_claim_scr-no-imagery-to-view-ge', '113_claim_scr-no-view-to-imagery-ge', '116_claim_scr-conditioned-above-gen', '119_claim_scr-imagined-csplus-betwe', '122_claim_scr-other-pairs-not-diffe', '125_claim_scr-no-order-effect_1.png', '128_claim_scr-bayes-acquisition_1.p', '131_claim_scr-bayes-generalization_', '136_claim_roi-imagery-acquisition_1']
(1441, 580) ['139_claim_roi-visual-acquisition_1.', '142_claim_roi-imagery-to-view-gener', '145_claim_roi-view-to-imagery-gener', '148_claim_roi-no-csminus-above-cspl', '153_claim_wholebrain-imagery-acquis', '156_claim_wholebrain-imagery-csminu', '159_claim_wholebrain-visual-acquisi', '162_claim_wholebrain-visual-no-csmi', '165_claim_no-difference-visual-vs-i', '170_claim_mvpa-ain-imagery-to-visua']
(1428, 441) ['173_claim_mvpa-ain-visual-to-imager', '176_claim_mvpa-ain-no-imagery-to-vi', '179_claim_mvpa-ain-no-view-to-image', '182_claim_mvpa-amygdala-imagery-to-', '185_claim_mvpa-amygdala-no-visual-t', '188_claim_mvpa-amygdala-imagery-to-', '191_claim_mvpa-amygdala-view-to-ima']
import os;os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",NUMBA_NUM_THREADS="1")
import sys,time,pickle,multipr
[... 15 more lines not kept]
```

```
<persisted-output>
Output too large (55.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e501362c-3f6a-4328-9604-18933899f632/tool-results/bb4zy0odk.txt

Preview (first 2KB):
"""Cells of the notebook: list of (type, tags, source). Conclusions are in texts.py."""
import texts as T
C = []
def md(s, *tags): C.append(("markdown", list(tags), s.strip("\n")))
def code(s, *tags): C.append(("code", list(tags), s.strip("\n")))

md(T.HEADER)
code('''
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")          # many small fits: one linear-algebra thread per process
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import multiprocessing as mp
import time
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cp full.pkl full_old.pkl; time v/bin/python full.py > full.log 2>&1; tail -4 full.log
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/cells.py"
}
```

```
real	17m54.732s
user	59m39.851s
sys	7m15.633s
29 ImAcq 81 0.911 0.872 0.67 1050
29 VisAcq 78 0.91 0.868 0.54 1059
30 VisAcq 71 0.933 0.907 0.37 1065
32 ImAcq 73 0.929 0.903 1.11 1069
Shell cwd was reset to
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

Result: no output.

```
1	"""Cells of the notebook: list of (type, tags, source). Conclusions are in texts.py."""
2	import texts as T
3	C = []
4	def md(s, *tags): C.append(("markdown", list(tags), s.strip("\n")))
5	def code(s, *tags): C.append(("code", list(tags), s.strip("\n")))
6	
7	md(T.HEADER)
8	code('''
9	import os
10	os.environ.setdefault("OMP_NUM_THREADS", "1")          # many small fits: one linear-algebra thread per process
11	os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
12	import multiprocessing as mp
13	import time
14	import warnings
15	import zlib
16	from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
17	from itertools import combinations
18	
19	import matplotlib.pyplot as plt
20	import numpy as np
[... 856 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import re
c=open("cells.py").read()
OUT='loc="upper left", bbox_to_anchor=(1, 1)'
# two-panel figures: the left panel's legend goes outside the right panel
c=re.sub(r'ax\[0\]\.legend\(fontsize=7\.5(?:, loc="upper right")?\)', f'ax[1].legend(*ax[0].get_legend_handles_labels(), fontsize=7.5, {OUT})', c)
# MVPA: one legend, from the right panel (its orange line means the same in both)
a=c.index("def classify(");h,t=c[:a],c[a:]
t=t.replace(f'    ax[1].legend(*ax[0].get_legend_handles_labels(), fontsize=7.5, {OUT})\n','',1)
c=h+t
c=re.sub(r'(ax(?:\[1\])?)\.legend\(fontsize=(7(?:\.5)?)(?:, loc="[a-z ]+")?\)', rf'\1.legend(fontsize=\2, {OUT})', c)
c=c.replace('ax.legend(fontsize=7.5, ncol=3, loc="center")',f'ax.legend(fontsize=7.5, {OUT})')
# SCR noise figure: left legend belongs to the left panel
i=c.index('title="sub-03, imagery phase run 1")');j=c.index("\n",c.index("\n",i)+1)
c=c[:i]+'title="sub-03, imagery phase run 1 (grey: as recorded; orange: below 1 Hz)")'+c[j:]
# log axes
c=c.replace('seed = lambda claim','''def log_ticks(ax, ticks):
    """Plain numbers on a log axis, at the given places inside its range."""
    lo, hi = ax.get_xlim()
    ax.set_xticks([t for t in ticks if lo <= t <= hi])
    ax.xaxis.set_major_formatter(lambda v, _: f"{v:g}")
    ax.xaxis.set_minor_formatter(lambda v, _: "")
seed = lambda claim''',1)
def after(c,key,line):
    k=c.index(key);e=c.index("\n",k);return c[:e+1]+line+"\n"+c[e+1:]
c=after(c,'title="Bayes factors, fear of CS+ against CS-")','log_ticks(ax, [10, 20, 30, 40, 100, 300, 1000, 3000, 10000, 30000])')
c=after(c,'title="Bayes factors, SCR to CS+ against CS-")','log_ticks(ax, [.3, .5, 1, 2, 3, 5, 10, 20, 30, 50, 100])')
c=after(c,'by reading (orange: main; grey: shown only)")','log_ticks(ax, [.001, .002, .005, .01, .02, .05, .1, .2, .5])')
c=c.replace('def compare(pairs, table=None):','''NAMES.update({f"{t}_{w}_{c}i": f"{'CS+' if c == 'Csp' else 'CS-'}, {b.PHASES[t]} phase" for t in b.PHASES for w in ("effort", "vivid") for c in ("Csp", "Csm")})
def compare(pairs, table=None):''').replace(', names={})',')')
open("cells.py","w").write(c)
E
grep -n "legend(" cells.py; cat dev.py; time v/bin/python dev.py > dev.log 2>&1; grep -n "Traceback\|Error" dev.log; wc dev.log
```

```
143:ax[1].legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
184:ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
224:ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
340:ax[1].legend(*ax[0].get_legend_handles_labels(), fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
400:ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
413:    ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
440:ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
490:ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
525:ax[1].legend(fontsize=7, loc="upper left", bbox_to_anchor=(1, 1))
573:ax[1].legend(*ax[0].get_legend_handles_labels(), fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
656:ax.legend(fontsize=7, loc="upper left", bbox_to_anchor=(1, 1))
692:    ax[1].legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
721:ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
808:ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
827:ax[1].legend(*ax[0].get_legend_handles_labels(), fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
870:    ax[1].legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
"""Run the notebook's code cells against cached imaging, to develop."""
import sys,os,pickle,re,textwrap
os.environ.setdefault("OMP_NUM_THREADS","1")
W=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[W,"entries/burleigh-2023"]
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; sed -n 1,175p dev.log | cut -c1-330
```

```
Fri Jan  1 16:51:39 UTC 2027

===== 1 []
ds004393 1.0.4: 2660 files, 12.2 GB
ids of the small files read whole:
   participants.tsv 2fc82a6a16b7d1b2b2e70d334bccf58d971df72c
   README e5fb501be7b07f384dbe9334bfb0dafc156375b9
   dataset_description.json acc3724999b2000b13539e846134597bfbcd5073

===== 3 ['imaging']
335 SCR files read in 35 s
336 BOLD runs of 56 person-phases processed in 1 s

===== 5 ['sanity']
participants.tsv: 31 people (sub-27 is not in it), gender {'Female': 17, 'Male': 12, nan: 2} , age 17 to 33, mean 24.31, given for 29
Paper: 31 people, 17 females, 18 to 33 years, mean 24.31
Phase order as written in Set_1: {'VisImAcqcq': 16, 'ImAcq': 15}
Ratings run from 1 to 7 with 0 missing

BOLD files by kind, slices, volumes, voxel size (mm) and TR (s), from every header:
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "===== 9[0-9]" dev.log; awk '/^===== 9[0-9]/{p=1} /^===== 13[3-9]/{p=0} p' dev.log | cut -c1-260
```

```
357:===== 91 ['sanity']
374:===== 93 []
378:===== 95 ['claim:scr-three-way-interaction']
392:===== 98 ['claim:scr-percept-by-phase']
===== 91 ['sanity']
2790 trials of 24 people. Peak measure, median (microsiemens): unfiltered 0.566; above 1 Hz only 0.444; below 1 Hz -0.004
Trials above the 0.02 criterion: unfiltered 94.8%, above 1 Hz only 97.0%, below 1 Hz 25.7%
Across people, the unfiltered mean correlates with the noise measure at r = 0.994 and with the slow measure at r = 0.123

Condition means (square root of microsiemens):
                     none  10 ms means  low-pass 5 Hz  low-pass 1 Hz  1 s moving mean  paper  paper SE
cell                                                                                                  
ImAcq imagine CS+   1.052        0.421          0.304          0.277            0.268   0.38     0.075
ImAcq imagine CS-   0.980        0.296          0.167          0.147            0.142   0.22     0.042
ImAcq view CS+      1.008        0.337          0.218          0.192            0.185   0.25     0.044
ImAcq view CS-      0.974        0.279          0.144          0.122            0.116   0.21     0.042
VisAcq imagine CS+  0.994        0.275          0.125          0.110            0.107   0.20     0.040
VisAcq imagine CS-  0.977        0.267          0.123          0.105            0.101   0.18     0.031
VisAcq view CS+     1.088        0.413          0.272          0.259            0.251   0.36     0.067
VisAcq view CS-     0.995        0.276          0.132          0.111            0.108   0.20     0.033
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/^===== 13[3-9]/{p=1} p' dev.log | cut -c1-420 | head -150
```

```
===== 134 []

===== 136 ['claim:roi-imagery-acquisition']
Clusters in the right aIn ROI, imagine CS+ above imagine CS-, imagery phase:
  main model (n = 28, 304 voxels, smallest significant cluster 1): 234 voxels, z 3.39 at (34, 22, 4), P 0.00428
  F1 (b): brief events (n = 28, 304 voxels, smallest significant cluster 1): 267 voxels, z 3.65 at (54, 6, 6), P 0.00368
  F2 (b): motion regressors (n = 28, 304 voxels, smallest significant cluster 1): 282 voxels, z 3.91 at (32, 24, 2), P 0.00307
  F3 (b): temporal derivatives (n = 28, 304 voxels, smallest significant cluster 1): 248 voxels, z 3.47 at (34, 22, 2), P 0.00404
  shown: motion and derivatives (n = 28, 304 voxels, smallest significant cluster 1): 290 voxels, z 3.85 at (34, 22, 2), P 0.00291
  shown: with the recovered set (n = 29, 304 voxels, smallest significant cluster 1): 281 voxels, z 3.58 at (34, 22, 4), P 0.00357
  shown: no outlier de-weighting (n = 28, 304 voxels, smallest significant cluster 1): 234 voxels, z 3.39 at (34, 22, 4), P 0.00428
  paper (n = 31): 248 voxels, z 3.82 at (40, 24, 6)
Whole brain, main model: 6917 voxels, z 4.12 at (32, 14, -16), P 5.65e-08
Mean over the ROI per person: 0.143% signal, t(27) = 3.02, p = 0.005 (not the paper's test)

===== 139 ['claim:roi-visual-acquisition']
Clusters in the right aIn ROI, view CS+ above view CS-, visual phase:
  main model (n = 26, 303 voxels, smallest significant cluster 1): 131 voxels, z 3.26 at (40, 20, 0), P 0.00725; 1 voxels, z 2.36 at (48, 4, 6), P 0.0217
  F1 (b): brief events (n = 26, 303 voxels, smallest significant cluster 1): none (largest: no voxel above 2.3, highest z 2.11)
  F2 (b): motion regressors (n = 26, 303 voxels, smallest significant cluster 1): 51 voxels, z 3.48 at (58, 8, 8), P 0.0117; 46 voxels, z 2.87 at (36, 22, 0), P 0.0121
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/^===== 13[3-9]/{p=1} p' dev.log | cut -c1-420 | tail -n +151
```

```
shown: no outlier de-weighting   yes (6; 819)     no (36; 0)  yes (10; 401)   no (64; 0)      no (62; 0)
Right of the image is the right hemisphere; green crosses: the paper's peaks within 6 mm; blue tint: brain not covered in everyone

===== 162 ['claim:wholebrain-visual-no-csminus']
view CS- above view CS+, visual phase, whole brain:
  main model (n = 26, 156081 voxels, smallest significant cluster 1326): none (largest: 398 voxels, P 0.65)
  F1 (b): brief events (n = 26, 156081 voxels, smallest significant cluster 1492): none (largest: 406 voxels, P 0.67)
  F2 (b): motion regressors (n = 26, 156081 voxels, smallest significant cluster 1124): none (largest: 331 voxels, P 0.71)
  F3 (b): temporal derivatives (n = 26, 156081 voxels, smallest significant cluster 1305): none (largest: 440 voxels, P 0.58)
  shown: motion and derivatives (n = 26, 156081 voxels, smallest significant cluster 1103): none (largest: 471 voxels, P 0.46)
  shown: with the recovered set (n = 27, 155896 voxels, smallest significant cluster 1318): none (largest: 409 voxels, P 0.63)
  shown: no outlier de-weighting (n = 26, 156081 voxels, smallest significant cluster 1347): none (largest: 398 voxels, P 0.65)

===== 165 ['claim:no-difference-visual-vs-imagery-acquisition']
visual above imagery acquisition , whole brain:
  main model (n = 24, 151733 voxels, smallest significant cluster 1201): none (largest: 29 voxels, P 1.00)
  F1 (b): brief events (n = 24, 151733 voxels, smallest significant cluster 1257): none (largest: 12 voxels, P 1.00)
  F2 (b): motion regressors (n = 24, 151733 voxels, smallest significant cluster 1114): none (largest: 620 voxels, P 0.27)
  F3 (b): temporal derivatives (n = 24, 151733 voxels, smallest significant cluster 1184): none (largest: 15 voxels, P 1.00)
  shown: motion and derivatives (n = 24, 151733 voxels, smallest significant cluster 1116): none (largest: 409 voxels, P 0.56)
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cmp.py <<'E'
import pickle,sys,numpy as np
sys.path.insert(0,"entries/burleigh-2023")
A=pickle.load(open("full_old.pkl","rb"));B=pickle.load(open("full.pkl","rb"))
print({k:type(v).__name__ for k,v in B[0].items()})
K={(r["sub"],r["task"]):r for r in A}
out=[]
for r in B:
    a=K[r["sub"],r["task"]];c=r["fe"]["main"][0][:,0];d=a["fe"]["main"][0][:,0];v=r["valid"]&a["valid"]
    qa={q["run"]:q for q in a["qc"]};dm=max(abs(q["max_shift_mm"]-qa[q["run"]]["max_shift_mm"]) for q in r["qc"])
    G=np.nan
    for k in ("G","affine","registration"):
        if k in r: G=np.abs(r[k]-a[k]).max()
    out.append((round(np.corrcoef(c[v],d[v])[0,1],4),r["sub"],r["task"],round(a["dice"],3),round(r["dice"],3),round(dm,2),G))
for o in sorted(out)[:25]: print(o)
print("median r",np.median([o[0] for o in out]))
E
v/bin/python cmp.py; python3 - <<'E'
s=open("entries/burleigh-2023/feat_lite.py").read();i=s.index("    def run(tx, smooth");print(s[i:i+2600])
E
```

```
{'sub': 'int', 'task': 'str', 'fe': 'dict', 'valid': 'ndarray', 'trials': 'list', 'qc': 'list', 'occ': 'ndarray', 'fir': 'list', 'dice': 'float64', 'seconds': 'float'}
(np.float64(0.7418), 23, 'VisAcq', np.float64(0.866), np.float64(0.9), np.float64(0.0), nan)
(np.float64(0.9798), 7, 'ImAcq', np.float64(0.918), np.float64(0.917), np.float64(0.0), nan)
(np.float64(0.9828), 29, 'VisAcq', np.float64(0.911), np.float64(0.91), np.float64(0.0), nan)
(np.float64(0.983), 16, 'VisAcq', np.float64(0.906), np.float64(0.906), np.float64(0.0), nan)
(np.float64(0.9841), 16, 'ImAcq', np.float64(0.908), np.float64(0.907), np.float64(0.0), nan)
(np.float64(0.9907), 18, 'ImAcq', np.float64(0.923), np.float64(0.922), np.float64(0.0), nan)
(np.float64(0.9949), 14, 'ImAcq', np.float64(0.912), np.float64(0.913), np.float64(0.0), nan)
(np.float64(0.9955), 2, 'ImAcq', np.float64(0.906), np.float64(0.906), np.float64(0.0), nan)
(np.float64(0.9956), 8, 'VisAcq', np.float64(0.927), np.float64(0.931), np.float64(0.0), nan)
(np.float64(0.9961), 21, 'VisAcq', np.float64(0.913), np.float64(0.914), np.float64(0.0), nan)
(np.float64(0.9962), 1, 'ImAcq', np.float64(0.925), np.float64(0.924), np.float64(0.0), nan)
(np.float64(0.9964), 6, 'ImAcq', np.float64(0.916), np.float64(0.914), np.float64(0.0), nan)
(np.float64(0.9965), 24, 'ImAcq', np.float64(0.93), np.float64(0.93), np.float64(0.0), nan)
(np.float64(0.9967), 11, 'VisAcq', np.float64(0.933), np.float64(0.933), np.float64(0.0), nan)
(np.float64(0.9967), 22, 'ImAcq', np.float64(0.918), np.float64(0.918), np.float64(0.0), nan)
(np.float64(0.9968), 8, 'ImAcq', np.float64(0.931), np.float64(0.932), np.float64(0.0), nan)
(np.float64(0.9968), 12, 'ImAcq', np.float64(0.891), np.float64(0.891), np.float64(0.0), nan)
(np.float64(0.997), 22, 'VisAcq', np.float64(0.915), np.float64(0.915), np.float64(0.0), nan)
(np.float64(0.9972), 10, 'VisAcq', np.float64(0.92), np.float64(0.918), np.float64(0.0), nan)
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/burleigh-2023/feat_lite.py";s=open(p).read()
s=s.replace('''        R.Execute(fixed, moving)

    rigid = sitk.Euler3DTransform()
    rigid.SetCenter((cf * flip).tolist())
    rigid.SetTranslation(((cm - cf) * flip).tolist())
    run(rigid, [6, 3], [4, 2], 2.)
    tx = sitk.AffineTransform(3)
    tx.SetCenter(rigid.GetCenter())
    tx.SetMatrix(rigid.GetMatrix())
    tx.SetTranslation(rigid.GetTranslation())
    run(tx, [4, 2, 0], [3, 2, 1], 1.)
''','''        R.Execute(fixed, moving)
        return R.GetMetricValue()                          # minus the mutual information: lower is better

    # several starts, since a single one can stop in a local optimum: the best mutual information is kept
    rigids = []
    for pitch in (-.25, 0., .25):
        r = sitk.Euler3DTransform()
        r.SetCenter((cf * flip).tolist())
        r.SetRotation(pitch, 0., 0.)
        r.SetTranslation(((cm - cf) * flip).tolist())
        rigids.append((run(r, [6, 3], [4, 2], 2.), len(rigids), r))
    fits = []
    for _, k, r in sorted(rigids, key=lambda q: q[:2]):
        tx = sitk.AffineTransform(3)
        tx.SetCenter(r.GetCenter())
        tx.SetMatrix(r.GetMatrix())
        tx.SetTranslation(r.GetTranslation())
        fits.append((run(tx, [4, 2, 0], [3, 2, 1], 1.), k, tx))
    tx = min(fits, key=lambda q: q[:2])[2]
''')
open(p,"w").write(s)
E
cd $TMPDIR/w; cat > reg.py <<'E'
import os;os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",NUMBA_NUM_THREADS="1")
import sys,pickle,time,multiprocessing as mp;sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b,feat_lite as fl,numpy as np
from concurrent.futures import ProcessPoolExecutor
def one(a):
    s,t,u,S=a
    im=b.nifti(u);D=np.asarray(im.dataobj)[...,3:].astype("f4");mean=D[...,50:60].mean(3);m=fl.brain_mask(mean)
    pts=np.argwhere(S.brain)[::50];P=np.c_[S.mm(pts),np.ones(len(pts))]
    G=[];t0=time.time()
    for k in range(3):
        rg=np.random.default_rng(k);x=mean if k==0 else (mean+rg.normal(0,.003*mean[m].mean(),mean.shape)).astype("f4")
        G.append(fl.register(x,m,im.affine,S.t1,S.brain,S.affine))
    tm=(time.time()-t0)/3
    gap=[np.sqrt((((P@(g-G[0]).T)[:,:3])**2).sum(1)) for g in G[1:]]
    return s,t,[round(g.mean(),2) for g in gap],[round(g.max(),2) for g in gap],round(tm,1)
if __name__=="__main__":
    F,ev,S=pickle.load(open("setup.pkl","rb"))
    J=[(s,t,F[b.bold_name(s,t,1)]["urls"][0],S) for s,t in [(23,"VisAcq"),(7,"ImAcq"),(16,"VisAcq"),(29,"VisAcq"),(12,"ImAcq"),(14,"ImAcq"),(18,"ImAcq"),(1,"ImAcq")]]
    with ProcessPoolExecutor(4,mp_context=mp.get_context("spawn")) as p:
        for r in p.map(one,J):print(*r,flush=True)
E
time v/bin/python reg.py
```

```
23 VisAcq [np.float64(1.74), np.float64(0.8)] [np.float64(4.35), np.float64(1.66)] 13.7
7 ImAcq [np.float64(0.51), np.float64(0.31)] [np.float64(1.37), np.float64(0.68)] 9.3
16 VisAcq [np.float64(2.33), np.float64(2.04)] [np.float64(6.26), np.float64(4.89)] 23.0
29 VisAcq [np.float64(0.53), np.float64(1.09)] [np.float64(1.15), np.float64(2.13)] 10.0
12 ImAcq [np.float64(0.31), np.float64(0.27)] [np.float64(0.71), np.float64(0.5)] 7.7
14 ImAcq [np.float64(0.51), np.float64(0.17)] [np.float64(1.05), np.float64(0.43)] 8.2
18 ImAcq [np.float64(0.55), np.float64(0.62)] [np.float64(1.16), np.float64(1.2)] 11.3
1 ImAcq [np.float64(0.41), np.float64(0.48)] [np.float64(0.87), np.float64(1.01)] 5.4

real	1m20.812s
user	4m34.457s
sys	0m2.558s
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > reg2.py <<'E'
import os;os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",NUMBA_NUM_THREADS="1")
import sys,pickle,time,multiprocessing as mp;sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b,feat_lite as fl,numpy as np,SimpleITK as sitk
from concurrent.futures import ProcessPoolExecutor
src=open(fl.__file__).read()
CFG={"now":{},
 "smooth end":{"[4, 2, 0], [3, 2, 1], 1.)":"[4, 3, 2], [3, 2, 2], 1.)"},
 "smooth, all voxels, slow":{"[4, 2, 0], [3, 2, 1], 1.)":"[4, 3, 2], [3, 2, 2], 1.)","SetMetricSamplingStrategy(R.REGULAR)":"SetMetricSamplingStrategy(R.NONE)","1e-3, 200, .6":"1e-4, 400, .8"},
 "0 end, all voxels, slow":{"[4, 2, 0], [3, 2, 1], 1.)":"[4, 2, 1], [3, 2, 1], 1.)","SetMetricSamplingStrategy(R.REGULAR)":"SetMetricSamplingStrategy(R.NONE)","1e-3, 200, .6":"1e-4, 400, .8"}}
def one(a):
    s,t,u,S,name=a
    q=src
    for x,y in CFG[name].items():
        assert x in q,x; q=q.replace(x,y)
    q=q.replace("for pitch in (-.25, 0., .25)","for pitch in (0.,)")
    M={"__name__":"m"};exec(compile(q,"m","exec"),M)
    im=b.nifti(u);D=np.asarray(im.dataobj)[...,3:].astype("f4");mean=D[...,50:60].mean(3);m=fl.brain_mask(mean)
    P=S.mm(np.argwhere(S.brain)[::50]);P=np.c_[P,np.ones(len(P))]
    G=[];t0=time.time()
    for k in range(3):
        x=mean if k==0 else (mean+np.random.default_rng(k).normal(0,.003*mean[m].mean(),mean.shape)).astype("f4")
        G.append(M["register"](x,m,im.affine,S.t1,S.brain,S.affine))
    w=fl.sample(m.astype("f4"),np.linalg.inv(im.affine)@G[0],S.mm(np.argwhere(np.ones(S.brain.shape))[::7]))>.5;r=S.brain.ravel()[::7]
    return name,s,t,[round(float(np.linalg.norm((P@(g-G[0]).T)[:,:3],axis=1).mean()),2) for g in G[1:]],"dice",round(2*(w&r).sum()/(w.sum()+r.sum()),3),"s each",round((time.time()-t0)/3,1)
if __name__=="__main__":
    F,ev,S=pickle.load(open("setup.pkl","rb"))
    J=[(s,t,F[b.bold_name(s,t,1)]["urls"][0],S,n) for n in CFG for s,t in [(23,"VisAcq"),(16,"VisAcq"),(29,"VisAcq"),(1,"ImAcq")]]
    with ProcessPoolExecutor(4,mp_context=mp.get_context("spawn")) as p:
        for r in p.map(one,J):print(*r,flush=True)
E
time v/bin/python reg2.py
```

```
now 23 VisAcq [1.44, 4.88] dice 0.903 s each 3.4
now 16 VisAcq [1.69, 1.84] dice 0.92 s each 9.8
now 29 VisAcq [0.43, 0.35] dice 0.914 s each 3.1
now 1 ImAcq [0.46, 0.24] dice 0.932 s each 2.6
smooth end 23 VisAcq [4.54, 4.88] dice 0.89 s each 2.5
smooth end 16 VisAcq [1.08, 1.24] dice 0.905 s each 3.1
smooth end 29 VisAcq [0.98, 0.81] dice 0.898 s each 2.1
smooth end 1 ImAcq [0.59, 0.66] dice 0.918 s each 1.7
smooth, all voxels, slow 23 VisAcq [0.29, 0.01] dice 0.897 s each 3.1
smooth, all voxels, slow 16 VisAcq [0.01, 0.01] dice 0.914 s each 7.8
smooth, all voxels, slow 29 VisAcq [0.02, 0.02] dice 0.899 s each 3.6
smooth, all voxels, slow 1 ImAcq [0.03, 0.03] dice 0.92 s each 3.9
0 end, all voxels, slow 23 VisAcq [0.37, 0.01] dice 0.902 s each 5.1
0 end, all voxels, slow 16 VisAcq [0.02, 0.03] dice 0.915 s each 17.9
0 end, all voxels, slow 29 VisAcq [0.03, 0.01] dice 0.915 s each 6.7
0 end, all voxels, slow 1 ImAcq [0.01, 0.01] dice 0.932 s each 5.0

real	1m33.153s
user	4m16.368s
sys	0m3.593s
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
p="entries/burleigh-2023/feat_lite.py";s=open(p).read()
for a,b in (("        R.SetMetricSamplingStrategy(R.REGULAR)\n        R.SetMetricSamplingPercentage(.3)\n","        R.SetMetricSamplingStrategy(R.NONE)                # every voxel: with a sample, the optimum moved by 2 mm under 0.3% noise\n"),
            ("1e-3, 200, .6","1e-4, 400, .8"),("run(tx, [4, 2, 0], [3, 2, 1], 1.)","run(tx, [4, 2, 1], [3, 2, 1], 1.)"),("sorted(rigids, key=lambda q: q[:2]):","sorted(rigids, key=lambda q: q[:2])[:2]:")):
    assert a in s,a; s=s.replace(a,b)
open(p,"w").write(s)
E
cd $TMPDIR/w; v/bin/python reg.py && cp full.pkl full_v2.pkl && v/bin/python full.py > full.log 2>&1; tail -2 full.log; v/bin/python - <<'E'
s=open("cmp.py").read().replace("full_old.pkl","full_v2.pkl");exec(s)
E
date -u
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
}
```

**Agent calls Read**

```json
{
 "file_path": "claims/burleigh-2023.yaml"
}
```

**Agent calls Bash**

```bash
cd  cat schemas/attempt.schema.json | head -c 14000; cat attempts/fouke-2025-01.yaml | head -c 16000
```

**Agent calls Bash**

```bash
cd  cat entries/fouke-2025/entry.yaml; cat entries/fouke-2025/README.md; ls entries/fouke-2025; python3 - <<'E'
import json,glob
nb=json.load(open(glob.glob("entries/fouke-2025/*.ipynb")[0]))
print(nb["metadata"],nb["nbformat"],nb["nbformat_minor"])
for c in nb["cells"]:
    if c["cell_type"]=="markdown": print("----",c.get("metadata"),"\n","".join(c["source"])[:1500])
E
```

```
23 VisAcq [np.float64(0.25), np.float64(0.01)] [np.float64(0.66), np.float64(0.02)] 16.2
7 ImAcq [np.float64(0.01), np.float64(0.0)] [np.float64(0.03), np.float64(0.01)] 15.4
16 VisAcq [np.float64(0.04), np.float64(0.01)] [np.float64(0.11), np.float64(0.03)] 46.6
29 VisAcq [np.float64(0.04), np.float64(0.02)] [np.float64(0.08), np.float64(0.03)] 18.9
12 ImAcq [np.float64(0.02), np.float64(0.02)] [np.float64(0.05), np.float64(0.03)] 12.0
14 ImAcq [np.float64(0.01), np.float64(0.01)] [np.float64(0.02), np.float64(0.02)] 14.4
18 ImAcq [np.float64(0.01), np.float64(0.02)] [np.float64(0.01), np.float64(0.04)] 21.2
1 ImAcq [np.float64(0.01), np.float64(0.01)] [np.float64(0.03), np.float64(0.03)] 11.9
30 VisAcq 75 0.935 0.911 0.37 1274
32 ImAcq 74 0.929 0.904 1.11 1279
{'sub': 'int', 'task': 'str', 'fe': 'dict', 'valid': 'ndarray', 'trials': 'list', 'qc': 'list', 'occ': 'ndarray', 'fir': 'list', 'dice': 'float64', 'seconds': 'float'}
(np.float64(0.7279), 16, 'VisAcq', np.float64(0.906), np.float64(0.899), np.float64(0.0), nan)
(np.float64(0.7525), 16, 'ImAcq', np.float64(0.907), np.float64(0.897), np.float64(0.0), nan)
(np.float64(0.9824), 18, 'ImAcq', np.float64(0.922), np.float64(0.923), np.float64(0.0), nan)
(np.float64(0.9889), 29, 'VisAcq', np.float64(0.91), np.float64(0.912), np.float64(0.0), nan)
(np.float64(0.995), 7, 'ImAcq', np.float64(0.917), np.float64(0.918), np.float64(0.0), nan)
(np.float64(0.9951), 2, 'ImAcq', np.float64(0.906), np.float64(0.91), np.float64(0.0), nan)
(np.float64(0.9953), 8, 'ImAcq', np.float64(0.932), np.float64(0.933), np.float64(0.0), nan)
(np.float64(0.9956), 19, 'ImAcq', np.float64(0.905), np.float64(0.907), np.float64(0.0), nan)
(np.float64(0.9961), 11, 'ImAcq', np.float64(0.932), np.float64(0.934), np.float64(0.0), nan)
[... 19 more lines not kept]
```

```
1	# Claims for burleigh-2023, "Fear in the mind's eye: the neural correlates of differential fear
2	# acquisition to imagined conditioned stimuli", Social Cognitive and Affective Neuroscience,
3	# doi:10.1093/scan/nsac063, on OpenNeuro ds004393.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The article as served by PubMed Central (PMC10036874, JATS flattened to text), in full,
8	# with Tables 1 to 3 and the figure legends, and its supplement (scan-22-022-File013.docx), in full,
9	# including the tables and the map it holds as images. No PDF was supplied and the main figures were
10	# not seen, so nothing below is read from Figures 1 to 8. The text mentions two supplementary files;
11	# one was supplied, and it holds every supplementary section the text cites. Every quote is from the
12	# article. The p-values of the order, vividness, full-sample and "other pairs" claims are from the
13	# supplement, mostly from tables that are images, so the checker cannot find them in the text; they
14	# were read from the images.
15	#
16	# Code read. None. The paper links no analysis code. The dataset, its page and its files were not opened.
17	#
18	# Data the paper used, as it reports them. 31 healthy adults (17 females, 18 to 33 years). All 31 are
19	# in the imaging analyses. 27 are in the self-report and SCR analyses: two non-responders (no
20	# detectable response after a shock) and two with excessive noise in the SCR are left out. Each person
[... 828 more lines not kept]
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

```
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "One attempt at reproducing the claims of a target",
  "description": "Draft. To be revised after the pilot. An attempt is recorded whether or not it produced a working notebook.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "id",
    "datasets",
    "paper",
    "date",
    "provenance",
    "outcomes"
  ],
  "properties": {
    "schema_version": {
      "const": 3
    },
    "id": {
[... 709 more lines not kept]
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
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > s16.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b,feat_lite as fl,numpy as np
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as plt
F,ev,S=pickle.load(open("setup.pkl","rb"))
src=open(fl.__file__).read()
im=b.nifti(F[b.bold_name(16,"VisAcq",1)]["urls"][0]);D=np.asarray(im.dataobj)[...,3:].astype("f4");mean=D[...,50:60].mean(3);m=fl.brain_mask(mean)
allv=np.argwhere(np.ones(S.brain.shape,bool));out=[]
for p in (-.25,0.,.25):
    q=src.replace("for pitch in (-.25, 0., .25)",f"for pitch in ({p},)").replace("    tx = min(fits, key=lambda q: q[:2])[2]","    print('pitch start',%r,'MI',-fits[0][0]);tx = min(fits, key=lambda q: q[:2])[2]"%p)
    M={"__name__":"m"};exec(compile(q,"m","exec"),M)
    G=M["register"](mean,m,im.affine,S.t1,S.brain,S.affine);A=np.linalg.inv(im.affine)@G
    v=fl.sample(mean,A,S.mm(allv)).reshape(S.brain.shape);w=fl.sample(m.astype("f4"),A,S.mm(allv)).reshape(S.brain.shape)>.5
    U,s,Vt=np.linalg.svd(G[:3,:3]);R=U@Vt
    print(" dice",round(2*(w&S.brain).sum()/(w.sum()+S.brain.sum()),3),"scales",s.round(3),"pitch deg",round(np.degrees(np.arctan2(R[2,1],R[2,2])),1),"det",round(np.linalg.det(G[:3,:3]),3));out.append((p,v))
fig,ax=plt.subplots(3,4,figsize=(13,10))
for r,(p,v) in enumerate(out):
    for c,(x,y) in enumerate((((2,0,0),None),((-36,0,0),None),((0,-20,0),None),((0,0,4),None))):
        k=S.voxel(x);ix=[(k[0],slice(None),slice(None)),(k[0],slice(None),slice(None)),(slice(None),k[1],slice(None)),(slice(None),slice(None),k[2])][c]
        ax[r,c].imshow(v[ix].T,origin="lower",cmap="gray");t=np.where(S.brain,S.t1,0)[ix].T
        ax[r,c].contour(t,levels=[t.max()*.25,t.max()*.62],colors=["#f47230","#257de0"],linewidths=.7);ax[r,c].axis("off");ax[r,c].set_title(f"start {p}")
fig.tight_layout();fig.savefig("s16.png",dpi=70)
E
v/bin/python s16.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python dev.py > dev.log 2>&1; grep -n "Traceback\|Error" dev.log; awk '/^===== 13[3-9]/{p=1} /^===== 168/{p=0} p' dev.log | grep -v "recovered set\|no outlier\|Right of the\|highest z -\|matching" | cut -c1-330; awk '/^===== 168/{p=1} p' dev.log | cut -c1-240
```

```
pitch start -0.25 MI 0.3336187534899664
 dice 0.912 scales [1.038 0.95  0.725] pitch deg 1.1 det 0.715
pitch start 0.0 MI 0.33353250094488884
 dice 0.912 scales [1.038 0.95  0.724] pitch deg 1.1 det 0.714
pitch start 0.25 MI 0.3336095007300001
 dice 0.912 scales [1.038 0.95  0.725] pitch deg 1.1 det 0.715
Shell cwd was reset to
```

```
===== 134 []

===== 136 ['claim:roi-imagery-acquisition']
Clusters in the right aIn ROI, imagine CS+ above imagine CS-, imagery phase:
  main model (n = 28, 304 voxels, smallest significant cluster 1): 224 voxels, z 3.37 at (34, 20, 4), P 0.00446
  F1 (b): brief events (n = 28, 304 voxels, smallest significant cluster 1): 265 voxels, z 3.63 at (54, 6, 6), P 0.00373
  F2 (b): motion regressors (n = 28, 304 voxels, smallest significant cluster 1): 282 voxels, z 3.84 at (32, 24, 2), P 0.0031
  F3 (b): temporal derivatives (n = 28, 304 voxels, smallest significant cluster 1): 250 voxels, z 3.45 at (34, 20, 2), P 0.00401
  shown: motion and derivatives (n = 28, 304 voxels, smallest significant cluster 1): 289 voxels, z 3.83 at (34, 20, 2), P 0.00297
  paper (n = 31): 248 voxels, z 3.82 at (40, 24, 6)
Whole brain, main model: 6907 voxels, z 4.09 at (32, 14, -16), P 6.81e-08
Mean over the ROI per person: 0.141% signal, t(27) = 2.97, p = 0.006 (not the paper's test)

===== 139 ['claim:roi-visual-acquisition']
Clusters in the right aIn ROI, view CS+ above view CS-, visual phase:
  main model (n = 26, 303 voxels, smallest significant cluster 1): 133 voxels, z 3.18 at (40, 20, 0), P 0.00703; 1 voxels, z 2.47 at (48, 4, 6), P 0.0201
  F1 (b): brief events (n = 26, 303 voxels, smallest significant cluster 1): none (largest: no voxel above 2.3, highest z 2.07)
  F2 (b): motion regressors (n = 26, 303 voxels, smallest significant cluster 1): 48 voxels, z 3.46 at (58, 8, 8), P 0.0116; 46 voxels, z 2.90 at (36, 22, 0), P 0.0118
  F3 (b): temporal derivatives (n = 26, 303 voxels, smallest significant cluster 1): 141 voxels, z 3.17 at (40, 20, 0), P 0.00683; 2 voxels, z 2.48 at (48, 4, 6), P 0.0208
  shown: motion and derivatives (n = 26, 303 voxels, smallest significant cluster 1): 52 voxels, z 3.46 at (58, 10, 6), P 0.0128; 39 voxels, z 2.85 at (36, 22, 0), P 0.0143
[... 195 more lines not kept]
```

**Agent**

All three starts agree for sub-16, so the optimum is stable. But it scales one axis by .725, which would mean an implausibly flat brain. I'll check the picture.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/s16.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > scl.py <<'E'
import os;os.environ.update(OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",NUMBA_NUM_THREADS="1")
import sys,pickle,multiprocessing as mp;sys.path.insert(0,"entries/burleigh-2023")
import burleigh as b,feat_lite as fl,numpy as np
from concurrent.futures import ProcessPoolExecutor
def one(a):
    s,t,u,S=a
    im=b.nifti(u);D=np.asarray(im.dataobj)[...,50:60].astype("f4");mean=D.mean(3);m=fl.brain_mask(mean)
    G=fl.register(mean,m,im.affine,S.t1,S.brain,S.affine);A=G[:3,:3]
    return s,t,np.linalg.norm(A,axis=0).round(3).tolist(),round(np.linalg.det(A),3),im.shape[2]
if __name__=="__main__":
    F,ev,S=pickle.load(open("setup.pkl","rb"))
    J=[(s,t,F[b.bold_name(s,t,1)]["urls"][0],S) for s in range(1,33) if s!=27 for t in ("ImAcq",)]+[(s,"VisAcq",F[b.bold_name(s,"VisAcq",1)]["urls"][0],S) for s in (16,23,12)]
    with ProcessPoolExecutor(4,mp_context=mp.get_context("spawn")) as p:
        for r in sorted(p.map(one,J),key=lambda r:min(r[2])):print(*r,flush=True)
E
time v/bin/python scl.py
```

```
16 ImAcq [0.949, 1.024, 0.728] 0.705 36
16 VisAcq [0.95, 1.034, 0.731] 0.716 36
7 ImAcq [1.049, 0.963, 0.798] 0.805 36
20 ImAcq [0.914, 1.003, 0.8] 0.73 36
31 ImAcq [0.975, 0.985, 0.811] 0.778 36
25 ImAcq [0.926, 0.923, 0.814] 0.688 36
28 ImAcq [0.924, 0.951, 0.824] 0.723 36
23 ImAcq [1.002, 1.074, 0.831] 0.887 36
22 ImAcq [0.916, 0.994, 0.836] 0.761 36
2 ImAcq [0.867, 1.008, 0.837] 0.731 36
23 VisAcq [1.003, 1.07, 0.838] 0.894 36
17 ImAcq [0.95, 0.994, 0.844] 0.797 36
3 ImAcq [0.922, 1.056, 0.851] 0.828 36
30 ImAcq [0.975, 0.997, 0.852] 0.828 36
8 ImAcq [0.949, 0.963, 0.855] 0.78 36
15 ImAcq [0.96, 0.954, 0.855] 0.783 36
11 ImAcq [0.978, 1.015, 0.857] 0.85 36
13 ImAcq [0.949, 1.005, 0.857] 0.817 36
5 ImAcq [1.045, 0.993, 0.858] 0.89 36
14 ImAcq [1.031, 1.014, 0.872] 0.911 36
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; date -u; sed -n 168,357p dev.log | cut -c1-230; sed -n '/^===== 5 /,/^===== 9 /p' dev.log | tail -28; awk '/^===== 136/{p=1} /^===== 168/{p=0} p' dev.log | grep "recovered set\|no outlier" | cut -c1-200; python3 - <<'E'
s=open("texts.py").read();print(s[:1500])
E
sed -n 1,80p entries/burleigh-2023/burleigh.py; python3 -c "
import yaml;d=yaml.safe_load(open('claims/burleigh-2023.yaml'));print(len(d['claims']))"; sed -n '/"findings"/,$p' schemas/attempt.schema.json | head -150
```

```
<persisted-output>
Output too large (30KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e501362c-3f6a-4328-9604-18933899f632/tool-results/b7gr7fcz3.txt

Preview (first 2KB):
Fri Jan  1 17:28:13 UTC 2027
Dot area is the number of people; black, mean and 95% interval; every rating is inside the axes

===== 29 ['claim:fear-percept-by-phase']
27 people: percept x phase: F(1, 26) = 17.56, p = 0.00028
   CS+ minus CS-, mean: conditioned modality 2.7 (imagine, imagery phase) and 2.04 (view, visual phase); other modality 1.44 and 1.3
   imagine minus view, mean over CS type: imagery phase 1.07 , visual phase -0.41 ; CS+ mean 3.6 , CS- mean 1.73 ; main effect of percept p = 0.0049
all 31: percept x phase: F(1, 30) = 21.94, p = 5.7e-05
   CS+ minus CS-, mean: conditioned modality 2.61 (imagine, imagery phase) and 1.97 (view, visual phase); other modality 1.19 and 1.23
   imagine minus view, mean over CS type: imagery phase 1.26 , visual phase -0.53 ; CS+ mean 3.52 , CS- mean 1.77 ; main effect of percept p = 0.0027

===== 32 ['claim:fear-cs-main-effect']
27 people: CS type: F(1, 26) = 39.90, p = 1.1e-06
   CS+ minus CS-, mean: conditioned modality 2.7 (imagine, imagery phase) and 2.04 (view, visual phase); other modality 1.44 and 1.3
   imagine minus view, mean over CS type: imagery phase 1.07 , visual phase -0.41 ; CS+ mean 3.6 , CS- mean 1.73 ; main effect of percept p = 0.0049
all 31: CS type: F(1, 30) = 40.33, p = 5.3e-07
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import glob,math;from PIL import Image
fs=sorted(glob.glob("figs/*.png"))
def mk(f,out,n=3):
    im=[Image.open(x).convert("RGB") for x in f]
    rows=[im[i:i+n] for i in range(0,len(im),n)];W=max(sum(i.width for i in r) for r in rows);H=sum(max(i.height for i in r) for r in rows)
    o=Image.new("RGB",(W,H),"white");y=0
    for r in rows:
        x=0
        for i in r:o.paste(i,(x,y));x+=i.width
        y+=max(i.height for i in r)
    o.save(out)
pick=lambda ks:[f for f in fs if any(k in f for k in ks)]
mk(pick(["007_","012_","013_","014_","026_","066_","069_","072_","075_","079_","088_","091_"]),"n1.png")
mk(pick(["095_","098_","101_","125_","128_","131_","136_","139_","153_","159_","162_","170_"]),"n2.png")
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/n1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/n2.png"
}
```

```
Shell cwd was reset to
```

Result: no output.

Result: no output.

**Agent**

The plots are readable now, with no legends over data. Next I'll read the rest of the ratings output.

**Agent calls Bash**

```bash
sed -n 24,185p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e501362c-3f6a-4328-9604-18933899f632/tool-results/b7gr7fcz3.txt | cut -c1-200
```

```
27 people imagine CS+, imagery phase against imagine CS-, imagery phase 27  4.5185  1.8148 2.7037 6.1062 0.0 1.1751
   all 31 imagine CS+, imagery phase against imagine CS-, imagery phase 31  4.5806  1.9677 2.6129 6.3522 0.0 1.1409

===== 39 ['claim:fear-visual-acquisition']
   people                                                  test  n  mean_a  mean_b   diff      t      p      d
27 people view CS+, visual phase against view CS-, visual phase 27  3.9259  1.8889 2.0370 4.7899 0.0001 0.9218
   all 31 view CS+, visual phase against view CS-, visual phase 31  3.9032  1.9355 1.9677 5.0904 0.0000 0.9143

===== 42 ['claim:fear-imagery-to-view-generalization']
   people                                                    test  n  mean_a  mean_b   diff      t      p      d
27 people view CS+, imagery phase against view CS-, imagery phase 27  2.8148  1.3704 1.4444 3.5432 0.0015 0.6819
   all 31 view CS+, imagery phase against view CS-, imagery phase 31  2.6129  1.4194 1.1935 3.1581 0.0036 0.5672

===== 45 ['claim:fear-view-to-imagery-generalization']
   people                                                        test  n  mean_a  mean_b   diff      t      p      d
27 people imagine CS+, visual phase against imagine CS-, visual phase 27  3.1481  1.8519 1.2963 3.5122 0.0016 0.6759
   all 31 imagine CS+, visual phase against imagine CS-, visual phase 31  3.0000  1.7742 1.2258 3.6759 0.0009 0.6602

===== 48 ['claim:fear-visual-phase-view-vs-imagine']
   people                                                     test  n  mean_a  mean_b   diff      t      p      d
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '186,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e501362c-3f6a-4328-9604-18933899f632/tool-results/b7gr7fcz3.txt | cut -c1-240
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: This Bash command contains multiple operations. The following part requires approval: sed -n '186,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e501362c-3f6a-4328-9604-18933899f632/tool-results/b7gr7fcz3.txt
```

**Agent calls Grep**

```json
{
 "pattern": "medians:|recovered set|no outlier|codes 2 and 4|View trials|Shift of|Occipital response in|Motion correction|Overlap \\(Dice|^ImAcq  |^VisAcq  ",
 "path": "/tmp/claude-1001/w/dev.log",
 "output_mode": "content"
}
```

```
32:Motion correction: largest shift in a run, median over runs 0.61 mm, maximum 16.88 mm; mean framewise displacement, median 0.169 mm
33:Overlap (Dice) of each person's registered brain mask with the template's: 0.892 to 0.943
38:View trials, imagery phase: occipital response peaks 7.0 s after the event onset when volume 4 is time zero.
39:Shift of the events that fits the HRF best: 0 s (r = 0.98 ); r with no shift 0.98 ; r if time zero were the first stored volume (shift -6 s) 0.417
44:ImAcq      1.187        0.030     1.302        0.126      0.166              -0.139
45:VisAcq     1.057        0.056     0.856        0.189      1.193              -0.256
46:ImAcq: codes 2 and 4 above 3 and 5: t(27) = 8.78, 27 of 28 people; codes 2 and 5 above 3 and 4: t = -0.12
47:VisAcq: codes 2 and 4 above 3 and 5: t(25) = 6.21, 25 of 26 people; codes 2 and 5 above 3 and 4: t = 1.37
67:ImAcq              2   2        2   2           2   2        2   2           4   4
68:VisAcq             2   2        2   2           2   2        2   2           4   4
70:Occipital response in the visual phase: code 4 0.856 , code 5 0.189 %; paired t(25) = 3.23, 21 of 26 people
353:27 people medians: {'ImAcq_vivid_Cspi': 6.0, 'ImAcq_vivid_Csmi': 6.0, 'VisAcq_vivid_Cspi': 5.0, 'VisAcq_vivid_Csmi': 5.0}
354:all 31 medians: {'ImAcq_vivid_Cspi': 6.0, 'ImAcq_vivid_Csmi': 6.0, 'VisAcq_vivid_Cspi': 5.0, 'VisAcq_vivid_Csmi': 5.0}
388:                              with the two recovered sets 23 6.3748 0.0193       0.1305 0.0288                      0.0517                    -0.0780
402:                              with the two recovered sets 23  7.9606 0.0099       0.1305 0.0288                      0.0517                    -0.0780
415:                              with the two recovered sets 23 13.0489 0.0015       0.1305 0.0288                      0.0517                    -0.0780
439:                              with the two recovered sets ImAcq imagine CS+ against ImAcq imagine CS- 24  0.3235  0.17
[... 49 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/burleigh-2023/burleigh.py"
}
```

```
1	"""Loading and measures for OpenNeuro ds004393 (Burleigh et al. 2023, doi:10.1093/scan/nsac063).
2	
3	Everything is read into memory from the addresses OpenNeuro gives for snapshot 1.0.4. Where a choice
4	comes from is said at each function: "claims file" means the criterion or Method R, S, F or M of
5	claims/burleigh-2023.yaml, which cites the paper; "data" means what the files themselves show.
6	"""
7	import gzip
8	import hashlib
9	import io
10	import json
11	import re
12	import time
13	import urllib.error
14	import urllib.request
15	import zlib
16	from concurrent.futures import ThreadPoolExecutor
17	
18	import nibabel as nib
19	import numba as nb
20	import numpy as np
[... 572 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "schemas/attempt.schema.json",
 "offset": 440
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/texts.py"
}
```

```
1	HEADER=LOAD=CHECK1=CHECK2=CHECK3=EXCL_MD=EXCL_TXT=SCR_MD=SCR_NOISE=IMG_MD=MVPA_MD=SUMMARY="x"
2	quote=result=lambda c:"x"
3
```

```
440	                  "type": "boolean"
441	                },
442	                "reason": {
443	                  "description": "The verifier's reason, in its own words.",
444	                  "type": "string"
445	                },
446	                "response": {
447	                  "description": "What the author changed or replied, kept apart from the verifier's reason.",
448	                  "type": "string"
449	                },
450	                "outcome": {
451	                  "description": "The outcome the verifier would give.",
452	                  "enum": [
453	                    "reproduced",
454	                    "partially_reproduced",
455	                    "not_reproduced",
456	                    "blocked"
457	                  ]
458	                }
459	              }
[... 390 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "ipykernel|nbclient|nbconvert|def check|embedded|L2_SIZE|papers/|README",
 "path": "tools/entry.py",
 "output_mode": "content"
}
```

```
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
71:MAX_LITERAL_NUMBERS = 200                 # more numbers than this in one literal is "embedded data"
182:def check(entry_dir: Path) -> Report:
351:                                        f"papers/author-notes/{key}.yaml")
353:                report.error(where, f"the paper's authors had sent notes (papers/author-notes/{key}.yaml) when this "
375:                                    f"to the notebook and the README, and remove it from `findings`")
648:    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
663:            [str(python), "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
c=open("cells.py").read()
c=c.replace('''n_trials = ev.groupby(["sub", "task", "run"]).size()
bold''','''n_trials = ev.groupby(["sub", "task", "run"]).size()
v1 = b.snapshot("1.0.0")
print("Version 1.0.0 (cited by the paper) against", b.VERSION, ": files only in the newer", sorted(set(files) - set(v1)), "; only in the older", sorted(set(v1) - set(files)),
      "; changed", sorted(n for n in set(files) & set(v1) if files[n]["id"] != v1[n]["id"]))
bold''',1)
c=c.replace('''n_phase = {t:''','''def shift(s, t):
    """How far the template's brain moves (mm) when the registration is repeated on the same image with 0.3% noise."""
    im = b.nifti(files[b.bold_name(s, t, 1)]["urls"][0])
    mean = np.asarray(im.dataobj[..., b.DUMMIES:]).astype("f4")[..., 50:60].mean(3)
    mask = fl.brain_mask(mean)
    noisy = (mean + np.random.default_rng(seed("registration")).normal(0, .003 * mean[mask].mean(), mean.shape)).astype("f4")
    A, B = (fl.register(x, mask, im.affine, space.t1, space.brain, space.affine) for x in (mean, noisy))
    p = np.c_[space.mm(np.argwhere(space.brain)[::50]), np.ones(len(np.argwhere(space.brain)[::50]))]
    return np.linalg.norm((p @ (A - B).T)[:, :3], axis=1).mean(), np.linalg.norm(A[:3, 2])
for s, t in ((16, "ImAcq"), (16, "VisAcq"), (23, "VisAcq"), (1, "ImAcq")):
    d, z = shift(s, t)
    print(f"Registration repeated with 0.3% noise, sub-{s:02d} {t}: mean shift {d:.2f} mm; head height relative to the template {z:.2f}")
n_phase = {t:''',1)
# blocked section before the closing timing cell
c=c.replace('''code('print(f"Notebook time''','''md(T.BLOCKED)
code('print(f"Notebook time''')
open("cells.py","w").write(c)
E
cat > rec.py <<'E'
"""Outcome, conclusion and deviations of every claim: the source of the notebook's text, the README and the record."""
R,P,N,B="reproduced","partially_reproduced","not_reproduced","blocked"
NB="reproduce_burleigh_2023.ipynb"
D27="The paper does not name the four people it leaves out, and neither does the dataset. They are taken to be sub-05, sub-07, sub-19 and sub-28, the only four whose removal gives all 32 means and SDs of Supplementary Table S2 (the next best set of four gives 22)."
DF=["SCR filter, assumed. The paper names no filter (SCR collection and analysis). The stored signal has noise so large that the unfiltered peak measure follows the noise and not the skin response, so a 1 Hz low-pass (second-order Butterworth, run forwards and backwards) is applied. The 1 Hz cut is a choice of this attempt. The unfiltered result and three other filters are shown.",
    "21 to 23 of the paper's 27 people. sub-30, sub-31 and sub-32 have no SCR files, and the acquisition events are missing for sub-24 and sub-26 (visual phase) and sub-29 (imagery phase).",
    "Two runs are left out because their SCR files hold another run (sub-03 imagery run 2, sub-14 visual run 3), and sub-25 imagery run 1 is missing. In four joined files the last 12 trials are used, which match the named run's events.",
    D27]
QF="For the authors, was the SCR filtered before the peaks were taken, and how."
DI=["FSL's steps are written again in Python (feat_lite.py), as FSL cannot be installed in the locked environment. This covers motion correction, smoothing, high-pass filter, prewhitening, fixed effects, FLAME, outlier de-weighting and cluster inference. BET is replaced by an intensity threshold.",
    "31 of the 32 T1 images cannot be downloaded, so each person's mean EPI is registered straight to the template with 12 parameters.",
    "No slice-timing correction, as the files do not give the slice order.",
    "{n} of the paper's 31 people. The acquisition events of the others are not in the dataset."]
DV="In the files the doubled CS- trials of the visual phase, and the first and last trials that are set aside, are imagined, where the paper says viewed. The set-aside trials are therefore imagine CS- trials in both phases. This leaves the equal trial numbers per condition that the paper asks for."
DA="The right aIn map is not printed or linked in the paper. It is taken to be the right cluster (304 voxels) of the overlap map that Greening et al. (2022) deposited on NeuroVault, which has the size they print and holds all five Table 1 peaks."
DM=["The SVM is a linear C-SVM written in numba with PyMVPA's default cost, as PyMVPA cannot be installed for the entry's Python version. Kernel and cost are not stated in the paper (M4)."]
QM="For the authors, were motion parameters or temporal derivatives in the first-level model, and were events modelled as 4 s epochs or brief events."
QC="For the authors, how were the trial estimates normalized before classification."
C={}
def add(cid,o,text,dev=(),extra="",assumed=False,measured=None,blocked_by=None):
    C[cid]=dict(outcome=o,text=text,dev=list(dev),extra=extra,assumed=assumed,measured=measured,blocked_by=blocked_by)
add("fear-three-way-interaction",R,"The three-way interaction is F(1, 26) = 7.24, p = 0.012, the paper's values. CS+ minus CS- is 2.70 and 2.04 in the conditioned modality and 1.44 and 1.30 in the other. All 31 people give F(1, 30) = 9.96, p = 0.0036, in the same direction.",[D27])
add("fear-percept-by-phase",R,"The interaction is F(1, 26) = 17.56, p = 0.00028, the paper's F. Imagining minus viewing is 1.07 in the imagery phase and -0.41 in the visual phase. All 31 people give F(1, 30) = 21.94, p = 5.7e-05.",[D27])
add("fear-cs-main-effect",R,"The main effect of CS type is F(1, 26) = 39.90, p = 1.1e-06, the paper's F, with means of 3.60 for the CS+ and 1.73 for the CS-. All 31 people give F(1, 30) = 40.33. The main effect of percept, which the text says is not significant, has p = 0.0049, as in the paper's Table S3. It is not judged.",[D27])
add("fear-imagery-acquisition",R,"The means are 4.52 and 1.81, t(26) = 6.11, d = 1.18, the paper's values. All 31 people give 4.58 and 1.97, t(30) = 6.35, also within tolerance.",[D27],measured=[4.52,1.81])
add("fear-visual-acquisition",R,"The means are 3.93 and 1.89, t(26) = 4.79, d = 0.92, the paper's values. All 31 people give 3.90 and 1.94, t(30) = 5.09, also within tolerance.",[D27],measured=[3.93,1.89])
add("fear-imagery-to-view-generalization",R,"The means are 2.81 and 1.37, t(26) = 3.54, p = 0.0015, the paper's values. All 31 people give 2.61 and 1.42, p = 0.0036, also within tolerance.",[D27],measured=[2.81,1.37])
add("fear-view-to-imagery-generalization",R,"The means are 3.15 and 1.85, t(26) = 3.51, p = 0.0016, the paper's values. All 31 people give 3.00 and 1.77, p = 0.0009, also within tolerance. The effect size is d = 0.68, where the paper prints 0.86.",[D27],measured=[3.15,1.85])
add("fear-visual-phase-view-vs-imagine",R,"In the 27 people the difference is 0.78 points, t(26) = 2.03, p = 0.0523, d = 0.39, the paper's values, so the paper's test does not find it. It rests on the sample. With all 31 people the difference is 0.90 points and p = 0.019, so this is weak evidence that the two do not differ.",[D27])
add("fear-imagery-phase-imagine-above-view",R,"Both differences hold, for the CS+ t(26) = 4.13, p = 0.0003, and for the CS- t(26) = 2.37, p = 0.025, the paper's values. With all 31 people p is below 0.0001 and 0.011.",[D27])
add("fear-viewed-stimuli-between-phases",R,"Both differences hold, for the CS+ t(26) = 2.11, p = 0.045, and for the CS- t(26) = 2.48, p = 0.020, the paper's values. With all 31 people p is 0.016 and 0.013.",[D27])
add("fear-imagined-csplus-between-phases",R,"The difference is 1.37 points, t(26) = 3.16, p = 0.0040, the paper's values. With all 31 people it is 1.58 points, p = 0.0006.",[D27])
add("fear-generalized-csminus",R,"In the 27 people the difference is 0.48 points, t(26) = 2.30, p = 0.030, the paper's values. With all 31 people it is 0.35 points, p = 0.078, so the two readings of the sample differ. The 27 decide, as the criterion says.",[D27,"Assumed, as readings (a) and (b) of R1 differ: the 27 people are the sample of the paper's test."],"For the authors, are the four people left out sub-05, sub-07, sub-19 and sub-28.",True)
add("fear-other-pairs-not-different",R,"None of the five pairs differs. The smallest p is 0.16 (conditioned CS+, visual against imagery phase, -0.59 points), and the other four differences are between -0.04 and 0.33 points. With all 31 people the smallest p is 0.090.",[D27])
add("fear-full-sample",R,"With all 31 people the three effects hold (p = 0.0036 for the three-way interaction, below 0.001 for percept by phase and CS type) and the other three do not (0.107, 0.363 and 0.968), all as the supplement prints. The main effect of percept has p = 0.0027.")
add("fear-no-order-effect",R,"None of the eight terms with order has p below 0.05 in the 27 people. The smallest is order by percept in the visual phase, F(1, 25) = 4.16, p = 0.0522, and every F is the paper's. With all 31 people that term has p = 0.0496, so its absence rests on the sample.",[D27,"Phase order is read from the column Set_1, whose value for the visual phase is garbled (VisImAcqcq)."])
add("fear-bayes-acquisition",R,"BF10 is 9968.59 and 429.75, the paper's values. All 31 people give 32079 and 1224.",[D27],measured=[9968.59,429.75])
add("fear-bayes-generalization",R,"BF10 is 23.59 and 22.02, the paper's values. All 31 people give 10.68 and 35.26.",[D27],measured=[23.59,22.02])
add("effort-interaction",R,"The interaction is F(1, 26) = 8.16, p = 0.008, the paper's values. CS+ minus CS- is 0.44 in the imagery phase and -0.30 in the visual phase. All 31 people give p = 0.019.",[D27])
add("effort-pairs-not-different",R,"None of the six pairs has p below 0.05. The smallest are 0.056 (imagery phase, CS+ 0.44 above CS-) and 0.075 (CS-, imagery against visual phase), the paper's values. The CS- of the imagery phase is the lower of the two (4.67 against 5.19), as in Table S2 and not as the text says.",[D27])
add("vividness-no-effects",R,"No effect is significant, with p of 0.819 for CS type, 0.708 for phase and 0.574 for the interaction, the paper's values. The four means are between 4.96 and 5.15.",[D27])
add("vividness-robust",R,"The medians are 6, 6, 5 and 5, the paper's values, in the 27 people and in all 31.",[D27],measured=[6,6,5,5])
add("scr-three-way-interaction",R,"In the main reading F(1, 20) = 6.57, p = 0.019, and CS+ minus CS- is 0.090 in the conditioned modality and 0.030 in the other. Readings S2 (b) and S3 (b) agree (p = 0.011 and 0.024). Measured from the cue, S1 (b), p is 0.37. Without a filter p is 0.22, and with the other three filters it is 0.020 to 0.027.",DF,QF,True)
add("scr-percept-by-phase",R,"In the main reading F(1, 20) = 10.26, p = 0.0045, and imagining minus viewing is 0.019 in the imagery phase and -0.064 in the visual phase. S2 (b) and S3 (b) agree (p = 0.0020 and 0.0014). From the cue, S1 (b), p is 0.18. Without a filter p is 0.013.",DF,QF,True)
add("scr-cs-main-effect",R,"In the main reading F(1, 20) = 10.63, p = 0.0039, with the CS+ larger, and every other reading gives p below 0.01. Without a filter p is 0.013. Percept (p = 0.19), phase (0.26), CS by percept (0.15) and CS by phase (0.91) are not significant, as the text says.",DF,QF,True)
add("scr-imagery-acquisition",P,"The test holds, t(22) = 2.31, p = 0.031, and under all readings (p = 0.015 to 0.047) and without a filter (0.031). The means are 0.277 and 0.147 against the paper's 0.38 and 0.22, both below tolerance. No reading has both means within tolerance. With the root taken of the mean, S3 (b), they are 0.420 and 0.274, and the second is above it.",DF,QF,True,[0.277,0.147])
add("scr-visual-acquisition",R,"The test holds in the main reading, t(21) = 3.17, p = 0.0046, and under all others (largest p = 0.0053). Both means are within tolerance under S3 (b), the root of the mean, 0.425 and 0.210 against 0.36 and 0.20. In the main reading they are 0.259 and 0.111. Without a filter p is 0.035 and the means are 1.09 and 1.00, far from the paper's.",DF+["The means match under one reading of the square root (S3 b) and not under the main one."],QF,True,[0.425,0.210])
add("scr-no-imagery-to-view-generalization",N,"The paper's test finds a difference here, 0.070, t(22) = 2.12, p = 0.045, d = 0.44, where the paper has d = 0.23 and p = 0.252. The result is at the threshold and rests on the filter and on who is included. p is 0.18 from the cue, 0.084 with the root of the mean, 0.092 without a filter and 0.061 with the two recovered sets. It is not evidence against the paper's result.",DF,QF,True)
add("scr-no-view-to-imagery-generalization",R,"The difference is 0.005, t(21) = 0.27, p = 0.79, d = 0.06. No reading finds one (smallest p = 0.76), nor does the signal without a filter (p = 0.12).",DF,QF,True)
add("scr-conditioned-above-generalized-within-phase",P,"In the visual phase the viewed CS+ is larger than the imagined one, by 0.149, p = 0.0023. In the imagery phase the imagined CS+ is larger by 0.084, which is not significant (p = 0.127). Every reading gives this pattern (visual phase p of 0.043 or less, imagery phase 0.089 or more), as does the signal without a filter.",DF,QF,True)
add("scr-imagined-csplus-between-phases",R,"The difference is 0.104, t(20) = 3.08, p = 0.0059, and S2 (b) and S3 (b) agree. From the cue, S1 (b), p is 0.11. Without a filter there is no difference (p = 0.998), and with 10 ms means p is 0.057, so this outcome rests on the filter.",DF,QF,True)
add("scr-other-pairs-not-different",R,"None of the nine pairs differs in the main reading. The smallest p is 0.089, for the generalized CS+ between phases (-0.078), and the conditioned CS+ differs by 0.013 (p = 0.73). Under S3 (b) one pair has p = 0.042 (imagined CS- between phases).",DF,QF,True)
add("scr-no-order-effect",R,"None of the eight terms with order has p below 0.05 (smallest 0.133). Under the other readings and filters the smallest is 0.089.",DF+["Phase order is read from the column Set_1, whose value for the visual phase is garbled (VisImAcqcq)."],QF,True)
add("scr-bayes-acquisition",N,"BF10 is 1.94 for imagined and 9.57 for viewed stimuli, against 12.56 and 8.54. The first is below 3 in the main reading and at most 3.60 in any reading. The second is within tolerance from the cue (8.51) and just above it in the main reading. Both point the same way as the paper's, with weaker evidence for the imagined stimuli, in 23 people where the paper has 27.",DF,QF,True,[1.94,9.57])
add("scr-bayes-generalization",N,"BF01 is 0.70 for viewing in the imagery phase and 4.34 for imagining in the visual phase, against 2.65 and 2.49. The first is below 1 in the main reading, and no reading has both within tolerance. From the cue they are 2.00 and 4.45.",DF,QF,True,[0.70,4.34])
i28=[d.format(n=28) for d in DI]; v26=[d.format(n=26) for d in DI]; b24=[d.format(n=24) for d in DI]
add("roi-imagery-acquisition",R,"The main model has a significant cluster in the ROI of 224 voxels, peak z 3.37 at (34, 20, 4), against 248 voxels and z 3.82 at (40, 24, 6) in the paper. Every reading has one, of 250 to 282 voxels. The whole-brain map has a cluster of 6907 voxels that covers the region.",i28+[DA])
add("roi-visual-acquisition",R,"The main model has a significant cluster in the ROI of 133 voxels, peak z 3.18 at (40, 20, 0), against 185 voxels and z 3.52 at (36, 26, 4) in the paper. Motion regressors give two clusters (48 and 46 voxels) and temporal derivatives one of 141. With brief events there is none (highest z 2.07), so the outcome rests on the 4 s epochs.",v26+[DA,DV,"Assumed, as readings F1 (a) and (b) differ: events last 4 s, the duration in the events files and in the Figure 1 legend."],QM,True)
add("roi-imagery-to-view-generalization",N,"The main model has no voxel above z = 2.3 in the ROI (highest 1.59), and the mean over the ROI is -0.001% signal. With motion regressors, F2 (b), there is a cluster of 154 voxels, z 3.71 at (42, 16, 8), larger than the paper's 54 voxels. The paper lists its regressors and names no motion parameters, so the main model leaves them out and decides. If the authors did use them, this claim would be reproduced.",i28+[DA,"Assumed, as readings F2 (a) and (b) differ: no motion regressors, as the paper lists its regressors and names none (univariate analysis)."],QM+" Greening et al. (2022), whose methods this paper follows, used motion parameters.",True)
add("roi-view-to-imagery-generalization",N,"No reading has a voxel above z = 2.3 in the ROI (highest 1.60 in the main model, 1.75 with motion regressors). The paper's cluster is small, 17 voxels with z 2.45. The mean over the ROI is 0.032% signal, p = 0.56.",v26+[DA,DV])
add("roi-no-csminus-above-csplus",R,"None of the four contrasts has a voxel above z = 2.3 for the CS- over the CS+ in the main model (highest 1.05), nor in any other reading (highest 1.79).",[DI[0],DI[1],DI[2],"28 (imagery phase) and 26 (visual phase) of the paper's 31 people. The acquisition events of the others are not in the dataset.",DA,DV])
add("wholebrain-imagery-acquisition",R,"The main model has one significant cluster, of 6907 voxels with peak z 4.09 at (32, 14, -16), 4 mm from the paper's peak. It has voxels in the right insular cortex (548), frontal operculum (260) and inferior frontal gyrus, and it does so in every reading. It is larger than the paper's 2076 voxels and also takes in cingulate and paracingulate cortex. The left insula has no significant voxels in the main model and has some in every other reading.",i28)
add("wholebrain-imagery-csminus-precentral",R,"The main model has a cluster of 1532 voxels, peak z 4.52 at (-48, -16, 32), with 153 voxels in the left precentral gyrus and most of it (873) in the postcentral gyrus. Its nearest local maximum is 11 mm from the paper's peak, so it matches by region and not by peak. Motion regressors give 3426 voxels, nearer the paper's 4312. With brief events there is none (946 voxels, P = 0.08).",i28+["Assumed, as readings F1 (a) and (b) differ: events last 4 s, the duration in the events files and in the Figure 1 legend."],QM,True)
add("wholebrain-visual-acquisition",P,"The main model finds two of the five regions, the dACC (1742 voxels, peak z 3.84 at (10, 4, 40)) and the right insula (1422 voxels, peak z 3.51 at (32, 12, -4)). The parietal regions of both sides and the left aIn are not found, though z at the printed parietal peaks is 2.76 and 2.16. The printed left aIn peak is outside the volume covered in everyone here. With motion regressors four of five are found, both parietal regions among them. With brief events none is.",v26+[DV,"Assumed, as readings F1 and F2 differ: events of 4 s and no motion regressors, the first readings of the claims file."],QM,True)
add("wholebrain-visual-no-csminus",R,"There is no significant cluster. The largest has 405 voxels (P = 0.64), where 1333 would be needed. The other readings have none either.",v26+[DV])
add("no-difference-visual-vs-imagery-acquisition",R,"Neither direction has a significant cluster in the whole brain. The largest have 35 and 31 voxels, where 1209 would be needed. In the ROI the main model has no voxel above z = 2.3 (highest 1.40). With brief events two voxels pass there. With 24 people and no estimate of power this is weak evidence that the two are alike.",b24+[DV,"The paper does not describe this analysis. It is read as the paired difference in the whole brain, as the claims file says, with the ROI as a variant."])
S="For this test the result changes with the scaling of the estimates (M2)."
m24=b24+DM+[DV]; 
add("mvpa-ain-imagery-to-visual-acquisition",N,"Mean accuracy is 53.65%, P = 0.056 (five seeds 0.052 to 0.057), just short of the criterion, where the paper has P < 0.001. One model per trial gives 52.78% (P = 0.12) and t values 53.30% (P = 0.070). Without scaling, M2 (c), it is 54.34%, P = 0.020, which would pass. The effect is in the paper's direction, and 12 of 24 people are above 50%.",m24+[DA,"Assumed, as readings M2 (a) and (c) differ: trial estimates are z-scored per voxel within a run, the first reading of the claims file."],QC,True)
add("mvpa-ain-visual-to-imagery-acquisition",N,"Mean accuracy is 52.08%, P = 0.20 (five seeds 0.199 to 0.215), where the paper has P = 0.018. No reading passes (smallest P = 0.14).",m24+[DA])
add("mvpa-ain-no-imagery-to-view-generalization",N,"Mean accuracy is 54.17%, P = 0.015 (five seeds 0.015 to 0.021), so the paper's test finds classification above chance, where the paper has P = 0.093. One model per trial agrees (P = 0.035). With t values (51.64%, P = 0.20) and without scaling (51.49%, P = 0.23) it does not. The difference from the paper is small and depends on a detail the paper does not give.",i28+DM+[DA,"Assumed, as the readings of M2 differ: trial estimates are z-scored per voxel within a run, the first reading of the claims file."],QC,True)
add("mvpa-ain-no-view-to-imagery-generalization",R,"Mean accuracy is 51.28%, P = 0.29 (five seeds 0.287 to 0.295). With t values it is 53.53%, P = 0.042, and the other readings are above 0.05.",v26+DM+[DA,DV,"Assumed, as the readings of M2 differ: trial estimates are z-scored per voxel within a run, the first reading of the claims file."],QC,True)
add("mvpa-amygdala-imagery-to-visual-acquisition",N,"Mean accuracy is 50.17%, P = 0.48 (five seeds 0.478 to 0.493), where the paper has P = 0.004. No reading passes (smallest P = 0.38).",m24)
add("mvpa-amygdala-no-visual-to-imagery-acquisition",R,"Mean accuracy is 51.56%, P = 0.23 (five seeds 0.227 to 0.237). No reading finds classification above chance (smallest P = 0.11). None of the four amygdala tests does here, so this absence is no sign of the contrast between tests that the paper reports.",m24)
add("mvpa-amygdala-imagery-to-view-generalization",N,"Mean accuracy is 50.30%, P = 0.45 (five seeds 0.449 to 0.459), where the paper has P = 0.017. No reading passes (smallest P = 0.15).",i28+DM)
add("mvpa-amygdala-view-to-imagery-generalization",N,"Mean accuracy is 48.88%, P = 0.73 (five seeds 0.726 to 0.737), where the paper has P = 0.015. No reading passes (smallest P = 0.55).",v26+DM+[DV])
HB="The habituation runs have BOLD files for all 31 people, but their events are missing for 28 of 31 people in the imagery phase and 26 of 31 in the visual phase. Only the eight sets filed in place of acquisition events have the habituation design. The conjunction needs both phases in a group, and the files hold no stimulus triggers for these runs (SCR was recorded in the acquisition runs only)."
add("habituation-imagery-conjunction",B,HB,blocked_by="data_missing")
add("visual-cortex-imagery-phase",B,"The ROI comes from habituation-imagery-conjunction, which is blocked because the habituation events are missing.",blocked_by="data_missing")
add("visual-cortex-visual-phase",B,"The ROI comes from habituation-imagery-conjunction, which is blocked because the habituation events are missing.",blocked_by="data_missing")
def notes(c): return (C[c]["text"]+" "+C[c]["extra"]).strip()
E
cat > texts.py <<'E'
import yaml,rec,collections
Y={c["id"]:c for c in yaml.safe_load(open("claims/burleigh-2023.yaml"))["claims"]}
assert set(Y)==set(rec.C),set(Y)^set(rec.C)
NICE={"reproduced":"reproduced","partially_reproduced":"partially reproduced","not_reproduced":"not reproduced"}
def quote(c): return f"> {Y[c]['statement']}\n\n{Y[c]['source']}."
def result(c): return f"**Result: {NICE[rec.C[c]['outcome']]}.** {rec.C[c]['text']}"+(" This outcome rests on an assumption (see the record)." if rec.C[c]["assumed"] else "")
SENT="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
def out(c):
    r=rec.C[c];return (NICE[r["outcome"]] if r["outcome"]!="blocked" else "blocked, "+r["blocked_by"].replace("_"," "))+(" (assumed)" if r["assumed"] else "")
DATA=lambda c:{"with_inputs":"with inputs"}.get(Y[c].get("data","dataset"),"dataset")
HEADER=f"""# Reproducing Burleigh et al. (2023) from OpenNeuro ds004393

Paper. Burleigh L, Jiang X, Greening SG (2023). Fear in the mind's eye: the neural correlates of differential fear acquisition to imagined conditioned stimuli. Social Cognitive and Affective Neuroscience. [doi:10.1093/scan/nsac063](https://doi.org/10.1093/scan/nsac063).

Dataset. [OpenNeuro ds004393](https://openneuro.org/datasets/ds004393/versions/1.0.4), version 1.0.4, [doi:10.18112/openneuro.ds004393.v1.0.4](https://doi.org/10.18112/openneuro.ds004393.v1.0.4). The paper cites version 1.0.0. That version has no `participants.tsv`, which holds the ratings and the phase order that 21 claims need. The recordings and events are the same files in both (compared in the data check), so the newest version is used.

Claims. From `claims/burleigh-2023.yaml`, written from the full text in PubMed Central (PMC10036874) and its supplement. {sum(r['outcome']!='blocked' for r in rec.C.values())} claims are tested and {sum(r['outcome']=='blocked' for r in rec.C.values())} are blocked.

Outside inputs. The right anterior insula (aIn) map is the overlap map of Greening et al. (2022), [NeuroVault collection 5138](https://neurovault.org/collections/5138/), image 437564. The MNI152 template, its brain mask and the Harvard-Oxford atlas are from TemplateFlow (tpl-MNI152NLin6Asym).

Method. The claims file gives each method and the readings the paper allows. The main reading comes first and the others are run around it. Rows marked "shown" are extra checks that decide nothing. FSL and PyMVPA cannot be installed from a locked Python environment, so `feat_lite.py` and `burleigh.py` hold their steps, and say where each parameter comes from.

| Claim | Data | Status |
|---|---|---|
"""+"\n".join(f"| {c} | {DATA(c)} | {'blocked' if rec.C[c]['outcome']=='blocked' else 'tested'} |" for c in Y)
LOAD="## Load\n\nEverything is read into memory. SCR files are reduced to trial measures and a 20 Hz copy. BOLD runs go through preprocessing and the first level as they load, and only maps and ROI patterns are kept. This is the long step."
CHECK1="""The counts agree with the paper for people (31), gender (17 females) and mean age (24.31). The youngest is 17, where the paper says 18. BOLD files have 36 slices and 112 or 76 volumes, where the paper says 76 slices and 109 or 73 volumes with the dummies. Ratings are 1 to 7 with none missing. SCR files reach -50 and +50 microsiemens, the limits of the recorder. Acquisition events exist for 28 people in the imagery phase, 26 in the visual phase and 24 in both.

The largest head shift, 16.9 mm, is in one run of sub-05. sub-05 is kept, as the paper keeps all 31 people in the imaging. The registrations repeat to within 0.3 mm. The head of sub-16 is low next to the template (0.73 of its height) in both phases, which were registered separately.

Next, the clock of the events and the meaning of the trial codes, from the visual response."""
CHECK2="""The occipital response to viewed stimuli fits the model best with no shift when the fourth stored volume is time zero (r = 0.98), and poorly when the first is (r = 0.42). So the event times start after the three dummy volumes.

The README gives the codes "for session 1 runs". They hold in both phases. Codes 2 and 4 give a larger occipital response than 3 and 5 in 27 of 28 people in the imagery phase and 25 of 26 in the visual phase. Other data check the same labels: the trigger channels of the SCR files."""
CHECK3="All 3636 trials compared have the trigger that their code calls for, and the SCR shares the clock of the events to within a few hundredths of a second. The cue comes 2 s before the event onset and the shock 4 s after it. No two analysed BOLD runs hold the same recording."
EXCL_MD="## The 27 people of the ratings and SCR\n\nThe paper leaves out four people and does not name them, and the dataset does not mark them. Table S2 has the mean and SD of 16 ratings in the 27 that remain. Every way of leaving out four of 31 is compared with it."
EXCL_TXT="Leaving out sub-05, sub-07, sub-19 and sub-28 gives all 32 printed values. The next best set gives 22. These 27 people are reading (a) of R1, and all 31 are reading (b)."
SCR_MD="## Skin conductance\n\nThe paper names no filter. The claims file makes the unfiltered signal the main reading, and allows a filtered one, as an assumption, if noise makes the peaks unusable. This cell tests that. The noise measure is the same peak measure applied to what a 1 Hz low-pass removes."
SCR_NOISE="""The unfiltered peak measure follows the noise. Its median, 0.57 microsiemens, is close to that of the noise alone, 0.44, while the slow part has a median near zero. 94.8% of trials pass the 0.02 criterion without a filter, and people's unfiltered means go with their noise (r = 0.99) and hardly with their slow signal (r = 0.12). The unfiltered condition means are about 1.0, where the paper prints 0.18 to 0.38.

So the unfiltered peaks are not usable, and the main reading uses a 1 Hz low-pass. This is an assumption about a step the paper does not describe, and every SCR outcome below is marked as resting on it. The 1 Hz cut was chosen here. The 10 ms means give condition means nearer the paper's, and the tests under each filter are in every table."""
IMG_MD="""## Imaging, right anterior insula

Group maps for 28 people (imagery phase) and 26 (visual phase). The main model has 4 s epochs, no motion regressors and no temporal derivatives. F1 (b), F2 (b) and F3 (b) each change one of these. Three more are shown: motion parameters with derivatives, as Greening et al. (2022) used, the two people whose events were recovered from matching SCR triggers, and no outlier de-weighting. They decide nothing."""
MVPA_MD="""## Cross-classification

Each person's 12 CS+ and 12 CS- trials of one kind train a linear SVM that is tested on another kind. P is the share of 10 000 bootstrap group means, from permuted training labels, at or above the observed mean.

Accuracies here are within a few points of 50%, and P moves with small changes. Versions of this pipeline run while preparing, and not here, differed only in the convergence of the registration. They changed the mean accuracy by up to about 1.5 points, and no outcome. P values near 0.05 below should be read with that in mind."""
BLOCKED="## Blocked claims\n\n"+"\n\n".join(f"{c}. {rec.C[c]['text']}" for c in Y if rec.C[c]["outcome"]=="blocked")
n=collections.Counter(r["outcome"] for r in rec.C.values())
COUNT=f"{n['reproduced']} claims are reproduced, {n['partially_reproduced']} partially reproduced, {n['not_reproduced']} not reproduced and {n['blocked']} blocked"
SUMMARY=f"""## Summary

{SENT}

{COUNT}. {sum(r['assumed'] for r in rec.C.values())} outcomes rest on an assumption about a method the paper leaves open.

| Claim | Data | Outcome |
|---|---|---|
"""+"\n".join(f"| {c} | {DATA(c)} | {out(c)} |" for c in Y)+"""

What the results show. The ratings give the paper's values to the printed digit. In the SCR, differential responses in the conditioned modality are found in both phases, with lower means than the paper's. In the imaging, both forms of acquisition activate the right anterior insula and the two do not differ, as in the paper. Generalization in the insula is not found with the main model. The cross-classification results are not reproduced, apart from two absences.

How the analysis differs from the paper's. The imaging has 28 and 26 people of 31, and the SCR 21 to 23 of 27, because events or recordings are missing. FSL and PyMVPA are replaced by Python code. There is no T1 step, because 31 of 32 T1 images cannot be downloaded, and no slice-timing correction, because the slice order is not given. The SCR is filtered at 1 Hz, which the paper does not describe. The model with motion regressors gives more of the paper's maps than the main model (the imagery-to-view cluster in the insula and both parietal regions), and the paper does not say whether it was used.

What was found about the dataset. The events files of eight person-phases of the 31 people hold the habituation design in place of the acquisition events. Habituation events are missing for nearly everyone else. In the visual phase the doubled CS- trials are imagined, where the paper says viewed. Two SCR files repeat another run, four hold several runs, and four people have none. 31 of 32 T1 images cannot be read. The SCR columns called unused hold the trial and shock triggers, which makes some of this repairable."""
E
v/bin/python -c "
import yaml" 2>/dev/null || (cd $TMPDIR/w && uv pip install --python v/bin/python pyyaml -q); v/bin/python -c "
import texts,cells,re
s='\n'.join(x[2] for x in cells.C)
print(texts.COUNT, sum(r['assumed'] for r in texts.rec.C.values()), len(cells.C)); print('emdash','—' in s,'rather',re.findall(r'.{20}\brather\b.{20}',s), 'bold',[b for b in re.findall(r'\*\*[^*\n]{1,80}\*\*',s) if not b.startswith('**Result')][:5])"
grep -n "pymvpa\|PyMVPA" entries/burleigh-2023/*.py | head
```

```
38 claims are reproduced, 3 partially reproduced, 11 not reproduced and 3 blocked 21 196
emdash False rather [] bold ['** 2).sum(0) - (X[four] **', '**cells, **', '**cells, **', '**cells, **']
entries/burleigh-2023/burleigh.py:493:    """Linear kernels and PyMVPA's default cost, 1 / (mean norm of the training samples) squared (claims file, M4)."""
Shell cwd was reset to
```

**Agent**

Before I claim PyMVPA can't be installed, I should actually try it. I'll also fix a few sentences I over-stated, and run the registration check in parallel.

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "requires-python\|python" entries/fouke-2025/entry.yaml; v/bin/python --version; rm -rf pmv; mkdir pmv; cd pmv; uv venv -q pv --python 3.12; (timeout 300 uv pip install --python pv/bin/python pymvpa2 numpy scipy 2>&1 | tail -12); pv/bin/python -I -c "import mvpa2.suite" 2>&1 | tail -3
cd ..; python3 - <<'E'
s=open("texts.py").read()
def r(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
r("that 21 claims need","that the 21 ratings claims need")
r("differed only in the convergence of the registration","differed in how well the motion correction and the registration converged")
open("texts.py","w").write(s)
s=open("rec.py").read()
r("No reading passes (smallest P = 0.14).","No reading passes (smallest P = 0.14, or 0.070 with the ROI sampled every 3.5 mm).")
r("and has some in every other reading","and has some under each of the three other readings")
open("rec.py","w").write(s)
s=open("cells.py").read()
r('''for s, t in ((16, "ImAcq"), (16, "VisAcq"), (23, "VisAcq"), (1, "ImAcq")):
    d, z = shift(s, t)
''','''again = ((16, "ImAcq"), (16, "VisAcq"), (23, "VisAcq"), (1, "ImAcq"))
with ThreadPoolExecutor(4) as ex:
    moved = list(ex.map(lambda q: shift(*q), again))
for (s, t), (d, z) in zip(again, moved):
''')
open("cells.py","w").write(s)
E
date -u
```

```
Python 3.13.18
           File "/home/runner/.cache/uv/builds-v0/.tmpf1mh3l/lib/python3.12/site-packages/setuptools/build_meta.py", line 317, in run_setup
             exec(code, locals())  # noqa: S102 # exec is intentional here
             ^^^^^^^^^^^^^^^^^^^^
           File "<string>", line 12, in <module>
         ModuleNotFoundError: No module named 'numpy'

hint: This error likely indicates that `pymvpa2@2.6.5` depends on `numpy`, but doesn't declare it as a build dependency. If `pymvpa2` is a first-party package, consider adding `numpy` to its `build-system.requires`. Otherwise, either add it to your `pyproject.toml` under:

[tool.uv.extra-build-dependencies]
pymvpa2 = ["numpy"]

or `uv pip install numpy` into the environment and re-run with `--no-build-isolation`.
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'mvpa2'
Fri Jan  1 17:31:24 UTC 2027
Shell cwd was reset to
```

**Agent**

PyMVPA's release on PyPI (2.6.5) doesn't build in a clean environment, so I'll say that precisely. Next I'll build the notebook, `entry.yaml`, README and attempt record.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("rec.py").read();a="as PyMVPA cannot be installed for the entry's Python version.";assert a in s
open("rec.py","w").write(s.replace(a,"as PyMVPA 2.6.5 on PyPI does not build in a clean environment."))
s=open("texts.py").read();a="FSL and PyMVPA cannot be installed from a locked Python environment, so";assert a in s
open("texts.py","w").write(s.replace(a,"FSL is not a Python package, and PyMVPA 2.6.5 on PyPI does not build in a clean environment, so"))
E
cat > build.py <<'E'
import json,yaml,textwrap,sys,zlib
import cells,texts as T,rec
E=""; D=E+"entries/burleigh-2023/"
MIN=int(sys.argv[1]) if len(sys.argv)>1 else 31
nb=[]
for i,(ty,tags,src) in enumerate(cells.C):
    lines=src.splitlines(keepends=True);c=dict(cell_type=ty,id=f"c{i:03d}",metadata={"tags":tags} if tags else {},source=lines)
    if ty=="code":c.update(execution_count=None,outputs=[])
    nb.append(c)
json.dump(dict(cells=nb,metadata=dict(kernelspec=dict(display_name="Python 3",language="python",name="python3"),language_info=dict(name="python")),nbformat=4,nbformat_minor=5),open(D+rec.NB,"w"),indent=1,ensure_ascii=False)
class Dm(yaml.SafeDumper): 
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
def dump(o,p): open(p,"w").write(yaml.dump(o,Dumper=Dm,sort_keys=False,allow_unicode=True,width=100))
old={}
try: old=yaml.safe_load(open(D+"entry.yaml")) or {}
except FileNotFoundError: pass
en=dict(schema_version=1,name="burleigh-2023",type="reproduction",title="Fear conditioning to imagined and viewed stimuli (Burleigh et al. 2023)",
 description="Tests the findings of Burleigh, Jiang and Greening (2023) on OpenNeuro ds004393, which holds fMRI, skin conductance and ratings of 31 people conditioned to viewed and to imagined Gabor patches. It covers the ratings, the skin conductance responses, the group maps in the right anterior insula and the whole brain, and the cross-classification of viewed and imagined trials. The tests on the habituation runs are blocked, as their events are not in the dataset.",
 license="Apache-2.0",notebooks=[dict(path=rec.NB,title="Reproducing Burleigh et al. (2023) from OpenNeuro ds004393",runtime_minutes=MIN)],helpers=["burleigh.py","feat_lite.py"],
 related=[dict(id="openneuro:ds004393/1.0.4",relation="uses_data"),dict(id="doi:10.1093/scan/nsac063",relation="reproduces")])
if "python" in old: en["python"]=old["python"]
dump(en,D+"entry.yaml")
W=lambda s:"\n".join(textwrap.wrap(s,100))
readme=f"""# Burleigh, Jiang & Greening (2023) from OpenNeuro ds004393

{W("Tests the findings of [Burleigh et al. (2023)](https://doi.org/10.1093/scan/nsac063) on [OpenNeuro ds004393](https://openneuro.org/datasets/ds004393/versions/1.0.4), version 1.0.4, which holds fMRI, skin conductance and ratings of 31 people conditioned to viewed and to imagined stimuli.")}

{W(T.COUNT+". "+str(sum(r['assumed'] for r in rec.C.values()))+" outcomes rest on an assumption about a method the paper leaves open.")}

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {c} | {T.out(c)} |" for c in T.Y)+f"""

{W(T.SENT)}

{W("Checks made on the data. The trial codes were checked against the occipital response to viewed stimuli and against the trigger channels of the SCR files, the event clock against the occipital response and the same triggers, every BOLD run for duplicates and motion, every SCR file for duplicates and length, and the files of version 1.0.4 against version 1.0.0. The problems found are in the record.")}

{W("The attempt record, with the reasons and the differences from the paper's method, is [`attempts/burleigh-2023-01.yaml`](../../attempts/burleigh-2023-01.yaml).")}

{W(f"- `{rec.NB}`: the analysis. It takes about {MIN} minutes, most of it reading and preprocessing 336 BOLD runs.")}
{W("- `burleigh.py`: loading the files, the SCR measures, the first-level models, the group maps and the cross-classification. Other notebooks on this dataset can import it.")}
{W("- `feat_lite.py`: the steps of FSL's FEAT and FLAME that the paper uses, in Python.")}
"""
open(D+"README.md","w").write(readme)
V=["1.0.0","1.0.4"]
def data(kind,sev,st,tag=None,**k):
    o=dict(kind=kind,about="data",severity=sev,statement=st,**k)
    if tag:o.update(notebook=rec.NB,output=tag)
    return o
F=[
 data("metadata_error","critical","Two SCR files hold another run's recording. sub-03 ImAcq run 2 is identical to run 3, and sub-14 VisAcq run 3 is identical to run 4. The shock triggers in them are at the other run's times. The recordings that belong under those names are not in the dataset.","finding-scr-duplicates",versions=V),
 data("data_missing","major","The acquisition events of eight person-phases are missing among the 31 people analysed (sub-24, 26, 28, 31 and 32 VisAcq, sub-29, 30 and 31 ImAcq), and those of sub-27 ImAcq. Their events files hold 8 trials per run, 2 per code and none with shock, which is the design of the habituation runs. The SCR triggers of sub-24 VisAcq run 1 show 12 trials and 2 shocks where its events file has 8 trials and none. Acquisition events exist for 28 people in the imagery phase, 26 in the visual phase and 24 in both. The SCR triggers of sub-26 VisAcq and sub-29 ImAcq match the sequences of sub-19 and sub-18 in all 72 trials, so those two could be restored.","finding-habituation-events",versions=V),
 data("data_missing","major","The 384 habituation BOLD runs have no events files of their own. Habituation trials are given only for the nine person-phases whose events are filed as acquisition events, so the habituation runs of 28 of 31 people (imagery phase) and 26 of 31 (visual phase) cannot be analysed.","finding-habituation-events",versions=V),
 data("other","major","In the visual phase the trial codes hold two view CS- (code 4) and four imagine CS- (code 5) trials per run, where the paper says four viewed and two imagined. The occipital response fits the codes, as code 5 gives a smaller response than code 4 in 21 of 26 people. The design in the files is the same in both phases.","finding-visual-phase-design",versions=V),
 data("format_error","major","Four SCR files hold several runs one after another (sub-08 VisAcq run 4, sub-12 VisAcq run 5 and sub-23 ImAcq run 2 hold two, sub-23 ImAcq run 3 holds three). The named run is the last. An analysis that starts at the top of the file reads another run.","finding-scr-joined",versions=V),
 data("data_missing","major","SCR files are missing for sub-28, 30, 31 and 32, and for sub-25 ImAcq run 1. Three of these people (30, 31 and 32) are among the 27 of the paper's SCR analysis.","finding-scr-missing",versions=V),
 data("data_missing","major","31 of the 32 T1 images cannot be downloaded. The object version that the snapshot points to returns 404. Only sub-23's can be read. The same holds in version 1.0.0.","finding-t1-unreadable",versions=V),
 data("metadata_error","minor","The SCR sidecar calls six columns unused, and four of them are triggers. Column 3 rises at the cue of CS+ trials with shock, column 4 at other CS+ trials, column 5 at CS- trials and column 7 at the shock. They agree with the events files in all 3636 trials compared, and can restore trial times where events are missing.","finding-scr-triggers",versions=V),
 data("metadata_error","minor","Small errors in the metadata. Set_1 in participants.tsv reads VisImAcqcq where VisAcq is meant. Ages are missing for sub-28 and sub-30, and the youngest person is 17, where the paper says 18 to 33. The README gives the trial codes for session 1 only, though they hold in both phases, and describes shock and orientation columns that the events files do not have, so the Gabor shown in each trial is not known. It says to remove three dummy volumes from each event file, where the event times already start after them.","finding-metadata"),
 data("other","minor","The BOLD files have 36 slices (38 in one person) and 112 or 76 volumes per run. The paper says 76 slices, and 109 or 73 volumes with the three dummies included.","sanity",versions=V),
 data("metadata_insufficient","minor","The slice order or slice times of the BOLD runs are not given in the files or the sidecars, so slice-timing correction, which the paper applied, cannot be repeated.",versions=V),
 dict(kind="methods_unavailable",about="paper",statement="Was the SCR filtered or smoothed before the peaks were taken, and how. The paper names no filter. The stored signal without one gives condition means near 1.0, where the paper prints 0.18 to 0.38. All SCR outcomes rest on this."),
 dict(kind="methods_unavailable",about="paper",statement="Were motion parameters, temporal derivatives or volume censoring in the first-level models. The paper lists its regressors and names none. Greening et al. (2022), from the same group, used motion parameters. With them more of the paper's maps are found here, the imagery-to-view cluster in the right aIn and both parietal regions of the visual phase among them."),
 dict(kind="methods_unavailable",about="paper",statement="What duration were events given in the first-level models. The paper gives only their onset. The results in the visual phase hold with 4 s epochs and not with brief events."),
 dict(kind="methods_unavailable",about="paper",statement="How were the trial estimates normalized before classification, in which space were the voxels taken, and which signal ranked the amygdala voxels. Three insula results change with the scaling of the estimates."),
 dict(kind="selection_undocumented",about="paper",statement="Which four people were left out of the ratings and SCR. The paper gives the reasons and not the people. Supplementary Table S2 fits only the removal of sub-05, 07, 19 and 28. Two results on the ratings (generalized CS-, viewed against imagined CS+ in the visual phase) differ between the 27 and all 31."),
 dict(kind="methods_unavailable",about="paper",statement="Were the doubled CS- trials of the visual phase, and the first and last trials set aside there, viewed as the paper says or imagined as the trial codes say."),
 dict(kind="methods_unavailable",about="paper",statement="Where is the right aIn mask. The paper points to the overlap analysis of Greening et al. (2022) without a link. The right cluster of NeuroVault image 437564 was used here, and it holds all five Table 1 peaks."),
 dict(kind="paper_inconsistency",about="paper",statement="The text says that no other effect was significant in the ANOVA on fear, but Table S3 and the data give a main effect of percept, F(1, 26) = 9.45, p = 0.005."),
 dict(kind="paper_inconsistency",about="paper",statement="The text calls the imagery effort for the CS- greater in the imagery phase than in the visual phase. Table S2 and the data have the reverse, 4.67 against 5.19."),
 dict(kind="paper_inconsistency",about="paper",statement="Two printed effect sizes of the fear ratings do not follow from their t values. The paper prints d = 0.86 for t(26) = 3.51 and 0.06 for t(26) = 2.30. The data give 0.68 and 0.44."),
]
O=[]
for c in T.Y:
    r=rec.C[c];o=dict(claim=c,outcome=r["outcome"])
    if r["outcome"]=="blocked": o["blocked_by"]=r["blocked_by"];o["notes"]=rec.notes(c)
    else:
        o.update(notebook=rec.NB,output=f"claim:{c}")
        if r["measured"]:o["measured"]=r["measured"]
        if r["assumed"]:o["assumed"]=True
        o["notes"]=rec.notes(c)
        if r["dev"]:o["deviations"]=r["dev"]
    O.append(o)
A=dict(schema_version=3,id="burleigh-2023-01",datasets=[dict(archive="openneuro",id="ds004393",version="1.0.4",doi="10.18112/openneuro.ds004393.v1.0.4",relation="primary")],
 paper="doi:10.1093/scan/nsac063",date="2027-01-01",entry="burleigh-2023",
 provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-21"),
  runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/53157263430")),
 inputs=[dict(what="Overlap map of Greening et al. (2022), experiment 1, from which the right anterior insula ROI is taken (file conj-thresholdinputs, image 437564).",source="https://neurovault.org/collections/5138/ image 437564"),
  dict(what="MNI152NLin6Asym template at 2 mm with its brain mask, and the Harvard-Oxford cortical (25%) and subcortical (50%) maximum probability atlases in that space.",source="https://templateflow.s3.amazonaws.com/ tpl-MNI152NLin6Asym")],
 outcomes=O,findings=F)
class Q(str):pass
dump(A,E+"attempts/burleigh-2023-01.yaml")
s=open(E+"attempts/burleigh-2023-01.yaml").read().replace("date: '2027-01-01'","date: 2027-01-01");open(E+"attempts/burleigh-2023-01.yaml","w").write(s)
import re;al=json.dumps(nb,ensure_ascii=False)+readme+s+open(D+"entry.yaml").read()+open(D+"burleigh.py").read()+open(D+"feat_lite.py").read()
print("em dash","—" in al,"rather",len(re.findall(r"\brather\b",al)))
E
v/bin/python build.py 31
cd  python tools/entry.py lock entries/burleigh-2023 2>&1 | tail -5; python tools/entry.py check entries/burleigh-2023 2>&1 | tail -30; cat papers/datasets/burleigh-2023.yaml; git status --short
```

```
em dash False rather 0
    ^
could not find expected ':'
  in "<unicode string>", line 7, column 1:
    covers the ratings, the skin con ... 
    ^
error: entries/burleigh-2023/entry.yaml: not valid YAML: while scanning a simple key
  in "<unicode string>", line 6, column 1
could not find expected ':'
  in "<unicode string>", line 7, column 1
1 error(s)
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1093/scan/nsac063
title: 'Fear in the mind’s eye: the neural correlates of differential fear acquisition to imagined conditioned
  stimuli'
datasets:
- archive: openneuro
  id: ds004393
  relation: primary
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("build.py").read()
a=s.index("class Dm");b=s.index("def dump");s=s[:a]+"Dm=yaml.SafeDumper\n"+s[b:]
open("build.py","w").write(s)
E
rm entries/burleigh-2023/entry.yaml
v/bin/python build.py 31
cd  python tools/entry.py lock entries/burleigh-2023 2>&1 | tail -5; python tools/entry.py check entries/burleigh-2023 2>&1 | tail -30; head -20 entries/burleigh-2023/entry.yaml; sed -n 1,75p attempts/burleigh-2023-01.yaml; ls -la scripts | head -3; ls tools | head -30
```

```
em dash False rather 0
wrote burleigh-2023/requirements.lock.txt (Python 3.13, with hashes)
0 error(s)
schema_version: 1
name: burleigh-2023
type: reproduction
title: Fear conditioning to imagined and viewed stimuli (Burleigh et al. 2023)
description: Tests the findings of Burleigh, Jiang and Greening (2023) on OpenNeuro ds004393, which holds
  fMRI, skin conductance and ratings of 31 people conditioned to viewed and to imagined Gabor patches.
  It covers the ratings, the skin conductance responses, the group maps in the right anterior insula and
  the whole brain, and the cross-classification of viewed and imagined trials. The tests on the habituation
  runs are blocked, as their events are not in the dataset.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_burleigh_2023.ipynb
  title: Reproducing Burleigh et al. (2023) from OpenNeuro ds004393
  runtime_minutes: 31
helpers:
- burleigh.py
[... 109 more lines not kept]
```

**Agent**

The check passes with 0 errors. The sanity cell is new and only runs after about 22 minutes of imaging, so I'll test it against the cached maps first, then start the full clean run.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python dev.py nothing > dev2.log 2>&1; grep -n "Traceback\|Error\|Version 1.0.0\|Registration rep" dev2.log | cut -c1-500; cd  grep -q "Traceback" $TMPDIR/w/dev2.log || (date -u; time python tools/entry.py all entries/burleigh-2023 2>&1 | tail -15; date -u; ls -la executed/burleigh-2023)
```

```
14:Version 1.0.0 (cited by the paper) against 1.0.4 : files only in the newer ['participants.tsv'] ; only in the older [] ; changed ['CHANGES', 'README', 'dataset_description.json']
35:Registration repeated with 0.3% noise, sub-16 ImAcq: mean shift 0.02 mm; head height relative to the template 0.73
36:Registration repeated with 0.3% noise, sub-16 VisAcq: mean shift 0.05 mm; head height relative to the template 0.73
37:Registration repeated with 0.3% noise, sub-23 VisAcq: mean shift 0.01 mm; head height relative to the template 0.84
38:Registration repeated with 0.3% noise, sub-01 ImAcq: mean shift 0.01 mm; head height relative to the template 0.88
Fri Jan  1 17:35:07 UTC 2027
Installed kernelspec registry-burleigh-2023 in executed/burleigh-2023/.venv/share/jupyter/kernels/registry-burleigh-2023
0 error(s)
pass  reproduce_burleigh_2023.ipynb  (1622 s)

real	27m23.892s
user	87m44.827s
sys	7m26.828s
Fri Jan  1 18:02:31 UTC 2027
total 2324
drwxr-xr-x 3 runner runner    4096 Jan  1 18:02 .
drwxr-xr-x 3 runner runner    4096 Jan  1 17:35 ..
-rw-r--r-- 1 runner runner     321 Jan  1 18:02 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  1 17:35 .venv
-rw-r--r-- 1 runner runner 2356975 Jan  1 18:02 reproduce_burleigh_2023.ipynb
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ver.py <<'E'
import json,re,base64,glob,os
import rec
nb=json.load(open("executed/burleigh-2023/reproduce_burleigh_2023.ipynb"))
os.makedirs("ex",exist_ok=True);[os.remove(f) for f in glob.glob("ex/*.png")]
dev=open("dev.log").read();out={};errs=0;n=0
for i,c in enumerate(nb["cells"]):
    if c["cell_type"]!="code":continue
    tag=(c["metadata"].get("tags") or [""])[0];t=""
    for o in c["outputs"]:
        errs+=o["output_type"]=="error"
        if o["output_type"]=="stream": t+="".join(o["text"])
        d=o.get("data",{})
        if "image/png" in d: open(f"ex/{i:03d}_{tag.replace(':','_')}_{n}.png","wb").write(base64.b64decode(d["image/png"]));n+=1
        elif "text/plain" in d:t+="".join(d["text/plain"])
    out[tag]=out.get(tag,"")+t
open("exec.txt","w").write("\n".join(f"===== {k}\n{v}" for k,v in out.items()))
print("errors",errs,"images",n)
dl=set(l.strip() for l in dev.splitlines())
for k,v in out.items():
    for l in v.splitlines():
        if l.strip() and l.strip() not in dl and k not in("","imaging"): print("DIFF",k,l[:170])
num=lambda s:[x for x in re.findall(r"-?\d+(?:\.\d+)?(?:e-?\d+)?",s)]
def ok(x,vals):
    v=float(x);d=len(x.split("e")[0].split(".")[1]) if "." in x else 0
    tol=.5*10**-d*1.02
    return any(abs(abs(v)-abs(u)*s)<=tol for u in vals for s in (1,))
for cid,r in rec.C.items():
    if r["outcome"]=="blocked":continue
    vals=[float(x) for x in num(out.get("claim:"+cid,""))]
    bad=[x for x in num(re.sub(r"[SFM]\d|BF10|BF01|CS[+-]|Table S?\d|\b1 Hz|95%","",r["text"])) if not ok(x,vals)]
    if bad:print("CHECK",cid,bad)
E
v/bin/python ver.py
```

```
errors 0 images 56
DIFF sanity Version 1.0.0 (cited by the paper) against 1.0.4 : files only in the newer ['participants.tsv'] ; only in the older [] ; changed ['CHANGES', 'README', 'dataset_descriptio
DIFF sanity Registration repeated with 0.3% noise, sub-16 ImAcq: mean shift 0.02 mm; head height relative to the template 0.73
DIFF sanity Registration repeated with 0.3% noise, sub-16 VisAcq: mean shift 0.05 mm; head height relative to the template 0.73
DIFF sanity Registration repeated with 0.3% noise, sub-23 VisAcq: mean shift 0.01 mm; head height relative to the template 0.84
DIFF sanity Registration repeated with 0.3% noise, sub-01 ImAcq: mean shift 0.01 mm; head height relative to the template 0.88
CHECK fear-imagery-acquisition ['26', '30']
CHECK fear-visual-acquisition ['26', '30']
CHECK fear-imagery-to-view-generalization ['26']
CHECK fear-view-to-imagery-generalization ['26', '0.86']
CHECK fear-visual-phase-view-vs-imagine ['26']
CHECK fear-imagery-phase-imagine-above-view ['26', '26', '0.0001']
CHECK fear-viewed-stimuli-between-phases ['26', '26']
CHECK fear-imagined-csplus-between-phases ['26']
CHECK fear-generalized-csminus ['26']
CHECK fear-full-sample ['31', '0.001']
CHECK effort-pairs-not-different ['0.05']
CHECK scr-three-way-interaction ['20']
CHECK scr-percept-by-phase ['20']
CHECK scr-imagery-acquisition ['22']
[... 16 more lines not kept]
```

**Agent**

The run matches development exactly, and the only numbers not found in the outputs are degrees of freedom, thresholds and the paper's own values. Now I'll look at all 56 plots from the executed copy.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import glob;from PIL import Image,ImageDraw
fs=sorted(glob.glob("ex/*.png"))
for b in range(6):
    f=fs[b*10:(b+1)*10];im=[]
    for x in f:
        i=Image.open(x).convert("RGB");i=i.resize((int(i.width*.8),int(i.height*.8)),Image.LANCZOS);j=Image.new("RGB",(i.width+8,i.height+16),"white");j.paste(i,(0,14));ImageDraw.Draw(j).text((2,1),x[3:-4],fill="red");im.append(j)
    rows=[im[i:i+3] for i in range(0,len(im),3)];W=max(sum(i.width for i in r) for r in rows);H=sum(max(i.height for i in r) for r in rows)
    o=Image.new("RGB",(W,H),"white");y=0
    for r in rows:
        x=0
        for i in r:o.paste(i,(x,y));x+=i.width
        y+=max(i.height for i in r)
    o.save(f"x{b}.png");print(o.size)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/x0.png"
}
```

```
(1912, 784)
(1712, 876)
(1858, 972)
(1686, 1116)
(1795, 838)
(1926, 420)
Shell cwd was reset to
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/x1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/x2.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/x3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/x4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/x5.png"
}
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("cells.py").read()
def r(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
r('title="No voxel of the ROI prefers the CS-"','title="CS- above CS+: no voxel of the ROI reaches z = 2.3"')
a=s.index('a, c = (next(o for o in scr if (o["sub"], o["task"], o["run"]) == (3, "ImAcq", k)) for k in (2, 3))');b=s.index("''', \"finding-scr-duplicates\")")
s=s[:a]+'''fig, axes = plt.subplots(2, 1, figsize=(8, 4.6))
for ax, (s, t, r, other, good) in zip(axes, ((3, "ImAcq", 2, 3, 4), (14, "VisAcq", 3, 4, 5))):
    for k, col, lw, name in ((other, GREY, 5, f"run {other}"), (r, ORANGE, 1.2, f"file of run {r} (identical to run {other})"), (good, BLUE, 1, f"run {good}, for reference")):
        o = next(o for o in scr if (o["sub"], o["task"], o["run"]) == (s, t, k))
        ax.plot(np.arange(len(o["trace"])) / 20, o["trace"], color=col, lw=lw, label=name)
    ax.set(xlabel="Time (s)", ylabel="Skin conductance (µS)", title=f"sub-{s:02d}, {b.PHASES[t]} phase: the SCR file of run {r} holds run {other}")
    ax.legend(fontsize=7.5, loc="upper left", bbox_to_anchor=(1, 1))
fig.tight_layout()
plt.show()
'''+s[b:]
open("cells.py","w").write(s)
s=open("texts.py").read()
r("The registrations repeat to within 0.3 mm.","Four registrations repeated on slightly noisy images move by 0.05 mm or less.")
r("SCR files reach -50 and +50 microsiemens, the limits of the recorder.","SCR values run from -50 to +50 microsiemens, which looks like the recorder's range.")
open("texts.py","w").write(s)
E
v/bin/python dev.py finding-scr-dup roi-no-csminus > dev3.log 2>&1; grep -c Traceback dev3.log; ls -t figs | head -3; v/bin/python build.py 28
cp figs/014_finding-scr-duplicates_1.png dup.png
```

**Agent calls Bash**

```bash
cd  sleep 75; grep -q Traceback $TMPDIR/w/dev3.log && exit 1; python tools/entry.py all entries/burleigh-2023 2>&1 | tail -4; date -u; cd $TMPDIR/w; v/bin/python ver.py | grep -v "\['2[0-9]'\]"
```

```
0
148_claim_roi-no-csminus-above-csplus_1.png
091_sanity_1.png
014_finding-scr-duplicates_1.png
em dash False rather 0
Shell cwd was reset to
```

```
Installed kernelspec registry-burleigh-2023 in executed/burleigh-2023/.venv/share/jupyter/kernels/registry-burleigh-2023
0 error(s)
pass  reproduce_burleigh_2023.ipynb  (1620 s)
Fri Jan  1 18:34:20 UTC 2027
errors 0 images 56
DIFF sanity Version 1.0.0 (cited by the paper) against 1.0.4 : files only in the newer ['participants.tsv'] ; only in the older [] ; changed ['CHANGES', 'README', 'dataset_descriptio
DIFF sanity Registration repeated with 0.3% noise, sub-16 ImAcq: mean shift 0.02 mm; head height relative to the template 0.73
DIFF sanity Registration repeated with 0.3% noise, sub-16 VisAcq: mean shift 0.05 mm; head height relative to the template 0.73
DIFF sanity Registration repeated with 0.3% noise, sub-23 VisAcq: mean shift 0.01 mm; head height relative to the template 0.84
DIFF sanity Registration repeated with 0.3% noise, sub-01 ImAcq: mean shift 0.01 mm; head height relative to the template 0.88
CHECK fear-imagery-acquisition ['26', '30']
CHECK fear-visual-acquisition ['26', '30']
CHECK fear-view-to-imagery-generalization ['26', '0.86']
CHECK fear-imagery-phase-imagine-above-view ['26', '26', '0.0001']
CHECK fear-viewed-stimuli-between-phases ['26', '26']
CHECK fear-full-sample ['31', '0.001']
CHECK effort-pairs-not-different ['0.05']
CHECK scr-no-imagery-to-view-generalization ['22', '0.23', '0.252']
CHECK scr-no-order-effect ['0.05']
CHECK wholebrain-imagery-acquisition ['2076']
[... 9 more lines not kept]
```

**Agent**

The re-run gives the same numbers. Now I'll look at the two changed plots, build the handover, check the records, and remove my leftover kernel environment if it isn't part of the workflow.

**Agent calls Bash**

```bash
cd  python tools/entry.py handover entries/burleigh-2023; ls executed/burleigh-2023/handover; python tools/entry.py check entries/burleigh-2023 | tail -3; git status --short | grep -v "^?? \.\|scripts"; git diff --stat; git check-ignore executed; grep -n "assumed: true" attempts/burleigh-2023-01.yaml | wc -l; python3 - <<'E'
import json,glob
for f in glob.glob("executed/burleigh-2023/handover/*.ipynb"):
    t="".join("".join(c["source"]) for c in json.load(open(f))["cells"]); print(f,"Result:" in t,"## Summary" in t)
E
cd $TMPDIR/w; v/bin/python - <<'E'
import glob;from PIL import Image
a=[Image.open(glob.glob(f"ex/*{k}*")[0]).convert("RGB") for k in("finding-scr-duplicates","roi-no-csminus")]
o=Image.new("RGB",(max(i.width for i in a),sum(i.height for i in a)),"white");y=0
for i in a:o.paste(i,(0,y));y+=i.height
o.save("last.png")
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/last.png"
}
```

```
wrote executed/burleigh-2023/handover
burleigh-2023.yaml
burleigh.py
feat_lite.py
reproduce_burleigh_2023.ipynb
0 error(s)
?? attempts/burleigh-2023-01.yaml
?? entries/burleigh-2023/
executed
21
executed/burleigh-2023/handover/reproduce_burleigh_2023.ipynb False False
Shell cwd was reset to
```

Result: no output.

**Agent**

The Burleigh et al. 2023 attempt is finished and ready for verification. Of its 55 claims, 38 are reproduced, 3 partially reproduced, 11 not reproduced and 3 blocked. 21 of the outcomes rest on a stated assumption. I have not committed, pushed or verified anything.

The clean run executed without errors, `check` reports 0 errors, and I looked at every plot in the executed copy. The handover is in `executed/burleigh-2023/handover/`.

## 1. Outcomes
An asterisk marks an outcome that rests on an assumption.

| Claims | Outcome |
|---|---|
| fear: three-way-interaction, percept-by-phase, cs-main-effect, imagery-acquisition, visual-acquisition, imagery-to-view-generalization, view-to-imagery-generalization, visual-phase-view-vs-imagine, imagery-phase-imagine-above-view, viewed-stimuli-between-phases, imagined-csplus-between-phases, generalized-csminus*, other-pairs-not-different, full-sample, no-order-effect, bayes-acquisition, bayes-generalization | reproduced (17) |
| effort-interaction, effort-pairs-not-different, vividness-no-effects, vividness-robust | reproduced (4) |
| scr: three-way-interaction*, percept-by-phase*, cs-main-effect*, visual-acquisition*, no-view-to-imagery-generalization*, imagined-csplus-between-phases*, other-pairs-not-different*, no-order-effect* | reproduced (8) |
| scr: imagery-acquisition* (means too low), conditioned-above-generalized-within-phase* (one of two) | partially reproduced |
| scr: no-imagery-to-view-generalization* (p = 0.045), bayes-acquisition*, bayes-generalization* | not reproduced |
| roi: imagery-acquisition, visual-acquisition*, no-csminus-above-csplus | reproduced |
| roi: imagery-to-view-generalization*, view-to-imagery-generalization | not reproduced |
| wholebrain: imagery-acquisition, imagery-csminus-precentral*, visual-no-csminus; no-difference-visual-vs-imagery-acquisition | reproduced |
| wholebrain-visual-acquisition* (two of five regions) | partially reproduced |
| mvpa-ain: no-view-to-imagery-generalization*; mvpa-amygdala: no-visual-to-imagery-acquisition | reproduced |
| mvpa-ain: imagery-to-visual-acquisition* (P = 0.056), visual-to-imagery-acquisition, no-imagery-to-view-generalization* (P = 0.015) | not reproduced |
| mvpa-amygdala: imagery-to-visual-acquisition, imagery-to-view-generalization, view-to-imagery-generalization | not reproduced |
| habituation-imagery-conjunction, visual-cortex-imagery-phase, visual-cortex-visual-phase | blocked, `data_missing` |

The ratings match the paper's printed values. The classifier accuracies sit within a few points of chance and move with small changes in processing, so P values near 0.05 there are fragile.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Duplicate skin conductance (SCR) files (critical):** sub-03 imagery run 2 is identical to run 3, and sub-14 visual run 3 is identical to run 4.
- **Missing acquisition events:** the files of eight person-phases hold the habituation design instead. That leaves 28 people in the imagery phase and 26 in the visual phase, of 31.
- **Missing habituation events:** they are absent for nearly everyone, which blocks three claims.
- **Visual-phase design:** the doubled CS- trials are imagined according to the files, but viewed according to the paper.
- **SCR files:** four hold several runs joined together, and sub-28, 30, 31 and 32 have none.
- **T1 images:** 31 of 32 return a 404 error.
- **Minor:** SCR columns labelled "unused" are really triggers. Volume and slice counts differ from the paper, slice order is missing, and there are small metadata errors.

**Main assumptions**
- SCR is low-pass filtered at 1 Hz, a cut-off I chose. Without a filter the peaks follow noise (r = 0.99 across people). Under other filters or none, a few SCR results change.
- Events last 4 s, and there are no motion regressors. Adding motion regressors would reproduce the imagery-to-view insula claim and bring back both parietal regions.
- Trial estimates are z-scored within each run before classification.

**Questions for the authors (in the record)**
- Was the SCR filtered, and how?
- Were motion regressors used, and what event duration?
- How were trial estimates normalized, in which space were voxels taken, and how were amygdala voxels ranked?
- Were the four people left out sub-05, 07, 19 and 28? Only removing those four matches all 32 values in Table S2.
- Were the visual-phase CS- trials viewed or imagined?
- Is the right anterior insula mask the NeuroVault map I used?

I have no questions for a reader.

## 3. Where the protocol was unclear
1. **Version to pin:** it says to pin the version the paper cites, but 1.0.0 lacks the ratings. I pinned 1.0.4 and show what differs.
2. **Absence claims when readings disagree:** it doesn't say whether to mark these `assumed`. I let the main model decide and marked them.
3. **Main reading that is unusable:** the claims file makes unfiltered SCR the main reading. I used the filtered signal, marked every SCR outcome `assumed`, and show the unfiltered result.
4. **Inferred exclusions:** there is no rule for identifying left-out people from a published table. I recorded it as a deviation, not an assumption.
5. **Software that can't be locked:** it doesn't say when rewriting the method is acceptable instead of `not_runnable`. I rewrote the FSL and PyMVPA steps in Python and listed this as a deviation.
6. **Inputs without a DOI or commit:** the NeuroVault and TemplateFlow files have neither. I recorded their addresses and image number.
7. **Recoverable events:** it doesn't cover restoring missing events from another data stream. I show two such people as a variant that decides nothing.
8. **Finding about both data and paper:** the visual-phase mismatch could be either. I filed it under the data and put the question under the paper.

## 4. Runtime and failures
- The notebook takes 27 minutes, and I ran it cleanly twice. The second run followed corrections to two plots and some text.
- My first image registration was unstable: one scan landed in a wrong solution. I fixed it using only registration quality as the guide, and no outcome changed.
- PyMVPA 2.6.5 from PyPI does not build in a clean environment.
- One command, re-reading a saved copy of my own output, was denied by the permission system. I used my own log file instead, so nothing was lost.

## End of run

119 turns, 186 minutes, $11.14 at API prices, result: success.
