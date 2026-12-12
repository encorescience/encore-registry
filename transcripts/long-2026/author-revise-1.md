# long-2026 · author-revise-1 · run 48514181029

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md | head -400; ls entries/long-2026 transcripts/long-2026 questions 2>/dev/null
```

```
Thu Dec 10 09:32:21 UTC 2026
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
[... 633 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 400,900p docs/protocol.md
```

```
An entry is a directory `entries/<paper>/` holding
`entry.yaml`, `requirements.in`, one or more notebooks, and usually a helper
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
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/long-2026/verifier-1-report.md; cat questions/long-2026.yaml
```

```
**A. Outcomes** (50 claims in `long-2026.yaml`; the notebook tests 49 and treats 1 as blocked)

| Claim | My outcome | Reason |
|---|---|---|
| dataset-groups-link | reproduced | All Fig. 1f animals are present (cell 16). AG sniff traces are 268/160/259/219 against 269/160/257/219, each within 1%. |
| fig1f-social-time-sex-by-genotype | reproduced | Interaction F(1,33)=37.85 raw and 32.89 log, both p<1e-5. MU<WT in females and MU>WT in males, Sidak p≤0.01 under every reading (cell 18). |
| fig1g-i-behaviors-sex-by-genotype | reproduced | All three interactions p≤0.0011 under every transform, with MU females below WT females. The AG rank F of 28.05 equals the paper's (cell 20). |
| fig1j-contact-breakdown | reproduced | Three-way p=0.0044 raw (paper 0.0045) and 0.0012 Box-Cox (cell 22). |
| fig1k-bout-initiation-no-interaction | reproduced | Three-way p=0.637 (paper 0.65). |
| fig1m-markov-ag-to-side-by-side | reproduced | F=14.20, Sidak-corrected permutation p 0.0096 to 0.0155 over five seeds. Female post hoc Sidak p=0.0043 with MU lower (cell 26). |
| fig1n-p-ag-sniff-female-activity-lower | partially_reproduced | AUC passes every condition. Peak has interaction p=0.017, but FWT vs FMU Sidak p=0.081 (cell 28). |
| fig1q-s-non-ag-sniff-no-difference | reproduced | Interaction p=0.64 for peak and for AUC (cell 30). |
| fig1-side-by-side-bouts-no-difference | reproduced | Interaction p≥0.80 and every post hoc ≥0.74 (cell 32). Counts 92/33/172/173 match Supp. Fig. 4q (94/33/172/172). |
| supp4e-k-mutant-males-no-strikes | reproduced | 0 of 9 MU males strike, against 6 of 11 WT. Binomial p=0.0008, Fisher p=0.014. The generalized Poisson GLM is degenerate (problem 7). |
| survival-auc-predicts-latency-wt-males | blocked (other: mixed-effects Cox not run) | The data are complete; only the model was not available. The notebook's vole-stratified Cox gives three-way p=0.46 to 0.80 under all four readings, against the paper's z=−3.03, p=0.0024 (Supplementary File 1, "Text Res
[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep long; wc -l attempts/long-2026-01.yaml claims/long-2026.yaml entries/long-2026/*; cat entries/long-2026/entry.yaml; ls executed/long-2026 2>/dev/null; cat transcripts/long-2026/author-answers-report.md
```

```
long-2026-01.yaml
longcore-2024-01.yaml
   672 attempts/long-2026-01.yaml
  1132 claims/long-2026.yaml
    32 entries/long-2026/README.md
    23 entries/long-2026/entry.yaml
  2769 entries/long-2026/reproduce_long_2026.ipynb
     8 entries/long-2026/requirements.in
  1084 entries/long-2026/requirements.lock.txt
   681 entries/long-2026/voles.py
  6401 total
schema_version: 1
name: long-2026
type: reproduction
title: Oxytocin receptor loss and NAc activity in pair-bonding prairie voles (Long et al. 2026)
description: Tests the findings of Long, Hughes, Kumar et al. (2026) on dandiset 001700, which holds
  NAc fiber photometry and hand-scored behavior of 45 wild-type and Oxtr 1-/- prairie voles across the
  introduction, mating, partner preference, reunion and stranger assays. It rebuilds the behavior
  statistics, the Markov transitions, the peri-event photometry comparisons and the per-animal
  regressions of Figures 1 to 4 and the supplement, after converting the behavior annotations from
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/long-2026-01.yaml
```

```
<persisted-output>
Output too large (40.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/74eef04c-70cb-4860-a365-871430968214/tool-results/bkj10bgqv.txt

Preview (first 2KB):
schema_version: 3
id: long-2026-01
datasets:
- archive: dandi
  id: '001700'
  version: 0.260729.2330
  doi: 10.48324/dandi.001700/0.260729.2330
  relation: primary
paper: doi:10.1038/s41467-026-76876-8
date: '2026-12-10'
entry: long-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 27 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/long-2026-01.yaml"
}
```

```
1	schema_version: 3
2	id: long-2026-01
3	datasets:
4	- archive: dandi
5	  id: '001700'
6	  version: 0.260729.2330
7	  doi: 10.48324/dandi.001700/0.260729.2330
8	  relation: primary
9	paper: doi:10.1038/s41467-026-76876-8
10	date: '2026-12-10'
11	entry: long-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 653 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; python - <<'E'
import json
nb=json.load(open('reproduce_long_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(i,c['cell_type'],c.get('metadata',{}).get('tags'),len(src),src[:100].replace('\n',' | '))
E
which R Rscript; python --version
```

```
0 markdown None 4884 # Long, Hughes, Kumar et al. (2026) on DANDI:001700 |  | Paper: Long, Hughes, Kumar et al. (2026), "Loss
1 code ['setup'] 438 import zlib, time, resource, warnings | import numpy as np, pandas as pd | from scipy import stats | impor
2 code ['load'] 457 t_start = time.time() | S_all, assets = V.load_all(threads=8) | S, dropped = V.drop_duplicates(S_all) | T 
3 markdown None 1052 ## Data check |  | The cell below prints the counts of subjects, sessions and labels, and the ranges and
4 code ['sanity'] 2061 subj = T.drop_duplicates("subject") | print("Subjects by sex and genotype (subject metadata):"); print
5 markdown None 322 ### Clock check |  | With the annotations converted to frame times, the response at sniff onsets of the 
6 code ['clockcheck'] 873 # Clock check: response at AG sniff and non-AG sniff onsets of the introduction against the same | # o
7 markdown None 117 ### Findings about the dataset |  | Each cell below loads only what it needs and prints the values that 
8 markdown None 410 **The annotation times are not on the photometry clock.** They equal the BORIS scoring times, media 
9 code ['finding-clock'] 1280 # The annotations are BORIS media times at an assumed 20 frames/s; the video frames are timestamped | 
10 markdown None 209 **Six sessions are deposited twice**, as files whose names differ only in an `obj-` suffix. Five pai
11 code ['finding-duplicates'] 550 for a, b in dropped: |     sa = next(s for s in S_all if s["meta"]["path"] == a); sb = next(s for s in
12 markdown None 148 **V6413's PPT is split over two files**, each with an assay start marker and a duration of 10800 s i
13 code ['finding-split-ppt'] 400 for s in [s for s in S if s["meta"]["subject"] == "V6413" and s["meta"]["assay"] == "ppt"]: |     a = 
14 markdown None 89 ## Claims |  | Shared tables are built in cells of their own before the claims that use them.
15 markdown None 712 ### `dataset-groups-link` |  | > The dataset holds the photometry recordings of 
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
c=yaml.safe_load(open('claims/long-2026.yaml'))
want=['fig2i-k-partner-chamber-entry-auc','supp12a-e-rest-activity-decrease','supp12o-r-tdtomato-no-motion-artifact','supp12f-m-assay-start-increase','supp6g-l-mounting-activity-decrease','supp6-female-mating-no-genotype-difference','supp8-male-mating-no-difference','supp11y-bb-transition-activity-predicts-preference','survival-auc-predicts-latency-wt-males']
for cl in c['claims']:
    if cl['id'] in want:
        print(yaml.safe_dump(cl,width=120,sort_keys=False)); print('-----')
E
```

```
id: survival-auc-predicts-latency-wt-males
statement: In a mixed effects survival regression, NAc AUC during a sniff-initiated bout interacts with sex and genotype in
  predicting the latency to the next bout; higher AUC predicts longer latencies in WT but not Oxtr 1-/- males, and no relationship
  is found in females.
source: Results, Loss of Oxtr sex-specifically alters NAc neural responses, paragraph 5
quote: "We found a significant sex by genotype by AUC interaction (see Supplementary Data 1 \"Statistics\"). Post hoc analyses\
  \ revealed that increased AUC of NAc calcium activity significantly predicted longer latencies in WT, but not Oxtr 1\u2212\
  /\u2212 , males. No relationship between activity and latency to next behavior was identified in females."
criterion: As the Methods (Survival regressions) state. Per sniff-initiated bout of the introduction, the Box-Cox transformed
  AUC (outliers removed as in the neural method) and the latency to the next social bout; a mixed effects Cox regression of
  latency on sex x genotype x AUC with vole as random effect; when the three-way term has p < 0.05, a model per sex of genotype
  x AUC, and when that term is significant, a model per genotype of AUC, Sidak corrected. Reproduced when the three-way term
  has p < 0.05, the WT male AUC term has corrected p < 0.05 with longer latency (hazard ratio below 1) and the MU male term
  does not. The R code is not released and Supplementary Data 1 is missing, so open are which bouts are "initiated by sniffing"
  (readings (a) AG sniff onsets, the traces of Figure 1n; (b) AG and non-AG sniff onsets) and how latency is measured (readings
  (i) from bout onset to the next bout onset, the code's NextBehTime; (ii) from bout end to the next bout onset); every combination
  is run.

-----
id: supp6-female-mating-no-genotype-difference
[... 121 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper/; grep -n -i "Supplementary Fig.* 12\|quiet rest\|restful" paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 640,760p paper/10.1038-s41467-026-76876-8.txt | grep -n -i -A3 "Supplementary Figure 12\|Supplementary Figure 6:\|mount" | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 690,740p paper/10.1038-s41467-026-76876-8.txt; grep -n "Supplementary Figure 6:" -A25 paper/10.1038-s41467-026-76876-8.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "entries/long-2026/voles.py"
}
```

```
1	"""Loading and measures for DANDI:001700 (Long, Hughes, Kumar et al. 2026, Nature Communications).
2	
3	Each NWB file is one assay of one focal prairie vole: the processed Delta F/F of the NAc
4	(`processing/ophys/dFF`, 95.37 Hz), the hand-scored behavior (`intervals/
5	raw_manual_behavior_annotations`) on the same clock, and the assay metadata
6	(`general/vole_metadata`). Files are streamed with remfile and h5py; nothing is written to disk.
7	
8	Where each parameter comes from:
9	- The neural method (events, -2 to 5 s traces z-scored to -2 to 0 s, peak and AUC over 0 to 2 s,
10	  AUC as trapz over samples, Box-Cox after adding |min| + 1, removal of traces that are 3 scaled
11	  MAD outliers in both peak and AUC, LME with vole as random intercept, effects coding, F tests,
12	  pairwise LMEs with Sidak correction): the claims file's opening comment ("the neural method"),
13	  which cites the Methods (Photometry Analysis; Photometry data) and the paper's code.
14	- The 2 s rule for social bouts and for the onsets of social touch: Table 1 and Methods
15	  (Photometry Analysis, "For social touch behaviors, we excluded bouts in which social behavior
16	  ... occurred within the 2 s prior").
17	- Which animals enter each assay's analysis: Supplementary File 1, sheet "Voles utilized" (Table 2
18	  of the paper's supplement), taken from the paper (protocol, author step 1.6).
19	- The male preference groups named in the paper's code (makeLfData.m, figure_3.m), as the claims
20	  file quotes them.
[... 662 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls executed/long-2026/; cat executed/long-2026/result.json | head -30; cat entries/long-2026/requirements.in
```

```
reproduce_long_2026.ipynb
result.json
{
 "entry": "long-2026",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_long_2026.ipynb",
   "ok": true,
   "seconds": 925,
   "error": null
  }
 ]
}
h5py
matplotlib
numpy
pandas
patsy
remfile
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; mkdir -p $TMPDIR/dev; time python - <<'E'
import pickle, os, time, resource
import voles as V
t=time.time()
S_all, assets = V.load_all(threads=8)
S, dropped = V.drop_duplicates(S_all)
pickle.dump((S, dropped, assets), open(os.environ['TMPDIR']+'/dev/S.pkl','wb'))
print(time.time()-t, len(S), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
  File "entries/long-2026/voles.py", line 32, in <module>
    import h5py
ModuleNotFoundError: No module named 'h5py'

real	0m0.171s
user	0m0.069s
sys	0m0.024s
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/entry.py | head -80; ls ~/.cache 2>/dev/null; ls -d .venv* venv* 2>/dev/null; find / -name "remfile" -maxdepth 6 -type d 2>/dev/null | head
```

```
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

- every notebook in the directory is listed in entry.yaml, and exists;
- notebooks are committed without outputs;
- the lock file is present and newer requirements are not left unlocked;
- each notebook, or a helper it imports, names the dataset the entry uses (its identifier and version);
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd  uv venv -q -p 3.13 $TMPDIR/venv && uv pip install -q -p $TMPDIR/venv/bin/python -r entries/long-2026/requirements.lock.txt && $TMPDIR/venv/bin/python -c "import h5py, statsmodels; print(statsmodels.__version__)"
```

```
0.15.0
```

**Agent calls Bash**

```bash
cd entries/long-2026; time $TMPDIR/venv/bin/python - <<'E'
import pickle, os, time, resource
import voles as V
t=time.time()
S_all, assets = V.load_all(threads=8)
S, dropped = V.drop_duplicates(S_all)
pickle.dump((S, dropped, assets), open(os.environ['TMPDIR']+'/dev/S.pkl','wb'))
print(time.time()-t, len(S), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
E
```

```
388.80607175827026 244 4.225004

real	6m32.897s
user	0m26.483s
sys	0m9.306s
```

**Agent calls Bash**

```bash
cd entries/long-2026; python - <<'E'
import json
nb=json.load(open('reproduce_long_2026.ipynb'))
for i in [1,2,46,47,49,66,69,70,98,163,164,166,167,169,170]:
    print(f"==== {i}"); print(''.join(nb['cells'][i]['source']))
E
```

```
==== 1
import zlib, time, resource, warnings
import numpy as np, pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
import voles as V
warnings.filterwarnings("ignore")
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
PAPER = "long-2026"
def rng_for(claim, k=0, extra=0):
    return np.random.default_rng(zlib.crc32(f"{PAPER}/{claim}".encode()) + k + extra)
SEEDS_EXTRA = [0, 1000, 2000, 3000, 4000]
==== 2
t_start = time.time()
S_all, assets = V.load_all(threads=8)
S, dropped = V.drop_duplicates(S_all)
T = V.session_table(S)
print(f"{len(S_all)} NWB files streamed from DANDI:{V.DANDISET}/{V.VERSION} in {time.time()-t_start:.0f} s; "
      f"{len(dropped)} duplicate copies set aside, {len(S)} sessions kept")
def sess(assay, included=True):
[... 201 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; cat > $TMPDIR/dev/common.py <<'E'
import pickle, os, sys, time
sys.path.insert(0, '.')
import numpy as np, pandas as pd
from scipy import stats
import voles as V
S, dropped, assets = pickle.load(open(os.environ['TMPDIR']+'/dev/S.pkl','rb'))
def sess(assay, included=True):
    return [s for s in S if s["meta"]["assay"] == assay and (not included or V.included(s["meta"]["subject"], assay))]
intro = sess("intro")
E
$TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
ss=[s for s in sess("mating") if s["meta"]["sex"]=="F"]
from collections import Counter
c=Counter(); gaps=[]
for s in ss:
    a=s["ann"].sort_values("start"); print(s["meta"]["subject"], s["meta"]["genotype"], Counter(a.label).most_common())
    break
for s in ss:
    t0,t1=V.window(s)
    beh=V.behavior_events(s["ann"]).sort_values("start").reset_index(drop=True)
    m=beh[(beh.label=="Mount")&(beh.start>=t0)&(beh.start<t1)]
    for i in m.index:
        if i+1<len(beh):
            nx=beh.loc[i+1]; c[nx.label]+=1
            if nx.label=="Intromission": gaps.append(nx.start-beh.loc[i].stop)
print(c); print(np.percentile(gaps,[0,10,25,50,75,90,100]).round(2), len(gaps))
E
```

```
B1625 MU [('No interaction', 122), ('Investigate', 94), ('Huddle', 79), ('Sniff', 36), ('Start assay', 1)]
Counter({'Huddle': 301, 'Intromission': 245, 'Mount': 105, 'Investigate': 57, 'Defensive strike': 10, 'Sniff': 9, 'Defensive rear': 2})
[0. 0. 0. 0. 0. 0. 0.] 245
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
ss=[s for s in sess("mating") if s["meta"]["sex"]=="F"]
rows=[]
for s in ss:
    t0,t1=V.window(s); g=s["meta"]["genotype"]; v=s["meta"]["subject"]
    beh=V.behavior_events(s["ann"]).sort_values("start").reset_index(drop=True)
    iv=V.in_intervention(s["ann"], beh.start.values)
    for i in beh.index[(beh.label=="Mount")&(beh.start>=t0)&(beh.start<t1)]:
        if iv[i]: continue
        t=beh.start[i]
        nx=beh.label[i+1] if i+1<len(beh) else None
        prev_any=((beh.stop>t-2)&(beh.start<t-1e-9)).any()
        prevm=beh[(beh.label=="Mount")&(beh.start>=t-2)&(beh.start<t-1e-9)]
        prevmi=beh[(beh.label.isin(["Mount","Intromission"]))&(beh.stop>t-2)&(beh.start<t-1e-9)]
        prev_lab=beh.label[i-1] if i>0 else None
        rows.append(dict(vole=v,geno=g,next=nx,clear=not prev_any,iei_mount=prevm.empty,iei_mi=prevmi.empty,prev=prev_lab, prevgap=t-beh.stop[i-1] if i>0 else 99))
R=pd.DataFrame(rows); R["intro"]=R.next=="Intromission"
print("paper: intromission WT 26/3, MU 16/3; none WT 233/7, MU 244/7")
for name,m in [("all",R.index==R.index),("2s clear",R.clear),("no mount in prev 2s",R.iei_mount),("no mount/intromission overlapping prev 2s",R.iei_mi)]:
    d=R[m]
    print(name, d.groupby(["intro","geno"]).agg(n=("vole","size"),voles=("vole","nunique")).to_dict())
print(R.groupby(["geno","vole"]).intro.agg(["sum","size"]))
print(R.prev.value_counts())
E
```

```
paper: intromission WT 26/3, MU 16/3; none WT 233/7, MU 244/7
all {'n': {(False, 'MU'): 247, (False, 'WT'): 237, (True, 'MU'): 107, (True, 'WT'): 138}, 'voles': {(False, 'MU'): 7, (False, 'WT'): 7, (True, 'MU'): 3, (True, 'WT'): 3}}
2s clear {'n': {(False, 'MU'): 65, (False, 'WT'): 61, (True, 'MU'): 4, (True, 'WT'): 5}, 'voles': {(False, 'MU'): 5, (False, 'WT'): 4, (True, 'MU'): 2, (True, 'WT'): 2}}
no mount in prev 2s {'n': {(False, 'MU'): 223, (False, 'WT'): 202, (True, 'MU'): 66, (True, 'WT'): 73}, 'voles': {(False, 'MU'): 7, (False, 'WT'): 7, (True, 'MU'): 3, (True, 'WT'): 3}}
no mount/intromission overlapping prev 2s {'n': {(False, 'MU'): 152, (False, 'WT'): 159, (True, 'MU'): 11, (True, 'WT'): 21}, 'voles': {(False, 'MU'): 7, (False, 'WT'): 7, (True, 'MU'): 2, (True, 'WT'): 3}}
            sum  size
geno vole            
MU   B1661    0     2
     V3878   64    79
     V4528   42    75
     V6403    0     1
     V8540    0    57
     V8546    1    41
     V8547    0    99
WT   V3582    0    19
     V3583    0    57
     V4011    0     1
     V4480   61    75
     V4494   40    73
     V5673    0    71
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
ss=[s for s in sess("mating") if s["meta"]["sex"]=="F"]
rows=[]
for s in ss:
    t0,t1=V.window(s); g=s["meta"]["genotype"]; v=s["meta"]["subject"]
    beh=V.behavior_events(s["ann"]).sort_values("start").reset_index(drop=True)
    iv=V.in_intervention(s["ann"], beh.start.values)
    for i in beh.index[(beh.label=="Mount")&(beh.start>=t0)&(beh.start<t1)]:
        if iv[i]: continue
        nx=beh.label[i+1] if i+1<len(beh) else None
        prev=beh.label[i-1] if i>0 else None
        rows.append(dict(vole=v,geno=g,intro=nx=="Intromission",prev=prev, gap=beh.start[i]-beh.stop[i-1] if i>0 else 99))
R=pd.DataFrame(rows)
for name,m in [("prev not Intromission",R.prev!="Intromission"),("prev not Mount/Intromission",~R.prev.isin(["Mount","Intromission"])),
               ("prev not M/I or gap>=2",~R.prev.isin(["Mount","Intromission"])|(R.gap>=2))]:
    d=R[m]; print(name, d.groupby(["intro","geno"]).agg(n=("vole","size"),voles=("vole","nunique")).to_dict())
print(pd.crosstab(R.prev,R.intro))
E
```

```
prev not Intromission {'n': {(False, 'MU'): 231, (False, 'WT'): 211, (True, 'MU'): 16, (True, 'WT'): 26}, 'voles': {(False, 'MU'): 7, (False, 'WT'): 7, (True, 'MU'): 3, (True, 'WT'): 3}}
prev not Mount/Intromission {'n': {(False, 'MU'): 175, (False, 'WT'): 174, (True, 'MU'): 10, (True, 'WT'): 21}, 'voles': {(False, 'MU'): 7, (False, 'WT'): 7, (True, 'MU'): 2, (True, 'WT'): 3}}
prev not M/I or gap>=2 {'n': {(False, 'MU'): 189, (False, 'WT'): 195, (True, 'MU'): 13, (True, 'WT'): 23}, 'voles': {(False, 'MU'): 7, (False, 'WT'): 7, (True, 'MU'): 2, (True, 'WT'): 3}}
intro             False  True 
prev                          
Defensive rear        4      0
Defensive strike      2      0
Huddle              274     21
Intromission         42    203
Investigate          46      9
Mount                93     11
Sniff                21      1
Strike                1      0
Tussle                1      0
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
ss=[s for s in sess("mating") if s["meta"]["sex"]=="F"]
def f(s):
    ev = V.touch_onsets(s, ["Mount"], False)
    beh = V.behavior_events(s["ann"]).sort_values("start").reset_index(drop=True)
    kinds=[]
    for t in ev.start.values:
        i = int(np.flatnonzero(np.isclose(beh.start.values, t) & (beh.label.values=="Mount"))[0])
        nx = beh.label[i+1] if i+1 < len(beh) else None; pv = beh.label[i-1] if i > 0 else None
        kinds.append("intromission" if nx=="Intromission" and pv!="Intromission" else ("no intromission" if nx!="Intromission" else "within series"))
    return pd.DataFrame({"t": ev.start.values, "kind": kinds})
d, Z = V.neural_rows(ss, f)
print(d.groupby(["kind","geno"]).agg(n=("vole","size"),voles=("vole","nunique")))
keep=d.kind!="within series"; d=d[keep].reset_index(drop=True); Z=Z[keep.values]
for lo,hi in [(0,2),(0,5)]:
    w=(V.TRACE_T>=lo)&(V.TRACE_T<=hi)
    d["mean_z"]=Z[:,w].mean(1); d["auc_w"]=np.trapezoid(Z[:,w],axis=1)
    dd=d.copy(); dd["y"]=V.boxcox_shift(dd.auc_w)[0]; t,_=V.lme(dd,"y",["kind"])
    print(lo,hi,d.groupby("kind").mean_z.mean().round(3).to_dict(), t.F[0], t.p[0])
E
```

```
n  voles
kind            geno            
intromission    MU     16      3
                WT     26      3
no intromission MU    247      7
                WT    237      7
within series   MU     91      2
                WT    112      3
0 2 {'intromission': -1.135, 'no intromission': -0.456} 7.293167106167156 0.0071456826381922295
0 5 {'intromission': -2.265, 'no intromission': -0.41} 32.13416132295329 2.3788513370337068e-08
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
def rest_rows(s, label):
    t0, t1 = V.window(s); a = s["ann"]
    r = a[(a.label == label) & (a.stop - a.start >= 30) & (a.start >= t0) & (a.start < t1)]
    rows = []
    for t in r.start.values:
        i = np.searchsorted(s["ts"], t); n = int(round(30 * V.FS))
        if i - n < 0 or i + n >= len(s["dff"]): continue
        rows.append(dict(vole=s["meta"]["subject"], pre=np.median(s["dff"][i-n:i]), post=np.median(s["dff"][i:i+n])))
    return rows
for name, ss in [("intro", intro), ("mating",sess("mating")),("reunion",sess("reunion")),("stranger",sess("stranger")),("all dyadic", [s for a in ["intro","mating","reunion","stranger"] for s in sess(a)]), ("all five", [s for a in ["intro","mating","ppt","reunion","stranger"] for s in sess(a)])]:
    R = pd.DataFrame([r for s in ss for r in rest_rows(s,"Huddle")])
    if not len(R): print(name,0); continue
    ch=(R.post-R.pre).groupby(R.vole).mean(); tt=stats.ttest_1samp(ch,0)
    print(name, len(R), R.vole.nunique(), R.pre.median().round(4), R.post.median().round(4), ch.mean().round(4), tt.pvalue)
E
```

```
intro 17 6 -0.0119 -0.025 -0.0113 0.17506362029605596
mating 98 34 -0.0069 -0.0309 -0.0195 2.989829685382245e-06
reunion 178 38 0.0065 -0.0124 -0.0145 8.958738464765196e-07
stranger 12 9 -0.0006 -0.0247 -0.0142 0.014970960123222765
all dyadic 305 42 -0.0016 -0.0186 -0.0154 1.7277940513530875e-09
all five 305 42 -0.0016 -0.0186 -0.0154 1.7277940513530875e-09
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
def rest_rows(s):
    t0, t1 = V.window(s); a = V.ppt_side_table(s) if s["meta"]["assay"]=="ppt" else s["ann"].assign(beh=s["ann"].label)
    r = a[(a.beh == "Huddle") & (a.stop - a.start >= 30) & (a.start >= t0) & (a.start < t1)]
    r = r[~V.in_intervention(s["ann"], r.start.values)] if len(r) else r
    rows = []
    for t in r.start.values:
        i = np.searchsorted(s["ts"], t); n = int(round(30 * V.FS))
        if i - n < 0 or i + n >= len(s["dff"]): continue
        rows.append(dict(vole=s["meta"]["subject"], assay=s["meta"]["assay"], pre=np.median(s["dff"][i-n:i]), post=np.median(s["dff"][i:i+n])))
    return rows
R = pd.DataFrame([r for a in ["intro","mating","ppt","reunion","stranger"] for s in sess(a) for r in rest_rows(s)])
print(R.groupby("assay").agg(n=("vole","size"),v=("vole","nunique")))
for name, d in [("ppt", R[R.assay=="ppt"]), ("all", R), ("mating+reunion+ppt", R[R.assay.isin(["mating","reunion","ppt"])])]:
    ch=(d.post-d.pre).groupby(d.vole).mean(); tt=stats.ttest_1samp(ch,0)
    print(name, len(d), d.vole.nunique(), ch.mean().round(4), tt.statistic, tt.pvalue)
E
```

```
n   v
assay            
intro      17   6
mating     98  34
ppt       563  37
reunion   176  37
stranger   12   9
ppt 563 37 -0.0248 -1.9906791428621753 0.05414923430435187
all 866 44 -0.0224 -2.4997026681361167 0.016325002281357005
mating+reunion+ppt 837 44 -0.0228 -2.4551007584273736 0.018204910963892307
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/long-2026/reproduce_long_2026.ipynb'))
for i in [2,46,66,98,166,169]:
    c=nb['cells'][i]; print("====",i)
    for o in c.get('outputs',[]):
        print(''.join(o.get('text','')) if 'text' in o else str(o.get('data',{}).get('text/plain',''))[:2000])
E
```

```
==== 2
250 NWB files streamed from DANDI:001700/0.260729.2330 in 561 s; 6 duplicate copies set aside, 244 sessions kept

==== 46
(a) AG sniff, (i) onset to next onset: n = 906; sex x genotype x AUC z = 0.25, p = 0.8; male WT AUC HR = 0.848, p = 0.0743 (Sidak 0.143); male MU AUC HR = 0.849, p = 0.0213 (Sidak 0.0421); males genotype x AUC p = 0.991; females genotype x AUC p = 0.71, AUC p = 0.00971

(a) AG sniff, (ii) end to next onset: n = 905; sex x genotype x AUC z = -0.28, p = 0.782; male WT AUC HR = 0.875, p = 0.162 (Sidak 0.297); male MU AUC HR = 0.866, p = 0.0416 (Sidak 0.0816); males genotype x AUC p = 0.933; females genotype x AUC p = 0.621, AUC p = 0.0184

(b) AG or non-AG sniff, (i) onset to next onset: n = 2375; sex x genotype x AUC z = 0.29, p = 0.768; male WT AUC HR = 0.856, p = 0.000789 (Sidak 0.00158); male MU AUC HR = 0.890, p = 0.00392 (Sidak 0.00782); males genotype x AUC p = 0.529; females genotype x AUC p = 0.303, AUC p = 0.0896

(b) AG or non-AG sniff, (ii) end to next onset: n = 2372; sex x genotype x AUC z = -0.73, p = 0.464; male WT AUC HR = 0.881, p = 0.00712 (Sidak 0.0142); male MU AUC HR = 0.934, p = 0.0896 (Sidak 0.171); males genotype x AUC p = 0.339; females genotype x AUC p = 0.942, AUC p = 0.166

==== 66
{'MU': 10, 'WT': 8}

         measure   med_WT   med_MU    p_t  p_welch   p_mw   p_gp
       Mount_pct   5.8429   2.0532 0.8208   0.8176 0.7209    NaN
Intromission_pct   0.0000   0.0000 0.5433   0.5496 0.7509    NaN
 Investigate_pct   3.4735   2.7702 0.7610   0.7645 0.4598    NaN
       Sniff_pct   2.5969   1.5603 0.8243   0.8219 0.6965    NaN
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
import h5py, remfile
amap={a["path"]:a for a in assets}
s=intro[0]
with h5py.File(remfile.File(V.s3_url(amap[s["meta"]["path"]]["asset_id"])),"r") as h:
    for k in ["GCaMP_response_series","tdTomato_response_series"]:
        d=h["acquisition/"+k]; print(k, d["data"].shape, dict(d["starting_time"].attrs), [x for x in d.keys()])
        x=d["data"][:int(60*d["starting_time"].attrs["rate"])].astype(float); fs=d["starting_time"].attrs["rate"]
        f=np.fft.rfftfreq(len(x),1/fs); P=np.abs(np.fft.rfft(x-x.mean()))
        top=np.argsort(P)[-6:]; print(" peaks", f[top].round(1))
    print(list(h["acquisition"].keys()), list(h["processing/ophys"].keys()))
E
```

```
GCaMP_response_series (12928000,) {'rate': np.float64(6103.515625), 'unit': 'seconds'} ['data', 'fiber_photometry_table_region', 'starting_time']
 peaks [0.00e+00 1.00e-01 1.00e-01 1.00e-01 0.00e+00 2.17e+02]
tdTomato_response_series (12928000,) {'rate': np.float64(6103.515625), 'unit': 'seconds'} ['data', 'fiber_photometry_table_region', 'starting_time']
 peaks [1.00e-01 0.00e+00 2.17e+02 1.00e-01 0.00e+00 3.20e+02]
['GCaMP_response_series', 'behavior_video', 'commanded_voltage_series_GCaMP_excitation', 'commanded_voltage_series_tdTomato_excitation', 'tdTomato_response_series'] ['dFF']
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
import h5py, remfile
amap={a["path"]:a for a in assets}
for s in intro[:3]:
  with h5py.File(remfile.File(V.s3_url(amap[s["meta"]["path"]]["asset_id"])),"r") as h:
    for k in ["commanded_voltage_series_GCaMP_excitation","commanded_voltage_series_tdTomato_excitation"]:
        d=h["acquisition/"+k]; print(k, {kk:(d[kk].shape if hasattr(d[kk],'shape') else '') for kk in d.keys()}, dict(d.attrs).get('description'), {a:d[a].attrs.get('rate') for a in d.keys() if a=='starting_time'})
        if 'frequency' in d: print(d['frequency'][()])
        x=d["data"][:60000].astype(float); fs=d["starting_time"].attrs["rate"]
        f=np.fft.rfftfreq(len(x),1/fs); P=np.abs(np.fft.rfft(x-x.mean())); print(" commanded peak", f[np.argmax(P)].round(2))
E
```

```
commanded_voltage_series_GCaMP_excitation {'data': (12928000,), 'starting_time': ()} Excitation light, used for demodulating emission data. {'starting_time': np.float64(6103.515625)}
 commanded peak 0.1
commanded_voltage_series_tdTomato_excitation {'data': (12928000,), 'starting_time': ()} Excitation light, used for demodulating emission data. {'starting_time': np.float64(6103.515625)}
 commanded peak 0.1
commanded_voltage_series_GCaMP_excitation {'data': (13036032,), 'starting_time': ()} Excitation light, used for demodulating emission data. {'starting_time': np.float64(6103.515625)}
 commanded peak 0.1
commanded_voltage_series_tdTomato_excitation {'data': (13036032,), 'starting_time': ()} Excitation light, used for demodulating emission data. {'starting_time': np.float64(6103.515625)}
 commanded peak 0.1
commanded_voltage_series_GCaMP_excitation {'data': (13307392,), 'starting_time': ()} Excitation light, used for demodulating emission data. {'starting_time': np.float64(6103.515625)}
 commanded peak 0.1
commanded_voltage_series_tdTomato_excitation {'data': (13307392,), 'starting_time': ()} Excitation light, used for demodulating emission data. {'starting_time': np.float64(6103.515625)}
 commanded peak 320.03
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/long-2026/voles.py",
 "old_string": "def load_red(asset, ts):\n    \"\"\"Stream the raw tdTomato photoreceiver channel of one file and demodulate it to the dFF\n    time base. The paper's lock-in (preprocessData_withTrimming.m, as the claims file gives it:\n    FFT band around the 320 Hz modulation, low-pass at 100 Hz) is replaced by a standard\n    quadrature lock-in: the modulation frequency is the spectral peak between 250 and 400 Hz in\n    the first 60 s, the signal is mixed with it, averaged over blocks of 64 raw samples (the dFF\n    step, 95.37 Hz) and its magnitude taken. An assumption about a detail that should not change\n    a z-scored trace much; stated in the notebook.\"\"\"\n    with h5py.File(remfile.File(s3_url(asset[\"asset_id\"])), \"r\") as h:\n        d = h[\"acquisition/tdTomato_response_series\"]\n        fs = float(d[\"starting_time\"].attrs[\"rate\"])\n        x = d[\"data\"][:].astype(np.float32)\n    seg = x[: int(60 * fs)] - x[: int(60 * fs)].mean()\n    f = np.fft.rfftfreq(len(seg), 1 / fs); P = np.abs(np.fft.rfft(seg))\n    band = (f > 250) & (f < 400)",
 "new_string": "def load_red(asset, ts, series=\"tdTomato_response_series\", band=(250, 400)):\n    \"\"\"Stream the raw tdTomato photoreceiver channel of one file and demodulate it to the dFF\n    time base. The paper's lock-in (preprocessData_withTrimming.m, as the claims file gives it:\n    FFT band around the 320 Hz modulation, low-pass at 100 Hz) is replaced by a standard\n    quadrature lock-in: the modulation frequency is the spectral peak between 250 and 400 Hz in\n    the first 60 s, the signal is mixed with it, averaged over blocks of 64 raw samples (the dFF\n    step, 95.37 Hz) and its magnitude taken. An assumption about a detail that should not change\n    a z-scored trace much; stated in the notebook. With series=\"GCaMP_response_series\" and a\n    band around its 217 Hz carrier, the same lock-in is run on the GCaMP channel, to check it\n    against the stored dFF.\"\"\"\n    with h5py.File(remfile.File(s3_url(asset[\"asset_id\"])), \"r\") as h:\n        d = h[f\"acquisition/{series}\"]\n        fs = float(d[\"starting_time\"].attrs[\"rate\"])\n        x = d[\"data\"][:].astype(np.float32)\n    seg = x[: int(60 * fs)] - x[: int(60 * fs)].mean()\n    f = np.fft.rfftfreq(len(seg), 1 / fs); P = np.abs(np.fft.rfft(seg))\n    band = (f > band[0]) & (f < band[1])"
}
```

```
The file entries/long-2026/voles.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
amap={a["path"]:a for a in assets}
t=time.time()
for s in intro[:4]:
    g,f0=V.load_red(amap[s["meta"]["path"]], s["ts"], series="GCaMP_response_series", band=(150,250))
    x=s["dff"]; ok=np.isfinite(x)
    r=np.corrcoef(g[ok],x[ok])[0,1]
    # detrended: subtract 60 s moving mean
    from scipy.ndimage import uniform_filter1d
    w=int(60*V.FS); gd=g-uniform_filter1d(g,w); xd=x-uniform_filter1d(np.nan_to_num(x),w)
    r2=np.corrcoef(gd[ok],xd[ok])[0,1]
    times=V.touch_onsets(s,[V.AG]).start.values
    _,p1,a1,o1=V.traces(s,times); _,p2,a2,o2=V.traces(s,times,signal=g)
    ok2=o1&o2
    print(s["meta"]["subject"], f0, round(r,3), round(r2,3), np.corrcoef(p1[ok2[o1]],p2[ok2[o2]])[0,1].round(3), np.corrcoef(a1[ok2[o1]],a2[ok2[o2]])[0,1].round(3), round(time.time()-t))
E
```

```
B1625 217.00055552142214 0.05 0.04 0.945 0.973 3
B1627 217.00055552142214 0.073 0.071 0.663 0.817 6
B1661 217.00055552142214 0.039 0.035 0.946 0.915 9
B1664 217.00055552142214 0.037 0.036 0.525 0.723 12
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
from scipy.ndimage import uniform_filter1d
amap={a["path"]:a for a in assets}
for s in intro[:2]:
    g,f0=V.load_red(amap[s["meta"]["path"]], s["ts"], series="GCaMP_response_series", band=(150,250))
    x=np.nan_to_num(s["dff"])
    for sm in [1, 10, 95]:
        gs=uniform_filter1d(g,sm); xs=uniform_filter1d(x,sm)
        w=int(60*V.FS); gd=gs-uniform_filter1d(gs,w); xd=xs-uniform_filter1d(xs,w)
        print(s["meta"]["subject"], sm, np.corrcoef(gd,xd)[0,1].round(3))
    # lag
    gs=uniform_filter1d(g,10); xs=uniform_filter1d(x,10); gd=gs-uniform_filter1d(gs,w); xd=xs-uniform_filter1d(xs,w)
    lags=range(-400,401,20); cc=[np.corrcoef(np.roll(gd,l),xd)[0,1] for l in lags]
    print(" best lag samples", list(lags)[int(np.argmax(cc))], max(cc).round(3), "std g", g.std(), "x", x.std(), "len", len(g), len(x))
E
```

```
B1625 1 0.04
B1625 10 0.201
B1625 95 0.212
 best lag samples 0 0.201 std g 0.34074341194122093 x 0.1814526643163274 len 202006 202006
B1627 1 0.071
B1627 10 0.375
B1627 95 0.468
 best lag samples 0 0.375 std g 0.38129880728777105 x 0.11181439314894352 len 203694 203694
```

**Agent calls Bash**

```bash
date -u
```

```
Thu Dec 10 09:42:59 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/long-2026; cat >> voles.py <<'E'


# ----------------------------------------------------------------------------------------------
# Mixed-effects Cox regression

def _cox_derivs(W, time, event, gam):
    """Breslow partial log-likelihood of eta = W gam, with its gradient and negative Hessian."""
    o = np.argsort(-time, kind="stable")
    W, time, event = W[o], time[o], event[o]
    eta = W @ gam
    w = np.exp(eta - eta.max())
    S0 = np.cumsum(w)
    S1 = np.cumsum(w[:, None] * W, axis=0)
    S2 = np.cumsum(w[:, None, None] * (W[:, :, None] * W[:, None, :]), axis=0)
    # within tied times the risk set is the last row of the tie (time sorted descending)
    last = np.r_[np.flatnonzero(time[1:] != time[:-1]), len(time) - 1]
    idx = np.searchsorted(last, np.arange(len(time)))
    idx = last[idx]
    e = event.astype(bool)
    s0, s1, s2 = S0[idx][e], S1[idx][e], S2[idx][e]
    ll = float((eta[e] - eta.max()).sum() - np.log(s0).sum())
    grad = W[e].sum(0) - (s1 / s0[:, None]).sum(0)
    m = s1 / s0[:, None]
    H = (s2 / s0[:, None, None]).sum(0) - np.einsum("ij,ik->jk", m, m)
    return ll, grad, H


def coxme(X, time, event, group, theta=None):
    """Cox regression with a normal random intercept per group (frailty b_g ~ N(0, theta)), fit as
    R's coxme does: the penalized partial likelihood is maximized over the fixed and random
    effects for a given theta, and theta maximizes its Laplace approximation of the integrated
    partial likelihood, PPL - log det(I + theta H_bb) / 2. Ties by Breslow's method (coxme uses
    Efron's; the latencies here are times in seconds and rarely tie). Wald z for the fixed
    effects from the inverse of the penalized information. An implementation of the paper's
    model (Methods, Survival regressions: mixed effects Cox regression, R coxme), written here
    because R is not in the entry's environment."""
    from scipy.optimize import minimize_scalar
    X = np.asarray(X, float)
    levels, gi = np.unique(np.asarray(group), return_inverse=True)
    Z = np.zeros((len(gi), len(levels)))
    Z[np.arange(len(gi)), gi] = 1.0
    W = np.hstack([X, Z])
    p, q = X.shape[1], Z.shape[1]
    time, event = np.asarray(time, float), np.asarray(event, int)

    def fit(th, start=None):
        gam = np.zeros(p + q) if start is None else start.copy()
        P = np.zeros((p + q, p + q))
        P[p:, p:] = np.eye(q) / th
        def obj(g):
            ll, gr, H = _cox_derivs(W, time, event, g)
            return ll - 0.5 * g @ P @ g, gr - P @ g, H + P
        f, gr, H = obj(gam)
        for _ in range(100):
            step = np.linalg.solve(H, gr)
            t = 1.0
            while True:
                f2, gr2, H2 = obj(gam + t * step)
                if f2 >= f - 1e-10 or t < 1e-6:
                    break
                t /= 2
            gam = gam + t * step
            done = abs(f2 - f) < 1e-9
            f, gr, H = f2, gr2, H2
            if done:
                break
        Hbb = H[p:, p:] - P[p:, p:]
        lap = f - 0.5 * np.linalg.slogdet(np.eye(q) + th * Hbb)[1]
        return lap, gam, H

    if theta is None:
        r = minimize_scalar(lambda lt: -fit(np.exp(lt))[0], bounds=(np.log(1e-6), np.log(10.0)), method="bounded")
        theta = float(np.exp(r.x))
    lap, gam, H = fit(theta)
    cov = np.linalg.inv(H)[:p, :p]
    beta = gam[:p]
    se = np.sqrt(np.diag(cov))
    z = beta / se
    return dict(beta=beta, se=se, z=z, p=2 * stats.norm.sf(np.abs(z)), hr=np.exp(beta),
                theta=theta, loglik=lap, b=gam[p:])
E
$TMPDIR/venv/bin/python - <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, voles as V
from statsmodels.duration.hazard_regression import PHReg
rng=np.random.default_rng(1)
n=600; g=rng.integers(0,30,n); x=rng.normal(size=(n,2)); b=rng.normal(0,0.7,30)
T=rng.exponential(1/np.exp(x@[0.5,-0.3]+b[g])); C=rng.exponential(2,n); t=np.minimum(T,C); e=(T<=C).astype(int)
r=V.coxme(x,t,e,g,theta=1e-6); ph=PHReg(t,x,status=e,ties="breslow").fit()
print("theta~0:",r["beta"].round(4),r["se"].round(4)," PHReg:",ph.params.round(4),ph.bse.round(4))
r=V.coxme(x,t,e,g); print("frailty fit:", r["beta"].round(3), r["se"].round(3), "theta", round(r["theta"],3), "(true 0.49)")
phs=PHReg(t,x,status=e,strata=g,ties="breslow").fit(); print("stratified:", phs.params.round(3))
E
```

```
theta~0: [ 0.4211 -0.2091] [0.0503 0.0502]  PHReg: [ 0.4211 -0.2091] [0.0503 0.0502]
frailty fit: [ 0.478 -0.257] [0.053 0.055] theta 0.524 (true 0.49)
stratified: [ 0.484 -0.242]
```

**Agent calls Bash**

```bash
cd entries/long-2026; cat > $TMPDIR/dev/surv.py <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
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
t=time.time()
def cx(d, cols):
    X = np.column_stack([d[c] for c in cols]); return V.coxme(X, d.lat.values, d.event.values, d.vole.values)
for sniff_name, labs in [("(a) AG sniff", [V.AG]), ("(b) AG or non-AG sniff", [V.AG, V.NONAG])]:
    bt_ = pd.concat([bout_table(s, labs) for s in intro], ignore_index=True)
    bt_["peak_bc"], _ = V.boxcox_shift(bt_.peak); bt_["auc_bc"], _ = V.boxcox_shift(bt_.auc)
    bt_ = bt_[~(V.mad_outlier(bt_.peak_bc.values) & V.mad_outlier(bt_.auc_bc.values))].copy()
    bt_["event"] = bt_.next.notna().astype(int)
    for lat_name, ref in [("(i) onset to next onset", "start"), ("(ii) end to next onset", "stop")]:
        bt_["lat"] = np.where(bt_.event == 1, bt_.next, bt_.t1) - bt_[ref]
        d = bt_[bt_.lat > 0].copy(); d["f"] = (d.sex == "F").astype(float) - 0.5; d["mu"] = (d.geno == "MU").astype(float) - 0.5
        d["x"] = (d.auc_bc - d.auc_bc.mean()) / d.auc_bc.std()
        d["fm"]=d.f*d.mu; d["xf"]=d.x*d.f; d["xm"]=d.x*d.mu; d["xfm"]=d.x*d.f*d.mu
        r = cx(d, ["f","mu","x","fm","xf","xm","xfm"])
        line=f"{sniff_name}, {lat_name}: n={len(d)} theta={r['theta']:.3f} 3way z={r['z'][6]:.2f} p={r['p'][6]:.3g}"
        for sx in ["M","F"]:
            ds=d[d.sex==sx]; rs=cx(ds,["mu","x","xm"]); line+=f"; {sx} geno x AUC z={rs['z'][2]:.2f} p={rs['p'][2]:.3g}"
            for g in ["WT","MU"]:
                dg=ds[ds.geno==g]; rg=cx(dg,["x"]); line+=f"; {sx}{g} HR={rg['hr'][0]:.3f} p={rg['p'][0]:.3g} sidak={V.sidak(rg['p'][0],2):.3g}"
        print(line, round(time.time()-t))
E
$TMPDIR/venv/bin/python $TMPDIR/dev/surv.py
```

```
(a) AG sniff, (i) onset to next onset: n=906 theta=0.061 3way z=-0.14 p=0.891; M geno x AUC z=0.24 p=0.808; MWT HR=0.841 p=0.0487 sidak=0.095; MMU HR=0.839 p=0.00851 sidak=0.017; F geno x AUC z=0.07 p=0.944; FWT HR=0.855 p=0.0226 sidak=0.0447; FMU HR=0.882 p=0.131 sidak=0.244 3
(a) AG sniff, (ii) end to next onset: n=905 theta=0.065 3way z=-0.33 p=0.741; M geno x AUC z=-0.01 p=0.99; MWT HR=0.877 p=0.143 sidak=0.266; MMU HR=0.860 p=0.0263 sidak=0.0519; F geno x AUC z=-0.45 p=0.65; FWT HR=0.907 p=0.133 sidak=0.248; FMU HR=0.872 p=0.0889 sidak=0.17 5
(b) AG or non-AG sniff, (i) onset to next onset: n=2375 theta=0.040 3way z=-0.53 p=0.595; M geno x AUC z=1.21 p=0.226; MWT HR=0.848 p=0.000281 sidak=0.000562; MMU HR=0.896 p=0.00423 sidak=0.00844; F geno x AUC z=0.42 p=0.675; FWT HR=0.927 p=0.0684 sidak=0.132; FMU HR=0.966 p=0.455 sidak=0.703 10
(b) AG or non-AG sniff, (ii) end to next onset: n=2372 theta=0.040 3way z=-1.28 p=0.201; M geno x AUC z=1.37 p=0.171; MWT HR=0.865 p=0.00166 sidak=0.00332; MMU HR=0.932 p=0.0676 sidak=0.131; F geno x AUC z=-0.55 p=0.584; FWT HR=0.971 p=0.458 sidak=0.707; FMU HR=0.951 p=0.264 sidak=0.458 15
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
from statsmodels.stats.multitest import multipletests
n0=int(round(10*V.FS)); n1=int(round(180*V.FS))
P=[]; 
for a in ["intro","mating","ppt","reunion","stranger"]:
    for s in sess(a):
        st=V.assay_start(s["ann"]); i0=np.searchsorted(s["ts"],st)
        if i0-n0<0 or i0+n1>=len(s["dff"]): continue
        P.append((s["meta"]["subject"], s["dff"][i0-n0:i0+n1+1]))
PM=np.array([p[1] for p in P]); vo=np.array([p[0] for p in P]); offs=np.arange(-n0,n1+1)/V.FS
base=PM[:,offs<0].mean(); print(len(P), base)
t=time.time(); ps=[];est=[]
for j in range(PM.shape[1]):
    y=np.append(PM[:,j],base); yb,_=V.boxcox_shift(y)
    b,cov,_,_=V._ri_fit(np.ones((len(P),1)), yb[:-1]-yb[-1], vo)
    ps.append(stats.f.sf(b[0]**2/cov[0,0],1,len(P)-1)); est.append(b[0])
    if j==500: print("500 in", time.time()-t)
ps=np.array(ps); est=np.array(est); print("all in", time.time()-t)
for name,m in [("all samples -10..180",np.ones(len(offs),bool)),("samples after start",offs>0)]:
    padj=np.full(len(offs),np.nan); padj[m]=multipletests(ps[m],method="fdr_by")[1]
    sig=(padj<0.05)&(est>0)&(offs>0)
    first_gap=offs[(offs>0)&~sig].min()
    print(name, "last sig", offs[sig].max().round(2), "first gap", first_gap.round(2), "fraction sig after start", sig[offs>0].mean().round(3))
E
```

```
194 0.025211919649496598
500 in 11.98786997795105
all in 382.91714000701904
all samples -10..180 last sig 73.03 first gap 46.07 fraction sig after start 0.332
samples after start last sig 73.03 first gap 46.07 fraction sig after start 0.333
```

**Agent calls Bash**

```bash
cd entries/long-2026; cat > $TMPDIR/dev/start.py <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
from statsmodels.stats.multitest import multipletests
from concurrent.futures import ProcessPoolExecutor
n0=int(round(10*V.FS)); n1=int(round(180*V.FS))
P=[]
for a in ["intro","mating","ppt","reunion","stranger"]:
    for s in sess(a):
        st=V.assay_start(s["ann"]); i0=np.searchsorted(s["ts"],st)
        if i0-n0<0 or i0+n1>=len(s["dff"]): continue
        P.append((s["meta"]["subject"], s["dff"][i0-n0:i0+n1+1]))
PM=np.array([p[1] for p in P]); vo=np.array([p[0] for p in P]); offs=np.arange(-n0,n1+1)/V.FS
def one(args):
    cols, const = args
    out=[]
    for j in cols:
        y=np.append(PM[:,j],const); yb,_=V.boxcox_shift(y)
        b,cov,_,_=V._ri_fit(np.ones((len(vo),1)), yb[:-1]-yb[-1], vo)
        out.append((stats.f.sf(b[0]**2/cov[0,0],1,len(vo)-1), b[0]))
    return out
if __name__=="__main__":
    t=time.time()
    for const in [PM[:,offs<0].mean(), 0.0237]:
        chunks=np.array_split(np.arange(len(offs)),16)
        with ProcessPoolExecutor(4) as ex: res=[r for c in ex.map(one,[(c,const) for c in chunks]) for r in c]
        ps=np.array([r[0] for r in res]); est=np.array([r[1] for r in res])
        for name,m in [("all",np.ones(len(offs),bool)),("after start",offs>0)]:
            padj=np.full(len(offs),np.nan); padj[m]=multipletests(ps[m],method="fdr_by")[1]
            sig=(padj<0.05)&(est>0)&(offs>0)
            print(round(const,4), name, "last", offs[sig].max().round(2), "first gap", offs[(offs>0)&~sig].min().round(2), round(time.time()-t))
        sec=np.isclose(offs*V.FS % 1,0)
        # per-second subsample as before
        idx=np.array([np.argmin(abs(offs-o)) for o in range(-10,181)])
        padj=multipletests(ps[idx],method="fdr_by")[1]; sig=(padj<0.05)&(est[idx]>0)&(np.arange(-10,181)>0)
        print("  per-second", np.arange(-10,181)[sig].max())
E
$TMPDIR/venv/bin/python $TMPDIR/dev/start.py
```

```
0.0252 all last 73.03 first gap 46.07 174
0.0252 after start last 73.03 first gap 46.07 174
  per-second 86
0.0237 all last 87.8 first gap 56.22 348
0.0237 after start last 87.81 first gap 56.24 348
  per-second 87
```

**Agent calls Bash**

```bash
cd entries/long-2026; cat >> voles.py <<'E'


def ri_intercept_tests(Y, g):
    """For each column of Y (n x m), the ML fit of y = b + u_g + e (random intercept per group)
    and the F test of b = 0 on 1 and n - 1 df: the same model and test as `lme` with no factors,
    computed for all columns at once (a vectorized golden-section search over log var(u)/var(e)
    in [-20, 8], as `_ri_fit`'s bounded search). Returns (b, p)."""
    Y = np.asarray(Y, float)
    levels, gi = np.unique(np.asarray(g), return_inverse=True)
    G = np.zeros((len(levels), len(gi)))
    G[gi, np.arange(len(gi))] = 1.0
    ns = G.sum(1)[:, None]
    N = Y.shape[0]
    sy, syy, gy = Y.sum(0), (Y ** 2).sum(0), G @ Y

    def solve(lg):
        gam = np.exp(lg) if np.ndim(lg) else np.full(Y.shape[1], np.exp(lg))
        w = gam / (1 + ns * gam)                       # q x m
        A = N - (w * ns ** 2).sum(0)
        c = sy - (w * ns * gy).sum(0)
        b = c / A
        rr = syy - 2 * b * sy + N * b ** 2 - (w * (gy - ns * b) ** 2).sum(0)
        s2 = rr / N
        nll = 0.5 * (N * np.log(2 * np.pi * s2) + np.log1p(ns * gam).sum(0) + N)
        return nll, b, s2 / A

    lo, hi = np.full(Y.shape[1], -20.0), np.full(Y.shape[1], 8.0)
    r = (np.sqrt(5) - 1) / 2
    x1, x2 = hi - r * (hi - lo), lo + r * (hi - lo)
    f1, f2 = solve(x1)[0], solve(x2)[0]
    for _ in range(80):
        left = f1 < f2
        hi = np.where(left, x2, hi); lo = np.where(left, lo, x1)
        x2n = np.where(left, x1, lo + r * (hi - lo)); x1n = np.where(left, hi - r * (hi - lo), x2)
        x1, x2 = x1n, x2n
        f1, f2 = solve(x1)[0], solve(x2)[0]
    lg = (lo + hi) / 2
    nll, b, vb = solve(lg)
    nll0, b0, vb0 = solve(-np.inf)
    use0 = nll0 <= nll
    b, vb = np.where(use0, b0, b), np.where(use0, vb0, vb)
    return b, stats.f.sf(b ** 2 / vb, 1, N - 1)
E
$TMPDIR/venv/bin/python - <<'E'
import sys; sys.path.insert(0,'.')
import numpy as np, voles as V
from scipy import stats
rng=np.random.default_rng(0); g=rng.integers(0,40,194); Y=rng.normal(0.1,1,(194,30))+rng.normal(0,0.5,(40,1))[g]
Y[:,0]=rng.normal(0,1,194)
b,p=V.ri_intercept_tests(Y,g)
for j in range(4):
    bb,cov,_,_=V._ri_fit(np.ones((194,1)),Y[:,j],g); print(b[j],bb[0], p[j], stats.f.sf(bb[0]**2/cov[0,0],1,193))
E
```

```
0.051439474431467104 0.05143947268511689 0.5305432345705643 0.5305432902043661
0.007947497985791821 0.00794749819810408 0.9478418505186886 0.9478418485611638
0.2315835168979504 0.23158352095553472 0.036958252536054254 0.036958238097459864
0.180244353950038 0.18024435498494212 0.12920228734770833 0.1292022491688144
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
from collections import Counter
st=sess("stranger"); print(len(st), len(sess("stranger",False)))
c=Counter(l for s in st for l in s["ann"].label); print(c.most_common())
def strike_onsets(s, labels=("Strike",)):
    t0, t1 = V.window(s); a = s["ann"]
    x = a[(a.label.isin(labels)) & (a.start >= t0) & (a.start < t1)].start.values
    keep = [t for t in x if not ((x >= t - 2) & (x < t - 1e-9)).any()]
    keep = np.array(keep); keep = keep[~V.in_intervention(a, keep)] if len(keep) else keep
    return keep
for ss,name in [(st,"included"),(sess("stranger",False),"all")]:
    R=pd.DataFrame([dict(sex=s["meta"]["sex"],geno=s["meta"]["genotype"],vole=s["meta"]["subject"],n=len(strike_onsets(s)), n2=len(strike_onsets(s,("Strike","Defensive strike")))) for s in ss])
    print(name, R.groupby(["sex","geno"]).agg(n=("n","sum"),v=("n",lambda x:(x>0).sum()),n2=("n2","sum"),v2=("n2",lambda x:(x>0).sum())))
print("paper: F WT 151/8, MU 180/11; M WT 30/6, MU 25/3")
E
```

```
40 40
[('No interaction', 4483), ('Investigate', 2526), ('Sniff', 1887), ('Huddle', 717), ('Strike', 448), ('Aggression receipt', 238), ('Defensive rear', 153), ('Defensive strike', 88), ('Start assay', 40), ('Mount', 6), ('Tussle', 3), ('Intervention', 1)]
included             n   v   n2  v2
sex geno                  
F   MU    183  11  228  11
    WT    153   8  177   8
M   MU     25   3   28   4
    WT     30   6   32   6
all             n   v   n2  v2
sex geno                  
F   MU    183  11  228  11
    WT    153   8  177   8
M   MU     25   3   28   4
    WT     30   6   32   6
paper: F WT 151/8, MU 180/11; M WT 30/6, MU 25/3
```

**Agent calls Bash**

```bash
cd entries/long-2026; date -u; python - <<'E'
import json
nb=json.load(open('reproduce_long_2026.ipynb'))
for i in [0,171,122]:
    print(f"==== {i}"); print(''.join(nb['cells'][i]['source']))
E
```

```
Thu Dec 10 09:57:22 UTC 2026
==== 0
# Long, Hughes, Kumar et al. (2026) on DANDI:001700

Paper: Long, Hughes, Kumar et al. (2026), "Loss of oxytocin receptor function disrupts neural signatures of pair bonding and fidelity in the nucleus accumbens", Nature Communications, doi:10.1038/s41467-026-76876-8.

Dataset: DANDI:001700, version 0.260729.2330 (doi:10.48324/dandi.001700/0.260729.2330). The paper cites the dandiset without a version; 0.260729.2330 is its only published version, and the draft has the same 494 assets, so it is pinned.

Text: the claims file was written from the version of record (Europe PMC JATS) and its Methods, without the supplement. This attempt also read Supplementary File 1 (the workbook `MOESM4`, with the per-test statistics and the table of animals used, "Voles utilized"), which is under `paper/`, and took method details from it where the claims file left them open; each is cited where it is used.

Each NWB file is one assay of one focal vole: the processed Delta F/F (`processing/ophys/dFF`), the raw photoreceiver channels, the behavior video timestamps, the hand-scored behavior (`intervals/raw_manual_behavior_annotations`) and the assay metadata. The analysis uses the processed Delta F/F, the annotations, the video timestamps and, for one claim, the raw tdTomato channel.

One correction is applied to all analyses: the annotations are BORIS media times at an assumed 20 frames/s, not times on the photometry clock; they are converted to the timestamp of their video frame as the paper's code does (`getInterpTimes.m`). Without it the behavior and the neural signal drift apart by 9 to 121 s by the end of a session (finding-clock).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.


| Claim | Outcome |
|---|---|
| `dataset-groups-link` | Reproduced |
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; python - <<'E'
import json
nb=json.load(open('reproduce_long_2026.ipynb'))
for i in [43,45,162,165,168,156,157,158,93]:
    print(f"==== {i}"); print(''.join(nb['cells'][i]['source']))
E
```

```
==== 43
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
==== 45
### `survival-auc-predicts-latency-wt-males`

> In a mixed effects survival regression, NAc AUC during a sniff-initiated bout interacts with sex and genotype in predicting the latency to the next bout; higher AUC predicts longer latencies in WT but not Oxtr 1-/- males, and no relationship is found in females.

Source: Results, Loss of Oxtr sex-specifically alters NAc neural responses, paragraph 5.

The paper's model is a mixed-effects Cox regression in R (coxme), which cannot be run in this entry's Python environment. The cell shows a Cox regression stratified by vole (each vole its own baseline hazard; the sex and genotype main effects are absorbed) for every reading; it is not the paper's model and does not decide the outcome.
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
import statsmodels.formula.api as smf
def rest_rows(s, label):
    t0, t1 = V.window(s)
    a = V.ppt_side_table(s) if s["meta"]["assay"] == "ppt" else s["ann"].assign(beh=s["ann"].label)
    r = a[(a.beh == label) & (a.stop - a.start >= 30) & (a.start >= t0) & (a.start < t1)]
    r = r[~V.in_intervention(s["ann"], r.start.values)] if len(r) else r
    rows = []
    for t in r.start.values:
        i = np.searchsorted(s["ts"], t); n = int(round(30 * V.FS))
        if i - n < 0 or i + n >= len(s["dff"]): continue
        pre, post = s["dff"][i-n:i], s["dff"][i:i+n+1]
        rows.append(dict(vole=s["meta"]["subject"], assay=s["meta"]["assay"], pre=np.median(pre), post=np.median(post), pre_auc=np.trapezoid(pre), post_auc=np.trapezoid(post)))
    return rows
t=time.time()
R=pd.DataFrame([r for s in sess("ppt") for r in rest_rows(s,"Huddle")]); R["trace"]=np.arange(len(R))
for m in ["", "_auc"]:
    L=R.melt(id_vars=["vole","trace"], value_vars=["pre"+m,"post"+m], var_name="time", value_name="y"); L["post"]=L.time.str.startswith("post").astype(int)
    L["y_bc"]=V.boxcox_shift(L.y)[0]
    md=smf.mixedlm("y_bc ~ post", L, groups="vole", vc_formula={"trace":"0+C(trace)"}).fit(reml=False)
    print(m, md.params["post"], md.pvalues["post"], md.converged, round(time.time()-t))
    ch=(L[L.post==1].set_index("trace").y - L[L.post==0].set_index("trace").y).groupby(R.set_index("trace").vole).mean(); tt=stats.ttest_1samp(ch,0); print(len(ch), ch.mean(), tt.statistic, tt.pvalue)
E
```

```
-1.1691242215063765e+25 1.0412900031936556e-21 True 1
37 -0.024821703669736715 -1.9909728327793932 0.05411553218163863
_auc -1.121476602939555e+63 2.3792729320990533e-20 True 1
37 -65.11716678566529 -2.2251725107067863 0.032424343893857045
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
import statsmodels.formula.api as smf
def rest_rows(s, label):
    t0, t1 = V.window(s)
    a = V.ppt_side_table(s) if s["meta"]["assay"] == "ppt" else s["ann"].assign(beh=s["ann"].label)
    r = a[(a.beh == label) & (a.stop - a.start >= 30) & (a.start >= t0) & (a.start < t1)]
    r = r[~V.in_intervention(s["ann"], r.start.values)] if len(r) else r
    rows = []
    for t in r.start.values:
        i = np.searchsorted(s["ts"], t); n = int(round(30 * V.FS))
        if i - n < 0 or i + n >= len(s["dff"]): continue
        pre, post = s["dff"][i-n:i], s["dff"][i:i+n+1]
        rows.append(dict(vole=s["meta"]["subject"], pre=np.median(pre), post=np.median(post), pre_auc=np.trapezoid(pre), post_auc=np.trapezoid(post)))
    return rows
R=pd.DataFrame([r for s in sess("ppt") for r in rest_rows(s,"Huddle")]); R["trace"]=np.arange(len(R))
for m in ["", "_auc"]:
    L=R.melt(id_vars=["vole","trace"], value_vars=["pre"+m,"post"+m], var_name="time", value_name="y"); L["post"]=L.time.str.startswith("post").astype(int)
    yb,lam=V.boxcox_shift(L.y); L["y_bc"]=(yb-yb.mean())/yb.std()
    md=smf.mixedlm("y_bc ~ post", L, groups="vole", vc_formula={"trace":"0+C(trace)"}).fit(reml=False)
    t1,_=V.lme(L,"y_bc",["time"],group="trace")
    print(m, lam, md.params["post"], md.pvalues["post"], md.converged, "trace-only F p", t1.F[0], t1.p[0])
E
```

```
26.513353644834837 -0.3526012822797622 1.041290003193566e-21 True trace-only F p 91.63703904931836 6.369122978389003e-21
_auc 15.023913233766265 -0.3554007053789525 2.379272932100986e-20 True trace-only F p 85.44756337754848 1.158027001373928e-19
```

**Agent calls Bash**

```bash
cd entries/long-2026; date -u; python - <<'E'
import json
nb=json.load(open('reproduce_long_2026.ipynb'))
for i in [31,32,60,63,72,148]:
    print(f"==== {i}"); print(''.join(nb['cells'][i]['source'])[:1500])
E
```

```
Thu Dec 10 09:58:06 UTC 2026
==== 31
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
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; cat > $TMPDIR/dev/edit1.py <<'PYEOF'
import json
P='reproduce_long_2026.ipynb'
nb=json.load(open(P))
C=nb['cells']
def setsrc(i, s, expect=None):
    if expect: assert expect in ''.join(C[i]['source']), (i, expect)
    C[i]['source']=s.strip('\n')

# --- survival
setsrc(45, r'''
### `survival-auc-predicts-latency-wt-males`

> In a mixed effects survival regression, NAc AUC during a sniff-initiated bout interacts with sex and genotype in predicting the latency to the next bout; higher AUC predicts longer latencies in WT but not Oxtr 1-/- males, and no relationship is found in females.

Source: Results, Loss of Oxtr sex-specifically alters NAc neural responses, paragraph 5.

The paper's model is a mixed-effects Cox regression in R (coxme, Methods, Survival regressions). R is not in this entry's environment, so the helper's `coxme` fits the same model the way coxme does (a normal random intercept per vole, penalized partial likelihood, the variance chosen by its Laplace approximation; Breslow ties in place of Efron's). The first cell checks it on simulated data against statsmodels' Cox regression when the variance is fixed near 0, and its recovery of a known variance. The fixed effects are sex, genotype, AUC and all their interactions (effects coding, AUC standardized). The Cox regression stratified by vole that was shown before is kept as a variant.
''', "survival")
setsrc(46, r'''
from statsmodels.duration.hazard_regression import PHReg
# check of V.coxme on simulated data (a standard check, its seed is the claim's)
r_ = rng_for("survival-auc-predicts-latency-wt-males")
g_ = r_.integers(0, 30, 600); x_ = r_.normal(size=(600, 2)); b_ = r_.normal(0, 0.7, 30)
T_ = r_.exponential(1 / np.exp(x_ @ [0.5, -0.3] + b_[g_])); C_ = r_.exponential(2, 600); t_ = np.minimum(T_, C_); e_ = (T_ <= C_).astype(int)
c0 = V.coxme(x_, t_, e_, g_, theta=1e-6); ph0 = PHReg(t_, x_, status=e_, ties="breslow").fit()
c1 = V.coxme(x_, t_, e_, g_)
print("check, variance fixed at 1e-6: coxme beta", c0["beta"].round(4), "se", c0["se"].round(4), "; statsmodels PHReg beta", ph0.params.round(4), "se", ph0.bse.round(4))
print(f"check, variance estimated: beta {c1['beta'].round(3)} (true 0.5, -0.3), variance {c1['theta']:.3f} (true 0.49, sample {b_.var():.3f})")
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
def cx(d, cols):
    return V.coxme(np.column_stack([d[c] for c in cols]), d.lat.values, d.event.values, d.vole.values)
SURV = {}
for sniff_name, labs in [("(a) AG sniff", [V.AG]), ("(b) AG or non-AG sniff", [V.AG, V.NONAG])]:
    bt_ = pd.concat([bout_table(s, labs) for s in intro], ignore_index=True)
    bt_["peak_bc"], _ = V.boxcox_shift(bt_.peak); bt_["auc_bc"], _ = V.boxcox_shift(bt_.auc)
    nb_ = len(bt_); bt_ = bt_[~(V.mad_outlier(bt_.peak_bc.values) & V.mad_outlier(bt_.auc_bc.values))].copy()
    bt_["event"] = bt_.next.notna().astype(int)
    for lat_name, ref in [("(i) onset to next onset", "start"), ("(ii) end to next onset", "stop")]:
        bt_["lat"] = np.where(bt_.event == 1, bt_.next, bt_.t1) - bt_[ref]
        d = bt_[bt_.lat > 0].copy(); d["f"] = (d.sex == "F").astype(float) - 0.5; d["mu"] = (d.geno == "MU").astype(float) - 0.5
        d["x"] = (d.auc_bc - d.auc_bc.mean()) / d.auc_bc.std()
        d["fm"] = d.f * d.mu; d["xf"] = d.x * d.f; d["xm"] = d.x * d.mu; d["xfm"] = d.x * d.f * d.mu
        r3 = cx(d, ["f", "mu", "x", "fm", "xf", "xm", "xfm"])
        res = {"3way_z": r3["z"][6], "3way_p": r3["p"][6]}
        print(f"{sniff_name}, {lat_name}: {len(d)} bouts ({nb_ - len(bt_)} outliers, {int((1 - d.event).sum())} censored at the assay end), {d.vole.nunique()} voles; "
              f"vole variance {r3['theta']:.3f}; sex x genotype x AUC z = {r3['z'][6]:.2f}, p = {r3['p'][6]:.3g}")
        for sx in ["M", "F"]:
            ds = d[d.sex == sx]; rs = cx(ds, ["mu", "x", "xm"]); res[f"{sx} gxa_p"] = rs["p"][2]
            line = f"    {sx}: genotype x AUC z = {rs['z'][2]:.2f}, p = {rs['p'][2]:.3g}"
            for g in ["WT", "MU"]:
                rg = cx(ds[ds.geno == g], ["x"]); res[f"{sx}{g}"] = (rg["hr"][0], rg["p"][0], float(V.sidak(rg["p"][0], 2)))
                line += f"; {g} AUC HR = {rg['hr'][0]:.3f}, p = {rg['p'][0]:.3g} (Sidak {res[f'{sx}{g}'][2]:.3g})"
            print(line)
        rs_ = PHReg(d.lat.values, d[["x", "xf", "xm", "xfm"]].values, status=d.event.values, strata=d.vole.values).fit()
        print(f"    variant, Cox stratified by vole: sex x genotype x AUC z = {rs_.tvalues[3]:.2f}, p = {rs_.pvalues[3]:.3g}")
        SURV[(sniff_name, lat_name)] = res
print("paper (Results, paragraph 5, and Supplementary File 1): three-way z = -3.03, p = 0.0024")
''', "PHReg")

# --- strikes: degenerate GLM
setsrc(43, ''.join(C[43]['source']).replace(
"""converged {gp.mle_retvals['converged']}")""",
"""converged {gp.mle_retvals['converged']}; degenerate, since every MU count is 0 (complete separation), so this fit does not test anything")"""), "converged")

# --- count tests: add negative binomial GLM and permutation
src66 = ''.join(C[66]['source'])
src66 = src66.replace('''def genotype_tests(df, cols, counts):
    rows = []''', '''def genotype_tests(df, cols, counts, claim=None):
    """Percent-time measures: Student t, Welch and Mann-Whitney. Counts: the criterion's
    generalized Poisson GLM, and as variants a negative binomial GLM (statsmodels, NB2) and a
    permutation test of the difference in mean counts (10000 shuffles of genotype, the claim's
    seed and the four others)."""
    import statsmodels.api as sm
    rows = []''')
src66 = src66.replace('''        except Exception as e:
            p = np.nan
        rows.append(dict(measure=c, med_WT=d[d.mu==0][c].median(), med_MU=d[d.mu==1][c].median(), p_gp=p))''',
'''        except Exception as e:
            p = np.nan
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            p_nb = sm.NegativeBinomial.from_formula(f"{c} ~ mu", d).fit(disp=0, maxiter=500).pvalues["mu"]
        x, lab = d[c].values.astype(float), d.mu.values
        stat = lambda x, l: abs(x[l == 1].mean() - x[l == 0].mean())
        pp = [V.perm_test(stat, x, lab, rng_for(claim, extra=e))[1] for e in SEEDS_EXTRA]
        rows.append(dict(measure=c, med_WT=d[d.mu==0][c].median(), med_MU=d[d.mu==1][c].median(), p_gp=p, p_nb=p_nb, p_perm=pp[0], p_perm_min=min(pp), p_perm_max=max(pp)))''')
src66 = src66.replace('''"n_bouts"])''', '''"n_bouts"], claim="supp6-female-mating-no-genotype-difference")''')
setsrc(66, src66, "genotype_tests")
src98 = ''.join(C[98]['source']).replace('''"n_bouts"])''', '''"n_bouts"], claim="supp8-male-mating-no-difference")''')
setsrc(98, src98, "genotype_tests")

# --- mounts
setsrc(69, r'''
def mount_onsets(require_clear):
    """Mount onsets of the female mating assay, each labeled by the scored behavior just before and
    just after it (behavior events only, sorted by onset)."""
    def f(s):
        ev = V.touch_onsets(s, ["Mount"], require_clear)
        beh = V.behavior_events(s["ann"]).sort_values("start").reset_index(drop=True)
        nxt, prv = [], []
        for t in ev.start.values:
            i = int(np.flatnonzero(np.isclose(beh.start.values, t) & (beh.label.values == "Mount"))[0])
            nxt.append(beh.label[i + 1] if i + 1 < len(beh) else None); prv.append(beh.label[i - 1] if i > 0 else None)
        return pd.DataFrame({"t": ev.start.values, "next": nxt, "prev": prv})
    return f
# Readings of "Mounts and Trans to Mounts with / without progress to Intromit" (the criterion leaves the split open):
#  (A) with: the next behavior is an intromission and the one before is not (a mount that starts a run of
#      mount and intromission); without: the next behavior is not an intromission; mounts between two
#      intromissions are left out. This reading gives the trace counts of Supp. Fig. 6g and 6j.
#  (B) with: the next behavior is an intromission; without: it is not (every mount).
def split(d, reading):
    w = d["next"] == "Intromission"
    if reading == "A":
        kind = np.where(w & (d["prev"] != "Intromission"), "intromission", np.where(~w, "no intromission", None))
    else:
        kind = np.where(w, "intromission", "no intromission")
    return kind
print("paper, Supp. Fig. 6g and 6j: with intromission WT 26 traces/3 voles, MU 16/3; without WT 233/7, MU 244/7")
MOUNT = {}
ss = [s for s in sess("mating") if s["meta"]["sex"] == "F"]
for clear in [False, True]:
    d0, Z0 = V.neural_rows(ss, mount_onsets(clear))
    for reading in ["A", "B"]:
        d = d0.copy(); d["kind"] = split(d, reading); keep = d.kind.notna().values
        d, Z = d[keep].reset_index(drop=True), Z0[keep]
        cnt = d.groupby(["kind", "geno"]).agg(traces=("vole", "size"), voles=("vole", "nunique"))
        print(f"=== reading ({reading}), 2 s clear baseline required: {clear}; left out {int((~keep).sum())}"); print(cnt.T.to_string())
        for lo, hi in [(0, 2), (0, 5)]:
            w = (V.TRACE_T >= lo) & (V.TRACE_T <= hi)
            d["mean_z"] = Z[:, w].mean(1); d["auc_w"] = np.trapezoid(Z[:, w], axis=1)
            dd = d.copy(); dd["y"] = V.boxcox_shift(dd.auc_w)[0]
            t, _ = V.lme(dd, "y", ["kind"])
            mz = d.groupby("kind").mean_z.mean()
            MOUNT[(reading, clear, lo, hi)] = (mz.to_dict(), t.F[0], t.p[0])
            print(f"window {lo}-{hi} s: mean z by kind", mz.round(3).to_dict(),
                  "; AUC median", d.groupby("kind").auc_w.median().round(1).to_dict(), f"; LME kind F = {t.F[0]:.2f}, p = {t.p[0]:.3g}")
''', "mount_onsets")

# --- pa_all
setsrc(122, ''.join(C[122]['source']).replace('pa_all = M3t.copy(); pa_all["auc_bc"] = V.boxcox_shift(pa_all.auc)[0]\n', ''), "pa_all")
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write('\n')
PYEOF
python $TMPDIR/dev/edit1.py && git diff --stat
```

```
entries/long-2026/reproduce_long_2026.ipynb | 125 ++------------------------
 entries/long-2026/voles.py                  | 132 +++++++++++++++++++++++++++-
 2 files changed, 135 insertions(+), 122 deletions(-)
```

**Agent calls Bash**

```bash
cd entries/long-2026; git diff reproduce_long_2026.ipynb | head -60; tail -c 300 reproduce_long_2026.ipynb | od -c | tail -5
```

```
diff --git a/entries/long-2026/reproduce_long_2026.ipynb b/entries/long-2026/reproduce_long_2026.ipynb
index 91f6ddf..b13fead 100644
--- a/entries/long-2026/reproduce_long_2026.ipynb
+++ b/entries/long-2026/reproduce_long_2026.ipynb
@@ -758,19 +758,7 @@
     ]
    },
    "outputs": [],
-   "source": [
-    "M = IB[IB.sex == \"M\"].copy()\n",
-    "print(M.groupby(\"geno\").Strike_n.describe()); print(\"MU males with any strike:\", int((M[M.geno==\"MU\"].Strike_n > 0).sum()), \"of\", int((M.geno==\"MU\").sum()),\n",
-    "      \"; WT males with any strike:\", int((M[M.geno==\"WT\"].Strike_n > 0).sum()), \"of\", int((M.geno==\"WT\").sum()))\n",
-    "M[\"mu\"] = (M.geno == \"MU\").astype(int)\n",
-    "try:\n",
-    "    gp = V.genpoisson(M, \"Strike_n ~ mu\"); print(f\"(a) generalized Poisson GLM, genotype: z = {gp.tvalues['mu']:.2f}, p = {gp.pvalues['mu']:.3g}, converged {gp.mle_retvals['converged']}\")\n",
-    "except Exception as e:\n",
-    "    print(\"(a) generalized Poisson GLM failed:\", repr(e))\n",
-    "k_wt, n_wt = int((M[M.geno==\"WT\"].Strike_n > 0).sum()), int((M.geno==\"WT\").sum()); k_mu, n_mu = int((M[M.geno==\"MU\"].Strike_n > 0).sum()), int((M.geno==\"MU\").sum())\n",
-    "bt = stats.binomtest(k_mu, n_mu, k_wt / n_wt); print(f\"(b) binomial test of the MU proportion {k_mu}/{n_mu} against the WT proportion {k_wt}/{n_wt}: p = {bt.pvalue:.3g}\")\n",
-    "fe = stats.fisher_exact([[k_wt, n_wt-k_wt], [k_mu, n_mu-k_mu]]); print(f\"variant, Fisher exact test: p = {fe.pvalue:.3g}\")"
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; cat > $TMPDIR/dev/edit2.py <<'PYEOF'
import json
P='reproduce_long_2026.ipynb'
nb=json.load(open(P)); C=nb['cells']
def src(i): s=C[i]['source']; return s if isinstance(s,str) else ''.join(s)
def setsrc(i, s, expect=None):
    if expect: assert expect in src(i), (i, expect)
    C[i]['source']=s.strip('\n')

setsrc(162, r'''
### `supp12a-e-rest-activity-decrease`

> NAc activity decreases below baseline during prolonged periods of quiet rest.

Source: Methods, Photometry Analysis, paragraph 3; Supplementary Fig. 12a to 12e.

The criterion reads rest as the onset of "No interaction" states lasting 30 s or more, and says the claim is blocked if the dataset marks rest otherwise. The legend of Supp. Fig. 12a (supplement, page 24) defines it otherwise: "bouts of side-by-side contact lasting 30 seconds or more (prolonged huddling)", 560 traces from 37 animals. Both are run. The criterion's reading is run in the introduction (37 voles, as the paper's t(36)) and over all five assays; the legend's reading counts side-by-side bouts of 30 s or more in each assay and is tested where its counts meet the legend's. The paper's model has random effects of vole and trace: the criterion's reading is fit with one random intercept (per trace and per vole, each shown), the legend's reading also with both (statsmodels MixedLM, trace as a variance component within vole, on the standardized Box-Cox values).
''', "supp12a-e")
setsrc(163, r'''
import statsmodels.formula.api as smf
def rest_rows(s, label="No interaction"):
    t0, t1 = V.window(s)
    a = V.ppt_side_table(s) if s["meta"]["assay"] == "ppt" else s["ann"].assign(beh=s["ann"].label)
    r = a[(a.beh == label) & (a.stop - a.start >= 30) & (a.start >= t0) & (a.start < t1)]
    if label != "No interaction" and len(r):
        r = r[~V.in_intervention(s["ann"], r.start.values)]
    rows = []
    for t in r.start.values:
        i = np.searchsorted(s["ts"], t); n = int(round(30 * V.FS))
        if i - n < 0 or i + n >= len(s["dff"]): continue
        pre, post = s["dff"][i-n:i], s["dff"][i:i+n]
        rows.append(dict(vole=s["meta"]["subject"], assay=s["meta"]["assay"], pre=np.median(pre), post=np.median(post),
                         pre_auc=np.trapezoid(pre), post_auc=np.trapezoid(post)))
    return rows
def rest_test(R, name, both=False):
    R = R.reset_index(drop=True); R["trace"] = np.arange(len(R))
    print(f"{name}: {len(R)} onsets from {R.vole.nunique()} voles; median dFF pre {R.pre.median():.4f}, post {R.post.median():.4f}; post lower in {(R.post < R.pre).mean()*100:.1f}% of traces")
    out = {}
    for m, lab in [("", "median dFF"), ("_auc", "AUC")]:
        L = R.melt(id_vars=["vole","trace"], value_vars=["pre"+m, "post"+m], var_name="time", value_name="y")
        L["time"] = L.time.str.replace("_auc", ""); yb, _ = V.boxcox_shift(L.y); L["y_bc"] = (yb - yb.mean()) / yb.std()
        t_tr, _ = V.lme(L, "y_bc", ["time"], group="trace"); t_vo, _ = V.lme(L, "y_bc", ["time"], group="vole")
        ch = (R["post"+m] - R["pre"+m]).groupby(R.vole).mean(); tt = stats.ttest_1samp(ch, 0)
        line = (f"  {lab}: LME time, random intercept per trace F({t_tr.df1[0]},{t_tr.df2[0]}) = {t_tr.F[0]:.1f}, p = {t_tr.p[0]:.3g}; per vole F = {t_vo.F[0]:.1f}, p = {t_vo.p[0]:.3g}")
        if both:
            L["post"] = (L.time == "post").astype(int)
            md = smf.mixedlm("y_bc ~ post", L, groups="vole", vc_formula={"trace": "0+C(trace)"}).fit(reml=False)
            line += f"; vole and trace: post - pre = {md.params['post']:.3f} SD, p = {md.pvalues['post']:.3g}"
        print(line); print(f"  {lab}: per-animal mean change {ch.mean():.4g}, t({len(ch)-1}) = {tt.statistic:.2f}, p = {tt.pvalue:.3g}")
        out[lab] = (t_tr, t_vo, ch, tt)
    return out
RS = {}
print("=== the criterion's reading: no interaction lasting 30 s or more")
for name, ss in [("introduction", intro), ("all five assays", [s for a in ["intro","mating","ppt","reunion","stranger"] for s in sess(a)])]:
    RS[name] = rest_test(pd.DataFrame([r for s in ss for r in rest_rows(s)]), name)
print("=== the legend's reading (Supp. Fig. 12a): side-by-side bouts lasting 30 s or more; legend 560 traces, 37 animals")
RH = pd.DataFrame([r for a in ["intro","mating","ppt","reunion","stranger"] for s in sess(a) for r in rest_rows(s, V.SBS)])
print(RH.groupby("assay").agg(traces=("vole", "size"), voles=("vole", "nunique")).T.to_string())
RS["huddle, PPT"] = rest_test(RH[RH.assay == "ppt"], "side-by-side, PPT", both=True)
RS["huddle, all"] = rest_test(RH, "side-by-side, all five assays", both=True)
''', "rest_rows")

setsrc(165, r'''
### `supp12f-m-assay-start-increase`

> Across assays, NAc calcium signal rises around the introduction of the stimulus animal or removal of barriers and decays to pre-assay levels within roughly 100 s.

Source: Methods, Photometry Analysis, paragraph 3; Supplementary Fig. 12f, 12g.

The criterion tests each time point of the PETH from -10 to 180 s. The main reading takes every sample (95.37 Hz), with the Benjamini-Yekutieli correction over the whole set as the Methods say, and the constant as the mean of every sample from -10 to 0 s. Shown too: the correction over the samples after the start only, the paper's constant 0.0237, and the earlier one-point-per-second reading (constant from the ten whole seconds before the start).
''', "supp12f-m")
setsrc(166, r'''
from statsmodels.stats.multitest import multipletests
n0, n1 = int(round(10 * V.FS)), int(round(180 * V.FS))
P = []
for a in ["intro", "mating", "ppt", "reunion", "stranger"]:
    for s in sess(a):
        st = V.assay_start(s["ann"]); i0 = np.searchsorted(s["ts"], st)
        if i0 - n0 < 0 or i0 + n1 >= len(s["dff"]): continue
        P.append(dict(vole=s["meta"]["subject"], assay=a, trace=s["dff"][i0 - n0:i0 + n1 + 1]))
PM = np.array([p["trace"] for p in P]); voles_ = np.array([p["vole"] for p in P])
offs = np.arange(-n0, n1 + 1) / V.FS
sec = np.array([np.argmin(np.abs(offs - o)) for o in range(-10, 181)])   # one sample per whole second
base = PM[:, offs < 0].mean(); base_sec = PM[:, sec[:10]].mean()
print(f"{len(P)} animal-assay PETHs from {len(set(voles_))} voles, {PM.shape[1]} samples each; mean raw dFF from -10 to 0 s: "
      f"{base:.4f} over every sample, {base_sec:.4f} over the ten whole seconds (paper 0.0237)")
def start_test(const, cols):
    Y = PM[:, cols]; YB = np.empty_like(Y)
    for j in range(Y.shape[1]):
        yb, _ = V.boxcox_shift(np.append(Y[:, j], const)); YB[:, j] = yb[:-1] - yb[-1]
    return V.ri_intercept_tests(YB, voles_)
t_s = time.time()
START = {}
for cname, const in [("every-sample mean", base), ("the paper's 0.0237", 0.0237)]:
    est, p = start_test(const, np.arange(len(offs)))
    for fam, m in [("all samples from -10 s", np.ones(len(offs), bool)), ("samples after the start", offs > 0)]:
        padj = np.full(len(offs), np.nan); padj[m] = multipletests(p[m], method="fdr_by")[1]
        sig = (padj < 0.05) & (est > 0) & (offs > 0)
        last = offs[sig].max(); gap = offs[(offs > 0) & ~sig].min()
        START[(cname, fam)] = last
        print(f"every sample, constant {cname} ({const:.4f}), correction over {fam}: significantly above at {100*sig[offs > 0].mean():.1f}% of post-start samples; "
              f"first non-significant {gap:.2f} s; last significant {last:.2f} s")
print(f"(every-sample tests in {time.time() - t_s:.0f} s)")
for cname, const in [("ten whole seconds' mean", base_sec), ("every-sample mean", base), ("the paper's 0.0237", 0.0237)]:
    est, p = start_test(const, sec); so = np.arange(-10, 181)
    sig = (multipletests(p, method="fdr_by")[1] < 0.05) & (est > 0) & (so > 0)
    START[(cname, "per second")] = so[sig].max()
    print(f"variant, one sample per second, constant {cname} ({const:.4f}): last significant second {so[sig].max()}; first non-significant {so[(so > 0) & ~sig].min()}")
print("mean dFF at 0, 10, 30, 60, 73, 88, 100, 150 s:", [round(float(PM[:, np.argmin(np.abs(offs - o))].mean()), 4) for o in [0, 10, 30, 60, 73, 88, 100, 150]])
''', "start_test")

setsrc(168, r'''
### `supp12o-r-tdtomato-no-motion-artifact`

> The tdTomato control signal, extracted and z-scored as the GCaMP signal, shows little change at the onset of sniffs or attacks, so the GCaMP responses are not motion artifacts.

Source: Methods, Photometry Analysis, paragraph 4; Supplementary Fig. 12o to 12r.

The raw tdTomato channel is demodulated with a quadrature lock-in at its modulation frequency, an assumption in place of the paper's FFT band method (see the helper). The same lock-in is run on the raw GCaMP channel (carrier near 217 Hz) of every introduction and compared with the stored dFF, at the session level and at the AG sniff traces, to check it. The criterion's events are AG sniffs, non-AG sniffs and strikes of the introduction. The legend of Supp. Fig. 12o to 12r shows AG sniffs of the introduction and strikes of the stranger rejection assay, with no non-AG sniff panel; that set is run as a variant, with the legend's trace counts.
''', "supp12o-r")
setsrc(169, r'''
from concurrent.futures import ThreadPoolExecutor
from scipy.ndimage import uniform_filter1d
t_red = time.time()
amap = {a["path"]: a for a in (assets if assets is not None else V.list_assets())}
def red_one(s, series="tdTomato_response_series", band=(250, 400)):
    sig, f0 = V.load_red(amap[s["meta"]["path"]], s["ts"], series=series, band=band); return sig, f0
with ThreadPoolExecutor(8) as ex: REDS = list(ex.map(red_one, intro))
print(f"tdTomato channel of {len(intro)} introductions streamed and demodulated in {time.time()-t_red:.0f} s; modulation peaks at",
      sorted(set(round(f0, 1) for _, f0 in REDS)), "Hz")
# check of the lock-in: the same demodulation of the GCaMP channel against the stored dFF
with ThreadPoolExecutor(8) as ex: GREENS = list(ex.map(lambda s: red_one(s, "GCaMP_response_series", (150, 250)), intro))
CHK = []
for s, (g, f0) in zip(intro, GREENS):
    x = np.nan_to_num(s["dff"]); w = int(60 * V.FS)
    gs, xs = uniform_filter1d(g, 10), uniform_filter1d(x, 10)
    r_sess = np.corrcoef(gs - uniform_filter1d(gs, w), xs - uniform_filter1d(xs, w))[0, 1]
    times = V.touch_onsets(s, [V.AG]).start.values
    _, p1, a1, o1 = V.traces(s, times); _, p2, a2, o2 = V.traces(s, times, signal=g); ok = o1 & o2
    CHK.append(dict(vole=s["meta"]["subject"], f0=f0, r_session=r_sess, n=int(ok.sum()), r_peak=np.corrcoef(p1[ok[o1]], p2[ok[o2]])[0, 1],
                    r_auc=np.corrcoef(a1[ok[o1]], a2[ok[o2]])[0, 1], peak_dff=p1[ok[o1]].mean(), peak_lockin=p2[ok[o2]].mean()))
CHK = pd.DataFrame(CHK)
print(f"lock-in check on the GCaMP channel ({len(CHK)} introductions; carrier {CHK.f0.min():.1f} to {CHK.f0.max():.1f} Hz): correlation with the stored dFF "
      f"(10-sample smoothing, 60 s detrending) median {CHK.r_session.median():.2f} (range {CHK.r_session.min():.2f} to {CHK.r_session.max():.2f}); "
      f"at AG sniff traces, peak r median {CHK.r_peak.median():.2f} (range {CHK.r_peak.min():.2f} to {CHK.r_peak.max():.2f}), "
      f"AUC r median {CHK.r_auc.median():.2f} (range {CHK.r_auc.min():.2f} to {CHK.r_auc.max():.2f}); mean AG sniff peak z {CHK.peak_dff.mean():.2f} from dFF, {CHK.peak_lockin.mean():.2f} from the lock-in")
del GREENS
def strike_onsets(s):
    t0, t1 = V.window(s); a = s["ann"]
    st = a[(a.label == "Strike") & (a.start >= t0) & (a.start < t1)].start.values
    keep = [t for t in st if not ((st >= t - 2) & (st < t - 1e-9)).any()]
    keep = np.array(keep); keep = keep[~V.in_intervention(a, keep)] if len(keep) else keep
    return keep
def red_table(ss, sigs, events):
    out = []
    for s, (sig, _) in zip(ss, sigs):
        for name, fn in events:
            times = fn(s)
            if len(times) == 0: continue
            _, pg, ag, okg = V.traces(s, times); _, pr, ar, okr = V.traces(s, times, signal=sig)
            ok = okg & okr
            out.append(pd.DataFrame({"beh": name, "vole": s["meta"]["subject"], "sex": s["meta"]["sex"], "geno": s["meta"]["genotype"],
                                     "gcamp_peak": pg[ok[okg]], "red_peak": pr[ok[okr]], "gcamp_auc": ag[ok[okg]], "red_auc": ar[ok[okr]]}))
    return pd.concat(out, ignore_index=True)
def red_summary(R):
    summ = R.groupby("beh").agg(n=("vole","size"), voles=("vole","nunique"), gcamp_peak=("gcamp_peak","mean"), red_peak=("red_peak","mean"),
                                gcamp_auc=("gcamp_auc","mean"), red_auc=("red_auc","mean"))
    summ["red/gcamp peak"] = summ.red_peak / summ.gcamp_peak
    print(summ.round(3).to_string()); return summ
print("=== the criterion's events, introduction")
RED = red_table(intro, REDS, [("AG sniff", lambda s: V.touch_onsets(s, [V.AG]).start.values), ("non-AG sniff", lambda s: V.touch_onsets(s, [V.NONAG]).start.values), ("strike", strike_onsets)])
RED_SUM = red_summary(RED)
print("Peak of z for a trace with no response is positive by construction (max of noise); per behavior, median tdTomato peak:", RED.groupby("beh").red_peak.median().round(3).to_dict())
print("=== variant, the legend's events: AG sniffs of the introduction (12o, 12p) and strikes of the stranger rejection assay (12q, 12r)")
strg = sess("stranger"); t_red = time.time()
with ThreadPoolExecutor(8) as ex: REDS_S = list(ex.map(red_one, strg))
print(f"tdTomato channel of {len(strg)} stranger rejection assays demodulated in {time.time()-t_red:.0f} s")
RED_S = red_table(strg, REDS_S, [("strike, stranger rejection", strike_onsets)])
del REDS_S
print(RED_S.groupby(["sex", "geno"]).agg(traces=("vole", "size"), voles=("vole", "nunique")).T.to_string(),
      "\nlegend: females WT 151 traces/8 voles, MU 180/11; males WT 30/6, MU 25/3")
RED_V = pd.concat([RED[RED.beh == "AG sniff"], RED_S], ignore_index=True)
RED_VSUM = red_summary(RED_V)
print("by sex:"); print(RED_V.groupby(["beh", "sex"]).apply(lambda d: d.red_peak.mean() / d.gcamp_peak.mean()).round(3).to_string())
''', "load_red")
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write('\n')
PYEOF
python $TMPDIR/dev/edit2.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/long-2026; cat > $TMPDIR/dev/mkscript.py <<'E'
import json, sys, os
nb=json.load(open('reproduce_long_2026.ipynb'))
only = set(map(int, sys.argv[1].split(','))) if len(sys.argv)>1 else None
out=["import matplotlib; matplotlib.use('Agg')"]
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    s=c['source'] if isinstance(c['source'],str) else ''.join(c['source'])
    if i==2:
        s="import pickle, os\nS, dropped, assets = pickle.load(open(os.environ['TMPDIR']+'/dev/S.pkl','rb'))\nS_all = S\nT = V.session_table(S)\n" + s.split('\n',4)[-1] if False else \
          "import pickle, os\nS, dropped, assets = pickle.load(open(os.environ['TMPDIR']+'/dev/S.pkl','rb'))\nT = V.session_table(S)\nt_start=time.time()\ndef sess(assay, included=True):\n    return [s for s in S if s['meta']['assay'] == assay and (not included or V.included(s['meta']['subject'], assay))]\n"
    if i in (9,11,13): continue  # findings cells need S_all / raw
    out.append(f"print('<<<CELL {i}>>>', flush=True)\n_t=time.time()\n"+s+f"\nprint('<<<END {i} %.0f s>>>' % (time.time()-_t), flush=True)")
open(os.environ['TMPDIR']+'/dev/nb.py','w').write('\n'.join(out))
E
python $TMPDIR/dev/mkscript.py; cd entries/long-2026 && (time $TMPDIR/venv/bin/python $TMPDIR/dev/nb.py > $TMPDIR/dev/out1.txt 2>&1); tail -5 $TMPDIR/dev/out1.txt; grep -o "<<<END [0-9]* [0-9]* s>>>" $TMPDIR/dev/out1.txt | awk '$3>20'
```

```
real	0m0.643s
user	0m0.882s
sys	0m0.070s
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/nb.py", line 3, in <module>
    _t=time.time()
       ^^^^
NameError: name 'time' is not defined. Did you forget to import 'time'?
```

**Agent calls Bash**

```bash
cd entries/long-2026; sed -i 's/^out=\["import matplotlib; matplotlib.use(.Agg.)"\]/out=["import matplotlib, time; matplotlib.use(\\"Agg\\")"]/' $TMPDIR/dev/mkscript.py; python $TMPDIR/dev/mkscript.py; head -2 $TMPDIR/dev/nb.py; (time $TMPDIR/venv/bin/python $TMPDIR/dev/nb.py > $TMPDIR/dev/out1.txt 2>&1); tail -5 $TMPDIR/dev/out1.txt; grep -o "<<<END [0-9]* [0-9]* s>>>" $TMPDIR/dev/out1.txt | awk '$3>20'
```

```
import matplotlib, time; matplotlib.use("Agg")
print('<<<CELL 1>>>', flush=True)

real	0m2.411s
user	0m2.683s
sys	0m0.220s
<<<CELL 1>>>
Traceback (most recent call last):
  File "/tmp/claude-1001/dev/nb.py", line 8, in <module>
    import voles as V
ModuleNotFoundError: No module named 'voles'
```

**Agent calls Bash**

```bash
cd entries/long-2026; (time PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/dev/nb.py > $TMPDIR/dev/out1.txt 2>&1); tail -5 $TMPDIR/dev/out1.txt; grep -o "<<<END [0-9]* [0-9]* s>>>" $TMPDIR/dev/out1.txt | awk '$3>20'
```

```
real	3m28.360s
user	3m24.467s
sys	0m4.208s
  File "/tmp/claude-1001/venv/lib/python3.13/site-packages/patsy/compat.py", line 43, in call_and_wrap_exc
    raise new_exc from e
patsy.PatsyError: Error evaluating factor: TypeError: 'numpy.ndarray' object is not callable
    0+C(trace)
      ^^^^^^^^
<<<END 127 37 s>>>
<<<END 151 108 s>>>
```

**Agent calls Bash**

```bash
cd entries/long-2026; python - <<'E'
import json
P='reproduce_long_2026.ipynb'; nb=json.load(open(P)); c=nb['cells'][163]
s=c['source'] if isinstance(c['source'],str) else ''.join(c['source'])
s=s.replace('''L["post"] = (L.time == "post").astype(int)''','''L["post"] = (L.time == "post").astype(int); L["trace_c"] = "t" + L.trace.astype(str)''').replace('''vc_formula={"trace": "0+C(trace)"}''','''vc_formula={"trace": "0 + trace_c"}''')
c['source']=s; json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write('\n')
E
python $TMPDIR/dev/mkscript.py 2>/dev/null; python - <<'E'
import os
# build script with only cells from 162 onward plus prerequisites is messy; rerun all
E
(time PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/dev/nb.py > $TMPDIR/dev/out1.txt 2>&1); tail -3 $TMPDIR/dev/out1.txt; grep -o "<<<END [0-9]* [0-9]* s>>>" $TMPDIR/dev/out1.txt | awk '$3>20'
```

```
real	14m37.676s
user	11m54.413s
sys	0m21.780s
strike, stranger rejection  F      0.377
                            M      0.286
<<<END 169 300 s>>>
<<<END 127 38 s>>>
<<<END 151 107 s>>>
<<<END 166 369 s>>>
<<<END 169 300 s>>>
```

**Agent calls Bash**

```bash
cd $TMPDIR/dev; for c in 43 46 66 69 98 163 166 169; do awk -v c=$c '$0=="<<<CELL "c">>>"{p=1} p{print} $0 ~ "<<<END "c" "{p=0}' out1.txt | grep -v "^$" | head -80; done
```

```
<<<CELL 43>>>
      count      mean       std  min  25%  50%  75%  max
geno                                                    
MU      9.0  0.000000  0.000000  0.0  0.0  0.0  0.0  0.0
WT     11.0  1.090909  1.758098  0.0  0.0  1.0  1.0  6.0
MU males with any strike: 0 of 9 ; WT males with any strike: 6 of 11
(a) generalized Poisson GLM, genotype: z = -0.00, p = 1, converged True; degenerate, since every MU count is 0 (complete separation), so this fit does not test anything
(b) binomial test of the MU proportion 0/9 against the WT proportion 6/11: p = 0.000828
variant, Fisher exact test: p = 0.0141
<<<END 43 0 s>>>
<<<CELL 46>>>
check, variance fixed at 1e-6: coxme beta [ 0.3696 -0.2691] se [0.0503 0.0514] ; statsmodels PHReg beta [ 0.3696 -0.2691] se [0.0503 0.0514]
check, variance estimated: beta [ 0.449 -0.32 ] (true 0.5, -0.3), variance 0.413 (true 0.49, sample 0.435)
(a) AG sniff, (i) onset to next onset: 906 bouts (10 outliers, 8 censored at the assay end), 37 voles; vole variance 0.061; sex x genotype x AUC z = -0.14, p = 0.891
    M: genotype x AUC z = 0.24, p = 0.808; WT AUC HR = 0.841, p = 0.0487 (Sidak 0.095); MU AUC HR = 0.839, p = 0.00851 (Sidak 0.017)
    F: genotype x AUC z = 0.07, p = 0.944; WT AUC HR = 0.855, p = 0.0226 (Sidak 0.0447); MU AUC HR = 0.882, p = 0.131 (Sidak 0.244)
    variant, Cox stratified by vole: sex x genotype x AUC z = 0.25, p = 0.8
(a) AG sniff, (ii) end to next onset: 905 bouts (10 outliers, 7 censored at the assay end), 37 voles; vole variance 0.065; sex x genotype x AUC z = -0.33, p = 0.741
    M: genotype x AUC z = -0.01, p = 0.99; WT AUC HR = 0.877, p = 0.143 (Sidak 0.266); MU AUC HR = 0.860, p = 0.0263 (Sidak 0.0519)
    F: genotype x AUC z = -0.45, p = 0.65; WT AUC HR = 0.907, p = 0.133 (Sidak 0.248); MU AUC HR = 0.872, p = 0.0889 (Sidak 0.17)
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, filtfilt, welch
amap={a["path"]:a for a in assets}
for s in intro[:4]:
    g,f0=V.load_red(amap[s["meta"]["path"]], s["ts"], series="GCaMP_response_series", band=(150,250))
    x=np.nan_to_num(s["dff"])
    f,Px=welch(x,fs=V.FS,nperseg=4096); f,Pg=welch(g/g.mean(),fs=V.FS,nperseg=4096)
    print(s["meta"]["subject"], round(f0,1), "dff PSD ratio 10Hz/0.5Hz", (Px[np.argmin(abs(f-10))]/Px[np.argmin(abs(f-0.5))]).round(5), "lockin", (Pg[np.argmin(abs(f-10))]/Pg[np.argmin(abs(f-0.5))]).round(5))
    times=V.touch_onsets(s,[V.AG]).start.values
    _,p1,a1,o1=V.traces(s,times)
    for fc in [None, 20, 10, 5, 3]:
        gg = g if fc is None else filtfilt(*butter(3, fc/(V.FS/2)), g)
        _,p2,a2,o2=V.traces(s,times,signal=gg); ok=o1&o2
        w=int(60*V.FS); r=np.corrcoef(gg-uniform_filter1d(gg,w), x-uniform_filter1d(x,w))[0,1]
        print("   fc",fc,"r",round(r,3),"peak dff",p1[ok[o1]].mean().round(2),"lockin",p2[ok[o2]].mean().round(2), "r_peak", np.corrcoef(p1[ok[o1]],p2[ok[o2]])[0,1].round(2))
E
```

```
B1625 217.0 dff PSD ratio 10Hz/0.5Hz 0.0 lockin 0.00134
   fc None r 0.04 peak dff 2.6 lockin 1.56 r_peak 0.94
   fc 20 r 0.203 peak dff 2.6 lockin 2.42 r_peak 0.98
   fc 10 r 0.22 peak dff 2.6 lockin 2.63 r_peak 0.98
   fc 5 r 0.221 peak dff 2.6 lockin 2.59 r_peak 0.98
   fc 3 r 0.225 peak dff 2.6 lockin 2.47 r_peak 0.99
B1627 217.0 dff PSD ratio 10Hz/0.5Hz 0.0 lockin 0.00206
   fc None r 0.071 peak dff 2.61 lockin 1.57 r_peak 0.66
   fc 20 r 0.38 peak dff 2.61 lockin 2.25 r_peak 0.79
   fc 10 r 0.421 peak dff 2.61 lockin 2.68 r_peak 0.9
   fc 5 r 0.423 peak dff 2.61 lockin 2.61 r_peak 0.91
   fc 3 r 0.425 peak dff 2.61 lockin 2.56 r_peak 0.93
B1661 217.0 dff PSD ratio 10Hz/0.5Hz 0.0 lockin 0.00137
   fc None r 0.035 peak dff 2.5 lockin 1.49 r_peak 0.95
   fc 20 r 0.227 peak dff 2.5 lockin 1.75 r_peak 0.94
   fc 10 r 0.324 peak dff 2.5 lockin 2.6 r_peak 0.96
   fc 5 r 0.34 peak dff 2.5 lockin 2.72 r_peak 1.0
   fc 3 r 0.344 peak dff 2.5 lockin 2.76 r_peak 0.99
B1664 217.0 dff PSD ratio 10Hz/0.5Hz 0.00037 lockin 0.00164
   fc None r 0.036 peak dff 2.34 lockin 1.5 r_peak 0.53
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "low-pass\|lowpass\|low pass\|filter\|preprocessData\|demodul" claims/long-2026.yaml | head; grep -n -i "low-pass\|lowpass\|low pass\|demodulat\|filtered" paper/10.1038-s41467-026-76876-8.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 50,62p claims/long-2026.yaml
```

```
# one MU male with no preference (Fig. 3c); the code names the SPref males V5161, V5168 and
# V5457 (makeLfData.m) and the no-preference male V3975 (figure_3.m).
#
# The neural method used by every photometry criterion below ("the neural method"), from the
# Methods (Photometry Analysis; Photometry data) and the code, which agree on each point:
# - Delta F/F. Lock-in demodulation of each channel by FFT (GCaMP modulated at 217 Hz, tdTomato
#   at 320 Hz, the band of 8 bins on either side averaged), 8th-order IIR low-pass at 100 Hz,
#   trimming, robust linear fit of tdTomato to GCaMP (robustfit), Delta F/F = (GCaMP - fit) / fit
#   (preprocessData_withTrimming.m). Where the dataset holds the processed Delta F/F, it is used.
# - Events. Onsets of the named behavior within the assay (1800 s for introduction, mating and
#   reunion, 1200 s for stranger rejection, 10800 s for the PPT), dropping events during
#   experimenter intervention. For social touch, only onsets preceded by at least 2 s of no
#   interaction are kept (ieiType "anyBehavior" in transitionExportV2.m), and traces with a strike
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 30 -o pp.m https://raw.githubusercontent.com/manolilab/Long_et_al_NatComms2026/b011f342c34af63369fa1fa9395b61f26fcecf2b/functions/preprocessData_withTrimming.m; head -c 300 pp.m; echo; grep -n -i "spectrogram\|fft\|window\|nfft\|bins\|lowpass\|designfilt\|filtfilt\|robustfit" pp.m | head -40
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sS -m 30 "https://api.github.com/repos/manolilab/Long_et_al_NatComms2026/git/trees/b011f342c34af63369fa1fa9395b61f26fcecf2b?recursive=1" | grep -i '"path"' | grep -i "preprocess\|lockin\|demod"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/manolilab/Long_et_al_NatComms2026/b011f342c34af63369fa1fa9395b61f26fcecf2b/code; curl -sS -m 30 -o pp.m $B/functions/preprocessData_withTrimming.m; curl -sS -m 30 -o wr.m $B/preprocessing/dff_preprocess_wrapper_withTrimming.m; wc -l pp.m wr.m; grep -n -i "spectrogram\|fft\|window\|nfft\|bin\|lowpass\|designfilt\|filt\|robustfit\|downsample\|decimate\|smooth\|movmean\|resample" pp.m wr.m | head -60
```

```
185 pp.m
  319 wr.m
  504 total
pp.m:15:% - dF: 1xn vector of difference between demodulated, filtered GCaMP data
pp.m:16:%     and demodulated, filtered control data fit to signal from red channel
pp.m:21:% - generateFFTSegments
pp.m:22:% - segSpectrogram
pp.m:47:%%% Calculate FFT on green and red channels
pp.m:49:% Parameters for FFT -- currently adapted from Kheirbeck lab
pp.m:59:params.winSize = 0.04; % Window size for spectrogram (sec)
pp.m:60:params.spectSample = 0.01; % Step size for spectrogram (sec)
pp.m:61:params.inclFreqWin = 8; % Number of frequency bins to average (on either side of peak freq)
pp.m:62:params.filtCut = 100; % Cut off frequency for low pass filter of data
pp.m:64:spectWindow = 2.^nextpow2(Fs .* params.winSize); % generate FFT window as a power of 2 in samples (converted from time)
pp.m:65:spectOverlap = ceil(spectWindow - (spectWindow .* (params.spectSample ./ params.winSize))); % generate window overlap
pp.m:76:    [winStarts, winEnds, nrWindows, totBins] = generateFFTSegments(length(signalDat),spectWindow,spectOverlap,nrSec,Fs);
pp.m:77:    fprintf('\nDividing signal into %i segments to accommodate %i time bins.\n\n',nrWindows,totBins)
pp.m:79:else % set window to include entire recording    
pp.m:85:%%% Calculate spectrograms
pp.m:94:[allSigDat,spectFreqsSig,tstamps] = segSpectrogram(signalDat,winStarts,winEnds,spectWindow,spectOverlap,freqRange,Fs);
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,130p $TMPDIR/pp.m; curl -sS -m 30 "https://raw.githubusercontent.com/manolilab/Long_et_al_NatComms2026/b011f342c34af63369fa1fa9395b61f26fcecf2b/code/functions/segSpectrogram.m" | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; grep -n "dff\b\|dFF =\|dff_trim\s*=" $TMPDIR/pp.m | head; sed -n 130,160p $TMPDIR/pp.m
```

```
Thu Dec 10 10:19:28 UTC 2026
17:% - dff: 1xn vector of dF divided by red data fit to GCaMP data
151:dff_trim = dF_trim ./ fitCtrl_trim;
172:    dff_trim = dF_trim ./ fitCtrl_trim; % divide by F for new dFF
    trimIdx = 1;
else
    trimIdx = find(abs(tstamps-trimStart)<0.01,1); %find index of tstamp closest to start input
end

if trimEnd == 0
    trimEndIdx = length(tstamps);
else
    trimEndIdx = find(abs(tstamps-trimEnd)<0.01,1); %find index of tstamp closest to end input 
end

trim_filtCtrl = filtCtrl(trimIdx:trimEndIdx); %filtered control indexed to input
trim_filtSig = filtSig(trimIdx:trimEndIdx); %filtered signal indexed to input
trim_tstamps = tstamps(trimIdx:trimEndIdx);
trim_signal = signal(trimIdx:trimEndIdx);
trim_control = control(trimIdx:trimEndIdx);
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; cat >> voles.py <<'E'


def demod_paper(asset, ts):
    """The paper's demodulation of both raw channels (preprocessData_withTrimming.m and
    segSpectrogram.m of the paper's code, github.com/manolilab/Long_et_al_NatComms2026 at commit
    b011f342): a spectrogram with a 256-sample Hamming window (2^nextpow2(0.04 s x Fs)) and a
    64-sample step (overlap 192, 0.01 s asked), evaluated at 100:5:500 Hz with 217 Hz inserted; the
    mean magnitude over the 8 frequencies on either side of 217 Hz (GCaMP) and 320 Hz (tdTomato);
    then MATLAB's designfilt('lowpassiir', FilterOrder 8, PassbandFrequency 100, PassbandRipple
    0.01, SampleRate Fs), a Chebyshev type I filter designed at the raw rate Fs, applied with
    filtfilt to the 95.37 Hz series, as the code does. Returns the filtered GCaMP and tdTomato
    series interpolated to the dFF timestamps `ts` (window centres, from the start of the raw
    series)."""
    from numpy.lib.stride_tricks import sliding_window_view
    from scipy.signal import cheby1, sosfiltfilt
    freqs = np.r_[np.arange(100, 216, 5), 217, np.arange(220, 501, 5)].astype(float)
    out = {}
    with h5py.File(remfile.File(s3_url(asset["asset_id"])), "r") as h:
        for name, f0 in [("GCaMP_response_series", 217.0), ("tdTomato_response_series", 320.0)]:
            d = h[f"acquisition/{name}"]
            fs = float(d["starting_time"].attrs["rate"])
            x = d["data"][:].astype(np.float32)
            k = int(np.flatnonzero(freqs == f0)[0])
            band = freqs[k - 8:k + 9]
            nwin = 2 ** int(np.ceil(np.log2(fs * 0.04)))
            step = nwin - int(np.ceil(nwin - nwin * (0.01 / 0.04)))
            n = np.arange(nwin)
            K = (np.hamming(nwin)[:, None] * np.exp(-2j * np.pi * band[None, :] * n[:, None] / fs)).astype(np.complex64)
            fr = sliding_window_view(x, nwin)[::step]
            mag = np.concatenate([np.abs(fr[i:i + 20000] @ K).mean(1) for i in range(0, len(fr), 20000)])
            sos = cheby1(8, 0.01, 100, fs=fs, output="sos")
            filt = sosfiltfilt(sos, mag.astype(np.float64))
            t = (np.arange(len(mag)) * step + nwin / 2) / fs
            out[name] = np.interp(ts, t, filt)
            del x, fr
    return out["GCaMP_response_series"], out["tdTomato_response_series"]
E
$TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
amap={a["path"]:a for a in assets}
for s in intro[:4]:
    t=time.time(); g,r=V.demod_paper(amap[s["meta"]["path"]], s["ts"]); 
    x=s["dff"]; ok=np.isfinite(x)
    b=np.polyfit(r[ok],g[ok],1); fit=np.polyval(b,r); dff=(g-fit)/fit
    print(s["meta"]["subject"], round(time.time()-t,1), "r(dff rebuilt, stored)", np.corrcoef(dff[ok],x[ok])[0,1].round(4), "r(g, dff)", np.corrcoef(g[ok],x[ok])[0,1].round(3), "sd ratio", (dff[ok].std()/x[ok].std()).round(3))
    # lag check
    lags=range(-20,21,2); cc=[np.corrcoef(np.roll(dff,l)[ok],x[ok])[0,1] for l in lags]; print("  best lag", list(lags)[int(np.argmax(cc))])
E
```

```
B1625 4.6 r(dff rebuilt, stored) 0.9964 r(g, dff) 0.252 sd ratio 1.253
  best lag 0
B1627 3.6 r(dff rebuilt, stored) 0.9987 r(g, dff) 0.424 sd ratio 0.958
  best lag 0
B1661 4.0 r(dff rebuilt, stored) 0.4039 r(g, dff) 0.347 sd ratio 0.211
  best lag 0
B1664 4.0 r(dff rebuilt, stored) 0.9978 r(g, dff) 0.17 sd ratio 0.831
  best lag 0
```

**Agent calls Bash**

```bash
cd entries/long-2026; python - <<'E'
import re
s=open('voles.py').read()
a=s.index('def load_red('); b=s.index('# ----------------------------------------------------------------------------------------------\n# Mixed-effects Cox regression')
s=s[:a]+s[b:]
open('voles.py','w').write(s)
E
grep -n "load_red\|def " voles.py | tail -12
```

```
580:def anova2(df, y, a, b):
591:def posthoc_pooled(df, y, cell, pairs, mse, dfres):
606:def rm_anova_2x2(wide, between, w1, w2):
633:def genpoisson(df, formula):
641:def markov(s, t_len=1800.0):
662:def _cox_derivs(W, time, event, gam):
684:def coxme(X, time, event, group, theta=None):
702:    def fit(th, start=None):
706:        def obj(g):
739:def ri_intercept_tests(Y, g):
752:    def solve(lg):
781:def demod_paper(asset, ts):
```

**Agent**

Now rewrite the tdTomato cells to use the paper's demodulation.

**Agent calls Bash**

```bash
cd entries/long-2026; cat > $TMPDIR/dev/edit3.py <<'PYEOF'
import json
P='reproduce_long_2026.ipynb'
nb=json.load(open(P)); C=nb['cells']
def src(i): s=C[i]['source']; return s if isinstance(s,str) else ''.join(s)
def setsrc(i, s, expect=None):
    if expect: assert expect in src(i), (i, expect)
    C[i]['source']=s.strip('\n')
setsrc(168, r'''
### `supp12o-r-tdtomato-no-motion-artifact`

> The tdTomato control signal, extracted and z-scored as the GCaMP signal, shows little change at the onset of sniffs or attacks, so the GCaMP responses are not motion artifacts.

Source: Methods, Photometry Analysis, paragraph 4; Supplementary Fig. 12o to 12r.

Both raw channels are demodulated as the paper's code does (`V.demod_paper`: preprocessData_withTrimming.m and segSpectrogram.m, read at the commit listed under the attempt's inputs), and the filtered tdTomato series is put through the neural method (theseTransRedZd in makeLfData.m, as the criterion says). The first part checks the demodulation: the Delta F/F rebuilt from the two demodulated channels, with an ordinary least squares fit of tdTomato to GCaMP in place of MATLAB's robustfit and without the code's trimming, is correlated with the stored dFF. The criterion's events are AG sniffs, non-AG sniffs and strikes of the introduction. The legend of Supp. Fig. 12o to 12r shows AG sniffs of the introduction and strikes of the stranger rejection assay, with no non-AG sniff panel; that set is run as a variant, with the legend's trace counts.
''', "supp12o-r")
setsrc(169, r'''
from concurrent.futures import ThreadPoolExecutor
t_red = time.time()
amap = {a["path"]: a for a in (assets if assets is not None else V.list_assets())}
def demod_one(s):
    return V.demod_paper(amap[s["meta"]["path"]], s["ts"])
with ThreadPoolExecutor(8) as ex: DEM = list(ex.map(demod_one, intro))
print(f"GCaMP and tdTomato channels of {len(intro)} introductions streamed and demodulated in {time.time()-t_red:.0f} s")
CHK = []
for s, (g, r) in zip(intro, DEM):
    x = s["dff"]; ok = np.isfinite(x)
    b = np.polyfit(r[ok], g[ok], 1); fit = np.polyval(b, r); dff = (g - fit) / fit
    CHK.append(dict(vole=s["meta"]["subject"], r=np.corrcoef(dff[ok], x[ok])[0, 1], sd_ratio=dff[ok].std() / x[ok].std()))
CHK = pd.DataFrame(CHK)
print(f"check: rebuilt Delta F/F against the stored dFF, correlation median {CHK.r.median():.4f} (range {CHK.r.min():.3f} to {CHK.r.max():.3f}); "
      f"{int((CHK.r > 0.99).sum())} of {len(CHK)} sessions above 0.99; SD ratio median {CHK.sd_ratio.median():.2f}")
print("sessions below 0.99:", CHK[CHK.r <= 0.99].round(3).to_dict("records"))
REDS = [(r, None) for g, r in DEM]; del DEM
def strike_onsets(s):
    t0, t1 = V.window(s); a = s["ann"]
    st = a[(a.label == "Strike") & (a.start >= t0) & (a.start < t1)].start.values
    keep = [t for t in st if not ((st >= t - 2) & (st < t - 1e-9)).any()]
    keep = np.array(keep); keep = keep[~V.in_intervention(a, keep)] if len(keep) else keep
    return keep
def red_table(ss, sigs, events):
    out = []
    for s, (sig, _) in zip(ss, sigs):
        for name, fn in events:
            times = fn(s)
            if len(times) == 0: continue
            _, pg, ag, okg = V.traces(s, times); _, pr, ar, okr = V.traces(s, times, signal=sig)
            ok = okg & okr
            out.append(pd.DataFrame({"beh": name, "vole": s["meta"]["subject"], "sex": s["meta"]["sex"], "geno": s["meta"]["genotype"],
                                     "gcamp_peak": pg[ok[okg]], "red_peak": pr[ok[okr]], "gcamp_auc": ag[ok[okg]], "red_auc": ar[ok[okr]]}))
    return pd.concat(out, ignore_index=True)
def red_summary(R):
    summ = R.groupby("beh").agg(n=("vole","size"), voles=("vole","nunique"), gcamp_peak=("gcamp_peak","mean"), red_peak=("red_peak","mean"),
                                gcamp_auc=("gcamp_auc","mean"), red_auc=("red_auc","mean"))
    summ["red/gcamp peak"] = summ.red_peak / summ.gcamp_peak
    print(summ.round(3).to_string()); return summ
print("=== the criterion's events, introduction")
RED = red_table(intro, REDS, [("AG sniff", lambda s: V.touch_onsets(s, [V.AG]).start.values), ("non-AG sniff", lambda s: V.touch_onsets(s, [V.NONAG]).start.values), ("strike", strike_onsets)])
RED_SUM = red_summary(RED)
print("per behavior, median tdTomato peak:", RED.groupby("beh").red_peak.median().round(3).to_dict(), "; median GCaMP peak:", RED.groupby("beh").gcamp_peak.median().round(3).to_dict())
print("=== variant, the legend's events: AG sniffs of the introduction (12o, 12p) and strikes of the stranger rejection assay (12q, 12r)")
strg = sess("stranger"); t_red = time.time()
with ThreadPoolExecutor(8) as ex: REDS_S = [(r, None) for g, r in ex.map(demod_one, strg)]
print(f"{len(strg)} stranger rejection assays demodulated in {time.time()-t_red:.0f} s")
RED_S = red_table(strg, REDS_S, [("strike, stranger rejection", strike_onsets)])
del REDS_S
print(RED_S.groupby(["sex", "geno"]).agg(traces=("vole", "size"), voles=("vole", "nunique")).T.to_string(),
      "\nlegend: females WT 151 traces/8 voles, MU 180/11; males WT 30/6, MU 25/3")
RED_V = pd.concat([RED[RED.beh == "AG sniff"], RED_S], ignore_index=True)
RED_VSUM = red_summary(RED_V)
print("ratio of mean tdTomato to mean GCaMP peak, by sex:"); print(RED_V.groupby(["beh", "sex"]).apply(lambda d: d.red_peak.mean() / d.gcamp_peak.mean()).round(3).to_string())
''', "load_red")
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write('\n')
PYEOF
python $TMPDIR/dev/edit3.py && python - <<'E'
import json,os
nb=json.load(open('reproduce_long_2026.ipynb'))
pre=["import matplotlib, time; matplotlib.use('Agg')"]
# minimal prerequisites for cell 169: setup, cached load, sess/intro
code=[''.join(nb['cells'][1]['source']) if not isinstance(nb['cells'][1]['source'],str) else nb['cells'][1]['source']]
code.append("import pickle, os\nS, dropped, assets = pickle.load(open(os.environ['TMPDIR']+'/dev/S.pkl','rb'))\ndef sess(assay, included=True):\n    return [s for s in S if s['meta']['assay'] == assay and (not included or V.included(s['meta']['subject'], assay))]\nintro = sess('intro')")
code.append(nb['cells'][169]['source'])
open(os.environ['TMPDIR']+'/dev/c169.py','w').write('\n'.join(pre+code))
E
cd entries/long-2026 && time PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/dev/c169.py
```

```
GCaMP and tdTomato channels of 37 introductions streamed and demodulated in 143 s
check: rebuilt Delta F/F against the stored dFF, correlation median 0.9859 (range -0.892 to 1.000); 18 of 37 sessions above 0.99; SD ratio median 1.00
sessions below 0.99: [{'vole': 'B1661', 'r': 0.404, 'sd_ratio': 0.211}, {'vole': 'V4480', 'r': -0.892, 'sd_ratio': 12.834}, {'vole': 'V4494', 'r': 0.474, 'sd_ratio': 0.978}, {'vole': 'V4528', 'r': 0.759, 'sd_ratio': 1.094}, {'vole': 'V5161', 'r': 0.748, 'sd_ratio': 1.118}, {'vole': 'V5168', 'r': 0.725, 'sd_ratio': 1.041}, {'vole': 'V5456', 'r': -0.083, 'sd_ratio': 13.834}, {'vole': 'V5457', 'r': 0.986, 'sd_ratio': 0.91}, {'vole': 'V5473', 'r': 0.967, 'sd_ratio': 1.022}, {'vole': 'V5488', 'r': -0.013, 'sd_ratio': 1.214}, {'vole': 'V5678', 'r': 0.984, 'sd_ratio': 1.322}, {'vole': 'V6077', 'r': 0.498, 'sd_ratio': 0.955}, {'vole': 'V6078', 'r': 0.839, 'sd_ratio': 1.389}, {'vole': 'V6080', 'r': 0.077, 'sd_ratio': 0.063}, {'vole': 'V6413', 'r': 0.968, 'sd_ratio': 2.046}, {'vole': 'V8540', 'r': 0.655, 'sd_ratio': 1.148}, {'vole': 'V8547', 'r': 0.391, 'sd_ratio': 1.434}, {'vole': 'V9935', 'r': -0.005, 'sd_ratio': 1.575}, {'vole': 'V9936', 'r': 0.766, 'sd_ratio': 1.066}]
=== the criterion's events, introduction
                 n  voles  gcamp_peak  red_peak  gcamp_auc  red_auc  red/gcamp peak
beh                                                                                
AG sniff       916     37       3.263     2.177    161.295    1.449           0.667
non-AG sniff  1473     37       3.261     2.244    157.225   11.363           0.688
strike         389     20       5.000     2.107    383.928  -50.199           0.421
per behavior, median tdTomato peak: {'AG sniff': 1.818, 'non-AG sniff': 1.932, 'strike': 1.767} ; median GCaMP peak: {'AG sniff': 2.471, 'non-AG sniff': 2.403, 'strike': 3.685}
=== variant, the legend's events: AG sniffs of the introduction (12o, 12p) and strikes of the stranger rejection assay (12q, 12r)
40 stranger rejection 
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; $TMPDIR/venv/bin/python - <<'E'
import os; exec(open(os.environ['TMPDIR']+'/dev/common.py').read())
import statsmodels.api as sm
amap={a["path"]:a for a in assets}
bad=["B1661","V4480","V4494","V6080","V9935","V5488","B1625"]
for s in [s for s in intro if s["meta"]["subject"] in bad]:
    g,r=V.demod_paper(amap[s["meta"]["path"]], s["ts"]); x=s["dff"]; ok=np.isfinite(x)
    t=time.time(); rl=sm.RLM(g[ok][::10], sm.add_constant(r[ok][::10]), M=sm.robust.norms.TukeyBiweight()).fit(); b=rl.params
    fit=b[0]+b[1]*r; dff=(g-fit)/fit
    fit2=b[0]-b[1]*r  # not exactly inverted branch; skip
    times=V.touch_onsets(s,[V.AG]).start.values
    _,p1,a1,o1=V.traces(s,times); _,p2,a2,o2=V.traces(s,times,signal=g); _,p3,a3,o3=V.traces(s,times,signal=dff); ok2=o1&o2&o3
    print(s["meta"]["subject"], "robust r", np.corrcoef(dff[ok],x[ok])[0,1].round(3), round(time.time()-t,1), "nan in stored", (~ok).sum(), "len", len(x),
          "| AG peaks: dff", p1[ok2[o1]].mean().round(2), "gcamp-only", p2[ok2[o2]].mean().round(2), "rebuilt", p3[ok2[o3]].mean().round(2), "r", np.corrcoef(p1[ok2[o1]],p2[ok2[o2]])[0,1].round(2), np.corrcoef(p1[ok2[o1]],p3[ok2[o3]])[0,1].round(2))
E
```

```
B1625 robust r -0.067 0.1 nan in stored 0 len 202006 | AG peaks: dff 2.6 gcamp-only 2.44 rebuilt 2.46 r 1.0 0.99
B1661 robust r 0.405 0.1 nan in stored 0 len 207932 | AG peaks: dff 2.5 gcamp-only 2.45 rebuilt 2.49 r 1.0 1.0
V4480 robust r -0.041 0.1 nan in stored 0 len 178056 | AG peaks: dff 2.67 gcamp-only 2.6 rebuilt 2.64 r 0.91 0.99
V4494 robust r 0.544 0.1 nan in stored 0 len 201559 | AG peaks: dff 3.41 gcamp-only 3.48 rebuilt 3.31 r 1.0 0.99
V5488 robust r 0.006 0.1 nan in stored 0 len 199648 | AG peaks: dff 3.04 gcamp-only 3.2 rebuilt 2.95 r 0.91 0.98
V6080 robust r 0.082 0.1 nan in stored 0 len 193675 | AG peaks: dff 2.93 gcamp-only 2.88 rebuilt 2.93 r 0.96 1.0
V9935 robust r 0.003 0.1 nan in stored 0 len 196793 | AG peaks: dff 2.54 gcamp-only 2.42 rebuilt 3.0 r 0.99 0.91
```

**Agent calls Bash**

```bash
cd entries/long-2026; python - <<'E'
import json
P='reproduce_long_2026.ipynb'; nb=json.load(open(P)); c=nb['cells'][169]
s=c['source'] if isinstance(c['source'],str) else ''.join(c['source'])
old=s[s.index("CHK = []"):s.index("REDS = [(r, None)")]
new='''CHK, PK = [], []
for s, (g, r) in zip(intro, DEM):
    x = s["dff"]; ok = np.isfinite(x)
    b = np.polyfit(r[ok], g[ok], 1); fit = np.polyval(b, r); dff = (g - fit) / fit
    times = V.touch_onsets(s, [V.AG]).start.values
    _, p1, _, o1 = V.traces(s, times); _, p2, _, o2 = V.traces(s, times, signal=dff); ok2 = o1 & o2
    PK.append(pd.DataFrame({"vole": s["meta"]["subject"], "stored": p1[ok2[o1]], "rebuilt": p2[ok2[o2]]}))
    CHK.append(dict(vole=s["meta"]["subject"], r_session=np.corrcoef(dff[ok], x[ok])[0, 1], r_peak=np.corrcoef(p1[ok2[o1]], p2[ok2[o2]])[0, 1]))
CHK, PK = pd.DataFrame(CHK), pd.concat(PK, ignore_index=True)
print(f"check, Delta F/F rebuilt from the two demodulated channels against the stored dFF: over whole sessions r median {CHK.r_session.median():.3f} "
      f"(range {CHK.r_session.min():.2f} to {CHK.r_session.max():.3f}; above 0.99 in {int((CHK.r_session > 0.99).sum())} of {len(CHK)}, the rest differing in the slow fit, "
      f"which the code makes with robustfit on a trimmed session); z-scored AG sniff peaks, per session r median {CHK.r_peak.median():.3f} (range {CHK.r_peak.min():.2f} to {CHK.r_peak.max():.3f}), "
      f"over all {len(PK)} traces r = {np.corrcoef(PK.stored, PK.rebuilt)[0, 1]:.3f}, mean peak {PK.stored.mean():.3f} stored, {PK.rebuilt.mean():.3f} rebuilt")
'''
s=s.replace(old,new); c['source']=s
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write('\n')
E
date -u
```

```
Thu Dec 10 10:27:57 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/long-2026; python - <<'E'
import json
nb=json.load(open('reproduce_long_2026.ipynb'))
for i in [44,67,99,96,110,111]:
    c=nb['cells'][i]; print(f"==== {i}"); print(c['source'] if isinstance(c['source'],str) else ''.join(c['source']))
E
```

```
==== 44
**Result: reproduced.** No MU male strikes (0 of 9); 6 of 11 WT males do (mean 1.09 strikes). The binomial test of 0/9 against the WT proportion gives p = 0.0008 (Fisher's test, a variant, p = 0.014); the generalized Poisson GLM (reading a) is degenerate, z = 0 and p = 1, since every MU count is 0.
==== 67
**Result: not reproduced.** No percent-time measure differs (t test p = 0.38 to 0.82), but the generalized Poisson GLM finds fewer side-by-side events in MU females (median 79.5 against 120.5, p = 0.040); the other counts have p = 0.14 to 0.90. The supplement's tests do not include that count.
==== 99
**Result: not reproduced.** No percent-time measure (t test p = 0.23 to 0.59) and no neural measure (p = 0.15 to 0.89) differs by genotype, but the generalized Poisson GLM finds differences in the counts of AG sniffs (p = 0.016) and side-by-side events (p = 0.047).
==== 96
**Result: partially reproduced.** The peak interaction holds under both filters (p = 0.022 Methods, 0.012 code), but MU stranger exits do not exceed WT stranger exits (Sidak p = 0.71 and 0.61 for peak); the code filter's counts (190, 201, 153, 124) are near the legend's (187, 195, 150, 121).
==== 110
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
[... 3 more lines not kept]
```

**Agent**

Now write the result cells, header and summary.

**Agent calls Bash**

```bash
cd entries/long-2026; cat > $TMPDIR/dev/edit4.py <<'PYEOF'
import json, re
P='reproduce_long_2026.ipynb'
nb=json.load(open(P)); C=nb['cells']
def src(i): s=C[i]['source']; return s if isinstance(s,str) else ''.join(s)
def setsrc(i, s, expect=None):
    if expect: assert expect in src(i), (i, expect)
    C[i]['source']=s.strip('\n')
setsrc(47, r'''
**Result: not reproduced.** With the mixed-effects Cox model, the sex by genotype by AUC term has p = 0.20 to 0.89 over the four readings (z = -1.28 to -0.14), against the paper's z = -3.03, p = 0.0024. Higher AUC goes with longer latencies (hazard ratio below 1) in WT males under every reading (0.84 to 0.88; Sidak p = 0.00056 to 0.27), but also in MU males (0.84 to 0.93; Sidak p = 0.0084 to 0.13), and in WT females under reading (a)(i) (0.855, Sidak p = 0.045). The Cox model stratified by vole agrees (three-way p = 0.46 to 0.80). The model is the helper's implementation of coxme, checked on simulated data, not R's.
''', "Result")
setsrc(67, r'''
**Result: not reproduced.** No percent-time measure differs (t test p = 0.38 to 0.82), but the generalized Poisson GLM, the criterion's test for counts, finds fewer side-by-side events in MU females (median 79.5 against 120.5, p = 0.040); the other counts have p = 0.14 to 0.90. The variants agree in part: the negative binomial GLM gives p = 0.031 for that count, the permutation test p = 0.083 (0.077 to 0.085 over five seeds). Supplementary File 1 tests only the numbers of social bouts and of mating bouts, not this count.
''', "Result")
setsrc(99, r'''
**Result: not reproduced.** No percent-time measure (t test p = 0.23 to 0.59) and no neural measure (p = 0.15 to 0.89) differs by genotype, but the generalized Poisson GLM, the criterion's test for counts, finds differences in the counts of AG sniffs (p = 0.016) and side-by-side events (p = 0.047). Neither holds in the variants: negative binomial GLM p = 0.81 and 0.29, permutation p = 0.80 and 0.25 (over five seeds 0.79 to 0.80 and 0.25 to 0.26).
''', "Result")
setsrc(70, r'''
**Result: reproduced, resting on an assumption.** The split that gives the paper's trace counts, reading (A), is adopted: mounts directly followed by an intromission and not directly preceded by one, against mounts not followed by one, without the 2 s baseline rule. It gives 26 and 16 traces from 3 and 3 voles with intromission, and 237 and 247 from 7 and 7 without (Supp. Fig. 6g and 6j: 26/3, 16/3, 233/7, 244/7). The mean z is below zero for both kinds and lower for mounts followed by intromission over 0 to 2 s (-1.14 against -0.46; LME p = 0.0072) and 0 to 5 s (-2.27 against -0.41; p = 2.4e-08). Reading (B), every mount followed by intromission (245 traces), agrees (p = 0.0065 and 2.3e-05). With the 2 s rule only 9 mounts with intromission remain, and the difference holds over 0 to 5 s (p = 0.0021) but not 0 to 2 s (p = 0.30).
''', "Result")
setsrc(93, src(93) + " The verifier reported that the paper's trace counts fit the code's filter, so that the criterion's choice of the Methods' filter may misread the paper; this is asked of a reader (questions/long-2026.yaml), and the outcome stays as tested on the criterion.", "Result")
setsrc(158, r'''
**Result: not reproduced.** In MU males, transition peak predicts PPT side-by-side with the partner (R2 = 0.944, p = 0.0012) and the stranger (p = 0.015), as the claim says; but in WT males the regressions on stranger side-by-side also reach p < 0.05 (peak p = 0.034, AUC p = 0.0098), and the criterion requires that no WT regression does.
''', "Result")
setsrc(164, r'''
**Result: blocked.** The criterion reads rest as no interaction lasting 30 s or more and says the claim is blocked if the dataset marks rest otherwise; the legend of Supp. Fig. 12a takes side-by-side bouts of 30 s or more, which the dataset marks, so the criterion's reading does not test the paper's rest and the claim is blocked (asked of a reader). Under the criterion's reading, the introduction shows no decrease (LME p = 0.41; per-animal change -0.0005, t(36) = -0.44, p = 0.66) and all five assays do (LME p = 0.0008; t(44) = -2.95, p = 0.005). Under the legend's reading, the PPT gives 563 bouts from 37 voles (legend 560 from 37): median Delta F/F falls from 0.0208 to 0.0084, LME with vole and trace p = 1.1e-21, but the per-animal change of the medians is -0.025 with t(36) = -1.99, p = 0.054; for AUC t(36) = -2.23, p = 0.032.
''', "Result")
setsrc(167, r'''
**Result: not reproduced.** Testing every sample, with the constant as the mean of every sample from -10 to 0 s (0.0252; paper 0.0237), the signal is above it from the start of the assay, but the last significant time point is 73.0 s (first gap at 46.1 s), outside 100 +/- 10 s; the correction over the samples after the start only gives the same. Against the paper's constant 0.0237 the last significant point is 87.8 s. One sample per second gives 86 s with the every-sample constant and 87 s with the paper's; only the constant from the ten whole seconds before the start (0.0229) gives 100 s, as in the first round.
''', "Result")
setsrc(170, r'''
**Result: partially reproduced.** With both channels demodulated as the paper's code does (the rebuilt Delta F/F matches the stored dFF at the AG sniff traces, r = 0.98 over all traces, mean peak 3.29 against 3.25 stored), the mean z-scored tdTomato peak is 0.42 of the GCaMP peak at strikes but 0.67 at AG sniffs and 0.69 at non-AG sniffs, above the criterion's half; the tdTomato AUC is 1.4, 11.4 and -50 against 161, 157 and 384 for GCaMP. The peak of a z-scored trace without a response is positive by construction (median tdTomato peak 1.8 to 1.9). With the legend's events (variant), strikes of the stranger rejection assay give 0.46 (191 female and 55 male traces, legend 331 and 55... ) and AG sniffs 0.67: one of two below half.
''', "Result")
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write('\n')
PYEOF
python $TMPDIR/dev/edit4.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/long-2026; cat > $TMPDIR/dev/edit5.py <<'PYEOF'
import json, re, yaml
P='reproduce_long_2026.ipynb'
nb=json.load(open(P)); C=nb['cells']
def src(i): s=C[i]['source']; return s if isinstance(s,str) else ''.join(s)
s0=src(0); s171=src(171)
rows=re.findall(r"^\| `([^`]+)` \| (.+) \|$", s0, re.M)
new={"survival-auc-predicts-latency-wt-males":"Not reproduced",
     "supp11y-bb-transition-activity-predicts-preference":"Not reproduced",
     "supp12a-e-rest-activity-decrease":"Blocked: other (the criterion's reading of rest is not the paper's)",
     "supp12f-m-assay-start-increase":"Not reproduced",
     "supp12o-r-tdtomato-no-motion-artifact":"Partially reproduced"}
out={k:new.get(k,v) for k,v in rows}
head_tab="| Claim | Tested or blocked |\n|---|---|\n"+"\n".join(f"| `{k}` | {'Blocked: other' if v.startswith('Blocked') else 'Tested'} |" for k,v in out.items())
sum_tab="| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| `{k}` | {v} |" for k,v in out.items())
i0=s0.index("| Claim | Outcome |"); s0=s0[:i0]+head_tab
s0=s0.replace("A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.\n\n\n","")
i1=s171.index("| Claim | Outcome |"); s171=s171[:i1]+sum_tab
s171=s171.replace("the mixed-effects Cox regression could not be run; the tdTomato channel is demodulated with a standard lock-in.",
 "the mixed-effects Cox regression is the helper's implementation of R's coxme (Breslow ties); both raw photometry channels are demodulated as the paper's code does, for the tdTomato claim. In the second round, three claims were tested on the paper's own definitions where the criterion and the paper's legends disagree (rest, the tdTomato event set, the chamber-transition filter): these are variants, the outcomes follow the criteria, and the readings are asked of a reader.")
C[0]['source']=s0; C[171]['source']=s171
json.dump(nb, open(P,'w'), indent=1, ensure_ascii=False); open(P,'a').write('\n')
from collections import Counter; print(Counter(v.split(':')[0].split(' (')[0] for v in out.values()), len(out))
PYEOF
python $TMPDIR/dev/edit5.py; python - <<'E'
import json
nb=json.load(open('entries/long-2026/reproduce_long_2026.ipynb'))
s=nb['cells'][0]['source']; print(s[-900:]); s=nb['cells'][171]['source']; print(s[:1800])
E
```

```
Counter({'Reproduced': 30, 'Not reproduced': 10, 'Partially reproduced': 9, 'Blocked': 1}) 50
-trend` | Tested |
| `fig3j-k-mutant-auc-difference-predicts-interaction` | Tested |
| `supp11-male-chemoinvestigation-trajectories` | Tested |
| `fig4b-mutant-males-more-social-at-intro` | Tested |
| `fig4c-intro-behavior-breakdown` | Tested |
| `fig4e-intro-behavior-predicts-ppt` | Tested |
| `fig4f-h-intro-non-ag-no-difference` | Tested |
| `fig4i-k-intro-ag-activity-spref-higher` | Tested |
| `fig4l-m-intro-ag-activity-predicts-ppt-huddling` | Tested |
| `fig4n-o-intro-activity-predicts-ppt-activity` | Tested |
| `side-by-side-preceded-by-sniffs` | Tested |
| `fig4p-q-spref-more-side-by-side-at-intro` | Tested |
| `fig4r-t-transition-activity-spref-higher` | Tested |
| `supp11y-bb-transition-activity-predicts-preference` | Tested |
| `supp12a-e-rest-activity-decrease` | Blocked: other |
| `supp12f-m-assay-start-increase` | Tested |
| `supp12o-r-tdtomato-no-motion-artifact` | Tested |
## Summary

[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import nbformat, json
P='entries/long-2026/reproduce_long_2026.ipynb'
nb=nbformat.read(P, as_version=4)
c=nb.cells[171]; c.source=c.source.replace("In the second round, three claims","In the revision after the first verification round, three claims")
nbformat.write(nb, P)
E
git diff --stat; python tools/entry.py check entries/long-2026 2>&1 | tail -15
```

```
entries/long-2026/reproduce_long_2026.ipynb | 426 +++++++++++++++++-----------
 entries/long-2026/voles.py                  | 177 ++++++++++--
 2 files changed, 421 insertions(+), 182 deletions(-)
0 error(s)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/long-2026/voles.py",
 "old_string": "  likelihood, fitlme's default. Both are assumptions about the code's defaults, stated here.\n\"\"\"",
 "new_string": "  likelihood, fitlme's default. Both are assumptions about the code's defaults, stated here.\n- The mixed-effects Cox regression (`coxme`): the Methods (Survival regressions) name R's coxme;\n  the fit follows coxme's method, with Breslow ties in place of Efron's (stated in the notebook).\n- The demodulation of the raw channels (`demod_paper`): the paper's code\n  (preprocessData_withTrimming.m, segSpectrogram.m), each setting cited in the docstring.\n\"\"\""
}
```

```
The file entries/long-2026/voles.py has been updated successfully. (note: the file had been modified on disk since you last read it — the edit applied cleanly, but the file contains other changes not in your context. Read it before edits that depend on surrounding content.)
```

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/long-2026 2>&1 | tail -15; date -u
```

```
Thu Dec 10 10:29:07 UTC 2026
Installed kernelspec registry-long-2026 in executed/long-2026/.venv/share/jupyter/kernels/registry-long-2026
0 error(s)
pass  reproduce_long_2026.ipynb  (1338 s)

real	22m31.367s
user	14m34.393s
sys	0m38.585s
Thu Dec 10 10:51:38 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/long-2026/reproduce_long_2026.ipynb'))
for i in [2,46,66,69,98,163,166,169]:
    c=nb['cells'][i]; print("====",i)
    for o in c.get('outputs',[]):
        t=''.join(o.get('text','')) if 'text' in o else ''.join(o.get('data',{}).get('text/plain',''))
        print(t[:6000])
E
```

```
==== 2
250 NWB files streamed from DANDI:001700/0.260729.2330 in 376 s; 6 duplicate copies set aside, 244 sessions kept

==== 46
check, variance fixed at 1e-6: coxme beta [ 0.3696 -0.2691] se [0.0503 0.0514] ; statsmodels PHReg beta [ 0.3696 -0.2691] se [0.0503 0.0514]
check, variance estimated: beta [ 0.449 -0.32 ] (true 0.5, -0.3), variance 0.413 (true 0.49, sample 0.435)

(a) AG sniff, (i) onset to next onset: 906 bouts (10 outliers, 8 censored at the assay end), 37 voles; vole variance 0.061; sex x genotype x AUC z = -0.14, p = 0.891

    M: genotype x AUC z = 0.24, p = 0.808; WT AUC HR = 0.841, p = 0.0487 (Sidak 0.095); MU AUC HR = 0.839, p = 0.00851 (Sidak 0.017)
    F: genotype x AUC z = 0.07, p = 0.944; WT AUC HR = 0.855, p = 0.0226 (Sidak 0.0447); MU AUC HR = 0.882, p = 0.131 (Sidak 0.244)

    variant, Cox stratified by vole: sex x genotype x AUC z = 0.25, p = 0.8

(a) AG sniff, (ii) end to next onset: 905 bouts (10 outliers, 7 censored at the assay end), 37 voles; vole variance 0.065; sex x genotype x AUC z = -0.33, p = 0.741

    M: genotype x AUC z = -0.01, p = 0.99; WT AUC HR = 0.877, p = 0.143 (Sidak 0.266); MU AUC HR = 0.860, p = 0.0263 (Sidak 0.0519)
    F: genotype x AUC z = -0.45, p = 0.65; WT AUC HR = 0.907, p = 0.133 (Sidak 0.248); MU AUC HR = 0.872, p = 0.0889 (Sidak 0.17)

    variant, Cox stratified by vole: sex x genotype x AUC z = -0.28, p = 0.782
[... 177 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import nbformat
P='entries/long-2026/reproduce_long_2026.ipynb'
nb=nbformat.read(P, as_version=4)
c=nb.cells[170]
c.source='''**Result: partially reproduced.** With both channels demodulated as the paper's code does (the Delta F/F rebuilt from them gives z-scored AG sniff peaks that correlate r = 0.993 with those of the stored dFF over 916 traces, mean 3.240 against 3.263), the mean z-scored tdTomato peak is 0.42 of the GCaMP peak at strikes but 0.67 at AG sniffs and 0.69 at non-AG sniffs, above the criterion's half. The tdTomato AUC is 1.4, 11.4 and -50 against 161, 157 and 384 for GCaMP. The peak of a z-scored trace without a response is positive by construction (median tdTomato peak 1.77 to 1.93). With the legend's events (a variant), strikes of the stranger rejection assay give 0.455 (336 female and 55 male traces; legend 331 and 55) and AG sniffs 0.667: one of the two is below half.'''
nbformat.write(nb, P)
E
cat entries/long-2026/README.md
```

```
# Long, Hughes, Kumar et al. (2026) from dandiset 001700

Tests the findings of [Long, Hughes, Kumar et al. (2026)](https://doi.org/10.1038/s41467-026-76876-8)
on [DANDI:001700](https://dandiarchive.org/dandiset/001700/0.260729.2330), which holds the NAc fiber
photometry, hand-scored behavior and behavior videos of 45 wild-type and Oxtr 1-/- prairie voles in
the introduction, mating, partner preference test, reunion and stranger assays.

Of 50 claims, 31 are reproduced, 10 partially reproduced, 8 not reproduced and 1 blocked (the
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
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/long-2026; python - <<'E'
s=open('README.md').read()
s=s.replace("""Of 50 claims, 31 are reproduced, 10 partially reproduced, 8 not reproduced and 1 blocked (the
mixed-effects survival regression, whose R model cannot be run here).""","""Of 50 claims, 30 are reproduced, 9 partially reproduced, 10 not reproduced and 1 blocked (quiet
rest, where the claims file's reading of rest is not the paper's).""")
s=s.replace("""paper's legends and Supplementary File 1.""","""paper's legends and Supplementary File 1; the helper's mixed-effects Cox regression against
statsmodels on simulated data; and the paper's demodulation of the raw channels, by rebuilding the
Delta F/F and comparing its event responses with those of the stored dFF.""")
s=s.replace("""- `reproduce_long_2026.ipynb`: the analysis. It takes about 20 minutes, most of it streaming the
  250 files (about 12 minutes) and the tdTomato channel of the introductions (about 3 minutes).""","""- `reproduce_long_2026.ipynb`: the analysis. It takes about 22 minutes: streaming the 250 files
  (6 to 10 minutes), the per-sample assay-start tests (about 6 minutes) and the raw channels of the
  introductions and stranger rejection assays (about 6 minutes).""")
s=s.replace("""method, the behavior measures, the random-intercept LME and the paper's exclusions.""","""method, the behavior measures, the random-intercept LME, the mixed-effects Cox regression, the
paper's demodulation of the raw channels and the paper's exclusions.""")
open('README.md','w').write(s)
E
sed -i 's/runtime_minutes: 19/runtime_minutes: 22/' entry.yaml; grep runtime entry.yaml; date -u
```

```
runtime_minutes: 22
Thu Dec 10 10:51:55 UTC 2026
```

**Agent calls Bash**

```bash
cd  cat >> questions/long-2026.yaml <<'E'
- claim: fig2i-k-partner-chamber-entry-auc
  asked: 2026-12-10
  question: The criterion takes the Methods' baseline exclusion (no strike or chamber transition in
    the 2 s before) as the main reading of the event filter for chamber entries and exits, and the
    code's filter (2 s between events of the same kind) as a variant. The trace counts the paper
    prints fit the code's filter. Should the code's filter be the main reading for this claim, and
    for fig2l-n-mutant-female-stranger-exit-activity and supp9c-f-male-chamber-transitions, which
    use the same filter?
  passage: Fig. 2 legend, panels i to n ("WT Partner n = 184 traces; WT Stranger n = 182; Oxtr 1-/-
    Partner n = 160; Oxtr 1-/- Stranger n = 115" and "n = 187 ... 195 ... 150 ... 121"); Supp. Fig.
    9c legend (WT 485 and 542 traces); Methods, Photometry Analysis, paragraph 3 ("For strikes and
    chamber transitions, we excluded timestamps in which a strike or chamber transition occurred
    within the 2 s baseline period").
  why: The dataset gives 185, 197, 159 and 120 female entry traces under the code's filter and 112,
    147, 102 and 76 under the Methods' filter; male entries 506 and 553 against 284 and 327, for
    the legend's 485 and 542. The outcome of fig2i-k depends on the choice. Under the Methods'
    filter the genotype by stimulus term of the AUC model has p = 0.015 and the claim is not
    reproduced; under the code's filter it has p = 0.12 and the claim holds.
- claim: supp12a-e-rest-activity-decrease
  asked: 2026-12-10
  question: The criterion reads quiet rest as the onset of "No interaction" states lasting 30 s or
    more, saying the supplement was not read. The legend of Supplementary Fig. 12a defines the
    traces as taken around side-by-side contact lasting 30 s or more (prolonged huddling). Should
    the criterion use side-by-side bouts of 30 s or more, and in which assay?
  passage: Supplementary Fig. 12a legend (supplement, page 24), "GCaMP6m Delta F/F traces were
    extracted surrounding bouts of side-by-side contact lasting 30 seconds or more (prolonged
    huddling), during which time most animals rested or slept. Plotted is the mean of GCaMP6m
    Delta F/F traces (n=560 traces from 37 animals)"; panels b to e compare pre-huddle and
    post-huddle periods.
  why: The criterion blocks the claim if the dataset marks rest otherwise, and the attempt blocked
    it on that clause. Side-by-side bouts of 30 s or more in the PPT number 563 from 37 voles,
    matching the legend's 560 from 37. On them the LME finds a decrease (p = 1e-21), and the
    per-animal change of the medians has t(36) = -1.99, p = 0.054 (AUC t(36) = -2.23, p = 0.032),
    so the outcome under the legend's reading depends on which measure the t test takes.
- claim: supp12o-r-tdtomato-no-motion-artifact
  asked: 2026-12-10
  question: The criterion tests the tdTomato control at AG sniff, non-AG sniff and strike onsets of
    the introduction. The legend of Supplementary Fig. 12o to 12r shows AG sniffs of the
    introduction and strikes of the stranger rejection assay, with no non-AG sniff panel. Should
    the events be AG sniffs of the introduction and strikes of the stranger rejection assay?
  passage: Supplementary Fig. 12 legend (supplement, pages 24 and 25), "o-p, Control tdTomato signal
    ... at the onset of anogenital (AG) sniff bouts during the introduction" and "q-r, Control
    tdTomato signal at the onset of strikes during the stranger rejection assay in females (q: WT
    n=151 traces/8 voles, Oxtr1-/- n=180 traces/11 voles) and males (r: WT n=30 traces/6 voles,
    Oxtr1-/- n=25 traces/3 voles)".
  why: Under the criterion's events the tdTomato peak is below half the GCaMP peak for strikes only
    (0.42; AG sniffs 0.67, non-AG sniffs 0.69), partially reproduced. Under the legend's events
    the stranger rejection strikes (336 female and 55 male traces) give 0.455 and AG sniffs 0.667,
    one of two; the outcome would stay partial, but the count of behaviors in the criterion changes.
E
python -c "import yaml;d=yaml.safe_load(open('questions/long-2026.yaml'));print(len(d['questions']))"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import yaml;d=yaml.safe_load(open('questions/long-2026.yaml'));print(len(d['questions']))
                  ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 125, in safe_load
    return load(stream, SafeLoader)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/__init__.py", line 81, in load
    return loader.get_single_data()
           ~~~~~~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/constructor.py", line 49, in get_single_data
    node = self.get_single_node()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 36, in get_single_node
    document = self.compose_document()
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 55, in compose_document
    node = self.compose_node(None, None)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 84, in compose_node
    node = self.compose_mapping_node(anchor)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 133, in compose_mapping_node
    item_value = self.compose_node(node, item_key)
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -i 's/females (q: WT/females (q, WT/; s/males (r: WT/males (r, WT/' questions/long-2026.yaml; python -c "import yaml;d=yaml.safe_load(open('questions/long-2026.yaml'));print(len(d['questions']))"; awk 'NR>30' questions/long-2026.yaml | grep -n ": " | grep -v "^[0-9]*:- claim: \|^[0-9]*:  [a-z]*: "
```

```
4
```

**Agent calls Bash**

```bash
cd  python - <<'E'
p='questions/long-2026.yaml'; s=open(p).read()
old=s[s.index('    tdTomato signal at the onset of strikes during the stranger rejection assay in females (q, WT'):s.index('  why: Under the criterion')]
new='''    tdTomato signal at the onset of strikes during the stranger rejection assay", with 151 and 180
    female traces (WT, Oxtr 1-/-) and 30 and 25 male traces.
'''
s=s.replace(old,new); open(p,'w').write(s)
E
sed -n 65,80p questions/long-2026.yaml; python -c "import yaml;d=yaml.safe_load(open('questions/long-2026.yaml'));print(len(d['questions']))"
```

```
- claim: supp12o-r-tdtomato-no-motion-artifact
  asked: 2026-12-10
  question: The criterion tests the tdTomato control at AG sniff, non-AG sniff and strike onsets of
    the introduction. The legend of Supplementary Fig. 12o to 12r shows AG sniffs of the
    introduction and strikes of the stranger rejection assay, with no non-AG sniff panel. Should
    the events be AG sniffs of the introduction and strikes of the stranger rejection assay?
  passage: Supplementary Fig. 12 legend (supplement, pages 24 and 25), "o-p, Control tdTomato signal
    ... at the onset of anogenital (AG) sniff bouts during the introduction" and "q-r, Control
    tdTomato signal at the onset of strikes during the stranger rejection assay", with 151 and 180
    female traces (WT, Oxtr 1-/-) and 30 and 25 male traces.
  why: Under the criterion's events the tdTomato peak is below half the GCaMP peak for strikes only
    (0.42; AG sniffs 0.67, non-AG sniffs 0.69), partially reproduced. Under the legend's events
    the stranger rejection strikes (336 female and 55 male traces) give 0.455 and AG sniffs 0.667,
    one of two; the outcome would stay partial, but the count of behaviors in the criterion changes.
4
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/long-2026/reproduce_long_2026.ipynb'))
for i in [92,110]:
    for o in nb['cells'][i].get('outputs',[]):
        t=''.join(o.get('text',''))
        print('\n'.join(l for l in t.splitlines() if 'traces' in l)[:1500])
E
```

```
=== entries, rule methods: traces {('MU', 'partner'): 102, ('MU', 'stranger'): 76, ('WT', 'partner'): 112, ('WT', 'stranger'): 147} outliers 3 (legend: 184, 182, 160, 115)
=== entries, rule code: traces {('MU', 'partner'): 159, ('MU', 'stranger'): 120, ('WT', 'partner'): 185, ('WT', 'stranger'): 197} outliers 8 (legend: 184, 182, 160, 115)
=== entry, rule methods, grouping grp: traces {('PPref', 'partner'): 71, ('PPref', 'stranger'): 71, ('SPref', 'partner'): 42, ('SPref', 'stranger'): 48, ('WT', 'partner'): 284, ('WT', 'stranger'): 327}
=== entry, rule methods, grouping geno: traces {('MU', 'partner'): 113, ('MU', 'stranger'): 119, ('WT', 'partner'): 284, ('WT', 'stranger'): 327}
=== entry, rule code, grouping grp: traces {('PPref', 'partner'): 105, ('PPref', 'stranger'): 115, ('SPref', 'partner'): 67, ('SPref', 'stranger'): 62, ('WT', 'partner'): 506, ('WT', 'stranger'): 553}
=== entry, rule code, grouping geno: traces {('MU', 'partner'): 172, ('MU', 'stranger'): 177, ('WT', 'partner'): 506, ('WT', 'stranger'): 553}
=== exit, rule methods, grouping grp: traces {('PPref', 'partner'): 103, ('PPref', 'stranger'): 109, ('SPref', 'partner'): 50, ('SPref', 'stranger'): 66, ('WT', 'partner'): 451, ('WT', 'stranger'): 534}
=== exit, rule methods, grouping geno: traces {('MU', 'partner'): 153, ('MU', 'stranger'): 175, ('WT', 'partner'): 451, ('WT', 'stranger'): 534}
=== exit, rule code, grouping grp: traces {('PPref', 'partner'): 105, ('PPref', 'stranger'): 116, ('SPref', 'partner'): 59, ('SPref', 'stranger'): 67, ('WT', 'partner'): 494, ('WT', 'stranger'): 569}
=== exit, rule code, grouping geno: traces {('MU', 'partner'): 164, ('MU', 'stranger'): 183, ('WT', 'partner'): 494, ('WT', 'stranger'): 569}
```

**Agent calls Bash**

```bash
cd  ls schemas 2>/dev/null | head; grep -l "verifications:" attempts/*.yaml | head -3; python - <<'E'
import json,glob
for f in glob.glob('schemas/*attempt*'):
    s=json.load(open(f)); v=s['properties'].get('verifications'); print(f); print(json.dumps(v,indent=1)[:3000])
    defs=s.get('$defs',{}) or s.get('definitions',{})
    for k in defs:
        if 'verif' in k.lower() or 'round' in k.lower(): print(k, json.dumps(defs[k],indent=1)[:3000])
E
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
attempts/adams-2017-01.yaml
attempts/alasfour-2024-01.yaml
attempts/allen-2026-01.yaml
schemas/attempt.schema.json
{
 "type": "array",
 "items": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "date",
   "kind",
   "by",
   "results"
  ],
[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -A12 "^verifications:" attempts/allen-2026-01.yaml | head -30; grep -n "verifier-1\|transcripts" attempts/allen-2026-01.yaml | head
```

```
606:verifications:
607-- date: '2026-11-25'
608-  kind: agent
609-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
610-  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper module
611-    and the claims file, with the paper's full text. The verifier checked the Dryad file list for the blocked
612-    claims and tested the statistics helpers (dunnett_t3, welch_anova) against independent checks. It had no
613-    attempt record and took the claims from the claims file. Its report is transcripts/allen-2026/verifier-1-report.md.
614-  results:
615-  - claim: fig1b-metabolic-rate
616-    agrees: true
617-    outcome: reproduced
618-    reason: Means 16.88, 18.93 and 23.88, and +41.5%, are all within tolerance. ANOVA p = 0.0375; Tukey control
350:    from the deposited ExN50.stats; 69,368 transcripts after the filter of the deposited script (reading
353:    (the file's num_genes), not over all 902,413 transcripts; it is probably how the paper got 476, but
512:    filter then gives 67,088 transcripts on the 15 columns so named, or 66,006 on the 14 optic lobe columns,
613:    attempt record and took the claims from the claims file. Its report is transcripts/allen-2026/verifier-1-report.md.
777:    reason: Within tolerance, 902,413 transcripts, E78N50 2038, N50 475.5, and 69,368 transcripts after filtering
778:      under reading (a). The mapping rate is not deposited. (Problem 9) N50 of all transcripts is taken as
779:      ExN50 at E100, which covers 610,324 expressed genes, not the 902,413 transcripts; it probably matches
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/long-2026-01.yaml'))
s=yaml.safe_dump(d, sort_keys=False, width=110, allow_unicode=True)
open('/tmp/claude-1001/rt.yaml','w').write(s)
E
diff attempts/long-2026-01.yaml $TMPDIR/rt.yaml | head -20; diff attempts/long-2026-01.yaml $TMPDIR/rt.yaml | wc -l
```

```
24,26c24,26
< - what: 'Method details only, no data: the conversion of BORIS times to video frame times (getInterpTimes.m),
<     the event filter (transitionExportV2.m) and the panel settings of figure_1.m, read to settle details
<     the claims file leaves open.'
---
> - what: 'Method details only, no data: the conversion of BORIS times to video frame times (getInterpTimes.m), the
>     event filter (transitionExportV2.m) and the panel settings of figure_1.m, read to settle details the claims
>     file leaves open.'
33,42c33,41
<   notes: 'Introduction voles after the exclusions: WT female 8, MU female 9, WT male 11, MU male 9, as
<     Fig. 1f. AG sniff traces 268, 160, 219, 259 (FWT, FMU, MWT, MMU), within 1% of the expected 269, 160,
<     219, 257. Variant, the counts printed under Fig. 1n (393, 272, 358, 435): the AG counts are 32% to 41%
<     below them, and the non-AG sniff traces (393, 276, 361, 437) match them within 1.5%. Totals 906 AG and
<     1467 non-AG traces, against the 905 and 1458 that the paper''s F df imply. What the answer changed: the
<     criterion first expected the Fig. 1n counts, and the outcome was partially reproduced. The question asked
<     whether the legend''s two count lists are swapped; the reader agreed (questions/long-2026.yaml) and amended
<     the criterion to expect the Fig. 1q counts, with the Fig. 1n counts as a variant, so the outcome is now
<     reproduced. Per-group median percent social time 28.6, 9.9, 13.2, 28.1 against the supplement''s 30.4,
<     9.3, 13.0, 28.6.'
---
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  date -u; cat > $TMPDIR/dev/rec.py <<'PYEOF'
import yaml
P='attempts/long-2026-01.yaml'
d=yaml.safe_load(open(P))
O={o['claim']:o for o in d['outcomes']}
CLK=O['dataset-groups-link']['deviations'][0]
LME_DEV=O['fig1j-contact-breakdown']['deviations'][1]

o=O['survival-auc-predicts-latency-wt-males']
o['outcome']='not_reproduced'; o.pop('blocked_by',None)
o['notes']=('Mixed-effects Cox regression (the helper\'s coxme), 37 voles. Sex by genotype by AUC term: (a)(i) z = -0.14, '
 'p = 0.89; (a)(ii) z = -0.33, p = 0.74; (b)(i) z = -0.53, p = 0.60; (b)(ii) z = -1.28, p = 0.20; paper z = -3.03, p = 0.0024. '
 'WT male AUC hazard ratio 0.84 to 0.88 (Sidak p 0.00056 to 0.27), MU male 0.84 to 0.93 (Sidak p 0.0084 to 0.13); '
 'WT female 0.855, Sidak p = 0.045 under (a)(i). Vole variance 0.04 to 0.065. Cox stratified by vole, a variant: three-way '
 'p = 0.46 to 0.80. The model is checked on simulated data (matches statsmodels with the variance fixed near 0, recovers '
 'a variance of 0.41 for a sample variance of 0.44), not against R. First round: blocked as not runnable; the verifier '
 'asked for a coxme or frailty fit, which is now run.')
o['deviations']=[CLK,
 'The paper\'s R coxme model is implemented in the helper (normal random intercept per vole, penalized partial likelihood, '
 'Laplace approximation for the variance) with Breslow ties in place of Efron\'s; effects coding for sex and genotype and '
 'a standardized AUC.']

o=O['supp6-female-mating-no-genotype-difference']
o['notes']=('WT 8, MU 10 females. Percent time t tests p = 0.38 to 0.82 (Welch and Mann-Whitney similar). Generalized Poisson '
 'GLM on counts, the criterion\'s test: side-by-side events p = 0.040 (medians 120.5 WT, 79.5 MU); other counts p = 0.14 to 0.90. '
 'Variants for the side-by-side count: negative binomial GLM p = 0.031; permutation test of the mean difference p = 0.083 '
 '(0.077 to 0.085 over five seeds). Supplementary File 1 (sheet S6) tests only the numbers of social and mating bouts, not '
 'this count; without it the claim would hold.')
o['deviations'][1]=('Student t, Welch and Mann-Whitney tests are all shown; the generalized Poisson GLM is statsmodels\' '
 'GeneralizedPoisson (p = 1); a negative binomial GLM and a permutation test are shown as variants for the counts.')

o=O['supp8-male-mating-no-difference']
o['notes']=('WT 12, MU 11. Percent time t tests p = 0.23 to 0.59. Generalized Poisson GLM on counts, the criterion\'s test: '
 'AG sniffs p = 0.016, side-by-side p = 0.047, others 0.28 to 0.79. Variants: negative binomial GLM p = 0.81 and 0.29, '
 'permutation p = 0.80 and 0.25 (0.79 to 0.80 and 0.25 to 0.26 over five seeds), so the two count differences rest on '
 'the generalized Poisson GLM alone. Neural (non-AG, AG, side-by-side, mount without the 2 s rule): p = 0.15 to 0.89; with '
 'the rule, 2 mounts remain. The supplement tests percent time, bouts and neural measures only.')

o=O['supp6g-l-mounting-activity-decrease']
o['notes']=('Reading (A), the split that gives the paper\'s counts (mount directly followed by an intromission and not directly '
 'preceded by one, against a mount not followed by one; no 2 s rule): with intromission 26 WT and 16 MU traces from 3 and 3 voles, '
 'without 237 and 247 from 7 and 7 (Supp. Fig. 6g, 6j: 26/3, 16/3, 233/7, 244/7); 203 mounts between two intromissions left out. '
 '0 to 2 s: mean z -1.14 vs -0.46, LME on Box-Cox AUC p = 0.0072; 0 to 5 s: -2.27 vs -0.41, p = 2.4e-08. Reading (B), every '
 'mount followed by intromission (245 traces): p = 0.0065 and 2.3e-05. With the 2 s rule (9 with intromission): 0 to 2 s p = 0.30, '
 '0 to 5 s p = 0.0021.')
o['deviations']=[CLK,
 'Assumed: mounts are split by reading (A), which gives the trace counts of Supp. Fig. 6g and 6j, without the 2 s clear baseline; '
 'reading (B) agrees, and the 2 s rule agrees over 0 to 5 s only.']
o['assumed']=True

o=O['fig2i-k-partner-chamber-entry-auc']
o['notes']+=(' The verifier reported that the paper\'s counts fit the code\'s filter; this is asked of a reader '
 '(questions/long-2026.yaml), and the outcome stays as tested on the criterion.')

o=O['supp11y-bb-transition-activity-predicts-preference']
o['outcome']='not_reproduced'
o['notes']=('MU (6): peak vs partner R2 = 0.944, p = 0.0012; vs stranger p = 0.015; AUC p = 0.0069 and 0.041. WT (10): peak vs '
 'stranger R2 = 0.45, p = 0.034; AUC vs stranger R2 = 0.59, p = 0.0098; vs partner p = 0.69 and 0.73. The criterion requires '
 'that no WT regression has p < 0.05, and has no partial clause; the first round recorded partially reproduced, and the '
 'verifier\'s reading is adopted.')

o=O['supp12a-e-rest-activity-decrease']
o['outcome']='blocked'; o['blocked_by']='other'; o.pop('assumed',None)
o['notes']=('Blocked on the criterion\'s own clause: it reads rest as no interaction lasting 30 s or more and is blocked if the '
 'dataset marks rest otherwise; the legend of Supp. Fig. 12a takes side-by-side bouts of 30 s or more (560 traces, 37 animals), '
 'which the dataset marks. Asked of a reader (questions/long-2026.yaml). Criterion\'s reading: introduction 419 onsets, 37 voles, '
 'LME p = 0.41, per-animal change -0.0005, t(36) = -0.44, p = 0.66; all five assays 1181 onsets, 45 voles, LME p = 0.0008, '
 't(44) = -2.95, p = 0.005. Legend\'s reading: PPT 563 bouts from 37 voles; LME with vole and trace p = 1.1e-21; per-animal '
 'change of the medians -0.025, t(36) = -1.99, p = 0.054; of AUC t(36) = -2.23, p = 0.032. Over all five assays 866 bouts from '
 '44 voles, t(43) = -2.50, p = 0.016.')
o['deviations']=[CLK,
 'One random intercept (per trace, and per vole, each shown) in place of the paper\'s two random effects for the criterion\'s '
 'reading; both (statsmodels MixedLM, trace as a variance component within vole) for the legend\'s reading.']

o=O['supp12f-m-assay-start-increase']
o['outcome']='not_reproduced'; o['measured']=73.0
o['notes']=('194 animal-assay PETHs from 45 voles, every sample (95.37 Hz) from -10 to 180 s. Constant, the mean of every sample '
 'from -10 to 0 s: 0.0252 (paper 0.0237). Significantly above from the start, at 33% of post-start samples; first gap 46.1 s; '
 'last significant 73.0 s, with the correction over all samples or over the post-start samples only. Against 0.0237: last '
 'significant 87.8 s. One sample per second: 86 s (every-sample constant), 87 s (0.0237), and 100 s only with the constant '
 'taken from the ten whole seconds (0.0229), the first round\'s reading, which the verifier found fragile.')
o['deviations']=[CLK,
 'Every sample is tested and the constant is the mean of every sample from -10 to 0 s, as the criterion defines it; the paper\'s '
 '0.0237 and one sample per second are shown as variants.']

o=O['supp12o-r-tdtomato-no-motion-artifact']
o.pop('assumed',None)
o['notes']=('Both raw channels demodulated as the paper\'s code does; the Delta F/F rebuilt from them gives AG sniff peaks that '
 'correlate r = 0.993 with the stored dFF\'s over 916 traces (mean 3.240 against 3.263). tdTomato/GCaMP mean peak: AG 0.667, '
 'non-AG 0.688, strike 0.421; mean AUC tdTomato 1.4, 11.4, -50 against GCaMP 161, 157, 384. Legend\'s events (variant): '
 'stranger rejection strikes 336 female and 55 male traces (legend 331 and 55), ratio 0.455; AG sniffs 0.667. The event set '
 'is asked of a reader (questions/long-2026.yaml).')
o['deviations']=[CLK,
 'The raw channels are demodulated as the paper\'s code does (preprocessData_withTrimming.m, segSpectrogram.m); the first round\'s '
 'quadrature lock-in, an assumption, is dropped.',
 'Strike onsets are kept when no other strike falls in the 2 s before (Methods).']

o=O['supp4e-k-mutant-males-no-strikes']
o['notes']=o['notes'].replace('degenerate since every MU count is\n    0','degenerate')
F=d['findings']
for f in F:
    if f['kind']=='methods_unavailable':
        f['statement']=('Questions for the authors. (1) Supp. Fig. 12a to e: which assay and measure enter the per-animal t test? '
          'Side-by-side bouts of 30 s or more in the PPT give the legend\'s 563 traces from 37 voles; the decrease holds in the LME '
          '(p = 1e-21) and in the per-animal change of AUC (p = 0.032) but not of the medians (p = 0.054). (2) Supp. Fig. 6g to l: '
          'how were mounts split by progress to intromission? Assumed: a mount directly followed by an intromission and not '
          'directly preceded by one, which gives the legend\'s counts. (3) Results, last paragraph of the section on trajectories: '
          'how was the 73.8% of side-by-side events preceded by sniffs computed? No reading tried gives more than 61%. (4) The '
          'survival regressions\' R code is not released, nor which bouts count as initiated by sniffing.')
yaml.safe_dump(d, open(P,'w'), sort_keys=False, width=100, allow_unicode=True)
PYEOF
python $TMPDIR/dev/rec.py && grep -n "degenerate" attempts/long-2026-01.yaml
```

```
Thu Dec 10 10:53:08 UTC 2026
151:    p = 0.0008. Reading (a), generalized Poisson GLM: z = 0, p = 1, degenerate since every MU count is
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev/ver.py <<'PYEOF'
import yaml, re
P='attempts/long-2026-01.yaml'
d=yaml.safe_load(open(P))
rep=open('transcripts/long-2026/verifier-1-report.md').read()
rows=re.findall(r"^\| ([a-z0-9-]+) \| ([^|]+) \| ([^\n]+) \|$", rep, re.M)
V={c:(o.strip(),r.strip()) for c,o,r in rows}
assert len(V)==50, len(V)
author_r1={'supp6g-l-mounting-activity-decrease':'reproduced','supp11y-bb-transition-activity-predicts-preference':'partially_reproduced',
 'supp12a-e-rest-activity-decrease':'not_reproduced','survival-auc-predicts-latency-wt-males':'blocked',
 'supp12f-m-assay-start-increase':'reproduced'}
def norm(o):
    o=o.split(' (')[0].strip()
    return o
resp={
 'survival-auc-predicts-latency-wt-males':'Added the output asked for: the helper now fits the mixed-effects Cox model as coxme does (normal random intercept per vole, Laplace approximation, Breslow ties), checked on simulated data. The three-way term has p = 0.20 to 0.89 under all four readings, so the outcome changes from blocked to not reproduced.',
 'supp6-female-mating-no-genotype-difference':'Added a negative binomial GLM and a permutation test for every count (problem 5). The side-by-side count gives p = 0.031 and 0.083 (0.077 to 0.085 over five seeds). The outcome stays on the criterion\'s generalized Poisson GLM; the notes say the difference is fragile and that Supplementary File 1 tests only bout numbers.',
 'supp8-male-mating-no-difference':'Added a negative binomial GLM and a permutation test for every count (problem 5); neither finds the AG sniff or side-by-side count differences (p = 0.25 to 0.81). The outcome stays on the criterion\'s generalized Poisson GLM, with this in the notes.',
 'supp6g-l-mounting-activity-decrease':'Added the per-session counts of mounts directly followed by intromission (problem 4). Directly adjacent gives the same 245; a mount directly followed by an intromission and not directly preceded by one gives 26 and 16 traces from 3 and 3 voles, the legend\'s counts exactly, with 237 and 247 without (legend 233, 244). That split is adopted, as an assumption, and the claim holds over both windows (p = 0.0072 and 2.4e-08); the old split also holds. The outcome stays reproduced.',
 'supp11y-bb-transition-activity-predicts-preference':'Agreed: the criterion has no partial clause. Changed to not reproduced.',
 'supp12a-e-rest-activity-decrease':'Agreed: changed to blocked (other), on the criterion\'s clause that blocks the claim if the dataset marks rest otherwise. The legend\'s reading is run as a variant: side-by-side bouts of 30 s or more in the PPT give 563 traces from 37 voles (legend 560 from 37), with the LME decrease p = 1e-21 and the per-animal t test p = 0.054 (medians) and 0.032 (AUC). Added a question for a reader (problem 2).',
 'supp12f-m-assay-start-increase':'Added the output asked for (problem 6): Benjamini-Yekutieli over every sample, over all samples and over those after the start. With the constant as the mean of every pre-start sample (0.0252; the ten whole seconds gave 0.0229) the last significant point is 73.0 s, and 87.8 s against 0.0237. The outcome changes to not reproduced.',
 'supp12o-r-tdtomato-no-motion-artifact':'Replaced the lock-in with the paper\'s own demodulation, read from its code; the Delta F/F rebuilt from the two channels matches the stored dFF at AG sniff peaks (r = 0.993). Ratios are now 0.667, 0.688 and 0.421, still partial. Added stranger rejection strikes as a variant (ratio 0.455) and a question for a reader on the event set (problem 3). The outcome no longer rests on an assumption.',
 'fig2i-k-partner-chamber-entry-auc':'Kept on the criterion\'s Methods filter; added a question for a reader on the filter, covering fig2l-n and supp9c-f too (problem 1).',
 'fig2l-n-mutant-female-stranger-exit-activity':'No change; the filter is asked of a reader with fig2i-k (problem 1).',
 'supp9c-f-male-chamber-transitions':'No change; the filter is asked of a reader with fig2i-k (problem 1).',
 'supp4e-k-mutant-males-no-strikes':'The notebook now prints that the generalized Poisson fit is degenerate (problem 7).',
 'fig1m-markov-ag-to-side-by-side':'No change (problem 9: states scored during intervention are kept; the F values match the supplement).',
}
results=[]
for c,(vo,vr) in V.items():
    a=author_r1.get(c, next(o['outcome'] for o in d['outcomes'] if o['claim']==c))
    vn=norm(vo).replace(' ','_')
    r=dict(claim=c, agrees=(vn==a), outcome=vn, reason=vr.replace('**','').replace('`',''))
    if c in resp: r['response']=resp[c]
    results.append(r)
for r in results:
    if r['claim']=='supp12f-m-assay-start-increase':
        r['reason']+=' (The verifier marked this outcome as fragile.)'
v=dict(date='2026-12-10', kind='agent', by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed=('The first executed notebook with the conclusion cells and the summary removed (cell 0 still held the outcome table), the helper '
  'module and the claims file, with the paper\'s full text. The verifier tested V.lme, _ri_fit, rm_anova_2x2, mad_outlier, media_to_clock '
  'and V.genpoisson on synthetic data and checked the archive\'s asset list. Its report is transcripts/long-2026/verifier-1-report.md. '
  'Problems it raised that bear on no single claim: the Sidak post hoc tests after the RM ANOVA use separate t tests, not the pooled '
  'error (problem 8; the deviation says so, unchanged); cell 0 held the author\'s outcomes (problem 11; the header table now says only '
  'tested or blocked); cell 88 computed an unused table (problem 12; removed).'),
 results=results)
d['verifications']=[v]
yaml.safe_dump(d, open(P,'w'), sort_keys=False, width=100, allow_unicode=True)
print(sum(not r['agrees'] for r in results), [r['claim'] for r in results if not r['agrees']])
PYEOF
python $TMPDIR/dev/ver.py
```

```
3 ['supp6g-l-mounting-activity-decrease', 'supp11y-bb-transition-activity-predicts-preference', 'supp12a-e-rest-activity-decrease']
```

**Agent calls Bash**

```bash
cd  python tools/entry.py check entries/long-2026 2>&1 | tail -8; python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/long-2026-01.yaml'))
from collections import Counter
print(Counter(o['outcome'] for o in d['outcomes']))
print(Counter(r['outcome'] for r in d['verifications'][0]['results']))
E
```

```
0 error(s)
Counter({'reproduced': 30, 'not_reproduced': 10, 'partially_reproduced': 9, 'blocked': 1})
Counter({'reproduced': 30, 'partially_reproduced': 10, 'not_reproduced': 8, 'blocked': 2})
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
P='attempts/long-2026-01.yaml'
d=yaml.safe_load(open(P))
d['inputs'][0]['what']=('Method details only, no data: the conversion of BORIS times to video frame times (getInterpTimes.m), the event '
 'filter (transitionExportV2.m), the panel settings of figure_1.m and the demodulation of the raw photometry channels '
 '(preprocessData_withTrimming.m, segSpectrogram.m), read to settle details the claims file leaves open.')
for o in d['outcomes']:
    if o['claim'] in ('fig2l-n-mutant-female-stranger-exit-activity','supp9c-f-male-chamber-transitions'):
        o['notes']+=' Which filter is the main reading is asked of a reader with fig2i-k (questions/long-2026.yaml).'
yaml.safe_dump(d, open(P,'w'), sort_keys=False, width=100, allow_unicode=True)
E
python tools/entry.py check entries/long-2026 2>&1 | tail -2; date -u; time python tools/entry.py all entries/long-2026 2>&1 | tail -4; date -u
```

```
0 error(s)
Thu Dec 10 10:54:08 UTC 2026
Installed kernelspec registry-long-2026 in executed/long-2026/.venv/share/jupyter/kernels/registry-long-2026
0 error(s)
pass  reproduce_long_2026.ipynb  (1341 s)

real	22m33.861s
user	14m23.721s
sys	0m38.048s
Thu Dec 10 11:16:42 UTC 2026
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json,re
nb=json.load(open('executed/long-2026/reproduce_long_2026.ipynb'))
def out(i): return ''.join(''.join(o.get('text','')) for o in nb['cells'][i].get('outputs',[]))
checks={46:["z = -0.14, p = 0.891","z = -1.28, p = 0.201"],66:["0.0306","0.0826"],69:["p = 0.00715","p = 2.38e-08"],98:["0.8074","0.2511"],
 163:["t(36) = -1.99, p = 0.0541","563 onsets from 37"],166:["last significant 73.03 s","last significant 87.80 s","last significant second 100"],
 169:["r = 0.993","0.421","0.455"],157:["p = 0.034","p = 0.0098"]}
for i,ks in checks.items():
    o=out(i); print(i,[k in o for k in ks])
print([c.get('outputs') and any(x.get('output_type')=='error' for x in c['outputs']) for c in nb['cells'] if c['cell_type']=='code'].count(True))
E
python tools/entry.py handover entries/long-2026 2>&1 | tail -2
```

```
46 [True, True]
66 [True, True]
69 [True, True]
98 [True, True]
163 [True, True]
166 [True, True, True]
169 [True, True, True]
157 [False, False]
0
wrote executed/long-2026/handover
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import json
nb=json.load(open('executed/long-2026/reproduce_long_2026.ipynb'))
print(''.join(''.join(o.get('text','')) for o in nb['cells'][157].get('outputs',[])))
E
```

```
peak_bc, MU (n 6): transition mean vs Huddle_partner: slope -230.529, R2 = 0.944, p = 0.00118
peak_bc, MU (n 6): transition mean vs Huddle_stranger: slope 72.188, R2 = 0.808, p = 0.01475
peak_bc, WT (n 10): transition mean vs Huddle_partner: slope 7.062, R2 = 0.021, p = 0.6886
peak_bc, WT (n 10): transition mean vs Huddle_stranger: slope 4.512, R2 = 0.450, p = 0.03375
auc_bc, MU (n 6): transition mean vs Huddle_partner: slope -9.976, R2 = 0.867, p = 0.006918
auc_bc, MU (n 6): transition mean vs Huddle_stranger: slope 3.008, R2 = 0.688, p = 0.04105
auc_bc, WT (n 10): transition mean vs Huddle_partner: slope -0.265, R2 = 0.015, p = 0.7346
auc_bc, WT (n 10): transition mean vs Huddle_stranger: slope 0.228, R2 = 0.587, p = 0.009756
```

**Agent calls Bash**

```bash
cd  git status --short; date -u
```

```
M attempts/long-2026-01.yaml
 M entries/long-2026/README.md
 M entries/long-2026/entry.yaml
 M entries/long-2026/reproduce_long_2026.ipynb
 M entries/long-2026/voles.py
 M questions/long-2026.yaml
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
?? scripts
Thu Dec 10 11:17:18 UTC 2026
```

**Agent**

I've worked through all twelve points in the round-1 report. Five outcomes changed. Counts are now 30 reproduced, 9 partially reproduced, 10 not reproduced and 1 blocked; before they were 31, 10, 8 and 1. The entry re-ran cleanly with `tools/entry.py all` (0 errors, 1341 s, about 22 minutes), and every conclusion was checked against the new outputs. The handover package is rebuilt and nothing is committed.

**Outcome changes**

| Claim | Before | Now | Why |
|---|---|---|---|
| `survival-auc-predicts-latency-wt-males` | blocked | not reproduced | I implemented the paper's mixed-effects Cox model the way R's coxme fits it, and checked it on simulated data. The sex × genotype × AUC term has p = 0.20 to 0.89 across all four readings; the paper reports z = −3.03, p = 0.0024. |
| `supp11y-bb-…` | partially reproduced | not reproduced | The verifier was right: some WT regressions are significant (p = 0.034 and 0.0098), and the criterion has no partial clause. |
| `supp12a-e-rest-activity-decrease` | not reproduced | blocked (other) | The criterion says to block if the dataset marks rest otherwise. The paper's legend defines rest as side-by-side bouts of 30 s or more, which the dataset does mark. |
| `supp12f-m-assay-start-increase` | reproduced | not reproduced | Testing every sample, with the pre-start mean taken over every sample (0.0252), the last significant point is 73.0 s, outside 100 ± 10. Against the paper's 0.0237 it is 87.8 s. The old 100 s came from a 10-point constant. |
| `supp12o-r-tdtomato-…` | partially reproduced (assumed) | partially reproduced | Same outcome, no longer resting on an assumption (see below). |

`supp6g-l` stays reproduced, against the verifier's partial. One split rule matches the paper's trace counts exactly: a mount directly followed by an intromission and not directly preceded by one. It gives 26/3 and 16/3, and 237 and 247 without, against the legend's 233 and 244. Under that split the claim holds over both windows (p = 0.0072 and 2.4e-08). It is still marked as an assumption.

**Added or corrected**
- **tdTomato demodulation:** I fetched the paper's preprocessing code and replaced my lock-in with its exact method. A Delta F/F rebuilt from the two raw channels gives AG sniff peaks that correlate r = 0.993 with the stored dFF's. I also added stranger-rejection strikes, the legend's event set, as a variant: ratio 0.455 against the legend's counts.
- **Rest under the paper's definition:** PPT side-by-side bouts give 563 traces from 37 voles (paper: 560 from 37). The mixed-model decrease is p = 1e-21. The per-animal t test gives p = 0.054 on medians and 0.032 on AUC.
- **Count tests in `supp6` and `supp8`:** I added negative-binomial and permutation versions. Both outcomes stay not reproduced under the criterion's generalized Poisson GLM, and the notes say how fragile that is. The `supp8` count differences disappear in both added tests (p = 0.25 to 0.81). For `supp6`, the negative binomial GLM agrees (p = 0.031) and the permutation test does not (p = 0.083).
- **Smaller fixes:** the strike GLM is now labelled degenerate; the unused `pa_all` table is removed; the header table only says which claims are tested or blocked, and outcomes appear only in the summary.
- **Records:**
  - Three questions for a reader added to `questions/long-2026.yaml`: the chamber-transition filter (fig2i-k, with fig2l-n and supp9c-f), the definition of rest, and the tdTomato event set.
  - The round-1 verification is recorded in the attempt record.
  - The README, the record notes and deviations, the inputs and the `methods_unavailable` finding are updated.

**Not done**
- **Pooled-error post hocs and Markov intervention states (problems 8 and 9):** I left these unchanged. The verifier marked neither as affecting a conclusion, and the deviation already states the post hoc choice.
- **fig2i-k:** this stays not reproduced on the criterion's filter. The verifier agreed with that outcome; the question about the filter is now with a reader.
- **The coxme check:** it was not run against R, which isn't available here; this is stated in the notes.
- **Stray files:** the working tree has untracked dotfiles and directories (`.bashrc`, `.idea`, `scripts` and others) that I didn't create. I left them alone.

## End of run

87 turns, 105 minutes, $6.69 at API prices, result: success.
