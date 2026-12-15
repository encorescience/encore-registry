# domhof-2021 · author-revise-1 · run 49529362215

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/domhof-2021/verifier-1-report.md; ls entries/domhof-2021 entries/domhof-2021/*; git diff --stat
```

```
Tue Dec 15 11:41:04 UTC 2026
**A. Outcomes**

The claims file has 29 claims. The notebooks test 14 and treat 15 as blocked.

| Claim | Outcome | Reason |
|---|---|---|
| table1-parcel-counts | reproduced | In both datasets all 19 parcel counts match Table 1. There are 200 subjects with the same folder names, and every BOLD file is 4 × (1200 × N) (bold_check cell 10). The recomputed session FC equals the deposited FC to 5e-9. No HCP identifiers are deposited, so matching to SubjectIDList.txt is not required by the criterion. |
| gamma-better-than-gaussian | reproduced | Mean KS, gamma against normal: SC 0.0640 vs 0.0702, PL 0.0453 vs 0.0613, FC 0.0284 vs 0.0700 (cell 14). This is fragile (problem 2). |
| fig2a-sc-degree-shape-range | reproduced | Atlas 16 = 1.065 (target 1.1 ± 0.11) and is the lowest; atlas 6 = 8.070 (target 8.1 ± 0.81) and is the highest (cell 16). |
| fig2-sc-pl-shape-scale-opposing | reproduced | Pearson r is −0.717 (SC) and −0.913 (PL); Spearman agrees (cell 18). |
| fig2cd-sc-modularity-clustering-granularity | reproduced | Correlation with N: SC modularity +0.878, SC clustering −0.695 (cell 20). |
| fig2gh-pl-efficiency-pathlength-opposing | reproduced | PL efficiency vs path length r = −0.989. None of the six measures reaches the bound of \|r\| > 0.732 against 1/N; the largest is 0.602 (cell 22). |
| fig3-fc-granularity | reproduced | Correlation with 1/N: FC degree scale −0.780, modularity −0.839, clustering +0.908, all past the bound, with modularity and clustering in opposite directions. FC path length (−0.565) does not pass (cell 24). |
| fig3a-fc-shape-atlases-5-11 | reproduced | Atlases 5 (11.60) and 11 (10.45) have the two largest median FC degree shapes (cell 26). |
| fig4-granularity-inverse-better | not_reproduced | R² against N is higher than R² against 1/N for 7 of 14 measures (cell 28). Reproduced needs 0 and partial allows at most 3. Some margins are large, e.g. FC degree scale 0.704 vs 0.609. |
| fig4-granularity-residuals | not
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -80; wc -l docs/protocol.md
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
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,42p docs/protocol.md; sed -n 199,240p docs/protocol.md; sed -n 483,680p docs/protocol.md; sed -n 766,819p docs/protocol.md
```

```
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
  only when it believes the file misreads the paper.
[... 316 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep domhof; cat attempts/domhof-2021-01.yaml; ls questions | grep domhof; ls executed/domhof-2021 2>/dev/null
```

```
domhof-2021-01.yaml
schema_version: 3
id: domhof-2021-01
datasets:
- archive: ebrains
  id: 3PMM-FPW
  version: v1.2
  doi: 10.25493/3PMM-FPW
  relation: primary
- archive: ebrains
  id: F9DP-WCQ
  version: v1.0
  doi: 10.25493/F9DP-WCQ
  relation: primary
paper: doi:10.1162/netn_a_00202
date: 2026-12-15
entry: domhof-2021
provenance:
  kind: agent
  accountable:
[... 299 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/domhof-2021; wc -l connectomes.py; grep -n "def \|Louvain\|louvain\|aggreg" connectomes.py | head -60; cat README.md | head -50
```

```
348 connectomes.py
13:LouvainFunctions.py), as the claims file's opening comment cites them:
26:- Modularity: the code's modified_louvain, a deterministic Louvain (nodes in index order, ties to
68:def file_url(kg_id, name):
72:def list_files(kg_id):
80:def read_zip(kg_id, atlas, tries=6):
98:def parse_matrix(raw):
107:def subjects_in(z, prefix):
112:def load_connectomes(z, atlas):
125:def zero_diag(A):
134:def fc_weights(FC):
139:def gamma_fit(values):
145:def degrees(A):
149:def shortest_paths(L):
159:def path_measures(L):
168:def clustering(A):
181:def _optimize_modularity(A):
214:def signed_modularity(A, lab):
218:    def q(B):
231:def modularity(A):
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/domhof-2021; sed -n 1,66p connectomes.py; sed -n 120,348p connectomes.py
```

```
"""Loading and graph measures for Domhof, Jung, Eickhoff & Popovych (2021), Network Neuroscience 5(3).

Data are streamed from the EBRAINS data proxy (docs/archives/ebrains.md) into memory:

- EBRAINS:3PMM-FPW v1.2 (KG id 2a52e7c3-9aad-49db-bb71-4ed0208ae7cb), one zip per parcellation with
  ``1StructuralConnectivity/<sbj>/Counts.csv``, ``Lengths.csv`` and
  ``2FunctionalConnectivity/<sbj>/EmpCorrFC_<session>.csv``.
- EBRAINS:F9DP-WCQ v1.0 (KG id 164b7564-1730-4b51-9c98-308005b620dd), one zip per parcellation with
  ``<sbj>/rfMRI_<session>_BOLD.tsv`` (1200 x N).

The graph measures follow the paper's code, jugit.fz-juelich.de/inm7/public/parcellation-modelling
at commit 92db808 (1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphTheoryMetrics.py and
LouvainFunctions.py), as the claims file's opening comment cites them:

- Diagonals of SC, PL and FC are set to 0 (GraphAnalysis.py).
- Degree: row sum; SC raw counts, FC arctanh of the positive elements (degree_gamma_fit). Gamma
  fitted with scipy.stats.gamma.fit(floc=0) on the nonzero degrees.
- Closeness centrality of PL: 1 / mean weighted shortest path length, PL as edge length, gamma fit
  as above (closeness_centrality_fit). Unreachable pairs are NaN and left out of the means, as in
  the code. Characteristic path length = nanmean of the shortest paths, global efficiency =
[... 275 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 60 "https://jugit.fz-juelich.de/inm7/public/parcellation-modelling/-/raw/92db8083424c98bec852166ef8d1f56cd36c2e4e/1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/LouvainFunctions.py" -o louv.py; wc -l louv.py; head -c 300 louv.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat $TMPDIR/louv.py | sed -n 60,205p
```

```
return deltaQs


#%% Definition of the function that calculates the modularity quality for a given matrix


def Q_calc(A, coms):
    """
    Function that calculates the modularity quality given a (weighted) adjacency matrix
    and vector with community indices per node.
    
    Required input:
    - A (NumPy array with the weighted adjacency matrix)
    - coms (vector with the community index per node)
    
    Output:
    - Q (the modularity quality)
    """

    # Determine the sum across all the weights in the matrix
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -n "louvain\|compress" louv.py; curl -sL -m 60 "https://jugit.fz-juelich.de/inm7/public/parcellation-modelling/-/raw/92db8083424c98bec852166ef8d1f56cd36c2e4e/1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphTheoryMetrics.py" -o gtm.py; grep -n "louvain\|compress\|def \|Q_star\|optimize" gtm.py
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 266,325p gtm.py; sed -n 440,500p gtm.py
```

```
#%% Definition of the main optimization function that optimizes the modularity quality through the modified Louvain algorithm


def modified_louvain(A):
    """
    Function that optimizes the modularity of a given (weighted) adjacency matrix
    through the Louvain algorithm (Blondel et al., 2008), though by using the modularity
    quality function described in Rubinov & Sporns (2011).
    
    Required input:
    - A (NumPy array with the weighted adjacency matrix)
    
    Output:
    - Q (modularity quality)
    - coms_hist (history or hierarchy of the modules or communities)
    """

    # Initialize each node as its separate community
    coms = np.arange(0, A.shape[0])

[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
ls paper/; grep -il "modularity" paper/* | head; grep -n -i "modularity" paper/*.md 2>/dev/null | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i "modularity\|louvain\|closeness" paper/10.1162-netn_a_00202.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 12,146p gtm.py
```

```
def characteristic_path_length(A, is_paths=False):
    """
    Function that calculates the characteristic path lengths of adjacency matrix A.

    Required input:
    - A (NumPy array with the weighted adjacency matrix or the shortest path lengths)

    Optional input:
    - is_paths (boolean indicating whether A contains the shortest path lengths;
        defaults to False)

    Output:
    - cpl (float with the characteristic path length)
    """

    # Quickly check whether is_paths is a boolean value
    if type(is_paths) != bool:
        raise TypeError("is_paths is not a boolean value!")

    # Make a reference paths to A if is_paths is True
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
ls claims/ | grep domhof; grep -n "fig4-granularity-residuals" -A 40 claims/domhof-2021.yaml | head -60; cat questions/domhof-2021.yaml 2>/dev/null | head -40
```

```
domhof-2021.yaml
265:- id: fig4-granularity-residuals
266-  statement: After regressing out granularity, the modularity and clustering residuals vary less
267-    across parcellations than the raw values, while the other measures keep differences of the same
268-    magnitude.
269-  source: Results, Parcellation-Induced Heterogeneity of Empirical Connectomes, paragraph 6; Figures
270-    S3 to S5
271-  quote: As expected, the residuals of the modularities and clustering coefficients exhibited
272-    differences between brain atlases that had a lower scale than the raw data ... The other
273-    residuals still exhibited differences across parcellations of the same magnitude
274-  datasets:
275-  - ebrains-3pmm-fpw
276-  - ebrains-f9dp-wcq
277-  depends_on:
278-  - table1-parcel-counts
279-  criterion: Residuals of y = a/N + b fitted to the 19 medians, as in the code. Ratio of the
280-    standard deviation of the residuals to that of the raw medians, per measure. The paper gives no
281-    threshold; fixed here, reproduced when the ratio is below 0.5 for SC and FC modularity and
282-    clustering and above 0.7 for at least 7 of the other 10 measures. The ratios are reported.
283-- id: fig5-subject-correlations-across-parcellations
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/domhof-2021; python - <<'EOF'
import json
nb=json.load(open('reproduce_domhof_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"=== {i} {c['cell_type']} {c.get('metadata',{}).get('tags')}")
    print(''.join(c['source']))
EOF
```

```
<persisted-output>
Output too large (32.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef1dcfea-41d3-43f8-8c02-23dc816838bf/tool-results/bjbjyq5h8.txt

Preview (first 2KB):
=== 0 markdown None
# Reproducing Domhof, Jung, Eickhoff & Popovych (2021): empirical connectomes across 19 parcellations

**Paper.** Domhof JWM, Jung K, Eickhoff SB, Popovych OV (2021). Parcellation-induced variation of empirical and
simulated brain connectomes at group and subject levels. *Network Neuroscience* 5(3), 798-830.
doi:10.1162/netn_a_00202. The claims file (`claims/domhof-2021.yaml`) was written from the version of record
(PMC8567834) with its three supplements, and from the paper's code at
jugit.fz-juelich.de/inm7/public/parcellation-modelling, commit 92db808.

**Datasets.**

- EBRAINS:3PMM-FPW, "Parcellation-based structural and resting-state functional brain connectomes of a healthy
  cohort", version v1.2 (doi:10.25493/3PMM-FPW, KG id 2a52e7c3-9aad-49db-bb71-4ed0208ae7cb). SC (streamline
  counts), PL (mean streamline lengths) and FC (four sessions and the concatenated series) for 200 subjects and
  20 parcellations. This notebook uses it.
- EBRAINS:F9DP-WCQ, "Parcellation-based resting-state BOLD signals of a healthy cohort", version v1.0
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ef1dcfea-41d3-43f8-8c02-23dc816838bf/tool-results/bjbjyq5h8.txt"
}
```

```
1	=== 0 markdown None
2	# Reproducing Domhof, Jung, Eickhoff & Popovych (2021): empirical connectomes across 19 parcellations
3	
4	**Paper.** Domhof JWM, Jung K, Eickhoff SB, Popovych OV (2021). Parcellation-induced variation of empirical and
5	simulated brain connectomes at group and subject levels. *Network Neuroscience* 5(3), 798-830.
6	doi:10.1162/netn_a_00202. The claims file (`claims/domhof-2021.yaml`) was written from the version of record
7	(PMC8567834) with its three supplements, and from the paper's code at
8	jugit.fz-juelich.de/inm7/public/parcellation-modelling, commit 92db808.
9	
10	**Datasets.**
11	
12	- EBRAINS:3PMM-FPW, "Parcellation-based structural and resting-state functional brain connectomes of a healthy
13	  cohort", version v1.2 (doi:10.25493/3PMM-FPW, KG id 2a52e7c3-9aad-49db-bb71-4ed0208ae7cb). SC (streamline
14	  counts), PL (mean streamline lengths) and FC (four sessions and the concatenated series) for 200 subjects and
15	  20 parcellations. This notebook uses it.
16	- EBRAINS:F9DP-WCQ, "Parcellation-based resting-state BOLD signals of a healthy cohort", version v1.0
17	  (doi:10.25493/F9DP-WCQ, KG id 164b7564-1730-4b51-9c98-308005b620dd). Parcel BOLD time series of the same
18	  subjects. It is read in the second notebook, `bold_check_domhof_2021.ipynb`, which holds the link claim
19	  (`table1-parcel-counts`) and shows that the deposited FC is the FC of these BOLD series.
20	
[... 506 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 1,11p gtm.py; sed -n 1,60p louv.py | grep -n import; date -u
```

```
#%% Import modules

from LouvainFunctions import optimize_modularity
import networkx as nx
import numpy as np
import scipy.stats as stats


#%% Definition of the function that calculates the characteristic path length


4:import numpy as np
Tue Dec 15 11:42:04 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR && python - <<'EOF'
import sys, types, numpy as np, time
sys.path.insert(0,'entries/domhof-2021')
import connectomes as C
sys.path.insert(0,'.')
import importlib.util
spec=importlib.util.spec_from_file_location('LouvainFunctions','louv.py'); L=importlib.util.module_from_spec(spec); sys.modules['LouvainFunctions']=L; spec.loader.exec_module(L)
spec=importlib.util.spec_from_file_location('gtm','gtm.py'); G=importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
rng=np.random.default_rng(0)
for n in (30,60):
    X=rng.normal(size=(n,200)); X[:n//2]+=rng.normal(size=200); F=np.corrcoef(X); np.fill_diagonal(F,0)
    t=time.time(); Qc,hist=G.modified_louvain(F); tc=time.time()-t
    Qh,lab=C.modularity(F)
    print(n, Qc, Qh, C.signed_modularity(F, np.unique(hist[-1],return_inverse=True)[1]), np.array_equal(np.unique(hist[-1],return_inverse=True)[1], np.unique(lab,return_inverse=True)[1]), tc)
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls -a; ls .venv* executed 2>/dev/null | head; grep -n "venv\|def cmd_run\|def run" tools/entry.py | head -30
```

```
.
..
.bash_profile
.bashrc
.claude
.env
.env.development
.env.development.local
.env.local
.env.production
.env.production.local
.env.test
.env.test.local
.git
.gitconfig
.github
.gitignore
.gitmodules
.idea
.mcp.json
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -a executed/domhof-2021; ls executed/domhof-2021/.venv/bin/python 2>&1; sed -n 633,700p tools/entry.py
```

```
.
..
.clean-run.json
.venv
bold_check_domhof_2021.ipynb
reproduce_domhof_2021.ipynb
result.json
executed/domhof-2021/.venv/bin/python
def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
    entry = yaml.safe_load((entry_dir / "entry.yaml").read_text())
    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
    if stamp:
        when = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime(stamp["finished"]))
        for r in stamp["results"]:
            print(f"pass  {r['notebook']}  ({r['seconds']} s, reused)")
        print(f"reused the executed copies of {when}: nothing the run reads has changed since (hash "
              f"{stamp['hash'][:12]}). Nothing was executed and no environment was built; --fresh runs it again.")
        return 0
    (output_dir / STAMP).unlink(missing_ok=True)   # whatever is there is no longer what a run left
    output_dir.mkdir(parents=True, exist_ok=True)
[... 56 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && PY=executed/domhof-2021/.venv/bin/python; $PY - <<'EOF'
import sys, numpy as np, time, importlib.util
sys.path.insert(0,'entries/domhof-2021')
import connectomes as C
spec=importlib.util.spec_from_file_location('LouvainFunctions','louv.py'); L=importlib.util.module_from_spec(spec); sys.modules['LouvainFunctions']=L; spec.loader.exec_module(L)
spec=importlib.util.spec_from_file_location('gtm','gtm.py'); G=importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
rng=np.random.default_rng(0)
for n in (30,60):
    X=rng.normal(size=(n,200)); X[:n//2]+=rng.normal(size=200); F=np.corrcoef(X); np.fill_diagonal(F,0)
    t=time.time(); Qc,hist=G.modified_louvain(F); tc=time.time()-t
    Qh,lab=C.modularity(F)
    fl=np.unique(hist[-1],return_inverse=True)[1]
    print(n, Qc, Qh, C.signed_modularity(F, fl), np.array_equal(fl, np.unique(lab,return_inverse=True)[1]), tc)
EOF
```

```
30 0.07903667064474557 0.07903667064474562 0.12826658719220838 True 0.04871225357055664
60 0.0021851066335378563 0.0021851066335378555 0.10341839744191947 True 0.14720964431762695
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd entries/domhof-2021; sed -n 66,124p connectomes.py; cat entry.yaml
```

```
def file_url(kg_id, name):
    return PROXY + kg_id + "/" + name


def list_files(kg_id):
    """The data proxy's listing of a dataset version (name and bytes of each object)."""
    import json

    with fsspec.open(PROXY + kg_id + "?limit=500", "rb") as f:
        return [(o["name"], o.get("bytes")) for o in json.load(f)["objects"]]


def read_zip(kg_id, atlas, tries=6):
    """Read a whole zip into memory and return a ZipFile on the bytes. The data proxy now and then
    answers a request for an existing file with an error, so a failed read is retried, waiting 15, 30,
    60, ... seconds."""
    import time

    for k in range(tries):
        try:
[... 66 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/domhof-2021; python3 - <<'EOF'
import json
nb=json.load(open('bold_check_domhof_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"=== {i} {c['cell_type']} {c.get('metadata',{}).get('tags')}")
    print(''.join(c['source']))
EOF
```

```
=== 0 markdown None
# Domhof et al. (2021): the BOLD dataset and the link between the two datasets

**Paper.** Domhof, Jung, Eickhoff & Popovych (2021), *Network Neuroscience* 5(3), 798-830,
doi:10.1162/netn_a_00202; claims file `claims/domhof-2021.yaml` (version of record, PMC8567834, and the code at
jugit.fz-juelich.de/inm7/public/parcellation-modelling, commit 92db808).

**Datasets.** EBRAINS:F9DP-WCQ v1.0 (doi:10.25493/F9DP-WCQ, KG id 164b7564-1730-4b51-9c98-308005b620dd), the
parcel BOLD time series, its only published version. EBRAINS:3PMM-FPW v1.2 (doi:10.25493/3PMM-FPW, KG id
2a52e7c3-9aad-49db-bb71-4ed0208ae7cb), the connectomes; why v1.2 is pinned, and that its 19 parcellation zips
are the same files as in the cited v1.0, is shown in `reproduce_domhof_2021.ipynb`.

This notebook tests the link claim `table1-parcel-counts`: that both datasets hold the 19 parcellations of
Table 1 with the paper's parcel counts, for 200 subjects, with four sessions of 1200 volumes in the BOLD
dataset. It also recomputes every session FC from the BOLD series as the Methods describe ("Individual time
series were linearly detrended and z-scored before we constructed the empirical FC matrix by calculating the
Pearson correlation coefficients", Materials and Methods, FC extraction from fMRI) and compares it with the
deposited FC, which shows that subject folders with the same name hold the same person in both datasets, and
that the claims on empirical FC give the same result whichever of the two the FC is taken from.

[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; sed -n 211,265p gtm.py
```

```
def global_efficiency_calc(A, is_paths=False):
    """
    Function that takes a given (weighted) adjacency matrix, converts it to a graph and
    subsequently determines the global efficiency of the graph.
    
    Required input:
    - A (NumPy array with the weighted adjacency matrix or the shortest path lengths)

    Optional input:
    - is_paths (boolean indicating whether A contains the shortest path lengths;
        defaults to False)
    
    Output:
    - ge (float with the global efficiency)
    - paths (NumPy array with the path lengths; only returned if is_paths = False)
    """

    # Quickly check whether is_paths is a boolean value
    if type(is_paths) != bool:
        raise TypeError("is_paths is not a boolean value!")
[... 34 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/domhof-2021/connectomes.py",
 "old_string": "    cc = cc[np.isfinite(cc)]\n    return cc, np.nanmean(D), np.nanmean(1.0 / D)",
 "new_string": "    cc = cc[np.isfinite(cc)]\n    return cc, np.nanmean(D), np.nanmean(1.0 / D)\n\n\ndef closeness_nx(L):\n    \"\"\"Variant, not the code's: networkx.closeness_centrality(G, distance='weight') (Wasserman-Faust\n    form), 1 / mean over reachable nodes scaled by (n_r - 1) / (n - 1), 0 for isolated nodes. Returns\n    the closeness of every node and the number of isolated nodes.\"\"\"\n    D = shortest_paths(L)\n    n = D.shape[0]\n    reach = np.isfinite(D).sum(axis=1)\n    s = np.nansum(D, axis=1)\n    with np.errstate(invalid=\"ignore\", divide=\"ignore\"):\n        cc = np.where(reach > 0, reach / s * reach / (n - 1), 0.0)\n    return cc, int((reach == 0).sum())"
}
```

```
The file entries/domhof-2021/connectomes.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/domhof-2021/connectomes.py",
 "old_string": "    cc, cpl, ge = path_measures(pl)\n    k, th = gamma_fit(cc)\n    out[\"PL closeness shape\"], out[\"PL closeness scale\"] = k, th\n    out[\"PL efficiency\"], out[\"PL char. path length\"] = ge, cpl\n    ses = {m: [] for m in MEASURES[8:]}\n    fc_deg = []",
 "new_string": "    cc, cpl, ge = path_measures(pl)\n    k, th = gamma_fit(cc)\n    out[\"PL closeness shape\"], out[\"PL closeness scale\"] = k, th\n    out[\"PL efficiency\"], out[\"PL char. path length\"] = ge, cpl\n    # Variant (verifier round 1): NetworkX closeness, gamma fitted on its nonzero values.\n    cnx, n_iso = closeness_nx(pl)\n    k, th = gamma_fit(cnx[cnx > 0])\n    out[\"_pl_closeness_nx_shape\"], out[\"_pl_closeness_nx_scale\"] = k, th\n    out[\"_pl_isolated\"] = n_iso\n    ses = {m: [] for m in MEASURES[8:]}\n    fc_mod_orig = []\n    fc_deg = []"
}
```

```
The file entries/domhof-2021/connectomes.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/domhof-2021/connectomes.py",
 "old_string": "        ses[\"FC modularity\"].append(modularity(FC)[0])",
 "new_string": "        q, labs = modularity(FC)\n        ses[\"FC modularity\"].append(q)\n        # Variant (verifier round 1): Q* of the final partition on the original FC, not the compressed one.\n        fc_mod_orig.append(signed_modularity(FC, labs))"
}
```

```
The file entries/domhof-2021/connectomes.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/domhof-2021/connectomes.py",
 "old_string": "    out[\"_fc_degrees\"] = np.concatenate(fc_deg)\n    return out",
 "new_string": "    out[\"_fc_degrees\"] = np.concatenate(fc_deg)\n    out[\"_fc_modularity_orig\"] = np.array(fc_mod_orig)\n    return out"
}
```

```
The file entries/domhof-2021/connectomes.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/domhof-2021/connectomes.py",
 "old_string": "  cancel); this can only differ from the code on exact floating point ties (standard choice).",
 "new_string": "  cancel); this can only differ from the code on exact floating point ties (standard choice).\n  The Q* returned is, as in the code, the one optimize_modularity returns for the last level,\n  Q_star_calc(A_compressed, coms), on the compressed matrix. For signed FC this differs from Q* of\n  the same partition on the original FC (positive and negative weights net out in the compression);\n  the notebook runs the code itself on test matrices and reports the variant on the original FC."
}
```

```
The file entries/domhof-2021/connectomes.py has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/domhof-2021/connectomes.py",
 "old_string": "  as above (closeness_centrality_fit). Unreachable pairs are NaN and left out of the means, as in\n  the code.",
 "new_string": "  as above (closeness_centrality_fit). Unreachable pairs are NaN and left out of the means, and\n  isolated nodes are dropped, as in the code (closeness_centrality_fit sets infinite paths to NaN,\n  takes 1 / np.nanmean and fits the non-NaN values)."
}
```

```
The file entries/domhof-2021/connectomes.py has been updated successfully.
```

**Agent calls Bash**

```bash
cd  python3 -c "
import yaml
d=yaml.safe_load(open('claims/domhof-2021.yaml'))
cl=d['claims'] if isinstance(d,dict) else d
for c in cl:
    if c['id'] in ('gamma-better-than-gaussian','fig2-sc-pl-shape-scale-opposing','fig2gh-pl-efficiency-pathlength-opposing','fig3-fc-granularity','fig4-granularity-inverse-better','fig5-subject-correlations-across-parcellations','fig5ef-craddock38-lower','fig7a-granularity-correlations','fig7d-pc1-variance','fig7b-pc2-shape-loadings','fig2cd-sc-modularity-clustering-granularity'):
        print(c['id'],'::',c['criterion'],'\n')
"
```

```
gamma-better-than-gaussian :: As in the Supplementary Data Sheet and its code (3AnalysisVisualization/DataSheetAtlas.py), per parcellation the SC degrees, PL closeness centralities and FC degrees (arctanh of positive FC) are pooled across the 200 subjects (and the sessions for FC), the positive values are kept, and scipy gamma.fit (loc fixed at 0) and scipy norm.fit are fitted; the fit quality is the KS statistic of scipy kstest against each fitted distribution. "On average" is not defined; read here as the mean KS over the 19 parcellations. Reproduced when the mean gamma KS is lower than the mean normal KS for each of the three metrics. The number of parcellations in which gamma wins, and the same comparison per subject (per subject and session for FC) as a variant, are reported, not judged. 

fig2-sc-pl-shape-scale-opposing :: The paper gives no test. Over the 19 parcellations, the Pearson correlation of the median shape with the median scale (medians over subjects). Fixed here as a standard choice, reproduced when the correlation is negative for both SC degree and PL closeness centrality; shown also with Spearman correlation. 

fig2cd-sc-modularity-clustering-granularity :: Median over subjects per parcellation. Reproduced when, across the 19 parcellations, the median SC modularity correlates positively and the median SC clustering coefficient negatively with N (the Pearson correlation with 1/N, as in Figures 4 and 7A, has the opposite signs). Figure 7A reports both as significant with 1/N; see fig7a-granularity-correlations. 

fig2gh-pl-efficiency-pathlength-opposing :: Medians over subjects per parcellation. Reproduced when the Pearson correlation across the 19 parcellations of median PL global efficiency with median PL characteristic path length is negative, and none of SC degree shape, SC degree scale, PL closeness shape, PL closeness scale, PL global efficiency and PL characteristic path length correlates with 1/N significantly at the Bonferroni level of Fig
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/domhof-2021 && ../../executed/domhof-2021/.venv/bin/python - <<'PYEOF'
import nbformat as nbf
nb = nbf.read('reproduce_domhof_2021.ipynb', as_version=4)
cells = nb.cells
def src(i): return cells[i].source
def rep(i, a, b):
    assert a in cells[i].source, (i, a)
    cells[i].source = cells[i].source.replace(a, b)

# cell 4/5: concatenated FC degrees for the KS variant, and the variants' per-subject values
rep(4, "The concatenated-session FC is\nnot used, as in the code's `build_paper_dataset`.",
    "The concatenated-session FC is\nnot used for the measures, as in the code's `build_paper_dataset`; its degrees enter only a variant of the KS\ncomparison. The same loop keeps two variants the verifier asked for (round 1): the FC modularity of the final\nLouvain partition evaluated on the original FC, and the NetworkX form of PL closeness.")
rep(5, "subj_ks = []      # gamma-better-than-gaussian: per-subject variant\n",
    "subj_ks = []      # gamma-better-than-gaussian: per-subject variant\nextra = {}        # atlas -> variants: FC modularity on the original FC, NetworkX closeness, isolated PL nodes\n")
rep(5, "    n_concat = sum(n.endswith(\"EmpCorrFC_concatenated.csv\") for n in names)\n",
    "    n_concat = sum(n.endswith(\"EmpCorrFC_concatenated.csv\") for n in names)\n"
    "    fdc = [C.degrees(C.fc_weights(C.zero_diag(C.parse_matrix(z.read(f\"{atlas}/2FunctionalConnectivity/{s}/EmpCorrFC_concatenated.csv\")))))\n"
    "           for s in sbj]\n")
rep(5, "    rec[atlas] = r\n",
    "    rec[atlas] = r\n"
    "    extra[atlas] = {k: np.array([x[k] for x in res]) for k in\n"
    "                    (\"_fc_modularity_orig\", \"_pl_closeness_nx_shape\", \"_pl_closeness_nx_scale\", \"_pl_isolated\")}\n")
rep(5, "    for lab, v in ((\"SC degree\", sd), (\"PL closeness\", cc), (\"FC degree\", fd)):",
    "    for lab, v in ((\"SC degree\", sd), (\"PL closeness\", cc), (\"FC degree\", fd),\n                   (\"FC degree (concatenated)\", np.concatenate(fdc))):")
rep(5, "    for x in res:\n        for lab, v in ((\"SC degree\", [x[\"_sc_degrees\"]]), (\"PL closeness\", [x[\"_pl_closeness\"]]),\n                       (\"FC degree\", np.split(x[\"_fc_degrees\"], 4))):",
    "    for x, xc in zip(res, fdc):\n        for lab, v in ((\"SC degree\", [x[\"_sc_degrees\"]]), (\"PL closeness\", [x[\"_pl_closeness\"]]),\n                       (\"FC degree\", np.split(x[\"_fc_degrees\"], 4)), (\"FC degree (concatenated)\", [xc])):")

# cell 9: NetworkX closeness check
rep(9, "del sc1, pl1, fc1", 
    "cnx, n_iso = C.closeness_nx(P)\nref = nx.closeness_centrality(G, distance=\"weight\")\n"
    "print(\"PL closeness, NetworkX form (variant): largest difference from networkx %.2e\" % np.max(np.abs(cnx - np.array([ref[i] for i in range(len(ref))]))))\n"
    "del sc1, pl1, fc1")

# new cell after 9: the paper's own Louvain code
md = nbf.v4.new_markdown_cell(
"The paper's own `modified_louvain` (GraphTheoryMetrics.py and LouvainFunctions.py at commit 92db808, fetched from\n"
"the repository and run unchanged) against the helper, on subject 000 of Desikan-Killiany (70 parcels): SC and the\n"
"four session FCs. The code returns the Q* that `optimize_modularity` computes on the last compressed matrix\n"
"(`Q = Q_star_calc(A, coms_new)` with `A = A_compressed`). For each matrix the cell prints the code's Q, the\n"
"helper's Q, whether the partitions agree, and Q* of the same partition on the original matrix, which the\n"
"Methods' expression (Equation 2, \"The modularity of a network was obtained by maximizing its expression\")\n"
"would also allow.")
code = nbf.v4.new_code_cell(
"import sys, types, urllib.request\n"
"REPO = \"https://jugit.fz-juelich.de/inm7/public/parcellation-modelling/-/raw/92db8083424c98bec852166ef8d1f56cd36c2e4e/\"\n"
"GT = \"1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/\"\n"
"def code_module(name, path):\n"
"    m = types.ModuleType(name)\n"
"    exec(urllib.request.urlopen(REPO + path, timeout=120).read().decode(), m.__dict__)\n"
"    sys.modules[name] = m\n"
"    return m\n"
"code_module(\"LouvainFunctions\", GT + \"LouvainFunctions.py\")\n"
"GTM = code_module(\"GraphTheoryMetrics\", GT + \"GraphTheoryMetrics.py\")\n"
"z = C.read_zip(C.KG_CONNECTOMES, \"070-DesikanKilliany\")\n"
"_, sc1, _, fc1 = C.load_connectomes(z, \"070-DesikanKilliany\")\n"
"del z\n"
"for lab, M in [(\"SC\", C.zero_diag(sc1[0]))] + [(f\"FC {s}\", C.zero_diag(fc1[0, j])) for j, s in enumerate(C.SESSIONS)]:\n"
"    q_code, hist = GTM.modified_louvain(M.copy())\n"
"    q_help, coms = C.modularity(M)\n"
"    part = np.unique(np.array(hist[-1]), return_inverse=True)[1]\n"
"    print(f\"{lab:12s} code Q {q_code:.12f}, helper Q {q_help:.12f}, same partition \"\n"
"          f\"{np.array_equal(part, np.unique(coms, return_inverse=True)[1])}, Q* on the original matrix {C.signed_modularity(M, part):.6f}\")\n"
"del sc1, fc1", metadata={"tags": ["sanity"]})
cells.insert(10, md); cells.insert(11, code)
# indices shift by 2 from here: old i -> i+2
def j(i): return i + 2

# KS cell (old 14)
rep(j(14), "for m in [\"SC degree\", \"PL closeness\", \"FC degree\"]:", "for m in [\"SC degree\", \"PL closeness\", \"FC degree\", \"FC degree (concatenated)\"]:")
rep(j(14), "    print(f\"{m:13s} mean KS", "    print(f\"{m:24s} mean KS")
rep(j(13), "Mean KS over the 19.", "Mean KS over the 19. The concatenated-session FC\n(`EmpCorrFC_concatenated.csv`) is a variant, reported, not judged.")
nbf.write(nb, 'reproduce_domhof_2021.ipynb')
print(len(cells))
PYEOF
```

```
58
```

**Agent calls Bash**

```bash
../../executed/domhof-2021/.venv/bin/python - <<'PYEOF'
import nbformat as nbf
nb = nbf.read('reproduce_domhof_2021.ipynb', as_version=4)
cells = nb.cells
assert cells[54].source.startswith("## Blocked claims")
new = []
new.append(nbf.v4.new_markdown_cell(
"## Sensitivity: two method readings the verifier raised (round 1)\n\n"
"The claims above follow the paper's code. Two details of the code could be read otherwise, and the cells below\n"
"recompute the deciding numbers of every claim they enter under the other reading.\n\n"
"1. **FC modularity.** The code returns Q* of the last compressed matrix (cell above, `modified_louvain`). The\n"
"   variant takes Q* of the same final partition on the original FC (`signed_modularity(FC, labels)`). SC\n"
"   modularity is the same under both, since compression does not change Q for non-negative weights.\n"
"2. **PL closeness.** The code takes 1 / mean shortest path over reachable nodes and drops isolated nodes. The\n"
"   variant is NetworkX `closeness_centrality` (scaled by (n_r - 1)/(n - 1), 0 for isolated nodes), with the\n"
"   gamma fitted to its nonzero values.\n\n"
"`deciding` gives, per claim, the numbers its criterion decides on."))
new.append(nbf.v4.new_code_cell(
"def deciding(M, CR):\n"
"    \"\"\"The deciding numbers of each claim on group medians M (19 x 15) and between-parcellation correlations CR.\"\"\"\n"
"    out = {}\n"
"    rr = lambda a, b: stats.pearsonr(a, b)[0]\n"
"    inv = 1 / NPARC\n"
"    out[\"fig2-opposing: r SC shape/scale, r PL shape/scale\"] = (rr(M[\"SC degree shape\"], M[\"SC degree scale\"]),\n"
"                                                         rr(M[\"PL closeness shape\"], M[\"PL closeness scale\"]))\n"
"    six = [\"SC degree shape\", \"SC degree scale\", \"PL closeness shape\", \"PL closeness scale\", \"PL efficiency\", \"PL char. path length\"]\n"
"    out[\"fig2gh: largest |r| with 1/N of the six (bound 0.7319)\"] = max(abs(rr(inv, M[m])) for m in six)\n"
"    out[\"fig3: r with 1/N, FC degree scale, modularity, clustering, path length\"] = tuple(\n"
"        rr(inv, M[m]) for m in (\"FC degree scale\", \"FC modularity\", \"FC clustering\", \"FC char. path length\"))\n"
"    lin = [m for m in C.MEASURES if C.r2_line(NPARC, M[m]) > C.r2_line(inv, M[m])]\n"
"    out[\"fig4-inverse-better: measures with R2 on N higher\"] = (len(lin), \", \".join(lin))\n"
"    ratio = {m: np.std(C.granularity_residuals(NPARC.astype(float), M[m].values), ddof=1) / M[m].std(ddof=1) for m in C.MEASURES}\n"
"    out[\"fig4-residuals: ratios SC mod, SC clust, FC mod, FC clust\"] = tuple(ratio[m] for m in seg)\n"
"    out[\"fig4-residuals: other measures with ratio > 0.7\"] = sum(ratio[m] > 0.7 for m in C.MEASURES if m not in seg)\n"
"    med = {m: np.median(CR[m][iu]) for m in C.MEASURES}\n"
"    out[\"fig5: lowest high median, highest low median\"] = (min(med[m] for m in HIGH), max(med[m] for m in LOW))\n"
"    lowest = []\n"
"    for m in (\"FC degree shape\", \"FC degree scale\", \"FC modularity\", \"FC clustering\"):\n"
"        Cm = CR[m].copy(); np.fill_diagonal(Cm, np.nan)\n"
"        lowest.append(int(np.nanargmin(np.nanmean(Cm, axis=1))) + 1)\n"
"    out[\"fig5ef: atlas with lowest mean r (FC shape, scale, mod, clust)\"] = tuple(lowest)\n"
"    out[\"fig7a: named six passing the bound\"] = sum(abs(rr(inv, M[m])) > RCRIT for m in SIX)\n"
"    fr, _, ld = C.pca(M[LABELS].values)\n"
"    out[\"fig7d: PC1, PC2 variance (%)\"] = (100 * fr[0], 100 * fr[1])\n"
"    pc2 = dict(zip(LABELS, ld[1]))\n"
"    out[\"fig7b (blocked): PC2 loadings SC shape, PL shape, FC shape, PL efficiency\"] = tuple(\n"
"        pc2[m] for m in (\"SC degree shape\", \"PL closeness shape\", \"FC degree shape\", \"PL efficiency\"))\n"
"    return out\n\n"
"def fmt(v):\n"
"    if isinstance(v, tuple):\n"
"        return \", \".join(fmt(x) for x in v)\n"
"    return f\"{v:.3f}\" if isinstance(v, (float, np.floating)) else str(v)\n\n"
"def compare(M2, CR2, name):\n"
"    a, b = deciding(MED, CORR), deciding(M2, CR2)\n"
"    print(pd.DataFrame({\"code's reading\": {k: fmt(v) for k, v in a.items()}, name: {k: fmt(v) for k, v in b.items()}}).to_string())\n"))
new.append(nbf.v4.new_markdown_cell("### 1. FC modularity on the original FC"))
new.append(nbf.v4.new_code_cell(
"q_orig = {a: extra[a][\"_fc_modularity_orig\"] for a in ATLASES}\n"
"d = np.concatenate([(q_orig[a] - rec[a][\"FC modularity\"]).ravel() for a in ATLASES])\n"
"print(f\"Q* on the original FC minus the code's Q, over all {d.size} session FCs: median {np.median(d):+.4f}, \"\n"
"      f\"range {d.min():+.4f} to {d.max():+.4f}\")\n"
"M1 = MED.copy()\n"
"M1[\"FC modularity\"] = [np.median(q_orig[a].ravel()) for a in ATLASES]\n"
"print(pd.DataFrame({\"code's Q\": MED[\"FC modularity\"], \"Q* on FC\": M1[\"FC modularity\"]}, index=IDX).T.to_string(float_format=lambda v: f\"{v:.4f}\"))\n"
"CR1 = dict(CORR)\n"
"CR1[\"FC modularity\"] = np.corrcoef(np.array([q_orig[a].ravel() for a in ATLASES]))\n"
"compare(M1, CR1, \"FC modularity: Q* on FC\")", metadata={"tags": ["sensitivity:fc-modularity"]}))
new.append(nbf.v4.new_markdown_cell("### 2. PL closeness in the NetworkX form, and the isolated nodes"))
new.append(nbf.v4.new_code_cell(
"iso = pd.DataFrame({\"N\": NPARC,\n"
"                    \"subjects with isolated PL nodes\": [int((extra[a][\"_pl_isolated\"] > 0).sum()) for a in ATLASES],\n"
"                    \"isolated nodes, total\": [int(extra[a][\"_pl_isolated\"].sum()) for a in ATLASES],\n"
"                    \"most in one subject\": [int(extra[a][\"_pl_isolated\"].max()) for a in ATLASES]}, index=IDX)\n"
"print(iso.T.to_string())\n"
"M2 = MED.copy()\n"
"M2[\"PL closeness shape\"] = [np.median(extra[a][\"_pl_closeness_nx_shape\"]) for a in ATLASES]\n"
"M2[\"PL closeness scale\"] = [np.median(extra[a][\"_pl_closeness_nx_scale\"]) for a in ATLASES]\n"
"print(pd.DataFrame({\"shape, code\": MED[\"PL closeness shape\"], \"shape, NetworkX\": M2[\"PL closeness shape\"],\n"
"                    \"scale, code\": MED[\"PL closeness scale\"], \"scale, NetworkX\": M2[\"PL closeness scale\"]},\n"
"                   index=IDX).T.to_string(float_format=lambda v: f\"{v:.4g}\"))\n"
"CR2 = dict(CORR)\n"
"for m, k in ((\"PL closeness shape\", \"_pl_closeness_nx_shape\"), (\"PL closeness scale\", \"_pl_closeness_nx_scale\")):\n"
"    CR2[m] = np.corrcoef(np.array([extra[a][k] for a in ATLASES]))\n"
"compare(M2, CR2, \"PL closeness: NetworkX\")", metadata={"tags": ["sensitivity:closeness"]}))
for k, c in enumerate(new):
    cells.insert(54 + k, c)
nbf.write(nb, 'reproduce_domhof_2021.ipynb')
for i, c in enumerate(cells[54:], 54):
    print(i, c.source[:60].replace("\n", " "))
PYEOF
```

```
54 ## Sensitivity: two method readings the verifier raised (rou
55 def deciding(M, CR):     """The deciding numbers of each cla
56 ### 1. FC modularity on the original FC
57 q_orig = {a: extra[a]["_fc_modularity_orig"] for a in ATLASE
58 ### 2. PL closeness in the NetworkX form, and the isolated n
59 iso = pd.DataFrame({"N": NPARC,                     "subject
60 ## Blocked claims: the model simulations  The goodness-of-fi
61 z = C.read_zip(C.KG_CONNECTOMES, "100-Schaefer17Networks") _
62 ## Summary  | Claim | Outcome | |---|---| | table1-parcel-co
63 print(f"notebook runtime {(time.time() - T0) / 60:.1f} min;
```

**Agent calls Bash**

```bash
../../executed/domhof-2021/.venv/bin/python - <<'PYEOF'
import nbformat as nbf
nb = nbf.read('reproduce_domhof_2021.ipynb', as_version=4)
cells = nb.cells
def rep(i, a, b):
    assert a in cells[i].source, (i, a)
    cells[i].source = cells[i].source.replace(a, b)
rep(60, "values of coupling and delay per subject, session FC, parcellation and model",
    "values of coupling and delay per subject, parcellation and model")
rep(60, "only (no noise model, BOLD transform or FC), so it underestimates the cost.",
    "only (no noise model, BOLD transform or FC). The models take only SC and PL (Methods; the empirical FC enters\n"
    "only the comparison), so each grid point is simulated once per subject, and the four session FCs are compared\n"
    "with the same simulated FC; the round-1 estimate counted each simulation four times. The paper's simulations\n"
    "are compiled code, faster per step than this numpy loop, so the cell also gives the cost if they were 100 times\n"
    "faster.")
rep(61, "n_sims = 19 * 200 * 4 * 3072", "n_sims = 19 * 200 * 3072")
rep(61, "print(f\"{n_sims:,} simulations per model (19 parcellations x 200 subjects x 4 session FCs x 3072 grid points)\")",
    "print(f\"{n_sims:,} simulations per model (19 parcellations x 200 subjects x 3072 grid points)\")")
rep(61, "print(f\"estimate: {cpu_h:,.0f} CPU hours, {cpu_h / 4 / 24:,.0f} days on the runner's 4 CPUs; the run has 5 hours\")",
    "print(f\"estimate: {cpu_h:,.0f} CPU hours, {cpu_h / 4 / 24:,.0f} days on the runner's 4 CPUs; the run has 5 hours\")\n"
    "print(f\"at 100 times this speed: {cpu_h / 100:,.0f} CPU hours, {cpu_h / 100 / 4:,.0f} hours on 4 CPUs\")")
md = nbf.v4.new_markdown_cell(
"### fig7b-pc2-shape-loadings: the part that does not need the goodness-of-fit\n\n"
"The criterion fixes the sign of PC2 by its regression coefficient on the median goodness-of-fit, which needs the\n"
"simulations, so the claim stays blocked. The pattern the claim names does not depend on that sign: the PC2\n"
"loadings of SC degree shape, PL closeness shape and FC degree shape must share a sign and PL efficiency must have\n"
"the other. The cell checks that part (reported, not judged).")
code = nbf.v4.new_code_cell(
"frac, _, loadings = C.pca(MED[LABELS].values)\n"
"pc2 = pd.Series(loadings[1], index=LABELS)\n"
"shapes = pc2[[\"SC degree shape\", \"PL closeness shape\", \"FC degree shape\"]]\n"
"print(pc2[[\"SC degree shape\", \"PL closeness shape\", \"FC degree shape\", \"PL efficiency\"]].to_string(float_format=lambda v: f\"{v:+.3f}\"))\n"
"same = bool((np.sign(shapes) == np.sign(shapes.iloc[0])).all())\n"
"print(f\"\\nthe three shape loadings share a sign: {same}; PL efficiency has the other: {np.sign(pc2['PL efficiency']) == -np.sign(shapes.iloc[0])}\")\n"
"print(\"so under one of the two signs of PC2 the claim's pattern appears; which sign the criterion picks needs the goodness-of-fit\")",
metadata={"tags": ["blocked:fig7b-sign-free"]})
cells.insert(62, md); cells.insert(63, code)
nbf.write(nb, 'reproduce_domhof_2021.ipynb')
PYEOF
date -u
```

```
Tue Dec 15 11:44:20 UTC 2026
```

**Agent calls Bash**

```bash
cd  grep -n "tag" tools/entry.py | head -40
```

```
21:- each notebook has a cell tagged `sanity` that prints what was loaded;
239:        if not any("sanity" in c.metadata.get("tags", []) for c in nb.cells if c.cell_type == "code"):
240:            report.error(rel / name, "no code cell tagged `sanity` (the data check; see docs/protocol.md)")
387:            # The code that shows a finding: a tagged cell of one of the entry's notebooks, as for an outcome. From
389:            shown, tag = f.get("notebook"), f.get("output")
390:            if bool(shown) != bool(tag):
395:                report.error(where, f"finding {n}: it is {f['severity']}; name the notebook and the tagged cell whose "
401:                elif shown in present and tag:
403:                    if not any(tag in c.metadata.get("tags", []) for c in cells):
404:                        report.error(where, f"finding {n}: no cell tagged {tag!r} in {shown}")
467:            tag = outcome.get("output")
468:            if notebook in present and tag:
470:                if not any(tag in c.metadata.get("tags", []) for c in nb.cells):
471:                    report.error(path.relative_to(ROOT), f"no cell tagged {tag!r} in {notebook}")
546:def tagged_outputs(notebook: Path) -> dict[str, str]:
547:    """The text each claim-tagged cell of an executed notebook printed, by tag."""
552:        for tag in cell.get("metadata", {}).get("tags", []):
553:            if tag.startswith("claim:"):
557:                out[tag] = "".join(t if isinstance(t, str) else "".join(t) for t in text)
581:        a, b = tagged_outputs(old), tagged_outputs(new)
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/domhof-2021 && ../../executed/domhof-2021/.venv/bin/python - <<'PYEOF'
import nbformat as nbf
nb = nbf.read('bold_check_domhof_2021.ipynb', as_version=4)
cells = nb.cells
def rep(i, a, b):
    assert a in cells[i].source, (i, a)
    cells[i].source = cells[i].source.replace(a, b)
rep(7, "rows, worst = [], []\n", "rows, worst = [], []\nlayout = {}   # every entry of each BOLD zip, with the subject folder replaced by <sbj>\n")
rep(7, "    names = zb.namelist()\n",
    "    names = zb.namelist()\n"
    "    layout[atlas] = pd.Series([\"/\".join(\"<sbj>\" if k == 1 and p.isdigit() else p for k, p in enumerate(n.split(\"/\")))\n"
    "                               for n in names]).value_counts()\n")
rep(8, "print(link.to_string(index=False))",
    "print(link.to_string(index=False))\n"
    "# Everything the BOLD zips hold: each entry with the subject folder replaced by <sbj>, and its count.\n"
    "pat = pd.concat({a: v for a, v in layout.items()}).rename(\"count\").reset_index()\n"
    "pat.columns = [\"atlas\", \"entry\", \"count\"]\n"
    "pat[\"entry\"] = [e.replace(a, \"<atlas>\", 1) for a, e in zip(pat.atlas, pat.entry)]\n"
    "print(\"\\nentries of the BOLD zips (the same in all 19):\", pat.groupby([\"entry\", \"count\"]).size().to_dict())\n"
    "print(\"file types:\", sorted({e.rsplit('.', 1)[-1] for e in pat.entry if not e.endswith('/')}))\n"
    "print(\"any entry other than a parcel BOLD series or a folder:\",\n"
    "      sorted({e for e in pat.entry if not (e.endswith('/') or e.endswith('_BOLD.tsv'))}))")
rep(11, "F = np.corrcoef(detrend(X, axis=0).T)",
    "Y = detrend(X, axis=0)\nF = np.corrcoef(((Y - Y.mean(0)) / Y.std(0)).T)")
nbf.write(nb, 'bold_check_domhof_2021.ipynb')
PYEOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
time ../../executed/domhof-2021/.venv/bin/python - <<'PYEOF'
import numpy as np, sys, types, urllib.request, time
import connectomes as C
z = C.read_zip(C.KG_CONNECTOMES, "070-DesikanKilliany")
_, sc1, pl1, fc1 = C.load_connectomes(z, "070-DesikanKilliany")
t=time.time(); r = C.subject_measures(sc1[0], pl1[0], fc1[0]); print(time.time()-t)
print({k: v for k, v in r.items() if not k.startswith("_s") and k not in ("_pl_closeness","_fc_degrees")})
REPO = "https://jugit.fz-juelich.de/inm7/public/parcellation-modelling/-/raw/92db8083424c98bec852166ef8d1f56cd36c2e4e/"
GT = "1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/"
def code_module(name, path):
    m = types.ModuleType(name)
    exec(urllib.request.urlopen(REPO + path, timeout=120).read().decode(), m.__dict__)
    sys.modules[name] = m
    return m
code_module("LouvainFunctions", GT + "LouvainFunctions.py")
GTM = code_module("GraphTheoryMetrics", GT + "GraphTheoryMetrics.py")
for lab, M in [("SC", C.zero_diag(sc1[0]))] + [(f"FC {s}", C.zero_diag(fc1[0, j])) for j, s in enumerate(C.SESSIONS)]:
    t=time.time(); q_code, hist = GTM.modified_louvain(M.copy())
    q_help, coms = C.modularity(M)
    part = np.unique(np.array(hist[-1]), return_inverse=True)[1]
    print(f"{lab:12s} code Q {q_code:.12f}, helper Q {q_help:.12f}, same partition "
          f"{np.array_equal(part, np.unique(coms, return_inverse=True)[1])}, Q* on the original matrix {C.signed_modularity(M, part):.6f}", time.time()-t)
PYEOF
```

```
0.05020284652709961
{'SC degree shape': 1.72359207631486, 'SC degree scale': np.float64(56971.63411937098), 'SC modularity': np.float64(0.4676952699536101), 'SC clustering': 0.006284166494249396, 'PL closeness shape': 44.11786796331505, 'PL closeness scale': np.float64(0.0002528736900892492), 'PL efficiency': np.float64(0.013854814947445162), 'PL char. path length': np.float64(91.63952287185555), '_pl_closeness_nx_shape': 44.11786796331505, '_pl_closeness_nx_scale': np.float64(0.0002528736900892492), '_pl_isolated': 0, 'FC degree shape': array([3.06361366, 4.10267187, 2.24667523, 3.00984255]), 'FC degree scale': array([10.87503492,  9.77565494, 10.5010173 ,  8.38210028]), 'FC modularity': array([0.0446926 , 0.04473472, 0.12060639, 0.06561231]), 'FC clustering': array([0.25420858, 0.28130695, 0.19849739, 0.1888941 ]), 'FC char. path length': array([3.23407373, 2.54561282, 5.29649958, 3.95669973]), 'rho SC,FC': array([0.30363358, 0.27924704, 0.30172861, 0.33501188]), '_fc_modularity_orig': array([0.04446125, 0.04470886, 0.11854286, 0.06589729])}
SC           code Q 0.467695269954, helper Q 0.467695269954, same partition True, Q* on the original matrix 0.467695 0.24135661125183105
FC REST1-LR  code Q 0.044692596550, helper Q 0.044692596550, same partition True, Q* on the original matrix 0.044461 0.2164912223815918
FC REST1-RL  code Q 0.044734717889, helper Q 0.044734717889, same partition True, Q* on the original matrix 0.044709 0.21208763122558594
FC REST2-LR  code Q 0.120606386390, helper Q 0.120606386390, same partition True, Q* on the original matrix 0.118543 0.2079775333404541
FC REST2-RL  code Q 0.065612308371, helper Q 0.065612308371, same partition True, Q* on the original matrix 0.065897 0.22508740425109863

real	0m9.839s
user	0m3.367s
sys	0m0.139s
```

**Agent calls Bash**

```bash
cd  && date -u && python tools/entry.py all entries/domhof-2021 2>&1 | tail -30; date -u
```

```
Tue Dec 15 11:44:52 UTC 2026
Installed kernelspec registry-domhof-2021 in executed/domhof-2021/.venv/share/jupyter/kernels/registry-domhof-2021
0 error(s)
pass  reproduce_domhof_2021.ipynb  (760 s)
pass  bold_check_domhof_2021.ipynb  (1007 s)
Tue Dec 15 12:14:29 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
for f in ['executed/domhof-2021/reproduce_domhof_2021.ipynb']:
    nb=json.load(open(f))
    for i,c in enumerate(nb['cells']):
        if c['cell_type']!='code' or i in (5,): continue
        if i < 11 and i not in (9,11): continue
        print(f"=== {i} {c.get('metadata',{}).get('tags')}")
        for o in c.get('outputs',[]):
            if 'text' in o: print(''.join(o['text'])[-6000:])
            elif 'data' in o and 'text/plain' in o['data'] and 'image/png' not in o['data']: print(''.join(o['data']['text/plain']))
EOF
```

```
=== 9 ['sanity']
clustering SC: helper 0.0062841665, networkx 0.0062841665
clustering FC: helper 0.2542085828, networkx 0.2542085828
PL shortest paths: largest difference from networkx 0.00e+00
PL closeness, NetworkX form (variant): largest difference from networkx 3.47e-18

=== 11 ['sanity']
SC           code Q 0.467695269954, helper Q 0.467695269954, same partition True, Q* on the original matrix 0.467695

FC REST1-LR  code Q 0.044692596550, helper Q 0.044692596550, same partition True, Q* on the original matrix 0.044461

FC REST1-RL  code Q 0.044734717889, helper Q 0.044734717889, same partition True, Q* on the original matrix 0.044709

FC REST2-LR  code Q 0.120606386390, helper Q 0.120606386390, same partition True, Q* on the original matrix 0.118543

FC REST2-RL  code Q 0.065612308371, helper Q 0.065612308371, same partition True, Q* on the original matrix 0.065897

=== 13 ['sanity']
non-finite values per measure (over all subjects, sessions and atlases): {'SC degree shape': 0, 'SC degree scale': 0, 'SC modularity': 0, 'SC clustering': 0, 'PL closeness shape': 0, 'PL closeness scale': 0, 'PL efficiency': 0, 'PL char. path length': 0, 'FC degree shape': 0, 'FC degree scale': 0, 'FC modularity': 0, 'FC clustering': 0, 'FC char. path length': 0, 'rho SC,FC': 0}
      N      1/N  SC degree shape  SC degree scale  SC modularity  SC clustering  PL closeness shape  PL closeness scale  PL efficiency  PL char. path length  FC degree shape  FC degree scale  FC modularity  FC clustering  FC char. path length  rho SC,FC
[... 314 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import numpy as np
N=np.array([31,56,103,167,38,56,108,160,79,156,100,200,48,96,70,86,92,150,210])
a=np.array('0.0847 0.1190 0.1367 0.1594 0.0620 0.0927 0.1272 0.1462 0.1075 0.1439 0.1344 0.1548 0.0945 0.1075 0.1057 0.0949 0.1116 0.1222 0.1492'.split(),float)
b=np.array('0.0851 0.1190 0.1355 0.1571 0.0621 0.0928 0.1265 0.1442 0.1073 0.1419 0.1327 0.1520 0.0944 0.1074 0.1045 0.0951 0.1115 0.1211 0.1463'.split(),float)
for y in (a,b): print(np.corrcoef(1/N,y)[0,1], np.sqrt(1-np.corrcoef(1/N,y)[0,1]**2))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
executed/domhof-2021/.venv/bin/python -c "
import numpy as np
N=np.array([31,56,103,167,38,56,108,160,79,156,100,200,48,96,70,86,92,150,210])
a=np.array('0.0847 0.1190 0.1367 0.1594 0.0620 0.0927 0.1272 0.1462 0.1075 0.1439 0.1344 0.1548 0.0945 0.1075 0.1057 0.0949 0.1116 0.1222 0.1492'.split(),float)
b=np.array('0.0851 0.1190 0.1355 0.1571 0.0621 0.0928 0.1265 0.1442 0.1073 0.1419 0.1327 0.1520 0.0944 0.1074 0.1045 0.0951 0.1115 0.1211 0.1463'.split(),float)
for y in (a,b): print(np.corrcoef(1/N,y)[0,1], np.sqrt(1-np.corrcoef(1/N,y)[0,1]**2), np.corrcoef(N,y)[0,1]**2)
"
```

```
-0.8393824696797861 0.5435412308135077 0.7617180608497895
-0.839146038765396 0.5439061735486597 0.7513453268401552
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
nb=json.load(open('executed/domhof-2021/bold_check_domhof_2021.ipynb'))
for i in (8,10,11):
    c=nb['cells'][i]
    for o in c.get('outputs',[]):
        if 'text' in o: print(''.join(o['text'])[-3000:])
EOF
```

```
[4] [(1200, 160)]          True                800 4.999999e-09     4.999998e-09
     9                 079-Shen2013        79      79            200              4          200            200                    [4]  [(1200, 79)]          True                800 4.999999e-09     4.999995e-09
    10                 156-Shen2013       156     156            200              4          200            200                    [4] [(1200, 156)]          True                800 5.000000e-09     5.000000e-09
    11       100-Schaefer17Networks       100     100            200              4          200            200                    [4] [(1200, 100)]          True                800 5.000000e-09     4.999994e-09
    12       200-Schaefer17Networks       200     200            200              4          200            200                    [4] [(1200, 200)]          True                800 5.000001e-09     5.000000e-09
    13 048-HarvardOxfordMaxProbThr0        48      48            200              4          200            200                    [4]  [(1200, 48)]          True                800 4.999991e-09     4.999982e-09
    14 096-HarvardOxfordMaxProbThr0        96      96            200              4          200            200                    [4]  [(1200, 96)]          True                800 5.000000e-09     4.999995e-09
    15          070-DesikanKilliany        70      70            200              4          200            200                    [4]  [(1200, 70)]          True                800 5.000000e-09     4.999992e-09
    16          086-EconomoKoskinas        86      86            200              4          200            200                    [4]  [(1200, 86)]          True                800 4.999996e-09     4.999990e-09
    17                    092-AALV2        92      92            200              4          200            200                    [4]  [(1200, 92)]          True                800 4.999999e-09     4.999989e-09
    18     
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/domhof-2021; python3 -c "
import json
nb=json.load(open('reproduce_domhof_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    s=''.join(c['source'])
    if c['cell_type']=='markdown': print(i, s[:80].replace(chr(10),' '))
"
```

```
0 # Reproducing Domhof, Jung, Eickhoff & Popovych (2021): empirical connectomes ac
2 ## Data check  The file listings of the pinned version and of the version the pa
4 Load every parcellation and compute the measures of every subject. For each atla
8 The helper's matrix forms of the clustering coefficient and the shortest paths a
10 The paper's own `modified_louvain` (GraphTheoryMetrics.py and LouvainFunctions.p
12 The group values: for each parcellation the 800 x 15 matrix of `build_paper_data
15 ## gamma-better-than-gaussian  > On average the gamma distribution fits the degr
17 **Result: reproduced.** The mean KS statistic over the 19 parcellations is lower
18 ## fig2a-sc-degree-shape-range  > The median shape parameter of the SC degree di
20 **Result: reproduced.** The median SC degree shape is 1.065 for von Economo-Kosk
21 ## fig2-sc-pl-shape-scale-opposing  > Across parcellations the scale parameter m
23 **Result: reproduced.** Across parcellations the median shape and scale correlat
24 ## fig2cd-sc-modularity-clustering-granularity  > The modularity of the empirica
26 **Result: reproduced.** The median SC modularity correlates positively with N (r
27 ## fig2gh-pl-efficiency-pathlength-opposing  > The global efficiency and the cha
29 **Result: reproduced.** Median PL efficiency and PL characteristic path length c
30 ## fig3-fc-granularity  > For the empirical FC, the degree scale parameter, the 
32 **Result: reproduced.** FC degree scale (r = -0.780), FC modularity (-0.839) and
33 ## fig3a-fc-shape-atlases-5-11  > The FC degree shape parameter varies across pa
35 **Result: reproduced.** Craddock 38 (5, 11.60) and Schaefer 100 (11, 10.45) have
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
../../executed/domhof-2021/.venv/bin/python - <<'PYEOF'
import nbformat as nbf
nb = nbf.read('reproduce_domhof_2021.ipynb', as_version=4)
cells = nb.cells
def rep(i, a, b):
    assert a in cells[i].source, (i, a)
    cells[i].source = cells[i].source.replace(a, b)
rep(17, "but in only 2.2% of the per-session FC fits.",
    "but in only 2.2% of the per-session FC fits, so for FC the pooled result does not hold subject by subject. With the concatenated-session FC in place of the four sessions (variant), the pooled mean KS is 0.0379 for gamma against 0.0522 for the normal, gamma better in 16 of 19 parcellations, and per subject gamma is better in 1.9% of fits.")
cells[41].source = ("**Result: not reproduced.** The ratio of residual to raw standard deviation is 0.272 for SC modularity, 0.358 for SC clustering and 0.419 for FC clustering, but 0.544 for FC modularity, above the 0.5 the criterion fixes. 8 of the 10 other measures keep a ratio above 0.7 (FC degree scale 0.625 and rho SC,FC 0.653 do not). The criterion is not met. The ratio is the square root of 1 - R2 of the 1/N fit, so it restates the R2 of fig4. The paper's own wording, residuals with \"a lower scale than the raw data\", holds for all four segregation measures (every ratio is below 1), and the FC modularity ratio is lower than that of any of the 10 other measures; the miss rests on the 0.5 threshold, which the claims file fixed and the paper does not give. With FC modularity taken on the original FC (sensitivity cell below) the ratio is the same to three decimals.")
cells.insert(58, nbf.v4.new_markdown_cell(
"**Result:** the code's Q and Q* of the same partition on the original FC differ by a median of -0.0006 per session FC (up to -0.152 in one), and the group medians by at most 0.003. No claim's deciding number changes beyond the third decimal: fig3, fig4, fig4-residuals (FC modularity ratio 0.544 under both), fig5, fig5ef and fig7a give the same values, and fig7d gives 47.96% and 35.63% against 47.98% and 35.64%. Every outcome is the same under both readings."))
cells.insert(61, nbf.v4.new_markdown_cell(
"**Result:** isolated PL nodes occur in 5 of the 19 parcellations (atlases 4, 7, 8, 10 and 17), in 9 to 61 of the 200 subjects, at most 2 per subject. The NetworkX form changes the median closeness shape in no parcellation and the median scale only for atlas 10 (0.0001104 against 0.0001106). No claim's deciding number changes beyond the third decimal, and every outcome is the same under both readings."))
nbf.write(nb, 'reproduce_domhof_2021.ipynb')
for i,c in enumerate(cells[60:], 60): print(i, c.source[:50].replace("\n"," "))
PYEOF
```

```
60 iso = pd.DataFrame({"N": NPARC,                   
61 **Result:** isolated PL nodes occur in 5 of the 19
62 ## Blocked claims: the model simulations  The good
63 z = C.read_zip(C.KG_CONNECTOMES, "100-Schaefer17Ne
64 ### fig7b-pc2-shape-loadings: the part that does n
65 frac, _, loadings = C.pca(MED[LABELS].values) pc2 
66 ## Summary  | Claim | Outcome | |---|---| | table1
67 print(f"notebook runtime {(time.time() - T0) / 60:
```

**Agent calls Bash**

```bash
../../executed/domhof-2021/.venv/bin/python - <<'PYEOF'
import nbformat as nbf
nb = nbf.read('reproduce_domhof_2021.ipynb', as_version=4)
c = nb.cells[66]
def rep(a, b):
    assert a in c.source, a
    c.source = c.source.replace(a, b)
rep("| fig4-granularity-residuals | partially reproduced (FC modularity ratio 0.544, above 0.5) |",
    "| fig4-granularity-residuals | not reproduced (FC modularity ratio 0.544, above 0.5) |")
rep("""(checked above), and the Louvain modularity follows the code's deterministic algorithm with the change in
modularity in closed form; on test subjects it gave the code's Q to 1e-15 (not run here).""",
"""(checked above), and the Louvain modularity follows the code's deterministic algorithm with the change in
modularity in closed form; on subject 000 of Desikan-Killiany the paper's own `modified_louvain`, run unchanged,
gives the same partitions and the same Q to 12 decimals (cell above). As in the code, Q* is that of the last
compressed matrix; Q* of the same partition on the original FC, and the NetworkX form of PL closeness, change no
outcome (section "Sensitivity").""")
rep("readings the claims file allows give the same results.", "readings the claims file allows give the same results. The cost of the simulations is estimated from a numpy\nloop, not the paper's compiled code; even at 100 times its speed it is far beyond this run.")
rep("`finding-no-simulations`), and rerunning the grid searches is estimated above at about a million CPU hours.",
    "`finding-no-simulations`; the BOLD zips hold only the BOLD series and three text files per parcellation, cell 8 of\n`bold_check_domhof_2021.ipynb`), and rerunning the grid searches is estimated above at about 230,000 CPU hours.")
nbf.write(nb, 'reproduce_domhof_2021.ipynb')
PYEOF
grep -n "million\|1.14\|partially" README.md ../../attempts/domhof-2021-01.yaml
```

```
README.md:32:million CPU hours, so every claim on the models is blocked. The attempt record, with the reasons and
../../attempts/domhof-2021-01.yaml:125:  outcome: partially_reproduced
../../attempts/domhof-2021-01.yaml:158:    model's 255,000 steps at the same cost per step the estimate is about 1.14 million CPU hours, nearly
../../attempts/domhof-2021-01.yaml:167:    estimated at about 1.14 million CPU hours).
../../attempts/domhof-2021-01.yaml:283:    Rerunning the grid searches is estimated at over a million CPU hours.
```

**Agent calls Bash**

```bash
sed -n 28,50p README.md
```

```
A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

No simulated output is deposited, and rerunning the paper's grid searches is estimated at over a
million CPU hours, so every claim on the models is blocked. The attempt record, with the reasons and
the differences from the paper's method, is
[`attempts/domhof-2021-01.yaml`](../../attempts/domhof-2021-01.yaml).

Checks made: the file listings and the identity of the cited and pinned versions; matrix sizes,
symmetry, integer streamline counts, PL nonzero exactly where SC is, FC range and diagonal, and
duplicate matrices or BOLD files, for every parcellation and subject; that subject folders mark the
same subject across parcellations (per-subject totals correlate) and across the two datasets (FC
recomputed from BOLD equals the deposited FC to 5e-9); four BOLD sessions of 1200 volumes for every
subject; and the helper's graph measures against the NetworkX calls of the paper's code.

- `reproduce_domhof_2021.ipynb`: the graph measures of every subject and parcellation and the
  claims on them. It takes about 16 minutes, most of it the modularity of 19,000 matrices.
- `bold_check_domhof_2021.ipynb`: the BOLD dataset, the link claim and the FC recomputed from BOLD.
  It takes about 25 minutes, most of it streaming 11 GB of BOLD series.
- `connectomes.py`: loading from the EBRAINS data proxy and the paper's graph measures (gamma fits,
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
executed/domhof-2021/.venv/bin/python 2>/dev/null; ../../executed/domhof-2021/.venv/bin/python - <<'PYEOF'
p = 'README.md'
s = open(p).read()
for a, b in [
 ("| Granularity residuals vary less for modularity and clustering | Partially reproduced |",
  "| Granularity residuals vary less for modularity and clustering | Not reproduced |"),
 ("estimated at over a\nmillion CPU hours,", "estimated at over\n200,000 CPU hours,"),
 ("subject; and the helper's graph measures against the NetworkX calls of the paper's code.",
  "subject; the helper's graph measures against the NetworkX calls of the paper's code, and its\nmodularity against the paper's own `modified_louvain`, run unchanged. Two readings of the code's\nmethods that a verifier raised (FC modularity on the original FC, NetworkX closeness) are run as\nsensitivity analyses and change no outcome."),
 ("It takes about 16 minutes", "It takes about 13 minutes"),
 ("It takes about 25 minutes", "It takes about 17 minutes"),
]:
    assert a in s, a
    s = s.replace(a, b)
open(p, 'w').write(s)
PYEOF
grep -n "Partially\|partially" README.md; sed -i 's/runtime_minutes: 16/runtime_minutes: 13/; s/runtime_minutes: 25/runtime_minutes: 17/' entry.yaml; grep runtime entry.yaml
```

```
runtime_minutes: 13
  runtime_minutes: 17
```

**Agent calls Bash**

```bash
cd  && date -u && python tools/entry.py all entries/domhof-2021 2>&1 | tail -5; date -u
```

```
Tue Dec 15 12:15:33 UTC 2026
Installed kernelspec registry-domhof-2021 in executed/domhof-2021/.venv/share/jupyter/kernels/registry-domhof-2021
0 error(s)
pass  reproduce_domhof_2021.ipynb  (747 s)
pass  bold_check_domhof_2021.ipynb  (1010 s)
Tue Dec 15 12:45:00 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json
nb=json.load(open('executed/domhof-2021/reproduce_domhof_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    t=c.get('metadata',{}).get('tags') or []
    if c['cell_type']=='code' and any(x.startswith(('claim:','sensitivity','blocked')) for x in t) or i==11:
        out=''.join(''.join(o.get('text','')) for o in c.get('outputs',[]))
        print('===',i,t); print(out[-1500:])
EOF
```

```
=== 11 ['sanity']
SC           code Q 0.467695269954, helper Q 0.467695269954, same partition True, Q* on the original matrix 0.467695
FC REST1-LR  code Q 0.044692596550, helper Q 0.044692596550, same partition True, Q* on the original matrix 0.044461
FC REST1-RL  code Q 0.044734717889, helper Q 0.044734717889, same partition True, Q* on the original matrix 0.044709
FC REST2-LR  code Q 0.120606386390, helper Q 0.120606386390, same partition True, Q* on the original matrix 0.118543
FC REST2-RL  code Q 0.065612308371, helper Q 0.065612308371, same partition True, Q* on the original matrix 0.065897

=== 16 ['claim:gamma-better-than-gaussian']
0.0269                   0.0368       0.0461    0.0530    0.0692                   0.0504       0.0609    0.1461
15        0.0273                   0.0364       0.0706    0.0466    0.0683                   0.0488       0.0912    0.1037
16        0.0410                   0.0509       0.0578    0.0405    0.0706                   0.0513       0.0803    0.1486
17        0.0515                   0.0702       0.0650    0.0959    0.0607                   0.0406       0.0783    0.0913
18        0.0257                   0.0420       0.0654    0.0142    0.0768                   0.0562       0.0839    0.1143
19        0.0205                   0.0257       0.0448    0.0429    0.0843                   0.0630       0.0606    0.0381
SC degree                mean KS gamma 0.0640, normal 0.0702; gamma better in 10 of 19; gamma mean lower: True
PL closeness             mean KS gamma 0.0453, normal 0.0613; gamma better in 19 of 19; gamma mean lower: True
FC degree                mean KS gamma 0.0284, normal 0.0700; gamma better in 18 of 19; gamma mean lower: True
FC degree (concatenated) mean KS gamma 0.0379, normal 0.0522; gamma better in 16 of 19; gamma mean lower: True

Variant, per subject (per subject and session for FC): fraction of fits where gamma KS < normal KS
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; grep -n "verifications" -A 60 schemas/attempt*.json | head -120
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
400:    "verifications": {
401-      "type": "array",
402-      "items": {
403-        "type": "object",
404-        "additionalProperties": false,
405-        "required": [
406-          "date",
407-          "kind",
408-          "by",
409-          "results"
410-        ],
411-        "properties": {
412-          "date": {
413-            "type": "string",
414-            "format": "date"
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 460,520p schemas/attempt.schema.json; grep -rl "verifications:" attempts | head -3
```

```
}
          },
          "reviewed": {
            "description": "What was reviewed, e.g. a commit, when the attempt changed afterwards.",
            "type": "string"
          },
          "findings": {
            "description": "From protocol pilot-18, in round 2: what the verifier said of each finding the record rates `critical` (docs/protocol.md, the attempt record).",
            "type": "array",
            "items": {
              "type": "object",
              "additionalProperties": false,
              "required": [
                "finding",
                "agrees"
              ],
              "properties": {
                "finding": {
                  "description": "The finding's number in this record's `findings`, from 1.",
                  "type": "integer",
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "verifications:" -A 25 attempts/liu-2025-02.yaml | head -40
```

```
435:verifications:
436-- date: '2026-12-14'
437-  kind: agent
438-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
439-  reviewed: 'The handover of the first run: the executed notebook with the conclusion cells and the summary
440-    removed, the helper module and the claims file, with the paper''s full text. The verifier tested estimate_shift,
441-    shift_map, k_fsd, k_ssd and fit_pixel on synthetic inputs. Report in transcripts/liu-2025/verifier-1-report.md.'
442-  results:
443-  - claim: fig1b-oblique-vessel-contamination
444-    agrees: true
445-    outcome: blocked
446-    reason: The archive's 12 assets are only FSD/SSD Contrast and Fitting files (API asset list). There
447-      is no oblique-illumination recording.
448-    response: No change; the oblique recordings are not in the dandiset.
449-  - claim: fig1c-tau-c1-means
450-    agrees: true
451-    outcome: blocked
452-    reason: Oblique data are absent. The epi value of 0.36 +/- 0.036 ms is matched only by sub-001 (0.373
453-      ms over all pixels). sub-002 (0.264) and sub-003 (0.445) do not match.
454-    response: No change; the oblique recordings are not in the dandiset.
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
executed/domhof-2021/.venv/bin/python - <<'PYEOF'
p = 'attempts/domhof-2021-01.yaml'
s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
rep("""    of PL fits and 2.2% of per-session FC fits, so for FC the pooled result does not hold subject by
    subject.""",
"""    of PL fits and 2.2% of per-session FC fits, so for FC the pooled result does not hold subject by
    subject. With the concatenated-session FC in place of the four sessions (variant), the mean KS for FC
    degree is 0.0379 against 0.0522, gamma better in 16 of 19, and per subject in 1.9% of fits.""")
rep("""    characteristic path length gives -0.565 and does not pass.
  deviations:""",
"""    characteristic path length gives -0.565 and does not pass. With FC modularity taken as Q* of the final
    partition on the original FC (sensitivity), FC modularity gives -0.839 too.
  deviations:
  - FC modularity is Q* of the last compressed matrix of the Louvain levels, as the paper's code returns it
    (modified_louvain, run unchanged in the notebook, gives the helper's partitions and Q to 12 decimals).
    The Methods' expression (Equation 2) could also be read as Q* of the partition on the original FC; that
    reading moves the group medians by at most 0.003 and changes the outcome of no claim (cell
    sensitivity:fc-modularity). This holds for every claim on FC modularity.""")
rep("""  outcome: partially_reproduced
  notebook: reproduce_domhof_2021.ipynb
  output: claim:fig4-granularity-residuals
  notes: The ratio of residual to raw standard deviation across parcellations is 0.272 for SC modularity,
    0.358 for SC clustering, 0.419 for FC clustering and 0.544 for FC modularity, which misses the
    criterion's 0.5. Of the other 10 measures 8 keep a ratio above 0.7 (the criterion asks for 7); FC
    degree scale (0.625) and rho SC,FC (0.653) do not. The FC modularity ratio is still lower than any
    of the other 10, so the effect is present but holds only in part by the criterion's thresholds,
    which the claims file fixed, not the paper.""",
"""  outcome: not_reproduced
  notebook: reproduce_domhof_2021.ipynb
  output: claim:fig4-granularity-residuals
  notes: The ratio of residual to raw standard deviation across parcellations is 0.272 for SC modularity,
    0.358 for SC clustering, 0.419 for FC clustering and 0.544 for FC modularity, which misses the
    criterion's 0.5, so the criterion is not met. Of the other 10 measures 8 keep a ratio above 0.7 (the
    criterion asks for 7); FC degree scale (0.625) and rho SC,FC (0.653) do not. The ratio equals the
    square root of 1 - R2 of the 1/N fit, so it restates the R2 of fig4-granularity-inverse-better. The
    paper's wording, residuals with a lower scale than the raw data, holds for all four segregation
    measures (every ratio below 1), and the FC modularity ratio is lower than any of the other 10; the
    miss rests on the 0.5 threshold, which the claims file fixed and the paper does not give. With FC
    modularity on the original FC the ratio is 0.544 as well.""")
rep("""  notes: PC1 explains 47.98% and PC2 35.64% of the variance of the 19 x 15 z-scored group medians. With FC
    measures taken as medians of subject means over sessions, 48.20% and 35.40%.""",
"""  notes: PC1 explains 47.98% and PC2 35.64% of the variance of the 19 x 15 z-scored group medians. With FC
    measures taken as medians of subject means over sessions, 48.20% and 35.40%; with FC modularity on the
    original FC, 47.96% and 35.63%; with PL closeness in the NetworkX form, 47.98% and 35.64%.""")
rep("""  notes: Needs the goodness-of-fit of both models, which neither dataset holds (no simulated FC or grid
    results in any zip; finding 1). Rerunning the grid searches means 46,694,400 simulations per model (19
    parcellations x 200 subjects x 4 session FCs x 3072 grid points). A numpy Euler loop of the delay-coupled
    phase model at N = 100 takes 270 us per step, 18.9 s per 4200 s simulation, and with the neural mass
    model's 255,000 steps at the same cost per step the estimate is about 1.14 million CPU hours, nearly
    12,000 days on the runner's 4 CPUs, against a 5-hour run. The estimate times the integration loop only
    and so is a lower bound. Nothing was simulated.""",
"""  notes: Needs the goodness-of-fit of both models, which neither dataset holds (no simulated FC or grid
    results in any connectome or BOLD zip; finding 1). The models take only SC and PL, so rerunning the grid
    searches means 11,673,600 simulations per model (19 parcellations x 200 subjects x 3072 grid points),
    each compared with the four session FCs. A numpy Euler loop of the delay-coupled phase model at N = 100
    takes 217 us per step, 15.2 s per 4200 s simulation, and with the neural mass model's 255,000 steps at
    the same cost per step the estimate is about 229,000 CPU hours, about 2,400 days on the runner's 4 CPUs,
    against a 5-hour run. The paper's simulations are compiled code and faster per step than this loop;
    at 100 times its speed the estimate is still 2,289 CPU hours, 572 hours on 4 CPUs. Nothing was
    simulated.""")
rep("estimated at about 1.14 million CPU hours).", "estimated at about 229,000 CPU hours).")
rep("""    two signs the pattern of the claim appears; which sign the criterion picks cannot be computed.""",
"""    two signs the pattern of the claim appears; which sign the criterion picks cannot be computed. The
    notebook checks this part in cell blocked:fig7b-sign-free.""")
rep("""    paper's code repository says these derived data can be distributed by the authors on request.
    Rerunning the grid searches is estimated at over a million CPU hours.""",
"""    paper's code repository says these derived data can be distributed by the authors on request. The
    BOLD dataset's zips hold only the parcel BOLD series and three text files per parcellation (Link.txt,
    Modifications.md, Modifications.sh; bold_check_domhof_2021.ipynb, cell 8). Rerunning the grid searches
    is estimated at over 200,000 CPU hours.""")
open(p, 'w').write(s)
PYEOF
grep -n "Modifications\|million" attempts/domhof-2021-01.yaml
```

```
298:    Modifications.md, Modifications.sh; bold_check_domhof_2021.ipynb, cell 8). Rerunning the grid searches
```

**Agent calls Bash**

```bash
executed/domhof-2021/.venv/bin/python - <<'PYEOF'
p = 'attempts/domhof-2021-01.yaml'
s = open(p).read()
a = """    distribution and r = -0.913 (Spearman -0.935) for the PL closeness distribution."""
assert s.count(a) == 1
s = s.replace(a, """    distribution and r = -0.913 (Spearman -0.935) for the PL closeness distribution. PL closeness follows
    the code, which drops isolated nodes; isolated PL nodes occur in 5 of the 19 parcellations (atlases 4,
    7, 8, 10 and 17, in 9 to 61 subjects, at most 2 per subject), and NetworkX closeness gives the same
    correlations (cell sensitivity:closeness).""")
s = s.rstrip("\n") + "\n" + """verifications:
- date: '2026-12-15'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The handover of the first run, the executed notebooks with the conclusion cells and the summary
    removed, the helper module and the claims file, with the paper's full text. The verifier tested
    bonferroni_r, clustering, the shortest paths, pca, r2_line and the modularity on synthetic inputs and
    queried the archive's API. Report in transcripts/domhof-2021/verifier-1-report.md.
  results:
  - claim: table1-parcel-counts
    agrees: true
    outcome: reproduced
    reason: In both datasets all 19 parcel counts match Table 1. There are 200 subjects with the same folder
      names, and every BOLD file is 4 x (1200 x N). The recomputed session FC equals the deposited FC to
      5e-9. No HCP identifiers are deposited, so matching to SubjectIDList.txt is not required by the
      criterion.
    response: No change to the outcome. The BOLD notebook now lists every entry of each BOLD zip (cell 8) and
      shows that they hold only the BOLD series and three text files per parcellation, and its null FC in
      the identity check is now z-scored like the rest (verifier problem 7; the values do not change).
  - claim: gamma-better-than-gaussian
    agrees: true
    outcome: reproduced
    reason: Mean KS, gamma against normal, SC 0.0640 vs 0.0702, PL 0.0453 vs 0.0613, FC 0.0284 vs 0.0700.
      This is fragile. Per subject, gamma beats the normal for only 2.2% of FC fits and 54.8% of SC fits;
      pooled, gamma wins in just 10 of 19 parcellations for SC degree. The pooled reading follows the
      Supplementary Data Sheet, so the outcome stands, but it is method-sensitive. A concatenated-FC reading
      was not run.
    response: No change to the outcome. The concatenated-FC reading is added as a variant - mean KS 0.0379
      for gamma against 0.0522 for the normal, gamma better in 16 of 19 parcellations, per subject in 1.9% of
      fits. The notes and the notebook say that for FC the pooled result does not hold subject by subject.
  - claim: fig2a-sc-degree-shape-range
    agrees: true
    outcome: reproduced
    reason: Atlas 16 = 1.065 (target 1.1 +/- 0.11) and is the lowest; atlas 6 = 8.070 (target 8.1 +/- 0.81)
      and is the highest.
    response: No change.
  - claim: fig2-sc-pl-shape-scale-opposing
    agrees: true
    outcome: reproduced
    reason: Pearson r is -0.717 (SC) and -0.913 (PL); Spearman agrees.
    response: No change to the outcome. On the closeness of disconnected nodes (verifier problem 3), the code
      itself (closeness_centrality_fit) takes 1 / np.nanmean over reachable nodes and drops NaN values, which
      the helper follows; the notebook now counts isolated PL nodes per parcellation (5 of 19 have any, in 9
      to 61 subjects, at most 2 per subject) and recomputes every affected claim with NetworkX closeness. No
      deciding number changes beyond the third decimal.
  - claim: fig2cd-sc-modularity-clustering-granularity
    agrees: true
    outcome: reproduced
    reason: Correlation with N, SC modularity +0.878, SC clustering -0.695.
    response: No change. SC modularity is the same under both readings of problem 1, as SC has no negative
      weights.
  - claim: fig2gh-pl-efficiency-pathlength-opposing
    agrees: true
    outcome: reproduced
    reason: PL efficiency vs path length r = -0.989. None of the six measures reaches the bound of |r| >
      0.732 against 1/N; the largest is 0.602.
    response: No change; the largest |r| is 0.602 under NetworkX closeness too.
  - claim: fig3-fc-granularity
    agrees: true
    outcome: reproduced
    reason: Correlation with 1/N, FC degree scale -0.780, modularity -0.839, clustering +0.908, all past
      the bound, with modularity and clustering in opposite directions. FC path length (-0.565) does not
      pass.
    response: No change to the outcome. On problem 1, the paper's code was run unchanged in the notebook (cell
      11) - modified_louvain returns the Q that optimize_modularity computes on the last compressed matrix,
      as the helper does, with the same partitions and Q to 12 decimals. FC modularity as Q* of the final
      partition on the original FC is added as a sensitivity analysis (cell sensitivity:fc-modularity); it
      moves the group medians by at most 0.003 and gives r = -0.839 as well. This is recorded as a
      deviation.
  - claim: fig3a-fc-shape-atlases-5-11
    agrees: true
    outcome: reproduced
    reason: Atlases 5 (11.60) and 11 (10.45) have the two largest median FC degree shapes.
    response: No change.
  - claim: fig4-granularity-inverse-better
    agrees: true
    outcome: not_reproduced
    reason: R2 against N is higher than R2 against 1/N for 7 of 14 measures. Reproduced needs 0 and partial
      allows at most 3. Some margins are large, e.g. FC degree scale 0.704 vs 0.609.
    response: No change; still 7 of 14 under both sensitivity readings.
  - claim: fig4-granularity-residuals
    agrees: false
    outcome: not_reproduced
    reason: The FC modularity ratio is 0.544, above the 0.5 threshold. The other three are below it (0.272,
      0.358, 0.419), and 8 of the other 10 measures are above 0.7. The result is borderline and rests on the
      threshold the claims file fixed. The ratio is exactly sqrt(1 - R2) on 1/N, so it duplicates the fig4
      R2 values; the paper's text ("lower scale than the raw data") holds for all four segregation
      measures, whose ratios are all below 1.
    response: Outcome changed from partially_reproduced to not_reproduced. The criterion gives no partial
      reading, and it is not met; the record and the notebook now say that the paper's wording holds and
      that the miss rests on the claims file's threshold. FC modularity on the original FC gives the same
      ratio, 0.544.
  - claim: fig5-subject-correlations-across-parcellations
    agrees: true
    outcome: reproduced
    reason: The lowest high-group median, 0.816 (rho SC,FC), is above the highest low-group median, 0.785
      (FC degree scale).
    response: No change; the same under both sensitivity readings.
  - claim: fig5ef-craddock38-lower
    agrees: true
    outcome: reproduced
    reason: Atlas 5 has the lowest mean correlation for 3 of 4 metrics, FC degree scale, modularity and
      clustering.
    response: No change; the same under FC modularity on the original FC.
  - claim: fig7a-granularity-correlations
    agrees: true
    outcome: reproduced
    reason: All 6 of 6 named correlations pass |r| > 0.7319 (136 tests, 17 df). The narrowest is rho SC,FC
      at 0.757.
    response: No change; 6 of 6 under both sensitivity readings.
  - claim: fig7d-pc1-variance
    agrees: true
    outcome: reproduced
    reason: PC1 explains 47.98% and PC2 35.64%.
    response: No change; 47.96% and 35.63% with FC modularity on the original FC.
"""
blocked = ["fig6a-gof-heterogeneity-top-atlases", "fig6c-model-agreement", "fig4op-gof-granularity",
           "fig6b-subject-gof-correlations", "fig7a-metric-gof-correlations", "fig7c-pc1-explains-gof",
           "fig7e-two-pcs-explain-gof", "figs7-granularity-removed-pc1", "fig7b-pc2-shape-loadings",
           "figs8-subject-rho-negative", "figs9a-subject-pc1-weak", "fig8a-multivariate-subject-regression",
           "fig8d-coefficients-inconsistent", "fig9-simulated-empirical-fc-group", "fig10-simulated-empirical-fc-subjects"]
for c in blocked:
    if c == "fig7b-pc2-shape-loadings":
        reason = ("No simulated FC or goodness-of-fit is deposited (the verifier's own query of the archive API "
                  "agrees). The part that does not depend on the PC sign can be checked and holds - the PC2 loadings of "
                  "SC degree shape (+0.357), PL closeness shape (+0.351) and FC degree shape (+0.329) share a sign, and PL "
                  "efficiency (-0.315) has the opposite one. Only the sign convention, which needs goodness-of-fit, is "
                  "untestable, and the notebook does not say so.")
        resp = ("No change to the outcome, as the criterion's sign needs the goodness-of-fit. The notebook now checks "
                "the sign-free part in its own cell (blocked:fig7b-sign-free) and says which part cannot be computed.")
    else:
        reason = ("No simulated FC or goodness-of-fit is deposited (the verifier's own query of the archive API agrees). "
                  "Rerunning 19 x 200 x 3072-point grid searches per model is out of reach, even if the cost estimate "
                  "is several times too high. The estimate multiplies by 4 sessions for both models, though at least "
                  "the neural mass simulation does not depend on the session FC, and it times a numpy loop rather "
                  "than the C++ code. The too_large outcome still stands.")
        resp = ("No change to the outcome. The estimate no longer counts the four sessions (the models take only SC and "
                "PL, for both models), now about 229,000 CPU hours, and gives the cost at 100 times the numpy loop's "
                "speed, 2,289 CPU hours, still far beyond the run. The BOLD zips are now listed in full and hold no "
                "simulated output.")
    s += f"  - claim: {c}\n    agrees: true\n    outcome: blocked\n    reason: {reason}\n    response: {resp}\n"
open(p, 'w').write(s)
PYEOF
python3 -c "import yaml;d=yaml.safe_load(open('attempts/domhof-2021-01.yaml'));print(len(d['verifications'][0]['results']))"
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
AssertionError
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import yaml;d=yaml.safe_load(open('attempts/domhof-2021-01.yaml'));print(len(d['verifications'][0]['results']))
                                                                                 ~^^^^^^^^^^^^^^^^^
KeyError: 'verifications'
```

**Agent calls Bash**

```bash
grep -n "PL closeness distribution" attempts/domhof-2021-01.yaml
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -n "Spearman" attempts/domhof-2021-01.yaml
```

```
80:  notes: Across the 19 parcellations median shape and scale correlate at Pearson r = -0.717 (Spearman
81:    -0.765) for the SC degree distribution and r = -0.913 (Spearman -0.935) for the PL closeness
```

**Agent calls Bash**

```bash
sed -n 80,83p attempts/domhof-2021-01.yaml
```

```
notes: Across the 19 parcellations median shape and scale correlate at Pearson r = -0.717 (Spearman
    -0.765) for the SC degree distribution and r = -0.913 (Spearman -0.935) for the PL closeness
    distribution.
- claim: fig2cd-sc-modularity-clustering-granularity
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/domhof-2021-01.yaml",
 "old_string": "    -0.765) for the SC degree distribution and r = -0.913 (Spearman -0.935) for the PL closeness\n    distribution.\n- claim: fig2cd",
 "new_string": "    -0.765) for the SC degree distribution and r = -0.913 (Spearman -0.935) for the PL closeness\n    distribution. PL closeness follows the code, which drops isolated nodes; isolated PL nodes occur in 5\n    of the 19 parcellations (atlases 4, 7, 8, 10 and 17, in 9 to 61 subjects, at most 2 per subject), and\n    NetworkX closeness gives the same correlations (cell sensitivity:closeness).\n- claim: fig2cd"
}
```

```
The file attempts/domhof-2021-01.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
cat > $TMPDIR/ver.py <<'PYEOF'
p = 'attempts/domhof-2021-01.yaml'
s = open(p).read()
assert 'verifications:' not in s
s = s.rstrip("\n") + "\n" + """verifications:
- date: '2026-12-15'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The handover of the first run, the executed notebooks with the conclusion cells and the summary
    removed, the helper module and the claims file, with the paper's full text. The verifier tested
    bonferroni_r, clustering, the shortest paths, pca, r2_line and the modularity on synthetic inputs and
    queried the archive's API. Report in transcripts/domhof-2021/verifier-1-report.md.
  results:
  - claim: table1-parcel-counts
    agrees: true
    outcome: reproduced
    reason: In both datasets all 19 parcel counts match Table 1. There are 200 subjects with the same folder
      names, and every BOLD file is 4 x (1200 x N). The recomputed session FC equals the deposited FC to
      5e-9. No HCP identifiers are deposited, so matching to SubjectIDList.txt is not required by the
      criterion.
    response: No change to the outcome. The BOLD notebook now lists every entry of each BOLD zip (cell 8) and
      shows that they hold only the BOLD series and three text files per parcellation, and its null FC in
      the identity check is now z-scored like the rest (verifier problem 7; the values do not change).
  - claim: gamma-better-than-gaussian
    agrees: true
    outcome: reproduced
    reason: Mean KS, gamma against normal, SC 0.0640 vs 0.0702, PL 0.0453 vs 0.0613, FC 0.0284 vs 0.0700.
      This is fragile. Per subject, gamma beats the normal for only 2.2% of FC fits and 54.8% of SC fits;
      pooled, gamma wins in just 10 of 19 parcellations for SC degree. The pooled reading follows the
      Supplementary Data Sheet, so the outcome stands, but it is method-sensitive. A concatenated-FC reading
      was not run.
    response: No change to the outcome. The concatenated-FC reading is added as a variant - mean KS 0.0379
      for gamma against 0.0522 for the normal, gamma better in 16 of 19 parcellations, per subject in 1.9% of
      fits. The notes and the notebook say that for FC the pooled result does not hold subject by subject.
  - claim: fig2a-sc-degree-shape-range
    agrees: true
    outcome: reproduced
    reason: Atlas 16 = 1.065 (target 1.1 +/- 0.11) and is the lowest; atlas 6 = 8.070 (target 8.1 +/- 0.81)
      and is the highest.
    response: No change.
  - claim: fig2-sc-pl-shape-scale-opposing
    agrees: true
    outcome: reproduced
    reason: Pearson r is -0.717 (SC) and -0.913 (PL); Spearman agrees.
    response: No change to the outcome. On the closeness of disconnected nodes (verifier problem 3), the code
      itself (closeness_centrality_fit) takes 1 / np.nanmean over reachable nodes and drops NaN values, which
      the helper follows; the notebook now counts isolated PL nodes per parcellation (5 of 19 have any, in 9
      to 61 subjects, at most 2 per subject) and recomputes every affected claim with NetworkX closeness. No
      deciding number changes beyond the third decimal.
  - claim: fig2cd-sc-modularity-clustering-granularity
    agrees: true
    outcome: reproduced
    reason: Correlation with N, SC modularity +0.878, SC clustering -0.695.
    response: No change. SC modularity is the same under both readings of problem 1, as SC has no negative
      weights.
  - claim: fig2gh-pl-efficiency-pathlength-opposing
    agrees: true
    outcome: reproduced
    reason: PL efficiency vs path length r = -0.989. None of the six measures reaches the bound of |r| >
      0.732 against 1/N; the largest is 0.602.
    response: No change; the largest |r| is 0.602 under NetworkX closeness too.
  - claim: fig3-fc-granularity
    agrees: true
    outcome: reproduced
    reason: Correlation with 1/N, FC degree scale -0.780, modularity -0.839, clustering +0.908, all past
      the bound, with modularity and clustering in opposite directions. FC path length (-0.565) does not
      pass.
    response: No change to the outcome. On problem 1, the paper's code was run unchanged in the notebook (cell
      11) - modified_louvain returns the Q that optimize_modularity computes on the last compressed matrix,
      as the helper does, with the same partitions and Q to 12 decimals. FC modularity as Q* of the final
      partition on the original FC is added as a sensitivity analysis (cell sensitivity:fc-modularity); it
      moves the group medians by at most 0.003 and gives r = -0.839 as well. This is recorded as a
      deviation.
  - claim: fig3a-fc-shape-atlases-5-11
    agrees: true
    outcome: reproduced
    reason: Atlases 5 (11.60) and 11 (10.45) have the two largest median FC degree shapes.
    response: No change.
  - claim: fig4-granularity-inverse-better
    agrees: true
    outcome: not_reproduced
    reason: R2 against N is higher than R2 against 1/N for 7 of 14 measures. Reproduced needs 0 and partial
      allows at most 3. Some margins are large, e.g. FC degree scale 0.704 vs 0.609.
    response: No change; still 7 of 14 under both sensitivity readings.
  - claim: fig4-granularity-residuals
    agrees: false
    outcome: not_reproduced
    reason: The FC modularity ratio is 0.544, above the 0.5 threshold. The other three are below it (0.272,
      0.358, 0.419), and 8 of the other 10 measures are above 0.7. The result is borderline and rests on the
      threshold the claims file fixed. The ratio is exactly sqrt(1 - R2) on 1/N, so it duplicates the fig4
      R2 values; the paper's text ("lower scale than the raw data") holds for all four segregation
      measures, whose ratios are all below 1.
    response: Outcome changed from partially_reproduced to not_reproduced. The criterion gives no partial
      reading, and it is not met; the record and the notebook now say that the paper's wording holds and
      that the miss rests on the claims file's threshold. FC modularity on the original FC gives the same
      ratio, 0.544.
  - claim: fig5-subject-correlations-across-parcellations
    agrees: true
    outcome: reproduced
    reason: The lowest high-group median, 0.816 (rho SC,FC), is above the highest low-group median, 0.785
      (FC degree scale).
    response: No change; the same under both sensitivity readings.
  - claim: fig5ef-craddock38-lower
    agrees: true
    outcome: reproduced
    reason: Atlas 5 has the lowest mean correlation for 3 of 4 metrics, FC degree scale, modularity and
      clustering.
    response: No change; the same under FC modularity on the original FC.
  - claim: fig7a-granularity-correlations
    agrees: true
    outcome: reproduced
    reason: All 6 of 6 named correlations pass |r| > 0.7319 (136 tests, 17 df). The narrowest is rho SC,FC
      at 0.757.
    response: No change; 6 of 6 under both sensitivity readings.
  - claim: fig7d-pc1-variance
    agrees: true
    outcome: reproduced
    reason: PC1 explains 47.98% and PC2 35.64%.
    response: No change; 47.96% and 35.63% with FC modularity on the original FC.
"""
blocked = ["fig6a-gof-heterogeneity-top-atlases", "fig6c-model-agreement", "fig4op-gof-granularity",
           "fig6b-subject-gof-correlations", "fig7a-metric-gof-correlations", "fig7c-pc1-explains-gof",
           "fig7e-two-pcs-explain-gof", "figs7-granularity-removed-pc1", "fig7b-pc2-shape-loadings",
           "figs8-subject-rho-negative", "figs9a-subject-pc1-weak", "fig8a-multivariate-subject-regression",
           "fig8d-coefficients-inconsistent", "fig9-simulated-empirical-fc-group", "fig10-simulated-empirical-fc-subjects"]
for c in blocked:
    if c == "fig7b-pc2-shape-loadings":
        reason = ("No simulated FC or goodness-of-fit is deposited (the verifier's own query of the archive API "
                  "agrees). The part that does not depend on the PC sign can be checked and holds - the PC2 loadings of "
                  "SC degree shape (+0.357), PL closeness shape (+0.351) and FC degree shape (+0.329) share a sign, and PL "
                  "efficiency (-0.315) has the opposite one. Only the sign convention, which needs goodness-of-fit, is "
                  "untestable, and the notebook does not say so.")
        resp = ("No change to the outcome, as the criterion's sign needs the goodness-of-fit. The notebook now checks "
                "the sign-free part in its own cell (blocked:fig7b-sign-free) and says which part cannot be computed.")
    else:
        reason = ("No simulated FC or goodness-of-fit is deposited (the verifier's own query of the archive API agrees). "
                  "Rerunning 19 x 200 x 3072-point grid searches per model is out of reach, even if the cost estimate "
                  "is several times too high. The estimate multiplies by 4 sessions for both models, though at least "
                  "the neural mass simulation does not depend on the session FC, and it times a numpy loop, not "
                  "the C++ code. The too_large outcome still stands.")
        resp = ("No change to the outcome. The estimate no longer counts the four sessions (the models take only SC and "
                "PL, for both models), now about 229,000 CPU hours, and gives the cost at 100 times the numpy loop's "
                "speed, 2,289 CPU hours, still far beyond the run. The BOLD zips are now listed in full and hold no "
                "simulated output.")
    s += f"  - claim: {c}\n    agrees: true\n    outcome: blocked\n    reason: {reason}\n    response: {resp}\n"
open(p, 'w').write(s)
PYEOF
executed/domhof-2021/.venv/bin/python $TMPDIR/ver.py && python3 -c "import yaml;d=yaml.safe_load(open('attempts/domhof-2021-01.yaml'));print(len(d['verifications'][0]['results']), len(d['outcomes']))"
```

```
29 29
```

**Agent calls Bash**

```bash
grep -n "rather\|—" attempts/domhof-2021-01.yaml entries/domhof-2021/README.md entries/domhof-2021/connectomes.py; python3 - <<'EOF'
import json,re
for f in ['entries/domhof-2021/reproduce_domhof_2021.ipynb','entries/domhof-2021/bold_check_domhof_2021.ipynb']:
    nb=json.load(open(f))
    for i,c in enumerate(nb['cells']):
        s=''.join(c['source'])
        if 'rather' in s or '—' in s: print(f,i)
EOF
awk 'NR>0 && /^ *(reason|response|notes|statement): / { sub(/^ *[a-z]+: /,""); if ($0 ~ /: /) print NR": "$0 }' attempts/domhof-2021-01.yaml | head
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/domhof-2021 2>&1 | tail -15; python tools/entry.py run entries/domhof-2021 2>&1 | tail -3; ls tools; git status --short
```

```
0 error(s)
pass  reproduce_domhof_2021.ipynb  (747 s, reused)
pass  bold_check_domhof_2021.ipynb  (1010 s, reused)
reused the executed copies of 2026-12-15 12:45 UTC: nothing the run reads has changed since (hash c380ddcf01d0). Nothing was executed and no environment was built; --fresh runs it again.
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
build_reuse_targets.py
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
for f in ['entries/domhof-2021/reproduce_domhof_2021.ipynb','entries/domhof-2021/bold_check_domhof_2021.ipynb']:
    nb=json.load(open(f)); print(f, sum(len(c.get('outputs',[])) for c in nb['cells'] if c['cell_type']=='code'))
"; git diff --stat; date -u
```

```
entries/domhof-2021/reproduce_domhof_2021.ipynb 0
entries/domhof-2021/bold_check_domhof_2021.ipynb 0
 attempts/domhof-2021-01.yaml                     | 246 +++++++++++++++++--
 entries/domhof-2021/README.md                    |  15 +-
 entries/domhof-2021/bold_check_domhof_2021.ipynb |  16 +-
 entries/domhof-2021/connectomes.py               |  34 ++-
 entries/domhof-2021/entry.yaml                   |   4 +-
 entries/domhof-2021/reproduce_domhof_2021.ipynb  | 289 +++++++++++++++++++++--
 tools/build_site.py                              |   4 +-
 tools/site_assets/app.css                        |  13 +-
 8 files changed, 560 insertions(+), 61 deletions(-)
Tue Dec 15 12:47:02 UTC 2026
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "attempts/domhof-2021-01.yaml",
 "old_string": "    paper's analysis code, read for methods only; no data or values were taken from it).",
 "new_string": "    paper's analysis code, read for methods; its modified_louvain is also fetched and run unchanged in a\n    check cell of the notebook; no data or values were taken from it)."
}
```

```
The file attempts/domhof-2021-01.yaml has been updated successfully.
```

**Agent calls Bash**

```bash
python tools/entry.py check entries/domhof-2021 2>&1 | tail -3; python3 -c "import yaml;yaml.safe_load(open('attempts/domhof-2021-01.yaml'))" && echo ok
```

```
0 error(s)
ok
```

**Agent**

I've finished the round-1 revision. I re-ran the entry with `python tools/entry.py all entries/domhof-2021`: both notebooks pass, the check reports 0 errors, and the conclusions match the new numbers. Nothing is committed.

**Outcome changes**
- **fig4-granularity-residuals** went from `partially_reproduced` to `not_reproduced`, as the verifier proposed. Its criterion has no partial reading, and the FC modularity ratio (0.544) misses its 0.5 threshold. The notes now say the paper's own wording still holds (all four segregation ratios are below 1), and that the miss rests on a threshold the claims file set, which the paper does not give.
- No other outcome changed: 12 reproduced, 2 not reproduced, 15 blocked as `too_large`.

**Point by point**
1. **Modularity computed on the compressed matrix.** I ran the paper's own `modified_louvain` (commit 92db808) unchanged in a new notebook cell. It returns Q* of the last compressed matrix, as the helper does, with the same partitions and the same Q to 12 decimals. I also added the other reading, Q* of the same partition on the original FC, as a sensitivity analysis. It moves the group medians by at most 0.003 and changes no claim's outcome; for fig7d it gives 47.96% / 35.63% against 47.98% / 35.64%. This is recorded as a deviation.
2. **Gamma vs normal fit (gamma-better-than-gaussian).** I added the concatenated-FC reading: mean KS 0.0379 for gamma against 0.0522 for the normal, gamma better in 16 of 19 parcellations, but per subject in only 1.9% of fits. The outcome stays reproduced, and the notes say the FC result holds only when pooled, not subject by subject.
3. **Closeness of isolated nodes.** The paper's code drops isolated nodes, and the helper follows it. Isolated PL nodes occur in 5 of the 19 parcellations, in 9 to 61 subjects, at most 2 per subject. Recomputing with NetworkX closeness changes no claim's deciding number beyond the third decimal.
4. **Cost estimate.** The models take only SC and PL, so the estimate no longer counts each simulation once per session FC. It drops from about 1.14 million to about 229,000 CPU hours. Even if the paper's compiled code were 100 times faster than my numpy loop, it would still take 2,289 CPU hours, far beyond the 5-hour run.
5. **fig7b.** A new cell checks the part that doesn't depend on the sign of PC2, and it holds: the three shape loadings share a sign and PL efficiency has the other. The claim stays blocked, because the criterion fixes the sign by the goodness-of-fit, which needs the simulations.
6. **Residual ratio duplicating the R² values.** Recorded in the notes; nothing else to change.
7. **Null FC without z-scoring.** The null FC is now z-scored; the values don't change.

**Also added or corrected**
- The BOLD notebook now lists everything in every BOLD zip: only the BOLD series plus `Link.txt`, `Modifications.md` and `Modifications.sh` per parcellation, with no simulated output.
- The `verifications` block holds all 29 claims, with the verifier's reasons and my responses.
- I updated finding 1, the README, the notebook summary, the `inputs` entry and the runtimes (13 and 17 minutes).

**Not done**
- The verifier reported no place where the claims file misreads the paper, so I added no questions to `questions/domhof-2021.yaml`.
- No finding is rated `critical`, so there are no finding reviews to record.
- The new check cell downloads the paper's Louvain code from jugit.fz-juelich.de when it runs, so that notebook now needs that site to be reachable.
- The uncommitted changes to `tools/build_site.py` and `tools/site_assets/app.css` were already in the working tree before this run; I left them as they were.

## End of run

65 turns, 66 minutes, $3.39 at API prices, result: success.
