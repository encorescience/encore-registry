# kidder-2025 · author-revise-1 · run 52678362489

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; git status --short | head; ls -R entries/kidder-2025 paper questions transcripts/kidder-2025 | head -80; wc docs/protocol.md; cat transcripts/kidder-2025/verifier-1-report.md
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
Wed Dec 30 04:38:31 UTC 2026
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
entries/kidder-2025:
README.md
entry.yaml
objspace.py
reproduce_kidder_2025.ipynb
requirements.in
requirements.lock.txt

paper:
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts/kidder* executed questions/kidder* executed/kidder-2025 transcripts/kidder-2025; wc attempts/kidder* claims/kidder* entries/kidder-2025/*; cat attempts/kidder-2025-01.yaml
```

```
<persisted-output>
Output too large (40.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/77f462bb-1a1c-4b7c-8acf-39d5d022a237/tool-results/b2fj8b34s.txt

Preview (first 2KB):
ls: cannot access 'questions/kidder*': No such file or directory
attempts/kidder-2025-01.yaml

executed:
kidder-2025

executed/kidder-2025:
reproduce_kidder_2025.ipynb
result.json

transcripts/kidder-2025:
author-report.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/kidder-2025.yaml
```

```
<persisted-output>
Output too large (57.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/77f462bb-1a1c-4b7c-8acf-39d5d022a237/tool-results/bd0lxbs3f.txt

Preview (first 2KB):
# Claims for Kidder, Quek & Grootswagers (2025), Imaging Neuroscience, tested on OpenNeuro ds005648.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC12713111, open access JATS), main text, Methods
# and figure legends. The text cites no supplement and none was supplied. No PDF or figure image was
# supplied, so nothing here is read off a plot.
#
# Code read: github.com/alexiskidder/ObjectProcessing_RSVP at commit
# 604c30b8249a13bddffae14139707b0e05aa3057. It holds MATLAB scripts for preprocessing (step01), decoding
# (step02, step03), temporal generalization (step04, step05), Spearman correlation of neural and model
# RDMs (step06, step07) and the Bayes factors of the intact minus silhouette differences (step08 to
# step10), with the R wrapper. It does not hold the sensor searchlight, the cross-decoding, the pairwise
# decoding that makes the neural RDMs, the linear model of Figure 5 (step10 names it, new_linearmodel.m),
# the pixel model, the Bayes factors against chance, or the stimulus list that gives each image its
# category, aspect ratio and animacy (masterlist_YodB.csv). Toolbox defaults were read in CoSMoMVPA
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/kidder-2025/objspace.py entries/kidder-2025/README.md entries/kidder-2025/entry.yaml
```

```
<persisted-output>
Output too large (40.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/77f462bb-1a1c-4b7c-8acf-39d5d022a237/tool-results/bhug18lkj.txt

Preview (first 2KB):
"""Loading and analysis for Kidder, Quek & Grootswagers (2025) on OpenNeuro ds005648, snapshot 1.0.3.

Where the parameters come from
- 200 Hz, epochs of -100 to 800 ms, baseline -100 to 0 ms, no filter: paper, "EEG acquisition and
  preprocessing". Mean reference over the 64 channels: step01_preprocess.m of the paper's code
  (github.com/alexiskidder/ObjectProcessing_RSVP at 604c30b), as the claims file says to follow.
- LDA with leave-one-run-out folds: paper, "Classification analysis". The classifier repeats
  cosmo_classify_lda of CoSMoMVPA (pooled within-class covariance plus 0.01 of its mean diagonal, equal
  priors), the regularization being the toolbox default that step02_decode.m leaves in place.
- Neighborhoods of four sensors: paper, "Sensor searchlight classification analysis"; the four are the
  sensor and its three nearest on the BioSemi cap (claims file).
- Bayes factors: paper, "Statistical analysis", and step08 to step10 (rscale "medium",
  nullInterval c(-0.5, 0.5), second Bayes factor).
- The resampling filter is that of MATLAB's `resample` (Kaiser window, beta 5, half length 10), the
  method FieldTrip's ft_resampledata uses by default: a standard choice.
"""
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/kidder-2025-01.yaml"
}
```

```
1	schema_version: 3
2	id: kidder-2025-01
3	datasets:
4	- archive: openneuro
5	  id: ds005648
6	  version: 1.0.3
7	  doi: 10.18112/openneuro.ds005648.v1.0.3
8	  relation: primary
9	paper: doi:10.1162/imag.a.1051
10	date: '2026-12-30'
11	entry: kidder-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 677 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/kidder-2025.yaml"
}
```

```
1	# Claims for Kidder, Quek & Grootswagers (2025), Imaging Neuroscience, tested on OpenNeuro ds005648.
2	# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
3	# 2026-12-29, protocol as stated in docs/protocol.md.
4	#
5	# Text read: the article as served by PubMed Central (PMC12713111, open access JATS), main text, Methods
6	# and figure legends. The text cites no supplement and none was supplied. No PDF or figure image was
7	# supplied, so nothing here is read off a plot.
8	#
9	# Code read: github.com/alexiskidder/ObjectProcessing_RSVP at commit
10	# 604c30b8249a13bddffae14139707b0e05aa3057. It holds MATLAB scripts for preprocessing (step01), decoding
11	# (step02, step03), temporal generalization (step04, step05), Spearman correlation of neural and model
12	# RDMs (step06, step07) and the Bayes factors of the intact minus silhouette differences (step08 to
13	# step10), with the R wrapper. It does not hold the sensor searchlight, the cross-decoding, the pairwise
14	# decoding that makes the neural RDMs, the linear model of Figure 5 (step10 names it, new_linearmodel.m),
15	# the pixel model, the Bayes factors against chance, or the stimulus list that gives each image its
16	# category, aspect ratio and animacy (masterlist_YodB.csv). Toolbox defaults were read in CoSMoMVPA
17	# (master branch, 2026-12-29).
18	#
19	# The dataset's data were not opened. Its archive title was read in the registry's target list, whose
20	# record also shows folder names, among them derivatives folders; nothing here rests on them.
[... 813 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/kidder-2025/objspace.py"
}
```

```
1	"""Loading and analysis for Kidder, Quek & Grootswagers (2025) on OpenNeuro ds005648, snapshot 1.0.3.
2	
3	Where the parameters come from
4	- 200 Hz, epochs of -100 to 800 ms, baseline -100 to 0 ms, no filter: paper, "EEG acquisition and
5	  preprocessing". Mean reference over the 64 channels: step01_preprocess.m of the paper's code
6	  (github.com/alexiskidder/ObjectProcessing_RSVP at 604c30b), as the claims file says to follow.
7	- LDA with leave-one-run-out folds: paper, "Classification analysis". The classifier repeats
8	  cosmo_classify_lda of CoSMoMVPA (pooled within-class covariance plus 0.01 of its mean diagonal, equal
9	  priors), the regularization being the toolbox default that step02_decode.m leaves in place.
10	- Neighborhoods of four sensors: paper, "Sensor searchlight classification analysis"; the four are the
11	  sensor and its three nearest on the BioSemi cap (claims file).
12	- Bayes factors: paper, "Statistical analysis", and step08 to step10 (rscale "medium",
13	  nullInterval c(-0.5, 0.5), second Bayes factor).
14	- The resampling filter is that of MATLAB's `resample` (Kaiser window, beta 5, half length 10), the
15	  method FieldTrip's ft_resampledata uses by default: a standard choice.
16	"""
17	import ctypes, io, re, time
18	import concurrent.futures as cf
19	
20	import numpy as np
[... 643 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/kidder-2025/README.md entries/kidder-2025/entry.yaml executed/kidder-2025/result.json; nproc; free -g|head -2; ls -la executed/kidder-2025
```

```
# Kidder, Quek & Grootswagers (2025) from OpenNeuro ds005648

Tests the findings of [Kidder et al. (2025)](https://doi.org/10.1162/imag.a.1051) on
[OpenNeuro ds005648](https://openneuro.org/datasets/ds005648/versions/1.0.3), snapshot 1.0.3: raw EEG of
20 participants who saw 52 objects and their silhouettes at five images per second.

| Claim | Outcome |
|---|---|
| Aspect ratio, category and animacy can each be decoded above chance from whole-head EEG, for intact and for silhouette stimuli. | Reproduced |
| Decoding begins at a similar time for aspect ratio, category and animacy, in both stimulus types. | Reproduced |
| Aspect ratio decoding peaks at about 93 ms after stimulus onset, earlier than animacy (about 118 ms) and category (about 125 ms), in both intact and silhouette stimuli. | Reproduced |
| Every dimension has a second decoding peak in both stimulus types. It is lower than the first for aspect ratio, and as high as or higher than the first for animacy and category. | Reproduced |
| Above-chance decoding outlasts the stimulus for every dimension, ending at about 500 ms for aspect ratio, 525 ms for animacy and 550 ms for category, in both stimulus types. | Partially reproduced |
| Aspect ratio is decoded more accurately from silhouettes (peak about 63%) than from intact stimuli (peak about 57%). | Reproduced |
| Strong evidence that aspect ratio decoding differs between intact and silhouette stimuli starts before the first decoding peak, at about 65 ms, and lasts until about 145 ms. | Reproduced |
| Animacy and category are decoded more accurately from intact stimuli (about 61.5% and 35.5%) than from silhouettes (about 56% and 31%). | Reproduced |
| Evidence that animacy and category decoding differ between intact and silhouette stimuli starts later than for aspect ratio, at about 100 ms, and is more sustained, continuing after the stimulus has gone. | Reproduced |
| In the sensor searchlight, information on each dimension sits mainly in posterior occipit
[... 87 more lines not kept]
```

**Agent**

Now the executed notebook.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cd $TMPDIR/w; cat > dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
o=open(sys.argv[2],'w')
for i,c in enumerate(nb['cells']):
    o.write(f"\n##### CELL {i} {c['cell_type']} tags={c['metadata'].get('tags')}\n{''.join(c['source'])}\n")
    for x in c.get('outputs',[]):
        t=x.get('text') or x.get('data',{}).get('text/plain')
        if t: o.write("--- OUT\n"+''.join(t)+"\n")
        elif 'data' in x: o.write("--- OUT "+str(list(x['data']))+"\n")
E
R= python3 dump.py $R/executed/kidder-2025/reproduce_kidder_2025.ipynb nb.txt; wc nb.txt; grep -n '##### CELL' nb.txt | awk 'NR%15==0'; echo $PWD; ls $R/executed/kidder-2025/.venv/bin | head -30
```

```
1938  22209 152269 nb.txt
298:##### CELL 14 code tags=['finding-category-model']
443:##### CELL 29 markdown tags=None
589:##### CELL 44 markdown tags=None
735:##### CELL 59 markdown tags=None
894:##### CELL 74 markdown tags=None
1016:##### CELL 89 code tags=['claim:fig3b-animacy-intact-time-course']
1176:##### CELL 104 code tags=['claim:fig4a-animacy-intact-generalizes']
1299:##### CELL 119 code tags=['claim:fig4-below-chance-at-offset']
1515:##### CELL 134 code tags=['claim:fig5a-pixel-intact']
1664:##### CELL 149 code tags=['claim:fig5-pixel-not-above-dominant']
1841:##### CELL 164 code tags=['summary']
/tmp/claude-1001/w
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,560p $TMPDIR/w/nb.txt | cut -c1-1500 | head -c 29000
```

```
##### CELL 0 markdown tags=None
# Reproducing Kidder, Quek & Grootswagers (2025) from OpenNeuro ds005648

**Paper.** Kidder A, Quek GL, Grootswagers T (2025). Mapping object space dimensions: New insights from temporal dynamics. *Imaging Neuroscience*. [doi:10.1162/imag.a.1051](https://doi.org/10.1162/imag.a.1051). The claims file was written from the full text in PubMed Central (PMC12713111), main text, Methods and legends. The paper has no supplement.

**Dataset.** [OpenNeuro ds005648](https://openneuro.org/datasets/ds005648/versions/1.0.3), snapshot 1.0.3, doi:10.18112/openneuro.ds005648.v1.0.3. The paper cites the dataset without a version. 1.0.3 is the newest snapshot (2026-03-30). By the dataset's CHANGES file, 1.0.0 and 1.0.1 were made for one participant each, 1.0.2 has all participants and 1.0.3 updated the derivatives. The checksum (`id`) of each recording read is printed below.

**What it holds.** Raw 64-channel EEG and events of 20 participants, a stub of a recording for sub-03, and derivatives (epochs, decoding, temporal generalization, dissimilarity matrices, model matrices). The results here are computed from the raw EEG. The derivatives are used for the aspect ratio labels, for comparison, and in the findings.

**Outside inputs.** The stimulus images, for the pixel model only, from Yargholi & Op de Beeck (2023), OSF node c9wqt, `OSF_Stimuli_230515.rar` version 1, sha256 e53bc8de. The paper's code, github.com/alexiskidder/ObjectProcessing_RSVP at 604c30b.

**Method details taken from the paper or its code** are cited in `objspace.py`. The median aspect ratio images are left out of cross-decoding, single trials are used for the main analyses, and the readings each criterion lists are all run. T1 is a Bayes factor above 1, T2 above 10. R1 takes the first and last time point with evidence, R2 the unbroken run of evidence at the peak or over the stated period. P1 is the highest point of the epoch, P2 the highest from 50 to 150 ms.

No random numbers are d
[... 386 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-1500 $TMPDIR/w/nb.txt | tail -c +29001 | head -c 29000
```

```
sarray(read_mat(files, f"derivatives/modelRDMS/{a}.mat")[b], float)[TRI] for a, b in (("aspectratio", "binar_model"), ("category", "bincat_model")))
print("\n".join(l.strip() for l in read_text(files, "derivatives/modelRDMS/linearModel_aspcat.m").splitlines() if "\\ models_all" in l))
f = h5py.File(io.BytesIO(_get(files["derivatives/rdm/sub-02_RDM_short.mat"]["url"])), "r"); R0 = np.array(f[np.array(f["rdm_store"]).ravel()[0]]).T[TRI]
z = lambda x: (x - x.mean(0)) / x.std(0, ddof=1); Y = z(R0); X = z(np.column_stack([ASPD, CATD])); sep = X.T @ Y / (len(Y) - 1); joint = np.linalg.lstsq(X, Y, rcond=None)[0]
for n in ("derivatives/modelrdm/sub-02_zscore_aspcat_orig_linear_model_betas.mat", "derivatives/modelrdm/new/sub-02_zscore_aspcat_orig_linearmods_betas.mat"):
    v = np.asarray(only(read_mat(files, n)), float); print(n.split("modelrdm/")[1], "| largest difference from separate correlations %.5f, from one joint linear model %.5f" % (abs(v - sep).max(), abs(v - joint).max()))
s = SUBS.index("sub-02"); print("deposited RDM values are multiples of 1/160 (single trials):", np.allclose(R0 * 160, np.round(R0 * 160), atol=1e-6), "| of 1/40 (averages of 4):", np.allclose(R0 * 40, np.round(R0 * 40), atol=1e-6), "| r with ours at 100 ms: single trials", round(np.corrcoef(R0[:, 40], RES[s]["rdm"]["single", "intact"][40])[0, 1], 3), ", averaged", round(np.corrcoef(R0[:, 40], RES[s]["rdm"]["averaged", "intact"][40])[0, 1], 3))
--- OUT
beta = neuraldat \ models_all;
beta = neuraldat \ models_all;

--- OUT
sub-02_zscore_aspcat_orig_linear_model_betas.mat | largest difference from separate correlations 0.00000, from one joint linear model 0.00615
new/sub-02_zscore_aspcat_orig_linearmods_betas.mat | largest difference from separate correlations 0.00615, from one joint linear model 0.00000
deposited RDM values are multiples of 1/160 (single trials): True | of 1/40 (averages of 4): False | r with ours at 100 ms: single trials 0.955 , averaged 0.669


##### CELL 26 markdown tags=None

[... 332 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-1500 $TMPDIR/w/nb.txt | tail -c +58001 | head -c 29000
```

```
es(np.arccos(np.clip(xy[:, 2], -1, 1))); ang = np.arctan2(xy[:, 1], xy[:, 0])
for j, d in enumerate(DIMS):
    for i, b_i in enumerate((i1, i2)):
        v = 100 * (SLB[d, "intact"].mean(0)[:, b_i] - CHANCE[d]); s = ax[i, j].scatter(rad * np.cos(ang), rad * np.sin(ang), c=v, cmap="Blues", vmin=0, s=60, edgecolor="#cccccc", lw=.5)
        fig.colorbar(s, ax=ax[i, j], shrink=.7); ax[i, j].set_aspect("equal"); ax[i, j].axis("off"); ax[i, j].set_title(f"{d}, {BINS[b_i][0]} to {BINS[b_i][1]} ms", fontsize=9); print(d, BINS[b_i], "range", v.min().round(2), "to", v.max().round(2), "% points above chance")
fig.suptitle("Searchlight, intact stimuli, % points above chance; front of the head is up"); plt.show()
--- OUT
aspect (50, 150) range 0.17 to 3.1 % points above chance
aspect (150, 250) range 0.63 to 3.7 % points above chance
category (50, 150) range 0.18 to 4.11 % points above chance
category (150, 250) range 0.56 to 5.19 % points above chance
animacy (50, 150) range 0.22 to 4.2 % points above chance
animacy (150, 250) range 0.61 to 5.2 % points above chance

--- OUT
<Figure size 900x540 with 12 Axes>

##### CELL 62 markdown tags=None
### fig2-searchlight-posterior

[... 368 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-1500 $TMPDIR/w/nb.txt | tail -c +87001 | head -c 29000
```

```
ffset"

##### CELL 101 code tags=['claim:fig4b-aspect-silhouette-stable']
def later_half(e, orient):
    """First time after 0 ms from which at least half of the later times up to 200 ms have evidence."""
    for i in np.flatnonzero((TIMES > 0) & (TIMES < 200)):
        j = (TIMES > TIMES[i]) & (TIMES <= 200)
        v = {"c": e[i, j], "d": e[j, i], "e": np.r_[e[i, j], e[j, i]]}[orient]
        if v.mean() >= .5: return int(TIMES[i])
q = ("aspect", "silhouette"); early = (TIMES >= 86) & (TIMES <= 185); lat_ = (TIMES >= 200); r_ = []
V = {"c": TG[q][:, early].mean(1), "d": TG[q][:, :, early].mean(2)}; V["e"] = (V["c"] + V["d"]) / 2
for T in THR:
    e = evidence(*G[q], T); a = {"c": np.triu(e, 1), "d": np.tril(e, -1), "e": e}
    for w in "cde":
        i, j = np.where(a[w] & OFF); sa = int(np.minimum(TIMES[i], TIMES[j]).min()); sb = later_half(e, w)
        x = evidence(*bayes(V[w], .5), T); last = int(TIMES[x & lat_].max()) if (x & lat_).any() else None; fr = x[lat_].mean()
        r_.append((any(near(s, 86, 8.6) for s in (sa, sb)) and near(last, 800, 80) and fr >= .5, last is not None))
        print(T, w, "start (a)", sa, "(b)", sb, "| latest time", last, f"| evidence at {100 * fr:.0f}% of times from 200 to 800 ms, mean accuracy there {100 * V[w][:, lat_].mean():.2f}% |", r_[-1][0])
OUT["fig4b-aspect-silhouette-stable"] = "reproduced" if any(a for a, _ in r_) else "partially_reproduced" if any(b for _, b in r_) else "not_reproduced"
print("outcome by the criterion:", OUT["fig4b-aspect-silhouette-stable"])
[... 325 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-1500 $TMPDIR/w/nb.txt | tail -c +116001 | head -c 29000
```

```
the choice of reading.

##### CELL 130 markdown tags=None
### fig5a-aspect-unique-intact

> For intact stimuli, aspect ratio keeps explaining a unique part of the neural data until about 20 ms after stimulus offset (220 ms after onset).

Results, Representational similarity analysis, paragraph 2; Figure 5A. "The aspect ratio model uniquely explained the neural data throughout the trial as well until approximately 20 ms after stimulus offset"

##### CELL 131 code tags=['claim:fig5a-aspect-unique-intact']
rows = []; w_ = (TIMES >= 70) & (TIMES <= 220)
for r, h, T in FULL:
    m = uniq(SUM[r, h, "intact"], "aspect", T)
    for R in ("R1", "R2"):
        e = span(m, R, period=(70, 220)); rows.append((lab(r, h, T, R), (e[1], round(100 * m[w_].mean())), [near(e[1], 220, 22), m[w_].mean() > .5]))
tell("end 220, evidence at more than half of 70 to 220 ms", rows, 2); print("ends", sorted({x[1][0] for x in rows}, key=lambda z: z or 0))
OUT["fig5a-aspect-unique-intact"] = "reproduced" if any(all(x[2]) for x in rows) else "partially_reproduced" if any(x[2][1] for x in rows) else "not_reproduced"
print("outcome by the criterion:", OUT["fig5a-aspect-unique-intact"])
--- OUT
end 220, evidence at more than half of 70 to 220 ms: 128 readings; each part holds in [43, 112]; all in 43; closest iaceg T1 R2 (200, 77)
[... 323 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-1500 $TMPDIR/w/nb.txt | tail -c +145001
```

```
5, 415), (425, 525), (690, 695)] | best [(150, 230), (325, 360), (485, 500), (510, 525), (690, 695)]
   intact     pixel     peak 80 ms | unique [(60, 155), (190, 325), (350, 430), (445, 470)] | best [(60, 145), (235, 290), (300, 310), (375, 400), (410, 430), (445, 470)]

--- OUT
   silhouette aspect    peak 95 ms | unique [(60, 295), (305, 320), (335, 405), (470, 475), (505, 525)] | best [(515, 525)]
   silhouette category  peak 215 ms | unique [(65, 75), (140, 175), (185, 265)] | best []
   silhouette pixel     peak 80 ms | unique [(60, 290), (310, 380), (410, 415), (465, 470)] | best [(60, 290), (310, 380), (410, 415), (465, 470)]

--- OUT
four category model, silhouettes: share of time points with evidence, 201 to 225 ms left out, over readings: T1 38 to 46%, T2 26 to 38%
deposited category model, silhouettes: share of time points with evidence, 201 to 225 ms left out, over readings: T1 3 to 17%, T2 0 to 7%


##### CELL 162 markdown tags=None
With the deposited matrices and reading e, several of the paper's Figure 5 times appear: for silhouettes category has evidence only at 200 to 240 ms and at 65 to 70 ms (the paper: briefly after offset) and aspect ratio until 400 ms (the paper: 400), and for intact stimuli category is best from 105 to 415 ms with a short break (the paper: 110 to 425). This suggests that Figure 5 was made with the three-class matrix. The pixel model for silhouettes stays earlier and stronger than in the paper.

##### CELL 163 markdown tags=None
## Summary

##### CELL 164 code tags=['summary']
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; cat docs/protocol.md | sed -n '1,3p' >/dev/null; wc paper/*.txt; grep -n -i -E "200 ms|100 ms|gap|interval|5 Hz|neighbo|averag|jaccard|pixel|median|binar|z-scor|linear model|searchlight" paper/10.1162-imag.a.1051.txt | cut -c1-900 | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat questions/README.md | head -60; ls attempts | head -5; F=$(grep -l "verifications:" attempts/*.yaml | head -3); echo $F; python3 - <<'E'
import yaml,glob
for f in sorted(glob.glob('attempts/*.yaml')):
    d=yaml.safe_load(open(f))
    if d.get('verifications') and any('findings' in v for v in d['verifications']):
        print(f); v=d['verifications'][0]; print({k:(v[k] if k!='claims' else v[k][:3]) for k in v}); break
E
grep -n "verifications" -A60 tools/entry.py | head -150; ls schema* tools
```

```
# Questions

`<dandiset>.yaml` holds an attempt's questions to a reader: places where the author or a verifier
believes the claims file misreads the paper (docs/protocol.md, "Author", step 1.6, and "Hand over for
verification"), and the reader's answers ("Reader", step 6), which say whether the claims file was
amended and why. Each question has `claim`, `question`, `passage`, `why` (how the misreading could
change the outcome), and, once answered, `answer` and `answered` (a date). Method details the claims
file lacks are not asked here: the author takes them from the paper, and a detail the paper does not
settle is a question for the paper's authors, recorded in the claim's notes and as a
`methods_unavailable` finding in the attempt. Files from before protocol `pilot-11` also hold
questions about method details, asked under the earlier rule.
abramson-2023-01.yaml
adams-2017-01.yaml
agarwal-2018-01.yaml
aimon-2019-01.yaml
aksenov-2026-01.yaml
attempts/abramson-2023-01.yaml attempts/adams-2017-01.yaml attempts/agarwal-2018-01.yaml
attempts/agarwal-2018-01.yaml
{'date': '2026-12-27', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's text and supplement. The verifier also read the archive's manifest, small sheets and CSV records. It downloaded no recordings and did not re-run the notebook. Its report is transcripts/agarwal-2018/verifier-1-report.md.", 'results': [{'claim': 'fig1b-probe-distribution', 'agrees': True, 'outcome': 'blocked', 'reason': 'No confocal images. The readme mentions confocal imaging and calls the dataset complete, but no confocal image files are present.', 'response': 'No change.'}, {'claim': 'figs1-culture-preserves-morphology', 'agrees': True, 'outcome': 'blocked', 'reason': 'No confocal images. The readme mentions confocal im
[... 132 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; for u in "https://raw.githubusercontent.com/fieldtrip/fieldtrip/master/template/layout/biosemi64.lay" "https://api.github.com/repos/fieldtrip/fieldtrip/commits?path=template/layout/biosemi64.lay&per_page=3"; do curl -sS -m 30 "$u" | head -c 6000; echo; echo ====; done; curl -sS -m 20 -I https://osf.io/c9wqt/ | head -3; curl -sS -m 20 -I https://openneuro.org | head -2
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 43p paper/*.txt; sed -n '73,77p' paper/*.txt; cd $TMPDIR/w; for f in cosmo_meeg_chan_neighbors cosmo_meeg_chan_neighborhood; do curl -sS -m 30 https://raw.githubusercontent.com/CoSMoMVPA/CoSMoMVPA/master/mvpa/$f.m > $f.m; done; grep -n -i -E "count|sort|dist" cosmo_meeg_chan_neighbors.m | head -80; grep -n -i count cosmo_meeg_chan_neighborhood.m|head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t1.py <<'E'
import sys; sys.path.insert(0,'entries/kidder-2025')
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[k]="1"
from objspace import *
from objspace import _get
import time
files=list_files()
import re
print([ (f,files[f]['size']) for f in files if 'derivatives/rdm' in f][:60])
print([ (f,files[f]['size']) for f in files if 'modelrdm/new' in f.lower()][:10], len([f for f in files if 'modelrdm/' in f]))
# timing pairwise
X=np.random.default_rng(1).normal(size=(4160,64,181)).astype('f4')
run=np.repeat(np.arange(20),208); stim=np.tile(np.arange(52),80)
import numpy as np
pairwise(X,stim,run,False,times=[50]); pairwise(X,stim,run,True,times=[50])
t=time.time(); pairwise(X,stim,run,False,times=[50,60,70,80]); print('single per t',(time.time()-t)/4)
t=time.time(); pairwise(X,stim,run,True,times=[50,60,70,80]); print('avg per t',(time.time()-t)/4)
E
$OLDPWD/executed/kidder-2025/.venv/bin/python t1.py
```

```
[('derivatives/rdm/sub-01_RDM.mat', 2349930), ('derivatives/rdm/sub-01_RDM_short.mat', 1659520), ('derivatives/rdm/sub-02_RDM.mat', 2333211), ('derivatives/rdm/sub-02_RDM_short.mat', 1647175), ('derivatives/rdm/sub-04_RDM.mat', 2341187), ('derivatives/rdm/sub-04_RDM_short.mat', 1658298), ('derivatives/rdm/sub-05_RDM.mat', 2348300), ('derivatives/rdm/sub-05_RDM_short.mat', 1659239), ('derivatives/rdm/sub-06_RDM.mat', 2345350), ('derivatives/rdm/sub-06_RDM_short.mat', 1661554), ('derivatives/rdm/sub-07_RDM.mat', 2337077), ('derivatives/rdm/sub-07_RDM_short.mat', 1650443), ('derivatives/rdm/sub-08_RDM_short.mat', 1638092), ('derivatives/rdm/sub-09_RDM.mat', 2344691), ('derivatives/rdm/sub-09_RDM_short.mat', 1657532), ('derivatives/rdm/sub-10_RDM.mat', 2340185), ('derivatives/rdm/sub-10_RDM_short.mat', 1651760), ('derivatives/rdm/sub-11_RDM.mat', 2332658), ('derivatives/rdm/sub-11_RDM_short.mat', 1643211), ('derivatives/rdm/sub-12_RDM.mat', 2318064), ('derivatives/rdm/sub-12_RDM_short.mat', 1636423), ('derivatives/rdm/sub-13_RDM.mat', 2350219), ('derivatives/rdm/sub-13_RDM_short.mat', 1662086), ('derivatives/rdm/sub-14_RDM.mat', 2335524), ('derivatives/rdm/sub-14_RDM_short.mat', 1650124), ('derivatives/rdm/sub-15_RDM.mat', 2332467), ('derivatives/rdm/sub-15_RDM_short.mat', 1645543), ('derivatives/rdm/sub-16_RDM.mat', 2341741), ('derivatives/rdm/sub-16_RDM_short.mat', 1651762), ('derivatives/rdm/sub-18_RDM_short.mat', 1647381), ('derivatives/rdm/sub-19_RDM_short.mat', 1647832), ('derivatives/rdm/sub-20_RDM_short.mat', 1646669), ('derivatives/rdm/sub-21_RDM_short.mat', 1654253), ('derivatives/rdm/sub-22_RDM_short.mat', 1647455)]
[('derivatives/modelrdm/new/all_bf_animdiff_p=20.mat', 1608), ('derivatives/modelrdm/new/all_bf_aspdiff_p=20.mat', 1624), ('derivatives/modelrdm/new/all_bf_catdiff_p=20.mat', 1616), ('derivatives/modelrdm/new/alldim_bf_bin.mat', 3013), ('derivatives/modelrdm/new/alldim_bf_orig.mat', 3175), ('derivatives/modelrdm/new/allmodel_anim_bin_sd.csv', 3402
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -n 425,435p cosmo_meeg_chan_neighbors.m; sed -n 520,570p cosmo_meeg_chan_neighbors.m; cat > t2.py <<'E'
import sys; sys.path.insert(0,'entries/kidder-2025')
from objspace import *
import requests
U="https://raw.githubusercontent.com/fieldtrip/fieldtrip/f4be72970ce6468087e0d9f7e031be6ec3381a86/template/layout/biosemi64.lay"
L=[l.split() for l in requests.get(U,timeout=30).text.splitlines()]
P={l[5]:(float(l[1]),float(l[2])) for l in L if len(l)==6}
p=np.array([P[c] for c in CH]); d=np.linalg.norm(p[:,None]-p[None],axis=-1)
s=np.sort(d,1); print("ties 4th/5th",[(CH[i]) for i in np.flatnonzero(s[:,4]-s[:,3]<1e-6)])
n=np.argsort(d.round(6),1,kind='stable')[:,:4]; o=neighborhoods()
pc=cap_positions(); dc=np.linalg.norm(pc[:,None]-pc[None],axis=-1); sc=np.sort(dc,1); print("cap ties",[(CH[i]) for i in np.flatnonzero(sc[:,4]-sc[:,3]<1e-6)])
print("differ",sum(set(a)!=set(b) for a,b in zip(n,o)))
for i,c in enumerate(CH):
    if c in "Oz O1 Iz Cz P9 PO7 P7".split(): print(c,[CH[k] for k in n[i]],[CH[k] for k in o[i]])
E
$OLDPWD/executed/kidder-2025/.venv/bin/python t2.py
```

```
d = pairwise_euclidean_distance(pos);
    nbrs_msk = d <= radius;
    nbrs_msk(~msk, :) = false;

function nbrs_msk = pairwise_nearest_neighbors(pos, msk, count)
    d = pairwise_euclidean_distance(pos);
    nbrs_msk = nearest_neighbors_from_distance(d, msk, count);

function nbrs_msk = pairwise_delaunay_neighbors(pos, msk, steps)
    % compute steps-th order neighbors
    raise_error_if_not_two_column_matrix(pos);
        end
        d = cat(1, ds{:});
    end

function nbrs_msk = nearest_neighbors_from_distance(d, msk, count)
    % d is an n x n matrix with distances
    n = size(d, 1);
    nbrs_msk = false(n);

[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t3.py <<'E'
import sys; sys.path.insert(0,'entries/kidder-2025')
from objspace import *
from objspace import _get
import h5py,io
files=list_files()
import collections
print(sorted({re.sub(r'sub-\d+','S',f) for f in files if 'odelr' in f.lower() or 'jacc' in f.lower() or 'pix' in f.lower()}))
for n in [f for f in files if 'modelrdm/new/a' in f and f.endswith('.mat')]:
    m=read_mat(files,n); print(n,{k:(getattr(v,'shape',v)) for k,v in m.items() if k[0]!='_'})
print(read_text(files,"derivatives/modelRDMS/linearModel_aspcat.m"))
f=h5py.File(io.BytesIO(_get(files["derivatives/rdm/sub-02_RDM_short.mat"]["url"])),"r")
print({k:f[k].shape for k in f if k!='#refs#'}); R=f["rdm_store"]; print([f[r].shape for r in np.array(R).ravel()])
E
$OLDPWD/executed/kidder-2025/.venv/bin/python t3.py
```

```
Exit code 1
['derivatives/modelRDMS/animacy.mat', 'derivatives/modelRDMS/aspectratio.mat', 'derivatives/modelRDMS/category.mat', 'derivatives/modelRDMS/identity.mat', 'derivatives/modelRDMS/linearModel_aspcat.m', 'derivatives/modelrdm/S_aspcat_bin_linear_model_betas.mat', 'derivatives/modelrdm/S_aspcat_orig_linear_model_betas.mat', 'derivatives/modelrdm/S_aspcat_partial_aspectratio-model.mat', 'derivatives/modelrdm/S_aspcat_partial_category-model.mat', 'derivatives/modelrdm/S_bin_linear_model_betas.mat', 'derivatives/modelrdm/S_modelRDM_correlations_short.mat', 'derivatives/modelrdm/S_orig_linear_model_betas.mat', 'derivatives/modelrdm/S_partial_animacy-model.mat', 'derivatives/modelrdm/S_partial_aspectratio-model.mat', 'derivatives/modelrdm/S_partial_category-model.mat', 'derivatives/modelrdm/S_zscore_aspcat_bin_linear_model_betas.mat', 'derivatives/modelrdm/S_zscore_aspcat_orig_linear_model_betas.mat', 'derivatives/modelrdm/S_zscore_bin_linear_model_betas.mat', 'derivatives/modelrdm/S_zscore_orig_linear_model_betas.mat', 'derivatives/modelrdm/all_bin_aspcat_partialcorr.mat', 'derivatives/modelrdm/all_bin_partialcorr.mat', 'derivatives/modelrdm/all_orig_aspcat_partialcorr.mat', 'derivatives/modelrdm/all_orig_partialcorr.mat', 'derivatives/modelrdm/all_participants_bin_aspcatbetas.mat', 'derivatives/modelrdm/all_participants_bin_betas.mat', 'derivatives/modelrdm/all_participants_orig_aspcatbetas.mat', 'derivatives/modelrdm/all_participants_orig_betas.mat', 'derivatives/modelrdm/averageRDMmodelcorr_p=15.mat', 'derivatives/modelrdm/averageRDMmodelcorr_p=17.mat', 'derivatives/modelrdm/averageRDMmodelcorr_p=20.mat', 'derivatives/modelrdm/avg_aspcat_partial_aspectratio-model.mat', 'derivatives/modelrdm/avg_aspcat_partial_category-model.mat', 'derivatives/modelrdm/avg_aspcatbetas_aspectratio-model.mat', 'derivatives/modelrdm/avg_aspcatbetas_category-model.mat', 'derivatives/modelrdm/avg_betas_animacy-model.mat', 'derivatives/modelrdm/avg_betas_aspectratio-model.mat', 'der
[... 164 more lines not kept]
```

**Agent**

The deposited files include Bayes factors for the authors' betas, which may settle which prior was used. I'm checking that before I revise the Figure 5 outcomes.

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t4.py <<'E'
import sys; sys.path.insert(0,'entries/kidder-2025')
from objspace import *
from objspace import _get
import h5py,io
from concurrent.futures import ThreadPoolExecutor
files=list_files(); subs=analysed_subjects(files)
only=lambda m:[v for k,v in m.items() if k[0]!='_']
P="derivatives/modelrdm/new/"
print([f[len(P):] for f in files if f.startswith(P) and 'sub-' not in f and ('aspcat' in f or 'orig_all' in f)])
ASP=np.asarray(only(read_mat(files,"derivatives/modelRDMS/aspectratio.mat"))[0],float)[TRI]; C3=np.asarray(only(read_mat(files,"derivatives/modelRDMS/category.mat"))[0],float)[TRI]; AN=np.asarray(only(read_mat(files,"derivatives/modelRDMS/animacy.mat"))[0],float)[TRI]
def rd(s):
    f=h5py.File(io.BytesIO(_get(files[f"derivatives/rdm/{s}_RDM_short.mat"]["url"])),"r"); return [np.array(f[r]).T[TRI].T for r in np.array(f["rdm_store"]).ravel()]
with ThreadPoolExecutor(4) as ex: R=list(ex.map(rd,subs))
print([x.shape for x in R[0]])
R={t:np.stack([r[i] for r in R]) for i,t in enumerate(TYPES)}
np.savez('deprdm.npz',**R)
for t in TYPES: print(t,'1/160',np.allclose(R[t]*160,np.round(R[t]*160),atol=1e-5),'1/40 subjects',sum(np.allclose(r*40,np.round(r*40),atol=1e-5) for r in R[t]))
B={}
for t,o in zip(TYPES,("orig","bin")):
    with ThreadPoolExecutor(4) as ex:
        d2=np.stack([np.asarray(only(m)[0],float) for m in ex.map(lambda s: read_mat(files,f"{P}{s}_zscore_aspcat_{o}_linearmods_betas.mat"),subs)])
        d3=np.stack([np.asarray(only(m)[0],float) for m in ex.map(lambda s: read_mat(files,f"{P}{s}_zscore_{o}_all_linearmods_betas.mat"),subs)])
    f2=fit(R[t],[ASP,C3],np.ones(1326,bool),True); print(t,d2.shape,d3.shape,'2-model diff per subj',abs(d2-f2).max((1,2)).round(5).max())
    import itertools
    for nm,X in (("asp anim cat",[ASP,AN,C3]),("asp cat anim",[ASP,C3,AN])): print(nm,abs(d3-fit(R[t],X,np.ones(1326,bool),True)).max())
    B[t]=d2
    for k,m in enumerate(("asp","cat")):
        v=only(read_mat(files,f"{P}bf_aspcat_betas_{m}_{o}.mat")); print(m,o,[getattr(x,'shape',x) for x in v]); b=np.asarray(v[0],float).ravel()
        for null in (False,True):
            mm,bb=bayes(d2[:,k],0,null=null); q=np.isfinite(b)&(bb<1e6); r=(b/bb)[q]
            print('  null-out',null,'ratio where mean>0',np.percentile(r[mm[q]>0],[5,50,95]).round(3),'mean<0',np.percentile(r[mm[q]<0],[5,50,95]).round(3))
E
$OLDPWD/executed/kidder-2025/.venv/bin/python t4.py
```

```
['aspcat_bf_aspdiff_p=20.mat', 'aspcat_bf_catdiff_p=20.mat', 'aspcat_bf_orig.mat', 'aspcatmodel_asp_bin_sd.csv', 'aspcatmodel_asp_bin_se.csv', 'aspcatmodel_asp_orig_sd.csv', 'aspcatmodel_asp_orig_se.csv', 'aspcatmodel_cat_bin_sd.csv', 'aspcatmodel_cat_bin_se.csv', 'aspcatmodel_cat_orig_sd.csv', 'aspcatmodel_cat_orig_se.csv', 'bf_aspcat_betas_asp_bin.mat', 'bf_aspcat_betas_asp_orig.mat', 'bf_aspcat_betas_cat_bin.mat', 'bf_aspcat_betas_cat_orig.mat', 'combined_aspcat_asp_bin.csv', 'combined_aspcat_asp_orig.csv', 'combined_aspcat_cat_bin.csv', 'combined_aspcat_cat_orig.csv', 'diffsbf_aspcat_asp_finalfile.csv', 'diffsbf_aspcat_cat_finalfile.csv', 'new_aspcat_bf_orig.mat', 'new_bf_aspcat_betas_asp_bin.mat', 'new_bf_aspcat_betas_asp_orig.mat', 'new_bf_aspcat_betas_cat_bin.mat', 'new_bf_aspcat_betas_cat_orig.mat', 'new_combined_aspcat_asp_bin.csv', 'new_combined_aspcat_asp_orig.csv', 'new_combined_aspcat_cat_bin.csv', 'new_combined_aspcat_cat_orig.csv', 'zscore_all_participants_bin_aspcat.mat', 'zscore_all_participants_orig_all.mat', 'zscore_all_participants_orig_aspcat.mat', 'zscore_avg_bin_aspectbetas_aspcat.mat', 'zscore_avg_bin_catbetas_aspcat.mat', 'zscore_avg_orig_aspectbetas_aspcat.mat', 'zscore_avg_orig_catbetas_aspcat.mat']
[(181, 1326), (181, 1326)]
intact 1/160 True 1/40 subjects 0
silhouette 1/160 True 1/40 subjects 0
intact (20, 2, 181) (20, 3, 181) 2-model diff per subj 0.0
asp anim cat 3.774758283725532e-15
asp cat anim 0.7830392779303019
asp orig [(181,)]
  null-out False ratio where mean>0 [0.05 0.76 3.28] mean<0 [0.    0.008 0.023]
  null-out True ratio where mean>0 [1.556 2.    2.   ] mean<0 [0.    0.185 0.845]
cat orig [(181,)]
  null-out False ratio where mean>0 [0.082 1.951 3.287] mean<0 [0.    0.004 0.021]
  null-out True ratio where mean>0 [1.821 2.    2.   ] mean<0 [0.    0.057 0.738]
silhouette (20, 2, 181) (20, 3, 181) 2-model diff per subj 0.0
asp anim cat 2.9976021664879227e-15
asp cat anim 0.6460539438252442
asp bin [(181,)]
  null-out False r
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > t5.py <<'E'
import sys; sys.path.insert(0,'entries/kidder-2025')
from objspace import *
from concurrent.futures import ThreadPoolExecutor
files=list_files(); subs=analysed_subjects(files)
only=lambda m:[v for k,v in m.items() if k[0]!='_']
P="derivatives/modelrdm/new/"
print(read_text(files,P+"new_combined_aspcat_cat_bin.csv")[:600]); print(read_text(files,P+"combined_aspcat_cat_bin.csv")[:400])
for t,o in zip(TYPES,("orig","bin")):
    with ThreadPoolExecutor(4) as ex:
        d2=np.stack([np.asarray(only(m)[0],float) for m in ex.map(lambda s: read_mat(files,f"{P}{s}_zscore_aspcat_{o}_linearmods_betas.mat"),subs)])
    for k,m in enumerate(("asp","cat")):
        b=np.asarray(only(read_mat(files,f"{P}new_bf_aspcat_betas_{m}_{o}.mat"))[0],float).ravel()
        for null in (False,True):
            mm,bb=bayes(d2[:,k],0,null=null); q=np.isfinite(b)&(bb<1e6); r=(b/bb)[q]
            print(m,o,'null-out',null,'mean>0',np.percentile(r[mm[q]>0],[0,5,50,95,100]).round(3),'mean<0',np.percentile(r[mm[q]<0],[0,50,100]).round(3))
E
$OLDPWD/executed/kidder-2025/.venv/bin/python t5.py; date -u
```

```
-0.00139582413772194,0.00948967927977343,0.0131404418198858,0.00676215732877641,-0.00355699085783466,0.00356660173604206,0.000601785658382082,0.00334181959940603,-0.0174616972529654,-0.000907467775413007,-0.000495354543281367,0.00604675884655604,-0.00564623984782943,-0.0122228348208102,-0.00173936704456406,0.0010319584994644,0.00287766027207333,0.00394554248703641,0.00587419972664554,-0.00244768679767409,0.00750626294088463,0.0128092918203358,0.0171359835414014,0.0131125670839353,0.011568912299396,0.000413292748689998,0.00220457805111643,0.0048222689523681,0.00350480887325019,-0.00281197876024
-0.00139582413772194,0.00948967927977343,0.0131404418198858,0.00676215732877641,-0.00355699085783466,0.00356660173604206,0.000601785658382082,0.00334181959940603,-0.0174616972529654,-0.000907467775413007,-0.000495354543281367,0.00604675884655604,-0.00564623984782943,-0.0122228348208102,-0.00173936704456406,0.0010319584994644,0.00287766027207333,0.00394554248703641,0.00587419972664554,-0.0024476867
asp orig null-out False mean>0 [1.    1.    1.    1.    1.001] mean<0 [1. 1. 1.]
asp orig null-out True mean>0 [ 0.608  0.611  2.682 31.074 36.677] mean<0 [ 1.028 22.658 36.66 ]
cat orig null-out False mean>0 [1. 1. 1. 1. 1.] mean<0 [1. 1. 1.]
cat orig null-out True mean>0 [ 0.608  0.608  1.028 22.353 36.551] mean<0 [ 0.913 14.108 36.664]
asp bin null-out False mean>0 [1.    1.    1.    1.    1.001] mean<0 [1. 1. 1.]
asp bin null-out True mean>0 [ 0.608  0.61   1.716 33.078 36.698] mean<0 [ 0.923 17.228 36.678]
cat bin null-out False mean>0 [1. 1. 1. 1. 1.] mean<0 [1. 1. 1.]
cat bin null-out True mean>0 [ 0.633  0.817  7.83  35.581 36.644] mean<0 [ 0.886 22.108 36.678]
Wed Dec 30 04:40:55 UTC 2026
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; curl -sS "https://api.github.com/repos/alexiskidder/ObjectProcessing_RSVP/git/trees/604c30b8249a13bddffae14139707b0e05aa3057?recursive=1" | grep '"path"'; P=$(curl -sS "https://api.github.com/repos/alexiskidder/ObjectProcessing_RSVP/git/trees/604c30b8249a13bddffae14139707b0e05aa3057?recursive=1" | grep -o '"path": "[^"]*step01[^"]*"' | cut -d'"' -f4); curl -sS "https://raw.githubusercontent.com/alexiskidder/ObjectProcessing_RSVP/604c30b8249a13bddffae14139707b0e05aa3057/${P// /%20}" | grep -v '^\s*$' | head -170
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
date -u; cp -r entries/kidder-2025 $TMPDIR/w/backup; python3 - <<'E'
p='entries/kidder-2025/objspace.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r('''- Neighborhoods of four sensors: paper, "Sensor searchlight classification analysis"; the four are the
  sensor and its three nearest on the BioSemi cap (claims file).
''','''- Neighborhoods of four sensors: paper, "Sensor searchlight classification analysis"; the four are the
  sensor and its three nearest in the biosemi64 layout that step01 loads (claims file). The layout is
  FieldTrip's biosemi64.lay, read at a pinned commit that is the last change to the file before the
  FieldTrip version of the paper (20231015). At 14 sensors two others tie for the last place. The claims
  file does not say which is taken: the first in channel order is an assumption, and the other one is run
  too, as are distances on the cap in three dimensions.
''')
r('''- The resampling filter is''','''- The filters of the variant "filt" are those of step01, which gives FieldTrip the trials and no padding, so
  that each epoch of 0.9 s is filtered by itself. A 0.1 Hz high pass is poorly defined on so short an epoch.
  The variant repeats the code and is not a recommendation; the main analysis has no filter.
- The resampling filter is''')
a=s.index('def neighborhoods():'); b=s.index('def cap_positions():')
s=s[:a]+'''LAYOUT = ("https://raw.githubusercontent.com/fieldtrip/fieldtrip/f4be72970ce6468087e0d9f7e031be6ec3381a86/"
          "template/layout/biosemi64.lay")


def layout_positions():
    """x and y of the 64 sensors in FieldTrip's biosemi64 layout (right and front positive)."""
    rows = [x.split() for x in _get(LAYOUT).decode().splitlines()]
    at = {x[5]: (float(x[1]), float(x[2])) for x in rows if len(x) == 6}
    return np.array([at[c] for c in CH])


def neighborhoods():
    """Each sensor and its three nearest, 64 x 4 for each choice: layout (biosemi64 layout, ties for the last
    place going to the first in channel order), tie (the same, ties going to the last), cap (distances on the
    BioSemi cap as a unit sphere, ties to the first)."""
    def nearest(p, last=False):
        d = np.linalg.norm(p[:, None] - p[None], axis=-1).round(6); k = np.arange(64)
        return np.stack([np.lexsort((-k if last else k, d[i])) for i in range(64)])[:, :4]
    p = layout_positions()
    return dict(layout=nearest(p), tie=nearest(p, True), cap=nearest(cap_positions()))


'''+s[b:]
r('def analyse(files, stim, sub, rdm=True, log=None):\n    """Everything the claims need from one participant, as small arrays."""',
'''def analyse(files, stim, sub, nbh):
    """Everything the claims need from one participant, as small arrays. nbh: `neighborhoods()`. The variant
    without the mean reference is run for every analysis but the searchlight, its dissimilarities at every
    second time point (10 ms) and for single trials only."""''')
r('''    nbh = neighborhoods()
    out =''','''    # each distinct set of four sensors is decoded once
    sets, back = np.unique(np.sort(np.concatenate(list(nbh.values())), 1), axis=0, return_inverse=True)
    back = dict(zip(nbh, back.reshape(len(nbh), 64)))
    out =''')
r('''                m = v == "main"
                a, tg, sl = decode(Xt, lab[d][k], run[k], tempgen=m, neighbors=nbh if m else None)
                out["acc"][v, d, ty] = a
                if m:
                    out["tg"][d, ty] = tg.astype("f4"); out["sl"][d, ty] = sl.astype("f4")
            if v == "main":''','''                m = v == "main"
                a, tg, sl = decode(Xt, lab[d][k], run[k], tempgen=v != "filt", neighbors=sets if m else None)
                out["acc"][v, d, ty] = a
                if v != "filt":
                    out["tg"][v, d, ty] = tg.astype("f4")
                if m:
                    for w in nbh:
                        out["sl"][w, d, ty] = sl[back[w]].astype("f4")
            if v != "filt":''')
r('out["cross"][d, ty] =','out["cross"][v, d, ty] =')
r('''    tick["decode"] = time.time() - t0
    if rdm:
        for b, ty in enumerate(TYPES):
            s = sil == b
            for avg in (False, True):
                out["rdm"]["averaged" if avg else "single", ty] = pairwise(X[s], si[s], run[s], avg)
    tick''','''            if v == "noref":
                t2 = np.flatnonzero((TIMES >= 0) & (TIMES % 10 == 0))
                out["rdm"]["noref", ty] = pairwise(X[s], si[s], run[s], False, times=t2)
    tick["decode"] = time.time() - t0
    for b, ty in enumerate(TYPES):
        s = sil == b
        for avg in (False, True):
            out["rdm"]["averaged" if avg else "single", ty] = pairwise(X[s], si[s], run[s], avg)
    tick''')
r('''    with mp.get_context("spawn").Pool(workers, maxtasksperchild=1) as p:
        res = []
        for r in p.imap(_one, [(keep, stim, s) for s in subs]):''','''    nbh = neighborhoods()
    with mp.get_context("spawn").Pool(workers, maxtasksperchild=1) as p:
        res = []
        for r in p.imap(_one, [(keep, stim, s, nbh) for s in subs]):''')
open(p,'w').write(s)
E
cat > $TMPDIR/w/cache.py <<'E'
import sys; sys.path.insert(0,'entries/kidder-2025')
from objspace import *
import pickle,time
if __name__=="__main__":
    t=time.time(); files=list_files(); subs=analysed_subjects(files); stim=stimulus_table(files,read_table(files,"sourcedata/sub-01_task-targets_events.csv"))
    RES=run_all(files,stim,subs if len(sys.argv)<2 else subs[:int(sys.argv[1])])
    pickle.dump(RES,open('res.pkl' if len(sys.argv)<2 else 'res_sub.pkl','wb')); print(len(RES),(time.time()-t)/60,'min')
E
cd $TMPDIR/w && ( while sleep 10; do free -m | awk 'NR==2{print $3}'; done > mem.log & echo $! > mempid ) ; ~/work/encore-registry/encore-registry/executed/kidder-2025/.venv/bin/python cache.py 4; kill $(cat mempid); sort -n mem.log | tail -1
```

```
Wed Dec 30 04:41:27 UTC 2026
sub-01 {'load': 24, 'decode': 248, 'rdm': 609} s
sub-02 {'load': 25, 'decode': 252, 'rdm': 611} s
sub-04 {'load': 25, 'decode': 250, 'rdm': 609} s
sub-05 {'load': 24, 'decode': 250, 'rdm': 610} s
4 10.232123796145121 min
10596
Shell cwd was reset to
```

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/kidder-2025/objspace.py'; s=open(p).read()
a='''its dissimilarities at every
    second time point (10 ms) and for single trials only."""'''
assert a in s
s=s.replace(a,'''its dissimilarities for
    single trials only, every 10 ms from 50 to 250 ms and every 20 ms to 450 ms."""''')
a='''t2 = np.flatnonzero((TIMES >= 0) & (TIMES % 10 == 0))'''
assert a in s
s=s.replace(a,'''t2 = np.flatnonzero((TIMES >= 50) & (TIMES <= 450) & (TIMES % np.where(TIMES <= 250, 10, 20) == (TIMES > 250) * 10))''')
open(p,'w').write(s)
E
cd $TMPDIR/w; PY=~/work/encore-registry/encore-registry/executed/kidder-2025/.venv/bin/python
cat > t6.py <<'E'
import sys; sys.path.insert(0,'entries/kidder-2025')
from objspace import *
import pickle
t2 = np.flatnonzero((TIMES >= 50) & (TIMES <= 450) & (TIMES % np.where(TIMES <= 250, 10, 20) == (TIMES > 250) * 10)); print(TIMES[t2],len(t2))
R=pickle.load(open('res_sub.pkl','rb')); r=R[0]
for k in ('acc','tg','sl','cross','rdm'): print(k,{q:v.shape for q,v in list(r[k].items())[:9]})
n=neighborhoods(); print([sum(set(a)!=set(b) for a,b in zip(n['layout'],n[k])) for k in ('tie','cap')])
print({q:round(float(np.nanmax(v.mean(0))),3) for q,v in r['sl'].items()})
E
$PY t6.py
sed -i 's/subs if len(sys.argv)<2 else subs\[:int(sys.argv\[1\])\]/subs[4:]/; s/.res.pkl. if len(sys.argv)<2 else .res_sub.pkl./"res_rest.pkl"/' cache.py; grep -n "subs\[4\|res_rest" cache.py
```

```
[ 50  60  70  80  90 100 110 120 130 140 150 160 170 180 190 200 210 220
 230 240 250 270 290 310 330 350 370 390 410 430 450] 31
acc {('noref', 'aspect', 'intact'): (181,), ('noref', 'category', 'intact'): (181,), ('noref', 'animacy', 'intact'): (181,), ('noref', 'aspect', 'silhouette'): (181,), ('noref', 'category', 'silhouette'): (181,), ('noref', 'animacy', 'silhouette'): (181,), ('filt', 'aspect', 'intact'): (181,), ('filt', 'category', 'intact'): (181,), ('filt', 'animacy', 'intact'): (181,)}
tg {('noref', 'aspect', 'intact'): (181, 181), ('noref', 'category', 'intact'): (181, 181), ('noref', 'animacy', 'intact'): (181, 181), ('noref', 'aspect', 'silhouette'): (181, 181), ('noref', 'category', 'silhouette'): (181, 181), ('noref', 'animacy', 'silhouette'): (181, 181), ('main', 'aspect', 'intact'): (181, 181), ('main', 'category', 'intact'): (181, 181), ('main', 'animacy', 'intact'): (181, 181)}
sl {('layout', 'aspect', 'intact'): (64, 181), ('tie', 'aspect', 'intact'): (64, 181), ('cap', 'aspect', 'intact'): (64, 181), ('layout', 'category', 'intact'): (64, 181), ('tie', 'category', 'intact'): (64, 181), ('cap', 'category', 'intact'): (64, 181), ('layout', 'animacy', 'intact'): (64, 181), ('tie', 'animacy', 'intact'): (64, 181), ('cap', 'animacy', 'intact'): (64, 181)}
cross {('noref', 'aspect', 'intact'): (181,), ('noref', 'animacy', 'intact'): (181,), ('noref', 'aspect', 'silhouette'): (181,), ('noref', 'animacy', 'silhouette'): (181,), ('main', 'aspect', 'intact'): (181,), ('main', 'animacy', 'intact'): (181,), ('main', 'aspect', 'silhouette'): (181,), ('main', 'animacy', 'silhouette'): (181,)}
rdm {('noref', 'intact'): (181, 1326), ('noref', 'silhouette'): (181, 1326), ('single', 'intact'): (181, 1326), ('averaged', 'intact'): (181, 1326), ('single', 'silhouette'): (181, 1326), ('averaged', 'silhouette'): (181, 1326)}
[14, 33]
{('layout', 'aspect', 'intact'): 0.555, ('tie', 'aspect', 'intact'): 0.555, ('cap', 'aspect', 'intact'): 0.554, ('layout', 'category
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; ( while sleep 10; do free -m | awk 'NR==2{print $3}'; done > mem.log & echo $! > mempid ) ; ~/work/encore-registry/encore-registry/executed/kidder-2025/.venv/bin/python cache.py; kill $(cat mempid); sort -n mem.log | tail -1; date -u
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/build1.py",
 "content": "\"\"\"Code cells of the revision: replaces or inserts cells of the round-0 notebook by index.\"\"\"\nR = {}      # index -> new source\nA = {}      # index -> list of (type, tags, source) to insert after it\n\nR[6] = '''import itertools\nSUBS = [r[\"sub\"] for r in RES]; N = len(SUBS)\nstack = lambda k, *key: np.stack([r[k][key] for r in RES])\nACC = {(v, d, ty): stack(\"acc\", v, d, ty) for v in (\"main\", \"noref\", \"filt\") for d in DIMS for ty in TYPES}\nCROSS_ = {v: {(d, ty): stack(\"cross\", v, d, ty) for d in (\"aspect\", \"animacy\") for ty in TYPES} for v in (\"main\", \"noref\")}\nTG_ = {v: {(d, ty): stack(\"tg\", v, d, ty) for d in DIMS for ty in TYPES} for v in (\"main\", \"noref\")}      # participant, training, testing\nCOMBOS = list(itertools.product((\"T1\", \"T2\"), (\"R1\", \"R2\")))\ndef course(d, ty, v=\"main\", who=slice(None)):\n    return bayes(ACC[v, d, ty][who], CHANCE[d])\ndef difference(d, v=\"main\", who=slice(None)):\n    return bayes(ACC[v, d, \"intact\"][who] - ACC[v, d, \"silhouette\"][who])\ndef pct(x): return round(100 * float(x), 1)\ndef quiet(*a, **k): pass\nOUT = {}'''\n\nIMG = ('code', ['sanity'], '''lab_ = {0: \"median\", 1: \"stubby\", 2: \"spiky\"}; cn = (\"body\", \"face\", \"manmade\", \"natural\")\nT_ = pd.DataFrame(dict(name=stim.name, category=[cn[c] for c in stim.category], label=stim.aspect.map(lab_), P2_4piA=k.round(2)))\nfor c in cn:\n    t = T_[T_.category == c].sort_values(\"P2_4piA\"); print(c + \":\", \", \".join(f\"{n} {v:.2f} ({l})\" for n, v, l in zip(t.name, t.P2_4piA, t.label)))\n    g = t.groupby(\"label\").P2_4piA; print(\"   highest stubby\", g.max()[\"stubby\"], \"| median image\", g.max()[\"median\"], \"| lowest spiky\", g.min()[\"spiky\"], \"| in the order stubby, median, spiky:\", bool(g.max()[\"stubby\"] < g.max()[\"median\"] < g.min()[\"spiky\"]))''')\nA[3] = [IMG]\n\nR[7] = '''from concurrent.futures import ThreadPoolExecutor\ncellof = {\"aspect\": (\"res_cell_asp\", \"asprat\"), \"category\": (\"res_cell_cat\", \"cat\"), \"animacy\": (\"res_cell_anim\", \"anim\")}; JOBS = [(d, ty) for d in DIMS for ty in TYPES]\nonly = lambda m: [v for k, v in m.items() if k[0] != \"_\"][0]\nwith ThreadPoolExecutor(3) as ex:\n    dec = list(ex.map(lambda s: read_mat(files, f\"derivatives/decoding/{s}_res_decoding_short.mat\"), SUBS))\n    tgd = dict(zip(JOBS, ex.map(lambda q: np.stack([np.asarray(x, float) for x in only(read_mat(files, f\"derivatives/tempgen/all_p=20_{'orig' if q[1] == 'intact' else 'bin'}_{cellof[q[0]][1]}.mat\"))]), JOBS)))\nAA, BB = np.meshgrid(TIMES, TIMES, indexing=\"ij\"); off_ = (AA > 0) & (BB > 0) & (AA != BB)\nfor d, ty in JOBS:\n    D_ = np.stack([np.asarray(x[cellof[d][0]][TYPES.index(ty)].samples, float) for x in dec]); r = [np.corrcoef(a, b)[0, 1] for a, b in zip(D_, ACC[\"main\", d, ty])]\n    mD = bayes(D_, CHANCE[d]); print(f\"{d:9s}{ty:11s} end of evidence in the deposited accuracies\", {T + \" \" + R: span(evidence(*mD, T), R, peak_index(mD[0]))[1] for T, R in COMBOS})\n    T_ = TG_[\"main\"][d, ty]; m, b = bayes(tgd[d, ty], CHANCE[d]); m2, b2 = bayes(T_, CHANCE[d])\n    print(f\"{d:9s}{ty:11s} time course: r per participant {min(r):.2f} to {max(r):.2f}, highest mean {100 * D_.mean(0).max():.1f}% deposited, {100 * ACC['main', d, ty].mean(0).max():.1f}% here | temporal generalization: r of the means {np.corrcoef(tgd[d, ty].mean(0).ravel(), T_.mean(0).ravel())[0, 1]:.3f}\")\n    for nm, c in ((\"all off-diagonal cells\", off_), (\"without 680 to 800 ms\", off_ & (AA < 680) & (BB < 680)), (\"without 680 to 800 ms and more than 50 ms off the diagonal\", off_ & (AA < 680) & (BB < 680) & (abs(AA - BB) > 50))):\n        print(f\"      cells with evidence (T1), {nm}: {100 * evidence(m, b, 'T1')[c].mean():.1f}% deposited, {100 * evidence(m2, b2, 'T1')[c].mean():.1f}% here\")'''\n\nA[26] = [('markdown', None, '''### What the deposited files say about Figure 5\n\nThe Methods leave open how Figure 5 was computed: whether trials were averaged, what was done with the median images, whether values were z-scored and what the prior was. The dataset holds the authors' neural dissimilarities, model matrices, betas and Bayes factors for the models without the pixel predictor. The next cell checks each choice for all 20 participants and both stimulus types.'''),\n('code', ['deposited-rsa'], '''PN = \"derivatives/modelrdm/new/\"; ANID = np.asarray(only(read_mat(files, \"derivatives/modelRDMS/animacy.mat\")), float)[TRI]\ndef dep_rdm(s):\n    f = h5py.File(io.BytesIO(_get(files[f\"derivatives/rdm/{s}_RDM_short.mat\"][\"url\"])), \"r\"); return [np.array(f[r]).T[TRI].T for r in np.array(f[\"rdm_store\"]).ravel()]\nwith ThreadPoolExecutor(4) as ex: d_ = list(ex.map(dep_rdm, SUBS))\nRDMD = {ty: np.stack([x[i] for x in d_]).astype(\"f4\") for i, ty in enumerate(TYPES)}; whole = np.ones(1326, bool); t100 = TIMES == 100\ngrid = lambda x, n: np.allclose(x * n, np.round(x * n), atol=1e-4)\nprint(\"values of the deposited aspect ratio matrix:\", dict(zip(*[v.tolist() for v in np.unique(ASPD, return_counts=True)])), \"; pairs with a median image: 198\")\nfor ty, o in zip(TYPES, (\"orig\", \"bin\")):\n    r = [[np.corrcoef(RDMD[ty][s][t100].ravel(), RES[s][\"rdm\"][k, ty][t100].ravel())[0, 1] for s in range(N)] for k in (\"single\", \"averaged\")]\n    print(f\"{ty}: participants whose dissimilarities are multiples of 1/160 (single trials) {sum(grid(x, 160) for x in RDMD[ty])}, of 1/40 (averages of 4 trials) {sum(grid(x, 40) for x in RDMD[ty])} of {N}; r with ours at 100 ms, single {min(r[0]):.2f} to {max(r[0]):.2f}, averaged {min(r[1]):.2f} to {max(r[1]):.2f}\")\n    with ThreadPoolExecutor(4) as ex:\n        b2 = np.stack(list(ex.map(lambda s: np.asarray(only(read_mat(files, f\"{PN}{s}_zscore_aspcat_{o}_linearmods_betas.mat\")), float), SUBS)))\n        b3 = np.stack(list(ex.map(lambda s: np.asarray(only(read_mat(files, f\"{PN}{s}_zscore_{o}_all_linearmods_betas.mat\")), float), SUBS)))\n    print(\"   largest difference of the deposited betas from a joint model, z-scored, all 1326 pairs, medians at 0.5: aspect ratio and category %.1e; aspect ratio, animacy and category %.1e\" % (abs(b2 - fit(RDMD[ty], [ASPD, CATD], whole, True)).max(), abs(b3 - fit(RDMD[ty], [ASPD, ANID, CATD], whole, True)).max()))\n    for k, m in enumerate((\"asp\", \"cat\")):\n        q = [np.asarray(only(read_mat(files, f\"{PN}{p}bf_aspcat_betas_{m}_{o}.mat\")), float).ravel() for p in (\"new_\", \"\")]; mm, g_ = bayes(b2[:, k], 0, null=False); _, h_ = bayes(b2[:, k], 0, null=True); up = mm > 0\n        print(f\"   {m}: new_bf file over the BF of reading g, {np.min(q[0] / g_):.3f} to {np.max(q[0] / g_):.3f}; over that of h, {np.min(q[0] / h_):.2f} to {np.max(q[0] / h_):.2f} | older bf file over h where the beta is positive, median {np.median((q[1] / h_)[up]):.2f}, where negative {np.median((q[1] / h_)[~up]):.2f}\")'''),\n('markdown', None, '''TEXT_DEPRSA''')]\n\nR[60] = '''KINDS = {\"layout\": \"biosemi64 layout, ties to the first in channel order (main)\", \"tie\": \"biosemi64 layout, ties to the last\", \"cap\": \"distances on the cap in three dimensions\"}\nSL_ = {w: {(d, ty): stack(\"sl\", w, d, ty) for d in DIMS for ty in TYPES} for w in KINDS}       # participant, sensor, time\nBINS = [(a, a + 100) for a in range(-50, 750, 100)]\nSLB_ = {w: {q: np.stack([v[:, :, (TIMES >= a) & (TIMES < b)].mean(2) for a, b in BINS], 2) for q, v in SL_[w].items()} for w in KINDS}\nSL, SLB = SL_[\"layout\"], SLB_[\"layout\"]\ni1, i2 = BINS.index((50, 150)), BINS.index((150, 250))\nPOSTERIOR = np.array([c.startswith((\"O\", \"PO\", \"I\")) for c in CH]); names = np.array(CH)\nprint(\"posterior occipital sensors:\", *names[POSTERIOR])\nNB = neighborhoods()\nfor w in (\"tie\", \"cap\"): x = [i for i in range(64) if set(NB[\"layout\"][i]) != set(NB[w][i])]; print(w, \"neighborhoods that differ from the main ones:\", len(x), \"of 64, by\", sorted({4 - len(set(NB[\"layout\"][i]) & set(NB[w][i])) for i in x}), \"sensors\", *names[x])\nSEARCH = {}'''\nR[61] = None  # patched below: positions\nR[63] = '''def posterior(SL, SLB, say):\n    a_, b_, b2_, full = [], [], [], 0\n    for q in SLB:\n        m, bf = bayes(SLB[q], CHANCE[q[0]]); top = np.argsort(-m[:, i1])[:10]; e, e2 = evidence(m, bf, \"T1\"), evidence(m, bf, \"T2\")\n        out = [int((e[:, i] & ~POSTERIOR).sum()) for i in range(len(BINS))]; o2 = [int((e2[:, i] & ~POSTERIOR).sum()) for i in (i1, i2)]\n        a_.append(POSTERIOR[top].sum() > 5); b_.append(out[i2] > out[i1]); b2_.append(o2[1] > o2[0]); full += out[i1] == (~POSTERIOR).sum()\n        rel = [m[~POSTERIOR, i].mean() / m[POSTERIOR, i].mean() for i in (i1, i2)]\n        say(f\"{q[0]:9s}{q[1]:11s} top ten at 50-150 ms: {' '.join(names[top])} ({POSTERIOR[top].sum()} posterior occipital) | other sensors with evidence, bins from -50 ms: {out} (of {(~POSTERIOR).sum()})\")\n        say(f\"          BF > 10: {o2} sensors at 50-150 and 150-250 ms | accuracy above chance outside the posterior set as a share of that inside: {rel[0]:.2f}, then {rel[1]:.2f}\")\n    say(\"(i)\", sum(a_), \"of 6; (ii)\", sum(b_), \"of 6, and\", sum(b2_), \"of 6 with BF > 10; maps in which every other sensor already has evidence at 50-150 ms, so that (ii) cannot hold:\", full)\n    return \"reproduced\" if all(a_) and all(b_) else \"partially_reproduced\" if all(a_) else \"not_reproduced\"\nSEARCH[\"fig2-searchlight-posterior\"] = posterior\nOUT[\"fig2-searchlight-posterior\"] = posterior(SL, SLB, print)\nprint(\"outcome by the criterion:\", OUT[\"fig2-searchlight-posterior\"])'''\nR[66] = '''def lower(SL, SLB, say):\n    r1, r2 = [], []\n    for q in SL:\n        A = ACC[\"main\", *q]; wb = max(A[:, (TIMES >= a) & (TIMES < b)].mean() for a, b in BINS)\n        x = SL[q].mean(0).max(), A.mean(0).max(), SLB[q].mean(0).max(), wb; r1.append(x[0] < x[1]); r2.append(x[2] < x[3])\n        say(f\"{q[0]:9s}{q[1]:11s} (a) per time point {pct(x[0])}% against whole head {pct(x[1])}% | (b) in bins {pct(x[2])}% against {pct(x[3])}%\")\n    say(\"lower in\", sum(r1), \"and\", sum(r2), \"of 6\"); k = max(sum(r1), sum(r2))\n    return \"reproduced\" if k == 6 else \"partially_reproduced\" if k >= 4 else \"not_reproduced\"\nSEARCH[\"fig2-searchlight-lower\"] = lower\nOUT[\"fig2-searchlight-lower\"] = lower(SL, SLB, print)\nprint(\"outcome by the criterion:\", OUT[\"fig2-searchlight-lower\"])'''\nR[69] = '''def modulated(SL, SLB, say):\n    g = {\"a\": {}, \"b\": {}}\n    for d in DIMS:\n        s = -1 if d == \"aspect\" else 1\n        I, S = (SLB[d, ty].mean(0) for ty in TYPES); g[\"a\"][d] = bool(s * (I.max() - S.max()) > 0); g[\"b\"][d] = bool(s * (I[:, i1].mean() - S[:, i1].mean()) > 0)\n        per = SLB[d, \"intact\"][:, :, i1].mean(1) - SLB[d, \"silhouette\"][:, :, i1].mean(1)\n        say(f\"{d:9s} (a) highest: intact {pct(I.max())}%, silhouette {pct(S.max())}% | (b) mean of sensors at 50-150 ms: {100 * I[:, i1].mean():.2f}%, {100 * S[:, i1].mean():.2f}% | direction as claimed (a) {g['a'][d]} (b) {g['b'][d]}; {(s * per > 0).sum()} of {N} participants for (b)\")\n    return \"reproduced\" if any(all(v.values()) for v in g.values()) else \"partially_reproduced\" if any(v[\"aspect\"] and sum(v.values()) >= 2 for v in g.values()) else \"not_reproduced\"\nSEARCH[\"fig2-searchlight-modulated\"] = modulated\nOUT[\"fig2-searchlight-modulated\"] = modulated(SL, SLB, print)\nprint(\"outcome by the criterion:\", OUT[\"fig2-searchlight-modulated\"])'''\nR[72] = '''from scipy.stats import spearmanr\ndef similar(SL, SLB, say):\n    pairs = [(p, q) for p, q in itertools.combinations(SLB, 2) if (p[0] == q[0]) != (p[1] == q[1])]\n    for i, (a, b) in enumerate(BINS):\n        r = [spearmanr(SLB[p].mean(0)[:, i], SLB[q].mean(0)[:, i])[0] for p, q in pairs]\n        say(f\"{a} to {b} ms: Spearman r {min(r):.2f} to {max(r):.2f}, {sum(x > .5 for x in r)} of 9 above 0.5\")\n        if i == i1:\n            c9 = sum(x > .5 for x in r); say(\"   \", {f\"{p[0][:3]} {p[1][:3]} / {q[0][:3]} {q[1][:3]}\": round(float(x), 2) for (p, q), x in zip(pairs, r)})\n    return \"reproduced\" if c9 == 9 else \"partially_reproduced\" if c9 > 4.5 else \"not_reproduced\"\nSEARCH[\"fig2-topography-similar\"] = similar\nOUT[\"fig2-topography-similar\"] = similar(SL, SLB, print)\nprint(\"outcome by the criterion:\", OUT[\"fig2-topography-similar\"])'''\nR[75] = '''lat = np.isin(names, \"P7 P8 P9 P10 PO7 PO8 TP7 TP8\".split()); mid = np.isin(names, \"Oz O1 O2 POz Iz\".split())\ndef lateral(M): return (M[lat].mean(0) - M[mid].mean(0)) / M.mean(0)\ndef shift(SL, SLB, say):\n    L = {d: lateral(SLB[d, \"intact\"].mean(0) - CHANCE[d]) for d in DIMS}\n    for d in DIMS:\n        P = SLB[d, \"intact\"] - CHANCE[d]; dd = P[:, lat].mean(1) - P[:, mid].mean(1); up = (dd[:, i2] > dd[:, i1]).sum()\n        say(f\"{d:9s} lateral minus midline, over the mean of all sensors: 50-150 ms {L[d][i1]:.2f}, 150-250 ms {L[d][i2]:.2f}; before dividing, it rises in {up} of {N} participants\")\n    s_ = [bool(L[d][i2] > L[d][i1] and L[d][i2] > L[\"aspect\"][i2]) for d in (\"animacy\", \"category\")]; say(\"as claimed: animacy, category\", s_)\n    return \"reproduced\" if all(s_) else \"partially_reproduced\" if any(s_) else \"not_reproduced\"\nSEARCH[\"fig2-topography-shift\"] = shift\nOUT[\"fig2-topography-shift\"] = shift(SL, SLB, print)\nprint(\"outcome by the criterion:\", OUT[\"fig2-topography-shift\"])'''\nA[76] = [('markdown', None, '### Variant: other ways of choosing the four sensors'),\n('code', ['variant-neighborhoods'], '''print(pd.DataFrame({w: {k: f(SL_[w], SLB_[w], quiet) for k, f in SEARCH.items()} for w in KINDS}).to_string())\nfor w in (\"tie\", \"cap\"):\n    print(f\"\\\\n{w}: {KINDS[w]}\"); posterior(SL_[w], SLB_[w], print); shift(SL_[w], SLB_[w], print)\n    print(\"largest difference of a group mean from the main neighborhoods, 100 ms bins, % points:\", max(round(100 * float(abs(SLB_[w][q].mean(0) - SLB[q].mean(0)).max()), 2) for q in SLB))'''),\n('markdown', None, 'TEXT_NBH')]\n\nR[79] = '''CROSS = CROSS_[\"main\"]; XCF = lambda C: {q: bayes(v, .5) for q, v in C.items()}; XC = XCF(CROSS); CROSSF = {}\ndef generalizes(C, say):\n    k = 0; X = XCF(C)\n    for q, (m, b) in X.items():\n        p = peak_index(m); g_ = evidence(m, b, \"T1\")[p] and evidence(m, b, \"T2\")[p]; k += g_\n        say(f\"{q[0]:9s}{q[1]:11s} highest {pct(m[p] + .5)}% at {TIMES[p]} ms, BF {b[p]:.3g}, {(C[q][:, p] > .5).sum()} of {N} participants above chance\")\n    return \"reproduced\" if k == 4 else \"partially_reproduced\" if k >= 2 else \"not_reproduced\"\nCROSSF[\"fig3-cross-decoding-generalizes\"] = generalizes\nOUT[\"fig3-cross-decoding-generalizes\"] = generalizes(CROSS, print)\nprint(\"outcome by the criterion:\", OUT[\"fig3-cross-decoding-generalizes\"])'''\nR[83] = '''def cross_modulated(C, say):\n    g_ = []; X = XCF(C)\n    for d, s in ((\"aspect\", -1), (\"animacy\", 1)):\n        m, b = bayes(C[d, \"intact\"] - C[d, \"silhouette\"]); pk = [X[d, ty][0].max() for ty in TYPES]\n        e = [TIMES[evidence(m, b, T, s) & POST] for T in THR]; g_.append(s * (pk[0] - pk[1]) > 0 and all(len(x) for x in e))\n        say(f\"{d:9s} peaks intact {pct(pk[0] + .5)}%, silhouette {pct(pk[1] + .5)}%; time points with evidence in the stated direction T1 {len(e[0])}, T2 {len(e[1])} (T2 from {e[1].min() if len(e[1]) else None} ms)\")\n    return \"reproduced\" if all(g_) else \"partially_reproduced\" if any(g_) else \"not_reproduced\"\nCROSSF[\"fig3-cross-decoding-modulated\"] = cross_modulated\nOUT[\"fig3-cross-decoding-modulated\"] = cross_modulated(CROSS, print)\nprint(\"outcome by the criterion:\", OUT[\"fig3-cross-decoding-modulated\"])'''\nR[86] = '''def aspect_peak(C, say):\n    t_ = [int(TIMES[peak_index(XCF(C)[\"aspect\", ty][0])]) for ty in TYPES]; say(\"aspect ratio cross-decoding peaks\", dict(zip(TYPES, t_)))\n    return \"reproduced\" if all(near(t, 95, 9.5) for t in t_) else \"partially_reproduced\" if any(near(t, 95, 9.5) for t in t_) else \"not_reproduced\"\nCROSSF[\"fig3a-aspect-peak\"] = aspect_peak\nOUT[\"fig3a-aspect-peak\"] = aspect_peak(CROSS, print)\nprint(\"outcome by the criterion:\", OUT[\"fig3a-aspect-peak\"])'''\nR[89] = '''def animacy_intact(C, say):\n    m, b = XCF(C)[\"animacy\", \"intact\"]; r_ = []\n    for P, (lo, hi) in {\"P1\": (0, 800), \"P2\": (50, 150)}.items():\n        p = int(TIMES[peak_index(m, lo, hi)])\n        for T, R in COMBOS:\n            e = span(evidence(m, b, T), R, peak_index(m))[1]; r_.append(near(p, 115, 11.5) + near(e, 540, 54)); say(P, T, R, \"peak\", p, \"end\", e, \"values within tolerance\", r_[-1])\n    return \"reproduced\" if 2 in r_ else \"partially_reproduced\" if 1 in r_ else \"not_reproduced\"\nCROSSF[\"fig3b-animacy-intact-time-course\"] = animacy_intact\nOUT[\"fig3b-animacy-intact-time-course\"] = animacy_intact(CROSS, print)\nprint(\"outcome by the criterion:\", OUT[\"fig3b-animacy-intact-time-course\"])'''\nR[92] = '''def animacy_silhouette(C, say):\n    m, b = XCF(C)[\"animacy\", \"silhouette\"]; p = int(TIMES[peak_index(m)]); r_ = []\n    for T, R in COMBOS:\n        e = evidence(m, b, T); s = span(e, R, peak_index(m))[0]; full = bool(s is not None and e[(TIMES >= s) & (TIMES <= 200)].all())\n        r_.append(near(s, 60, 6) and near(p, 215, 21.5) and p > 200 and full); say(T, R, \"start\", s, \"peak\", p, \"evidence at every point from the start to 200 ms\", full, \"| points without it\", TIMES[~e & (TIMES >= 60) & (TIMES <= 200)])\n    say(\"highest between 50 and 150 ms\", pct(m[peak_index(m, 50, 150)] + .5), \"% at\", TIMES[peak_index(m, 50, 150)], \"; at the peak\", pct(m.max() + .5), \"%\")\n    return \"reproduced\" if any(r_) else \"partially_reproduced\" if near(p, 215, 21.5) and p > 200 else \"not_reproduced\"\nCROSSF[\"fig3b-animacy-silhouette-time-course\"] = animacy_silhouette\nOUT[\"fig3b-animacy-silhouette-time-course\"] = animacy_silhouette(CROSS, print)\nprint(\"outcome by the criterion:\", OUT[\"fig3b-animacy-silhouette-time-course\"])'''\n\nR[95] = '''TG = TG_[\"main\"]; GF = lambda X: {q: bayes(v, CHANCE[q[0]]) for q, v in X.items()}\nG = GF(TG); GEN = {}\nA, B = np.meshgrid(TIMES, TIMES, indexing=\"ij\"); both = (A > 0) & (B > 0); OFF = both & (A != B); near50 = abs(A - B) <= 50\ndef share(q, cells, T=\"T1\", sign=1, G=G): return round(float(100 * evidence(*G[q], T, sign)[cells].mean()), 1)\nfor T in THR:\n    print(T, \"share (%) of off-diagonal cells above chance\", {f\"{d} {ty}\": share((d, ty), OFF, T) for d, ty in G}, \"| more than 50 ms off\", {f\"{d[:3]} {ty[:3]}\": share((d, ty), OFF & ~near50, T) for d, ty in G})\nprint(\"before 0 ms (both times), T1\", {f\"{d[:3]} {ty[:3]}\": share((d, ty), (A < 0) & (B < 0) & (A != B)) for d, ty in G})'''\nR[98] = '''def transient(TG, G, say):\n    for T, thr in ((\"T1\", 1), (\"T2\", 10)):\n        s = {d: share((d, \"intact\"), OFF, thr, G=G) for d in DIMS}; l = [share((\"aspect\", \"intact\"), c, thr, G=G) for c in ((A > 500) & (B > 500), both & ((A > 500) | (B > 500)))]\n        say(T, \"off-diagonal share\", s, \"| both times after 500 ms\", l[0], \"| either\", l[1], \"| off-diagonal share more than 50 ms from the diagonal\", {d: share((d, \"intact\"), OFF & ~near50, thr, G=G) for d in DIMS})\n        if T == \"T1\": c1 = s[\"aspect\"] < min(s[\"animacy\"], s[\"category\"]) and s[\"aspect\"] < 10; c2 = l[0] < 5\n    say(\"(i)\", c1, \"(ii)\", c2)\n    return \"reproduced\" if c1 and c2 else \"partially_reproduced\" if c1 else \"not_reproduced\"\nGEN[\"fig4a-aspect-intact-transient\"] = transient\nOUT[\"fig4a-aspect-intact-transient\"] = transient(TG, G, print)\nm, b = bayes(tgd[\"aspect\", \"intact\"], .5); print(f\"the authors' deposited accuracies, same measure: {100 * evidence(m, b, 'T1')[OFF].mean():.1f}%, more than 50 ms from the diagonal {100 * evidence(m, b, 'T1')[OFF & ~near50].mean():.1f}%, both times after 500 ms {100 * evidence(m, b, 'T1')[(A > 500) & (B > 500)].mean():.1f}%\")\nprint(\"outcome by the criterion:\", OUT[\"fig4a-aspect-intact-transient\"])'''\nR[101] = '''def later_half(e, orient):\n    \"\"\"First time after 0 ms from which at least half of the later times up to 200 ms have evidence.\"\"\"\n    for i in np.flatnonzero((TIMES > 0) & (TIMES < 200)):\n        j = (TIMES > TIMES[i]) & (TIMES <= 200)\n        v = {\"c\": e[i, j], \"d\": e[j, i], \"e\": np.r_[e[i, j], e[j, i]]}[orient]\n        if v.mean() >= .5: return int(TIMES[i])\nearly = (TIMES >= 86) & (TIMES <= 185); lat_ = (TIMES >= 200); q4 = (\"aspect\", \"silhouette\")\ndef stable(TG, G, say, up=1):\n    r_ = []; V = {\"c\": TG[q4][:, early].mean(1), \"d\": TG[q4][:, :, early].mean(2)}; V[\"e\"] = (V[\"c\"] + V[\"d\"]) / 2\n    for T in THR:\n        e = evidence(*G[q4], T); a = {\"c\": np.triu(e, 1), \"d\": np.tril(e, -1), \"e\": e}\n        for w in \"cde\":\n            i, j = np.where(a[w] & OFF); sa = int(np.minimum(TIMES[i], TIMES[j]).min()); sb = later_half(e, w)\n            m_, b_ = bayes(V[w], .5); x = evidence(m_, up * b_, T); last = int(TIMES[x & lat_].max()) if (x & lat_).any() else None; fr = x[lat_].mean()\n            r_.append((any(near(s, 86, 8.6) for s in (sa, sb)) and near(last, 800, 80) and fr >= .5, last is not None))\n            say(T, w, \"start (a)\", sa, \"(b)\", sb, \"| latest time\", last, f\"| evidence at {100 * fr:.0f}% of times from 200 to 800 ms, mean accuracy there {100 * V[w][:, lat_].mean():.2f}% |\", bool(r_[-1][0]))\n    return \"reproduced\" if any(a for a, _ in r_) else \"partially_reproduced\" if any(b for _, b in r_) else \"not_reproduced\"\nGEN[\"fig4b-aspect-silhouette-stable\"] = stable\nOUT[\"fig4b-aspect-silhouette-stable\"] = stable(TG, G, print)\nprint(\"outcome by the criterion:\", OUT[\"fig4b-aspect-silhouette-stable\"])'''\nR[104] = '''def four(d, G, say):\n    best = 0\n    for T in THR:\n        e = evidence(*G[d, \"intact\"], T); i, j = np.where(e & OFF)\n        st = {\"a\": int(np.minimum(TIMES[i], TIMES[j]).min()), **{\"b\" + w: later_half(e, w) for w in \"cde\"}, \"c\": int(TIMES[np.diag(e) & POST].min())}\n        blk = lambda lo, hi: (A >= lo) & (A <= hi) & (B >= lo) & (B <= hi) & (A != B)\n        p = [100 * e[blk(180, 235)].mean(), 100 * e[blk(500, 750)].mean(), 100 * e[blk(200, 550) & ~near50].mean()]\n        ok = [any(near(s, 90, 9) for s in st.values()), bool(p[0] >= 50), bool(p[1] > 5), bool(p[2] > 5)]; best = max(best, sum(ok))\n        say(d, T, \"start\", st, \"| 180-235 ms block %.0f%%, 500-750 ms block %.1f%%, 200-550 ms far from the diagonal %.1f%%\" % tuple(p), \"| parts\", ok)\n    return best\ndef animacy_four(TG, G, say):\n    n4 = four(\"animacy\", G, say); return \"reproduced\" if n4 == 4 else \"partially_reproduced\" if n4 >= 2 else \"not_reproduced\"\nGEN[\"fig4a-animacy-intact-generalizes\"] = animacy_four\nOUT[\"fig4a-animacy-intact-generalizes\"] = animacy_four(TG, G, print)\nprint(\"outcome by the criterion:\", OUT[\"fig4a-animacy-intact-generalizes\"])'''\nR[107] = '''def category_four(TG, G, say):\n    n4 = four(\"category\", G, say); rho = spearmanr(G[\"category\", \"intact\"][0][both], G[\"animacy\", \"intact\"][0][both])[0]; say(\"Spearman r of the two mean matrices\", round(float(rho), 3))\n    return \"reproduced\" if n4 == 4 and rho > .5 else \"partially_reproduced\" if n4 >= 2 and rho > .5 else \"not_reproduced\"\nGEN[\"fig4a-category-intact-generalizes\"] = category_four\nOUT[\"fig4a-category-intact-generalizes\"] = category_four(TG, G, print)\nprint(\"outcome by the criterion:\", OUT[\"fig4a-category-intact-generalizes\"])'''\nR[110] = '''exc = ((A >= 680) | (B >= 680))\ndef little(TG, G, say):\n    for T, thr in ((\"T1\", 1), (\"T2\", 10)):\n        s = {d: share((d, \"silhouette\"), OFF & ~exc, thr, G=G) for d in DIMS}; say(T, \"share outside 680-800 ms\", s, \"| within it\", {d: share((d, \"silhouette\"), OFF & exc, thr, G=G) for d in DIMS}, \"| outside it and more than 50 ms off the diagonal\", {d: share((d, \"silhouette\"), OFF & ~exc & ~near50, thr, G=G) for d in DIMS})\n        if T == \"T1\": g_ = {d: s[d] < 10 and s[d] < s[\"aspect\"] for d in (\"animacy\", \"category\")}\n    return \"reproduced\" if all(g_.values()) else \"partially_reproduced\" if g_[\"category\"] else \"not_reproduced\"\nGEN[\"fig4b-animacy-category-silhouette-little\"] = little\nOUT[\"fig4b-animacy-category-silhouette-little\"] = little(TG, G, print)\ndep = {d: evidence(*bayes(tgd[d, \"silhouette\"], CHANCE[d]), \"T1\") for d in DIMS}; print(\"the authors' deposited accuracies, T1: outside 680-800 ms\", {d: pct(e[OFF & ~exc].mean()) for d, e in dep.items()}, \"| within it\", {d: pct(e[OFF & exc].mean()) for d, e in dep.items()}, \"| outside it and more than 50 ms off the diagonal\", {d: pct(e[OFF & ~exc & ~near50].mean()) for d, e in dep.items()})\nprint(\"outcome by the criterion:\", OUT[\"fig4b-animacy-category-silhouette-little\"])'''\nR[113] = '''def reverses(TG, G, say):\n    h = []\n    for T in THR:\n        S = {ty: {d: share((d, ty), OFF, T, G=G) for d in DIMS} for ty in TYPES}; h.append((min(S[\"intact\"], key=S[\"intact\"].get) == \"aspect\", max(S[\"silhouette\"], key=S[\"silhouette\"].get) == \"aspect\"))\n        say(T, S, h[-1])\n    say(\"mean accuracy above chance over off-diagonal cells, % points\", {f\"{d} {ty}\": round(100 * float(G[d, ty][0][OFF].mean()), 2) for d, ty in G})\n    c = [all(x[i] for x in h) for i in (0, 1)]\n    return \"reproduced\" if all(c) else \"partially_reproduced\" if any(c) else \"not_reproduced\"\nGEN[\"fig4-stability-reverses\"] = reverses\nOUT[\"fig4-stability-reverses\"] = reverses(TG, G, print)\nprint(\"outcome by the criterion:\", OUT[\"fig4-stability-reverses\"])'''\nR[116] = '''pre = (A < 0) & (B < 0)\ndef differs(TG, G, say):\n    g_ = []\n    for d in DIMS:\n        m, b = bayes(TG[d, \"intact\"] - TG[d, \"silhouette\"]); r = [(100 * (b[both] > THR[T]).mean(), 100 * (b[pre] > THR[T]).mean()) for T in THR]; g_.append(all(x > y for x, y in r))\n        say(f\"{d:9s} T1 {r[0][0]:.1f}% of cells after 0 ms against {r[0][1]:.1f}% before; T2 {r[1][0]:.1f}% against {r[1][1]:.1f}%; of the T1 cells intact is higher in {100 * (m[both & (b > 1)] > 0).mean():.0f}%; largest BF {b[both].max():.3g}\")\n    return \"reproduced\" if all(g_) else \"partially_reproduced\" if any(g_) else \"not_reproduced\"\nGEN[\"fig4c-generalization-differs\"] = differs\nOUT[\"fig4c-generalization-differs\"] = differs(TG, G, print)\nprint(\"outcome by the criterion:\", OUT[\"fig4c-generalization-differs\"])'''\nR[119] = '''def below(TG, G, say, windows={\"a\": (150, 250), \"b\": (200, 300)}):\n    r_ = []\n    for T in THR:\n        for W, (lo, hi) in windows.items():\n            ins = both & (((A >= lo) & (A <= hi)) | ((B >= lo) & (B <= hi))); t = {}\n            for q in G:\n                e = evidence(*G[q], T, -1); m = np.where(both, G[q][0], 9); i, j = np.unravel_index(m.argmin(), m.shape)\n                t[q] = bool(e[both].any() and ins[i, j] and e[ins].mean() > e[both & ~ins].mean())\n                say(T, W, f\"({lo}-{hi} ms) {q[0]:9s}{q[1]:11s} below chance {100 * e[ins].mean():.1f}% inside, {100 * e[both & ~ins].mean():.1f}% outside; lowest {pct(m[i, j] + CHANCE[q[0]])}% at training {TIMES[i]}, testing {TIMES[j]} ms\", t[q])\n            r_ += [sum(all(t[d, ty] for ty in TYPES) for d in DIMS), sum(any(t[d, ty] for ty in TYPES) for d in DIMS)]\n    say(\"dimensions as claimed, by threshold and window (each type, either type)\", r_)\n    return \"reproduced\" if max(r_) == 3 else \"partially_reproduced\" if max(r_) else \"not_reproduced\"\nGEN[\"fig4-below-chance-at-offset\"] = below\nOUT[\"fig4-below-chance-at-offset\"] = below(TG, G, print)\nprint(\"outcome by the criterion:\", OUT[\"fig4-below-chance-at-offset\"])\nprint(\"\\\\nVariant, windows around the measured end of the image at 100 ms; decides nothing\")\nprint(\"the criterion with these windows would give:\", below(TG, G, print, {\"50 to 150\": (50, 150), \"100 to 200\": (100, 200)}))'''\nA[120] = [('markdown', None, '### Variant: one-sided Bayes factors, as deposited'),\n('code', ['variant-one-sided'], '''ONE = {q: (m, np.where(m > 0, 2 * b, 0.)) for q, (m, b) in G.items()}       # the deposited ones: twice the two-sided value above chance, near zero below\nprint(pd.DataFrame({\"two-sided (Methods)\": {k: OUT[k] for k in GEN}, \"one-sided (deposited)\": {k: (f(TG, ONE, quiet, up=2) if k == \"fig4b-aspect-silhouette-stable\" else f(TG, ONE, quiet)) for k, f in GEN.items() if k != \"fig4c-generalization-differs\"}}).to_string())\nprint(\"fig4c compares two conditions and has no one-sided form. One-sided factors cannot show accuracy below chance, so fig4-below-chance-at-offset has nothing to count.\")\ntransient(TG, ONE, print); little(TG, ONE, print); four(\"animacy\", ONE, print); stable(TG, ONE, print, up=2);'''),\n('markdown', None, 'TEXT_ONESIDED')]\n\nR[122] = '''RDM = {(k, ty): stack(\"rdm\", k, ty) for k in (\"single\", \"averaged\") for ty in TYPES}\nMOD = dict(models(stim, images), aspect05=ASPD); M3 = (\"aspect\", \"category\", \"pixel\")\nprint(\"pairs\", len(MOD[\"aspect\"]), \"| pairs with a median image\", int(MOD[\"median\"].sum()))\nprint(\"correlation of the model matrices\", {f\"{a} {b}\": round(float(np.corrcoef(MOD[a] if a != \"pixel\" else MOD[\"pixel\"][\"intact\", \"f\"], MOD[b] if b != \"pixel\" else MOD[\"pixel\"][\"intact\", \"f\"])[0, 1]), 3) for a, b in itertools.combinations((\"aspect\", \"category\", \"animacy\", \"pixel\"), 2)})\nmk = (images < 255).reshape(52, -1); uni = np.array([(mk[p] | mk[q]).mean() for p, q in zip(*TRI)])\nprint(\"intact pixel model (e): correlation with mask overlap (f)\", round(float(np.corrcoef(MOD[\"pixel\"][\"intact\", \"e\"], MOD[\"pixel\"][\"intact\", \"f\"])[0, 1]), 3), \"| with the share of the picture that either object covers\", round(float(np.corrcoef(MOD[\"pixel\"][\"intact\", \"e\"], uni)[0, 1]), 3), \"| silhouettes, (e) with (f)\", round(float(np.corrcoef(MOD[\"pixel\"][\"silhouette\", \"e\"], MOD[\"pixel\"][\"silhouette\", \"f\"])[0, 1]), 3))\nP0 = np.flatnonzero(TIMES >= 0); PRE0 = np.flatnonzero((TIMES < 0) & (TIMES % 25 == 0))       # the time points computed\nfor q, v in RDM.items():\n    x = v[:, P0].mean((0, 2)); print(q, \"mean pairwise accuracy: before 0 ms\", pct(v[:, PRE0].mean()), \"% | highest\", pct(x.max()), \"% at\", TIMES[P0][x.argmax()], \"ms\")\ndef betas(r, ty, extra=(), drop=(), mod=None, rdm=None):\n    \"\"\"r: neural (i, j), median images (a, b, or m for the deposited 0.5), scaling (c, d), Jaccard (e, f). rdm: other dissimilarities.\"\"\"\n    mod = mod or MOD; ne, md, sc, ja = r; names_ = [x for x in M3 if x not in drop] + list(extra)\n    X = [mod[\"pixel\"][ty, ja] if x == \"pixel\" else mod[\"aspect05\"] if (x, md) == (\"aspect\", \"m\") else mod[x] for x in names_]\n    keep = ~mod[\"median\"] if md == \"b\" else np.ones(len(mod[\"aspect\"]), bool); Y = rdm[ty] if rdm else RDM[\"single\" if ne == \"i\" else \"averaged\", ty]\n    b = np.full((N, len(names_), NT), np.nan); b[:, :, P0] = fit(Y[:, P0], X, keep, sc == \"d\")\n    return dict(zip(names_, b.swapaxes(0, 1)))\ndef summary(bt, null):\n    \"\"\"mean betas and Bayes factors per model.\"\"\"\n    s = {}\n    for k, x in bt.items():\n        m, b = np.full(NT, np.nan), np.full(NT, 0.); m[P0], b[P0] = bayes(x[:, P0], 0, null=null); s[k] = m, b\n    return s\ndef model_run(reads, hs, mod=None, rdm=None):\n    \"\"\"the linear model under a list of readings: betas B, summaries S, and the readings\"\"\"\n    B = {(r, ty): betas(r, ty, mod=mod, rdm=rdm) for r in reads for ty in TYPES}\n    return dict(B=B, S={(r, h, ty): summary(B[r, ty], h == \"h\") for r in reads for h in hs for ty in TYPES}, reads=reads, hs=hs, full=[(r, h, T) for r in reads for h in hs for T in THR], mod=mod, rdm=rdm)\nREAD = list(itertools.product(\"ij\", \"ab\", \"cd\", \"ef\")); ALL = model_run(READ, \"gh\")                       # every reading the criterion lists\nSUPR = [(\"i\", md, \"d\", ja) for md in \"am\" for ja in \"ef\"]; SUP = model_run(SUPR, \"g\")                   # those the deposited files support\ndef uniq(s, k, T): return np.nan_to_num(s[k][0], nan=-1) * (s[k][1] > THR[T]) > 0\ndef bestm(s, k, T): return uniq(s, k, T) & (s[k][0] >= np.nanmax([np.nan_to_num(v[0], nan=-9) for v in s.values()], 0))\ndef pk(s, k): return peak_index(np.nan_to_num(s[k][0], nan=-9))\nlab = lambda r, h, T, R=\"\": \"\".join(r) + h + \" \" + T + (\" \" + R if R else \"\")\nnone0 = lambda z: -1 if z is None else z\ndef tell(title, rows, say):\n    \"\"\"rows: (label, values, ok flags). Says how many readings meet each part, and the closest; a short list in full.\"\"\"\n    f = np.array([x[2] for x in rows], int); b_ = max(rows, key=lambda x: sum(x[2]))\n    say(f\"{title}: {len(rows)} readings; each part holds in {f.sum(0).tolist()}; all in {int(f.all(1).sum())}; closest {b_[0]} {b_[1]}\")\n    if len(rows) <= 16:\n        for x in rows: say(\"     \", x[0], x[1], [bool(v) for v in x[2]])\n    else: say(\"   readings that meet every part:\", [x[0] for x in rows if all(x[2])][:20])\nFIG5 = {}\ndef settle(cid, fn):\n    FIG5[cid] = fn; print(\"EVERY READING THE CRITERION LISTS\"); a = fn(ALL, print)\n    print(\"\\\\nREADINGS THE DEPOSITED FILES SUPPORT (single trials, all pairs, z-scored, prior g)\"); OUT[cid] = fn(SUP, print)\n    print(f\"\\\\noutcome by the criterion: {OUT[cid]} over the supported readings; {a} if any listed reading may count\")\nfor ja in \"ef\":\n    for ty in TYPES:\n        s = SUP[\"S\"][(\"i\", \"a\", \"d\", ja), \"g\", ty]; print(ty, f\"reading iad{ja}g: mean beta (BF) at 95, 125, 150, 200, 215, 300 ms\")\n        for k in M3: print(\"   \", f\"{k:9s}\", \" \".join(f\"{s[k][0][TIMES == t][0]:+.3f} ({s[k][1][TIMES == t][0]:.2g})\" for t in (95, 125, 150, 200, 215, 300)))'''\nR[123] = '''fig, ax = plt.subplots(2, 2, figsize=(10, 5.4), sharey=True, sharex=True, layout=\"constrained\")\nfor i, ja in enumerate(\"ef\"):\n    for j, ty in enumerate(TYPES):\n        for k in M3:\n            x = SUP[\"B\"][(\"i\", \"a\", \"d\", ja), ty][k][:, P0]; m, se = x.mean(0), x.std(0, ddof=1) / N ** .5; ax[i, j].fill_between(TIMES[P0], m - se, m + se, color=MCOL[k], alpha=.2, lw=0); ax[i, j].plot(TIMES[P0], m, color=MCOL[k], lw=2, label=k); print(f\"iad{ja}\", ty, k, \"mean beta\", m.min().round(3), \"to\", m.max().round(3))\n        ax[i, j].axhline(0, color=\"#999999\", lw=.8); ax[i, j].set(title=f\"{ty}, reading iad{ja}\", xlabel=\"time after onset (ms)\" if i else \"\", ylabel=\"beta\" if j == 0 else \"\")\nax[0, 0].legend(frameon=False); plt.show()'''\nR[125] = '''def first_best(s, T, least=1):\n    \"\"\"(model, start) of the earliest run of at least `least` time points at which a model is the best\"\"\"\n    c = [(int(TIMES[a]), k) for k in M3 for a, b in runs(bestm(s, k, T) & POST) if b - a + 1 >= least]; return min(c)[::-1] if c else (None, None)\ndef aspect_first(M, say):\n    rows = []; f = []\n    for r, h, T in M[\"full\"]:\n        for R in (\"R1\", \"R2\"):\n            v = {}; fl = []; o = []\n            for ty in TYPES:\n                s = M[\"S\"][r, h, ty]; p = pk(s, \"aspect\"); st = span(bestm(s, \"aspect\", T), R, p)[0]; v[ty] = (st, int(TIMES[p])); fl += [near(st, 70, 7), near(int(TIMES[p]), 95, 9.5)]\n                o1 = {k: span(bestm(s, k, T), R, pk(s, k))[0] for k in M3}; o.append((o1[\"aspect\"] or 999) < min(o1[\"category\"] or 999, o1[\"pixel\"] or 999))\n            rows.append((lab(r, h, T, R), v, fl)); f.append(all(o))\n    tell(\"start 70, peak 95 (intact), start 70, peak 95 (silhouette)\", rows, say); say(\"aspect ratio is the first best model in both types in\", sum(f), \"of\", len(f))\n    say(\"peaks\", sorted({x[1][ty][1] for x in rows for ty in TYPES}))\n    for ty in TYPES:\n        for least in (1, 3):\n            fb = [(lab(r, h, T), *first_best(M[\"S\"][r, h, ty], T, least)) for r, h, T in M[\"full\"]]\n            say(f\"   {ty}: first best model\" + (\" over at least 3 points in a row\" if least > 1 else \"\"), {k: f\"{sum(x[1] == k for x in fb)} readings, from {sorted({x[2] for x in fb if x[1] == k})}\" for k in M3 if any(x[1] == k for x in fb)})\n            if len(fb) <= 8: say(\"        \", [f\"{a} {b} {c}\" for a, b, c in fb])\n    return \"reproduced\" if any(all(x[2]) for x in rows) else \"partially_reproduced\" if any(f) else \"not_reproduced\"\nsettle(\"fig5-aspect-first\", aspect_first)'''\nR[128] = '''def category_best(M, say):\n    rows = []; half = {}; w_ = (TIMES >= 110) & (TIMES <= 425)\n    for r, h, T in M[\"full\"]:\n        m = bestm(M[\"S\"][r, h, \"intact\"], \"category\", T); half[lab(r, h, T)] = round(100 * float(m[w_].mean()))\n        for R in (\"R1\", \"R2\"):\n            e = span(m, R, period=(110, 425)); rows.append((lab(r, h, T, R), e, [near(e[0], 110, 11), near(e[1], 425, 42.5)]))\n    tell(\"start 110, end 425\", rows, say); v = list(half.values()); say(f\"category is best at {min(v)} to {max(v)}% of the time points from 110 to 425 ms, at more than half in {sum(x > 50 for x in v)} of {len(v)} readings\", half if len(v) <= 8 else \"\")\n    if len(v) <= 8:\n        for r, h, T in M[\"full\"]: say(\"     \", lab(r, h, T), \"periods of two or more points at which category is best\", [(int(TIMES[a]), int(TIMES[b])) for a, b in runs(bestm(M[\"S\"][r, h, \"intact\"], \"category\", T) & POST) if b > a])\n    return \"reproduced\" if any(all(x[2]) for x in rows) else \"partially_reproduced\" if max(v) > 50 else \"not_reproduced\"\nsettle(\"fig5a-category-best-intact\", category_best)'''\nR[131] = '''def aspect_unique(M, say):\n    rows = []; w_ = (TIMES >= 70) & (TIMES <= 220)\n    for r, h, T in M[\"full\"]:\n        m = uniq(M[\"S\"][r, h, \"intact\"], \"aspect\", T)\n        for R in (\"R1\", \"R2\"):\n            e = span(m, R, period=(70, 220)); rows.append((lab(r, h, T, R), (e[1], round(100 * m[w_].mean())), [near(e[1], 220, 22), m[w_].mean() > .5]))\n    tell(\"end 220, evidence at more than half of 70 to 220 ms\", rows, say); say(\"ends\", sorted({x[1][0] for x in rows}, key=none0))\n    return \"reproduced\" if any(all(x[2]) for x in rows) else \"partially_reproduced\" if any(x[2][1] for x in rows) else \"not_reproduced\"\nsettle(\"fig5a-aspect-unique-intact\", aspect_unique)'''\nR[134] = '''def pixel_intact(M, say):\n    rows = []; w_ = (TIMES >= 140) & (TIMES <= 210); half = []\n    for r, h, T in M[\"full\"]:\n        m = uniq(M[\"S\"][r, h, \"intact\"], \"pixel\", T); half.append(m[w_].mean())\n        for R in (\"R1\", \"R2\"):\n            e = span(m, R, period=(140, 210)); rows.append((lab(r, h, T, R), e, [near(e[0], 140, 14), near(e[1], 210, 21)]))\n    tell(\"start 140, end 210\", rows, say); say(\"evidence at\", f\"{100 * min(half):.0f} to {100 * max(half):.0f}% of the time points from 140 to 210 ms\", \"| starts\", sorted({x[1][0] for x in rows}, key=none0), \"ends\", sorted({x[1][1] for x in rows}, key=none0))\n    return \"reproduced\" if any(all(x[2]) for x in rows) else \"partially_reproduced\" if max(half) > .5 else \"not_reproduced\"\nsettle(\"fig5a-pixel-intact\", pixel_intact)'''\nA[134] = [('markdown', None, '''**Does the image format matter?** Reading (e) counts pixels whose values differ at all. The images here are the PNG files on OSF, and the events files show that JPG files were presented, which are not public. Compression changes values a little, so the test is repeated with the images saved as JPG at several qualities, and with small differences counted as equal.'''),\n('code', ['variant-image-format'], '''import imagecodecs\ndef pixel_e(im, tol=0):\n    x = im.reshape(52, -1).astype(np.int16); return np.array([(abs(x[p] - x[q]) > tol).sum() / ((x[p] > 0) | (x[q] > 0)).sum() for p, q in zip(*TRI)])\ndef as_jpg(q): return np.stack([imagecodecs.jpeg_decode(imagecodecs.jpeg_encode(i, level=q)).reshape(i.shape) for i in images])\nFORMS = {\"PNG\": (images, 0), **{f\"PNG, differences up to {t} equal\": (images, t) for t in (1, 2, 5, 10)}, **{f\"JPG quality {q}\": (as_jpg(q), 0) for q in (95, 90, 75, 50)}, **{f\"JPG quality {q}, differences up to 5 equal\": (as_jpg(q), 5) for q in (95, 75)}}\nRE = [r for r in SUPR if r[3] == \"e\"]; FORM = {}\nfor nm, (im, t) in FORMS.items():\n    e = pixel_e(im, t); mod = dict(MOD, pixel={**MOD[\"pixel\"], (\"intact\", \"e\"): e}); M = FORM[nm] = model_run(RE, \"g\", mod=mod)\n    x = {lab(r, h, T): span(uniq(M[\"S\"][r, h, \"intact\"], \"pixel\", T), \"R2\", period=(140, 210)) for r, h, T in M[\"full\"]}\n    print(f\"{nm:42s} r with PNG {np.corrcoef(e, MOD['pixel']['intact', 'e'])[0, 1]:.4f}, mean distance {e.mean():.3f} | fig5a-pixel-intact, readings e only: {pixel_intact(M, quiet)} | R2 periods\", x)'''),\n('markdown', None, 'TEXT_FORMAT')]\nR[137] = '''def category_absent(M, say):\n    sh = {}; k = TIMES >= 0\n    for r in M[\"reads\"]:\n        for h in M[\"hs\"]:\n            m = uniq(M[\"S\"][r, h, \"silhouette\"], \"category\", \"T1\"); ra = 100 * m[k & ~((TIMES > 200) & (TIMES <= 225))].mean()\n            late = [100 * m[k & ~((TIMES >= t) & (TIMES <= t + 25))].mean() for t in TIMES[TIMES >= 200] if t <= 775]; sh[r, h] = ra, min(late)\n            if len(M[\"reads\"]) <= 4: say(\"     \", \"\".join(r) + h, f\"(a) {ra:.0f}% (b) {min(late):.0f}% | periods\", [(int(TIMES[a]), int(TIMES[b])) for a, b in runs(m)], \"| highest mean beta\", round(float(np.nanmax(M[\"S\"][r, h, \"silhouette\"][\"category\"][0])), 3), \"against\", round(float(np.nanmax(M[\"S\"][r, h, \"intact\"][\"category\"][0])), 3), \"for intact stimuli\")\n    v = np.array(list(sh.values())); say(f\"share of time points with evidence for category: (a) {v[:, 0].min():.0f} to {v[:, 0].max():.0f}%, (b) {v[:, 1].min():.0f} to {v[:, 1].max():.0f}%; under 10% in {int((v[:, 0] < 10).sum())} and {int((v[:, 1] < 10).sum())} of {len(v)} readings\")\n    return \"reproduced\" if (v.min(1) < 10).all() else \"not_reproduced\"\nsettle(\"fig5b-category-absent-silhouette\", category_absent)'''\nR[140] = '''def aspect_silhouette(M, say):\n    rows = []\n    for r, h, T in M[\"full\"]:\n        s = M[\"S\"][r, h, \"silhouette\"]; bm = runs(bestm(s, \"aspect\", T) & POST); e1 = int(TIMES[bm[0][1]]) if bm else None\n        for R in (\"R1\", \"R2\"):\n            e2 = span(uniq(s, \"aspect\", T), R, pk(s, \"aspect\"))[1]; rows.append((lab(r, h, T, R), (e1, e2), [near(e1, 120, 12), near(e2, 400, 40)]))\n    tell(\"best until 120, unique until 400\", rows, say); say(\"best until\", sorted({x[1][0] for x in rows}, key=none0), \"unique until\", sorted({x[1][1] for x in rows}, key=none0))\n    return \"reproduced\" if any(all(x[2]) for x in rows) else \"partially_reproduced\" if any(any(x[2]) for x in rows) else \"not_reproduced\"\nsettle(\"fig5b-aspect-silhouette\", aspect_silhouette)'''\nR[143] = '''def pixel_silhouette(M, say):\n    rows = []\n    for r, h, T in M[\"full\"]:\n        s = M[\"S\"][r, h, \"silhouette\"]; win = {\"a\": TIMES >= 0, \"b\": (TIMES >= 105) & (TIMES <= 400)}\n        for R in (\"R1\", \"R2\"):\n            for w, k in win.items():\n                a = span(uniq(s, \"pixel\", T), R, pk(s, \"pixel\"))[0]; b = span(bestm(s, \"pixel\", T), R, pk(s, \"pixel\"))[0]; mb = [np.median(s[x][1][k]) for x in (\"pixel\", \"aspect\")]\n                rows.append((lab(r, h, T, R) + \" \" + w, (a, b, round(float(mb[0]), 3), round(float(mb[1]), 3)), [near(a, 105, 10.5), near(b, 150, 15), mb[0] < mb[1]]))\n    tell(\"start 105, best from 150, weaker median BF\", rows, say); say(\"starts\", sorted({x[1][0] for x in rows}, key=none0), \"best from\", sorted({x[1][1] for x in rows}, key=none0))\n    return \"reproduced\" if any(all(x[2]) for x in rows) else \"partially_reproduced\" if any(x[2][0] or x[2][1] for x in rows) else \"not_reproduced\"\nsettle(\"fig5b-pixel-silhouette\", pixel_silhouette)'''\nR[146] = '''def lead(s, x, y, T):\n    \"\"\"(points at which x has evidence and exceeds y, the reverse), (mean betas over 0 to 800 ms)\"\"\"\n    a = int((uniq(s, x, T) & (s[x][0] > s[y][0]) & POST).sum()); b = int((uniq(s, y, T) & (s[y][0] > s[x][0]) & POST).sum())\n    return a, b, float(np.nanmean(s[x][0][P0])), float(np.nanmean(s[y][0][P0]))\ndef dominant(S):\n    \"\"\"criterion readings a (T1, T2) and b, by claim part: category over aspect (intact), aspect over category (silhouette)\"\"\"\n    i = {T: lead(S[\"intact\"], \"category\", \"aspect\", T) for T in THR}; k = {T: lead(S[\"silhouette\"], \"aspect\", \"category\", T) for T in THR}\n    return [(i[T][0] > i[T][1], k[T][0] > k[T][1]) for T in THR] + [(i[\"T1\"][2] > i[\"T1\"][3], k[\"T1\"][2] > k[\"T1\"][3])]\ndef verdict(d): return \"reproduced\" if any(all(x) for x in d) else \"partially_reproduced\" if any(any(x) for x in d) else \"not_reproduced\"\ndef bytype(M, r, h): return {ty: M[\"S\"][r, h, ty] for ty in TYPES}\ndef dominant_model(M, say):\n    D = {(r, h): dominant(bytype(M, r, h)) for r in M[\"reads\"] for h in M[\"hs\"]}\n    say(\"readings with both parts: (a) T1, (a) T2, (b):\", [sum(all(v[k]) for v in D.values()) for k in range(3)], \"of\", len(D))\n    if len(D) <= 4:\n        for (r, h) in D:\n            for ty, x, y in ((\"intact\", \"category\", \"aspect\"), (\"silhouette\", \"aspect\", \"category\")): say(\"     \", \"\".join(r) + h, ty, f\"T1: {x} leads at %d time points, {y} at %d; mean beta %.4f against %.4f\" % lead(M[\"S\"][r, h, ty], x, y, \"T1\"), \"| participants with category over aspect ratio (mean beta)\", int((np.nanmean(M[\"B\"][r, ty][\"category\"] - M[\"B\"][r, ty][\"aspect\"], 1) > 0).sum()), \"of\", N)\n    return verdict([x for v in D.values() for x in v])\nsettle(\"fig5-dominant-model\", dominant_model)'''\nR[149] = '''def pixdom(S, T, how):\n    o_ = []\n    for ty, dom in ((\"intact\", \"category\"), (\"silhouette\", \"aspect\")):\n        a, b, c, d = lead(S[ty], \"pixel\", dom, T); o_.append((a <= b if how == \"a\" else c <= d) and bool((uniq(S[ty], \"pixel\", \"T1\") & POST).any()))\n    return o_\ndef pixel_not_above(M, say):\n    f = np.array([pixdom(bytype(M, r, h), T, w) for r, h, T in M[\"full\"] for w in \"ab\"])\n    say(\"holds for intact in\", int(f[:, 0].sum()), \"and silhouettes in\", int(f[:, 1].sum()), \"of\", len(f), \"readings; both in\", int(f.all(1).sum()))\n    if len(M[\"full\"]) <= 8:\n        for r, h, T in M[\"full\"]:\n            for ty, dom in ((\"intact\", \"category\"), (\"silhouette\", \"aspect\")): say(\"     \", lab(r, h, T), ty, f\"pixel leads at %d time points, {dom} at %d; mean beta %.4f against %.4f\" % lead(M[\"S\"][r, h, ty], \"pixel\", dom, T), \"| pixel has evidence at\", int((uniq(M[\"S\"][r, h, ty], \"pixel\", T) & POST).sum()), \"time points\")\n    return \"reproduced\" if f.all(1).any() else \"partially_reproduced\" if f.any() else \"not_reproduced\"\nsettle(\"fig5-pixel-not-above-dominant\", pixel_not_above)'''\nR[152] = '''PART3 = ((\"intact\", \"category\"), (\"intact\", \"aspect\"), (\"silhouette\", \"aspect\"))\ndef beyond(S):\n    k = (TIMES >= 0) & (TIMES <= 200); return [all((uniq(S[ty], m, T) & k).any() for T in THR) for ty, m in PART3]\ndef vu(x): return \"reproduced\" if all(x) else \"partially_reproduced\" if (x[0] and not (x[1] and x[2])) or (x[1] and x[2] and not x[0]) else \"not_reproduced\"\ndef unique_parts(M, say):\n    U = {(r, h): beyond(bytype(M, r, h)) for r in M[\"reads\"] for h in M[\"hs\"]}; f = np.array(list(U.values()))\n    say(\"category (intact), aspect (intact), aspect (silhouette) unique by 200 ms, T1 and T2, in\", f.sum(0).tolist(), \"of\", len(f), \"readings\")\n    if len(U) <= 4:\n        for r, h in U: say(\"     \", \"\".join(r) + h, \"highest BF from 0 to 200 ms where the beta is positive\", {f\"{m} {ty}\": f\"{np.max((M['S'][r, h, ty][m][1] * (M['S'][r, h, ty][m][0] > 0))[(TIMES >= 0) & (TIMES <= 200)]):.3g}\" for ty, m in PART3})\n    return vu(f.all(0))\nsettle(\"fig5-unique-beyond-pixels\", unique_parts)'''\nR[155] = '''def betas_differ(M, say):\n    rows = []\n    for r in M[\"reads\"]:\n        db_ = {k: bayes((M[\"B\"][r, \"intact\"][k] - M[\"B\"][r, \"silhouette\"][k])[:, P0]) for k in M3}\n        for T in THR:\n            t = {k: TIMES[P0][(b > THR[T]) & (TIMES[P0] > 0)] for k, (m, b) in db_.items()}; md = {k: float(np.median(x)) if len(x) else None for k, x in t.items()}; ev_ = all(len(x) for x in t.values())\n            rows.append((lab(r, \"\", T), {k: (md[k], len(t[k])) for k in M3}, [ev_, ev_ and md[\"aspect\"] < md[\"category\"], ev_ and md[\"aspect\"] < md[\"pixel\"], ev_ and min((t[k] > 200).sum() for k in (\"category\", \"pixel\")) > 0]))\n    tell(\"all differ, aspect earlier than category, than pixel, both past 200 ms (median time, number of time points)\", rows, say)\n    return \"reproduced\" if any(all(x[2]) for x in rows) else \"partially_reproduced\" if any(x[2][0] for x in rows) else \"not_reproduced\"\nsettle(\"fig5c-betas-differ\", betas_differ)'''\nR[158] = '''def animacy_same(M, say):\n    res = {\"a\": [], \"b\": []}\n    for r in M[\"reads\"]:\n        for w, kw in ((\"a\", dict(extra=(\"animacy\",))), (\"b\", dict(extra=(\"animacy\",), drop=(\"pixel\",)))):\n            bt = {ty: betas(r, ty, mod=M[\"mod\"], rdm=M[\"rdm\"], **kw) for ty in TYPES}\n            for h in M[\"hs\"]:\n                S = {ty: summary(bt[ty], h == \"h\") for ty in TYPES}; base = bytype(M, r, h)\n                dm_ = verdict(dominant(S)) == verdict(dominant(base)); pk_ = max(abs(TIMES[pk(S[ty], \"aspect\")] - TIMES[pk(base[ty], \"aspect\")]) for ty in TYPES) <= 9.5\n                un = vu(beyond(S)) == vu(beyond(base)) if w == \"a\" else True; res[w].append((dm_, un, pk_, verdict(dominant(S))))\n                if len(M[\"reads\"]) <= 4: at = lambda s, k: round(float(s[\"intact\"][k][0][TIMES == 215][0]), 3); say(\"     \", w, \"\".join(r) + h, \"beta of category at 215 ms, intact\", at(S, \"category\"), f\"(without animacy {at(base, 'category')}), of animacy\", at(S, \"animacy\"))\n    for w, x in res.items(): say(w, \"same outcome for the dominant model\", sum(q[0] for q in x), \"same for unique parts\", sum(q[1] for q in x), \"same aspect ratio peak\", sum(bool(q[2]) for q in x), \"all\", sum(all(q[:3]) for q in x), \"of\", len(x))\n    return \"reproduced\" if any(all(all(q[:3]) for q in x) for x in res.values()) else \"partially_reproduced\" if any(all(q[0] for q in x) for x in res.values()) else \"not_reproduced\"\nsettle(\"fig5-animacy-model-same\", animacy_same)'''\nR[160] = '''### Variants: the authors' deposited matrices and dissimilarities\n\nThe deposited category matrix has three classes, where the paper describes four. The dataset also holds the authors' own neural dissimilarities, which no step of this notebook has touched. Every Figure 5 claim is run again with one or both of them, under the supported readings. This does not decide any outcome, since the claims and the paper describe four categories.'''\nR[161] = '''DEP = dict(MOD, category=CATD); per_ = lambda m: [(int(TIMES[a]), int(TIMES[b])) for a, b in runs(m & POST) if b > a]\nVARS = {\"main\": SUP, \"three classes\": model_run(SUPR, \"g\", mod=DEP), \"deposited RDMs\": model_run(SUPR, \"g\", rdm=RDMD), \"both\": model_run(SUPR, \"g\", mod=DEP, rdm=RDMD)}\nprint(\"outcome by the criterion over the supported readings\"); print(pd.DataFrame({n: {k: f(M, quiet) for k, f in FIG5.items()} for n, M in VARS.items()}).to_string())\nfor n in (\"main\", \"three classes\", \"both\"):\n    for ja in \"ef\":\n        print(f\"{n}; reading imd{ja}g, BF > 1; periods of two or more time points\")\n        for ty in TYPES:\n            s = VARS[n][\"S\"][(\"i\", \"m\", \"d\", ja), \"g\", ty]\n            for k in M3: print(f\"   {ty:11s}{k:9s} peak {TIMES[pk(s, k)]} ms | unique {per_(uniq(s, k, 'T1'))} | best {per_(bestm(s, k, 'T1'))}\")\nfor n, M in VARS.items(): print(\"\\\\ncategory in silhouettes,\", n); category_absent(M, print)\nprint(\"\\\\naspect ratio first, both deposited\"); aspect_first(VARS[\"both\"], print);'''\nA[162] = [('markdown', None, '''### Variant: without the mean reference\n\nThe Methods say that no further preprocessing was done, and the code re-references to the mean of the 64 channels. Whole-head decoding without it is shown above. Here every claim on cross-decoding and temporal generalization is judged again without it, and the linear model of Figure 5 is compared at 31 time points from 50 to 450 ms.'''),\n('code', ['variant-no-reference'], '''GN = GF(TG_[\"noref\"]); o_ = {k: (OUT[k], f(CROSS_[\"noref\"], quiet)) for k, f in CROSSF.items()} | {k: (OUT[k], f(TG_[\"noref\"], GN, quiet)) for k, f in GEN.items()}\nprint(pd.DataFrame(o_, index=[\"mean reference\", \"no reference\"]).T.to_string()); print(\"changed:\", [k for k, v in o_.items() if v[0] != v[1]])\nprint(\"\\\\nwithout the reference:\"); generalizes(CROSS_[\"noref\"], print); animacy_intact(CROSS_[\"noref\"], print); transient(TG_[\"noref\"], GN, print); little(TG_[\"noref\"], GN, print); four(\"animacy\", GN, print)\nprint(\"correlation of the group mean matrices with and without the reference\", {f\"{d} {ty}\": round(float(np.corrcoef(G[d, ty][0].ravel(), GN[d, ty][0].ravel())[0, 1]), 3) for d, ty in G})\nRN = {ty: stack(\"rdm\", \"noref\", ty) for ty in TYPES}; tn = np.flatnonzero(np.isfinite(RN[\"intact\"][0, :, 0])); print(\"\\\\nFigure 5, time points\", len(tn), \"from\", TIMES[tn[0]], \"to\", TIMES[tn[-1]], \"ms\")\nfor r in SUPR:\n    for ty in TYPES:\n        X = [MOD[\"aspect05\"] if r[1] == \"m\" else MOD[\"aspect\"], MOD[\"category\"], MOD[\"pixel\"][ty, r[3]]]; bn = fit(RN[ty][:, tn], X, whole, True); o = []\n        for i, k in enumerate(M3):\n            b0 = SUP[\"B\"][r, ty][k][:, tn]; (m0, f0), (m1, f1) = bayes(b0, null=False), bayes(bn[:, i], null=False)\n            o.append(f\"{k}: r {np.corrcoef(m0, m1)[0, 1]:.3f}, largest change {abs(m1 - m0).max():.3f}, highest at {TIMES[tn][m0.argmax()]} and {TIMES[tn][m1.argmax()]} ms, evidence (T1) the same at {(evidence(m0, f0, 'T1') == evidence(m1, f1, 'T1')).sum()}\")\n        best = [np.stack([SUP[\"B\"][r, ty][k][:, tn].mean(0) for k in M3]).argmax(0), bn.mean(0).argmax(0)]; print(\"  \", \"\".join(r) + \"g\", ty, \"|\", \" | \".join(o), \"| highest beta is the same model's at\", int((best[0] == best[1]).sum()))'''),\n('markdown', None, 'TEXT_NOREF')]\nR[164] = '''print(pd.Series(OUT).value_counts().to_string(), \"\\\\n\"); print(pd.Series(OUT).to_string()); print(f\"\\\\nnotebook time {(time.time() - t0) / 60:.1f} minutes\")'''\n"
}
```

```
sub-06 {'load': 24, 'decode': 184, 'rdm': 544} s
sub-07 {'load': 25, 'decode': 186, 'rdm': 546} s
sub-08 {'load': 24, 'decode': 185, 'rdm': 545} s
sub-09 {'load': 25, 'decode': 187, 'rdm': 547} s
sub-10 {'load': 22, 'decode': 180, 'rdm': 539} s
sub-11 {'load': 23, 'decode': 180, 'rdm': 542} s
sub-12 {'load': 23, 'decode': 181, 'rdm': 541} s
sub-13 {'load': 28, 'decode': 186, 'rdm': 546} s
sub-14 {'load': 23, 'decode': 183, 'rdm': 544} s
sub-15 {'load': 24, 'decode': 184, 'rdm': 545} s
sub-16 {'load': 25, 'decode': 182, 'rdm': 543} s
sub-18 {'load': 25, 'decode': 182, 'rdm': 542} s
sub-19 {'load': 23, 'decode': 181, 'rdm': 541} s
sub-20 {'load': 24, 'decode': 183, 'rdm': 543} s
sub-21 {'load': 24, 'decode': 182, 'rdm': 542} s
sub-22 {'load': 25, 'decode': 182, 'rdm': 539} s
16 36.3912979165713 min
10658
Wed Dec 30 05:29:13 UTC 2026
Shell cwd was reset to
```

```
File created successfully at: /tmp/claude-1001/w/build1.py (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > assemble.py <<'E'
import nbformat, sys, re, importlib
sys.path.insert(0,'.'); import build1
try: import text1; TX=text1.T; TR=text1.R
except ImportError: TX={}; TR={}
nb=nbformat.read('backup/reproduce_kidder_2025.ipynb',4); cells=[]
R=build1.R; A=build1.A
for i,c in enumerate(nb.cells):
    if i==61: c.source=c.source.replace('xy = cap_positions(); rad = np.degrees(np.arccos(np.clip(xy[:, 2], -1, 1))); ang = np.arctan2(xy[:, 1], xy[:, 0])','xy = layout_positions()').replace('ax[i, j].scatter(rad * np.cos(ang), rad * np.sin(ang), ','ax[i, j].scatter(xy[:, 0], xy[:, 1], ')
    elif R.get(i): c.source=R[i]
    if i in TR: c.source=TR[i]
    cells.append(c)
    for t,tags,src in A.get(i,[]):
        if src.startswith('TEXT_'): src=TX.get(src,src)
        n=(nbformat.v4.new_code_cell if t=='code' else nbformat.v4.new_markdown_cell)(src)
        if tags: n.metadata['tags']=tags
        cells.append(n)
for k,c in enumerate(cells): c['id']=f"c{k:03d}"
nb.cells=cells; nbformat.write(nb,sys.argv[1])
E
cat > merge.py <<'E'
import pickle,sys,numpy as np
sys.path.insert(0,'entries/kidder-2025')
a=pickle.load(open('res_sub.pkl','rb'));b=pickle.load(open('res_rest.pkl','rb'))
ok=np.isfinite(b[0]['rdm']['noref','intact'][:,0])
for r in a:
    for k in [q for q in r['rdm'] if q[0]=='noref']: r['rdm'][k][~ok]=np.nan
R=sorted(a+b,key=lambda r:r['sub']); print(len(R),[r['sub'] for r in R]); pickle.dump(R,open('res.pkl','wb'))
E
cat > runnb.py <<'E'
import sys,json,io,contextlib,time,traceback,os
sys.path.insert(0,'entries/kidder-2025')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open(sys.argv[1])); o=open(sys.argv[2],'w'); g={'__name__':'nb'}
import warnings; warnings.filterwarnings('ignore',message='.*non-interactive.*')
for i,c in enumerate(nb['cells']):
    s=''.join(c['source']); o.write(f"\n##### CELL {i} {c['cell_type']} tags={c['metadata'].get('tags')}\n")
    if c['cell_type']!='code': o.write(s[:300]+"\n"); continue
    if 'RES = run_all' in s:
        s=s.replace('RES = run_all(files, stim, subs)','import pickle; RES = pickle.load(open("res.pkl","rb"))')
    b=io.StringIO(); t=time.time()
    try:
        with contextlib.redirect_stdout(b): exec(compile(s,f'cell{i}','exec'),g)
    except Exception: o.write(b.getvalue()+traceback.format_exc()); print('FAIL',i,traceback.format_exc()[-900:]); 
    else: o.write(b.getvalue())
    dt=time.time()-t
    if dt>8: print('cell',i,round(dt),'s')
import resource; print('peak MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
E
PY=~/work/encore-registry/encore-registry/executed/kidder-2025/.venv/bin/python
$PY merge.py && $PY assemble.py dev.ipynb && time $PY runnb.py dev.ipynb dev.txt; wc dev.txt
```

```
20 ['sub-01', 'sub-02', 'sub-04', 'sub-05', 'sub-06', 'sub-07', 'sub-08', 'sub-09', 'sub-10', 'sub-11', 'sub-12', 'sub-13', 'sub-14', 'sub-15', 'sub-16', 'sub-18', 'sub-19', 'sub-20', 'sub-21', 'sub-22']
cell 29 10 s
peak MB 922.8671875

real	0m42.068s
user	1m4.010s
sys	0m3.303s
  1628  21320 138497 dev.txt
Shell cwd was reset to
```

**Agent**

Every cell runs in 42 s on the saved results. Next I'm reading the new numbers.

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/np\.float64(\([^)]*\))/\1/g; s/np\.int64(\([^)]*\))/\1/g' dev.txt; grep -n "outcome by the crit" dev.txt | cut -c1-200; awk '/##### CELL/{p=0} /##### CELL .*(finding-linear-model|deposited-rsa|variant-neighborhoods|fig2-searchlight-posterior|variant-one-sided|below-chance|variant-no-reference|variant-image)/{p=1} p' dev.txt | cut -c1-1100; awk '/##### CELL/{n++} n<=8' dev.txt | grep -A30 "highest stubby" | head -12; grep -n -A25 "end of evidence in the deposited" dev.txt | cut -c1-260| head -34
```

```
<persisted-output>
Output too large (37.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/77f462bb-1a1c-4b7c-8acf-39d5d022a237/tool-results/b7c84pg4x.txt

Preview (first 2KB):
263:outcome by the criterion: reproduced
280:outcome by the criterion: reproduced
295:outcome by the criterion: reproduced
314:outcome by the criterion: reproduced
335:outcome by the criterion: partially_reproduced
349:outcome by the criterion: reproduced
367:outcome by the criterion: reproduced
383:outcome by the criterion: reproduced
400:outcome by the criterion: reproduced
470:outcome by the criterion: partially_reproduced
490:outcome by the criterion: reproduced
506:outcome by the criterion: reproduced
528:outcome by the criterion: reproduced
545:outcome by the criterion: reproduced
619:outcome by the criterion: reproduced
640:outcome by the criterion: reproduced
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; sed -i 's/np\.float64(\([^)]*\))/\1/g' dev.txt; awk '/##### CELL/{p=0} /##### CELL .*claim:fig5(-aspect-first|a-|b-)/{p=1} p' dev.txt | cut -c1-900
```

```
##### CELL 135 code tags=['claim:fig5-aspect-first']
EVERY READING THE CRITERION LISTS
start 70, peak 95 (intact), start 70, peak 95 (silhouette): 128 readings; each part holds in [38, 112, 4, 128]; all in 4; closest ibdeg T1 R1 {'intact': (70, 95), 'silhouette': (65, 95)}
   readings that meet every part: ['ibdeg T1 R1', 'ibdeg T2 R1', 'ibdeh T1 R1', 'ibdeh T2 R1']
aspect ratio is the first best model in both types in 8 of 128
peaks [90, 95, 165]
   intact: first best model {'category': '24 readings, from [45, 50, 60]', 'pixel': '40 readings, from [20, 25, 35, 60]'}
   intact: first best model over at least 3 points in a row {'aspect': '24 readings, from [70, 85]', 'category': '8 readings, from [60, 70]', 'pixel': '32 readings, from [50, 55, 60]'}
   silhouette: first best model {'aspect': '21 readings, from [15, 20, 50, 60, 65]', 'category': '2 readings, from [55]', 'pixel': '41 readings, from [50, 55, 60, 65]'}
   silhouette: first best model over at least 3 points in a row {'aspect': '4 readings, from [80]', 'pixel': '60 readings, from [55, 60, 65, 70]'}

READINGS THE DEPOSITED FILES SUPPORT (single trials, all pairs, z-scored, prior g)
start 70, peak 95 (intact), start 70, peak 95 (silhouette): 16 readings; each part holds in [8, 16, 2, 16]; all in 2; closest imdeg T1 R1 {'intact': (70, 95), 'silhouette': (65, 95)}
      iadeg T1 R1 {'intact': (70, 95), 'silhouette': (50, 95)} [True, True, False, True]
      iadeg T1 R2 {'intact': (70, 95), 'silhouette': (None, 95)} [True, True, False, True]
      iadeg T2 R1 {'intact': (70, 95), 'silhouette': (60, 95)} [True, True, False, True]
      iadeg T2 R2 {'intact': (70, 95), 'silhouette': (None, 95)} [True, True, False, True]
      iadfg T1 R1 {'intact': (635, 95), 'silhouette': (50, 95)} [False, True, False, True]
      iadfg T1 R2 {'intact': (None, 95), 'silhouette': (None, 95)} [False, True, False, True]
      iadfg T2 R1 {'intact': (None, 95), 'silhouette': (None, 95)} [False, True, False, True]
[... 168 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/##### CELL/{p=0} /##### CELL .*(claim:fig5(-dom|-pix|-uniq|c-|-anim)|variant-deposited|summary)/{p=1} p' dev.txt | cut -c1-1000 | head -c 29000
```

```
##### CELL 159 code tags=['claim:fig5-dominant-model']
EVERY READING THE CRITERION LISTS
readings with both parts: (a) T1, (a) T2, (b): [17, 16, 32] of 32

READINGS THE DEPOSITED FILES SUPPORT (single trials, all pairs, z-scored, prior g)
readings with both parts: (a) T1, (a) T2, (b): [1, 1, 4] of 4
      iadeg intact T1: category leads at 93 time points, aspect at 10; mean beta 0.0472 against 0.0087 | participants with category over aspect ratio (mean beta) 20 of 20
      iadeg silhouette T1: aspect leads at 28 time points, category at 50; mean beta 0.0247 against 0.0185 | participants with category over aspect ratio (mean beta) 7 of 20
      iadfg intact T1: category leads at 91 time points, aspect at 10; mean beta 0.0428 against 0.0063 | participants with category over aspect ratio (mean beta) 20 of 20
      iadfg silhouette T1: aspect leads at 37 time points, category at 49; mean beta 0.0290 against 0.0216 | participants with category over aspect ratio (mean beta) 7 of 20
      imdeg intact T1: category leads at 93 time points, aspect at 9; mean beta 0.0474 against 0.0130 | participants with category over aspect ratio (mean beta) 19 of 20
      imdeg silhouette T1: aspect leads at 39 time points, category at 44; mean beta 0.0247 against 0.0185 | participants with category over aspect ratio (mean beta) 7 of 20
      imdfg intact T1: category leads at 92 time points, aspect at 7; mean beta 0.0430 against 0.0103 | participants with category over aspect ratio (mean beta) 19 of 20
      imdfg silhouette T1: aspect leads at 53 time points, category at 41; mean beta 0.0300 against 0.0216 | participants with category over aspect ratio (mean beta) 7 of 20

outcome by the criterion: reproduced over the supported readings; reproduced if any listed reading may count

##### CELL 162 code tags=['claim:fig5-pixel-not-above-dominant']
EVERY READING THE CRITERION LISTS
holds for intact in 71 and silhouettes in 0 of 128 readings; both in 0
[... 234 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; awk '/##### CELL/{p=0} /##### CELL .*(deposited-rsa|variant-neighborhoods|fig2-searchlight-posterior|variant-one-sided|variant-no-reference|variant-image)/{p=1} p' dev.txt | cut -c1-900 | head -c 28000; sed -n '/##### CELL 65 /,/##### CELL 66/p' dev.txt
```

```
##### CELL 29 code tags=['deposited-rsa']
values of the deposited aspect ratio matrix: {0.0: 558, 0.5: 192, 1.0: 576} ; pairs with a median image: 198
intact: participants whose dissimilarities are multiples of 1/160 (single trials) 20, of 1/40 (averages of 4 trials) 0 of 20; r with ours at 100 ms, single 0.72 to 0.99, averaged 0.55 to 0.77
   largest difference of the deposited betas from a joint model, z-scored, all 1326 pairs, medians at 0.5: aspect ratio and category 3.1e-08; aspect ratio, animacy and category 5.0e-08
   asp: new_bf file over the BF of reading g, 1.000 to 1.001; over that of h, 0.61 to 36.68 | older bf file over h where the beta is positive, median 2.00, where negative 0.19
   cat: new_bf file over the BF of reading g, 1.000 to 1.002; over that of h, 0.61 to 36.66 | older bf file over h where the beta is positive, median 2.00, where negative 0.06
silhouette: participants whose dissimilarities are multiples of 1/160 (single trials) 20, of 1/40 (averages of 4 trials) 0 of 20; r with ours at 100 ms, single 0.84 to 0.99, averaged 0.54 to 0.79
   largest difference of the deposited betas from a joint model, z-scored, all 1326 pairs, medians at 0.5: aspect ratio and category 3.0e-08; aspect ratio, animacy and category 5.1e-08
   asp: new_bf file over the BF of reading g, 1.000 to 1.243; over that of h, 0.61 to 36.70 | older bf file over h where the beta is positive, median 2.00, where negative 0.10
   cat: new_bf file over the BF of reading g, 1.000 to 1.000; over that of h, 0.63 to 36.68 | older bf file over h where the beta is positive, median 1.99, where negative 0.17

##### CELL 67 code tags=['claim:fig2-searchlight-posterior']
aspect   intact      top ten at 50-150 ms: Iz Oz O2 O1 POz PO8 PO4 PO3 P10 P6 (8 posterior occipital) | other sensors with evidence, bins from -50 ms: [1, 53, 55, 42, 34, 0, 0, 0] (of 55)
          BF > 10: [43, 55] sensors at 50-150 and 150-250 ms | accuracy above chance outside the posterior set as a share of that inside:
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; grep -n "highest stubby" -B1 dev.txt | cut -c1-700; grep -n "cells with evidence (T1)\|deposited accuracies, " dev.txt | cut -c1-600;  awk '/##### CELL/{p=0} /##### CELL .*(fig4-below|fig2-topography-|fig2-searchlight-(lower|mod)|fig4a-aspect|fig4b-an|fig4a-cat)/{p=1} p' dev.txt | cut -c1-700; sed -n '/iad.g: mean beta/,/pixel/p' dev.txt | head -30; grep -n "correlation with mask overlap" dev.txt
```

```
74-body: Rabbit1_body 1.55 (stubby), Beaver1_body 1.66 (stubby), Goat4_body 2.75 (stubby), Cow4_body 2.98 (stubby), Wolf3_body 4.20 (stubby), Wolf1_body 4.55 (stubby), Lynx1_body 4.59 (spiky), Deer3_body 4.84 (spiky), Camel3_body 5.24 (median), Sheep2_body 5.70 (spiky), Horse3_body 7.32 (spiky), Deer2_body 8.01 (spiky), Giraffe3_body 8.37 (spiky)
75:   highest stubby 4.55 | median image 5.24 | lowest spiky 4.59 | in the order stubby, median, spiky: False
76-face: Cheeta1_face 1.11 (stubby), Monkey3_face 1.12 (stubby), Fox2_face 1.49 (stubby), Raccoon3_face 1.55 (stubby), Sheep2_face 1.67 (stubby), Kangaroo3_face 1.84 (stubby), Rabbit2_face 2.13 (spiky), Kangaroo1_face 2.14 (median), Goat4_face 3.06 (spiky), Goat2_face 3.58 (spiky), Deer1_face 8.04 (spiky), Deer2_face 10.67 (spiky), Deer3_face 12.56 (spiky)
77:   highest stubby 1.84 | median image 2.14 | lowest spiky 2.13 | in the order stubby, median, spiky: False
78-manmade: Helmet1 1.13 (stubby), Bottle2 1.26 (stubby), Toothpaste1 2.41 (stubby), Screw1 3.42 (stubby), Wrench1 4.49 (stubby), Object2 4.90 (stubby), Headphone1 6.70 (spiky), Motorcycle3 6.72 (median), Table2 7.13 (spiky), Anchor2 7.73 (spiky), Microscope2 10.57 (spiky), Chandelier1 10.91 (spiky), Bicycle1 62.06 (spiky)
79:   highest stubby 4.9 | median image 6.72 | lowest spiky 6.7 | in the order stubby, median, spiky: False
80-natural: Apple1 1.00 (stubby), Onion2 1.26 (stubby), Cucumber1 1.54 (stubby), Spinich1 1.84 (stubby), Carrat1 2.46 (stubby), Flower6 2.85 (stubby), Corn1 2.87 (median), Seashell1 3.29 (spiky), Leaf1 4.20 (spiky), Flower3 4.55 (spiky), Cactus1 4.96 (spiky), Flower5 6.95 (spiky), Flower7 15.23 (spiky)
81:   highest stubby 2.85 | median image 2.87 | lowest spiky 3.29 | in the order stubby, median, spiky: True
96:      cells with evidence (T1), all off-diagonal cells: 12.8% deposited, 13.5% here
97:      cells with evidence (T1), without 680 to 800 ms: 17.9% deposited, 18.7% here
98:      cells with evidence (T1), without 680 to 800
[... 145 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p='build1.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
i=s.index("R[122] ="); j=s.index("R[164] =")
h,m,t=s[:i],s[i:j],s[j:]
m=m.replace('for R in ("R1", "R2"):','for R in M["R"]:'); s=h+m+t
r('def model_run(reads, hs, mod=None, rdm=None):','def model_run(reads, hs, mod=None, rdm=None, R=("R1", "R2")):')
r('for T in THR], mod=mod, rdm=rdm)\n','for T in THR], mod=mod, rdm=rdm, R=R)\n')
r('''SUP = model_run(SUPR, "g")                   # those the deposited files support''','''SUP = model_run(SUPR, "g")                   # those the deposited files support
ADOPT = dict(SUP, R=("R2",))                                                                            # and, for a start or an end, the unbroken run''')
r('''OUT[cid] = fn(SUP, print)
    print(f"\\noutcome by the criterion: {OUT[cid]} over the supported readings; {a} if any listed reading may count")''','''b = fn(SUP, print); OUT[cid] = fn(ADOPT, quiet)
    print(f"\\noutcome by the criterion: {OUT[cid]} over the supported readings with R2 (adopted); {b} with R1 or R2; {a} if any listed reading may count")''')
r('sum(f), "of", len(f))','sum(f), "of", len(f), [x[0] for x, y in zip(rows, f) if y])')
r('model_run(RE, "g", mod=mod)','model_run(RE, "g", mod=mod, R=("R2",))')
r('VARS = {"main": SUP, "three classes": model_run(SUPR, "g", mod=DEP), "deposited RDMs": model_run(SUPR, "g", rdm=RDMD), "both": model_run(SUPR, "g", mod=DEP, rdm=RDMD)}\nprint("outcome by the criterion over the supported readings")',
 'VARS = {n: model_run(SUPR, "g", R=("R2",), **kw) for n, kw in {"main": {}, "three classes": dict(mod=DEP), "deposited RDMs": dict(rdm=RDMD), "both": dict(mod=DEP, rdm=RDMD)}.items()}\nprint("outcome by the criterion over the supported readings with R2")')
r('''print("\\ncategory in silhouettes,", n); category_absent(M, print)
''','''print("\\ncategory in silhouettes,", n); category_absent(M, print)
print("\\ncategory in silhouettes, three classes, every reading the criterion lists"); category_absent(model_run(READ, "gh", mod=DEP), print)
''') if False else None
s=s.replace('''category_absent(M, print)
print("\\\\naspect ratio first, both deposited"); aspect_first(VARS["both"], print);''','''category_absent(M, print)
print("\\\\ncategory in silhouettes, three classes, every reading the criterion lists"); category_absent(model_run(READ, "gh", mod=DEP), print)
for n in ("deposited RDMs", "both"): print("\\\\naspect ratio first,", n); aspect_first(VARS[n], print)''')
assert 'three classes, every reading' in s
r('generalizes(CROSS_["noref"], print); animacy_intact(CROSS_["noref"], print);','generalizes(CROSS_["noref"], print); animacy_intact(CROSS_["noref"], print); animacy_silhouette(CROSS_["noref"], print); below(TG_["noref"], GN, print);')
r('uni)[0, 1]), 3), "| silhouettes','uni)[0, 1]), 5), "| silhouettes')
r('''{np.min(q[0] / g_):.3f} to {np.max(q[0] / g_):.3f};''','''median {np.median(q[0] / g_):.3f}, {np.min(q[0] / g_):.3f} to {np.max(q[0] / g_):.3f}, within 1% at {(abs(q[0] / g_ - 1) < .01).sum()} of 181;''')
open(p,'w').write(s)
E
PY=~/work/encore-registry/encore-registry/executed/kidder-2025/.venv/bin/python
$PY assemble.py dev.ipynb && $PY runnb.py dev.ipynb dev.txt; sed -i 's/np\.float64(\([^)]*\))/\1/g' dev.txt; grep -n "R2 (adopted)" dev.txt; grep -n "aspect ratio is the first best model\|new_bf\|share of the picture" dev.txt|cut -c1-400
awk '/##### CELL/{p=0} /##### CELL .*variant-no-ref/{p=1} p' dev.txt | sed -n '17,70p' | grep -v False | cut -c1-300; awk '/##### CELL/{p=0} /##### CELL .*variant-deposited/{p=1} p' dev.txt | sed -n '1,16p;/every reading/,$p' | cut -c1-300; tail -60 dev.txt | head -6; date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 12, in <module>
  File "<stdin>", line 4, in r
AssertionError: (0, 'OUT[cid] = fn(SUP, print)\n    print(f"\\noutcome by the criterion: {OUT[cid]} over the supported readings; {a} if any listed reading may count")')
cell 29 10 s
peak MB 922.06640625
230:   asp: new_bf file over the BF of reading g, 1.000 to 1.001; over that of h, 0.61 to 36.68 | older bf file over h where the beta is positive, median 2.00, where negative 0.19
231:   cat: new_bf file over the BF of reading g, 1.000 to 1.002; over that of h, 0.61 to 36.66 | older bf file over h where the beta is positive, median 2.00, where negative 0.06
234:   asp: new_bf file over the BF of reading g, 1.000 to 1.243; over that of h, 0.61 to 36.70 | older bf file over h where the beta is positive, median 2.00, where negative 0.10
235:   cat: new_bf file over the BF of reading g, 1.000 to 1.000; over that of h, 0.63 to 36.68 | older bf file over h where the beta is positive, median 1.99, where negative 0.17
934:intact pixel model (e): correlation with mask overlap (f) -0.339 | with the share of the picture that either object covers 1.0 | silhouettes, (e) with (f) 0.56
981:aspect ratio is the first best model in both types in 8 of 128
1006:aspect ratio is the first best model in both types in 2 of 16
1498:aspect ratio is the first best model in both types in 0 of 16

without the reference:
aspect   intact      highest 54.7% at 100 ms, BF 2.37e+04, 18 of 20 participants above chance
aspect   silhouette  highest 60.5% at 95 ms, BF 2.11e+06, 20 of 20 participants above chance
animacy  intact      highest 60.0% at 220 ms, BF 5.39e+06, 20 of 20 participants above chance
animacy  silhouette  highest 54.1% at 215 ms, BF 2.04e+04, 20 of 20 participants above chance
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p='build1.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
i=s.index("R[122] ="); j=s.index("R[164] =")
s=s[:i]+s[i:j].replace('for R in ("R1", "R2"):','for R in M["R"]:')+s[j:]
r('def model_run(reads, hs, mod=None, rdm=None):','def model_run(reads, hs, mod=None, rdm=None, R=("R1", "R2")):')
r('for T in THR], mod=mod, rdm=rdm)\n','for T in THR], mod=mod, rdm=rdm, R=R)\n')
r('''SUP = model_run(SUPR, "g")                   # those the deposited files support''','''SUP = model_run(SUPR, "g")                   # those the deposited files support
ADOPT = dict(SUP, R=("R2",))                                                                            # and, for a start or an end, the unbroken run''')
r(r'''OUT[cid] = fn(SUP, print)
    print(f"\\noutcome by the criterion: {OUT[cid]} over the supported readings; {a} if any listed reading may count")''',r'''b = fn(SUP, print); OUT[cid] = fn(ADOPT, quiet)
    print(f"\\noutcome by the criterion: {OUT[cid]} over the supported readings with R2 (adopted); {b} with R1 or R2; {a} if any listed reading may count")''')
r('sum(f), "of", len(f))','sum(f), "of", len(f), [x[0] for x, y in zip(rows, f) if y])')
r('model_run(RE, "g", mod=mod)','model_run(RE, "g", mod=mod, R=("R2",))')
r('VARS = {"main": SUP, "three classes": model_run(SUPR, "g", mod=DEP), "deposited RDMs": model_run(SUPR, "g", rdm=RDMD), "both": model_run(SUPR, "g", mod=DEP, rdm=RDMD)}\nprint("outcome by the criterion over the supported readings")',
 'VARS = {n: model_run(SUPR, "g", R=("R2",), **kw) for n, kw in {"main": {}, "three classes": dict(mod=DEP), "deposited RDMs": dict(rdm=RDMD), "both": dict(mod=DEP, rdm=RDMD)}.items()}\nprint("outcome by the criterion over the supported readings with R2")')
r(r'''print("\\naspect ratio first, both deposited"); aspect_first(VARS["both"], print);''',r'''print("\\ncategory in silhouettes, three classes, every reading the criterion lists"); category_absent(model_run(READ, "gh", mod=DEP), print)
for n in ("deposited RDMs", "both"): print("\\naspect ratio first,", n); aspect_first(VARS[n], print)''')
r('generalizes(CROSS_["noref"], print); animacy_intact(CROSS_["noref"], print);','generalizes(CROSS_["noref"], print); animacy_intact(CROSS_["noref"], print); animacy_silhouette(CROSS_["noref"], print); below(TG_["noref"], GN, print);')
r('uni)[0, 1]), 3), "| silhouettes','uni)[0, 1]), 5), "| silhouettes')
r('''{np.min(q[0] / g_):.3f} to {np.max(q[0] / g_):.3f};''','''median {np.median(q[0] / g_):.3f}, {np.min(q[0] / g_):.3f} to {np.max(q[0] / g_):.3f}, within 1% at {(abs(q[0] / g_ - 1) < .01).sum()} of 181;''')
open(p,'w').write(s)
E
PY=~/work/encore-registry/encore-registry/executed/kidder-2025/.venv/bin/python
$PY assemble.py dev.ipynb && $PY runnb.py dev.ipynb dev.txt; sed -i 's/np\.float64(\([^)]*\))/\1/g' dev.txt; grep -n "R2 (adopted)" dev.txt; grep -n "aspect ratio is the first best model\|new_bf\|share of the picture" dev.txt|cut -c1-420
awk '/##### CELL/{p=0} /##### CELL .*variant-no-ref/{p=1} p' dev.txt | sed -n '31,66p' | grep -v "False$" | cut -c1-300; awk '/##### CELL/{p=0} /##### CELL .*variant-deposited/{p=1} p' dev.txt | sed -n '1,16p;/every reading/,$p' | cut -c1-300; date -u
```

```
cell 29 9 s
peak MB 921.65234375
1017:outcome by the criterion: partially_reproduced over the supported readings with R2 (adopted); reproduced with R1 or R2; reproduced if any listed reading may count
1063:outcome by the criterion: partially_reproduced over the supported readings with R2 (adopted); partially_reproduced with R1 or R2; reproduced if any listed reading may count
1101:outcome by the criterion: reproduced over the supported readings with R2 (adopted); reproduced with R1 or R2; reproduced if any listed reading may count
1139:outcome by the criterion: reproduced over the supported readings with R2 (adopted); reproduced with R1 or R2; reproduced if any listed reading may count
1181:outcome by the criterion: not_reproduced over the supported readings with R2 (adopted); not_reproduced with R1 or R2; not_reproduced if any listed reading may count
1219:outcome by the criterion: partially_reproduced over the supported readings with R2 (adopted); partially_reproduced with R1 or R2; partially_reproduced if any listed reading may count
1242:outcome by the criterion: not_reproduced over the supported readings with R2 (adopted); not_reproduced with R1 or R2; not_reproduced if any listed reading may count
1269:outcome by the criterion: reproduced over the supported readings with R2 (adopted); reproduced with R1 or R2; reproduced if any listed reading may count
1304:outcome by the criterion: partially_reproduced over the supported readings with R2 (adopted); partially_reproduced with R1 or R2; partially_reproduced if any listed reading may count
1327:outcome by the criterion: reproduced over the supported readings with R2 (adopted); reproduced with R1 or R2; reproduced if any listed reading may count
1355:outcome by the criterion: reproduced over the supported readings with R2 (adopted); reproduced with R1 or R2; reproduced if any listed reading may count
1384:outcome by the criterion: reproduced over the supported readings with R2 (adopted); reproduced with R1 or R2; 
[... 97 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p='build1.py'; s=open(p).read()
a="for d, ty in JOBS:\n    D_ = np.stack("
assert s.count(a)==1
s=s.replace(a,'''DEPA = {(d, ty): np.stack([np.asarray(x[cellof[d][0]][TYPES.index(ty)].samples, float) for x in dec]) for d, ty in JOBS}
rms = {v: np.stack([((DEPA[q] - ACC[v, *q]) ** 2).mean(1) for q in JOBS]).mean(0) ** .5 * 100 for v in ("main", "noref", "filt")}
print("root mean square difference from the deposited accuracies, % points, over all time points:", {v: round(float(np.median(x)), 2) for v, x in rms.items()}, "(median participant); the closest variant is", {v: int(sum(min(rms, key=lambda w: rms[w][i]) == v for i in range(N))) for v in rms}, "of", N, "participants")
print("   by participant", {s: [round(float(rms[v][i]), 2) for v in rms] for i, s in enumerate(SUBS)})
'''+a)
open(p,'w').write(s)
E
PY=~/work/encore-registry/encore-registry/executed/kidder-2025/.venv/bin/python
$PY assemble.py dev.ipynb && $PY runnb.py dev.ipynb dev.txt; grep -n -A1 "root mean" dev.txt; sed -i 's/np\.float64(\([^)]*\))/\1/g' dev.txt; cat $OLDPWD/entries/kidder-2025/requirements.in; sed -n '/claim:fig2-onset/,/outcome/p' dev.txt | head -8
```

```
cell 29 9 s
peak MB 922.66015625
94:root mean square difference from the deposited accuracies, % points, over all time points: {'main': 0.36, 'noref': 0.41, 'filt': 0.86} (median participant); the closest variant is {'main': 19, 'noref': 0, 'filt': 1} of 20 participants
95-   by participant {'sub-01': [0.36, 0.39, 0.8], 'sub-02': [0.37, 0.41, 0.89], 'sub-04': [0.38, 0.41, 0.88], 'sub-05': [0.37, 0.42, 0.84], 'sub-06': [0.3, 0.37, 0.94], 'sub-07': [0.33, 0.37, 0.82], 'sub-08': [0.39, 0.42, 0.82], 'sub-09': [0.4, 0.44, 0.87], 'sub-10': [0.32, 0.38, 0.86], 'sub-11': [0.35, 0.38, 0.76], 'sub-12': [0.41, 1.89, 0.85], 'sub-13': [0.36, 0.38, 0.93], 'sub-14': [0.37, 0.47, 0.89], 'sub-15': [0.36, 0.4, 0.91], 'sub-16': [0.34, 0.36, 0.83], 'sub-18': [0.35, 0.41, 0.93], 'sub-19': [0.34, 0.38, 0.78], 'sub-20': [0.4, 0.44, 0.87], 'sub-21': [1.11, 1.23, 1.04], 'sub-22': [0.32, 0.37, 0.81]}
h5py
imagecodecs
matplotlib
numba
numpy
pandas
requests
scipy
unrar2-cffi
##### CELL 37 code tags=['claim:fig2-onset-similar']
T1 R1 {'asp int': 60, 'asp sil': 55, 'cat int': 50, 'cat sil': 55, 'ani int': 30, 'ani sil': 65} spread 35 within type [30, 10]
T1 R2 {'asp int': 60, 'asp sil': 55, 'cat int': 50, 'cat sil': 55, 'ani int': 65, 'ani sil': 65} spread 15 within type [15, 10]
T2 R1 {'asp int': 65, 'asp sil': 60, 'cat int': 65, 'cat sil': 55, 'ani int': 70, 'ani sil': 65} spread 15 within type [5, 10]
T2 R2 {'asp int': 65, 'asp sil': 60, 'cat int': 65, 'cat sil': 55, 'ani int': 70, 'ani sil': 65} spread 15 within type [5, 10]
outcome by the criterion: reproduced
Shell cwd was reset to 
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; cat > text1.py <<'E'
import nbformat
_o=[c.source for c in nbformat.read('backup/reproduce_kidder_2025.ipynb',4).cells]
T={}; R={}
def sub(i,*prs):
    s=R.get(i,_o[i])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a); s=s.replace(a,b)
    R[i]=s
sub(0,("The derivatives are used for the aspect ratio labels, for comparison, and in the findings.","The derivatives are used for the aspect ratio labels, for comparison, in the findings, and to find out which of the open readings of Figure 5 the authors used."),
 ("`OSF_Stimuli_230515.rar` version 1, sha256 e53bc8de. The paper's code,","`OSF_Stimuli_230515.rar` version 1, sha256 e53bc8de. The sensor positions of FieldTrip's biosemi64 layout, github.com/fieldtrip/fieldtrip at f4be729, for the searchlight. The paper's code,"),
 ("P2 the highest from 50 to 150 ms.","P2 the highest from 50 to 150 ms.\n\n**Which reading decides a claim on Figure 5.** The criterion lists 32 ways of building the linear model, and one of them matching by chance is a weak test. The authors' deposited dissimilarities, betas and Bayes factors show that they used single trials, all pairs of images, z-scored values and the prior called g below. The outcomes rest on those readings, with R2 for starts and ends, as the paper describes periods and R1 takes isolated points for starts and ends. This is an assumption, made after the first round of verification. The result under every reading is printed as well."))
sub(4,("stubby is lower than spiky in every category.","every stubby image is lower than every spiky image of its category. The median image lies at the border between the two groups, but strictly between them only for natural objects: two spiky bodies, one spiky face and one spiky manmade object are lower than the median image of their category. The perimeter here is counted on pixels, so close values may be ordered differently by the measure the stimuli were chosen with."))
R[8]="The pipeline here gives nearly the authors' numbers, for the time courses and for temporal generalization. Of the three variants of preprocessing, the main one (mean reference, no filter) is the closest to the deposited accuracies in 19 of 20 participants. This settles two points on which the Methods and the code differ: the data of the paper were re-referenced to the mean, as in the code, and not filtered, as in the Methods. The shares of cells with evidence in the deposited temporal generalization are also close to those here, so where a share misses a cut-off of the registry, the authors' own data miss it too."
sub(12,("which is the onset of the next image.","which is the onset of the next image. The claims keep the paper's times. A window near the measured offset is tried for the claim on below-chance decoding."))
R[26]="The script divides in the wrong order, which regresses each model on the neural data by itself. The betas in `modelrdm/` come from it. Those in `modelrdm/new/` are a proper joint model. None of the deposited betas includes the pixel model."
T['TEXT_DEPRSA']="""All 20 participants give the same answer for both stimulus types.

- **Trials.** The dissimilarities are multiples of 1/160, so single trials were used (reading i). None are multiples of 1/40, which averages of four trials would give.
- **Median images.** The betas are reproduced to within 1e-7 with all 1326 pairs, a pair of a median and another image having the value 0.5. No pair is left out, which rules out reading b. The 0.5 is not among the readings of the criterion. It is run here as reading m, beside a, in which the median images are a class of their own.
- **Scaling.** The betas are of z-scored values (reading d).
- **Prior.** The files `new_bf_*` match the Bayes factors of reading g, the prior with no interval left out, within 1% at 174 or more of 181 time points, and not those of h. This is also what the Methods say. Older files beside them hold one-sided factors.

These files are for models without the pixel predictor, so that Figure 5 was made the same way is an inference. They say nothing on how the pixel distance was computed (e or f)."""
sub(58,("The ends of decoding move most.","The ends of decoding move most. The code filters each epoch of 0.9 s by itself, on which a high pass at 0.1 Hz is poorly defined; the variant repeats what the code does."))
R[64]="**Result: partially reproduced.** In each map seven or eight of the ten best sensors at 50 to 150 ms are posterior occipital. The number of other sensors with evidence rises to the next bin in three of six maps, and in four with BF > 10. The measure is at its ceiling in the other three maps (both for category, and intact animacy): all 55 other sensors already have evidence at 50 to 150 ms, so the count cannot rise. The outcome therefore partly reflects the measure, which is the registry's. As a share of the accuracy inside the posterior set, the accuracy outside it grows in all six maps (from 0.22 to 0.34 up to 0.37 to 0.45), which agrees with a spread to more sensors but is not part of the criterion."
sub(70,("16 to 19 of 20","15 to 18 of 20"))
sub(73,("0.86 to 0.97","0.87 to 0.98"))
R[76]="**Result: reproduced.** The lateral minus midline measure rises from the first bin to the second for animacy (-1.18 to -0.46) and category (-1.21 to -0.36), and both are above aspect ratio (-0.88) in the second. Midline sensors still lead in all of them, and aspect ratio moves the same way (from -1.62), by about as much. Before dividing by the mean of all sensors the difference rises in 16 of 20 participants for category and in only 10 for animacy, so the shift for animacy is weak. The measure is the registry's."
T['TEXT_NBH']="The choice of the four sensors changes no outcome. Fourteen sensors have a tie for the last place. With ties resolved the other way, or with distances on the cap (33 neighborhoods differ, by one or two sensors), the count behind part (ii) of fig2-searchlight-posterior is three and two of six, and the other claims hold as before."
R[99]="**Result: not reproduced.** The share of off-diagonal cells with evidence is 13.5%, above the 10% the criterion sets for almost none, so its part (i) fails. The 10% is the registry's, not the paper's, and the authors' own deposited accuracies miss it too (12.8%). The outcome means that this threshold is missed. It does not mean that the data here disagree with the authors'. What the paper describes is otherwise present: aspect ratio generalizes least of the three for intact stimuli (27.5% and 28.9% for category and animacy), and almost nothing is left after 500 ms (1.2%). Most of the excess lies within 50 ms of the diagonal: without those cells the share is 8.7%."
R[111]="**Result: not reproduced.** Outside 680 to 800 ms, 15.3% (animacy) and 20.0% (category) of off-diagonal cells have evidence with BF > 1, above the registry's 10%, though both are below aspect ratio (30.1%). The authors' deposited accuracies give 16.4 and 20.6% on the same cells, so the outcome means that the registry's threshold is missed, not that the data here disagree with the authors'. More than 50 ms off the diagonal the shares are 8.5% and 12.0% (9.6 and 12.6% deposited). In the period the paper sets apart the share is lower than elsewhere, 4.6 and 4.8%, so the weak classification it describes there does not stand out."
R[120]="**Result: partially reproduced.** Every dimension has below-chance cells, but no reading places them around 200 ms for all three. At most two dimensions qualify under any reading. For intact aspect ratio the below-chance cells are few and lie elsewhere. The images went off at 100 ms, so the window is also not that of the offset. With windows around 100 ms, which the criterion does not have, aspect ratio qualifies in both stimulus types (50 to 150 ms), animacy does not, and again at most two dimensions do."
T['TEXT_ONESIDED']="With the one-sided factors of the deposited files the outcomes of the six claims on above-chance generalization are the same. The shares are somewhat higher (15.8% for intact aspect ratio). Below-chance decoding cannot be seen with them at all, though the paper reports it."
R[121]="""## Representational similarity (Figure 5)

These claims use the stimulus images from OSF. Two assumptions are added to the readings of the criterion: the images on OSF are those shown, and the silhouettes are their masks (every pixel that is not background), since the silhouette files are not public. The images on OSF are PNG files and those shown were JPG, which is tested under fig5a-pixel-intact.

Readings are labelled by letter: i or j (single or averaged trials), a or b (median images as a class, or left out), c or d (raw or z-scored), e or f (Jaccard distance), g or h (prior), and m for the deposited coding of the median images. Each claim is judged over the readings the deposited files support (iade, iadf, imde, imdf, all with g), with T1 or T2 and with R2. Its result over all readings the criterion lists is printed first.

Reading e is MATLAB's Jaccard distance on pixel values. For the intact images it does not measure overlap: nearly all pixels inside the objects differ, so it equals the share of the picture that either object covers (correlation 0.99998), and it correlates at -0.339 with the overlap of the masks (f)."""
R[126]="**Result: partially reproduced.** Aspect ratio peaks at 95 ms for both stimulus types in every supported reading. That it is the first best model is not robust. For intact stimuli it is best from 70 ms with the pixel distance e and never for long with f. For silhouettes no supported reading with R2 starts within 7 ms of 70: aspect ratio is best from 90 ms at the earliest (reading imde), after two points at which the pixel model is best, and in iade the pixel model leads from 70 ms. By the start of the run at each model's peak, aspect ratio comes first in both types in two of eight readings (imde), which is the criterion's partial result. Taken by the very first time point, category or pixel precedes it for intact stimuli in all of them. The first version of this notebook had the outcome reproduced. That rested on four of 128 readings, which leave out the median images against what the deposited files show, or, with the deposited coding, on one isolated point at 65 ms (R1). With both of the authors' deposited category matrix and dissimilarities no reading matches even in part."
R[129]="**Result: partially reproduced.** Category is the best model at 62 to 98% of the time points from 110 to 425 ms in the supported readings. With the pixel distance e it is best from 105 to 155 ms and from 165 or 170 to 430 ms, close to the paper's 110 to 425 but for a gap of two or three points, which puts the start of the unbroken run outside tolerance. With f the pixel model is ahead until 145 ms and again from 230 ms. Both times match in five of 128 readings, and all five average the trials, which the deposited dissimilarities of all 20 participants rule out. The first version of this notebook had counted them."
R[132]="**Result: reproduced.** In the supported readings aspect ratio has evidence at more than half of the time points from 70 to 220 ms, and its unbroken run ends within 22 ms of 220 in five of eight (200 to 230 ms). In the others it ends at 115, 190 or 255 ms. Over all readings the end is within tolerance in 43 of 128. In iade and iadf the evidence breaks off between 120 and 150 ms."
R[135]="**Result: reproduced.** With the pixel distance e, BF > 10 and the unbroken run, the pixel model has evidence from 140 to 215 ms, against 140 and 210, in both supported readings (iade and imde). With BF > 1 the run is 105 to 240 ms. With mask overlap (f) no reading matches: the evidence is split in two and starts at 60 ms. The outcome rests on e, MATLAB's definition of the Jaccard distance, which for these images measures how much of the picture the two objects cover and not their overlap, as the paper says it does."
T['TEXT_FORMAT']="The format does not change the outcome. Saved as JPG at quality 50 to 95 the distances correlate with those of the PNG files at 0.995 or more, and the pixel model has evidence from 135 to 215 ms with BF > 10. Counting differences up to 5 as equal gives the same. Only when differences up to 10 are taken as equal does the start move to 105 ms and out of tolerance. The JPG files that were shown are not public, so their own values could not be used."
R[138]="**Result: not reproduced.** With four categories, the category model has evidence at 45 to 50% of the time points for silhouettes in the supported readings, and at 33 to 51% over all of them, against a limit of 10%. The highest beta is about 0.08, against 0.19 for intact stimuli. The authors' deposited category matrix has three classes. With it the share falls to 12 to 23% in the supported readings, and to 3 to 23% over all of them, with 12 of 32 under 10% (see the variants below). The difference from the paper is therefore likely to come in large part from the model matrix and not from the EEG data. The outcome stands, as the paper describes four categories."
R[141]="**Result: partially reproduced.** Aspect ratio explains a unique part until 415 ms in one of the eight supported readings with R2 (imdf, BF > 1), against 400 ms, and until 215 to 265 ms in the others. With R1 it is 400 ms in imde. Over all readings the end is within tolerance in 10 of 128. In no reading is aspect ratio the best model until 120 ms, because the pixel model overtakes it. The partial result is fragile: with the authors' deposited dissimilarities it is lost."
R[144]="**Result: not reproduced.** The pixel model starts at 50 to 70 ms, not 105, and is best from 50 to 110 ms, not 150, under every reading. Its median Bayes factor is below that of aspect ratio in 12 of 32 supported rows and 96 of 256 in all. The silhouettes used here are made from the OSF images, which is one possible source of the difference."
R[147]="**Result: reproduced.** By the beta averaged over the trial (b), category leads for intact stimuli and aspect ratio for silhouettes in all four supported readings and in all 32. By counts of time points (a) one of the four supported readings agrees, and about half of all. Category leads in 19 or 20 of 20 participants for intact stimuli and in 7 for silhouettes."
R[150]="**Result: partially reproduced.** For intact stimuli the pixel model does not exceed category in 12 of 16 supported readings (71 of 128 in all). For silhouettes it exceeds aspect ratio in all of them."
R[153]="**Result: reproduced.** Category (intact) and aspect ratio (both types) have evidence by 200 ms under T1 and T2 in all four supported readings and in all 32, with the pixel model included."
R[156]="**Result: reproduced.** All three models differ between stimulus types in every reading. In six of eight supported readings, and 22 of 32 in all, the median time is earliest for aspect ratio, with category and pixel continuing past 200 ms. In the other two (pixel distance f with BF > 1) the pixel model is earlier."
R[159]="**Result: reproduced.** Added to the three models, animacy changes neither the dominant model, nor the unique parts, nor the aspect ratio peak in any reading. It does take over nearly half of the category beta at 215 ms (0.191 to 0.107 in iade)."
R[162]="""With the three-class matrix some of the paper's Figure 5 times come closer. In reading imde category has evidence for silhouettes mainly at 200 to 240 ms, with shorter periods at 65 to 70, 150 to 175 and 250 to 265 ms (the paper: briefly after offset). For intact stimuli category is best from 105 to 415 ms with a break from 150 to 160 ms (the paper: 110 to 425), and aspect ratio from 60 to 100 ms.

The match is not complete. The unique part of aspect ratio in silhouettes lasts until 405 ms (the paper: 400), but with a gap from 290 to 335 ms, and aspect ratio is the best model for silhouettes only at 100 to 105 ms, where the paper has it best from 70 to 120 ms. The pixel model for silhouettes stays earlier and stronger than in the paper. By the criteria the matrix improves no outcome, and two are worse with it. So Figure 5 may have been made with the three-class matrix, but this is not shown.

The authors' own dissimilarities give the same outcomes as those computed here, but for fig5b-aspect-silhouette, whose partial result depends on a single reading."""
T['TEXT_NOREF']="""Two of the 13 outcomes change without the mean reference. In fig3b-animacy-silhouette-time-course the start moves by one sample, from 65 to 70 ms, out of tolerance, so it would be partially reproduced. In fig4-below-chance-at-offset all three dimensions qualify in at least one stimulus type with the window of 200 to 300 ms, so it would be reproduced. The outcomes rest on the mean reference, which the code applies and which fits the deposited accuracies better (see the comparison above).

For Figure 5 the betas with and without the reference correlate over time at 0.99 or more, and the same model has the highest beta at 29 to 31 of 31 time points. The outcomes that depend on a start within a few milliseconds were not judged on this coarser grid."""
sub(165,("| fig5-aspect-first | reproduced |","| fig5-aspect-first | partially reproduced |"),("| fig5a-category-best-intact | reproduced |","| fig5a-category-best-intact | partially reproduced |"),
 ("Silhouettes are made from the images on OSF. Several outcomes rest on cut-offs or readings that the paper does not state.","Silhouettes are made from the images on OSF, and those are PNG files where JPG files were shown. The four sensors of the searchlight are the nearest in the biosemi64 layout, as the paper does not say how they were chosen. Several outcomes rest on cut-offs or readings that the paper does not state. For two claims on temporal generalization (fig4a-aspect-intact-transient and fig4b-animacy-category-silhouette-little) not reproduced means that a 10% cut-off of the registry is missed, which the authors' own deposited data miss too.\n\n**Figure 5.** The outcomes rest on the readings that the authors' deposited files support, single trials, all pairs, z-scored values and a prior with no interval left out, and on unbroken runs for starts and ends. Two claims that match under some other reading are partially reproduced for this reason (fig5-aspect-first and fig5a-category-best-intact). The absence of category in silhouettes is not reproduced with the four categories the paper describes, and comes closer with the three classes of the deposited matrix."))
E
python3 - <<'E'
import re
s=open('/tmp/claude-1001/w/text1.py').read(); print(re.findall(r'.{20}\brather\b.{10}|.{20}—.{10}',s))
E
PY=~/work/encore-registry/encore-registry/executed/kidder-2025/.venv/bin/python
$PY assemble.py dev.ipynb && grep -c "TEXT_" dev.ipynb; sed -n '/three classes; reading imdeg/,/three classes; reading imdfg/p' dev.txt; grep -n "deposited RDMs" dev.txt | head -3; grep -n "neighborhoods that differ" dev.txt; grep -n "##### CELL 16[3-9]\|##### CELL 17" dev.txt
```

```
[]
0
three classes; reading imdeg, BF > 1; periods of two or more time points
   intact     aspect    peak 95 ms | unique [(60, 255), (265, 290), (300, 335), (370, 375), (455, 460)] | best [(60, 100)]
   intact     category  peak 190 ms | unique [(85, 415), (425, 535), (560, 565), (690, 695), (730, 740)] | best [(105, 145), (165, 415), (425, 430), (440, 530), (560, 565), (690, 695), (730, 740)]
   intact     pixel     peak 180 ms | unique [(105, 240), (255, 260), (285, 295)] | best [(150, 160)]
   silhouette aspect    peak 95 ms | unique [(60, 265), (275, 285), (340, 405), (470, 475), (515, 525)] | best [(100, 105)]
   silhouette category  peak 215 ms | unique [(65, 70), (150, 175), (200, 240), (250, 265)] | best []
   silhouette pixel     peak 205 ms | unique [(65, 455)] | best [(70, 95), (110, 455)]
three classes; reading imdfg, BF > 1; periods of two or more time points
1398:                                                  main         three classes        deposited RDMs                  both
1468:category in silhouettes, deposited RDMs
1485:aspect ratio first, deposited RDMs
440:tie neighborhoods that differ from the main ones: 14 of 64, by [1] sensors C1 C3 C5 Oz POz Pz CPz AFz Fz FCz Cz C2 C4 C6
441:cap neighborhoods that differ from the main ones: 33 of 64, by [1, 2] sensors AF7 AF3 F5 F7 FC5 FC1 C5 CP5 CP1 P5 P7 P9 PO7 PO3 Oz POz CPz AF8 AF4 AFz F6 F8 FC6 FC2 FCz C6 CP6 CP2 P6 P8 P10 PO8 PO4
161:##### CELL 17 markdown tags=None
1308:##### CELL 163 markdown tags=None
1311:##### CELL 164 markdown tags=None
1318:##### CELL 165 code tags=['claim:fig5-unique-beyond-pixels']
1331:##### CELL 166 markdown tags=None
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p='text1.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("This settles two points on which the Methods and the code differ: the data of the paper were re-referenced to the mean, as in the code, and not filtered, as in the Methods.","So the data of the paper were most likely re-referenced to the mean, as in the code, and not filtered, as in the Methods.")
r("it is best from 70 ms with the pixel distance e and never for long with f.","it is best from 70 ms with the pixel distance e, and with f not before 600 ms.")
r("(reading imde), after two points at which the pixel model is best, and in iade","(reading imde), after the pixel model at 70 and 75 ms, and in iade")
r("which leave out the median images against what the deposited files show, or, with the deposited coding, on one isolated point at 65 ms (R1).","which leave out the median images against what the deposited files show. With the deposited coding of those images (m) the criterion would be met too, but only with R1, through one isolated point at 65 ms.")
r("but for a gap of two or three points,","but for a gap of one or two time points,")
r("With f the pixel model is ahead until 145 ms and again from 230 ms.","With f it is best from 145 to 230 ms and in short periods after that, with the pixel model ahead before and between them.")
r("the evidence is split in two and starts at 60 ms.","the evidence starts at about 60 ms and breaks off between 150 and 190 ms.")
r("In iade and iadf the evidence breaks off between 120 and 150 ms.","In iade and iadf there is no evidence between 120 and 150 ms.")
open(p,'w').write(s)
E
R=~/work/encore-registry/encore-registry; PY=$R/executed/kidder-2025/.venv/bin/python; $PY assemble.py dev.ipynb && cp dev.ipynb $R/entries/kidder-2025/reproduce_kidder_2025.ipynb; cd $R
python3 - <<'E'
p='entries/kidder-2025/README.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("from about 70 ms, with a peak at about 95 ms. | Reproduced |","from about 70 ms, with a peak at about 95 ms. | Partially reproduced |")
r("until about 225 ms after its offset (425 ms after onset). | Reproduced |","until about 225 ms after its offset (425 ms after onset). | Partially reproduced |")
r("reasoning and the differences from the paper's method.\n","""reasoning and the differences from the paper's method.

For two claims on temporal generalization (aspect ratio in intact stimuli, animacy and category in silhouettes)
"not reproduced" means that a 10% cut-off set by the registry is missed. The authors' own deposited accuracies
miss it too. The claims on Figure 5 are judged over the ways of building the linear model that the authors'
deposited files support. The absence of category in silhouettes fails with the four categories the paper
describes, and comes closer with the three classes of the deposited category matrix.
""")
r("accuracies against those computed here. They passed,","accuracies against those computed here. The deposited dissimilarities, betas and Bayes factors were also\nused to find how the linear model of Figure 5 was set up. The checks passed,")
r("which are on OSF (node c9wqt) and not in the dataset.","which are on OSF (node c9wqt) and not in the dataset.\nThe searchlight uses the sensor positions of FieldTrip's biosemi64 layout.")
r("takes about 40 minutes","takes about 50 minutes")
open(p,'w').write(s)
p='entries/kidder-2025/entry.yaml'; s=open(p).read(); r("runtime_minutes: 40","runtime_minutes: 50"); open(p,'w').write(s)
E
python tools/entry.py check entries/kidder-2025 2>&1 | tail -15; git status --short | grep -v '^??'; date -u
```

```
0 error(s)
 M entries/kidder-2025/README.md
 M entries/kidder-2025/entry.yaml
 M entries/kidder-2025/objspace.py
 M entries/kidder-2025/reproduce_kidder_2025.ipynb
Wed Dec 30 05:35:07 UTC 2026
```

**Agent**

The entry passes its checks. I'm starting the full clean run and writing the attempt record in the same step.

**Agent calls Bash**

```bash
python tools/entry.py all entries/kidder-2025 > $TMPDIR/w/run.log 2>&1; tail -5 $TMPDIR/w/run.log; cat executed/kidder-2025/result.json; date -u
```

**Agent calls Write**

```json
{
 "file_path": "/tmp/claude-1001/w/record.py",
 "content": "import yaml, re\nP = \"attempts/kidder-2025-01.yaml\"\nd = yaml.safe_load(open(\"/tmp/claude-1001/w/record0.yaml\"))\nO = {o[\"claim\"]: o for o in d[\"outcomes\"]}\nF = d[\"findings\"]\n\nd[\"inputs\"].append(dict(what=\"The sensor positions of FieldTrip's biosemi64 layout (template/layout/biosemi64.lay), which the paper's code loads, for the neighborhoods of the searchlight.\",\n                        source=\"https://github.com/fieldtrip/fieldtrip at commit f4be72970ce6468087e0d9f7e031be6ec3381a86\"))\n\n# ---------------------------------------------------------------- outcomes\nNBH = \"The paper does not say how the four sensors were chosen. They are the sensor and its three nearest in the biosemi64 layout, as the criterion says. At 14 sensors two others tie for the last place, and the first in channel order is taken, which is an assumption. The other choice, and distances on the cap in three dimensions, are shown as variants and give the same outcomes.\"\nfor c in (\"posterior\", \"lower\", \"modulated\"):\n    o = O[\"fig2-searchlight-\" + c]; o[\"deviations\"] = [x for x in o[\"deviations\"] if not x.startswith(\"The four sensors\")] + [NBH]\nfor c in (\"similar\", \"shift\"): O[\"fig2-topography-\" + c][\"deviations\"].append(NBH)\n\ndef notes(c, s): O[c][\"notes\"] = s\nO[\"fig2-peak-latency\"][\"notes\"] = O[\"fig2-peak-latency\"][\"notes\"].replace(\"so the means over types are 95, 122.5 and 112.5.\", \"so the means over types are 95, 122.5 and 112.5, the last exactly on the edge of its tolerance.\")\nassert \"edge\" in O[\"fig2-peak-latency\"][\"notes\"]\nnotes(\"fig2-searchlight-posterior\", \"In the six maps seven or eight of the ten best sensors at 50 to 150 ms are posterior occipital. The number of other sensors with evidence rises from that bin to the next in three of six maps (four of six with BF > 10). In the other three (category in both types, intact animacy) or with BF > 1 it is already 55 of 55, so it cannot rise, and the outcome partly reflects the registry's measure. As a share of the accuracy inside the posterior set, the accuracy outside it grows in all six maps (from 0.22 to 0.34 up to 0.37 to 0.45). With distances on the cap two of six maps rise.\")\nO[\"fig2-searchlight-posterior\"][\"notes\"] = O[\"fig2-searchlight-posterior\"][\"notes\"].replace(\"intact animacy) or with BF > 1 it is\", \"intact animacy) it is\")\nnotes(\"fig2-searchlight-lower\", \"Best sensor against whole head per time point 55.5 and 57.1%, 59.3 and 62.3% (aspect ratio), 31.5 and 35.1%, 29.6 and 31.4% (category), 57.5 and 60.8%, 54.5 and 55.8% (animacy). The same holds in 100 ms bins.\")\nnotes(\"fig2-searchlight-modulated\", \"All three directions hold under both readings. At 50 to 150 ms 18, 15 and 18 of 20 participants go the stated way for aspect ratio, category and animacy.\")\nnotes(\"fig2-topography-similar\", \"Spearman correlations of the nine pairs of maps are 0.87 to 0.98 at 50 to 150 ms, and all are above 0.5 until 450 ms.\")\nnotes(\"fig2-topography-shift\", \"Lateral minus midline goes from -1.18 to -0.46 for animacy and from -1.21 to -0.36 for category, and is -0.88 for aspect ratio in the second bin. Midline sensors still lead everywhere, and aspect ratio also rises (from -1.62), by about as much. Before dividing by the mean of all sensors it rises in 16 of 20 participants for category and in 10 for animacy, so the shift for animacy is weak.\")\nO[\"fig3b-animacy-silhouette-time-course\"][\"notes\"] += \" Without the mean reference the start is 70 ms, one sample later and out of tolerance, and the outcome would be partially_reproduced.\"\nnotes(\"fig4a-aspect-intact-transient\", \"The share of off-diagonal cells with evidence is 13.5%, over the registry's 10%, so part (i) fails. The authors' deposited accuracies give 12.8% and miss the cut-off too. The outcome means that the registry's threshold is missed, not that the data here disagree with the authors'. Aspect ratio has the smallest share (27.5% for category, 28.9% for animacy), and 1.2% of cells with both times after 500 ms have evidence, which agrees with the paper. Without cells within 50 ms of the diagonal the share is 8.7%, and under T2 7.6%. With one-sided Bayes factors, as deposited, it is 15.8%.\")\nnotes(\"fig4b-animacy-category-silhouette-little\", \"Outside 680 to 800 ms 15.3% (animacy) and 20.0% (category) of off-diagonal cells have evidence under T1, below aspect ratio (30.1%) and above the registry's 10%. The authors' deposited accuracies give 16.4 and 20.6% on the same cells and miss the cut-off too. The outcome means that the registry's threshold is missed, not that the data here disagree with the authors'. In the period left out the shares are 4.8 and 4.6%, so the weak period at 480 to 600 ms after 200 ms does not stand out. More than 50 ms from the diagonal the shares are 8.5 and 12.0%, and under T2 all off-diagonal cells give 9.4 and 12.5%.\")\nO[\"fig4-below-chance-at-offset\"][\"notes\"] += \" With windows around 100 ms (50 to 150 and 100 to 200) at most two dimensions meet the conditions too. Without the mean reference all three dimensions meet them in at least one stimulus type with the window of 200 to 300 ms, and the outcome would be reproduced.\"\n\nREADS = \"The linear model is judged over the readings that the authors' deposited files support for all 20 participants and both stimulus types: single trials, all 1326 pairs, z-scored values, and the prior with no interval left out (g). Median images are a class of their own (a) or have the value 0.5 (m), as in the deposited aspect ratio matrix, which the criterion does not list. The files are for models without the pixel predictor, so that Figure 5 was made the same way is an assumption. Both Jaccard distances (e and f) and both thresholds are run. All readings the criterion lists are shown.\"\nR2 = \"For starts and ends the unbroken run (R2) is adopted, as the paper describes periods and R1 takes isolated points for starts and ends. R1 is shown.\"\ntimed = {\"fig5-aspect-first\", \"fig5a-category-best-intact\", \"fig5a-aspect-unique-intact\", \"fig5a-pixel-intact\", \"fig5b-aspect-silhouette\", \"fig5b-pixel-silhouette\"}\nfor c, o in O.items():\n    if c.startswith(\"fig5\"):\n        o[\"deviations\"] = [x.replace(\"Assumes that the images on OSF are those shown\", \"Assumes that the images on OSF are those shown, though those are PNG files and JPG files were shown,\") for x in o[\"deviations\"] if not x.startswith((\"Rests on one of the readings\", \"All readings of the criterion are shown\"))] + [READS] + ([R2] if c in timed else [])\n        o[\"assumed\"] = True\n\no = O[\"fig5-aspect-first\"]; o[\"outcome\"] = \"partially_reproduced\"; o[\"measured\"] = [70, 95]\nnotes(\"fig5-aspect-first\", \"The peak is at 95 ms for both types in every supported reading. The start is not robust. For intact stimuli aspect ratio is best from 70 ms with pixel distance e. For silhouettes it is best from 90 ms at the earliest (imde), and the pixel model leads before that. By the start of the run at each model's peak, aspect ratio comes first in both types in 2 of 8 adopted readings (imde), which is the criterion's partial result. The criterion would be met in 4 of 128 listed readings, all of which leave out the median images against what the deposited files show, and in imde with R1, through one isolated point at 65 ms. With both the deposited category matrix and the deposited dissimilarities no reading matches even in part. Measured values are for intact stimuli (imde).\")\no = O[\"fig5a-category-best-intact\"]; o[\"outcome\"] = \"partially_reproduced\"; o[\"measured\"] = [170, 430]\nnotes(\"fig5a-category-best-intact\", \"Category is the best model at 62 to 98% of the time points from 110 to 425 ms in the supported readings. In iade it is best from 105 to 155 and from 170 to 430 ms, and the gap puts the start of the unbroken run out of tolerance. Five of 128 listed readings match both times, for example 100 to 430 ms (jade, T2, R2), and all five average the trials of a run, which the deposited dissimilarities of all 20 participants rule out. Measured values are for iade, T1, R2.\")\nnotes(\"fig5a-aspect-unique-intact\", \"5 of 8 adopted readings end within 22 ms of 220 (200 to 230 ms), among them iade with T1, at 200 ms. The others end at 115, 190 and 255 ms. Evidence at more than half of 70 to 220 ms holds in all of them. In iade and iadf there is no evidence between 120 and 150 ms. Over all listed readings 43 of 128 match.\")\nnotes(\"fig5a-pixel-intact\", \"With pixel distance e, T2 and R2 the pixel model has evidence from 140 to 215 ms (iade and imde). With T1 it is 105 to 240 ms. With mask overlap (f) no reading matches. Over all listed readings 17 of 128 match, all with e. For the intact images e equals the share of the picture that either object covers (r 0.99998), not their overlap. The outcome is the same with the images saved as JPG at quality 50 to 95 (135 to 215 ms) and with differences up to 5 counted as equal, and is lost when differences up to 10 are.\")\nO[\"fig5a-pixel-intact\"][\"deviations\"].append(\"T2 (BF > 10) is adopted, as T1 gives an earlier start. The paper does not settle which threshold is meant.\")\nnotes(\"fig5b-category-absent-silhouette\", \"With the four categories of the paper, category has evidence at 45 to 50% of the time points under T1 in the supported readings, and at 33 to 51% over all listed ones (limit 10%). The highest mean beta is about 0.08, against 0.19 for intact stimuli. With the authors' deposited category matrix, which joins manmade and natural objects, the share is 12 to 23% in the supported readings and 3 to 23% over all, with 12 of 32 under 10%. The difference from the paper probably comes in large part from the model matrix and not from the EEG data. The outcome stands, as the paper describes four categories.\")\nnotes(\"fig5b-aspect-silhouette\", \"Aspect ratio has unique evidence until 415 ms in 1 of 8 adopted readings (imdf, T1), and until 215 to 265 ms in the others. With R1 it is 400 ms in imde with T2. Over all listed readings 10 of 128 end at 360 to 440 ms. In none is it the best model until 108 to 132 ms, since the pixel model overtakes it earlier. The partial result is fragile and is lost with the authors' deposited dissimilarities.\")\nnotes(\"fig5b-pixel-silhouette\", \"The pixel model has evidence from 50 to 70 ms and is best from 50 to 110 ms under every reading, against 105 and 150 ms. Its median Bayes factor is lower than that of aspect ratio in 12 of 32 supported rows and 96 of 256 in all. The silhouettes were rebuilt from the intact images, which may differ from those used.\")\nnotes(\"fig5-dominant-model\", \"By the mean beta over 0 to 800 ms both parts hold in all 4 supported readings and all 32 listed ones (iade, intact 0.0472 for category and 0.0087 for aspect ratio, silhouettes 0.0185 and 0.0247). By the number of time points both hold in 1 of 4, and in 17 (T1) and 16 (T2) of 32. Category leads in 19 or 20 of 20 participants for intact stimuli and in 7 for silhouettes.\")\nnotes(\"fig5-pixel-not-above-dominant\", \"For intact stimuli the pixel model does not exceed category in 12 of 16 supported readings (71 of 128 listed). For silhouettes it exceeds aspect ratio in all (iade, mean beta 0.0617 against 0.0247).\")\nnotes(\"fig5-unique-beyond-pixels\", \"Category (intact) and aspect ratio (both types) have evidence by 200 ms under T1 and T2 in all 4 supported and all 32 listed readings.\")\nnotes(\"fig5c-betas-differ\", \"All three models differ in every reading. In 6 of 8 supported readings (22 of 32 listed) the order and the evidence after 200 ms also hold. In iade under T1 the median times are 142.5 (aspect ratio), 287.5 (category) and 250 ms (pixel). In iadf and imdf under T1 pixel is earlier (175 against 202.5 in iadf).\")\nnotes(\"fig5-animacy-model-same\", \"With animacy added to the three models, the dominant model, the unique parts and the aspect ratio peak are unchanged in all 4 supported and all 32 listed readings. Without the pixel model they are unchanged in 4 of 4 and 28 of 32. Animacy takes nearly half of the category beta at 215 ms in intact stimuli (0.191 to 0.107 in iade).\")\nO[\"fig2-all-dimensions-decodable\"][\"deviations\"].append(\"The Methods do not mention a re-reference and the code has one. The mean reference is used, as the claims file says. The deposited accuracies are closer to it than to the version without it, or with the filters of the code, in 19 of 20 participants.\")\n\n# ---------------------------------------------------------------- findings (order kept, new ones at the end)\ni = next(k for k, f in enumerate(F) if f[\"statement\"].startswith(\"The stimulus images, their silhouettes\")); F[i][\"statement\"] = F[i][\"statement\"].replace(\"The intact images are on OSF (c9wqt); the silhouettes are not public.\", \"The intact images are on OSF (c9wqt) as PNG files, where the events files name JPG files. The silhouettes are not public.\"); assert \"PNG\" in F[i][\"statement\"]\ni = next(k for k, f in enumerate(F) if f[\"statement\"].startswith(\"Figure 5 may have been made\")); F[i][\"statement\"] = \"Figure 5 may have been made with a category model of three classes (bodies, faces, inanimate objects) and not the four categories of the text. With the deposited three-class matrix category has evidence in silhouettes at 12 to 23% of the time points, mainly after 200 ms, against 45 to 50% with four categories, which is closer to the near absence the paper reports. Other times of the figure do not improve. Question for the authors: which category matrix was used for Figure 5?\"\ni = next(k for k, f in enumerate(F) if f[\"statement\"].startswith(\"Questions for the authors on Figure 5\")); F[i][\"statement\"] = \"Questions for the authors on Figure 5: how was the pixel model computed (which pixel values, and what background for the silhouettes), and was the model with the pixel predictor set up like the deposited ones without it? Those use single trials, z-scored values, the value 0.5 for pairs of a median and another image, and a prior with no interval left out. The readings change the periods at which each model is best, so several outcomes rest on the choice.\"\nF.append(dict(kind=\"other\", about=\"paper\", statement=\"The Methods say that the Jaccard distance between pixel values identified the amount of pixel overlap between images. For the intact images MATLAB's Jaccard distance does not measure overlap. Nearly all pixels inside two objects differ in value, so it equals the share of the picture that either object covers (r 0.99998 over the 1326 pairs) and correlates at -0.34 with the distance between the object masks.\"))\nF.append(dict(kind=\"code_mismatch\", statement=\"The Methods say that no additional preprocessing was done, and the published code re-references to the mean of the 64 channels and sets filters. The deposited accuracies are closest to data with the mean reference and without the filters in 19 of 20 participants, so the re-reference was probably used and is missing from the Methods.\"))\n\n# ---------------------------------------------------------------- round 1\nrep = open(\"transcripts/kidder-2025/verifier-1-report.md\").read()\nrow = {m[1]: (m[2], m[3]) for m in re.finditer(r\"^\\| (fig\\S+) \\| (\\S+?)(?:, fragile)? \\| (.+) \\|$\", rep, re.M)}\nassert set(row) == set(O)\nPB = {  # what the report's problem list adds for the claim, closely paraphrased\n\"fig5-aspect-first\": \" (Problem 1) The code returns reproduced from 4 of 128 readings (all ibde, R1), while the same cell prints that aspect ratio is the first best model in 0 of 128, which contradicts the claim's own statement. All four leave the median images out. The deposited aspect ratio matrix keeps those pairs at 0.5, and cell 25 matches the deposited joint betas using it on all 1326 pairs. If reading (b) is excluded, the strict criterion would give not_reproduced. Any conclusion should state both facts.\",\n\"fig5a-category-best-intact\": \" (Problem 2) All five passing readings use averaged trials (j). Cell 26 itself concludes that the authors used single trials. That inference was checked for one participant and one stimulus type only (sub-02, intact).\",\n\"fig5a-pixel-intact\": \" (Problem 3) Reading (e) counts exactly equal pixel values, computed on OSF PNG files. The events file shows that JPGs were presented, and compression could change exact equality. Readings (e) and (f) correlate at -0.339, so (e) is not measuring mask overlap. The notebook states the assumption that the images are the same, but does not mention the format difference or test its effect.\",\n\"fig2-searchlight-posterior\": \" (Problem 4) The claims file asks for the three nearest sensors in the biosemi64 layout. The helper uses 3D cap distances and credits that choice to the claims file. 37 of 64 neighborhoods differ from FieldTrip's biosemi64.lay, usually by one sensor, and 14 sensors have ties for the last place, broken by channel order. The counts in part (ii) are the most exposed. This should be rerun or stated as an assumption. (Problem 5) The measure of part (ii) is at ceiling. Three maps already have 55 of 55 outside sensors with evidence at 50 to 150 ms, so they cannot increase. Partially reproduced therefore partly reflects the measure. Under BF > 10, 4 of 6 maps increase.\",\n\"fig4a-aspect-intact-transient\": \" (Problem 6) The authors' own deposited matrices also exceed the cut-off over all off-diagonal cells (12.8%). Not reproduced here means the registry's threshold is missed, not that the data disagree with the authors'. The write-up must say so. Leaving out cells within 50 ms of the diagonal gives 8.7%. (Problem 10) The deposited temporal generalization Bayes factors are one-sided. The notebook runs that variant only for decoding and this claim.\",\n\"fig4b-animacy-category-silhouette-little\": \" (Problem 6) The authors' own deposited matrices also exceed the cut-off over all off-diagonal cells (16.2% and 13.2%), a figure that includes the 680 to 800 ms cells the criterion leaves out. Not reproduced here means the registry's threshold is missed, not that the data disagree with the authors'. The write-up must say so. Leaving out cells within 50 ms of the diagonal gives 12.0% and 8.5% for category and animacy.\",\n\"fig5b-category-absent-silhouette\": \" (Problem 7) The deposited category matrix has three classes, not four. With it, the T1 share falls from 38 to 46% to 3 to 17%. The failure is probably due to the model matrix and not the EEG data. The outcome stands, because the paper describes four categories, but this must accompany it.\",\n\"fig4-below-chance-at-offset\": \" (Problem 9) Images were shown for 100 ms with a 100 ms gap, so the offset at 200 ms windows actually mark the next image's onset. No window near 100 ms was tried.\",\n\"fig5b-aspect-silhouette\": \" (Problem 8) Cell 123 overstates the match to Figure 5. Aspect ratio until 400 ms omits a gap from 260 to 350 ms. In the same variant, aspect ratio is the best silhouette model only at 100 to 105 ms, unlike the paper.\",\n}\nS4 = \"The verifier's problem 4 also applies here (neighborhoods from cap distances and not from the biosemi64 layout).\"\nSUPT = \"Outcome unchanged. The outcome is now judged over the readings that the deposited files support for all participants, with every listed reading shown beside them.\"\nNB = \"Outcome unchanged. (Problem 4) The searchlight now uses the biosemi64 layout, and the numbers are updated. Both ways of breaking ties and the cap distances are compared, and all give the same outcome.\"\nONE = \" (Problem 10) The one-sided Bayes factors are now run for this claim too, and the outcome is the same.\"\nRS = {\n\"fig2-peak-latency\": \"Outcome unchanged. The notes now say that category lies on the edge of the tolerance.\",\n\"fig2-decoding-offset\": \"No change to the outcome. (Problem 11) The notebook and the helper now say that the filtered variant filters each epoch of 0.9 s by itself, as the code does, and that a 0.1 Hz high pass is poorly defined on it.\",\n\"fig2-searchlight-posterior\": NB + \" Part (ii) holds in three of six maps with the layout and in two with the cap distances. The choice between tied sensors is stated as an assumption. (Problem 5) The notebook and notes say that three maps are at the ceiling and that the outcome partly reflects the measure. A graded measure without a ceiling is added, and it rises in all six maps.\",\n\"fig2-searchlight-lower\": NB, \"fig2-searchlight-modulated\": NB, \"fig2-topography-similar\": NB,\n\"fig2-topography-shift\": NB + \" With the layout the shift for animacy is weaker, and before dividing by the mean of all sensors it holds in 10 of 20 participants, which the notebook says.\",\n\"fig3b-animacy-silhouette-time-course\": \"Outcome unchanged. The variant without the mean reference, which the verifier asked for, moves the start by one sample to 70 ms, out of tolerance. The notes say so.\",\n\"fig4a-aspect-intact-transient\": \"Outcome unchanged. (Problem 6) The conclusion, the notes, the summary and the README now say that the registry's threshold is missed and that the authors' own deposited data miss it too. (Problem 10) The one-sided variant is now run for all claims on above-chance generalization, and no outcome changes.\",\n\"fig4b-animacy-category-silhouette-little\": \"Outcome unchanged. (Problem 6) The deposited shares are now also given without the 680 to 800 ms cells (16.4% for animacy and 20.6% for category), and the conclusion, the notes, the summary and the README say what the outcome means.\" + ONE,\n\"fig4b-aspect-silhouette-stable\": \"Outcome unchanged.\" + ONE, \"fig4a-animacy-intact-generalizes\": \"Outcome unchanged.\" + ONE, \"fig4a-category-intact-generalizes\": \"Outcome unchanged.\" + ONE, \"fig4-stability-reverses\": \"Outcome unchanged.\" + ONE,\n\"fig4-below-chance-at-offset\": \"Outcome unchanged. (Problem 9) Windows of 50 to 150 and 100 to 200 ms are added as a variant, and at most two dimensions qualify with them too. Without the mean reference all three qualify under one reading, which the notes say.\",\n\"fig5-aspect-first\": \"Changed from reproduced to partially_reproduced. (Problem 1) The deposited dissimilarities, betas and Bayes factors were checked for all participants and both stimulus types. They show single trials, all pairs, z-scored values and the prior with no interval left out, so reading b is no longer adopted. The outcome is judged over the supported readings with the unbroken run for the start. There the criterion's partial result holds in 2 of 8 readings, both with the deposited coding of the median images, which is now run. The conclusion states that the full match rests on readings the files contradict or on an isolated point, and which model is best first, with its time, is printed for each type.\",\n\"fig5a-category-best-intact\": \"Changed from reproduced to partially_reproduced. (Problem 2) The check of trial averaging now covers all 20 participants and both stimulus types, and all used single trials. The readings with averaged trials are shown but no longer decide the outcome.\",\n\"fig5a-aspect-unique-intact\": SUPT,\n\"fig5a-pixel-intact\": \"Outcome unchanged. (Problem 3) The format difference is stated, and the claim is tested with the images saved as JPG at four qualities and with small differences counted as equal. The outcome holds in all of these but the one that counts differences up to 10 as equal. The notebook and the notes now say that reading e measures the area the two objects cover and not their overlap. This is also recorded as a finding about the paper.\",\n\"fig5b-category-absent-silhouette\": \"Outcome unchanged. (Problem 7) The conclusion, the notes, the summary and the README now say that the difference probably comes in large part from the model matrix. With the prior the deposited files support, the three-class share is 12 to 23%, still above the limit, and the notebook says so.\",\n\"fig5b-aspect-silhouette\": SUPT + \" (Problem 8) The text on the variant is corrected. It gives the gap and the short period at which aspect ratio is best, and says that the match with the paper is not complete.\",\n\"fig5b-pixel-silhouette\": SUPT, \"fig5-dominant-model\": SUPT + \" (Problem 12) The tables and the figure now show both pixel distances under the same labels.\",\n\"fig5-pixel-not-above-dominant\": SUPT, \"fig5-unique-beyond-pixels\": SUPT, \"fig5c-betas-differ\": SUPT, \"fig5-animacy-model-same\": SUPT,\n}\nCR = \"Outcome unchanged. The variant without the mean reference, which the verifier asked for, is now run for this claim and gives the same outcome.\"\nres = []\nfor c in O:\n    out, why = row[c]; agree = out == yaml_old[c] if (yaml_old := {o[\"claim\"]: o[\"outcome\"] for o in yaml.safe_load(open(\"/tmp/claude-1001/w/record0.yaml\"))[\"outcomes\"]}) else None\n    if c == \"fig2-peak-latency\": why = \"Reproduced, fragile. \" + why\n    if c in (\"fig2-searchlight-lower\", \"fig2-searchlight-modulated\", \"fig2-topography-similar\", \"fig2-topography-shift\"):\n        why += \" (Problem 4) The helper's neighborhoods use 3D cap distances and not the biosemi64 layout. The large effects probably survive.\"\n    res.append(dict(claim=c, agrees=agree, outcome=out, reason=why.replace(\"–\", \" to \") + PB.get(c, \"\"), response=RS.get(c, CR if c.startswith((\"fig3\", \"fig4\")) else \"No change.\")))\nd[\"verifications\"] = [dict(date=\"2026-12-30\", kind=\"agent\", by=\"Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)\",\n    reviewed=\"The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's text. The verifier tested the helper's functions on synthetic data and read the archive's file listing. It did not re-run the notebook. Cell numbers in its reasons are those of the notebook it was given. Its report is transcripts/kidder-2025/verifier-1-report.md.\", results=res)]\nyaml.safe_dump(d, open(P, \"w\"), sort_keys=False, width=105, allow_unicode=True)\nt = open(P).read(); print(\"agrees false:\", [r[\"claim\"] for r in res if not r[\"agrees\"]]); print(\"banned:\", re.findall(r\".{15}\\brather\\b.{5}|.{15}—.{5}\", t)); print({x: sum(o[\"outcome\"] == x for o in O.values()) for x in (\"reproduced\", \"partially_reproduced\", \"not_reproduced\")})\n"
}
```

```
Installed kernelspec registry-kidder-2025 in executed/kidder-2025/.venv/share/jupyter/kernels/registry-kidder-2025
0 error(s)
pass  reproduce_kidder_2025.ipynb  (2783 s)
{
 "entry": "kidder-2025",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_kidder_2025.ipynb",
   "ok": true,
   "seconds": 2783,
   "error": null
  }
 ]
}
Wed Dec 30 06:22:00 UTC 2026
```

```
File created successfully at: /tmp/claude-1001/w/record.py (file state is current in your context — no need to Read it back)
```

**Agent**

The full run passed in 46 minutes. I'll check that its outputs match the numbers I wrote from, then write the record.

**Agent calls Bash**

```bash
cd $TMPDIR/w; R=~/work/encore-registry/encore-registry; PY=$R/executed/kidder-2025/.venv/bin/python
cp $R/attempts/kidder-2025-01.yaml record0.yaml
$PY - <<'E'
import json
def outs(p): 
    r=[]
    for c in json.load(open(p))['cells']: r.append(''.join(''.join(x.get('text','')) for x in c.get('outputs',[]) if x.get('name')=='stdout'))
    return r
E=outs('executed/kidder-2025/reproduce_kidder_2025.ipynb')
import re
D=open('dev.txt').read(); D=re.split(r'\n##### CELL \d+ .*\n','\n'+D)[1:]
n=lambda s: re.sub(r'np\.\w+\(([^)]*)\)',r'\1',s).strip()
print(len(E),len(D))
for i,(a,b) in enumerate(zip(E,D)):
    if a and n(a)!=n(b):
        A,B=n(a).splitlines(),n(b).splitlines(); x=[(p,q) for p,q in zip(A,B) if p!=q]; print(i,len(A),len(B),len(x),[ (p[:160],q[:160]) for p,q in x[:2]])
E
python3 record.py && cd $R && python tools/entry.py check entries/kidder-2025 | tail -5; python tools/entry.py all entries/kidder-2025 2>&1 | tail -4; python tools/claims_check.py claims/kidder-2025.yaml 2>&1 | tail -3; git diff --stat
```

```
182 182
1 21 1 1 [("sub-01 {'load': 25, 'decode': 187, 'rdm': 548} s", '20 participants in 0.1 minutes')]
180 45 45 1 [('notebook time 46.2 minutes', 'notebook time 0.7 minutes')]
agrees false: ['fig5-aspect-first', 'fig5a-category-best-intact']
banned: []
{'reproduced': 27, 'partially_reproduced': 8, 'not_reproduced': 4}
0 error(s)
0 error(s)
pass  reproduce_kidder_2025.ipynb  (2783 s, reused)
reused the executed copies of 2026-12-30 06:22 UTC: nothing the run reads has changed since (hash a2df9d44537f). Nothing was executed and no environment was built; --fresh runs it again.
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.

 attempts/kidder-2025-01.yaml                    | 1052 +++++++++++++------
 entries/kidder-2025/README.md                   |   16 +-
 entries/kidder-2025/entry.yaml                  |    2 +-
 entries/kidder-2025/objspace.py                 |   68 +-
 entries/kidder-2025/reproduce_kidder_2025.ipynb | 1267 +++++++++++++++--------
 5 files changed, 1622 insertions(+), 783 deletions(-)
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
import json,base64
k=0
for i,c in enumerate(json.load(open('executed/kidder-2025/reproduce_kidder_2025.ipynb'))['cells']):
    for x in c.get('outputs',[]):
        if 'image/png' in x.get('data',{}): open(f'fig{i}.png','wb').write(base64.b64decode(x['data']['image/png'])); print(i)
        if x.get('name')=='stderr': print(i,'stderr',''.join(x['text'])[:200])
E
cd ~/work/encore-registry/encore-registry; grep -n "claim: fig5-aspect-first" -A32 attempts/kidder-2025-01.yaml | head -90; tail -30 attempts/kidder-2025-01.yaml; git status --short | grep -v '^??'; git status --short --ignored | grep -i kidder
```

```
32
65
88
103
133
447:- claim: fig5-aspect-first
448-  outcome: partially_reproduced
449-  notebook: reproduce_kidder_2025.ipynb
450-  output: claim:fig5-aspect-first
451-  measured:
452-  - 70
453-  - 95
454-  assumed: true
455-  notes: The peak is at 95 ms for both types in every supported reading. The start is not robust. For intact
456-    stimuli aspect ratio is best from 70 ms with pixel distance e. For silhouettes it is best from 90 ms at
457-    the earliest (imde), and the pixel model leads before that. By the start of the run at each model's peak,
458-    aspect ratio comes first in both types in 2 of 8 adopted readings (imde), which is the criterion's partial
459-    result. The criterion would be met in 4 of 128 listed readings, all of which leave out the median images
460-    against what the deposited files show, and in imde with R1, through one isolated point at 65 ms. With both
461-    the deposited category matrix and the deposited dissimilarities no reading matches even in part. Measured
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/w; python3 - <<'E'
p='record.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1; s=s.replace(a,b)
r("which is the criterion's partial result. The criterion would","which is the criterion's partial result. Both have the deposited coding of the median images (m). With the listed reading a alone neither the full nor the partial result holds in the supported readings, and the outcome would be not_reproduced, so it rests on m. The criterion would")
r("both with the deposited coding of the median images, which is now run.","both with the deposited coding of the median images, which is now run. With reading a in its place the strict criterion would give not_reproduced, as the verifier says, and the notes state this.")
open(p,'w').write(s)
E
python3 record.py; cd ~/work/encore-registry/encore-registry; python tools/entry.py check entries/kidder-2025 | tail -2
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig133.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig65.png"
}
```

```
agrees false: ['fig5-aspect-first', 'fig5a-category-best-intact']
banned: []
{'reproduced': 27, 'partially_reproduced': 8, 'not_reproduced': 4}
0 error(s)
```

Result: no output.

Result: no output.

**Agent**

The round-1 revision of `kidder-2025-01` is finished. The notebook ran cleanly from a fresh environment in 46 minutes, and the entry passes its checks with 0 errors. Nothing is committed.

## Outcomes
The totals are now 27 reproduced, 8 partially reproduced and 4 not reproduced, the same outcomes the verifier gave. Two changed from reproduced to partially reproduced:

- **`fig5-aspect-first`**: the 95 ms peak is robust, but aspect ratio being the first best model is not. The partial result depends on the authors' deposited coding of the median images, which the criterion does not list. With the coding the criterion does list, the strict result would be not reproduced; the record says so.
- **`fig5a-category-best-intact`**: every match needed averaged trials. The deposited dissimilarities of all 20 participants, for both stimulus types, come from single trials.

Figure 5 is now judged on the model setup the authors' deposited files support, using unbroken runs for starts and ends. This is recorded as an assumption, because those files cover only the models without the pixel predictor.

## Corrected or added
- **Searchlight:** it now uses the biosemi64 layout. Other tie-breaks and the old distances give the same outcomes. The ceiling in the posterior measure is stated.
- **Image format:** saving the images as JPG does not change `fig5a-pixel-intact`. MATLAB's pixel distance measures the area the two objects cover, not their overlap; this is a new finding.
- **Mean reference:** removing it would change two of the 13 cross-decoding and temporal generalization outcomes, `fig3b-animacy-silhouette-time-course` and `fig4-below-chance-at-offset`. The deposited accuracies fit the mean-referenced, unfiltered data best in 19 of 20 participants, so I kept it. This is also a new finding.
- **10% cut-offs:** the two Figure 4 claims that miss the registry's cut-off now say that the authors' own data miss it too.
- **Three-class category matrix:** the text no longer overstates its match to Figure 5.
- **Other outputs:**
  - one-sided Bayes factors for temporal generalization
  - windows near the real image offset at 100 ms
  - the first best model under each reading
  - all 52 image labels with their aspect ratios

## Not done
- **Figure 5 without the mean reference:** compared at 31 time points only, to stay within the time limit, so its outcomes were not re-judged. The betas correlate at 0.99 or more with the main ones.
- **Presented JPG files and the paper's figures:** neither could be checked, because the files are not public and no figure images were supplied.
- **Question for a reader:** none added. The points raised about the claims file concern the registry's measures or how the data differ from the paper, not a misreading of the paper.

## End of run

49 turns, 105 minutes, $5.72 at API prices, result: success.
