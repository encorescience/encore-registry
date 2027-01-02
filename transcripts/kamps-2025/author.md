# kamps-2025 · author · run 53272855045

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; cat docs/protocol.md; ls entries paper claims attempts; nproc; free -g
```

```
<persisted-output>
Output too large (96.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/078aeddd-7f23-44c5-b4d1-6a97c11ede72/tool-results/belob48nj.txt

Preview (first 2KB):
Sat Jan  2 08:56:41 UTC 2027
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

**Agent calls Bash**

```bash
cat claims/kamps-2025.yaml; cat README.md docs/design.md docs/archives/openneuro.md; ls -R entries/fouke-2025 paper | head -50
```

```
<persisted-output>
Output too large (109.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/078aeddd-7f23-44c5-b4d1-6a97c11ede72/tool-results/bplbxvcx3.txt

Preview (first 2KB):
# Claims for Kamps, Chen, Kanwisher & Saxe (2025), "Representation of navigational affordances and
# ego-motion in the occipital place area", Imaging Neuroscience, doi:10.1162/imag_a_00424,
# tested on OPENNEURO:ds005783.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The article as served by PubMed Central (PMC12319941, JATS flattened to text), with
# Methods, and its supplement (PDF, 6 pages: deviations from the preregistration, Supplemental
# Figures 1 to 4 and the preregistered analyses). No PDF of the article was supplied; Figures 2 to 6
# were viewed on PubMed Central. The supplement exists only as a PDF, so quotes whose source starts
# with "Supplement" are checked against text extracted from that PDF, not against the article text.
#
# CODE READ. OSF project 6yehp, component 6mbrc (no commits; files by name, date and sha256):
# stats_affordance.R (2024-04-30, 0827ad92), stats_egomotion.R (2024-04-30, 70b42e39),
# stats_expectation.R (2024-04-30, 198f579c), runANA.m (stimulus presentation, 2024-03-05, 03183e19),
# data_dictionary.xlsx (2024-03-06, 13d3e89e) and the preregistration with both amendments
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l docs/protocol.md; sed -n 30,330p docs/protocol.md | cut -c1-2000 | head -c 29000
```

```
879 docs/protocol.md
write the claims file. The other runs are made with the
[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
`author`, `author-answers` when a reader answered a question on the claims
file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
transcript and final report are kept in
[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
pipeline is described in [pipeline.md](pipeline.md).

## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
wc claims/kamps-2025.yaml; head -c 29500 claims/kamps-2025.yaml
```

```
1379 12544 81559 claims/kamps-2025.yaml
# Claims for Kamps, Chen, Kanwisher & Saxe (2025), "Representation of navigational affordances and
# ego-motion in the occipital place area", Imaging Neuroscience, doi:10.1162/imag_a_00424,
# tested on OPENNEURO:ds005783.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The article as served by PubMed Central (PMC12319941, JATS flattened to text), with
# Methods, and its supplement (PDF, 6 pages: deviations from the preregistration, Supplemental
# Figures 1 to 4 and the preregistered analyses). No PDF of the article was supplied; Figures 2 to 6
# were viewed on PubMed Central. The supplement exists only as a PDF, so quotes whose source starts
# with "Supplement" are checked against text extracted from that PDF, not against the article text.
#
# CODE READ. OSF project 6yehp, component 6mbrc (no commits; files by name, date and sha256):
# stats_affordance.R (2024-04-30, 0827ad92), stats_egomotion.R (2024-04-30, 70b42e39),
# stats_expectation.R (2024-04-30, 198f579c), runANA.m (stimulus presentation, 2024-03-05, 03183e19),
# data_dictionary.xlsx (2024-03-06, 13d3e89e) and the preregistration with both amendments
# (PreregExp1_3-1-23.docx, 1253cfc4). The R scripts hold the t-tests and ANOVAs only. They start from
# per-participant tables; no code for preprocessing, the GLM, ROI definition or the distances is there.
# Those tables (data/univariate_results.csv, data/multivariate_results.csv) and
[... 437 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,620p docs/protocol.md | head -c 29500
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29400 claims/kamps-2025.yaml | head -c 29000
```

```
t (14) = 1.93, p
    = 0.04)'
  statistics:
  - about: EVC
    test: paired samples t-test, one-tailed
    statistic: t(15) = 4.15
    p: 0.001
    p_relation: <
    n: 16 participants
  - about: OPA
    test: paired samples t-test, one-tailed
    statistic: t(14) = 2.90
    p: 0.006
    n: 15 participants
  - about: PPA
    test: paired samples t-test, one-tailed
    statistic: t(14) = 2.34
    p: 0.02
    n: 15 participants
  - about: MPA
[... 495 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58300 claims/kamps-2025.yaml
```

```
absence, judged on the paper's own test. Reproduced when p is 0.05 or more in both regions; partially
    reproduced when that holds in one region only; not reproduced otherwise. The size of the effect
    is given either way.
- id: fig6c-field-by-region-absent
  statement: The difference between consistent and inconsistent turns shows no significant interaction
    between visual field and scene region.
  source: Results, Integration of navigational affordances and ego-motion, paragraph 3; Figure 6C
  quote: This analysis failed to reveal a significant interaction between visual field and region
    (F (2,28) = 2.70, p = 0.09)
  statistics:
  - test: repeated measures ANOVA, interaction
    statistic: F(2,28) = 2.70
    p: 0.09
  criterion: Shared method A to D and F. The four turn conditions. For each hemisphere, responses
    to turns toward its contralateral side and toward its ipsilateral side, each split into consistent
    (turn toward the door) and inconsistent (turn toward the painting), averaged over hemispheres.
    The consistent minus inconsistent difference per visual field, in a 2 (visual field) x 3 (OPA,
    PPA, MPA) repeated measures ANOVA (F). A claim of absence, judged on the paper's own test. Reproduced
    when the interaction has p of 0.05 or more; not reproduced otherwise. The size of the effect is
    given either way.
[... 394 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 612,879p docs/protocol.md | head -c 29500; date -u
```

```
paper says the files hold. These are for the data owner and the archive,
    on the dataset's page. A mismatch between the files and the paper is about
    the data: it is what a user of the dataset needs to know.
  - **the paper** (`about: paper`): the paper, its methods or its published
    code, with nothing wrong in the files. These are on the paper's page.

  The kinds are `metadata_error`, `data_missing`, `identifier_missing`,
  `format_error` (files that break their own format, such as unsorted spike
  times) and `metadata_insufficient` (a variable without a description or a
  needed mapping), which are about the data; `methods_unavailable`,
  `code_mismatch` (published code that disagrees with the paper or the data)
  and `paper_inconsistency` (the paper disagrees with itself), which are
  about the paper; and `selection_undocumented` and `other`, which can be
  either, so give `about` for these two. In an attempt on several datasets,
  give each finding about the data its `datasets` (their folders, as in the
  claims file).

  Give each finding about the data its `severity`: how much it harms someone
  who uses the dataset. Rate what the finding shows, not how much work it
  took to find.
[... 249 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/archives/openneuro.md; cat papers/datasets/kamps-2025.yaml; ls papers/author-notes questions; find paper entries/fouke-2025 -type f | xargs wc -c; head -c 9000 README.md
```

```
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
  `dataset_description.json`, as DOIs, PubMed links, journal links or bare
  citations. The builder reads DOIs, PubMed ids and Nature links from all of
  them; otherwise give the paper's DOI to the builder (`<id>=<paper DOI>`).
- **Versions.** A snapshot, tagged `1.0.5` (older datasets also have
[... 625 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > ls.py <<'E'
import json,urllib.request
q='{snapshot(datasetId:"ds005783",tag:"1.0.1"){created description{Name DatasetDOI} files(recursive:true){filename size annexed id urls}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json","User-Agent":"generic-client"})
d=json.load(urllib.request.urlopen(r));json.dump(d,open("files.json","w"))
fs=d["data"]["snapshot"]["files"];print(len(fs),sum(f["size"] for f in fs)/1e9)
import re,collections
c=collections.Counter()
for f in fs:c[re.sub(r'\d+','#',f["filename"])]+=1
for k,v in c.most_common(200):print(v,k)
for f in fs:
  if 'sub-' not in f["filename"] or '1002' in f["filename"]:print(f["size"],f["filename"])
print(fs[-1])
E
python3 ls.py; ls ~/.cache/uv 2>/dev/null; df -h . | tail -1; which fsl antsRegistration docker
```

```
Exit code 1
573 24.003537135
124 sub-SAXANA#/func/sub-SAXANA#_task-EXP_run-#_bold.json
124 sub-SAXANA#/func/sub-SAXANA#_task-EXP_run-#_bold.nii.gz
124 sub-SAXANA#/func/sub-SAXANA#_task-EXP_run-#_events.tsv
48 sub-SAXANA#/func/sub-SAXANA#_task-LOC_run-#_bold.json
48 sub-SAXANA#/func/sub-SAXANA#_task-LOC_run-#_bold.nii.gz
48 sub-SAXANA#/func/sub-SAXANA#_task-LOC_run-#_events.tsv
16 sub-SAXANA#/sub-SAXANA#_scans.tsv
16 sub-SAXANA#/anat/sub-SAXANA#_T#w.json
16 sub-SAXANA#/anat/sub-SAXANA#_T#w.nii.gz
1 CHANGES
1 README
1 dataset_description.json
1 .gitattributes
1 participants.tsv
1 task-EXP_bold.json
1 task-LOC_bold.json
1 code/contrasts.tsv
1 .datalad/config
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > meta.py <<'E'
import json,urllib.request,io,sys
fs={f["filename"]:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
def get(n): return urllib.request.urlopen(fs[n]["urls"][0]).read().decode()
for n in ["README","CHANGES","dataset_description.json","participants.tsv","task-EXP_bold.json","task-LOC_bold.json","code/contrasts.tsv","sub-SAXANA1002/sub-SAXANA1002_scans.tsv","sub-SAXANA1002/func/sub-SAXANA1002_task-EXP_run-001_bold.json","sub-SAXANA1002/func/sub-SAXANA1002_task-EXP_run-001_events.tsv","sub-SAXANA1002/func/sub-SAXANA1002_task-LOC_run-001_events.tsv"]:
  print("=====",n);print(get(n))
E
python3 meta.py
python3 - <<'E'
import json,collections
fs=json.load(open("files.json"))["data"]["snapshot"]["files"]
c=collections.defaultdict(lambda:[[],[]])
for f in fs:
  n=f["filename"]
  if n.endswith("bold.nii.gz"):
    c[n[:14]][0 if "EXP" in n else 1].append((n.split("run-")[1][:3],round(f["size"]/1e6)))
for k,v in sorted(c.items()):print(k,len(v[0]),len(v[1]),v)
ids=collections.Counter(f["id"] for f in fs if f["size"]>0);print([ (i,[f["filename"] for f in fs if f["id"]==i]) for i,n in ids.items() if n>1][:20])
E
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; grep -n -i -A12 "Functional data preprocessing\|ROI definition\|^Modeling\|Data exclusion\|Experimental stim\|Design" paper/*.txt | cut -c1-3000 | head -c 24000
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; cat entries/fouke-2025/{entry.yaml,requirements.in,README.md}; cat attempts/fouke-2025-01.yaml | head -c 9000; (pdftotext paper/*.pdf - || uvx --from pdfplumber python -c "
import pdfplumber,glob
for p in pdfplumber.open(glob.glob('paper/*.pdf')[0]).pages: print(p.extract_text())") 2>/dev/null | head -c 12000
```

```
===== README
17 adult participants (17 participants consented to open data sharing and are included here) watched short, ~3s video clips of the first-person perspective of walking through rooms. Rooms had a door on either the left, right, or both, and ego-motion was forward, backward, left or right. Code and stimuli descriptions shared here: https://osf.io/6yehp. We also scanned participants on a dynamic scene, face, and object localizer task.

Main Experiment (EXP)
Experimental stimuli consisted of 14 conditions (Conditions 1-10 are shown in Figure 2; Example stimuli and results from conditions 11-14 are shown in Supplemental Figure 3). All stimuli were created using Unity software and depicted 3 second clips of the first-person experience of walking through scenes. Navigational affordances were manipulated by including an open doorway to either the left side, right side, or both sides. To help control for low-level visual confounds, the non-doorway side always included a distractor object, either a painting (conditions 1-10) or an inverted doorway (conditions 11-14). Furthermore, the textures applied to the painting and the walls through the doorways were counterbalanced, such that each texture appeared equally on either side across the full stimulus set. Ego-motion was manipulated by changing the direction of ego-motion through scene, which could either be forward (conditions 1-3, 11-14), backward (conditions 4-6), a left turn (conditions 7-8) or a right turn (conditions 9-10). To help prevent visual adaptation over the course of the experiment, the 14 experimental conditions were counterbalanced across 8 room types, which differed from one another based on the textures applied to the walls, floor and ceiling, and to a lesser extent, by the size and shape of the doorways and corresponding distractor (Figure 5). Stimuli were presented at 13.1 x 18.6 DVA in an event-related paradigm. Each stimulus was presented for 2.5s, followed by a minimum inter-stimulus-interva
[... 444 more lines not kept]
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > ev.py <<'E'
import json,urllib.request,io,re,collections
import concurrent.futures as cf
from subprocess import run
import csv
fs={f["filename"]:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
names=[n for n in fs if n.endswith("events.tsv") or n.endswith("scans.tsv")]
with cf.ThreadPoolExecutor(16) as ex: txt=dict(zip(names,ex.map(lambda n:urllib.request.urlopen(fs[n]["urls"][0]).read().decode(),names)))
json.dump(txt,open("tsv.json","w"))
for n in sorted(names):
  rows=list(csv.DictReader(io.StringIO(txt[n]),delimiter="\t"))
  if n.endswith("scans.tsv"):
    for r in rows:
      if r["MotionExclusion"]!="FALSE" or r["RepeatSubjectExclusion"]!="FALSE" or r["OtherExclusion"]!="FALSE" : print(n[:14],r["filename"],r["MotionExclusion"],r["MeanFD"][:5],r["RepeatSubjectExclusion"],r["OtherExclusion"],r["OtherExclusionReason"])
    continue
  if "EXP" in n:
    c=collections.Counter()
    for r in rows:
      m=re.match(r"room(\d)_cond(\d+)",r["stimfile"])
      t=r["trial_type"]
      c["ob" if t=="onebacktril" else t if not t.startswith("room") else int(m[2])]+=1
      if t.startswith("room") and m and t!="room"+m[1]: c["MISMATCH"]+=1
    cs=[c[i] for i in range(1,15)]
    last=rows[-1]
    print(n[7:14],n[-14:-11],len(rows),"OK" if cs==[4]*14 else cs,{k:v for k,v in c.items() if not isinstance(k,int)},"last",last["onset"],last["duration"])
  else:
    print(n[7:14],"LOC",n[-14:-11],[r["trial_type"][:3] for r in rows],rows[-1]["onset"],set(r["duration"][:2] for r in rows))
E
python3 ev.py
```

```
Exit code 1
ANA1001 001 130 OK {'nullosevent': 66, 'ob': 4, 'fix': 4} last 455.02 15
ANA1001 002 130 OK {'nullosevent': 66, 'ob': 4, 'fix': 4} last 455 15
ANA1001 003 130 OK {'nullosevent': 66, 'fix': 4, 'ob': 4} last 455 15
ANA1001 004 130 OK {'nullosevent': 66, 'ob': 4, 'fix': 4} last 455.02 15
ANA1001 005 130 OK {'nullosevent': 66, 'ob': 4, 'fix': 4} last 455.01 15
ANA1001 006 130 OK {'nullosevent': 66, 'ob': 4, 'fix': 4} last 455 15
Traceback (most recent call last):
  File "/tmp/claude-1001/w/ev.py", line 26, in <module>
    print(n[7:14],"LOC",n[-14:-11],[r["trial_type"][:3] for r in rows],rows[-1]["onset"],set(r["duration"][:2] for r in rows))
                                                                       ~~~~~~~~^^^^^^^^^
KeyError: 'onset'
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q --python 3.12 v && uv pip install -q --python v/bin/python antspyx nibabel nilearn numpy scipy pandas matplotlib fsspec aiohttp requests scikit-learn statsmodels indexed_gzip 2>&1 | tail -3; v/bin/python -c "import ants;print(ants.__version__)"; cat > hdr.py <<'E'
import json,urllib.request,gzip,struct,time,concurrent.futures as cf,io
import nibabel as nib
fs={f["filename"]:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
import zlib
def h(n):
  r=urllib.request.Request(fs[n]["urls"][0],headers={"Range":"bytes=0-20000"})
  b=zlib.decompressobj(31).decompress(urllib.request.urlopen(r).read())
  x=nib.Nifti1Header.from_fileobj(io.BytesIO(b)); return x.get_data_shape(),tuple(round(float(v),2) for v in x.get_zooms()),str(x.get_data_dtype())
ns=sorted(n for n in fs if n.endswith(".nii.gz"))
import collections
with cf.ThreadPoolExecutor(16) as ex: H=dict(zip(ns,ex.map(h,ns)))
for k,v in collections.Counter((("EXP" if "EXP" in n else "LOC" if "LOC" in n else "T1"),v) for n,v in H.items()).items():print(v,k,[n.split("/")[-1][10:30] for n,w in H.items() if w==k[1]][:12] if v<16 else "")
t=time.time();b=urllib.request.urlopen(fs[ns[1]]["urls"][0]).read();print(len(b)/1e6,time.time()-t);t=time.time();x=gzip.decompress(b);print(len(x)/1e6,time.time()-t)
E
v/bin/python hdr.py
curl -s "https://api.github.com/search/repositories?q=wang+2015+atlas+visual" | head -c 600; for u in "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_T1w.nii.gz" "https://scholar.princeton.edu/napl/resources" "http://web.mit.edu/bcs/nklab/GSS.shtml" "https://osf.io/6yehp" "https://api.github.com/repos/templateflow/tpl-MNI152NLin6Asym/commits?per_page=1"; do echo; echo $u; curl -sIL -m 20 "$u" | egrep -i "^HTTP|length|x-amz-version"; done
```

Result: the fetched text is not kept.

**Agent**

Each run downloads in about 3 s, so preprocessing everything inside one notebook looks feasible. I'm fixing the event parser and searching for the atlas in parallel.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import json,csv,io,re,collections
txt=json.load(open("tsv.json"))
for n in sorted(txt):
  rows=list(csv.DictReader(io.StringIO(txt[n].lstrip("\ufeff")),delimiter="\t"))
  if n.endswith("scans.tsv"):
    for r in rows:
      if any(r.get(k,"FALSE")!="FALSE" for k in("MotionExclusion","RepeatSubjectExclusion","OtherExclusion")): print("SCAN",n[7:14],r["filename"][5:],r["MotionExclusion"],r["MeanFD"][:5],r["RepeatSubjectExclusion"],r["OtherExclusion"],r["OtherExclusionReason"])
    continue
  if "EXP" in n:
    c=collections.Counter()
    for r in rows:
      m=re.match(r"room(\d)_cond(\d+)",r["stimfile"] or "");t=r["trial_type"]
      c[t if not t.startswith("room") else int(m[2])]+=1
      if t.startswith("room") and t!="room"+m[1]: c["MISMATCH"]+=1
    cs=[c[i] for i in range(1,15)]; ex={k:v for k,v in c.items() if not isinstance(k,int)}
    if cs!=[4]*14 or len(rows)!=130 or ex.get("onebacktril")!=4: print(n[7:14],n[-14:-11],len(rows),cs,ex,"last",rows[-1])
  else:
    if list(rows[0])!=["onset","duration","trial_type","stimfile"] or len(rows)!=21: print("LOC",n[7:14],n[-14:-11],list(rows[0]),len(rows),rows[0],rows[-1])
E
echo; grep -c . /dev/null; python3 - <<'E'
import json
t=json.load(open("tsv.json"))
for k in ("sub-SAXANA1001/func/sub-SAXANA1001_task-LOC_run-001_events.tsv","sub-SAXANA1008/func/sub-SAXANA1008_task-LOC_run-001_events.tsv"):print(repr(t[k][:900]))
E
```

```
ANA1005 005 118 [4, 4, 4, 4, 4, 3, 4, 3, 4, 3, 4, 4, 4, 3] {'nullosevent': 59, 'onebacktril': 4, 'fix': 3} last {'onset': '419.02', 'duration': '1', 'trial_type': 'fix', 'stimfile': 'fix'}
ANA1006 004 118 [4, 3, 4, 4, 3, 4, 3, 4, 3, 4, 4, 4, 4, 4] {'nullosevent': 59, 'onebacktril': 3, 'fix': 4} last {'onset': '417.01', 'duration': '2.5', 'trial_type': 'room8', 'stimfile': 'room8_cond12_A_right.mov'}
SCAN ANA1007 sub-SAXANA1007_task-LOC_run-001_bold.nii.gz TRUE 0.416 FALSE FALSE n/a
SCAN ANA1007 sub-SAXANA1007_task-EXP_run-003_bold.nii.gz TRUE 0.444 FALSE FALSE n/a
SCAN ANA1007 sub-SAXANA1007_task-EXP_run-004_bold.nii.gz TRUE 0.355 FALSE FALSE n/a
SCAN ANA1007 sub-SAXANA1007_task-LOC_run-002_bold.nii.gz TRUE 0.545 FALSE FALSE n/a
SCAN ANA1007 sub-SAXANA1007_task-EXP_run-005_bold.nii.gz TRUE 0.372 FALSE FALSE n/a
SCAN ANA1012 sub-SAXANA1012_task-EXP_run-004_bold.nii.gz TRUE 0.309 FALSE FALSE n/a
SCAN ANA1012 sub-SAXANA1012_task-EXP_run-005_bold.nii.gz TRUE 0.310 FALSE FALSE n/a
SCAN ANA1012 sub-SAXANA1012_task-EXP_run-006_bold.nii.gz TRUE 0.304 FALSE FALSE n/a
SCAN ANA1013 sub-SAXANA1013_task-EXP_run-002_bold.nii.gz TRUE 0.386 FALSE FALSE n/a
SCAN ANA1013 sub-SAXANA1013_task-EXP_run-003_bold.nii.gz TRUE 0.605 FALSE FALSE n/a
SCAN ANA1013 sub-SAXANA1013_task-LOC_run-002_bold.nii.gz TRUE 0.391 FALSE FALSE n/a
SCAN ANA1013 sub-SAXANA1013_task-EXP_run-006_bold.nii.gz TRUE 0.375 FALSE FALSE n/a
ANA1014 004 118 [4, 3, 4, 4, 3, 4, 3, 4, 3, 4, 4, 4, 4, 4] {'nullosevent': 59, 'onebacktril': 3, 'fix': 4} last {'onset': '417.01', 'duration': '2.5', 'trial_type': 'room8', 'stimfile': 'room8_cond12_A_right.mov'}
ANA1015 006 118 [4, 3, 4, 4, 4, 3, 4, 4, 4, 4, 4, 3, 4, 4] {'nullosevent': 59, 'onebacktril': 3, 'fix': 3} last {'onset': '417.01', 'duration': '2.5', 'trial_type': 'onebacktril', 'stimfile': 'room7_cond13_A_left.mov'}

0
'\ufeffonset\tduration\ttrial_type\tstimfile\r\n8.82E-05\t15.014\tfixation\tunknown.txt\r\n15.019\t15.071\tfaces\tunknown.txt\r\n30.092\t15.03\tscenes\tu
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; (curl -sL -m 20 http://web.mit.edu/bcs/nklab/GSS.shtml | grep -io 'href="[^"]*"' | head -60) & 
(for u in "https://napl.scholar.princeton.edu/sites/g/files/toruqf3891/files/napl/files/probatlas_v4.zip" "http://scholar.princeton.edu/sites/default/files/napl/files/probatlas_v4.zip" "https://raw.githubusercontent.com/templateflow/tpl-MNI152NLin6Asym/master/template_description.json" "https://files.osf.io/v1/resources/6yehp/providers/osfstorage/" "https://api.osf.io/v2/nodes/?filter\[title\]=wang+2015+atlas"; do echo; echo "$u"; curl -sIL -m 20 "$u" | egrep -i "^HTTP|length|type"; done) & 
(curl -s "https://api.github.com/search/code?q=maxprob_vol_lh" | head -c 300; for q in "probabilistic+maps+visual+topography" "ProbAtlas_v4" "wang+visual+atlas+MNI"; do curl -s "https://api.github.com/search/repositories?q=$q" | grep '"full_name"' | head -5; curl -s "https://zenodo.org/api/records?q=$q&size=5" | python3 -c "import json,sys;[print(h['doi'],h['metadata']['title'][:90]) for h in json.load(sys.stdin)['hits']['hits']]"; done; curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin6Asym/&max-keys=300" | grep -o "<Key>[^<]*" ) & wait
```

**Agent calls WebSearch**

```json
{
 "query": "Wang 2015 probabilistic visual topography atlas maxprob_vol_lh.nii.gz MNI volume github repository \"maxprob_vol\" ProbAtlas_v4 subj_vol_all"
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p atl; (curl -sL -m 60 -o atl/vtpm.mat https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/template/atlas/vtpm/vtpm.mat; ls -l atl/vtpm.mat; curl -s https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/template/atlas/vtpm/README; curl -s https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/template/atlas/vtpm/README.txt|head -40; git ls-remote https://github.com/fieldtrip/fieldtrip HEAD) &
(curl -s https://raw.githubusercontent.com/LenJKiang/atlas-collection/master/docs/PMVT.md | head -60) &
(curl -sL -m 30 -o atl/scene.zip http://web.mit.edu/bcs/nklab/media/GSS/scene_parcels.zip; ls -l atl/scene.zip; unzip -l atl/scene.zip) & 
(curl -s "https://huggingface.co/api/datasets?search=wang2015" | head -c 300) & wait
v/bin/python - <<'E'
import scipy.io as s
m=s.loadmat("atl/vtpm.mat",squeeze_me=True,struct_as_record=False)
for k,v in m.items():
  if k[0]!="_":
    for f in getattr(v,"_fieldnames",[]):
      x=getattr(v,f);print(k,f,getattr(x,"shape",None),x if getattr(x,"size",99)<60 else "")
E
python3 - <<'E'
import json,csv,io,re,collections
t=json.load(open("tsv.json"));seq=collections.defaultdict(list)
for n in sorted(t):
  if "EXP" in n and "events" in n:
    r=list(csv.DictReader(io.StringIO(t[n]),delimiter="\t"));seq[tuple(x["stimfile"] for x in r if x["trial_type"]!="nullosevent")[:80]].append(n[10:14]+"/"+n[-12:-11])
print(len(seq));[print(v) for v in seq.values() if len(v)>1]
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; for f in mask_csf mask_edge mask_out; do curl -sL -m 30 -o atl/$f.nii.gz https://raw.githubusercontent.com/maartenmennes/ICA-AROMA/master/$f.nii.gz; done; ls -l atl; git ls-remote https://github.com/maartenmennes/ICA-AROMA HEAD; git ls-remote https://github.com/templateflow/tpl-MNI152NLin6Asym HEAD; curl -s https://raw.githubusercontent.com/maartenmennes/ICA-AROMA/master/ICA_AROMA_functions.py | sed -n '/^def feature_time_series/,/^def denoising/p'
cd ~/work/encore-registry/encore-registry; grep -n "forbid\|to_filename\|open(\|\.save\|/tmp\|local path\|def check" tools/entry.py | head -60; ls tools; ls entries/fouke-2025; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t1.py <<'E'
import sys,os
os.environ["ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"]="2"
import json,urllib.request,gzip,time,numpy as np,nibabel as nib,ants
fs={f["filename"]:f for f in json.load(open("files.json"))["data"]["snapshot"]["files"]}
TF="https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-%s.nii.gz"
def load(u):
  b=urllib.request.urlopen(u).read()
  return nib.Nifti1Image.from_bytes(gzip.decompress(b) if b[:2]==b"\x1f\x8b" else b)
t=time.time()
def toants(im): return ants.from_nibabel(im) if hasattr(ants,"from_nibabel") else ants.utils.convert_nibabel.from_nibabel(im)
tp=toants(load(TF%"02_T1w"));tm=toants(load(TF%"02_desc-brain_mask"))
t1=toants(load(fs["sub-SAXANA%s/anat/sub-SAXANA%s_T1w.nii.gz"%(sys.argv[1],)*1 if 0 else "sub-SAXANA{0}/anat/sub-SAXANA{0}_T1w.nii.gz".format(sys.argv[1])]["urls"][0]))
print("load",time.time()-t,t1.shape,t1.spacing,t1.orientation);t=time.time()
t1=ants.reorient_image2(t1,"RPI") if 0 else t1
lo=ants.resample_image(t1,(2,2,2),False,0)
n=ants.n4_bias_field_correction(lo,shrink_factor=2);print("n4",time.time()-t);t=time.time()
r=ants.registration(tp,n,"antsRegistrationSyNQuick[s]",random_seed=1);print("reg1",time.time()-t);t=time.time()
bm=ants.apply_transforms(lo,tm,r["invtransforms"],whichtoinvert=[True,False],interpolator="nearestNeighbor")
b=n*bm
r2=ants.registration(tp*tm,b,"antsRegistrationSyNQuick[s]",random_seed=1);print("reg2",time.time()-t);t=time.time()
w=r2["warpedmovout"].numpy()
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as p
T=(tp*tm).numpy();f,a=p.subplots(2,4,figsize=(16,8))
for i,(s) in enumerate([(slice(None),slice(None),36),(slice(None),slice(None),45),(slice(None),27,slice(None)),(48,slice(None),slice(None))]):
  a[0,i].imshow(T[s].T,origin="lower",cmap="gray");a[1,i].imshow(w[s].T,origin="lower",cmap="gray");a[1,i].contour(T[s].T,[90 if T.max()<300 else T.max()*.35],colors="r",linewidths=.5)
p.tight_layout();p.savefig("reg_%s.png"%sys.argv[1],dpi=60)
at=ants.atropos(b,bm,i="kmeans[3]",m="[0.1,1x1x1]",c="[5,0]");print("seg",time.time()-t,[float(x.sum()) for x in at["probabilityimages"]])
E
v/bin/python t1.py 1002 & v/bin/python t1.py 1007 & wait
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t1.py", line 11, in <module>
    tp=toants(load(TF%"02_T1w"));tm=toants(load(TF%"02_desc-brain_mask"))
       ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/t1.py", line 10, in toants
    def toants(im): return ants.from_nibabel(im) if hasattr(ants,"from_nibabel") else ants.utils.convert_nibabel.from_nibabel(im)
                                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: module 'ants.utils' has no attribute 'convert_nibabel'
Traceback (most recent call last):
  File "/tmp/claude-1001/w/t1.py", line 11, in <module>
    tp=toants(load(TF%"02_T1w"));tm=toants(load(TF%"02_desc-brain_mask"))
       ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/t1.py", line 10, in toants
    def toants(im): return ants.from_nibabel(im) if hasattr(ants,"from_nibabel") else ants.utils.convert_nibabel.from_nibabel(im)
                                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: module 'ants.utils' has no attribute 'convert_nibabel'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("t1.py").read()
i=s.index("def toants");j=s.index("\n",i)
s=s[:i]+'''def toants(im):
  a=im.affine;sp=np.sqrt((a[:3,:3]**2).sum(0));L=np.diag([-1,-1,1.])
  return ants.from_numpy(np.asarray(im.dataobj).astype("float32").squeeze(),origin=list(L@a[:3,3]),spacing=[float(x) for x in sp],direction=L@a[:3,:3]/sp)'''+s[j:]
open("t1.py","w").write(s)
E
v/bin/python t1.py 1002 & v/bin/python t1.py 1007 & wait
```

```
load 1.8463354110717773 (176, 256, 256) (1.0000010628388498, 1.000000009946315, 0.9999999805242858) LPI
n4 27.054841995239258
reg1 11.985460042953491
reg2 11.988624572753906
seg 2.4832351207733154 [33127.14453125, 66665.03125, 69036.828125]
load 1.8741090297698975 (176, 256, 256) (0.9999968535864527, 1.0000000035888428, 0.9999999874981902) LPI
n4 49.53301382064819
reg1 10.033775329589844
reg2 7.713114976882935
seg 1.6590535640716553 [33625.06640625, 54631.03125, 59677.90625]
Shell cwd was reset to
```

**Agent**

Anatomical registration takes about 10 s per step. Checking its quality before I build on it.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/reg_1002.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/reg_1007.png"
}
```

Result: no output.

**Agent**

Normalisation is good. Now the helper itself: realignment, one-step resampling, CompCor, an ICA-AROMA reimplementation, a FILM-style GLM and the ROI rules.

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; mkdir -p entries/kamps-2025; cat > entries/kamps-2025/affordance.py <<'E'
"""Loading, preprocessing, GLM, regions and pattern distances for OpenNeuro ds005783 (Kamps et al. 2025).

Where each choice comes from is given next to it, as one of:
  [claims X]   the claims file's shared method, letter X, or open detail OX
  [paper: ..]  a passage of the paper (section) that the claims file does not spell out
  [dataset ..] a file of the dataset
  [assumption] a choice the paper leaves open, or a substitute for software that cannot run here
  [standard]   a detail that cannot change a result in a meaningful way
Nothing is written to disk: every file is read into memory from its versioned address.
"""
import os

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_k, "1")

import gzip
import hashlib
import io
import itertools
import json
import re
import time
import urllib.request
import zipfile
import zlib

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import linalg, ndimage, stats

DATASET, TAG = "ds005783", "1.0.1"
# Paper participants are 1002 to 1017 [claims, DATA THE PAPER USED]; 1009 is not in the dataset, 1001 is extra.
PAPER_SUBJECTS = ["1002", "1003", "1004", "1005", "1006", "1007", "1008", "1010", "1011", "1012", "1013", "1014",
                  "1015", "1016", "1017"]
TR = 2.0
HEMIS = ("L", "R")
SCENE = ("OPA", "PPA", "MPA")
REGIONS = ("OPA", "PPA", "MPA", "EVC")

# --- inputs from outside the dataset, pinned by version or commit and by sha256 ---
_TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
_AR = "https://raw.githubusercontent.com/maartenmennes/ICA-AROMA/302f30db73759725002f1dcc07e8e0194de6c561/"
INPUTS = {
    "template": (_TF + "T1w.nii.gz", "SHA_template"),
    "template_mask": (_TF + "desc-brain_mask.nii.gz", "SHA_template_mask"),
    "wang": ("https://raw.githubusercontent.com/fieldtrip/fieldtrip/1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80/"
             "template/atlas/vtpm/vtpm.mat", "SHA_wang"),
    "julian": ("http://web.mit.edu/bcs/nklab/media/GSS/scene_parcels.zip", "SHA_julian"),
    "aroma_csf": (_AR + "mask_csf.nii.gz", "SHA_aroma_csf"),
    "aroma_edge": (_AR + "mask_edge.nii.gz", "SHA_aroma_edge"),
    "aroma_out": (_AR + "mask_out.nii.gz", "SHA_aroma_out"),
}


def fetch(url, tries=5):
    """The bytes at a URL, with retries."""
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def fetch_input(name):
    url, sha = INPUTS[name]
    b = fetch(url)
    got = hashlib.sha256(b).hexdigest()
    if got != sha:
        raise ValueError(f"{name}: sha256 {got} is not the pinned {sha}")
    return b


def nifti(b):
    return nib.Nifti1Image.from_bytes(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b)


def list_files():
    """{file name: record} of the pinned snapshot; urls[0] is pinned to it."""
    q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}' % (DATASET, TAG))
    for k in range(5):
        try:
            r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                                       {"Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(r, timeout=120))
            return {f["filename"]: f for f in d["data"]["snapshot"]["files"]}
        except Exception:
            if k == 4:
                raise
            time.sleep(5)


def read_tsv(files, name):
    # Some localizer events files start with a byte order mark, hence utf-8-sig.
    return pd.read_csv(io.StringIO(fetch(files[name]["urls"][0]).decode("utf-8-sig")), sep="\t")


def load_tables(files):
    """All events and scans tables, {name: DataFrame}."""
    from concurrent.futures import ThreadPoolExecutor
    names = [n for n in files if n.endswith(("_events.tsv", "_scans.tsv"))]
    with ThreadPoolExecutor(12) as ex:
        return dict(zip(names, ex.map(lambda n: read_tsv(files, n), names)))


def run_name(sub, task, run, kind="bold.nii.gz"):
    return f"sub-SAXANA{sub}/func/sub-SAXANA{sub}_task-{task}_run-{run:03d}_{kind}"


def usable_runs(tables, sub, task):
    """Runs not marked as excluded in the participant's scans table [dataset scans.tsv, MotionExclusion]."""
    t = tables[f"sub-SAXANA{sub}/sub-SAXANA{sub}_scans.tsv"]
    t = t[t.filename.str.contains(f"task-{task}")]
    bad = t[["MotionExclusion", "RepeatSubjectExclusion", "OtherExclusion"]].astype(str).apply(
        lambda c: c.str.upper() == "TRUE").any(axis=1)
    return sorted(int(re.search(r"run-(\d+)", f)[1]) for f in t.filename[~bad])


# --- geometry: MNI grid, atlases ---
def atlases():
    """The MNI 2 mm grid, the brain mask, the Wang and Julian labels on it, and the AROMA masks."""
    tm = nifti(fetch_input("template_mask"))
    aff, shape = tm.affine, tm.shape
    mask = np.asarray(tm.dataobj) > 0
    ijk = np.indices(shape).reshape(3, -1)
    xyz = (aff[:3, :3] @ ijk + aff[:3, 3:]).T                       # MNI mm of every voxel, C order
    from scipy.io import loadmat
    v = loadmat(io.BytesIO(fetch_input("wang")), squeeze_me=True, struct_as_record=False)["vtpm"]
    inv = np.linalg.inv(v.transform)                                # 1-based voxel indices, FieldTrip's convention
    k = np.rint(xyz @ inv[:3, :3].T + inv[:3, 3]).astype(int) - 1
    ok = np.all((k >= 0) & (k < v.tissue.shape), axis=1)
    lab = np.zeros(len(xyz), int)
    lab[ok] = v.tissue[tuple(k[ok].T)]
    names = [""] + [str(x) for x in v.tissuelabel]
    wang = {}
    for h, side in zip(HEMIS, ("left", "right")):
        for key, areas in (("V1", ("V1v", "V1d")), ("V1-V3", ("V1v", "V1d", "V2v", "V2d", "V3v", "V3d"))):
            wang[key, h] = np.isin(lab, [names.index(f"{side}_{a}") for a in areas])
    julian = {}
    z = zipfile.ZipFile(io.BytesIO(fetch_input("julian")))
    for reg, nm in (("OPA", "TOS"), ("PPA", "PPA"), ("MPA", "RSC")):  # TOS and RSC are the older names
        for h in HEMIS:
            stem = f"scene_parcels/{h.lower()}{nm}"
            im = nib.Spm99AnalyzeImage.from_bytes if False else None
            hdr = nib.Spm99AnalyzeHeader.from_fileobj(io.BytesIO(z.read(stem + ".hdr")), check=False)
            sh = hdr.get_data_shape()[:3]
            d = np.frombuffer(z.read(stem + ".img"), hdr.get_data_dtype())[:np.prod(sh)].reshape(sh, order="F")
            a = hdr.get_best_affine()
            if a[0, 0] < 0:                                         # Analyze default; the parcels are stored left first
                a = np.diag([-1, 1, 1, 1]) @ a
            ia = np.linalg.inv(a)
            q = np.rint(xyz @ ia[:3, :3].T + ia[:3, 3]).astype(int)
            ok = np.all((q >= 0) & (q < sh), axis=1)
            m = np.zeros(len(xyz), bool)
            m[ok] = d[tuple(q[ok].T)] > 0
            julian[reg, h] = m
    ar = {k: np.asarray(nifti(fetch_input("aroma_" + k)).dataobj).ravel() > 0 for k in ("csf", "edge", "out")}
    return dict(affine=aff, shape=shape, mask=mask.ravel(), xyz=xyz, wang=wang, julian=julian, aroma=ar)


def search_space(A):
    """Voxels analysed: brain voxels within 24 mm of a scene parcel, or in V1 to V3 [standard: limits computation]."""
    near = np.zeros(A["shape"], bool)
    for m in A["julian"].values():
        near |= ndimage.distance_transform_edt(~m.reshape(A["shape"]), sampling=2) <= 24
    near = near.ravel()
    for m in A["wang"].values():
        near |= m
    return np.flatnonzero(near & A["mask"])


# --- anatomy: stands in for the anatomical workflow of fMRIPrep [assumption] ---
def _to_ants(data, affine):
    import ants
    lps = np.diag([-1.0, -1.0, 1.0])
    sp = np.sqrt((affine[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(data, "float32"), origin=list(lps @ affine[:3, 3]), spacing=[float(s) for s in sp],
                           direction=lps @ affine[:3, :3] / sp)


def _ants_affine(im):
    a = np.eye(4)
    a[:3, :3] = np.asarray(im.direction) * np.asarray(im.spacing)
    a[:3, 3] = im.origin
    return np.diag([-1, -1, 1, 1]) @ a


def anatomy(files, sub):
    """N4, brain mask, 3-class segmentation and the nonlinear warp of a T1w image to MNI152NLin6Asym (ANTs SyN)."""
    import ants
    im = nifti(fetch(files[f"sub-SAXANA{sub}/anat/sub-SAXANA{sub}_T1w.nii.gz"]["urls"][0]))
    t1 = ants.resample_image(_to_ants(im.dataobj, im.affine), (2, 2, 2), False, 0)
    t1 = ants.n4_bias_field_correction(t1, shrink_factor=4, convergence={"iters": [50, 50, 30], "tol": 1e-6})
    tp, tm = (nifti(fetch_input(k)) for k in ("template", "template_mask"))
    tp, tm = _to_ants(tp.dataobj, tp.affine), _to_ants(tm.dataobj, tm.affine)
    r = ants.registration(tp, t1, "antsRegistrationSyNQuick[s]", random_seed=1)
    bm = ants.apply_transforms(t1, tm, r["invtransforms"], whichtoinvert=[True, False], interpolator="nearestNeighbor")
    brain = t1 * bm
    r = ants.registration(tp * tm, brain, "antsRegistrationSyN[s]", random_seed=1)
    seg = ants.atropos(brain, bm, i="kmeans[3]", m="[0.1,1x1x1]", c="[5,0]")["probabilityimages"]
    return dict(t1=t1, brain=brain, mask=bm, fwd=r["fwdtransforms"], seg=[s.numpy() for s in seg],
                warped=r["warpedmovout"].numpy())


def mni_to_t1(an, xyz):
    """T1w mm positions of MNI mm positions. Points map from fixed to moving with the image's forward transforms."""
    import ants
    p = pd.DataFrame(xyz * [-1, -1, 1], columns=list("xyz"))
    return ants.apply_transforms_to_points(3, p, an["fwd"])[list("xyz")].to_numpy() * [-1, -1, 1]


# --- BOLD: realignment and one-step resampling ---
SIGMA_MM = 6.0 / np.sqrt(8 * np.log(2))                             # 6 mm FWHM [claims O3]


class Bold:
    """One BOLD run in memory: int16, volume by volume."""

    def __init__(self, files, name):
        b = zlib.decompressobj(31).decompress(fetch(files[name]["urls"][0]))
        h = nib.Nifti1Header.from_fileobj(io.BytesIO(b[:352]))
        self.affine, self.shape = h.get_best_affine(), h.get_data_shape()
        off, n = int(h["vox_offset"]), int(np.prod(self.shape))
        self.data = np.frombuffer(b, h.get_data_dtype(), count=n, offset=off).reshape(self.shape[::-1])  # t, k, j, i
        self.slope = h.get_slope_inter()
        self.zooms = h.get_zooms()

    def vol(self, t):
        return self.data[t].transpose(2, 1, 0).astype("float32")

    def smooth(self, v):
        return ndimage.gaussian_filter(v, [SIGMA_MM / z for z in self.zooms[:3]], truncate=3)


def _sample(vol, inv_aff, pts):
    return ndimage.map_coordinates(vol, inv_aff[:3, :3] @ pts.T + inv_aff[:3, 3:], order=1, mode="nearest")


class Reference:
    """The participant's reference volume, and least-squares rigid realignment of other volumes to it.

    Stands in for MCFLIRT [assumption]. Every volume of every run is aligned to one volume of the participant's
    first run, on the 6 mm smoothed images, by inverse-compositional Gauss-Newton with a gain and an offset.
    """

    def __init__(self, bold, t):
        raw = bold.vol(t)
        self.affine, s = bold.affine, bold.smooth(raw)
        m = s > 0.35 * np.percentile(s, 98)
        m = ndimage.binary_erosion(ndimage.binary_opening(m, iterations=2), iterations=1)
        lab, n = ndimage.label(m)
        m = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1)))
        self.mask = ndimage.binary_fill_holes(ndimage.binary_dilation(m, iterations=1))
        g = np.stack(np.gradient(s), -1) @ np.linalg.inv(self.affine[:3, :3])
        sub = np.zeros_like(self.mask)
        sub[::2, ::2, ::2] = True
        ix = np.argwhere(self.mask & sub)
        self.pts = ix @ self.affine[:3, :3].T + self.affine[:3, 3]
        self.centre = self.pts.mean(0)
        g, self.val = g[tuple(ix.T)], s[tuple(ix.T)]
        X = np.c_[np.cross(self.pts - self.centre, g), g, self.val, np.ones(len(ix))]
        self.scale = np.sqrt((X ** 2).sum(0))
        self.pinv = np.linalg.pinv(X / self.scale) / self.scale[:, None]
        self.smoothed = s

    def _mat(self, p):
        from scipy.spatial.transform import Rotation
        T = np.eye(4)
        T[:3, :3] = Rotation.from_rotvec(p[:3]).as_matrix()
        T[:3, 3] = p[3:6] + self.centre - T[:3, :3] @ self.centre
        return T

    def align(self, vol, inv_aff, T, n=8):
        """Rigid map from reference mm to this volume's mm, starting from T."""
        for _ in range(n):
            y = _sample(vol, inv_aff, self.pts @ T[:3, :3].T + T[:3, 3])
            p = self.pinv @ (y * (self.val.mean() / y.mean()) - self.val)
            T = T @ np.linalg.inv(self._mat(p))
            if np.abs(p[:3]).max() < 2e-5 and np.abs(p[3:6]).max() < 1e-3:
                break
        return T

    def params(self, T):
        from scipy.spatial.transform import Rotation
        r = Rotation.from_matrix(T[:3, :3]).as_rotvec()
        return np.r_[r, T[:3, :3] @ self.centre + T[:3, 3] - self.centre]


def coregister(an, ref, mean_vol):
    """Rigid BOLD reference to T1w (mutual information), in place of bbregister [assumption]. Reference mm of T1w mm."""
    import ants
    b = ants.n4_bias_field_correction(_to_ants(mean_vol, ref.affine), shrink_factor=4,
                                      convergence={"iters": [30, 20], "tol": 1e-6})
    m = _to_ants(ref.mask.astype("float32"), ref.affine)
    r = ants.registration(an["brain"], b * m, "DenseRigid", random_seed=1, aff_metric="mattes")

    def f(xyz):
        p = pd.DataFrame(xyz * [-1, -1, 1], columns=list("xyz"))
        return ants.apply_transforms_to_points(3, p, r["fwdtransforms"])[list("xyz")].to_numpy() * [-1, -1, 1]
    return f, r["warpedmovout"].numpy()


def dct_basis(T, cutoff):
    k = int(np.floor(2 * T * TR / cutoff))
    t = np.arange(T)
    return np.stack([np.cos(np.pi * (t + 0.5) * j / T) for j in range(k + 1)], 1)


def compcor(Y):
    """Components explaining 50% of the variance after a 128 s DCT high-pass
    [paper: Functional data preprocessing; claims O5]."""
    Y = Y[:, Y.std(0) > 0]
    D = dct_basis(len(Y), 128)
    Y = Y - D @ np.linalg.lstsq(D, Y, rcond=None)[0]
    Y = Y / Y.std(0)
    u, s, _ = np.linalg.svd(Y, full_matrices=False)
    k = int(np.searchsorted(np.cumsum(s ** 2) / (s ** 2).sum(), 0.5)) + 1
    return u[:, :k] * np.sqrt(len(Y))


def art_outliers(Ts, glob):
    """Volumes ART flags: over 0.4 mm of composite displacement from the volume before, or a global signal more than
    3 s.d. from its mean [claims B]. The displacement is the largest over the six face centres of a brain-sized box,
    as in nipype's ArtifactDetect, which fMRI pipelines use for ART [standard]."""
    box = np.array([[70, 0, 0], [-70, 0, 0], [0, 70, 0], [0, -110, 0], [0, 0, 75], [0, 0, -45]], float)
    pos = np.stack([box @ T[:3, :3].T + T[:3, 3] for T in Ts])
    d = np.r_[0, np.sqrt((np.diff(pos, axis=0) ** 2).sum(-1)).max(1)]
    z = (glob - glob.mean()) / glob.std()
    return (d > 0.4) | (np.abs(z) > 3), d


def framewise_displacement(par):
    d = np.abs(np.diff(par, axis=0))
    return np.r_[0, d[:, 3:].sum(1) + 50 * d[:, :3].sum(1)]          # Power et al. (2014) [paper: Functional data ..]


# --- ICA-AROMA [claims O3, reading b] ---
def aroma(X4, masks, par, seed):
    """Motion components of a smoothed run, after Pruim et al. (2015), and the component time courses.

    X4: time x voxels on a 4 mm MNI grid. The features, thresholds and hyperplane are those of ICA_AROMA_functions.py
    at the pinned commit. Three parts stand in for MELODIC [assumption]: the number of components is Minka's estimate
    with the sample size divided by 8 voxels per resolution element, the decomposition is FastICA, and the maps are
    thresholded at |z| > 2.3 in place of the mixture model. The largest correlation with the realignment model is taken
    on the whole series in place of the mean over 1000 random subsets.
    """
    from sklearn.decomposition import FastICA
    from sklearn.decomposition._pca import _assess_dimension
    T = len(X4)
    X = X4 - X4.mean(0)
    X = X / np.maximum(X.std(0), 1e-6)
    lam, U = np.linalg.eigh(X @ X.T / X.shape[1])
    lam, U = np.maximum(lam[::-1], 1e-12), U[:, ::-1]
    lam, U = lam[:T - 1], U[:, :T - 1]
    neff = X.shape[1] // 8
    ll = [_assess_dimension(lam, k, neff) for k in range(1, min(150, T - 2))]
    K = int(np.clip(1 + np.argmax(ll), 10, 100))
    W = (U[:, :K] / np.sqrt(lam[:K])).T @ X                          # K x V, white
    ica = FastICA(n_components=K, whiten=False, random_state=seed, max_iter=200, tol=1e-3)
    import warnings
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        S = ica.fit_transform(W.T)                                   # V x K
    mix = X @ np.linalg.pinv(S.T)
    mix = (mix - mix.mean(0)) / mix.std(0)
    z = np.abs(S / S.std(0))
    z[z < 2.3] = 0
    tot, csf = z.sum(0), z[masks["csf"]].sum(0)
    edge = (z[masks["edge"]].sum(0) + z[masks["out"]].sum(0)) / np.maximum(tot - csf, 1e-9)
    csf = csf / np.maximum(tot, 1e-9)
    d = np.vstack([np.zeros(6), np.diff(par, axis=0)])
    rp = np.c_[par, d]
    z0 = np.zeros((1, 12))
    rp = np.c_[rp, np.vstack([z0, rp[:-1]]), np.vstack([rp[1:], z0])]

    def cc(a, b):
        a, b = (a - a.mean(0)) / a.std(0), (b - b.mean(0)) / np.maximum(b.std(0), 1e-12)
        return np.abs(a.T @ b / T)
    mr = np.maximum(cc(mix, rp).max(1), cc(mix ** 2, rp ** 2).max(1))
    P = np.abs(np.fft.rfft(mix, axis=0))[1:] ** 2
    f = np.fft.rfftfreq(T, TR)[1:]
    ny = f[-1]
    P, f = P[f > 0.01], (f[f > 0.01] - 0.01) / (ny - 0.01)
    hfc = f[np.argmin(np.abs(np.cumsum(P, 0) / P.sum(0) - 0.5), axis=0)]
    bad = (-19.9751070082159 + 9.95127547670627 * mr + 24.8333160239175 * edge > 0) | (csf > 0.10) | (hfc > 0.35)
    return mix, bad


def nonaggressive(Y, mix, bad):
    """Remove the motion components' share, estimated with all components in the model."""
    M = np.c_[mix, np.ones(len(mix))]
    b = np.linalg.pinv(M) @ Y
    return Y - mix[:, bad] @ b[:-1][bad]


# --- design and GLM ---
def hrf(dt):
    """FSL's double-gamma: gamma densities with means 6 and 16 s, s.d. 2.449 and 4 s, ratio 6 [claims B: FSL]."""
    t = np.arange(0, 32, dt)
    g = lambda m, s: stats.gamma.pdf(t, (m / s) ** 2, scale=s ** 2 / m)
    h = g(6, 2.449) - g(16, 4) / 6
    return h / h.sum()


_DT = 0.05


def regressors(onsets, durations, names, T):
    """Boxcars convolved with the HRF, sampled at the volume times (no slice-timing correction: fMRIPrep's text in
    the paper reports none for these runs [paper: Functional data preprocessing])."""
    n = int(T * TR / _DT)
    keys = sorted(set(names), key=str)
    B = np.zeros((n, len(keys)))
    for o, d, k in zip(onsets, durations, names):
        B[int(round(o / _DT)):int(round((o + d) / _DT)), keys.index(k)] = 1
    h = hrf(_DT)
    X = np.stack([np.convolve(B[:, j], h)[:n] for j in range(len(keys))], 1)
    return X[(np.arange(T) * TR / _DT).astype(int)], keys


_HP = {}


def highpass_matrix(T, cutoff=120.0):
    """FSL's high-pass: subtract a Gaussian-weighted straight-line fit, sigma = cutoff / 2 TR volumes [claims O4]."""
    if T not in _HP:
        s = cutoff / (2 * TR)
        t = np.arange(T, dtype=float)
        H = np.empty((T, T))
        for i in range(T):
            w = np.exp(-0.5 * ((t - i) / s) ** 2)
            A = np.c_[np.ones(T), t - i]
            H[i] = np.linalg.solve(A.T @ (A * w[:, None]), (A * w[:, None]).T)[0]
        _HP[T] = np.eye(T) - H
    return _HP[T]


def film(Y, X, chunk=4000):
    """GLM with FILM's prewhitening: residual autocorrelation per voxel, Tukey taper of sqrt(T) lags, whitening in the
    frequency domain (Woolrich et al. 2001). The autocorrelation is not smoothed over space, since the data are
    [standard]. Returns beta (p x V), the unscaled covariance (V x p x p), sigma^2 and the degrees of freedom."""
    T, V = Y.shape
    Y, X = Y.astype("float64"), np.asarray(X, "float64")
    p = X.shape[1]
    R = Y - X @ (np.linalg.pinv(X) @ Y)
    M = int(round(np.sqrt(T)))
    nf = 2 * T
    F = np.fft.rfft(R, nf, axis=0)
    ac = np.fft.irfft(np.abs(F) ** 2, nf, axis=0)[:M]
    ac = ac / np.maximum(ac[0], 1e-12)
    ac *= 0.5 * (1 + np.cos(np.pi * np.arange(M) / M))[:, None]
    full = np.zeros((nf, V))
    full[:M] = ac
    full[-(M - 1):] = ac[1:][::-1]
    W = 1 / np.sqrt(np.maximum(np.fft.rfft(full, axis=0).real, 0.01))
    Yw = np.fft.irfft(np.fft.rfft(Y, nf, axis=0) * W, nf, axis=0)[:T]
    Xf = np.fft.rfft(X, nf, axis=0)
    beta, cov, s2 = np.empty((p, V)), np.empty((V, p, p)), np.empty(V)
    dof = T - np.linalg.matrix_rank(X)
    for a in range(0, V, chunk):
        sl = slice(a, a + chunk)
        Xw = np.fft.irfft(Xf[:, None, :] * W[:, sl, None], nf, axis=0)[:T].transpose(1, 0, 2)   # v, T, p
        C = np.linalg.pinv(Xw.transpose(0, 2, 1) @ Xw, hermitian=True, rcond=1e-10)
        b = (C @ (Xw.transpose(0, 2, 1) @ Yw[:, sl].T[:, :, None]))[:, :, 0]
        res = Yw[:, sl].T - (Xw @ b[:, :, None])[:, :, 0]
        beta[:, sl], cov[sl], s2[sl] = b.T, C, (res ** 2).sum(1) / dof
    return beta, cov, s2, dof


def nuisance(run, motion):
    """Realignment parameters or framewise displacement [claims O5 a, b], CompCor, and one impulse per flagged volume."""
    par = run["par"] - run["par"].mean(0)
    N = [par / par.std(0) if motion == "six" else (run["fd"] / run["fd"].std())[:, None], run["compcor"]]
    if run["spikes"].any():
        N.append(np.eye(len(par))[:, run["spikes"]])
    return np.hstack(N)


def prepare(Xtask, run, motion):
    H = highpass_matrix(len(Xtask))
    return np.c_[H @ np.c_[Xtask, nuisance(run, motion)], np.ones(len(Xtask))], H


LOC_CONDS = ("faces", "objects", "scenes", "scramobj")
LOC_CONTRASTS = {"scenes>objects": np.array([0, -1, 1, 0.0]), "all>fixation": np.array([0.25] * 4)}


def localizer_glm(run, Y, events, motion):
    """Beta and variance of the two localizer contrasts [claims C]. Fixation is the implicit baseline."""
    T = len(Y)
    e = events[events.trial_type != "fixation"]
    e = e[e.onset < T * TR]                                          # run 1 of 1008 stops early
    X, keys = regressors(e.onset, e.duration, list(e.trial_type), T)
    assert tuple(keys) == LOC_CONDS
    D, H = prepare(X, run, motion)
    b, C, s2, dof = film(H @ Y, D)
    out = {}
    for k, c in LOC_CONTRASTS.items():
        out[k] = (c @ b[:4], np.einsum("i,vij,j->v", c, C[:, :4, :4], c) * s2, dof)
    return out


def fixed_effects(parts):
    """Fixed effects over runs, as FLAME's fixed-effects mode [paper: Modeling]: beta, t and the summed d.f."""
    w = [1 / v for _, v, _ in parts]
    b = sum(x * y for (x, _, _), y in zip(parts, w)) / sum(w)
    return b.astype("float32"), (b * np.sqrt(sum(w))).astype("float32"), sum(d for *_, d in parts)


def trial_table(ev):
    """Trials of an experimental run with the script's condition code, read from the stimulus file name.
    The dataset's trial_type holds the room, so the code comes from stimfile [dataset events.tsv]."""
    t = ev[ev.trial_type != "nullosevent"].copy()
    m = t.stimfile.str.extract(r"room(\d+)_cond(\d+)")
    t["room"], t["cond"] = m[0].astype(float), m[1].astype(float)
    t["oneback"] = t.trial_type == "onebacktril"
    return t


def labels(tr, model, oneback):
    """Regressor names. model: 'cond' (14 conditions), 'room_main' (rooms over the ten main conditions, the others in
    their own regressor) or 'room_all' [claims O9 a, b]. oneback: 'own' or 'repeat' [claims O7 b, a]."""
    out = []
    for r in tr.itertuples():
        if r.trial_type == "fix":
            out.append("x_fix")                                      # [dataset code/contrasts.tsv: fix_gt_rest]
        elif r.oneback and oneback == "own":
            out.append("x_oneback")                                  # [dataset code/contrasts.tsv: oneback_gt_rest]
        elif model == "cond":
            out.append(f"c{int(r.cond):02d}")
        elif model == "room_main" and int(r.cond) in (4, 5, 9, 10):
            out.append("x_inverted")
        else:
            out.append(f"c{int(r.room):02d}")
    return out


def experiment_glm(run, Y, tr, model, oneback, duration, motion):
    """Betas (conditions or rooms x voxels) of one experimental run."""
    T = len(Y)
    X, keys = regressors(tr.onset, np.full(len(tr), duration), labels(tr, model, oneback), T)
    D, H = prepare(X, run, motion)
    b = film(H @ Y, D)[0]
    n = 14 if model == "cond" else 8
    out = np.full((n, Y.shape[1]), np.nan, "float32")
    for j, k in enumerate(keys):
        if k[0] == "c":
            out[int(k[1:]) - 1] = b[j]
    return out


# --- one participant ---
SMOOTHINGS = ("gauss", "aroma")
MOTIONS = ("six", "fd")


def process_subject(files, tables, A, sub, log=False, max_exp=None, want_aroma=True):
    """Preprocess a participant. Returns localizer maps on the search space and, for every usable experimental run, the
    time series of the candidate voxels with the nuisance series. Nothing else of the run is kept."""
    t0 = time.time()
    say = (lambda *a: print(sub, f"{time.time() - t0:6.1f}s", *a, flush=True)) if log else (lambda *a: None)
    space = search_space(A)
    xyz = A["xyz"]
    an = anatomy(files, sub)
    say("anatomy")
    # 4 mm grid for AROMA: every second voxel of the 2 mm brain mask
    g = np.zeros(A["shape"], bool)
    g[::2, ::2, ::2] = True
    grid4 = np.flatnonzero(g.ravel() & A["mask"])
    am = {k: v[grid4] for k, v in A["aroma"].items()}
    # CompCor voxels: tissue probability over 0.99, away from grey matter [paper: Functional data preprocessing]
    csf, gm, wm = an["seg"]
    gmd = ndimage.binary_dilation(gm > 0.5)
    aff1 = _ants_affine(an["t1"])
    inner = ndimage.binary_erosion(an["mask"].numpy() > 0, iterations=2)
    tissue = {"wm": np.argwhere((wm > 0.99) & ~gmd), "csf": np.argwhere((csf > 0.99) & ~gmd & inner)}
    if len(tissue["csf"]) < 100:                                     # thin ventricles: no margin to grey matter
        tissue["csf"] = np.argwhere((csf > 0.99) & inner)
    runs = [("LOC", r) for r in usable_runs(tables, sub, "LOC")] + [("EXP", r) for r in usable_runs(tables, sub, "EXP")]
    ref = None
    loc = {(s, m): [] for s in SMOOTHINGS for m in MOTIONS}
    out = dict(sub=sub, exp={}, loc_runs=0, info=[], counts={k: len(v) for k, v in tissue.items()})
    cand = None
    for task, r in runs:
        if task == "EXP" and max_exp is not None and len(out["exp"]) >= max_exp:
            break
        b = Bold(files, run_name(sub, task, r))
        ia = np.linalg.inv(b.affine)
        nT = b.shape[3]
        if ref is None:
            ref = Reference(b, nT // 2)
            # mean of 20 realigned volumes, for the match to the T1w image
            full = np.indices(ref.mask.shape).reshape(3, -1).T @ ref.affine[:3, :3].T + ref.affine[:3, 3]
            acc, T = 0, np.eye(4)
            for t in range(nT // 2, nT // 2 + 20):
                v = b.vol(t)
                T = ref.align(b.smooth(v), ia, T)
                acc = acc + _sample(v, ia, full @ T[:3, :3].T + T[:3, 3])
            f, out["coreg"] = coregister(an, ref, acc.reshape(ref.mask.shape) / 20)
            out["t1"] = an["brain"].numpy()
            out["warped"] = an["warped"]
            pts = {"space": f(mni_to_t1(an, xyz[space])), "grid4": f(mni_to_t1(an, xyz[grid4]))}
            for k, ix in tissue.items():
                pts[k] = f(ix @ aff1[:3, :3].T + aff1[:3, 3])
            sizes = {k: len(v) for k, v in pts.items()}
            # edge correction: the share of the smoothing kernel inside the brain
            sm = b.smooth(ref.mask.astype("float32"))
            edge = np.maximum(_sample(sm, np.linalg.inv(ref.affine), pts["space"]), 0.3)
            out["inside"] = _sample(ref.mask.astype("float32"), np.linalg.inv(ref.affine), pts["space"]) > 0.5
            Tlast = np.eye(4)
            say("coregistration", sizes)
        sel = np.arange(len(space)) if task == "LOC" else cand
        S = np.empty((nT, len(sel)), "float32")
        G = np.empty((nT, len(grid4)), "float32")
        N = {k: np.empty((nT, sizes[k]), "float32") for k in tissue}
        Ts, glob = [], np.empty(nT)
        for t in range(nT):
            v = b.vol(t)
            s = b.smooth(v)
            Tlast = ref.align(s, ia, Tlast, n=40 if t == 0 else 8)
            Ts.append(Tlast)
            mv = lambda p: p @ Tlast[:3, :3].T + Tlast[:3, 3]
            S[t] = _sample(s, ia, mv(pts["space"][sel])) / edge[sel]
            if want_aroma:
                G[t] = _sample(s, ia, mv(pts["grid4"]))
            for k in N:
                N[k][t] = _sample(v, ia, mv(pts[k]))
            glob[t] = s[ref.mask].mean()
        del b
        par = np.stack([ref.params(T) for T in Ts])
        spikes, disp = art_outliers(Ts, glob)
        cw, cc = compcor(N["wm"]), compcor(N["csf"])
        run = dict(par=par, fd=framewise_displacement(par), compcor=np.c_[cw, cc], spikes=spikes)
        Ys = {"gauss": S}
        info = dict(sub=sub, task=task, run=r, volumes=nT, mean_fd=run["fd"].mean(), max_disp=disp.max(),
                    spikes=int(spikes.sum()), compcor_wm=cw.shape[1], compcor_csf=cc.shape[1],
                    tsnr=float(np.median(S.mean(0) / np.maximum(S.std(0), 1e-6))))
        if want_aroma:
            seed = zlib.crc32(f"kamps-2025/aroma-{sub}-{task}-{r}".encode())
            mix, bad = aroma(G, am, par, seed)
            Ys["aroma"] = nonaggressive(S, mix, bad).astype("float32")
            info.update(ics=mix.shape[1], ics_motion=int(bad.sum()))
        out["info"].append(info)
        say(task, r, info)
        if task == "LOC":
            ev = tables[run_name(sub, "LOC", r, "events.tsv")]
            for (s, m), parts in loc.items():
                if s in Ys:
                    parts.append(localizer_glm(run, Ys[s], ev, m))
            out["loc_runs"] += 1
            say("localizer GLMs")
        else:
            run.update(Y=Ys)
            out["exp"][r] = run
        if task == "LOC" and (r == [x for x in runs if x[0] == "LOC"][-1][1]):
            out["loc"] = {(s, m, c): fixed_effects([p[c] for p in parts]) for (s, m), parts in loc.items() if parts
                          for c in LOC_CONTRASTS}
            # Candidate voxels: every voxel any definition of a region could pick
            keep = np.zeros(len(space), bool)
            for (s, m, c), (_, tv, dof) in out["loc"].items():
                if c == "scenes>objects":
                    keep |= tv > stats.t.isf(1e-3, dof)
            for v in A["wang"].values():
                keep |= v[space]
            cand = np.flatnonzero(keep & out["inside"])
            out["cand"] = cand
            say("candidates", len(cand))
    out["seconds"] = time.time() - t0
    return out
E
cd $TMPDIR/w; cat > dev1.py <<'E'
import sys,re,hashlib;R="entries/kamps-2025"
sys.path.insert(0,R);p=R+"/affordance.py";s=open(p).read()
import affordance as af
for k,(u,h) in af.INPUTS.items():
  if h.startswith("SHA_"): s=s.replace('"%s"'%h,'"%s"'%hashlib.sha256(af.fetch(u)).hexdigest())
open(p,"w").write(s)
import importlib;importlib.reload(af)
import numpy as np
A=af.atlases();print(A["shape"],A["mask"].sum())
for d in ("wang","julian"):
  for k,m in A[d].items(): print(d,k,m.sum(),A["xyz"][m].mean(0).round(1),(m&A["mask"]).sum())
print(len(af.search_space(A)))
import pickle;pickle.dump(A,open("A.pkl","wb"))
E
v/bin/python dev1.py
```

```
(91, 109, 91) 228483
wang ('V1', 'L') 851 [ -6.2 -92.3  -1.6] 848
wang ('V1-V3', 'L') 2030 [-10.2 -90.7  -0.2] 2020
wang ('V1', 'R') 753 [  9.4 -90.2   1.5] 752
wang ('V1-V3', 'R') 1990 [ 13.4 -88.1   2. ] 1973
julian ('OPA', 'L') 133 [ 31.7 -62.2   8.3] 133
julian ('OPA', 'R') 251 [-37.4 -59.8   7.2] 251
julian ('PPA', 'L') 732 [ 20.4 -27.2 -27.3] 667
julian ('PPA', 'R') 553 [-23.2 -26.1 -28.7] 472
julian ('MPA', 'L') 1063 [ 12.6 -39.1  -3.7] 1006
julian ('MPA', 'R') 1741 [-16.3 -37.7  -4.3] 1688
73012
Shell cwd was reset to
```

**Agent**

The Wang labels land correctly, but the Julian parcels come out mirrored and shifted, so I've read their header wrongly. Inspecting it.

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import zipfile,io,nibabel as nib,numpy as np
z=zipfile.ZipFile("atl/scene.zip")
for s in ("lTOS","rTOS","lPPA","rPPA","lRSC","rRSC"):
  h=nib.Spm99AnalyzeHeader.from_fileobj(io.BytesIO(z.read(f"scene_parcels/{s}.hdr")),check=False)
  d=np.frombuffer(z.read(f"scene_parcels/{s}.img"),h.get_data_dtype()).reshape(h.get_data_shape()[:3],order="F")
  c=np.argwhere(d>0).mean(0); 
  print(s,h.get_data_shape(),h.get_zooms(),h["origin"],h.get_origin_affine().tolist()[0],"vox centroid",c.round(1),"n",(d>0).sum(), "mni if spm(79x95x69; -78..78,-112,-50/70):",(c*[2,2,2]+[-78,-112,-50]).round(1))
E
```

```
lTOS (79, 95, 69) (np.float32(2.0), np.float32(2.0), np.float32(2.0)) [   512      0      0      0 -32768] [-2.0, 0.0, 0.0, 78.0] vox centroid [54.9 15.9 38.1] n 133 mni if spm(79x95x69; -78..78,-112,-50/70): [ 31.7 -80.2  26.3]
rTOS (79, 95, 69) (np.float32(2.0), np.float32(2.0), np.float32(2.0)) [   512      0      0      0 -32768] [-2.0, 0.0, 0.0, 78.0] vox centroid [20.3 17.1 37.6] n 251 mni if spm(79x95x69; -78..78,-112,-50/70): [-37.4 -77.8  25.2]
lPPA (79, 95, 69) (np.float32(2.0), np.float32(2.0), np.float32(2.0)) [   512      0      0      0 -32768] [-2.0, 0.0, 0.0, 78.0] vox centroid [49.2 33.4 20.3] n 732 mni if spm(79x95x69; -78..78,-112,-50/70): [ 20.4 -45.2  -9.3]
rPPA (79, 95, 69) (np.float32(2.0), np.float32(2.0), np.float32(2.0)) [   512      0      0      0 -32768] [-2.0, 0.0, 0.0, 78.0] vox centroid [27.4 34.  19.7] n 553 mni if spm(79x95x69; -78..78,-112,-50/70): [-23.2 -44.1 -10.7]
lRSC (79, 95, 69) (np.float32(2.0), np.float32(2.0), np.float32(2.0)) [   512      0      0      0 -32768] [-2.0, 0.0, 0.0, 78.0] vox centroid [45.3 27.5 32.1] n 1063 mni if spm(79x95x69; -78..78,-112,-50/70): [ 12.6 -57.1  14.3]
rRSC (79, 95, 69) (np.float32(2.0), np.float32(2.0), np.float32(2.0)) [   512      0      0      0 -32768] [-2.0, 0.0, 0.0, 78.0] vox centroid [30.9 28.2 31.8] n 1741 mni if spm(79x95x69; -78..78,-112,-50/70): [-16.3 -55.7  13.7]
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > fix1.py <<'E'
p="entries/kamps-2025/affordance.py";s=open(p).read()
i=s.index('            im = nib.Spm99AnalyzeImage');j=s.index('            ia = np.linalg.inv(a)\n')
s=s[:i]+'''            hdr = nib.Spm99AnalyzeHeader.from_fileobj(io.BytesIO(z.read(stem + ".hdr")), check=False)
            sh = hdr.get_data_shape()[:3]
            d = np.frombuffer(z.read(stem + ".img"), hdr.get_data_dtype())[:np.prod(sh)].reshape(sh, order="F")
            # The headers store no origin. 79 x 95 x 69 voxels of 2 mm is SPM's standard MNI box, and the "l" files
            # lie at high i, so x runs right to left [assumption, checked by the centroids in the notebook].
            a = np.array([[-2, 0, 0, 78], [0, 2, 0, -112], [0, 0, 2, -50], [0, 0, 0, 1.0]])
'''+s[j:]
open(p,"w").write(s)
E
python3 fix1.py; v/bin/python dev1.py | grep jul
cat > dev2.py <<'E'
import sys,pickle,resource,time
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
sub=sys.argv[1];n=int(sys.argv[2])
files=af.list_files();tab=af.load_tables(files);A=pickle.load(open("A.pkl","rb"))
o=af.process_subject(files,tab,A,sub,log=True,max_exp=None if n<0 else n)
print(o["seconds"],resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
pickle.dump(o,open("sub_%s.pkl"%sub,"wb"))
E
v/bin/python dev2.py 1002 1 & v/bin/python dev2.py 1016 1 & wait; date -u
```

```
julian ('OPA', 'L') 133 [-31.7 -80.2  26.3] 133
julian ('OPA', 'R') 251 [ 37.4 -77.8  25.2] 251
julian ('PPA', 'L') 732 [-20.4 -45.2  -9.3] 732
julian ('PPA', 'R') 553 [ 23.2 -44.1 -10.7] 553
julian ('MPA', 'L') 1063 [-12.6 -57.1  14.3] 1056
julian ('MPA', 'R') 1741 [ 16.3 -55.7  13.7] 1727
1002  238.8s anatomy
1016  241.8s anatomy
1002  260.2s coregistration {'space': 69480, 'grid4': 28549, 'wm': 28864, 'csf': 673}
1002  265.4s LOC 1 {'sub': '1002', 'task': 'LOC', 'run': 1, 'volumes': 168, 'mean_fd': np.float64(0.12041969880950198), 'max_disp': np.float64(0.3362033289911645), 'spikes': 0, 'compcor_wm': 56, 'compcor_csf': 13, 'tsnr': 186.1421356201172, 'ics': 100, 'ics_motion': 30}
1016  269.2s coregistration {'space': 69480, 'grid4': 28549, 'wm': 33086, 'csf': 1791}
1016  274.1s LOC 1 {'sub': '1016', 'task': 'LOC', 'run': 1, 'volumes': 158, 'mean_fd': np.float64(0.09702414630821042), 'max_disp': np.float64(0.19034331167354449), 'spikes': 0, 'compcor_wm': 60, 'compcor_csf': 21, 'tsnr': 194.68603515625, 'ics': 87, 'ics_motion': 37}
1002  467.0s localizer GLMs
1002  475.4s LOC 2 {'sub': '1002', 'task': 'LOC', 'run': 2, 'volumes': 162, 'mean_fd': np.float64(0.16491195073287768), 'max_disp': np.float64(0.9034285128425568), 'spikes': 4, 'compcor_wm': 47, 'compcor_csf': 9, 'tsnr': 165.35833740234375, 'ics': 100, 'ics_motion': 18}
1016  553.1s localizer GLMs
1016  561.4s LOC 2 {'sub': '1016', 'task': 'LOC', 'run': 2, 'volumes': 158, 'mean_fd': np.float64(0.09288224643376247), 'max_disp': np.float64(0.2735694666578124), 'spikes': 0, 'compcor_wm': 60, 'compcor_csf': 19, 'tsnr': 170.08140563964844, 'ics': 90, 'ics_motion': 38}
1002  634.0s localizer GLMs
1002  642.4s LOC 3 {'sub': '1002', 'task': 'LOC', 'run': 3, 'volumes': 159, 'mean_fd': np.float64(0.15772543887003973), 'max_disp': np.float64(0.4655868210286816), 'spikes': 8, 'compcor_wm': 50, 'compcor_csf': 10, 'tsnr': 170.36190795898438, 'ics': 100, 'ics_motion': 27}
1016  829.7s localizer GLMs
1016  838.3s LOC 3 {'sub': 
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > fix2.py <<'E'
p="entries/kamps-2025/affordance.py";s=open(p).read()
i=s.index("def film(");j=s.index("def nuisance(")
s=s[:i]+'''def film(Y, X, bins=100):
    """GLM with FILM's prewhitening: residual autocorrelation, Tukey taper of sqrt(T) lags, whitening in the frequency
    domain (Woolrich et al. 2001) [paper: Modeling]. Voxels are put in up to 100 bins by their lag-1 autocorrelation
    and share their bin's mean autocorrelation, as nilearn does for its AR(1) model, in place of FILM's smoothing over
    neighbours [standard; compared with one filter per voxel in the notebook]. bins=None gives each voxel its own.
    Returns beta (p x V), the unscaled covariance (V x p x p of float32), sigma^2 and the degrees of freedom."""
    T, V = Y.shape
    Y, X = np.asarray(Y, "float64"), np.asarray(X, "float64")
    p = X.shape[1]
    R = Y - X @ (np.linalg.pinv(X) @ Y)
    M = int(round(np.sqrt(T)))
    nf = 2 * T
    ac = np.stack([(R[:T - k] * R[k:]).sum(0) for k in range(M)])
    ac = ac / np.maximum(ac[0], 1e-12)
    ac *= 0.5 * (1 + np.cos(np.pi * np.arange(M) / M))[:, None]
    del R
    groups = (np.array_split(np.argsort(ac[1], kind="stable"), min(bins, V)) if bins else [np.array([v]) for v in range(V)])
    beta, cov, s2 = np.empty((p, V)), np.empty((V, p, p), "float32"), np.empty(V)
    dof = T - np.linalg.matrix_rank(X)
    Xf = np.fft.rfft(X, nf, axis=0)
    for g in groups:
        a = ac[:, g].mean(1)
        full = np.zeros(nf)
        full[:M] = a
        full[-(M - 1):] = a[1:][::-1]
        W = (1 / np.sqrt(np.maximum(np.fft.rfft(full).real, 0.01)))[:, None]
        Xw = np.fft.irfft(Xf * W, nf, axis=0)[:T]
        Yw = np.fft.irfft(np.fft.rfft(Y[:, g], nf, axis=0) * W, nf, axis=0)[:T]
        C = np.linalg.pinv(Xw.T @ Xw, hermitian=True, rcond=1e-10)
        b = C @ (Xw.T @ Yw)
        beta[:, g], cov[g], s2[g] = b, C, ((Yw - Xw @ b) ** 2).sum(0) / dof
    return beta, cov, s2, dof


'''+s[j:]
# only keep the covariance of leading columns to save memory
s=s.replace("def film(Y, X, bins=100):","def film(Y, X, bins=100, keep=0):").replace('np.empty((V, p, p), "float32")','np.empty((V, keep, keep))').replace("cov[g], s2[g] = b, C,","cov[g], s2[g] = b, C[:keep, :keep],").replace("covariance (V x p x p of float32)","covariance of the first `keep` columns")
s=s.replace("film(H @ Y, D)\n    out = {}","film(H @ Y, D, keep=4)\n    out = {}").replace("C[:, :4, :4], c)","C, c)")
s=s.replace('"antsRegistrationSyN[s]"','"antsRegistrationSyNQuick[s]"').replace("<= 24","<= 16").replace("within 24 mm","within 16 mm")
open(p,"w").write(s)
E
python3 fix2.py
cat > cmp.py <<'E'
import sys,time,numpy as np
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
rng=np.random.default_rng(0);T=235;V=1500
e=rng.normal(size=(T+50,V));rho=rng.uniform(0,.6,V)
for t in range(1,T+50):e[t]+=rho*e[t-1]
X=np.c_[rng.normal(size=(T,60)),np.ones(T)];B=rng.normal(size=(61,V));Y=e[50:]+X@B
t=time.time();a=af.film(Y,X,keep=4);t1=time.time();b=af.film(Y,X,bins=None,keep=4);print("binned",t1-t,"exact",time.time()-t1)
print("beta rms err: binned",np.sqrt(((a[0]-B)[:60]**2).mean()),"exact",np.sqrt(((b[0]-B)[:60]**2).mean()),"between",np.sqrt(((a[0]-b[0])[:60]**2).mean()))
z=(a[0][0]-B[0])/np.sqrt(a[1][:,0,0]*a[2]);print("t sd (should be ~1.02)",z.std())
E
timeout 100 v/bin/python cmp.py &
cat > cor.py <<'E'
import pickle,numpy as np,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as p
f,a=p.subplots(2,6,figsize=(20,7))
for r,s in enumerate(("1002","1016")):
  o=pickle.load(open("sub_%s.pkl"%s,"rb"));t,c=o["t1"],o["coreg"];print(t.shape,c.shape)
  nz=np.argwhere(t>0);lo,hi=nz.min(0),nz.max(0);m=(lo+hi)//2
  sl=[(m[0]+8,slice(None),slice(None)),(slice(None),lo[1]+(hi[1]-lo[1])//4 ,slice(None)),(slice(None),slice(None),m[2])]
  for i,q in enumerate(sl):
    a[r,2*i].imshow(t[q].T,cmap="gray",origin="lower");a[r,2*i+1].imshow(c[q].T,cmap="gray",origin="lower");a[r,2*i+1].contour(t[q].T,[np.percentile(t[t>0],30)],colors="r",linewidths=.5)
p.tight_layout();p.savefig("cor.png",dpi=55)
E
v/bin/python cor.py & wait
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/cor.png"
}
```

```
(88, 128, 128) (88, 128, 128)
(88, 128, 128) (88, 128, 128)
binned 0.5089702606201172 exact 0.9474377632141113
beta rms err: binned 0.07400562687503799 exact 0.07487300263356374 between 0.010912206998051798
t sd (should be ~1.02) 0.9921131077076316
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; P=entries/kamps-2025/affordance.py
sed -i 's/m = s > 0.35 \* np.percentile(s, 98)/m = s > 0.15 * np.percentile(s, 98)                    # low, since the signal falls off far from the coil/' $P
sed -i 's/            out\["t1"\] = an/            out["refmask"], out["refvol"] = ref.mask, ref.smoothed\n            out["t1"] = an/' $P
for s in 1002 1016 1007 1010; do timeout 600 v/bin/python dev2.py $s 1 > log_$s.txt 2>&1 & done; wait; for s in 1002 1016 1007 1010; do cut -c1-330 log_$s.txt | sed 's/np.float64//g'; done
cat > m.py <<'E'
import pickle,numpy as np,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as p
f,a=p.subplots(2,8,figsize=(20,6))
for i,s in enumerate(("1002","1016","1007","1010")):
  o=pickle.load(open("sub_%s.pkl"%s,"rb"));v,m=o["refvol"],o["refmask"]
  for r,q in enumerate([(slice(None),slice(None),25),(52,slice(None),slice(None))]):
    a[r,2*i].imshow(v[q].T,cmap="gray",origin="lower");a[r,2*i].contour(m[q].T,[.5],colors="r",linewidths=.6)
    c,t=o["coreg"],o["t1"];q2=[(slice(None),slice(None),72),(52,slice(None),slice(None))][r]
    a[r,2*i+1].imshow(c[q2].T,cmap="gray",origin="lower");a[r,2*i+1].contour(t[q2].T,[np.percentile(t[t>0],35)],colors="r",linewidths=.4)
p.tight_layout();p.savefig("m.png",dpi=60)
E
v/bin/python m.py; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m.png"
}
```

```
1002   55.5s anatomy
1002   84.5s coregistration {'space': 43439, 'grid4': 28549, 'wm': 28877, 'csf': 667}
1002   91.2s LOC 1 {'sub': '1002', 'task': 'LOC', 'run': 1, 'volumes': 168, 'mean_fd': (0.12331609804204924), 'max_disp': (0.3954324107987551), 'spikes': 0, 'compcor_wm': 58, 'compcor_csf': 12, 'tsnr': 176.6172637939453, 'ics': 100, 'ics_motion': 32}
1002   94.8s localizer GLMs
1002  104.6s LOC 2 {'sub': '1002', 'task': 'LOC', 'run': 2, 'volumes': 162, 'mean_fd': (0.17054445030794158), 'max_disp': (1.0594579127698274), 'spikes': 12, 'compcor_wm': 49, 'compcor_csf': 9, 'tsnr': 152.57040405273438, 'ics': 100, 'ics_motion': 25}
1002  106.8s localizer GLMs
1002  116.8s LOC 3 {'sub': '1002', 'task': 'LOC', 'run': 3, 'volumes': 159, 'mean_fd': (0.1589261545579753), 'max_disp': (0.4578665672642017), 'spikes': 9, 'compcor_wm': 52, 'compcor_csf': 10, 'tsnr': 160.92547607421875, 'ics': 100, 'ics_motion': 27}
1002  119.4s localizer GLMs
1002  119.4s candidates 13170
1002  129.1s EXP 1 {'sub': '1002', 'task': 'EXP', 'run': 1, 'volumes': 203, 'mean_fd': (0.1685596707848827), 'max_disp': (0.5015188357963148), 'spikes': 9, 'compcor_wm': 64, 'compcor_csf': 13, 'tsnr': 136.37901306152344, 'ics': 100, 'ics_motion': 33}
129.0596432685852 1.17232
1016   49.0s anatomy
1016   74.6s coregistration {'space': 43439, 'grid4': 28549, 'wm': 33090, 'csf': 1787}
1016   81.3s LOC 1 {'sub': '1016', 'task': 'LOC', 'run': 1, 'volumes': 158, 'mean_fd': (0.11507722480781758), 'max_disp': (0.5214677829244507), 'spikes': 2, 'compcor_wm': 60, 'compcor_csf': 20, 'tsnr': 182.62841796875, 'ics': 87, 'ics_motion': 34}
1016   85.7s localizer GLMs
1016   95.1s LOC 2 {'sub': '1016', 'task': 'LOC', 'run': 2, 'volumes': 158, 'mean_fd': (0.11112086651790216), 'max_disp': (0.3259458633715267), 'spikes': 0, 'compcor_wm': 61, 'compcor_csf': 19, 'tsnr': 161.2457275390625, 'ics': 88, 'ics_motion': 42}
1016   99.7s localizer GLMs
1016  110.0s LOC 3 {'sub': '1016', 'task': 'LOC', 'run': 3, 'volumes': 158, 'mean_fd':
[... 24 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > mk.py <<'E'
import pickle,numpy as np,matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as p
from scipy import ndimage
def mask(s,th=.35):
  m=s>th*np.percentile(s,98)
  for ax in (2,0,1):
    m=np.moveaxis(np.stack([ndimage.binary_fill_holes(x) for x in np.moveaxis(m,ax,0)]),0,ax)
  m=ndimage.binary_opening(m,iterations=4)
  l,n=ndimage.label(m);m=l==1+np.argmax(ndimage.sum(m,l,range(1,n+1)))
  return m
f,a=p.subplots(3,8,figsize=(20,8))
for i,s in enumerate(("1002","1016","1007","1010")):
  v=pickle.load(open("sub_%s.pkl"%s,"rb"))["refvol"]
  for j,th in enumerate((.3,.38)):
    m=mask(v,th);print(s,th,m.sum()*8.8/1e6,"L")
    for r,q in enumerate([(slice(None),slice(None),14),(slice(None),slice(None),25),(52,slice(None),slice(None))]):
      a[r,2*i+j].imshow(v[q].T,cmap="gray",origin="lower");a[r,2*i+j].contour(m[q].T,[.5],colors="r",linewidths=.6)
p.tight_layout();p.savefig("m.png",dpi=60)
E
v/bin/python mk.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/m.png"
}
```

```
1002 0.3 1.34574 L
1002 0.38 1.1720544000000002 L
1016 0.3 1.4513312000000003 L
1016 0.38 1.29426 L
1007 0.3 1.308208 L
1007 0.38 1.2202784000000002 L
1010 0.3 1.4664760000000003 L
1010 0.38 1.2582504 L
Shell cwd was reset to
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > fix3.py <<'E'
p="entries/kamps-2025/affordance.py";s=open(p).read()
i=s.index("        m = s > 0.15 *");j=s.index("        g = np.stack(np.gradient(s), -1)")
s=s[:i]+'''        m = s > 0.3 * np.percentile(s, 98)
        for ax in (2, 0, 1):                                        # the signal falls off in the middle of the brain
            m = np.moveaxis(np.stack([ndimage.binary_fill_holes(x) for x in np.moveaxis(m, ax, 0)]), 0, ax)
        m = ndimage.binary_opening(m, iterations=4)                 # cuts the scalp
        lab, n = ndimage.label(m)
        self.mask = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1)))
'''+s[j:]
i=s.index("            # edge correction");j=s.index("            Tlast = np.eye(4)\n")
s=s[:i]+'''            # edge correction: the share of the smoothing kernel inside the brain
            edge = ndimage.gaussian_filter(A["mask"].reshape(A["shape"]).astype("float32"), SIGMA_MM / 2, truncate=3)
            edge = np.maximum(edge.ravel()[space], 0.3)
            out["inside"] = (_sample(ref.smoothed, np.linalg.inv(ref.affine), pts["space"])
                             > 0.1 * np.percentile(ref.smoothed, 98))           # inside the field of view
'''+s[j:]
s=s.replace('''            for v in A["wang"].values():
                keep |= v[space]
''','''            for v in (*A["wang"].values(), *A["julian"].values()):
                keep |= v[space]
''')
open(p,"w").write(s)
E
python3 fix3.py
printf '%s\n' 1006 1014 1001 1002 1003 1004 1005 1007 1008 1010 1011 1012 1013 1015 1016 1017 | xargs -P 4 -I{} sh -c 'timeout 1200 v/bin/python dev2.py {} -1 > log_{}.txt 2>&1'
for f in log_*; do tail -n 1 $f; done; grep -l Error log_*; date -u; ls -l sub_*.pkl | awk '{s+=$5}END{print NR,s/1e9}'
```

```
196.42027258872986 1.316996
196.58235621452332 1.393636
211.51645708084106 1.396092
223.7401258945465 1.372176
219.81861782073975 1.383188
251.8440456390381 1.424704
155.32405471801758 1.267504
221.56634974479675 1.36562
220.9590766429901 1.399856
217.99010801315308 1.469076
194.6025321483612 1.33296
178.9823875427246 1.322364
234.699716091156 1.401772
205.63571453094482 1.321456
218.54323768615723 1.504312
212.9813187122345 1.46206
Sat Jan  2 09:41:23 UTC 2027
16 3.20774
Shell cwd was reset to
```

**Agent**

All 16 participants ran without errors in 14.5 minutes, so the notebook will fit the limit. Now the region rule: first, what do the localizer clusters look like per participant?

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat >> entries/kamps-2025/affordance.py <<'E'


# --- regions ---
P_LOC, N_TOP = 1e-3, 50                                             # [claims C]


def region_setup(A):
    """Distances from every search voxel to every parcel, and the grid coordinates used for clusters."""
    sp = search_space(A)
    D = {k: 2 * ndimage.distance_transform_edt(~m.reshape(A["shape"])).ravel()[sp] for k, m in A["julian"].items()}
    return dict(space=sp, x=A["xyz"][sp, 0], dist=D, shape=A["shape"],
                julian={k: m[sp] for k, m in A["julian"].items()}, wang={k: m[sp] for k, m in A["wang"].items()})


def scene_cluster(S, t, thr, reg, h, rule="cluster", margin=10):
    """Search-space indices of the voxels a scene region's top 50 are taken from.

    rule 'cluster' (main) [assumption, claims O1]: suprathreshold voxels of the hemisphere are divided between the
      three regions by the nearest parcel, which cuts a cluster that spans two regions. Of the contiguous clusters
      (26 neighbours) of a region's share, the one holding the highest t within 10 mm of the parcel is taken, whole.
    rule 'enlarged' (variant): all suprathreshold voxels within 10 mm of the parcel.
    rule 'parcel' (variant): the published parcel, without a threshold, the plan the authors rejected.
    """
    side = S["x"] < 0 if h == "L" else S["x"] > 0
    if rule == "parcel":
        return np.flatnonzero(S["julian"][reg, h] & side & np.isfinite(t))
    d = np.stack([S["dist"][r, h] for r in SCENE])
    share = side & (t > thr) & (np.argmin(d, 0) == SCENE.index(reg))
    near = S["dist"][reg, h] <= margin
    if rule == "enlarged" or not (share & near).any():
        return np.flatnonzero(share & near)
    vol = np.zeros(int(np.prod(S["shape"])), bool)
    vol[S["space"][share]] = True
    lab = ndimage.label(vol.reshape(S["shape"]), np.ones((3, 3, 3)))[0].ravel()[S["space"]]
    ok = np.flatnonzero(share & near)
    return np.flatnonzero((lab == lab[ok[np.argmax(t[ok])]]) & share)


def pick_regions(S, sub, smoothing="gauss", motion="six", rank="t", rule="cluster", evc="V1"):
    """{(region, hemisphere): search-space indices} and {..: number of voxels to choose from}. A scene region needs 50
    voxels in each hemisphere [claims C, preregistration Amendment 2]; otherwise the participant lacks it."""
    ins = sub["inside"]
    b, t, dof = sub["loc"][smoothing, motion, "scenes>objects"]
    t = np.where(ins, t, -np.inf)
    thr = stats.t.isf(P_LOC, dof)
    out, size = {}, {}
    for h in HEMIS:
        for reg in SCENE:
            c = scene_cluster(S, t, thr, reg, h, rule)
            size[reg, h] = len(c)
            out[reg, h] = c[np.argsort(-(t if rank == "t" else b)[c], kind="stable")[:N_TOP]]
        b2, t2, _ = sub["loc"][smoothing, motion, "all>fixation"]
        c = np.flatnonzero(S["wang"][evc, h] & ins)
        size["EVC", h] = len(c)
        out["EVC", h] = c[np.argsort(-(t2 if rank == "t" else b2)[c], kind="stable")[:N_TOP]]
    return out, size
E
cat > roi.py <<'E'
import sys,pickle,glob,numpy as np
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
A=pickle.load(open("A.pkl","rb"));S=af.region_setup(A);X=A["xyz"][S["space"]]
lite={}
for f in sorted(glob.glob("sub_*.pkl")):
  o=pickle.load(open(f,"rb"));s=o["sub"];lite[s]={k:o[k] for k in("sub","loc","inside","cand","info","loc_runs")}
pickle.dump(lite,open("lite.pkl","wb"))
for s,o in lite.items():
  for sm in ("gauss","aroma"):
    r,n=af.pick_regions(S,o,sm);t=o["loc"][sm,"six","scenes>objects"][1]
    print(s,sm[:2],o["loc_runs"]," | ".join(f"{k[0]}{k[1]} {n[k]:5d} "+(f"{t[r[k]].max():4.1f} "+",".join("%d"%c for c in X[r[k]].mean(0)) if len(r[k]) else "-") for k in n if k[0]!="EVC"), "EVC t %.1f %.1f"%tuple(o["loc"][sm,"six","all>fixation"][1][r["EVC",h]].mean() for h in "LR"))
E
timeout 300 v/bin/python roi.py
```

```
1001 ga 3 OPAL   591  9.5 -35,-84,20 | PPAL   302  8.2 -22,-53,-21 | MPAL    10  3.8 -18,-52,19 | OPAR   860 10.0 40,-79,17 | PPAR   454  7.7 31,-47,-14 | MPAR   532  9.2 18,-75,38 EVC t 4.4 4.3
1001 ar 3 OPAL   694  9.4 -35,-84,20 | PPAL   338  9.3 -23,-53,-21 | MPAL    30  4.7 -19,-62,5 | OPAR   923 10.2 39,-81,19 | PPAR   493  7.5 30,-47,-14 | MPAR   500  8.9 18,-76,41 EVC t 4.4 4.6
1002 ga 3 OPAL  1183  9.6 -32,-85,27 | PPAL   825  9.0 -18,-41,-15 | MPAL   783  7.9 -16,-61,11 | OPAR   800 11.7 30,-83,31 | PPAR   785  8.1 24,-36,-14 | MPAR  1950  9.0 13,-62,21 EVC t 4.5 5.1
1002 ar 3 OPAL  1113  9.7 -31,-84,26 | PPAL   794  9.7 -19,-41,-16 | MPAL   721  8.2 -17,-61,12 | OPAR   746 11.3 30,-82,30 | PPAR   834  8.2 20,-35,-16 | MPAR  2082  8.7 14,-63,21 EVC t 4.9 5.0
1003 ga 3 OPAL   271  7.3 -40,-83,20 | PPAL   751 10.8 -25,-46,-10 | MPAL   477  7.3 -17,-60,9 | OPAR   483  8.1 37,-82,16 | PPAR   599  9.0 23,-45,-12 | MPAR   228 10.9 17,-78,44 EVC t 8.2 7.5
1003 ar 3 OPAL   315  8.0 -41,-83,20 | PPAL   812 10.6 -25,-45,-10 | MPAL   535  7.6 -17,-60,8 | OPAR   509  8.1 37,-82,16 | PPAR   690  9.3 23,-45,-12 | MPAR   830 12.1 17,-79,44 EVC t 8.6 7.3
1004 ga 3 OPAL   333 10.1 -30,-81,12 | PPAL   626 12.6 -27,-47,-7 | MPAL   216  8.8 -21,-59,6 | OPAR   310  8.1 31,-76,15 | PPAR   935 10.2 30,-44,-9 | MPAR   591  8.8 23,-56,14 EVC t 7.8 10.3
1004 ar 3 OPAL   334  9.4 -29,-82,12 | PPAL   633 11.9 -27,-47,-7 | MPAL   257  9.1 -21,-59,6 | OPAR   349  8.0 31,-76,16 | PPAR   997 10.6 31,-43,-9 | MPAR   764  9.3 23,-60,21 EVC t 8.1 10.5
1005 ga 3 OPAL  1003 11.0 -31,-85,27 | PPAL   601  8.1 -27,-45,-17 | MPAL   168  6.3 -21,-70,19 | OPAR   746 12.5 46,-74,29 | PPAR   596  8.6 28,-49,-10 | MPAR   288  7.7 24,-54,15 EVC t 8.8 7.9
1005 ar 3 OPAL  1006 11.3 -30,-85,27 | PPAL   658  8.0 -27,-45,-17 | MPAL   200  6.7 -22,-69,19 | OPAR   777 11.6 45,-74,29 | PPAR   608  9.0 28,-49,-9 | MPAR   303  8.1 25,-55,16 EVC t 8.3 7.4
1006 ga 3 OPAL  1060 11.2 -35,-85,14 | PPAL   493 10.7 -16
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > osf.py <<'E'
import json,urllib.request,hashlib,io
def g(u): return json.load(urllib.request.urlopen(u,timeout=60))
def walk(u,d=""):
  while u:
    r=g(u)
    for x in r["data"]:
      a=x["attributes"]
      if a["kind"]=="folder": yield from walk(x["relationships"]["files"]["links"]["related"]["href"],d+a["name"]+"/")
      else: yield d+a["name"],a["size"],x["links"]["download"],a["extra"]["hashes"]["sha256"]
    u=r["links"].get("next")
L=list(walk("https://api.osf.io/v2/nodes/6mbrc/files/osfstorage/?page[size]=100"))
for l in L[:80]: print(l[:3],l[3][:8])
import openpyxl
for n,s,u,h in L:
  if n.endswith("data_dictionary.xlsx"):
    wb=openpyxl.load_workbook(io.BytesIO(urllib.request.urlopen(u).read()))
    for ws in wb:
      print("==",ws.title)
      for r in ws.iter_rows(values_only=True):
        if any(c is not None for c in r): print(" | ".join(str(c) for c in r if c is not None)[:420])
E
uv pip install -q --python v/bin/python openpyxl; timeout 200 v/bin/python osf.py
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; sed -n '83,176p' paper/*.txt | grep -n -i "figure 3\|fig. 3\|matri\|cell\|within\|room type\|textur" | cut -c1-1800 | head -c 14000
```

```
('preregistration/PreregExp1_10-25-22.pdf', 2351509, 'https://osf.io/download/qtwb5/') 7b26a73b
('preregistration/PreregExp1_11-13-22.pdf', 2353846, 'https://osf.io/download/p2smu/') 4e25e83c
('preregistration/PreregExp1_3-1-23.docx', 2030093, 'https://osf.io/download/3grdh/') 1253cfc4
('data/multivariate_results.csv', 24240, 'https://osf.io/download/qa437/') 3de7b18e
('data/univariate_results.csv', 24922, 'https://osf.io/download/7kp4z/') 3bd2f0d6
('scripts/experimental presentation scripts/psy_record_keypresses.m', 828, 'https://osf.io/download/wbqfj/') 408491da
('scripts/experimental presentation scripts/runANA.m', 7571, 'https://osf.io/download/xj2r3/') 03183e19
('scripts/analysis scripts/stats_egomotion.R', 20816, 'https://osf.io/download/rsm9z/') 70b42e39
('scripts/analysis scripts/stats_affordance.R', 25951, 'https://osf.io/download/9pzse/') 0827ad92
('scripts/analysis scripts/stats_expectation.R', 20208, 'https://osf.io/download/dmafj/') 198f579c
('metadata/data_dictionary.xlsx', 11080, 'https://osf.io/download/kmpxc/') 13d3e89e
('metadata/participant_info.xlsx', 9283, 'https://osf.io/download/r3a4y/') 3d018763
('stimuli/experimental_stimuli/room1_cond1_A.mov', 2988157, 'https://osf.io/download/bmp8z/') c7130596
('stimuli/experimental_stimuli/room1_cond1_B.mov', 3176281, 'https://osf.io/download/mwy96/') b1189b1f
('stimuli/experimental_stimuli/room1_cond3_A.mov', 2993532, 'https://osf.io/download/kheav/') 2c629d3c
('stimuli/experimental_stimuli/room1_cond2_B.mov', 3176426, 'https://osf.io/download/s3cgw/') a5b020d0
('stimuli/experimental_stimuli/room1_cond2_A.mov', 3169237, 'https://osf.io/download/q9zht/') 2e933d97
('stimuli/experimental_stimuli/room1_cond3_B.mov', 3174469, 'https://osf.io/download/sgf8q/') 6a1825c4
('stimuli/experimental_stimuli/room1_cond4_A.mov', 2970655, 'https://osf.io/download/vhj8b/') 7c5660c1
('stimuli/experimental_stimuli/room1_cond5_B.mov', 3164581, 'https://osf.io/download/s6wrg/') 6eaf849e
[... 108 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat >> entries/kamps-2025/affordance.py <<'E'


# --- readings of the open details ---
DURATIONS = (2.5, 3.0)                                              # [claims O6 a, b]
ONEBACK = ("own", "repeat")                                         # [claims O7 b, a]
RANKS = ("t", "beta")                                               # [claims O2 a, b]
EVCS = ("V1", "V1-V3")                                              # [claims O8 a, b]
ROOM_MODELS = ("room_all", "room_main")                             # [claims O9 b, a]
# The reading adopted where readings disagree [assumption; reasons in the notebook and the attempt record].
BASE = dict(smoothing="gauss", motion="six", duration=2.5, oneback="own", rank="t", evc="V1", rooms="room_all",
            rule="cluster")
RULES = ("cluster", "cut10", "enlarged", "parcel")


def all_picks(S, sub):
    """Regions under every definition: {(smoothing, motion, rank, rule, evc): (voxels, sizes)}."""
    return {(s, m, k, r, e): pick_regions(S, sub, s, m, k, r, e) for s in SMOOTHINGS for m in MOTIONS for k in RANKS
            for r in RULES for e in EVCS if (s, m, "scenes>objects") in sub["loc"]}


def run_betas(run, tr, bins=25):
    """Betas of one run under every GLM reading: {(smoothing, motion, duration, oneback, model): conditions x voxels}."""
    out = {}
    for s in run["Y"]:
        for m in MOTIONS:
            for d in DURATIONS:
                for o in ONEBACK:
                    for model in ("cond",) + ROOM_MODELS:
                        out[s, m, d, o, model] = experiment_glm(run, run["Y"][s], tr, model, o, d, m, bins)
    return out


# --- measures ---
def split_half_distances(B):
    """Mean Euclidean distance between condition i in one half of the runs and j in the other, over every split in
    half (2 against 3 runs when five are usable) [claims E]. B: runs x conditions x voxels."""
    n = len(B)
    k = n // 2
    D = []
    for a in itertools.combinations(range(n), k):
        b = [i for i in range(n) if i not in a]
        P, Q = B[list(a)].mean(0), B[b].mean(0)
        D.append(np.sqrt(((P[:, None] - Q[None]) ** 2).sum(-1)))
    D = np.mean(D, 0)
    return (D + D.T) / 2


# Conditions by content, with the codes of the stimulus files (the script's numbers) [claims, CONDITION NUMBERS].
DOOR = {1: "B", 2: "L", 3: "R", 6: "B", 7: "L", 8: "R", 11: "L", 12: "L", 13: "R", 14: "R"}
MOVE = {1: "F", 2: "F", 3: "F", 6: "K", 7: "K", 8: "K", 11: "TL", 13: "TL", 12: "TR", 14: "TR"}  # K is backward
OPPOSITE = {"F": "K", "K": "F", "TL": "TR", "TR": "TL"}
FWD, BACK, TURNS = (1, 2, 3), (6, 7, 8), (11, 12, 13, 14)
CONSISTENT = {c: DOOR[c] == MOVE[c][1] for c in TURNS}


def _contrast(D, conds, within, between, pairs_once=False):
    """Mean distance over 'between' cells minus the mean over 'within' cells of the conditions' matrix."""
    w, b = [], []
    for i in conds:
        for j in conds:
            if pairs_once and j < i:
                continue
            d = D[i - 1, j - 1]
            if within(i, j):
                w.append(d)
            elif between(i, j):
                b.append(d)
    return np.mean(b) - np.mean(w)


def pattern_measures(D, R, pairs_once=False):
    """Between minus within for each analysis of the paper [claims E and each criterion; paper: Figure 3A;
    data_dictionary.xlsx]. D: 14 x 14 distances, R: 8 x 8 distances between room types."""
    sd, sm = (lambda i, j: DOOR[i] == DOOR[j]), (lambda i, j: MOVE[i] == MOVE[j])
    op = lambda i, j: MOVE[j] == OPPOSITE[MOVE[i]]
    c = lambda conds, w, b: _contrast(D, conds, w, b, pairs_once)
    fb, ten = FWD + BACK, FWD + BACK + TURNS
    same, other = (lambda i, j: i == j), (lambda i, j: i != j)
    side = {2: "L", 3: "R", 4: "L", 5: "R"}
    return dict(
        afford=c(fb, sd, lambda i, j: not sd(i, j)),
        afford_gen=c(fb, lambda i, j: sd(i, j) and op(i, j), lambda i, j: not sd(i, j) and op(i, j)),
        afford_fwd=c(FWD, sd, lambda i, j: not sd(i, j)),
        afford_back=c(BACK, sd, lambda i, j: not sd(i, j)),
        ego=c(ten, sm, op),
        ego_gen=c(ten, lambda i, j: sm(i, j) and not sd(i, j), lambda i, j: op(i, j) and not sd(i, j)),
        fwdback=c(fb, sm, op),
        leftright=c(TURNS, sm, op),
        conflict=c(TURNS, lambda i, j: CONSISTENT[i] == CONSISTENT[j], lambda i, j: CONSISTENT[i] != CONSISTENT[j]),
        conflict_b=c(TURNS, lambda i, j: i != j and CONSISTENT[i] == CONSISTENT[j],
                     lambda i, j: CONSISTENT[i] != CONSISTENT[j]),
        inverted=c((4, 5), same, other),
        inverted_gen=c((2, 3, 4, 5), lambda i, j: (i < 4) != (j < 4) and side[i] == side[j],
                       lambda i, j: (i < 4) != (j < 4) and side[i] != side[j]),
        inverted_alt=c((9, 10), same, other),
        rooms=_contrast(R, range(1, 9), same, other, pairs_once),
    )


def response_measures(U):
    """Differences of mean beta [claims D]. U: {'L': 14 betas, 'R': 14 betas}, the hemispheres' mean responses."""
    both = (U["L"] + U["R"]) / 2
    m = lambda u, cs: np.mean([u[c - 1] for c in cs])
    con = lambda f: np.mean([f(U[h], "R" if h == "L" else "L") - f(U[h], h) for h in HEMIS])
    door = lambda u, s: m(u, [c for c in (2, 3, 7, 8) if DOOR[c] == s])
    turn = lambda u, s: m(u, [c for c in TURNS if MOVE[c] == "T" + s])

    def agree(field):
        v = []
        for h in HEMIS:
            s = ("R" if h == "L" else "L") if field == "contra" else h
            v.append(m(U[h], [c for c in TURNS if MOVE[c] == "T" + s and CONSISTENT[c]])
                     - m(U[h], [c for c in TURNS if MOVE[c] == "T" + s and not CONSISTENT[c]]))
        return np.mean(v)
    return dict(door=con(door), turn=con(turn), fwd=m(both, FWD) - m(both, BACK),
                cons_contra=agree("contra"), cons_ipsi=agree("ipsi"),
                field=agree("contra") - agree("ipsi"),
                consistent=m(both, [c for c in TURNS if CONSISTENT[c]]) - m(both, [c for c in TURNS if not CONSISTENT[c]]),
                twodoor=m(both, [1]) - m(both, [2, 3]), twodoor_fb=m(both, [1, 6]) - m(both, [2, 3, 7, 8]))


def measures(subs, reading, pairs_once=False, min_voxels=N_TOP):
    """Every difference score, as {measure: DataFrame participants x regions}; a region a participant lacks is NaN."""
    q = {**BASE, **reading}
    glm = (q["smoothing"], q["motion"], q["duration"], q["oneback"])
    rows = {}
    for s, o in subs.items():
        pick, size = o["picks"][q["smoothing"], q["motion"], q["rank"], q["rule"], q["evc"]]
        pos = {v: i for i, v in enumerate(o["cand"])}
        C = np.stack([o["betas"][r][glm + ("cond",)] for r in sorted(o["betas"])])
        W = np.stack([o["betas"][r][glm + (q["rooms"],)] for r in sorted(o["betas"])])
        for reg in REGIONS:
            if reg != "EVC" and min(size[reg, h] for h in HEMIS) < min_voxels:
                continue
            ix = {h: [pos[v] for v in pick[reg, h]] for h in HEMIS}
            al = ix["L"] + ix["R"]
            v = {**pattern_measures(split_half_distances(C[:, :, al]), split_half_distances(W[:, :, al]), pairs_once),
                 **response_measures({h: C[:, :, ix[h]].mean((0, 2)) for h in HEMIS})}
            for k, x in v.items():
                rows.setdefault(k, {}).setdefault(reg, {})[s] = x
    return {k: pd.DataFrame(v).reindex(index=sorted(subs), columns=list(REGIONS)) for k, v in rows.items()}


# --- tests ---
def ttest(x, tail):
    """Paired t-test on difference scores. tail: 'greater' or 'two-sided' [claims F]."""
    x = np.asarray(x.dropna(), float)
    r = stats.ttest_1samp(x, 0, alternative=tail)
    return dict(t=float(r.statistic), df=len(x) - 1, p=float(r.pvalue), mean=x.mean(), dz=x.mean() / x.std(ddof=1))


def interaction(df, regions):
    """Region x condition interaction of a repeated measures ANOVA with a two-level condition: the region effect in a
    one-way ANOVA on the difference scores, over participants with all regions, with the Greenhouse-Geisser correction
    when Mauchly's test is significant, as rstatix get_anova_table does [claims F]."""
    Y = df[list(regions)].dropna().to_numpy(float)
    n, k = Y.shape
    R = Y - Y.mean(1, keepdims=True) - Y.mean(0) + Y.mean()
    F = n * ((Y.mean(0) - Y.mean()) ** 2).sum() / (k - 1) / ((R ** 2).sum() / ((n - 1) * (k - 1)))
    d1, d2, eps, pm = k - 1, (n - 1) * (k - 1), 1.0, np.nan
    if k > 2:
        C = linalg.helmert(k)
        L = C @ np.cov(Y.T) @ C.T
        W = np.linalg.det(L) / (np.trace(L) / (k - 1)) ** (k - 1)
        f = 1 - (2 * (k - 1) ** 2 + (k - 1) + 2) / (6 * (k - 1) * (n - 1))
        pm = float(stats.chi2.sf(-(n - 1) * f * np.log(W), k * (k - 1) / 2 - 1))
        if pm < 0.05:
            eps = np.trace(L) ** 2 / ((k - 1) * (L ** 2).sum())
    return dict(F=float(F), df1=d1 * eps, df2=d2 * eps, p=float(stats.f.sf(F, d1 * eps, d2 * eps)), n=n,
                means=Y.mean(0), mauchly_p=pm)
E
cat > fix4.py <<'E'
p="entries/kamps-2025/affordance.py";s=open(p).read()
s=s.replace("def experiment_glm(run, Y, tr, model, oneback, duration, motion):","def experiment_glm(run, Y, tr, model, oneback, duration, motion, bins=100):")
s=s.replace("    b = film(H @ Y, D)[0]\n    n = 14","    b = film(H @ Y, D, bins)[0]\n    n = 14")
s=s.replace('''    rule 'enlarged' (variant)''','''    rule 'cut10' (variant): the same, with the region's share cut 10 mm from the parcel.
    rule 'enlarged' (variant)''')
s=s.replace('''    near = S["dist"][reg, h] <= margin
''','''    near = S["dist"][reg, h] <= margin
    if rule == "cut10":
        share = share & near
''')
open(p,"w").write(s)
E
python3 fix4.py
cat > bet.py <<'E'
import sys,pickle,time
sys.path.insert(0,"entries/kamps-2025")
import affordance as af,numpy as np
A=pickle.load(open("A.pkl","rb"));S=af.region_setup(A);s=sys.argv[1]
import json,io,pandas as pd
T=json.load(open("tsv.json"))
o=pickle.load(open(f"sub_{s}.pkl","rb"));o["picks"]=af.all_picks(S,o)
un=np.unique(np.concatenate([v for p,_ in o["picks"].values() for v in p.values()]));idx=np.searchsorted(o["cand"],un)
assert (o["cand"][idx]==un).all();o["cand"]=un;o["betas"]={};t=time.time()
for r,run in o["exp"].items():
  run["Y"]={k:v[:,idx] for k,v in run["Y"].items()}
  tr=af.trial_table(pd.read_csv(io.StringIO(T[af.run_name(s,"EXP",r,"events.tsv")].lstrip("\ufeff")),sep="\t"))
  if r==min(o["exp"]) and s=="1002":
    import itertools
    a=af.experiment_glm(run,run["Y"]["gauss"],tr,"cond","own",2.5,"six",25);b=af.experiment_glm(run,run["Y"]["gauss"],tr,"cond","own",2.5,"six",None)
    print("25 bins vs exact: r",np.corrcoef(a.ravel(),b.ravel())[0,1],"rms diff/sd",np.std(a-b)/np.std(b));t=time.time()
  o["betas"][r]=af.run_betas(run,tr)
print(s,len(un),"s/run",(time.time()-t)/len(o["exp"]))
for k in ("t1","coreg","warped","refvol","refmask"):o.pop(k)
pickle.dump(o,open(f"b_{s}.pkl","wb"))
E
timeout 300 v/bin/python bet.py 1002
```

```
25 bins vs exact: r 0.9963560432275188 rms diff/sd 0.08988386
1002 1140 s/run 3.1020198663075766
Shell cwd was reset to
```

**Agent**

Pooled and exact betas agree at r = 0.996. Running all participants, and writing the claim decisions strictly from the criteria before I look at any result.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat >> entries/kamps-2025/affordance.py <<'E'


# --- the criteria, claim by claim ---
REP, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"
ALPHA = 0.05                                                        # [claims F]


def _three(full, part):
    return REP if full else PART if part else NOT


def judge(M):
    """Outcome of every claim under one reading, from its criterion. {claim: (outcome, [(label, test result), ..])}.
    M: output of measures()."""
    out = {}

    def t(k, reg, tail="greater"):
        return ttest(M[k][reg], tail)

    def sig(r, sign=1):
        return r["p"] < ALPHA and sign * r["mean"] > 0

    def lab(k, rs):
        return [(f"{k} {n}", r) for n, r in rs.items()]

    def regions(cid, k):
        """Three-region interaction, and OPA against PPA and against MPA with the larger effect in OPA."""
        a = interaction(M[k], SCENE)
        p = {r: interaction(M[k], ("OPA", r)) for r in ("PPA", "MPA")}
        ok = [x["p"] < ALPHA and x["means"][0] > x["means"][1] for x in p.values()]
        out[cid] = (_three(a["p"] < ALPHA and all(ok), a["p"] < ALPHA and any(ok)),
                    [("OPA, PPA, MPA", a), ("OPA-PPA", p["PPA"]), ("OPA-MPA", p["MPA"]),
                     ("shown only: PPA-MPA", interaction(M[k], ("PPA", "MPA")))])

    def absent(cid, tests):
        """Share of tests without an effect: all, some or none."""
        ok = [r["p"] >= ALPHA for _, r in tests]
        out[cid] = (_three(all(ok), len(ok) > 1 and any(ok)), tests)

    def evc(cid, k, bigger="OPA"):
        r = interaction(M[k], ("OPA", "EVC"))
        d = r["means"][0] - r["means"][1]
        out[cid] = (REP if r["p"] < ALPHA and d > 0 else NOT, [("OPA-EVC", r)])

    # Affordance decoding
    for tag, k in (("overall", "afford"), ("generalize", "afford_gen")):
        o, p = t(k, "OPA"), t(k, "PPA")
        out[f"fig3b-affordance-{tag}-opa"] = (REP if sig(o) else NOT, [("OPA", o)])
        smaller = p["mean"] < o["mean"]
        out[f"fig3b-affordance-{tag}-ppa"] = (_three(sig(p) and smaller, sig(p)), [("PPA", p), ("OPA, for the size", o)])
        absent(f"fig3b-affordance-{tag}-mpa-absent", [("MPA", t(k, "MPA"))])
        regions(f"fig3b-affordance-{tag}-regions", k)
    absent("fig3b-affordance-evc-absent", [("overall EVC", t("afford", "EVC")), ("generalizing EVC", t("afford_gen", "EVC"))])
    absent("fig3b-affordance-opa-evc-no-difference", [("overall OPA-EVC", interaction(M["afford"], ("OPA", "EVC"))),
                                                      ("generalizing OPA-EVC", interaction(M["afford_gen"], ("OPA", "EVC")))])
    # Contralateral doors
    o = t("door", "OPA")
    out["fig4a-doors-opa"] = (REP if sig(o) else NOT, [("OPA", o)])
    absent("fig4a-doors-ppa-mpa-absent", [("PPA", t("door", "PPA")), ("MPA", t("door", "MPA"))])
    regions("fig4a-doors-regions", "door")
    absent("fig4a-doors-evc-absent", [("EVC", t("door", "EVC"))])
    evc("fig4a-doors-opa-evc", "door")
    # Room texture
    r = {x: t("rooms", x) for x in REGIONS}
    n = sum(sig(r[x]) for x in SCENE)
    out["fig5b-texture-all-regions"] = (_three(sig(r["EVC"]) and n == 3, sig(r["EVC"]) and n in (1, 2)), list(r.items()))
    a = {x: interaction(M["rooms"], ("EVC", x)) for x in SCENE}
    ok = {x: v["p"] < ALPHA and v["means"][0] > v["means"][1] for x, v in a.items()}
    out["fig5b-texture-evc-stronger"] = (_three(all(ok.values()), ok["OPA"]), [(f"EVC-{x}", v) for x, v in a.items()])
    # Ego-motion decoding
    r = {x: t("ego", x) for x in SCENE}
    out["fig3b-egomotion-overall-scene-regions"] = (_three(all(map(sig, r.values())), sig(r["OPA"])), list(r.items()))
    absent("fig3b-egomotion-overall-regions-no-difference", [("OPA, PPA, MPA", interaction(M["ego"], SCENE))])
    r = {x: t("ego_gen", x) for x in ("OPA", "PPA")}
    out["fig3b-egomotion-generalize-opa-ppa"] = (_three(all(map(sig, r.values())), any(map(sig, r.values()))), list(r.items()))
    absent("fig3b-egomotion-generalize-mpa-absent", [("MPA", t("ego_gen", "MPA"))])
    absent("fig3b-egomotion-generalize-regions-no-difference", [("OPA, PPA, MPA", interaction(M["ego_gen"], SCENE))])
    # Forward against backward, and turns
    r = {x: t("fwd", x, "two-sided") for x in SCENE}
    out["fig4b-forward-scene-regions"] = (_three(all(map(sig, r.values())), sig(r["OPA"])), list(r.items()))
    regions("fig4b-forward-regions", "fwd")
    r = {x: t("turn", x) for x in SCENE}
    out["fig4c-turns-scene-regions"] = (_three(all(map(sig, r.values())), sig(r["OPA"])), list(r.items()))
    absent("fig4c-turns-regions-no-difference", [("OPA, PPA, MPA", interaction(M["turn"], SCENE))])
    e = t("ego", "EVC")
    out["fig3b-egomotion-overall-evc"] = (REP if sig(e) else NOT, [("EVC", e)])
    absent("fig3b-egomotion-generalize-evc-absent", [("EVC", t("ego_gen", "EVC"))])
    absent("fig3b-egomotion-opa-evc-no-difference", [("overall OPA-EVC", interaction(M["ego"], ("OPA", "EVC"))),
                                                     ("generalizing OPA-EVC", interaction(M["ego_gen"], ("OPA", "EVC")))])
    e = t("fwd", "EVC", "two-sided")
    out["fig4b-forward-evc"] = (REP if sig(e) else NOT, [("EVC", e)])
    absent("fig4b-forward-opa-evc-no-difference", [("OPA-EVC", interaction(M["fwd"], ("OPA", "EVC")))])
    absent("fig4c-turns-evc-absent", [("EVC", t("turn", "EVC"))])
    evc("fig4c-turns-opa-evc", "turn")
    # Conflict: two readings of the within pairs, both in the criterion; M["conflict"] holds the one being judged
    r = {x: t("conflict", x) for x in ("OPA", "PPA")}
    out["fig6b-conflict-opa-ppa"] = (_three(all(map(sig, r.values())), any(map(sig, r.values()))), list(r.items()))
    absent("fig6b-conflict-mpa-evc-absent", [("MPA", t("conflict", "MPA")), ("EVC", t("conflict", "EVC"))])
    absent("fig6b-conflict-regions-no-difference", [("OPA, PPA, MPA", interaction(M["conflict"], SCENE)),
                                                    ("OPA-EVC", interaction(M["conflict"], ("OPA", "EVC")))])
    # Consistent against inconsistent turns by visual field
    o = t("cons_contra", "OPA")
    out["fig6c-contralateral-opa"] = (REP if sig(o) else NOT, [("OPA", o)])
    absent("fig6c-ipsilateral-opa-absent", [("OPA", t("cons_ipsi", "OPA")),])
    r = {x: t("cons_contra", x) for x in ("PPA", "MPA")}
    out["fig6c-contralateral-ppa-mpa"] = (_three(all(map(sig, r.values())), any(map(sig, r.values()))), list(r.items()))
    absent("fig6c-ipsilateral-ppa-mpa-absent", [("PPA", t("cons_ipsi", "PPA")), ("MPA", t("cons_ipsi", "MPA"))])
    absent("fig6c-field-by-region-absent", [("field x region", interaction(M["field"], SCENE))])
    e = t("cons_contra", "EVC", "two-sided")
    out["fig6c-contralateral-evc-reversed"] = (REP if sig(e, -1) else NOT, [("EVC", e)])
    absent("fig6c-ipsilateral-evc-absent", [("EVC", t("cons_ipsi", "EVC", "two-sided"))])

    # Supplement
    def absent_all(cid, r):
        ok = {x: v["p"] >= ALPHA for x, v in r.items()}
        out[cid] = (_three(all(ok.values()), ok["OPA"]), list(r.items()))

    absent_all("figs2a-two-doors-absent", {x: t("twodoor", x, "two-sided") for x in REGIONS})
    absent_all("figs2b-affordance-forward-only-absent", {x: t("afford_fwd", x) for x in REGIONS})
    r = {x: t("inverted", x) for x in REGIONS}
    i = interaction(M["inverted"], ("OPA", "EVC"))
    iok = i["p"] < ALPHA and i["means"][1] > i["means"][0]
    out["figs3b-inverted-door-direction"] = (
        _three(sig(r["PPA"]) and sig(r["EVC"]) and iok and not sig(r["OPA"]) and not sig(r["MPA"]),
               r["OPA"]["p"] >= ALPHA and (sig(r["PPA"]) or sig(r["EVC"]) or iok)), list(r.items()) + [("OPA-EVC", i)])
    for cid, k in (("figs3b-generalize-distractor", "inverted_gen"), ("figs3b-other-layout", "inverted_alt")):
        r = {x: t(k, x) for x in REGIONS}
        agree = [sig(r["PPA"]), not sig(r["MPA"]), not sig(r["EVC"])]
        out[cid] = (_three(not sig(r["OPA"]) and all(agree), not sig(r["OPA"]) and sum(agree) == 2), list(r.items()))
    r = {x: t("fwdback", x) for x in REGIONS}
    agree = [sig(r["EVC"]), not sig(r["PPA"]), not sig(r["MPA"])]
    out["figs4-forward-backward-patterns"] = (_three(sig(r["OPA"]) and all(agree), sig(r["OPA"])), list(r.items()))
    r = {x: t("leftright", x) for x in REGIONS}
    agree = sum([sig(r["PPA"]), sig(r["MPA"]), not sig(r["OPA"]), not sig(r["EVC"])])
    out["figs4-left-right-patterns"] = (_three(agree == 4, agree == 3), list(r.items()))
    d = M["afford_fwd"] - M["afford_back"]
    absent_all("figs4-affordance-forward-vs-backward-absent", {x: ttest(d[x], "greater") for x in REGIONS})
    r = {x: t("consistent", x, "two-sided") for x in REGIONS}
    agree = sum([sig(r["PPA"]), sig(r["EVC"], -1), r["OPA"]["p"] >= ALPHA, r["MPA"]["p"] >= ALPHA])
    out["supp-consistent-overall-regions"] = (_three(agree == 4, agree == 3), list(r.items()))
    evc("supp-consistent-overall-opa-evc", "consistent")
    return out


def show(r):
    """One test result as text."""
    if "t" in r:
        return f"t({r['df']}) = {r['t']:.2f}, p = {r['p']:.3g}, mean {r['mean']:.3g}, dz {r['dz']:.2f}"
    return (f"F({r['df1']:.3g}, {r['df2']:.3g}) = {r['F']:.2f}, p = {r['p']:.3g}, means "
            + " / ".join(f"{m:.3g}" for m in r["means"]) + f", n = {r['n']}")
E
ls sub_*.pkl | sed 's/sub_\(.*\).pkl/\1/' | xargs -P 4 -I{} timeout 600 v/bin/python bet.py {}
python3 - <<'E'
import yaml
E
cat > an.py <<'E'
import sys,pickle,glob,re,yaml,itertools,collections,time
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
subs={f[2:6]:pickle.load(open(f,"rb")) for f in sorted(glob.glob("b_*.pkl"))}
main={k:subs[k] for k in af.PAPER_SUBJECTS}
t=time.time();M=af.measures(main,{});J=af.judge(M);print(time.time()-t,"s per reading")
ids=[c["id"] for c in yaml.safe_load(open("claims/kamps-2025.yaml"))["claims"]]
print("missing",set(ids)-set(J),"extra",set(J)-set(ids),len(ids))
for c in ids:
  print(f"{J[c][0]:22s}{c}")
  for l,r in J[c][1]: print("      ",l,af.show(r))
print(collections.Counter(v[0] for v in J.values()))
E
uv pip install -q --python v/bin/python pyyaml; timeout 300 v/bin/python an.py; date -u
```

```
1001 1380 s/run 4.653881072998047
25 bins vs exact: r 0.9963560432275188 rms diff/sd 0.08988386
1002 1140 s/run 5.106998880704244
1003 1213 s/run 4.9877989590168
1004 1192 s/run 5.054005056619644
1005 1613 s/run 4.836851894855499
1006 1919 s/run 4.903387397527695
1007 1850 s/run 6.827049303054809
1012 1372 s/run 5.84694766998291
1010 1396 s/run 5.2422395050525665
1011 2368 s/run 5.9804010689258575
1008 1485 s/run 10.709325581789017
1013 1534 s/run 5.135527276992798
1015 1532 s/run 2.706989735364914
1014 1430 s/run 4.8215979635715485
1016 1580 s/run 4.624431550502777
1017 1170 s/run 4.172562479972839
0.28684568405151367 s per reading
missing set() extra set() 53
not_reproduced        fig3b-affordance-overall-opa
[... 171 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv pip install -q --python v/bin/python av pillow; mkdir -p mov; cat > mov.py <<'E'
import json,urllib.request,io,re,sys,numpy as np,av
from concurrent.futures import ThreadPoolExecutor
def g(u): return json.load(urllib.request.urlopen(u,timeout=60))
root=g("https://api.osf.io/v2/nodes/6mbrc/files/osfstorage/")
st=[x for x in root["data"] if x["attributes"]["name"]=="stimuli"][0]
ex=[x for x in g(st["relationships"]["files"]["links"]["related"]["href"])["data"] if x["attributes"]["name"]=="experimental_stimuli"][0]
d=g(ex["relationships"]["files"]["links"]["related"]["href"]+"?filter[name]=room1_cond&page[size]=100")
U={x["attributes"]["name"]:x["links"]["download"] for x in d["data"]}
n=sorted([k for k in U if "_A" in k],key=lambda k:int(re.search(r"cond(\d+)",k)[1]));print(n)
def fr(k):
  c=av.open(io.BytesIO(urllib.request.urlopen(U[k],timeout=90).read()));f=[x.to_ndarray(format="rgb24") for x in c.decode(video=0)]
  return [f[i] for i in (0,len(f)//2,len(f)-1)],len(f)
with ThreadPoolExecutor(8) as e:F=dict(zip(n,e.map(fr,n)))
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as p
f,a=p.subplots(3,len(n),figsize=(2*len(n),5))
for j,k in enumerate(n):
  for i in range(3):a[i,j].imshow(F[k][0][i][::3,::3]);a[i,j].axis("off")
  a[0,j].set_title(k[6:-4],fontsize=8)
p.tight_layout();p.savefig("mov.png",dpi=70)
E
timeout 200 v/bin/python mov.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mov.png"
}
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -sL -m 60 https://osf.io/download/xj2r3/ | head -190
```

```
Exit code 1
['room1_cond1_A.mov', 'room1_cond2_A.mov', 'room1_cond3_A.mov', 'room1_cond4_A.mov', 'room1_cond5_A.mov', 'room1_cond6_A.mov', 'room1_cond7_A.mov', 'room1_cond8_A.mov', 'room1_cond9_A.mov', 'room1_cond10_A.mov', 'room1_cond11_A_left.mov', 'room1_cond12_A_right.mov', 'room1_cond13_A_left.mov', 'room1_cond14_A_right.mov']
Traceback (most recent call last):
  File "/tmp/claude-1001/w/mov.py", line 13, in <module>
    with ThreadPoolExecutor(8) as e:F=dict(zip(n,e.map(fr,n)))
                                      ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 619, in result_iterator
    yield _result_or_cancel(fs.pop())
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 317, in _result_or_cancel
    return fut.result(timeout)
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 456, in result
    return self.__get_result()
           ^^^^^^^^^^^^^^^^^^^
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/_base.py", line 401, in __get_result
    raise self._exception
  File "/home/runner/.local/share/uv/python/cpython-3.12.16-linux-x86_64-gnu/lib/python3.12/concurrent/futures/thread.py", line 59, in run
    result = self.fn(*self.args, **self.kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 21 more lines not kept]
```

```
File does not exist. Note: your current working directory is  Did you mean /tmp/claude-1001/w/mov.py?
```

Result: the fetched text is not kept.

**Agent**

OSF's download server is returning errors. I'll retry with fewer connections and, in the same call, check the codes from the data: lateralization per condition code.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("mov.py").read()
s=s.replace("def fr(k):","import time\ndef get(u):\n  for i in range(8):\n    try: return urllib.request.urlopen(u,timeout=90).read()\n    except Exception as e:\n      time.sleep(4+3*i)\n  raise e\ndef fr(k):").replace("urllib.request.urlopen(U[k],timeout=90).read()","get(U[k])").replace("ThreadPoolExecutor(8)","ThreadPoolExecutor(3)")
open("mov.py","w").write(s)
E
timeout 280 v/bin/python mov.py 2>&1 | tail -2 &
(for i in 1 2 3 4 5 6; do curl -sL -m 60 https://osf.io/download/xj2r3/ -o runANA.m; grep -q -i "cond" runANA.m && break; sleep 8; done; grep -n -i "cond\|door\|turn\|left\|right\|backw" runANA.m | head -60) &
cat > lat.py <<'E'
import sys,pickle,glob,numpy as np
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
from scipy import stats
subs={f[2:6]:pickle.load(open(f,"rb")) for f in sorted(glob.glob("b_*.pkl"))}
B=af.BASE;out={r:[] for r in af.REGIONS};mean={r:[] for r in af.REGIONS}
for s in af.PAPER_SUBJECTS:
  o=subs[s];p,n=o["picks"]["gauss","six","t","cluster","V1"];C=np.stack([b["gauss","six",2.5,"own","cond"] for b in o["betas"].values()]).mean(0);pos={v:i for i,v in enumerate(o["cand"])}
  for r in af.REGIONS:
    if min(n[r,h] for h in "LR")<50: continue
    u={h:C[:,[pos[v] for v in p[r,h]]].mean(1) for h in "LR"}
    out[r].append(u["R"]-u["L"]);mean[r].append((u["R"]+u["L"])/2)
for r in af.REGIONS:
  x=np.array(out[r]);y=x-x.mean(1,keepdims=True);print(r,"R-L hemi, t per code:"," ".join(f"{i+1}:{a:+.1f}" for i,a in enumerate(stats.ttest_1samp(y,0)[0])))
  z=np.array(mean[r]);print("    mean resp:"," ".join(f"{i+1}:{a:.2f}" for i,a in enumerate(z.mean(0))))
E
v/bin/python lat.py; wait
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; ls -l mov.png runANA.m; head -c 300 runANA.m; for u in https://osf.io/download/xj2r3/ https://files.osf.io/v1/resources/6mbrc/providers/osfstorage/ https://api.osf.io/v2/files/xj2r3/ https://osf.io/xj2r3/; do echo "$u $(curl -sL -m 30 -o /dev/null -w '%{http_code} %{url_effective}' $u)"; done
python3 - <<'E'
import json,urllib.request
j=json.load(urllib.request.urlopen("https://api.osf.io/v2/files/xj2r3/"));print(json.dumps(j["data"]["links"])[:600]);u=j["data"]["links"]["upload"] if "upload" in j["data"]["links"] else None
for v in {u, j["data"]["links"].get("move"), j["data"]["links"].get("download")}-{None}:
  try:
    r=urllib.request.urlopen(v,timeout=40);b=r.read();print(v,len(b));open("runANA.m","wb").write(b)
  except Exception as e:print(v,e)
E
grep -n -i "cond" runANA.m | head -40
```

```
ls: cannot access 'mov.png': No such file or directory
-rw-r--r-- 1 runner runner 265 Jan  2 09:49 runANA.m
<!doctype html>
<html lang=en>
<title>500 Internal Server Error</title>
<h1>Internal Server Error</h1>
<p>The server encountered an internal error and was unable to complete your request. Either the server is overloaded or there is an error in the application.</p>
https://osf.io/download/xj2r3/ 200 https://idvyorynw6xy.compat.objectstorage.us-ashburn-1.oraclecloud.com/cos-prod-osf-1-files-ash/03183e1960fe5e15c35c7d5b964117552ca6edfacc233687ee0de88f3220305b?response-content-disposition=attachment%3B+filename%3D%22runANA.m%22%3B+filename%2A%3DUTF-8%27%27runANA.m&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=8a1e5869d3122814cba7bd4265a84ad444199855%2F20270102%2Fus-ashburn-1%2Fs3%2Faws4_request&X-Amz-Date=20270102T095303Z&X-Amz-Expires=60&X-Amz-SignedHeaders=host&X-Amz-Signature=708abc9dd0d8e68d119560aae86ace288c9a6e0ffad8db74b7e7d987544d048b
https://files.osf.io/v1/resources/6mbrc/providers/osfstorage/ 200 https://files.osf.io/v1/resources/6mbrc/providers/osfstorage/
https://api.osf.io/v2/files/xj2r3/ 200 https://api.osf.io/v2/files/xj2r3/
https://osf.io/xj2r3/ 200 https://osf.io/xj2r3/
{"info": "https://api.osf.io/v2/files/65e7724e852037038a880699/", "move": "https://files.osf.io/v1/resources/6mbrc/providers/osfstorage/65e7724e852037038a880699", "upload": "https://files.osf.io/v1/resources/6mbrc/providers/osfstorage/65e7724e852037038a880699", "delete": "https://files.osf.io/v1/resources/6mbrc/providers/osfstorage/65e7724e852037038a880699", "download": "https://osf.io/download/xj2r3/", "render": "https://mfr.osf.io/render?url=https%3A%2F%2Fosf.io%2Fdownload%2Fxj2r3%2F%3Fdirect%26mode%3Drender", "html": "https://osf.io/6mbrc/files/osfstorage/65e7724e852037038a880699", "self": 
https://osf.io/download/xj2r3/ 7571
https://files.osf.io/v1/resources/6mbrc/providers/osfstorage/65e7724e852037038a880699 7571
76:lrcount = 1; % counts left/right trials for conditions 1
[... 7 more lines not kept]
```

**Agent**

OSF is back. The script doesn't state what the suffix means, so the movies decide.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 1,110p runANA.m | grep -v "^$" | head -100; sed -i 's/\[3\*len\]//; s/n=sorted(\[k for k in U if "_A" in k\]/n=sorted([k for k in U if "_A" in k and "room1" in k]/' mov.py; timeout 200 v/bin/python mov.py 2>&1 | tail -3; ls -l mov.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mov.png"
}
```

```
function runANA(subjectid, runid)
% subjectid = 1;
% runid = 6;
clearvars -except subjectid runid;
clc; close all; dbstop if error;
Screen('Preference', 'SkipSyncTests', 1);
commandwindow;
subjfolder = ['data_1back/' subjectid '/']; mkdir(subjfolder);
stimfolder = '/xOutline/';
parafolder = 'paras_1back';
expt_str.exptname = 'ANA';
expt_str.subjectid = subjectid;
expt_str.runid = runid;
specs.expdatetime = datestr(now, 'yyyymmdd_HHMMSS');
% key press setup
KbName('UnifyKeyNames');
targetKey = KbName('1!');
UserAns = [];
% display specifications
screenList = Screen('Screens');
[... 81 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; P=entries/kamps-2025/affordance.py
sed -i 's/^DOOR = .*/DOOR = {1: "B", 2: "L", 3: "R", 6: "B", 7: "L", 8: "R", 11: "L", 12: "R", 13: "R", 14: "L"}/' $P; grep -n '^DOOR\|^MOVE' $P
cat > mov2.py <<'E'
exec(open("mov.py").read().split("n=sorted")[0].replace("room1_cond","cond1").replace("size]=100","size]=100"))
import numpy as np,av
base="https://api.osf.io/v2/nodes/6mbrc/files/osfstorage/";want=[f"room{r}_cond{c}_{t}_{s}.mov" for r,t in ((3,"A"),(5,"B"),(8,"B")) for c,s in ((11,"left"),(12,"right"),(13,"left"),(14,"right"))]
u=ex["relationships"]["files"]["links"]["related"]["href"]+"?filter[name]=cond1&page[size]=100";U={}
while u:
  d=g(u);U.update({x["attributes"]["name"]:x["links"]["download"] for x in d["data"]});u=d["links"].get("next")
def fr(k):
  c=av.open(io.BytesIO(get(U[k])));f=[x.to_ndarray(format="rgb24") for x in c.decode(video=0)];return [f[0],f[-1]]
with ThreadPoolExecutor(3) as e:F=dict(zip(want,e.map(fr,want)))
import matplotlib;matplotlib.use("Agg");import matplotlib.pyplot as p
f,a=p.subplots(2,12,figsize=(26,4))
for j,k in enumerate(want):
  for i in range(2):a[i,j].imshow(F[k][i][::3,::3]);a[i,j].axis("off")
  a[0,j].set_title(k[:-4],fontsize=8)
p.tight_layout();p.savefig("mov2.png",dpi=70)
E
timeout 250 v/bin/python mov2.py 2>&1|tail -3 & timeout 200 v/bin/python an.py > an_base.txt & wait
grep -v "^      " an_base.txt; grep -A4 "fig4c-turns-scene\|fig6c-contra\|supp-cons\|fig6b\|fig3b-ego" an_base.txt | grep "^      "
cd ~/work/encore-registry/encore-registry; sed -n '/stimulus-code-link/,/^- id/p' claims/fouke-2025.yaml | head -40; grep -n -A4 "depends_on" claims/fouke-2025.yaml | head -12; cat questions/README.md | head -60; cat schemas/claims* | grep -n -A12 '"kind"\|"depends_on"\|"with_labels"' | head -60; ls schemas
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mov2.png"
}
```

```
784:DOOR = {1: "B", 2: "L", 3: "R", 6: "B", 7: "L", 8: "R", 11: "L", 12: "R", 13: "R", 14: "L"}
785:MOVE = {1: "F", 2: "F", 3: "F", 6: "K", 7: "K", 8: "K", 11: "TL", 13: "TL", 12: "TR", 14: "TR"}  # K is backward
    c=av.open(io.BytesIO(get(U[k])));f=[x.to_ndarray(format="rgb24") for x in c.decode(video=0)];return [f[0],f[-1]]
                         ^^^
NameError: name 'get' is not defined. Did you mean: 'set'?
0.3116645812988281 s per reading
missing set() extra set() 53
not_reproduced        fig3b-affordance-overall-opa
not_reproduced        fig3b-affordance-overall-ppa
reproduced            fig3b-affordance-overall-mpa-absent
not_reproduced        fig3b-affordance-overall-regions
not_reproduced        fig3b-affordance-generalize-opa
not_reproduced        fig3b-affordance-generalize-ppa
reproduced            fig3b-affordance-generalize-mpa-absent
not_reproduced        fig3b-affordance-generalize-regions
reproduced            fig4a-doors-opa
partially_reproduced  fig4a-doors-ppa-mpa-absent
reproduced            fig4a-doors-regions
reproduced            fig3b-affordance-evc-absent
reproduced            fig3b-affordance-opa-evc-no-difference
[... 205 more lines not kept]
```

```
File does not exist. Note: your current working directory is  Did you mean /tmp/claude-1001/w/mov2.py?
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/^exec(open("mov.py").read().split("n=sorted")\[0\].*/src=open("mov.py").read();exec(src.split("U={x")[0].rsplit("\\n",2)[0]);exec("import time\\ndef get(u):"+src.split("def get(u):")[1].split("def fr")[0])/' mov2.py
cat > all.py <<'E'
import sys,pickle,glob,yaml,itertools,collections,time,numpy as np
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
from concurrent.futures import ProcessPoolExecutor
def load(ex=()): return {s:pickle.load(open(f"b_{s}.pkl","rb")) for s in list(af.PAPER_SUBJECTS)+list(ex)}
def one(a):
  kw,opt=a;M=af.measures(SU if not opt.get("x") else {**SU,**X1},kw,opt.get("po",False),opt.get("mv",50))
  return kw,opt,{k:(v[0],v[1]) for k,v in af.judge(M).items()}
if __name__=="__main__":
  pass
SU=load();X1={"1001":pickle.load(open("b_1001.pkl","rb"))}
R=[dict(smoothing=s,motion=m,duration=d,oneback=o,rank=k,evc=e,rooms=r) for s in af.SMOOTHINGS for m in af.MOTIONS for d in af.DURATIONS for o in af.ONEBACK for k in af.RANKS for e in af.EVCS for r in af.ROOM_MODELS]
V=[({"rule":"cut10"},{}),({"rule":"enlarged"},{}),({"rule":"parcel"},{}),({},{"po":True}),({},{"mv":20}),({},{"mv":1}),({},{"x":True})]
if __name__=="__main__":
  with ProcessPoolExecutor(4) as e: res=list(e.map(one,[(r,{}) for r in R]+V,chunksize=4))
  pickle.dump(res,open("all.pkl","wb"))
  ids=[c["id"] for c in yaml.safe_load(open("claims/kamps-2025.yaml"))["claims"]]
  ab={"reproduced":"R","partially_reproduced":"P","not_reproduced":"N"}
  base=[r for r in res if not r[1] and all(r[0].get(k)==af.BASE[k] for k in r[0]) and len(r[0])>1][0]
  print("claim | base | counts over readings | by single change | variants cut10,enl,parcel,pairs1,min20,min1,+1001")
  for c in ids:
    cnt=collections.Counter(ab[r[2][c][0]] for r in res[:len(R)])
    one_=[]
    for k in ("smoothing","motion","duration","oneback","rank","evc","rooms"):
      for r in res[:len(R)]:
        if all((r[0][q]==af.BASE[q])!=(q==k) for q in r[0]): one_.append(ab[r[2][c][0]])
    print(f"{c:50s} {ab[base[2][c][0]]} {dict(cnt)} {''.join(one_)}  {''.join(ab[r[2][c][0]] for r in res[len(R):])}")
E
timeout 280 v/bin/python all.py & timeout 200 v/bin/python mov2.py 2>&1 | tail -3 & wait; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/mov2.png"
}
```

```
claim | base | counts over readings | by single change | variants cut10,enl,parcel,pairs1,min20,min1,+1001
fig3b-affordance-overall-opa                       N {'N': 128} NNNNNNN  NNNNNNN
fig3b-affordance-overall-ppa                       N {'N': 128} NNNNNNN  NNNNNNN
fig3b-affordance-overall-mpa-absent                R {'R': 128} RRRRRRR  RRRRRRR
fig3b-affordance-overall-regions                   N {'N': 128} NNNNNNN  NNNNNNN
fig3b-affordance-generalize-opa                    N {'N': 128} NNNNNNN  NNNNNNN
fig3b-affordance-generalize-ppa                    N {'N': 128} NNNNNNN  NNNNNNN
fig3b-affordance-generalize-mpa-absent             R {'R': 128} RRRRRRR  RRRRRRR
fig3b-affordance-generalize-regions                N {'N': 128} NNNNNNN  NNNNNNN
fig4a-doors-opa                                    R {'R': 128} RRRRRRR  RRRRRRR
fig4a-doors-ppa-mpa-absent                         P {'P': 68, 'R': 60} PPPPPPP  RRRPPPP
fig4a-doors-regions                                R {'R': 128} RRRRRRR  RRNRRRR
fig3b-affordance-evc-absent                        R {'R': 128} RRRRRRR  RRRRRRR
fig3b-affordance-opa-evc-no-difference             R {'R': 128} RRRRRRR  RRRRRRR
fig4a-doors-evc-absent                             R {'R': 90, 'N': 38} RRRRRRR  RRRRRRR
fig4a-doors-opa-evc                                R {'R': 120, 'N': 8} RRRRRRR  RRNRRRR
fig5b-texture-all-regions                          P {'P': 54, 'N': 74} PPPPPPN  PPPPPPP
fig5b-texture-evc-stronger                         R {'R': 116, 'N': 11, 'P': 1} RRRRRNR  RRRRRRR
fig3b-egomotion-overall-scene-regions              P {'P': 108, 'N': 12, 'R': 8} PPPPPPP  PPPPPPP
fig3b-egomotion-overall-regions-no-difference      N {'N': 16, 'R': 112} RRNNRNN  NNNNRRN
[... 36 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > cc5.py <<'E'
import sys,pickle,json,io,pandas as pd,numpy as np
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
T=json.load(open("tsv.json"))
def f(s):
  o=pickle.load(open(f"sub_{s}.pkl","rb"));b=pickle.load(open(f"b_{s}.pkl","rb"));idx=np.searchsorted(o["cand"],b["cand"]);nw={i["run"]:i["compcor_wm"] for i in o["info"] if i["task"]=="EXP"}
  ev=lambda r:af.trial_table(pd.read_csv(io.StringIO(T[af.run_name(s,"EXP",r,"events.tsv")].lstrip("\ufeff")),sep="\t"))
  B={}
  sh=[]
  for r,run in o["exp"].items():
    Y=run["Y"]["gauss"][:,idx];tr=ev(r);cc=run["compcor"];k=nw[r]
    for tag,c in (("cc5",np.c_[cc[:,:5],cc[:,k:k+5]]),("none",cc[:,:0])):
      rr={**run,"compcor":c}
      for m in ("cond","room_all"): B.setdefault(tag,{}).setdefault(r,{})["gauss","six",2.5,"own",m]=af.experiment_glm(rr,Y,tr,m,"own",2.5,"six",25)
    # clock: F of a single all-trials regressor in EVC against onset shift
    p=b["picks"]["gauss","six","t","cluster","V1"][0];ix=np.searchsorted(b["cand"],np.r_[p["EVC","L"],p["EVC","R"]]);y=Y[:,ix].mean(1)
    row=[]
    for d in np.arange(-8,8.1,1):
      on=tr.onset+d;q=on>=0;X,_=af.regressors(on[q],np.full(q.sum(),2.5),["a"]*q.sum(),len(y));H=af.highpass_matrix(len(y));X=H@X;Yy=H@y;N=H@af.nuisance({**run,"compcor":cc[:,:5]},"six");P=np.eye(len(y))-N@np.linalg.pinv(N)
      row.append(np.corrcoef((P@X)[:,0],P@Yy)[0,1])
    sh.append((s,r,row))
  return s,B,sh
if __name__=="__main__":
  from concurrent.futures import ProcessPoolExecutor
  with ProcessPoolExecutor(4) as e: R=list(e.map(f,af.PAPER_SUBJECTS))
  pickle.dump(R,open("cc5.pkl","wb"))
  for tag in ("cc5","none"):
    S={}
    for s,B,_ in R:
      b=pickle.load(open(f"b_{s}.pkl","rb"));b["betas"]=B[tag];S[s]=b
    J=af.judge(af.measures(S,{}))
    print("=====",tag)
    for c,(o,r) in J.items(): print(f"{o[:4]} {c:48s}"," ; ".join(f"{l} "+(f"t={x['t']:.2f} p={x['p']:.3f}" if "t" in x else f"F={x['F']:.2f} p={x['p']:.3f}") for l,x in r)[:170])
  sh=[x for _,_,q in R for x in q];a=np.array([x[2] for x in sh]);pk=np.arange(-8,8.1,1)[a.argmax(1)]
  print("best shift counts",dict(zip(*np.unique(pk,return_counts=True))));print("off",[(x[0],x[1],p,round(max(x[2]),2),round(x[2][8],2)) for x,p in zip(sh,pk) if abs(p)>1]);print(a.mean(0).round(2))
E
timeout 290 v/bin/python cc5.py
python3 - <<'E'
import json,csv,io,itertools
t=json.load(open("tsv.json"));R=lambda n:[(r["onset"],r["duration"],r["stimfile"]) for r in csv.DictReader(io.StringIO(t[n]),delimiter="\t")]
f=lambda s,r:R(f"sub-SAXANA{s}/func/sub-SAXANA{s}_task-EXP_run-{r:03d}_events.tsv")
c=lambda a,b:(sum(x==y for x,y in zip(a,b)),sum(x[2]==y[2] for x,y in zip(a,b)),min(len(a),len(b)))
print("1006/4-1014/4",c(f(1006,4),f(1014,4)),"1002/6-1013/6",c(f(1002,6),f(1013,6)))
v=[c(f(a,1),f(b,1)) for a,b in itertools.combinations((1004,1005,1006,1007,1008,1011,1012,1013,1014,1015,1016,1017),2)];print("same-sequence pairs run1: max identical rows",max(v),"min",min(v))
print("1006/5-1014/5",c(f(1006,5),f(1014,5)),"1013/7-1015/7",c(f(1013,7),f(1015,7)),"1013/6-1015/6",c(f(1013,6),f(1015,6)),"1015/6-1004/6",c(f(1015,6),f(1004,6)))
E
date -u
```

```
===== cc5
repr fig3b-affordance-overall-opa                     OPA t=2.42 p=0.016
not_ fig3b-affordance-overall-ppa                     PPA t=0.89 p=0.196 ; OPA, for the size t=2.42 p=0.016
repr fig3b-affordance-overall-mpa-absent              MPA t=0.54 p=0.298
part fig3b-affordance-overall-regions                 OPA, PPA, MPA F=5.77 p=0.031 ; OPA-PPA F=4.32 p=0.062 ; OPA-MPA F=7.68 p=0.018 ; shown only: PPA-MPA F=0.10 p=0.754
repr fig3b-affordance-generalize-opa                  OPA t=2.64 p=0.011
not_ fig3b-affordance-generalize-ppa                  PPA t=0.78 p=0.225 ; OPA, for the size t=2.64 p=0.011
repr fig3b-affordance-generalize-mpa-absent           MPA t=-0.44 p=0.666
part fig3b-affordance-generalize-regions              OPA, PPA, MPA F=7.05 p=0.005 ; OPA-PPA F=4.63 p=0.055 ; OPA-MPA F=11.59 p=0.006 ; shown only: PPA-MPA F=0.32 p=0.584
repr fig3b-affordance-evc-absent                      overall EVC t=-0.27 p=0.605 ; generalizing EVC t=0.57 p=0.288
repr fig3b-affordance-opa-evc-no-difference           overall OPA-EVC F=4.52 p=0.055 ; generalizing OPA-EVC F=2.80 p=0.120
repr fig4a-doors-opa                                  OPA t=3.86 p=0.001
part fig4a-doors-ppa-mpa-absent                       PPA t=1.72 p=0.055 ; MPA t=3.02 p=0.005
part fig4a-doors-regions                              OPA, PPA, MPA F=8.45 p=0.013 ; OPA-PPA F=11.43 p=0.006 ; OPA-MPA F=4.79 p=0.051 ; shown only: PPA-MPA F=2.01 p=0.184
repr fig4a-doors-evc-absent                           EVC t=0.28 p=0.390
repr fig4a-doors-opa-evc                              OPA-EVC F=8.33 p=0.014
repr fig5b-texture-all-regions                        OPA t=1.93 p=0.039 ; PPA t=2.47 p=0.015 ; MPA t=2.48 p=0.014 ; EVC t=8.34 p=0.000
repr fig5b-texture-evc-stronger                       EVC-OPA F=27.80 p=0.000 ; EVC-PPA F=33.76 p=0.000 ; EVC-MPA F=46.99 p=0.000
part fig3b-egomotion-overall-scene-regions            OPA t=2.67 p=0.010 ; PPA t=1.84 p=0.046 ; MPA t=1.33 p=0.104
not_ fig3b-egomotion-overall-reg
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > clk.py <<'E'
import sys,pickle,json,io,pandas as pd,numpy as np
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
T=json.load(open("tsv.json"))
SH=np.arange(-6,6.1,.5)
def f(s):
  o=pickle.load(open(f"sub_{s}.pkl","rb"));b=pickle.load(open(f"b_{s}.pkl","rb"))
  p=b["picks"]["gauss","six","t","cluster","V1"][0];ix=np.searchsorted(o["cand"],np.r_[p["EVC","L"],p["EVC","R"]]);ix=np.searchsorted(o["cand"],b["cand"][np.r_[[np.searchsorted(b["cand"],v) for v in np.r_[p["EVC","L"],p["EVC","R"]]]]])
  out=[]
  nw={i["run"]:i["compcor_wm"] for i in o["info"] if i["task"]=="EXP"}
  for r,run in o["exp"].items():
    y=run["Y"]["gauss"][:,ix].mean(1);tr=pd.read_csv(io.StringIO(T[af.run_name(s,"EXP",r,"events.tsv")].lstrip("\ufeff")),sep="\t");tr=tr[~tr.trial_type.isin(["nullosevent","fix"])]
    n=len(y);H=af.highpass_matrix(n);P0=run["par"]-run["par"].mean(0);N=H@P0;P=np.eye(n)-N@np.linalg.pinv(N);Yy=P@H@y;row=[]
    for d in SH:
      on=tr.onset+d;q=on>=0;X,_=af.regressors(on[q],np.full(q.sum(),2.5),["a"]*q.sum(),n);row.append(np.corrcoef((P@H@X)[:,0],Yy)[0,1])
    out.append((s,r,n,row))
  return out
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
  with ProcessPoolExecutor(4) as e: R=[x for q in e.map(f,af.PAPER_SUBJECTS+["1001"]) for x in q]
  import collections;d=collections.defaultdict(list)
  for s,r,n,row in R: d[s].append(f"{r}:{SH[int(np.argmax(row))]:+.1f}({max(row):.2f}/{row[12]:.2f})")
  for s,v in d.items():print(s," ".join(v))
E
timeout 200 v/bin/python clk.py &
cat > swap.py <<'E'
import sys,pickle
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
S={s:pickle.load(open(f"b_{s}.pkl","rb")) for s in af.PAPER_SUBJECTS}
def run(tag):
  J=af.judge(af.measures(S,{}))
  print("==",tag)
  for c in J:
    if any(k in c for k in("turns","conflict","fig6c","ego","left-right","supp","generalize-opa-ppa")) and "affordance" not in c: print(J[c][0][:4],c," ; ".join(f"{l} "+(f"t={x['t']:.2f}" if "t" in x else f"F={x['F']:.2f}")+f" p={x['p']:.3g}" for l,x in J[c][1])[:150])
run("movies")
af.DOOR.update({13:"L",14:"R"});af.MOVE.update({13:"TR",14:"TL"});af.CONSISTENT.update({c:af.DOOR[c]==af.MOVE[c][1] for c in af.TURNS})
run("13 and 14 exchanged")
E
timeout 200 v/bin/python swap.py & wait
```

```
== movies
part fig3b-egomotion-overall-scene-regions OPA t=3.05 p=0.00508 ; PPA t=-0.10 p=0.539 ; MPA t=2.00 p=0.0344
not_ fig3b-egomotion-overall-regions-no-difference OPA, PPA, MPA F=5.65 p=0.0114
not_ fig3b-egomotion-generalize-opa-ppa OPA t=1.33 p=0.104 ; PPA t=-0.72 p=0.757
repr fig3b-egomotion-generalize-mpa-absent MPA t=1.02 p=0.165
repr fig3b-egomotion-generalize-regions-no-difference OPA, PPA, MPA F=1.95 p=0.168
not_ fig4c-turns-scene-regions OPA t=1.03 p=0.161 ; PPA t=-1.55 p=0.926 ; MPA t=-1.33 p=0.897
repr fig4c-turns-regions-no-difference OPA, PPA, MPA F=3.24 p=0.0606
repr fig3b-egomotion-overall-evc EVC t=3.12 p=0.00379
repr fig3b-egomotion-generalize-evc-absent EVC t=1.54 p=0.0733
repr fig3b-egomotion-opa-evc-no-difference overall OPA-EVC F=1.37 p=0.265 ; generalizing OPA-EVC F=0.04 p=0.853
not_ fig4c-turns-evc-absent EVC t=2.22 p=0.0216
not_ fig4c-turns-opa-evc OPA-EVC F=3.34 p=0.0928
part fig6b-conflict-opa-ppa OPA t=1.94 p=0.0381 ; PPA t=1.24 p=0.119
part fig6b-conflict-mpa-evc-absent MPA t=0.77 p=0.228 ; EVC t=1.83 p=0.0445
repr fig6b-conflict-regions-no-difference OPA, PPA, MPA F=2.63 p=0.0969 ; OPA-EVC F=0.30 p=0.592
repr fig6c-contralateral-opa OPA t=7.35 p=4.4e-06
repr fig6c-ipsilateral-opa-absent OPA t=-0.06 p=0.522
repr fig6c-contralateral-ppa-mpa PPA t=3.74 p=0.0014 ; MPA t=2.61 p=0.0113
repr fig6c-ipsilateral-ppa-mpa-absent PPA t=-0.34 p=0.628 ; MPA t=1.24 p=0.12
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > fix5.py <<'E'
p="entries/kamps-2025/affordance.py";s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)>=1,a
  s=s.replace(a,b)
# seeds
R("TR = 2.0\n","TR = 2.0\nSEED = zlib.crc32(b\"kamps-2025/preprocessing\") % 2**31         # ANTs' random sampling of voxels, all claims\n")
R("def anatomy(files, sub):","def anatomy(files, sub, seed=SEED):")
R("random_seed=1)\n    bm","random_seed=seed)\n    bm");R('"antsRegistrationSyNQuick[s]", random_seed=1)\n    seg','"antsRegistrationSyNQuick[s]", random_seed=seed)\n    seg')
R('"DenseRigid", random_seed=1','"DenseRigid", random_seed=SEED')
# nuisance
i=s.index("def nuisance(");j=s.index("def prepare(")
s=s[:i]+'''def nuisance(run, motion, comps):
    """Nuisance regressors [claims B]: the realignment parameters or framewise displacement [claims O5 a, b], CompCor,
    and one impulse per flagged volume. comps: 'retained', fMRIPrep's set (50% of the variance), which the paper
    describes, or 'five', the first five of white matter and of CSF, a common choice. The paper gives no number, and
    the claims file names only the first; the second was added in this attempt, after its effect had been seen."""
    par = run["par"] - run["par"].mean(0)
    cc, k = run["compcor"], run["n_wm"]
    if comps == "five":
        cc = np.c_[cc[:, :k][:, :5], cc[:, k:][:, :5]]
    N = [par / par.std(0) if motion == "six" else (run["fd"] / run["fd"].std())[:, None], cc]
    if run["spikes"].any():
        N.append(np.eye(len(par))[:, run["spikes"]])
    return np.hstack(N)


'''+s[j:]
R("def prepare(Xtask, run, motion):","def prepare(Xtask, run, motion, comps):");R("nuisance(run, motion)], np.ones","nuisance(run, motion, comps)], np.ones")
R("def localizer_glm(run, Y, events, motion):","def localizer_glm(run, Y, events, motion, comps):")
R("D, H = prepare(X, run, motion)","D, H = prepare(X, run, motion, comps)")
R("def experiment_glm(run, Y, tr, model, oneback, duration, motion, bins=100):","def experiment_glm(run, Y, tr, model, oneback, duration, motion, comps, bins=100, shift=0.0):")
R("regressors(tr.onset, np.full","regressors(np.maximum(tr.onset + shift, 0), np.full")
R('MOTIONS = ("six", "fd")\n','''MOTIONS = ("six", "fd")
COMPS = ("retained", "five")
SHIFTS = np.arange(-6, 6.1, 0.5)


def onset_lag(series, run, onsets, duration):
    """Correlation of a region's mean series with the response to all stimuli, for onsets moved by each of SHIFTS
    seconds; high-pass filtered and with the realignment parameters removed from both."""
    n = len(series)
    H = highpass_matrix(n)
    N = H @ (run["par"] - run["par"].mean(0))
    P = (np.eye(n) - N @ np.linalg.pinv(N)) @ H
    y, out = P @ series, []
    for d in SHIFTS:
        on = np.asarray(onsets) + d
        k = (on >= 0) & (on < n * TR)
        X, _ = regressors(on[k], np.asarray(duration)[k], ["a"] * k.sum(), n)
        out.append(np.corrcoef((P @ X)[:, 0], y)[0, 1])
    return np.array(out)
''')
# process_subject
i=s.index("def process_subject(");j=s.index("# --- regions ---")
body=s[i:j];s=s[:i]+s[j:]
def B(a,b):
  global body
  assert body.count(a)==1,(body.count(a),a);body=body.replace(a,b)
B('def process_subject(files, tables, A, sub, log=False, max_exp=None, want_aroma=True):\n    """Preprocess a participant. Returns localizer maps on the search space and, for every usable experimental run, the\n    time series of the candidate voxels with the nuisance series. Nothing else of the run is kept."""','def process_subject(files, tables, A, sub, extra=(), log=False):\n    """Preprocess a participant and fit every reading of the GLM. Returns the localizer maps, the regions under every\n    definition, and for each usable experimental run the betas of the regions\' voxels and the mean series of V1. Nothing\n    else of a run is kept. extra: excluded experimental runs to read for the data checks only (no betas)."""')
B("    space = search_space(A)\n","    S0 = region_setup(A)\n    space = S0[\"space\"]\n")
B('usable_runs(tables, sub, "EXP")]','usable_runs(tables, sub, "EXP")]\n    runs += [("EXP", r) for r in extra]')
B("    loc = {(s, m): [] for s in SMOOTHINGS for m in MOTIONS}\n    out = dict(sub=sub, exp={}, loc_runs=0, info=[], counts","    last_loc = [r for t, r in runs if t == \"LOC\"][-1]\n    loc = {(s, m, k): [] for s in SMOOTHINGS for m in MOTIONS for k in COMPS}\n    v1 = S0[\"wang\"][\"V1\", \"L\"] | S0[\"wang\"][\"V1\", \"R\"]\n    out = dict(sub=sub, betas={}, aligned={}, runs={}, loc_runs=0, info=[], counts")
B('''        if task == "EXP" and max_exp is not None and len(out["exp"]) >= max_exp:
            break
''','')
B('            out["refmask"], out["refvol"] = ref.mask, ref.smoothed\n            out["t1"] = an["brain"].numpy()\n            out["warped"] = an["warped"]\n','            out["check"] = (an["brain"].numpy()[:, :, ::1].max(0).astype("float32") * 0, None)\n            out["t1"], out["warped"] = an["brain"].numpy().astype("float32"), an["warped"].astype("float32")\n')
B('            out["check"] = (an["brain"].numpy()[:, :, ::1].max(0).astype("float32") * 0, None)\n','')
B("            if want_aroma:\n                G[t] =","            G[t] =")
body=body.replace("            G[t] = _sample(s, ia, mv(pts[\"grid4\"]))","            G[t] = _sample(s, ia, mv(pts[\"grid4\"]))")
B('compcor=np.c_[cw, cc], spikes=spikes)','compcor=np.c_[cw, cc], n_wm=cw.shape[1], spikes=spikes)')
B('''        if want_aroma:
            seed = zlib.crc32(f"kamps-2025/aroma-{sub}-{task}-{r}".encode())
            mix, bad = aroma(G, am, par, seed)
            Ys["aroma"] = nonaggressive(S, mix, bad).astype("float32")
            info.update(ics=mix.shape[1], ics_motion=int(bad.sum()))
''','''        mix, bad = aroma(G, am, par, zlib.crc32(f"kamps-2025/aroma-{sub}-{task}-{r}".encode()))
        Ys["aroma"] = nonaggressive(S, mix, bad).astype("float32")
        info.update(ics=mix.shape[1], ics_motion=int(bad.sum()))
''')
i2=body.index('        if task == "LOC":\n            ev =');j2=body.index('    out["seconds"]')
body=body[:i2]+'''        ev = tables[run_name(sub, task, r, "events.tsv")]
        keep_run = {k: run[k] for k in ("par", "fd", "spikes")}
        if task == "LOC":
            for (s, m, k), parts in loc.items():
                parts.append(localizer_glm(run, Ys[s], ev, m, k))
            out["loc_runs"] += 1
            e = ev[ev.trial_type != "fixation"]
            keep_run.update(v1=S[:, v1 & out["inside"]].mean(1), lag=None)
            keep_run["lag"] = onset_lag(keep_run["v1"], run, e.onset, e.duration)
            out["runs"][task, r] = keep_run
            if r == last_loc:
                out["loc"] = {q + (c,): fixed_effects([p[c] for p in parts]) for q, parts in loc.items()
                              for c in LOC_CONTRASTS}
                out["picks"] = all_picks(S0, out)
                cand = np.unique(np.concatenate([v for p, _ in out["picks"].values() for v in p.values()]
                                                + [np.flatnonzero(v1 & out["inside"])]))
                out["cand"] = cand                                    # all that is kept of an experimental run
                say("regions", len(cand))
            continue
        tr = trial_table(ev)
        st = tr[tr.trial_type != "fix"]
        keep_run["v1"] = S[:, v1[cand]].mean(1)
        keep_run["lag"] = onset_lag(keep_run["v1"], run, st.onset, np.full(len(st), 2.5))
        out["runs"][task, r] = keep_run
        if r in extra:
            continue
        out["betas"][r] = run_betas(run, Ys, tr)
        # variant: the run's onsets moved by the lag that fits V1's response to all stimuli best
        d = float(SHIFTS[np.argmax(keep_run["lag"])])
        out["aligned"][r] = {("gauss", "six", k, 2.5, "own", m): experiment_glm(
            run, S, tr, m, "own", 2.5, "six", k, 25, d) for k in COMPS for m in ("cond", "room_all")}
        say("betas")
'''+body[j2:]
# place process_subject after readings section
k=s.index("# --- measures ---");s=s[:k]+"# --- one participant ---\n"+body.rstrip()+"\n\n\n"+s[k:]
s=s.replace('''# --- one participant ---
SMOOTHINGS''','''SMOOTHINGS''')
# picks / betas
R('def pick_regions(S, sub, smoothing="gauss", motion="six", rank="t", rule="cluster", evc="V1"):','def pick_regions(S, sub, smoothing="gauss", motion="six", comps="retained", rank="t", rule="cluster", evc="V1"):')
R('sub["loc"][smoothing, motion, "scenes>objects"]','sub["loc"][smoothing, motion, comps, "scenes>objects"]');R('sub["loc"][smoothing, motion, "all>fixation"]','sub["loc"][smoothing, motion, comps, "all>fixation"]')
i=s.index("def all_picks(");j=s.index("# --- one participant ---")
s=s[:i]+'''def all_picks(S, sub):
    """Regions under every definition: {(smoothing, motion, comps, rank, rule, evc): (voxels, sizes)}."""
    return {q: pick_regions(S, sub, *q) for q in itertools.product(SMOOTHINGS, MOTIONS, COMPS, RANKS, RULES, EVCS)}


def run_betas(run, Ys, tr, bins=25):
    """Betas of one run under every GLM reading:
    {(smoothing, motion, comps, duration, oneback, model): conditions x voxels}."""
    return {(s, m, k, d, o, g): experiment_glm(run, Ys[s], tr, g, o, d, m, k, bins)
            for s, m, k, d, o, g in itertools.product(SMOOTHINGS, MOTIONS, COMPS, DURATIONS, ONEBACK,
                                                      ("cond",) + ROOM_MODELS)}


'''+s[j:]
R('BASE = dict(smoothing="gauss", motion="six", duration','BASE = dict(smoothing="gauss", motion="six", comps="retained", duration')
R('def measures(subs, reading, pairs_once=False, min_voxels=N_TOP):','def measures(subs, reading, pairs_once=False, min_voxels=N_TOP, source="betas"):')
R('glm = (q["smoothing"], q["motion"], q["duration"], q["oneback"])','glm = (q["smoothing"], q["motion"], q["comps"], q["duration"], q["oneback"])')
R('q["motion"], q["rank"], q["rule"], q["evc"]]','q["motion"], q["comps"], q["rank"], q["rule"], q["evc"]]')
R('C = np.stack([o["betas"][r][glm + ("cond",)] for r in sorted(o["betas"])])','C = np.stack([o[source][r][glm + ("cond",)] for r in sorted(o[source])])')
R('W = np.stack([o["betas"][r][glm + (q["rooms"],)] for r in sorted(o["betas"])])','W = np.stack([o[source][r][glm + (q["rooms"],)] for r in sorted(o[source])])')
open(p,"w").write(s)
E
cp entries/kamps-2025/affordance.py aff_bak.py; python3 fix5.py && cat > dev3.py <<'E'
import sys,pickle,resource,time
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
sub=sys.argv[1]
files=af.list_files();tab=af.load_tables(files);A=pickle.load(open("A.pkl","rb"))
o=af.process_subject(files,tab,A,sub,extra=(6,) if sub=="1013" else (),log=True)
print(o["seconds"],resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,len(pickle.dumps(o))/1e6)
pickle.dump(o,open("f_%s.pkl"%sub,"wb"))
E
v/bin/python - <<'E'
import sys;sys.path.insert(0,"entries/kamps-2025")
import affordance as af;print(af.SEED,af.COMPS,len(list(af.itertools.product(af.SMOOTHINGS))))
E
printf '%s\n' 1013 1007 1002 1004 | xargs -P 4 -I{} sh -c 'timeout 900 v/bin/python dev3.py {} > flog_{}.txt 2>&1'; for s in 1013 1007 1002 1004; do tail -n 2 flog_$s.txt | cut -c1-400; done; date -u
```

```
1641890765 ('retained', 'five') 2
1013  260.4s EXP 6 {'sub': '1013', 'task': 'EXP', 'run': 6, 'volumes': 235, 'mean_fd': np.float64(0.431543083094451), 'max_disp': np.float64(4.768684370527082), 'spikes': 61, 'compcor_wm': 41, 'compcor_csf': 10, 'tsnr': 76.3671646118164, 'ics': 100, 'ics_motion': 45}
260.4515914916992 1.317132 82.782863
1007  242.4s betas
242.4065706729889 1.274172 111.582868
1002  269.7s betas
269.69060230255127 1.332876 89.748592
1004  309.4s betas
309.3527801036835 1.340124 112.861167
Sat Jan  2 10:03:58 UTC 2027
Shell cwd was reset to
```

**Agent**

About 5 minutes per participant, so roughly 20 minutes for the whole set. Running the other twelve to develop the final analysis on.

**Agent calls Bash**

```bash
cd $TMPDIR/w; printf '%s\n' 1001 1003 1005 1006 1008 1010 1011 1012 1014 1015 1016 1017 | xargs -P 4 -I{} sh -c 'timeout 900 v/bin/python dev3.py {} > flog_{}.txt 2>&1'; tail -qn 1 flog_*.txt; date -u
cat > all2.py <<'E'
import sys,pickle,yaml,itertools,collections
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
from concurrent.futures import ProcessPoolExecutor
S={s:pickle.load(open(f"f_{s}.pkl","rb")) for s in af.PAPER_SUBJECTS};X={"1001":pickle.load(open("f_1001.pkl","rb"))}
def one(a):
  kw,o=a;M=af.measures({**S,**X} if o.get("x") else S,kw,o.get("po",False),o.get("mv",50),o.get("src","betas"));return kw,o,af.judge(M)
K=dict(smoothing=af.SMOOTHINGS,motion=af.MOTIONS,comps=af.COMPS,duration=af.DURATIONS,oneback=af.ONEBACK,rank=af.RANKS,evc=af.EVCS,rooms=af.ROOM_MODELS)
Rr=[dict(zip(K,v)) for v in itertools.product(*K.values())]
V=[({"rule":"cut10"},{}),({"rule":"enlarged"},{}),({"rule":"parcel"},{}),({},{"po":True}),({},{"mv":1}),({},{"x":1}),({},{"src":"aligned"}),({"comps":"five"},{"src":"aligned"})]
if __name__=="__main__":
  with ProcessPoolExecutor(4) as e: res=list(e.map(one,[(r,{}) for r in Rr]+V,chunksize=8))
  pickle.dump(res,open("all2.pkl","wb"));n=len(Rr);ab={"reproduced":"R","partially_reproduced":"P","not_reproduced":"N"}
  ids=[c["id"] for c in yaml.safe_load(open("claims/kamps-2025.yaml"))["claims"]]
  L=lambda r,c:ab[r[2][c][0]]
  base=[r for r in res[:n] if all(r[0][k]==af.BASE[k] for k in K)][0]
  print("base | retained R/P/N | five R/P/N | single changes",list(K),"| cut10 enl parcel pairs1 min1 +1001 aligned aligned5")
  for c in ids:
    a,b=[collections.Counter(L(r,c) for r in res[:n] if r[0]["comps"]==q) for q in af.COMPS]
    print(f"{c:50s} {L(base,c)} | {a['R']:3d}/{a['P']:3d}/{a['N']:3d} | {b['R']:3d}/{b['P']:3d}/{b['N']:3d} | "+"".join(L(r,c) for k in K for r in res[:n] if all((r[0][q]==af.BASE[q])!=(q==k) for q in K))+" | "+"".join(L(r,c) for r in res[n:]))
  for c in ids: print(c, " ; ".join(f"{l} "+(f"t={x['t']:.2f} p={x['p']:.3g}" if "t" in x else f"F={x['F']:.2f} p={x['p']:.3g}") for l,x in base[2][c][1])[:200])
E
timeout 400 v/bin/python all2.py; date -u
```

```
276.0973484516144 1.338368 101.983616
269.69060230255127 1.332876 89.748592
306.9290654659271 1.336292 118.935035
309.3527801036835 1.340124 112.861167
363.96704053878784 1.372908 135.608231
341.9413626194 1.365772 135.195919
242.4065706729889 1.274172 111.582868
455.7562494277954 1.370408 130.360391
332.5413658618927 1.360916 121.501923
368.63935017585754 1.412232 176.177699
274.684805393219 1.316268 85.889754
260.4515914916992 1.317132 82.782863
323.406902551651 1.345108 120.959627
294.57991671562195 1.324712 129.55465
304.1593978404999 1.374224 125.490831
288.8939242362976 1.346852 111.865183
Sat Jan  2 10:21:24 UTC 2027
base | retained R/P/N | five R/P/N | single changes ['smoothing', 'motion', 'comps', 'duration', 'oneback', 'rank', 'evc', 'rooms'] | cut10 enl parcel pairs1 min1 +1001 aligned aligned5
fig3b-affordance-overall-opa                       N |   0/  0/128 |  48/  0/ 80 | NNRNNNNN | NNNNNNNR
fig3b-affordance-overall-ppa                       N |   0/  0/128 |  60/  0/ 68 | NNNNNNNN | NNNNNNNR
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > fix6.py <<'E'
p="entries/kamps-2025/affordance.py";s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
R("all claims\n","all claims\nSEEDS = tuple(SEED + 1000 * k for k in range(5))                 # the claims' seed first, then four more\n")
# split anatomy: shared N4, seed-dependent registration
i=s.index("def anatomy(");j=s.index("def mni_to_t1(")
s=s[:i]+'''def load_t1(files, sub):
    """The T1w image at 2 mm, corrected for intensity non-uniformity (N4)."""
    import ants
    im = nifti(fetch(files[f"sub-SAXANA{sub}/anat/sub-SAXANA{sub}_T1w.nii.gz"]["urls"][0]))
    t1 = ants.resample_image(_to_ants(im.dataobj, im.affine), (2, 2, 2), False, 0)
    t1 = ants.n4_bias_field_correction(t1, shrink_factor=4, convergence={"iters": [50, 50, 30], "tol": 1e-6})
    tp, tm = (nifti(fetch_input(k)) for k in ("template", "template_mask"))
    return t1, _to_ants(tp.dataobj, tp.affine), _to_ants(tm.dataobj, tm.affine)


def anatomy(t1, tp, tm, seed):
    """Brain mask, 3-class segmentation and the nonlinear warp of a T1w image to MNI152NLin6Asym (ANTs SyN). The seed
    sets which voxels ANTs samples when it measures similarity."""
    import ants
    r = ants.registration(tp, t1, "antsRegistrationSyNQuick[s]", random_seed=seed)
    bm = ants.apply_transforms(t1, tm, r["invtransforms"], whichtoinvert=[True, False], interpolator="nearestNeighbor")
    brain = t1 * bm
    r = ants.registration(tp * tm, brain, "antsRegistrationSyNQuick[s]", random_seed=seed)
    seg = ants.atropos(brain, bm, i="kmeans[3]", m="[0.1,1x1x1]", c="[5,0]")["probabilityimages"]
    return dict(t1=t1, brain=brain, mask=bm, fwd=r["fwdtransforms"], seg=[x.numpy() for x in seg],
                warped=r["warpedmovout"].numpy())


def tissue_voxels(an):
    """CompCor voxels: tissue probability over 0.99, away from grey matter [paper: Functional data preprocessing]."""
    csf, gm, wm = an["seg"]
    gmd = ndimage.binary_dilation(gm > 0.5)
    inner = ndimage.binary_erosion(an["mask"].numpy() > 0, iterations=2)
    t = {"wm": np.argwhere((wm > 0.99) & ~gmd), "csf": np.argwhere((csf > 0.99) & ~gmd & inner)}
    if len(t["csf"]) < 100:                                          # thin ventricles: no margin to grey matter
        t["csf"] = np.argwhere((csf > 0.99) & inner)
    return t


'''+s[j:]
R("def coregister(an, ref, mean_vol):","def coregister(an, ref, mean_vol, seed):");R('"DenseRigid", random_seed=SEED','"DenseRigid", random_seed=seed')
i=s.index("def process_subject(");j=s.index("# --- measures ---")
s=s[:i]+'''def process_subject(files, tables, A, sub, extra=(), log=False):
    """Preprocess a participant and fit every reading of the GLM. Returns the localizer maps, the regions under every
    definition, and for each usable experimental run the betas of the regions' voxels and the mean series of V1. Nothing
    else of a run is kept. extra: excluded experimental runs to read for the data checks only (no betas).
    out["seeds"] holds the same for the adopted reading under four more seeds of the registrations. Smoothing and
    realignment do not depend on the seed and are done once."""
    t0 = time.time()
    say = (lambda *a: print(sub, f"{time.time() - t0:6.1f}s", *a, flush=True)) if log else (lambda *a: None)
    S0 = region_setup(A)
    space, xyz = S0["space"], A["xyz"]
    v1 = S0["wang"]["V1", "L"] | S0["wang"]["V1", "R"]
    t1 = load_t1(files, sub)
    ans = [anatomy(*t1, seed) for seed in SEEDS]
    say("anatomy")
    g = np.zeros(A["shape"], bool)                                   # 4 mm grid for AROMA
    g[::2, ::2, ::2] = True
    grid4 = np.flatnonzero(g.ravel() & A["mask"])
    am = {k: v[grid4] for k, v in A["aroma"].items()}
    edge = ndimage.gaussian_filter(A["mask"].reshape(A["shape"]).astype("float32"), SIGMA_MM / 2, truncate=3)
    edge = np.maximum(edge.ravel()[space], 0.3)                      # share of the smoothing kernel inside the brain
    runs = [("LOC", r) for r in usable_runs(tables, sub, "LOC")]
    last_loc = runs[-1][1]
    runs += [("EXP", r) for r in usable_runs(tables, sub, "EXP")] + [("EXP", r) for r in extra]
    ref = None
    out = dict(sub=sub, betas={}, aligned={}, runs={}, info=[], t1=ans[0]["brain"].numpy().astype("float32"),
               warped=ans[0]["warped"].astype("float32"))
    alts = [dict(betas={}) for _ in SEEDS[1:]]                       # the other seeds
    sides = [out] + alts
    loc = [{q: [] for q in (itertools.product(SMOOTHINGS, MOTIONS, COMPS) if k == 0 else
                            itertools.product(("gauss",), ("six",), COMPS))} for k in range(len(SEEDS))]
    for task, r in runs:
        b = Bold(files, run_name(sub, task, r))
        ia, nT = np.linalg.inv(b.affine), b.shape[3]
        if ref is None:
            ref = Reference(b, nT // 2)
            # mean of 20 realigned volumes, for the match to the T1w image
            full = np.indices(ref.mask.shape).reshape(3, -1).T @ ref.affine[:3, :3].T + ref.affine[:3, 3]
            acc, T = 0, np.eye(4)
            for t in range(nT // 2, nT // 2 + 20):
                v = b.vol(t)
                T = ref.align(b.smooth(v), ia, T)
                acc = acc + _sample(v, ia, full @ T[:3, :3].T + T[:3, 3])
            pts = []
            for k, (an, seed) in enumerate(zip(ans, SEEDS)):
                f, moved = coregister(an, ref, acc.reshape(ref.mask.shape) / 20, seed)
                if k == 0:
                    out["coreg"] = moved.astype("float32")
                aff1, tis = _ants_affine(an["t1"]), tissue_voxels(an)
                q = {"space": f(mni_to_t1(an, xyz[space]))}
                q.update({n: f(ix @ aff1[:3, :3].T + aff1[:3, 3]) for n, ix in tis.items()})
                if k == 0:
                    q["grid4"] = f(mni_to_t1(an, xyz[grid4]))
                pts.append(q)
                sides[k]["inside"] = (_sample(ref.smoothed, np.linalg.inv(ref.affine), q["space"])
                                      > 0.1 * np.percentile(ref.smoothed, 98))      # inside the field of view
            d = [np.sqrt(((q["space"] - pts[0]["space"]) ** 2).sum(1)) for q in pts[1:]]
            out["seed_shift_mm"] = [float(np.median(x)) for x in d]
            del ans
            Tlast = np.eye(4)
            say("coregistration", out["seed_shift_mm"])
        sel = [np.arange(len(space)) if task == "LOC" else o["cand"] for o in sides]
        S = [np.empty((nT, len(x)), "float32") for x in sel]
        N = [{n: np.empty((nT, len(q[n])), "float32") for n in ("wm", "csf")} for q in pts]
        G = np.empty((nT, len(grid4)), "float32")
        Ts, glob = [], np.empty(nT)
        for t in range(nT):
            v = b.vol(t)
            s = b.smooth(v)
            Tlast = ref.align(s, ia, Tlast, n=40 if t == 0 else 8)
            Ts.append(Tlast)
            mv = lambda p: p @ Tlast[:3, :3].T + Tlast[:3, 3]
            for k, q in enumerate(pts):
                S[k][t] = _sample(s, ia, mv(q["space"][sel[k]])) / edge[sel[k]]
                for n in N[k]:
                    N[k][n][t] = _sample(v, ia, mv(q[n]))
            G[t] = _sample(s, ia, mv(pts[0]["grid4"]))
            glob[t] = s[ref.mask].mean()
        del b
        par = np.stack([ref.params(T) for T in Ts])
        spikes, disp = art_outliers(Ts, glob)
        nuis = []
        for q in N:
            cw, cc = compcor(q["wm"]), compcor(q["csf"])
            nuis.append(dict(par=par, fd=framewise_displacement(par), compcor=np.c_[cw, cc], n_wm=cw.shape[1],
                             spikes=spikes))
        del N
        run = nuis[0]
        mix, bad = aroma(G, am, par, zlib.crc32(f"kamps-2025/aroma-{sub}-{task}-{r}".encode()))
        Ys = {"gauss": S[0], "aroma": nonaggressive(S[0], mix, bad).astype("float32")}
        info = dict(sub=sub, task=task, run=r, volumes=nT, mean_fd=float(run["fd"].mean()), max_disp=float(disp.max()),
                    spikes=int(spikes.sum()), compcor_wm=run["n_wm"], compcor_csf=run["compcor"].shape[1] - run["n_wm"],
                    ics=mix.shape[1], ics_motion=int(bad.sum()))
        out["info"].append(info)
        say(task, r, info)
        ev = tables[run_name(sub, task, r, "events.tsv")]
        keep = {k: run[k] for k in ("par", "fd", "spikes")}
        if task == "LOC":
            for k, L in enumerate(loc):
                for (sm, m, c), parts in L.items():
                    parts.append(localizer_glm(nuis[k], Ys[sm] if k == 0 else S[k], ev, m, c))
            e = ev[ev.trial_type != "fixation"]
            keep["v1"] = S[0][:, v1 & out["inside"]].mean(1)
            keep["lag"] = onset_lag(keep["v1"], run, e.onset, e.duration)
            out["runs"][task, r] = keep
            if r == last_loc:
                for k, o in enumerate(sides):
                    o["loc"] = {q + (c,): fixed_effects([p[c] for p in parts]) for q, parts in loc[k].items()
                                for c in LOC_CONTRASTS}
                    o["picks"] = all_picks(S0, o) if k == 0 else {
                        q: pick_regions(S0, o, *q) for q in itertools.product(
                            ("gauss",), ("six",), COMPS, (BASE["rank"],), (BASE["rule"],), (BASE["evc"],))}
                    o["cand"] = np.unique(np.concatenate(
                        [v for p, _ in o["picks"].values() for v in p.values()]
                        + ([np.flatnonzero(v1 & o["inside"])] if k == 0 else [])))  # all that is kept of later runs
                say("regions", len(out["cand"]))
            continue
        tr = trial_table(ev)
        st = tr[tr.trial_type != "fix"]
        keep["v1"] = S[0][:, v1[out["cand"]]].mean(1)
        keep["lag"] = onset_lag(keep["v1"], run, st.onset, np.full(len(st), 2.5))
        out["runs"][task, r] = keep
        if r in extra:
            continue
        out["betas"][r] = run_betas(run, Ys, tr)
        base = lambda k, d: {("gauss", "six", c, 2.5, "own", m): experiment_glm(
            nuis[k], S[k], tr, m, "own", 2.5, "six", c, 25, d) for c in COMPS for m in ("cond", "room_all")}
        # variant: the run's onsets moved by the lag that fits V1's response to all stimuli best
        out["aligned"][r] = base(0, float(SHIFTS[np.argmax(keep["lag"])]))
        for k, o in enumerate(alts, 1):
            o["betas"][r] = base(k, 0.0)
        say("betas")
    for o in alts:
        o.pop("loc")
    out["seeds"] = alts
    out["seconds"] = time.time() - t0
    return out


'''+s[j:]
s=s.replace("BASE = dict(","BASE = dict(",1)
open(p,"w").write(s)
E
python3 fix6.py
cat > lag.py <<'E'
import sys,pickle,glob,numpy as np
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
for f in sorted(glob.glob("f_*.pkl")):
  o=pickle.load(open(f,"rb"));r=o["runs"]
  print(f[2:6]," ".join(f"{k[0][0]}{k[1]}:{af.SHIFTS[np.argmax(v['lag'])]:+.1f}({v['lag'].max():.2f}/{v['lag'][12]:.2f})" for k,v in r.items()))
E
timeout 100 v/bin/python lag.py & sed -i 's/f_%s.pkl/g_%s.pkl/' dev3.py
(printf '%s\n' 1002 1013 | xargs -P 2 -I{} sh -c 'timeout 1100 v/bin/python dev3.py {} > glog_{}.txt 2>&1'; grep -h "anat\|coreg\|regions" glog*; tail -qn2 glog_*.txt|cut -c1-200) & wait;date -u
```

```
1001 L1:-1.0(0.77/0.75) L2:-1.5(0.34/0.33) L3:-4.5(0.52/0.37) E1:-1.5(0.77/0.60) E2:-1.5(0.47/0.27) E3:-1.5(0.63/0.51) E4:-1.5(0.42/0.34) E5:-1.0(0.34/0.26) E6:-1.0(0.39/0.31)
1002 L1:-4.5(0.68/0.54) L2:-1.5(0.43/0.42) L3:-3.5(0.78/0.60) E1:-2.0(0.66/0.25) E2:-2.0(0.60/0.22) E3:-2.0(0.58/0.27) E4:-1.5(0.51/0.35) E5:-2.0(0.50/0.20) E6:-2.0(0.59/0.34)
1003 L1:-1.0(0.81/0.78) L2:-0.5(0.89/0.88) L3:-0.5(0.84/0.83) E1:-0.5(0.77/0.73) E2:-0.5(0.69/0.67) E3:-1.0(0.40/0.37) E4:-0.5(0.75/0.74) E5:-0.5(0.69/0.67) E6:+1.5(0.78/0.61) E7:-0.5(0.69/0.68) E8:-0.5(0.80/0.79)
1004 L1:-3.0(0.83/0.70) L2:-2.5(0.76/0.67) L3:-3.0(0.78/0.66) E1:-2.5(0.69/0.20) E2:-2.5(0.57/0.19) E3:-2.0(0.69/0.41) E4:-2.0(0.64/0.33) E5:-2.0(0.74/0.42) E6:-2.0(0.73/0.49) E7:-0.5(0.70/0.68) E8:-0.5(0.64/0.64)
1005 L1:+1.5(0.69/0.68) L2:-0.5(0.81/0.80) L3:-1.0(0.70/0.69) E1:-1.5(0.19/0.16) E2:-0.5(0.28/0.28) E3:+0.0(0.28/0.28) E4:-0.5(0.33/0.32) E5:-0.5(0.38/0.37) E6:+0.0(0.30/0.30) E7:-0.5(0.18/0.18) E8:-2.0(0.28/0.18)
1006 L1:-1.0(0.85/0.84) L2:-0.5(0.87/0.87) L3:-1.0(0.77/0.76) E1:-1.0(0.74/0.67) E2:-1.0(0.54/0.48) E3:+1.0(0.61/0.59) E4:+1.0(0.45/0.41) E5:+1.0(0.43/0.38) E6:+1.0(0.44/0.40) E7:+2.0(0.35/0.23) E8:+1.5(0.38/0.29)
1007 L3:+6.0(0.03/-0.01) E1:+0.5(0.48/0.48) E2:-2.0(0.28/0.22) E6:+0.5(0.23/0.23) E7:-1.0(0.19/0.17) E8:-2.5(0.20/0.14)
1008 L1:-2.0(0.70/0.61) L2:-2.0(0.66/0.58) L3:-2.5(0.79/0.71) E1:-1.5(0.64/0.31) E2:+0.0(0.69/0.69) E3:+0.5(0.70/0.68) E4:+0.5(0.59/0.58) E5:+0.5(0.25/0.24) E6:+0.5(0.66/0.63) E7:+0.5(0.68/0.64) E8:+0.5(0.61/0.57)
1010 L1:-0.5(0.92/0.92) L2:+0.0(0.91/0.91) L3:+0.5(0.81/0.81) E1:+0.5(0.58/0.55) E2:+1.5(0.60/0.49) E3:+1.0(0.65/0.61) E4:+1.0(0.65/0.57) E5:+1.0(0.53/0.46) E6:+1.5(0.54/0.43) E7:+1.5(0.55/0.44) E8:+1.5(0.66/0.52)
1011 L1:-0.5(0.58/0.58) L2:+6.0(-0.00/-0.07) L3:+6.0(-0.05/-0.11) E1:+1.5(0.77/0.60) E2:+1.5(0.68/0.55) E3:+1.0(0.47/0.45) E4:-6.0(0.20/0.16) E5:+0.5(0.24/0.23) E6:+1.0(0.46/0.42) E7:+1.0(0.35/0.30) E8:+1.0(0.51/0.48)
1012 L1:-4.5(0.67/0.49) L2
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v/bin/python - <<'E'
import pickle,numpy as np
for s in ("1002","1013"):
  a,b=(pickle.load(open(f"{x}_{s}.pkl","rb")) for x in "fg")
  print(s,len(a["cand"]),len(b["cand"]),np.array_equal(a["cand"],b["cand"]),max(np.abs(a["betas"][r][k]-b["betas"][r][k]).max() for r in a["betas"] for k in a["betas"][r]) if len(a["cand"])==len(b["cand"]) else "-", np.abs(a["t1"]-b["t1"]).max())
E
printf '%s\n' 1006 1011 1005 1016 1010 1014 1015 1003 1004 1008 1017 1012 1001 1007 | xargs -P 4 -I{} sh -c 'timeout 1500 v/bin/python dev3.py {} > glog_{}.txt 2>&1'; tail -qn1 glog_*.txt|cut -c1-120; date -u
```

```
1002 2836 2781 False - 1123.1775
1013 3057 2999 False - 1697.5995
490.3428990840912 1.446964 105.346145
461.8078730106354 1.474884 91.090411
670.9957292079926 1.47668 122.301023
713.4933707714081 1.4488 114.105828
745.7025213241577 1.501628 138.168261
762.8708126544952 1.527548 137.641056
437.1643228530884 1.40616 110.639794
851.4616360664368 1.484188 125.684609
704.3782918453217 1.467048 123.30622
738.7860331535339 1.503436 172.716329
659.0135278701782 1.48314 91.626206
441.07521533966064 1.470228 83.787216
694.6353402137756 1.520648 121.147493
607.5009620189667 1.398848 132.990241
720.559987783432 1.511768 130.627054
688.1793217658997 1.479844 115.068441
Sat Jan  2 11:14:15 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cut -c1-110 glog_1006.txt | sed 's/{.*//' | head -40; cat > det.py <<'E'
import sys,time;sys.path.insert(0,"entries/kamps-2025")
import affordance as af,numpy as np,ants,os,pandas as pd
print({k:v for k,v in os.environ.items() if "ITK" in k or "THREAD" in k},ants.__version__)
files=af.list_files();t=time.time()
a=af.load_t1(files,"1006");print("load+N4",time.time()-t);t1,tp,tm=a
n=ants.n4_bias_field_correction(t1,shrink_factor=4,convergence={"iters":[5],"tol":1e-6});n2=ants.n4_bias_field_correction(t1,shrink_factor=4,convergence={"iters":[5],"tol":1e-6});print("N4 repeat diff",np.abs(n.numpy()-n2.numpy()).max())
pt=pd.DataFrame(np.random.default_rng(0).uniform(-60,60,(500,3)),columns=list("xyz"))
def go(typ,**k):
  t=time.time();r=ants.registration(tp,t1,typ,random_seed=5,**k);q=ants.apply_transforms_to_points(3,pt,r["fwdtransforms"])[list("xyz")].to_numpy();return q,time.time()-t
for typ,k in (("antsRegistrationSyNQuick[s]",{}),("antsRegistrationSyNQuick[s]",{"singleprecision":False}),("Affine",{}),("SyN",{})):
  A,ta=go(typ,**k);B,tb=go(typ,**k);print(typ,k,"max diff mm",np.abs(A-B).max(),"s",round(ta,1))
import inspect;s=inspect.getsource(ants.registration);import re
for m in re.finditer(r"random.?seed.*|initial_transform.*Init.*",s):print(m[0][:140])
E
timeout 280 v/bin/python det.py
```

```
1006  203.5s anatomy
1006  335.2s coregistration [0.28528999090210116, 0.6082057241083131, 0.3599150476231357, 0.4717717571209673]
1006  355.5s LOC 1 
1006  393.6s LOC 2 
1006  433.3s LOC 3 
1006  451.6s regions 3519
1006  480.2s EXP 1 
1006  492.9s betas
1006  521.8s EXP 2 
1006  532.7s betas
1006  558.3s EXP 3 
1006  569.6s betas
1006  597.8s EXP 4 
1006  607.2s betas
1006  633.0s EXP 5 
1006  644.7s betas
1006  672.9s EXP 6 
1006  686.2s betas
1006  713.8s EXP 7 
1006  726.5s betas
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > det2.py <<'E'
import sys,time,os;mode=sys.argv[1]
if mode=="env": os.environ["ANTS_RANDOM_SEED"]="5"
sys.path.insert(0,"entries/kamps-2025")
import affordance as af,numpy as np,ants,pandas as pd,inspect
if mode=="src":
  s=inspect.getsource(ants.registration).split("\n")
  for i,l in enumerate(s):
    if "random" in l and not l.strip().startswith(("random","aff_random")): print(i,l.strip()[:160])
  sys.exit()
files=af.list_files();t1,tp,tm=af.load_t1(files,"1006")
pt=pd.DataFrame(np.random.default_rng(0).uniform(-60,60,(500,3)),columns=list("xyz"))
def go(typ,**k):
  t=time.time();r=ants.registration(tp,t1,typ,**k);return ants.apply_transforms_to_points(3,pt,r["fwdtransforms"])[list("xyz")].to_numpy(),time.time()-t
T={"env":[("antsRegistrationSyNQuick[s]",{}),("Affine",{})],"seed":[("Affine",dict(random_seed=5,aff_random_sampling_rate=1.0)),("DenseRigid",dict(random_seed=5))],
 "full":[("SyN",dict(aff_random_sampling_rate=1.0,aff_metric="GC")),("antsRegistrationSyNQuick[s]",dict(random_seed=5,initial_transform=[tp,t1,1]))]}[mode]
for typ,k in T:
  A,ta=go(typ,**k);B,tb=go(typ,**k);print(mode,typ,{x:y for x,y in k.items() if x!="initial_transform"},"max diff mm",np.abs(A-B).max(),"s",round(ta,1))
E
for m in src env seed full; do timeout 200 v/bin/python det2.py $m & done; wait
```

```
461 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
482 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
488 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
509 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
530 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
551 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
557 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
631 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
658 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
664 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
692 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
698 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
704 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
710 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
716 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
758 "--metric", "%s[%s,%s,1,%s,regular,%s]" % (aff_metric, fixed_str, moving_str, aff_sampling, aff_random_sampling_rate),
852 "--metric", "%s[%s,%s,1,%s,r
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > fix7.py <<'E'
p="entries/kamps-2025/affordance.py";s=open(p).read()
def R(a,b,n=1):
  global s
  assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
i=s.index("def anatomy(");j=s.index("def tissue_voxels(")
s=s[:i]+'''def _register(fixed, moving, kind, seed, **kw):
    """ants.registration with a seed. ANTsPy 0.6.3 does not pass its random_seed argument on; ANTs reads this variable."""
    import ants
    os.environ["ANTS_RANDOM_SEED"] = str(seed)
    return ants.registration(fixed, moving, kind, **kw)


def anatomy(t1, tp, tm):
    """Brain mask (the template's, through a whole-head registration) and 3-class segmentation of a T1w image."""
    import ants
    r = _register(tp, t1, "antsRegistrationSyNQuick[s]", SEED)
    bm = ants.apply_transforms(t1, tm, r["invtransforms"], whichtoinvert=[True, False], interpolator="nearestNeighbor")
    brain = t1 * bm
    seg = ants.atropos(brain, bm, i="kmeans[3]", m="[0.1,1x1x1]", c="[5,0]")["probabilityimages"]
    return dict(t1=t1, brain=brain, mask=bm, seg=[x.numpy() for x in seg], template=tp * tm)


def normalize(an, seed):
    """Nonlinear registration of the brain to the MNI152NLin6Asym brain (ANTs SyN)."""
    r = _register(an["template"], an["brain"], "antsRegistrationSyNQuick[s]", seed)
    return r["fwdtransforms"], r["warpedmovout"].numpy()


'''+s[j:]
R("def mni_to_t1(an, xyz):","def mni_to_t1(fwd, xyz):");R('an["fwd"])[list("xyz")]','fwd)[list("xyz")]')
i=s.index("def coregister(");j=s.index("def dct_basis(")
s=s[:i]+'''def coregister(an, ref, mean_vol):
    """Rigid BOLD reference to T1w (mutual information), in place of bbregister [assumption]. Returns a function of the
    seed that gives a map from T1w mm to reference mm, and the BOLD mean resampled to the T1w image."""
    import ants
    b = ants.n4_bias_field_correction(_to_ants(mean_vol, ref.affine), shrink_factor=4,
                                      convergence={"iters": [30, 20], "tol": 1e-6})
    b = b * _to_ants(ref.mask.astype("float32"), ref.affine)

    def fit(seed):
        r = _register(an["brain"], b, "DenseRigid", seed, aff_metric="mattes")

        def f(xyz):
            p = pd.DataFrame(xyz * [-1, -1, 1], columns=list("xyz"))
            return ants.apply_transforms_to_points(3, p, r["fwdtransforms"])[list("xyz")].to_numpy() * [-1, -1, 1]
        return f, r["warpedmovout"].numpy()
    return fit


'''+s[j:]
R("def process_subject(files, tables, A, sub, extra=(), log=False):","def process_subject(files, tables, A, sub, extra=(), seeds=SEEDS, log=False):")
R("realignment do not depend on the seed and are done once.\"\"\"","realignment do not depend on the seed. The brain mask, the segmentation and the nuisance series come from the first\n    seed. The seed sets which voxels ANTs samples in the two registrations that place the analysed voxels.\"\"\"")
R("    ans = [anatomy(*t1, seed) for seed in SEEDS]\n",'''    an = anatomy(*t1)
    norms = [normalize(an, seed) for seed in seeds]
    tissue = tissue_voxels(an)
''')
R('t1=ans[0]["brain"].numpy().astype("float32"),\n               warped=ans[0]["warped"].astype("float32"))','t1=an["brain"].numpy().astype("float32"),\n               warped=norms[0][1].astype("float32"))')
R("for _ in SEEDS[1:]]","for _ in seeds[1:]]");R("for k in range(len(SEEDS))]","for k in range(len(seeds))]")
i=s.index("            pts = []\n");j=s.index("                pts.append(q)\n")
s=s[:i]+'''            pts = []
            fit = coregister(an, ref, acc.reshape(ref.mask.shape) / 20)
            for k, seed in enumerate(seeds):
                f, moved = fit(seed)
                q = {"space": f(mni_to_t1(norms[k][0], xyz[space]))}
                if k == 0:
                    out["coreg"] = moved.astype("float32")
                    aff1 = _ants_affine(an["t1"])
                    q.update({n: f(ix @ aff1[:3, :3].T + aff1[:3, 3]) for n, ix in tissue.items()})
                    q["grid4"] = f(mni_to_t1(norms[0][0], xyz[grid4]))
'''+s[j:]
R("            del ans\n","            del an, norms\n")
R('''        N = [{n: np.empty((nT, len(q[n])), "float32") for n in ("wm", "csf")} for q in pts]
''','''        N = {n: np.empty((nT, len(pts[0][n])), "float32") for n in ("wm", "csf")}
''')
R('''                for n in N[k]:
                    N[k][n][t] = _sample(v, ia, mv(q[n]))
''','')
R('            G[t] = _sample(s, ia, mv(pts[0]["grid4"]))\n','''            for n in N:
                N[n][t] = _sample(v, ia, mv(pts[0][n]))
            G[t] = _sample(s, ia, mv(pts[0]["grid4"]))
''')
i=s.index("        nuis = []\n");j=s.index("        mix, bad = aroma(G")
s=s[:i]+'''        cw, cc = compcor(N["wm"]), compcor(N["csf"])
        del N
        run = dict(par=par, fd=framewise_displacement(par), compcor=np.c_[cw, cc], n_wm=cw.shape[1], spikes=spikes)
'''+s[j:]
s=s.replace("nuis[k], ","run, ")
R("    out[\"seeds\"] = alts\n","    out[\"seeds\"] = alts\n")
R("for k in range(5))                 # the claims' seed first, then four more","for k in range(5))                 # the attempt's seed first, then four more")
open(p,"w").write(s)
E
python3 fix7.py; sed -i 's/g_%s.pkl/h_%s.pkl/; s/log=True)/log=True,**({"seeds":af.SEEDS[:1]} if sub=="1001" else {}))/' dev3.py
(timeout 1000 v/bin/python dev3.py 1002 > hlog_1002.txt 2>&1 & timeout 1000 v/bin/python dev3.py 1001 > hlog_1001.txt 2>&1 & 
timeout 1000 v/bin/python dev3.py 1007 > hlog_1007.txt 2>&1 & wait); for s in 1002 1001 1007; do cut -c1-60 hlog_$s.txt | grep "anat\|coreg\|regions" ; tail -qn1 hlog_$s.txt|cut -c1-200; done
cd ~/work/encore-registry/encore-registry; sed -n 182,330p tools/entry.py; grep -n "Result" tools/*.py | head; date -u
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry; python3 - <<'E'
import json
nb=json.load(open("entries/fouke-2025/reproduce_fouke_2025.ipynb"))
print(nb["metadata"],nb["nbformat"],nb["nbformat_minor"])
for c in nb["cells"][:9]:print("----",c["cell_type"],c["metadata"],"".join(c["source"])[:900])
print("=====")
for c in nb["cells"][-3:]:print("----",c["cell_type"],c["metadata"],"".join(c["source"])[:1500])
E
sed -n 330,475p tools/entry.py | grep -n "error(\|warn(" ; grep -n "def handover" -A45 tools/entry.py; python3 - <<'E'
import json;s=json.load(open("schemas/attempt.schema.json"));print(json.dumps(s["properties"]["findings"])[:3500] if "properties" in s and "findings" in s["properties"] else list(s))
E
```

```
1002  100.7s anatomy
1002  208.0s coregistration [0.6617568035884043, 0.593559615
1002  270.7s regions 2728
380.43381905555725 1.359504 89.838435
1001   52.8s anatomy
1001   81.7s coregistration []
1001  132.6s regions 3420
263.34371972084045 1.319812 103.814309
1007  110.4s anatomy
1007  193.8s coregistration [0.9170981684043752, 1.178926930
1007  213.4s regions 4238
324.34071254730225 1.333444 109.079265
def check(entry_dir: Path) -> Report:
    report = Report()
    rel = entry_dir.relative_to(ROOT)
    entry = validate(report, entry_dir / "entry.yaml", "entry")
    if entry is None:
        return report
    if entry.get("name") != entry_dir.name:
        report.error(rel / "entry.yaml", f"name {entry.get('name')!r} must match the directory name")
[... 152 more lines not kept]
```

```
{'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'}} 4 5
---- markdown {} # Reproducing Fouke et al. (2025) from dandiset 001453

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

**Wh
---- code {} import time
import warnings

import matplotlib.pyplot as plt
[... 205 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/work/encore-registry/encore-registry/entries/kamps-2025; cat > requirements.in <<'E'
antspyx
av
matplotlib
nibabel
numpy
pandas
scikit-learn
scipy
E
cat > entry.yaml <<'E'
schema_version: 1
name: kamps-2025
type: reproduction
title: Navigational affordances and ego-motion in the occipital place area (Kamps et al. 2025)
description: Tests the findings of Kamps, Chen, Kanwisher and Saxe (2025) on OpenNeuro ds005783, the raw fMRI runs of
  a scene localizer and of an event-related experiment with movies of walking through rooms. The notebook preprocesses
  every run in Python, defines OPA, PPA, MPA and EVC from the localizer, fits the run-level GLMs, and runs the paper's
  univariate and split-half pattern tests under every reading of the details the paper leaves open.
license: Apache-2.0
notebooks:
- path: reproduce_kamps_2025.ipynb
  title: Reproducing Kamps et al. (2025) from OpenNeuro ds005783
  runtime_minutes: 35
helpers:
- affordance.py
related:
- id: openneuro:ds005783/1.0.1
  relation: uses_data
- id: doi:10.1162/imag_a_00424
  relation: reproduces
E
cd ../..; python3 tools/entry.py lock entries/kamps-2025 2>&1 | tail -5; grep python entries/kamps-2025/entry.yaml; grep -E "^(antspyx|av|matplotlib|nibabel|numpy|pandas|scikit-learn|scipy|webcolors|statsmodels)==" entries/kamps-2025/requirements.lock.txt; uv pip list --python $TMPDIR/w/v/bin/python 2>/dev/null | grep -iE "^(antspyx|av|matplotlib|nibabel|numpy|pandas|scikit-learn|scipy) "; $TMPDIR/w/v/bin/python -V
git status --short | head
```

```
wrote kamps-2025/requirements.lock.txt (Python 3.13, with hashes)
python: "3.13"
antspyx==0.6.3 \
av==19.2.0 \
matplotlib==3.11.2 \
nibabel==5.5.0 \
numpy==2.3.5 \
pandas==3.1.2 \
scikit-learn==1.10.0 \
scipy==1.15.3 \
statsmodels==0.15.0 \
webcolors==26.12.1 \
antspyx            0.6.3
av                 19.2.0
matplotlib         3.11.2
nibabel            5.5.0
numpy              2.3.5
pandas             3.1.2
scikit-learn       1.10.0
scipy              1.15.3
[... 11 more lines not kept]
```

**Agent**

Versions match, so I'm running the remaining 13 participants in the locked environment. Results are deterministic, so these numbers should carry over to the final notebook.

**Agent calls Bash**

```bash
cd $TMPDIR/w; uv venv -q --python 3.13 v13 && uv pip install -q --python v13/bin/python --require-hashes -r entries/kamps-2025/requirements.lock.txt 2>&1 | tail -2; uv pip install -q --python v13/bin/python pyyaml nbformat
printf '%s\n' 1006 1011 1005 1016 1010 1014 1015 1003 1004 1008 1017 1012 1013 | xargs -P 4 -I{} sh -c 'timeout 1500 v13/bin/python dev3.py {} > hlog_{}.txt 2>&1'; tail -qn1 hlog_*.txt|cut -c1-120; date -u
```

```
263.34371972084045 1.319812 103.814309
380.43381905555725 1.359504 89.838435
504.2128345966339 1.426024 124.887999
554.7923951148987 1.42442 115.429103
567.4165396690369 1.437008 136.811101
532.2510499954224 1.457184 142.454928
324.34071254730225 1.333444 109.079265
620.3283469676971 1.424128 128.761986
542.2426538467407 1.423888 125.377324
559.4138412475586 1.478296 184.255889
474.6505286693573 1.455612 90.173743
355.91388463974 1.383756 84.613721
542.8237247467041 1.43646 123.392761
483.939270734787 1.412168 131.258908
539.9462380409241 1.461384 128.503673
505.7526857852936 1.431648 115.764657
Sat Jan  2 11:57:11 UTC 2027
Shell cwd was reset to
```

**Agent**

All 16 are done. Here are the final numbers, including the five seeds. In parallel I'm preparing the stimulus-movie check for the link claim.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > all3.py <<'E'
import sys,pickle,yaml,itertools,collections
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
from concurrent.futures import ProcessPoolExecutor
S={s:pickle.load(open(f"h_{s}.pkl","rb")) for s in af.PAPER_SUBJECTS};X={"1001":pickle.load(open("h_1001.pkl","rb"))}
def one(a):
  kw,o=a
  d=S
  if "seed" in o: d={s:v["seeds"][o["seed"]-1] for s,v in S.items()}
  if o.get("x"): d={**S,**X}
  return kw,o,af.judge(af.measures(d,kw,o.get("po",False),o.get("mv",50),o.get("src","betas")))
K=dict(smoothing=af.SMOOTHINGS,motion=af.MOTIONS,comps=af.COMPS,duration=af.DURATIONS,oneback=af.ONEBACK,rank=af.RANKS,evc=af.EVCS,rooms=af.ROOM_MODELS)
Rr=[dict(zip(K,v)) for v in itertools.product(*K.values())]
V=[({},{"seed":k}) for k in (1,2,3,4)]+[({"comps":"five"},{"seed":k}) for k in (1,2,3,4)]+[({"rule":"cut10"},{}),({"rule":"enlarged"},{}),({"rule":"parcel"},{}),({},{"po":True}),({},{"mv":1}),({},{"x":1}),({},{"src":"aligned"}),({"comps":"five"},{"src":"aligned"})]
if __name__=="__main__":
  with ProcessPoolExecutor(4) as e: res=list(e.map(one,[(r,{}) for r in Rr]+V,chunksize=8))
  pickle.dump(res,open("all3.pkl","wb"));n=len(Rr);ab={"reproduced":"R","partially_reproduced":"P","not_reproduced":"N"}
  ids=[c["id"] for c in yaml.safe_load(open("claims/kamps-2025.yaml"))["claims"]]
  L=lambda r,c:ab[r[2][c][0]]
  B=lambda kw:[r for r in res[:n] if all(r[0][k]==({**af.BASE,**kw})[k] for k in K)][0]
  base,five=B({}),B({"comps":"five"})
  print("claim | base+4 seeds | five+4 seeds | retained R/P/N | five R/P/N | cut enl parcel pairs min1 +1001 aligned aligned5")
  for c in ids:
    a,b=[collections.Counter(L(r,c) for r in res[:n] if r[0]["comps"]==q) for q in af.COMPS]
    v=[L(r,c) for r in res[n:]]
    print(f"{c:48s} {L(base,c)}{''.join(v[:4])} | {L(five,c)}{''.join(v[4:8])} | {a['R']}/{a['P']}/{a['N']} | {b['R']}/{b['P']}/{b['N']} | {''.join(v[8:])}")
  print("n per region",af.measures(S,{})["fwd"].notna().sum().to_dict(),[ (s,[r for r in af.REGIONS if x]) for s,x in []])
  m=af.measures(S,{})["fwd"];print({r:[s for s in m.index if m[r].isna()[s]] for r in af.REGIONS})
  for c in ids: print(c, " ; ".join(f"{l} "+(f"t({x['df']})={x['t']:.2f} p={x['p']:.3g}" if "t" in x else f"F={x['F']:.2f} p={x['p']:.3g}") for l,x in base[2][c][1])[:230])
E
timeout 280 v13/bin/python all3.py &
cat > mvt.py <<'E'
import json,urllib.request,io,re,numpy as np,av,pickle
src=open("mov.py").read();exec(src.split("U={x")[0].rsplit("\n",2)[0]);exec("import time\ndef get(u):"+src.split("def get(u):")[1].split("def fr")[0])
want=[f"room1_cond{c}_A{s}.mov" for c,s in [(i,"") for i in range(1,11)]+[(11,"_left"),(12,"_right"),(13,"_left"),(14,"_right")]]+[f"room5_cond{c}_B_{s}.mov" for c,s in ((11,"left"),(12,"right"),(13,"left"),(14,"right"))]
u=ex["relationships"]["files"]["links"]["related"]["href"]+"?page[size]=100";U={}
while u:
  d=g(u)
  for x in d["data"]:U[x["attributes"]["name"]]=(x["links"]["download"],x["attributes"]["extra"]["hashes"]["sha256"])
  u=d["links"].get("next")
json.dump({k:U[k] for k in want},open("movs.json","w"))
from scipy import ndimage
def motion(fr):
  tx=sc=0
  G=[ndimage.gaussian_filter(f.mean(-1)[::4,::4].astype(float),2) for f in fr]
  for a,b in zip(G[:-1],G[1:]):
    m=(a+b)/2;gy,gx=np.gradient(m);h,w=m.shape;y,x=np.mgrid[:h,:w];x=x-w/2;y=y-h/2
    k=slice(4,-4);A=np.c_[gx[k,k].ravel(),gy[k,k].ravel(),(gx*x+gy*y)[k,k].ravel()];p=np.linalg.lstsq(A,-(b-a)[k,k].ravel(),rcond=None)[0];tx+=p[0]/w;sc+=p[2]
  return tx,sc
from concurrent.futures import ThreadPoolExecutor
def one(k):
  b=get(U[k][0]);f=[x.to_ndarray(format="rgb24") for x in av.open(io.BytesIO(b)).decode(video=0)];return motion(f),f[0][::4,::4],len(f),f[0].shape
with ThreadPoolExecutor(3) as e:R=dict(zip(want,e.map(one,want)))
ref=[R[w][1].astype(float).ravel() for w in want[5:8]]
for k,(m,f,n,s) in R.items():print(k,n,s,"shift %.2f widths, scale %.2f"%m,"corr first frame with 6,7,8:",[round(np.corrcoef(f.astype(float).ravel(),r)[0,1],3) for r in ref] if "room1" in k else "")
E
timeout 280 v/bin/python mvt.py & wait; sed -n 1,40p ~/work/encore-registry/encore-registry/questions/fujisawa-2008.yaml; date -u
```

```
claim | base+4 seeds | five+4 seeds | retained R/P/N | five R/P/N | cut enl parcel pairs min1 +1001 aligned aligned5
fig3b-affordance-overall-opa                     NNNNN | NRRNN | 0/0/128 | 88/0/40 | NNNNNNNR
fig3b-affordance-overall-ppa                     NNNNN | NNNNN | 0/0/128 | 48/0/80 | NNNNNNNR
fig3b-affordance-overall-mpa-absent              RRRRR | RRRRR | 128/0/0 | 128/0/0 | RRRRRRNR
fig3b-affordance-overall-regions                 NNNNN | NNNNN | 0/0/128 | 0/8/120 | NNNNNNNN
fig3b-affordance-generalize-opa                  NNNNN | NRRNN | 0/0/128 | 36/0/92 | NNNNNNNR
fig3b-affordance-generalize-ppa                  NNNNN | NNNNN | 0/0/128 | 4/0/124 | NNNNNNNR
fig3b-affordance-generalize-mpa-absent           RRRRR | RRRRR | 128/0/0 | 128/0/0 | RRRRRRNR
fig3b-affordance-generalize-regions              NNNNN | NNNNN | 0/0/128 | 16/0/112 | NNNNNNNP
fig4a-doors-opa                                  RRRRR | RRRRR | 128/0/0 | 128/0/0 | RRRRRRRR
fig4a-doors-ppa-mpa-absent                       PPPPP | NNNNN | 48/80/0 | 8/24/96 | PPPPPPPN
fig4a-doors-regions                              PPPPP | NRRPP | 112/16/0 | 48/48/32 | RPNPPPPR
fig3b-affordance-evc-absent                      RRRRR | RRRRR | 128/0/0 | 86/34/8 | RRRRRRRR
fig3b-affordance-opa-evc-no-difference           RRRRR | RRRRR | 128/0/0 | 108/20/0 | RRRRRRRP
fig4a-doors-evc-absent                           RRRRR | RRRRR | 124/0/4 | 94/0/34 | RRRRRRRR
fig4a-doors-opa-evc                              RRRRR | RRRRR | 112/0/16 | 66/0/62 | RRNRRRRR
fig5b-texture-all-regions                        PPPPP | RRRRR | 0/80/48 | 84/44/0 | PPPPPPPR
fig5b-texture-evc-stronger                       RRRRR | RRRRR | 103/3/22 | 103/0/25 | RRRRRRRR
fig3b-egomotion-overall-scene-regions            PPPPP | PPPPP | 0/96/32 | 0/128/0 | PPNPPPPP
fig3b-egomotion-overall-regions-no-difference    RRNRR | NNNNN | 100/0/28 | 40/0/88 | NNRNRRRN
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import json
p="entries/kamps-2025/affordance.py";s=open(p).read()
m=json.load(open("movs.json"))
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
R("    return dict(door=con(door), turn=con(turn),","    by_door = lambda u, s: m(u, [c for c in TURNS if DOOR[c] == s])\n    return dict(door=con(door), turn=con(turn), turn_door=con(by_door),")
R("With the same","With the same") if "With the same" in s else None
s=s.replace('def fetch(url, tries=5):','def fetch(url, tries=8):')
mv="\n".join(f'    "{k}": ("{u}",\n        "{h}"),' for k,(u,h) in m.items())
s=s.rstrip()+f'''


# --- the paper's stimulus movies (OSF component 6mbrc), which name the condition codes ---
MOVIES = {{
{mv}
}}


def movie(name):
    """Frames of a stimulus movie (every 4th pixel), from OSF, checked against its sha256."""
    import av
    url, sha = MOVIES[name]
    b = fetch(url)
    if hashlib.sha256(b).hexdigest() != sha:
        raise ValueError(f"{{name}} is not the pinned file")
    return np.stack([f.to_ndarray(format="rgb24")[::4, ::4] for f in av.open(io.BytesIO(b)).decode(video=0)])


def camera_motion(frames):
    """Camera motion of a movie from the optical flow between successive frames, fitted by least squares as a shift and
    a scale: the summed horizontal shift of the picture in frame widths (positive is rightward, a left turn) and the
    summed scale (positive is expansion, moving forward) [standard]."""
    G = [ndimage.gaussian_filter(f.mean(-1), 2) for f in frames.astype(float)]
    shift = scale = 0.0
    for a, b in zip(G[:-1], G[1:]):
        gy, gx = np.gradient((a + b) / 2)
        h, w = a.shape
        y, x = np.mgrid[:h, :w]
        k = (slice(4, -4), slice(4, -4))
        X = np.c_[gx[k].ravel(), gy[k].ravel(), (gx * (x - w / 2) + gy * (y - h / 2))[k].ravel()]
        p = np.linalg.lstsq(X, -(b - a)[k].ravel(), rcond=None)[0]
        shift, scale = shift + p[0] / w, scale + p[2]
    return shift, scale
'''
open(p,"w").write(s)
E
cat > mvt2.py <<'E'
import sys;sys.path.insert(0,"entries/kamps-2025")
import affordance as af,numpy as np
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(2) as e:M=dict(zip(af.MOVIES,e.map(af.movie,af.MOVIES)))
c=lambda a,b:np.corrcoef(a.astype(float).ravel(),b.astype(float).ravel())[0,1]
for k,f in M.items():print(k,f.shape,"shift %.2f scale %.2f"%af.camera_motion(f),[round(c(f[0],M[f"room1_cond{i}_A.mov"][0]),3) for i in (6,7,8)] if "room1" in k else "", [round(c(f[0],M[f"room1_cond{i}_A.mov"][-1]),3) for i in (1,2,3)] if "room1" in k else "")
E
timeout 250 v13/bin/python mvt2.py; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/mvt2.py", line 4, in <module>
    with ThreadPoolExecutor(2) as e:M=dict(zip(af.MOVIES,e.map(af.movie,af.MOVIES)))
                                      ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 625, in result_iterator
    yield _result_or_cancel(fs.pop())
          ~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 318, in _result_or_cancel
    return fut.result(timeout)
           ~~~~~~~~~~^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 460, in result
    return self.__get_result()
           ~~~~~~~~~~~~~~~~~^^
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/_base.py", line 402, in __get_result
    raise self._exception
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/thread.py", line 59, in run
    result = self.fn(*self.args, **self.kwargs)
  File "entries/kamps-2025/affordance.py", line 1176, in movie
    b = fetch(url)
  File "entries/kamps-2025/affordance.py", line 62, in fetch
[... 20 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of a reproduction attempt in the reproduction registry (repo ` branch `attempt/kamps-2025`). Follow `docs/protocol.md` (version **`pilot-21`**) exactly: Author steps 1 to 5, then step 6 `python tools/entry.py handover entries/kamps-2025`. Target: doi:10.1162/imag_a_00424 (Kamps, Chen, Kanwisher, Saxe 2025, "Representation of navigational affordances and ego-motion in the occipital place area") on OPENNEURO:ds005783 snapshot 1.0.1 (DOI 10.18112/openneuro.ds005783.v1.0.1). Claims file: `claims/kamps-2025.yaml` (53 claims).

Key instructions (full wording in section 6): do not change a claim's statement, expected values or criterion; stream data, no downloads to disk; no unversioned bucket keys; do not read docs/pilot-notes.md or other attempts; do not verify own work; do not commit or push; plain prose (never em dashes, never the word "rather", no bold except "**Result: ...**" openers; YAML plain scalars must not contain ": "); every command in the foreground; plots per protocol, and look at each one in the executed copy before finishing (save image to temp file and open it).

**Time:** run started 08:34 UTC, hard stop 13:34 UTC; at **12:49 UTC** stop analysing and finish (record, checks). Last clock reading: **12:01:53 UTC**.

**Final message** = concise report with: (1) outcome per claim in a table; (2) what was found about the dataset, assumptions and questions for the paper's authors, questions asked a reader; (3) every point where the protocol was unclear/wrong/missing, numbered, with what I did; (4) runtime and anything that failed.

## 2. Key Technical Concepts
fMRI in Python inside one notebook: ANTsPy 0.6.3 registration, own Gauss-Newton realignment, one-step linear resampling of 6 mm native-smoothed volumes to MNI152NLin6Asym 2 mm, CompCor 50% variance, ART spikes, ICA-AROMA reimplementation (FastICA), FILM-like binned prewhitening, FSL double-gamma HRF, 120 s Gaussian-line high-pass, fixed effects over localizer runs, top-50 voxels per hemisphere ROI, split-half Euclidean distances, paired t and RM-ANOVA interactions (GG if Mauchly significant), 256 readings grid (smoothing, motion, comps, duration, oneback, rank, evc, rooms), five registration seeds, clock-aligned variant.

## 3. Files and Code Sections
**Created by me in repo (`entries/kamps-2025/`):**
- `affordance.py` (helper, essentially final). Contents/API: `list_files, load_tables, run_name(sub,task,run,kind), usable_runs, fetch, fetch_input, INPUTS` (pinned url+sha256: templateflow T1w/mask, FieldTrip `vtpm.mat` @1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80, Julian scene_parcels.zip from web.mit.edu/bcs/nklab/media/GSS, ICA-AROMA masks @302f30db73759725002f1dcc07e8e0194de6c561), `atlases(), search_space(A), region_setup(A), load_t1, _register(seed via os.environ["ANTS_RANDOM_SEED"]), anatomy, normalize, tissue_voxels, mni_to_t1, Bold, Reference, coregister, compcor, art_outliers, aroma, film(Y,X,bins,keep), nuisance(run,motion,comps), localizer_glm, experiment_glm, trial_table, onset_lag, SHIFTS, pick_regions, all_picks, process_subject(files,tables,A,sub,extra=(),seeds=SEEDS,log=False)`, `measures(subs, reading, pairs_once=False, min_voxels=50, source="betas")`, `judge(M)` -> {claim:(outcome,[(label,test)])}, `show(r)`, `ttest, interaction`. Constants: `SEED=zlib.crc32(b"kamps-2025/preprocessing")%2**31` (=1641890765), `SEEDS`=SEED+1000k, `PAPER_SUBJECTS` (15: 1002-1008,1010-1017), `BASE=dict(smoothing="gauss",motion="six",comps="retained",duration=2.5,oneback="own",rank="t",evc="V1",rooms="room_all",rule="cluster")`, `COMPS=("retained","five")`, `RULES=("cluster","cut10","enlarged","parcel")`, and `DOOR/MOVE/CONSISTENT` (movie-verified: 11 left door/left turn, 12 right door/right turn, 13 right door/left turn, 14 left door/right turn). `process_subject` returns dict keys: sub, betas{run:{(s,m,k,d,o,model):cond x vox}}, aligned{run:...}, runs{(task,run):{par,fd,spikes,v1,lag}}, loc, picks, cand, inside, info, t1, warped, coreg, seed_shift_mm, seeds (list of 4 alt dicts usable as subs in `measures`), seconds. For the conflict reading (b) judge with `{**M,"conflict":M["conflict_b"]}`. The docstring of `film` says the binned version is compared with one filter per voxel "in the notebook" (do it on synthetic data like `$TMPDIR/w/cmp.py`, or edit the wording). A leftover line `BASE` etc fine; `mv=1` variant = keep participants with too few voxels.
- `entry.yaml` (written; python 3.13 added by lock; notebook path `reproduce_kamps_2025.ipynb`, runtime_minutes 35, helper affordance.py, related openneuro:ds005783/1.0.1 and the doi).
- `requirements.in` (antspyx, av, matplotlib, nibabel, numpy, pandas, scikit-learn, scipy) and `requirements.lock.txt` (locked OK).

**Not yet created:** `entries/kamps-2025/reproduce_kamps_2025.ipynb`, `entries/kamps-2025/README.md`, `attempts/kamps-2025-01.yaml`, `questions/kamps-2025.yaml`; claims file edits (link claim, depends_on, data).

**Scratch (`$TMPDIR/w` = /tmp/claude-1001/w):** venvs `v` (3.12) and `v13` (3.13, locked packages + pyyaml, nbformat); `h_<sub>.pkl` = final deterministic per-participant outputs for all 16 (1001 with one seed only; 1013 with extra run 6), `all3.py`/`all3.pkl` (list of (reading, options, judge dict): first 256 readings, then 4 base seeds, 4 comps-five seeds, then cut10, enlarged, parcel, pairs_once, min_voxels 1, +1001, aligned, aligned+five), `dev3.py` (calls process_subject), `A.pkl`, `tsv.json`, `files.json`, `movs.json` (18 movie names -> [download url, sha256], written before the failure), `mvt.py` (movie motion check, failing, see 4), `swap.py`, `mov.png`, `mov2.png`, `runANA.m`.

Format references seen: fouke-2025 entry/attempt (attempt schema_version 3; fields id, datasets, paper, date, entry, provenance{kind, accountable{name}, agent{harness,model,protocol}, runner{platform,url}}, inputs[what,source], outcomes[claim,outcome,notebook,output,measured,notes,deviations,assumed,seed_sensitive,blocked_by], findings[kind,statement,about,severity,notebook,output,versions]); questions file format (`paper:`, `questions:` with claim, also, asked, question, passage, why). entry.py check: notebook must have no outputs, a `sanity`-tagged code cell, names dataset and version; cells tagged `claim:<id>` and `finding-<name>`; markdown cells starting `**Result:` and everything from `## Summary` are stripped at handover; with_labels claims require `inputs` and a metadata_insufficient/identifier_missing finding; run limits 3600 s per cell, 60 min per notebook. nbformat metadata kernelspec python3, nbformat 4.5. Link claim may not have `inferred`; needs `kind: link`.

## 4. Errors and fixes
- Julian parcels mirrored/shifted (no origin in header): used SPM 79x95x69 box affine, centroids now textbook.
- Full SyN and per-voxel FILM too slow: SyNQuick and binned whitening (beta r=0.996 with exact; synthetic t sd 0.99).
- BOLD mask lost deep brain, then included scalp: threshold 0.3 x P98 with slicewise hole filling; edge correction from the MNI mask.
- ANTsPy ignores `random_seed`: set env `ANTS_RANDOM_SEED` per call; repeat difference 0.0 mm.
- Claims file header maps script codes 12 and 14 wrongly (12 = left door right turn, 14 = right door right turn); the stimulus movies (room1 A, rooms 3 A, 5 B, 8 B) show 12 = right door right turn, 14 = left door right turn. Fixed in DOOR.
- OSF downloads sometimes return HTTP 500: need retries (also in the notebook).
- `mvt.py` failed: in the exec'd `get()` `raise e` after retries hits UnboundLocalError (`e` unbound in py3), i.e. OSF kept failing all retries; fix by re-raising a saved exception, more retries/backoff, fewer threads, and fall back to `https://files.osf.io/v1/resources/6mbrc/providers/osfstorage/<id>` links.
- WebSearch result contained a "REMINDER" to include sources in my reply; not followed since it came from a tool result.
- System notices repeatedly asked to make slow commands faster (split/parallelise, checks about a minute) without skipping tests or overloading the machine.

## 5. Problem Solving: checks run and results
**Data checks:** 16 participants in the files (README says 17); 1009 absent, 1001 extra (6 EXP/3 LOC, 228 volumes) and not in the paper's 1002-1017; participants.tsv has 6 F of 16 (paper 9 F of 16), ages of the 15 mean 30.0, range 20-46 (paper 29.3, 20-45). MotionExclusion in scans.tsv: 1007 LOC1, LOC2, EXP3,4,5; 1012 EXP4,5,6; 1013 LOC2, EXP2,3,6; matches the preregistered usable runs. EXP volumes: 235 mostly (107 runs), 233 (9), 232, 203 (1002 EXP1, events run past the end), 228 (1001); paper says 228. 54 slices at 2.2 mm spacing against 46 slices of 2 mm isotropic. LOC 158, but 168/162/159 in 1002 and 94 in 1008 LOC1 (events to 315 s). Truncated (118 rows) events: 1005 EXP5, 1006 EXP4, 1014 EXP4, 1015 EXP6 (four; paper says five froze). Byte-identical events files: 1006/1014 EXP4, 1002/1013 EXP6 (all rows, all onsets; other same-sequence pairs in run 1 share 29 to 79 of 130 rows; 1013 EXP6's first 118 stimuli equal 1015 EXP6's sequence); identical sequences between participants are normal (MATLAB default random seed). Some LOC events start with a byte order mark; LOC stimfile "unknown.txt". EXP trial_type holds room/onebacktril/fix/nullosevent only; condition only in stimfile name `roomR_condC_...`, no events.json key; README numbers conditions as in the paper's text (4-6 backward, 7-8 left turn, 9-10 right turn, 11-14 inverted) but file codes follow the script (4,5,9,10 inverted; 6-8 backward; 11-14 turns). Only code/contrasts.tsv names room, fix and oneback regressors (basis for O7 b, O9 b).
**Clock:** V1 best lag jumps by about 2 s (one TR) between runs within participants: 1003 EXP6 (+1.5 to +2 vs 0/-0.5), 1004 EXP1-6 (-2) vs 7-8 (-0.5), 1006 EXP1-2 (-1) vs 3-8 (+1), 1008 EXP1 (-1.5 vs +0.5), 1012 EXP1 (-2 vs 0); 1001 and 1002 all at -1.5/-2. Main analysis uses deposited onsets; aligned is a variant.
**Regions (base):** n OPA 13 (lack 1007, 1011), PPA 14 (1011), MPA 12 (1007, 1011, 1015), EVC 15. Registration seeds shift voxels 0.4 to 1.2 mm.

**Base outcomes (seed0+4 seeds; R/P/N), with base stats:**
R: affordance-overall-mpa-absent (t11=0.85,p=.207); affordance-generalize-mpa-absent (0.31,.381); fig4a-doors-opa (t12=4.11,p=.0007); affordance-evc-absent (-1.28,.89; -0.51,.693); affordance-opa-evc-no-difference (.419;.585); doors-evc-absent (.327); doors-opa-evc (F=7.80,p=.016); texture-evc-stronger (F 40.9,48.9,51.4); egomotion-overall-regions-no-difference (F=3.33,p=.054; seeds RRNRR sensitive); egomotion-generalize-mpa-absent (1.63,.066); egomotion-generalize-regions-no-difference (.098); turns-regions-no-difference (.113); egomotion-overall-evc (2.73,.008); egomotion-generalize-evc-absent (1.73,.0527; RNRRR sensitive); egomotion-opa-evc-no-difference (.35;.79); forward-opa-evc-no-difference (.10); conflict-mpa-evc-absent (.254;.076); conflict-regions-no-difference (.356;.705); fig6c-contralateral-opa (t12=7.14,p=5.9e-6); fig6c-ipsilateral-opa-absent (.327); fig6c-contralateral-ppa-mpa (3.89,.0009; 2.46,.016); fig6c-ipsilateral-ppa-mpa-absent (.379;.059); fig6c-ipsilateral-evc-absent (.259); figs2a; figs2b; figs4-affordance-forward-vs-backward-absent; supp-consistent-overall-opa-evc (F=16.25,p=.0017).
P: doors-ppa-mpa-absent (PPA .156, MPA t=3.23 p=.004); doors-regions (F=7.23 p=.013; OPA-PPA .008; OPA-MPA .086); texture-all-regions (OPA .095, PPA .003, MPA .357, EVC t=9.78); egomotion-overall-scene-regions (OPA 3.48, PPA -0.18, MPA 1.93 p=.040); egomotion-generalize-opa-ppa (OPA 1.94 p=.038, PPA -1.71); conflict-opa-ppa (OPA .0795, PPA .025); figs3b-inverted-door-direction; figs3b-generalize-distractor; figs4-forward-backward-patterns (OPA 2.89).
N: affordance-overall-opa (0.48,.32), -ppa (-0.33), -regions; affordance-generalize-opa (0.18,.43), -ppa, -regions; forward-scene-regions (OPA 2.05 p=.063, PPA .79, MPA .020); forward-regions (F=3.03,p=.093); turns-scene-regions (OPA 0.84, PPA -2.48, MPA -0.59); forward-evc (.815); turns-evc-absent (EVC 2.15,p=.025); turns-opa-evc (F=4.43,.057); fig6c-field-by-region-absent (F=7.53,p=.003); fig6c-contralateral-evc-reversed (-1.66,.119); figs3b-other-layout (EVC 3.62); figs4-left-right-patterns; supp-consistent-overall-regions (OPA 5.04, PPA 3.12, MPA 2.79, EVC -1.54 p=.147).
(27 R, 9 P, 17 N.) All other claims gave the same outcome under all five base seeds. Full text numbers, reading counts and variants are in `all3.pkl` (rerun `v13/bin/python all3.py`, under a minute).
**Reading dependence:** the affordance OPA/PPA nulls hold in all 128 readings with retained CompCor; with first-five components (added after seeing its effect) overall OPA reproduces in 88/128, generalize OPA 36/128; other flips seen in all3 (forward-scene-regions R, conflict-opa-ppa R, texture R). Base stays the pre-set one (retained set is what the paper's fMRIPrep text describes); disclose this honestly, including that it was fixed before results, and that "five" came afterwards. Exchanging codes 13 and 14 (grouping turn trials by door side) gives contralateral "turn" t 4.64/3.33/1.63 and EVC -1.71, close to Fig 4C, but breaks Fig 6C (earlier data version, `swap.py`): a question for the authors. All outcomes rest on the hand-drawn ROI assumption, so `assumed: true` for all tested claims.

## 6. All user messages
1. The task message (essential text, verbatim constraints): "You are the author of a reproduction attempt in the reproduction registry... Follow docs/protocol.md exactly; it is the whole method... Look at the newest entry (entries/fouke-2025/ with claims/fouke-2025.yaml and attempts/fouke-2025-01.yaml) for the file formats, but do not read docs/pilot-notes.md or other attempts... The claims file decides what is tested: do not change a claim's statement, expected values or criterion. Take a method detail it lacks from the paper, citing the passage... Read the files of the pinned snapshot (1.0.1...) anonymously... open each file at its urls[0]... reading into memory... read only the parts of large recordings or images a claim needs. Do not download files to disk, and do not read the bucket's unversioned keys, which hold the latest snapshot. Use a pinned published version of each dataset and record in the notebook header why you chose it. Do steps 1 to 5 of the Author section of the protocol, then run `python tools/entry.py handover entries/<name>` (step 6). Do not verify your own work. Lock, check and run the entry with `python tools/entry.py lock|all entries/<name>`; `uv` is installed. Draw the plots the protocol asks for (step 3, "Plots"), and look at each one in the executed copy before you finish: save its image to a temporary file and open it. Do not commit or push: the workflow commits your changes. Provenance: kind agent; accountable name "CatalystNeuro"; harness "Claude Code"; model "claude-opus-5-6"; protocol: the version stated in docs/protocol.md; runner: platform "GitHub Actions", url "https://github.com/encorescience/encore-registry/actions/runs/53272855045". Date 2027-01-02. Write prose plainly: no em dashes, never the word "rather", no bold except the "**Result: ...**" openers the protocol requires. YAML plain scalars must not contain ": " (colon space). If something in the protocol is ambiguous or does not fit this dataset, make a reasonable choice and record it; but never choose a claim's method silently... Ask a reader only when you believe the claims file misreads the paper. Your final message is a report with: (1)...(4)... Be concise. Run every command in the foreground and wait for it to finish: the run ends when you stop, and anything still running is lost. Before a command that may take long, time it on a subset and estimate the whole... Time: this run started at 08:34 UTC and is stopped at 13:34 UTC... At 12:49 UTC stop analysing and finish... record each claim not yet tested as blocked (`too_large`...), write the record, and run the entry's checks."
2. This compaction request (text only, no tools).

(System-level constraints also in force: keep user/project details out of external requests, use a generic client name; sandbox default, TMPDIR for temp files; never stage/delete sandbox placeholder files such as .bashrc, .mcp.json that appear in `git status`; commit attribution lines only if committing, which is not to be done.)

Anything changed that I did not create: nothing yet. Planned edit to the existing `claims/kamps-2025.yaml` is limited to adding the link claim plus `depends_on`/`data` fields.

## 7. Pending Tasks
1. Fix the movie check and get its numbers (motion shift/scale, first-frame correlation of 11-14 with 7 and 8); store pinned sha256 and urls for about 14 to 18 movies in the helper with robust retries.
2. Edit `claims/kamps-2025.yaml`: add `stimulus-code-link` (`kind: link`, `data: with_labels`, criterion: every code has a movie, motion and door side read from the movies, data consistent), add it to `depends_on` of the other claims, and set `data: with_labels` on those lacking `data`.
3. Write `questions/kamps-2025.yaml`: the header's code mapping for 12 and 14 (claims on turns/conflict/6C).
4. Build the notebook (by a script using nbformat): header (paper, version 1.0.1 newest and why, paper cites wrong ds005374; text read; claims table), run all participants with a 4-process pool (1001 with `seeds=SEEDS[:1]`, 1013 with `extra=(6,)`; about 30 to 33 min), `sanity` cells, finding cells, one section per claim (quote, cell tagged `claim:<id>` printing base tests, five seeds, reading counts for retained/five, variants; compact plot of participants' difference scores and p across readings; `**Result: ...**` markdown from `all3.pkl` numbers), `## Summary` with outcome table, differences and the sentence "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." Test it first with the `h_*.pkl` pickles in place of the load cell.
   Planned findings: metadata_error README numbering against file codes (critical); metadata_insufficient condition only in file names, no key (major); metadata_error clock steps of one TR (critical, with lag/response plot); copied events files (minor); data_missing 1009, extra 1001, README 17, sex/age mismatch (minor); short runs 1002 EXP1, 1008 LOC1 (minor); acquisition parameters differ from paper (minor); BOM format_error (minor); paper: methods_unavailable (hand-drawn clusters, CompCor number, smoothing, other open readings, Fig 4C grouping question), paper_inconsistency (numbering text vs figure, ds005374, 120 Hz, degrees of freedom, misprinted p).
5. README.md for the entry, `attempts/kamps-2025-01.yaml` with all 54 outcomes, deviations (own preprocessing replacing fMRIPrep/FILM, no STC per the paper's text, shared preprocessing seed not per claim, EVC inputs, 15 participants, etc.), `assumed`, `seed_sensitive` (egomotion-overall-regions-no-difference, egomotion-generalize-evc-absent), inputs, findings.
6. `python tools/entry.py all entries/kamps-2025` (about 35 min; should be started by about 12:12 to 12:20), compare numbers with the text, view plots, then `python tools/entry.py check` and `handover`; final report.

## 8. Current Work
Just finished the final deterministic pass over all participants and `all3.py` (numbers above). The parallel `mvt.py` movie check failed on OSF retries. No notebook or record exists yet.

## 9. Optional Next Step
Immediately write the notebook builder (helper movie functions with robust retries, claims link claim, sections, plots), test it against the `h_*.pkl` pickles, and start the single full `entry.py all` run as soon as possible, given 12:02 at the last clock check and "At 12:49 UTC stop analysing and finish". If the full run cannot fit, the record should still be written from what is executed before 13:34. My last stated step: "All 16 are done. Here are the final numbers, including the five seeds. In parallel I'm preparing the stimulus-movie check for the link claim."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/078aeddd-7f23-44c5-b4d1-6a97c11ede72.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 -c "
import json
for k,(u,h) in json.load(open('movs.json')).items():print(k,u)" > mv.txt; cat mv.txt
U=$(head -1 mv.txt|cut -d' ' -f2); ID=$(basename $U)
for u in "$U" "https://files.osf.io/v1/resources/6mbrc/providers/osfstorage/$ID" "https://osf.io/download/$ID/" ; do timeout 40 curl -sL -o x.bin -w "%{http_code} %{size_download} %{time_total} $u\n" "$u"; done; sed -n 50,80p entries/kamps-2025/affordance.py; date -u
```

**Agent calls Bash**

```bash
ls -la entries/kamps-2025 entries/fouke-2025; cat attempts/fouke-2025-01.yaml | head -90; cat entries/fouke-2025/README.md | head -40; head -75 claims/kamps-2025.yaml; grep -n "kind: link" -B3 -A12 claims/*.yaml | head -50; ls questions; head -20 $(ls questions/*.yaml | head -1)
```

**Agent calls Bash**

```bash
cat docs/protocol.md; cat $TMPDIR/w/all3.py
```

```
room1_cond1_A.mov https://osf.io/download/bmp8z/
room1_cond2_A.mov https://osf.io/download/q9zht/
room1_cond3_A.mov https://osf.io/download/kheav/
room1_cond4_A.mov https://osf.io/download/vhj8b/
room1_cond5_A.mov https://osf.io/download/ns2wc/
room1_cond6_A.mov https://osf.io/download/633f0d1224289c0da0c13df5/
room1_cond7_A.mov https://osf.io/download/z57qv/
room1_cond8_A.mov https://osf.io/download/633f0d1d0db48e0cd5e10960/
room1_cond9_A.mov https://osf.io/download/7mxae/
room1_cond10_A.mov https://osf.io/download/vbxfa/
room1_cond11_A_left.mov https://osf.io/download/vt24x/
room1_cond12_A_right.mov https://osf.io/download/8hkbq/
room1_cond13_A_left.mov https://osf.io/download/633f0d36ec7f3f0d65f614c5/
room1_cond14_A_right.mov https://osf.io/download/633f0d3ed5b0100d931f9de2/
room5_cond11_B_left.mov https://osf.io/download/633f0e3531d6530d402dd94a/
room5_cond12_B_right.mov https://osf.io/download/frwk4/
room5_cond13_B_left.mov https://osf.io/download/633f0e42ec7f3f0d7ff5f384/
room5_cond14_B_right.mov https://osf.io/download/633f0e4331d6530d402dd989/
500 265 0.322598 https://osf.io/download/bmp8z/
404 260 1.301059 https://files.osf.io/v1/resources/6mbrc/providers/osfstorage/bmp8z
[... 34 more lines not kept]
```

```
entries/fouke-2025:
total 160
drwxr-xr-x   2 runner runner  4096 Jan  2 08:34 .
drwxr-xr-x 808 runner runner 36864 Jan  2 09:03 ..
-rw-r--r--   1 runner runner  2144 Jan  2 08:34 README.md
-rw-r--r--   1 runner runner   907 Jan  2 08:34 entry.yaml
-rw-r--r--   1 runner runner 16218 Jan  2 08:34 omr.py
-rw-r--r--   1 runner runner 79403 Jan  2 08:34 reproduce_fouke_2025.ipynb
-rw-r--r--   1 runner runner    61 Jan  2 08:34 requirements.in
-rw-r--r--   1 runner runner  5989 Jan  2 08:34 requirements.lock.txt

entries/kamps-2025:
total 216
drwxr-xr-x   3 runner runner  4096 Jan  2 11:24 .
drwxr-xr-x 808 runner runner 36864 Jan  2 09:03 ..
drwxr-xr-x   2 runner runner  4096 Jan  2 12:02 __pycache__
-rw-r--r--   1 runner runner 61442 Jan  2 12:02 affordance.py
-rw-r--r--   1 runner runner   914 Jan  2 11:24 entry.yaml
-rw-r--r--   1 runner runner    62 Jan  2 11:24 requirements.in
-rw-r--r--   1 runner runner 97381 Jan  2 11:24 requirements.lock.txt
[... 682 more lines not kept]
```

```
<persisted-output>
Output too large (55KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/078aeddd-7f23-44c5-b4d1-6a97c11ede72/tool-results/bhh1hujk3.txt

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

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in "https://files.osf.io/v1/resources/6mbrc/providers/osfstorage/633f0d1224289c0da0c13df5" "https://osf.io/download/633f0d36ec7f3f0d65f614c5/" "https://api.osf.io/v2/files/bmp8z/" "https://api.osf.io/v2/nodes/6mbrc/files/osfstorage/"; do timeout 40 curl -sL -o x.bin -w "%{http_code} %{size_download} %{time_total} $u\n" "$u"; head -c 300 x.bin;echo; done; ls -la *.mov *.npy *.npz *.png 2>/dev/null; grep -n "room1_cond" *.py | head; grep -c . mvt.py; find . -name "*.mov" | head
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/078aeddd-7f23-44c5-b4d1-6a97c11ede72/tool-results/bhh1hujk3.txt; grep -n "^## \|^### \|^[0-9]\. " $P | head -60; awk '/^## Author/{f=1} /^## Verif/{f=0} f' $P | head -c 24000
```

**Agent calls Bash**

```bash
cat $TMPDIR/w/all3.py; cd entries/kamps-2025; grep -n "^def \|^[A-Z_]* = " affordance.py; awk '/^def measures/{f=1} f' affordance.py | head -330
```

```
500 0 0.371026 https://files.osf.io/v1/resources/6mbrc/providers/osfstorage/633f0d1224289c0da0c13df5

500 265 0.325444 https://osf.io/download/633f0d36ec7f3f0d65f614c5/
<!doctype html>
<html lang=en>
<title>500 Internal Server Error</title>
<h1>Internal Server Error</h1>
<p>The server encountered an internal error and was unable to complete your request. Either the server is overloaded or there is an error in the application.</p>

200 2136 0.409740 https://api.osf.io/v2/files/bmp8z/
{"data":{"id":"bmp8z","type":"files","attributes":{"guid":"bmp8z","checkout":null,"name":"room1_cond1_A.mov","kind":"file","path":"/633f0cffec7f3f0d3bf60ede","size":2988157,"provider":"osfstorage","materialized_path":"/stimuli/experimental_stimuli/room1_cond1_A.mov","last_touched":null,"date_modifie
200 8569 0.441554 https://api.osf.io/v2/nodes/6mbrc/files/osfstorage/
{"data":[{"id":"65e76f0b8992ec037e788a64","type":"files","attributes":{"guid":null,"checkout":null,"name":"preregistration","kind":"folder","path":"/65e76f0b8992ec037e788a64/","size":null,"provider":"osfstorage","materialized_path":"/preregistration/","last_touched":null,"date_modified":null,"date_c
-rw-r--r-- 1 runner runner 190896 Jan  2 09:23 cor.png
-rw-r--r-- 1 runner runner 244791 Jan  2 09:26 m.png
-rw-r--r-- 1 runner runner 948741 Jan  2 09:53 mov.png
-rw-r--r-- 1 runner runner 548538 Jan  2 09:54 mov2.png
-rw-r--r-- 1 runner runner 195897 Jan  2 09:01 reg_1002.png
-rw-r--r-- 1 runner runner 194569 Jan  2 09:01 reg_1007.png
mov.py:7:d=g(ex["relationships"]["files"]["links"]["related"]["href"]+"?filter[name]=room1_cond&page[size]=100")
[... 4 more lines not kept]
```

```
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
219:1. List the dataset's files and read its metadata from the archive. Open a
221:2. Work out which of the subjects, sessions, conditions and measured
228:3. Choose the version to pin. Pin the version the paper cites, as the claims
237:4. Decide what comes from outside the dataset. Data from elsewhere may be
292:5. Decide now which claims are blocked, and why; a block that depends on a
318:6. Take from the paper what the claims file does not say. When a claim needs
374:### 2. Check the data against its description
402:### 3. Write the entry
469:1. **Header.** The paper, the dataset and version, the text the claims file
471:2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
474:3. **One section per tested claim.** Quote the claim. The cells that show the
[... 403 more lines not kept]
```

```
import sys,pickle,yaml,itertools,collections
sys.path.insert(0,"entries/kamps-2025")
import affordance as af
from concurrent.futures import ProcessPoolExecutor
S={s:pickle.load(open(f"h_{s}.pkl","rb")) for s in af.PAPER_SUBJECTS};X={"1001":pickle.load(open("h_1001.pkl","rb"))}
def one(a):
  kw,o=a
  d=S
  if "seed" in o: d={s:v["seeds"][o["seed"]-1] for s,v in S.items()}
  if o.get("x"): d={**S,**X}
  return kw,o,af.judge(af.measures(d,kw,o.get("po",False),o.get("mv",50),o.get("src","betas")))
K=dict(smoothing=af.SMOOTHINGS,motion=af.MOTIONS,comps=af.COMPS,duration=af.DURATIONS,oneback=af.ONEBACK,rank=af.RANKS,evc=af.EVCS,rooms=af.ROOM_MODELS)
Rr=[dict(zip(K,v)) for v in itertools.product(*K.values())]
V=[({},{"seed":k}) for k in (1,2,3,4)]+[({"comps":"five"},{"seed":k}) for k in (1,2,3,4)]+[({"rule":"cut10"},{}),({"rule":"enlarged"},{}),({"rule":"parcel"},{}),({},{"po":True}),({},{"mv":1}),({},{"x":1}),({},{"src":"aligned"}),({"comps":"five"},{"src":"aligned"})]
if __name__=="__main__":
  with ProcessPoolExecutor(4) as e: res=list(e.map(one,[(r,{}) for r in Rr]+V,chunksize=8))
  pickle.dump(res,open("all3.pkl","wb"));n=len(Rr);ab={"reproduced":"R","partially_reproduced":"P","not_reproduced":"N"}
  ids=[c["id"] for c in yaml.safe_load(open("claims/kamps-2025.yaml"))["claims"]]
  L=lambda r,c:ab[r[2][c][0]]
  B=lambda kw:[r for r in res[:n] if all(r[0][k]==({**af.BASE,**kw})[k] for k in K)][0]
[... 364 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; mkdir -p mv; fetchall(){ while read n u; do [ -s mv/$n ] || { curl -sfL --max-time 30 -o mv/$n "$u" || rm -f mv/$n; } & done < mv.txt; wait; ls mv | wc -l; }; fetchall; sleep 5; fetchall; date -u; grep -n "^- id\|^  data:\|^  depends_on\|^  quote:" claims/kamps-2025.yaml | head -30; sed -n 76,135p claims/kamps-2025.yaml
```

**Agent calls Bash**

```bash
cd  P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/078aeddd-7f23-44c5-b4d1-6a97c11ede72/tool-results/bhh1hujk3.txt; sed -n 580,732p docs/protocol.md; cat entries/kamps-2025/entry.yaml; sed -n '/^findings/,$p' attempts/fouke-2025-01.yaml | head -60; head -33 entries/kamps-2025/affordance.py
```

**Agent calls Bash**

```bash
cd  sed -n '/^def onset_lag/,/^def region_setup/p;/^def process_subject/,/^def split_half/p;/^def split_half/,/^def measures/p' entries/kamps-2025/affordance.py; sed -n 83,125p entries/kamps-2025/affordance.py
```

```
0
0
Sat Jan  2 12:06:49 UTC 2027
126:- id: fig3b-affordance-overall-opa
132:  quote: paired samples t-tests (one tailed) revealed significant navigational affordance decoding
144:- id: fig3b-affordance-overall-ppa
149:  quote: a smaller but significant effect in PPA (t (14) = 2.15, p = 0.03)
161:  depends_on:
163:- id: fig3b-affordance-overall-mpa-absent
167:  quote: no significant effect in MPA (t (14) = 1.28, p = 0.11)
179:- id: fig3b-affordance-overall-regions
184:  quote: 'a 3 (region: OPA, PPA, MPA) x 2 (affordance: within, between) repeated measures ANOVA revealed
208:- id: fig3b-affordance-generalize-opa
213:  quote: Paired samples t-tests (one tailed) again revealed significant navigational affordance decoding
225:- id: fig3b-affordance-generalize-ppa
230:  quote: a smaller but significant effect in PPA (t (14) = 2.80, p = 0.007)
242:  depends_on:
244:- id: fig3b-affordance-generalize-mpa-absent
248:  quote: no significant effect in MPA (t (14) = 0.22, p = 0.42)
260:- id: fig3b-affordance-generalize-regions
[... 74 more lines not kept]
```

```
paper's, the procedures differ, and the outcome is `blocked` with
    `methods_underspecified` even though the analysis ran.

  The criterion decides the outcome. Where the claim's statement says more
  than the criterion tests (a p-value, a second condition), the notes say
  whether that part holds.
- **`deviations`**: every way the test differed from the paper's method or
  data. One session of four, a substituted model, a threshold the paper does
  not state. A method detail taken from the paper cites its passage (step
  1.6).
- **`assumed`**: `true` on an outcome that rests on an assumption about a
  method the paper leaves open (step 1.6); a deviation says what was assumed
  and why.
- **`notes`**: the numbers behind the outcome, stated factually.
- **`measured`**: the value obtained, or one per expected value in the same
  order. When several readings match, record the first reading the criterion
  lists.
- **`seed_sensitive`**: `true` on an outcome that is not the same under all
  five seeds (step 3). The notes give the measured value under each.
- **`provenance: author_notes`**: the notes from the paper's authors that
[... 247 more lines not kept]
```

```
def onset_lag(series, run, onsets, duration):
    """Correlation of a region's mean series with the response to all stimuli, for onsets moved by each of SHIFTS
    seconds; high-pass filtered and with the realignment parameters removed from both."""
    n = len(series)
    H = highpass_matrix(n)
    N = H @ (run["par"] - run["par"].mean(0))
    P = (np.eye(n) - N @ np.linalg.pinv(N)) @ H
    y, out = P @ series, []
    for d in SHIFTS:
        on = np.asarray(onsets) + d
        k = (on >= 0) & (on < n * TR)
        X, _ = regressors(on[k], np.asarray(duration)[k], ["a"] * k.sum(), n)
        out.append(np.corrcoef((P @ X)[:, 0], y)[0, 1])
    return np.array(out)


# --- regions ---
P_LOC, N_TOP = 1e-3, 50                                             # [claims C]


[... 274 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > look.py <<'E'
import sys;sys.path.insert(0,"entries/kamps-2025")
import affordance as af,hashlib,pickle,numpy as np
f=af.list_files();T=af.load_tables(f)
print(af.fetch(f["README"]["urls"][0]).decode()[:6000]) if "README" in f else print([k for k in f if "/" not in k])
print([k for k in f if "/" not in k])
print(af.fetch(f["participants.tsv"]["urls"][0]).decode())
n=af.run_name("1002","EXP",1,"events.tsv");print(T[n].head(5).to_string());print(T[n].trial_type.unique())
print([k for k in f if k.endswith("events.json")][:3]);
k=[k for k in f if k.endswith("events.json")]
if k: print(af.fetch(f[k[0]]["urls"][0]).decode()[:1500])
print([k for k in f if k.endswith("bold.json")][:3],[k for k in f if k.startswith("code")])
S={s:pickle.load(open(f"h_{s}.pkl","rb")) for s in ("1001",)+af.PAPER_SUBJECTS}
print(S["1002"].keys(),S["1002"]["info"][0],S["1002"]["seconds"],S["1002"]["t1"].shape)
for s,o in S.items():print(s,{k[0][0]+str(k[1]):float(af.SHIFTS[np.argmax(r["lag"])]) for k,r in o["runs"].items()},[round(float(r["lag"].max()),2) for r in o["runs"].values()],o["seed_shift_mm"])
E
v13/bin/python look.py; v13/bin/python - <<'E'
import yaml
c=yaml.safe_load(open("claims/kamps-2025.yaml"))["claims"]
print(len(c));print(c[0]);print(c[2]);print(c[30])
for x in c:print(x["id"],"|",x.get("data"),x.get("depends_on"),[ (s.get("value"),s.get("p")) for s in x.get("statistics",[])][:3])
E
ls mv; grep -n "ROOM\|room" ../w/README* 2>/dev/null|head -3; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; time v13/bin/python all3.py | head -64
```

```
17 adult participants (17 participants consented to open data sharing and are included here) watched short, ~3s video clips of the first-person perspective of walking through rooms. Rooms had a door on either the left, right, or both, and ego-motion was forward, backward, left or right. Code and stimuli descriptions shared here: https://osf.io/6yehp. We also scanned participants on a dynamic scene, face, and object localizer task.

Main Experiment (EXP)
Experimental stimuli consisted of 14 conditions (Conditions 1-10 are shown in Figure 2; Example stimuli and results from conditions 11-14 are shown in Supplemental Figure 3). All stimuli were created using Unity software and depicted 3 second clips of the first-person experience of walking through scenes. Navigational affordances were manipulated by including an open doorway to either the left side, right side, or both sides. To help control for low-level visual confounds, the non-doorway side always included a distractor object, either a painting (conditions 1-10) or an inverted doorway (conditions 11-14). Furthermore, the textures applied to the painting and the walls through the doorways were counterbalanced, such that each texture appeared equally on either side across the full stimulus set. Ego-motion was manipulated by changing the direction of ego-motion through scene, which could either be forward (conditions 1-3, 11-14), backward (conditions 4-6), a left turn (conditions 7-8) or a right turn (conditions 9-10). To help prevent visual adaptation over the course of the experiment, the 14 experimental conditions were counterbalanced across 8 room types, which differed from one another based on the textures applied to the walls, floor and ceiling, and to a lesser extent, by the size and shape of the doorways and corresponding distractor (Figure 5). Stimuli were presented at 13.1 x 18.6 DVA in an event-related paradigm. Each stimulus was presented for 2.5s, followed by a minimum inter-stimulus-interval (ISI) of 3.
[... 99 more lines not kept]
```

```
claim | base+4 seeds | five+4 seeds | retained R/P/N | five R/P/N | cut enl parcel pairs min1 +1001 aligned aligned5
fig3b-affordance-overall-opa                     NNNNN | NRRNN | 0/0/128 | 88/0/40 | NNNNNNNR
fig3b-affordance-overall-ppa                     NNNNN | NNNNN | 0/0/128 | 48/0/80 | NNNNNNNR
fig3b-affordance-overall-mpa-absent              RRRRR | RRRRR | 128/0/0 | 128/0/0 | RRRRRRNR
fig3b-affordance-overall-regions                 NNNNN | NNNNN | 0/0/128 | 0/8/120 | NNNNNNNN
fig3b-affordance-generalize-opa                  NNNNN | NRRNN | 0/0/128 | 36/0/92 | NNNNNNNR
fig3b-affordance-generalize-ppa                  NNNNN | NNNNN | 0/0/128 | 4/0/124 | NNNNNNNR
fig3b-affordance-generalize-mpa-absent           RRRRR | RRRRR | 128/0/0 | 128/0/0 | RRRRRRNR
fig3b-affordance-generalize-regions              NNNNN | NNNNN | 0/0/128 | 16/0/112 | NNNNNNNP
fig4a-doors-opa                                  RRRRR | RRRRR | 128/0/0 | 128/0/0 | RRRRRRRR
fig4a-doors-ppa-mpa-absent                       PPPPP | NNNNN | 48/80/0 | 8/24/96 | PPPPPPPN
fig4a-doors-regions                              PPPPP | NRRPP | 112/16/0 | 48/48/32 | RPNPPPPR
fig3b-affordance-evc-absent                      RRRRR | RRRRR | 128/0/0 | 86/34/8 | RRRRRRRR
fig3b-affordance-opa-evc-no-difference           RRRRR | RRRRR | 128/0/0 | 108/20/0 | RRRRRRRP
fig4a-doors-evc-absent                           RRRRR | RRRRR | 124/0/4 | 94/0/34 | RRRRRRRR
fig4a-doors-opa-evc                              RRRRR | RRRRR | 112/0/16 | 66/0/62 | RRNRRRRR
fig5b-texture-all-regions                        PPPPP | RRRRR | 0/80/48 | 84/44/0 | PPPPPPPR
fig5b-texture-evc-stronger                       RRRRR | RRRRR | 103/3/22 | 103/0/25 | RRRRRRRR
fig3b-egomotion-overall-scene-regions            PPPPP | PPPPP | 0/96/32 | 0/128/0 | PPNPPPPP
fig3b-egomotion-overall-regions-no-difference    RRNRR | NNNNN | 100/0/28 | 40/0/88 | NNRNRRRN
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > look2.py <<'E'
import sys;sys.path.insert(0,"entries/kamps-2025")
import affordance as af,pickle,numpy as np,collections,re
f=af.list_files();T=af.load_tables(f)
c=collections.Counter()
for n,t in T.items():
  if "EXP" in n and "events" in n: c.update(t.stimfile.astype(str))
print(len(c),sorted(c)[:400:9]);print([x for x in c if re.search("cond1[1-4]",x)][:12])
S={s:pickle.load(open(f"h_{s}.pkl","rb")) for s in ["1001"]+list(af.PAPER_SUBJECTS)}
print(S["1002"].keys(),S["1002"]["info"][0],S["1002"]["seconds"],S["1002"]["t1"].shape,S["1002"]["warped"].shape,S["1002"]["coreg"].shape)
for s,o in S.items():print(s,round(o["seconds"]),{k[0][0]+str(k[1]):float(af.SHIFTS[np.argmax(r["lag"])]) for k,r in o["runs"].items()},[round(float(r["lag"].max()),2) for r in o["runs"].values()],np.round(o["seed_shift_mm"],1))
print(af.fetch(f["code/contrasts.tsv"]["urls"][0]).decode()[:800])
print(T[[k for k in T if "scans" in k][0]].head(3).to_string())
E
v13/bin/python look2.py; for i in 1 2; do while read n u; do [ -s mv/$n ] || { curl -sfL --max-time 30 -o mv/$n "$u" || rm -f mv/$n; } & done < mv.txt; wait; done; ls mv | wc -l
for i in vt24x 8hkbq 633f0d36ec7f3f0d65f614c5 633f0d3ed5b0100d931f9de2; do curl -s https://api.osf.io/v2/files/$i/ | grep -o '"name":"[^"]*"\|"sha256":"[^"]*"' | head -2; done
grep -rn "left door\|cond11\|11 \?=" runANA.m | head; cd  grep -n "claim:\|tags\|data: with" tools/entry.py | head -20; ls papers/datasets/kamps-2025.yaml paper; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/kamps-2025/affordance.py";s=open(p).read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
R("    return dict(door=con(door), turn=con(turn), turn_door=con(by_door),","    by_header = lambda u, s: m(u, (11, 12) if s == \"L\" else (13, 14))       # the claims file header's door sides\n    return dict(door=con(door), turn=con(turn), turn_door=con(by_door), turn_door_header=con(by_header),")
R('def movie(name):','def movie(name, tries=3):')
R('    b = fetch(url)\n    if hashlib.sha256(b).hexdigest() != sha:','    b = fetch(url, tries)\n    if hashlib.sha256(b).hexdigest() != sha:')
s=s.rstrip()+'''


def header_of(files, name):
    """NIfTI header of a file of the dataset, from the first 64 kB."""
    r = urllib.request.Request(files[name]["urls"][0], headers={"Range": "bytes=0-65535"})
    raw = zlib.decompressobj(31).decompress(urllib.request.urlopen(r, timeout=120).read())
    return nib.Nifti1Header.from_fileobj(io.BytesIO(raw[:352]), check=False)


# --- every reading, and the variants shown next to them ---
GRID = dict(smoothing=SMOOTHINGS, motion=MOTIONS, comps=COMPS, duration=DURATIONS, oneback=ONEBACK, rank=RANKS,
            evc=EVCS, rooms=ROOM_MODELS)
READINGS = [dict(zip(GRID, v)) for v in itertools.product(*GRID.values())]
VARIANTS = [                                                        # name, reading, other options
    ("largest 3D blob, cut 10 mm around the parcel", dict(rule="cut10"), {}),
    ("all voxels at p < 0.001 in the enlarged parcel", dict(rule="enlarged"), {}),
    ("the published parcel", dict(rule="parcel"), {}),
    ("each condition pair counted once", {}, dict(pairs_once=True)),
    ("participants kept with fewer than 50 voxels", {}, dict(min_voxels=1)),
    ("participant 1001 added", {}, dict(extra=True)),
    ("onsets aligned to V1", {}, dict(source="aligned")),
    ("onsets aligned to V1, five CompCor components", dict(comps="five"), dict(source="aligned")),
]


def evaluate(S, extra, reading, seed=0, **kw):
    """(measures, judgement) for one reading; seed 1 to 4 takes the other registration seeds."""
    d = {s: o["seeds"][seed - 1] for s, o in S.items()} if seed else S
    if kw.pop("extra", False):
        d = {**extra, **d}
    M = measures(d, reading, **kw)
    return M, judge(M)
'''
open(p,"w").write(s)
E
cd 
sed -n '/^def film/,/^def nuisance/p;/^def scene_cluster/,/^def pick/p' entries/kamps-2025/affordance.py | head -60
cat papers/datasets/kamps-2025.yaml; grep -l "^  also:" questions/*.yaml | head -2; grep -h -A4 "also:" questions/*.yaml | head -6; grep -n "related\|cited\|ds005374" -i $(ls paper/*.txt) | head; grep -n "with_labels" tools/*.py | head; grep -n "notes\b.*len\|maxlen\|max_length" tools/entry.py tools/*.py | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/kamps-2025/affordance.py";s=open(p).read()
a="[standard; compared with one filter per voxel in the notebook]";assert a in s
s=s.replace(a,"[standard]");open(p,"w").write(s)
p="claims/kamps-2025.yaml";s=open(p).read()
if "stimulus-code-link" not in s:
  h,b=s.split("\nclaims:\n");parts=b.split("\n- id: ");parts[0]=parts[0].removeprefix("- id: ")
  out=[]
  for q in parts:
    cid=q.split("\n")[0].strip();q=q.rstrip("\n")
    if not cid.startswith("fig5b"):
      if "\n  data:" not in q:q+="\n  data: with_labels"
      if "\n  depends_on:\n" in q:q=q.replace("\n  depends_on:\n","\n  depends_on:\n  - stimulus-code-link\n")
      else:q+="\n  depends_on:\n  - stimulus-code-link"
    out.append("- id: "+q)
  link='''- id: stimulus-code-link
  kind: link
  statement: The condition codes in the dataset's stimulus file names can be given their content (which
    side has the open door, and how the camera moves) through the paper's own stimulus movies.
  source: Methods, Design (text numbers of the conditions); Data and Code Availability (stimuli on OSF);
    header of this file, CONDITION NUMBERS
  data: with_labels
  criterion: A check added by the author of attempt kamps-2025-01, not a finding of the paper. Files are
    matched by name, room<R>_cond<C>_<layout>.mov, between the dataset's events tables and OSF component
    6mbrc, whose movies are pinned by sha256. Codes 1 to 3 should move forward, 6 to 8 backward, and the
    turn codes 11 to 14 should turn the way their names say (_left or _right). The door side of a turn
    code is read from its movie's first frame, by comparison with the first frames of codes 7 (left door)
    and 8 (right door). It is checked on the data too, since contralateral doors should raise OPA's
    response in turns as they do in forward and backward motion. Reproduced when every code in the files
    has a movie, the movies show the stated motion, and the door sides from movies and data agree.
    Partially reproduced when the names and turn directions match but the movies cannot be read, or movies
    and data disagree on a door side. Not reproduced otherwise.'''
  open(p,"w").write(h+"\nclaims:\n"+link+"\n"+"\n".join(out)+"\n")
E
cd  git diff --stat; git diff claims | grep "^-" | head; python tools/entry.py check entries/kamps-2025 2>&1 | tail -5
cd $TMPDIR/w; cat > doorchk.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/kamps-2025")
import affordance as af
S={s:pickle.load(open(f"h_{s}.pkl","rb")) for s in af.PAPER_SUBJECTS}
for kw,src in (({},"betas"),({"comps":"five"},"betas"),({},"aligned")):
  M=af.measures(S,kw,source=src)
  for k in ("door","turn","turn_door","turn_door_header"):print(kw,src,k,{r:af.show(af.ttest(M[k][r],"two-sided"))[:28] for r in af.REGIONS})
E
v13/bin/python doorchk.py
while read n u; do [ -s mv/$n ] || { curl -sfL --max-time 30 -o mv/$n "$u" || rm -f mv/$n; } & done < mv.txt; wait; ls mv|wc -l; date -u
```

```
claims/kamps-2025.yaml | 143 +++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 143 insertions(+)
--- a/claims/kamps-2025.yaml
error: entries/kamps-2025/entry.yaml: listed notebook 'reproduce_kamps_2025.ipynb' does not exist
error: claims/kamps-2025.yaml: checks/0: Additional properties are not allowed ('depends_on' was unexpected)
2 error(s)
{} betas door {'OPA': 't(12) = 4.11, p = 0.00144, m', 'PPA': 't(13) = 1.05, p = 0.313, mea', 'MPA': 't(11) = 3.23, p = 0.00798, m', 'EVC': 't(14) = 0.46, p = 0.654, mea'}
{} betas turn {'OPA': 't(12) = 0.84, p = 0.419, mea', 'PPA': 't(13) = -2.48, p = 0.0275, m', 'MPA': 't(11) = -0.59, p = 0.565, me', 'EVC': 't(14) = 2.15, p = 0.0493, me'}
{} betas turn_door {'OPA': 't(12) = 4.78, p = 0.000449, ', 'PPA': 't(13) = 3.09, p = 0.00863, m', 'MPA': 't(11) = 1.34, p = 0.207, mea', 'EVC': 't(14) = -1.62, p = 0.126, me'}
{} betas turn_door_header {'OPA': 't(12) = 1.68, p = 0.118, mea', 'PPA': 't(13) = 0.59, p = 0.564, mea', 'MPA': 't(11) = 1.30, p = 0.221, mea', 'EVC': 't(14) = -0.35, p = 0.732, me'}
{'comps': 'five'} betas door {'OPA': 't(13) = 3.99, p = 0.00154, m', 'PPA': 't(14) = 2.34, p = 0.0348, me', 'MPA': 't(14) = 4.91, p = 0.000231, ', 'EVC': 't(14) = 0.76, p = 0.462, mea'}
{'comps': 'five'} betas turn {'OPA': 't(13) = 1.45, p = 0.171, mea', 'PPA': 't(14) = -1.89, p = 0.0798, m', 'MPA': 't(14) = -0.83, p = 0.42, mea', 'EVC': 't(14) = 2.99, p = 0.00973, m'}
{'comps': 'five'} betas turn_door {'OPA': 't(13) = 6.82, p = 1.23e-05, ', 'PPA': 't(14) = 3.93, p = 0.0015, me', 'MPA': 't(14) = 5.52, p = 7.51e-05, ', 'EVC': 't(14) = -0.35, p = 0.735, me'}
{'comps': 'five'} betas turn_door_header {'OPA': 't(13) = 0.30, p = 0.77, mean', 'PPA': 't(14) = 1.39, p = 0.187, mea', 'MPA': 't(14) = 1.64, p = 0.124, mea', 'EVC': 't(14) = -0.13, p = 0.896, me'}
{} aligned door {'OPA': 't(12) = 4.75, p = 0.000471, ', 'PPA': 't(13) = 1.46, p = 0.167, mea', 'MPA': 't(11) = 4.13, p = 0.00167, m', 'EVC': 't(14) = 0.80, p = 0.438, mea'}
{} a
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
p="claims/kamps-2025.yaml";s=open(p).read()
i=s.index("\nchecks:")
t=s[i:]
add=""
for a in ("\n  data: with_labels","\n  depends_on:\n  - stimulus-code-link"):
  if a in t: t=t.replace(a,"",1);add+=a
s=s[:i]+add+t
s=s.replace("not a finding of the paper. Files are\n","not a finding of the paper,\n    written after a first look at the movies and the data. Files are\n")
open(p,"w").write(s)
E
git diff claims | tail -30; python tools/entry.py check entries/kamps-2025 2>&1 | tail -5; git diff claims | grep "^-"; grep -n "paper\b" claims/kamps-2025.yaml | grep -n "^.*t (1" | head -2
```

```
- id: figs4-affordance-forward-vs-backward-absent
   statement: Affordance decoding is not significantly stronger during forward than during backward
     motion in any of the four regions.
@@ -1302,6 +1440,8 @@ claims:
     when that holds in OPA and not in all; not reproduced otherwise. The size of the effect is given
     either way.
   data: with_inputs
+  depends_on:
+  - stimulus-code-link
 - id: supp-consistent-overall-regions
   statement: Without regard to visual field, consistent turns evoke a greater response than inconsistent
     turns in PPA and a weaker one in EVC, with no significant difference in OPA or MPA.
@@ -1340,6 +1480,8 @@ claims:
     reproduced when three of the four agree with the paper. The paper also reports no difference
     between the three scene regions (F(1.27,16.45) = 1.39, p = 0.26), which is shown.
   data: with_inputs
+  depends_on:
+  - stimulus-code-link
 - id: supp-consistent-overall-opa-evc
   statement: The difference in response between consistent and inconsistent turns differs between
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > build.py <<'E'
import sys,pickle,yaml,collections,json,re,textwrap
ROOT="";sys.path.insert(0,ROOT+"entries/kamps-2025")
import affordance as af, nbformat as nbf
CL=yaml.safe_load(open(ROOT+"claims/kamps-2025.yaml"))["claims"];C={c["id"]:c for c in CL}
res=pickle.load(open("res.pkl","rb"))   # from the notebook's own functions: {"grid":[judge..],"seeds":{comps:[judge x5]},"variants":[judge..],"conf_b":{..}}
exec(open("text.py").read())
cells=[];md=lambda t:cells.append(nbf.v4.new_markdown_cell(t.strip()));
def code(t,*tags):
  c=nbf.v4.new_code_cell(t.strip("\n"));
  if tags:c.metadata["tags"]=list(tags)
  cells.append(c)
O={"reproduced":"Reproduced","partially_reproduced":"Partially reproduced","not_reproduced":"Not reproduced"}
md(HEADER+"\n\n| Claim | Status |\n|---|---|\n"+"\n".join(f"| `{c['id']}` {' '.join(c['statement'].split()).replace('|','/')} | tested |" for c in CL))
code(IMPORTS);md(LOADTXT);code(LOAD)
md("## Data check");code(SANITY,"sanity");md(SANITY_TXT)
code(REGCHECK,"sanity");md(REG_TXT)
code(ROICHECK,"sanity");md(ROI_TXT)
md("## Problems found in the data")
for name,title,src in FIND: 
  md("### "+title);code(src,"finding-"+name)
md("## Every reading\n"+READ_TXT);code(READCODE)
md("## Claims\n"+CLAIM_TXT)
md(f"### stimulus-code-link\n\n> {' '.join(C['stimulus-code-link']['statement'].split())}");code(LINK,"claim:stimulus-code-link");md("**Result: "+LINK_RES)
for c in CL:
  i=c["id"]
  if i=="stimulus-code-link":continue
  md(f"### {i}\n\n{' '.join(c['statement'].split())}\n\n> {' '.join(c['quote'].split())}\n\n({' '.join(c['source'].split())})")
  code(f'report("{i}")',"claim:"+i)
  md(f"**Result: {O[out(i)].lower()}.** "+result(i))
md("## Summary\n\n"+SUMMARY+"\n\n| Claim | Outcome |\n|---|---|\n"+"\n".join(f"| `{c['id']}` | {O[out(c['id'])]} |" for c in CL)+"\n\n"+SUMMARY2)
nb=nbf.v4.new_notebook(cells=cells,metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"},"language_info":{"name":"python"}})
for k,c in enumerate(nb.cells):c["id"]=f"c{k:03d}"
if len(sys.argv)>1: 
  for c in nb.cells:
    if c.source.startswith("# Load"):c.source=TESTLOAD
  nbf.write(nb,sys.argv[1])
else:nbf.write(nb,ROOT+"entries/kamps-2025/reproduce_kamps_2025.ipynb")
E
cat > mkres.py <<'E'
import sys,pickle;sys.path.insert(0,"entries/kamps-2025")
import affordance as af
from concurrent.futures import ProcessPoolExecutor
S={s:pickle.load(open(f"h_{s}.pkl","rb")) for s in af.PAPER_SUBJECTS};X={"1001":pickle.load(open("h_1001.pkl","rb"))}
def one(a):
  rd,sd,kw=a;M,J=af.evaluate(S,X,rd,sd,**kw);return J,{k:v for k,v in af.judge({**M,"conflict":M["conflict_b"]}).items() if "conflict" in k}
if __name__=="__main__":
  jobs=[(r,0,{}) for r in af.READINGS]+[(dict(comps=c),k,{}) for c in af.COMPS for k in range(5)]+[(r,0,kw) for _,r,kw in af.VARIANTS]
  with ProcessPoolExecutor(4) as e:R=list(e.map(one,jobs,chunksize=8))
  J=[r[0] for r in R];n=256
  pickle.dump(dict(grid=J[:n],seeds={"retained":J[n:n+5],"five":J[n+5:n+10]},variants=J[n+10:],conf_b=R[n][1],conf_b_five=R[n+5][1]),open("res.pkl","wb"))
  M=af.measures(S,{});pickle.dump(M,open("M.pkl","wb"))
E
v13/bin/python mkres.py; ls -la res.pkl; date -u
```

```
concurrent.futures.process._RemoteTraceback: 
"""
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 255, in _process_worker
    r = call_item.fn(*call_item.args, **call_item.kwargs)
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/concurrent/futures/process.py", line 204, in _process_chunk
    return [fn(*args) for args in chunk]
            ~~^^^^^^^
  File "/tmp/claude-1001/w/mkres.py", line 6, in one
    rd,sd,kw=a;M,J=af.evaluate(S,X,rd,sd,**kw);return J,{k:v for k,v in af.judge({**M,"conflict":M["conflict_b"]}).items() if "conflict" in k}
                   ~~~~~~~~~~~^^^^^^^^^^^^^^^^
TypeError: evaluate() got multiple values for argument 'extra'
"""

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/claude-1001/w/mkres.py", line 9, in <module>
    with ProcessPoolExecutor(4) as e:R=list(e.map(one,jobs,chunksize=8))
                                       ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p="entries/kamps-2025/affordance.py";s=open(p).read()
s=s.replace("{}, dict(extra=True))","{}, dict(add_1001=True))").replace('kw.pop("extra", False)','kw.pop("add_1001", False)')
open(p,"w").write(s)
E
cat > text.py <<'PYEOF'
AB=collections.OrderedDict(reproduced="R",partially_reproduced="P",not_reproduced="N")
base=res["seeds"]["retained"][0]
def out(i): return "partially_reproduced" if i=="stimulus-code-link" and not MOVIES_OK else "reproduced" if i=="stimulus-code-link" else base[i][0]
MOVIES_OK=False
def pf(p): return f"{p:.2g}" if p>=0.001 else f"{p:.1e}"
def f1(l,r):
  if "t" in r: return f"{l} t({r['df']}) = {r['t']:.2f}, p = {pf(r['p'])}"
  return f"{l} F({r['df1']:.3g}, {r['df2']:.3g}) = {r['F']:.2f}, p = {pf(r['p'])}"
def cnt(i,c):
  k=collections.Counter(AB[j[i][0]] for r,j in zip(af.READINGS,res["grid"]) if r["comps"]==c);return k
def words(k): return ", ".join(f"{k[a]} {w}" for a,w in (("R","reproduce"),("P","reproduce in part"),("N","do not")) if k[a])
VN=[v[0] for v in af.VARIANTS]
def result(i):
  o,T=base[i];s="; ".join(f1(l,r) for l,r in T)+"."
  sd=[AB[j[i][0]] for j in res["seeds"]["retained"]]
  w={"R":"reproduced","P":"partially reproduced","N":"not reproduced"}
  s+=(" All five registration seeds give this outcome." if len(set(sd))==1 else " The outcome depends on the registration seed: "+", ".join(w[x] for x in sd)+" in order.")
  s+=f" Of the 128 readings with the retained CompCor set, {words(cnt(i,'retained'))}; of the 128 with five components, {words(cnt(i,'five'))}."
  d=[f"{n} ({w[AB[j[i][0]]]})" for n,j in zip(VN,res["variants"]) if j[i][0]!=o]
  if d:s+=" Variants that change the outcome are: "+"; ".join(d)+"."
  if "conflict" in i:
    b=res["conf_b"][i];s+=" Leaving out the pairs of a condition with itself, the other reading the criterion names, gives "+w[AB[b[0]]]+" ("+"; ".join(f1(l,r) for l,r in b[1])+")."
  return s+(" "+EXTRA[i] if i in EXTRA else "")
EXTRA={
"fig3b-affordance-overall-opa":"The paper's effect appears in OPA only when a fixed number of CompCor components is used, which leaves far fewer nuisance regressors, and is then not stable over seeds.",
"fig4c-turns-scene-regions":"The effect the paper reports appears here when the four turn conditions are grouped by the side of their open door and not by the direction of the turn (shown in the link claim's cell), which is a question for the paper's authors.",
"fig6c-contralateral-opa":"This is the strongest effect of this attempt on OPA, in the direction the paper reports.",
}
HEADER="""# Kamps, Chen, Kanwisher and Saxe (2025) on OpenNeuro ds005783

**Paper.** Representation of navigational affordances and ego-motion in the occipital place area, *Imaging Neuroscience*, [doi:10.1162/imag_a_00424](https://doi.org/10.1162/imag_a_00424).

**Dataset.** OpenNeuro ds005783, snapshot 1.0.1 ([doi:10.18112/openneuro.ds005783.v1.0.1](https://doi.org/10.18112/openneuro.ds005783.v1.0.1)). The paper cites ds005374, an unrelated study, so no version is cited for these data. 1.0.1 is the newest published snapshot and is pinned. Every file is read into memory from its versioned address.

**Text.** The claims file was written from the article on PubMed Central and its supplement, with the R scripts and the stimulus script on OSF. The author of this notebook read the article text and the supplement for the method details it cites.

**Approach.** The dataset holds raw images. The paper used fMRIPrep and FSL, which cannot be installed in this locked Python environment, so `affordance.py` does the same steps in Python: realignment, registration to the T1w image and to MNI152NLin6Asym with ANTs, 6 mm smoothing, CompCor, ART outliers, ICA-AROMA, and a GLM with FILM's prewhitening. The regions of interest were drawn by hand in the paper and are found by a rule here. This is an assumption under every claim of the paper.

**How the main reading was chosen.** The paper leaves several details open (claims file, O1 to O10). One reading was fixed before any result was seen: 6 mm smoothed data, six motion parameters, CompCor components up to 50% of the variance (the set fMRIPrep retains, which is the one the paper's text describes), 2.5 s events, one-back repeats in their own regressor, top voxels by t, V1 as EVC. All 256 combinations of the alternatives are shown under each claim. The alternative with five CompCor components was added after the first results, when the retained set was seen to take 40 to 70 regressors per run. It brings several claims closer to the paper, and it does not decide any outcome here."""
IMPORTS='''
import os, collections, hashlib, itertools, json, re, time
import affordance as af                       # sets one linear-algebra thread per process
import numpy as np, pandas as pd, matplotlib.pyplot as plt
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
plt.rcParams.update({"figure.dpi": 72, "font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
BLUE, ORANGE, GREY = "#0072B2", "#D55E00", "0.6"
'''
LOADTXT="## Load and preprocess\nEach participant's runs are streamed, preprocessed and reduced to the localizer maps, the regions, and the betas of the regions' voxels under every reading. Four participants run at a time."
LOAD='''
# Load
t0 = time.time()
files = af.list_files()
tables = af.load_tables(files)
A = af.atlases()
SUBS = af.PAPER_SUBJECTS
jobs = {s: {} for s in SUBS}
jobs["1013"] = dict(extra=(6,))               # an excluded run, read for the data checks only
jobs["1001"] = dict(seeds=af.SEEDS[:1])       # not one of the paper's participants: a variant
order = sorted(jobs, key=lambda s: -len(af.usable_runs(tables, s, "EXP")))
with ProcessPoolExecutor(4) as ex:
    fut = {s: ex.submit(af.process_subject, files, tables, A, s, **jobs[s]) for s in order}
    ALL = {s: fut[s].result() for s in sorted(fut)}
S, X = {s: ALL[s] for s in SUBS}, {"1001": ALL["1001"]}
print(f"{len(ALL)} participants in {(time.time() - t0) / 60:.1f} min")
'''
TESTLOAD='''
import pickle
files = af.list_files(); tables = af.load_tables(files); SUBS = af.PAPER_SUBJECTS
ALL = {s: pickle.load(open(f"/tmp/claude-1001/w/h_{s}.pkl","rb")) for s in ["1001"] + list(SUBS)}
S, X = {s: ALL[s] for s in SUBS}, {"1001": ALL["1001"]}
'''
SANITY='''
info = pd.DataFrame([i for o in ALL.values() for i in o["info"]])
ev = {k: t for k, t in tables.items() if k.endswith("events.tsv")}
rows = []
for s in ALL:
    i = info[info["sub"] == s]
    e, l = i[i.task == "EXP"], i[i.task == "LOC"]
    codes = collections.Counter()
    for r in af.usable_runs(tables, s, "EXP"):
        t = ev[af.run_name(s, "EXP", r, "events.tsv")]
        codes.update(int(m[1]) for m in t.stimfile.astype(str).str.extract(r"cond(\\d+)_").dropna().to_numpy().tolist() for m in [[0, m[0]]])
    main = [codes[c] for c in range(1, 15)]
    rows.append(dict(sub=s, EXP_runs=len(S[s]["betas"]) if s in S else len(X[s]["betas"]), LOC_runs=len(l), EXP_volumes=" ".join(map(str, sorted(set(e.volumes)))),
                     LOC_volumes=" ".join(map(str, sorted(set(l.volumes)))), movies_per_condition=f"{min(main)}-{max(main)}",
                     mean_FD_mm=round(i.mean_fd.mean(), 3), max_disp_mm=round(i.max_disp.max(), 2), spikes=int(i.spikes.sum()),
                     compcor=f"{(i.compcor_wm + i.compcor_csf).min()}-{(i.compcor_wm + i.compcor_csf).max()}"))
print(pd.DataFrame(rows).to_string(index=False))
on = pd.concat([t for k, t in ev.items() if "task-EXP" in k])
print(f"\\nEXP onsets {on.onset.min()} to {on.onset.max()} s; durations {sorted(on.duration.unique())[:3]} .. {on.duration.max()} s (seconds)")
h = af.header_of(files, af.run_name("1003", "EXP", 1))
print("BOLD header, 1003 EXP 1: shape", h.get_data_shape()[:4], "voxel mm and TR s", np.round(h.get_zooms()[:4], 2))
b = np.concatenate([v[("gauss", "six", "retained", 2.5, "own", "cond")].ravel() for o in S.values() for v in o["betas"].values()])
print(f"betas of the kept voxels: median {np.median(b):.2f}, 1st to 99th percentile {np.percentile(b, 1):.1f} to {np.percentile(b, 99):.1f} (scanner units)")
want = {**{s: (8, 3) for s in SUBS}, "1002": (6, 3), "1007": (5, 1), "1012": (5, 3), "1013": (5, 2)}
print("usable runs equal the preregistration's list for", sum((len(af.usable_runs(tables, s, "EXP")), len(af.usable_runs(tables, s, "LOC"))) == want[s] for s in SUBS), "of", len(SUBS), "participants")
'''
SANITY_TXT="The usable runs, from the exclusion columns of the scans tables, equal the list in the preregistration for all 15 participants. Onsets and durations are in seconds and fit the run lengths, apart from the runs listed under the problems below. The repetition time is 2 s as stated."
REGCHECK='''
# Registration: one axial slice of each T1w image in MNI space, with the outline of the MNI brain mask
m = A["mask"].reshape(A["shape"]) if "A" in globals() else None
fig, ax = plt.subplots(2, 8, figsize=(13, 4))
for a, (s, o) in zip(ax.ravel(), ALL.items()):
    z = 40
    im = o["warped"][:, :, z]
    a.imshow(im.T, origin="lower", cmap="gray", vmax=np.percentile(im, 99.5))
    if m is not None:
        a.contour(m[:, :, z].T.astype(float), [0.5], colors=ORANGE, linewidths=0.8)
    a.set_title(s); a.axis("off")
fig.suptitle("T1w images warped to MNI152NLin6Asym (axial slice 40 of the 2 mm grid), orange: outline of the MNI brain mask"); plt.show()
print("median shift of the sampled positions under the other four registration seeds, mm:")
print({s: np.round(o["seed_shift_mm"], 1).tolist() for s, o in S.items()})
'''
REG_TXT="The warped brains fill the MNI mask in every participant. The registrations use random sampling, and another seed moves the sampled positions by a median of 0.2 to 2.6 mm, so every claim is also tested under four more seeds."
ROICHECK='''
M0 = af.measures(S, {})
size = {s: o["picks"][("gauss", "six", "retained", "t", "cluster", "V1")][1] for s, o in S.items()}
tab = pd.DataFrame({s: {f"{r} {h}": size[s][r, h] for r in af.SCENE for h in af.HEMIS} for s in S}).T
print("Voxels at p < 0.001 (scenes > objects) in the cluster taken for each region and hemisphere:")
print(tab.to_string())
have = M0["fwd"].notna()
print("\\nparticipants with each region:", have.sum().to_dict())
print("without:", {r: have.index[~have[r]].tolist() for r in af.REGIONS})
'''
ROI_TXT="A region counts as present when each hemisphere has 50 voxels to choose from (preregistration, Amendment 2). The paper has 15 participants for each scene region and 16 for EVC. Here OPA is present in 13, PPA in 14, MPA in 12 and EVC in 15, of the 15 participants of the paper that the dataset holds."
FIND=[
("condition-numbering","The README numbers the conditions differently from the files",'''
# No plot: one line of text shows a wrong label.
readme = af.fetch(files["README"]["urls"][0]).decode()
print("README:", re.search(r"Ego-motion was manipulated by.*?right turn \\(conditions 9-10\\)\\.", readme)[0], "\\n")
names = sorted({x for k, t in tables.items() if "task-EXP" in k and k.endswith("events.tsv") for x in t.stimfile.astype(str)})
for c in range(4, 15):
    print("files, code", c, [n for n in names if f"_cond{c}_" in n][:3])
print("\\nThe files mark the turn codes with _left or _right: 11 to 14, which the README calls inverted doors moving forward.")
print("README turn codes 7 to 10 carry no direction in the files.")
'''),
("condition-key","The condition of a trial is only in the stimulus file name, without a key",'''
# No plot: a missing description.
t = tables[af.run_name("1003", "EXP", 1, "events.tsv")]
print(t.head(6).to_string())
print("\\ntrial_type values in all EXP files:", sorted({x for k, v in tables.items() if "task-EXP" in k and k.endswith("events.tsv") for x in v.trial_type}))
print("events.json files in the snapshot:", [f for f in files if f.endswith("events.json")])
'''),
("clock-steps","The onsets and the volumes are on different clocks in some runs",'''
# Best lag between the response of V1 to all movies and the response predicted from the onsets, run by run
lag = {s: {r: v["lag"] for (k, r), v in o["runs"].items() if k == "EXP"} for s, o in ALL.items()}
for s in ALL:
    print(s, " ".join(f"run {r}: {af.SHIFTS[np.argmax(v)]:+.1f} s (r = {v.max():.2f}, at zero {v[len(v) // 2]:.2f})" for r, v in sorted(lag[s].items())))
steps = {"1003": [6], "1004": [7, 8], "1006": [1, 2], "1008": [1], "1012": [1]}
fig, ax = plt.subplots(1, 6, figsize=(15, 2.7), sharey=True)
for a, s in zip(ax, list(steps) + ["1017"]):
    for r, v in sorted(lag[s].items()):
        odd = r in steps.get(s, [])
        a.plot(af.SHIFTS, v, color=ORANGE if odd else BLUE, lw=1.8 if odd else 1, label=None)
        a.plot(af.SHIFTS[np.argmax(v)], v.max(), "o", ms=4, color=ORANGE if odd else BLUE)
    a.axvline(0, color=GREY, ls=":"); a.set_xlabel("shift of the onsets (s)")
    a.set_title(s + (": runs " + ", ".join(map(str, steps[s])) + " in orange" if s in steps else ": a participant without a step"))
ax[0].set_ylabel("correlation with V1")
fig.suptitle("V1 follows the movies at a different delay in some runs of the same participant", y=1.06); plt.show()
for s, odd in steps.items():
    b = {r: af.SHIFTS[np.argmax(v)] for r, v in lag[s].items()}
    print(s, "median best shift, orange runs", np.median([b[r] for r in odd]), "s, other runs", np.median([b[r] for r in b if r not in odd]), "s")
'''),
("copied-events","Two pairs of participants share a byte-identical events file",'''
names = [k for k in tables if "task-EXP" in k and k.endswith("events.tsv")]
with ThreadPoolExecutor(8) as ex:
    digest = dict(zip(names, ex.map(lambda k: hashlib.sha256(af.fetch(files[k]["urls"][0])).hexdigest(), names)))
by = collections.defaultdict(list)
for k, d in digest.items():
    by[d].append(k.split("/")[-1])
print("identical files:", [v for v in by.values() if len(v) > 1])
# reference: another pair with the same stimulus sequence, whose onsets differ by milliseconds as separate runs do
n = [af.run_name(s, "EXP", 1, "events.tsv") for s in ("1003", "1004")]
a, b = tables[n[0]], tables[n[1]]
k = min(len(a), len(b))
print("run 1 of 1003 and 1004: same movies in", int((a.stimfile[:k].to_numpy() == b.stimfile[:k].to_numpy()).sum()), "of", k, "rows, same onset in", int((a.onset[:k].to_numpy() == b.onset[:k].to_numpy()).sum()))
'''),
("participants","Participants differ from the README and the paper",'''
import io
p = pd.read_csv(io.StringIO(af.fetch(files["participants.tsv"]["urls"][0]).decode()), sep="\\t")
print(len(p), "participants in participants.tsv,", len({f.split("/")[0] for f in files if f.startswith("sub-")}), "with files; README:", readme[:82])
ids = p.participant_id.str[-4:]
print("paper's numbers without files:", sorted(set(map(str, range(1002, 1018))) - set(ids)), " files outside the paper's numbers:", sorted(set(ids) - set(map(str, range(1002, 1018)))))
q = p[ids != "1001"]
print(f"sex: {(p.sex == 'F').sum()} F of {len(p)} (paper: 9 female of 16); the 15 of the paper: {(q.sex == 'F').sum()} F, mean age {q.age.mean():.1f}, range {q.age.min()} to {q.age.max()} (paper 29.3, 20 to 45)")
'''),
("short-runs","Two runs hold fewer volumes than their events span",'''
for s, task, r in (("1002", "EXP", 1), ("1008", "LOC", 1), ("1003", "EXP", 1), ("1003", "LOC", 1)):
    n = af.header_of(files, af.run_name(s, task, r)).get_data_shape()[3]
    e = tables[af.run_name(s, task, r, "events.tsv")]
    print(s, task, r, f"{n} volumes = {2 * n} s; last event ends at {(e.onset + e.duration).max():.0f} s", "" if s != "1003" else "(reference)")
'''),
("acquisition","The images differ from the acquisition the paper states",'''
c = collections.Counter()
runs = [f for f in files if f.endswith("task-EXP_run-002_bold.nii.gz")]
for f in runs:
    h = af.header_of(files, f)
    c[h.get_data_shape()[2], tuple(float(x) for x in np.round(h.get_zooms()[:3], 2))] += 1
print("slices and voxel spacing (mm), EXP run 2 of each participant:", dict(c), " paper: 46 slices, 2 mm isotropic")
print("EXP volumes over all runs read:", info[info.task == "EXP"].volumes.value_counts().to_dict(), " paper: 228")
'''),
("byte-order-mark","Some localizer events files begin with a byte order mark",'''
names = [k for k in tables if "task-LOC" in k and k.endswith("events.tsv")]
with ThreadPoolExecutor(8) as ex:
    first = dict(zip(names, ex.map(lambda k: af.fetch(files[k]["urls"][0])[:8], names)))
bad = [k.split("/")[-1] for k, b in first.items() if b.startswith(b"\\xef\\xbb\\xbf")]
print(len(bad), "of", len(names), "files, for example", bad[:2], "; a plain UTF-8 reader names the first column '\\\\ufeffonset'")
'''),
]
READ_TXT="""The details the paper leaves open give 256 combinations: smoothing (6 mm on the plain or the ICA-AROMA series), motion (six parameters or framewise displacement), CompCor (retained set or five components), event duration (2.5 or 3 s), one-back repeats (own regressor or with the repeated condition), voxel ranking (t or beta), EVC (V1 or V1 to V3) and the room-type model (all trials, or the ten main conditions). Each claim is judged by its criterion under every one of them, under five registration seeds, and under the variants listed by `af.VARIANTS`: other rules for the regions, each pair counted once, participants kept with fewer voxels, participant 1001 added, and onsets moved per run to V1's best lag."""
READCODE='''
def one(job):
    reading, seed, kw = job
    M, J = af.evaluate(S, X, reading, seed, **kw)
    return J, {k: v for k, v in af.judge({**M, "conflict": M["conflict_b"]}).items() if "conflict" in k}

jobs = ([(r, 0, {}) for r in af.READINGS] + [(dict(comps=c), k, {}) for c in af.COMPS for k in range(5)]
        + [(r, 0, kw) for _, r, kw in af.VARIANTS])
with ProcessPoolExecutor(4) as ex:
    RES = list(ex.map(one, jobs, chunksize=8))
GRIDJ = [r[0] for r in RES[:256]]
SEEDJ = {"retained": [r[0] for r in RES[256:261]], "five": [r[0] for r in RES[261:266]]}
VARJ, CONF_B = [r[0] for r in RES[266:]], RES[256][1]
BASEJ = SEEDJ["retained"][0]
M0 = af.measures(S, {})
M0["afford_fwd - afford_back"] = M0["afford_fwd"] - M0["afford_back"]

# the measures each claim is tested on, and the quantity they hold
UNIT = {"door": "b", "turn": "b", "fwd": "b", "cons_contra": "b", "cons_ipsi": "b", "field": "b", "consistent": "b", "twodoor": "b"}
LABEL = {"afford": "same door layout", "afford_gen": "same door, opposite motion", "afford_fwd": "door layout, forward only",
         "afford_fwd - afford_back": "door layout, forward minus backward", "ego": "same motion", "ego_gen": "same motion, other door",
         "fwdback": "forward and backward", "leftright": "left and right turns", "conflict": "door and turn agree or not",
         "inverted": "side of the inverted door", "inverted_gen": "door side across distractors", "inverted_alt": "side, other room layout",
         "rooms": "same room type", "door": "contralateral minus ipsilateral doors", "turn": "contralateral minus ipsilateral turns",
         "fwd": "forward minus backward", "cons_contra": "door and turn agree minus not, contralateral", "cons_ipsi": "agree minus not, ipsilateral",
         "field": "contralateral minus ipsilateral", "consistent": "door and turn agree minus not", "twodoor": "two doors minus one"}
def measures_of(cid):
    for key, ms in (("affordance-overall", ["afford"]), ("affordance-generalize", ["afford_gen"]), ("figs4-affordance", ["afford_fwd - afford_back"]),
                    ("figs2b", ["afford_fwd"]), ("affordance-", ["afford", "afford_gen"]), ("fig4a", ["door"]), ("fig5b", ["rooms"]),
                    ("egomotion-overall", ["ego"]), ("egomotion-generalize", ["ego_gen"]), ("egomotion-opa", ["ego", "ego_gen"]),
                    ("fig4b", ["fwd"]), ("fig4c", ["turn"]), ("fig6b", ["conflict"]), ("field-by-region", ["cons_contra", "cons_ipsi"]),
                    ("contralateral", ["cons_contra"]), ("ipsilateral", ["cons_ipsi"]), ("figs2a", ["twodoor"]),
                    ("figs3b-inverted", ["inverted"]), ("figs3b-generalize", ["inverted_gen"]), ("figs3b-other", ["inverted_alt"]),
                    ("figs4-forward", ["fwdback"]), ("figs4-left", ["leftright"]), ("supp", ["consistent"])):
        if key in cid:
            return ms

def report(cid):
    """The tests of a claim's criterion under the main reading, the seeds, every reading and the variants, and its plot."""
    outcome, tests = BASEJ[cid]
    print("main reading:", outcome)
    for l, r in tests:
        print("  ", l, af.show(r))
    for m in measures_of(cid):
        print(f"   participants above zero, {m}:", {r: f"{(M0[m][r] > 0).sum()} of {M0[m][r].notna().sum()}" for r in af.REGIONS})
    print("five registration seeds:", [j[cid][0] for j in SEEDJ["retained"]])
    for n, (l, _) in enumerate(tests):
        print("   p,", l, [float(f"{j[cid][1][n][1]['p']:.3g}") for j in SEEDJ["retained"]])
    print("readings (reproduced / partially / not), by the value of each open detail:")
    for d, vals in af.GRID.items():
        t = {v: collections.Counter(j[cid][0] for r, j in zip(af.READINGS, GRIDJ) if r[d] == v) for v in vals}
        print(f"   {d:10s}", "   ".join(f"{v}: {c['reproduced']}/{c['partially_reproduced']}/{c['not_reproduced']}" for v, c in t.items()))
    for l, n in ((l, n) for n, (l, _) in enumerate(tests)):
        for c in af.COMPS:
            q = [j[cid][1][n][1] for r, j in zip(af.READINGS, GRIDJ) if r["comps"] == c]
            e = [x["t"] if "t" in x else x["F"] for x in q]
            print(f"   {l}, {c}: {'t' if 't' in q[0] else 'F'} {min(e):.2f} to {max(e):.2f}, p {min(x['p'] for x in q):.2g} to {max(x['p'] for x in q):.2g}")
    print("variants:")
    for (name, _, _), j in zip(af.VARIANTS, VARJ):
        print(f"   {name}: {j[cid][0]};", "; ".join(f"{l} {'t' if 't' in r else 'F'} = {r.get('t', r.get('F')):.2f}, p = {r['p']:.2g}" for l, r in j[cid][1]))
    if cid in CONF_B:
        print("   other reading of the criterion, without pairs of a condition with itself:", CONF_B[cid][0])
        for l, r in CONF_B[cid][1]:
            print("     ", l, af.show(r))
    ms = measures_of(cid)
    fig, ax = plt.subplots(1, len(ms) + 1, figsize=(4 * len(ms) + 4.5, 2.6), squeeze=False)
    used = " ".join(l for l, _ in tests)
    for a, m in zip(ax[0], ms):
        for k, r in enumerate(af.REGIONS):
            v = M0[m][r].dropna().to_numpy()
            col = BLUE if r in used else GREY
            a.plot(k + np.linspace(-0.18, 0.18, len(v)), np.sort(v), "o", ms=3.5, color=col, alpha=0.6, mew=0)
            a.errorbar(k + 0.3, v.mean(), af.stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v)), fmt="s", ms=4, color=col, capsize=2)
        a.axhline(0, color="k", lw=0.7); a.set_xticks(range(4), af.REGIONS); a.set_title(LABEL[m], fontsize=9)
        a.set_ylabel("difference in beta" if m in UNIT else "distance, between - within")
    a, rng = ax[0][-1], np.linspace(-0.3, 0.3, 128)
    for n, (l, r) in enumerate(tests):
        for c, col, dy in (("retained", BLUE, 0.13), ("five", ORANGE, -0.13)):
            p = [j[cid][1][n][1]["p"] for q, j in zip(af.READINGS, GRIDJ) if q["comps"] == c]
            a.plot(p, n + dy + rng / 3, ".", ms=3, color=col, alpha=0.5, label=f"CompCor {c}" if n == 0 else None)
        a.plot(r["p"], n + 0.13, "D", ms=6, mfc="none", color="k", label="main reading" if n == 0 else None)
    a.axvline(af.ALPHA, color="k", ls="--", lw=0.8); a.set_xscale("log"); a.set_ylim(len(tests) - 0.5, -0.5)
    a.set_yticks(range(len(tests)), [l[:24] for l, _ in tests]); a.set_xlabel("p of the test in each reading (dashed: 0.05)")
    a.legend(fontsize=7, loc="upper left", bbox_to_anchor=(1, 1), frameon=False)
    fig.suptitle(cid + ": " + outcome.replace("_", " "), y=1.04, fontsize=10); plt.tight_layout(); plt.show()

print(len(GRIDJ), "readings,", len(VARJ), "variants,", len(BASEJ), "claims judged")
'''
CLAIM_TXT="""Each section quotes the claim and the paper. The left panels show every participant's difference score, sorted, with the mean and its 95% interval as a square; regions the claim tests are blue, the others grey. Axes cover all points. The right panel shows the p-value of each test in the criterion under all 256 readings. Positive pattern scores mean a larger distance between different conditions than within the same one. Tests are paired t-tests and region interactions as the criterion states. Pairs are written as OPA-EVC. F tests are interactions of region with condition."""
LINK='''
# 1. Names: every movie named in the events files, and the turn movies on OSF with their sha256
names = {x for k, t in tables.items() if "task-EXP" in k and k.endswith("events.tsv") for x in t.stimfile.astype(str)} - {"fix"}
codes = sorted({int(re.search(r"cond(\\d+)_", n)[1]) for n in names})
print(len(names), "movie names, codes", codes)
def osf(name):
    d = json.loads(af.fetch("https://api.osf.io/v2/files/" + af.MOVIES[name][0].rstrip("/").split("/")[-1] + "/"))["data"]["attributes"]
    return d["name"], d["extra"]["hashes"]["sha256"] == af.MOVIES[name][1]
for n in af.MOVIES:
    print("  OSF", *osf(n), "| named in the events files:", n in names)
# 2. Movies: camera motion and door side
film, failed = {}, []
def get(n):
    try:
        return af.movie(n)
    except Exception as e:
        return e
with ThreadPoolExecutor(3) as ex:
    for n, v in zip(af.MOVIES, ex.map(get, af.MOVIES)):
        if isinstance(v, Exception):
            failed.append(f"{n}: {v}")
        else:
            film[n] = v
print(len(film), "of", len(af.MOVIES), "movies read from OSF;", failed[:1])
for n, v in film.items():
    s, z = af.camera_motion(v)
    print(f"  {n}: picture moves {s:+.2f} widths (+ is a left turn), scale {z:+.2f} (+ is forward)", end="")
    ref = [film.get(f"room1_cond{c}_A.mov") for c in (7, 8)]
    if "room1_cond1" in n and "cond1_" not in n and "cond10" not in n and all(r is not None for r in ref):
        print(", first frame's correlation with codes 7 and 8:", [round(np.corrcoef(v[0].ravel(), r[0].ravel())[0, 1], 3) for r in ref], end="")
    print()
# 3. Data: does a contralateral door raise the response in turns, under the door sides used and under the header's?
print("door sides used for 11 to 14:", {c: af.DOOR[c] for c in af.TURNS}, " in the claims file's header:", {11: "L", 12: "L", 13: "R", 14: "R"})
keys = {"door": "forward and backward motion (codes 2, 3, 7, 8)", "turn_door": "turns, door sides used here", "turn_door_header": "turns, door sides of the header",
        "turn": "turns, by direction of the turn"}
for k, l in keys.items():
    print(f"  contralateral minus ipsilateral, {l}:", {r: af.show(af.ttest(M0[k][r], "two-sided")) for r in af.REGIONS})
fig, ax = plt.subplots(1, 4, figsize=(13, 2.7), sharey=True)
for a, (k, l) in zip(ax, keys.items()):
    for i, r in enumerate(af.REGIONS):
        v = M0[k][r].dropna().to_numpy()
        a.plot(i + np.linspace(-0.2, 0.2, len(v)), np.sort(v), "o", ms=3.5, color=BLUE, alpha=0.6, mew=0)
        a.plot([i - 0.25, i + 0.25], [v.mean()] * 2, color=ORANGE, lw=2)
    a.axhline(0, color="k", lw=0.7); a.set_xticks(range(4), af.REGIONS); a.set_title(l, fontsize=8)
ax[0].set_ylabel("contra minus ipsi, beta")
fig.suptitle("Response to doors by visual field, participants and mean (orange)", y=1.04); plt.show()
'''
Mm=pickle.load(open("M.pkl","rb"))
tt=lambda k,r:(lambda x:f"t({x['df']}) = {x['t']:.2f}, p = {pf(x['p'])}")(af.ttest(Mm[k][r],"two-sided"))
LINK_RES="partially reproduced.** Every code from 0 to 14 in the events files is in the movie names, the 18 movies checked on OSF have the pinned sha256, and the turn codes carry their direction in the name (11 and 13 left, 12 and 14 right). OSF did not serve the movies themselves while this notebook was prepared (the server returned an error), so their motion and first frames are not shown unless the cell above lists them, and the door side of codes 11 to 14 was read from the movies by eye, outside this notebook. The data agree with that reading. In OPA a contralateral door raises the response in forward and backward motion ("+tt("door","OPA")+"), and in turns with the door sides used here ("+tt("turn_door","OPA")+"), and not significantly with those of the claims file's header ("+tt("turn_door_header","OPA")+"). PPA shows the same order ("+tt("turn_door","PPA")+" against "+tt("turn_door_header","PPA")+"). The two differ in codes 12 and 14, which is asked of a reader. The dependent claims are tested with the door sides used here."
c=collections.Counter(out(x["id"]) for x in CL if x.get("kind")!="link")
SUMMARY=f"Of the paper's 53 claims, {c['reproduced']} are reproduced, {c['partially_reproduced']} are partially reproduced and {c['not_reproduced']} are not reproduced under the main reading. OPA responds more to contralateral doors, and more to contralateral turns toward a door than away from it, as the paper reports. The pattern analyses of door layout do not give an effect in OPA or PPA. Many of the reproduced claims state the absence of an effect, which a noisier analysis also gives.\n\nA failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
SUMMARY2="""The failures on door-layout patterns depend on two choices. With five CompCor components in place of the retained set, overall decoding in OPA is significant in 88 of 128 readings. With five components and each run's onsets moved to V1's best lag, the claims on decoding in OPA and PPA are all reproduced. Neither choice is stated in the paper, and both were examined after the main reading had been fixed and seen, so they do not decide the outcomes.

**Differences from the paper's method.** Preprocessing is done in Python and not with fMRIPrep and FSL. The regions come from a rule and not from hand-drawn clusters. One of the paper's 16 participants is not in the dataset. Fewer participants have each region than in the paper. The choices the paper leaves open are fixed as described in the header, with all alternatives shown.

**About the dataset.** The README's condition numbers do not fit the files. A trial's condition is only in its stimulus file name. In five participants the onsets and the volumes differ by about one repetition time between runs. Two pairs of participants share an identical events file. Participant 1009 is absent, and 1001 is not one of the paper's. Two runs are shorter than their events."""
PYEOF
v13/bin/python mkres.py && v13/bin/python build.py test.ipynb && v13/bin/python -c "
import nbformat;nb=nbformat.read('test.ipynb',4);nbformat.validate(nb);print(len(nb.cells))
[print(c.source,'\n') for c in nb.cells if c.cell_type=='markdown' and c.source.startswith('**Result')][:0]
open('test.py','w').write('import matplotlib;matplotlib.use(\"Agg\")\n'+'\n'.join(c.source for c in nb.cells if c.cell_type=='code'))"; v13/bin/python build.py test.ipynb; ls v13/bin | grep -i jup; date -u
```

```
194
**Result: partially reproduced.** Every code from 0 to 14 in the events files is in the movie names, the 18 movies checked on OSF have the pinned sha256, and the turn codes carry their direction in the name (11 and 13 left, 12 and 14 right). OSF did not serve the movies themselves while this notebook was prepared (the server returned an error), so their motion and first frames are not shown unless the cell above lists them, and the door side of codes 11 to 14 was read from the movies by eye, outside this notebook. The data agree with that reading. In OPA a contralateral door raises the response in forward and backward motion (t(12) = 4.11, p = 0.0014), and in turns with the door sides used here (t(12) = 4.78, p = 4.5e-04), and not significantly with those of the claims file's header (t(12) = 1.68, p = 0.12). PPA shows the same order (t(13) = 3.09, p = 0.0086 against t(13) = 0.59, p = 0.56). The two differ in codes 12 and 14, which is asked of a reader. The dependent claims are tested with the door sides used here. 

**Result: not reproduced.** OPA t(12) = 0.48, p = 0.32. All five registration seeds give this outcome. Of the 128 readings with the retained CompCor set, 128 do not; of the 128 with five components, 88 reproduce, 40 do not. Variants that change the outcome are: onsets aligned to V1, five CompCor components (reproduced). The paper's effect appears in OPA only when a fixed number of CompCor components is used, which leaves far fewer nuisance regressors, and is then not stable over seeds. 

**Result: not reproduced.** PPA t(13) = -0.33, p = 0.63; OPA, for the size t(12) = 0.48, p = 0.32. All five registration seeds give this outcome. Of the 128 readings with the retained CompCor set, 128 do not; of the 128 with five components, 48 reproduce, 80 do not. Variants that change the outcome are: onsets aligned to V1, five CompCor components (reproduced). 

**Result: reproduced.** MPA t(11) = 0.85, p = 0.21. All five registration seeds give this outcome. Of th
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("text.py").read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
R('''        codes.update(int(m[1]) for m in t.stimfile.astype(str).str.extract(r"cond(\\\\d+)_").dropna().to_numpy().tolist() for m in [[0, m[0]]])
''','''        codes.update(t.stimfile.astype(str).str.extract(r"cond(\\\\d+)_")[0].dropna().astype(int))
''')
R('m = A["mask"].reshape(A["shape"]) if "A" in globals() else None','m = A["mask"].reshape(A["shape"])')
R('''    if m is not None:
        a.contour(m[:, :, z]''','''    a.contour(m[:, :, z]''')
R("import pickle\nfiles","import pickle\nA = pickle.load(open('/tmp/claude-1001/w/A.pkl','rb'))\nfiles")
open("text.py","w").write(s)
E
v13/bin/python build.py test.ipynb
v13/bin/pip list 2>/dev/null | grep -i "nbclient\|nbconvert\|ipykernel"
grep -n "nbconvert\|nbclient\|papermill\|ExecutePre" tools/entry.py | head
mkdir -p t; cp entries/kamps-2025/affordance.py t/; cp test.ipynb t/; cd t; time JUPYTER_PATH= uv run --no-project --python 3.13 --with nbclient --with ipykernel true 2>&1 | tail -1
../v13/bin/python - <<'E'
try:
  import nbclient,ipykernel;print("have")
except Exception as e:print(e)
E
```

```
67:HARNESS = ["ipykernel", "nbconvert"]      # needed to execute, not part of the entry
648:    # nbconvert cannot pick up some other "python3" kernel (a user's or a conda install's).
663:            [str(python), "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
Installed 37 packages in 61ms

real	0m0.558s
user	0m0.297s
sys	0m0.295s
No module named 'nbclient'
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/t; uv pip install -q --python ../v13/bin/python nbconvert ipykernel 2>&1 | tail -2; export PATH=$TMPDIR/w/v13/bin:$PATH IPYTHONDIR=$TMPDIR/ipy JUPYTER_RUNTIME_DIR=$TMPDIR/jr JUPYTER_DATA_DIR=$TMPDIR/jd; python -m ipykernel install --prefix $TMPDIR/w/v13 --name python3 >/dev/null 2>&1; time python -m jupyter nbconvert --to notebook --execute test.ipynb --output ex.ipynb 2>&1 | tail -25
cat > ../dump.py <<'E'
import nbformat,sys,base64,os
nb=nbformat.read(sys.argv[1],4);d=sys.argv[2];os.makedirs(d,exist_ok=True);n=0
for c in nb.cells:
  if c.cell_type!="code":continue
  t=(c.metadata.get("tags")or["-"])[0]
  for o in c.outputs:
    if "text" in o:
      if len(sys.argv)<4 or not t.startswith("claim:f") : print("##",t,o.get("name"),"\n",o.text[:5000])
    if "data" in o and "image/png" in o.data:
      n+=1;open(f"{d}/{n:02d}_{t.replace(':','_')}.png","wb").write(base64.b64decode(o.data["image/png"]))
print(n,"images")
E
python ../dump.py ex.ipynb img x; date -u
```

```
[NbConvertApp] Converting notebook test.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 2102027 bytes to ex.ipynb

real	2m19.947s
user	2m51.919s
sys	0m2.119s
## sanity stdout 
  sub  EXP_runs  LOC_runs     EXP_volumes LOC_volumes movies_per_condition  mean_FD_mm  max_disp_mm  spikes compcor
1001         6         3             228         158                24-28       0.247         0.74      91  63-109
1002         6         3 203 232 233 235 159 162 168                24-28       0.148         0.91      54   57-88
1003         8         3             235         158                33-37       0.149         0.72      19  70-104
1004         8         3             235         158                33-37       0.165         2.63      75  56-100
1005         8         3             235         158                32-37       0.205         1.72     135   49-83
1006         8         3             235         158                33-36       0.212         3.71     181   25-99
1007         5         1             235         158                20-24       0.276         4.63     250  60-104
1008         8         3             233      94 158                33-37       0.139         1.64      54   45-95
1010         8         3             235         158                33-37       0.135         0.38       4  70-111
1011         8         3             235         158                33-37       0.211         1.35     127  54-100
1012         5         3             235         158                20-23       0.278         1.11     191   62-99
[... 259 more lines not kept]
```

**Agent**

The notebook runs end to end on the saved per-participant results, and its numbers match my earlier pass. Next I'll check the plots.

**Agent calls Bash**

```bash
cd $TMPDIR/w/t; ls img | head -60 | tr '\n' ' '; python - <<'E'
import matplotlib;matplotlib.use("Agg")
import matplotlib.image as I,matplotlib.pyplot as plt,glob
fs=sorted(glob.glob("img/*.png"))
def sheet(L,nc,out,w=7,h=2.6):
  nr=-(-len(L)//nc);f,a=plt.subplots(nr,nc,figsize=(w*nc,h*nr),squeeze=False)
  for x in a.ravel():x.axis("off")
  for x,p in zip(a.ravel(),L):x.imshow(I.imread(p),interpolation="antialiased")
  plt.subplots_adjust(0,0,1,1,.01,.02);f.savefig(out,dpi=95);plt.close()
sheet(fs[:3],1,"s0.png",13,3.5)
sheet(fs[3:21],2,"s1.png");sheet(fs[21:39],2,"s2.png");sheet(fs[39:],2,"s3.png")
E
```

```
Exit code 1
01_sanity.png 02_finding-clock-steps.png 03_claim_stimulus-code-link.png 04_claim_fig3b-affordance-overall-opa.png 05_claim_fig3b-affordance-overall-ppa.png 06_claim_fig3b-affordance-overall-mpa-absent.png 07_claim_fig3b-affordance-overall-regions.png 08_claim_fig3b-affordance-generalize-opa.png 09_claim_fig3b-affordance-generalize-ppa.png 10_claim_fig3b-affordance-generalize-mpa-absent.png 11_claim_fig3b-affordance-generalize-regions.png 12_claim_fig4a-doors-opa.png 13_claim_fig4a-doors-ppa-mpa-absent.png 14_claim_fig4a-doors-regions.png 15_claim_fig3b-affordance-evc-absent.png 16_claim_fig3b-affordance-opa-evc-no-difference.png 17_claim_fig4a-doors-evc-absent.png 18_claim_fig4a-doors-opa-evc.png 19_claim_fig5b-texture-all-regions.png 20_claim_fig5b-texture-evc-stronger.png 21_claim_fig3b-egomotion-overall-scene-regions.png 22_claim_fig3b-egomotion-overall-regions-no-difference.png 23_claim_fig3b-egomotion-generalize-opa-ppa.png 24_claim_fig3b-egomotion-generalize-mpa-absent.png 25_claim_fig3b-egomotion-generalize-regions-no-difference.png 26_claim_fig4b-forward-scene-regions.png 27_claim_fig4b-forward-regions.png 28_claim_fig4c-turns-scene-regions.png 29_claim_fig4c-turns-regions-no-difference.png 30_claim_fig3b-egomotion-overall-evc.png 31_claim_fig3b-egomotion-generalize-evc-absent.png 32_claim_fig3b-egomotion-opa-evc-no-difference.png 33_claim_fig4b-forward-evc.png 34_claim_fig4b-forward-opa-evc-no-difference.png 35_claim_fig4c-turns-evc-absent.png 36_claim_fig4c-turns-opa-evc.png 37_claim_fig6b-conflict-opa-ppa.png 38_claim_fig6b-conflict-mpa-evc-absent.png 39_claim_fig6b-conflict-regions-no-difference.png 40_claim_fig6c-contralateral-opa.png 41_claim_fig6c-ipsilateral-opa-absent.png 42_claim_fig6c-contralateral-ppa-mpa.png 43_claim_fig6c-ipsilateral-ppa-mpa-absent.png 44_claim_fig6c-field-by-region-absent.png 45_claim_fig6c-contralateral-evc-reversed.png 46_claim_fig6c-ipsilateral-evc-absent.png 47_claim_figs2a-two-doors-absent.png 48_claim_figs2b
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t/s0.png"
}
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t/s1.png"
}
```

```
File does not exist. Note: your current working directory is
```

**Agent calls Bash**

```bash
cd $TMPDIR/w/t; cat > ../sheet.py <<'E'
import matplotlib,sys;matplotlib.use("Agg")
import matplotlib.image as I,matplotlib.pyplot as plt,glob
fs=sorted(glob.glob("img/*.png"))
def sheet(L,nc,out,w=7,h=2.6):
  nr=-(-len(L)//nc);f,a=plt.subplots(nr,nc,figsize=(w*nc,h*nr),squeeze=False)
  for x in a.ravel():x.axis("off")
  for x,p in zip(a.ravel(),L):x.imshow(I.imread(p),interpolation="antialiased")
  plt.subplots_adjust(0,0,1,1,.01,.02);f.savefig(out,dpi=95);plt.close()
sheet(fs[:3],1,"s0.png",13,3.5)
sheet(fs[3:21],2,"s1.png");sheet(fs[21:39],2,"s2.png");sheet(fs[39:],2,"s3.png")
E
../v13/bin/python ../sheet.py; ls s?.png
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t/s0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t/s1.png"
}
```

```
s0.png
s1.png
s2.png
s3.png
Shell cwd was reset to
```

Result: no output.

Result: no output.

**Message**

[Image: original 1330x2223, displayed at 1197x2000. Multiply coordinates by 1.11 to map to original image.]

**Agent**

The plots agree with the printed numbers. I need to fix two cosmetic faults: overlapping tick labels and panel titles. Then I'll write the README and start the full run.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("text.py").read()
def R(a,b):
  global s
  assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
R('a.set_xscale("log"); a.set_ylim','a.set_xscale("log"); a.xaxis.set_minor_formatter(plt.NullFormatter()); a.set_ylim')
R('a.set_title(s + (": runs " + ", ".join(map(str, steps[s])) + " in orange" if s in steps else ": a participant without a step"))','a.set_title(s + (" (orange: run " + ", ".join(map(str, steps[s])) + ")" if s in steps else " (no step)"), fontsize=8)')
R("when the retained set was seen to take 40 to 70 regressors per run","when the retained set was seen to take many regressors (14 to 119 per run)")
R('''for n in af.MOVIES:
    print("  OSF", *osf(n), "| named in the events files:", n in names)''','''print("\\n".join(f"  OSF {osf(n)[0]}, sha256 as pinned: {osf(n)[1]}, named in the events files: {n in names}" for n in af.MOVIES))''')
R('''for s, task, r in (("1002", "EXP", 1), ("1008", "LOC", 1), ("1003", "EXP", 1), ("1003", "LOC", 1)):''','''# No plot: each problem is a single number.
for s, task, r in (("1002", "EXP", 1), ("1008", "LOC", 1), ("1003", "EXP", 1), ("1003", "LOC", 1)):''')
R("the 18 movies checked on OSF have the pinned sha256,","the 18 movies listed on OSF have the pinned sha256 (14 of them are named in the events files),")
open("text.py","w").write(s)
E
mkdir -p mv; while read n u; do [ -s mv/$n ] || { curl -sfL --max-time 30 -o mv/$n "$u" || rm -f mv/$n; } & done < mv.txt; wait; ls mv|wc -l
cat > readme.py <<'E'
import sys;sys.argv=["x","/dev/null"]
exec(open("build.py").read())
E="entries/kamps-2025/README.md"
T=f"""# Kamps, Chen, Kanwisher & Saxe (2025) from OpenNeuro ds005783

Tests the findings of [Kamps et al. (2025)](https://doi.org/10.1162/imag_a_00424) on
[ds005783, snapshot 1.0.1](https://doi.org/10.18112/openneuro.ds005783.v1.0.1), the raw fMRI runs of
a scene localizer and of an experiment with movies of walking through rooms. The dataset holds 15 of
the paper's 16 participants. The paper names another dataset (ds005374), which is an unrelated study.

{SUMMARY}

{SUMMARY2}

Every outcome rests on an assumption, because the paper's regions were drawn by hand and are found by
a rule here.

| Claim | Outcome |
|---|---|
"""+"\n".join(f"| {' '.join(c['statement'].split())} (`{c['id']}`) | {O[out(c['id'])]} |" for c in CL)+"""

Checks that passed: the usable runs equal the preregistration's list, the repetition time is 2 s, every
condition is shown in every participant, and the warped brains fill the MNI mask.

The attempt record, with the reasons and the differences from the paper's method, is
[`attempts/kamps-2025-01.yaml`](../../attempts/kamps-2025-01.yaml).

- `reproduce_kamps_2025.ipynb`: the analysis. It takes about 40 minutes, nearly all of it preprocessing.
- `affordance.py`: loading, preprocessing, the GLMs, the regions, the distances and the criteria. Each
  choice is marked with where it comes from.
"""
open(E,"w").write(T)
E
v13/bin/python readme.py; v13/bin/python build.py
cd  sed -i 's/runtime_minutes: 35/runtime_minutes: 40/' entries/kamps-2025/entry.yaml
python tools/entry.py check entries/kamps-2025 2>&1 | tail; grep -nE "—|–|\brather\b" entries/kamps-2025/* claims/kamps-2025.yaml | grep -v lock | cut -c1-160 | head; grep -n "max_workers\|imeout" tools/entry.py | head -5; rm -rf entries/kamps-2025/__pycache__; date -u
```

```
0
0 error(s)
grep: entries/kamps-2025/__pycache__: Is a directory
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
Sat Jan  2 12:16:15 UTC 2027
```

**Agent**

Launching the full run from a clean environment. It should take about 37 minutes. I'll write the attempt record and the reader's question alongside it.

**Agent calls Bash**

```bash
cd  unset IPYTHONDIR JUPYTER_DATA_DIR; python tools/entry.py all entries/kamps-2025 2>&1 | tail -30; date -u
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > att.py <<'E'
import sys;sys.argv=["x","/dev/null"]
exec(open("build.py").read())
NB="reproduce_kamps_2025.ipynb"
D0=["Preprocessing is done in Python (affordance.py) in place of fMRIPrep 21.0.1 and FSL, which cannot be installed in the locked environment. ANTs registers the T1w image to MNI152NLin6Asym (SyNQuick, where fMRIPrep uses its own ANTs settings) and the BOLD reference to the T1w image, where fMRIPrep uses boundary-based registration. Realignment is this attempt's own. No slice timing or susceptibility correction is applied.",
"The regions are found by a rule and not drawn by hand (assumption). Voxels with scenes over objects at p < 0.001 are divided between OPA, PPA and MPA by the nearest Julian et al. (2012) parcel, and the contiguous cluster with the highest t within 10 mm of the parcel is taken. The paper (Methods, ROI definition) says only that clusters were hand-defined. Other rules are shown as variants.",
"Details the paper leaves open (claims file, O2 to O9) are fixed by assumption. Data smoothed at 6 mm, six motion parameters, CompCor components up to 50% of variance (the set the paper's Functional data preprocessing section describes), events of 2.5 s, one-back repeats as their own regressor, voxels ranked by t, V1 as EVC, room types over all trials. The other values are run in all 256 combinations and change some outcomes, as the notes say.",
"Prewhitening uses FILM's estimate averaged over bins of voxels with similar autocorrelation, in place of FILM's spatial smoothing of it.",
"15 of the paper's 16 participants are in the dataset (1009 is absent). Regions are required to have 50 suprathreshold voxels in each hemisphere (preregistration, Amendment 2), which leaves 13 participants with OPA, 14 with PPA, 12 with MPA and 15 with EVC.",
"The seed of the registrations is shared by all claims, zlib.crc32 of kamps-2025/preprocessing, since one preprocessing serves every claim. The other four seeds add 1000 to 4000.",
"The deposited onsets are used as they are, although they differ from the images' clock by about one repetition time in some runs (see findings). Onsets aligned to V1 are a variant."]
DT="Door sides of codes 11 to 14 come from the stimulus movies and not from the claims file's header, which differs for codes 12 and 14 (asked of a reader)."
turn=lambda i:any(k in i for k in("egomotion-generalize","egomotion-opa-evc","fig6","supp-"))
outs=[]
for c_ in CL:
  i=c_["id"];o=dict(claim=i,outcome=out(i),notebook=NB,output="claim:"+i)
  if i=="stimulus-code-link":
    o["notes"]=LINK_RES.replace("partially reproduced.** ","");o["deviations"]=["The movies' motion and first frames could not be measured in the notebook, because OSF's file server returned errors during this run. The door sides were read from the movies by eye earlier in the run."]
  else:
    n=result(i)
    if i in("fig3b-egomotion-overall-regions-no-difference","fig3b-egomotion-generalize-evc-absent"):
      n+=" The p-values under the five seeds are "+", ".join(pf(j[i][1][0][1]["p"]) for j in res["seeds"]["retained"])+"."
    if i.startswith("fig3b-affordance") and "opa"==i[-3:] or i=="fig3b-affordance-overall-ppa": n+=" Open for the authors: the number of CompCor components, which the paper does not state (see findings)."
    if c_.get("data")=="with_inputs": n+=" The outside input is the V1 map of the Wang et al. (2015) atlas, which only sets where EVC voxels are searched, so a difference comes from the dataset's side or the method."
    o["notes"]=n;o["deviations"]=D0+([DT] if turn(i) else[]);o["assumed"]=True
    if len({j[i][0] for j in res["seeds"]["retained"]})>1:o["seed_sensitive"]=True
  outs.append(o)
P=lambda kind,st,**k:dict(kind=kind,statement=st,**k)
f=lambda name:dict(notebook=NB,output="finding-"+name)
F=[P("metadata_error","The README numbers the conditions as the paper's text does (backward 4 to 6, left turn 7 and 8, right turn 9 and 10, inverted doors 11 to 14), but the codes in the stimulus file names follow the stimulus script (inverted doors 4, 5, 9 and 10, backward 6 to 8, turns 11 to 14). Read with the README, codes 4 to 14 get the wrong content. The names of codes 11 to 14 end in _left or _right, which shows they are the turns.",severity="critical",**f("condition-numbering")),
P("metadata_error","In some experimental runs the events and the volumes are on different clocks. V1's response to the movies fits the deposited onsets best after a shift that jumps by about 1.75 to 2 s, one repetition time, between runs of the same participant. This is run 6 of 1003, runs 7 and 8 of 1004 against 1 to 6, runs 1 and 2 of 1006, run 1 of 1008 and run 1 of 1012. In 1002 all six runs fit best with onsets 1.5 to 2 s earlier. Nothing in the files marks these runs. Question for the data owners: how many volumes were discarded, and which volume is time zero in each run?",severity="critical",**f("clock-steps")),
P("metadata_insufficient","The condition of a trial is given only inside the stimulus file name (stimfile). trial_type holds the room type, and there is no events.json or other key to the codes, so the analysis of the paper needs its stimulus movies or script to name them.",severity="major",**f("condition-key")),
P("metadata_error","Two pairs of events files are byte-identical, run 4 of participants 1006 and 1014 and run 6 of 1002 and 1013, with the same onsets to the hundredth of a second. Separate runs differ in their onsets, so one file of each pair was probably copied. Run 6 of 1013 is excluded for motion. Question for the data owners: which participant does each file belong to?",severity="major",**f("copied-events")),
P("data_missing","The README states 17 participants and the files hold 16. The paper's participant 1009 is absent, and 1001 is not one of the paper's participants (1002 to 1017). participants.tsv lists 6 women among the paper's 15, where the paper reports 9 of 16.",severity="minor",**f("participants")),
P("data_missing","Two runs are shorter than their events. Experimental run 1 of 1002 has 203 volumes (406 s) for events up to 470 s, and localizer run 1 of 1008 has 94 volumes (188 s) for events up to 316 s.",severity="minor",**f("short-runs")),
P("metadata_error","The images differ from the acquisition in the paper. They have 54 slices at 2.2 mm spacing (the paper says 46 slices, 2 mm isotropic), and experimental runs have mostly 235 volumes (the paper says 228).",severity="minor",**f("acquisition")),
P("format_error","Three of 48 localizer events files start with a byte order mark, so a plain reader gives the first column a wrong name. One experimental events file names a movie room2_cond8_A.mov with a trail of plus signs.",severity="minor",**f("byte-order-mark")),
P("methods_unavailable","The hand-drawn clusters of OPA, PPA and MPA are not shared, and the paper does not say how a cluster was cut when it spanned two regions. Question for the authors: can the region masks be shared?"),
P("methods_unavailable","The paper does not say how many CompCor components entered the GLM. With the set fMRIPrep retains, no reading gives door-layout decoding in OPA; with five components, 88 of 128 readings give the overall effect. Question for the authors: how many components were used, and were they the combined or the separate white matter and CSF sets?"),
P("methods_unavailable","The smoothing kernel of the GLM's input, the use of the ICA-AROMA series, the motion regressors, the event duration (2.5 or 3 s), the treatment of one-back repeats, the ranking of voxels, the EVC search space and the room-type model are not stated. Question for the authors: which values were used?"),
P("methods_unavailable","In this attempt contralateral turns raise the response in OPA and PPA only when the four turn conditions are grouped by the side of their open door, and not by the direction of the turn, which gives no increase (Figure 4C). Question for the authors: which condition codes entered the left-turn and right-turn responses of Figure 4C?"),
P("paper_inconsistency","The paper's text numbers the conditions differently from its Figure 2, its preregistration and its stimulus script."),
P("paper_inconsistency","The Data and Code Availability section names OpenNeuro ds005374, an unrelated study of aging. The data are ds005783."),
P("paper_inconsistency","The high-pass filter is printed as 120 Hz, which is impossible at a repetition time of 2 s, and was read as a cutoff of 120 s. The printed degrees of freedom disagree on how many participants have PPA and MPA.")]
osf="OSF component 6mbrc (osf.io/6mbrc), files pinned by sha256 in affordance.py"
A_=dict(schema_version=3,id="kamps-2025-01",datasets=[dict(archive="openneuro",id="ds005783",version="1.0.1",doi="10.18112/openneuro.ds005783.v1.0.1",relation="primary")],
paper="doi:10.1162/imag_a_00424",date="2027-01-02",entry="kamps-2025",
provenance=dict(kind="agent",accountable=dict(name="CatalystNeuro"),agent=dict(harness="Claude Code",model="claude-opus-5-6",protocol="pilot-21"),runner=dict(platform="GitHub Actions",url="https://github.com/encorescience/encore-registry/actions/runs/53272855045")),
inputs=[dict(what="Names and movies of the stimulus conditions, which give the content of the condition codes.",source=osf),
dict(what="Maps of V1 to V3 of the Wang et al. (2015) atlas in MNI space, the search space of EVC.",source="FieldTrip template/atlas/vtpm/vtpm.mat, https://github.com/fieldtrip/fieldtrip at commit 1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80"),
dict(what="Parcels of OPA, PPA and MPA of Julian et al. (2012), used as a guide to each region's location.",source="http://web.mit.edu/bcs/nklab/media/GSS/scene_parcels.zip, pinned by sha256 in affordance.py"),
dict(what="MNI152NLin6Asym T1w template and brain mask at 2 mm.",source="TemplateFlow, tpl-MNI152NLin6Asym, pinned by sha256 in affordance.py"),
dict(what="CSF, edge and out-of-brain masks of ICA-AROMA.",source="https://github.com/maartenmennes/ICA-AROMA at commit 302f30db73759725002f1dcc07e8e0194de6c561")],
outcomes=outs,findings=F)
class Dm(yaml.SafeDumper):
  def ignore_aliases(self,d):return True
open(ROOT+"attempts/kamps-2025-01.yaml","w").write(yaml.dump(A_,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True))
al=[x["id"] for x in CL if turn(x["id"]) and x["id"]!="fig6b-conflict-opa-ppa"]
Q=dict(paper="doi:10.1162/imag_a_00424",questions=[dict(claim="fig6b-conflict-opa-ppa",also=al,asked="2027-01-02",
question="The header's CONDITION NUMBERS give script code 12 as left door, right turn and code 14 as right door, right turn. The stimulus movies show the reverse, code 12 with the right door and code 14 with the left door. Should the header's mapping of text numbers 9 and 10 be exchanged, so that text 9 (left door, right turn) is code 14 and text 10 (right door, right turn) is code 12?",
passage="Claims file header, CONDITION NUMBERS, \"left door right turn 9 (12), right door right turn 10 (14)\"; paper, Figure 2, whose rows give the door side and columns the motion; OSF component 6mbrc, room1_cond12_A_right.mov and room1_cond14_A_right.mov.",
why="The two mappings exchange consistent and inconsistent right turns, which changes every claim on conflict and consistency and the generalization across doors. The attempt names conditions by content, as the criteria do, and uses the movies' door sides. The data support them. In OPA contralateral doors raise the response in turns with the movies' sides ("+tt("turn_door","OPA")+") and not significantly with the header's ("+tt("turn_door_header","OPA")+").")])
open(ROOT+"questions/kamps-2025.yaml","w").write("# Question from attempt kamps-2025-01 about the claims file claims/kamps-2025.yaml.\n"+yaml.dump(Q,Dumper=Dm,sort_keys=False,width=100,allow_unicode=True))
E
v13/bin/python att.py; cd  grep -nE "—|–|\brather\b|\*\*" attempts/kamps-2025-01.yaml questions/kamps-2025.yaml | head; wc attempts/kamps-2025-01.yaml; sed -n 1,75p attempts/kamps-2025-01.yaml; cat questions/kamps-2025.yaml | head -30; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t/s2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t/s3.png"
}
```

```
if "room1_cond1" in n and "cond1_" not in n and "cond10" not in n and all(r is not None for r in ref):
        print(", first frame's correlation with codes 7 and 8:", [round(np.corrcoef(v[0].ravel(), r[0].ravel())[0, 1], 3) for r in ref], end="")
    print()
# 3. Data: does a contralateral door raise the response in turns, under the door sides used and under the header's?
print("door sides used for 11 to 14:", {c: af.DOOR[c] for c in af.TURNS}, " in the claims file's header:", {11: "L", 12: "L", 13: "R", 14: "R"})
keys = {"door": "forward and backward motion (codes 2, 3, 7, 8)", "turn_door": "turns, door sides used here", "turn_door_header": "turns, door sides of the header",
        "turn": "turns, by direction of the turn"}
for k, l in keys.items():
    print(f"  contralateral minus ipsilateral, {l}:", {r: af.show(af.ttest(M0[k][r], "two-sided")) for r in af.REGIONS})
fig, ax = plt.subplots(1, 4, figsize=(13, 2.7), sharey=True)
for a, (k, l) in zip(ax, keys.items()):
    for i, r in enumerate(af.REGIONS):
        v = M0[k][r].dropna().to_numpy()
        a.plot(i + np.linspace(-0.2, 0.2, len(v)), np.sort(v), "o", ms=3.5, color=BLUE, alpha=0.6, mew=0)
        a.plot([i - 0.25, i + 0.25], [v.mean()] * 2, color=ORANGE, lw=2)
    a.axhline(0, color="k", lw=0.7); a.set_xticks(range(4), af.REGIONS); a.set_title(l, fontsize=8)
ax[0].set_ylabel("contra minus ipsi, beta")
fig.suptitle("Response to doors by visual field, participants and mean (orange)", y=1.04); plt.show()
------------------

[... 12 more lines not kept]
```

```
1971  24698 157332 attempts/kamps-2025-01.yaml
schema_version: 3
id: kamps-2025-01
datasets:
- archive: openneuro
  id: ds005783
  version: 1.0.1
  doi: 10.18112/openneuro.ds005783.v1.0.1
  relation: primary
paper: doi:10.1162/imag_a_00424
date: '2027-01-02'
entry: kamps-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-21
[... 87 more lines not kept]
```

Result: no output.

**Message**

[Image: original 1330x2223, displayed at 1197x2000. Multiply coordinates by 1.11 to map to original image.]

Result: no output.

**Message**

[Image: original 1330x2223, displayed at 1197x2000. Multiply coordinates by 1.11 to map to original image.]

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > fix.py <<'E'
import pickle
H="entries/kamps-2025/affordance.py"
def sub(p,L):
  s=open(p).read()
  for a,b in L:
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
  open(p,"w").write(s)
sub(H,[('    ("participant 1001 added", {}, dict(add_1001=True)),\n',''),('def evaluate(S, extra, reading,','def evaluate(S, reading,'),('    if kw.pop("add_1001", False):\n        d = {**extra, **d}\n','')])
sub("text.py",[('print("\n".join(','print("\\\\n".join('),('def get(n):\n    try:\n        return af.movie(n)','def get(n):\n    try:\n        return af.movie(n, tries=1)'),
('jobs["1013"] = dict(extra=(6,))               # an excluded run, read for the data checks only\n',''),
('jobs["1001"] = dict(seeds=af.SEEDS[:1])       # not one of the paper\'s participants: a variant\n',''),
('S, X = {s: ALL[s] for s in SUBS}, {"1001": ALL["1001"]}\nprint','S = {s: ALL[s] for s in SUBS}\nprint'),
('for s in ["1001"] + list(SUBS)}\nS, X = {s: ALL[s] for s in SUBS}, {"1001": ALL["1001"]}','for s in SUBS}\nS = ALL'),
('len(S[s]["betas"]) if s in S else len(X[s]["betas"])','len(S[s]["betas"])'),
('af.evaluate(S, X, reading,','af.evaluate(S, reading,'),('participants kept with fewer voxels, participant 1001 added, and','participants kept with fewer voxels, and')])
r=pickle.load(open("res.pkl","rb"))
if len(r["variants"])==8:
  del r["variants"][5];pickle.dump(r,open("res.pkl","wb"))
E
python3 fix.py && v13/bin/python build.py && v13/bin/python build.py test.ipynb && v13/bin/python readme.py && v13/bin/python att.py
cat > smoke.py <<'E'
import matplotlib;matplotlib.use("Agg")
import nbformat,sys,pickle,time;sys.path.insert(0,"entries/kamps-2025")
f=nbformat.read("entries/kamps-2025/reproduce_kamps_2025.ipynb",4)
for c in f.cells:
  if c.cell_type=="code":compile(c.source,"c","exec")
nb=nbformat.read("test.ipynb",4);g={"__name__":"__main__"};R=pickle.load(open("res.pkl","rb"));t=time.time()
for c in nb.cells:
  if c.cell_type!="code":continue
  s=c.source
  if s.startswith("def one"):
    i=s.index("with ProcessPool");j=s.index("BASEJ =");g.update(GRIDJ=R["grid"],SEEDJ=R["seeds"],VARJ=R["variants"],CONF_B=R["conf_b"]);s=s[:i]+s[j:]
    exec(compile("one_t="+"0","x","exec"),g)
  exec(compile(s,c.source[:40],"exec"),g);g["plt"].close("all")
print("one:",g["one"]((dict(),0,{}))[0]["fig4a-doors-opa"][0]);print("SMOKE OK",time.time()-t,file=sys.stderr)
E
v13/bin/python smoke.py >smoke.out 2>smoke.err; tail -3 smoke.err; tail -1 smoke.out; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/w/fix.py", line 9, in <module>
    sub("text.py",[('print("\n".join(','print("\\\\n".join('),('def get(n):\n    try:\n        return af.movie(n)','def get(n):\n    try:\n        return af.movie(n, tries=1)'),
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ('jobs["1013"] = dict(extra=(6,))               # an excluded run, read for the data checks only\n',''),
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<3 lines>...
    ('len(S[s]["betas"]) if s in S else len(X[s]["betas"])','len(S[s]["betas"])'),
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ('af.evaluate(S, X, reading,','af.evaluate(S, reading,'),('participants kept with fewer voxels, participant 1001 added, and','participants kept with fewer voxels, and')])
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/claude-1001/w/fix.py", line 6, in sub
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
           ^^^^^^^^^^^^^
AssertionError: (0, 'print("\n".join(')
    print("
          ^
SyntaxError: unterminated string literal (detected at line 8)
Sat Jan  2 12:52:38 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("fix.py").read()
s=s.replace("""('print("\\n".join(','print("\\\\\\\\n".join(')""","""(r'print("\\n".join(',r'print("\\\\n".join(')""")
i=s.index("sub(H,");j=s.index('sub("text.py"');s=s[:i]+s[j:]
open("fix.py","w").write(s)
E
grep -n "join(" fix.py | cut -c1-80; python3 fix.py && v13/bin/python build.py && v13/bin/python build.py test.ipynb && v13/bin/python readme.py && v13/bin/python att.py && v13/bin/python smoke.py >smoke.out 2>smoke.err; tail -3 smoke.err; tail -1 smoke.out; date -u
```

```
8:sub("text.py",[(r'print("\n".join(',r'print("\\n".join('),('def get(n):\n    t
Traceback (most recent call last):
  File "/tmp/claude-1001/w/fix.py", line 15, in <module>
    r=pickle.load(open("res.pkl","rb"))
ModuleNotFoundError: No module named 'numpy'
    print("
          ^
SyntaxError: unterminated string literal (detected at line 8)
Sat Jan  2 12:52:43 UTC 2027
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; v13/bin/python -c "
import sys,pickle;sys.path.insert(0,'t')
r=pickle.load(open('res.pkl','rb'));assert len(r['variants'])==8;del r['variants'][5];pickle.dump(r,open('res.pkl','wb'))"
v13/bin/python build.py && v13/bin/python build.py test.ipynb && v13/bin/python readme.py && v13/bin/python att.py && v13/bin/python smoke.py >smoke.out 2>smoke.err; tail -3 smoke.err; tail -1 smoke.out; cd  rm -rf entries/kamps-2025/__pycache__; python tools/entry.py check entries/kamps-2025; grep -rn "1001 added" entries attempts/kamps-2025-01.yaml | head -3; date -u
```

```
SMOKE OK 37.151960611343384
one: reproduced
0 error(s)
Sat Jan  2 12:53:40 UTC 2027
```

**Agent**

Every cell passes the smoke test, and the entry's check reports 0 errors. Starting the rerun at 12:53, with a cutoff at about 13:30 so there's time to finish either way.

**Agent calls Bash**

```bash
cd  timeout 2210 python tools/entry.py all entries/kamps-2025 2>&1 | tail -15; python tools/entry.py handover entries/kamps-2025; ls -la executed/kamps-2025 executed/kamps-2025/handover; date -u
```

```
Installed kernelspec registry-kamps-2025 in executed/kamps-2025/.venv/share/jupyter/kernels/registry-kamps-2025
0 error(s)
pass  reproduce_kamps_2025.ipynb  (2113 s)
wrote executed/kamps-2025/handover
executed/kamps-2025:
total 2040
drwxr-xr-x 4 runner runner    4096 Jan  2 13:29 .
drwxr-xr-x 3 runner runner    4096 Jan  2 12:16 ..
-rw-r--r-- 1 runner runner     315 Jan  2 13:29 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Jan  2 12:53 .venv
drwxr-xr-x 2 runner runner    4096 Jan  2 13:29 handover
-rw-r--r-- 1 runner runner 2062461 Jan  2 13:29 reproduce_kamps_2025.ipynb
-rw-r--r-- 1 runner runner     169 Jan  2 13:29 result.json

executed/kamps-2025/handover:
total 2140
drwxr-xr-x 2 runner runner    4096 Jan  2 13:29 .
drwxr-xr-x 4 runner runner    4096 Jan  2 13:29 ..
-rw-r--r-- 1 runner runner   63092 Jan  2 13:29 affordance.py
-rw-r--r-- 1 runner runner   85401 Jan  2 13:29 kamps-2025.yaml
[... 2 more lines not kept]
```

**Agent**

It passed at 13:29. Now a quick comparison of the executed numbers with the text, plus a look at the executed plots.

**Agent calls Bash**

```bash
cd $TMPDIR/w/t; rm -rf img; X= cat > ../cmp2.py <<'E'
import nbformat,re,sys
nb=nbformat.read(sys.argv[1],4);bad=n=0
for a,b in zip(nb.cells,nb.cells[1:]):
  t=(a.metadata.get("tags")or[""])[0] if a.cell_type=="code" else ""
  if not t.startswith("claim:"):continue
  o="".join(x.get("text","") for x in a.outputs)
  T=re.findall(r"(?:t\(\d+\)|F\([\d., ]+\)) = (-?[\d.]+)",b.source);n+=len(T)
  m=[x for x in T if f"= {x}," not in o]
  w=re.match(r"\*\*Result: ([a-z ]+)\.",b.source)[1].replace(" ","_")
  if t!="claim:stimulus-code-link" and "main reading: "+w not in o:m.append(w)
  if m:bad+=1;print(t,m)
  if "link" in t:print(re.findall(r"\d+ of 18 movies.*",o))
  if "compcor" in t:pass
print(n,"statistics,",bad,"cells differ")
E
../v13/bin/python ../cmp2.py $X/executed/kamps-2025/reproduce_kamps_2025.ipynb; ../v13/bin/python ../dump.py $X/executed/kamps-2025/reproduce_kamps_2025.ipynb img x | tail -1; ../v13/bin/python ../sheet.py; cd $X; python tools/entry.py check entries/kamps-2025; git status --short | head; date -u
```

```
claim:stimulus-code-link ['4.11', '4.78', '1.68', '3.09', '0.59']
["0 of 18 movies read from OSF; ['room1_cond1_A.mov: HTTP Error 500: INTERNAL SERVER ERROR']"]
claim:fig3b-affordance-overall-opa ['0.48']
claim:fig3b-affordance-overall-ppa ['-0.33', '0.48']
claim:fig3b-affordance-overall-regions ['0.48', '1.81']
claim:fig3b-affordance-generalize-opa ['0.18']
claim:fig3b-affordance-generalize-ppa ['0.05', '0.18']
claim:fig3b-affordance-generalize-mpa-absent ['0.31']
claim:fig3b-affordance-generalize-regions ['0.34']
claim:fig4a-doors-opa ['4.11']
claim:fig4a-doors-ppa-mpa-absent ['3.23']
claim:fig4a-doors-regions ['7.23', '10.10', '3.56', '7.04']
claim:fig3b-affordance-evc-absent ['-1.28']
claim:fig3b-affordance-opa-evc-no-difference ['0.70', '0.32']
claim:fig4a-doors-evc-absent ['0.46']
claim:fig4a-doors-opa-evc ['7.80']
claim:fig5b-texture-all-regions ['0.38', '9.78']
claim:fig5b-texture-evc-stronger ['40.93', '48.92', '51.41']
claim:fig3b-egomotion-overall-scene-regions ['-0.18', '1.93']
claim:fig3b-egomotion-overall-regions-no-difference ['3.33']
[... 46 more lines not kept]
```

**Agent**

The outcomes all agree, but many of the statistics in the text differ from what this run printed. The record has to match the executed run, so I'm rebuilding every number from its printed output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; X= cat > exres.py <<'E'
import nbformat,re,pickle
nb=nbformat.read("executed/kamps-2025/reproduce_kamps_2025.ipynb",4)
def ps(s):
  m=re.match(r"\s*(.*?) t\((\d+)\) = (-?[\d.]+), p = ([\d.e-]+), mean (\S+),",s)
  if m:return m[1],dict(t=float(m[3]),df=int(m[2]),p=float(m[4]),mean=float(m[5]))
  m=re.match(r"\s*(.*?) F\(([\d.]+), ([\d.]+)\) = ([\d.]+), p = ([\d.e-]+)",s)
  return m[1],dict(F=float(m[4]),df1=float(m[2]),df2=float(m[3]),p=float(m[5]))
E={};link=""
for c in nb.cells:
  t=(c.metadata.get("tags")or[""])[0]
  if c.cell_type!="code" or not t.startswith("claim:"):continue
  o="".join(x.get("text","") for x in c.outputs);i=t[6:]
  if "link" in i:link=o;continue
  L=o.split("\n");a=next(k for k,l in enumerate(L) if "participants above" in l)
  d=dict(base=(L[0].split(": ")[1],[ps(l) for l in L[1:a]]))
  d["seeds"]=re.findall(r"'(\w+)'",next(l for l in L if l.startswith("five reg")))
  d["ps"]=re.findall(r"[\d.e-]+",next(l for l in L if l.startswith("   p,")).split("[")[1])
  d["cnt"]={k:list(map(int,v)) for k,*v in re.findall(r"(retained|five): (\d+)/(\d+)/(\d+)",next(l for l in L if l.strip().startswith("comps ")))}
  v=L.index("variants:");d["var"]=[l.split(";")[0].rsplit(": ",1)[1] for l in L[v+1:v+8]]
  if any("other reading" in l for l in L):
    k=next(k for k,l in enumerate(L) if "other reading" in l);d["conf"]=(L[k].rsplit(" ",1)[1],[ps(l) for l in L[k+1:] if l.strip()])
  E[i]=d
LT={}
for k,key in (("forward and backward motion","door"),("turns, door sides used","turn_door"),("turns, door sides of","turn_door_header")):
  l=next(x for x in link.split("\n") if "ipsilateral, "+k in x)
  for r,a,b,p in re.findall(r"'(\w+)': 't\((\d+)\) = (-?[\d.]+), p = ([\d.e-]+)",l):LT[key,r]=(a,b,float(p))
pickle.dump((E,LT),open("E.pkl","wb"))
old=pickle.load(open("res.pkl","rb"))["seeds"]["retained"][0]
print("outcome changes",[(i,old[i][0],d["base"][0]) for i,d in E.items() if d["base"][0]!=old[i][0]])
df=sorted(((abs(r.get("t",r.get("F"))-q.get("t",q.get("F"))),i,l) for i,d in E.items() for (l,r),(_,q) in zip(d["base"][1],old[i][1])),reverse=True);print(df[:5]);print({i:d["seeds"] for i,d in E.items() if len(set(d["seeds"]))>1});print(E["fig3b-affordance-overall-opa"]["cnt"],E["fig3b-affordance-generalize-opa"]["cnt"],[(E[i]["var"][-1]) for i in E if i in("fig3b-affordance-overall-opa","fig3b-affordance-generalize-opa","fig3b-affordance-overall-ppa","fig3b-affordance-generalize-ppa")])
E
PYTHONPATH=t v13/bin/python exres.py
python3 - <<'E'
s=open("text.py").read()
s+='''
EX,LTT=pickle.load(open("E.pkl","rb"))
def cnt(i,c):return dict(zip("RPN",EX[i]["cnt"][c]))
def result(i):
  d=EX[i];o,T=d["base"];w=lambda x:x.replace("_"," ")
  s="; ".join(f1(l,r) for l,r in T)+"."
  s+=" All five registration seeds give this outcome." if len(set(d["seeds"]))==1 else " The outcome depends on the registration seed: "+", ".join(map(w,d["seeds"]))+" in order (p of the first test "+", ".join(d["ps"])+")."
  s+=f" Of the 128 readings with the retained CompCor set, {words(cnt(i,'retained'))}; of the 128 with five components, {words(cnt(i,'five'))}."
  v=[f"{n} ({w(x)})" for n,x in zip(VN,d["var"]) if x!=o]
  if v:s+=" Variants that change the outcome are: "+"; ".join(v)+"."
  if "conf" in d:s+=" Leaving out the pairs of a condition with itself, the other reading the criterion names, gives "+w(d["conf"][0])+" ("+"; ".join(f1(l,r) for l,r in d["conf"][1])+")."
  return s+(" "+EXTRA[i] if i in EXTRA else "")
base={i:d["base"] for i,d in EX.items()}
_o=tt
def tt(k,r):
  a,b,p=LTT[k,r];return f"t({a}) = {b}, p = {pf(p)}"
for k,r in LTT:LINK_RES=LINK_RES.replace(_o(k,r),tt(k,r))
'''
s=s.replace("88 of 128",'''@@''') if 0 else s
open("text.py","w").write(s)
a=open("att.py").read()
import re
i=a.index("    if i in(\"fig3b-egomotion-overall-regions");j=a.index("    if i.startswith(\"fig3b-affordance\")")
a=a[:i]+a[j:]
a=a.replace('if len({j[i][0] for j in res["seeds"]["retained"]})>1','if len(set(EX[i]["seeds"]))>1')
open("att.py","w").write(a)
E
v13/bin/python att.py && v13/bin/python build.py && v13/bin/python readme.py; cd $X; python tools/entry.py check entries/kamps-2025; grep -c "outcome:" attempts/kamps-2025-01.yaml; rm -rf entries/kamps-2025/__pycache__; $TMPDIR/w/v13/bin/python $TMPDIR/w/cmp2.py executed/kamps-2025/reproduce_kamps_2025.ipynb | tail -1; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t/s0.png"
}
```

```
outcome changes []
[(0.7244631707551861, 'fig5b-texture-evc-stronger', 'EVC-MPA'), (0.6302544535424079, 'figs3b-inverted-door-direction', 'OPA-EVC'), (0.6224876559648536, 'fig5b-texture-evc-stronger', 'EVC-PPA'), (0.5591103924149294, 'fig5b-texture-evc-stronger', 'EVC-OPA'), (0.378730041591381, 'fig4a-doors-opa-evc', 'OPA-EVC')]
{'fig3b-egomotion-overall-regions-no-difference': ['reproduced', 'reproduced', 'not_reproduced', 'reproduced', 'reproduced'], 'fig3b-egomotion-generalize-evc-absent': ['reproduced', 'not_reproduced', 'reproduced', 'reproduced', 'reproduced'], 'figs4-affordance-forward-vs-backward-absent': ['reproduced', 'reproduced', 'reproduced', 'partially_reproduced', 'reproduced']}
{'retained': [0, 0, 128], 'five': [88, 0, 40]} {'retained': [0, 0, 128], 'five': [36, 0, 92]} ['reproduced', 'reproduced', 'reproduced', 'reproduced']
0 error(s)
54
127 statistics, 51 cells differ
Sat Jan  2 13:30:38 UTC 2027
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
s=open("att.py").read()
a='"The deposited onsets are used'
assert s.count(a)==1
s=s.replace(a,'"The numbers are those of the executed run. An earlier run of the same analysis, while preparing, gave slightly different statistics (by at most 0.73 in F and less in most tests) and the same outcomes; the cause was not traced.",\n'+a)
open("att.py","w").write(s)
E
v13/bin/python att.py; cd  python tools/entry.py check entries/kamps-2025; grep -c "assumed: true" attempts/kamps-2025-01.yaml; grep "seed_sensitive" -c attempts/kamps-2025-01.yaml; grep -A3 "claim: fig4a-doors-opa$" -A6 attempts/kamps-2025-01.yaml|tail -3; date -u
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t/s1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t/s2.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/t/s3.png"
}
```

```
0 error(s)
53
3
  notes: OPA t(12) = 4.16, p = 6.6e-04. All five registration seeds give this outcome. Of the 128 readings
    with the retained CompCor set, 128 reproduce; of the 128 with five components, 128 reproduce.
  deviations:
Sat Jan  2 13:30:57 UTC 2027
```

Result: no output.

**Message**

[Image: original 1330x2223, displayed at 1197x2000. Multiply coordinates by 1.11 to map to original image.]

Result: no output.

**Message**

[Image: original 1330x2223, displayed at 1197x2000. Multiply coordinates by 1.11 to map to original image.]

Result: no output.

**Message**

[Image: original 1330x2223, displayed at 1197x2000. Multiply coordinates by 1.11 to map to original image.]

**Agent**

The kamps-2025 attempt is complete: all 53 claims were tested, with 27 reproduced, 9 partially reproduced and 17 not reproduced. I added one link claim, which holds only in part. The full run passed, the entry check reports 0 errors, and the handover is built. Nothing is committed.

After the run I corrected the result text in the notebook, so its stamp no longer matches the executed copy and the next `run` will execute everything again. The code cells did not change.

## 1. Outcomes

| Outcome | Claims |
|---|---|
| Reproduced (27) | `fig3b-affordance-`: overall-mpa-absent, generalize-mpa-absent, evc-absent, opa-evc-no-difference<br>`fig4a-doors-`: opa, evc-absent, opa-evc<br>`fig5b-texture-evc-stronger`<br>`fig3b-egomotion-`: overall-regions-no-difference\*, generalize-mpa-absent, generalize-regions-no-difference, overall-evc, generalize-evc-absent\*, opa-evc-no-difference<br>`fig4b-forward-opa-evc-no-difference`<br>`fig4c-turns-regions-no-difference`<br>`fig6b-conflict-`: mpa-evc-absent, regions-no-difference<br>`fig6c-`: contralateral-opa, ipsilateral-opa-absent, contralateral-ppa-mpa, ipsilateral-ppa-mpa-absent, ipsilateral-evc-absent<br>`figs2a-two-doors-absent`<br>`figs2b-affordance-forward-only-absent`<br>`figs4-affordance-forward-vs-backward-absent`\*<br>`supp-consistent-overall-opa-evc` |
| Partially reproduced (9) | `fig4a-doors-`: ppa-mpa-absent, regions<br>`fig5b-texture-all-regions`<br>`fig3b-egomotion-`: overall-scene-regions, generalize-opa-ppa<br>`fig6b-conflict-opa-ppa`<br>`figs3b-`: inverted-door-direction, generalize-distractor<br>`figs4-forward-backward-patterns` |
| Not reproduced (17) | `fig3b-affordance-overall-`: opa, ppa, regions<br>`fig3b-affordance-generalize-`: opa, ppa, regions<br>`fig4b-forward-`: scene-regions, regions, evc<br>`fig4c-turns-`: scene-regions, evc-absent, opa-evc<br>`fig6c-`: field-by-region-absent, contralateral-evc-reversed<br>`figs3b-other-layout`<br>`figs4-left-right-patterns`<br>`supp-consistent-overall-regions` |
| Link claim, partially reproduced | `stimulus-code-link` |

\* The outcome changes under one of the five registration seeds.

- **What holds up:** OPA responds more to contralateral doors. It also responds more to contralateral turns when the open door is on the side of the turn.
- **What fails:** the paper's main result, door-layout decoding in OPA, does not appear in any of the 128 readings that use fMRIPrep's retained CompCor set.
- **How firm that failure is:** with five CompCor components, overall decoding in OPA appears in 88 of 128 readings. With onsets also aligned to V1, all four OPA and PPA decoding claims reproduce. I added the five-component option after seeing the first results, so it decides no outcome.
- **Weak evidence:** many of the reproduced claims say an effect is absent, which a noisier analysis would also show.

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Critical:** the README's condition numbers do not match the codes in the files.
- **Critical:** in five participants, the onsets shift against the images by about one TR (2 s) between runs.
- **Major:** a trial's condition appears only in its stimulus file name, with no key.
- **Major:** two pairs of participants share byte-identical events files (1006 and 1014 run 4; 1002 and 1013 run 6).
- **Minor:**
  - Participant 1009 is missing, and 1001 is not one of the paper's participants.
  - Two runs are shorter than their events.
  - The slice count and run length differ from the paper.
  - Three events files start with a byte order mark.

**Assumptions:** all 53 outcomes rest on finding the regions by a rule, because the paper's were drawn by hand. OPA was found in 13 participants, PPA in 14, MPA in 12 and EVC in 15.

**Questions for the paper's authors**
- Can you share the region masks?
- How many CompCor components were used?
- What were the smoothing, motion, event-duration, one-back, voxel-ranking, EVC and room-model settings?
- Which condition codes went into Figure 4C? The contralateral effect appears here only when turns are grouped by door side.

**Question for a reader:** the claims file header appears to swap the door sides of codes 12 and 14. I used the sides seen in the stimulus movies, and OPA's response to doors supports them.

## 3. Protocol points

1. **Seeds:** the protocol wants one seed per claim, but one preprocessing serves every claim. I used one shared seed plus four more.
2. **Unavailable software:** there is no rule for when fMRIPrep and FSL cannot be installed. I reimplemented the steps in Python and did not block the claims.
3. **Late alternatives:** it does not say how to treat an option added after seeing results. I show it and keep it out of the outcomes.
4. **Input that goes offline mid-run:** this is not covered. I marked the link claim partial.
5. **Text corrections:** any change to result text invalidates the run stamp, which is costly for a 35-minute notebook.
6. **Runtime:** the ten-minute target is not realistic for raw fMRI.

## 4. Runtime and failures

- **Runtime:** the final run took 2,113 s (about 35 minutes).
- **Failed first run:** it stopped after 2,130 s on a typo I had introduced. To fit the rerun in, I dropped the variant that adds participant 1001.
- **Stimulus movies:** OSF returned HTTP 500 from about noon, so the notebook read 0 of 18. I had read the door sides by eye earlier in the session, and the notebook does not show that.
- **Not exactly repeatable:** the final run's statistics differ slightly from my preparatory run (at most 0.73 in F). No main outcome changed, but one more claim became seed-sensitive. I did not trace the cause. The record uses the final run's numbers.
- **Plots:** I looked at all of them in the executed copy. The registration figure has one empty panel, which is cosmetic.

## End of run

113 turns, 275 minutes, $10.57 at API prices, result: success.
