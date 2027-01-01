# oosterwijk-2017 · author-answers · run 53054043808

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md; ls -R entries/oosterwijk-2017 paper questions | head -100
```

**Agent calls Bash**

```bash
cat questions/oosterwijk-2017.yaml; git log --stat -3 | head -60; ls; ls claims 2>/dev/null | head
```

```
<persisted-output>
Output too large (50.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f00867f8-e069-4de3-8ade-669225463ff3/tool-results/bmog9tcbb.txt

Preview (first 2KB):
Thu Dec 31 23:26:08 UTC 2026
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

```
# Questions from attempt oosterwijk-2017-01 (author, 2026-12-31) about the claims file
# claims/oosterwijk-2017.yaml. Each is asked under docs/protocol.md, author, step 1.6. The claims were tested
# as the file has them, apart from the split of subjects, which the dataset fixes.
dataset: openneuro:ds002547
paper: doi:10.1093/scan/nsx037
questions:
- claim: tables3-no-session-effect
  asked: 2026-12-31
  question: The statistics and the criterion give 14 subjects in session 1 and 6 in session 2. The column
    Session of Supplementary Table 3 holds 1 for 13 subjects and 2 for 7. Should the counts be 13 and 7?
  passage: Supplementary Table 3, columns Session and Cross-analysis precision, and its note, "t(18) =
    1.73, p = 0.10". A t-test on the table's rows split 13 against 7 gives the printed t of 1.73.
  why: The split decides the test. The dataset's participants.tsv also gives 13 and 7, and the attempt uses
    that split. With 14 against 6 one subject would have to change group.
  answered: 2026-12-31
  answer: >-
    Changed. The column Session of Supplementary Table 3 holds 2 for seven subjects (1, 2, 4, 6, 8, 10
    and 12) and 1 for the other thirteen, so the claims file miscounted. The note prints "t(18) = 1.73,
    p = 0.10" for this column. An equal-variance t-test on the table's cross-analysis scores gives
    t = 1.73 with 13 against 7, and moving any one of the seven to session 1 gives a t
[... 101 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## Author/,/^## Verif/' docs/protocol.md | head -c 28000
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
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 451 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR entries/oosterwijk-2017 paper | head -60; grep -rn "tables3-no-session\|14 .*session\|13 .*session\|questions/" entries/oosterwijk-2017 attempts/oosterwijk-2017-01.yaml claims/oosterwijk-2017.yaml --include=*.py --include=*.md --include=*.yaml --include=*.ipynb | cut -c1-400; ls summaries | grep oost
```

```
entries/oosterwijk-2017:
total 316
drwxr-xr-x   2 runner runner  4096 Dec 31 23:17 .
drwxr-xr-x 759 runner runner 28672 Dec 31 23:17 ..
-rw-r--r--   1 runner runner  4122 Dec 31 23:17 README.md
-rw-r--r--   1 runner runner  1203 Dec 31 23:17 entry.yaml
-rw-r--r--   1 runner runner 23241 Dec 31 23:17 optimization_set.ipynb
-rw-r--r--   1 runner runner    81 Dec 31 23:17 requirements.in
-rw-r--r--   1 runner runner 82585 Dec 31 23:17 requirements.lock.txt
-rw-r--r--   1 runner runner 43165 Dec 31 23:17 sharedstates.py
-rw-r--r--   1 runner runner 49836 Dec 31 23:17 standard_space_maps.ipynb
-rw-r--r--   1 runner runner 57348 Dec 31 23:17 within_subject_decoding.ipynb

paper:
total 632
drwxr-xr-x  2 runner runner   4096 Dec 31 23:25 .
drwxr-xr-x 20 runner runner   4096 Dec 31 23:26 ..
-rw-r--r--  1 runner runner 589487 Dec 31 23:25 10.1093-scan-nsx037.supp-nsx037_supp.docx
-rw-r--r--  1 runner runner  48993 Dec 31 23:25 10.1093-scan-nsx037.txt
entries/oosterwijk-2017/optimization_set.ipynb:10:    "This notebook tests the claims on the 13 optimization sessions (Supplementary Figures 2 and 3).\n",
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/oosterwijk-2017-01.yaml
```

```
<persisted-output>
Output too large (78.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f00867f8-e069-4de3-8ade-669225463ff3/tool-results/bywxmzkfe.txt

Preview (first 2KB):
schema_version: 3
id: oosterwijk-2017-01
datasets:
- archive: openneuro
  id: ds002547
  version: 1.1.0
  doi: 10.18112/openneuro.ds002547.v1.1.0
  relation: primary
paper: doi:10.1093/scan/nsx037
date: 2026-12-31
entry: oosterwijk-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,80p attempts/oosterwijk-2017-01.yaml | tail -5; sed -n 305,345p attempts/oosterwijk-2017-01.yaml; echo =====; tail -140 attempts/oosterwijk-2017-01.yaml; echo ====; sed -n 325,362p claims/oosterwijk-2017.yaml; echo; cat entries/oosterwijk-2017/README.md entries/oosterwijk-2017/entry.yaml; sed -n 639,680p docs/protocol.md; ls -la executed/oosterwijk-2017 2>&1
```

```
Exit code 2
  - The high-pass filter, confounds and derivatives are not given by the paper (O1 and O2). Four readings
    were run, the base (100 s, nothing added) and one change at a time (no filter, six motion parameters,
    temporal derivatives), and all give this outcome.
  - 400 iterations a subject for the main reading and 300 for the others, where the paper ran 100 000.
    The spread over five seeds gives the Monte Carlo error.
    1300 permutations and its code 1000 iterations in each. A shorter permutation run has a wider null,
    which makes the test stricter. p below 0.001 cannot be shown by counting. Permuted fits use a looser
    solver tolerance (0.05), whose effect is printed in the checks cell. The null was not repeated under
    the four other seeds; its four quarters are given.
  - All claims on the self-to-other analysis use one analysis, with the seed of fig3-self-above-chance.
  assumed: true
  seed_sensitive: true
- claim: tables3-no-session-effect
  outcome: not_reproduced
  notebook: within_subject_decoding.ipynb
  output: claim:tables3-no-session-effect
  notes: 'The 13 subjects tested in their first session score higher in the cross-analysis than the 7
    tested in their second, by 0.157 (95% interval 0.054 to 0.259; t(18) = 3.21, p = 0.005). The sign
    is the paper''s (t = 1.73), the size is larger. All five seeds give p of 0.007 or less. This rests
[... 143 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/oosterwijk-2017; python3 - <<'E'
import json
nb=json.load(open('within_subject_decoding.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if 'session' in s: print('#####',i,c['cell_type'],c['metadata'].get('tags'));print(s[:7000])
E
cd ../..; ls transcripts | grep oost; git status --short | head; git log --oneline -3; git log --oneline -- claims/oosterwijk-2017.yaml
```

```
##### 0 markdown None
# Shared states (Oosterwijk et al. 2017): decoding within subjects, validation set

This notebook tests the self-analysis, the cross-analysis and the other-to-self analysis (Figure 3, Supplementary Figures 5 to 7, Supplementary Table 3), and holds the checks of the dataset's description.

Paper: Oosterwijk, Snoek, Rotteveel, Barrett and Scholte (2017), Shared states: using MVPA to test neural overlap between self-focused emotion imagery and other-focused emotion
understanding, Social Cognitive and Affective Neuroscience, doi:10.1093/scan/nsx037.

Dataset: `openneuro:ds002547/1.1.0`, doi:10.18112/openneuro.ds002547.v1.1.0. The paper cites no version. 1.1.0 is the most recent published snapshot, and it holds the fMRIPrep output this
analysis starts from. Files are read anonymously into memory at the address of their version. The `id` of each file read is printed in the second code cell.

The claims file (`claims/oosterwijk-2017.yaml`) was written from the article text of PubMed Central (PMC5490677), its supplement, and the authors' code: lukassnoek/SharedStates at 8be60c7c
and lukassnoek/skbold at 8f791d72. Labels such as O1 and V1 (open details and variants) are those of its opening comment.

| Claim | Status | Where |
|---|---|---|
| `fig3-self-above-chance` | tested | this notebook |
| `fig3-self-precision-values` | tested | this notebook |
| `fig3-cross-above-chance` | tested | this notebook |
| `fig3-cross-precision-values` | tested | this notebook |
[... 214 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,60p claims/oosterwijk-2017.yaml; sed -n 318,375p claims/oosterwijk-2017.yaml; sed -n 1,45p entries/oosterwijk-2017/README.md
```

```
# Claims for Oosterwijk, Snoek, Rotteveel, Barrett & Scholte (2017), Social Cognitive and Affective
# Neuroscience, tested on OpenNeuro ds002547 (SharedStates).
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC5490677, JATS flattened to text), with Methods
# and legends, and its supplement (nsx037_supp.docx), text, tables and figure images. No PDF was supplied,
# and the images of the main figures were not. The numbers of Figure 3 are read from Supplementary Figure
# 5, whose upper row shows the same precision matrices, and from the notebook that drew Figure 3 (its cells
# are headed "Figure 3 (main text)"). Figures 1, 2, 4 and 5 were read through their legends and the text.
# Quotes marked in `source` as Supplementary come from the docx; to check them, extract its text and give
# it to tools/claims_check.py as a second text.
#
# Code read: github.com/lukassnoek/SharedStates at 8be60c7c (the analysis scripts, the notebooks with
# their printed outputs, the voxel tables, the Presentation scripts) and github.com/lukassnoek/skbold,
# branch SharedStates, at 8f791d72 (feature selection, voting, conversion of FEAT output), which the
# README names for the main analyses. SharedStates also holds a draft of the article and an excerpt of its
# Methods (two PDFs); they settle none of the details left open below. It holds no FEAT design file, no
# preprocessing script
# and no code for Supplementary Figure 2 (its notebook says that was an old MATLAB pipeline). The
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^findings" -A150 attempts/oosterwijk-2017-01.yaml; grep -rln "answered:" questions | head -20; grep -n "author-answers\|answered" -r docs tools/*.py .github/workflows/attempt.yml | cut -c1-260 | head -30; ls transcripts/oosterwijk-2017*; grep -n "Session\|session" paper/*.txt | cut -c1-250 | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/oosterwijk-2017/within_subject_decoding.ipynb'
s=open(p).read()
a="The claims file counts 14 subjects in session 1 and 6 in session 2. The rows of Supplementary Table 3 hold 13 and 7, and so does `participants.tsv`. The groups here are\\n"
i=s.index(a); print(repr(s[i-200:i+400]))
E
python3 - <<'E'
import re
p='attempts/oosterwijk-2017-01.yaml'; s=open(p).read()
old=""" The group sizes in the criterion are
    asked about in questions/oosterwijk-2017.yaml.'"""
new=""" What the reader''s
    answer changed (questions/oosterwijk-2017.yaml), the criterion counted 14 subjects in session 1 and
    6 in session 2 and now counts 13 and 7, as Supplementary Table 3 and participants.tsv do. The test
    already used 13 against 7, so the analysis, the numbers and the outcome are the same as before the
    answer, and the split is no longer a deviation.'"""
assert s.count(old)==1; s=s.replace(old,new)
old="""  - 13 subjects against 7, the split of participants.tsv and of the rows of Supplementary Table 3. The
    criterion counts 14 and 6. A question to a reader asks about it.
"""
assert s.count(old)==1; s=s.replace(old,"")
open(p,'w').write(s)
p='entries/oosterwijk-2017/within_subject_decoding.ipynb'; s=open(p).read()
i=s.index("The claims file counts 14 subjects"); j=s.index("those of the dataset.",i)+len("those of the dataset.")
new="The groups are those of the dataset (`validation_session` in `participants.tsv`), 13 subjects in session 1 and 7 in session 2, the counts of Supplementary Table 3 and of the\\n\",\n    \"criterion. The claims file first counted 14 and 6. A reader corrected this after a question from this attempt (`questions/oosterwijk-2017.yaml`), and the test is the same as before."
s=s[:i]+new+s[j:]
open(p,'w').write(s)
E
git diff; python3 -c "import json;json.load(open('entries/oosterwijk-2017/within_subject_decoding.ipynb'))"
python tools/entry.py --help | head -30; date -u; time python tools/entry.py lock entries/oosterwijk-2017 2>&1 | tail -15; git status --short | grep -v '^??'; python tools/entry.py check entries/oosterwijk-2017 2>&1 | tail
```

```
'e between the OF classification scores for subjects who participated in the experiment for the first or second time (\\"Session\\"\\n",\n    "> column in table; t(18) = 1.73, p = 0.10)\\n",\n    "\\n",\n    "The claims file counts 14 subjects in session 1 and 6 in session 2. The rows of Supplementary Table 3 hold 13 and 7, and so does `participants.tsv`. The groups here are\\n",\n    "those of the dataset."\n   ]\n  },\n  {\n   "cell_type": "code",\n   "execution_count": null,\n   "id": "c1-49",\n   "metadata": {\n    "tags": [\n     "claim:tables3-no-session-effect"\n    ]\n   },\n   "outputs": [],\n   "source": [\n'
diff --git a/attempts/oosterwijk-2017-01.yaml b/attempts/oosterwijk-2017-01.yaml
index 7f360c66..9043c70b 100644
--- a/attempts/oosterwijk-2017-01.yaml
+++ b/attempts/oosterwijk-2017-01.yaml
@@ -320,8 +320,11 @@ outcomes:
     0.365, which would reproduce the absence; with derivatives p is 0.022. The code''s order of steps
     gives p = 0.078. Under the five seeds the difference is 0.157, 0.158, 0.148, 0.178 and 0.162 (p 0.005,
     0.003, 0.007, 0.002, 0.004). Question for the paper''s authors, what high-pass cutoff, confound regressors
-    and derivatives did the first-level models have (O1 and O2)? The group sizes in the criterion are
-    asked about in questions/oosterwijk-2017.yaml.'
+    and derivatives did the first-level models have (O1 and O2)? What the reader''s
+    answer changed (questions/oosterwijk-2017.yaml), the criterion counted 14 subjects in session 1 and
+    6 in session 2 and now counts 13 and 7, as Supplementary Table 3 and participants.tsv do. The test
+    already used 13 against 7, so the analysis, the numbers and the outcome are the same as before the
+    answer, and the split is no longer a deviation.'
   deviations:
   - The images are the dataset's fMRIPrep 1.5.8 output in T1w space on the functional grid (MCFLIRT motion
     correction, fieldmap-less distortion correction, one resampling), where the paper used FSL 5
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; time python tools/entry.py all entries/oosterwijk-2017 2>&1 | tail -40; date -u; ls -la executed/oosterwijk-2017
```

```
Thu Dec 31 23:26:56 UTC 2026
import pandas as pd
from joblib import Parallel, delayed
from scipy import optimize, stats
import sharedstates as S

files = S.list_files()                                                 # the pinned snapshot, openneuro:ds002547/1.1.0
participants, have, validation, optimization = S.sessions(files)
GM = S.nifti(S.get(S.SKBOLD + "GrayMatter.nii.gz"))[0] > 0             # the code's gray-matter mask, values above 0
print(S.DATASET, S.TAG, len(files), "files")
from scipy import ndimage
BRAIN = S.nifti(S.get(S.SKBOLD + "MNI152_2mm.nii.gz"))[0] > 0
ATLAS = S.atlas()
------------------

----- stdout -----
ds002547 1.1.0 13343 files
------------------

[31m---------------------------------------------------------------------------[39m
[... 33 more lines not kept]
```

**Agent**

The first two notebooks passed, but the third failed at a GitHub API call that lists the atlas files. I'm checking why.

**Agent calls Bash**

```bash
curl -s -D - "https://api.github.com/repos/lukassnoek/skbold/git/trees/8f791d725ca0ed4c7519e6480bc5bb98433b2a7c?recursive=1" | head -c 2500; echo; curl -s https://api.github.com/rate_limit | head -12; date -u +%s; nproc; free -g | head -2
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
grep -n "fresh\|stamp\|reuse\|result.json" tools/entry.py | head -60; grep -n "SKBOLD\|def get\|def atlas\|api.github" -A12 entries/oosterwijk-2017/sharedstates.py | head -90; grep -n "ATLAS" entries/oosterwijk-2017/*.ipynb | head -20; python3 - <<'E'
import json
nb=json.load(open('executed/oosterwijk-2017/within_subject_decoding.ipynb'))
for i in (5,46,49):
    print('##',i)
    for o in nb['cells'][i]['outputs']: print(''.join(o.get('text',[]))[:5000])
E
```

```
25:`run` builds a fresh virtual environment from the lock file and executes each
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
32:copy. `run` asked again with nothing changed since reuses those copies and says
33:so, without executing anything; --fresh executes all the same.
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
616:    """The stamp of executed copies that a run now would only make again: made from this hash, each copy still as
619:        stamp = json.loads((output_dir / STAMP).read_text())
621:        if stamp["hash"] != entry_hash(entry_dir) or time.time() - stamp["finished"] > REUSE_DAYS * 86400:
623:        if [n["path"] for n in entry["notebooks"]] != [r["notebook"] for r in stamp["results"]]:
625:        for r in stamp["results"]:
628:        return stamp
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
636:    if stamp:
637:        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
638:        for r in stamp["results"]:
639:            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
640:        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
641:              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
679:    (output_dir / "result.json").write_text(json.dumps(
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; U=8f791d725ca0ed4c7519e6480bc5bb98433b2a7c
curl -sL -m 50 -o skbold.tgz -w '%{http_code} %{size_download} %{time_total}\n' https://codeload.github.com/lukassnoek/skbold/tar.gz/$U
tar tzf skbold.tgz | grep 'harvard_oxford/unilateral/.*nii.gz' | tee names.txt | wc -l; head -3 names.txt
cd - >/dev/null; grep -n "atlas masks" -r entries/oosterwijk-2017/README.md transcripts/oosterwijk-2017/author-report.md; sed -n 1,40p entries/oosterwijk-2017/sharedstates.py; sed -n 630,735p tools/entry.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/oosterwijk-2017/sharedstates.py'; s=open(p).read()
i=s.index('    tree = requests.get("https://api.github.com'); j=s.index('\n\n\n# ----------------------------------------------------------------',i)
s=s[:i]+'''    # One archive of the pinned commit: listing the folder through GitHub's API fails when its hourly limit for anonymous calls is used up.
    commit = SKBOLD.split("/")[5]
    with tarfile.open(fileobj=io.BytesIO(get(f"https://codeload.github.com/lukassnoek/skbold/tar.gz/{commit}")), mode="r:gz") as tar:
        return {m.name.split("/")[-1][:-7]: nifti(tar.extractfile(m).read())[0] > 20 for m in tar
                if "/harvard_oxford/unilateral/" in m.name and m.name.endswith(".nii.gz")}'''+s[j:]
s=s.replace("import re\nimport time\n","import re\nimport tarfile\nimport time\n",1)
open(p,'w').write(s)
p='attempts/oosterwijk-2017-01.yaml'; s=open(p).read()
i=s.index(" What the reader''s\n"); e="is no longer a deviation.'"; j=s.index(e,i)+len(e)
s=s[:i]+''' The reader''s
    answer (questions/oosterwijk-2017.yaml) changed the group sizes in the criterion from 14 and 6 to
    13 and 7, as in Supplementary Table 3 and participants.tsv. The test already used 13 against 7, so
    the analysis, the numbers and the outcome are the same as before the answer, and the split is no
    longer a deviation.\''''+s[j:]
open(p,'w').write(s)
E
git diff entries/oosterwijk-2017/sharedstates.py
V=$PWD/executed/oosterwijk-2017/.venv/bin/python; cd entries/oosterwijk-2017
time PYTHONDONTWRITEBYTECODE=1 $V - <<'E'
import sys; sys.path.insert(0,'.')
import sharedstates as S, numpy as np
A=S.atlas(); print(len(A), {a.shape for a in A.values()}, list(A)==sorted(A))
from joblib import Parallel, delayed
def same(n): return np.array_equal(A[n], S.nifti(S.get(S.SKBOLD+"harvard_oxford/unilateral/"+n+".nii.gz"))[0]>20)
r=Parallel(8,prefer="threads")(delayed(same)(n) for n in A); print("identical to the files read before:",sum(r),"of",len(r))
E
cd ../..; rm -rf $TMPDIR/skbold.tgz $TMPDIR/names.txt; python tools/entry.py check entries/oosterwijk-2017; date -u
```

```
diff --git a/entries/oosterwijk-2017/sharedstates.py b/entries/oosterwijk-2017/sharedstates.py
index ba3340a9..be298934 100644
--- a/entries/oosterwijk-2017/sharedstates.py
+++ b/entries/oosterwijk-2017/sharedstates.py
@@ -25,6 +25,7 @@ paper and its code.
 import io
 import json
 import re
+import tarfile
 import time
 import zlib
 
@@ -601,9 +602,11 @@ def to_mni(values, vox, affine, pts, order=1):
 
 def atlas(brain_shape=MNI_SHAPE):
     """The Harvard-Oxford masks of the authors' package (skbold, unilateral, MNI152 2 mm), thresholded at 20 (percent)."""
-    tree = requests.get("https://api.github.com/repos/lukassnoek/skbold/git/trees/8f791d725ca0ed4c7519e6480bc5bb98433b2a7c?recursive=1", timeout=60).json()
-    names = [t["path"].split("/")[-1] for t in tree["tree"] if "harvard_oxford/unilateral/" in t["path"] and t["path"].endswith(".nii.gz")]
-    return {n[:-7]: nifti(get(SKBOLD + "harvard_oxford/unilateral/" + n))[0] > 20 for n in names}
+    # One archive of the pinned commit: listing the folder through GitHub's API fails when its hourly limit for anonymous calls is used up.
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/oosterwijk-2017 2>&1 | tail -30; date -u; python tools/entry.py handover entries/oosterwijk-2017; ls executed/oosterwijk-2017/handover
```

```
Installed kernelspec registry-oosterwijk-2017 in executed/oosterwijk-2017/.venv/share/jupyter/kernels/registry-oosterwijk-2017
0 error(s)
pass  within_subject_decoding.ipynb  (1401 s)
pass  optimization_set.ipynb  (840 s)
pass  standard_space_maps.ipynb  (798 s)
Fri Jan  1 00:56:34 UTC 2027
wrote executed/oosterwijk-2017/handover
oosterwijk-2017.yaml
optimization_set.ipynb
sharedstates.py
standard_space_maps.ipynb
within_subject_decoding.ipynb
```

**Agent**

All three pass. Next I'll compare the executed outputs with the written conclusions.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/oosterwijk-2017/within_subject_decoding.ipynb'))
for i in range(20,60):
    c=nb['cells'][i]; s=''.join(c['source'])
    if c['cell_type']=='markdown':
        if s.startswith('**Result') : print('>>',s,'\n')
    elif any(t.startswith('claim:') for t in c['metadata'].get('tags',[])):
        print('##',i,c['metadata']['tags'])
        for o in c['outputs']: print(''.join(o.get('text',[]))[:2600])
E
```

```
<persisted-output>
Output too large (31.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f00867f8-e069-4de3-8ade-669225463ff3/tool-results/b55h5up6e.txt

Preview (first 2KB):
>> **Result: reproduced.** Mean precision is 0.576, 0.567 and 0.660 for action, interoception and situation. None of 500 permutations reaches these values; the largest permuted means are 0.387, 0.375
and 0.380, and the observed ones lie 16 to 23 permuted SDs above the permuted mean. All three classes pass both Bonferroni thresholds under every reading, seed, quarter of the permutations and variant. With 500 permutations p < 0.001
cannot be shown by counting; the distance in SDs says how far the scores are from chance. In each class 19 of 20 subjects have a precision above 1/3. 

## 22 ['claim:fig3-self-precision-values']
main, seed +0                    0.576 0.567 0.660  within tolerance: [1 1 1]  -> reproduced
main, seed +1000                 0.583 0.553 0.659  within tolerance: [1 1 1]  -> reproduced
main, seed +2000                 0.577 0.557 0.656  within tolerance: [1 1 1]  -> reproduced
main, seed +3000                 0.578 0.566 0.672  within tolerance: [1 1 1]  -> reproduced
main, seed +4000                 0.577 0.562 0.666  within tolerance: [1 1 1]  -> reproduced
reading a: 100 s, no confounds   0.574 0.558 0.656  within tolerance: [1 1 1]  -> reproduced
reading O1 b: no high-pass       0.599 0.605 0.705  within tolerance: [1 1 1]  -> reproduced
reading O2 b: motion             0.571 0.539 0.659  within tolerance: [1 1 1]  -> reproduced
reading O2 c: derivatives        0.555 0.543 0.671  within tolerance: [1 1 1]  -> reproduced
V1, order of the code            0.581 0.577 0.687  within tolerance: [1 1 1]  -> reproduced
SE over subjects 0.036 0.031 0.030  class with the highest mean precision: situation ; it is highest in 16 of 20 subjects
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
for f in ('optimization_set','standard_space_maps'):
    nb=json.load(open(f'executed/oosterwijk-2017/{f}.ipynb')); print('=======',f)
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if c['cell_type']=='markdown':
            if s.startswith('**Result') : print('>>',s,'\n')
        elif any(t.startswith('claim:') for t in c['metadata'].get('tags',[])):
            print('##',i,c['metadata']['tags'])
            for o in c['outputs']: print(''.join(o.get('text',[]))[:1500])
E
```

```
<persisted-output>
Output too large (39.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f00867f8-e069-4de3-8ade-669225463ff3/tool-results/b3me3qmje.txt

Preview (first 2KB):
======= optimization_set
## 9 ['claim:figs3-optimization-self']
MNI, seed +0         precision 0.560 0.542 0.656  within tolerance [1 1 1]  t(12) 9.09 8.92 9.70  p 0.00000 0.00000 0.00000  above chance at 0.05/3 [1 1 1], at 0.05/6 [1 1 1]  -> reproduced
MNI, seed +1000      precision 0.554 0.540 0.659  within tolerance [1 1 1]  t(12) 8.42 7.72 9.52  p 0.00000 0.00001 0.00000  above chance at 0.05/3 [1 1 1], at 0.05/6 [1 1 1]  -> reproduced
MNI, seed +2000      precision 0.568 0.554 0.656  within tolerance [1 1 1]  t(12) 9.17 7.65 10.09  p 0.00000 0.00001 0.00000  above chance at 0.05/3 [1 1 1], at 0.05/6 [1 1 1]  -> reproduced
MNI, seed +3000      precision 0.553 0.528 0.655  within tolerance [1 1 1]  t(12) 8.30 7.09 10.41  p 0.00000 0.00001 0.00000  above chance at 0.05/3 [1 1 1], at 0.05/6 [1 1 1]  -> reproduced
MNI, seed +4000      precision 0.563 0.543 0.663  within tolerance [1 1 1]  t(12) 9.31 8.26 10.56  p 0.00000 0.00000 0.00000  above chance at 0.05/3 [1 1 1], at 0.05/6 [1 1 1]  -> reproduced
variant, T1w space   precision 0.556 0.555 0.652  within tolerance [1 1 1]  t(12) 8.93 7.99 8.68  p 0.00000 0.00000 0.00000  above chance at 0.05/3 [1 1 1], at 0.05/6 [1 1 1]  -> reproduced
by subject:
               sub-01  sub-02  sub-06  sub-07  sub-08  sub-13  sub-15  sub-17  sub-19  sub-20  sub-21  sub-23  sub-26
action           0.57    0.51    0.50    0.70    0.49    0.61    0.48    0.43    0.71    0.68    0.54    0.50    0.57
interoception    0.52    0.61    0.49    0.74    0.44    0.52    0.50    0.42    0.60    0.51    0.60    0.58
>> **Result: reproduced.** Precision is 0.560, 0.542 and 0.656 (paper 0.53, 0.54, 0.61), all within tolerance. The t-tests against 0.333 give t(12) from 8.92 to 9.70, with p printed as 0.00000, below t
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 312,345p attempts/oosterwijk-2017-01.yaml; git status --short | grep -v '^??'; python tools/entry.py check entries/oosterwijk-2017; git diff | grep '^+' | grep -n '—\|rather'
```

```
- claim: tables3-no-session-effect
  outcome: not_reproduced
  notebook: within_subject_decoding.ipynb
  output: claim:tables3-no-session-effect
  notes: 'The 13 subjects tested in their first session score higher in the cross-analysis than the 7
    tested in their second, by 0.157 (95% interval 0.054 to 0.259; t(18) = 3.21, p = 0.005). The sign
    is the paper''s (t = 1.73), the size is larger. All five seeds give p of 0.007 or less. This rests
    on assumptions about the design: without a high-pass filter p is 0.116 and with motion parameters
    0.365, which would reproduce the absence; with derivatives p is 0.022. The code''s order of steps
    gives p = 0.078. Under the five seeds the difference is 0.157, 0.158, 0.148, 0.178 and 0.162 (p 0.005,
    0.003, 0.007, 0.002, 0.004). Question for the paper''s authors, what high-pass cutoff, confound regressors
    and derivatives did the first-level models have (O1 and O2)? The reader''s
    answer (questions/oosterwijk-2017.yaml) changed the group sizes in the criterion from 14 and 6 to
    13 and 7, as in Supplementary Table 3 and participants.tsv. The test already used 13 against 7, so
    the analysis, the numbers and the outcome are the same as before the answer, and the split is no
    longer a deviation.'
  deviations:
  - The images are the dataset's fMRIPrep 1.5.8 output in T1w space on the functional grid (MCFLIRT motion
    correction, fieldmap-less distortion correction, one resampling), where the paper used FSL 5.0 in
    native functional space (Methods, Preprocessing and single-trial modeling). Slice timing correction
[... 18 more lines not kept]
```

**Agent**

The outputs are long, so I'll check every decimal in the conclusions against the printed output by script, and confirm the session test itself.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
num=r'(?<![\d.])-?\d*\.\d+'
for f in ('within_subject_decoding','optimization_set','standard_space_maps'):
    nb=json.load(open(f'executed/oosterwijk-2017/{f}.ipynb')); C=nb['cells']
    def txt(c): return ''.join(''.join(o.get('text',[]))+''.join(o.get('data',{}).get('text/plain',[])) for o in c.get('outputs',[]))
    allv=[abs(float(x)) for c in C for x in re.findall(num+r'|(?<![\d.])\d+(?![\d.])',txt(c))]
    n=0;bad=0
    for i,c in enumerate(C):
        s=''.join(c['source'])
        if c['cell_type']=='markdown' and s.startswith('**Result'):
            for m in re.finditer(num,s):
                n+=1; x=m.group(); d=len(x.split('.')[1]); v=abs(float(x))
                if not any(abs(a-v)<=.5*10**-d+1e-9 for a in allv):
                    bad+=1; print(f,i,x,'|',s[max(0,m.start()-70):m.end()+30].replace('\n',' '))
    print(f,'decimals in conclusions',n,'not printed',bad, 'error outputs',sum(o['output_type']=='error' for c in C for o in c.get('outputs',[])))
    if f[0]=='w': print(txt(C[49]))
E
```

```
within_subject_decoding 50 1.73 | .054 to 0.259; t(18) = 3.21, p = 0.005). The sign is the paper's (t = 1.73), the size is larger. All fiv
within_subject_decoding 56 0.451 | tion is above the printed 0.49; action is just outside its tolerance (0.451) under this seed and within i
within_subject_decoding decimals in conclusions 112 not printed 2 error outputs 0
main, seed +0                    session 1 against 2, 13 against 7: difference +0.157, 95% interval +0.054 to +0.259, t(18) = 3.21, p = 0.005  -> not reproduced
main, seed +1000                 session 1 against 2, 13 against 7: difference +0.158, 95% interval +0.063 to +0.253, t(18) = 3.49, p = 0.003  -> not reproduced
main, seed +2000                 session 1 against 2, 13 against 7: difference +0.148, 95% interval +0.045 to +0.252, t(18) = 3.02, p = 0.007  -> not reproduced
main, seed +3000                 session 1 against 2, 13 against 7: difference +0.178, 95% interval +0.077 to +0.279, t(18) = 3.71, p = 0.002  -> not reproduced
main, seed +4000                 session 1 against 2, 13 against 7: difference +0.162, 95% interval +0.058 to +0.266, t(18) = 3.28, p = 0.004  -> not reproduced
reading a: 100 s, no confounds   session 1 against 2, 13 against 7: difference +0.171, 95% interval +0.073 to +0.269, t(18) = 3.68, p = 0.002  -> not reproduced
reading O1 b: no high-pass       session 1 against 2, 13 against 7: difference +0.113, 95% interval -0.031 to +0.258, t(18) = 1.65, p = 0.116  -> reproduced
reading O2 b: motion             session 1 against 2, 13 against 7: difference +0.055, 95% interval -0.069 to +0.179, t(18) = 0.93, p = 0.365  -> reproduced
reading O2 c: derivatives        session 1 against 2, 13 against 7: difference +0.135, 95% interval +0.022 to +0.249, t(18) = 2.50, p = 0.022  -> not reproduced
V1, order of the code            session 1 against 2, 13 against 7: difference +0.121, 95% interval -0.015 to +0.258, t(18) = 1.87, p = 0.078  -> reproduced

optimization_set 10 0.333 | 6 (paper 0.
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
# outcome of each claim's first printed line(s) against the record
import json,re,yaml
A={o['claim']:o for o in yaml.safe_load(open('attempts/oosterwijk-2017-01.yaml'))['outcomes']}
for f in ('within_subject_decoding','optimization_set','standard_space_maps'):
    for c in json.load(open(f'executed/oosterwijk-2017/{f}.ipynb'))['cells']:
        for t in c['metadata'].get('tags',[]):
            if t.startswith('claim:'):
                s=''.join(''.join(o.get('text',[])) for o in c.get('outputs',[]))
                r=re.findall(r'-> *([a-z ]+)',s)
                print(t[6:],'| record',A.get(t[6:],{}).get('outcome'),'| first printed',r[:1],'of',len(r))
E
```

```
fig3-self-above-chance | record reproduced | first printed [] of 0
fig3-self-precision-values | record reproduced | first printed ['reproduced'] of 10
fig3-cross-above-chance | record reproduced | first printed [] of 0
fig3-cross-precision-values | record not_reproduced | first printed ['not reproduced'] of 10
figs5-self-recall | record reproduced | first printed ['reproduced'] of 10
figs5-cross-recall-action-situation | record partially_reproduced | first printed ['partially reproduced'] of 10
figs5-cross-interoception-rarely-predicted | record partially_reproduced | first printed ['partially reproduced'] of 10
figs6-self-cross-uncorrelated | record not_reproduced | first printed ['not reproduced'] of 10
figs6-cross-scores-two-groups | record partially_reproduced | first printed ['partially reproduced'] of 10
tables3-all-subjects-above-chance-self | record not_reproduced | first printed ['not reproduced'] of 10
tables3-no-session-effect | record not_reproduced | first printed ['not reproduced'] of 10
tables3-no-optimization-set-effect | record not_reproduced | first printed ['not reproduced'] of 10
figs7-other-to-self-precision | record partially_reproduced | first printed ['partially reproduced'] of 11
figs7-other-to-self-recall | record partially_reproduced | first printed ['partially reproduced'] of 11
figs3-optimization-self | record reproduced | first printed ['reproduced'] of 6
figs3-optimization-cross | record partially_reproduced | first printed ['partially reproduced'] of 6
figs2-optimal-parameters | record not_reproduced | first printed ['not reproduced'] of 5
fig5-self-action-vs-interoception | record partially_reproduced | first printed ['partially reproduced'] of 10
fig5-self-action-vs-situation | record partially_reproduced | first printed ['partially reproduced'] of 10
fig5-self-interoception-vs-action | record partially_reproduced | first printed ['partially reproduced'] of 10
[... 11 more lines not kept]
```

**Agent**

Seven decimals aren't printed as such. Five are paper values, thresholds or chance levels; I'll check the two derived ones (0.009 and 0.11) against the outputs.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
C=json.load(open('executed/oosterwijk-2017/optimization_set.ipynb'))['cells']
for i in (12,13,15,16):
    print('##',i); print(''.join(C[i]['source'])[:1500] if C[i]['cell_type']=='markdown' else ''.join(''.join(o.get('text',[])) for o in C[i]['outputs'])[:3800])
E
git status --short | grep -v '^??'; date -u
```

```
## 12
MNI, seed +0         precision 0.505 0.444 0.479  within tolerance [0 0 1]  t(12) 3.76 1.43 5.17  p 0.00273 0.17922 0.00023  above chance at 0.05/3 [1 0 1], at 0.05/6 [1 0 1]  -> partially reproduced
MNI, seed +1000      precision 0.502 0.438 0.474  within tolerance [0 0 1]  t(12) 3.67 1.37 5.31  p 0.00320 0.19719 0.00018  above chance at 0.05/3 [1 0 1], at 0.05/6 [1 0 1]  -> partially reproduced
MNI, seed +2000      precision 0.513 0.465 0.480  within tolerance [0 0 1]  t(12) 4.23 2.05 5.30  p 0.00116 0.06337 0.00019  above chance at 0.05/3 [1 0 1], at 0.05/6 [1 0 1]  -> partially reproduced
MNI, seed +3000      precision 0.504 0.468 0.479  within tolerance [0 0 1]  t(12) 3.58 2.01 5.35  p 0.00381 0.06701 0.00017  above chance at 0.05/3 [1 0 1], at 0.05/6 [1 0 1]  -> partially reproduced
MNI, seed +4000      precision 0.503 0.445 0.478  within tolerance [0 0 1]  t(12) 3.85 1.51 5.32  p 0.00229 0.15741 0.00018  above chance at 0.05/3 [1 0 1], at 0.05/6 [1 0 1]  -> partially reproduced
variant, T1w space   precision 0.505 0.496 0.500  within tolerance [0 0 0]  t(12) 4.59 1.98 5.05  p 0.00062 0.07085 0.00028  above chance at 0.05/3 [1 0 1], at 0.05/6 [1 0 1]  -> partially reproduced
by subject:
               sub-01  sub-02  sub-06  sub-07  sub-08  sub-13  sub-15  sub-17  sub-19  sub-20  sub-21  sub-23  sub-26
action           0.71    0.42    0.26    0.78    0.52    0.76    0.41    0.44    0.43    0.42    0.64    0.44    0.34
interoception    0.40    0.41    0.14    0.67    0.30    0.54    0.59    0.50    0.80    1.00    0.20    0.00    0.23
situation        0.39    0.70    0.60    0.40    0.40    0.46    0.59    0.58    0.40    0.40    0.45    0.42    0.44
subjects with a class never predicted: [0 0 0] ; recall 0.451 0.187 0.682

## 13
**Result: partially reproduced.** Action (0.505, p = 0.003) and situation (0.479, p = 0.0002) are significantly above chance and interoception is not (0.444, p = 0.179), as claimed. The values do not all match: situation is withi
[... 39 more lines not kept]
```

**Agent**

There was one answered question. It corrected a number in the claims file but left the outcome unchanged: `tables3-no-session-effect` is still **not reproduced**.

## The question and its answer
- **Asked:** whether the group sizes should be 13 subjects in session 1 and 7 in session 2, where the claims file had 14 and 6.
- **Answer:** yes, the claims file had miscounted. The reader corrected the sizes in the statistics and the criterion. The statement, the quote, the paper's t and p, and the rule for the outcome are unchanged.
- **Effect on the test:** none, because the attempt already used the 13 and 7 split in `participants.tsv`. That split is no longer listed as a deviation.

## Outcome of the affected claim

| Claim | Before | Now |
|---|---|---|
| `tables3-no-session-effect` | not reproduced | not reproduced |

- **Result:** session 1 subjects score 0.157 higher (95% interval 0.054 to 0.259; t(18) = 3.21, p = 0.005). The paper has t(18) = 1.73, p = 0.10.
- **Seeds:** all five give p of 0.007 or less.
- **Assumption:** the outcome still rests on first-level model details the paper does not give.
    - It would count as reproduced with no high-pass filter (p = 0.116), with motion parameters (p = 0.365), or with the code's order of steps (p = 0.078).
    - It would not with temporal derivatives (p = 0.022).

I updated the claim's notebook text, its notes and its deviations. The result paragraph, the summary table and the README needed no change.

## One other change
The first full run failed in `standard_space_maps.ipynb`. The helper `sharedstates.py` listed the atlas masks through GitHub's API, and the hourly limit for anonymous calls was used up. It now reads them from one archive of the same pinned commit. All 110 masks are identical to the files read before.

## State of the entry
- **Lock and checks:** the entry is locked, and its check gives 0 errors.
- **Run:** all three notebooks pass from a clean environment, in 1401, 840 and 798 seconds.
- **Conclusions:** I compared the decimals in the written conclusions with the new outputs and found no mismatch. Where a claim's cell prints an outcome, it matches the record. The two cells that print none are `fig3-self-above-chance` and `fig3-cross-above-chance`. No other claim's outcome changed.
- **Handover:** the verifier's package is in `executed/oosterwijk-2017/handover/`.

I have not verified my own work, and nothing is committed or pushed.

## End of run

23 turns, 92 minutes, $0.97 at API prices, result: success.
