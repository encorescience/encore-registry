# aubonnet-2026 · verifier-1 · run 53142982595

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./\.' | head -50; find . -name '*.py' -o -name '*.ipynb' -o -name '*claims*' | xargs wc
```

```
./reproduce_aubonnet_2026.ipynb
./stats_tests.py
./paper/10.1007-s10548-026-01249-9.supp-10548_2026_1249_MOESM1_ESM.docx
./paper/10.1007-s10548-026-01249-9.txt
./aubonnet-2026.yaml
./prep.py
./source.py
./plots.py
./states.py
   3285   20061 1814224 ./reproduce_aubonnet_2026.ipynb
    168    1521    9791 ./stats_tests.py
    431    2864   21903 ./prep.py
     63     415    3906 ./source.py
     21     142    1279 ./plots.py
    158    1141    8555 ./states.py
   4126   26144 1859658 total
```

**Agent calls Bash**

```bash
cat aubonnet-2026.yaml; cat prep.py
```

```
<persisted-output>
Output too large (92.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/183548bc-4159-40f5-bc19-e11e95b32a89/tool-results/btl1xif6p.txt

Preview (first 2KB):
# Claims for Aubonnet et al. (2026), "What Static Connectivity Misses: Dynamic Alpha-Band Brain
# Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9,
# tested on OPENNEURO:ds003944 and OPENNEURO:ds003947.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read. The article as served by PubMed Central (PMC13569610, JATS flattened to text), with
# Methods, and its supplement (MOESM1, docx), with Figures S1 to S12, Tables S1 to S4 and
# Appendices 1 to 4. The r and p values printed inside Figures S3 to S10 were read from the images.
# No PDF and no image of main Figures 2 to 8 was supplied: the legends were read, but any p or r
# value printed inside those figures was not. Claims resting on them record the paper's stated
# threshold (alpha = 0.05) as a bound, and |r| > 0.5 as its reporting rule.
#
# Code. None is linked ("Analysis scripts are available from the corresponding author upon
# reasonable request"), so none was read. No data file of either dataset was looked at.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat source.py states.py stats_tests.py plots.py
```

```
"""Head model and inverse operator on a template head, giving one 68 x 60 matrix per channel array.

Outside input: MNE's fsaverage template (surfaces, three-shell boundary meshes, Desikan-Killiany labels), fetched by
mne.datasets.fetch_fsaverage from osf.io/3bxqt (version 2) and osf.io/7ve8g (version 4) with MNE's own checksums. The paper used
Brainstorm's "standard template MRI" [Methods, Source Estimation], without naming it.
"""
import prep                                                       # sets the thread limits first
import tempfile, pathlib
import numpy as np


def roi_operators(arrays, montage_pos, ico=3, snr=3.0, subjects_dir=None, solver="openmeeg"):
    """{array: {'flip': W, 'mean': W}}, labels. W (68 x 60) turns average-referenced EEG into 68 region signals.
    Three-shell OpenMEEG model [Methods, Source Estimation], conductivities 1 : 0.0125 : 1 (Brainstorm's default); eLORETA
    [Methods]; sources constrained to the cortical normal [O3, Brainstorm's default]; identity noise covariance and
    regularisation 1/9 (SNR 3) [O3, default]. The boundary meshes have 642 vertices each [standard]. 'flip' is the sign-aligned mean over the region's sources [O3 a], 'mean' the
    plain mean [O3 b]. fsaverage's ico-5 surface has 20484 sources, where the paper has 15,000 [standard]."""
    import mne
    mne.set_log_level("ERROR")
    sd = pathlib.Path(subjects_dir or tempfile.mkdtemp())
[... 390 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import json
nb=json.load(open('reproduce_aubonnet_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- out',list(o.get('data',{}).keys())); print(t[:9000])
E
python3 $TMPDIR/d.py > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 48000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/183548bc-4159-40f5-bc19-e11e95b32a89/tool-results/bzji6x0ab.txt

Preview (first 2KB):
  1575  17117 117965 /tmp/claude-1001/nb.txt

=== [0] markdown
# Aubonnet et al. (2026): static and dynamic alpha-band networks in first-episode psychosis

**Paper.** "What Static Connectivity Misses: Dynamic Alpha-Band Brain Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9.

**Data.** OpenNeuro ds003944, version 1.0.1 (doi:10.18112/openneuro.ds003944.v1.0.1) and OpenNeuro ds003947, version 1.0.1 (doi:10.18112/openneuro.ds003947.v1.0.1). Both are pinned to 1.0.1 because the paper cites that version; it is also the newest. Every file is read from the archive into memory by its version id.

**Text read.** The claims file `claims/aubonnet-2026.yaml` was written from the article on PubMed Central (PMC13569610) and its supplement. Method details it lacks were taken from the same texts, and the helpers cite the passage. The open details O1 to O9 are those listed at its head.

**Abbreviations.** FEP is first-episode psychosis, CTR controls, wPLI the weighted phase lag index, CPL characteristic path length, GCP the global connectivity power (SD of the connectivity values of a window), BNS a brain network state, CV the coefficient of variation.

| Claim | Status | Finding |
|---|---|---|
| `cohort` | tested | Sample of 78 FEP and 60 CTR, 51 medicated and 27 unmedicated |
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*.txt; head -c 60000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

Large outputs; I'll read them in full in pieces.

**Agent calls Read**

```json
{
 "file_path": "aubonnet-2026.yaml",
 "limit": 420
}
```

```
1	# Claims for Aubonnet et al. (2026), "What Static Connectivity Misses: Dynamic Alpha-Band Brain
2	# Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9,
3	# tested on OPENNEURO:ds003944 and OPENNEURO:ds003947.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read. The article as served by PubMed Central (PMC13569610, JATS flattened to text), with
8	# Methods, and its supplement (MOESM1, docx), with Figures S1 to S12, Tables S1 to S4 and
9	# Appendices 1 to 4. The r and p values printed inside Figures S3 to S10 were read from the images.
10	# No PDF and no image of main Figures 2 to 8 was supplied: the legends were read, but any p or r
11	# value printed inside those figures was not. Claims resting on them record the paper's stated
12	# threshold (alpha = 0.05) as a bound, and |r| > 0.5 as its reporting rule.
13	#
14	# Code. None is linked ("Analysis scripts are available from the corresponding author upon
15	# reasonable request"), so none was read. No data file of either dataset was looked at.
16	#
17	# Data the paper used, as it reports them. 138 people from the two OpenNeuro datasets (versions
18	# 1.0.1 of each), retrieved November 29, 2023: 78 with first-episode psychosis (FEP; 23 female) and
19	# 60 controls (CTR; 26 female). FEP is split into medicated (51) and unmedicated (27, being 14
20	# drug-free and 13 drug-naive, Table S1). One 5 min resting EEG with eyes open per person, 60-channel
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "aubonnet-2026.yaml",
 "offset": 421
}
```

```
421	  source: Supplement, Table S3, row 'type'
422	  inferred: From the 'type' row of Table S3; no sentence of the paper comments on it, and the direction
423	    is not given.
424	  statistics:
425	  - about: group (type)
426	    test: repeated measures ANOVA, between-subject effect
427	    statistic: F(1, 134) = 5.920
428	    p: 0.016
429	    n: 138 participants
430	  criterion: Absolute power spectral density by Welch's method, 7 to 13 Hz, of the 68 regional time
431	    series of steps P1 and P2, in an ANOVA with region as the repeated measure and group and array as
432	    between-subject factors, type III sums of squares (Methods, EEG Recordings; Table S3). The paper
433	    does not say how a person is assigned an array; the readings are (a) the channel names, matched
434	    to the two lists in the supplement; (b) the OpenNeuro dataset. Welch segment length is not given;
435	    a standard 2 s with 50% overlap is used. Reproduced when the group effect has p < 0.05. The direction
436	    is reported, not judged.
437	  datasets:
438	  - openneuro-ds003947
439	  - openneuro-ds003944
440	- id: figs1-nbs-lower-connectivity
[... 979 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "prep.py"
}
```

```
1	"""Loading and preprocessing of one recording, source estimation and dynamic connectivity.
2	
3	Where each parameter comes from is said beside it: [Methods, <section>] is the paper, [O1] to [O9] are the open details
4	listed at the head of claims/aubonnet-2026.yaml, [default] is the default of the software the paper names (EEGLAB's
5	clean_rawdata, ICLabel, Brainstorm), and [standard] a standard choice for a detail that should not change a result.
6	"""
7	import os
8	for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
9	    os.environ.setdefault(_k, "1")
10	os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")
11	import io, json, time, urllib.request, warnings, zlib
12	import numpy as np
13	import numba
14	import scipy.signal as ss
15	
16	FS = 250                       # Hz, [standard] every recording is resampled to this before ICA; the band studied is 7-13 Hz
17	BAND = (7.0, 13.0)             # Hz [Methods, Connectivity Computation]
18	WIN, STEP = 0.6, 0.3           # s, 600 ms windows with 50% overlap [Methods, Connectivity Computation]
19	NWIN = 979                     # windows per person [Methods, Connectivity Computation]; the first 979 are kept [O2]
20	NROI = 68
[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
echo $TMPDIR; sed -n 1,420p $TMPDIR/nb.txt | head -c 29000
```

```
/tmp/claude-1001

=== [0] markdown
# Aubonnet et al. (2026): static and dynamic alpha-band networks in first-episode psychosis

**Paper.** "What Static Connectivity Misses: Dynamic Alpha-Band Brain Network States in First-Episode Psychosis", Brain Topography, doi:10.1007/s10548-026-01249-9.

**Data.** OpenNeuro ds003944, version 1.0.1 (doi:10.18112/openneuro.ds003944.v1.0.1) and OpenNeuro ds003947, version 1.0.1 (doi:10.18112/openneuro.ds003947.v1.0.1). Both are pinned to 1.0.1 because the paper cites that version; it is also the newest. Every file is read from the archive into memory by its version id.

**Text read.** The claims file `claims/aubonnet-2026.yaml` was written from the article on PubMed Central (PMC13569610) and its supplement. Method details it lacks were taken from the same texts, and the helpers cite the passage. The open details O1 to O9 are those listed at its head.

**Abbreviations.** FEP is first-episode psychosis, CTR controls, wPLI the weighted phase lag index, CPL characteristic path length, GCP the global connectivity power (SD of the connectivity values of a window), BNS a brain network state, CV the coefficient of variation.

| Claim | Status | Finding |
|---|---|---|
| `cohort` | tested | Sample of 78 FEP and 60 CTR, 51 medicated and 27 unmedicated |
| `tables1-cognition-lower` | tested | FEP lower on MCCB scores, IQ and matrix reasoning, not vocabulary |
| `tables2-symptoms-not-different` | tested | Symptoms do not differ with medication |
| `tables2-gas-higher-medicated` | tested | GAS higher in medicated FEP |
| `tables3-array-no-effect` | tested | Channel array does not affect regional alpha power |
[... 364 more lines not kept]
```

**Agent calls Bash**

```bash
L=$(grep -n '^=== \[20\]' $TMPDIR/nb.txt | cut -d: -f1); tail -n +$L $TMPDIR/nb.txt > $TMPDIR/rest.txt; wc $TMPDIR/rest.txt; head -c 29500 $TMPDIR/rest.txt
```

```
1204 13458 90160 /tmp/claude-1001/rest.txt
=== [20] code
rows = []
for k, v in COG.items():
    a, b = v[fep], v[ctr]; rows.append(dict(score=k, FEP=np.nanmean(a), CTR=np.nanmean(b), n_FEP=np.isfinite(a).sum(), p_welch=stats.ttest_ind(a, b, equal_var=False, nan_policy="omit").pvalue, t_pooled=stats.ttest_ind(b, a, nan_policy="omit").statistic, p_pooled=stats.ttest_ind(a, b, nan_policy="omit").pvalue))
tab = pd.DataFrame(rows).set_index("score"); print(tab.round(4).to_string())
fig, ax = plt.subplots(figsize=(8, 2.8)); x = np.arange(len(COG)); se = lambda m: [np.nanstd(v[m]) / np.sqrt(np.isfinite(v[m]).sum()) for v in COG.values()]
ax.errorbar(x - .1, tab.FEP, se(fep), fmt="o", color=BLUE, label="FEP"); ax.errorbar(x + .1, tab.CTR, se(ctr), fmt="o", color=ORANGE, label="CTR")
ax.errorbar([7.25, 7.35], [36.8, 50.1], [3.68, 5.01], fmt="_", color="k", label="paper, with tolerance"); ax.errorbar([6.25, 6.35], [44.5, 54.1], [4.45, 5.41], fmt="_", color="k")
ax.set_xticks(x, COG, rotation=30); ax.set_ylabel("mean and SE"); ax.set_title("Cognitive scores by group"); ax.legend(fontsize=7); plt.show()
--- out []
                 FEP       CTR  n_FEP  p_welch  t_pooled  p_pooled
score                                                             
Attention    38.4079   47.2833     76   0.0000    4.8878    0.0000
Speed        40.4026   51.7833     77   0.0000    5.4980    0.0000
WM           41.8571   48.1667     77   0.0007    3.3454    0.0011
Verbal       43.9481   53.5833     77   0.0000    5.7270    0.0000
VIS          40.1948   45.8333     77   0.0022    2.9556    0.0037
Reasoning    44.2208   50.5833     77   0.0002    3.6507    0.0004
SOC COG      44.5325   54.1000     77   0.0000    5.4187    0.0000
[... 437 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/rest.txt | head -c 29500
```

```
cognition-correlation-subgroups"
for rd in STAT: print(f"{rd:17s}", {g: grid(STAT[rd], COG, g, cid) for g in ("medicated", "unmedicated")})
v = {g: [corr(X, s, g, rng_for(cid), 2)[0][0] for s in COG for X in STAT["main"].values()] for g in ("medicated", "unmedicated")}
plt.figure(figsize=(5, 2.6)); plt.hist(list(v.values()), 20, color=[BLUE, ORANGE], label=list(v)); [plt.axvline(x, color="k", ls="--") for x in (-.5, .5)]; plt.title("Static metrics with the 11 cognitive scores (dashed: |r| = 0.5)"); plt.xlabel("r"); plt.ylabel("correlations"); plt.legend(); plt.show()
--- out []
main              {'medicated': ([], (0.27, ('strength', 'Speed'))), 'unmedicated': ([], (0.29, ('CPL', 'Matrix')))}
iclabel_flags     {'medicated': ([], (0.23, ('strength', 'Speed'))), 'unmedicated': ([], (0.3, ('strength', 'Matrix')))}
windows_deleted   {'medicated': ([], (0.29, ('strength', 'Speed'))), 'unmedicated': ([], (0.26, ('CPL', 'Matrix')))}
plain_mean        {'medicated': ([], (0.28, ('clustering', 'Speed'))), 'unmedicated': ([], (0.3, ('CPL', 'Matrix')))}
window_spectrum   {'medicated': ([], (0.25, ('CPL', 'Speed'))), 'unmedicated': ([], (0.31, ('strength', 'Matrix')))}
second_sessions   {'medicated': ([], (0.27, ('strength', 'Speed'))), 'unmedicated': ([], (0.29, ('CPL', 'Matrix')))}

--- out ['image/png', 'text/plain']
<Figure size 500x260 with 1 Axes>

=== [48] markdown
### Static metrics and formal thought disorder, medicated FEP

Claim `figs4-static-pftd-medicated`. Figure S4, top row (r = -0.5, -0.5, 0.5).

[... 407 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/rest.txt | head -c 29500
```

```
v = [corr(SEEDS[o]["tot"], "PFTD", group, rng_for(cid, o)) for o in OFFSETS]; print("five seeds:", [(round(r[0], 3), round(p[0], 4)) for r, p, n in v])
    fig, ax = plt.subplots(figsize=(4.5, 2.9)); scatter(ax, {group: resid_pair(SOL["main"]["tot"], "PFTD", group)}, f"Total explained variance and PFTD, {group}", "PFTD (residual)", "total EV (residual)"); plt.show()

=== [69] markdown
### Total explained variance and formal thought disorder, all FEP

Claim `fig5b-total-ev-pftd`. Results, Correlation Analysis; Figure 5B.

> a significant negative correlation was observed between total explained variance and Positive Formal Thought Disorder (PFTD) scores in FEP

=== [70] code
total_ev_corr("fig5b-total-ev-pftd", "FEP")
--- out []
main               r = -0.292, p = 0.0719, n = 39 | with Pearson's correlation in the formula r = -0.110, p = 0.5022
gcp_normalised     r = -0.291, p = 0.0735, n = 39 | with Pearson's correlation in the formula r = -0.120, p = 0.4675
uncentred_backfit  r = -0.294, p = 0.0697, n = 39 | with Pearson's correlation in the formula r = -0.124, p = 0.4530
centred_windows    r = -0.110, p = 0.4995, n = 39 | with Pearson's correlation in the formula r = -0.147, p = 0.3678
iclabel_flags      r = -0.216, p = 0.1858, n = 39 | with Pearson's correlation in the formula r = +0.008, p = 0.9591
windows_deleted    r = -0.326, p = 0.0429, n = 39 | with Pearson's correlation in the formula r = -0.174, p = 0.2861
plain_mean         r = -0.273, p = 0.0944, n = 39 | with Pearson's correlation in the formula r = -0.060, p = 0.7112
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^## Method/,/^## Discussion/p' paper/*.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +88400 $TMPDIR/rest.txt; grep -n '^## ' paper/*.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^## (EEG Recordings|Participants)/{f=1} /^## (Discussion|Interpretation)/{f=0} f' paper/*.txt | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import zipfile,re
z=zipfile.ZipFile('paper/10.1007-s10548-026-01249-9.supp-10548_2026_1249_MOESM1_ESM.docx')
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:p>','\n',x);x=re.sub(r'</w:tc>',' | ',x);t=re.sub(r'<[^>]+>','',x);t=re.sub(r'\n\s*\n+','\n',t)
print(len(t));print(t[:29000]);print([n for n in z.namelist() if 'media' in n])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/sup && cd $TMPDIR/sup && unzip -qo paper/*.docx && ls -la word/media; python3 -c "
import numpy,scipy;print(numpy.__version__)
for m in ('numba','mne','networkx','bct','pandas','threadpoolctl','PIL'):
  try: __import__(m);print(m,'ok')
  except Exception as e: print(m,e)"; grep -n "EV_mean\|EV_centred\|GCP_SD" $TMPDIR/nb.txt | cut -c1-160
cd  python3 -I - <<'E'
import zipfile,re
z=zipfile.ZipFile('paper/10.1007-s10548-026-01249-9.supp-10548_2026_1249_MOESM1_ESM.docx')
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:p>','\n',x);t=re.sub(r'<[^>]+>','',x);t=re.sub(r'\n\s*\n+','\n',t)
i=t.rfind('Duration: the average');print(t[i:])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/arch.py <<'E'
import json,urllib.request,io,csv,statistics as st
def snap(ds):
    q='{ snapshot(datasetId: "%s", tag: "1.0.1") { files(recursive: true) { filename size annexed id urls } } }'%ds
    r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json"})
    return {f["filename"]:f for f in json.load(urllib.request.urlopen(r,timeout=120))["data"]["snapshot"]["files"]}
g=lambda f:urllib.request.urlopen(f["urls"][0],timeout=60).read().decode('utf-8-sig')
A={}
for ds in("ds003944","ds003947"):
    F=snap(ds);print(ds,len(F),[f for f in F if not f.startswith('sub-')]);print([f for f in F if 'deriv' in f or 'electrodes' in f][:5])
    rows=list(csv.DictReader(io.StringIO(g(F["participants.tsv"])),delimiter='\t'));print(rows[0])
    for r in rows: A[r['participant_id']]=r
    s=[f for f in F if f.startswith('sub-')][:6];print(s)
    v=[f for f in F if f.endswith('.vhdr')][0];t=g(F[v]);print(t[:900]);print(g(F[v.replace('eeg.vhdr','channels.tsv')]))
A={k:v for k,v in A.items() if not(k.endswith('A') and k[:-1] in A)}
for t in('Psychosis','Control'):
    a=[float(v['age']) for v in A.values() if v['type']==t];print(t,len(a),st.mean(a))
E
python3 -I $TMPDIR/arch.py
```

```
ds003944 353 ['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv', 'phenotype/bprs.json', 'phenotype/bprs.tsv', 'phenotype/gafgas.json', 'phenotype/gafgas.tsv', 'phenotype/hollingshead.json', 'phenotype/hollingshead.tsv', 'phenotype/matrics.json', 'phenotype/matrics.tsv', 'phenotype/medication.json', 'phenotype/medication.tsv', 'phenotype/sans.json', 'phenotype/sans.tsv', 'phenotype/saps.json', 'phenotype/saps.tsv', 'phenotype/sfs.json', 'phenotype/sfs.tsv', 'phenotype/wasi.json', 'phenotype/wasi.tsv', '.datalad/config']
[]
{'participant_id': 'sub-1448', 'type': 'Control', 'age': '15.7344284736482', 'gender': 'M', 'race': 'White', 'ethnicity': 'Not Hispanic'}
['sub-2223/eeg/sub-2223_task-Rest_channels.tsv', 'sub-2223/eeg/sub-2223_task-Rest_eeg.eeg', 'sub-2223/eeg/sub-2223_task-Rest_eeg.json', 'sub-2223/eeg/sub-2223_task-Rest_eeg.vhdr', 'sub-2222/eeg/sub-2222_task-Rest_channels.tsv', 'sub-2222/eeg/sub-2222_task-Rest_eeg.eeg']
Brain Vision Data Exchange Header File Version 1.0
; Data created from the EEGLAB software

[Common Infos]
DataFile=sub-2223_task-Rest_eeg.eeg
DataFormat=BINARY
; Data orientation: VECTORIZED=ch1,pt1, ch1,pt2..., MULTIPLEXED=ch1,pt1, ch2,pt1 ...
DataOrientation=VECTORIZED
DataType=TIMEDOMAIN
NumberOfChannels=64
DataPoints=301000
; Sampling interval in microseconds if time domain (convert to Hertz:
; 1000000 / SamplingInterval) or in Hertz if frequency domain:
SamplingInterval=1000

[Binary Infos]
[... 182 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && v/bin/pip -q install numpy scipy numba networkx threadpoolctl pillow 2>&1 | tail -3; which libreoffice inkscape convert; v/bin/python -c "
from PIL import Image
for i in (1,3,10,11): print(i,Image.open('sup/word/media/image%d.png'%i).size)
import struct;d=open('sup/word/media/image12.emf','rb').read();print(d[:120])
"
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/word/media/image1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/word/media/image11.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/word/media/image3.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup/word/media/image8.png"
}
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
1 (1419, 872)
3 (1256, 874)
10 (1470, 1041)
11 (1066, 1247)
b'\x01\x00\x00\x00l\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x005\x05\x00\x00\xee\x02\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00$\x84\x00\x00NJ\x00\x00 EMF\x00\x00\x01\x00\xc4\xffv\x00\xfd<\x00\x00\x03\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xec\x04\x00\x00\xb1\x03\x00\x00@\x01\x00\x00\xf0\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xe2\x04\x00\x80\xa9\x03\x00F\x00\x00\x00\x94\x1d\x05\x00\x86\x1d\x05\x00'
Shell cwd was reset to
```

Result: no output.

Result: no output.

Result: no output.

Result: no output.

## Prompt

[Image: original 2812x1374, displayed at 2000x977. Multiply coordinates by 1.41 to map to original image.]

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import prep, states, stats_tests as T, numpy as np, networkx as nx, scipy.signal as ss
r=np.random.default_rng(0)
# wpli brute
roi=r.standard_normal((68,250*40)); V=prep.wpli_hilbert(roi)
f=ss.fftconvolve(np.pad(roi,((0,0),(206,206)),mode='reflect'),ss.firwin(413,prep.BAND,pass_zero=False,fs=250)[None],mode='valid',axes=1);h=ss.hilbert(f,axis=1)
i,j=prep.TRIL;w=7;s=slice(w*75,w*75+150);I=(h[i,s]*h[j,s].conj()).imag
print('wpli',np.abs(np.abs(I.sum(1))/np.abs(I).sum(1)-V[w]).max(),V.shape,V.mean(),V.std())
# graph
v=V[3].astype(float);M=prep.graph_metrics(v[None],i,j,68)[0];A=np.zeros((68,68));A[i,j]=v;A+=A.T
G=nx.from_numpy_array(A);cl=np.mean(list(nx.clustering(G,weight='weight').values()))*A.max()
for a,b,d in G.edges(data=True):d['l']=1/d['weight']
print('graph',M,A.sum(1).mean(),cl,nx.average_shortest_path_length(G,weight='l'))
# kmeans recovery, sign
C=np.abs(r.standard_normal((3,300)));lab=np.repeat(np.tile([0,1,2],10),40);X=(C[lab]*r.uniform(.5,1.5,(1200,1))+.3*r.standard_normal((1200,300))).astype(np.float32)
c,inf=states.cluster(X,3,r,20,5,2);print('kmeans |corr|',np.abs(np.corrcoef(C,c)[:3,3:]).max(1))
raw,l2,_=states.backfit(X,c,[0,600,1200]);print('backfit agreement',max(np.mean(np.array(p)[raw]==lab) for p in __import__('itertools').permutations(range(3))),'min seg',np.diff(np.flatnonzero(np.r_[1,np.diff(l2),1])).min())
# centred, both-polarity data -> sign
X2=states.unit(C)[lab%2]*r.choice([1,-1],(1200,1))+.02*r.standard_normal((1200,300));X2=X2.astype(np.float32)
print('signs over seeds',[np.sign((states.unit(C)[:2]@states.cluster(X2,2,np.random.default_rng(q),10,3,2)[0].T)).tolist() for q in range(3)])
# null calibration
g=np.arange(138)<78;ps=[];pc=[]
for q in range(300):
  X=r.standard_normal((138,5))+r.standard_normal((138,1));ps.append(T.perm_ttest(X,g,r,500)[1].min()<.05)
  pc.append(np.nanmin(T.perm_corr(X[:27],r.standard_normal(27),[r.standard_normal(27)],r,500)[1])<.05)
print('FWER t, corr',np.mean(ps),np.mean(pc))
pn=[]
for q in range(60):
  X=r.standard_normal((138,2278))*.5+r.standard_normal((138,1)); c=T.nbs(X,g,r,400)[1];pn.append(bool(c) and c[0]['p_extent']<.05)
print('NBS null one-sided',np.mean(pn))
E
$TMPDIR/v/bin/python $TMPDIR/t.py; $TMPDIR/v/bin/python - <<'E'
import json,base64,os
nb=json.load(open('reproduce_aubonnet_2026.ipynb'))
for i in(7,61):
  for o in nb['cells'][i]['outputs']:
    if 'image/png' in o.get('data',{}): open(os.environ['TMPDIR']+f'/c{i}.png','wb').write(base64.b64decode(o['data']['image/png']))
d=open(os.environ['TMPDIR']+'/sup/word/media/image12.emf','rb').read()
import struct
p=0;txt=[];n={}
while p<len(d):
  t,s=struct.unpack('<II',d[p:p+8]);n[t]=n.get(t,0)+1
  if t==84:
    c,o=struct.unpack('<II',d[p+44:p+52]);txt.append(d[p+o:p+o+2*c].decode('utf-16le','ignore'))
  p+=s
  if s==0:break
print(n,' '.join(txt)[:3000])
E
```

**Agent calls Bash**

```bash
cd $TMPDIR && cat > e.py <<'E'
import struct
from PIL import Image
d=open('sup/word/media/image12.emf','rb').read();p=0;k=0
while p<len(d):
  t,s=struct.unpack('<II',d[p:p+8])
  if t in(76,80,81) and s>100000:
    off={81:48,80:48,76:84}[t]; ob,cb,oi,ci=struct.unpack('<IIII',d[p+off:p+off+16]) if t!=80 else struct.unpack('<IIII',d[p+40:p+56])
    w,h,pl,bc=struct.unpack('<iiHH',d[p+ob+4:p+ob+16]);print(t,w,h,bc,ci)
    st=(w*bc//8+3)//4*4
    im=Image.frombytes('RGB',(w,abs(h)),d[p+oi:p+oi+ci],'raw','BGR' if bc==24 else 'BGRX',st,-1 if h>0 else 1);im.thumbnail((1400,1400));im.save(f's12_{k}.png');k+=1
  p+=s or 10**9
E
v/bin/python e.py; ls s12*
```

```
wpli 2.975695556628466e-08 (132, 2278) 0.5241715 0.29819772
graph [35.05069686  0.44394435  1.72849691] 35.050696856105574 0.44394434974901614 1.7284969119676499
kmeans |corr| [0.9997319  0.99969565 0.99974366]
backfit agreement 1.0 min seg 40
signs over seeds [[[1.0, -1.0], [-1.0, 1.0]], [[-1.0, -1.0], [1.0, 1.0]], [[-1.0, -1.0], [1.0, 1.0]]]
FWER t, corr 0.04666666666666667 0.07666666666666666
NBS null one-sided 0.016666666666666666
{1: 1, 70: 1, 17: 1, 10: 1, 9: 1, 12: 1, 11: 1, 22: 1, 18: 1, 21: 1, 13: 1, 75: 1, 59: 1172, 27: 1375, 89: 4066, 60: 1172, 67: 286, 39: 149, 37: 1772, 19: 834, 61: 1037, 62: 834, 40: 154, 95: 5, 64: 52, 88: 2691, 81: 1, 14: 1}
```

```
81 1954 1172 24 6872608
s12_0.png
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s12_0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c61.png"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys; sys.path.insert(0,'
import stats_tests as T,numpy as np
r=np.random.default_rng(5)
pc=[np.nanmin(T.perm_corr(r.standard_normal((27,5)),r.standard_normal(27),[r.standard_normal(27)],r,1000)[1])<.05 for _ in range(3000)]
print(np.mean(pc))
E
$TMPDIR/v/bin/python $TMPDIR/t2.py
```

```
0.05
```

**Agent calls Bash**

```bash
grep -c '^- id:' aubonnet-2026.yaml; for c in $(grep '^- id:' aubonnet-2026.yaml | cut -d' ' -f3); do grep -q "^| \`$c\`" $TMPDIR/nb.txt || echo missing $c; done; grep '^| `' $TMPDIR/nb.txt | grep -c blocked
```

```
44
15
```

**Agent**

## A. Outcomes

The claims file has 44 claims. The notebook tests 29 and blocks 15. My outcomes are 16 reproduced, 2 partially reproduced, 11 not reproduced and 15 blocked.

| Claim | My outcome | Reason |
|---|---|---|
| `cohort` | reproduced | All six counts are exact (cell 18). I recomputed the ages from `participants.tsv`: 22.842 and 22.896, both within 0.1. Age p = 0.95. |
| `tables1-cognition-lower` | reproduced | Under Welch, all ten scores are lower (IQ p = 0.0449) and vocabulary has p = 0.84. The four means are within tolerance. The pooled reading fails on IQ (p = 0.056), but one reading is enough. |
| `tables2-symptoms-not-different` | reproduced | The smallest p is 0.055 when the two people without scales count as 0, which gives exactly the paper's presence/absence counts. Leaving them out gives hallucinations p = 0.040, so this rests on the missing-data rule. |
| `tables2-gas-higher-medicated` | reproduced | 51.1 against 43.5, t(72) = 2.48, p = 0.015. |
| `tables3-array-no-effect` | reproduced | Array p = 0.476; 0.40 to 0.86 in the other readings. |
| `tables3-alpha-power-group` | reproduced | Group F = 4.42, p = 0.037; p < 0.05 in every reading. FEP is lower. |
| `figs1-nbs-lower-connectivity` | partially_reproduced | There is a single network with p = 0.044, but it has 75 edges and 44 nodes against 1694 and 68. It is fragile: the plain-mean reading gives p = 0.052. |
| `fig2-static-strength-lower` | not_reproduced | The direction is right, but p = 0.087 (0.077 to 0.108 over readings). |
| `fig2-static-clustering-lower` | not_reproduced | p = 0.083 (0.076 to 0.106 over readings). |
| `fig2-static-edgeni-lower` | reproduced | p = 0.0015. The test is circular: 100% of the 92 shuffles that leave any edge are also significant (cell 38). This is not independent evidence. |
| `static-cpl-no-difference` | reproduced | p = 0.093. The effect (t = +1.65) is as large as for strength (t = −1.73), so this is weak evidence of absence. |
| `figs11-five-states` | reproduced | k = 5 is the maximum in 5 of 8 combinations, and one suffices. The four subsampled seeds give 3, 4, 5 or 6, so the selection is unstable. |
| `fig3-bns-topography` | not_reproduced | No state is led by DMN in any reading or seed. In the main reading one state is led by VIS, three by MOT and one by AUD. "Partially" needs both kinds of state. |
| `fig4-cpl-cv-bns1-lower` | blocked (methods_underspecified) | No BNS 1 can be identified. |
| `dynamic-no-other-group-difference` | reproduced | Nothing is significant in the main reading or any seed. One reading has one marginal hit (`window_spectrum`, duration, p = 0.047). See B1. |
| `static-no-correlation-whole-group` | reproduced | The largest \|r\| is 0.29 in the main reading and 0.31 in any. |
| `fig5a-occurrence-bns1-social-cognition` | blocked (methods_underspecified) | No BNS 1 can be identified. |
| `fig5b-total-ev-pftd` | not_reproduced | r = −0.29, p = 0.072. The windows-deleted reading alone (r = −0.33, p = 0.043) would give "partially". |
| `dynamic-no-other-correlation-whole-group` | reproduced | No correlation counts in any reading or seed; the largest \|r\| is 0.49. See B1. |
| `static-no-subgroup-difference` | reproduced | The smallest p is 0.117. The closest NBS network has p = 0.057. |
| `fig6-medicated-total-ev-lower` | not_reproduced | The direction is right, but p = 0.085. No reading reaches 0.05. |
| `fig6-medicated-cpl-cv-bns2-lower` | blocked (methods_underspecified) | Numbered state; see B3. |
| `fig6-unmedicated-cpl-cv-bns1-lower` | blocked (methods_underspecified) | Numbered state. |
| `unmedicated-lacks-medicated-differences` | blocked (methods_underspecified) | One half does not need a state number; see B4. |
| `dynamic-medicated-unmedicated-no-difference` | not_reproduced | CV of GCP in state 3 has p = 0.015, and every seed has such a hit. Two readings (`iclabel_flags`, `window_spectrum`) have none, so the outcome depends on the reading. |
| `static-no-cognition-correlation-subgroups` | reproduced | The largest \|r\| is 0.31 over all readings. |
| `fig7a-coverage-bns2-social-cognition` | blocked (methods_underspecified) | Numbered state. |
| `fig7b-occurrence-bns5-social-cognition` | blocked (methods_underspecified) | Numbered state. |
| `figs3-gcp-ev-cognition` | blocked (methods_underspecified) | Numbered states. |
| `figs4-static-pftd-medicated` | not_reproduced | r = −0.30, −0.30 and +0.31, p about 0.10. 0 of 3 in every reading. |
| `figs4-static-bizb-unmedicated` | not_reproduced | r = −0.47, −0.47 and +0.46, p = 0.050 to 0.057. None passes \|r\| > 0.5. A near miss: see B5. |
| `figs5-gcp-bizb-unmedicated` | blocked (methods_underspecified) | Numbered states; see B4. |
| `figs6-graph-bizb-unmedicated` | blocked (methods_underspecified) | Numbered states. |
| `figs5-gcp-cv-bns5-hallucinations` | blocked (methods_underspecified) | Numbered state. |
| `figs5-total-ev-pftd-medicated` | not_reproduced | r = −0.33, p = 0.085. |
| `figs7-static-ana-unmedicated` | reproduced | r = −0.64, −0.64 and +0.65, p about 0.001. 3 of 3 in every reading. |
| `figs7-static-ava-unmedicated` | reproduced | r = −0.68, −0.67 and +0.66, p ≤ 0.001. 3 of 3 in every reading. |
| `figs8-gcp-ana-unmedicated` | partially_reproduced | 5 of 6 in the main reading, 3 to 5 in most others. It is 1 of 6 in `window_spectrum`, where GCP reverses sign, and in `centred_windows`. |
| `figs9-gcp-ava-unmedicated` | not_reproduced | 2 of 6 in the main reading, where 3 are needed. Only `iclabel_flags` reaches 3. Total explained variance itself holds (r = −0.65). |
| `figs10-graph-ava-unmedicated` | blocked (methods_underspecified) | Numbered states; see B4. |
| `fig8a-graph-bns5-alogia` | blocked (methods_underspecified) | Numbered state. |
| `fig8b-graph-bns5-attention` | blocked (methods_underspecified) | Numbered state. |
| `fig8b-temporal-bns4-attention` | blocked (methods_underspecified) | Numbered state. |
| `figs2-pca-dimensionality` | not_reproduced | 0 of 3 values are within tolerance in every combination. The main z-scored readings give 78 to 83%, 89 to 93% and a ratio of 4.3 to 5.2. |

**Archive check for the blocked claims.** Both 1.0.1 snapshots hold raw EEG, sidecars and phenotype tables. They hold no derivatives, state maps or electrode positions, so nothing there can supply the paper's state numbering. The block comes from the state matching, not from missing data.

## B. Problems

1. **[affects a conclusion]** `states.state_metrics`, cells 57, 63, 65, 74, 81: reading O7(b), explained variance averaged over a state's windows, is computed as `EV_mean` but never tested or printed.
   - The per-state Pearson form (`EV_centred`) is also never used. Appendix 3 writes "Corr" and "average", so both are readings the paper allows.
   - The absence claims `dynamic-no-other-group-difference` and `dynamic-no-other-correlation-whole-group` are therefore not shown under every reading. A hit would flip them.
   - The PCA is affected in principle, but it is far from tolerance.

2. **[does not affect a conclusion]** Cells 57, 77, 79: the main explained variance uses uncentred similarity, not the Pearson correlation in the paper's formula.
   - The reason is given only in a docstring. It was chosen after seeing that the Pearson total is 0.02 against 0.78 uncentred.
   - The argument from the residual ranges in Figures S3 and S8 is reasonable, but it should be stated as an assumption in the notebook.
   - Cells 67, 70 and 72 show both forms. Cells 77 and 79 show only the uncentred total, and the group scans omit the Pearson total. At worst `figs8` falls from 5 to 4 of 6 and stays partial.

3. **[affects a conclusion, if an approximate match is accepted]** Cells 61, 82, 83: "No state found here fits the descriptions" is slightly too strong.
   - State 1 is VIS-prevalent with laterality −0.007, which is how the paper describes BNS 2. States 4 and 5 are the left- and right-leaning pair (+0.028 and −0.032), but MOT leads both.
   - The criterion asks for every assignment the descriptions allow, and this one is not discussed.
   - With state 1 as BNS 2, cell 83 gives failures for `fig6-medicated-cpl-cv-bns2-lower` (t = −0.68, p = 0.93) and `fig7a` (r = −0.23, p = 0.72). I keep them blocked because the criterion's own matching rule needs three VIS states and two DMN states.

4. **[does not affect a conclusion]** Cells 82 to 84: parts of the blocked claims can be settled without a numbering.
   - The total explained variance half of `unmedicated-lacks-medicated-differences` holds (p = 0.31, cell 67). CV of CPL differs in no state either, so the claim would hold under any numbering in the main reading.
   - `figs5-gcp-bizb` meets its criterion in 5 of 5 states in the main reading, but only 0 to 5 in the others.
   - `figs10` would be at least partial under any numbering: 5, 5 and 4 of 5 states.
   - `fig4`, `fig5a`, `figs5-gcp-cv-bns5`, `fig8a` and both `fig8b` claims meet their criterion in no state in any reading.

5. **[does not affect a conclusion]** Cell 51: the paper prints r = −0.5 to one digit, and −0.47 rounds to that. In the windows-deleted reading all three p are below 0.05, with \|r\| of 0.48 to 0.49. "Not reproduced" follows the strict criterion, but the effect is close to the paper's and this should be said.

6. **[does not affect a conclusion]** `states.kmeans`, `states.backfit`, `centred_windows` in cell 57: the k-means ignores polarity, so the sign of a centred centroid is arbitrary. My synthetic test returned both signs across seeds.
   - The backfit then uses signed correlation, and cell 61 ranks networks by signed strength. "3 VIS states" in that variant may therefore mean strongest or weakest.
   - Its laterality is undefined (nan). This variant should not be used as evidence on topography. Raw and GCP-normalised inputs are non-negative and unaffected.

7. **[does not affect a conclusion]** Single-window wPLI is close to its noise level, and the notebook does not say so.
   - White noise through `wpli_hilbert` gives mean 0.524 and SD 0.298. The data give about 0.573 (strength 38.4/67) and SD 0.306.
   - This helps explain why the states explain so little centred variance (0.02) and why their topography is weak. A noise reference belongs in the notebook.

8. **[does not affect a conclusion]** Cell 11: three recordings have 11 to 21 s of exact zeros, two of them in the main sample (`sub-2124`, `sub-2135`). Their windows enter the clustering and metrics, and no variant excludes them.

9. **[does not affect a conclusion]** Cell 5: "Try calibrating ASR with cleaner data" appears 11 times and is never discussed. `ica_reject` discards the PICARD iteration count and gradient, so convergence is never checked.

10. **[does not affect a conclusion]** `states.cluster`: the 200 restarts run on every tenth window and only the best five continue on all windows (two in the k scan). This is stated as a deviation. The five final residuals agree to five decimals, yet the metrics still vary by seed (`figs8` ranges from 3 to 5 of 6).

11. **[does not affect a conclusion]** `prep.process`: in the windows-deleted reading, windows are removed after ICA and source estimation. The joined signal is then filtered across the cuts. `clean_rawdata` would delete them before ICA.

12. **[does not affect a conclusion]** Cell 59: the ranks combinations give an infinite meta-criterion because the IQR is 0. The finite scaled-value combinations with low-is-good reversed (1.51 and 2.01 at k = 5) are the better support.

13. **[does not affect a conclusion]** Claims file and paper: I found no misreading in what I checked, which was the Methods, the tables, and Figures S1, S3, S8, S11 and S12.
    - One paper discrepancy is missing from the file. Most coloured edges in the Figure S1B heatmap look nearer t = 2 than the stated threshold of 2.5.
    - The notebook's own threshold of 1.5 gives 1033 edges over 68 nodes, much closer to 1694. The size mismatch may come from the paper's threshold.

**Checks that passed**
- wPLI matches a brute-force calculation to 3e-8.
- Strength, clustering and CPL match networkx.
- k-means recovers planted states, and backfitting leaves no short segments.
- False-positive rates on null data are 4.7% (t-test), 5.0% (correlation) and 1.7% (NBS, 60 runs).
- The network table matches Figure S12.
- The one header I read per dataset confirms the data layout, sample format and microvolt units.
- There is no train/test split, so no leakage beyond the edge-wise index.

## C. What I could not check

- **Claims under O7(b) and Pearson explained variance:** add the group scans and correlation grids with `EV_mean`, `EV_centred` and `totc`.
- **Total explained variance with ANA and AVA under Pearson:** add `totc` to `gcp_corr`.
- **ICA convergence:** print the iterations and final gradient for each recording.
- **Effect of ASR warnings and zero stretches:** name the 11 recordings and rerun the main tests without them and without the zero windows.
- **Source model quality:** nothing shows that the inverse operator localises correctly. A map of regional alpha power, or a simulated-source test, would.
- **Combined readings:** open details were changed one at a time. Outcomes near threshold (`figs1`, `fig5b`, `figs4-static-bizb`, `figs9`, `dynamic-medicated-unmedicated`) could move under combinations.
- **k selection in other readings:** the scan ran only on the main reading, and the other seeds used a tenth of the windows.
- **Main Figures 2 to 8:** these were not supplied, so I could not compare the states with the paper's maps or read the metrics in Figure 8.
- **The EEG itself:** I did not download it or rerun the notebook, so the signal-level results rest on the printed outputs.
- **`docs/protocol.md` and the archive page:** neither was in the directory, so I followed the rules as given in the task.

## End of run

31 turns, 3 minutes, $2.14 at API prices, result: success.
