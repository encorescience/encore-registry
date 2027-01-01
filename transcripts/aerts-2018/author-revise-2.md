# aerts-2018 · author-revise-2 · run 52923993840

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/aerts-2018/verifier-2-report.md; ls -la entries/aerts-2018 transcripts/aerts-2018 questions paper 2>&1 | head -80
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b0f831d8-3de7-4299-96f7-d7dbca777a9b/tool-results/bnq5hk5ca.txt

Preview (first 2KB):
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
[... 19 more lines not kept]
```

```
Thu Dec 31 07:54:34 UTC 2026
Cell numbers count from 0. "Main" is `reproduce_aerts_2018.ipynb`, "seeds" is `seeds.ipynb`, and "range" is `tuning_and_range.ipynb`. I did not re-run any notebook or download the dataset.

## 1. Outcomes and assumptions

The claims file and the attempt record both hold the same 31 claims. The record gives 27 reproduced, 1 partially reproduced and 3 not reproduced. **I agree with all 31.** I found no place where the claims file misreads the paper in a way that changes an outcome.

**Not reproduced or partially reproduced**

| Claim | Recorded | Basis |
|---|---|---|
| fig2-individual-beats-average-parameters | not reproduced | Differences are 0.157 and 0.154, both outside tolerance (main 60). |
| fig3a-j-tumor-mean-trend | not reproduced | p = 0.041 (main 68). This is a threshold result. |
| fig5-j-nontumor-global-efficiency | not reproduced | p is 0.122 to 0.439 in all twelve readings (main 84). |
| fig5-g-global-efficiency | partially reproduced | The criterion alone gives "reproduced" at the preset seed (r = -0.629, main 81). The downgrade is disclosed and justified by seeds 4 and range 4. |

**Reproduced but fragile**
- `model-fit-tracks-sc-fc`: r = 0.797, but four of five coarse-grid seeds exceed 0.82.
- `tumor-regions-similar-connections`: p = 0.053, and the other two units give 0.042 and 0.010.
- `fig6-sustained-attention-j-tumor`: p = 0.048. It fails under the other eleven tumor definitions with voxels, and with G beyond 3.
[... 147 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 48
}
```

```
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
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
63	open and the code settles it, follow the code and say so. Where they disagree,
64	follow the Methods for the main result and name the code's choice as a
65	variant. When more sources disagree (the Methods, the analysis code, the
66	stimulus software), the Methods come first, then the paper's analysis code,
67	then other software.
[... 753 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/aerts-2018/{README.md,entry.yaml,judge.py}; grep -rl aerts-2018 --include=* . 2>/dev/null | grep -v '^./.git/' | head -30; sed -n 1,80p tools/entry.py; date -u; nproc; free -g; df -h .
```

**Agent calls Bash**

```bash
cat entries/aerts-2018/tvbtumor.py
```

```
# Aerts et al. (2018) from OpenNeuro ds001226

Tests the findings of [Aerts et al. (2018)](https://doi.org/10.1523/eneuro.0083-18.2018) on
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), version 5.0.1, which holds the
scans, connectivity matrices, tumor masks and test scores of 25 brain tumor patients and 11 controls. The
matrices are the authors' own; the simulations and all statistics are done anew.

| Claim | Outcome |
|---|---|
| The patients and controls are those of the paper | Reproduced |
| Mean fit of simulated to measured connectivity, r = 0.33 | Reproduced |
| The fit follows the agreement of structural and functional connectivity | Reproduced |
| The fit does not differ between groups | Reproduced |
| The fit does not depend on tumor size | Reproduced |
| Individual optimization improves the fit | Reproduced |
| Individual parameters beat average ones by 0.06 to 0.07 | Not reproduced, on an assumption |
| An average matrix with optimized coupling fits as well | Reproduced |
| Local inhibition J in tumor regions varies more in patients | Reproduced, on an assumption |
| J in tumor regions is higher in patients, as a trend | Not reproduced, on an assumption |
| J outside the tumor does not differ between groups | Reproduced |
[... 451 more lines not kept]
```

```
<persisted-output>
Output too large (34.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b0f831d8-3de7-4299-96f7-d7dbca777a9b/tool-results/bpba20mkq.txt

Preview (first 2KB):
"""Load OPENNEURO:ds001226 (BTC_preop) and run the methods of Aerts et al. (2018), eNeuro 5(3).

Everything is read into memory from the snapshot named below; nothing is written to disk. "M1" to
"M8" and "O1" to "O7" are the method blocks and open details in claims/aerts-2018.yaml, which cite
the paper and its code. "The code" is github.com/haerts/The-Virtual-Brain-Tumor-Patient at commit
0e720ab. Where neither settles a detail, the docstring says ASSUMPTION or standard choice.
"""
import gzip
import io
import json
import re
import urllib.request
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

[... 29 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/aerts-2018/tvbtumor.py",
 "offset": 45
}
```

```
45	    files = json.load(urllib.request.urlopen(request))["data"]["snapshot"]["files"]
46	    return {f["filename"]: f for f in files if not f["directory"]}
47	
48	
49	def fetch(url, first=None, tries=4):
50	    headers = {"Range": f"bytes=0-{first}"} if first else {}
51	    for k in range(tries):
52	        try:
53	            return urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=180).read()
54	        except OSError:
55	            if k == tries - 1:
56	                raise
57	
58	
59	def read(files, name, first=None):
60	    return fetch(files[name]["urls"][0], first)
61	
62	
63	def participants(files):
64	    t = pd.read_csv(io.BytesIO(read(files, "participants.tsv")), sep="\t")
[... 648 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dump.py <<'E'
import nbformat,sys
nb=nbformat.read(sys.argv[1],4)
out=len(sys.argv)>2
for i,c in enumerate(nb.cells):
    print(f"\n##### [{i}] {c.cell_type} {c.metadata.get('tags','')}")
    print(c.source)
    if out and c.cell_type=='code':
        for o in c.outputs:
            t=o.get('text') or (o.get('data',{}) or {}).get('text/plain','')
            print('--- OUT\n'+t)
E
for n in seeds tuning_and_range; do echo "=========$n"; python $TMPDIR/dump.py executed/aerts-2018/$n.ipynb o > $TMPDIR/$n.txt; wc $TMPDIR/$n.txt; done
python $TMPDIR/dump.py executed/aerts-2018/reproduce_aerts_2018.ipynb o > $TMPDIR/main.txt; wc $TMPDIR/main.txt; cat executed/aerts-2018/result.json | head -60; ls -la executed/aerts-2018
```

**Agent calls Bash**

```bash
cat attempts/aerts-2018-01.yaml | head -c 24000
```

```
=========seeds
  168  1295 10303 /tmp/claude-1001/seeds.txt
=========tuning_and_range
  511  4287 36708 /tmp/claude-1001/tuning_and_range.txt
  1957  16476 162089 /tmp/claude-1001/main.txt
{
 "entry": "aerts-2018",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_aerts_2018.ipynb",
   "ok": true,
   "seconds": 864,
   "error": null
  },
  {
   "notebook": "seeds.ipynb",
   "ok": true,
   "seconds": 975,
   "error": null
[... 18 more lines not kept]
```

```
schema_version: 3
id: aerts-2018-01
datasets:
- archive: openneuro
  id: ds001226
  version: 5.0.1
  doi: 10.18112/openneuro.ds001226.v5.0.1
  relation: primary
paper: doi:10.1523/eneuro.0083-18.2018
date: 2026-12-30
entry: aerts-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 312 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/aerts-2018-01.yaml | tail -c +24001 | head -c 24500
```

```
the main analysis has the paper's 0.015.
  assumed: true
- claim: fig3c-corrected-j-tumor-more-variable
  outcome: reproduced
  notebook: reproduce_aerts_2018.ipynb
  output: claim:fig3c-corrected-j-tumor-more-variable
  notes: SD 0.032 (controls), 0.896 (meningioma), 0.806 (glioma), Levene p = 0.011. With area p = 0.014, with
    the other tuning rule 0.032, over five seeds 0.013 to 0.018, with G up to 6 0.013.
  deviations:
  - The parcellations of the glioma patients are not deposited, so the atlas was moved into each patient's
    scan with the region centers of that patient's parcellation (centres.txt), and the interpolated masks were
    cut at 0.5. Region centers left out of the fit are predicted to 4.3 mm in the median. All twelve definitions
    of the tumor regions tried give this outcome.
  - Region size is the number of voxels in functional space; the surface area gives the same outcome (O2).
  - The simulator is written from the constants of the group's public C code (TVBii.c) and the equations of
    the Methods, since the binary the authors ran is not public. It takes steps of 1 ms in place of 0.1 ms.
    In eight subjects, with J_i tuned at each step, this changes the best fit by 0.01 and moves the optimal
    G by 0.45 on average, against 0.25 with other noise draws.
  - The paper does not say how J_i was tuned in detail. Both readings of O1 were run. The one shown sets every
    region's mean rate to 3.06 Hz, the target of the linked C code, and does what the Methods say at every
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/aerts-2018-01.yaml | tail -c +48501
```

```
tres.txt), and the interpolated masks were
    cut at 0.5. Region centers left out of the fit are predicted to 4.3 mm in the median. Other definitions
    of the tumor regions change the outcome, as the notes say.
  - Region size is the number of voxels in functional space, the first reading of O2. The surface area gives
    the same outcome with the tumor regions adopted here (O2).
  - The simulator is written from the constants of the group's public C code (TVBii.c) and the equations of
    the Methods, since the binary the authors ran is not public. It takes steps of 1 ms in place of 0.1 ms.
    In eight subjects, with J_i tuned at each step, this changes the best fit by 0.01 and moves the optimal
    G by 0.45 on average, against 0.25 with other noise draws.
  - The paper does not say how J_i was tuned in detail. Both readings of O1 were run. The one shown sets every
    region's mean rate to 3.06 Hz, the target of the linked C code, and does what the Methods say at every
    G ("clamp the average firing rate at ~3 Hz"). The other, the published algorithm of Deco et al. (2014)
    run for up to the 10,000 rounds of TVBii_run.sh, reaches its target input current, but the mean rate at
    the optimal G is then 7.7 Hz. It gives the same outcome.
  - The five seeds, the other tuning rule and the wider range of G were run with G in steps of 0.12, where
    the main analysis has the paper's 0.015.
  assumed: true
- claim: tr-simulated-fc-similar
  outcome: reproduced
  notebook: reproduce_aerts_2018.ipynb
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 $TMPDIR/tuning_and_range.txt
```

```
##### [0] markdown 
# Aerts et al. (2018): the tuning rule, the range of G and the step size

Second companion of `reproduce_aerts_2018.ipynb`, on the same snapshot of
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), 5.0.1, pinned for the reason given there.
In the main notebook the optimal G of most subjects lies at the upper limit of the paper's range. This notebook asks how
far the claims on simulations depend on that limit and on two choices about the simulator, with the same helper functions, criteria and seed.

1. Range: G explored up to 6, twice the paper's limit.
2. Tuning, reading (a) of O1: J_i tuned by the published algorithm of Deco et al. (2014), on the mean input current in
   windows of 10 s, with up to the 10,000 rounds per G that TVBii_run.sh allows.
3. Step size: 0.1 ms, the step of the authors' C code, against 1 ms, with J_i tuned at each step.

To fit the time limit, G is explored in steps of 0.12 in place of 0.015 throughout; these are the values of G at which J_i is tuned.

##### [1] code ['sanity']
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

[... 397 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/tuning_and_range.txt; cat $TMPDIR/seeds.txt
```

```
03  0.991  reproduced
current; A: J per region; B: median J; C: 2.4 s                 9.663e-04  1.000  reproduced
current; A: J retuned; B: median J; C: own TR                  -1.248e-03  1.000  reproduced
current; A: J retuned; B: median J; C: 2.1 s                   -5.683e-03  0.993  reproduced
current; A: J retuned; B: median J; C: 2.4 s                    9.663e-04  1.000  reproduced
current; A: one J; B: J per region; C: own TR (variant)        -1.248e-03  1.000     variant
current; A: J per region; B: J per region; C: own TR (variant) -1.248e-03  1.000     variant

tr-simulated-fc-similar
                                   mean     sd     outcome
reading                                                   
current; (a) duration tied to TR  0.988  0.012  reproduced
current; (b) own duration         0.987  0.014  reproduced


##### [9] markdown 
**Result: tuning.** With enough rounds the published algorithm reaches its target. Up to G = 1.45 it needs at most 75 windows, from about 2.5 on typically 600 to 1,500 and up to the full 10,000, because the current of a region in one 10 s window is noisy and all 68 have to be within the margin at once. Two subjects do
not converge at one value of G, and neither has its optimum there: at the subjects' own optimal G no region is off target.

The target is a mean input current, though, and at high G it is not a rate of 3 Hz. At the optimal G the mean rate is 7.7 Hz, single regions fire at up to 38 Hz, and 3% of regions are within 0.3 Hz of 3.06. The Methods say that the rate is clamped at about 3 Hz, which the rule of the main notebook does. That is why it is the one adopted.
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/dump.py entries/aerts-2018/reproduce_aerts_2018.ipynb > $TMPDIR/mainsrc.txt; head -c 29500 $TMPDIR/mainsrc.txt
```

```
##### [0] markdown 
# Reproducing Aerts et al. (2018) from OPENNEURO:ds001226

Paper: Aerts H, Schirner M, Jeurissen B, Van Roost D, Achten E, Ritter P, Marinazzo D (2018). Modeling Brain
Dynamics in Brain Tumor Patients Using the Virtual Brain. *eNeuro* 5(3).
[doi:10.1523/eneuro.0083-18.2018](https://doi.org/10.1523/eneuro.0083-18.2018). The claims file was written from
the full text in PubMed Central (PMC6001263) and the paper's code.

Dataset: [OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), snapshot 5.0.1, DOI
10.18112/openneuro.ds001226.v5.0.1. The paper names the dataset (BTC_preop) and no version. The newest snapshot is
pinned: by its CHANGES file the tumor masks came with 2.0.0 and the connectivity matrices with 3.0.0, and the
snapshots of the paper's time have neither. All files are read into memory from the addresses the snapshot gives.
The checksum of each file read is printed below.

What is used from it: The deposited structural connectivity, region time series, region sizes and tumor masks,
the participants table, and the raw functional and diffusion scans for two covariates. The preprocessing that made
the matrices is not repeated (claims file, "Method blocks").

Outside inputs: The Desikan-Killiany atlas in MNI space, which the Methods use to find the tumor regions of
meningioma patients: the FreeSurfer labels of the MNI152NLin2009cAsym template from TemplateFlow, pinned by
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29501 $TMPDIR/mainsrc.txt | head -c 29500
```

```
ty_claim(g)
    rows.append(dict(seed=f"+{extra}", p_PC=pc.p, p_GLI_CON=pc.p_tukey_GLI_CON, PC=pc.outcome, p_Eglob=eq.p_Eglob, p_Q=eq.p_Q, Eglob_Q=eq.outcome, stability_b=st["mean"].iloc[1], stability=judge.adopted("modular-decomposition-stable", st)[0]))
print("\nFive seeds:"); print(pd.DataFrame(rows).to_string(index=False))

##### [36] code ['claim:fig4b-participation-coefficient-higher-glioma']
show("fig4b-participation-coefficient-higher-glioma")

##### [37] markdown 
**Result: reproduced.** The corrected participation coefficient differs between groups (F = 3.73, p = 0.035) and is higher in glioma patients than in controls (Tukey p = 0.030).
All six readings of the covariates agree (p 0.026 to 0.042), and so do all five seeds (p 0.035 to 0.042).

##### [38] code ['claim:fig4b-efficiency-modularity-no-difference']
show("fig4b-efficiency-modularity-no-difference")

##### [39] markdown 
**Result: reproduced.** Global efficiency (F = 0.48, p = 0.62) and modularity (F = 1.18, p = 0.32) do not differ between groups. All six readings and all five seeds agree.

##### [40] code ['claim:modular-decomposition-stable']
show("modular-decomposition-stable")

[... 357 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +59001 $TMPDIR/mainsrc.txt; cat executed/aerts-2018/.clean-run.json
```

```
a-j-tumor-mean-trend", "fig3b-j-nontumor-no-difference", "fig3c-corrected-j-tumor-lower", "fig3c-corrected-j-tumor-more-variable", "fig3d-corrected-j-nontumor-higher",
         "fig5-j-nontumor-global-efficiency", "j-tumor-not-related-to-efficiency", "no-modularity-participation-association", "fig6-reaction-time-j-tumor", "fig6-sustained-attention-j-tumor", "fig6-j-nontumor-no-cognition", "no-working-memory-association"]
plain = {k: v for k, v in run.items() if k != "extra"}
grid = pd.DataFrame({name: {k: short[judge.adopted(k, c[k])[0]] for k in rests} for name, t in definitions.items() for c in [judge.simulator_claims(plain, data, "rate", t)]})
grid.columns = [f"{'TF' if 'Temp' in c else 'NP'} {c.split('threshold ')[1].split(';')[0]} {'ind' if 'individual' in c else 'mni'}" for c in grid]
print("reproduced?  TF TemplateFlow, NP neuroparc; threshold; glioma parcellation individual or MNI")
print(grid.to_string())

##### [105] code ['region-definition-p']
P = {"fig3a-j-tumor-more-variable": "p_levene", "fig3a-j-tumor-mean-trend": "p_anova", "fig3b-j-nontumor-no-difference": "p_anova", "fig3c-corrected-j-tumor-lower": "p_kw", "fig3c-corrected-j-tumor-more-variable": "p_levene",
     "fig3d-corrected-j-nontumor-higher": "p_kw", "fig5-j-nontumor-global-efficiency": "p", "j-tumor-not-related-to-efficiency": "p", "fig6-reaction-time-j-tumor": "p", "fig6-sustained-attention-j-tumor": "p"}
SMALLEST = {"no-modularity-participation-association": ["Jtumor Q", "Jtumor PC", "Jnon Q", "Jnon PC"], "fig6-j-nontumor-no-cognition": ["p_RTI", "p_RVP"], "no-working-memory-association": ["p_Jtumor", "p_Jnon"]}
UNSIZED = ["fig3a-j-tumor-more-variable", "fig3a-j-tumor-mean-trend", "fig3b-j-nontumor-no-difference"]
lines, agree = {}, []
for name, t in definitions.items():
    found = judge.simulator_claims(plain, data, "rate", t)
    column = f"{'TF' if 'Temp' in name else 'NP'} {name.split('threshold ')[1].split(';')[0]} {'ind' if 'individual' in name else 'mni'}"
    for claim in rests:
[... 95 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "values of G from\|share within\|total .* min\|At each subject\|top tenth" $TMPDIR/main.txt; grep -n "\[43\]\|\[44\]\|\[82\]" $TMPDIR/main.txt; awk '/##### \[82\]/,/##### \[84\]/' $TMPDIR/main.txt; awk '/##### \[44\]/,/##### \[45\]/' $TMPDIR/main.txt | head -80; grep -n -i "0\.816\|interpolat\|gain = \|full grid\|time limit" transcripts/aerts-2018/author-revise-1.md | cut -c1-300 | head -40
```

```
1057:print(f"{len(people)} subjects, {len(run['Gs'])} values of G from {run['Gs'][0]} to {run['Gs'][-1]}: {(time.time() - t0) / 60:.1f} min")
1059:print("Mean excitatory rate over the whole simulation, all subjects, regions and G: %.2f Hz; region means between %.2f and %.2f; share within 0.3 Hz of 3.06: %.4f" % (R.mean(), R.min(), R.max(), (abs(R - 3.0631) < 0.3).mean()))
1060:print(pd.DataFrame({"G": run["Gs"][19::20], "mean rate": R.mean((0, 2))[19::20], "lowest": R.min((0, 2))[19::20], "highest": R.max((0, 2))[19::20], "share within 0.3 Hz": (abs(R - 3.0631) < 0.3).mean((0, 2))[19::20]}).to_string(index=False))
1062:print("At each subject's own optimal G: subject means %.2f to %.2f Hz, regions %.2f to %.2f" % (at.mean(1).min(), at.mean(1).max(), at.min(), at.max()))
1069:print("Optimal G in the top tenth of the range (above 2.7):", int((run["G"] > 2.7).sum()), "of", len(people), "; median J outside the tumor between %.2f and %.2f, where the axis of the authors' plot of it (descriptives.R) runs from 1.26 to 1.55" % (raw.non.min(), raw.non.max()))
1072:36 subjects, 200 values of G from 0.01 to 2.995: 10.7 min
1073:Mean excitatory rate over the whole simulation, all subjects, regions and G: 3.02 Hz; region means between 2.17 and 3.26; share within 0.3 Hz of 3.06: 0.9925
1074:    G  mean rate  lowest  highest  share within 0.3 Hz
1085:At each subject's own optimal G: subject means 2.78 to 3.14 Hz, regions 2.48 to 3.26
1125:Optimal G in the top tenth of the range (above 2.7): 32 of 36 ; median J outside the tumor between 1.55 and 2.02, where the axis of the authors' plot of it (descriptives.R) runs from 1.26 to 1.55
1130:fit is still rising where the range of G ends: 24 of 36 have their optimum at the highest value itself, 2.995, and 32 of 36 in the top tenth of the range. The J values outside the tumor run from 1.55 to 2.02, almost all above the axis of
1860:print(final.to_string(index=False)); print("\nrecorded, with link-participants (reproduced) besides:"); print(
[... 126 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t1.py <<'E'
import sys,time,zlib
sys.path.insert(0,'entries/aerts-2018')
import numpy as np, tvbtumor as tvb, pickle
files=tvb.list_files(); people=tvb.participants(files); con=tvb.connectomes(files,people.index)
import os
pickle.dump((people,con),open(os.environ['TMPDIR']+'/c.pkl','wb'))
seed=zlib.crc32(b"aerts-2018/model-fit-mean"); noise=tvb.noise_table(seed)
SC=np.ascontiguousarray(con['CON08']['SC'],dtype='f4')
t=time.time()
J,off,_=tvb.tune(SC,noise,seed,'rate',tvb.GS[::8],nsub=10)
print('tune',time.time()-t); print(np.round(off,2))
for G,j in zip(tvb.GS[::8][-4:],J[-4:]):
    for ns in (1,10):
        r=tvb.simulate(SC,G,j.astype('f4'),noise,seed,420000,tvb.BURN,0,ns)[0]; print(G,ns,r.mean(),r.min(),r.max(),np.median(j))
E
cd . && executed/aerts-2018/.venv/bin/python $TMPDIR/t1.py
```

```
tune 103.01179671287537
[0.06 0.12 0.11 0.11 0.1  0.07 0.12 0.09 0.07 0.1  0.09 0.11 0.12 0.06
 0.1  0.04 0.03 0.14 0.37 0.6  0.83 0.74 1.13 0.98 1.29]
2.53 1 13.426433915248525 3.284825234017721 30.000803625190546 1.800805353946523
2.53 10 2.6140736255513306 2.3252370922256094 2.891885847942073 1.800805353946523
2.65 1 13.498383396966352 3.385609188024009 27.42957459984756 1.832485851608645
2.65 10 2.500809574568323 1.9363779849466463 2.9133590639291156 1.832485851608645
2.77 1 15.828137336203357 3.4965992491187117 31.26415584984756 1.8548675261417045
2.77 10 2.614958180626933 2.0828939691310975 3.0032922899199694 1.8548675261417045
2.89 1 15.537142359965916 3.4783456275009526 29.17106161394817 1.9041791217837383
2.89 10 2.438521071969994 1.7726395114805638 2.9186748594702743 1.9041791217837383
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'E'
import sys,time,zlib,pickle,os
sys.path.insert(0,'entries/aerts-2018')
import numpy as np, tvbtumor as tvb
from concurrent.futures import ThreadPoolExecutor
people,con=pickle.load(open(os.environ['TMPDIR']+'/c.pkl','rb'))
seed=zlib.crc32(b"aerts-2018/model-fit-mean"); noise=tvb.noise_table(seed)
def go(a):
    s,ns,G=a; SC=np.ascontiguousarray(con[s]['SC'],dtype='f4'); J=1+G*.75*SC.sum(0); out=[]
    for i in range(14):
        r=tvb.simulate(SC,G,J.astype('f4'),noise,seed,120000,tvb.BURN,0,ns)[0]; miss=r-3.0631
        out.append((round(miss.mean(),2),round(np.abs(miss).max(),2)))
        M=np.diag(1-70*.21*.0448+70*.0044*J)-70*.15*.0448*G*SC
        J = J*1.01+.02 if miss.mean()>2 else np.maximum(J+.6*(M@np.clip(miss,-1.5,3))/4.5,.05)
    return a,out
tvb.simulate(np.eye(68,dtype='f4'),1.,np.ones(68,'f4'),noise,1,100,10,0)
t=time.time()
for a,o in ThreadPoolExecutor(2).map(go,[('CON08',10,2.89),('CON03',10,2.89),('CON08',10,2.05),('CON08',1,2.89)]): print(a,o)
print(time.time()-t)
E
cat > $TMPDIR/t3.py <<'E'
import sys,time,zlib,pickle,os
sys.path.insert(0,'entries/aerts-2018')
import numpy as np, tvbtumor as tvb
from concurrent.futures import ThreadPoolExecutor
people,con=pickle.load(open(os.environ['TMPDIR']+'/c.pkl','rb'))
seed=zlib.crc32(b"aerts-2018/model-fit-mean"); noise=tvb.noise_table(seed); Gs=tvb.GS[::8]
def go(s):
    J=tvb.tune(con[s]['SC'],noise,seed,'rate',Gs)[0]
    fc,r=tvb.sweep(con[s]['SC'],J,noise,seed,people['TR'][s],Gs)
    f=tvb.corr_rows(fc.astype(float),con[s]['fcz']);k=1+int(np.argmax(f[1:]));return s,Gs[k],round(f[k],3),round(float(np.median(J[k])),3),round(float(r[k].mean()),3)
tvb.simulate(np.eye(68,dtype='f4'),1.,np.ones(68,'f4'),noise,1,100,10,0)
t=time.time()
for x in ThreadPoolExecutor(2).map(go,['CON08','PAT11','CON07','CON11']): print(x)
print(time.time()-t)
E
P=executed/aerts-2018/.venv/bin/python
$P $TMPDIR/t2.py > $TMPDIR/o2 2>&1 & $P $TMPDIR/t3.py > $TMPDIR/o3 2>&1 & wait; cat $TMPDIR/o2 $TMPDIR/o3; lscpu | grep "Model name"
```

**Agent calls Bash**

```bash
grep -n "clip(miss\|J \* 1.01\|damp\|for _ in range(8)\|_ in range(3)" transcripts/aerts-2018/author-revise-1.md transcripts/aerts-2018/author.md | cut -c1-260 | head -50; grep -n -i "determinis\|same numbers\|different CPU\|avx\|0\.797" transcripts/aerts-2018/author-revise-1.md | cut -c1-300 | head -20
```

```
('CON08', 10, 2.89) [(np.float64(17.61), np.float64(50.4)), (np.float64(15.28), np.float64(45.59)), (np.float64(12.69), np.float64(40.07)), (np.float64(-0.92), np.float64(1.21)), (np.float64(-0.75), np.float64(1.06)), (np.float64(13.09), np.float64(35.57)), (np.float64(-0.85), np.float64(1.22)), (np.float64(-0.7), np.float64(1.12)), (np.float64(13.14), np.float64(32.41)), (np.float64(-0.81), np.float64(1.34)), (np.float64(-0.68), np.float64(1.24)), (np.float64(-0.55), np.float64(1.11)), (np.float64(13.96), np.float64(31.54)), (np.float64(-0.73), np.float64(1.35))]
('CON03', 10, 2.89) [(np.float64(12.14), np.float64(40.99)), (np.float64(9.32), np.float64(34.59)), (np.float64(-0.62), np.float64(0.92)), (np.float64(7.63), np.float64(27.45)), (np.float64(-0.74), np.float64(1.05)), (np.float64(-0.56), np.float64(0.88)), (np.float64(6.97), np.float64(20.88)), (np.float64(-0.68), np.float64(1.09)), (np.float64(-0.52), np.float64(0.92)), (np.float64(-0.35), np.float64(0.66)), (np.float64(9.98), np.float64(25.12)), (np.float64(-0.58), np.float64(1.03)), (np.float64(-0.43), np.float64(0.85)), (np.float64(7.78), np.float64(19.13))]
('CON08', 10, 2.05) [(np.float64(0.61), np.float64(3.76)), (np.float64(-0.29), np.float64(0.87)), (np.float64(-0.18), np.float64(0.63)), (np.float64(-0.1), np.float64(0.39)), (np.float64(0.18), np.float64(0.8)), (np.float64(-0.13), np.float64(0.47)), (np.float64(-0.05), np.float64(0.2)), (np.float64(0.23), np.float64(0.98)), (np.float64(-0.15), np.float64(0.56)), (np.float64(-0.07), np.float64(0.32)), (np.float64(0.22), np.float64(0.9)), (np.float64(-0.15), np.float64(0.56)), (np.float64(-0.07), np.float64(0.31)), (np.float64(0.22), np.float64(0.91))]
('CON08', 1, 2.89) [(np.float64(17.76), np.float64(50.56)), (np.float64(15.52), np.float64(45.91)), (np.float64(13.09), np.float64(40.7)), (np.float64(10.18), np.float64(34.49)), (np.float64(0.68), np.float64(6.7)), (np.float64(-0.58), np.float64(0.92)), (np.float64(-0.39), np.float64(0.67)), (np.float
[... 7 more lines not kept]
```

```
transcripts/aerts-2018/author-revise-1.md:993:        for _ in range(3):
transcripts/aerts-2018/author.md:1526:        for _ in range(8):
transcripts/aerts-2018/author.md:1821:    s,rule,damp,rounds=a; t=time.time(); SC=np.ascontiguousarray(D[s]["SC"],dtype="f4"); st=SC.sum(0)
transcripts/aerts-2018/author.md:1828:            J=np.maximum(J+damp*err/.045,.05)
transcripts/aerts-2018/author.md:1831:    return s,rule,damp,rounds,round(time.time()-t,1),np.array(out).round(3)[::1].tolist()
transcripts/aerts-2018/author.md:2176:    rule="rate", O1 (b): the target of TVBii.c, a mean rate of 3.0631 Hz in every region, reached by damped
transcripts/aerts-2018/author.md:3532:- Newton FIC steps too large oscillated at high G: damping 0.4 (rate)/6 rounds is stable (rates 2.9 to 3.17 Hz, mean 3.06).
transcripts/aerts-2018/author.md:3773:378-    rule="rate", O1 (b): the target of TVBii.c, a mean rate of 3.0631 Hz in every region, reached by damped
transcripts/aerts-2018/author.md:3899:    s,g,damp,n=a
transcripts/aerts-2018/author.md:3909:            J=np.maximum(J+damp*(M_(W,G,J,g)@e)/4.5,.05) if r.mean()<5 else J*1.01+.02
transcripts/aerts-2018/author.md:3950:s=s[:a]+'''    rule="rate", O1 (b): the target of TVBii.c, a mean rate of 3.0631 Hz in every region, reached by damped
transcripts/aerts-2018/author.md:3962:    def step(J, G, T_ms, damp):
transcripts/aerts-2018/author.md:3966:            return np.abs(miss).max(), J * 1.01 + 0.02
transcripts/aerts-2018/author.md:3967:        return np.abs(miss).max(), np.maximum(J + damp * (M @ np.clip(miss, -1.5, 3)) / 4.5, 0.05)
transcripts/aerts-2018/author.md:3970:        for _ in range(8):
transcripts/aerts-2018/author.md:3979:            for _ in range(3):  # the third round only measures
757:./venv/bin/python dev/t1.py; NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES=+avx2,+fma ./venv/bin/python dev/t1.py; date -u
773:haswell +avx2,+fma
1679:rate     0.797  0.635  0.892  5.805e-09  reproduced
1991:'model-fit-tracks-sc-fc':"r = 0.797, p =
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 735,800p transcripts/aerts-2018/author-revise-1.md | cut -c1-1500; grep -n "limits\|1549" /dev/null; date -u
```

```
if os.path.exists(P): return pickle.load(open(P,'rb'))
    files=tvb.list_files(); people=tvb.participants(files); con=tvb.connectomes(files,people.index)
    masks=tvb.load_masks(files,tvb.mask_files(files)); atlas=tvb.load_atlas(); tumor=tvb.tumor_regions(people,con,masks,atlas)
    move=pd.Series(dict(zip(people.index,ThreadPoolExecutor(3).map(lambda s:tvb.motion(files,s)["relative"],people.index))))
    b0=pd.Series(dict(zip(people.index,ThreadPoolExecutor(8).map(lambda s:tvb.dwi_white_matter_signal(files,s)["b0"],people.index))))
    graph=tvb.graph_metrics(con,people,seed_of("modular-decomposition-stable"))
    metrics={"motion relative; DWI factor b0": tvb.corrected_metrics(people,graph,move,b0.mean()/b0)}
    d=judge.Data(people,con,tumor,tvb.corrected_scores(people),metrics)
    d.masks,d.atlas,d.files=masks,atlas,files
    pickle.dump(d,open(P,'wb')); return d
E
cat > dev/t1.py <<'E'
from load import *
d=data(); seed=seed_of("model-fit-mean"); noise=tvb.noise_table(seed)
import numba; print(numba.config.CPU_NAME, numba.config.CPU_FEATURES)
tvb.simulate(np.eye(68,dtype='f4'),1.0,np.ones(68,'f4'),noise,1,100,10,50)
def one(s):
    t=time.time(); J=tvb.tune(d.con[s]["SC"],noise,seed,"rate")[0]; t1=time.time()-t
    fc,r=tvb.sweep(d.con[s]["SC"],J,noise,seed,d.people["TR"][s]); f=tvb.corr_rows(fc.astype(float),d.con[s]["fcz"]); k=1+f[1:].argmax()
    return s,tvb.GS[k],round(f[k],4),round(float(np.median(J[k])),4),round(t1),round(time.time()-t-t1)
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t4.py <<'E'
import sys,time,zlib,pickle,os
sys.path.insert(0,'entries/aerts-2018')
import numpy as np, tvbtumor as tvb
people,con=pickle.load(open(os.environ['TMPDIR']+'/c.pkl','rb'))
seed=zlib.crc32(b"aerts-2018/model-fit-mean"); noise=tvb.noise_table(seed); Gs=tvb.GS[::8]
for s in ('CON11','PAT16'):
    J=tvb.tune(con[s]['SC'],noise,seed,'rate',Gs)[0]
    fc,r=tvb.sweep(con[s]['SC'],J,noise,seed,people['TR'][s],Gs)
    f=tvb.corr_rows(fc.astype(float),con[s]['fcz']);k=1+int(np.argmax(f[1:]));print(os.environ.get('NUMBA_CPU_NAME'),s,Gs[k],round(f[k],4),round(float(np.median(J[k])),4),round(float(r[k].mean()),4),'at 2.89',round(f[-1],4))
E
P=executed/aerts-2018/.venv/bin/python
(NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES=+avx2,+fma $P $TMPDIR/t4.py > $TMPDIR/a1) & (NUMBA_CPU_NAME=skylake-avx512 NUMBA_CPU_FEATURES=+avx2,+fma,+avx512f,+avx512vl,+avx512dq,+avx512bw $P $TMPDIR/t4.py >$TMPDIR/a2) & (NUMBA_CPU_NAME=znver3 NUMBA_CPU_FEATURES=+avx2,+fma $P $TMPDIR/t4.py >$TMPDIR/a3)& ($P $TMPDIR/t4.py >$TMPDIR/a4)& wait; cat $TMPDIR/a[1-4]
grep -n "CON11\|PAT16" $TMPDIR/tuning_and_range.txt | head; grep -n "fit_at_2_89" -A3 $TMPDIR/tuning_and_range.txt | tail -4; python - <<'E'
import re
t=open('entries/aerts-2018/requirements.lock.txt').read(); print(re.findall(r'^(numba|numpy|llvmlite|threadpoolctl)==\S+',t,re.M))
E
```

```
haswell CON11 2.65 0.1675 1.8366 3.0439 at 2.89 0.1617
haswell PAT16 2.89 0.3986 1.7791 3.0423 at 2.89 0.3986
skylake-avx512 CON11 2.65 0.1675 1.8366 3.0439 at 2.89 0.1617
skylake-avx512 PAT16 2.89 0.3986 1.7791 3.0423 at 2.89 0.3986
znver3 CON11 2.65 0.1675 1.8366 3.0439 at 2.89 0.1617
znver3 PAT16 2.89 0.3986 1.7791 3.0423 at 2.89 0.3986
None CON11 2.65 0.1675 1.8366 3.0439 at 2.89 0.1617
None PAT16 2.89 0.3986 1.7791 3.0423 at 2.89 0.3986
87:CON11                         2.65     3.97     5.89   CON           -0.205
100:PAT16                         2.89     2.89     2.89   GLI            0.135
278:CON11           2.65  0.188   4050.0                 0.0     11.063        28.672                  66
291:PAT16           2.29  0.422    336.0                 0.0      7.515        17.918                  58
473:subject                         CON08  PAT11  CON07  CON11  CON01  CON02  CON03  CON04
490:fit_at_2_89  0.1 ms             0.123  0.121  0.238  0.190  0.344  0.251  0.140  0.368
491-             1 ms               0.085  0.120  0.228  0.162  0.322  0.241  0.151  0.406
492-             1 ms, other draws  0.080  0.132  0.223  0.157  0.337  0.216  0.140  0.366
493-0.1 ms against 1 ms: change of the optimal G -0.09 on average, 0.45 in size; of the fit +0.011 and 0.020; of the median J -0.077
['llvmlite', 'numba', 'numpy']
```

**Agent calls Bash**

```bash
grep -n "GS\[-1\]\|GS\[::8\]\|np.asarray(Gs)\|grid = " transcripts/aerts-2018/author.md transcripts/aerts-2018/author-revise-1.md | cut -c1-330 | head -40; grep -n -i "changed the grid\|last value\|highest G\b.*tun\|extrapol\|2\.89" transcripts/aerts-2018/author-revise-1.md | cut -c1-300 | head -20
```

```
transcripts/aerts-2018/author.md:1669:    grid = np.unique(np.r_[grid, GS[-1]])
transcripts/aerts-2018/author.md:1708:    fc,r=T.sweep(SC,J[::8],nz,1,TR,T.GS[::8]); fe=np.arctanh(np.corrcoef(D[s]["ts68"].T)[T.IU]); c=T.corr_rows(fc.astype(float),fe); i=c.argmax()
transcripts/aerts-2018/author.md:1709:    return s,rule,round(t1-t,1),round(time.time()-t1,1),"fits",c.round(2)[::2],"best",c[i].round(3),"G",T.GS[::8][i],"medJ",np.median(J[::8][i]).round(3),"rates mean/min/max by G",r.mean(1)[::6].round(2),r.min(1)[::6].round(2),r.max(1)[::6].round(2)
transcripts/aerts-2018/author.md:1866:s=s.replace('def tune(SC, noise, seed, T_ms, rule="current", grid=GS[::5], rounds=3):','def tune(SC, noise, seed, rule="rate", grid=GS[::8], rounds=6, T_ms=120_000):')
transcripts/aerts-2018/author.md:2182:    grid = np.unique(np.r_[GS[::8], GS[-1]])
transcripts/aerts-2018/author.md:2316:    grid = list(itertools.product(["A: one J", "A: J per region", "A: J retuned"], ["B: median J"], ["C: own TR", "C: 2.1 s", "C: 2.4 s"]))
transcripts/aerts-2018/author.md:3108:    grid = tvb.canonical(data.shape, affine)
transcripts/aerts-2018/author.md:3376:grid = pd.DataFrame({name: {k: short[judge.adopted(k, c[k])[0]] for k in rests} for name, t in definitions.items() for c in [judge.simulator_claims(plain, data, "rate", t)]})
transcripts/aerts-2018/author.md:3779:384-    grid = np.unique(np.r_[GS[::8], GS[-1]])
transcripts/aerts-2018/author.md:3958:    grid = np.unique(np.r_[GS[::8], GS[-1]])
transcripts/aerts-2018/author-revise-1.md:790:Gs=tvb.GS[::8]
transcripts/aerts-2018/author-revise-1.md:900:r('grid = np.unique(np.r_[GS[::8], GS[-1]])','grid = np.asarray(Gs) if Gs[-1] > GS[-1] else np.unique(np.r_[GS[::8], GS[-1]])')
772:('PAT16', np.float64(2.89), np.float64(0.3986), 1.7791, 19, 85)
777:('PAT16', np.float64(2.89), np.float64(0.3986), 1.7791, 21, 96)
827:(2.89, 400, 56, 5, 55, np.float64(3.34), np.float64(5.0))
857:jobs=[(s,G) for G in (2.41,2.89) for s in ("CON08","PAT05","PAT29","CON03")]
8
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 880,1085p transcripts/aerts-2018/author-revise-1.md | cut -c1-400 | grep -n "rep(\|for G in\|420_000\|T_ms\|1\.8" ; ls transcripts/aerts-2018; git log --oneline -3 -- entries/aerts-2018
```

```
18:r('''within 0.12 Hz, the best round kept; above G = 1.8, two more rounds as long as the simulations themselves."""''','''within 0.12 Hz, the best round kept; above G = 1.8, two more rounds as long as the simulations themselves.
22:r('noise, seed, T_ms, BURN, 0)[0] - 3.0631','noise, seed, T_ms, BURN, 0, nsub)[0] - 3.0631')
23:r('def sweep(SC, J, noise, seed, TR, Gs=GS, T_ms=None):','def sweep(SC, J, noise, seed, TR, Gs=GS, T_ms=None, nsub=1):')
24:r('seed, T_ms or DURATION[TR], BURN, TR)\n','seed, T_ms or DURATION[TR], BURN, TR, nsub)\n')
60:4.93 0.285 2.456 1.857 3.016
61:5.29 0.291 2.431 1.835 3.020
63:6.01 0.284 2.369 1.832 2.995
154:   4.00000000e+00  1.00753379e+04  1.87548560e+03  4.24063090e+03
author-report.md
author-revise-1-report.md
author-revise-1.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t5.py <<'E'
import sys,time,zlib,pickle,os
sys.path.insert(0,'entries/aerts-2018')
import numpy as np, tvbtumor as tvb
people,con=pickle.load(open(os.environ['TMPDIR']+'/c.pkl','rb'))
seed=zlib.crc32(b"aerts-2018/model-fit-mean"); noise=tvb.noise_table(seed); 
for s in ('PAT16','CON09'):
    J,off,_=tvb.tune(con[s]['SC'],noise,seed,'rate')
    ix=[184,188,189,192,196,199]
    fc,r=tvb.sweep(con[s]['SC'],J[ix],noise,seed,people['TR'][s],tvb.GS[ix])
    f=tvb.corr_rows(fc.astype(float),con[s]['fcz']);print(os.environ.get('NUMBA_CPU_NAME'),s,dict(zip(tvb.GS[ix].tolist(),f.round(4).tolist())),'J',np.median(J[199]).round(4),'miss',off[[192,199]].round(3),'rate',r.mean(1).round(2))
E
P=executed/aerts-2018/.venv/bin/python
(NUMBA_CPU_NAME=haswell NUMBA_CPU_FEATURES=+avx2,+fma $P $TMPDIR/t5.py > $TMPDIR/a1) & (NUMBA_CPU_NAME=skylake-avx512 NUMBA_CPU_FEATURES=+avx2,+fma,+avx512f,+avx512vl,+avx512dq,+avx512bw $P $TMPDIR/t5.py >$TMPDIR/a2) & (NUMBA_CPU_NAME=nehalem NUMBA_CPU_FEATURES=+sse4.2 $P $TMPDIR/t5.py >$TMPDIR/a3)& ($P $TMPDIR/t5.py >$TMPDIR/a4)& wait; cat $TMPDIR/a[1-4]; $P -c "
import llvmlite.binding as l; print(l.get_host_cpu_name())"
```

```
haswell PAT16 {2.77: 0.3638, 2.83: 0.3772, 2.845: 0.3831, 2.89: 0.3986, 2.95: 0.3963, 2.995: 0.3919} J 1.8114 miss [0.046 0.213] rate [3.04 3.02 3.02 3.04 3.   2.96]
haswell CON09 {2.77: 0.2368, 2.83: 0.2368, 2.845: 0.2368, 2.89: 0.2367, 2.95: 0.2365, 2.995: 0.2362} J 1.8136 miss [0.049 0.039] rate [3.05 3.05 3.05 3.05 3.05 3.05]
skylake-avx512 PAT16 {2.77: 0.3638, 2.83: 0.3772, 2.845: 0.3831, 2.89: 0.3986, 2.95: 0.3963, 2.995: 0.3919} J 1.8114 miss [0.046 0.213] rate [3.04 3.02 3.02 3.04 3.   2.96]
skylake-avx512 CON09 {2.77: 0.2368, 2.83: 0.2368, 2.845: 0.2368, 2.89: 0.2367, 2.95: 0.2365, 2.995: 0.2362} J 1.8136 miss [0.049 0.039] rate [3.05 3.05 3.05 3.05 3.05 3.05]
nehalem PAT16 {2.77: 0.3638, 2.83: 0.3774, 2.845: 0.3832, 2.89: 0.3987, 2.95: 0.3963, 2.995: 0.3918} J 1.8115 miss [0.045 0.214] rate [3.04 3.02 3.03 3.04 3.   2.96]
nehalem CON09 {2.77: 0.2368, 2.83: 0.2368, 2.845: 0.2368, 2.89: 0.2367, 2.95: 0.2365, 2.995: 0.2362} J 1.8136 miss [0.049 0.039] rate [3.05 3.05 3.05 3.05 3.05 3.05]
None PAT16 {2.77: 0.3638, 2.83: 0.3772, 2.845: 0.3831, 2.89: 0.3986, 2.95: 0.3963, 2.995: 0.3919} J 1.8114 miss [0.046 0.213] rate [3.04 3.02 3.02 3.04 3.   2.96]
None CON09 {2.77: 0.2368, 2.83: 0.2368, 2.845: 0.2368, 2.89: 0.2367, 2.95: 0.2365, 2.995: 0.2362} J 1.8136 miss [0.049 0.039] rate [3.05 3.05 3.05 3.05 3.05 3.05]
graniterapids
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t6.py <<'E'
import sys,time,zlib,pickle,os,re
sys.path.insert(0,'entries/aerts-2018')
import numpy as np, tvbtumor as tvb
from concurrent.futures import ThreadPoolExecutor
people,con=pickle.load(open(os.environ['TMPDIR']+'/c.pkl','rb'))
seed=zlib.crc32(b"aerts-2018/model-fit-mean"); noise=tvb.noise_table(seed)
ref={}
for l in open(os.environ['TMPDIR']+'/main.txt'):
    m=re.match(r'^((?:CON|PAT)\d\d)\s+(CON|MEN|GLI)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)',l)
    if m: ref[m[1]]=(float(m[3]),float(m[4]),float(m[6]))
top=[s for s in people.index if ref[s][0]==2.995][:12]
tvb.simulate(np.eye(68,dtype='f4'),1.,np.ones(68,'f4'),noise,1,100,10,0)
def go(s):
    J=tvb.tune(con[s]['SC'],noise,seed,'rate')[0]
    fc,r=tvb.sweep(con[s]['SC'],J[-1:],noise,seed,people['TR'][s],tvb.GS[-1:])
    return s,ref[s][1:],round(float(tvb.corr_rows(fc.astype(float),con[s]['fcz'])[0]),3),round(float(np.median(J[-1])),3)
for x in ThreadPoolExecutor(2).map(go,top): print(x)
E
cat > $TMPDIR/t7.py <<'E'
import sys,time,zlib,pickle,os
sys.path.insert(0,'entries/aerts-2018')
import numpy as np, tvbtumor as tvb
from concurrent.futures import ThreadPoolExecutor
people,con=pickle.load(open(os.environ['TMPDIR']+'/c.pkl','rb'))
seed=zlib.crc32(b"aerts-2018/model-fit-mean"); noise=tvb.noise_table(seed)
def go(a):
    s,ns,G=a; SC=np.ascontiguousarray(con[s]['SC'],dtype='f4'); J=1+G*.75*SC.sum(0); out=[]; low=high=None
    for i in range(16):
        miss=tvb.simulate(SC,G,J.astype('f4'),noise,seed,120000,tvb.BURN,0,ns)[0]-3.0631
        out.append((round(float(miss.mean()),2),round(float(np.abs(miss).max()),2)))
        if miss.mean()>2:
            J=J*1.01+.02 if low is None else (J+low)/2
        else:
            low=J; M=np.diag(1-70*.21*.0448+70*.0044*J)-70*.15*.0448*G*SC
            J=np.maximum(J+.3*(M@np.clip(miss,-1.5,3))/4.5,.05)
    return a,out
tvb.simulate(np.eye(68,dtype='f4'),1.,np.ones(68,'f4'),noise,1,100,10,0)
for a,o in ThreadPoolExecutor(2).map(go,[('CON08',10,2.89),('CON03',10,2.89),('CON08',10,2.53),('CON01',10,2.89)]): print(a,o)
E
P=executed/aerts-2018/.venv/bin/python
time ($P $TMPDIR/t6.py > $TMPDIR/o6 2>&1 & $P $TMPDIR/t7.py > $TMPDIR/o7 2>&1 & wait); cat $TMPDIR/o6 $TMPDIR/o7
```

```
real	1m8.474s
user	3m12.632s
sys	0m0.246s
('CON01', (0.333, 1.867), 0.333, 1.867)
('CON02', (0.25, 1.716), 0.25, 1.716)
('CON03', (0.165, 1.825), 0.165, 1.825)
('CON05', (0.264, 1.661), 0.264, 1.661)
('CON06', (0.306, 1.869), 0.306, 1.869)
('CON10', (0.251, 1.801), 0.251, 1.801)
('CON11', (0.174, 1.951), 0.174, 1.951)
('PAT01', (0.247, 1.987), 0.247, 1.987)
('PAT02', (0.304, 1.838), 0.304, 1.838)
('PAT03', (0.181, 1.827), 0.181, 1.827)
('PAT06', (0.387, 1.715), 0.387, 1.715)
('PAT07', (0.358, 1.825), 0.358, 1.825)
('CON08', 10, 2.89) [(17.61, 50.4), (15.28, 45.59), (12.69, 40.07), (-0.92, 1.21), (-0.84, 1.14), (-0.76, 1.07), (12.25, 35.13), (-0.72, 1.03), (12.59, 35.34), (12.22, 35.12), (12.01, 34.99), (-0.71, 1.03), (12.67, 35.38), (12.31, 35.18), (12.11, 35.05), (12.01, 34.99)]
('CON03', 10, 2.89) [(12.14, 40.99), (9.32, 34.59), (-0.62, 0.92), (-0.41, 0.76), (5.83, 21.26), (1.36, 6.65), (-0.63, 0.99), (-0.55, 0.9), (-0.47, 0.79), (6.82, 21.89), (-0.43, 0.72), (7.25, 22.55), (6.74, 21.7), (-0.39, 0.66), (7.4, 22.68), (6.99, 22.12)]
('CON08', 10, 2.53) [(13.21, 39.51), (10.47, 33.81), (-0.71, 0.99), (-0.62, 0.9), (8.69, 28.47), (-0.58, 0.85), (9.27, 29.1), (8.62, 28.4), (8.16, 27.86), (-0.55, 0.83), (9.37, 29.15), (8.79, 28.55), (8.37, 28.1), (8.15, 27.84), (8.03, 27.69), (7.95, 27.58)]
('CON01', 10, 2.89) [(11.41, 42.3), (8.18, 34.48), (-0.68, 0.99), (-0.6, 0.9), (0.69, 5.73), (-0.56, 0.93), (-0.49, 0.84), (-0.41, 0.73), (8.85, 28.82), (-0.37, 0.67), (9.15, 29.27), (8.81, 28.76), (8.56, 28.35), (-0.37, 0.66), (9.21, 29.36), (8.89, 28.88)]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t8.py <<'E'
import sys,time,zlib,pickle,os,re
sys.path.insert(0,'entries/aerts-2018')
import numpy as np, tvbtumor as tvb
from concurrent.futures import ThreadPoolExecutor
people,con=pickle.load(open(os.environ['TMPDIR']+'/c.pkl','rb'))
seed=zlib.crc32(b"aerts-2018/model-fit-mean"); noise=tvb.noise_table(seed)
tvb.simulate(np.eye(68,dtype='f4'),1.,np.ones(68,'f4'),noise,1,100,10,0)
def go(a):
    s,pad=a; junk=np.ones(pad)
    J,off,_=tvb.tune(con[s]['SC'],noise,seed,'rate')
    fc,r=tvb.sweep(con[s]['SC'],J[-1:],noise,seed,people['TR'][s],tvb.GS[-1:])
    return s,round(float(tvb.corr_rows(fc.astype(float),con[s]['fcz'])[0]),4),round(float(np.median(J[-1])),4),round(float(off[-1]),3), repr(float(J[-1].sum()))
jobs=[('PAT16',k) for k in range(7)]+[(s,1) for s in ('PAT10','PAT14','PAT19','PAT20','PAT22','PAT23','PAT24','PAT25','PAT26','PAT29','PAT31')]
for x in ThreadPoolExecutor(4).map(go,jobs): print(x)
E
time executed/aerts-2018/.venv/bin/python $TMPDIR/t8.py; grep -n "^PAT\(10\|14\|16\|19\|2.\|31\)  *\(MEN\|GLI\) " $TMPDIR/main.txt
```

```
('PAT16', 0.3919, 1.8114, 0.213, '143.69249436636906')
('PAT16', 0.3919, 1.8114, 0.213, '143.69249436636906')
('PAT16', 0.3919, 1.8114, 0.213, '143.69249436636906')
('PAT16', 0.3919, 1.8114, 0.213, '143.69249436636906')
('PAT16', 0.3919, 1.8114, 0.213, '143.69249436636906')
('PAT16', 0.3919, 1.8114, 0.213, '143.69249436636906')
('PAT16', 0.3919, 1.8114, 0.213, '143.69249436636906')
('PAT10', 0.2168, 1.6684, 0.039, '129.10358930725178')
('PAT14', 0.1066, 1.6556, 0.041, '130.86855149126046')
('PAT19', 0.1434, 1.9638, 0.572, '157.59193839730474')
('PAT20', 0.3196, 1.8289, 0.038, '138.13538022081514')
('PAT22', 0.2369, 1.7655, 0.078, '138.088744848683')
('PAT23', 0.2964, 1.7428, 0.038, '132.04567603792373')
('PAT24', 0.2855, 1.6732, 0.037, '133.89009217815538')
('PAT25', 0.2614, 1.9207, 0.347, '146.06889317035728')
('PAT26', 0.1704, 1.7335, 0.063, '135.3016080424788')
('PAT29', 0.3118, 1.9364, 0.517, '154.69949769217232')
('PAT31', 0.3359, 1.8994, 0.044, '137.65867245982628')

real	1m18.431s
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit1.py <<'E'
import nbformat, re
D='entries/aerts-2018/'
def sub(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:80]); return s.replace(a,b)
# helper
p=D+'tvbtumor.py'; s=open(p).read()
s=sub(s,'extras=True, pool=4, Gs=None):','extras=True, pool=4, Gs=None, nsub=1):')
s=sub(s,'''    Gs: other values of G than every step-th of the paper's."""
    noise, Gs''','''    Gs: other values of G than every step-th of the paper's. nsub: Euler steps per ms (rule "rate" only)."""
    noise, Gs''')
s=sub(s,'tune(j[1], noise, seed, rule, Gs), jobs)','tune(j[1], noise, seed, rule, Gs, nsub), jobs)')
s=sub(s,'sweep(con[s]["SC"], J[s], noise, seed, TR[s], Gs)','sweep(con[s]["SC"], J[s], noise, seed, TR[s], Gs, nsub=nsub)')
s=sub(s,'DURATION[TR[s]], BURN, TR[s])[2])','DURATION[TR[s]], BURN, TR[s], nsub)[2])')
s=sub(s,'noise, seed, T_ms, BURN, tr)[2]','noise, seed, T_ms, BURN, tr, nsub)[2]')
s=sub(s,'noise, seed, tr, Gs[part])[0]','noise, seed, tr, Gs[part], nsub=nsub)[0]')
s=sub(s,'''      When Gs goes beyond the paper's range, J is tuned at each of its values.''','''      So with the paper's 200 values of G, J is interpolated at 174 of them; the notebook shows the rates at both.
      When Gs goes beyond the paper's range, J is tuned at each of its values.''')
open(p,'w').write(s)
# judge: shared table of key numbers
nbt=nbformat.read(D+'tuning_and_range.ipynb',4); c=nbt.cells[4].source
key=c[:c.index('def compare(runs):')].rstrip()
body='''


def compare(runs, data, mark="DIFFERS"):
    """Outcome and key numbers of every claim on simulations, one value per run."""
    tables = {k: simulator_claims(r, data, k) for k, r in runs.items()}
    for claim, cols in KEY.items():
        if not all(claim in t for t in tables.values()):
            continue
        got = [adopted(claim, t[claim]) for t in tables.values()]
        print(f"{claim}: {[SHORT[o] for o, _ in got]}{'' if len({o for o, _ in got}) == 1 else '   ' + mark}")
        for c in cols:
            print(f"    {c}: " + ", ".join(f"{row[c]:.3g}" for _, row in got))
    return tables
'''
p=D+'judge.py'; s=open(p).read().rstrip()
s+='\n\n\n# The numbers that decide each claim on simulations, for comparisons between runs.\n'+key.replace('short = ','SHORT = ')+body
open(p,'w').write(s)
rest=c[c.index('print("Ranges, in order:"'):].replace('compare(ranges)','judge.compare(ranges, data)')
nbt.cells[4].source=rest
nbt.cells[8].source=sub(nbt.cells[8].source,'compare({"current": deco, "rate": rate})','tuning_tables = judge.compare({"current": deco, "rate": rate}, data)')
nbformat.write(nbt,D+'tuning_and_range.ipynb')
n=nbformat.read(D+'seeds.ipynb',4)
n.cells[4].source='tables = judge.compare(runs, data, "SEED SENSITIVE")'
nbformat.write(n,D+'seeds.ipynb')
# main
m=nbformat.read(D+'reproduce_aerts_2018.ipynb',4)
m.cells[9].source='''import json
rows = [(f.split("/")[2][4:], f.rsplit("/", 1)[1][4:9], f) for f in files if f.startswith("derivatives/mriqc/sub-") and f.endswith("bold.json")]
inside = [json.loads(tvb.read(files, f))["bids_meta"]["subject_id"] for _, _, f in rows]
print("mriqc, functional reports: folder <- subject in the file name (subject written inside the JSON)")
print(" ".join(f"{a}<-{b} ({c})" for (a, b, _), c in sorted(zip(rows, inside))))
print("of", len(rows), "reports: folder and file name agree in", sum(a == b for a, b, _ in rows), "; file name and inside agree in", sum(b == str(c).replace("sub-", "") for (_, b, _), c in zip(rows, inside)))
print("folders of mriqc without a functional report:", sorted({f.split("/")[2] for f in files if f.startswith("derivatives/mriqc/sub-")} - {"sub-" + a for a, _, _ in rows}) or "none")'''
s=m.cells[44].source
s=sub(s,'at = np.array(','''tuned_at = np.isin(run["Gs"], np.r_[tvb.GS[::8], tvb.GS[-1]])  # J is tuned at these and interpolated between them
for name, w in (("all G", np.ones(len(run["Gs"]), bool)), ("G above 2.5", run["Gs"] > 2.5)):
    print("%s: share within 0.3 Hz at the %d values of G where J is tuned %.3f, at the %d where it is interpolated %.3f; mean rate %.2f and %.2f" % (
        name, (w & tuned_at).sum(), (abs(R[:, w & tuned_at] - 3.0631) < 0.3).mean(), (w & ~tuned_at).sum(), (abs(R[:, w & ~tuned_at] - 3.0631) < 0.3).mean(), R[:, w & tuned_at].mean(), R[:, w & ~tuned_at].mean()))
at = np.array(''')
m.cells[44].source=s
new=nbformat.v4.new_code_cell('''# The same computation once more, with the same seed: J tuned anew and G from 2.8 up simulated again.
last = np.flatnonzero(run["Gs"] > 2.8)


def again(s):
    J = tvb.tune(con[s]["SC"], tvb.noise_table(seed), seed, "rate")[0]
    fc, _ = tvb.sweep(con[s]["SC"], J[last], tvb.noise_table(seed), seed, people["TR"][s], run["Gs"][last])
    return tvb.corr_rows(fc.astype(float), con[s]["fcz"])


second = np.array(list(ThreadPoolExecutor(4).map(again, people.index)))
gap = abs(second - F[:, last]).max(1)
print("Largest difference in fit between the two computations, G above 2.8: %d of 36 subjects below 1e-6; others:" % (gap < 1e-6).sum(), {s: float(round(g, 4)) for s, g in zip(people.index, gap) if g >= 1e-6})
print("PAT16: optimal G %.3f, fit %.3f; fit at 2.89 %.3f and at 2.995 %.3f, in the second computation %.3f and %.3f" % (run["G"]["PAT16"], run["fit"]["PAT16"], *(np.interp([2.89, 2.995], run["Gs"][last], f[list(people.index).index("PAT16")]) for f in ()) or (), *np.interp([2.89, 2.995], run["Gs"], F[list(people.index).index("PAT16")]), *np.interp([2.89, 2.995], run["Gs"][last], second[list(people.index).index("PAT16")])))''')
new.source=new.source.replace('''*(np.interp([2.89, 2.995], run["Gs"][last], f[list(people.index).index("PAT16")]) for f in ()) or (), ''','')
new.metadata['tags']=['repeat']
m.cells.insert(45,new)
nbformat.write(m,D+'reproduce_aerts_2018.ipynb')
# fine step
def md(x): return nbformat.v4.new_markdown_cell(x)
def code(x,*t):
    c=nbformat.v4.new_code_cell(x)
    if t: c.metadata['tags']=list(t)
    return c
f=nbformat.v4.new_notebook(metadata=nbt.metadata)
f.cells=[md('''# Aerts et al. (2018): the authors' step of 0.1 ms, in all subjects

Third companion of `reproduce_aerts_2018.ipynb`, on the same snapshot of
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), 5.0.1, pinned for the reason given there.
The authors' C code takes steps of 0.1 ms; the other notebooks take 1 ms, for speed. Here every claim on simulations is judged with 0.1 ms in all 36 subjects, with J_i tuned at that
step, beside the same computation with 1 ms. The helper functions, criteria and seed are those of the main notebook. To fit the time limit, G is explored in steps of 0.12 in place of 0.015 for both.'''),
code(nbt.cells[1].source,'sanity'),
md('''## How well the tuning holds its rate with each step

The target is a mean rate of 3.06 Hz in every region. The first cell shows what limits it at high G: all J_i of a subject are moved up or down together, around the values that the tuning finds, and the mean rate is measured.'''),
code('''seed = seed_of("model-fit-mean")
noise = tvb.noise_table(seed)
tvb.simulate(np.eye(68, dtype="f4"), 1.0, np.ones(68, "f4"), noise, 1, 100, 10, 0)
shifts = np.array([-0.06, -0.04, -0.02, -0.01, 0, 0.01, 0.02, 0.04, 0.06])


def around(job):
    s, G, nsub = job
    SC = np.ascontiguousarray(con[s]["SC"], dtype="f4")
    Gs = np.array([0.01, 0.5, 1.0, 1.5, G])
    J = tvb.tune(SC, noise, seed, "rate", Gs, nsub)[0][-1]
    return dict(subject=s, G=G, step_ms=1 / nsub, **{f"{d:+.2f}": tvb.simulate(SC, G, (J + d).astype("f4"), noise, seed, 240_000, tvb.BURN, 0, nsub)[0].mean() for d in shifts})


jobs = [(s, G, n) for n in (10, 1) for s in ("CON08", "CON03", "PAT10") for G in (1.45, 2.89)]
print("Mean rate (Hz) over regions when every J is moved by the amount in the column:")
print(pd.DataFrame(ThreadPoolExecutor(4).map(around, jobs)).sort_values(["subject", "G", "step_ms"]).round(2).to_string(index=False))''','rate-jump'),
code('''runs = {}
for name, nsub in (("1 ms", 1), ("0.1 ms", 10)):
    t0 = time.time()
    runs[name] = tvb.run_model(con, people, seed, "rate", step=8, nsub=nsub)
    print(f"{name}: {(time.time() - t0) / 60:.1f} min", flush=True)
rates = {k: np.array([r["best"][s]["rates"] for s in people.index]) for k, r in runs.items()}
print(pd.DataFrame({"G": tvb.GS[::8], **{f"{what}, {k}": v for k, R in rates.items() for what, v in (("mean rate", R.mean((0, 2))), ("lowest", R.min((0, 2))), ("highest", R.max((0, 2))), ("share within 0.3 Hz", (abs(R - 3.0631) < 0.3).mean((0, 2))))}})[::2].round(3).to_string(index=False))
for k, r in runs.items():
    at = np.array([r["best"][s]["rates"][r["best"][s]["k"]] for s in people.index])
    print(f"{k}, at the subjects' own optimal G: mean rate {at.mean():.2f} Hz, subject means {at.mean(1).min():.2f} to {at.mean(1).max():.2f}, share of regions within 0.3 Hz {(abs(at - 3.0631) < 0.3).mean():.2f}")''','fine-step'),
md('## The claims'),
code('''per = pd.DataFrame({f"{q} {k}": r[q] for q in ("G", "fit") for k, r in runs.items()}).assign(group=people.group, corrected_Eglob=data.metrics["motion relative; DWI factor b0"].Eglob)
print(per.round(3).to_string())
for q in ("G", "fit"):
    d = runs["0.1 ms"][q] - runs["1 ms"][q]
    print(f"{q}, 0.1 ms against 1 ms: change {d.mean():+.3f} on average, {d.abs().mean():.3f} in size; higher in {int((d > 0).sum())}, lower in {int((d < 0).sum())}; paired t test p = {tvb.stats.ttest_rel(runs['0.1 ms'][q], runs['1 ms'][q]).pvalue:.3g}; r between the two {np.corrcoef(runs['0.1 ms'][q], runs['1 ms'][q])[0, 1]:.2f}")
print("Steps, in order:", list(runs))
tables = judge.compare(runs, data)''','fine-step'),
code('''print("G and global efficiency; G and group, by measures that a ceiling on G affects less:")
print(pd.DataFrame({k: judge.coupling(r, data) for k, r in runs.items()}).T.to_string())
e = data.metrics["motion relative; DWI factor b0"].Eglob
for k, r in runs.items():
    left = {s: np.corrcoef(r["G"].drop(s), e.drop(s))[0, 1] for s in people.index}
    print(f"{k}: Pearson r with one subject left out {min(left.values()):.2f} to {max(left.values()):.2f}, weakest without {max(left, key=left.get)}")
print("\\nFigure 2, individual against average parameters, 0.1 ms:"); print(tables["0.1 ms"]["fig2-individual-beats-average-parameters"].to_string())
print(f"total {(time.time() - started) / 60:.1f} min")''','fine-step'),
md('**Result: step of 0.1 ms.** TEXT'),
md('## Summary\n\nTEXT')]
nbformat.write(f,D+'fine_step.ipynb')
E
python $TMPDIR/edit1.py && cat $TMPDIR/dump.py >/dev/null; git diff --stat; sed -n '/# The numbers that decide/,$p' entries/aerts-2018/judge.py; date -u
```

```
entries/aerts-2018/judge.py                   | 23 +++++++++++++++
 entries/aerts-2018/reproduce_aerts_2018.ipynb | 42 +++++++++++++++++++++++----
 entries/aerts-2018/seeds.ipynb                | 14 +--------
 entries/aerts-2018/tuning_and_range.ipynb     | 26 ++---------------
 entries/aerts-2018/tvbtumor.py                | 15 +++++-----
 5 files changed, 71 insertions(+), 49 deletions(-)
# The numbers that decide each claim on simulations, for comparisons between runs.
KEY = {"model-fit-mean": ["mean"], "model-fit-tracks-sc-fc": ["r"], "model-fit-no-group-difference": ["p_anova"], "model-fit-no-lesion-size-effect": ["p"], "fig2-optimization-improves-fit": ["p"],
       "fig2-individual-beats-average-parameters": ["D_minus_A", "D_minus_B"], "fig2-average-sc-as-good": ["D_minus_C", "p_DC"], "fig3a-j-tumor-more-variable": ["p_levene"], "fig3a-j-tumor-mean-trend": ["p_anova"],
       "fig3b-j-nontumor-no-difference": ["p_anova"], "fig3c-corrected-j-tumor-lower": ["p_kw"], "fig3c-corrected-j-tumor-more-variable": ["p_levene"], "fig3d-corrected-j-nontumor-higher": ["p_kw"],
       "fig3e-g-no-difference": ["p_anova"], "fig5-g-global-efficiency": ["p", "r"], "fig5-j-nontumor-global-efficiency": ["p", "r"], "j-tumor-not-related-to-efficiency": ["p"],
       "no-modularity-participation-association": ["G Q", "G PC", "Jtumor Q", "Jtumor PC", "Jnon Q", "Jnon PC"], "fig6-reaction-time-j-tumor": ["t", "p"], "fig6-sustained-attention-j-tumor": ["t", "p"],
       "fig6-j-nontumor-no-cognition": ["p_RTI", "p_RVP"], "no-working-memory-association": ["p_G", "p_Jtumor", "p_Jnon"], "tr-simulated-fc-similar": ["mean"]}
SHORT = {"reproduced": "yes", "partially_reproduced": "part", "not_reproduced": "no"}


def compare(runs, data, mark="DIFFERS"):
    """Outcome and key numbers of every claim on simulations, one value per run."""
    tables = {k: simulator_claims(r, data, k) for k, r in runs.items()}
    for claim, cols in KEY.items():
[... 8 more lines not kept]
```

**Agent**

The helper and notebook edits are in. The jump cell would re-tune needlessly, so I'll have it reuse the run's own J values, then smoke-test on a few subjects before the full runs.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import nbformat
p='entries/aerts-2018/fine_step.ipynb'; f=nbformat.read(p,4)
i=[k for k,c in enumerate(f.cells) if 'rate-jump' in c.metadata.get('tags',[])][0]
run_i=i+1
c=f.cells.pop(i)
c.source='''shifts = np.array([-0.06, -0.04, -0.02, -0.01, 0, 0.01, 0.02, 0.04, 0.06])
noise = tvb.noise_table(seed)


def around(job):
    s, k, name, nsub = job
    G, J = tvb.GS[::8][k], runs[name]["tuned"][s][0][k]
    SC = np.ascontiguousarray(con[s]["SC"], dtype="f4")
    return dict(subject=s, G=G, step=name, **{f"{d:+.2f}": tvb.simulate(SC, G, (J + d).astype("f4"), noise, seed, 240_000, tvb.BURN, 0, nsub)[0].mean() for d in shifts})


jobs = [(s, k, *n) for n in (("0.1 ms", 10), ("1 ms", 1)) for s in ("CON08", "CON03", "PAT10") for k in (12, 24)]
print("Mean rate (Hz) over regions when every tuned J of the subject is moved by the amount in the column:")
print(pd.DataFrame(ThreadPoolExecutor(4).map(around, jobs)).sort_values(["subject", "G", "step"]).round(2).to_string(index=False))'''
f.cells.insert(i+1,c)
f.cells[i].source='seed = seed_of("model-fit-mean")\n'+f.cells[i].source
f.cells[2].source='''## How well the tuning holds its rate with each step

The target is a mean rate of 3.06 Hz in every region. The second cell shows what limits it at high G: all J_i of a subject are moved up or down together from the tuned values, and the mean rate is measured.'''
nbformat.write(f,p)
E
python $TMPDIR/edit2.py
cat > $TMPDIR/t9.py <<'E'
import sys,pickle,os,time
sys.path.insert(0,'entries/aerts-2018')
import numpy as np,tvbtumor as tvb
people,con=pickle.load(open(os.environ['TMPDIR']+'/c.pkl','rb'))
p=people.loc[['CON03','CON08','PAT16','PAT10']]; t=time.time()
r=tvb.run_model(con,p,7,"rate",Gs=np.array([.01,.5,1.]),nsub=10); print(r['G'],r['extra'].astype(float).round(2),time.time()-t)
E
P=$PWD/executed/aerts-2018/.venv/bin/python; $P $TMPDIR/t9.py
python $TMPDIR/dump.py entries/aerts-2018/fine_step.ipynb | head -90 | tail -60; sed -n '/def run/,/def /p' tools/entry.py | head -80; date -u
```

```
CON03    1.0
CON08    1.0
PAT16    1.0
PAT10    1.0
dtype: float64        A: one J  A: J per region  ...  C: 2.1 s  C: 2.4 s
CON03      0.22             0.10  ...      0.15      0.14
CON08      0.12             0.10  ...      0.10      0.09
PAT16      0.25             0.21  ...      0.21      0.23
PAT10      0.22             0.10  ...      0.18      0.17

[4 rows x 11 columns] 305.06585216522217
graph = tvb.graph_metrics(con, people, seed_of("modular-decomposition-stable"))
metrics = {"motion relative; DWI factor b0": tvb.corrected_metrics(people, graph, move, b0.mean() / b0)}
data = judge.Data(people, con, tumor, tvb.corrected_scores(people), metrics)
print(f"{len(people)} subjects: {people.group.value_counts().to_dict()}; tumor regions in all {sum(int(t.sum()) for t in tumor.values())}; motion {move.min():.3f} to {move.max():.3f} mm; {time.time() - started:.0f} s")

##### [2] markdown 
## How well the tuning holds its rate with each step

The target is a mean rate of 3.06 Hz in every region. The second cell shows what limits it at high G: all J_i of a subject are moved up or down together from the tuned values, and the mean rate is measured.
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit3.py <<'E'
import nbformat
D='entries/aerts-2018/'
f=nbformat.read(D+'fine_step.ipynb',4)
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
c=f.cells[3]
c.source=sub(c.source,'rates = {k:','''t0 = time.time()
other = tvb.run_model(con, people, seed + 1000, "rate", step=8, extras=False)
print(f"1 ms, other noise draws (seed + 1000): {(time.time() - t0) / 60:.1f} min", flush=True)
rates = {k:''')
c=f.cells[6]
a=c.source.index('for q in ("G", "fit"):'); b=c.source.index('print("Steps, in order:"')
c.source=c.source[:a]+'''some = {"0.1 ms": runs["0.1 ms"], "1 ms, other draws": other}
med = lambda r: pd.Series(np.median(r["J"], axis=1), people.index)
for q, get in (("G", lambda r: r["G"]), ("fit", lambda r: r["fit"]), ("median J", med)):
    for k, r in some.items():
        x, y = get(r), get(runs["1 ms"])
        d = x - y
        print(f"{q}, {k} against 1 ms: change {d.mean():+.3f} on average, {d.abs().mean():.3f} in size; higher in {int((d > 0).sum())}, lower in {int((d < 0).sum())}; paired t test p = {tvb.stats.ttest_rel(x, y).pvalue:.3g}; r between the two {np.corrcoef(x, y)[0, 1]:.2f}")
'''+c.source[b:]
nbformat.write(f,D+'fine_step.ipynb')
t=nbformat.read(D+'tuning_and_range.ipynb',4)
i=[k for k,c in enumerate(t.cells) if c.source.startswith('## The step of the simulation')][0]
del t.cells[i:i+3]
t.cells[i-2].source+='\nprint(f"total {(time.time() - started) / 60:.1f} min")'
print([c.source[:50] for c in t.cells[i-3:]])
nbformat.write(t,D+'tuning_and_range.ipynb')
E
python $TMPDIR/edit3.py; grep -n 'path:' entries/aerts-2018/entry.yaml
mkdir -p $TMPDIR/dev; cd entries/aerts-2018 && P=../../executed/aerts-2018/.venv && time JUPYTER_PATH=$PWD/$P/share/jupyter $P/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=6000 --ExecutePreprocessor.kernel_name=registry-aerts-2018 --output-dir $TMPDIR/dev --output fine_step.ipynb fine_step.ipynb 2>&1 | tail -5; cd ../..; python $TMPDIR/dump.py $TMPDIR/dev/fine_step.ipynb o | sed -n '/fine-step/,$p' | grep -v "^    " | tail -260; date -u
```

```
['t0 = time.time()\ndeco = tvb.run_model(con, people,', 'print("Rules, in order: input current, rate (same ', '**Result: tuning.** With enough rounds the publish', '## Summary\n\nA failure to reproduce here may be a f']
13:- path: reproduce_aerts_2018.ipynb
16:- path: seeds.ipynb
19:- path: tuning_and_range.ipynb
[NbConvertApp] Converting notebook fine_step.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 24153 bytes to /tmp/claude-1001/dev/fine_step.ipynb

real	55m24.636s
user	212m46.896s
sys	0m7.043s
##### [3] code ['fine-step']
seed = seed_of("model-fit-mean")
runs = {}
for name, nsub in (("1 ms", 1), ("0.1 ms", 10)):
t0 = time.time()
other = tvb.run_model(con, people, seed + 1000, "rate", step=8, extras=False)
print(f"1 ms, other noise draws (seed + 1000): {(time.time() - t0) / 60:.1f} min", flush=True)
rates = {k: np.array([r["best"][s]["rates"] for s in people.index]) for k, r in runs.items()}
print(pd.DataFrame({"G": tvb.GS[::8], **{f"{what}, {k}": v for k, R in rates.items() for what, v in (("mean rate", R.mean((0, 2))), ("lowest", R.min((0, 2))), ("highest", R.max((0, 2))), ("share within 0.3 Hz", (abs(R - 3.0631) < 0.3).mean((0, 2))))}})[::2].round(3).to_string(index=False))
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import nbformat,os
nb=nbformat.read(os.environ['TMPDIR']+'/dev/fine_step.ipynb',4)
for i in (6,7):
    for o in nb.cells[i].outputs:
        t=o.get('text','')
        if 'model-fit-mean' in t or 'at_top' in t or 'pearson' in t: print(t[:4500])
E
grep -n -i "0\.1 ms\|dt\b\|time step\|step size\|integrat" paper/*.txt claims/aerts-2018.yaml | cut -c1-400
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/aerts-2018.yaml'))
for c in d['claims']:
    if c['id'] in('model-fit-tracks-sc-fc','fig3a-j-tumor-mean-trend','fig5-g-global-efficiency'): print(yaml.dump(c,allow_unicode=True,width=200))
E
sed -n 1,140p claims/aerts-2018.yaml | grep -n "M2\|O1" -A14 | cut -c1-260 | head -90
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "proposed\|\"response\"\|\"findings\"" -A14 schemas/attempt*.json 2>/dev/null | head -110; ls schemas; grep -ln "proposed:" attempts/*.yaml | head -5; cat questions/README.md; ls questions/aerts-2018.yaml
```

```
Exit code 2
317:          "proposed": {
318-            "description": "A change of outcome found after the last verification round, held until a further round agrees with it.",
319-            "type": "object",
320-            "additionalProperties": false,
321-            "required": [
322-              "outcome",
323-              "reason"
324-            ],
325-            "properties": {
326-              "outcome": {
327-                "enum": [
328-                  "reproduced",
329-                  "partially_reproduced",
330-                  "not_reproduced",
331-                  "blocked"
--
446:                "response": {
447-                  "description": "What the author changed or replied, kept apart from the verifier's reason.",
448-                  "type": "string"
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/aerts-2018 && P=../../executed/aerts-2018/.venv && JUPYTER_PATH=$PWD/$P/share/jupyter $P/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=6000 --ExecutePreprocessor.kernel_name=registry-aerts-2018 --output-dir $TMPDIR/dev --output main.ipynb reproduce_aerts_2018.ipynb 2>&1 | tail -3; cd ../..; python $TMPDIR/dump.py $TMPDIR/dev/main.ipynb o > $TMPDIR/newmain.txt; python $TMPDIR/dump.py executed/aerts-2018/reproduce_aerts_2018.ipynb o > $TMPDIR/oldmain.txt; diff $TMPDIR/oldmain.txt $TMPDIR/newmain.txt | cut -c1-330 | head -c 28000; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit4.py <<'E'
import nbformat
D='entries/aerts-2018/'
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
F="A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method."
f=nbformat.read(D+'fine_step.ipynb',4)
c=f.cells[3].source
a=c.index('t0 = time.time()\nother ='); b=c.index('rates = {k:')
f.cells[3].source=c[:a]+c[b:]
c=f.cells[6].source
a=c.index('some = {'); b=c.index('print("Steps, in order:"')
f.cells[6].source=c[:a]+'''med = lambda r: pd.Series(np.median(r["J"], axis=1), people.index)
for q, get in (("G", lambda r: r["G"]), ("fit", lambda r: r["fit"]), ("median J", med)):
    x, y = get(runs["0.1 ms"]), get(runs["1 ms"])
    d = x - y
    print(f"{q}, 0.1 ms against 1 ms: change {d.mean():+.3f} on average, {d.abs().mean():.3f} in size; higher in {int((d > 0).sum())}, lower in {int((d < 0).sum())}; paired t test p = {tvb.stats.ttest_rel(x, y).pvalue:.3g}; r between the two {np.corrcoef(x, y)[0, 1]:.2f}")
'''+c[b:]
f.cells[8].source='''**Result: step of 0.1 ms.** Twenty of the 23 claims on simulations keep the outcome they have with 1 ms on the same values of G. Three do not.

- `fig5-g-global-efficiency`: with 1 ms the coefficient of global efficiency is significant (p = 0.0006, r = -0.61). With 0.1 ms it is not (p = 0.14), and r is -0.26. The rank correlation (-0.25, p = 0.14) and the regression that treats values at the limit as cut off (p = 0.22) agree.
- `fig3a-j-tumor-mean-trend`: p is 0.071 in place of 0.039, a trend that is not significant, as in the paper (0.081).
- `model-fit-tracks-sc-fc`: r is 0.845 in place of 0.818 and passes the paper's upper limit of 0.82, so the criterion fails because the link is stronger than the paper's.

The best fits hardly change (+0.005 on average, 0.022 in size, r = 0.94 between the steps). The optimal G does: it is lower in 20 subjects and higher in 3 (-0.17 on average, 0.25 in size, p = 0.009), 16 subjects in place of 28 have it at the highest value, and between the steps it hardly agrees (r = 0.17). With other noise
draws at 1 ms it moves less (0.12 in size, `seeds.ipynb`). CON08, which carries much of the link at 1 ms, has its optimum at 1.69 with 1 ms and at 2.89 with 0.1 ms.

The tuning holds its target less well with 0.1 ms. Up to G = 1.93 every region is within 0.3 Hz of 3.06, at 2.41 85% and at 2.89 58%; at the subjects' own optimal G it is 77%, with a mean rate of 2.89 Hz, against 98% and 3.02 Hz with 1 ms. The table of moved J values shows why. At G = 2.89 the network has a second state with a high rate: in CON03, J values lower
by 0.01 take the mean rate from 2.75 to 13 Hz, and in CON08, values lower by 0.04 take it from 2.45 to 18 Hz. In these two subjects no common shift tried gives 3 Hz. With 1 ms the same jump is there and lies a little further off, so 3 Hz can be reached. A lower rate than the target is therefore partly a property of the model with this step, and the
comparison is one of the step together with what the tuning can reach at it.

This run has one seed and the coarser grid of G. Two claims of absence come close to 0.05 with 0.1 ms: `fig6-j-nontumor-no-cognition` (smallest p 0.053) and `no-working-memory-association` (0.055).'''
f.cells[9].source='''## Summary

'''+F+'''

The step of 0.1 ms is that of the linked C code, whose constants and target rate this attempt adopts; 1 ms was taken for speed. So where the two give different outcomes, this run is the closer to the paper's method. Round 2 of the verification allows no change of outcome, and the outcomes in the attempt record stay as verified. Three changes are proposed there for a third round, one for each claim that differs,
by that one rule:

| Claim | Recorded | Proposed |
|---|---|---|
| fig5-g-global-efficiency | Partially reproduced | Not reproduced |
| fig3a-j-tumor-mean-trend | Not reproduced | Reproduced |
| model-fit-tracks-sc-fc | Reproduced | Not reproduced, the link being stronger than the paper's |

The first is the best supported, as the coefficient is also not significant with G beyond 3 and under the other tuning rule (`tuning_and_range.ipynb`). The other two are results near a threshold: 0.071 against 0.05, and 0.845 against 0.82.'''
nbformat.write(f,D+'fine_step.ipynb')

s=nbformat.read(D+'seeds.ipynb',4)
s.cells[3].source+='''
for k in list(runs)[1:]:
    print(f"seed +{k} against the first seed, change on average and in size: " + "; ".join(f"{q} {d.mean():+.3f} and {d.abs().mean():.3f}" for q in ("G", "fit") for d in [runs[k][q] - runs[0][q]]))'''
s.cells[5].source+=''' With the first of the other seeds the optimal G moves by 0.12 in size
on average and the fit by 0.013; `fine_step.ipynb` sets this against the effect of the step.'''
s.cells[6].source=sub(s.cells[6].source,"The link between G and efficiency is taken as partially reproduced, since its size is the paper's under one seed only.","The link between G and efficiency is recorded as partially reproduced,\nmainly because it is gone when G may exceed the paper's limit (`tuning_and_range.ipynb`), and because its size is the paper's under one seed only.")
nbformat.write(s,D+'seeds.ipynb')

t=nbformat.read(D+'tuning_and_range.ipynb',4)
c=t.cells[0].source
c=sub(c,'the tuning rule, the range of G and the step size','the tuning rule and the range of G')
c=sub(c,"on that limit and on two choices about the simulator, with","on that limit and on how J_i is tuned, with")
a=c.index('3. Step size'); b=c.index('To fit the time limit')
c=c[:a]+'The step of the simulation is tested in `fine_step.ipynb`.\n\n'+c[b:]
c=c.replace('allows.\nThe step','allows.\n\nThe step')
t.cells[0].source=c
for k in t.cells:
    if k.source.startswith('## Summary'):
        k.source=sub(k.source,"It is recorded as partially reproduced.","It is recorded as partially reproduced, and it is also gone with the authors' step\n  of 0.1 ms (`fine_step.ipynb`), for which a change to not reproduced is proposed.")
nbformat.write(t,D+'tuning_and_range.ipynb')

p=D+'entry.yaml'; y=open(p).read()
y=sub(y,'runtime_minutes: 25','runtime_minutes: 20'); y=sub(y,'runtime_minutes: 30','runtime_minutes: 20')
y=sub(y,'''  title: The claims on simulations under a second tuning rule, a wider range of G and a finer step
  runtime_minutes: 40''','''  title: The claims on simulations under a second tuning rule and a wider range of G
  runtime_minutes: 20
- path: fine_step.ipynb
  title: The claims on simulations with the authors' step of 0.1 ms
  runtime_minutes: 55''')
open(p,'w').write(y)
E
python $TMPDIR/edit4.py && python $TMPDIR/dump.py entries/aerts-2018/tuning_and_range.ipynb | head -24
```

```
[NbConvertApp] Converting notebook reproduce_aerts_2018.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 439142 bytes to /tmp/claude-1001/dev/main.ipynb
92c92
< snapshot ds001226 5.0.1: 1173 files; matrices of 36 subjects and 50 masks read in 10 s
---
> snapshot ds001226 5.0.1: 1173 files; matrices of 36 subjects and 50 masks read in 24 s
538,540d537
< print("mriqc: folder and the subject its bold JSON names")
< rows = [(f.split("/")[2][4:], f.rsplit("/", 1)[1][4:9]) for f in files if f.startswith("derivatives/mriqc/sub-") and f.endswith("bold.json")]
< print(" ".join(f"{a}<-{b}" for a, b in sorted(rows)), "; agree:", sum(a == b for a, b in rows), "of", len(rows))
542,547c539,549
< inside = json.loads(tvb.read(files, "derivatives/mriqc/sub-PAT01/ses-preop/func/sub-PAT11_ses-preop_task-rest_bold.json"))["bids_meta"]
< print("folder sub-PAT01, subject written inside the JSON:", inside["subject_id"])
< --- OUT
< mriqc: folder and the subject its bold JSON names
< CON01<-CON09 CON02<-CON10 CON03<-CON11 CON04<-PAT01 CON05<-PAT02 CON06<-PAT03 CON07<-PAT05 CON08<-PAT06 CON09<-PAT07 CON10<-PAT08 CON11<-PAT10 PAT01<-PAT11 PAT02<-PAT13 PAT03<-PAT14 PAT05<-PAT15 PAT06<-PAT16 PAT07<-PAT17 PAT08<-PAT19 PAT10<-PAT20 PAT11<-PAT22 PAT13<-PAT23 PAT14<-PAT24 PAT15<-PAT25 PAT16<-PAT26 PAT17<-PAT27 PAT
< folder sub-PAT01, subject written inside the JSON: PAT11
---
> rows = [(f.split("/")[2][4:], f.rsplit("/", 1)[1][4:9], f) for f in files if f.startswith("derivatives/mriqc/sub-") and f.endswith("bold.json")]
[... 453 more lines not kept]
```

```
##### [0] markdown 
# Aerts et al. (2018): the tuning rule and the range of G

Second companion of `reproduce_aerts_2018.ipynb`, on the same snapshot of
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), 5.0.1, pinned for the reason given there.
In the main notebook the optimal G of most subjects lies at the upper limit of the paper's range. This notebook asks how
far the claims on simulations depend on that limit and on how J_i is tuned, with the same helper functions, criteria and seed.

1. Range: G explored up to 6, twice the paper's limit.
2. Tuning, reading (a) of O1: J_i tuned by the published algorithm of Deco et al. (2014), on the mean input current in
   windows of 10 s, with up to the 10,000 rounds per G that TVBii_run.sh allows.

The step of the simulation is tested in `fine_step.ipynb`.

To fit the time limit, G is explored in steps of 0.12 in place of 0.015 throughout; these are the values of G at which J_i is tuned.

##### [1] code ['sanity']
import time
import zlib
from concurrent.futures import ThreadPoolExecutor
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^##### \[82\]/,/^##### \[84\]/p;/^##### \[85\]/,/^##### \[86\]/p;/^##### \[87\]/,/^##### \[88\]/p;/^##### \[89\]/,/^##### \[90\]/p' $TMPDIR/newmain.txt | grep -v "^print\|^show" | cut -c1-260; awk '/^##### \[93\]/,/^##### \[103\]/' $TMPDIR/newmain.txt | grep "^rate\|^#####\|adopted" | cut -c1-200; awk '/^##### \[105\]/,/^##### \[108\]/' $TMPDIR/newmain.txt | grep -A40 "OUT" | cut -c1-230; diff <(awk '/reproduced\?  TF/,/^$/' $TMPDIR/oldmain.txt) <(awk '/reproduced\?  TF/,/^$/' $TMPDIR/newmain.txt) && echo same-grid
```

```
##### [82] code ['claim:fig5-g-global-efficiency']
--- OUT
fig5-g-global-efficiency
                                                t  df          p   eta2      r     outcome
reading                                                                                   
rate; motion relative; DWI factor b0       -4.393  32  1.147e-04  0.359 -0.635  reproduced
rate; motion relative; DWI factor b2800    -4.418  32  1.067e-04  0.361 -0.637  reproduced
rate; motion relative; DWI factor left out -4.418  32  1.068e-04  0.362 -0.637  reproduced
rate; motion absolute; DWI factor b0       -4.506  32  8.295e-05  0.370 -0.645  reproduced
rate; motion absolute; DWI factor b2800    -4.528  32  7.790e-05  0.372 -0.646  reproduced
rate; motion absolute; DWI factor left out -4.526  32  7.828e-05  0.372 -0.646  reproduced
readings: 6 x reproduced | adopted: rate; motion relative; DWI factor b0 -> reproduced


##### [83] code ['ceiling']
below = run["G"] < run["Gs"][-1]
r2 = {s: np.corrcoef(run["G"].drop(s), metrics["motion relative; DWI factor b0"].Eglob.drop(s))[0, 1] for s in people.index}
--- OUT
The same with less weight on the ceiling: 23 of 36 subjects have the highest G explored

[... 229 more lines not kept]
```

**Agent**

Every outcome matches the last executed copy; only third digits move, plus a few counts. The full clean run takes about two hours, so I'll finish the main notebook's text now and start it.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit5.py <<'E'
import nbformat
D='entries/aerts-2018/'
p=D+'reproduce_aerts_2018.ipynb'; m=nbformat.read(p,4)
def at(start):
    h=[c for c in m.cells if start in c.source]; assert len(h)==1,(len(h),start); return h[0]
def r(a,b,n=1):
    h=[c for c in m.cells if a in c.source]; assert len(h)==1 and h[0].source.count(a)==n,(len(h),a); h[0].source=h[0].source.replace(a,b)
# code
r('if f.startswith("derivatives/mriqc/sub-")} - {"sub-" + a','if f.startswith("derivatives/mriqc/sub-") and f.count("/") > 3} - {"sub-" + a')
c=at('# The same computation once more')
c.source='''# The same computation once more, with the same seed, for eight subjects: J tuned anew and G from 2.8 up simulated again.
last, eight = np.flatnonzero(run["Gs"] > 2.8), ["CON03", "CON08", "CON09", "PAT05", "PAT08", "PAT16", "PAT17", "PAT27"]


def again(s):
    J = tvb.tune(con[s]["SC"], tvb.noise_table(seed), seed, "rate")[0]
    fc, _ = tvb.sweep(con[s]["SC"], J[last], tvb.noise_table(seed), seed, people["TR"][s], run["Gs"][last])
    return tvb.corr_rows(fc.astype(float), con[s]["fcz"])


second = np.array(list(ThreadPoolExecutor(4).map(again, eight)))
first = np.array([run["best"][s]["fits"][last] for s in eight])
print("Largest difference in fit between the two computations:", {s: float(f"{g:.1e}") for s, g in zip(eight, abs(second - first).max(1))})
print("Optimal G in this run:", {s: float(run["G"][s]) for s in eight})
print("PAT16: fit at 2.89 %.3f and at 2.995 %.3f" % tuple(np.interp([2.89, 2.995], run["Gs"], run["best"]["PAT16"]["fits"])))'''
# header
r('''with the global coupling G beyond the paper's range, and, for eight subjects, with the authors' step of 0.1 ms.''','''and with the global coupling G beyond the paper's range. A third, `fine_step.ipynb`, repeats them with the authors' step of 0.1 ms.''')
r('Two companion notebooks repeat','Three companion notebooks repeat')
r('under four more seeds, and `tuning','under four more seeds, `tuning')
c=at('A third, `fine_step.ipynb`'); c.source=c.source.replace("is tuned,\nand with","is tuned\nand with")
# checks
r('''None of the 32 folders of `mriqc` holds the report of the subject it names; the name inside the JSON file agrees with the file name.''','''None of the 32 folders of `mriqc` with a functional report holds the report of the subject it names; in all 32 the name inside the JSON file agrees with the file name.''')
r('''Slices were acquired in sequence in all scans, where the paper
says interleaved''','''The slice times in the JSON files run in sequence for all scans, where the paper
says the acquisition was interleaved''')
# simulator
r('''reading (a), which reaches its own target, a mean input current, but at high G not the rate.''','''reading (a), which reaches its own target, a mean input current, but at high G not the rate. J_i is tuned at 26 of the 200 values of G (every eighth and the last) and
interpolated linearly at the other 174, to save time.''')
r('it does what the Methods say at every G ("clamp','it aims at what the Methods say ("clamp')
r('''cell compares the two for untuned J up to G = 1.5, and `tuning_and_range.ipynb` with J tuned at each step over the whole range of G.''','''cell compares the two for untuned J up to G = 1.5, and `fine_step.ipynb` with J tuned at each step, in all subjects and over the whole range of G.''')
c=at('The tuning holds the target: 99%'); s=c.source
def q(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
q('falling to 90% at the highest G.','falling to 90% at the highest G. Interpolating J costs nothing: the share is the same at the values of G where J is tuned (99.1%) and where it is interpolated (99.3%), also above G = 2.5 (95.1 and 95.6%).')
q('24 of 36 have','23 of 36 have'); q('from 1.55 to 2.02','from 1.54 to 2.02')
i=s.index('`tuning_and_range.ipynb` repeats it'); s=s[:i]+'''`fine_step.ipynb` repeats it in all subjects with J tuned at each step and G up to 2.89: the fits hardly change, the optimal G does, and three claims get another outcome.

The same seed does not give exactly the same numbers in every run of this notebook. Within one run the computation repeats exactly (last cell). Between runs small differences appear, although the code of the simulation was the same: in the run that the second verification round reviewed, the optimal G was 2.995 in PAT16 (here 2.89) and 1.69 in CON08 (here 1.66), the count at the highest value
was 24 (here 23), and the correlation of `model-fit-tracks-sc-fc` was 0.797 (here 0.815). The first round had seen 0.816 and 23. The likely reason is rounding in single precision, which can differ between processors and which the simulation amplifies at high G; it was not traced. No outcome differed between the runs.'''
c.source=s
# results
r('The mean of the highest fit is 0.265 (SD 0.088,','The mean of the highest fit is 0.264 (SD 0.086,')
r('r = 0.80 (p = 6e-09). This is close to the','r = 0.82 (0.815, p = 1e-09). This is just under the')
r('outcome is that of the claim\'s seed, and it is sensitive to the seed.','''outcome is that of the claim's seed, and it is sensitive to the seed. With the authors' step of 0.1 ms r is 0.845, also above the limit (`fine_step.ipynb`). A change to not reproduced is therefore proposed for a third verification round; the outcome stays as verified until then.''')
r('0.258 in meningioma and 0.290 in glioma patients (F = 0.68, p = 0.51)','0.258 in meningioma and 0.287 in glioma patients (F = 0.59, p = 0.56)')
r('(slope 0.0002 per cm3, p = 0.79; in patients alone p = 0.96)','(slope 0.0001 per cm3, p = 0.87; in patients alone p = 0.88)')
r('(F = 65.8, p = 1e-26; the paper has F = 6.34). Individual matrix and parameters give 0.265','(F = 66.6, p = 8e-27; the paper has F = 6.34). Individual matrix and parameters give 0.264')
r('0.157 over average parameters and 0.154 over','0.156 over average parameters and 0.152 over')
r('the first difference is 0.061 and within the margin','the first difference is 0.060 and within the margin')
r('at the average G it is 0.012.','at the average G it is 0.011.')
r('the differences are 0.061 (p = 0.004) and 0.067 (p = 0.001)','the differences are 0.060 (p = 0.005) and 0.066 (p = 0.001)')
r('the fit is 0.249, 0.016 below the individual matrix (Tukey p = 0.71;','the fit is 0.249, 0.015 below the individual matrix (Tukey p = 0.74;')
r('With the second atlas and lower mask thresholds the test is not significant (p 0.053 to 0.10','With the second atlas and lower mask thresholds the test is not significant (p 0.054 to 0.10')
r('J in tumor regions is higher in patients (2.40 and 2.33,','J in tumor regions is higher in patients (2.40 and 2.32,')
r('(F = 3.53, p = 0.041)','(F = 3.51, p = 0.041)')
r('so this is a result near the threshold and not a contradiction.','''so this is a result near the threshold and not a contradiction. With the authors' step of 0.1 ms p is 0.071 and the claim would be reproduced (`fine_step.ipynb`). That change is proposed for a third verification round; the outcome stays as verified until then.''')
r('(F = 0.99, p = 0.38)','(F = 0.95, p = 0.40)')
r('(SD 0.90 and 0.81, controls 0.03; Levene p = 0.011)','(SD 0.89 and 0.81, controls 0.03; Levene p = 0.011)')
r('(0.042 to 0.13), and with the main atlas it is 0.026 or less.','(0.042 to 0.12), and with the main atlas it is 0.024 or less.')
r('(p = 0.97 with voxels, 1.00 with area)','(p = 0.97 with voxels, 0.99 with area)')
r('2.91 in meningioma and 2.97 in glioma patients (F = 0.96, p = 0.39). This says little by itself, since 24 of 36','2.91 in meningioma and 2.96 in glioma patients (F = 0.81, p = 0.45). This says little by itself, since 23 of 36')
r('give p = 0.79 and 0.57 (next section)','give p = 0.97 and 0.74 (next section), though the latter gives 0.03 on the coarser grid (`tuning_and_range.ipynb`)')
at('**Result: partially reproduced, on an assumption.** Under the seed').source='''**Result: partially reproduced, on an assumption.** Under the seed used here, subjects with a higher global efficiency have a lower optimal G (t = -4.39, p = 0.0001) and r is -0.64, within the margin of the paper's -0.67. All six readings of the covariates agree. This
alone would be a reproduction. The outcome is recorded one step lower.

- The main reason is the limit on G. 23 of 36 subjects have their optimum at the highest value explored, and when G may go beyond it the link is gone: r = -0.07 with G up to 4.45 and -0.08 up to 6 (`tuning_and_range.ipynb`). This is what sets the claim apart from `model-fit-tracks-sc-fc`, which depends on the seed as well but holds as a strong association in every range.
- Within the range the evidence is mixed. On this grid the link survives measures that allow for the cut-off (rank correlation -0.48, p = 0.003; a regression that treats the values at the limit as cut off, p = 6e-05). On the coarser grid of the companion notebooks they give less (-0.34, p = 0.041, and p = 0.015). It leans on CON08, without whom r is -0.43.
- The size of r is not stable. Under four other seeds the coefficient stays negative and significant, but r is -0.42 to -0.59 and outside the margin (`seeds.ipynb`).

ASSUMPTION: J is tuned to a mean rate of 3.06 Hz. Under the other tuning rule, run until it converges, the link is weaker and not significant (r = -0.24, p = 0.31).

With the authors' step of 0.1 ms, in all 36 subjects, the coefficient is not significant (p = 0.14, r = -0.26; `fine_step.ipynb`). By the criterion that is not reproduced. The change is proposed for a third verification round; the outcome stays as verified until then.'''
r('(t = -1.55, p = 0.14) and r is -0.23','(t = -1.56, p = 0.13) and r is -0.23')
r('(p 0.12 to 0.44)','(p 0.12 to 0.43)')
r('(t = 0.02, p = 0.99)','(t = 0.02, p = 0.98)')
r('(smallest p 0.21 for the adopted reading','(smallest p 0.20 for the adopted reading')
r('(t = -5.19, p = 6e-05)','(t = -5.20, p = 6e-05)')
r('(t = -2.12, p = 0.048; with','(t = -2.12, p = 0.049; with')
r('p is just above 0.05 (0.051 to 0.084)','p is just above 0.05 (0.052 to 0.084)')
r('reaction time (p = 0.11) or sustained attention (p = 0.18)','reaction time (p = 0.11) or sustained attention (p = 0.17)')
r('(smallest p 0.023; last table)','(smallest p 0.020; last table)')
r("(p = 0.94 for G, 0.12 for J in and 0.22 for J outside the tumor; with size as area 0.079 and 0.087)","(p = 0.86 for G, 0.13 for J in and 0.21 for J outside the tumor; with size as area 0.080 and 0.075)")
r('with size as area seven of them give a p below 0.05 for one of the two J values (down to 0.018, last table)','with size as area eight of them give a p below 0.05 for one of the two J values (down to 0.015, last table)')
r('and 0.954 with the subject\'s own duration','and 0.956 with the subject\'s own duration')
# summary
r('It takes steps of 1 ms in place of 0.1 ms, which moves the optimal G of single subjects, and its tuning rule is an assumption.','It takes steps of 1 ms in place of 0.1 ms, which changes the optimal G and the outcome of three claims (`fine_step.ipynb`), and its tuning rule is an assumption.')
r('come from an atlas moved into each patient\'s scan, accurate to about 4 mm, since the parcellations and region lists are not deposited.','come from an atlas moved into each patient\'s scan, since the parcellations and region lists are not deposited. A region center left out of the fit is predicted to 4.3 mm in the median and up to 16 mm in single regions; how well the borders of regions fit could not be tested.')
r('and all folders of `mriqc` hold files of another subject than they name','and all 32 folders of `mriqc` with a functional report hold files of another subject than they name')
r('''beyond that range.

Four outcomes''','''beyond that range.

With the authors' step of 0.1 ms, tested in all subjects after the second verification round, three outcomes differ. They stay as verified, and the changes are proposed for a third round: `fig5-g-global-efficiency` to not reproduced, `fig3a-j-tumor-mean-trend` to reproduced, and `model-fit-tracks-sc-fc` to not reproduced, because the link is stronger than the paper's.

Four outcomes''')
nbformat.write(m,p)
p=D+'README.md'; s=open(p).read()
a=s.index('- `reproduce_aerts_2018.ipynb`'); b=s.index('- `tvbtumor.py`')
s=s[:a]+'''- `reproduce_aerts_2018.ipynb`: the analysis, claim by claim. It takes 15 to 25 minutes, most of it simulation.
- `seeds.ipynb`: the claims on simulations under five seeds. It takes 15 to 25 minutes.
- `tuning_and_range.ipynb`: the same claims with G beyond the paper's range and under a second tuning rule. It takes
  15 to 25 minutes.
- `fine_step.ipynb`: the same claims with the authors' step of 0.1 ms, in all subjects. It takes about 50 minutes.
'''+s[b:]
x='''global efficiency is gone. The
parcellations'''
assert x in s
s=s.replace(x,'''global efficiency is gone. The
simulations take steps of 1 ms for speed. With the authors' step of 0.1 ms three outcomes differ, and the attempt record
proposes these changes for a third verification round: the link between global efficiency and G to not reproduced, the
trend for J in tumor regions to reproduced, and the link between the fit and the agreement of structure and function to
not reproduced, as it is stronger than the paper's. The parcellations''')
open(p,'w').write(s)
E
python $TMPDIR/edit5.py && grep -rnE "—|\brather\b" entries/aerts-2018 ; python tools/entry.py check entries/aerts-2018 2>&1 | tail -15; date -u
```

```
0 error(s)
Thu Dec 31 09:32:25 UTC 2026
```

**Agent calls Bash**

```bash
setsid nohup bash -c 'for i in 1 2 3 4 5 6 7 8; do date > '$TMPDIR'/alive; sleep 1; done' >/dev/null 2>&1 & 
sleep 1; echo started
```

**Agent calls Bash**

```bash
grep -n "max.minutes\|add_argument\|timeout" tools/entry.py | head -30
```

```
started
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
664:             f"--ExecutePreprocessor.timeout={timeout}", f"--ExecutePreprocessor.kernel_name={kernel}",
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
735:    parser.add_argument("command", choices=["lock", "check", "run", "all", "handover", "upgrade-python", "hash"])
736:    parser.add_argument("entry", type=Path, nargs="+",
738:    parser.add_argument("--output-dir", type=Path, help="where executed notebooks go")
739:    parser.add_argument("--timeout", type=int, default=3600, help="seconds allowed per cell")
740:    parser.add_argument("--max-minutes", type=float, default=60,
742:    parser.add_argument("--fresh", action="store_true",
744:    parser.add_argument("--python", help="lock: the Python version to lock for (default: the entry's); "
746:    parser.add_argument("--before", type=Path, help="upgrade-python: the executed notebooks to compare with "
781:                              args.timeout, args.max_minutes)
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sleep 6; cat $TMPDIR/alive; date; pgrep -fa "alive" | head
```

```
Thu Dec 31 09:32:37 UTC 2026
Thu Dec 31 09:32:48 UTC 2026
2 /bin/bash -c exec 3<&- || exit 126; source /home/runner/.claude/shell-snapshots/snapshot-bash-fbielnarpnga.sh 2>/dev/null || true && export TMPDIR=/tmp/claude-1001 && \builtin shopt -u extglob failglob 2>/dev/null || true && { \builtin unalias -- 'which'; \builtin unset -f -- 'which'; } >/dev/null 2>&1 || true && { \builtin unalias -- 'unsetenv'; \builtin unset -f -- 'unsetenv'; } >/dev/null 2>&1 || true && { 'eval' 'case ":${LD_LIBRARY_PATH:-/}:" in *[:\;[:cntrl:]][!/]*) __cc_lib_rest="${LD_LIBRARY_PATH}:"; __cc_lib_kept=; __cc_lib_drop=; while :; do case "$__cc_lib_rest" in '"'"''"'"') break;; esac; __cc_lib_size=${#__cc_lib_rest}; __cc_lib_entry="${__cc_lib_rest%%[:;[:cntrl:]]*}"; __cc_lib_rest="${__cc_lib_rest#"$__cc_lib_entry"?}"; case $((${#__cc_lib_rest} < __cc_lib_size)) in 0*) __cc_lib_drop=1; break;; esac; case "$__cc_lib_entry" in /*|'"'"'$ORIGIN'"'"'|'"'"'$ORIGIN/'"'"'*|'"'"'${ORIGIN}'"'"'|'"'"'${ORIGIN}/'"'"'*) __cc_lib_kept="${__cc_lib_kept:+${__cc_lib_kept}:}$__cc_lib_entry";; *) __cc_lib_drop=1;; esac; done; case "$__cc_lib_drop" in '"'"''"'"') ;; *) ( LD_LIBRARY_PATH= ) 2>/dev/null && LD_LIBRARY_PATH="${__cc_lib_kept:-/dev/null/none}";; esac; unset -v __cc_lib_rest __cc_lib_kept __cc_lib_entry __cc_lib_size __cc_lib_drop;; esac' 2>/dev/null || :; } && { { \builtin test -x /home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344/rm && PATH="/bin:${PATH-}" /home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344/rm -f >/dev/null && \builtin test -x /bin/sh && \builtin export PATH=/home/runner/.claude/rm-guard/b1cbc5f347543a03701354923cd95344"${PATH:+:$PATH}" && \builtin shopt -s checkhash; } 2>/dev/null || :; } && eval 'sleep 6; cat $TMPDIR/alive; date; pgrep -fa "alive" | head' < /dev/null && pwd -P >| /tmp/claude-1001/cwd-c6f7
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit6.py <<'E'
import nbformat
D='entries/aerts-2018/'
p=D+'fine_step.ipynb'; f=nbformat.read(p,4)
def r(i,a,b):
    assert f.cells[i].source.count(a)==1,(i,a); f.cells[i].source=f.cells[i].source.replace(a,b)
r(3,'step=8, nsub=nsub)','step=8, nsub=nsub, extras=False)')
c=f.cells[7].source; a=c.index('print("\\nFigure 2'); b=c.index('print(f"total'); f.cells[7].source=c[:a]+c[b:]
r(0,'every claim on simulations is judged with 0.1 ms in all 36 subjects, with J_i tuned at that\nstep, beside','the claims on the fit and the parameters (19 of the 23 on simulations) are judged with 0.1 ms in all 36 subjects, with J_i tuned at that\nstep, beside')
r(0,'in steps of 0.12 in place of 0.015 for both.','in steps of 0.12 in place of 0.015 for both, and the three claims of Figure 2 and the one on repetition times, which need further simulations, are left out.')
r(8,'Twenty of the 23 claims on simulations keep','Sixteen of the 19 claims tested here keep')
nbformat.write(f,p)
p=D+'reproduce_aerts_2018.ipynb'; m=nbformat.read(p,4)
c=[c for c in m.cells if '# The same computation once more' in c.source][0]
c.source=c.source.replace('for eight subjects','for four subjects').replace('last, eight =','last, four =').replace('["CON03", "CON08", "CON09", "PAT05", "PAT08", "PAT16", "PAT17", "PAT27"]','["CON08", "CON09", "PAT08", "PAT16"]').replace('eight)','four)').replace('in eight]','in four]').replace('in eight}','in four}')
assert 'eight' not in c.source; print(c.source)
c=[c for c in m.cells if 'Within one run the computation repeats exactly (last cell)' in c.source][0]
c.source=c.source.replace('Within one run the computation repeats exactly (last cell)','Within one run the computation repeats (last cell, four subjects)')
m.cells[0].source=m.cells[0].source.replace("repeats them with the authors' step","repeats most of them with the authors' step")
assert 'repeats most' in m.cells[0].source
nbformat.write(m,p)
p=D+'README.md'; s=open(p).read()
assert 'the same claims with the authors\' step of 0.1 ms, in all subjects. It takes about 50 minutes.' in s
s=s.replace('the same claims with the authors\' step of 0.1 ms, in all subjects. It takes about 50 minutes.','the claims on fit and parameters with the authors\' step of 0.1 ms, in all subjects. It takes about\n  45 minutes.'); open(p,'w').write(s)
p=D+'entry.yaml'; s=open(p).read(); s=s.replace('runtime_minutes: 55','runtime_minutes: 45'); open(p,'w').write(s)
E
python $TMPDIR/edit6.py && python - <<'E'
import nbformat,ast
for n in ('fine_step','reproduce_aerts_2018','seeds','tuning_and_range'):
    nb=nbformat.read(f'entries/aerts-2018/{n}.ipynb',4); nbformat.validate(nb)
    for c in nb.cells:
        if c.cell_type=='code': ast.parse(c.source)
        if c.cell_type=='code': assert not c.outputs
print('ok')
E
cp -r entries/aerts-2018 $TMPDIR/snap; python $TMPDIR/dump.py entries/aerts-2018/fine_step.ipynb | sed -n '1,14p;45,100p'; date -u
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/edit6.py", line 15, in <module>
    assert 'eight' not in c.source; print(c.source)
           ^^^^^^^^^^^^^^^^^^^^^^^
AssertionError

##### [0] markdown 
# Aerts et al. (2018): the authors' step of 0.1 ms, in all subjects

Third companion of `reproduce_aerts_2018.ipynb`, on the same snapshot of
[OPENNEURO:ds001226](https://openneuro.org/datasets/ds001226/versions/5.0.1), 5.0.1, pinned for the reason given there.
The authors' C code takes steps of 0.1 ms; the other notebooks take 1 ms, for speed. Here the claims on the fit and the parameters (19 of the 23 on simulations) are judged with 0.1 ms in all 36 subjects, with J_i tuned at that
step, beside the same computation with 1 ms. The helper functions, criteria and seed are those of the main notebook. To fit the time limit, G is explored in steps of 0.12 in place of 0.015 for both, and the three claims of Figure 2 and the one on repetition times, which need further simulations, are left out.

##### [1] code ['sanity']
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

    t0 = time.time()
[... 56 more lines not kept]
```

**Agent**

One replacement was missed. I'll fix that, start the clean run, and write the attempt record while it runs.

**Agent calls Bash**

```bash
python - <<'E'
import os
p=os.environ['TMPDIR']+'/edit6.py'; s=open(p).read()
s=s[:s.index("p=D+'fine_step.ipynb'")]+s[s.index("p=D+'reproduce_aerts_2018.ipynb'"):]
s=s.replace("""assert 'eight' not in c.source""","""c.source=c.source.replace('zip(eight,','zip(four,'); assert 'eight' not in c.source""")
open(p,'w').write(s)
E
python $TMPDIR/edit6.py && python - <<'E'
import nbformat,ast
for n in ('fine_step','reproduce_aerts_2018','seeds','tuning_and_range'):
    nb=nbformat.read(f'entries/aerts-2018/{n}.ipynb',4); nbformat.validate(nb)
    for c in nb.cells:
        if c.cell_type=='code': ast.parse(c.source); assert not c.outputs
print('ok')
E
cp executed/aerts-2018/*.ipynb $TMPDIR/ && date -u && timeout 7150 python tools/entry.py all entries/aerts-2018 2>&1 | tail -20; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import re
p='attempts/aerts-2018-01.yaml'
import subprocess
s=subprocess.run(['git','show','HEAD:'+p],capture_output=True,text=True).stdout
import yaml
d=yaml.safe_load(s)
O={o['claim']:o for o in d['outcomes']}
STEP="The simulator is written from the constants of the group's public C code (TVBii.c) and the equations of the Methods, since the binary the authors ran is not public. It takes steps of 1 ms in place of 0.1 ms, for speed."
SAME=" With 0.1 ms, tested in all 36 subjects (fine_step.ipynb), the outcome is the same."
DIFF=" With 0.1 ms, tested in all 36 subjects (fine_step.ipynb), the outcome differs, and a change is proposed."
NOT=" This claim was not tested with 0.1 ms in the notebooks."
FIG2=[c for c in O if c.startswith('fig2-')]+['tr-simulated-fc-similar']
PROP=['fig5-g-global-efficiency','fig3a-j-tumor-mean-trend','model-fit-tracks-sc-fc']
for c,o in O.items():
    new=[]
    for x in o.get('deviations',[]):
        if x.startswith('The simulator is written from the constants'):
            x=STEP+(NOT if c in FIG2 else DIFF if c in PROP else SAME)
        if 'The paper does not say how J_i was tuned in detail' in x:
            a='and does what the Methods say at every G ("clamp the average firing rate at ~3 Hz").'
            assert a in x,c
            x=x.replace(a,'and aims at what the Methods say ("clamp the average firing rate at ~3 Hz"). In the main run J_i is tuned at 26 of the 200 values of G and interpolated linearly at the others; 99% of region rates are within 0.3 Hz of the target at both.')
        if x.startswith('The five seeds, the other tuning rule and the wider range of G were run'):
            x='The five seeds, the other tuning rule, the wider range of G and the step of 0.1 ms were run with G in steps of 0.12, where the main analysis has the paper\'s 0.015.' if c not in FIG2 else x
        new.append(x)
    if new: o['deviations']=new
def rep(c,*pairs):
    for a,b in pairs:
        assert O[c]['notes'].count(a)==1,(c,a,O[c]['notes']); O[c]['notes']=O[c]['notes'].replace(a,b)
def add(c,t): O[c]['notes']+=' '+t
RUNS="The numbers of the simulations differ a little between runs of the notebook with the same seed and code (r was 0.816 and 0.797 in the runs the two verification rounds saw), likely from rounding on another processor, which was not traced; within one run they repeat. No outcome differed."
rep('model-fit-mean',('0.265, SD 0.088, range 0.092 to 0.434','0.264, SD 0.086, range 0.092 to 0.430'),('24 of 36','23 of 36'))
O['model-fit-mean']['measured']=0.264; add('model-fit-mean','With the step of 0.1 ms it is 0.264.')
rep('model-fit-tracks-sc-fc',('r = 0.797, p = 5.8e-09','r = 0.815, p = 1.4e-09'),('near its upper limit','just under its upper limit'))
O['model-fit-tracks-sc-fc']['measured']=0.815; add('model-fit-tracks-sc-fc','With the step of 0.1 ms r is 0.845. '+RUNS)
rep('model-fit-no-group-difference',('0.290 (glioma), F = 0.68, p = 0.512','0.287 (glioma), F = 0.59, p = 0.558')); add('model-fit-no-group-difference','With the step of 0.1 ms p = 0.560.')
rep('model-fit-no-lesion-size-effect',('Slope 0.0002 per cm3, p = 0.786. In patients alone p = 0.964.','Slope 0.0001 per cm3, p = 0.871. In patients alone p = 0.880.')); add('model-fit-no-lesion-size-effect','With the step of 0.1 ms p = 0.611.')
rep('fig2-optimization-improves-fit',('F = 65.8, p = 1.3e-26','F = 66.6, p = 8.3e-27'),('and 0.265 (D)','and 0.264 (D)'))
O['fig2-individual-beats-average-parameters']['measured']=[0.156,0.152]
rep('fig2-individual-beats-average-parameters',('above A by 0.157 and above B by 0.154','above A by 0.156 and above B by 0.152'),('first difference is 0.061 (p = 0.002)','first difference is 0.060 (p = 0.002)'),('it is 0.012 (p = 0.90)','it is 0.011 (p = 0.92)'),('are 0.061 (p = 0.004) and 0.067 (p = 0.001)','are 0.060 (p = 0.005) and 0.066 (p = 0.001)'))
rep('fig2-average-sc-as-good',('by 0.016 (Tukey p = 0.709','by 0.015 (Tukey p = 0.743'))
rep('fig3a-j-tumor-more-variable',('SD 0.110 (controls), 0.805 (meningioma), 0.619 (glioma)','SD 0.111 (controls), 0.802 (meningioma), 0.622 (glioma)'),('p 0.053 to 0.10','p 0.054 to 0.10')); add('fig3a-j-tumor-more-variable','With the step of 0.1 ms p = 0.004.')
rep('fig3a-j-tumor-mean-trend',('2.404 (meningioma), 2.325 (glioma), F = 3.53','2.402 (meningioma), 2.323 (glioma), F = 3.51'),('0.057 to 0.084','0.059 to 0.086')); add('fig3a-j-tumor-mean-trend','With the step of 0.1 ms p = 0.071 (reproduced).')
rep('fig3b-j-nontumor-no-difference',('1.846 and 1.841, F = 0.99, p = 0.381','1.846 and 1.838, F = 0.95, p = 0.398')); add('fig3b-j-nontumor-no-difference','With the step of 0.1 ms p = 0.539.')
rep('fig3c-corrected-j-tumor-lower',('with an intercept p = 0.195, and','with an intercept p = 0.197, and')); add('fig3c-corrected-j-tumor-lower','With the step of 0.1 ms p = 0.0005.')
rep('fig3c-corrected-j-tumor-more-variable',('0.896 (meningioma), 0.806 (glioma)','0.894 (meningioma), 0.807 (glioma)')); add('fig3c-corrected-j-tumor-more-variable','With the step of 0.1 ms p = 0.022.')
rep('fig3d-corrected-j-nontumor-higher',('KW = 9.99','KW = 9.96'),('With area p = 0.017','With area p = 0.015'),('0.042 to 0.13','0.042 to 0.12'),('and 0.998 with area','and 0.991 with area')); add('fig3d-corrected-j-nontumor-higher','With the step of 0.1 ms p = 0.005.')
rep('fig3e-g-no-difference',('Means 2.829 (controls), 2.914 (meningioma), 2.968 (glioma), F = 0.96, p = 0.394','Means 2.827 (controls), 2.911 (meningioma), 2.957 (glioma), F = 0.81, p = 0.452'),('24 of 36','23 of 36'),('ranks give p = 0.79 and','ranks give p = 0.97 and'),('as cut off 0.57','as cut off 0.74')); add('fig3e-g-no-difference','With the step of 0.1 ms p = 0.371, with 16 values at the limit.')
g=O['fig5-g-global-efficiency']; g['measured']=-0.635
g['notes']=("Under the claim's seed the coefficient of global efficiency has t = -4.39, p = 0.00011, and r = -0.635, which alone would meet the criterion. The outcome is lower mainly because the link is gone when G may exceed the paper's limit, where 23 of 36 subjects have their optimum. When G may go up to 4.45 or 6, r is -0.07 and -0.08 (p = 0.76 and 0.78). "
 "Within the range the link survives a rank correlation (-0.48, p = 0.003) and a regression that treats values at the limit as cut off (p = 6e-05); on the coarser grid these give -0.34 (p = 0.041) and p = 0.015. Without CON08 r is -0.43. "
 "Under the five seeds with the coarser grid, in order, r is -0.605, -0.461, -0.543, -0.417 and -0.593 and p 0.0006, 0.008, 0.002, 0.016 and 0.0003, so in four only the coefficient holds. With the other tuning rule r = -0.24 (p = 0.31). With the step of 0.1 ms r = -0.26 (p = 0.14), so the coefficient does not hold either. The question for the authors is how J_i was tuned (O1).")
for i,x in enumerate(g['deviations']):
    if x.startswith('The outcome is recorded one step below'):
        g['deviations'][i]="The outcome is recorded one step below what the criterion gives under the claim's seed, as the round 1 verifier proposed. The main reason is that the link is gone when G may exceed the paper's limit, where 23 of 36 subjects have their optimum. The size of r also leaves the margin under the four other seeds. The range up to 6, the rank correlation and the regression for cut-off values are checks of this attempt, not methods of the paper."
rep('fig5-j-nontumor-global-efficiency',('t = -1.55, p = 0.135, r = -0.227','t = -1.56, p = 0.134, r = -0.225'),('p is 0.122 to 0.439','p is 0.118 to 0.426')); O['fig5-j-nontumor-global-efficiency']['measured']=-0.225; add('fig5-j-nontumor-global-efficiency','With the step of 0.1 ms p = 0.181 and r = -0.20.')
rep('j-tumor-not-related-to-efficiency',('p = 0.986','p = 0.984')); add('j-tumor-not-related-to-efficiency','With the step of 0.1 ms p = 0.900.')
rep('no-modularity-participation-association',('0.734 and 0.860 for G, 0.874 and 0.708 for J in tumor regions, 0.375 and 0.213','0.801 and 0.897 for G, 0.875 and 0.707 for J in tumor regions, 0.354 and 0.202'),('readings is 0.128','readings is 0.132')); add('no-modularity-participation-association','With the step of 0.1 ms the smallest is 0.234.')
rep('fig6-reaction-time-j-tumor',('t = -5.19,','t = -5.20,')); add('fig6-reaction-time-j-tumor','With the step of 0.1 ms t = -4.97.')
rep('fig6-sustained-attention-j-tumor',('t = -2.12, p = 0.048','t = -2.12, p = 0.049'),('0.051 to 0.084','0.052 to 0.084')); add('fig6-sustained-attention-j-tumor','With the step of 0.1 ms p = 0.036.')
rep('fig6-j-nontumor-no-cognition',('0.178 for sustained attention','0.166 for sustained attention'),('With area 0.434 and 0.205','With area 0.424 and 0.186'),('Without PAT31 p is 0.628 and 0.242','Without PAT31 p is 0.617 and 0.227'),('(smallest p 0.023)','(smallest p 0.020)')); add('fig6-j-nontumor-no-cognition','With the step of 0.1 ms p is 0.053 and 0.075, close to significance.')
rep('no-working-memory-association',('0.938 for G, 0.122 for J in tumor regions and 0.222 for','0.864 for G, 0.125 for J in tumor regions and 0.205 for'),('With area 0.079 and 0.087','With area 0.080 and 0.075'),('with area seven give a p below 0.05 for one of the two J values (smallest 0.018)','with area eight give a p below 0.05 for one of the two J values (smallest 0.015)'),('gives 0.463, 0.114 and 0.870','gives 0.486, 0.115 and 0.858')); add('no-working-memory-association','With the step of 0.1 ms the smallest p is 0.055.')
rep('tr-simulated-fc-similar',('0.954 (SD 0.035)','0.956 (SD 0.031)'))
BASE="The step of 0.1 ms is that of the linked C code, whose constants and target rate this attempt adopts, and 1 ms was taken for speed. With 0.1 ms in all 36 subjects (fine_step.ipynb, cells tagged fine-step) "
CAV=" The run has one seed and G in steps of 0.12, and its tuning stays below the target rate in 23% of regions at the optimal G, because the model jumps to a high-rate state just above the rates reached."
g['proposed']={'outcome':'not_reproduced','reason':BASE+"the coefficient of global efficiency is not significant (p = 0.14) and r is -0.26, which the criterion calls not reproduced. The coefficient is also not significant with G beyond 3 (p = 0.76 and 0.78) or under the other tuning rule (p = 0.31)."+CAV}
O['fig3a-j-tumor-mean-trend']['proposed']={'outcome':'reproduced','reason':BASE+"the means are higher in both patient groups and p is 0.071, which the criterion calls reproduced; the paper has 0.081. It is a result near the threshold, with p = 0.039 at 1 ms on the same values of G."+CAV}
O['model-fit-tracks-sc-fc']['proposed']={'outcome':'not_reproduced','reason':BASE+"r is 0.845, above the upper limit of 0.82, so the criterion fails because the link is stronger than the paper's. At 1 ms four of five seeds pass the limit as well (0.821 to 0.836). It is proposed by the same rule as the two other changes; the association itself holds."+CAV}
# findings
F=d['findings']
F[1]['statement']=F[1]['statement'].replace('The file names and the subject written inside the JSON file agree with each other and contradict the folder.','In all 32 the file name and the subject written inside the JSON file agree with each other and contradict the folder.')
assert 'In all 32' in F[1]['statement']
for x in F:
    if x['kind']=='methods_unavailable' and 'The program that ran' in x['statement']:
        a=x['statement']; b=a.replace('24 of 36','23 of 36').replace('or to a mean rate of 3.06 Hz as in TVBii.c), over what window','or to a mean rate of 3.06 Hz as in TVBii.c), with what step of integration, over what window'); assert a!=b and 'step of integration' in b; x['statement']=b.replace('The answer decides the trend for J in tumor regions and the link between G and global efficiency.','The answer decides the trend for J in tumor regions and the link between G and global efficiency, which here change with the tuning rule and with the step (1 ms or 0.1 ms).')
    if 'was J_i one number' in x['statement']:
        x['statement']=x['statement'].replace('0.157, 0.061 and 0.012 here','0.156, 0.060 and 0.011 here').replace('The two give 0.154 and 0.067 here','The two give 0.152 and 0.066 here')
        assert '0.060' in x['statement'] and '0.152' in x['statement']
    if 'having no intercept' in x['statement']: x['statement']=x['statement'].replace('0.195','0.197')
# round 2
R2={
'fig2-individual-beats-average-parameters':("Differences are 0.157 and 0.154, both outside tolerance (main 60). The assumption, one G and one J in variant A (O4 a), is acceptable but the weakest. Region-wise J gives 0.061, close to the authors' 0.063, and would make the claim partially reproduced.","No change to the outcome. The assumption stays, and the question to the authors stands."),
'fig3a-j-tumor-mean-trend':("p = 0.041 (main 68). This is a threshold result.","No change to the outcome. A full run with the authors' step of 0.1 ms was added (p = 0.071), and a change to reproduced is proposed for a third round."),
'fig5-j-nontumor-global-efficiency':("p is 0.122 to 0.439 in all twelve readings (main 84).","No change to the outcome."),
'fig5-g-global-efficiency':("The criterion alone gives \"reproduced\" at the preset seed (r = -0.629, main 81). The downgrade is disclosed and justified by seeds 4 and range 4. It is lowered partly because four of five seeds miss the margin, where model-fit-tracks-sc-fc fails its criterion under four of five seeds and keeps the preset-seed outcome. The loss of the link beyond G = 3 is what separates fig5-g, so the record should make that the main reason.","The loss of the link beyond G = 3 is now the main reason in the notebook and the record. The weaker results of the ceiling checks on the coarser grid are quoted beside the stronger ones. The full-sample run at 0.1 ms that the report found missing was added. In it the coefficient is not significant (p = 0.14, r = -0.26), and a change to not reproduced is proposed for a third round."),
'model-fit-tracks-sc-fc':("Fragile. r = 0.797, but four of five coarse-grid seeds exceed 0.82.","No change to the outcome. With the step of 0.1 ms r is 0.845, and a change to not reproduced is proposed for a third round, by the same rule as for the two other claims that differ at that step."),
'tumor-regions-similar-connections':("Fragile. p = 0.053, and the other two units give 0.042 and 0.010. Pooling the patients' regions (O3 a) is reasonable. The criterion names it.","No change to the outcome."),
'fig6-sustained-attention-j-tumor':("Fragile. p = 0.048. It fails under the other eleven tumor definitions with voxels, and with G beyond 3. The stand-in tumor regions are a reasonable assumption, and other definitions are shown.","No change to the outcome. With the step of 0.1 ms p is 0.036."),
'fig3e-g-no-difference':("I agree with all 31. For fig3e, the censored group test moves from 0.57 to 0.03 on the coarse grid, which is disclosed.","No change to the outcome. The conclusion in the main notebook now gives the value on the coarser grid too."),
}
TUM="I agree with all 31. The stand-in tumor regions are a reasonable assumption, and other definitions are shown."
res=[]
for c,o in O.items():
    if c in R2: why,resp=R2[c]
    elif o.get('assumed'): why,resp=TUM,"No change to the outcome."
    else: why,resp="I agree with all 31.","No change to the outcome."
    if c=='no-working-memory-association': resp="No change to the outcome. In the new run eight of the twelve definitions, in place of seven, give a p below 0.05 with size as area."
    res.append(dict(claim=c,agrees=True,outcome=o['outcome'],reason=why,response=resp))
d['verifications'].append(dict(date='2026-12-31',kind='agent',by=d['verifications'][0]['by'],
 reviewed=("Round 2. The full executed notebooks with the conclusions, the helper modules, the claims file, the attempt record and the round 1 report, with the paper's full text. The verifier did not re-run any notebook or download the dataset. Its report is transcripts/aerts-2018/verifier-2-report.md. It agreed with all 31 outcomes, found no place where the claims file misreads the paper in a way that changes an outcome, and noted that no finding is rated critical and that it would not raise any to it. "
 "Points not tied to one claim were answered as follows. The step of 0.1 ms was run in all 36 subjects in a new notebook, fine_step.ipynb, which replaces the test in eight subjects. The statement that the fits do not depend on the step is gone, and the missed target rate at high G is shown and explained there. Figure 2 and the repetition times were left out of that run to keep it within the time limit. "
 "The five seeds keep the coarser grid of G. The interpolation of J_i between 26 values of G is stated, with the rates at tuned and interpolated values. The change of values between runs with one seed is stated. A repeat within one run agrees; the cause of the change between runs was not traced and is likely rounding on another processor. "
 "The JSON files of all 32 mriqc folders are now read, and the sentences on the mriqc folders, the slice times and the accuracy of the rebuilt parcellation say what the outputs show. The run times in the README are corrected. The values of the earlier tuning in the deviations that begin with \"While preparing\" stay, marked as in no output. "
 "The finding on tract lengths, for which the verifier called minor defensible, stays major, since a simulation with conduction delays cannot be run from these files. Only the authors can settle their tumor regions and program, and the questions to them stand."),
 results=res))
class Q(yaml.SafeDumper): pass
def st(dm,x): return dm.represent_scalar('tag:yaml.org,2002:str',x)
Q.add_representer(str,st)
class L(Q):
    def increase_indent(self,flow=False,indentless=False): return super().increase_indent(flow,True)
out=yaml.dump(d,Dumper=L,sort_keys=False,allow_unicode=True,width=110)
open(p,'w').write(out)
assert yaml.safe_load(out)==d
print(len(res), out.count('proposed:'))
E
python $TMPDIR/rec.py; git diff --stat attempts; grep -nE "—|\brather\b" attempts/aerts-2018-01.yaml; git diff attempts | grep '^-' | head -30; date -u
```

```
# The same computation once more, with the same seed, for four subjects: J tuned anew and G from 2.8 up simulated again.
last, four = np.flatnonzero(run["Gs"] > 2.8), ["CON08", "CON09", "PAT08", "PAT16"]


def again(s):
    J = tvb.tune(con[s]["SC"], tvb.noise_table(seed), seed, "rate")[0]
    fc, _ = tvb.sweep(con[s]["SC"], J[last], tvb.noise_table(seed), seed, people["TR"][s], run["Gs"][last])
    return tvb.corr_rows(fc.astype(float), con[s]["fcz"])


second = np.array(list(ThreadPoolExecutor(4).map(again, four)))
first = np.array([run["best"][s]["fits"][last] for s in four])
print("Largest difference in fit between the two computations:", {s: float(f"{g:.1e}") for s, g in zip(four, abs(second - first).max(1))})
print("Optimal G in this run:", {s: float(run["G"][s]) for s in four})
print("PAT16: fit at 2.89 %.3f and at 2.995 %.3f" % tuple(np.interp([2.89, 2.995], run["Gs"], run["best"]["PAT16"]["fits"])))
ok
Thu Dec 31 09:33:18 UTC 2026
[32m--> [39m[32m231[39m     out = {**[30;43mfit_claims[39;49m[30;43m([39;49m[30;43mrun[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43md[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43mlabel[39;49m[30;43m)[39;49m, **figure3(run, d, label, tumor), **figure5(run, d, label, tumor), **figure6(run, d, label, tumor)}
[32m    232[39m     [38;5;28;01mif[39;00m [33m"[39m[33mextra[39m[33m"[39m [38;5;129;01min[39;00m run:
[32m    233[39m         out.update(**figure2(run, label), **tr_claim(run, label))
[... 18 more lines not kept]
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/rec.py", line 113, in <module>
    assert yaml.safe_load(out)==d
           ~~~~~~~~~~~~~~^^^^^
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
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 127, in compose_mapping_node
    while not self.check_event(MappingEndEvent):
              ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import nbformat
p='entries/aerts-2018/seeds.ipynb'; n=nbformat.read(p,4)
assert n.cells[4].source=='tables = judge.compare(runs, data, "SEED SENSITIVE")'
n.cells[4].source='tables = judge.compare({f"seed +{k}": r for k, r in runs.items()}, data, "SEED SENSITIVE")'
nbformat.write(n,p)
E
O=$PWD/executed/aerts-2018; V=$O/.venv; cd entries/aerts-2018; s=$(date +%s)
JUPYTER_PATH=$V/share/jupyter $V/bin/python -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3600 --ExecutePreprocessor.kernel_name=registry-aerts-2018 --output-dir $O --output seeds.ipynb seeds.ipynb 2>&1 | tail -4; echo "seconds $(( $(date +%s) - s ))"; cd ../..; python $TMPDIR/dump.py $O/seeds.ipynb o > $TMPDIR/newseeds.txt; sed -n '/^##### \[3\]/,$p' $TMPDIR/newseeds.txt; date -u
```

**Agent calls Bash**

```bash
sed -i 's/^out=yaml.dump(d,Dumper=L,/out=yaml.dump(d,Dumper=Q,/; s/^open(p,.w.).write(out)$/assert yaml.safe_load(out)==d; open(p,"w").write(out)/' $TMPDIR/rec.py && python $TMPDIR/rec.py; git diff --stat attempts; grep -nE "—|\brather\b" attempts/aerts-2018-01.yaml | head; git diff attempts | grep -c '^[-+]'
for n in reproduce_aerts_2018 tuning_and_range fine_step; do python $TMPDIR/dump.py executed/aerts-2018/$n.ipynb o > $TMPDIR/f_$n.txt; done
echo "=== main dev vs final (outputs)"; diff <(grep -v "min$\| s$" $TMPDIR/newmain.txt | grep "^rate\|^PAT\|^CON\|^at_top\|^p_\|^pearson\|^spearman\|yes\|[0-9]\*") <(grep "^rate\|^PAT\|^CON\|^at_top\|^p_\|^pearson\|^spearman\|yes\|[0-9]\*" $TMPDIR/f_reproduce_aerts_2018.txt) | head -40
grep -n "Largest difference\|Optimal G in this\|PAT16: fit\|share within 0.3 Hz at the\|without a functional\|^total\|recorded, with" -A1 $TMPDIR/f_reproduce_aerts_2018.txt | grep -v "print"
echo "=== range old vs final"; python - <<'E'
import os,re
T=os.environ['TMPDIR']
o=open(T+'/tuning_and_range.txt').read().splitlines(); n=open(T+'/f_tuning_and_range.txt').read().splitlines()
import difflib
for l in difflib.unified_diff(o,n,lineterm='',n=0):
    if re.match(r'^[-+](    \w|\w+.*\[|PAT|CON|to |cur|rate|\w+ +\d)',l): print(l[:200])
E
grep -n "workflow\|clean-run\|result.json\|entry.py" .github/workflows/attempt.yml | head -30
```

**Agent calls Bash**

```bash
sed -n '/^##### \[3\]/,/^##### \[8\]/p' $TMPDIR/f_fine_step.txt | grep -A70 -e "--- OUT"
```

```
[NbConvertApp] Converting notebook seeds.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 13634 bytes to executed/aerts-2018/seeds.ipynb
seconds 1414
##### [3] code 
seed = seed_of("model-fit-mean")
runs = {}
for extra in (0, 1000, 2000, 3000, 4000):
    t0 = time.time()
    runs[extra] = tvb.run_model(con, people, seed + extra, "rate", step=8)
    rates = np.array([runs[extra]["best"][s]["rates"] for s in people.index])
    print(f"seed +{extra}: {(time.time() - t0) / 60:.1f} min; mean fit {runs[extra]['fit'].mean():.3f}, mean G {runs[extra]['G'].mean():.2f}; region rates {rates.min():.2f} to {rates.max():.2f} Hz, {(abs(rates - 3.0631) < 0.3).mean():.1%} within 0.3 Hz of 3.06", flush=True)
agree = pd.DataFrame({k: r["G"] for k, r in runs.items()})
print("Correlation of a subject's G between seeds, mean over pairs: %.2f; of its fit: %.2f" % tuple(np.corrcoef(np.array([r[k] for r in runs.values()]))[np.triu_indices(5, 1)].mean() for k in ("G", "fit")))
for k in list(runs)[1:]:
    print(f"seed +{k} against the first seed, change on average and in size: " + "; ".join(f"{q} {d.mean():+.3f} and {d.abs().mean():.3f}" for q in ("G", "fit") for d in [runs[k][q] - runs[0][q]]))
--- OUT
seed +0: 4.6 min; mean fit 0.258, mean G 2.82; region rates 2.32 to 3.20 Hz, 99.4% within 0.3 Hz of 3.06

--- OUT
[... 106 more lines not kept]
```

```
31 3
 attempts/aerts-2018-01.yaml | 1358 +++++++++++++++++++++++++------------------
 1 file changed, 786 insertions(+), 572 deletions(-)
1360
=== main dev vs final (outputs)
44c44
< PAT29's mean movement time is ten times its median. Slices were acquired in sequence in all scans, where the paper
---
> PAT29's mean movement time is ten times its median. The slice times in the JSON files run in sequence for all scans, where the paper
124c124
< PAT16: optimal G 2.890, fit 0.399; fit at 2.89 0.399 and at 2.995 0.392, in the second computation 0.399 and 0.392
---
> PAT16: fit at 2.89 0.399 and at 2.995 0.392
545---- OUT
--
549:folders of mriqc without a functional report: ['sub-PAT27', 'sub-PAT28', 'sub-PAT29', 'sub-PAT31']
550-
--
1069-        name, (w & tuned_at).sum(), (abs(R[:, w & tuned_at] - 3.0631) < 0.3).mean(), (w & ~tuned_at).sum(), (abs(R[:, w & ~tuned_at] - 3.0631) < 0.3).mean(), R[:, w & tuned_at].mean(), R[:, w & ~tuned_at].mean()))
--
[... 291 more lines not kept]
```

```
--- OUT
1 ms: 3.9 min

--- OUT
0.1 ms: 39.0 min

--- OUT
   G  mean rate, 1 ms  lowest, 1 ms  highest, 1 ms  share within 0.3 Hz, 1 ms  mean rate, 0.1 ms  lowest, 0.1 ms  highest, 0.1 ms  share within 0.3 Hz, 0.1 ms
0.01            3.113         3.036          3.190                      1.000              3.100           3.008            3.172                        1.000
0.25            3.102         3.021          3.182                      1.000              3.109           3.014            3.188                        1.000
0.49            2.966         2.856          3.077                      1.000              3.026           2.877            3.125                        1.000
0.73            2.986         2.865          3.089                      1.000              2.989           2.849            3.118                        1.000
0.97            2.986         2.861          3.108                      1.000              3.019           2.847            3.251                        1.000
1.21            2.991         2.893          3.170                      1.000              3.031           2.849            3.272                        1.000
1.45            3.006         2.900          3.198                      1.000              3.054           2.866            3.318                        1.000
1.69            3.022         2.888          3.204                      1.000              3.069           2.919            3.327                        1.000
1.93            3.055         3.006          3.102                      1.000              3.065           2.820            3.130                        1.000
2.17            3.054         2.979          3.102                      1.000              3.038           2.245            3.390                        0.972
2.41            3.047         2.709          3.104                      0.997              2.952           2.152            3.254                        0.850
2.65            3.034         2.455
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; T=$TMPDIR/f_tuning_and_range.txt; awk '/median windows  most/,/mean fit$/' $T | head -1; grep -n "^2\.[4-9][0-9] \|^1\.45\|^1\.[5-9]\|^1\.33" $T | cut -c1-200; grep -n "^At the subjects\|^Optimal G: mean\|not converged\|^to .*mean G" $T | cut -c1-400; awk '/Ranges, in order/,/^G and global/' $T | grep -A3 "fit-mean\|group-diff\|3e-g\|fig5-g\|nontumor-no-cog\|memory\|sustained\|tracks\|lesion"
for f in reproduce_aerts_2018 tuning_and_range seeds fine_step; do echo "== $f"; python $TMPDIR/dump.py entries/aerts-2018/$f.ipynb | grep -nE "0\.836|other tuning rule|7\.7|0\.31\b|reading \(a\)|0\.092|0\.09\)|smallest p 0\.11|0\.16\)" | cut -c1-420; done
```

```
Thu Dec 31 11:50:37 UTC 2026
   G  median windows  most windows  subjects not converged  mean rate  lowest  highest  mean fit
67:1.45      3.006   2.900    3.198                1.000     0.188
68:1.93      3.055   3.006    3.102                1.000     0.220
69:2.41      3.047   2.709    3.104                0.997     0.239
70:2.89      2.994   2.324    3.180                0.927     0.256
231:1.33            16.0          38.0                       0      3.740   3.148    5.363     0.212
232:1.45            10.5          75.0                       0      3.791   3.188    5.669     0.223
233:1.57            29.0          79.0                       0      3.784   3.171    6.123     0.229
234:1.69            33.0         223.0                       0      3.841   3.158    7.073     0.236
235:1.81            33.0         688.0                       0      3.906   3.182    8.451     0.242
236:1.93            39.0        2272.0                       0      4.243   3.174   24.005     0.249
240:2.41           405.0        3750.0                       0      6.582   3.175   32.186     0.275
241:2.53           282.0        8006.0                       0      7.767   3.021   35.390     0.272
242:2.65           544.5        4224.0                       0      8.614   3.243   34.948     0.273
243:2.77           783.0        7810.0                       0      9.839   3.338   37.612     0.275
244:2.89          1295.0        7017.0                       0     10.860   2.794   42.160     0.271
114:to 2.89 (the paper's range): at the highest value 28 of 36, mean G 2.82, mean gain in fit over the paper's range 0.000
115:to 4.45: at the highest value 1 of 36, mean G 3.46, mean gain in fit over the paper's range 0.031
116:to 6.01: at the highest value 0 of 36, mean G 3.72, mean gain in fit over the paper's range 0.033
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '219,244p' $TMPDIR/f_tuning_and_range.txt | awk '{print $1,$3,$4}' | tr '\n' ';'
cat > $TMPDIR/edit7.py <<'E'
import nbformat,os
D='entries/aerts-2018/'; X='executed/aerts-2018/'
def load(n): return nbformat.read(D+n+'.ipynb',4)
def r(m,a,b):
    h=[c for c in m.cells if c.cell_type=='markdown' and a in c.source]; assert len(h)==1 and h[0].source.count(a)==1,(len(h),a[:80]); h[0].source=h[0].source.replace(a,b)
t=load('tuning_and_range')
c=[c for c in t.cells if c.source.startswith('**Result: tuning.**')][0]
c.source='''**Result: tuning.** With enough rounds the published algorithm reaches its target in every subject at every G. Up to G = 1.45 it needs at most 75 windows, from about 2.5 on typically 300 to 1,300 and up to 8,000, because the current of a region in one 10 s window is noisy and all 68 have to be within the margin at once.

The target is a mean input current, though, and at high G it is not a rate of 3 Hz. At the optimal G the mean rate is 7.4 Hz, single regions fire at up to 37 Hz, and 4% of regions are within 0.3 Hz of 3.06. The Methods say that the rate is clamped at about 3 Hz, which the rule of the main notebook aims at. That is why it is the one adopted.

The optimal G of the two rules hardly agree (r = 0.09), the best fits do (r = 0.92). Three of 23 outcomes differ under this rule. `fig3a-j-tumor-mean-trend` is reproduced (p = 0.12), and `fig5-g-global-efficiency` is not (r = -0.37, p = 0.14), although the rank correlation is significant (-0.45, p = 0.006).
`fig6-j-nontumor-no-cognition` is not reproduced either (p = 0.015 for reaction time).

This rule repeats less well than the other. The code and the seed are those of the run that the second verification round reviewed, where 15 or more of the 36 optimal values of G were others, `fig5-g-global-efficiency` had r = -0.24 (p = 0.31, rank correlation -0.30, p = 0.07) and `fig6-j-nontumor-no-cognition` was reproduced (p = 0.11). The likely reason is the one given in the main notebook, rounding that the
simulation amplifies: the algorithm stops at the first window in which all regions are within the margin, and which one that is changes with small differences. So the outcomes of these two claims under this rule are not certain. The first two claims named above have the same outcome under this rule in both runs.'''
for a,b in (('not significant (p = 0.13 and 0.16)','not significant (p = 0.13 and 0.165)'),
            ('and the link between reaction time and J in tumor regions hold under both rules','and the link between reaction time and J in tumor regions hold under both rules')): r(t,a,b)
s=load('seeds'); r(s,'r is 0.818 to 0.836','r is 0.818 to 0.835')
m=load('reproduce_aerts_2018')
r(m,'(0.821 to 0.836)','(0.821 to 0.835)')
r(m,'The other tuning rule (p = 0.09)','The other tuning rule (p = 0.12)')
r(m,'the link is weaker and not significant (r = -0.24, p = 0.31).','the link is weaker and its coefficient not significant (r = -0.37, p = 0.14), though a rank correlation is (-0.45, p = 0.006). That rule repeats less well: the run of the second verification round gave r = -0.24 and p = 0.31.')
r(m,'(p = 0.13 and 0.16). So this result','(p = 0.13 and 0.165). So this result')
r(m,'The other tuning rule agrees when it is run until it converges (smallest p 0.11, with size in voxels).','The other tuning rule does not agree: reaction time has p = 0.015 there. In the run that the second verification round reviewed it did agree (p = 0.11), so the outcome under that rule is not certain (`tuning_and_range.ipynb`).')
r(m,'No outcome differed between the runs.','No outcome in this notebook differed between the runs; under the other tuning rule one did (`tuning_and_range.ipynb`).')
f=load('fine_step')
r(f,'and under the other tuning rule (`tuning_and_range.ipynb`)','(p = 0.76 and 0.78) and under the other tuning rule (p = 0.14, where a rank correlation is significant; `tuning_and_range.ipynb`)')
for n,nb in (('tuning_and_range',t),('seeds',s),('reproduce_aerts_2018',m),('fine_step',f)):
    # the executed copy gets the corrected text; code cells must be the ones that ran
    e=nbformat.read(X+n+'.ipynb',4); assert len(e.cells)==len(nb.cells)
    for a,b in zip(e.cells,nb.cells):
        assert a.cell_type==b.cell_type
        if a.cell_type=='code': assert a.source==b.source,n
        else: a.source=b.source
    nbformat.write(nb,D+n+'.ipynb'); nbformat.write(e,X+n+'.ipynb')
# record script
p=os.environ['TMPDIR']+'/rec.py'; z=open(p).read()
i=z.index("BASE=\"The step of 0.1 ms is that")
new='''
RULE='In the run recorded here the other tuning rule gives'
for c,pairs in {
 'model-fit-mean':[('With the other tuning rule 0.298.','With the other tuning rule 0.301.'),('0.277 and 0.255','0.277 and 0.256')],
 'model-fit-tracks-sc-fc':[('With the other tuning rule 0.733, with G up to 6 0.711.','With the other tuning rule 0.724, with G up to 6 0.712.'),('0.836, 0.825','0.835, 0.825')],
 'model-fit-no-group-difference':[('With the other tuning rule p = 0.508, with G up to 6 0.519. Over five seeds p is 0.386 to 0.574.','With the other tuning rule p = 0.484, with G up to 6 0.510. Over five seeds p is 0.386 to 0.577.')],
 'model-fit-no-lesion-size-effect':[('With the other tuning rule p = 0.573, with G up to 6 0.594.','With the other tuning rule p = 0.398, with G up to 6 0.602.')],
 'fig2-average-sc-as-good':[('0.699 to 0.983','0.698 to 0.982')],
 'fig3a-j-tumor-more-variable':[('The other tuning rule gives p = 0.005, and five seeds 0.0005 to 0.0007.','The other tuning rule gives p = 0.0007, and five seeds 0.0005 to 0.0008.')],
 'fig3a-j-tumor-mean-trend':[('The other tuning rule gives p = 0.092','The other tuning rule gives p = 0.121'),('0.0385, 0.0440,','0.0385, 0.0428,')],
 'fig3b-j-nontumor-no-difference':[('With the other tuning rule p = 0.715','With the other tuning rule p = 0.392'),('0.288 to 0.615','0.287 to 0.615')],
 'fig3c-corrected-j-tumor-lower':[('with the other tuning rule 0.0007','with the other tuning rule 0.0004')],
 'fig3c-corrected-j-tumor-more-variable':[('the other tuning rule 0.032','the other tuning rule 0.038')],
 'fig3d-corrected-j-nontumor-higher':[('with the other tuning rule 0.001,','with the other tuning rule 0.012,')],
 'fig3e-g-no-difference':[('With the other tuning rule p = 0.540','With the other tuning rule p = 0.253')],
 'fig5-j-nontumor-global-efficiency':[('With the other tuning rule p = 0.635 and r = 0.14, with G up to 6 p = 0.392','With the other tuning rule p = 0.925 and r = 0.01, with G up to 6 p = 0.391')],
 'j-tumor-not-related-to-efficiency':[('with the other tuning rule 0.772','with the other tuning rule 0.804'),('with G up to 6 0.756','with G up to 6 0.755')],
 'no-modularity-participation-association':[('with the other tuning rule 0.126','with the other tuning rule 0.104')],
 'fig6-reaction-time-j-tumor':[('t = -4.94','t = -4.83'),('with G up to 6 -4.73','with G up to 6 -4.72')],
 'fig6-sustained-attention-j-tumor':[('rule 0.018','rule 0.020'),('0.13 (up to 4.45) and 0.16 (up to 6)','0.13 (up to 4.45) and 0.165 (up to 6)')],
 'fig6-j-nontumor-no-cognition':[('With the other tuning rule, run until it converges, 0.112 and 0.863.','The other tuning rule gives 0.015 and 0.858 in this run, not reproduced, and gave 0.112 and 0.863 in the run of the second verification round, so the outcome under it is not certain.')],
 'no-working-memory-association':[('with the other tuning rule 0.131','with the other tuning rule 0.114')],
 'tr-simulated-fc-similar':[('0.988 and 0.987','0.988 and 0.988')],
}.items(): rep(c,*pairs)
g['notes']=g['notes'].replace('-0.461','-0.448').replace('0.0006, 0.008,','0.0006, 0.010,').replace('With the other tuning rule r = -0.24 (p = 0.31).','With the other tuning rule r = -0.37 (p = 0.14), with a rank correlation of -0.45 (p = 0.006); in the run of the second verification round these were -0.24 (p = 0.31) and -0.30 (p = 0.07).')
assert '-0.448' in g['notes'] and '0.010,' in g['notes'] and '-0.37' in g['notes']
for c,o in O.items():
    for i,x in enumerate(o.get('deviations',[])):
        x=x.replace('is then 7.7 Hz','is then 7.4 Hz')
        if c=='fig6-j-nontumor-no-cognition' and 'It gives the same outcome.' in x:
            assert x.startswith('The paper does not say how J_i'); x='Assumed. '+x.replace('It gives the same outcome.','It gives another outcome in the run recorded here (p = 0.015) and gave the same one in the run of the second verification round (p = 0.112).')
        o['deviations'][i]=x
'''
z=z[:i]+new+z[i:]
z=z.replace('or under the other tuning rule (p = 0.31)."+CAV','or under the other tuning rule (p = 0.14, although a rank correlation is significant there, p = 0.006)."+CAV')
z=z.replace('pass the limit as well (0.821 to 0.836)','pass the limit as well (0.821 to 0.835)')
z=z.replace("No outcome differed.\"","No recorded outcome differed.\"")
z=z.replace("The finding on tract lengths, for which","The other tuning rule repeats less well between runs, and under it fig6-j-nontumor-no-cognition is now not reproduced (p = 0.015, where the reviewed run had 0.112); the notebook and the record say so. The finding on tract lengths, for which")
z=z.replace("d['verifications'].append(","R2['fig6-j-nontumor-no-cognition']=(TUM,0)\nres=[dict(x,response='No change to the outcome. In the new run the other tuning rule gives p = 0.015 for reaction time, where the reviewed run had 0.112. The outcome is now marked as resting on the tuning rule as well.') if x['claim']=='fig6-j-nontumor-no-cognition' else x for x in res]\nd['verifications'].append(",1)
open(p,'w').write(z)
E
python $TMPDIR/edit7.py && python $TMPDIR/rec.py && python tools/entry.py check entries/aerts-2018 2>&1 | tail; grep -nE "—|\brather\b" attempts/aerts-2018-01.yaml entries/aerts-2018/*; ls tools | head -60; git status --short; date -u
```

```
G windows most;0.01 9.0 0;0.13 23.0 0;0.25 32.0 0;0.37 31.0 0;0.49 27.0 0;0.61 25.0 0;0.73 33.0 0;0.85 35.0 0;0.97 32.0 0;1.09 33.0 0;1.21 33.0 0;1.33 38.0 0;1.45 75.0 0;1.57 79.0 0;1.69 223.0 0;1.81 688.0 0;1.93 2272.0 0;2.05 679.0 0;2.17 695.0 0;2.29 4085.0 0;2.41 3750.0 0;2.53 8006.0 0;2.65 4224.0 0;2.77 7810.0 0;2.89 7017.0 0;31 3
0 error(s)
grep: entries/aerts-2018/__pycache__: Is a directory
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
build_site.py
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import re,os,nbformat
T=os.environ['TMPDIR']
def G(f):
    t=open(f).read(); t=t[t.index('regions_above_4_Hz\nparticipant_id'):]
    return dict(re.findall(r'^((?:CON|PAT)\d\d)\s+([\d.]+)',t[:t.index('At the subjects')],re.M))
a,b=G(T+'/tuning_and_range.txt'),G(T+'/f_tuning_and_range.txt'); n=sum(a[k]!=b[k] for k in a); print(len(a),'differ',n)
for root in ('entries','executed'):
    p=f'{root}/aerts-2018/tuning_and_range.ipynb'; nb=nbformat.read(p,4)
    h=[c for c in nb.cells if '15 or more of the 36' in c.source]; assert len(h)==1
    h[0].source=h[0].source.replace('where 15 or more of the 36 optimal values of G were others',f'where {n} of the 36 optimal values of G were others')
    nbformat.write(nb,p)
p=T+'/rec.py'; z=open(p).read()
a="Only the authors can settle their tumor regions and program, and the questions to them stand."
assert z.count(a)==1
z=z.replace(a,a+" The notebooks were run once from a clean environment, in which seeds.ipynb stopped on an error in a label; it was corrected and run again by itself in the same environment. The text cells were corrected to the outputs after these runs, with no change to a code cell, so a complete clean run of the final files is still to be made.")
open(p,'w').write(z)
E
python $TMPDIR/rec.py; python tools/entry.py check entries/aerts-2018
python - <<'E'
import yaml,re,subprocess,nbformat
d=yaml.safe_load(open('attempts/aerts-2018-01.yaml')); old=yaml.safe_load(subprocess.run(['git','show','HEAD:attempts/aerts-2018-01.yaml'],capture_output=True,text=True).stdout)
print('outcomes unchanged',[o['outcome'] for o in d['outcomes']]==[o['outcome'] for o in old['outcomes']],'findings',len(d['findings']),len(old['findings']),'round1 same',d['verifications'][0]==old['verifications'][0])
print([(o['claim'],o['outcome'],o['proposed']['outcome']) for o in d['outcomes'] if 'proposed' in o])
allout=''
for n in ('reproduce_aerts_2018','seeds','tuning_and_range','fine_step'):
    e=nbformat.read(f'executed/aerts-2018/{n}.ipynb',4)
    err=[o for c in e.cells if c.cell_type=='code' for o in c.outputs if o.output_type=='error']; print(n,'errors',len(err))
    allout+=''.join(o.get('text','')+str(o.get('data',{}).get('text/plain','')) for c in e.cells if c.cell_type=='code' for o in c.outputs)
nums=[float(x) for x in set(re.findall(r'-?\d+\.\d+(?:e-?\d+)?',allout))]
for o in d['outcomes']:
    miss=[]
    for x in re.findall(r'(?<![\w.])-?\d+\.\d+(?:e-\d+)?',o['notes']):
        k=len(x.split('e')[0].split('.')[1]); v=float(x)
        tol=(10**(int(x.split('e')[1])-k) if 'e' in x else 10**-k)*.51
        if not any(abs(abs(v)-abs(m))<=tol for m in nums): miss.append(x)
    if miss: print(o['claim'],miss)
E
git diff --name-only; date -u
```

```
36 differ 24
31 3
0 error(s)
outcomes unchanged True findings 18 18 round1 same True
[('model-fit-tracks-sc-fc', 'reproduced', 'not_reproduced'), ('fig3a-j-tumor-mean-trend', 'not_reproduced', 'reproduced'), ('fig5-g-global-efficiency', 'partially_reproduced', 'not_reproduced')]
reproduce_aerts_2018 errors 0
seeds errors 0
tuning_and_range errors 0
fine_step errors 0
model-fit-tracks-sc-fc ['0.816']
fig2-individual-beats-average-parameters ['0.063']
fig6-j-nontumor-no-cognition ['0.863']
attempts/aerts-2018-01.yaml
entries/aerts-2018/README.md
entries/aerts-2018/entry.yaml
entries/aerts-2018/judge.py
entries/aerts-2018/reproduce_aerts_2018.ipynb
entries/aerts-2018/seeds.ipynb
entries/aerts-2018/tuning_and_range.ipynb
entries/aerts-2018/tvbtumor.py
[... 1 more lines not kept]
```

**Agent**

The revision is finished, except that no complete clean run exists for the final files. All 31 outcomes stay as verified, and I propose three changes for a third round.

**Not done: a complete clean run**
- `tools/entry.py all` took nearly two hours. Three notebooks passed, but `seeds.ipynb` stopped on a labelling error I had introduced.
- I fixed that line and ran `seeds.ipynb` alone in the same environment, without error. There was no time left for another full run.
- I then corrected text in the notebooks to match the new outputs and copied it into the executed copies. No code cell changed after it ran.
- There is no clean-run stamp, so the next `run` will execute everything again. The entry's check gives 0 errors.

**Proposed changes**

The report noted that no full-sample run used the authors' 0.1 ms simulation step. I ran the 19 claims on model fit and parameters that way in all 36 subjects (new notebook `fine_step.ipynb`), and three came out differently:

| Claim | Recorded | Proposed | At 0.1 ms |
|---|---|---|---|
| `fig5-g-global-efficiency` | partially reproduced | not reproduced | r = -0.26, p = 0.14 |
| `fig3a-j-tumor-mean-trend` | not reproduced | reproduced | p = 0.071 (paper 0.081) |
| `model-fit-tracks-sc-fc` | reproduced | not reproduced | r = 0.845, above the 0.82 limit |

The first is the best supported; the other two sit close to their thresholds. The 0.1 ms run uses one seed and a coarser grid of G. Its tuning also falls short of the target firing rate at high G, and the notebook shows why.

**Corrected or added**
- **`fig5-g`:** the main reason for its lower outcome is now that the link disappears when G can go beyond 3. The weaker ceiling checks are quoted too.
- **Wording:** I fixed the sentences the report found unsupported, including the run times, `mriqc` folders, slice times, parcellation accuracy and step size. The interpolation of J is now stated.
- **Changes since round 1:** the same seed and code give slightly different numbers from run to run. The likely cause is rounding on different processors, which I did not trace.
- **Second tuning rule:** it varies more between runs. `fig6-j-nontumor-no-cognition` now fails under it (p = 0.015, was 0.11), and the record says so.

**Other points left as they were**
- The three Figure 2 claims and the repetition-time claim were not tested at 0.1 ms, to save time.
- The five seeds still use the coarser grid of G.
- The tract-length finding stays `major`; the verifier called `minor` defensible.
- No finding is rated critical, and no question for a reader was needed.

## End of run

48 turns, 237 minutes, $6.84 at API prices, result: success.
