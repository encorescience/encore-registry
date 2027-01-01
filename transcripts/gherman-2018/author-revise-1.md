# gherman-2018 · author-revise-1 · run 53005693490

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls -R entries/gherman-2018 | head -80; cat transcripts/gherman-2018/verifier-1-report.md; ls transcripts/gherman-2018 paper questions; wc docs/protocol.md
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
Thu Dec 31 17:28:54 UTC 2026
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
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
[... 562 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep gherman; wc attempts/gherman* entries/gherman-2018/* claims/gherman-2018.yaml; ls -la executed/ executed/gherman-2018; cat questions/gherman-2018.yaml; cat entries/gherman-2018/entry.yaml entries/gherman-2018/README.md; tail -60 transcripts/gherman-2018/author-report.md; nproc; free -g; df -h . $TMPDIR
```

**Agent calls Bash**

```bash
cat attempts/gherman-2018-01.yaml
```

```
gherman-2018-01.yaml
   902   8960  59305 attempts/gherman-2018-01.yaml
    64    772   4704 entries/gherman-2018/README.md
  1405   8732  68813 entries/gherman-2018/behaviour_eeg.ipynb
   552   3564  25995 entries/gherman-2018/confeeg.py
   538   3413  25931 entries/gherman-2018/conffmri.py
   127    856   5447 entries/gherman-2018/confmodel.py
    27    136   1019 entries/gherman-2018/entry.yaml
   947   7210  55725 entries/gherman-2018/fmri.ipynb
     8      8     61 entries/gherman-2018/requirements.in
  1262   2540 100236 entries/gherman-2018/requirements.lock.txt
  1024  10101  66358 claims/gherman-2018.yaml
  6856  46292 413594 total
executed/:
total 12
drwxr-xr-x  3 runner runner 4096 Dec 31 17:28 .
drwxr-xr-x 21 runner runner 4096 Dec 31 17:28 ..
drwxr-xr-x  3 runner runner 4096 Dec 31 16:56 gherman-2018

executed/gherman-2018:
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/gherman-2018/confeeg.py entries/gherman-2018/confmodel.py
```

```
<persisted-output>
Output too large (57.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b822ee9-d428-45ae-9f0d-46fc639ff7d9/tool-results/b1gvjqa2t.txt

Preview (first 2KB):
schema_version: 3
id: gherman-2018-01
datasets:
  - archive: openneuro
    id: ds002739
    version: 1.0.0
    doi: 10.18112/openneuro.ds002739.v1.0.0
    relation: primary
paper: doi:10.7554/elife.38293
date: '2026-12-31'
entry: gherman-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 25 more lines not kept]
```

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat entries/gherman-2018/conffmri.py
```

```
"""fMRI measures for Gherman & Philiastides (2018) on OpenNeuro ds002739, snapshot 1.0.0.

The BOLD files are already taken through the paper's FEAT preprocessing (README: 771 volumes, motion and slice timing
corrected, brain extracted, 8 mm smoothing, 100 s high-pass), in each run's own space. What is left is registration,
the three-level GLM and the threshold. FSL is not installable from PyPI, so its steps are written here: FILM
prewhitening, fixed effects over runs, FLAME 1 over subjects. "claims" is the opening comment of claims/gherman-2018.yaml.
"""
import gzip

import nibabel as nib
import numpy as np
from scipy import ndimage, sparse, stats

from confeeg import RUNS, _get, path

TR, NVOL = 2.0, 771                      # Methods, MRI data acquisition and fMRI preprocessing
# templates and atlases, pinned by S3 object version: FSL's MNI152 (6th generation) and Harvard-Oxford, from TemplateFlow
TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
TEMPLATE = {"T1w": "T1w.nii.gz?versionId=wP4Tq34fGSO9geHNnPvjHqyakULe6puk",
            "mask": "desc-brain_mask.nii.gz?versionId=EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL",
[... 518 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/gherman-2018/confeeg.py
```

**Agent calls Bash**

```bash
sed -n 1,330p attempts/gherman-2018-01.yaml
```

```
"""Loading and EEG/behaviour measures for Gherman & Philiastides (2018) on OpenNeuro ds002739, snapshot 1.0.0.

Every file is read from the archive at the address pinned to that snapshot, into memory.
Where a parameter comes from is said beside it: "claims" is the opening comment of
claims/gherman-2018.yaml (M1 to M9, O1 to O14, which cite the paper), "Methods" is the paper.
"""
import hashlib
import io
import struct
import time
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy import fft, signal, stats
from scipy.signal.windows import dpss
[... 532 more lines not kept]
```

```
schema_version: 3
id: gherman-2018-01
datasets:
  - archive: openneuro
    id: ds002739
    version: 1.0.0
    doi: 10.18112/openneuro.ds002739.v1.0.0
    relation: primary
paper: doi:10.7554/elife.38293
date: '2026-12-31'
entry: gherman-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,640p attempts/gherman-2018-01.yaml
```

```
notes: Mean R -0.020 (95% CI -0.052 to 0.012), t(22) = -1.28, p = 0.213. No reading gives p below
      0.05.
    deviations:
      - 23 subjects, not 24, because the dataset has no EEG of subject 1. Subject 2's EEG is read from
        the files named sub-01 (finding 1).
      - The EEG is taken as the authors preprocessed it (README of the dataset), so of M2 only the baseline
        is applied, and O6 has nothing to decide.
  - claim: fig2g-repeat-same-direction
    outcome: partially_reproduced
    notebook: behaviour_eeg.ipynb
    output: claim:fig2g-repeat-same-direction
    notes: Probability of repeating 0.551, 0.520 and 0.600 after low, medium and high y, F(2,44) = 7.26,
      p = 0.002. High exceeds Low with corrected p = 0.157. All six ways of making bins and pairs give
      this outcome with the adopted decoder. Over five seeds the low-high p is 0.146 to 0.171 and the
      ANOVA p 0.001 to 0.002. With O5 b the ANOVA has p = 0.058. The deposited P_repeat gives the paper's
      F = 5.89, while this procedure on the deposited y gives F = 3.03, p = 0.058. Question for the paper's
      authors. Which trials were made equal in number, and which trials formed the bins?
    deviations:
      - 23 subjects, not 24, because the dataset has no EEG of subject 1. Subject 2's EEG is read from
        the files named sub-01 (finding 1).
[... 291 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 640,910p attempts/gherman-2018-01.yaml
```

```
a run is estimated once, from the main model without derivatives.
      - The paper's cluster size of 162 voxels is used. Its 200 permutations are not repeated (claims,
        M7).
      - Assumed, reading cba. O10 c, ratings and amplitudes as they are, because only this gives the paper's
        correlation of the two ratings regressors (fig5s3-regressor-correlation). O11 b, first to last
        button press, because the Methods say "active behavioural engagement" and the events table gives
        this duration. O12 a, no derivatives, because the paper names none. All 12 readings are shown.
      - y_CONF is taken at the peak window of fig2a-peak-time, under the assumptions given there (O4 a,
        O5 a).
      - The authors' windows and their deposited y are shown as variants only.
      - Regions from the Harvard-Oxford cortical atlas at 25%, from TemplateFlow.
    assumed: true
  - claim: rating-phase-no-vmpfc
    outcome: reproduced
    notebook: fmri.ipynb
    output: claim:rating-phase-no-vmpfc
    notes: No cluster of either sign overlaps the 8 mm sphere in any reading. The highest absolute Z there
      is 0.98 in the criterion's reading and at most 1.55 in the others. y has no effect there in the
      decision phase either (fig5-vmpfc), so this absence says little.
    deviations:
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w; cat > $TMPDIR/w/dump.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- out:', ''.join(o['text']))
        elif 'data' in o:
            d=o['data']; print('--- data', list(d)); 
            if 'text/plain' in d and 'image/png' not in d: print(''.join(d['text/plain']))
        elif o['output_type']=='error': print('ERR',o['evalue'])
E
cd executed/gherman-2018; cat .clean-run.json result.json; for n in behaviour_eeg fmri; do python3 $TMPDIR/w/dump.py $n.ipynb > $TMPDIR/w/$n.txt; wc $TMPDIR/w/$n.txt; done; cd ../..; sed -n 1,420p $TMPDIR/w/behaviour_eeg.txt
```

```
<persisted-output>
Output too large (31.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b822ee9-d428-45ae-9f0d-46fc639ff7d9/tool-results/bpjhu2pjv.txt

Preview (first 2KB):
{
 "entry": "gherman-2018",
 "hash": "046841d11e328d578361eb1de7d85457268f7b351d3189112eae04353d8b027e",
 "finished": 1798736160,
 "results": [
  {
   "notebook": "behaviour_eeg.ipynb",
   "ok": true,
   "seconds": 2081,
   "sha256": "4f7d21cfedc15552edaf991531af236c4ea12f9da23350c5cee56796997b0a41"
  },
  {
   "notebook": "fmri.ipynb",
   "ok": true,
   "seconds": 2694,
   "sha256": "a70ce4c5e83dd3fb96eec502d4f9685d0b936b6218d231864a24fe7bac921b75"
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,1000p $TMPDIR/w/behaviour_eeg.txt | cut -c1-1500
```

```
<persisted-output>
Output too large (47.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b822ee9-d428-45ae-9f0d-46fc639ff7d9/tool-results/bjqmob9gc.txt

Preview (first 2KB):
print("EEG channels kept:", info.channels.min(), "to", info.channels.max(), "of 64; excluded channels listed for", int((info.channels < 64).sum()), "runs")
print("runs without EEG of their own subject: 2 (sub-01), and 2 (sub-02) filed under sub-01; ages: none given")
--- out: subjects 24 ; runs per subject [2] ; stimuli per run [160] ; BOLD files 48 ; EEG files 48
invalid fraction 0.0395; per run 0 to 17 missed
EEG channels kept: 58 to 64 of 64; excluded channels listed for 18 runs
runs without EEG of their own subject: 2 (sub-01), and 2 (sub-02) filed under sub-01; ages: none given


##### [16] markdown id=c016 tags=None
**Result: partially reproduced.** There are 24 subjects with two runs of 160 trials and fMRI, and 3.95% of trials are invalid (the paper has .04). The EEG has 64 channels, of which 58 to 64 are kept per subject. Two runs, both of subject 1, have no EEG, because the files under that name hold subject 2's. The criterion calls up to three such runs a partial link. No ages are given.

##### [17] markdown id=c017 tags=None
### link-dryad-behaviour

> The dataset's subjects are those of the per-subject values the authors deposited at Dryad, trial by trial.

[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1000,1900p $TMPDIR/w/behaviour_eeg.txt | cut -c1-1500
```

```
<persisted-output>
Output too large (34.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b822ee9-d428-45ae-9f0d-46fc639ff7d9/tool-results/b336fu3ky.txt

Preview (first 2KB):
  (a) five presented trials, all valid   mean R2 0.0265 SD 0.016 range 0.007 to 0.072; adjusted 0.0053; expected with no relation 0.0213
  (b) five valid trials of the run       mean R2 0.0223 SD 0.015 range 0.005 to 0.069; adjusted 0.0055; expected with no relation 0.0169
  (c) the same, runs joined              mean R2 0.0220 SD 0.015 range 0.004 to 0.069; adjusted 0.0055; expected with no relation 0.0166
O2a mean, ridge O5a
  (a) five presented trials, all valid   mean R2 0.0227 SD 0.014 range 0.007 to 0.057; adjusted 0.0015; expected with no relation 0.0213
  (b) five valid trials of the run       mean R2 0.0192 SD 0.012 range 0.003 to 0.047; adjusted 0.0023; expected with no relation 0.0169
  (c) the same, runs joined              mean R2 0.0187 SD 0.012 range 0.004 to 0.046; adjusted 0.0021; expected with no relation 0.0166
O2a mean, ridge O5b
  (a) five presented trials, all valid   mean R2 0.0230 SD 0.014 range 0.007 to 0.057; adjusted 0.0017; expected with no relation 0.0213
  (b) five valid trials of the run       mean R2 0.0195 SD 0.011 range 0.005 to 0.047; adjusted 0.0026; expected with no relation 0.0169
  (c) the same, runs joined              mean R2 0.0190 SD 0.011 range 0.004 to 0.046; adjusted 0.0024; expected with no relation 0.0166
authors' windows
  (a) five presented trials, all valid   mean R2 0.0272 SD 0.018 range 0.004 to 0.067; adjusted 0.0060; expected with no relation 0.0213
  (b) five valid trials of the run       mean R2 0.0228 SD 0.016 range 0.004 to 0.053; adjusted 0.0060; expected with no relation 0.0169
  (c) the same, runs joined              mean R2 0.0233 SD 0.016 range 0.003 to 0.052; adjusted 0.0068; expected with no relation 0.0166
deposited y
[... 4 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/behaviour_eeg.txt",
 "limit": 640
}
```

```
1	
2	##### [0] markdown id=c000 tags=None
3	# Confidence in perceptual decisions: behaviour, EEG and the race model
4	
5	Gherman S, Philiastides MG (2018) Human VMPFC encodes early signatures of confidence in perceptual decisions. *eLife* 7:e38293, [doi:10.7554/elife.38293](https://doi.org/10.7554/elife.38293), tested on [OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0 (doi:10.18112/openneuro.ds002739.v1.0.0). This is the first of two notebooks. `fmri.ipynb` holds the 16 fMRI claims.
6	
7	Version. The paper names OpenNeuro ds001512, which the archive no longer lists. ds002739 is the same dataset uploaded again, and 1.0.0 is its only snapshot, so there was no choice to make. Files are streamed from the addresses pinned to that snapshot.
8	
9	Text. The claims were written from the PubMed Central full text and supplementary file 1. Codes such as M4 (a method) and O5 (a detail the paper leaves open, with its readings a, b) refer to the opening comment of `claims/gherman-2018.yaml`, which cites the passages.
10	
11	Outside input. The authors' Dryad deposit, doi:10.5061/dryad.3dn0045 (open copy at Zenodo 4976944, checked by md5), decides only `link-dryad-behaviour`. Everywhere else its values are variants, shown beside the result and never used for an outcome.
12	
13	| Claims in this notebook | Status |
14	|---|---|
15	| link-design, link-dryad-behaviour | tested |
16	| behaviour-rt-accuracy, fig1b-full-scale, fig1c-confidence-accuracy, fig1d-confidence-rt, ratings-autocorrelation, ratings-identical-blocks | tested, 24 subjects |
17	| fig2a-peak-time, fig2a-topography, fig2s1-rating-locked, fig2b-medium-between, fig2s2-medium-between-out-of-sample, fig2e-correct-trials-only, error-trials-only, out-of-sample-agreement, fig2c-component-predicts-accuracy, fig2d-correct-above-error, yconf-rating-correlation, component-stimulus-duration, component-autocorrelation, fig2f-alpha-no-effect, component-identical-blocks, fig2g-repeat-same-d
[... 623 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/behaviour_eeg.txt",
 "offset": 640,
 "limit": 420
}
```

```
640	print("\nadopted reading: Az at the peak above the shuffled threshold (500 shuffles, p < 0.01) in", len(above), "of", len(eeg), "subjects; thresholds %.3f to %.3f" % (min(eeg[s]["threshold"] for s in eeg), max(eeg[s]["threshold"] for s in eeg)))
641	rule = {s: (E.peak(dep[s].Az, mrt[s], "a"), E.peak(dep[s].Az, mrt[s], "b"), int(dep[s].PeakAZtime)) for s in dep}
642	print("the authors' own Az curves under the same rule: mean peak %.0f (O5a), %.0f (O5b) ms against the %.0f ms they used" % tuple(np.mean(list(rule.values()), 0)))
643	print("subjects whose used window is the highest Az of their deposited curve: O5a", sum(a == c for a, _, c in rule.values()), ", O5b", sum(b == c for _, b, c in rule.values()), "of 24")
644	print("   (O5a, O5b, used):", rule)
645	print("windows used by the authors that end later than 100 ms before the mean RT:", [s for s in dep if rule[s][2] + 30 > mrt[s] - 100])
646	--- out: subjects whose groups differ between O2 a and b: 0
647	group sizes (Low, Medium, High): {2: [64, 75, 162], 3: [172, 61, 79], 4: [50, 86, 182], 5: [85, 94, 127], 6: [87, 110, 116], 7: [100, 107, 99], 8: [113, 94, 107], 9: [52, 137, 101], 10: [113, 124, 72], 11: [51, 143, 124], 12: [66, 69, 174], 13: [82, 150, 69], 14: [71, 107, 122], 15: [83, 162, 62], 16: [67, 112, 118], 17: [68, 126, 109], 18: [51, 71, 169], 19: [147, 82, 72], 20: [54, 96, 152], 21: [91, 159, 68], 22: [60, 72, 186], 23: [80, 119, 111], 24: [53, 134, 129]}
648	            reading  n  peak ms      SD  min  max  Az at peak  Az>.5  RT minus peak  gap SD  not converged
649	O2a samples     O5a 23  488.261 287.191   50  980       0.627     23        515.778 305.596              0
650	O2a samples     O5b 23  506.087 279.817   50  980       0.628     23        497.952 317.698              0
651	O2a mean        O5a 23  401.304 303.260   10  960       0.637     21        602.735 300.382              0
652	O2a mean        O5b 23  401.739 303.490   10  960       0.646     21        602.300 301.090             
[... 407 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/behaviour_eeg.txt",
 "offset": 1060
}
```

```
1060	--- out: O2a samples     O5a
1061	  pearson  mean R -0.0200 (95% CI -0.052 to +0.012), t(22) = -1.28, p = 0.213; on Fisher z p = 0.214
1062	  spearman mean R -0.0055 (95% CI -0.040 to +0.029), t(22) = -0.33, p = 0.742; on Fisher z p = 0.748
1063	O2a samples     O5b
1064	  pearson  mean R -0.0191 (95% CI -0.051 to +0.013), t(22) = -1.23, p = 0.230; on Fisher z p = 0.232
1065	  spearman mean R -0.0035 (95% CI -0.038 to +0.031), t(22) = -0.21, p = 0.834; on Fisher z p = 0.840
1066	O2a mean        O5a
1067	  pearson  mean R -0.0196 (95% CI -0.060 to +0.021), t(22) = -1.00, p = 0.329; on Fisher z p = 0.327
1068	
1069	--- out:   spearman mean R -0.0042 (95% CI -0.040 to +0.032), t(22) = -0.24, p = 0.810; on Fisher z p = 0.811
1070	O2a mean        O5b
1071	  pearson  mean R -0.0214 (95% CI -0.063 to +0.020), t(22) = -1.07, p = 0.297; on Fisher z p = 0.296
1072	
1073	--- out:   spearman mean R -0.0078 (95% CI -0.046 to +0.030), t(22) = -0.43, p = 0.672; on Fisher z p = 0.672
1074	O2a mean, ridge O5a
1075	  pearson  mean R -0.0095 (95% CI -0.053 to +0.034), t(22) = -0.45, p = 0.655; on Fisher z p = 0.650
1076	  spearman mean R +0.0070 (95% CI -0.030 to +0.044), t(22) = 0.39, p = 0.697; on Fisher z p = 0.695
1077	O2a mean, ridge O5b
1078	  pearson  mean R -0.0113 (95% CI -0.056 to +0.033), t(22) = -0.53, p = 0.602; on Fisher z p = 0.597
1079	  spearman mean R +0.0034 (95% CI -0.035 to +0.042), t(22) = 0.18, p = 0.857; on Fisher z p = 0.857
[... 377 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fmri.txt",
 "limit": 480
}
```

```
1	
2	##### [0] markdown id=c000 tags=None
3	# Confidence in perceptual decisions: fMRI
4	
5	Gherman S, Philiastides MG (2018) Human VMPFC encodes early signatures of confidence in perceptual decisions. *eLife* 7:e38293, [doi:10.7554/elife.38293](https://doi.org/10.7554/elife.38293), tested on [OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0 (doi:10.18112/openneuro.ds002739.v1.0.0). This is the second of two notebooks. `behaviour_eeg.ipynb` holds the behaviour, the EEG and the race model, and the checks of the EEG files.
6	
7	Version. The paper names OpenNeuro ds001512, which the archive no longer lists. ds002739 is the same dataset uploaded again, and 1.0.0 is its only snapshot. Files are streamed from the addresses pinned to that snapshot.
8	
9	Text. The claims were written from the PubMed Central full text and supplementary file 1. Codes such as M6 (a method) and O10 (a detail the paper leaves open, with its readings) refer to the opening comment of `claims/gherman-2018.yaml`, which cites the passages.
10	
11	Outside inputs. The MNI152 template and the Harvard-Oxford atlas of FSL, from TemplateFlow. The authors' Dryad deposit (doi:10.5061/dryad.3dn0045, open copy at Zenodo 4976944) holds their amplitudes and group maps. These are used for variants and for comparison, never for an outcome.
12	
13	| Claims in this notebook | Status |
14	|---|---|
15	| fig4a-ratings-positive-decision, ratings-negative-decision, fig4b-ratings-negative-rating-phase, ratings-positive-rating-phase | tested |
16	| fig5-vmpfc, fig5-precentral, vmpfc-not-in-ratings, fig5s1-pcc-without-ratings, rating-phase-no-vmpfc, fig5s2-rating-phase-clusters | tested |
17	| fig5s3-regressor-correlation, regressor-vif | tested |
18	| fig5s4-separate-phase-glms, fig5s5-out-of-sample-regressor, response-regressor-control, fig6-ppi | tested |
19	
20	No claim is blocked. The group maps have 23 subjects, because the dataset has no EEG of subject 1 and every model but
[... 460 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fmri.txt",
 "offset": 480
}
```

```
480	
481	positive clusters, adopted reading: [] ; negative: [(256, [48, -12, 48], 3.33)]
482	deposited map: cluster of 745 voxels, peak [-8, 40, -14] (Z 3.36), 0 mm from the paper's; voxels in subcallosal cortex 158, in accumbens 3
483	authors' windows, shifted y, cba: cluster of 1248 voxels, peak [-4, 34, -16] (Z 3.68), 7 mm from the paper's; voxels in subcallosal cortex 319, in accumbens 0
484	deposited y, shifted, 24 subj., cba: cluster of 3299 voxels, peak [-6, 34, -18] (Z 4.04), 7 mm from the paper's; voxels in subcallosal cortex 416, in accumbens 0
485	
486	--- out: deposited y, 24 subjects, aaa: cluster of 384 voxels, peak [-20, 22, -16] (Z 3.33), 22 mm from the paper's; voxels in subcallosal cortex 43, in accumbens 2
487	
488	
489	##### [20] code id=c020 tags=['claim:fig5-precentral']
490	peaks_table("precentral", 1, YROWS)
491	--- out:                                 map found which  clusters  largest Z near peaks
492	                        adopted cba   0/1     .         0        0          0.9
493	                                aaa   0/1     .         0        0          0.5
494	                                aab   0/1     .         0        0          0.6
495	                                aba   0/1     .         0        0          0.5
496	                                abb   0/1     .         0        0          0.6
497	                                baa   0/1     .         0        0          0.4
498	                                bab   0/1     .         0        0          0.4
499	                                bba   0/1     .         0        0          0.4
[... 559 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; sed -n 1,235p claims/gherman-2018.yaml
```

```
Thu Dec 31 17:30:09 UTC 2026
# Claims for "Human VMPFC encodes early signatures of confidence in perceptual decisions" (eLife,
# 2018), doi:10.7554/elife.38293 (gherman-2018), whose data are in OPENNEURO:ds002739.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (Reader).
#
# TEXT READ. The full text served by PubMed Central (PMC6199131, JATS flattened, in
# paper/10.7554-elife.38293.txt): main text, Methods, all legends including the figure supplements.
# Supplementary file 1 (paper/10.7554-elife.38293.supp-elife-38293-supp1.docx), which holds
# Supplementary Tables 1 and 2 (captioned Supplementary file 1A and 1B). No PDF was supplied, so no
# figure was seen.
#
# CODE READ ("the code" below). The paper's Dryad deposit, doi:10.5061/dryad.3dn0045, version 1,
# data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). Dryad refused the download, so the open
# copy at Zenodo record 4976944, with the same DOI and md5, was used. Only the Matlab files were
# opened: plot_code_Sep2018.m, which draws the figures from stored values, and shadedErrorBar.m, a
# plotting helper. They hold no preprocessing, decoder, model fit, GLM or statistical test, so they
# settle only the details cited to them below. The same zip holds DATA.mat (per subject: accuracy,
# ratings, RT, confidence group, y_CONF, out-of-sample y_CONF, alpha power, Az, peak Az time,
# P_repeat, model output, convolved regressors) and ten group maps (.nii). These were listed by name
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "100 ms|on average|missed|no response|invalid|demean|parametric|orthogonal|strongest correlation|peak" *.txt | cut -c1-900
```

```
23:Here we aimed to derive a more faithful representation of these early confidence signals using EEG, and exploit the trial-by-trial variability in these signals to build parametric EEG-informed fMRI predictors, thus providing a starting point to a more comprehensive spatiotemporal account of decision confidence. We hypothesised that using an electrophysiologically-derived (i.e., endogenous) representation of confidence to detect associated fMRI responses would provide not only a more temporally precise, but also a more accurate spatial representation of confidence around the time of decision.
31:Subjects (N = 24) performed a speeded perceptual discrimination task whereby they were asked to judge the motion direction of random dot kinematograms (left vs. right), and rate their confidence in each choice on a 9-point scale ( Figure 1A ). Stimulus difficulty (i.e., motion coherence) was held constant across all trials, at individually determined psychophysical thresholds. We found that on average, subjects indicated their direction decision 994 ms (SD = 172 ms) after stimulus onset and performed correctly on 75% (SD = 5.2%) of the trials. In providing behavioural confidence reports, subjects tended to employ the entire rating scale, showing that subjective confidence varied from trial-to-trial despite perceptual evidence remaining constant throughout the task ( Figure 1B ).
41:Next, we asked whether the observed variability in subjects’ confidence reports could be explained by sustained fluctuations in attention (i.e., spanning multiple trials). We reasoned that decreases in attention may be reflected as serial correlations in confidence ratings across trials. To test this possibility, we performed a serial autocorrelation regression analysis on a single subject basis, which predicted confidence ratings on the current trial from ratings given on the immediately preceding five trials. On average, this model accounted for only a minimal fraction of the variance in confi
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/README.md | head -60; for f in $(ls questions/*.yaml | head -400); do if grep -q "verifier" $f; then echo $f; fi; done | head; sed -n 1,40p questions/adams-2017.yaml; python3 tools/entry.py --help; grep -n "verifications" -A60 schemas/*attempt* | head -150; grep -ln "round: 1" attempts/*.yaml | head
```

```
cat: questions/README.md: No such file or directory
ls: cannot access 'questions/*.yaml': No such file or directory
sed: can't read questions/adams-2017.yaml: No such file or directory
python3: can't open file 'paper/tools/entry.py': [Errno 2] No such file or directory
grep: schemas/*attempt*: No such file or directory
grep: attempts/*.yaml: No such file or directory
```

**Agent calls Bash**

```bash
cd  grep -n -o -i -E ".{400}(287 ms|across-subject mean 271).{400}" paper/*.txt | cut -c1-1200; cat questions/README.md | head -80; grep -l -i verifier questions/*.yaml | head -4; cat $(grep -l -i verifier questions/*.yaml | head -1) | head -50; ls schemas tools; grep -l "round: 1" attempts/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk '/^- id: fig2a-peak-time/,/^- id: fig2s1/' claims/gherman-2018.yaml; for c in component-stimulus-duration fig2f-alpha-no-effect fig4a-ratings-positive-decision vmpfc-not-in-ratings fig5s3-regressor-correlation regressor-vif fig5s4-separate-phase-glms fig6-ppi ratings-negative-decision; do awk -v c="- id: $c" '$0==c{p=1;print;next} /^- id:/{p=0} p' claims/gherman-2018.yaml; done
```

```
- id: fig2a-peak-time
  statement: Discrimination of High from Low confidence in the stimulus-locked EEG peaks on average
    708 ms after stimulus onset (SD 162 ms), before the response.
  source: Figure 2A; Results, EEG-derived measure of confidence, paragraph 4; Methods, Simultaneous
    EEG-fMRI analysis, paragraph 1
  quote: We found that discrimination performance (Az) between the two confidence trial groups peaked,
    on average, 708 ms after stimulus onset (SD = 162 ms
  expected:
    quantity: mean over subjects of the time of peak pre-response Az (window centre)
    value: 708
    tolerance: 70.8
    unit: ms
  criterion: M2, M3 and M4, with the readings of O2 to O6. The window centre is the time, as the
    code's header says. Reproduced when the mean peak time is within tolerance and, at the peak, the
    subjects' Az exceeds 0.5 on average. The number of subjects whose peak Az passes the paper's
    label-shuffling threshold (500 shuffles, p < 0.01; Methods, Single-trial EEG analysis,
    paragraph 3), the SD, and the mean distance from the mean RT (271 or 287 ms in the paper) are
    reported.
- id: fig2a-topography
  statement: The scalp map of the confidence component is diffuse and includes several centroparietal
[... 223 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,glob
for f in glob.glob('schemas/*.json'):
    d=json.load(open(f)); s=json.dumps(d)
    if 'verifications' in s:
        def walk(x,p=''):
            if isinstance(x,dict):
                for k,v in x.items():
                    if k in('verifications','verification'): print(f,p,k,json.dumps(v,indent=1)[:6000])
                    walk(v,p+'/'+k)
        walk(d)
E
f=$(grep -l "verifications:" attempts/*.yaml | head -1); echo $f; grep -n "verifications:" -A60 $f
```

```
schemas/attempt.schema.json /properties verifications {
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
  "properties": {
   "date": {
    "type": "string",
    "format": "date"
   },
   "kind": {
    "enum": [
     "agent",
     "person",
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; V=executed/gherman-2018/.venv/bin/python; $V -V; $V -c "import ants,nibabel,scipy;print(ants.__version__)"; cat > $TMPDIR/w/cache.py <<'E'
import sys,os,time,pickle
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, confeeg as E
T=os.environ['TMPDIR']+'/w/'
t=time.time()
files=E.snapshot_files(); ev=E.load_events(files); tr=E.trials(ev)
pickle.dump((files,ev,tr,E.electrodes(files),E.deposited_subjects(E.deposit())),open(T+'meta.pkl','wb'))
print(time.time()-t)
from multiprocessing import get_context
def one(s):
    t=time.time()
    x,q,ch,info=E.subject_epochs(files,tr,s,E.EEG_FILED_AS.get(s))
    np.savez(T+f'ep{s}.npz',x=E.baseline(x)[:,:,400:],qa=E.baseline(q,x)[:,:,400:],qb=E.baseline(q)[:,:,400:],ch=ch)
    return s,time.time()-t
with get_context('fork').Pool(4) as p:
    for r in p.imap_unordered(one,[int(a) for a in sys.argv[1:]]): print(r,flush=True)
E
time $V $TMPDIR/w/cache.py 3 12 18 4
```

```
Thu Dec 31 17:30:25 UTC 2026
Python 3.13.18
0.6.3
16.828211545944214
(4, 25.975224494934082)
(18, 26.299827814102173)
(3, 26.36387062072754)
(12, 27.892927646636963)

real	0m45.719s
user	1m3.343s
sys	0m26.631s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch1.py <<'E'
p='entries/gherman-2018/confeeg.py'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep('''    Not converged: the weights still grow after `iters` steps, or the Hessian is singular (separable trials).
''','''    Not converged: the weights still grow after `iters` steps, the Hessian is singular, or the trials are separable. In
    separable trials no finite solution exists: the likelihood climbs for ever while the weights grow. The fit is then
    stopped when the mean loss per example is below 1e-3 (a standard choice), so that every such fit has a like scale.
''')
rep('''        w, z, c = w + step, z1, c1
        if np.abs''','''        w, z, c = w + step, z1, c1
        if c <= SEPARABLE * len(y):
            break
        if np.abs''')
rep('''            ok = c > 1e-3 * len(y)
''','''            ok = True
''')
rep('''def _irls(X, y''','''SEPARABLE = 1e-3                              # mean loss at which trials count as separated


def _irls(X, y''')
rep('''    Leave-one-trial-out weights: Newton steps from the full fit with the trial's samples taken out, `steps` of them;
    the first uses the exact gradient and Hessian without that trial. `loo_exact` checks this against refitting.
''','''    Leave-one-trial-out weights. average True: every fold is refitted until it converges (`loo_refit`), since with about
    as many weights as trials the folds can lie far from the full fit. average False, with 60 times as many examples:
    Newton steps from the full fit with the trial's samples taken out, `steps` of them; the first uses the exact gradient
    and Hessian without that trial. The notebook compares these with refitting (`loo_exact`).
''')
rep('''    pen = np.full(c + 1, lam)
    pen[-1] = 0
    Y = lab''','''    if average:
        return w, loo_refit(X, y, lam)[0], ok
    pen = np.full(c + 1, lam)
    pen[-1] = 0
    Y = lab''')
rep('''def loo_exact(''','''def loo_refit(X, y, lam=0.0, iters=60, tol=1e-6):
    """Leave-one-out weights by refitting every fold from the start: `_irls`, with the same damping and stopping rules,
    done for all folds at once. X: trials x (channels + 1). Returns weights (folds x channels + 1) and, per fold, whether
    it converged (False: its training trials are separable)."""
    n, c = X.shape
    a, b = np.triu_indices(c)
    XX = X[:, a] * X[:, b]
    sgn, pen = 2 * y - 1, np.full(c, lam)
    pen[-1] = 0
    keep = 1.0 - np.eye(n)                                                  # fold f leaves trial f out
    W, ok, go, C = np.zeros((n, c)), np.zeros(n, bool), np.arange(n), np.full(n, (n - 1) * np.log(2))
    cost = lambda W, f: (np.logaddexp(0, -sgn * (W @ X.T)) * keep[f]).sum(1) + 0.5 * (pen * W * W).sum(1)
    for _ in range(iters):
        P = 1 / (1 + np.exp(-np.clip(W[go] @ X.T, -500, 500)))
        h = (P * (1 - P) * keep[go]) @ XX
        H = np.empty((len(go), c, c))
        H[:, a, b] = h
        H[:, b, a] = h
        H[:, np.arange(c), np.arange(c)] += pen + 1e-12
        step = np.linalg.solve(H, (((y - P) * keep[go]) @ X - pen * W[go])[..., None])[..., 0]
        todo = np.arange(len(go))
        c1 = np.empty(len(go))
        for _ in range(30):                                                  # halve the steps that raise the loss
            c1[todo] = cost(W[go[todo]] + step[todo], go[todo])
            todo = todo[c1[todo] > C[go[todo]] + 1e-9]
            if len(todo) == 0:
                break
            step[todo] /= 2
        W[go], C[go] = W[go] + step, c1
        apart = c1 <= SEPARABLE * (n - 1)
        done = ~apart & (np.abs(step).max(1) < tol * np.maximum(1, np.abs(W[go]).max(1)))
        ok[go[done]] = True
        go = go[~(apart | done)]
        if len(go) == 0:
            break
    return W, ok


def loo_exact(''')
open(p,'w').write(s)
E
python3 $TMPDIR/w/patch1.py
cat > $TMPDIR/w/t1.py <<'E'
import sys,os,time,pickle
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, confeeg as E
T=os.environ['TMPDIR']+'/w/'
files,ev,tr,names,dep=pickle.load(open(T+'meta.pkl','rb'))
s=int(sys.argv[1]); d=np.load(T+f'ep{s}.npz'); x=d['x']; P=200
g=E.confidence_groups(tr[tr.subject==s].rating.values); hl=g!=2; lab=g[hl]==3
win=lambda c:x[hl][:,:,P+c-30:P+c+30]
for name in ("mean","mean, ridge","samples"):
    how=E.DECODERS[name]
    for c in (100,500,900):
        t=time.time(); w,L,ok=E.fit_window(win(c),lab,**how); dt=time.time()-t
        m=win(c).mean(2); y=E._out(L,m); az=E.auc(y,lab)
        msg=''
        if name=='mean' and c==500:
            t=time.time(); ye=E.loo_exact(win(c),lab,average=True); msg=f'exact az {E.auc(ye,lab):.4f} maxdiff {np.abs(y-ye).max():.2g} t {time.time()-t:.1f}'
        if name=='samples' and c==500:
            t=time.time(); ye=E.loo_exact(win(c),lab); msg=f'exact az {E.auc(ye,lab):.5f} maxdiff {np.abs(y-ye).max():.2g} t {time.time()-t:.1f}'
        print(s,name,c,'n',len(lab),'ch',x.shape[1],f'az {az:.4f} full {E.auc(m@w[:-1],lab):.3f} ok {ok} scale {y.std():.3g} t {dt:.2f}',msg,flush=True)
E
V=executed/gherman-2018/.venv/bin/python; for s in 3 12 18 4; do timeout 100 $V $TMPDIR/w/t1.py $s & done; wait
```

```
3 mean 100 n 251 ch 64 az 0.4821 full 0.817 ok True scale 1.96 t 0.41 
12 mean 100 n 240 ch 63 az 0.4663 full 0.831 ok True scale 2.13 t 0.42 
4 mean 100 n 232 ch 63 az 0.4729 full 0.859 ok True scale 2.71 t 0.46 
18 mean 100 n 220 ch 64 az 0.5396 full 0.886 ok True scale 3.83 t 0.49 
3 mean 500 n 251 ch 64 az 0.4789 full 0.819 ok True scale 1.8 t 0.32 exact az 0.4789 maxdiff 2e-05 t 0.9
12 mean 500 n 240 ch 63 az 0.5184 full 0.845 ok True scale 2.39 t 0.40 exact az 0.5184 maxdiff 0.00013 t 0.9
18 mean 500 n 220 ch 64 az 0.5020 full 0.883 ok True scale 3.7 t 0.43 exact az 0.5020 maxdiff 9.2e-05 t 0.8
4 mean 500 n 232 ch 63 az 0.5024 full 0.877 ok True scale 4.01 t 0.44 exact az 0.5024 maxdiff 9.5e-05 t 0.9
3 mean 900 n 251 ch 64 az 0.4522 full 0.798 ok True scale 1.83 t 0.34 
18 mean 900 n 220 ch 64 az 0.4874 full 0.865 ok True scale 3 t 0.41 
4 mean 900 n 232 ch 63 az 0.4896 full 0.870 ok True scale 3.16 t 0.44 
12 mean 900 n 240 ch 63 az 0.7192 full 0.958 ok True scale 7.7 t 0.58 
3 mean, ridge 100 n 251 ch 64 az 0.4821 full 0.817 ok True scale 1.96 t 0.36 
18 mean, ridge 100 n 220 ch 64 az 0.5396 full 0.886 ok True scale 3.83 t 0.45 
3 mean, ridge 500 n 251 ch 64 az 0.4789 full 0.819 ok True scale 1.8 t 0.31 
12 mean, ridge 100 n 240 ch 63 az 0.4663 full 0.831 ok True scale 2.13 t 0.42 
4 mean, ridge 100 n 232 ch 63 az 0.4729 full 0.859 ok True scale 2.71 t 0.45 
3 mean, ridge 900 n 251 ch 64 az 0.4522 full 0.798 ok True scale 1.83 t 0.35 
18 mean, ridge 500 n 220 ch 64 az 0.5020 full 0.883 ok True scale 3.7 t 0.43 
12 mean, ridge 500 n 240 ch 63 az 0.5184 full 0.845 ok True scale 2.39 t 0.40 
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t2.py <<'E'
import sys,os,time,pickle
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, confeeg as E
T=os.environ['TMPDIR']+'/w/'
files,ev,tr,names,dep=pickle.load(open(T+'meta.pkl','rb'))
s=int(sys.argv[1]); d=np.load(T+f'ep{s}.npz'); x=d['x']; P=200
g=E.confidence_groups(tr[tr.subject==s].rating.values); hl=g!=2; lab=g[hl]==3
xh=x[hl]
for c in (500,300):
    w=xh[:,:,P+c-30:P+c+30]; m=w.mean(2)
    ye=E.loo_exact(w,lab)
    # tighter exact check: objective gradient by loo_exact is converged by tol
    o=[]
    for st in (1,2,4,6,10,20):
        t=time.time(); y=E._out(E.fit_window(w,lab,steps=st)[1],m); o.append((st,round(E.auc(y,lab),4),float(np.abs(y-ye).max().round(4)),float(np.median(np.abs(y-ye)).round(5)),round(time.time()-t,2)))
    print(s,c,'exact',round(E.auc(ye,lab),4),o,flush=True)
E
V=executed/gherman-2018/.venv/bin/python; for s in 3 12 18 4; do timeout 170 $V $TMPDIR/w/t2.py $s & done; wait; date -u
```

```
18 500 exact 0.5373 [(1, np.float64(0.5554), 1.3666, 0.13593, 0.13), (2, np.float64(0.5516), 1.3705, 0.1346, 0.23), (4, np.float64(0.5503), 1.3698, 0.13289, 0.39), (6, np.float64(0.5502), 1.3698, 0.13289, 0.57), (10, np.float64(0.5501), 1.3698, 0.13289, 0.9), (20, np.float64(0.5501), 1.3698, 0.13289, 1.74)]
4 500 exact 0.5237 [(1, np.float64(0.522), 1.0447, 0.10857, 0.15), (2, np.float64(0.5196), 1.0789, 0.10925, 0.24), (4, np.float64(0.5179), 1.09, 0.10877, 0.4), (6, np.float64(0.5178), 1.0904, 0.10893, 0.61), (10, np.float64(0.5178), 1.0904, 0.10894, 0.97), (20, np.float64(0.5178), 1.0904, 0.10894, 1.87)]
12 500 exact 0.4976 [(1, np.float64(0.5206), 1.378, 0.16725, 0.14), (2, np.float64(0.5204), 1.3921, 0.1683, 0.24), (4, np.float64(0.5201), 1.3938, 0.1679, 0.43), (6, np.float64(0.5201), 1.3938, 0.1679, 0.62), (10, np.float64(0.5201), 1.3938, 0.1679, 0.99), (20, np.float64(0.5201), 1.3938, 0.1679, 1.94)]
3 500 exact 0.5 [(1, np.float64(0.4982), 0.9558, 0.11727, 0.18), (2, np.float64(0.4974), 0.9849, 0.11822, 0.3), (4, np.float64(0.4971), 0.9891, 0.11881, 0.51), (6, np.float64(0.4971), 0.9892, 0.11882, 0.73), (10, np.float64(0.4971), 0.9892, 0.11882, 1.39), (20, np.float64(0.4971), 0.9892, 0.11882, 2.43)]
18 300 exact 0.527 [(1, np.float64(0.5265), 1.5688, 0.08662, 0.12), (2, np.float64(0.5241), 1.5175, 0.08548, 0.21), (4, np.float64(0.5222), 1.5425, 0.08646, 0.4), (6, np.float64(0.5221), 1.5457, 0.08646, 0.58), (10, np.float64(0.5221), 1.5467, 0.08646, 0.92), (20, np.float64(0.5221), 1.5467, 0.08646, 1.74)]
4 300 exact 0.4499 [(1, np.float64(0.456), 0.713, 0.08726, 0.14), (2, np.float64(0.4554), 0.7119, 0.08147, 0.23), (4, np.float64(0.4534), 0.7121, 0.08145, 0.42), (6, np.float64(0.4534), 0.7121, 0.08145, 0.6), (10, np.float64(0.4534), 0.7121, 0.08145, 0.96), (20, np.float64(0.4534), 0.7121, 0.08145, 1.86)]
12 300 exact 0.5346 [(1, np.float64(0.5464), 1.0776, 0.0852, 0.08), (2, np.float64(0.5459), 0.9971, 0.0868, 0.14), (4, np.float64(0.5451), 1.0094, 0.08514, 0.
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t3.py <<'E'
import sys,os,time,pickle
os.environ["OPENBLAS_NUM_THREADS"]="4"
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, confeeg as E
T=os.environ['TMPDIR']+'/w/'
files,ev,tr,names,dep=pickle.load(open(T+'meta.pkl','rb'))
s=3; d=np.load(T+f'ep{s}.npz'); x=d['x']
g=E.confidence_groups(tr[tr.subject==s].rating.values); hl=g!=2; lab=g[hl]==3
w=x[hl][:,:,200+470:200+530]; n=len(w)
S=np.concatenate([w,np.ones((n,1,60))],1).transpose(0,2,1).astype(float)
wf,L,ok=E.fit_window(w,lab,steps=20)
def grad(W,k):
    X=S[k].reshape(-1,S.shape[2]); y=np.repeat(lab[k].astype(float),60); p=1/(1+np.exp(-X@W)); return np.abs(X.T@(y-p)).max(), np.logaddexp(0,-(2*y-1)*(X@W)).sum()
for i in range(5):
    k=np.arange(n)!=i
    we,_,_,oke=E._irls(S[k].reshape(-1,S.shape[2]),np.repeat(lab[k].astype(float),60))
    m=S[i].mean(0)
    print(i,'chord',grad(L[i],k),m@L[i],'| exact',grad(we,k),m@we,oke,'| full',m@wf, 'maxdiff w',np.abs(we-L[i]).max())
E
V=executed/gherman-2018/.venv/bin/python; timeout 100 $V $TMPDIR/w/t3.py; grep -n "def loo_exact" -A14 entries/gherman-2018/confeeg.py
```

```
0 chord (np.float64(3.383938986800672e-06), np.float64(8193.123004794448)) -0.7177744799100196 | exact (np.float64(9.193240274818493e-06), np.float64(8193.123004781304)) -0.7177744509601058 True | full -0.07521786917334339 maxdiff w 0.04190371936419979
1 chord (np.float64(1.027045942780802e-05), np.float64(8178.708335264076)) -1.0633983688569895 | exact (np.float64(9.37489018948412e-06), np.float64(8178.708335257878)) -1.063398605822315 True | full -0.5901807482410959 maxdiff w 0.15300002808362478
2 chord (np.float64(8.680898820223604e-06), np.float64(8198.868436393568)) -0.4012912610443291 | exact (np.float64(2.500409257599756e-05), np.float64(8198.868436354687)) -0.40129129094729343 True | full -0.10665671112349173 maxdiff w 0.0081221433065366
3 chord (np.float64(1.3600703987037832e-05), np.float64(8224.862210177034)) -0.6085385186786973 | exact (np.float64(8.030332860009537e-06), np.float64(8224.862210091414)) -0.6085385116828699 True | full -0.8126301002163245 maxdiff w 0.004519052061368711
4 chord (np.float64(5.186442678883907e-06), np.float64(8188.971433024526)) -0.7150595915837188 | exact (np.float64(1.4114636571527228e-05), np.float64(8188.971433003006)) -0.7150598307615477 True | full -0.4131292577773138 maxdiff w 0.6304598280403297
383:def loo_exact(x, lab, average=False, lam=0.0):
384-    """Leave-one-trial-out y by refitting each fold from the start (the check of fit_window)."""
385-    n = len(x)
386-    if average:
387-        x = x.mean(2, keepdims=True)
388-    S = np.concatenate([x, np.ones((n, 1, x.shape[2]))], 1).transpose(0, 2, 1).astype(float)
389-    out = np.empty(n)
390-    for i in range(n):
391-        k = np.arange(n) != i
392-        w = _irls(S[k].reshape(-1, S.shape[2]), np.repeat(lab[k].astype(float), S.shape[1]), lam)[0]
393-        out[i] = S[i].mean(0) @ w
394-    return out
395-
396-
397-DECODERS = {"samples": dict(average=False), "mean": dict(average=True), "mean, ridge": dict(average=True, ridge=True)}
```

**Agent calls Bash**

```bash
cat >> $TMPDIR/w/t3.py <<'E'
print('max |w|',np.abs(wf[:-1]).max(),'mean w/|w|',wf[:-1].mean()/np.abs(wf[:-1]).mean())
sv=np.linalg.svd(S[:,:,:-1].reshape(-1,64),compute_uv=False); print('singular values, first and last 3',sv[:2],sv[-3:])
print('sum over channels: rms',np.sqrt((w.astype(float).sum(1)**2).mean()),'channel rms',w.std())
m32=w.mean(2); m64=w.astype(float).mean(2)
for nm,m in(('f32',m32),('f64',m64)):
    y=E._out(L,m); print(nm,'az',E.auc(y,lab))
print('max diff y',np.abs(E._out(L,m32)-E._out(L,m64)).max(), 'exact6 az', E.auc(E.loo_exact(w,lab),lab))
E
V=executed/gherman-2018/.venv/bin/python; timeout 100 $V $TMPDIR/w/t3.py | tail -7
```

```
4 chord (np.float64(5.186442678883907e-06), np.float64(8188.971433024526)) -0.7150595915837188 | exact (np.float64(1.4114636571527228e-05), np.float64(8188.971433003006)) -0.7150598307615477 True | full -0.4131292577773138 maxdiff w 0.6304598280403297
max |w| 72955.41235833593 mean w/|w| -0.42668851536484154
singular values, first and last 3 [14373.99505784  6166.950779  ] [1.76460445e-04 1.40000576e-04 9.39742623e-05]
sum over channels: rms 129.3598632234736 channel rms 16.84299
f32 az 0.4970562260818369
f64 az 0.5
max diff y 0.9892296735197306 exact6 az 0.5
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t4.py <<'E'
import sys,os,pickle
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, confeeg as E
T=os.environ['TMPDIR']+'/w/'
s=int(sys.argv[1]); x=np.load(T+f'ep{s}.npz')['x'].astype(float)
C=np.einsum('nct,ndt->cd',x,x,optimize=True); sv=np.sqrt(np.maximum(np.linalg.eigvalsh(C),0))[::-1]
print(s,x.shape,'sv ratio last 8',np.array2string(sv[-8:]/sv[0],precision=2))
for h in (x[:150],x[-150:]):
    Q=np.linalg.svd(h[:,:,::5].transpose(0,2,1).reshape(-1,x.shape[1]),compute_uv=False); print('   half', np.array2string(Q[-6:]/Q[0],precision=2))
E
V=executed/gherman-2018/.venv/bin/python; for s in 3 12 18 4; do timeout 100 $V $TMPDIR/w/t4.py $s & done; wait; date -u
```

```
12 (309, 63, 1300) sv ratio last 8 [8.77e-03 8.51e-03 7.81e-03 7.66e-03 7.36e-03 1.05e-08 5.29e-09 0.00e+00]
   half [7.42e-03 7.14e-03 6.92e-03 1.36e-08 8.77e-09 8.05e-09]
   half [7.93e-03 7.58e-03 7.29e-03 1.06e-08 8.96e-09 8.13e-09]
4 (318, 63, 1300) sv ratio last 8 [6.91e-03 6.75e-03 6.56e-03 6.41e-03 5.86e-03 7.29e-09 6.53e-09 0.00e+00]
   half [6.22e-03 6.04e-03 5.42e-03 8.49e-09 8.13e-09 5.49e-09]
   half [6.26e-03 6.03e-03 5.37e-03 8.86e-09 7.79e-09 5.04e-09]
18 (291, 64, 1300) sv ratio last 8 [2.56e-02 2.50e-02 2.23e-02 2.15e-02 2.00e-02 8.97e-09 5.63e-09 4.81e-09]
   half [2.56e-02 2.43e-02 2.40e-02 1.25e-08 1.04e-08 7.90e-09]
   half [1.84e-02 1.77e-02 1.60e-02 1.04e-08 9.48e-09 6.91e-09]
3 (312, 64, 1300) sv ratio last 8 [7.72e-03 7.57e-03 7.10e-03 6.82e-03 6.46e-03 1.09e-08 9.36e-09 0.00e+00]
   half [7.09e-03 6.92e-03 6.49e-03 1.26e-08 9.36e-09 6.30e-09]
   half [6.77e-03 6.32e-03 6.14e-03 1.14e-08 8.77e-09 6.35e-09]
Thu Dec 31 17:34:28 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch2.py <<'E'
p='entries/gherman-2018/confeeg.py'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep('''        return w, loo_refit(X, y, lam)[0], ok
''','''        return w, loo_refit(X, y, lam, w if ok else None)[0], ok
''')
rep('''def loo_refit(X, y, lam=0.0, iters=60, tol=1e-6):
    """Leave-one-out weights by refitting every fold from the start: `_irls`, with the same damping and stopping rules,
    done for all folds at once. X: trials x (channels + 1). Returns''','''def loo_refit(X, y, lam=0.0, start=None, iters=60, tol=1e-6):
    """Leave-one-out weights by refitting every fold until it converges: `_irls`, with the same damping and stopping rules,
    done for all folds at once. X: trials x (channels + 1). start: weights to begin from, when the full fit converged (the
    optimum is the same, reached sooner). Returns''')
rep('''    cost = lambda W, f: (np.log''','''    cost = lambda W, f: (np.log''')
rep('''    for _ in range(iters):
        P = 1 / (1''','''    if start is not None:
        W[:] = start
        C = cost(W, go)
    for _ in range(iters):
        P = 1 / (1''')
rep('''# ----------------------------------------------------------------------------------------------------------- decoder
''','''# ----------------------------------------------------------------------------------------------------------- decoder

def signal_space(*epochs):
    """Orthonormal basis (channels x rank) of the directions in which the EEG varies. The authors' cleaning projected
    components out of the data, so the deposited channels are linearly dependent: some directions hold nothing but the
    rounding error of single precision, eight orders below the largest. A decoder without penalty gives these weights of
    about 1e5, and its output then carries the rounding error. Taking them out leaves the regression as it is defined.
    Directions below 1e-5 of the largest singular value go; the next kept one is near 5e-3 (the notebook prints both)."""
    C = 0
    for x in epochs:
        for a in range(0, len(x), 50):
            v = x[a:a + 50].transpose(1, 0, 2).reshape(x.shape[1], -1).astype(float)
            C = C + v @ v.T
    e, V = np.linalg.eigh(C)
    sv = np.sqrt(np.maximum(e, 0) / e[-1])
    keep = sv > 1e-5
    return V[:, keep], int(keep.sum()), float(sv[~keep].max(initial=0)), float(sv[keep].min())


def project(x, V):
    return np.stack([(V.T @ e).astype("f4") for e in x])

''')
rep('''def at_window(x, groups, centre, **how):
    """Decoder at one window: y''','''def at_window(x, groups, centre, sensors, **how):
    """Decoder at one window. x: epochs in the signal space; sensors: the same at the channels. Returns y''')
rep('''    X = (w[hl] if not how.get("average") else m[hl][:, :, None])
    yt = np.einsum("nct,c->nt", X, W[:-1]) + W[-1]
''','''    yt = np.einsum("nct,c->nt", w[hl] if not how.get("average") else m[hl][:, :, None], W[:-1]) + W[-1]
    X = sensors[:, :, PRE + centre - HALF:PRE + centre + HALF][hl].astype(float)
    X = X.mean(2, keepdims=True) if how.get("average") else X
''')
rep('''    out["erp"] = x.mean(0)[:, PRE - 100:].astype("f4")
''','''    out["erp"] = x.mean(0)[:, PRE - 100:].astype("f4")
    V, *out["rank"] = signal_space(x, qa, qb)
    sensors, x, qa, qb = x, project(x, V), project(qa, V), project(qb, V)
''')
rep('u.RT.mean(), w), **how)','u.RT.mean(), w), sensors, **how)')
rep('at_window(x, groups["a"], centre, **DEC','at_window(x, groups["a"], centre, sensors, **DEC')
open(p,'w').write(s)
E
python3 $TMPDIR/w/patch2.py
cat > $TMPDIR/w/t5.py <<'E'
import sys,os,time,pickle
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, confeeg as E
T=os.environ['TMPDIR']+'/w/'
files,ev,tr,names,dep=pickle.load(open(T+'meta.pkl','rb'))
s=int(sys.argv[1]); x0=np.load(T+f'ep{s}.npz')['x']
V,*r=E.signal_space(x0); x=E.project(x0,V); print(s,r)
g=E.confidence_groups(tr[tr.subject==s].rating.values); hl=g!=2; lab=g[hl]==3
xh=x[hl]
for c in (500,900)[:1 if len(sys.argv)<3 else 2]:
    w=xh[:,:,200+c-30:200+c+30]; m=w.mean(2)
    t=time.time(); ye=E.loo_exact(w,lab); te=time.time()-t
    o=[]
    for st in (1,2,3,4,6):
        t=time.time(); y=E._out(E.fit_window(w,lab,steps=st)[1],m); o.append((st,float(E.auc(y,lab).round(4)),float(np.abs(y-ye).max().round(5)),round(time.time()-t,2)))
    print(s,c,'samples exact',round(float(E.auc(ye,lab)),4),round(te,1),o,flush=True)
    for h in ('mean','mean, ridge'):
        t=time.time(); y=E._out(E.fit_window(w,lab,**E.DECODERS[h])[1],m); t=time.time()-t; ye=E.loo_exact(w,lab,average=True)
        print(s,c,h,E.auc(y,lab),E.auc(ye,lab),np.abs(y-ye).max(),round(t,2),flush=True)
E
V=executed/gherman-2018/.venv/bin/python; for s in 3 12 18 4; do timeout 100 $V $TMPDIR/w/t5.py $s & done; wait; date -u
```

```
18 [61, 7.959843844522351e-09, 0.020027694768726987]
18 500 samples exact 0.5474 15.2 [(1, 0.5512, 0.11607, 0.09), (2, 0.5488, 0.08757, 0.18), (3, 0.5474, 0.00563, 0.27), (4, 0.5474, 0.00402, 0.35), (6, 0.5474, 0.00024, 0.49)]
18 500 mean 0.5026105116602854 0.5026105116602854 1.332951526933357e-10 0.1
4 [60, 7.0821340481351e-09, 0.005862292151851193]
4 500 samples exact 0.5288 16.0 [(1, 0.5323, 0.12443, 0.1), (2, 0.5302, 0.06273, 0.18), (3, 0.5289, 0.01901, 0.28), (4, 0.5289, 0.00698, 0.35), (6, 0.5288, 0.00089, 0.52)]
18 500 mean, ridge 0.5026105116602854 0.5026105116602854 1.332951526933357e-10 0.1
4 500 mean 0.5207692307692308 0.5207692307692308 1.5303016631662558e-09 0.1
12 [60, 8.74863784361219e-09, 0.007363721217146537]
12 500 samples exact 0.5015 17.4 [(1, 0.5036, 0.06206, 0.08), (2, 0.502, 0.0121, 0.17), (3, 0.5015, 0.00154, 0.25), (4, 0.5015, 0.00024, 0.26), (6, 0.5015, 1e-05, 0.34)]
3 [61, 9.459187180146566e-09, 0.006462520827740241]
3 500 samples exact 0.4925 17.2 [(1, 0.4932, 0.03112, 0.09), (2, 0.4926, 0.00395, 0.19), (3, 0.4925, 0.00034, 0.29), (4, 0.4925, 3e-05, 0.38), (6, 0.4925, 0.0, 0.56)]
4 500 mean, ridge 0.5207692307692308 0.5207692307692308 1.5303016631662558e-09 0.1
12 500 mean 0.5059212817833507 0.5059212817833507 6.799893981224159e-12 0.07
3 500 mean 0.4917574330291434 0.4917574330291434 2.024136414036093e-11 0.1
12 500 mean, ridge 0.5059212817833507 0.5059212817833507 6.799893981224159e-12 0.06
3 500 mean, ridge 0.4917574330291434 0.4917574330291434 2.024136414036093e-11 0.06
Thu Dec 31 17:35:13 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch3.py <<'E'
import re
p='entries/gherman-2018/confeeg.py'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep('def fit_window(x, lab, loo=True, average=False, ridge=False, steps=2):','def fit_window(x, lab, average=False, ridge=False, steps=3):')
a=s.index('    lam = 0.0\n    w, H, p, ok = _irls(X, y)\n    if ridge'); b=s.index('    pen = np.full(c + 1, lam)\n    pen[-1] = 0\n    Y = lab')
s=s[:a]+'''    if average:
        base = X[:, :-1].var(0).mean() * len(X)
        for lam in [0.0] + [base * 10.0 ** k for k in range(-8, 3)] * ridge:
            w, _, _, ok = _irls(X, y, lam)
            W, good = loo_refit(X, y, lam, w if ok else None)
            ok = ok and bool(good.all())
            if ok:
                break
        return w, W, ok
    lam = 0.0
    w, H, p, ok = _irls(X, y)
'''+s[b:]
rep('''the smallest penalty of 0, 1e-4, 1e-3, ...
    (times the mean channel variance times the number of examples) with which the fit converges.
''','''the smallest penalty of 0, 1e-8, 1e-7, ...
    (times the mean channel variance times the number of examples) with which the fit and every fold converge.
''')
rep('''    Returns weights (channels, constant), LOO weights (trials x same), converged.
''','''    Returns weights (channels, constant), LOO weights (trials x same), converged (the fit and, if refitted, every fold).
''')
a=s.index('def loo_exact('); b=s.index('DECODERS = {')
s=s[:a]+'''def loo_exact(x, lab):
    """The check of fit_window: leave-one-trial-out y of the sample-wise decoder, each fold refitted with all its samples
    until it converges, from the weights of the full fit (the optimum does not depend on the start)."""
    n = len(x)
    S = np.concatenate([x, np.ones((n, 1, x.shape[2]))], 1).transpose(0, 2, 1).astype(float)
    X, y = S.reshape(-1, S.shape[2]), np.repeat(lab.astype(float), S.shape[1])
    w0, out = _irls(X, y)[0], np.empty(n)
    for i in range(n):
        k = np.ones(len(X), bool)
        k[i * S.shape[1]:(i + 1) * S.shape[1]] = False
        out[i] = S[i].mean(0) @ _irls(X[k], y[k], w=w0)[0]
    return out


'''+s[b:]
a=s.index('def az_curve('); b=s.index('def at_window(')
s=s[:a]+'''def az_curve(x, rating_groups, known=None, **how):
    """Leave-one-trial-out Az in every window, and in which windows the fit or a fold did not converge.
    x: baselined epochs in the signal space. known: the same two of the decoder without penalty, which a ridge penalty
    changes only where that one did not converge."""
    hl = rating_groups != 2
    lab, z, bad = rating_groups[hl] == 3, np.full(len(CENTRES), np.nan), np.zeros(len(CENTRES), bool)
    xh = x[hl]
    for k, c in enumerate(CENTRES):
        if known is not None and not known[1][k]:
            z[k] = known[0][k]
            continue
        w = xh[:, :, PRE + c - HALF:PRE + c + HALF]
        _, L, ok = fit_window(w, lab, **how)
        z[k], bad[k] = auc(_out(L, w.mean(2)), lab), not ok
    return z, bad


def loo_check(x, groups, centres):
    """Az and largest difference in y between fit_window and refitting every fold, at some windows."""
    hl = groups != 2
    lab, o = groups[hl] == 3, []
    for c in centres:
        w = x[hl][:, :, PRE + c - HALF:PRE + c + HALF]
        a, b = _out(fit_window(w, lab)[1], w.mean(2)), loo_exact(w, lab)
        o.append((int(c), float(auc(a, lab)), float(auc(b, lab)), float(np.abs(a - b).max()), float(b.std())))
    return o


'''+s[b:]
rep('''    """Centre of the highest-Az window (claims O5): a, the window ends 100 ms or more before the mean RT; b, its
    centre does. Windows centred before the stimulus are left out."""
    ok = (CENTRES >= 0) & (CENTRES + (HALF if reading == "a" else 0) <= mean_rt - 100)
''','''    """Centre of the highest-Az window. Claims O5: a, the window ends 100 ms or more before the subject's mean RT; b, its
    centre does. Two more, because the Figure 2 legend says "ending, on average, at least 100 ms" before the mean RTs,
    which can be a condition on the group: c, one limit for all subjects, the window ends 100 ms or more before the mean
    over subjects of the mean RT; d, no limit within the 1000 ms analysed (the average is then looked at, not imposed).
    Windows centred before the stimulus are left out."""
    limit = {"a": mean_rt - 100 - HALF, "b": mean_rt - 100, "c": GROUP_RT - 100 - HALF, "d": np.inf}[reading]
    ok = (CENTRES >= 0) & (CENTRES <= limit)
''')
rep('def peak(z,','GROUP_RT = 994                                 # mean over the 24 subjects of the mean RT, ms (claim behaviour-rt-accuracy)\n\n\ndef peak(z,')
rep('for w in "ab"]      # O2, O3 with O4, O5','for w in "abcd"]    # O2, O3 with O4, O5')
rep('MAIN and the other peak rule only','MAIN and the other peak rules only')
rep('[MAIN, ("a", "samples", "b")]','[MAIN] + [("a", "samples", w) for w in "bcd"]')
rep('''                out["az"][g, d], out["bad"][g, d] = az_curve(x, groups[g], **how)
''','''                known = (out["az"][g, "mean"], out["bad"][g, "mean"]) if d == "mean, ridge" else None
                out["az"][g, d], out["bad"][g, d] = az_curve(x, groups[g], known, **how)
''')
a=s.index('                for b, e in (("a", qa)'); b=s.index('        out["fit"][g, d, w] = at')
s=s[:a]+'''                for b, e in (("a", qa), ("b", qb)):
                    if g == "b" and same:
                        out["az_prompt"][g, d, b] = out["az_prompt"]["a", d, b]
                        continue
                    known = prompt[g, "mean", b] if d == "mean, ridge" else None
                    prompt[g, d, b] = az_curve(e, groups[g], known, **how)
                    out["az_prompt"][g, d, b] = prompt[g, d, b][0]
'''+s[b:]
rep('''    same = np.array_equal(groups["a"], groups["b"])
''','''    same, prompt = np.array_equal(groups["a"], groups["b"]), {}
''')
rep('''    if full:
        out["threshold"]''','''    if full:
        out["loo"] = loo_check(x, groups["a"], [out["fit"][MAIN]["centre"], 100, 300, 500, 700, 900])
        out["threshold"]''')
rep('m = w.mean(2), []','m = w.mean(2), []',0) if False else None
open(p,'w').write(s)
E
python3 $TMPDIR/w/patch3.py; git diff --stat; sed -n '/^def fit_window/,/^def loo_refit/p' entries/gherman-2018/confeeg.py
cat > $TMPDIR/w/run_eeg.py <<'E'
import sys,os,time,pickle,zlib
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","NUMBA_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, confeeg as E, warnings
warnings.filterwarnings("ignore",category=RuntimeWarning)
T=os.environ['TMPDIR']+'/w/'
files,ev,tr,names,dep=pickle.load(open(T+'meta.pkl','rb'))
from multiprocessing import get_context
def one(s):
    t=time.time(); r=E.subject_eeg(files,tr,s,names,ev,True,zlib.crc32(b"gherman-2018/fig2a-peak-time"),int(dep[s].PeakAZtime))
    pickle.dump(r,open(T+f'eeg{s}.pkl','wb')); return s,round(time.time()-t),r['rank'],{k:v['centre'] for k,v in r['fit'].items() if k[0]=='a'},r['loo'][:2]
if __name__=='__main__':
    ss=[int(a) for a in sys.argv[1:]] or [s for s in E.SUBJECTS if s not in E.NO_EEG]
    with get_context('fork').Pool(4) as p:
        for r in p.imap_unordered(one,ss): print(r,flush=True)
E
date -u; time executed/gherman-2018/.venv/bin/python $TMPDIR/w/run_eeg.py 3 12 18 4; date -u
```

```
entries/gherman-2018/confeeg.py | 200 ++++++++++++++++++++++++++++++----------
 1 file changed, 150 insertions(+), 50 deletions(-)
def fit_window(x, lab, average=False, ridge=False, steps=3):
    """Decoder of one window. x: trials x channels x samples (High and Low only), lab True for High.

    average False (claims O4a): every sample is a training example, a trial's y is the mean over the window.
    average True (O4b): the window is averaged first. ridge (O3b): the smallest penalty of 0, 1e-8, 1e-7, ...
    (times the mean channel variance times the number of examples) with which the fit and every fold converge.
    Leave-one-trial-out weights. average True: every fold is refitted until it converges (`loo_refit`), since with about
    as many weights as trials the folds can lie far from the full fit. average False, with 60 times as many examples:
    Newton steps from the full fit with the trial's samples taken out, `steps` of them; the first uses the exact gradient
    and Hessian without that trial. The notebook compares these with refitting (`loo_exact`).
    Returns weights (channels, constant), LOO weights (trials x same), converged (the fit and, if refitted, every fold).
    """
    n, c, t = x.shape
    if average:
        x, t = x.mean(2, keepdims=True), 1
    S = np.concatenate([x, np.ones((n, 1, t), x.dtype)], 1).transpose(0, 2, 1).astype(float)      # trials, samples, ch+1
    X, y = S.reshape(n * t, c + 1), np.repeat(lab.astype(float), t)
    if average:
[... 42 more lines not kept]
```

**Agent**

The fix matters: subject 4's peak moves from 180 ms to 550 ms, and the authors used 560. The full decode now takes about 270 s per subject, so I'm profiling it before running everyone.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t6.py <<'E'
import sys,os,time,pickle
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, confeeg as E
T=os.environ['TMPDIR']+'/w/'
files,ev,tr,names,dep=pickle.load(open(T+'meta.pkl','rb'))
s=int(sys.argv[1]); x0=np.load(T+f'ep{s}.npz')['x']; V,*r=E.signal_space(x0); x=E.project(x0,V)
g=E.confidence_groups(tr[tr.subject==s].rating.values); hl=g!=2; lab=g[hl]==3
w=x[hl][:,:,670:730]; n,c,t=w.shape
S=np.concatenate([w,np.ones((n,1,t),w.dtype)],1).transpose(0,2,1).astype(float); X=S.reshape(n*t,c+1); y=np.repeat(lab.astype(float),t)
tm=lambda f,k=5:(lambda a:[f() for _ in range(k)] and round((time.time()-a)/k*1000,1))(time.time())
W=np.random.randn(n,c+1)*.01
print('irls',tm(lambda:E._irls(X,y)),'WX64',tm(lambda:W@X.T))
Z=W@X.T; print('exp64',tm(lambda:1/(1+np.exp(-np.clip(Z,-500,500)))))
Xf,Wf=X.astype('f4'),W.astype('f4'); Zf=Z.astype('f4'); print('WX32',tm(lambda:Wf@Xf.T),'exp32',tm(lambda:1/(1+np.exp(-Zf))))
print('RX64',tm(lambda:Z@X),'RX32',tm(lambda:Zf@Xf)); V=np.random.rand(n,t)
print('Hi',tm(lambda:np.matmul((S*V[...,None]).transpose(0,2,1),S)),'solve',tm(lambda:np.linalg.solve(np.eye(c+1)[None]+np.zeros((n,1,1)),W[...,None])))
print('fit',tm(lambda:E.fit_window(w,lab)),'mean',tm(lambda:E.fit_window(w,lab,average=True)),'loo_exact',tm(lambda:E.loo_exact(w,lab),1))
E
timeout 60 executed/gherman-2018/.venv/bin/python $TMPDIR/w/t6.py 3
```

```
irls 32.3 WX64 14.1
exp64 25.3
WX32 7.8 exp32 9.2
RX64 13.3 RX32 6.8
Hi 6.1 solve 6.0
fit 184.5 mean 65.9 loo_exact 5905.5
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch4.py <<'E'
p='entries/gherman-2018/confeeg.py'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep('''        for _ in range(steps - 1):          # a chord step: exact gradient at the new weights, Hessian kept
            Q = 1 / (1 + np.exp(-np.clip(W @ X.T, -500, 500)))              # folds x samples
            R = y[None] - Q
            own = np.einsum("iit->it", R.reshape(n, n, t))
            G = R @ X - np''','''        Xf, yf = X.astype("f4"), y.astype("f4")
        for _ in range(steps - 1):          # a chord step: the gradient at the new weights (in single precision), Hessian kept
            R = yf - 1 / (1 + np.exp(-np.clip(W.astype("f4") @ Xf.T, -80, 80)))               # folds x samples
            own = np.einsum("iit->it", R.reshape(n, n, t))
            G = R @ Xf - np''')
rep('[out["fit"][MAIN]["centre"], 100, 300, 500, 700, 900]','[out["fit"][MAIN]["centre"], 100, 500, 900]')
open(p,'w').write(s)
E
python3 $TMPDIR/w/patch4.py
timeout 60 executed/gherman-2018/.venv/bin/python $TMPDIR/w/t6.py 3 | tail -1; sed -i 's/ye=E.loo_exact(w,lab,average=True)/ye=y/' $TMPDIR/w/t5.py
for s in 3 18 4; do timeout 100 executed/gherman-2018/.venv/bin/python $TMPDIR/w/t5.py $s 2>&1| grep exact & done; wait
```

```
fit 116.6 mean 65.1 loo_exact 5628.7
3 500 samples exact 0.4925 7.0 [(1, 0.4932, 0.03112, 0.06), (2, 0.4926, 0.00395, 0.1), (3, 0.4925, 0.00034, 0.13), (4, 0.4925, 3e-05, 0.17), (6, 0.4925, 0.0, 0.22)]
18 500 samples exact 0.5474 8.1 [(1, 0.5512, 0.11607, 0.05), (2, 0.5488, 0.08757, 0.08), (3, 0.5474, 0.00563, 0.1), (4, 0.5474, 0.00402, 0.13), (6, 0.5474, 0.00025, 0.18)]
4 500 samples exact 0.5288 8.5 [(1, 0.5323, 0.12443, 0.05), (2, 0.5302, 0.06272, 0.08), (3, 0.5289, 0.01901, 0.1), (4, 0.5289, 0.00697, 0.13), (6, 0.5288, 0.00089, 0.18)]
[This command modified 1 file you've previously read: entries/gherman-2018/confeeg.py. Call Read before editing.]
```

**Agent**

Single-precision gradient steps cut the fit time by about a third, and Az is unchanged. Next is the full decode for all 23 subjects, roughly 13 minutes. It's needed because every EEG number may move.

**Agent calls Bash**

```bash
date -u; time executed/gherman-2018/.venv/bin/python $TMPDIR/w/run_eeg.py | cut -c1-600; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/sum.py <<'E'
import sys,os,pickle
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, confeeg as E
from scipy import stats
T=os.environ['TMPDIR']+'/w/'
files,ev,tr,names,dep=pickle.load(open(T+'meta.pkl','rb'))
eeg={s:pickle.load(open(T+f'eeg{s}.pkl','rb')) for s in range(2,25)}
m=tr.groupby('subject').RT.mean()
for d in E.DECODERS:
    for w in 'abcd':
        f=[eeg[s]['fit']['a',d,w] for s in eeg]; c=np.array([v['centre'] for v in f]); gap=np.array([m[s] for s in eeg])-c
        print(d,w,c.mean().round(1),c.std(ddof=1).round(1),'az',np.mean([v['az'] for v in f]).round(3),'gap',gap.mean().round(),'notok',sum(not v['ok'] for v in f))
    print('  windows bad per subject',[int(eeg[s]['bad']['a',d].sum()) for s in eeg])
print({s:(eeg[s]['fit'][E.MAIN]['centre'],int(dep[s].PeakAZtime)) for s in eeg})
print('rank',{s:(len(eeg[s]['chans']),eeg[s]['rank'][0]) for s in eeg}, max(eeg[s]['rank'][1] for s in eeg),min(eeg[s]['rank'][2] for s in eeg))
for w in 'abcd': print('dep',w,np.mean([E.peak(dep[s].Az,m[s],w) for s in dep]),sum(E.peak(dep[s].Az,m[s],w)==dep[s].PeakAZtime for s in dep),'gap',np.mean([m[s]-E.peak(dep[s].Az,m[s],w) for s in dep]))
print('loo max',max(abs(a[1]-a[2]) for s in eeg for a in eeg[s]['loo']),max(a[3] for s in eeg for a in eeg[s]['loo']))
print('r_y',np.mean([np.corrcoef(eeg[s]['other']['y'],dep[s].YConf)[0,1] for s in eeg]),'r_az',np.mean([np.corrcoef(np.maximum(eeg[s]['az']['a','samples'],.5),dep[s].Az)[0,1] for s in eeg]))
print('thr pass',sum(eeg[s]['fit'][E.MAIN]['az']>eeg[s]['threshold'] for s in eeg))
E
executed/gherman-2018/.venv/bin/python $TMPDIR/w/sum.py
```

```
Thu Dec 31 17:41:39 UTC 2026
(5, 195, [61, 6.343866313383119e-09, 0.010137002756241777], {('a', 'samples', 'a'): 730, ('a', 'samples', 'b'): 730, ('a', 'samples', 'c'): 730, ('a', 'samples', 'd'): 730, ('a', 'mean', 'a'): 720, ('a', 'mean', 'b'): 720, ('a', 'mean', 'c'): 720, ('a', 'mean', 'd'): 720, ('a', 'mean, ridge', 'a'): 720, ('a', 'mean, ridge', 'b'): 720, ('a', 'mean, ridge', 'c'): 720, ('a', 'mean, ridge', 'd'): 720}, [(730, 0.6182491894395553, 0.6182491894395553, 0.0009032967543367576, 1.0675310354847634), (100, 0.5094025011579435, 0.5094025011579435, 0.0018106430177575739, 0.834104285057988)])
(4, 214, [60, 5.860701439428121e-09, 0.005421051241189426], {('a', 'samples', 'a'): 550, ('a', 'samples', 'b'): 560, ('a', 'samples', 'c'): 690, ('a', 'samples', 'd'): 690, ('a', 'mean', 'a'): 550, ('a', 'mean', 'b'): 560, ('a', 'mean', 'c'): 560, ('a', 'mean', 'd'): 560, ('a', 'mean, ridge', 'a'): 550, ('a', 'mean, ridge', 'b'): 560, ('a', 'mean, ridge', 'c'): 560, ('a', 'mean, ridge', 'd'): 560}, [(550, 0.5857142857142857, 0.5857142857142857, 0.40523103324366616, 1.8732268506978724), (100, 0.4594505494505495, 0.4594505494505495, 0.002193370084859758, 1.1146593746426465)])
(2, 216, [60, 7.802558550027315e-09, 0.011440590464159761], {('a', 'samples', 'a'): 620, ('a', 'samples', 'b'): 620, ('a', 'samples', 'c'): 620, ('a', 'samples', 'd'): 620, ('a', 'mean', 'a'): 620, ('a', 'mean', 'b'): 620, ('a', 'mean', 'c'): 620, ('a', 'mean', 'd'): 620, ('a', 'mean, ridge', 'a'): 620, ('a', 'mean, ridge', 'b'): 620, ('a', 'mean, ridge', 'c'): 620, ('a', 'mean, ridge', 'd'): 620}, [(620, 0.6999421296296297, 0.6999421296296297, 0.05296877029445668, 1.2228748671607097), (100, 0.45167824074074076, 0.4519675925925926, 0.0733256451128812, 0.8466574104647235)])
(3, 226, [61, 8.995736574041802e-09, 0.006373472970971503], {('a', 'samples', 'a'): 530, ('a', 'samples', 'b'): 530, ('a', 'samples', 'c'): 530, ('a', 'samples', 'd'): 530, ('a', 'mean', 'a'): 10, ('a', 'mean', 'b'): 10, ('a', 
[... 24 more lines not kept]
```

```
samples a 497.0 272.6 az 0.631 gap 507.0 notok 0
samples b 526.1 285.9 az 0.633 gap 478.0 notok 0
samples c 508.3 254.7 az 0.635 gap 496.0 notok 0
samples d 574.8 300.2 az 0.642 gap 429.0 notok 0
  windows bad per subject [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
mean a 459.6 311.1 az 0.647 gap 544.0 notok 5
mean b 481.3 336.6 az 0.647 gap 523.0 notok 4
mean c 435.2 305.5 az 0.645 gap 569.0 notok 5
mean d 524.3 350.1 az 0.658 gap 480.0 notok 4
  windows bad per subject [0, 0, 0, 0, 0, 0, 0, 11, 0, 11, 0, 31, 0, 21, 0, 1, 0, 0, 0, 3, 0, 0, 0]
mean, ridge a 457.4 314.1 az 0.641 gap 547.0 notok 0
mean, ridge b 479.1 339.5 az 0.641 gap 525.0 notok 0
mean, ridge c 433.0 308.4 az 0.639 gap 571.0 notok 0
mean, ridge d 492.6 347.7 az 0.649 gap 511.0 notok 0
  windows bad per subject [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
{2: (620, 720), 3: (530, 540), 4: (550, 560), 5: (730, 730), 6: (750, 750), 7: (740, 740), 8: (130, 830), 9: (450, 730), 10: (50, 570), 11: (260, 580), 12: (890, 890), 13: (70, 520), 14: (150, 470), 15: (390, 870), 16: (370, 980), 17: (560, 570), 18: (250, 970), 19: (980, 980), 20: (880, 870), 21: (780, 780), 22: (520, 590), 23: (310, 650), 24: (470, 470)}
rank {2: (63, 60), 3: (64, 61), 4: (63, 60), 5: (64, 61), 6: (64, 61), 7: (63, 60), 8: (64, 61), 9: (58, 55), 10: (63, 60), 11: (64, 61), 12: (63, 60), 13: (63, 60), 14: (64, 62), 15: (64, 61), 16: (64, 61), 17: (64, 61), 18: (64, 61), 19: (64, 61), 20: (64, 61), 21: (63, 60), 22: (64, 61), 23: (64, 61), 24: (61, 58)} 1.2458601641552415e-08 0.0016605826433398923
dep a 597.9166666666666 10 gap 396.4037788147363
dep b 598.3333333333334 11 gap 395.9871121480696
dep c 553.3333333333334 8 gap 440.9871121480696
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch5.py <<'E'
p='entries/gherman-2018/confeeg.py'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep('''            W = W + np.linalg.solve(Hi, G[..., None])[..., 0]
    except np.linalg.LinAlgError:
        return w, np.full_like(W, np.nan), False
    return w, W, ok
''','''            d = np.linalg.solve(Hi, G[..., None])[..., 0]
            W = W + d
    except np.linalg.LinAlgError:
        d = np.full_like(W, np.inf)
    moved = np.abs(np.einsum("ij,ij->i", S.mean(1), d))
    for i in np.flatnonzero(~(moved < settled)):                            # a fold without an outlying trial can diverge
        k = np.ones(len(X), bool)
        k[i * t:(i + 1) * t] = False
        W[i] = _irls(X[k], y[k], w=w)[0]
    return w, W, ok
''')
rep('ridge=False, steps=3):','ridge=False, steps=3, settled=0.02):')
rep('''    and Hessian without that trial. The notebook compares''','''    and Hessian without that trial. A fold whose y still moves by `settled` or more in the last step is refitted with
    damped steps until it converges. The notebook compares''')
rep('fit_window(w[hl], lab, steps=6, **how)','fit_window(w[hl], lab, steps=6, settled=0.001, **how)')
# threshold uses one step only, without d
rep('''    W = np.repeat(w[None], n, 0)
    P = p''','''    W, d = np.repeat(w[None], n, 0), np.zeros((n, c + 1))
    P = p''')
open(p,'w').write(s)
E
python3 $TMPDIR/w/patch5.py
cat > $TMPDIR/w/t7.py <<'E'
import sys,os,time,pickle
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, confeeg as E
T=os.environ['TMPDIR']+'/w/'
files,ev,tr,names,dep=pickle.load(open(T+'meta.pkl','rb'))
s=int(sys.argv[1]); c0=int(sys.argv[2])
if not os.path.exists(T+f'ep{s}.npz'):
    x,q,ch,_=E.subject_epochs(files,tr,s,E.EEG_FILED_AS.get(s)); np.savez(T+f'ep{s}.npz',x=E.baseline(x)[:,:,400:],ch=ch); del q
x0=np.load(T+f'ep{s}.npz')['x']; V,*r=E.signal_space(x0); x=E.project(x0,V)
g=E.confidence_groups(tr[tr.subject==s].rating.values); hl=g!=2; lab=g[hl]==3; n=0
real=E._irls
def cnt(*a,**k):
    global n; n+=1; return real(*a,**k)
w=x[hl][:,:,200+c0-30:200+c0+30]; m=w.mean(2); ye=E.loo_exact(w,lab)
E._irls=cnt
for st,se in ((3,.02),(6,.001)):
    n=0; t=time.time(); y=E._out(E.fit_window(w,lab,steps=st,settled=se)[1],m); print(s,c0,st,se,'refits',n-1,round(time.time()-t,2),E.auc(y,lab),E.auc(ye,lab),np.abs(y-ye).max())
n=0;t=time.time()
for c in range(0,1000,50): E.fit_window(x[hl][:,:,200+c-30:200+c+30],lab)
print(s,'refits per window',(n-20)/20,'s per window',(time.time()-t)/20)
E
for a in "9 450" "4 550" "21 780" "2 620"; do timeout 150 executed/gherman-2018/.venv/bin/python $TMPDIR/w/t7.py $a & done; wait
```

```
4 550 3 0.02 refits 5 0.32 0.5857142857142857 0.5857142857142857 0.002255619202357728
4 550 6 0.001 refits 1 0.24 0.5857142857142857 0.5857142857142857 0.00017924359576038107
4 refits per window 3.35 s per window 0.3300624489784241
9 450 3 0.02 refits 3 0.14 0.654036557501904 0.6538461538461539 0.005244302730114558
9 450 6 0.001 refits 2 0.15 0.6538461538461539 0.6538461538461539 0.00015201435334022406
9 refits per window 5.25 s per window 0.13972182273864747
21 780 3 0.02 refits 3 0.2 0.650775694893342 0.650775694893342 0.002513693448758403
21 780 6 0.001 refits 0 0.18 0.650775694893342 0.650775694893342 0.0003889289523471007
21 refits per window 1.8 s per window 0.12683966159820556
2 620 3 0.02 refits 1 0.14 0.7000385802469136 0.6999421296296297 0.00520529770097633
2 620 6 0.001 refits 3 0.26 0.6999421296296297 0.6999421296296297 0.0005605821592955529
2 refits per window 1.05 s per window 0.1390563130378723
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t8.py <<'E'
import sys,os,time,pickle
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, conffmri as F, confeeg as E
T=os.environ['TMPDIR']+'/w/'
files=pickle.load(open(T+'meta.pkl','rb'))[0]
s,seed=int(sys.argv[1]),int(sys.argv[2])
E_get=F._get
cache={}
def g(u,*a,**k):
    if u not in cache: cache[u]=E_get(u,*a,**k)
    return cache[u]
F._get=g; 
tm,ms=F.template('T1w'),F.template('mask')
for r in E.RUNS: g(files.url[E.path('bold',s,r)])
t=time.time(); reg=F.register(files,s,f"sub-{s:02d}/anat/sub-{s:02d}_{'run-02_' if s==24 else ''}T1map.nii.gz",tm,ms,seed=seed)
W=reg['runs'][1]['W']; v=np.random.default_rng(0).random(W.shape[1])
print(s,seed,round(time.time()-t,1),'s',reg['t1_corr'],reg['runs'][1]['epi_corr'],W.nnz,float((W@v).sum()))
np.save(T+f'W{s}_{seed}_{sys.argv[3]}.npy',W@v)
E
date -u; for a in "12 1 a" "12 1 b" "12 2 a" "12 3 a"; do timeout 280 executed/gherman-2018/.venv/bin/python $TMPDIR/w/t8.py $a & done; wait; date -u
```

```
Thu Dec 31 18:00:13 UTC 2026
12 2 173.9 s 0.7042382830285157 0.3378727829079075 1717719 107794.52434245337
12 1 175.2 s 0.7036743602747296 0.3390348658188125 1719535 107890.98818988446
12 3 175.5 s 0.7031665934892012 0.34166363217956386 1721722 108005.51768347977
12 1 179.3 s 0.7034889895139587 0.33631783440706176 1715057 107593.78992406427
Thu Dec 31 18:03:20 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t9.py <<'E'
import sys,os,time,pickle,resource
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, conffmri as F, confeeg as E, ants, hashlib
T=os.environ['TMPDIR']+'/w/'
files=pickle.load(open(T+'meta.pkl','rb'))[0]
h=lambda a:hashlib.md5(np.ascontiguousarray(a).tobytes()).hexdigest()[:8]
s=12; tm,ms=F.template('T1w'),F.template('mask'); o=[]
t1=F._ants(F.nifti(files.url[f"sub-{s:02d}/anat/sub-{s:02d}_T1map.nii.gz"])); t1=ants.resample_image(t1,(2,2,2),False,0); o.append(('resample',h(t1.numpy())))
t=time.time(); t1=ants.n4_bias_field_correction(t1,shrink_factor=2,convergence={"iters":[30,20,10],"tol":1e-6}); o.append(('n4',h(t1.numpy()),round(time.time()-t,1)))
t=time.time(); r=ants.registration(F._ants(tm),t1,sys.argv[1],random_seed=1); o.append((sys.argv[1],h(r['warpedmovout'].numpy()),round(time.time()-t,1)))
u=resource.getrusage(resource.RUSAGE_SELF); print(o,'cpu',round(u.ru_utime),flush=True)
E
P=executed/gherman-2018/.venv/bin/python
for a in Rigid Rigid Affine Affine; do timeout 170 $P $TMPDIR/w/t9.py $a & done; wait
$P - <<'E'
import ants,inspect
src=inspect.getsource(ants.registration)
import re
for m in re.finditer('random_seed|random-seed|ANTS_RANDOM|singleprecision|Repro',src): print(src[max(0,m.start()-120):m.end()+160].replace('\n',' | ')); print('--')
E
```

```
[('resample', '24ae9dd7'), ('n4', '2849cff1', 49.7), ('Rigid', 'c2ce7c0b', 6.5)] cpu 59
[('resample', '24ae9dd7'), ('n4', '2849cff1', 50.0), ('Rigid', '42eedd4f', 6.1)] cpu 59
[('resample', '24ae9dd7'), ('n4', '2849cff1', 50.2), ('Affine', '3245173d', 7.2)] cpu 60
[('resample', '24ae9dd7'), ('n4', '2849cff1', 50.9), ('Affine', 'c421a1fe', 6.6)] cpu 59
alse, |     verbose=False, |     multivariate_extras=None, |     restrict_transformation=None, |     smoothing_in_mm=False, |     singleprecision=True, |     use_legacy_histogram_matching=False, |     **kwargs | ): |     """ |     Register a pair of images either through the full or simplified |     interface to the
--
ng |           transformations. |  |     smoothing_in_mm : boolean ; currently only impacts low dimensional registration |  |     singleprecision : boolean |         if True, use float32 for computations. This is useful for reducing memory |         usage for large datasets, at the cost of precision. |  |     us
--
nSyNQuick.sh script in ANTs. |                                          x options as above. |         - "antsRegistrationSyNRepro[x]": reproducible registration.  x options as above. |         - "antsRegistrationSyNQuickRepro[x]": quick reproducible registration.  x options as above. |  |     E
--
    - "antsRegistrationSyNRepro[x]": reproducible registration.  x options as above. |         - "antsRegistrationSyNQuickRepro[x]": quick reproducible registration.  x options as above. |  |     Example |     ------- |     >>> import ants |     >>> fi = ants.image_read(ants.get_ants_data('r16'))
--
ts = "x".join([str(ri) for ri in reg_iterations]) |  |     inpixeltype = fixed.pixeltype |     output_pixel_type = 'float' if singleprecision else 'double' |  |     tvTypes = [ |         "TV[1]", |         "TV[2]", |         "TV[3]", |         "TV[4]", |         "TV[5]", |         "TV[6]", |         "TV[7]", |         "
--
      "SyNOnly", |         "antsRegistrationSyN[so]", |         "antsRegistrationSy
[... 21 more lines not kept]
```

**Agent**

Found it: ANTsPy silently ignores the `random_seed` argument. The seed has to be set through `ants.config`, so registration was never seeded. Testing that fix, plus the timing of each step:

**Agent calls Bash**

```bash
P=executed/gherman-2018/.venv/bin/python
$P - <<'E'
import ants,inspect
print(inspect.getsource(ants.config))
E
sed -i 's/shrink_factor=2/shrink_factor=int(sys.argv[2])/; s/^s=12;/ants.config.set_ants_deterministic(True,seed_value=1);\ns=12;/' $TMPDIR/w/t9.py
for a in "antsRegistrationSyNQuickRepro[s] 3" "antsRegistrationSyNQuickRepro[s] 3" "antsRegistrationSyNQuickRepro[r] 4" "antsRegistrationSyNQuickRepro[r] 4"; do timeout 250 $P $TMPDIR/w/t9.py $a & done; wait
```

```
_deterministic = False
_random_seed = None

def set_ants_deterministic(on=True, seed_value=123):
    """
    Set deterministic behavior globally for the package.

    Parameters
    ----------
    on : bool
        Whether to enable deterministic mode.
    seed_value : int or None
        Random seed to use if deterministic mode is enabled.
    """
    global _deterministic, _random_seed
    _deterministic = on
    _random_seed = seed_value

    if _deterministic:
        import os
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; grep -n "hash\|stamp\|fresh\|timeout\|def " tools/entry.py | head -90
```

```
Thu Dec 31 18:06:45 UTC 2026
25:`run` builds a fresh virtual environment from the lock file and executes each
30:A run that passes leaves a stamp beside the executed copies (.clean-run.json):
31:a hash of everything the run read (`hash` prints it) and of each executed
33:so, without executing anything; --fresh executes all the same.
68:STAMP = ".clean-run.json"                 # beside the executed copies: what they were made from (entry_hash)
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/t10.py <<'E'
import sys,os,time,pickle
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
sys.path.insert(0,'entries/gherman-2018')
import numpy as np, conffmri as F, confeeg as E, ants, hashlib
T=os.environ['TMPDIR']+'/w/'
files=pickle.load(open(T+'meta.pkl','rb'))[0]
h=lambda a:hashlib.md5(np.ascontiguousarray(a).tobytes()).hexdigest()[:8]
ants.config._random_seed=1
t1=F._ants(F.nifti(files.url["sub-12/anat/sub-12_T1map.nii.gz"])); t1=ants.resample_image(t1,(2,2,2),False,0)
v,shape,aff=F.bold(files,12,1); b=F.nib.Nifti1Image(v.mean(0).reshape(shape,order='F'),aff)
t=time.time(); q=ants.registration(t1,F._ants(b),"Rigid",aff_metric="mattes"); print(h(q['warpedmovout'].numpy()),round(time.time()-t,1))
E
for a in 1 2; do timeout 100 executed/gherman-2018/.venv/bin/python $TMPDIR/w/t10.py & done; wait
```

```
fe05f3e4 5.4
fe05f3e4 5.6
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch6.py <<'E'
p='entries/gherman-2018/conffmri.py'
s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
rep('"occipital pole": [48]}','"occipital pole": [48],\n          "frontal orbital": [33], "frontal medial": [25]}')
rep('''    the template; each run's mean volume to the T1 brain: rigid, mutual information (in place of boundary-based
    registration). Returns per run a sparse matrix (MNI brain voxels x run voxels, trilinear), the run's mask, and checks.
    """
    import ants
''','''    the template; each run's mean volume to the T1 brain: rigid, mutual information (in place of boundary-based
    registration). Returns per run a sparse matrix (MNI brain voxels x run voxels, trilinear), the run's mask, and checks:
    correlations with the template, and the T1 and mean BOLD volume at the MNI brain voxels (t1, epi).
    The seed is set in ants.config: the functions of antspyx take a random_seed argument and ignore it. With one thread and
    this seed the maps repeat exactly on one machine.
    """
    import ants
    ants.config._random_seed = seed
''')
rep('shrink_factor=2,','shrink_factor=3,')
rep('"antsRegistrationSyNQuickRepro[s]", random_seed=seed)','"antsRegistrationSyNQuickRepro[s]")')
rep('aff_metric="mattes", random_seed=seed)','aff_metric="mattes")')
rep('''[inside])[0, 1]), runs={})
''','''[inside])[0, 1]), t1=w1[inside].astype("f4"), runs={})
''')
rep('''        out["runs"][run]["coverage"]''','''        out["runs"][run]["epi"] = np.where(cov, e, np.nan).astype("f4")
        out["runs"][run]["coverage"]''')
rep('''    c["prompts"] = convolved(allp, 0.1)
''','''    c["prompts"] = convolved(allp, 0.1)
    missed = np.setdiff1d(np.arange(1, 161), tr.trial.values) - 1
    if len(missed):                                                           # for the variant "full_m"
        c["missed_dot"], c["missed_rat"] = (convolved(g[k].onset.values[missed], 0.1) for k in ("dot_stim_alltrials", "rating_stim_alltrials"))
''')
rep('''    """Regressor names of each GLM (Methods, GLM analysis; claims M6)."""''','''    """Regressor names of each GLM (Methods, GLM analysis; claims M6). full_m, a variant: missed trials have regressors of
    their own at the stimulus and the prompt, so that they no longer count as trials of amplitude 0. A constant added to
    the amplitudes then changes nothing, as the valid trials' own mean is in the model."""''')
rep('"resp": dec + ["resp"] + rat}[name]','"resp": dec + ["resp"] + rat,\n            "full_m": dec + rat + ["missed_dot", "missed_rat"]}[name]')
rep('''names = model(name, ycol, "box_" + b)
''','''names = [k for k in model(name, ycol, "box_" + b) if k in c]            # a run without missed trials has no missed_*
''')
rep('''    # variants: y_b, windows by O5b; y_w''','''    # variants: y_b, y_c, y_d, windows by O5b, c and d (confeeg.peak); y_w''')
rep('''("full", "y_b", ["y_b"], two), ''','''("full", "y_b", ["y_b"], two), ("full", "y_c", ["y_c"], two), ("full", "y_d", ["y_d"], two), ''')
rep('''("no_rdec", "y_dep", ["y_dep"], two)]''','''("no_rdec", "y_dep", ["y_dep"], two),
            ("full_m", "y", ["y", "rdec", "rrat"], two), ("full_m", "y_w_s", ["y_w_s"], two[:1]), ("full_m", "y_dep_s", ["y_dep_s"], two[:1])]''')
rep('''extremes (i) or demeaned (ii)."""''','''extremes (i) or demeaned (ii). The two products differ by a multiple of the seed time course, which is in the model, so
    both centrings are one model and must give the same interaction."""''')
open(p,'w').write(s)
E
python3 $TMPDIR/w/patch6.py && grep -n "dot_stim_validtrials\|def two\|two = " entries/gherman-2018/conffmri.py; awk 'length>125' entries/gherman-2018/conf*.py | wc -l; git show HEAD:entries/gherman-2018/conffmri.py | awk 'length>125' | wc -l
date -u
```

```
418:    two = [ADOPTED, ("a", "a", "a")]
15
6
Thu Dec 31 18:07:32 UTC 2026
```

**Agent**

Now running the full EEG decode with the corrected decoder, about 14 minutes, saved to scratch so I can write conclusions from real numbers. While it runs, I'm editing the notebooks' code cells.

**Agent calls Bash**

```bash
date -u; time executed/gherman-2018/.venv/bin/python $TMPDIR/w/run_eeg.py | cut -c1-60; executed/gherman-2018/.venv/bin/python $TMPDIR/w/sum.py; date -u
```

**Agent calls Bash**

```bash
for c in fig4b-ratings-negative-rating-phase ratings-positive-rating-phase fig5s1-pcc-without-ratings; do awk -v c="- id: $c" '$0==c{p=1;print;next} /^- id:/{p=0} p' claims/gherman-2018.yaml | sed -n '/criterion/,$p'; done
cat > $TMPDIR/w/nb1.py <<'E'
import json
def load(p): return json.load(open(p))
def save(nb,p): json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
D='entries/gherman-2018/'
def cell(nb,i): return next(c for c in nb['cells'] if c.get('id')==i)
def src(c): return ''.join(c['source'])
def put(c,s): c['source']=s.splitlines(True)
def rep(nb,i,a,b):
    c=cell(nb,i); s=src(c); assert s.count(a)==1,(i,s.count(a),a[:60]); put(c,s.replace(a,b))
def new(nb,after,i,kind,s,tags=None):
    if any(c.get('id')==i for c in nb['cells']): nb['cells']=[c for c in nb['cells'] if c.get('id')!=i]
    k=next(n for n,c in enumerate(nb['cells']) if c.get('id')==after)
    c=dict(cell_type=kind,id=i,metadata={'tags':tags} if tags else {},source=[]); put(c,s)
    if kind=='code': c.update(execution_count=None,outputs=[])
    nb['cells'].insert(k+1,c)
E
cat > $TMPDIR/w/nb_code.py <<'E'
import sys,os; sys.path.insert(0,os.environ['TMPDIR']+'/w'); from nb1 import *
p=D+'behaviour_eeg.ipynb'; nb=load(p)
new(nb,'c012','c012b','code','''# The deposited channels are linearly dependent. One recording as deposited, a stretch of 40 s: singular values of samples x channels.
rec = []
E.read_eeg(files, 3, 1, [], slow=rec)
v = np.concatenate(rec).astype(float)[:2000]                              # sub-03 run 1 at 50 Hz, in single precision
q = np.linalg.svd(v, compute_uv=False)
print("sub-03 run 1,", v.shape[1], "channels; singular values over the largest, last six:", np.array2string(q[-6:] / q[0], precision=2))
r = pd.DataFrame([dict(subject=s, channels=len(eeg[s]["chans"]), rank=eeg[s]["rank"][0], largest_dropped=eeg[s]["rank"][1], smallest_kept=eeg[s]["rank"][2]) for s in eeg])
r["missing"] = r.channels - r["rank"]
print("epochs of every subject: channels minus rank", r.missing.value_counts().to_dict(), "(directions: subjects); largest dropped %.1e, smallest kept %.1e of the largest singular value" % (r.largest_dropped.max(), r.smallest_kept.min()))
print([ln for ln in E._get(files.url["README"]).decode().splitlines() if any(k in ln.lower() for k in ("component", "rank", "eye", "bcg", "ballisto", "reference"))])''',['finding-eeg-rank'])
new(nb,'c034','c034b','code','''label = lambda k: f"O2{k[0]} {k[1]:11s} O5{k[2]}"
rows = [dict(subject=s, window=c, Az_used=a, Az_refit=b, largest_dy=d, SD_of_y=e, peak=(j == 0)) for s in eeg for j, (c, a, b, d, e) in enumerate(eeg[s]["loo"])]
t = pd.DataFrame(rows)
print("adopted decoder, leave-one-out values used against refitting every fold, at the peak window and at 100, 500 and 900 ms of each subject:")
print("  windows", len(t), "; largest difference in Az %.4f, at the peak windows %.4f; largest difference in one trial's y %.3f (SD of y %.2f on average)" % ((t.Az_used - t.Az_refit).abs().max(), (t.Az_used - t.Az_refit).abs()[t.peak].max(), t.largest_dy.max(), t.SD_of_y.mean()))
print("windows of 111 in which the fit or a fold did not converge (separable trials), stimulus-locked:")
for d in E.DECODERS:
    n = {s: int(eeg[s]["bad"]["a", d].sum()) for s in eeg}
    print(f"  {d:12s} {sum(n.values())} of {111 * len(n)}; by subject", {s: k for s, k in n.items() if k})''',['claim:fig2a-peak-time'])
rep(nb,'c035','''label = lambda k: f"O2{k[0]} {k[1]:11s} O5{k[2]}"
''','')
s=src(cell(nb,'c035')); a=s.index('rule = {s:'); 
s=s[:a]+'''print("mean RT minus the end of the window, mean over subjects:", {k: round(float(np.mean([mrt[s] - v[s]["centre"] - 30 for s in v]))) for k, v in Y.items() if k in SHOWN[:4] + VARIANTS})
rule = {s: [E.peak(dep[s].Az, mrt[s], w) for w in "abcd"] + [int(dep[s].PeakAZtime)] for s in dep}
used = np.array(list(rule.values()))
print("\\nthe authors' own Az curves under each limit, against the %.0f ms they used:" % used[:, 4].mean(), {f"O5{w}": f"{used[:, j].mean():.0f} ms, their window in {(used[:, j] == used[:, 4]).sum()} of 24" for j, w in enumerate("abcd")})
print("   (O5a, O5b, O5c, O5d, used):", rule)
print("windows used by the authors that end later than 100 ms before the subject's mean RT:", [s for s in dep if rule[s][4] + 30 > mrt[s] - 100], "; later than 864 ms (O5c):", [s for s in dep if rule[s][4] > 864])'''
put(cell(nb,'c035'),s)
rep(nb,'c042','''print("mean curves every''','''m = np.array([eeg[s]["az"]["a", "samples"] for s in eeg]); top = m.mean(0)
for lim in (990, 900, 860):
    ok = E.CENTRES <= lim
    print(f"adopted decoder, stimulus-locked, windows centred up to {lim} ms: max {top[ok].max():.4f} at {E.CENTRES[ok][top[ok].argmax()]} ms")
pre = np.where(E.CENTRES[None] + 130 <= np.array([mrt[s] for s in eeg])[:, None], m, np.nan)
n = np.isfinite(pre).sum(0); ok = n >= 12
print("only windows that end 100 ms before the subject's own mean RT, where at least 12 subjects have one: max %.4f at %d ms" % (np.nanmean(pre, 0)[ok].max(), E.CENTRES[ok][np.nanmean(pre, 0)[ok].argmax()]))
print("mean curves every''')
save(nb,p)
p=D+'fmri.ipynb'; nb=load(p)
rep(nb,'c003','for k in (E.MAIN, ("a", "samples", "b"))}','for k in [("a", "samples", w) for w in "abcd"]}')
rep(nb,'c003','''    amps |= {k + "_s"''','''    amps |= {f"y_{w}": eeg["fit"]["a", "samples", w]["y"] for w in "cd"}
    amps |= {k + "_s"''')
new(nb,'c006','c006a','code','''# Registration, for every subject: the mean BOLD volume of run 1 in MNI space with the outline of the template's grey matter and ventricles
def full(v):
    x = np.full(brain.shape, np.nan, "f4"); x[brain] = v
    return x


T = np.where(brain, np.asarray(tmpl.dataobj, dtype="f4"), 0)
lev = np.quantile(T[brain], [.12, .55])
def panel(ax, vol_, axis, mm, title):
    k = int((mm - F.AFF[axis, 3]) / 2); cut = lambda a: np.take(a, k, axis=axis).T
    v = cut(vol_); ax.imshow(v, cmap="gray", origin="lower", vmin=0, vmax=np.nanquantile(vol_, .98)); ax.contour(cut(ndimage.gaussian_filter(T, .7)), lev, colors=["#f47230", "#257de0"], linewidths=.5)
    ax.set_title(title, fontsize=7); ax.set_xticks([]); ax.set_yticks([])


fig, axes = plt.subplots(4, 12, figsize=(17, 6.6), constrained_layout=True)
for j, s in enumerate(E.SUBJECTS):
    e = full(sub[s]["reg"]["runs"][1]["epi"])
    panel(axes[j // 12 * 2, j % 12], e, 0, -8, f"sub-{s:02d}, x = -8"); panel(axes[j // 12 * 2 + 1, j % 12], e, 2, -14, "z = -14")
plt.show()
fig, axes = plt.subplots(3, 6, figsize=(13, 6.6), constrained_layout=True)
for i, (s, r, what) in enumerate(((6, 1, "BOLD run 1"), (6, 2, "BOLD run 2"), (9, 1, "BOLD run 1"))):
    for j, (ax_, mm) in enumerate(((0, -8), (0, 30), (1, 40), (2, -14), (2, 6), (2, 50))):
        panel(axes[i, j], full(sub[s]["reg"]["runs"][r]["epi"]), ax_, mm, f"sub-{s:02d} {what}, {'xyz'[ax_]} = {mm}")
plt.show()''')
new(nb,'c006a','c006b','code','''# Coverage and signal where the EEG claims look: part of each region with data, and its mean BOLD signal over the median of the brain
REG = {"VMPFC sphere": F.sphere(VPEAK)[brain], "subcallosal": np.isin(cortex, F.CORTEX["subcallosal"])[brain], "frontal medial": np.isin(cortex, F.CORTEX["frontal medial"])[brain], "frontal orbital": np.isin(cortex, F.CORTEX["frontal orbital"])[brain], "precentral": np.isin(cortex, F.CORTEX["precentral"])[brain]}
rows = []
for s in sub:
    for r in E.RUNS:
        e = sub[s]["reg"]["runs"][r]["epi"]; m = np.nanmedian(e)
        rows.append(dict(subject=s, run=r, **{f"{k}, covered": np.isfinite(e[v]).mean() for k, v in REG.items()}, **{f"{k}, signal": np.nanmean(e[v]) / m for k, v in REG.items()}))
q = pd.DataFrame(rows).set_index(["subject", "run"])
print(q.groupby("subject").mean().round(2).to_string())
print("over 48 runs, lowest:", q.min().round(2).to_dict()); print("mean:", q.mean().round(2).to_dict())
g6 = {s: float(np.corrcoef(*(np.nan_to_num(sub[s]["reg"]["runs"][r]["epi"]) for r in E.RUNS))[0, 1]) for s in sub}
print("mean volumes of the two runs in MNI space, correlation: lowest", sorted((round(v, 3), s) for s, v in g6.items())[:4])''')
rep(nb,'c001','import pandas as pd\n','import pandas as pd\nfrom scipy import ndimage\n')
rep(nb,'c008','ok = np.all([np.isfinite(sub[s]["maps"]["full", "y", "y", "aaa"][0]) for s in E.SUBJECTS], 0)','ok = np.all([np.isfinite(sub[s]["maps"]["rating", "y", "rrat", "aaa"][0]) for s in E.SUBJECTS], 0)      # a model without any EEG amplitude')
rep(nb,'c008','if k[1].startswith("y_dep")]\n','''if k[1].startswith("y_dep") or k[0] == "rating"]
jobs += [(("full", "y", c, r), [s for s in GROUP if s not in (6, 11)]) for c in ("rdec", "rrat") for r in ("cba", "aaa")]      # the subjects with a run whose events could not be confirmed
''')
rep(nb,'c008','if k[4] == 23 else','if k[4] == len(GROUP) else')
MORE='''MORE = lambda c: {f"{r}, without subjects 6 and 11": Z["full", "y", c, r, 21] for r in ("cba", "aaa")} | {f"{r}, missed trials apart": Z["full_m", "y", c, r] for r in ("cba", "aaa")}
'''
c=cell(nb,'c010'); put(c,MORE+src(c))
for i,k in (('c010','rdec'),('c011','rdec'),('c014','rrat'),('c015','rrat')):
    s=src(cell(nb,i)); a=f'rd("full", "y", "{k}") | '; assert s.count(a)==1; put(cell(nb,i),s.replace(a,a+f'MORE("{k}") | '))
new(nb,'c015','c015b','code','''RULE = {"fig4a-ratings-positive-decision": ("fig4a", 1, "rdec", 9, 6), "ratings-negative-decision": ("fig4a_neg", -1, "rdec", 4, 3), "fig4b-ratings-negative-rating-phase": ("fig4b", -1, "rrat", 19, 13), "ratings-positive-rating-phase": ("fig4b_pos", 1, "rrat", 4, 3)}
rows = []
for claim, (what, sign, c, hi, lo) in RULE.items():
    n = {r: sum(k > 0 for k in F.found(F.clusters(Z["full", "y", c, r], inside, sign)[0], PEAKS[what])) for r in READ}
    rows.append({"claim": claim} | {r: f"{k} {'reproduced' if k >= hi else 'partial' if k >= lo else 'not'}" for r, k in n.items()})
print("peaks found and the outcome the criterion gives, under each reading (the adopted one first):")
print(pd.DataFrame(rows).set_index("claim").T.to_string())''')
rep(nb,'c019','"own window, shifted y, cba"','''"window by O5c, cba": ("full", "y_c", "y_c", "cba"), "window by O5c, aaa": ("full", "y_c", "y_c", "aaa"), "window by O5d, cba": ("full", "y_d", "y_d", "cba"), "window by O5d, aaa": ("full", "y_d", "y_d", "aaa"),
           "own window, missed trials apart": ("full_m", "y", "y", "cba"), "authors' windows, missed trials apart": ("full_m", "y_w_s", "y_w_s", "cba"), "deposited y, missed trials apart": ("full_m", "y_dep_s", "y_dep_s", "cba"),
           "own window, shifted y, cba"''')
s=src(cell(nb,'c025')).replace('round(float(np.abs(x).max()), 2)','round(float(np.abs(x).max()), 4)').replace('round(float(x.max()), 2)','round(float(x.max()), 4)').replace('round(float(x.min()), 2)','round(float(x.min()), 2)')
a=s.index('for m in ("full", "no_y"):\n    lb, t'); b=s.index('print("deposited Ratings_DEC map: sphere"')
s=s[:a]+'''print("\\nnearest significant cluster to the sphere, reading aaa and the adopted cba (0 mm: it overlaps; the grid is 2 mm):")
for m in ("full", "no_y"):
    for r in ("aaa", "cba"):
        o = []
        for sign in (1, -1):
            lb, t = F.clusters(Z[m, "y", "rdec", r], inside, sign)
            d = ndimage.distance_transform_edt(~(VM & inside), sampling=2)
            if (lb > 0).any():
                k = np.unravel_index(np.argmin(np.where(lb > 0, d, np.inf)), lb.shape)
                o.append(f"{'positive' if sign > 0 else 'negative'} {d[k]:.1f} mm, at {F.mni(k)}, cluster of {t[lb[k] - 1]['voxels']} voxels with its peak at {t[lb[k] - 1]['peak']}")
        print(f"  {m:5s} {r}:", "; ".join(o))
x = vol(Z["full", "y", "rdec", "aaa"])[VM & inside]
print("full, aaa: highest Z in the sphere %.4f, threshold %.2f; voxels above 2.4: %d, 2.5: %d of %d" % (x.max(), F.Z_MIN, (x > 2.4).sum(), (x > 2.5).sum(), len(x)))
'''+s[b:]
put(cell(nb,'c025'),s)
rep(nb,'c039','rd("rating", "y", "rrat") | ','rd("rating", "y", "rrat") | {f"{r}, 24 subjects": Z["rating", "y", "rrat", r, 24] for r in ("cba", "aaa")} | ')
rep(nb,'c046','peaks_table("ppi", -1, rows','print("i and ii give the same map (largest difference in Z):", max(float(np.abs(rows[k] - rows[k + "i"]).max()) for k in rows if k.endswith(", i")))\npeaks_table("ppi", -1, rows')
save(nb,p)
E
cp -r entries/gherman-2018 $TMPDIR/w/entry_before_nb; python3 $TMPDIR/w/nb_code.py && git diff --stat
```

```
Thu Dec 31 18:07:47 UTC 2026
(5, 199, [61, 6.343866313383119e-09, 0.010137002756241777], 
(3, 233, [61, 8.995736574041802e-09, 0.006373472970971503], 
(2, 236, [60, 7.802558550027315e-09, 0.011440590464159761], 
(4, 272, [60, 5.860701439428121e-09, 0.005421051241189426], 
(7, 166, [60, 8.54803557694231e-09, 0.010553814930912436], {
(6, 200, [61, 6.9879449064803e-09, 0.010697920313813902], {(
(9, 148, [55, 1.2458601641552415e-08, 0.024177900738816593],
(8, 208, [61, 8.650129885765828e-09, 0.01574516902188928], {
(10, 155, [60, 8.962086831064143e-09, 0.0068252192450561], {
(11, 189, [61, 6.920236120956416e-09, 0.011131256627134323],
(13, 145, [60, 6.426008752879478e-09, 0.006047608983470727],
(12, 209, [60, 7.937515775934324e-09, 0.007294732060507216],
(14, 172, [62, 6.638104325982896e-09, 0.0016605826433398923]
(15, 147, [61, 8.28617672628182e-09, 0.0025505903843164894],
(16, 167, [61, 6.889835593121079e-09, 0.023677561615386738],
(17, 154, [61, 9.185673785924088e-09, 0.0032301239291192426]
(19, 203, [61, 1.0856941277775125e-08, 0.009020965164619374]
(20, 190, [61, 5.433153668463945e-09, 0.005154968982157687],
(18, 235, [61, 7.888130298950062e-09, 0.020929173624946815],
[... 33 more lines not kept]
```

```
criterion: GLM of M6, the ratings regressor locked to the rating prompt, negative effect, M7,
    readings O10 to O12. The 25 peaks of Supplementary Table 2 are [-58 -56 34], [60 -54 36], [24 58
    26], [-20 52 26], [-44 24 -8], [42 22 -6], [44 20 42], [-40 20 42], [0 42 34], [-50 22 6], [58 30
    8], [-2 -68 38], [-38 -62 -22], [-2 -26 32], [50 2 -34], [10 -10 2], [-12 -10 6], [-2 -80 0], [16
    -90 2], [-12 -92 2], [56 -34 -12], [-54 -30 -8], [28 -90 -10], [44 -74 20] and [-40 -88 20].
    Reproduced when at least 19 are found, partially reproduced for 13 to 18, not reproduced below 13.
  depends_on:
  - fig2a-peak-time
  criterion: As fig4b-ratings-negative-rating-phase, positive effect. The 5 peaks are [28 -10 -14],
    [-28 -12 -12], [-22 18 2], [-38 -10 70] and [38 -14 70]. Reproduced when at least 4 are found,
    partially reproduced for 3, not reproduced below 3.
  depends_on:
  - fig2a-peak-time
  criterion: GLM of M6 without Ratings_DEC, regressor y_CONF, positive effect, M7, readings O10 to O12.
    No coordinates are given, so the region is the posterior cingulate and precuneus of the atlas in
    M7. Reproduced when a cluster that passes the threshold has voxels there and none does in the full
    model (figure legend); partially reproduced when both models have one.
  depends_on:
  - fig5-vmpfc
 entries/gherman-2018/behaviour_eeg.ipynb |  64 ++++++++-
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/devrun.py <<'E'
# run a notebook's code cells with heavy cells taken from the scratch copies; writes outputs as text
import sys,os,json,io,contextlib,pickle,time,traceback
os.environ['MPLBACKEND']='agg'; os.environ['MPLCONFIGDIR']=os.environ['TMPDIR']
W=os.environ['TMPDIR']+'/w/'
sys.path.insert(0,os.path.abspath('entries/gherman-2018'))
nb=json.load(open('entries/gherman-2018/'+sys.argv[1])); out=open(W+'dev_'+sys.argv[1]+'.txt','w')
import __main__ as M
G=M.__dict__; G['W_']=W
SUB={('behaviour_eeg.ipynb','c002'):'import pickle\neeg = {s: pickle.load(open(W_+f"eeg{s}.pkl","rb")) for s in range(2,25)}',
     ('fmri.ipynb','c003'):'import pickle\nsub = {s: pickle.load(open(W_+f"sub{s}.pkl","rb")) for s in E.SUBJECTS}'}
only=set(sys.argv[2].split(',')) if len(sys.argv)>2 else None
for c in nb['cells']:
    s=''.join(c['source'])
    if c['cell_type']!='code':
        continue
    if only and c['id'] not in only: continue
    s=SUB.get((sys.argv[1],c['id']),s)
    b=io.StringIO(); t=time.time()
    try:
        with contextlib.redirect_stdout(b): exec(compile(s,c['id'],'exec'),G)
    except Exception: b.write('ERROR '+traceback.format_exc()); print('ERROR in',c['id'],flush=True)
    import matplotlib.pyplot as plt
    for k in plt.get_fignums(): plt.figure(k).savefig(W+f"fig_{c['id']}_{k}.png",dpi=70)
    plt.close('all')
    out.write(f"\n##### {c['id']} tags={c['metadata'].get('tags')} {time.time()-t:.1f}s\n"+b.getvalue()); out.flush()
E
cat > $TMPDIR/w/run_fmri.py <<'E'
import sys,os,pickle,time,resource
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
sys.path.insert(0,os.path.abspath('entries/gherman-2018'))
import json,warnings; warnings.filterwarnings("ignore")
W=os.environ['TMPDIR']+'/w/'
nb=json.load(open('entries/gherman-2018/fmri.ipynb')); src={c['id']:''.join(c['source']) for c in nb['cells']}
exec(src['c001'],globals()); exec(src['c002'],globals())
s3=src['c003']; exec(s3[:s3.index('with get_context')],globals())
real=E.subject_eeg
def fake(files_,tr_,s,names_,*a,**k):
    d=pickle.load(open(W+f'eeg{s}.pkl','rb')); assert d['subject']==s; return d
E.subject_eeg=fake
def job(s):
    if os.path.exists(W+f'sub{s}.pkl') and len(sys.argv)<2: return s,0,0
    t=time.time(); r=one(s)[1]; pickle.dump(r,open(W+f'sub{s}.pkl','wb'),protocol=5); return s,round(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
ss=[int(a) for a in sys.argv[1:]] or sorted(E.SUBJECTS)
with get_context('fork').Pool(4,maxtasksperchild=1) as p:
    for r in p.imap_unordered(job,ss,chunksize=1): print(r,flush=True)
E
date -u; P=executed/gherman-2018/.venv/bin/python; (time $P $TMPDIR/w/run_fmri.py 12) 2>&1 | tail -8 & (time $P $TMPDIR/w/devrun.py behaviour_eeg.ipynb) 2>&1 | tail -8 & wait; date -u; grep -n ERROR -A12 $TMPDIR/w/dev_behaviour_eeg.ipynb.txt | head -40; grep "^#####" $TMPDIR/w/dev_behaviour_eeg.ipynb.txt
```

```
Thu Dec 31 18:27:21 UTC 2026
  File "executed/gherman-2018/.venv/lib/python3.13/site-packages/pandas/core/roperator.py", line 17, in rsub
    return right - left
           ~~~~~~^~~~~~
TypeError: unsupported operand type(s) for -: 'float' and 'str'

real	0m18.459s
user	0m3.375s
sys	0m0.586s
OpenNeuro ds002739 snapshot 1.0.0: 226 files; 7377 valid trials of 24 subjects
voxels of each seed region: {'sphere': 257, "authors' cluster": 745}
(12, 225, 2.510208)

real	4m4.773s
user	3m23.205s
sys	0m10.047s
Thu Dec 31 18:31:26 UTC 2026
##### c001 tags=None 17.9s
##### c002 tags=None 0.0s
```

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/w/devrun.py'; s=open(p).read()
a=s.index("only=set("); body=s[a:]
s=s[:a]+"def _harness(G):\n"+''.join('    '+l if l.strip() else l for l in body.splitlines(True)).replace("exec(compile(s,c['id'],'exec'),G)","exec(compile(s,c['id'],'exec'),G)")+"\n_harness(G)\n"
s=s.replace("nb=json.load(open('entries/gherman-2018/'+sys.argv[1])); out=","_nb=json.load(open('entries/gherman-2018/'+sys.argv[1])); _out=").replace("for c in nb['cells']","for c in _nb['cells']").replace("out.write(f","_out.write(f").replace("; out.flush()","; _out.flush()").replace("SUB=","_SUB=").replace("SUB.get","_SUB.get").replace("contextlib.redirect_stdout(b): exec","contextlib.redirect_stdout(b): exec")
s=s.replace("import sys,os,json,io,contextlib,pickle,time,traceback","import sys,os,json,io,contextlib,pickle,time as _time,traceback").replace("t=time.time()","t=_time.time()").replace("{time.time()-t:.1f}","{_time.time()-t:.1f}")
# modules used inside the harness are looked up in G: bind them locally
s=s.replace("def _harness(G):\n","def _harness(G,_time=_time,traceback=traceback,io=io,contextlib=contextlib,W=W,_SUB=_SUB,_nb=_nb,_out=_out,sys=sys):\n")
open(p,'w').write(s)
E
date -u; P=executed/gherman-2018/.venv/bin/python; (time $P $TMPDIR/w/run_fmri.py) 2>&1 | tail -30 & (time $P $TMPDIR/w/devrun.py behaviour_eeg.ipynb) 2>&1 | tail -8 & wait; date -u; grep "^#####" $TMPDIR/w/dev_behaviour_eeg.ipynb.txt
```

```
Thu Dec 31 18:31:36 UTC 2026
                     ~~~^^^
  File "<string>", line 15, in one
  File "entries/gherman-2018/conffmri.py", line 550, in subject_fmri
    p, tcs[run] = fit_run(files, u[m], events[s, run][1], {k: v[m] for k, v in amps.items()}, s, run, reg["runs"][run], lab)
                  ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/gherman-2018/conffmri.py", line 458, in fit_run
    c, mean, sd = columns(tr, events, amps)
                  ~~~~~~~^^^^^^^^^^^^^^^^^^
  File "entries/gherman-2018/conffmri.py", line 196, in columns
    c["missed_dot"], c["missed_rat"] = (convolved(g[k].onset.values[missed], 0.1) for k in ("dot_stim_alltrials", "rating_stim_alltrials"))
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "entries/gherman-2018/conffmri.py", line 196, in <genexpr>
    c["missed_dot"], c["missed_rat"] = (convolved(g[k].onset.values[missed], 0.1) for k in ("dot_stim_alltrials", "rating_stim_alltrials"))
                                                  ~~~~~~~~~~~~~~~~~^^^^^^^^
IndexError: index 155 is out of bounds for axis 0 with size 151
"""

The above exception was the direct cause of the following exception:

[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch7.py <<'E'
p='entries/gherman-2018/conffmri.py'
s=open(p).read()
a=s.index("    missed = np.setdiff1d("); b=s.index('    fr = g["rating_firstresp')
s=s[:a]+'''    # for the variant "full_m": stimuli and prompts that belong to no valid trial (without a choice there is no prompt)
    for k, every, valid in (("missed_dot", g["dot_stim_alltrials"].onset.values, dot), ("missed_rat", allp, prompt)):
        alone = every[np.abs(every[:, None] - valid[None]).min(1) > 0.1]
        if len(alone):
            c[k] = convolved(alone, 0.1)
'''+s[b:]
open(p,'w').write(s)
E
python3 $TMPDIR/w/patch7.py
cat > $TMPDIR/w/t11.py <<'E'
import sys,os,pickle; sys.path.insert(0,'entries/gherman-2018')
import numpy as np, conffmri as F
files,ev,tr,names,dep=pickle.load(open(os.environ['TMPDIR']+'/w/meta.pkl','rb'))
for (s,r) in ev:
    u=tr[(tr.subject==s)&(tr.run==r)]; c,m,sd=F.columns(u,ev[s,r][1],{'y':u.RT.values}); 
    q=np.abs(c['dots']-c['valid_dot']-c.get('missed_dot',0)).max(), np.abs(c['prompts']-c['valid_rat']-c.get('missed_rat',0)).max()
    if max(q)>.01 or 160-len(u)==0: print(s,r,160-len(u),q)
print('ok')
E
P=executed/gherman-2018/.venv/bin/python; $P $TMPDIR/w/t11.py; date -u; (time $P $TMPDIR/w/run_fmri.py) 2>&1 | tail -32; date -u
```

**Agent calls Bash**

```bash
sed -n '/^##### c012b/,/^##### c015/p;/^##### c034b/,/^##### c051/p' $TMPDIR/w/dev_behaviour_eeg.ipynb.txt | cut -c1-420
```

**Agent calls Bash**

```bash
sed -n '/^##### c018/,/^##### c021/p;/^##### c051/,/^##### c060/p;/^##### c063/,$p' $TMPDIR/w/dev_behaviour_eeg.ipynb.txt | cut -c1-330 | grep -v "^ *[0-9]* 0\.\|authors' windows, all" | head -190; sed -n '/^##### c060/,/^##### c063/p' $TMPDIR/w/dev_behaviour_eeg.ipynb.txt | cut -c1-90 | head -20
```

```
4 2 0 (np.float64(0.0), np.float64(0.0))
11 2 0 (np.float64(0.0), np.float64(0.0))
21 2 0 (np.float64(0.0), np.float64(0.0))
ok
Thu Dec 31 18:53:57 UTC 2026
OpenNeuro ds002739 snapshot 1.0.0: 226 files; 7377 valid trials of 24 subjects
voxels of each seed region: {'sphere': 257, "authors' cluster": 745}
(1, 310, 2.308824)
(3, 356, 2.612936)
(2, 361, 2.756052)
(4, 366, 2.743592)
(5, 345, 2.580044)
(7, 328, 2.526336)
(6, 341, 2.520216)
(8, 375, 2.199656)
(12, 0, 0)
(9, 365, 2.330908)
(10, 357, 2.62942)
(11, 351, 2.612456)
(13, 330, 2.542812)
[... 16 more lines not kept]
```

```
##### c012b tags=['finding-eeg-rank'] 15.1s
sub-03 run 1, 64 channels; singular values over the largest, last six: [4.11e-03 3.74e-03 3.62e-03 4.27e-09 3.32e-09 3.09e-09]
epochs of every subject: channels minus rank {3: 22, 2: 1} (directions: subjects); largest dropped 1.2e-08, smallest kept 1.7e-03 of the largest singular value
['Preprocessing of the EEG signals was performed using Matlab (Mathworks, Natick, MA). EEG signals recorded inside an MR scanner are contaminated with gradient artifacts and ballistocardiogram (BCG) artifacts due to magnetic induction on the EEG leads. To correct for gradient-related artifacts, we constructed average artifact templates from sets of 80 consecutive functional volumes centred on each volume of interest,

##### c015 tags=['claim:link-design'] 0.0s
##### c034b tags=['claim:fig2a-peak-time'] 0.0s
adopted decoder, leave-one-out values used against refitting every fold, at the peak window and at 100, 500 and 900 ms of each subject:
  windows 92 ; largest difference in Az 0.0002, at the peak windows 0.0002; largest difference in one trial's y 0.008 (SD of y 1.14 on average)
windows of 111 in which the fit or a fold did not converge (separable trials), stimulus-locked:
  samples      0 of 2553; by subject {}
  mean         78 of 2553; by subject {9: 11, 11: 11, 13: 31, 15: 21, 17: 1, 21: 3}
  mean, ridge  0 of 2553; by subject {}

##### c035 tags=['claim:fig2a-peak-time'] 0.0s
subjects whose groups differ between O2 a and b: 0
group sizes (Low, Medium, High): {2: [64, 75, 162], 3: [172, 61, 79], 4: [50, 86, 182], 5: [85, 94, 127], 6: [87, 110, 116], 7: [100, 107, 99], 8: [113, 94, 107], 9: [52, 137, 101], 10: [113, 124, 72], 11: [51, 143, 124], 12: [66, 69, 174], 13: [82, 150, 69], 14: [71, 107, 122], 15: [83, 162, 62], 16: [67, 112, 118], 17: [68, 126, 109], 18: [51, 71, 169], 19: [147, 82, 72], 20: [54, 96, 152], 21: [91, 159, 68], 22: [
            reading  n  peak ms      SD  min  max  Az at peak  Az>.5  RT minus peak  gap SD  not
[... 154 more lines not kept]
```

```
##### c018 tags=['claim:link-dryad-behaviour'] 0.5s
deposited subjects that match exactly one subject by rating and accuracy: 24 of 24; same order: True
largest RT difference (ms): 0.0 ; trials 7377 deposited, 7377 valid here

Recomputed at the authors' windows against deposited (r over trials for y, over windows for Az; deposited Az has no value below 0.5 ):
 subject  r_y  r_Az   Az  Az_deposited  same_groups  r_alpha
       3 1.00  0.97 0.57          0.58         1.00     0.26
       5 1.00  1.00 0.62          0.62         1.00     0.64
       6 1.00  0.98 0.64          0.64         1.00     0.23
       8 1.00  1.00 0.60          0.60         1.00     0.67
      12 1.00  1.00 0.73          0.72         1.00     0.81
      15 1.00  1.00 0.60          0.60         1.00     0.51
      17 1.00  0.98 0.64          0.64         1.00     0.65
      19 1.00  0.96 0.61          0.61         1.00     0.40
      20 1.00  0.97 0.69          0.69         1.00     0.38
      24 1.00  1.00 0.61          0.61         1.00     0.30
{'r_y': 0.945, 'r_Az': 0.889, 'Az': 0.62, 'Az_deposited': 0.632, 'same_groups': 0.993, 'r_alpha': 0.535}

##### c021 tags=['claim:behaviour-rt-accuracy'] 0.0s
##### c051 tags=['claim:out-of-sample-agreement'] 0.6s
[... 190 more lines not kept]
```

**Agent**

Both dry runs are done. The decoder fix does move some EEG results near their limits, so I need the exact criteria for those. I'm also running the fMRI notebook's group-level cells on the saved maps.

**Agent calls Bash**

```bash
P=executed/gherman-2018/.venv/bin/python; sed -i 's/^import sys,os,json/import sys,os,gc,json/' $TMPDIR/w/devrun.py; date -u; (time $P $TMPDIR/w/devrun.py fmri.ipynb) 2>&1 | tail -5; date -u; grep "^#####\|ERROR" $TMPDIR/w/dev_fmri.ipynb.txt | awk '{print $2,$NF}' | tr '\n' ' '
```

**Agent calls Bash**

```bash
for c in component-autocorrelation fig2g-repeat-same-direction repeat-no-overall-effect repeat-no-effect-opposite-direction fig2s1-rating-locked fig3d-model-neural-confidence mediation; do echo "== $c"; awk -v c="- id: $c" '$0==c{p=1;print;next} /^- id:/{p=0} p' claims/gherman-2018.yaml | sed -n '/expected:/,$p' | grep -v "^  statistics" ; done | cut -c1-200
F=$TMPDIR/w/dev_behaviour_eeg.ipynb.txt; sed -n '/^##### c067/,/^##### c072/p' $F | sed -n '22,200p' | cut -c1-260; sed -n '/^##### c072/,$p' $F | cut -c1-260 | grep -v "median R per subject"
```

```
Thu Dec 31 19:28:07 UTC 2026

real	5m8.011s
user	8m3.292s
sys	2m24.907s
Thu Dec 31 19:33:15 UTC 2026
c001 20.3s c002 0.1s c003 2.3s c005 33.1s c006a 2.7s c006b 0.2s c008 131.8s c010 12.6s c011 5.3s c014 18.9s c015 5.3s c015b 17.2s c016 0.9s c019 2.7s c020 2.3s c021 0.6s c022 0.6s c025 1.9s c028 0.8s c031 0.3s c032 0.6s c035 3.7s c036 0.2s c039 22.0s c042 3.6s c043 1.7s c046 15.6s
```

```
== component-autocorrelation
  expected:
    quantity: subject-averaged R2 of the five-lag regression of y_CONF
    value: 0.03
    tolerance: 0.005
  criterion: As ratings-autocorrelation, on y_CONF, with the readings of O9. The tolerance is half a unit
    of the printed precision, as 10% would be finer than the paper prints. Reproduced when within
    tolerance under one reading.
  depends_on:
  - fig2a-peak-time
== fig2g-repeat-same-direction
== repeat-no-overall-effect
== repeat-no-effect-opposite-direction
== fig2s1-rating-locked
== fig3d-model-neural-confidence
  expected:
    quantity: percentage bend correlation over subjects of the correct minus error differences in
      y_CONF and delta-e
    value: 0.48
    tolerance: 0.048
[... 159 more lines not kept]
```

**Agent calls Bash**

```bash
for c in ratings-autocorrelation fig2g-repeat-same-direction repeat-no-overall-effect repeat-no-effect-opposite-direction fig2s1-rating-locked fig2d-correct-above-error fig2b-medium-between; do echo "== $c"; awk -v c="- id: $c" '$0==c{p=1;print;next} /^- id:/{p=0} p' claims/gherman-2018.yaml | sed -n '/criterion:/,/depends_on/p'; done
F=$TMPDIR/w/dev_fmri.ipynb.txt; sed -n '/^##### c006b/,/^##### c008/p;/^##### c010/,/^##### c016/p' $F | cut -c1-260 | sed 's/^ \{6,\}//' ; sed -n '/^##### c005/,/^##### c006a/p' $F | tail -8 | cut -c1-500; grep -n "O5a\b.*(a)" -A0 $TMPDIR/w/dev_behaviour_eeg.ipynb.txt | head -2; sed -n '/^##### c060/,/^##### c063/p' $TMPDIR/w/dev_behaviour_eeg.ipynb.txt | grep -A1 "^[Oad]" | cut -c1-200
```

```
== ratings-autocorrelation
  criterion: Per subject, a linear regression of the rating on the ratings of the five preceding
    trials (five predictors and an intercept), with the readings of O9; R2 averaged over subjects.
    Reproduced when the mean is within tolerance under one reading.
== fig2g-repeat-same-direction
  criterion: Per subject, y_CONF in three equal bins. Within each bin the excess of correct or error
    trials is removed at random, 500 times (Methods), and the probability that the next choice is the
    same is averaged over the 500 draws. The Methods say that "average y CONF values" are reported; the
    code's P_repeat field, bins by permutations, shows that the probability is averaged. One-way
    repeated measures ANOVA over bins, then paired t-tests with Bonferroni correction for three
    pairs (the post-hoc test is not named). Open, with readings. The bins are made (a) over all
    valid trials or (b) over the trials followed by the same direction only. A pair is (i) two
    adjacent presented trials of a run, both valid, or (ii) two consecutive valid trials of a run.
    With (a), correct and error trials are made equal in number (1) among the trials of the bin
    that enter the probability or (2) among all trials of the bin, before those followed by the
    same direction are taken. Reproduced when the ANOVA has p < 0.05 and High exceeds Low with
    corrected p < 0.05; partially reproduced when only the ANOVA holds with High above Low.
  depends_on:
== repeat-no-overall-effect
  criterion: A claim of absence, judged on the ANOVA of fig2g-repeat-same-direction over all pairs of
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
F=$TMPDIR/w/dev_fmri.ipynb.txt; sed -n '/^##### c019/,/^##### c039/p' $F | cut -c1-330 | sed 's/^ \{6,\}//'
```

```
##### c019 tags=['claim:fig5-vmpfc'] 2.7s
map found which  clusters  largest Z near peaks  r with deposit
adopted cba   0/1     .         0        0          1.2            0.19
aaa   0/1     .         0        0          1.7            0.35
aab   0/1     .         0        0          1.7            0.34
aba   0/1     .         0        0          1.7            0.35
abb   0/1     .         0        0          1.7            0.33
baa   0/1     .         0        0          1.4            0.35
bab   0/1     .         0        0          1.3            0.34
bba   0/1     .         0        0          1.4            0.34
bbb   0/1     .         0        0          1.3            0.33
caa   0/1     .         0        0          1.2            0.19
cab   0/1     .         0        0          1.6            0.23
cbb   0/1     .         0        0          1.6            0.22
window by O5b, cba   0/1     .         0        0          1.6            0.24
window by O5b, aaa   0/1     .         0        0          2.2            0.39
window by O5c, cba   0/1     .         1      272          0.9            0.07
window by O5c, aaa   0/1     .         1      202          1.4            0.23
window by O5d, cba   0/1     .         0        0          1.2            0.20
window by O5d, aaa   0/1     .         0        0          1.8            0.35
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
F=$TMPDIR/w/dev_fmri.ipynb.txt; sed -n '/^##### c039/,$p' $F | cut -c1-330 | sed 's/^ \{6,\}//' | grep -v "O8[ab] [abc]\{3\}"; ls $TMPDIR/w/fig_*; date -u
```

```
##### c039 tags=['claim:fig5s4-separate-phase-glms'] 22.0s
(A) y_CONF, decision model
map found which  clusters  largest Z near peaks  r with deposit
caa   0/1     .         0        0          1.0            0.15
aaa   0/1     .         0        0          1.5            0.33
aab   0/1     .         0        0          1.6            0.35
baa   0/1     .         0        0          1.1            0.33
bab   0/1     .         0        0          1.3            0.35
cab   0/1     .         0        0          1.6            0.32
deposited map   1/1     +         3      820          3.4            1.00
(B) Ratings_DEC, decision model
map found        which  clusters  largest                                    Z near peaks  r with deposit
caa  8/12 +++++.+.++..         6    22475 5.7 4.7 4.4 4.0 4.6 2.5 2.7 2.2 4.8 3.6 2.8 2.5            0.73
aaa 11/12 +++++++.++++         6     8557 5.5 5.0 3.8 3.8 3.7 4.0 3.8 3.6 3.8 4.0 4.6 3.1            0.76
aab 11/12 +++++++.++++         8     6857 5.5 5.1 3.8 3.8 3.8 3.9 3.8 3.2 3.9 3.8 4.6 3.0            0.75
baa 11/12 +++++++.++++         4    11361 5.5 5.0 3.7 4.0 3.9 4.1 3.8 3.6 3.8 4.1 4.6 3.1            0.76
bab 11/12 +++++++.++++         5    14018 5.5 5.0 3.8 4.0 4.0 4.0 3.9 3.2 3.8 3.8 4.6 3.0            0.74
cab  9/12 +++++++.+.+.         2    22149 5.5 4.7 3.8 3.6 4.1 3.1 3.1 3.0 4.6 2.1 4.1 2.4            0.75
deposited map 12/12 ++++++++++++        10     5389 4.8 4.3 4.2 3.9 4.1 4.0 3.3 3.7 4.0 3.2 4.1 3.4            1.00
(C) ratings, rating model
[... 94 more lines not kept]
```

## Prompt

This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.


Summary:
## 1. Primary Request and Intent
I am the **author** of reproduction attempt `gherman-2018-01` (entry `entries/gherman-2018`) in the reproduction registry at ` (branch `attempt/gherman-2018`). This run is the **revision after verifier round 1** (`author-revise-1`), following docs/protocol.md step 6 ("Hand over for verification"). Report: `transcripts/gherman-2018/verifier-1-report.md`.

The user's explicit demands (from the only task message):
- For each point in the report: fix what it found or say why not; add any output it asked for. Where it disagrees with an outcome, change the outcome and say why, or keep it and record the disagreement. (Round 1: outcomes MAY change; the `proposed` mechanism is only for round 2.)
- Re-run with `python tools/entry.py all entries/gherman-2018` and make every conclusion match the new numbers.
- Record the round under `verifications` in `attempts/gherman-2018-01.yaml`: for each claim `claim`, `agrees`, `outcome` (the one the verifier would give), `reason` in its own words (quote/closely paraphrase, add nothing), and `response` (what I changed). `findings` under the round is only for round 2.
- Keep the record's findings in order; add new ones at the end.
- Do not commit or push (the workflow does).
- Do not change a claim's statement, expected values or criterion. Take missing method details from the paper with citation. Where the verifier reports a place where the claims file misreads the paper, add it to `questions/gherman-2018.yaml` (file does not exist yet) as a question for a reader. Unreasonable assumptions: revise, or block as `methods_underspecified`.
- Prose plain: **no em dashes, never the word "robustly-hyphen issue" aside, specifically never the word "rather"**; YAML plain scalars must not contain ": ".
- Final message: a short report of what changed in the outcomes, what I added or corrected, anything not done and why.
- Run every command in the foreground and wait; time on a subset before anything long.
- Time: run started 17:10 UTC, is stopped at **22:10 UTC**; at **21:25 UTC stop analysing and finish** (record untested claims as blocked `too_large`, write the record, run the entry's checks). Check with `date -u`.

System-level nags seen (from system, repeated): make slow commands finish sooner, run independent parts in parallel, keep check/measure scripts to about a minute unless longer is needed for reliability, without skipping checks or overloading the machine; keep the user updated when there is something to tell.

## 2. Key Technical Concepts
- Protocol `pilot-20`; outcomes reproduced / partially_reproduced / not_reproduced / blocked; `assumed: true`, `deviations`, `measured`, `notes`, `seed_sensitive`, findings (`kind`, `about`, `severity`, `notebook`, `output` tag). README and notebook summary must carry: "A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method." Each notebook under 60 min in my own run (verifier margin 80). Notebooks are committed without outputs. Result cells end with "**Result: ...**" and every number must be printed above.
- EEG decoder: logistic High vs Low, 60 ms windows; readings O2 (a=b here), O3/O4 (`samples` adopted, `mean`, `mean, ridge`), O5 (a adopted, b, and my new c and d). GLM readings named by O10/O11/O12; adopted `cba`; criterion-fixed `aaa` for vmpfc-not-in-ratings, rating-phase-no-vmpfc, regressor-vif.
- `tools/entry.py`: `check`, `run`, `all`, `lock`, `handover`, `hash`; the stamp hash covers every file of the entry, so any edit (even markdown) makes the next run real. Hence the plan: obtain final numbers from dev runs first, write all prose, then do ONE final `all` run whose numbers should be identical (everything now deterministic).

## 3. Files and Code Sections
**All edits so far are uncommitted, made by me, in `entries/gherman-2018/`** (backup of the entry just before the notebook-code edits: `$TMPDIR/w/entry_before_nb`). `$TMPDIR` = `/tmp/claude-1001`.

- `entries/gherman-2018/confeeg.py` (edited):
  - `_irls`: stops when mean loss <= `SEPARABLE = 1e-3` per example (ok=False) so separable fits have a like scale.
  - `signal_space(*epochs)` / `project(x, V)`: removes empty channel directions (singular value < 1e-5 of the largest) before decoding; `out["rank"] = [rank, largest dropped, smallest kept]`. `at_window(x, groups, centre, sensors, **how)` computes the forward model at the sensors.
  - `fit_window(..., steps=3, settled=0.02)`: `average=True` refits every fold by `loo_refit` (batched damped Newton; ridge escalates until fit and all folds converge); `average=False` chord Newton steps (float32 gradient) and any fold whose y still moves >= `settled` in the last step is refitted exactly; `at_window` uses steps=6, settled=0.001.
  - `loo_exact(x, lab)` rewritten (warm-started exact refit); `loo_check(...)` gives `out["loo"]` at the peak and at 100, 500, 900 ms (tuples centre, Az used, Az refit, largest dy, SD y).
  - `az_curve` returns (Az, boolean `bad` per window); `known=` lets ridge reuse the unpenalised curve where it converged; stimulus and prompt curves now use the same number of steps (3); shuffled threshold still a single step.
  - `peak(z, mean_rt, reading)` with a, b, **c** (one limit for all: window ends 100 ms before the group mean RT, `GROUP_RT = 994`, centre <= 864) and **d** (no limit within 1000 ms); `READINGS` has O5 "abcd".
- `entries/gherman-2018/conffmri.py` (edited): registration seeded via `ants.config._random_seed = seed` (antspyx ignores `random_seed` argument), N4 `shrink_factor=3`; `register` returns `t1` and per-run `epi` in MNI; CORTEX gains "frontal orbital" [33], "frontal medial" [25]; `columns` adds `missed_dot`, `missed_rat` (stimuli/prompts belonging to no valid trial, only when there are any); `model("full_m")`; plan gains y_c, y_d, full_m variants (y with rdec/rrat; y_w_s; y_dep_s); PPI docstring says centrings i and ii are one model.
- `entries/gherman-2018/behaviour_eeg.ipynb` (code cells edited, **prose NOT yet updated**): new cells `c012b` (tag `finding-eeg-rank`), `c034b` (tag claim:fig2a-peak-time: LOO check, convergence counts, defines `label`); `c035` rule table with four limits; `c042` extra lines restricted to earlier windows.
- `entries/gherman-2018/fmri.ipynb` (code cells edited, **prose NOT yet updated**): `c001` imports ndimage; `c003` y_c/y_d amps, subject 1 fit keys; new `c006a` (registration overlays all 24 subjects plus detail for subjects 6 and 9), `c006b` (coverage/signal table); `c008` mask from a model without EEG amplitudes, extra group jobs (rating model with 24 subjects; full rdec/rrat without subjects 6 and 11); `c010/c011/c014/c015` rows via `MORE`; new `c015b` (outcome per reading for the four ratings claims); `c019` variants (O5c, O5d windows, missed trials apart); `c025` 4-decimal Z and distance to nearest cluster; `c039` 24-subject rows for part C; `c046` prints that i and ii agree.
- `entries/gherman-2018/README.md`, `entry.yaml` (runtime_minutes 15 and 28 need updating, about 45 and 42), `attempts/gherman-2018-01.yaml` (902 lines; no `verifications` yet): **not yet edited**.
- Helper scripts in `$TMPDIR/w/`: `nb1.py` (load/save/cell/src/put/rep/new functions for notebook JSON editing; use `from nb1 import *`, `D='entries/gherman-2018/'`), `nb_code.py` (already applied; do not re-run), `devrun.py <notebook> [cellids]` (runs a notebook on cached results, writes `$TMPDIR/w/dev_<notebook>.txt` and `fig_<cell>_<n>.png`), `run_eeg.py` (caches `eeg{s}.pkl`), `run_fmri.py` (caches `sub{s}.pkl`), `sum.py`, `meta.pkl`. Python: `executed/gherman-2018/.venv/bin/python`.
- Schema for a verification round (attempt.schema.json): required `date`, `kind` (agent), `by`, `results`; optional `reviewed`, `findings`; each result: `claim`, `agrees`, `reason`, `response`, `outcome`. Example wording in `attempts/abramson-2023-01.yaml` line 321: `by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)`, `reviewed: 'Round 1: the executed notebook with the conclusion cells and the summary removed, the helper module, the claims file and the paper. ...'`.
- Question file format (e.g. `questions/adams-2017.yaml`): header comment, `dataset: openneuro:ds002739`, `paper: doi:10.7554/elife.38293`, `questions:` list with `claim`, `asked`, `question`, `passage`, `why`.

## 4. Errors and fixes
- **Verifier B1 (invalid O4b LOO)**: fixed by exact batched refitting.
- **New bug found by me, not in the verifier's report**: the deposited EEG has 3 linearly dependent channel directions (2 in one subject); the unpenalised decoder gave them weights ~7e4 which amplified single-precision rounding into LOO values, adding noise to Az curves and moving peaks (e.g. subject 4 180 ms to 550 ms, authors 560). Fixed by `signal_space`.
- **Second bug**: folds without an outlying trial diverged under undamped Newton steps (subject 9, y off by 413). Fixed by the `settled` refit.
- **Registration was never seeded** (antspyx swallows `random_seed`); now deterministic via `ants.config._random_seed` (checked: identical hashes for SyN pipeline and for Rigid across two runs each).
- `missed_rat` IndexError: trials without a choice have no rating prompt; now matched by time (check over 48 runs: dots = valid + missed and prompts likewise exactly; three runs have no missed trials: 4-2, 11-2, 21-2).
- devrun harness name collisions fixed by wrapping in a function.
- One transient bwrap "config.worktree.lock" sandbox error; retry worked.

## 5. Problem Solving / checks run and results
- LOO used vs exact refit over 92 windows (23 subjects x 4): largest Az difference 0.0002, largest y difference 0.008 (SD of y 1.14): PASS. `loo_refit` vs exact for averaged decoder: differences ~1e-9: PASS.
- Not converged windows: samples 0 of 2553; mean 78 of 2553 (subjects 9:11, 11:11, 13:31, 15:21, 17:1, 21:3); ridge 0.
- Rank: channels minus rank 3 in 22 subjects, 2 in one (subject 14); largest dropped 1.2e-8, smallest kept 1.7e-3.
- Dev run of behaviour_eeg.ipynb: no errors (race cell 1142 s). Dev run of fmri per-subject step: 34 min for 24 subjects, max ~2.8 GB per process; dev run of fmri.ipynb group cells: no errors, 5 min. **Its output `$TMPDIR/w/dev_fmri.ipynb.txt` has NOT been read yet; neither have the figures `fig_c006a_*.png` etc.**
- `tools/entry.py check` and the final `all` run have NOT been run yet.

**New EEG numbers (dev = expected final)**, adopted O2a samples O5a, n = 23:
- fig2a-peak-time: 509 ms (SD 277); O5b 538, O5c 520, O5d 587; mean 460/481/435/524; ridge 457/479/433/493. All outside 708±70.8 with valid decoders: **not_reproduced** stays. Az at peak 0.630, >0.5 in 23, above threshold in 12 of 23 (thresholds 0.601 to 0.645); RT minus peak 495 (SD 324); authors' windows Az 0.620 vs deposited 0.632. Authors' own curves: O5a 598 (10 of 24), O5b 598 (11), O5c 553 (8), O5d 672 (11). Their windows ending later than 100 ms before own mean RT: 4, 11, 17, 18, 22; later than 864 ms: 12, 15, 16, 18, 19, 20. Mean RT minus window end: 465/436/454/387 (a to d), 263 authors' windows, 257 deposited.
- link-dryad: r_y 0.945 mean, r_Az 0.889 (was 0.94/0.853), Az .620 vs .632, r_alpha .535 (get the range of r_y from the dev file).
- fig2a-topography: adopted 3 (norm: P8, C1, CP4) and 5 (max); all `samples` readings 3 to 5; mean/ridge 1 to 3; authors' windows 9 and 8; 5.8 expected by chance. By the criterion (>= 3) now **reproduced** (changed from partial; weak because chance is above the pass mark; assumed).
- fig2s1: stimulus max 0.5560 at 980 ms vs prompt 0.5331 / 0.5389; up to 900 ms 0.5377 at 560 (between the two); windows ending before own mean RT max 0.5337 at 530 ms; mean 0.5446 vs .5326/.5367; ridge .5438 vs .5327/.5367; deposited .577 vs .541. reproduced, margin comes from late windows (B6).
- fig2b: -0.408, 0.538, 1.193; p 7.8e-12 (Med-High), 4.8e-11 (Med-Low), 23 of 23. mean decoder p .064/.13, ridge .044/.086. Out of sample: 0.211, 0.538, 0.778; p 8.5e-8, 3.9e-6 (O8b 9e-8, 3.9e-6), 21 of 23; mean/ridge not significant. Correct only: -0.377, 0.551, 1.196; p 3.3e-10, 1.3e-11 (23 of 23). Error only: -0.438, 0.530, 1.205; p 6.6e-7, 1.4e-8 (22 of 23); fewest error trials 18, 7, 5. All reproduced.
- out-of-sample-agreement: R 0.883 (Spearman 0.873; all trials 0.933); mean .846, ridge .844 (now all within tolerance except check lower limit .837): reproduced.
- fig2c: t(22) = 6.80 raw, 7.10 z; positive in 22; all readings positive with p <= 2.8e-5: reproduced. fig2d: 0.647 vs 0.227, t(22) = 7.38, p 2.2e-7, 22 of 23; mean p .099, ridge p .092: reproduced.
- yconf-rating-correlation: 0.396 (SD 0.071), Spearman 0.442; Pearson range .376 to .404: reproduced.
- component-stimulus-duration: -0.1225 Pearson, -0.1291 Spearman: partial; O5b Spearman -0.1357, O5d -0.1381/-0.1425 are inside the tolerance; O5c -0.1276/-0.1340; authors' windows -0.156/-0.155.
- component-autocorrelation: adopted O9a **0.0248**, just below 0.025 (tolerance 0.03±0.005; "Reproduced when within tolerance under one reading", no partial rule given); O9b/c 0.0201; O5b 0.0260, O5c 0.0237, O5d 0.0260, mean O5a 0.0252. The adopted reading now fails by 0.0002, so the outcome has to be **decided** (strictly not reproduced under the adopted window; readings disagree; expected with no relation ~0.021). State the closeness.
- fig2f alpha: +0.0823 (SD .271), p = 0.159 (O13a): reproduced; O13b p = .043; O5c p = .028; O5d O13b .028; authors' windows .187.
- component-identical-blocks: R 0.0001 (CI -0.036 to 0.036), p = 0.998; no reading below .05 (lowest .066): reproduced.
- fig2g: 0.550, 0.530, 0.581; F(2,44) = 2.95, p = 0.063; low-high p .666, medium-high .138; six ways ANOVA p .063 to .321; five seeds p .058 to .071, low-high .657 to .697; mean/ridge O5a F 5.24/5.78, p .009/.006, low-high .046/.050; deposited P_repeat F 5.89; deposited y F 3.03 p .058. **Criterion text not yet read this session: read it in claims/gherman-2018.yaml to set the outcome (was partial with ANOVA p .002; probably now not_reproduced or partial).**
- repeat-no-overall-effect: F 0.87, p .426 (seeds .381 to .426); all readings n.s.; authors' windows p .047, deposited y .015: reproduced. repeat-no-effect-opposite: F 0.07, p .935 (seeds .935 to .955), all n.s.: reproduced.
- fig3b (0.752; seeds .721 to .754) and fig3c (0.969) unchanged. fig3d: median R 0.140 (-0.172 to 0.349), p .422; seeds .139 to .180: not_reproduced. mediation: ab 0.0126, p .316 (BC), .384 (percentile); path a p .388, path b p .0007; seeds BC p .316 to .585: not_reproduced.
- Behaviour claims unchanged from before.

**fMRI context**: verifier's stored-output numbers were fig4a 7/12 (cba) vs 12/12 (aaa); neg 4/5 vs 1/5; fig4b 23/25 vs 18/25; pos 4/5 vs 2/5; vmpfc sphere Z 2.57 aaa; PPI a 3/4, c 1/4, d 3/4. Earlier unseeded passes for vmpfc-not-in-ratings: 0 (Z 2.56), 3 overlapping voxels, 0 (Z 2.57). New numbers come from the dev output; outcomes must follow them (criteria: fig4a >=9/6; neg >=4/3; fig4b >=19/13; pos >=4/3; ppi 4 / 2-3; vmpfc no overlap in either model under aaa).

**How to answer the remaining report points**
- B2: state both outcomes for the four ratings claims (cell c015b); say O10c rests on the authors' deposited ratings regressor (r 0.997) as well as on -0.13, that using -0.13 is circular for fig5s3; delete the statement that the choice was made before any group map (cannot be shown).
- B3: unrounded Z, distance to nearest cluster, fragility and `aaa` vs `cba`; say it is not evidence of absence.
- B4: seed sphere is my assumption (criterion gives no fallback); centrings i and ii are one model; outcome depends on voxel choice.
- B5: group-level O5 readings c and d added; the VMPFC effect depends on coding missed trials as lowest confidence (shifted y); full_m variant makes a shift irrelevant (algebraically the same as unshifted) and shows whether missed trials drive it. Add a question to `questions/gherman-2018.yaml` on O5/M4 ("ending, on average, at least 100 ms ... prior to subjects' mean response times", Figure 2 legend).
- B6 output added; B7 keep partial and record; B8 convergence printed; B9 disclosed; B10 24-subject part C added; B11 results without subjects 6 and 11 added, state unconfirmed identity.
- C: overlays, coverage, missed trials, unrounded Z added; when `cba` was chosen cannot be shown. Five registration seeds not run in the notebook (each adds ~9 min or more); say so. Subject 1's deposited amplitudes no longer enter the mask.

## 6. All user messages
- The single task message (system reminders with git status and attribution, then the instructions summarised in section 1). No other user-role task messages; later interjections were system reminders (keep user updated; make slow commands finish sooner; task tools reminder; files changed on disk notes).

Security-relevant constraints in force (verbatim where given):
- "Do not commit or push: the workflow commits your changes."
- "do not change a claim's statement, expected values or criterion"
- System rules: "Never include the user's name, project, email address or other personal details in requests to outside services"; default to sandboxed commands, no `dangerouslyDisableSandbox` unless sandbox-caused failure is evident; use `$TMPDIR`, not `/tmp` directly; never stage, delete or git-ignore sandbox placeholder files; use they/them for people whose pronouns are not stated.
- "Before deleting something you didn't create, look at what it contains, and ask first if it holds anything the user didn't mention. Still ask for authorization when you normally would".

## 7. Pending Tasks
1. Read `$TMPDIR/w/dev_fmri.ipynb.txt` (use Read or sed in pieces under 30 KB) and view the `fig_c006a_*.png` overlays; read the fig2g criterion.
2. Decide outcomes (topography to reproduced; component-autocorrelation; fig2g; any fMRI changes).
3. Update all markdown (Result cells, readings text with O5c/d, decoder description, dataset notes, summaries, differences from the paper) in both notebooks, README.md table/text, entry.yaml runtimes. Fix stale statements such as "The choice was made before any group map was computed", "The registration does not repeat to the last digit", LOO description, "Leave-one-out weights come from Newton steps".
4. Final run: `python tools/entry.py all entries/gherman-2018` (estimate ~43 min EEG + ~42 min fMRI = ~85 min; must start by about 20:00 to 20:10 UTC). While it runs, or before it, write the record (issue parallel tool calls), but do not touch files in the entry directory during the run.
5. Update `attempts/gherman-2018-01.yaml`: outcomes, notes, measured, deviations (peak limits, exact refits, signal space, seeded registration, assumption basis for cba, seed), findings (update numbers in the existing ones in place; append new minor finding on linearly dependent EEG channels, `metadata_insufficient` or `other`, about data, `behaviour_eeg.ipynb`, `finding-eeg-rank`; finding 6 methods question extended to the "on average" reading), and `verifications` round 1 with all 46 claims (verifier outcomes: 29 reproduced, 7 partial, 10 not; it agreed with all of my then outcomes, compare each).
6. Write `questions/gherman-2018.yaml`.
7. Run `python tools/entry.py check entries/gherman-2018`, confirm the executed copies match the prose, then the short final report.

## 8. Current Work
At 19:33 UTC the dev run of `fmri.ipynb` on cached per-subject results finished without errors, and the EEG dev outputs had just been read. Prose, record, README and questions are all still in their round-1 state.

## 9. Optional Next Step
Check `date -u`, read `$TMPDIR/w/dev_fmri.ipynb.txt` and the fig2g criterion, then write the notebook prose quickly so that the final `python tools/entry.py all entries/gherman-2018` starts by about 20:00 to 20:10 UTC. This follows the user's instruction: "Re-run the entry with `python tools/entry.py all entries/gherman-2018` and make every conclusion match the new numbers."

If you need specific details from before compaction (like exact code snippets, error messages, or content you generated), read the full transcript at: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b822ee9-d428-45ae-9f0d-46fc639ff7d9.jsonl
Continue the conversation from where it left off without asking the user any further questions. Resume directly — do not acknowledge the summary, do not recap what was happening, do not preface with "I'll continue" or similar. Pick up the last task as if the break never happened.

The messages after this summary are the most recent messages from before compaction, kept verbatim. The summary was written without seeing them, so something it says has not happened yet may already have happened in them.

**Agent**

I have the new fMRI numbers. Next I'll go through the existing prose so I can update it.

**Agent calls Bash**

```bash
date -u; cat $TMPDIR/w/nb1.py | head -60; executed/gherman-2018/.venv/bin/python - <<'E'
import json
d=json.load(open('entries/gherman-2018/behaviour_eeg.ipynb'))
for c in d['cells']:
    if c['cell_type']=='markdown': print('#####',c['id'],c['metadata'].get('tags'));print(''.join(c['source']))
E
```

```
Thu Dec 31 19:34:36 UTC 2026
import json
def load(p): return json.load(open(p))
def save(nb,p): json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
D='entries/gherman-2018/'
def cell(nb,i): return next(c for c in nb['cells'] if c.get('id')==i)
def src(c): return ''.join(c['source'])
def put(c,s): c['source']=s.splitlines(True)
def rep(nb,i,a,b):
    c=cell(nb,i); s=src(c); assert s.count(a)==1,(i,s.count(a),a[:60]); put(c,s.replace(a,b))
def new(nb,after,i,kind,s,tags=None):
    if any(c.get('id')==i for c in nb['cells']): nb['cells']=[c for c in nb['cells'] if c.get('id')!=i]
    k=next(n for n,c in enumerate(nb['cells']) if c.get('id')==after)
    c=dict(cell_type=kind,id=i,metadata={'tags':tags} if tags else {},source=[]); put(c,s)
    if kind=='code': c.update(execution_count=None,outputs=[])
    nb['cells'].insert(k+1,c)
##### c000 None
# Confidence in perceptual decisions: behaviour, EEG and the race model

Gherman S, Philiastides MG (2018) Human VMPFC encodes early signatures of confidence in perceptual decisions. *eLife* 7:e38293, [doi:10.7554/elife.38293](https://doi.org/10.7554/elife.38293), tested on [OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0 (doi:10.18112/openneuro.ds002739.v1.0.0). This is the first of two notebooks. `fmri.ipynb` holds the 16 fMRI claims.
[... 243 more lines not kept]
```

**Agent calls Bash**

```bash
executed/gherman-2018/.venv/bin/python - <<'E'
import json
d=json.load(open('entries/gherman-2018/fmri.ipynb'))
for c in d['cells']:
    if c['cell_type']=='markdown': print('#####',c['id'],c['metadata'].get('tags'));print(''.join(c['source']))
E
```

```
##### c000 None
# Confidence in perceptual decisions: fMRI

Gherman S, Philiastides MG (2018) Human VMPFC encodes early signatures of confidence in perceptual decisions. *eLife* 7:e38293, [doi:10.7554/elife.38293](https://doi.org/10.7554/elife.38293), tested on [OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0 (doi:10.18112/openneuro.ds002739.v1.0.0). This is the second of two notebooks. `behaviour_eeg.ipynb` holds the behaviour, the EEG and the race model, and the checks of the EEG files.

Version. The paper names OpenNeuro ds001512, which the archive no longer lists. ds002739 is the same dataset uploaded again, and 1.0.0 is its only snapshot. Files are streamed from the addresses pinned to that snapshot.

Text. The claims were written from the PubMed Central full text and supplementary file 1. Codes such as M6 (a method) and O10 (a detail the paper leaves open, with its readings) refer to the opening comment of `claims/gherman-2018.yaml`, which cites the passages.

Outside inputs. The MNI152 template and the Harvard-Oxford atlas of FSL, from TemplateFlow. The authors' Dryad deposit (doi:10.5061/dryad.3dn0045, open copy at Zenodo 4976944) holds their amplitudes and group maps. These are used for variants and for comparison, never for an outcome.

| Claims in this notebook | Status |
|---|---|
| fig4a-ratings-positive-decision, ratings-negative-decision, fig4b-ratings-negative-rating-phase, ratings-positive-rating-phase | tested |
| fig5-vmpfc, fig5-precentral, vmpfc-not-in-ratings, fig5s1-pcc-without-ratings, rating-phase-no-vmpfc, fig5s2-rating-phase-clusters | tested |
| fig5s3-regressor-correlation, regressor-vif | tested |
| fig5s4-separate-phase-glms, fig5s5-out-of-sample-regressor, response-regressor-control, fig6-ppi | tested |

No claim is blocked. The group maps have 23 subjects, because the dataset has no EEG of subject 1 and every model but one needs it.
##### c004 None
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/gherman-2018/README.md entries/gherman-2018/entry.yaml
```

```
# Gherman and Philiastides (2018) from OpenNeuro ds002739

Tests the findings of [Gherman and Philiastides (2018)](https://doi.org/10.7554/elife.38293) on
[OPENNEURO:ds002739](https://openneuro.org/datasets/ds002739/versions/1.0.0), snapshot 1.0.0: the
behaviour, EEG and fMRI of 24 people who judged the direction of moving dots and rated their
confidence.

| Claim | Outcome |
|---|---|
| The dataset holds the 24 subjects with EEG and fMRI for both runs | Partially reproduced |
| The subjects are those of the authors' Dryad deposit, trial by trial | Reproduced |
| Response time and accuracy; use of the rating scale | Reproduced (2 claims) |
| Ratings follow accuracy and response time; they depend little on earlier ratings or on the stimulus | Reproduced (4 claims) |
| Confidence is best decoded 708 ms after the stimulus | Not reproduced (488 ms) |
| Centroparietal scalp map of the confidence component | Partially reproduced |
| Poor decoding locked to the rating prompt | Reproduced |
| Medium-confidence trials lie between Low and High: all, out of sample, correct only, errors only | Reproduced (4 claims) |
| Out-of-sample amplitudes agree with those of the full fit | Reproduced |
| Amplitudes follow accuracy and, moderately, the ratings | Reproduced (3 claims) |
| Amplitudes follow stimulus duration only weakly | Partially reproduced |
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,450p attempts/gherman-2018-01.yaml
```

```
schema_version: 3
id: gherman-2018-01
datasets:
  - archive: openneuro
    id: ds002739
    version: 1.0.0
    doi: 10.18112/openneuro.ds002739.v1.0.0
    relation: primary
paper: doi:10.7554/elife.38293
date: '2026-12-31'
entry: gherman-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 430 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 451,910p attempts/gherman-2018-01.yaml
```

```
<persisted-output>
Output too large (30.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5b822ee9-d428-45ae-9f0d-46fc639ff7d9/tool-results/bbvsyhyh1.txt

Preview (first 2KB):
    outcome: reproduced
    notebook: behaviour_eeg.ipynb
    output: claim:yconf-rating-correlation
    notes: Mean Pearson R 0.391 (SD 0.074). Over the readings of the decoder 0.372 to 0.397. Spearman
      0.442, outside tolerance.
    measured: 0.391
    deviations:
      - 23 subjects, not 24, because the dataset has no EEG of subject 1. Subject 2's EEG is read from
        the files named sub-01 (finding 1).
      - The EEG is taken as the authors preprocessed it (README of the dataset), so of M2 only the baseline
        is applied, and O6 has nothing to decide.
  - claim: fig4a-ratings-positive-decision
    outcome: partially_reproduced
    notebook: fmri.ipynb
    output: claim:fig4a-ratings-positive-decision
    notes: 7 of the 12 peaks are found in the adopted reading, both striatal and both orbitofrontal peaks,
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/gherman-2018/verifier-1-report.md
```

```
# Verifier report, round 1: gherman-2018 on ds002739 v1.0.0

There are 46 claims in the claims file. My outcomes are 29 reproduced, 7 partially_reproduced, 10 not_reproduced and 0 blocked.

"Adopted" means the author's readings: EEG `O2a samples O5a` and GLM `cba`. EEG claims have n = 23. Cell numbers are BE for `behaviour_eeg.ipynb` and FM for `fmri.ipynb`.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| link-design | partially_reproduced | 24 subjects, 2 × 160 trials, 0.0395 invalid. Subject 1's two runs have no usable EEG, which is within "up to three runs" (BE 8, 9, 15). Subject 2's EEG is present but misfiled. |
| link-dryad-behaviour | reproduced | 24 of 24 match on rating and accuracy, with an RT difference of 0 (BE 17). |
| behaviour-rt-accuracy | reproduced | 994.3 ms and 75.97%. |
| fig1b-full-scale | reproduced | 22 of 24 subjects used all nine ratings. |
| fig1c-confidence-accuracy | reproduced | R = 0.297, t(23) = 13.89. |
| fig1d-confidence-rt | reproduced | R = -0.268, t(23) = -7.79. |
| ratings-autocorrelation | reproduced | R² is 0.072, 0.064 and 0.064, all within 0.063 to 0.077. |
| ratings-identical-blocks | reproduced | R = 0.022, p = 0.247. |
| fig2a-peak-time | not_reproduced | Mean peak is 488 ms (O5a) or 506 ms (O5b) against 708 ± 70.8. The other decoder readings are unreliable (B1). |
| fig2a-topography | partially_reproduced | 2 centroparietal sites in the top 16 (adopted). O5b gives 3 to 4. About 5.8 are expected by chance, so even the pass mark of 3 is weak. |
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 462,690p attempts/gherman-2018-01.yaml
```

```
- claim: fig4a-ratings-positive-decision
    outcome: partially_reproduced
    notebook: fmri.ipynb
    output: claim:fig4a-ratings-positive-decision
    notes: 7 of the 12 peaks are found in the adopted reading, both striatal and both orbitofrontal peaks,
      [2, 36, 6], [-28, -18, 2] and [4, -102, 8]. With demeaned ratings and no derivatives 12 of 12 are
      found, with demeaned ratings and derivatives 4 or 5, with ratings as they are and derivatives 5.
      The amygdala or hippocampus, named in the text only, has 853 significant voxels. The authors' map
      gives 12 of 12 with this procedure and correlates with the adopted map at 0.70. Question for the
      paper's authors. Were the ratings centred, and were derivatives in the model?
    deviations:
      - 23 subjects, not 24, because the model needs the EEG and the dataset has none of subject 1.
      - Registration with ANTs (rigid EPI to T1, affine and nonlinear T1 to MNI152) in place of FLIRT
        boundary-based registration and FNIRT, as FSL cannot be installed in a locked Python environment.
        The registration does not repeat to the last digit, and counts can move by a peak between runs.
      - FSL's prewhitening, fixed effects and FLAME 1 are rewritten in conffmri.py. The noise model of
        a run is estimated once, from the main model without derivatives.
      - The paper's cluster size of 162 voxels is used. Its 200 permutations are not repeated (claims,
        M7).
      - Assumed, reading cba. O10 c, ratings and amplitudes as they are, because only this gives the paper's
[... 209 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 690,905p attempts/gherman-2018-01.yaml; awk '$0=="- id: component-autocorrelation"{p=1;print;next} /^- id:/{p=0} p' claims/gherman-2018.yaml; awk '$0=="- id: component-stimulus-duration"{p=1;print;next} /^- id:/{p=0} p' claims/gherman-2018.yaml; head -60 questions/adams-2017.yaml
```

```
this duration. O12 a, no derivatives, because the paper names none. All 12 readings are shown.
      - y_CONF is taken at the peak window of fig2a-peak-time, under the assumptions given there (O4 a,
        O5 a).
      - Regions from the Harvard-Oxford atlases at 25%, from TemplateFlow, hemispheres by the sign of
        x.
    assumed: true
  - claim: fig5s3-regressor-correlation
    outcome: reproduced
    notebook: fmri.ipynb
    output: claim:fig5s3-regressor-correlation
    notes: Mean R over 48 runs -0.129 with the ratings as they are and high-pass filtered regressors (O10
      c, ii), within tolerance. Unfiltered -0.064. Demeaned ratings give 0.467 and 0.409, which would
      count as highly correlated by the criterion's limit. The authors' deposited regressors, which leave
      out the rest breaks, give -0.182.
    measured: -0.129
  - claim: regressor-vif
    outcome: partially_reproduced
    notebook: fmri.ipynb
    output: claim:regressor-vif
    notes: Mean VIF 1.82 (SD 0.67) over the ten regressors and 1.87 with motion in the design, below 5
[... 260 more lines not kept]
```

**Agent calls Bash**

```bash
F=$TMPDIR/w/dev_behaviour_eeg.ipynb.txt; grep -n '^#####' $F | tr '\n' ' '; sed -n '/^##### c035/,/^##### c036/p;/^##### c019/,/^##### c022/p;/^##### c065\|^##### c067/,/^##### c071/p' $F | cut -c1-260 | sed 's/^ \{6,\}//'
```

```
2:##### c001 tags=None 15.9s 5:##### c002 tags=None 0.0s 7:##### c004 tags=['sanity'] 0.2s 82:##### c006 tags=['sanity'] 0.0s 184:##### c008 tags=['finding-eeg-files-misassigned'] 39.2s 190:##### c009 tags=['finding-eeg-subject-1-missing'] 0.0s 196:##### c010 tags=['finding-tconf-constant'] 0.0s 200:##### c011 tags=['finding-readme-codes'] 0.2s 211:##### c012 tags=['finding-eeg-clock-jumps'] 24.2s 217:##### c012b tags=['finding-eeg-rank'] 15.1s 222:##### c015 tags=['claim:link-design'] 0.0s 228:##### c018 tags=['claim:link-dryad-behaviour'] 0.5s 259:##### c021 tags=['claim:behaviour-rt-accuracy'] 0.0s 266:##### c024 tags=['claim:fig1b-full-scale'] 0.0s 281:##### c027 tags=['claim:fig1c-confidence-accuracy'] 0.0s 285:##### c028 tags=['claim:fig1d-confidence-rt'] 0.0s 289:##### c031 tags=['claim:ratings-autocorrelation'] 0.0s 294:##### c032 tags=['claim:ratings-identical-blocks'] 0.2s 298:##### c034b tags=['claim:fig2a-peak-time'] 0.0s 306:##### c035 tags=['claim:fig2a-peak-time'] 0.0s 344:##### c036 tags=None 0.6s 347:##### c039 tags=['claim:fig2a-topography'] 0.8s 363:##### c042 tags=['claim:fig2s1-rating-locked'] 0.0s 378:##### c045 tags=['claim:fig2b-medium-between'] 0.1s 395:##### c046 tags=['claim:fig2s2-medium-between-out-of-sample'] 0.1s 428:##### c047 tags=['claim:fig2e-correct-trials-only'] 0.1s 445:##### c048 tags=['claim:error-trials-only'] 0.1s 463:##### c051 tags=['claim:out-of-sample-agreement'] 0.6s 479:##### c054 tags=['claim:fig2c-component-predicts-accuracy'] 0.8s 495:##### c055 tags=['claim:fig2d-correct-above-error'] 0.1s 511:##### c058 tags=['claim:yconf-rating-correlation'] 0.6s 527:##### c059 tags=['claim:component-stimulus-duration'] 0.5s 544:##### c060 tags=['claim:component-autocorrelation'] 0.6s 602:##### c063 tags=['claim:fig2f-alpha-no-effect'] 0.0s 618:##### c064 tags=['claim:component-identical-blocks'] 1.3s 662:##### c067 tags=['claim:fig2g-repeat-same-direction'] 31.4s 720:##### c068 tags=['claim:repeat-no-overall-effect'] 23.1s 741:#
[... 206 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig_c006a_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/w/fig_c006a_2.png"
}
```

Result: no output.

**Agent**

Registration looks fine: the brain outlines and ventricles line up in all 24 subjects, including 6 and 9. I still need the exact values for a few cells before I write.

**Agent calls Bash**

```bash
F=$TMPDIR/w/dev_behaviour_eeg.ipynb.txt; sed -n '217,258p;298,306p;347,480p' $F | cut -c1-230 | sed 's/^ \{6,\}//'
```

```
##### c012b tags=['finding-eeg-rank'] 15.1s
sub-03 run 1, 64 channels; singular values over the largest, last six: [4.11e-03 3.74e-03 3.62e-03 4.27e-09 3.32e-09 3.09e-09]
epochs of every subject: channels minus rank {3: 22, 2: 1} (directions: subjects); largest dropped 1.2e-08, smallest kept 1.7e-03 of the largest singular value
['Preprocessing of the EEG signals was performed using Matlab (Mathworks, Natick, MA). EEG signals recorded inside an MR scanner are contaminated with gradient artifacts and ballistocardiogram (BCG) artifacts due to magnetic induc

##### c015 tags=['claim:link-design'] 0.0s
subjects 24 ; runs per subject [2] ; stimuli per run [160] ; BOLD files 48 ; EEG files 48
invalid fraction 0.0395; per run 0 to 17 missed
EEG channels kept: 58 to 64 of 64; excluded channels listed for 18 runs
runs without EEG of their own subject: 2 (sub-01), and 2 (sub-02) filed under sub-01; ages: none given

##### c018 tags=['claim:link-dryad-behaviour'] 0.5s
deposited subjects that match exactly one subject by rating and accuracy: 24 of 24; same order: True
largest RT difference (ms): 0.0 ; trials 7377 deposited, 7377 valid here

Recomputed at the authors' windows against deposited (r over trials for y, over windows for Az; deposited Az has no value below 0.5 ):
 subject  r_y  r_Az   Az  Az_deposited  same_groups  r_alpha
2 0.85  0.86 0.64          0.66         1.00     0.43
3 1.00  0.97 0.57          0.58         1.00     0.26
4 0.95  0.82 0.61          0.63         1.00     0.68
[... 165 more lines not kept]
```

**Agent calls Bash**

```bash
F=$TMPDIR/w/dev_behaviour_eeg.ipynb.txt; sed -n '479,662p' $F | cut -c1-210 | sed 's/^ \{6,\}//' | grep -v "^O2b"; sed -n '/^##### c006a/,/^##### c006b/p' $TMPDIR/w/dev_fmri.ipynb.txt | cut -c1-600; awk '$0=="- id: fig2a-topography"{p=1;print;next} /^- id:/{p=0} p' claims/gherman-2018.yaml; grep -n "O5" claims/gherman-2018.yaml | head; grep -n -A12 "O5[ .:]" claims/gherman-2018.yaml | sed -n 1,30p; date -u
```

```
##### c054 tags=['claim:fig2c-component-predicts-accuracy'] 0.8s
O2a samples     O5a      as it is: slope 0.262, t(22) = 6.80, p = 7.8e-07, positive in 22; z-scored: slope 0.348, t(22) = 7.10, p = 4.1e-07, positive in 22
O2a samples     O5b      as it is: slope 0.271, t(22) = 6.96, p = 5.5e-07, positive in 22; z-scored: slope 0.359, t(22) = 7.11, p = 3.9e-07, positive in 22
O2a samples     O5c      as it is: slope 0.255, t(22) = 6.22, p = 2.9e-06, positive in 22; z-scored: slope 0.335, t(22) = 6.35, p = 2.2e-06, positive in 22
O2a samples     O5d      as it is: slope 0.266, t(22) = 7.21, p = 3.2e-07, positive in 22; z-scored: slope 0.359, t(22) = 7.25, p = 2.9e-07, positive in 22
O2a mean        O5a      as it is: slope 0.072, t(22) = 5.48, p = 1.6e-05, positive in 21; z-scored: slope 0.353, t(22) = 6.44, p = 1.8e-06, positive in 21
O2a mean        O5b      as it is: slope 0.074, t(22) = 5.27, p = 2.7e-05, positive in 20; z-scored: slope 0.347, t(22) = 5.94, p = 5.6e-06, positive in 20
O2a mean        O5c      as it is: slope 0.073, t(22) = 5.43, p = 1.9e-05, positive in 21; z-scored: slope 0.347, t(22) = 6.22, p = 2.9e-06, positive in 21
O2a mean        O5d      as it is: slope 0.070, t(22) = 5.26, p = 2.8e-05, positive in 20; z-scored: slope 0.348, t(22) = 5.86, p = 6.7e-06, positive in 20
O2a mean, ridge O5a      as it is: slope 0.073, t(22) = 5.51, p = 1.5e-05, positive in 21; z-scored: slope 0.344, t(22) = 6.37, p = 2.1e-06, positive in 21
O2a mean, ridge O5b      as it is: slope 0.074, t(22) = 5.30, p = 2.6e-05, positive in 20; z-scored: slope 0.337, t(22) = 5.86, p = 6.8e-06, positive in 20
O2a mean, ridge O5c      as it is: slope 0.074, t(22) = 5.46, p = 1.8e-05, positive in 21; z-scored: slope 0.337, t(22) = 6.15, p = 3.5e-06, positive in 21
O2a mean, ridge O5d      as it is: slope 0.070, t(22) = 5.28, p = 2.7e-05, positive in 20; z-scored: slope 0.344, t(22) = 5.91, p = 6e-06, positive in 20
authors' windows         as it is: slope 0.292, t(22) = 7.73, p =
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
executed/gherman-2018/.venv/bin/python - <<'E'
import json
d=json.load(open('entries/gherman-2018/fmri.ipynb'))
for i in ('c006a','c006b','c019','c015b','c046','c005'):
    c=next(c for c in d['cells'] if c['id']==i); print('#####',i); print(''.join(c['source'])[:2600])
E
sed -n '/^##### c005/,/^##### c006a/p' $TMPDIR/w/dev_fmri.ipynb.txt | cut -c1-200 | sed -n 1,75p; sed -n 318,345p attempts/abramson-2023-01.yaml; grep -n "seed" -r claims/gherman-2018.yaml | head -5
```

```
##### c006a
# Registration, for every subject: the mean BOLD volume of run 1 in MNI space with the outline of the template's grey matter and ventricles
def full(v):
    x = np.full(brain.shape, np.nan, "f4"); x[brain] = v
    return x


T = np.where(brain, np.asarray(tmpl.dataobj, dtype="f4"), 0)
lev = np.quantile(T[brain], [.12, .55])
def panel(ax, vol_, axis, mm, title):
    k = int((mm - F.AFF[axis, 3]) / 2); cut = lambda a: np.take(a, k, axis=axis).T
    v = cut(vol_); ax.imshow(v, cmap="gray", origin="lower", vmin=0, vmax=np.nanquantile(vol_, .98)); ax.contour(cut(ndimage.gaussian_filter(T, .7)), lev, colors=["#f47230", "#257de0"], linewidths=.5)
    ax.set_title(title, fontsize=7); ax.set_xticks([]); ax.set_yticks([])


fig, axes = plt.subplots(4, 12, figsize=(17, 6.6), constrained_layout=True)
for j, s in enumerate(E.SUBJECTS):
    e = full(sub[s]["reg"]["runs"][1]["epi"])
    panel(axes[j // 12 * 2, j % 12], e, 0, -8, f"sub-{s:02d}, x = -8"); panel(axes[j // 12 * 2 + 1, j % 12], e, 2, -14, "z = -14")
plt.show()
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/prose_eeg.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from nb1 import *
P=D+'behaviour_eeg.ipynb'; nb=load(P)
def md(i,s): put(cell(nb,i),s.strip('\n'))
rep(nb,'c007',"Only the baseline is taken here.","Only the baseline is taken here.")
c=cell(nb,'c013'); put(c,src(c)+"""
- In every subject two or three combinations of channels are empty: the channels are linearly dependent down to the rounding of single precision (last cell). A decoder without a penalty can give such a combination any weight. It then turns rounding error into y and changes the leave-one-out Az, by enough to move a subject's peak. The decoder here leaves these combinations out. An earlier version of this notebook did not, so its EEG numbers differ.""")
rep(nb,'c019',"0.94 on average (0.82 to 1.00)","0.945 on average (0.85 to 1.00)")
md('c034',"""
## The EEG decoder

### fig2a-peak-time

> Discrimination of High from Low confidence in the stimulus-locked EEG peaks on average 708 ms after stimulus onset (SD 162 ms), before the response.

Readings. O2 a and b give the same groups in every subject, so they are one reading. O3 and O4 give three decoders: `samples` (O4a, every sample of the window is a training example; it converges without a penalty, so O3a and O3b are the same), `mean` (O4b with O3a, the window is averaged first, no penalty) and `mean, ridge` (O4b with O3b). O5 gives two limits for the peak window: its end (a) or its centre (b) at least 100 ms before the subject's mean RT.

Two more limits are shown, which O5 does not list. The Figure 2 legend speaks of "the discrimination period ending, on average, at least 100 ms" before the mean RT, which can be read as a condition on the group: (c) one limit for everyone, 100 ms before the group's mean RT, or (d) no limit within the epoch, with the condition checked on the mean afterwards.

Adopted as an assumption: `O2a samples O5a`. Equation 1 of the paper defines y at each sample, and the decoder it cites (Parra et al., 2005) trains on samples. Averaging first leaves about as many weights as trials, so in some windows High and Low can be separated perfectly and the fit without penalty has no finite solution. O5a is the listed reading closest to the legend's words. Every reading is printed for every claim.

Leave-one-out. For the averaged window every fold is fitted again until it converges. For `samples` each fold starts from the full fit and takes Newton steps, and any fold that has not settled is fitted again. The first cell compares this with refitting every fold, and counts the windows without a finite solution.

Variants, never the outcome: `authors' windows`, this decoder at the window each subject has in the deposit, and `deposited y`, the authors' own amplitudes.
""")
md('c037',"""
**Result: not reproduced.** The highest pre-response Az comes at 509 ms on average (SD 277), outside 708 +/- 70.8. The other readings that O5 lists give 457 to 538 ms, and the two readings of the limit for the group (c, d) give 433 to 587 ms. Az at the peak is above 0.5 in all 23 subjects (mean 0.630) and passes the shuffled threshold in 12. The peak is 495 ms before the mean RT, against 271 or 287 in the paper.

The computation is not in doubt for the adopted decoder: over 92 windows its leave-one-out Az differs from a full refit by at most 0.0002, and every window converged. For the averaged window without a penalty, 78 of 2553 windows have no finite solution, in six subjects, and 4 or 5 of the 23 peak windows are among them. Its peaks are less certain than those of the ridge fit, which always converged and gives nearly the same means.

Why the result differs is visible in the deposit. The rule in the paper, applied to the authors' own Az curves, gives 598 ms, not 708, and picks the window they used in only 10 of 24 subjects (11 under O5b). Subject 8, for example, has its highest Az at 130 ms and was analysed at 830 ms. Five of the authors' windows end later than 100 ms before the subject's mean RT. Read as a condition on the group, the rule does not give their windows either: 553 ms and 8 of 24 with one limit for all, 672 ms and 11 of 24 with none. Every reading here meets the condition on average, with the window ending 387 to 465 ms before the mean RT, so the condition alone does not select a window. The single highest value of a noisy curve with values near 0.6 can fall at early times, and some step that the paper does not describe moved the choice to later windows. At the authors' windows this decoder gives a mean Az of 0.620 against their 0.632, so the decoder is not the source of the difference.
""")
md('c040',"""
**Result: reproduced, on weak evidence.** Three centroparietal electrodes (P8, C1 and CP4) are among the 16 with the largest mean weight when the maps are divided by their norm, and five when divided by their maximum. The criterion asks for three. About six would be expected if weights were spread at random, so passing the criterion here is no sign of a centroparietal focus. The same decoder with the other limits gives three to five, and the averaged windows one to three. At the windows the authors used the decoder gives nine (norm) or eight (maximum), with a clear right centroparietal group. That focus is in the data, but at their windows.
""")
md('c043',"""
**Result: reproduced.** The mean Az curve locked to the prompt reaches 0.533 (baseline before the stimulus) or 0.539 (before the prompt), below the 0.556 of the stimulus-locked curve. The order holds for all three decoders and for the deposited curves (0.541 against 0.577).

The margin comes from the end of the epoch. The stimulus-locked maximum is at 980 ms, near the mean RT, when many subjects have responded. Up to 900 ms the curve reaches 0.538, between the two prompt-locked maxima. With only windows that end 100 ms before each subject's own mean RT it reaches 0.534. So before the response, stimulus-locked decoding averaged over subjects is no better here than prompt-locked decoding. The curve of a mean is low because subjects peak at different times. These are also the highest of 111 noisy values each, and the paper gives no test.
""")
md('c049',"""
**Result: fig2b-medium-between reproduced.** Mean y is -0.41, 0.54 and 1.19 for Low, Medium and High. Medium differs from High (p = 7.8e-12) and from Low (p = 4.8e-11), and the order holds in all 23 subjects.

**Result: fig2s2-medium-between-out-of-sample reproduced.** Out of sample the means are 0.21, 0.54 and 0.78, with p = 8.5e-8 (Medium against High) and 3.9e-6 (against Low). O8 a and b agree.

**Result: fig2e-correct-trials-only reproduced.** -0.38, 0.55 and 1.20 on correct trials, p = 3.3e-10 and 1.3e-11.

**Result: error-trials-only reproduced.** -0.44, 0.53 and 1.21 on error trials, p = 6.6e-7 and 1.4e-8. No subject had an empty group.

All four rest on the adopted decoder. Bonferroni correction (O7 b) changes nothing. With the window averaged first the order of the means holds everywhere, and in 20 to 23 of the 23 subjects, but the scale of y differs so much between subjects that the t-tests mostly fail (p from 0.036 to 0.69). In-sample separation of High from Low is partly built in by training. The test that is not circular is the out-of-sample one.
""")
md('c052',"""
**Result: reproduced.** Mean R is 0.883 over High and Low trials (Spearman 0.873), within 0.93 +/- 0.093. The other decoders give 0.841 to 0.881, now that every fold is refitted, so the result does not rest on the adopted one. Over all trials R is 0.933, as in the deposited values (0.891 over High and Low trials, 0.933 over all), so the printed .93 seems to include the Medium trials, which are the same in both by construction.
""")
md('c056',"""
**Result: fig2c-component-predicts-accuracy reproduced.** The mean slope is positive under every reading, with t(22) = 6.80 (y as it is) or 7.10 (z-scored) for the adopted decoder, and positive in 22 of 23 subjects. The paper has t(23) = 8.6. The deposited y gives 8.00 and 8.13.

**Result: fig2d-correct-above-error reproduced.** y is 0.647 on correct and 0.227 on error trials, t(22) = 7.38, p = 2.2e-7, higher when correct in 22 of 23 subjects. The deposited y gives exactly the paper's t(23) = 7.58. With the window averaged first y is higher when correct in 20 or 21 subjects, but its scale differs widely between subjects and p is 0.09 to 0.14, so the outcome rests on the adopted decoder.
""")
md('c061',"""
**Result: yconf-rating-correlation reproduced.** Mean Pearson R is 0.396 (SD 0.071), against .39 (.07), and 0.376 to 0.404 over all readings. Spearman R is higher, 0.442.

**Result: component-stimulus-duration partially reproduced.** Mean R is -0.122 (Pearson) or -0.129 (Spearman), negative and weaker than -0.27 but outside -0.15 +/- 0.015. The criterion lets the kind of correlation vary, not the peak window, so the adopted window decides. If the limits of O5 counted too, the claim would be reproduced: Spearman R is -0.136 under O5b and both values are inside under O5d (-0.138, -0.143). At the authors' windows they are -0.156 and -0.155, so the shortfall follows from the peak times.

**Result: component-autocorrelation not reproduced, by 0.0002.** Mean R2 is 0.0248 under reading a and 0.0201 under b and c, where the tolerance starts at 0.025. The outcome is that of the criterion, but a miss of this size decides nothing. The sentence that earlier amplitudes explain little of the current one holds in every reading. O5b and O5d give 0.0260, inside the tolerance, and the authors' windows 0.0266. Five unrelated predictors would give 0.021 with these trial numbers, so most of the printed 0.03 is what any regression would give, and the adjusted R2 here is 0.004.
""")
md('c065',"""
**Result: fig2f-alpha-no-effect reproduced.** y is higher by 0.082 (SD 0.271) on high-alpha trials, p = 0.159. The absence is not firm: with P sites added p is 0.043, and with one limit for all peak windows (O5c) p is 0.028 or 0.016. The paper found p = 0.19 with the same sign.

**Result: component-identical-blocks reproduced.** Mean R is 0.000 (95% CI -0.036 to 0.036), p = 0.998. No reading gives p < 0.05 (lowest 0.066).
""")
md('c070',"""
**Result: fig2g-repeat-same-direction not reproduced.** The probability of repeating the choice is 0.550, 0.530 and 0.581 after low, medium and high y, F(2,44) = 2.95, p = 0.063. High is above Low, but far from significant after correction (p = 0.666). None of the six ways of forming bins and pairs gives an ANOVA with p < 0.05 with the adopted decoder (0.063 to 0.321), nor do the five seeds (0.058 to 0.071).

The result is unstable. With the window averaged first and O5a, the ANOVA has p = 0.009 or 0.006 and Low against High p = 0.046 or 0.050, so one reading meets the full criterion. The earlier version of this decoder, before the empty channel combinations were removed, had p = 0.002. The deposited P_repeat gives the paper's F = 5.89 and p = .015, while this procedure on the deposited y gives F = 3.03, p = 0.058. So the paper's result depends on details of the trial removal or pairing that the text does not fix.

**Result: repeat-no-overall-effect reproduced.** F(2,44) = 0.87, p = 0.426 (0.381 to 0.426 over five seeds). No reading of the decoder gives p < 0.05. At the authors' windows p is 0.047, and with the deposited y 0.015.

**Result: repeat-no-effect-opposite-direction reproduced.** F(2,44) = 0.07, p = 0.935 (0.935 to 0.955 over five seeds). No reading gives p < 0.05.

The two absences say little on their own, as the effect they are contrasted with was not found either.
""")
c=cell(nb,'c075'); s=src(c)
for a,b in (("The median R is 0.176 (-0.150 to 0.372 over ten fits), p = 0.424","The median R is 0.140 (-0.172 to 0.349 over ten fits), p = 0.422"),("the median is 0.143 to 0.260","the median is 0.139 to 0.180")):
    assert s.count(a)==1,a; s=s.replace(a,b)
put(c,s)
c=cell(nb,'c078'); s=src(c)
for a,b in (("The indirect effect is 0.022 with p = 0.244 (bias-corrected) or 0.306 (percentile)","The indirect effect is 0.013 with p = 0.316 (bias-corrected) or 0.384 (percentile)"),("(p = 0.292)","(p = 0.388)"),("(p = 0.0006). Over","(p = 0.0007). Over"),("0.224 to 0.434","0.316 to 0.585")):
    assert s.count(a)==1,a; s=s.replace(a,b)
put(c,s)
c=cell(nb,'c079'); s=src(c)
R={
"| fig2a-peak-time | not reproduced | 488 ms (708) |":"| fig2a-peak-time | not reproduced | 509 ms (708) |",
"| fig2a-topography | partially reproduced | 2 centroparietal sites among the 16 largest |":"| fig2a-topography | reproduced | 3 centroparietal sites among the 16 largest, 5.8 by chance |",
"0.536 and 0.541 below 0.554":"0.533 and 0.539 below 0.556",
"p 2.4e-9, 2.3e-10":"p 7.8e-12, 4.8e-11","p 6e-5, 2.5e-4":"p 8.5e-8, 3.9e-6","p 3e-8, 4e-10":"p 3.3e-10, 1.3e-11","p 3e-8, 1e-8":"p 6.6e-7, 1.4e-8",
"R 0.872 (.93)":"R 0.883 (.93)","t 6.65 (8.6)":"t 6.80 (8.6)","t 7.47 (7.58)":"t 7.38 (7.58)","R 0.391 (.39)":"R 0.396 (.39)","R -0.121 (-.15)":"R -0.122 (-.15)",
"| component-autocorrelation | reproduced | R2 0.027 (0.03) |":"| component-autocorrelation | not reproduced | R2 0.0248 (0.03, tolerance from 0.025) |",
"p 0.294 (0.19)":"p 0.159 (0.19)","R -0.020, p 0.213 (0.02, 0.39)":"R 0.000, p 0.998 (0.02, 0.39)",
"| fig2g-repeat-same-direction | partially reproduced | ANOVA p 0.002 (.005), low-high p 0.157 (.015) |":"| fig2g-repeat-same-direction | not reproduced | ANOVA p 0.063 (.005), low-high p 0.666 (.015) |",
"| repeat-no-overall-effect | reproduced | p 0.147 |":"| repeat-no-overall-effect | reproduced | p 0.426 |","| p 0.421 |":"| p 0.935 |",
"R 0.176 (.48)":"R 0.140 (.48)","p 0.244 (.004)":"p 0.316 (.004)",
"The decoder, its peak limit and the bins of the repetition analysis are readings of an incomplete description, listed above. Leave-one-out weights come from Newton steps from the full fit, not from refitting.":"The decoder, its peak limit and the bins of the repetition analysis are readings of an incomplete description, listed above. Combinations of channels that are empty in the deposited files are left out before decoding, which the paper does not mention.",
"and four runs have a gap in the EEG clock.":"four runs have a gap in the EEG clock, and the channels of every subject are linearly dependent."}
for a,b in R.items():
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
put(c,s); save(nb,P)
t=''.join(src(c) for c in nb['cells'] if c['cell_type']=='markdown'); print('—' in t, 'rather' in t.lower())
E
cp entries/gherman-2018/behaviour_eeg.ipynb $TMPDIR/w/be_before_prose.ipynb; cp entries/gherman-2018/fmri.ipynb $TMPDIR/w/fm_before_prose.ipynb
executed/gherman-2018/.venv/bin/python $TMPDIR/w/prose_eeg.py $TMPDIR/w; git diff --stat; date -u
```

```
False False
 entries/gherman-2018/behaviour_eeg.ipynb | 173 ++++++++++++++++--------
 entries/gherman-2018/confeeg.py          | 223 +++++++++++++++++++++++--------
 entries/gherman-2018/conffmri.py         |  42 ++++--
 entries/gherman-2018/fmri.ipynb          | 114 ++++++++++++++--
 4 files changed, 413 insertions(+), 139 deletions(-)
Thu Dec 31 19:36:03 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/prose_fmri.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from nb1 import *
P=D+'behaviour_eeg.ipynb'; nb=load(P)
rep(nb,'c037',"Every reading here meets the condition on average, with the window ending","With the adopted decoder all four limits meet the condition on average, with the window ending")
rep(nb,'c043'," The curve of a mean is low because subjects peak at different times."," ".rstrip())
rep(nb,'c070'," The earlier version of this decoder, before the empty channel combinations were removed, had p = 0.002.","")
save(nb,P)
P=D+'fmri.ipynb'; nb=load(P)
def md(i,s): put(cell(nb,i),s.strip('\n'))
rep(nb,'c000',"because the dataset has no EEG of subject 1 and every model but one needs it.","because the dataset has no EEG of subject 1 and every model but that of the rating phase alone needs it. That one is also shown with 24.")
c=cell(nb,'c006'); s=src(c); a="- No BOLD file is deposited twice."; assert s.count(a)==1
put(c,s.replace(a,"- No BOLD file is deposited twice.\n- Rows with \"without subjects 6 and 11\" below show what the group maps give when the two subjects with an unconfirmed run are left out."))
new(nb,'c006b','c006c','markdown',"""- The correlations of BOLD and template are low (0.14 to 0.37) because their contrasts differ. The outlines are the better check: in all 24 subjects the edge of the brain and the ventricles of the mean BOLD volume lie on those of the template, also in subject 6 (large movements) and subject 9 (lowest correlation).
- The VMPFC sphere, the subcallosal, frontal medial and frontal orbital cortex are covered in every run. The bottom of the cerebellum is cut off in several subjects.
- The BOLD signal is 0.94 of the brain's median in the VMPFC sphere (lowest run 0.84) and 0.76 in the subcallosal cortex (lowest 0.63), so there is signal loss behind the sphere but not in it.""")
md('c007',"""
## Readings of the GLM

The BOLD files are already through the paper's first-level preprocessing (motion, slice timing, 8 mm smoothing, 100 s high-pass), in each run's own space. What is done here is the registration, the GLM of M6, fixed effects over runs, mixed effects over subjects, and the threshold of M7 (|Z| >= 2.57 in at least 162 voxels of 2 mm). FSL cannot be installed in a locked Python environment, so its steps are written in `conffmri.py`, with ANTs for the registration.

Three details are open, and every model is fitted under all 12 combinations. A reading is named by three letters:

1. O10, the amplitudes: a, demeaned over the valid trials of the run; b, also scaled to unit SD; c, as they are.
2. O11, the boxcar of rating activity: a, from the prompt to the last press; b, from the first to the last press.
3. O12, temporal derivatives: a, none; b, one per regressor.

Adopted as an assumption: `cba`.

- O10 c, on two grounds. The authors' deposited ratings regressor is the ratings as they are (`r_rating_as_it_is`, median 0.997, in the cell before the figure of fig5-vmpfc). And it is the only reading that gives the paper's correlation between the two ratings regressors (-0.13, against 0.4 to 0.5 when demeaned). The second ground is itself a tested claim, `fig5s3-regressor-correlation`, so for that claim the choice is circular.
- O11 b, because the Methods speak of "active behavioural engagement", and the dataset's own table gives the duration of the rating from the first press to the last.
- O12 a, because the paper lists its regressors and names no derivatives.

Nothing in the outputs can show when this choice was made, so the outcome under each of the 12 readings is given for the four claims on reported confidence, which depend on it.

O10 matters for one reason. Missed trials are in the unmodulated regressor but have no rating, so with uncentred ratings a missed trial counts as a rating of 0. In the rows "missed trials apart" these trials have regressors of their own, and then centring makes no difference. The paper does not describe such regressors.

Where a claim's criterion fixes the reading (`vmpfc-not-in-ratings`, `rating-phase-no-vmpfc` and `regressor-vif` use `aaa`), that reading decides.
""")
md('c012',"""
**Result: fig4a-ratings-positive-decision partially reproduced (`cba`); it would be reproduced under `aaa`.** 7 of the 12 peaks are found in the adopted reading: both striatal peaks, both orbitofrontal peaks, the anterior cingulate, [-28, -18, 2] and [4, -102, 8]. The lateral occipital, fusiform, cerebellar and right frontal pole peaks have Z of 2.3 to 2.8 nearby but no cluster that passes. With demeaned ratings and no derivatives 11 or 12 are found, with derivatives 3 or 4. With missed trials in regressors of their own 11 are found, so the five missing peaks are lost to the coding of missed trials as a rating of 0. The amygdala/hippocampus, which the text names, has 744 significant voxels. The authors' map gives 12 of 12 with this procedure, and correlates with the adopted map at 0.71. Without subjects 6 and 11, 6 peaks are found, also partial.

**Result: ratings-negative-decision reproduced (`cba`); it would not be under `aaa`.** All 5 peaks are found in the adopted reading, and the anterior insula (343 voxels) and frontal operculum (301) have significant voxels. All four readings with the ratings as they are find 5 of 5, while the eight with demeaned ratings find 1 or 2. With missed trials apart 3 are found, which would be partial. So part of this effect is the response to missed trials, which count as a rating of 0.
""")
md('c017',"""
**Result: fig4b-ratings-negative-rating-phase reproduced (`cba`); it would be partial under `aaa`.** 23 of the 25 peaks are found in the adopted reading, and the map correlates with the authors' at 0.86. Demeaned ratings without derivatives give 18 (partial), and derivatives give 1 to 5. With missed trials apart 20 are found, still enough.

**Result: ratings-positive-rating-phase reproduced (`cba`); it would not be under `aaa`.** 4 of the 5 peaks are found: both amygdala/hippocampus peaks, the striatum and the left motor cortex. The right motor peak [38, -14, 70] is missed (Z 2.8 nearby), as it is in the authors' own map with this procedure. Other readings find 2 or 3. With missed trials apart, or without subjects 6 and 11, 3 are found, which would be partial.

The table above gives the outcome of all four claims under each reading. No reading gives four reproduced claims. The adopted one gives three and a partial. `aaa` gives one, a partial and two not reproduced. The adopted reading is the one that fits the authors' regressors, but these four outcomes hold only as far as that inference does.
""")
md('c023',"""
**Result: fig5-vmpfc not reproduced.** No positive cluster passes the threshold anywhere in the brain in any of the 12 readings. The highest Z within 8 mm of [-8, 40, -14] is 1.2 in the adopted reading and at most 1.7 in the others. There is no cluster whose size or extent could be reported. The other limits for the peak window (O5b, and c and d for the group) give no VMPFC cluster either (Z at most 2.2).

**Result: fig5-precentral not reproduced.** The highest Z within 8 mm of [30, -20, 64] is 0.8 in the adopted reading and at most 1.0 in the others. It is found in no variant (Z up to 2.8).

The variants show where the difference comes from. There are two parts.

1. The windows. y_CONF here is taken at the peak window that the paper's rule gives, which for most subjects is not the window the authors used (`behaviour_eeg.ipynb`, fig2a-peak-time). No variant with this attempt's windows gives the VMPFC cluster. With this attempt's decoder at the authors' windows it appears in three of four ways to enter y.
2. Missed trials. With the authors' windows and y shifted so that its lowest value is 0, the cluster has 1736 voxels, its peak at [-4, 34, -16], 7 mm from the paper's, Z 3.95, and the map correlates with the authors' at 0.76. The shift matters only because missed trials then count as the lowest confidence of the run. When missed trials have a regressor of their own, a shift changes nothing, and the cluster is weaker (973 voxels, Z 2.7 near the paper's peak, map correlation 0.54). It is about the same with demeaned y (894 voxels, Z 2.7), and absent with y as it is (Z 2.2).

With the authors' own y and 23 subjects the cluster passes only when y is shifted (1428 voxels, Z 3.9). Demeaned, or with missed trials apart, Z is 2.5 and 2.4 near the peak and no cluster is there. So an effect of y on the valid trials alone is at the edge of the threshold, and the strength of the VMPFC effect depends on coding missed trials as the lowest confidence.

The cell above shows that the authors' regressor has this coding: it is y plus an offset close to minus its lowest value in all 48 runs (median r 0.998 with the offset, 0.70 without). The paper does not mention it. The VMPFC result can be recovered from the dataset, but neither the windows nor the offset follows from the text.
""")
md('c026',"""
**Result: reproduced by the criterion, at the edge of the threshold.** In the reading the criterion fixes (aaa), no significant cluster of the Ratings_DEC effect overlaps the 8 mm sphere at [-8, 40, -14], in the full model (highest Z 2.538) or without the EEG regressor (2.529). The threshold is 2.57. The nearest significant cluster is 2 mm away, one voxel from the sphere, in both models.

This is not evidence that the VMPFC ignores reported confidence. The outcome turns on details:

- O11 b in place of a puts 1 voxel (full model) and 3 voxels (without the EEG regressor) into the sphere, which would make it not reproduced.
- In `cba`, the reading adopted for the other claims because it fits the authors' regressors, the whole sphere is significant in both models (Z 3.92 and 4.19).
- Inside the authors' own VMPFC cluster (variant), aaa has 101 and 235 significant voxels and cba 573 and 600. The authors' own map has 9.
""")
md('c029',"""
**Result: not reproduced.** Without Ratings_DEC, y_CONF still has no significant cluster in the posterior cingulate or precuneus in any of the 12 readings. With the authors' windows (variant, reading cba) there are 754 significant voxels in the posterior cingulate and 503 in the precuneus without Ratings_DEC, against 31 and 0 in the full model, so most of the pattern the claim describes appears. The outcome follows from the peak windows, as for fig5-vmpfc.
""")
md('c033',"""
**Result: rating-phase-no-vmpfc reproduced.** With y locked to the rating prompt, no cluster of either sign overlaps the sphere in any reading. The highest absolute Z there is 1.00 in the criterion's reading and at most 1.32 in the others. This absence says little by itself, as y also has no effect in the VMPFC in the decision phase here.

**Result: fig5s2-rating-phase-clusters not reproduced.** No positive cluster passes in any reading, so none of the five regions is found (highest Z in the brain 3.24 to 3.45, in clusters that are too small). No negative cluster passes either, as the claim says. The authors' map has voxels in all five.
""")
md('c037',"""
**Result: fig5s3-regressor-correlation reproduced.** With the ratings as they are and the regressors high-pass filtered, mean R over the 48 runs is -0.129, against -.13. Unfiltered it is -0.064, and with demeaned ratings 0.41 to 0.47, which would not be called "not highly correlated" by this file's limit of 0.3. The criterion needs one reading within tolerance. This value is also one of the two grounds for the adopted O10, so the match is no independent support for that reading.

**Result: regressor-vif partially reproduced.** Mean VIF is 1.82 (SD 0.67) over the ten regressors, or 1.87 with motion in the design, below the paper's 3.57 and below 5. With the ratings and amplitudes as they are it is 2.97 to 3.04 with an SD of 1.85 to 1.90, close to the paper's spread of 1.83, which again fits uncentred regressors. The conclusion that collinearity is not high holds on average. In that reading the unmodulated regressors at the stimulus and the prompt have mean VIFs above 5.
""")
md('c040',"""
**Result: not reproduced.** (A) fails: y_CONF gives no cluster in the decision model either (Z near the VMPFC peak at most 1.6). (B) finds 8 of 12 peaks in the adopted reading and (C) 22 of 25. The criterion needs A. The ratings effects themselves are nearly the same as in the full model (7 and 23 there), so that part of the claim holds here. The rating model does not need the EEG, and with all 24 subjects it also finds 22 of 25 peaks. The authors' maps give A, 12 and 22.
""")
c=cell(nb,'c044'); s=src(c)
for a,b in (("(highest Z near the VMPFC peak 0.4)","(highest Z near the VMPFC peak 1.4)"),("for O8 a and b and all readings","for O8 a and b"),("0.993 (adopted)","0.992 (adopted)")):
    assert s.count(a)==1,a; s=s.replace(a,b)
put(c,s)
md('c047',"""
**Result: partially reproduced.** Three of the four regions show a significant negative interaction in the adopted reading of the seed voxels (d): the right medial orbitofrontal cortex [16, 18, -16], the left orbitofrontal cortex [-28, 28, -20] and the left anterior prefrontal cortex [-40, 46, 4]. The right dorsolateral prefrontal peak has Z of -2.5 nearby, without a cluster that passes. The map correlates with the authors' at 0.68.

This rests on two assumptions of this attempt. The criterion takes the seed from the group VMPFC cluster of fig5-vmpfc, which was not found, and names no substitute. The region here is an 8 mm sphere at the printed peak. And the voxels kept in each subject are those whose time courses follow the region best (d), the most direct reading of "the voxels exhibiting the strongest correlation with the VMPFC region of interest".

The count depends on both. With the whole sphere (a), or the voxels of the highest own y_CONF Z (c), two regions are found, also a partial result. Reading b (own Z above 2.57) leaves no subject with a seed in both runs. With the authors' own cluster as the region (variant) the count is 1 (a), 0 (c) or 4 (d). All peaks lie close to the threshold (absolute Z of 2.8 to 3.1). The two ways of centring, i and ii, are the same model written twice and give the same map, so they are one reading, not two.
""")
c=cell(nb,'c048'); s=src(c)
R={"| fig4a-ratings-positive-decision | partially reproduced | 7 of 12 peaks |":"| fig4a-ratings-positive-decision | partially reproduced | 7 of 12 peaks (aaa: 12) |",
"| ratings-negative-decision | reproduced | 5 of 5 |":"| ratings-negative-decision | reproduced | 5 of 5 (aaa: 1) |",
"| fig4b-ratings-negative-rating-phase | reproduced | 24 of 25 |":"| fig4b-ratings-negative-rating-phase | reproduced | 23 of 25 (aaa: 18) |",
"| ratings-positive-rating-phase | reproduced | 4 of 5 |":"| ratings-positive-rating-phase | reproduced | 4 of 5 (aaa: 2) |",
"no cluster, Z -0.1 near the peak":"no cluster, Z 1.2 near the peak","no cluster, Z 0.6 near the peak":"no cluster, Z 0.8 near the peak",
"no overlap, highest Z 2.56 (threshold 2.57)":"no overlap, highest Z 2.538 (threshold 2.57), nearest cluster 2 mm away",
"| fig5s1-pcc-without-ratings | not reproduced | no cluster |":"| fig5s1-pcc-without-ratings | not reproduced | no cluster there |",
"highest absolute Z 0.98":"highest absolute Z 1.00","C 21 of 25":"C 22 of 25"}
for a,b in R.items():
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
i=s.index("What the pattern says."); s=s[:i]+"""What the pattern says. The effects of reported confidence come out of these data much as in the paper, if the ratings enter the model as they are. With demeaned ratings the positive effects in the decision phase are clearer and the negative ones mostly gone. The effects of the EEG-derived signal do not come out when its window is chosen by the rule the paper states. At the authors' windows the VMPFC effect is there, near the threshold for the valid trials alone and strong when missed trials are coded as the lowest confidence, as in the authors' regressors.

How this differs from the paper. 23 subjects, not 24. ANTs in place of FLIRT and FNIRT for registration. FSL's prewhitening, fixed effects and FLAME 1 rewritten from their published descriptions. The noise model of a run is estimated once, from the main model without derivatives, and used for all models. The paper's cluster size limit is used without repeating its permutations. The open details of the GLM and of the PPI seed are the readings above.

What was not done. The registration has a fixed seed, so a run of this notebook repeats, but it was not repeated under other seeds, as each takes several minutes for all subjects. Outcomes at the edge of a threshold (vmpfc-not-in-ratings, fig6-ppi) could differ under another seed.

About the dataset. The BOLD data agree with their event tables, except that for subject 6 run 2 and subject 11 run 1 this could not be shown. The missing EEG of subject 1 and the misfiled EEG of subject 2 are shown in `behaviour_eeg.ipynb`."""
put(c,s); save(nb,P)
for f in ('behaviour_eeg','fmri'):
    nb=load(D+f+'.ipynb'); t=''.join(src(c) for c in nb['cells']); print(f,'—' in t, 'rather' in t.lower(), [c['id'] for c in nb['cells'] if c.get('outputs')])
E
executed/gherman-2018/.venv/bin/python $TMPDIR/w/prose_fmri.py $TMPDIR/w
executed/gherman-2018/.venv/bin/python - <<'E'
import re
p='entries/gherman-2018/README.md'; s=open(p).read()
R={"| Not reproduced (488 ms) |":"| Not reproduced (509 ms) |",
"| Centroparietal scalp map of the confidence component | Partially reproduced |":"| Centroparietal scalp map of the confidence component | Reproduced, on weak evidence |",
"| Amplitudes do not depend on earlier amplitudes, prestimulus alpha or the stimulus | Reproduced (3 claims) |":"| Amplitudes do not depend on prestimulus alpha or the stimulus | Reproduced (2 claims) |\n| Earlier amplitudes explain 3% of the variance of the current one | Not reproduced, by a margin of 0.0002 (R2 0.0248) |",
"| Choices are repeated more often after high amplitudes when the direction stays the same | Partially reproduced |":"| Choices are repeated more often after high amplitudes when the direction stays the same | Not reproduced |",
"| BOLD rises with reported confidence in the decision phase (12 peaks) | Partially reproduced |":"| BOLD rises with reported confidence in the decision phase (12 peaks) | Partially reproduced (*) |",
"| BOLD falls with reported confidence in the decision phase; both signs in the rating phase | Reproduced (3 claims) |":"| BOLD falls with reported confidence in the decision phase; both signs in the rating phase | Reproduced (3 claims) (*) |",
}
for a,b in R.items(): assert s.count(a)==1,a; s=s.replace(a,b)
a=s.index("A failure to reproduce here"); s=s[:a]+"""(*) These four outcomes depend on how the ratings enter the model. The table is for ratings as they
are, which fits the authors' regressors. With demeaned ratings they would be, in order, reproduced,
not reproduced (falls, decision phase), partially reproduced (falls, rating phase) and not reproduced
(rises, rating phase).

"""+s[a:]
a=s.index("Most of the claims that fail"); b=s.index("Before using the EEG"); s=s[:a]+"""Most of the fMRI claims that fail share one cause. The paper's rule for choosing each subject's EEG
window does not give the windows the authors used, not even on their own deposited curves. With
their windows the VMPFC cluster appears in these data. It is near the threshold when only valid
trials count, and strong when the amplitudes are shifted to be positive, as in the authors' deposited
regressors, so that missed trials count as the lowest confidence. The notebooks show this as a
variant.

"""+s[b:]
s=s.replace("that subject 1's EEG is missing.","that subject 1's EEG is missing.").replace("subject 2's recording, and that subject 1's EEG is missing.","subject 2's recording, and that subject 1's EEG is missing. The channels of every subject are linearly\ndependent, so a decoder without a penalty needs the empty combinations removed.")
s=re.sub(r"about 15 minutes, half of it streaming 35 GB of EEG\)","about 45 minutes, with 35 GB of EEG streamed)",s)
s=re.sub(r"about 28\n  minutes with four processes\)\. The registration does not repeat to the last digit, so counts of\n  peaks can move by one between runs\.","about 42\n  minutes with four processes). The registration has a fixed seed.",s)
open(p,'w').write(s); print('—' in s,'rather' in s, s[s.index('(*) These'):])
p='entries/gherman-2018/entry.yaml'; s=open(p).read(); s=s.replace("runtime_minutes: 15","runtime_minutes: 45").replace("runtime_minutes: 28","runtime_minutes: 42"); open(p,'w').write(s)
E
python tools/entry.py check entries/gherman-2018 2>&1 | tail -20; grep -rn "not repeat\|random_seed\|Newton" entries/gherman-2018/*.py | head; date -u; nproc; free -g | head -2; ps aux --sort=-%cpu | head -5 | cut -c1-120
```

```
behaviour_eeg False False []
fmri False False []
False False (*) These four outcomes depend on how the ratings enter the model. The table is for ratings as they
are, which fits the authors' regressors. With demeaned ratings they would be, in order, reproduced,
not reproduced (falls, decision phase), partially reproduced (falls, rating phase) and not reproduced
(rises, rating phase).

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.

Most of the fMRI claims that fail share one cause. The paper's rule for choosing each subject's EEG
window does not give the windows the authors used, not even on their own deposited curves. With
their windows the VMPFC cluster appears in these data. It is near the threshold when only valid
trials count, and strong when the amplitudes are shifted to be positive, as in the authors' deposited
regressors, so that missed trials count as the lowest confidence. The notebooks show this as a
variant.

Before using the EEG of this dataset, note that the files named sub-02 repeat those of sub-03, that
the files named sub-01 hold subject 2's recording, and that subject 1's EEG is missing. The channels of every subject are linearly
dependent, so a decoder without a penalty needs the empty combinations removed.
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^##### c042/,/^##### c043/p' $TMPDIR/w/dev_fmri.ipynb.txt | cut -c1-90
cat > $TMPDIR/w/fix1.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from nb1 import *
P=D+'fmri.ipynb'; nb=load(P)
rep(nb,'c012',"so the five missing peaks are lost to the coding","so four of the five missing peaks are lost to the coding")
print(src(cell(nb,'c044'))); save(nb,P)
p=D+'README.md'; s=open(p).read()
a="the files named sub-01 hold subject 2's recording, and that subject 1's EEG is missing. The channels of every subject are linearly\ndependent, so a decoder without a penalty needs the empty combinations removed."
assert a in s
s=s.replace(a,"the files named sub-01 hold subject 2's recording, and that subject 1's EEG is missing. The channels\nof every subject are linearly dependent, so a decoder without a penalty needs the empty combinations\nremoved."); open(p,'w').write(s)
E
executed/gherman-2018/.venv/bin/python $TMPDIR/w/fix1.py $TMPDIR/w; python tools/entry.py --help | head -30; grep -n "def cmd_all\|def all" -A25 tools/entry.py | head -50
```

```
##### c042 tags=['claim:fig5s5-out-of-sample-regressor'] 3.6s
VMPFC
            map found which  clusters  largest Z near peaks  r with deposit
O8a adopted cba   0/1     .         0        0          1.4            0.37
        O8a aaa   0/1     .         0        0          1.5            0.33
        O8a aab   0/1     .         0        0          1.6            0.32
        O8a aba   0/1     .         0        0          1.5            0.32
        O8a abb   0/1     .         0        0          1.6            0.31
        O8a baa   0/1     .         0        0          1.2            0.34
        O8a bab   0/1     .         0        0          1.2            0.34
        O8a bba   0/1     .         0        0          1.2            0.33
        O8a bbb   0/1     .         0        0          1.2            0.32
        O8a caa   0/1     .         0        0          1.4            0.37
        O8a cab   0/1     .         0        0          1.4            0.35
        O8a cbb   0/1     .         0        0          1.4            0.34
O8b adopted cba   0/1     .         0        0          1.4            0.37
        O8b aaa   0/1     .         0        0          1.5            0.33
        O8b aab   0/1     .         0        0          1.6            0.32
        O8b aba   0/1     .         0        0          1.5            0.32
        O8b abb   0/1     .         0        0          1.6            0.31
[... 70 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from nb1 import *
P=D+'fmri.ipynb'; nb=load(P)
rep(nb,'c044',"for O8 a and b (highest Z near the VMPFC peak 1.4)","for O8 a and b and all readings (highest Z near the VMPFC peak 1.6)"); save(nb,P)
E
python3 $TMPDIR/w/fix2.py $TMPDIR/w
cat > $TMPDIR/w/rt.py <<'E'
import yaml,sys
class Dm(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False): return super().increase_indent(flow, False)
def dump(d): return yaml.dump(d,Dumper=Dm,sort_keys=False,width=105,allow_unicode=True)
if __name__=='__main__':
    p='attempts/gherman-2018-01.yaml'; t=open(p).read(); o=dump(yaml.safe_load(t))
    open(sys.argv[1]+'/rt.yaml','w').write(o); print(o==t)
E
for py in python executed/gherman-2018/.venv/bin/python; do $py $TMPDIR/w/rt.py $TMPDIR/w && break; done; diff $TMPDIR/w/rt.yaml attempts/gherman-2018-01.yaml | head -20; diff $TMPDIR/w/rt.yaml attempts/gherman-2018-01.yaml | wc -l
grep -n "verifications" -A60 schemas/attempt.schema.json | head -120; sed -n '/Hand over for verification/,/^## /p' docs/protocol.md | head -120
```

```
False
24,26c24,26
<   - what: The authors' Dryad deposit, data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). DATA.mat decides
<       link-dryad-behaviour. Its amplitudes, windows, model output and regressors, and the ten group maps, are
<       used elsewhere for variants and comparison only.
---
>   - what: The authors' Dryad deposit, data_and_code.zip (md5 4148018b45952762b712cdd67981e0f1). DATA.mat
>       decides link-dryad-behaviour. Its amplitudes, windows, model output and regressors, and the ten
>       group maps, are used elsewhere for variants and comparison only.
40,43c40,43
<     notes: 24 subjects with two runs of 160 trials and fMRI in every run. 3.95% of trials lack a choice or
<       a rating (.04 in the paper). The EEG has 64 channels, of which 58 to 64 are kept. The two runs of subject
<       1 have no EEG, since the files under that name hold subject 2's recording, so two runs lack a data type.
<       No ages are given.
---
>     notes: 24 subjects with two runs of 160 trials and fMRI in every run. 3.95% of trials lack a choice
>       or a rating (.04 in the paper). The EEG has 64 channels, of which 58 to 64 are kept. The two runs
>       of subject 1 have no EEG, since the files under that name hold subject 2's recording, so two runs
>       lack a data type. No ages are given.
48,51c48,51
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/record.py <<'E'
import sys,yaml
sys.path.insert(0,sys.argv[1]); import rt
p='attempts/gherman-2018-01.yaml'; d=yaml.safe_load(open(p))
O={o['claim']:o for o in d['outcomes']}
def dev_swap(o,start,new):
    for i,x in enumerate(o.get('deviations',[])):
        if x.startswith(start): o['deviations'][i]=new; return True
RANK="Combinations of channels that are empty in the deposited files (2 or 3 per subject, finding 12) are left out before decoding. The paper does not mention them."
LOO="Leave-one-trial-out weights of the adopted decoder come from Newton steps from the full fit, with a full refit of any fold that has not settled. Over 92 windows Az differs from refitting every fold by at most 0.0002. For the averaged window every fold is refitted."
for o in d['outcomes']:
    ds=o.get('deviations',[])
    for i,x in enumerate(ds):
        if x.startswith('Assumed, O5 a'): ds[i]=x.replace('O5 b is shown.','O5 b is shown, and so are two readings of "on average" as a condition on the group, one limit for all subjects (c) and no limit within the epoch (d).')
        if x.startswith('Leave-one-trial-out weights'): ds[i]=LOO
        if x.startswith('Registration with ANTs'):
            assert 'The registration does not repeat' in x
            ds[i]=x[:x.index('The registration does not repeat')]+'The seed is fixed, so a run repeats. Other seeds were not run.'
        if x.startswith('Assumed, reading cba'):
            ds[i]='Assumed, reading cba. O10 c, ratings and amplitudes as they are, because the authors\' deposited ratings regressor is the ratings as they are (median r 0.997) and because only this gives the paper\'s correlation of the two ratings regressors, itself a tested claim (fig5s3-regressor-correlation). O11 b, first to last button press, because the Methods say "active behavioural engagement" and the events table gives this duration. O12 a, no derivatives, because the paper names none. All 12 readings are shown.'
    k=next((i for i,x in enumerate(ds) if x.startswith('The EEG is taken as the authors preprocessed')),None)
    if k is not None and o['notebook']=='behaviour_eeg.ipynb': ds.insert(k+1,RANK)
N={
'link-dryad-behaviour':"Each of the 24 deposited subjects has the ratings and accuracy of exactly one subject of the dataset, in the same order, over all 7377 valid trials, with RTs equal to the ms. No valid trial is left out of DATA.mat. At the authors' windows the recomputed y correlates with the deposited y at 0.945 on average (0.85 to 1.00 over 23 subjects).",
'fig2a-peak-time':"Mean peak at 509 ms (SD 277) in the adopted reading, 457 to 538 ms over the readings O5 lists and 433 to 587 ms with the limit read as a condition on the group (c, d), all outside 708 +/- 70.8. Az at the peak is above 0.5 in all 23 subjects (mean 0.630) and above the shuffled threshold in 12. The peak is 495 ms before the mean RT (271 or 287 in the paper). For the averaged window without a penalty 78 of 2553 windows have no finite solution, so its peaks are less certain. The adopted decoder and the ridge fit converged in every window. The stated rule applied to the authors' own deposited Az curves gives 598 ms and the used window in 10 of 24 subjects, or 553 and 672 ms (8 and 11 of 24) as a condition on the group. Five of their windows end later than 100 ms before the subject's mean RT. Question for the paper's authors. How was each subject's window chosen?",
'fig2a-topography':"Three centroparietal sites (P8, C1, CP4) are among the 16 electrodes with the largest mean weight when maps are divided by their norm, and five when divided by their maximum. The criterion asks for three, but about six would be expected by chance, so the evidence is weak. The same decoder with the other limits gives 3 to 5, the averaged windows 1 to 3. At the authors' windows (variant) there are 9 (norm) or 8 (maximum).",
'fig2s1-rating-locked':"The mean Az curve locked to the prompt peaks at 0.533 (baseline before the stimulus) or 0.539 (before the prompt), below 0.556 for the stimulus-locked curve. The order is the same for all three decoders. The deposited curves give 0.541 and 0.577. The margin comes from windows near or after the mean RT. The stimulus-locked maximum is at 980 ms, and up to 900 ms it is 0.538, between the two prompt-locked values. With only windows that end 100 ms before each subject's mean RT it is 0.534. There is no test.",
'fig2b-medium-between':"Mean y -0.41, 0.54 and 1.19 for Low, Medium and High. Medium against High p = 7.8e-12, Medium against Low p = 4.8e-11, also after Bonferroni correction. The order holds in all 23 subjects. With the window averaged first it also holds in all 23, but the scale of y differs widely between subjects and p is 0.043 to 0.24.",
'fig2s2-medium-between-out-of-sample':"Out of sample 0.21, 0.54 and 0.78, p = 8.5e-8 (Medium against High) and 3.9e-6 (against Low). O8 a and b agree. With the window averaged first the order holds in 20 to 22 subjects but no difference is significant.",
'out-of-sample-agreement':"Mean Pearson R 0.883 over High and Low trials (Spearman 0.873). The other decoders give 0.841 to 0.881 with every fold refitted. Over all trials R is 0.933. The deposited values give 0.891 over High and Low trials and 0.933 over all, so the printed .93 seems to include Medium trials.",
'fig2c-component-predicts-accuracy':"Mean logistic slope positive with t(22) = 6.80 (as it is) and 7.10 (z-scored), p below 1e-6, positive in 22 of 23 subjects. All readings agree. The deposited y gives t(23) = 8.00 and 8.13, the paper 8.6.",
'fig2d-correct-above-error':"0.647 on correct and 0.227 on error trials, t(22) = 7.38, p = 2.2e-7, higher when correct in 22 of 23 subjects. With the window averaged first it is higher in 20 or 21 subjects but p is 0.092 to 0.14. The deposited y gives the paper's t(23) = 7.58.",
'fig2e-correct-trials-only':"-0.38, 0.55 and 1.20 on correct trials, p = 3.3e-10 (Medium against High) and 1.3e-11 (against Low). With the ridge decoder p = 0.036 and 0.074.",
'error-trials-only':"-0.44, 0.53 and 1.21 on error trials, p = 6.6e-7 (Medium against High) and 1.4e-8 (against Low). No subject lacks error trials in a group (fewest 5). With the ridge decoder both p are 0.11.",
'component-stimulus-duration':"Mean Pearson R -0.122 and Spearman -0.129, negative and weaker than -0.27 but outside -0.15 +/- 0.015. The criterion lets the kind of correlation vary and not the peak window. With O5 b Spearman R is -0.136, and with no limit (d) both are inside the tolerance (-0.138, -0.143), so counting these windows would make it reproduced. At the authors' windows (variant) they are -0.156 and -0.155.",
'component-autocorrelation':"Mean R2 0.0248 under O9 a and 0.0201 under b and c, below the tolerance, which starts at 0.025. It misses by 0.0002, so the outcome follows the criterion but decides little. O5 b and d give 0.0260 and the authors' windows (variant) 0.0266, inside it. Five unrelated predictors would give 0.021 with these trial numbers, and the adjusted R2 is 0.004. That earlier amplitudes explain little holds in every reading.",
'fig2f-alpha-no-effect':"y is higher by 0.082 (SD 0.271) on high-alpha trials, t(22) = 1.46, p = 0.159. The absence is not firm. With P sites added p = 0.043, and with one limit for all peak windows (O5 c) p = 0.028 and 0.016. The paper has p = 0.19.",
'component-identical-blocks':"Mean R 0.000 (95% CI -0.036 to 0.036), t(22) = 0.00, p = 0.998. No reading gives p below 0.05 (lowest 0.066).",
'fig2g-repeat-same-direction':"Probability of repeating 0.550, 0.530 and 0.581 after low, medium and high y, F(2,44) = 2.95, p = 0.063. High exceeds Low with corrected p = 0.666. The six ways of making bins and pairs give ANOVA p of 0.063 to 0.321 with the adopted decoder, and five seeds 0.058 to 0.071. With the window averaged first and O5 a the ANOVA has p = 0.009 (no penalty) and 0.006 (ridge), with Low against High at 0.046 and 0.050. The deposited P_repeat gives the paper's F = 5.89, while this procedure on the deposited y gives F = 3.03, p = 0.058. Question for the paper's authors. Which trials were made equal in number, and which trials formed the bins?",
'repeat-no-overall-effect':"F(2,44) = 0.87, p = 0.426, and 0.381 to 0.426 over five seeds. No reading of the decoder gives p below 0.05. At the authors' windows (variant) p = 0.047, and with the deposited y (variant) p = 0.015.",
'repeat-no-effect-opposite-direction':"F(2,44) = 0.07, p = 0.935, and 0.935 to 0.955 over five seeds. No reading gives p below 0.05.",
'fig3d-model-neural-confidence':"Median R 0.140 (-0.172 to 0.349 over ten fits), median p = 0.422. Over five seeds the median is 0.139 to 0.180. No reading of the decoder is significant in the median. The deposited model output and y give the printed values (R = 0.477, p = 0.019). With the deposited y and new fits R is 0.003 to 0.458, so the correlation depends on the random draws of the one fit it was computed from. Question for the paper's authors. Was the model fitted once, or was one fit chosen?",
'mediation':"Indirect effect 0.013, p = 0.316 (bias-corrected) and 0.384 (percentile). Path from delta-e to y p = 0.388, path from y to ratings p = 0.0007. Over five seeds the bias-corrected p of the indirect effect is 0.316 to 0.585. No reading gives a significant indirect effect. The deposited model output and y give p = 0.0032, 0.0006 and 0.0015, so the difference has the same source as in fig3d-model-neural-confidence.",
'yconf-rating-correlation':"Mean Pearson R 0.396 (SD 0.071). Over the readings of the decoder and window 0.376 to 0.404. Spearman 0.442, outside tolerance.",
'fig4a-ratings-positive-decision':"7 of the 12 peaks are found in the adopted reading (cba), both striatal and both orbitofrontal peaks, [2, 36, 6], [-28, -18, 2] and [4, -102, 8]. Under aaa, demeaned ratings, 12 of 12 are found and the outcome would be reproduced. Readings with derivatives find 3 or 4. With missed trials in regressors of their own (variant) 11 are found, so the lost peaks follow from coding a missed trial as a rating of 0. Without subjects 6 and 11, 6 are found. The amygdala or hippocampus, named in the text only, has 744 significant voxels. The authors' map gives 12 of 12 with this procedure and correlates with the adopted map at 0.71. Question for the paper's authors. Were the ratings centred, and were derivatives in the model?",
'ratings-negative-decision':"5 of 5 peaks in the adopted reading (cba), and significant voxels in the anterior insula (343) and frontal operculum (301). Under aaa, demeaned ratings, 1 of 5 is found and the outcome would be not reproduced. The four readings with ratings as they are find 5, the eight with demeaned ratings 1 or 2. With missed trials apart (variant) 3 are found, so part of the effect is that a missed trial counts as a rating of 0.",
'fig4b-ratings-negative-rating-phase':"23 of 25 peaks in the adopted reading (cba). The map correlates with the authors' at 0.86. Under aaa, demeaned ratings, 18 are found and the outcome would be partially reproduced. Readings with derivatives find 1 to 5. With missed trials apart (variant) 20 are found.",
'ratings-positive-rating-phase':"4 of 5 peaks in the adopted reading (cba). [38, -14, 70] is missed (Z 2.8 nearby), as it is in the authors' own map with this procedure. Under aaa, demeaned ratings, 2 are found and the outcome would be not reproduced. The other readings find 2 or 3. With missed trials apart, or without subjects 6 and 11, 3 are found.",
'fig5-vmpfc':"No positive cluster passes the threshold in any of the 12 readings. The highest Z within 8 mm of [-8, 40, -14] is 1.2 in the adopted reading and at most 1.7 in the others, so there is no cluster whose size, peak or extent could be given. The other limits for the window give none there (Z at most 2.2). Variants. With the authors' windows and y shifted so that its lowest value is 0, a cluster of 1736 voxels has its peak at [-4, 34, -16] (Z 3.95), 7 mm from the paper's, and reaches the subcallosal cortex (451 voxels) and not the accumbens. The shift codes missed trials as the lowest confidence. With missed trials in a regressor of their own the cluster is weaker (973 voxels, Z 2.7), as with demeaned y (894, Z 2.7), and it is absent with y as it is (Z 2.2). With the deposited y and 23 subjects only the shifted y gives it. No variant with this attempt's windows does. Question for the paper's authors. How was each subject's window chosen? Question for the paper's authors. Was a constant added to y_CONF before convolution, and how do missed trials enter the modulated regressors?",
'fig5-precentral':"No positive cluster there in any reading. The highest Z within 8 mm of [30, -20, 64] is 0.8 in the adopted reading, at most 1.0 in the others and at most 2.8 in the variants.",
'vmpfc-not-in-ratings':"In the criterion's reading (aaa) no significant Ratings_DEC cluster overlaps the 8 mm sphere, in the full model (highest Z 2.538) or without y_CONF (2.529). The threshold is 2.57 and the nearest significant cluster is 2 mm away in both, so the outcome is at its edge and is no evidence of an absence. With O11 b (baa) 1 and 3 voxels overlap. In the reading adopted elsewhere (cba) the whole sphere is significant in both models (Z 3.92 and 4.19). In the authors' own VMPFC cluster aaa has 101 and 235 significant voxels, and the authors' ratings map 9. Earlier passes of this code with an unseeded registration, outside the executed notebook, gave 0, 0 and 3 overlapping voxels.",
'fig5s1-pcc-without-ratings':"Without Ratings_DEC y_CONF has no significant voxel in the posterior cingulate or precuneus in any reading. With the authors' windows (variant, reading cba) there are 754 and 503 there without Ratings_DEC, against 31 and 0 in the full model.",
'rating-phase-no-vmpfc':"No cluster of either sign overlaps the 8 mm sphere in any reading. The highest absolute Z there is 1.00 in the criterion's reading and at most 1.32 in the others. y has no effect there in the decision phase either (fig5-vmpfc), so this absence says little.",
'fig5s2-rating-phase-clusters':"No positive cluster in any reading, so 0 of 5 regions. The highest Z in the brain is 3.24 to 3.45 over the readings, in clusters below the size limit. No negative cluster passes either, as the claim says. The authors' map has voxels in all five regions.",
'fig5s3-regressor-correlation':"Mean R over 48 runs -0.129 with the ratings as they are and high-pass filtered regressors (O10 c, ii), within tolerance. Unfiltered -0.064. Demeaned ratings give 0.467 and 0.409, which would count as highly correlated by the criterion's limit. The authors' deposited regressors, which leave out the rest breaks, give -0.182. This value is also one of the two grounds for adopting O10 c elsewhere, so the match does not support that reading independently.",
'fig5s4-separate-phase-glms':"(A) fails in every reading, with no y_CONF cluster near [-8, 40, -14] (Z at most 1.6). (B) 8 of 12 and (C) 22 of 25 in the adopted reading. The rating model needs no EEG, and with all 24 subjects (C) is also 22. The ratings effects are nearly those of the full model (7 and 23).",
'fig5s5-out-of-sample-regressor':"No positive cluster at either peak for O8 a and b in any reading (highest Z near the VMPFC peak 1.6). In the authors' own out-of-sample map the VMPFC cluster passes and the precentral cluster has 108 voxels, below the paper's limit of 162.",
'response-regressor-control':"Neither region is found in any reading, as in the main model. The sentence itself, that the extra regressor changes nothing, holds here. The y maps with and without it correlate at 0.992 (adopted reading).",
'fig6-ppi':"Three of the four regions are found in the adopted reading of the seed voxels (d), [16, 18, -16], [-28, 28, -20] and [-40, 46, 4]. [48, 22, 30] has Z of -2.5 nearby without a cluster that passes. With the whole sphere (a) or the voxels of highest own y_CONF Z (c) two are found, and reading b leaves no subject with seed voxels in both runs. The two centrings are one model and give the same map. The map correlates with the authors' at 0.68. With the authors' own cluster as the region (variant) 1, 0 or 4 regions are found for readings a, c and d. The peaks lie near the threshold, and earlier passes with an unseeded registration, outside the executed notebook, gave 2 or 3 for a and d and 0 to 2 for c. Question for the paper's authors. How many voxels were kept per subject, and by which correlation?",
}
for k,v in N.items(): O[k]['notes']=v
M={'fig2a-peak-time':509,'out-of-sample-agreement':0.883,'component-stimulus-duration':-0.122,'component-autocorrelation':0.0248,'fig3d-model-neural-confidence':0.14,'yconf-rating-correlation':0.396}
for k,v in M.items(): assert 'measured' in O[k]; O[k]['measured']=v
O['fig2a-topography']['outcome']='reproduced'; O['component-autocorrelation']['outcome']='not_reproduced'; O['fig2g-repeat-same-direction']['outcome']='not_reproduced'
dev_swap(O['vmpfc-not-in-ratings'],'O10 a and O12 a are fixed','O10 a and O12 a are fixed by the criterion. O11 a is used with them. With O11 b one voxel overlaps in the full model.')
dev_swap(O['fig6-ppi'],'Assumed, the seed region','Assumed, the seed region is an 8 mm sphere at [-8, 40, -14], because the group cluster of fig5-vmpfc, which the criterion names, was not found. The criterion gives no substitute.')
F=d['findings']
def fs(i,a,b): assert a in F[i]['statement'],(i,a); F[i]['statement']=F[i]['statement'].replace(a,b)
F[5]['statement']="How was each subject's EEG window chosen? The paper describes the window of highest Az ending at least 100 ms before the mean response time, and the Figure 2 legend says \"on average\". On the authors' own deposited Az curves a limit for each subject gives a mean of 598 ms, not 708, and the window they used in 10 of 24 subjects (subject 8 has its highest Az at 130 ms and was analysed at 830). Five of their windows end later than the limit. One limit for the whole group gives 553 ms and 8 of 24, and no limit 672 ms and 11 of 24. The VMPFC and posterior cingulate results depend on it."
F[6]['statement']="Was a constant added to y_CONF before convolution? The deposited y_CONF regressors follow y plus an offset near minus its lowest value in all 48 runs (median r 0.998, against 0.70 for y as it is). The paper does not mention it. It matters because missed trials then count as the lowest confidence. At the authors' windows the VMPFC effect here has Z 3.9 with such an offset, 2.7 when missed trials have a regressor of their own, and 2.2 (no cluster) with y as it is. How were missed trials and the centring of ratings, alpha and RT handled?"
F.append(dict(kind='other',statement="The channels of every EEG recording are linearly dependent. In 22 subjects three and in one two combinations of channels are empty down to the rounding of single precision (singular values up to 1.2e-8 of the largest, against 1.7e-3 for the smallest kept). The files do not say so. A decoder or source model without a penalty can give these combinations very large weights and turn rounding error into signal. Leaving them out is enough.",severity='minor',notebook='behaviour_eeg.ipynb',output='finding-eeg-rank',about='data'))
assert len(F)==12
r,q,n='reproduced','partially_reproduced','not_reproduced'
NUM="Outcome kept. The decoder was corrected in this round (empty channel combinations left out, see fig2a-peak-time), so the numbers differ. "
B1=" The other decoder readings are unreliable. The leave-one-out weights are a few undamped Newton steps from the full fit, which works for the adopted samples decoder and fails when trials are separable or nearly so. All mean and mean, ridge peaks (382 to 401 ms) and everything built on them should be disregarded, and \"not reproduced under every reading\" is unproven. loo_exact is described as the check of this step, but no cell runs it, and convergence is not reported."
B5=" The authors' own Az curves under the stated rule give 598 ms, not 708. The legend says the period ends \"on average\" at least 100 ms before mean RT, which could be a group-level condition, a reading O5 does not list."
V={
'link-design':(q,"24 subjects, 2 × 160 trials, 0.0395 invalid. Subject 1's two runs have no usable EEG, which is within \"up to three runs\". Subject 2's EEG is present but misfiled. No other file in the snapshot could hold subject 1's EEG.","No change needed."),
'link-dryad-behaviour':(r,"24 of 24 match on rating and accuracy, with an RT difference of 0.","No change to the outcome. The check of the decoder against the deposited y was updated."),
'behaviour-rt-accuracy':(r,"994.3 ms and 75.97%.","No change needed."),
'fig1b-full-scale':(r,"22 of 24 subjects used all nine ratings.","No change needed."),
'fig1c-confidence-accuracy':(r,"R = 0.297, t(23) = 13.89.","No change needed."),
'fig1d-confidence-rt':(r,"R = -0.268, t(23) = -7.79.","No change needed."),
'ratings-autocorrelation':(r,"R² is 0.072, 0.064 and 0.064, all within 0.063 to 0.077.","No change needed."),
'ratings-identical-blocks':(r,"R = 0.022, p = 0.247.","No change needed."),
'fig2a-peak-time':(n,"Mean peak is 488 ms (O5a) or 506 ms (O5b) against 708 ± 70.8."+B1+B5,"Outcome kept, now 509 ms. The averaged-window decoders were computed again with every fold refitted until it converged. They give 457 to 481 ms under O5 a and b, so no valid reading is within tolerance. A new cell compares the adopted decoder with refitting every fold on 92 real windows (largest difference in Az 0.0002) and prints the windows that did not converge (78 of 2553 for the averaged window without penalty, none for the others). While checking this, the attempt found an error the report did not name. The deposited channels are linearly dependent, and the decoder gave the empty combinations weights that added rounding noise to Az and moved some peaks. They are now left out, which changed all EEG numbers. The limit was also applied as a condition on the group, in two ways (c, d), which give 520 and 587 ms here and 553 and 672 ms on the authors' curves. The gap in O5 was added to questions/gherman-2018.yaml."),
'fig2a-topography':(q,"2 centroparietal sites in the top 16 (adopted). O5b gives 3 to 4. About 5.8 are expected by chance, so even the pass mark of 3 is weak.","Outcome changed to reproduced. With the corrected decoder three sites are among the 16 (five with the other normalisation), which meets the criterion as written. The text says that this is below the number expected by chance and so weak evidence."),
'fig2s1-rating-locked':(r,"Maximum 0.5535 (stimulus) against 0.5364 and 0.5410 (prompt). The margin comes from the last window. The stimulus-locked maximum is at 1000 ms, after many subjects' mean RT. At the printed 100 ms steps before that, the curve is at most 0.531, below both prompt-locked maxima. The criterion as written is still met. The two curves also use different numbers of leave-one-out steps, which is negligible.","Outcome kept. The notebook now prints the stimulus-locked maximum up to 900 ms (0.538) and over windows that end before each subject's own limit (0.534), and the conclusion says that the margin comes from late windows. Both curves now use the same number of steps."),
'fig2b-medium-between':(r,"-0.43 < 0.55 < 1.22, both p < 1e-8.",NUM+"Now -0.41, 0.54 and 1.19."),
'fig2s2-medium-between-out-of-sample':(r,"0.15 < 0.55 < 0.78, p = 6e-5 and 2e-4, under O8a and O8b. For the averaged window the out-of-sample Low mean is +110 and High is -108, which shows the failure of the leave-one-out step.",NUM+"With every fold refitted the averaged windows also give Low below Medium below High, though without significance."),
'out-of-sample-agreement':(r,"R = 0.873 (Pearson) and 0.867 (Spearman). The lower limit is 0.837. For the averaged window R is 0.44 to 0.49, the same failure of the leave-one-out step.",NUM+"Now 0.883. The averaged windows give 0.841 to 0.881 when refitted, so the text no longer says that the result rests on the adopted decoder."),
'fig2c-component-predicts-accuracy':(r,"t(22) = 6.65 raw and 6.88 z-scored.",NUM+"Now 6.80 and 7.10."),
'fig2d-correct-above-error':(r,"t(22) = 7.47, in 22 of 23 subjects.",NUM+"Now t(22) = 7.38."),
'fig2e-correct-trials-only':(r,"Order holds, both p < 1e-7.",NUM.strip()),
'error-trials-only':(r,"Order holds, both p < 1e-7, no subject left out.",NUM+"Medium against High now has p = 6.6e-7."),
'component-stimulus-duration':(q,"Adopted: -0.121 (Pearson) and -0.133 (Spearman), outside -0.165 to -0.135. O5b with Spearman gives -0.1352, just inside the -0.135 limit. The criterion cites only O1, so I kept the adopted window and \"partial\". If O5 readings count, it is \"reproduced\".","Outcome kept for the same reason. The text now says that counting the readings of O5 would make it reproduced."),
'component-autocorrelation':(r,"R² = 0.0269 under O9a, within 0.025 to 0.035. O9b and c give 0.023. About 0.021 is expected with no relation.","Outcome changed to not reproduced. With the corrected decoder R² is 0.0248 under O9 a, 0.0002 below the tolerance, and the criterion has no partial grade. The peak window is held at the adopted one, as for component-stimulus-duration, although O5 b would give 0.0260. The text says that a miss of this size decides little."),
'fig2f-alpha-no-effect':(r,"p = 0.294 (main) and 0.103 (O13b).","Outcome kept, now p = 0.159. O13 b now gives p = 0.043, and the text says that the absence is not firm."),
'component-identical-blocks':(r,"R = -0.020, p = 0.213.",NUM+"Now R = 0.000, p = 0.998."),
'fig2g-repeat-same-direction':(q,"ANOVA p = 0.002 with High above Low, but corrected Low-High p = 0.157. All six ways and five seeds agree.","Outcome changed to not reproduced. With the corrected decoder the ANOVA has p = 0.063 (0.063 to 0.321 over the six ways, 0.058 to 0.071 over five seeds), and partial needs p below 0.05. The text says that the result is unstable, since the averaged windows give p = 0.006 to 0.009 under O5 a."),
'repeat-no-overall-effect':(r,"p = 0.147. The deposited y gives p = 0.015 in the same code.",NUM+"Now p = 0.426."),
'repeat-no-effect-opposite-direction':(r,"p = 0.421.",NUM+"Now p = 0.935."),
'fig3b-model-accuracy':(r,"Median R = 0.752. Other seeds give 0.721 to 0.754.","No change needed."),
'fig3c-model-rt':(r,"Mean R = 0.969. Every subject has p < 0.05 in all fits.","No change needed."),
'fig3d-model-neural-confidence':(n,"Median R = 0.18, p = 0.42. No seed set has a median p below 0.23.",NUM+"Now median R = 0.14."),
'mediation':(n,"Indirect effect p = 0.24 (bias-corrected) and 0.31 (percentile). Path a is also not significant.",NUM+"Now p = 0.316 and 0.384."),
'yconf-rating-correlation':(r,"Pearson R = 0.391, SD 0.074.",NUM+"Now 0.396, SD 0.071."),
}
B2=" O10c was picked because it yields the paper's -0.13, which is itself a tested claim. The deposited regressor was also cited. This is a reasonable inference, but the statement that the choice came before any group map cannot be verified. Both outcomes should be stated."
RB="Outcome kept, with both outcomes now stated in the notebook, the README and the notes. A new cell gives the outcome under all 12 readings. The statement on when the choice was made was deleted, since no output can show it. The text says that O10 c rests on the deposited ratings regressor as well as on -0.13. "
V.update({
'fig4a-ratings-positive-decision':(q,"7 of 12 peaks under cba (partial) and 12 of 12 under aaa (reproduced). Depends on the reading."+B2,RB+"A model with missed trials in their own regressors finds 11."),
'ratings-negative-decision':(r,"4 of 5 under cba (reproduced) and 1 of 5 under aaa (not reproduced). Depends on the reading."+B2,RB+"A model with missed trials in their own regressors finds 3."),
'fig4b-ratings-negative-rating-phase':(r,"23 of 25 under cba (reproduced) and 18 of 25 under aaa (partial). Depends on the reading."+B2+" The deposited rating-phase map correlates 0.86 with the one here.",RB+"A model with missed trials in their own regressors finds 20."),
'ratings-positive-rating-phase':(r,"4 of 5 under cba (reproduced) and 2 of 5 under aaa (not reproduced). Depends on the reading."+B2,RB+"A model with missed trials in their own regressors finds 3."),
'fig5-vmpfc':(n,"No cluster in any of the 12 readings. Z near the peak is at most 0.5. The paper's peak-window rule cannot be recovered, and the y_CONF fMRI claims depend on it. The authors' windows alone do not recover the VMPFC. They do so only with y shifted so its minimum is 0 (1248 voxels). The shift makes missed trials count as the lowest confidence. The write-up should say that the VMPFC effect appears to depend on this coding. Whether missed trials drive the effect needs the shifted-y model with missed trials in their own regressor.","Outcome kept. The model with missed trials in their own regressor was added. At the authors' windows it gives a VMPFC cluster of 973 voxels at Z 2.7, against 1736 voxels and Z 3.9 with the shifted y, and with the deposited y no cluster. In this run demeaned y at the authors' windows also gives one (894 voxels, Z 2.7). So the strength of the effect depends on coding missed trials as the lowest confidence, and what is left on valid trials is at the threshold. The notebook, the README and finding 7 say so. Windows chosen by the two group-level limits were added and give no VMPFC cluster."),
'fig5-precentral':(n,"No cluster in any reading. Z is at most 0.9.","Outcome kept. The new variants give none there either."),
'vmpfc-not-in-ratings':(r,"No overlap in either model under aaa, the reading the criterion fixes. Very fragile. Under aaa the sphere's maximum Z prints as 2.57, equal to the threshold. In the full model, all 11 other readings overlap. Under the adopted cba, all 257 voxels are significant in both models. Inside the authors' own cluster, even aaa overlaps by 189 and 232 voxels. The criterion gives \"reproduced\", but the evidence does not support an absence. Needed are the unrounded maximum Z and the distance from the sphere to the nearest significant cluster.","Outcome kept, as the criterion gives it. Z is printed to four decimals (2.5377 and 2.5293, threshold 2.57), with the nearest significant cluster 2 mm from the sphere in both models. The text says that this is not evidence of an absence. The registration now has a fixed seed, so the notebook repeats. Before, it did not, because the library ignored the seed it was given."),
'fig5s1-pcc-without-ratings':(n,"0 voxels with and without Ratings_DEC, in all 12 readings.","No change to the outcome. The variant at the authors' windows was updated."),
'rating-phase-no-vmpfc':(r,"Maximum absolute Z is 0.86 under aaa, with no overlap in any reading.","No change to the outcome. The highest absolute Z is now 1.00."),
'fig5s2-rating-phase-clusters':(n,"0 of 5 regions in all readings.","No change needed."),
'fig5s3-regressor-correlation':(r,"-0.1295 (O10c, high-pass), and the criterion accepts one reading. Demeaned ratings give +0.41 to +0.47. O10c was picked because it yields the paper's -0.13, which is circular for this claim.","Outcome kept. The text now says that the choice of O10 c is circular for this claim and that the match is no independent support for it."),
'regressor-vif':(q,"1.79 to 1.87 under the fixed readings (2.97 to 3.04 under cba). Outside 3.21 to 3.93 but below 5.","No change needed."),
'fig5s4-separate-phase-glms':(n,"Part A (VMPFC) fails in every reading, and both passing grades need it. The rating-phase-only GLM uses neither y nor alpha, so part C could have had 24 subjects.","Outcome kept. Part C with 24 subjects was added and finds 22 of 25 peaks, as with 23."),
'fig5s5-out-of-sample-regressor':(n,"Neither region is found, under O8a or O8b.","No change needed."),
'response-regressor-control':(n,"Neither region is found. The y map itself barely changes (r = 0.993).","No change needed."),
'fig6-ppi':(q,"3 of 4 with the sphere seed (voxel choices a and d), 1 of 4 with c. The seed is a substitute. The criterion takes the seed from the group VMPFC cluster, which was not found. The claims file allows the sphere as a fallback only for the two absence claims, so it is the author's assumption. The outcome changes with voxel choice. Choice b could not be run, because 46 runs had no seed voxels. Centrings i and ii are algebraically the same model, so they are not two independent readings.","Outcome kept, marked as resting on an assumption. The text says that the criterion names no substitute for the seed and that i and ii are one model, which a new line of output confirms. In this run d finds 3 and a and c find 2, all partial."),
})
assert set(V)==set(O) and len(V)==46, set(O)^set(V)
from collections import Counter
print(Counter(v[0] for v in V.values()))
d['verifications']=[dict(date='2026-12-31',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The executed notebooks with the conclusion cells and the summary removed, the helper modules, the claims file and the paper. The verifier ran helper functions on synthetic input and queried the archive. It did not download the dataset or re-run the notebooks, so its numbers rest on their stored outputs. It agreed with all 46 outcomes and found none blocked. Points answered under single claims are not repeated here. FSL is replaced by custom code, which is disclosed, and its synthetic checks of it were acceptable (its problem 9), so nothing was changed. Registration quality could not be judged, so outlines of the template on the mean BOLD of all 24 subjects, details for subjects 6 and 9, and the coverage and signal of the VMPFC and orbitofrontal cortex were added. The events of subject 6 run 2 and subject 11 run 1 cannot be confirmed (its problem 11), so the ratings maps are also shown without these two subjects. Subject 1's deposited amplitudes no longer enter the common voxel mask. When the cba reading was chosen cannot be shown by any output. The reasons below join the row of its outcome table with the points of its list of problems on that claim. Cell numbers are left out, as they do not match the present notebooks.",
 results=[dict(claim=o['claim'],agrees=True,outcome=V[o['claim']][0],reason=V[o['claim']][1],response=V[o['claim']][2]) for o in d['outcomes']])]
print(Counter(o['outcome'] for o in d['outcomes']))
t=rt.dump(d); assert '—' not in t and 'rather' not in t.lower()
assert yaml.safe_load(t)==d
open(p,'w').write(t)
E
sed -i 's/width=105/width=100/' $TMPDIR/w/rt.py
cp attempts/gherman-2018-01.yaml $TMPDIR/w/attempt_before.yaml
PY=python; python -c 'import yaml' || PY=executed/gherman-2018/.venv/bin/python
$PY $TMPDIR/w/rt.py $TMPDIR/w; diff $TMPDIR/w/rt.yaml attempts/gherman-2018-01.yaml | wc -l
$PY $TMPDIR/w/record.py $TMPDIR/w
cat > questions/gherman-2018.yaml <<'E'
# Questions from attempt gherman-2018-01 (author revision after verifier round 1, 2026-12-31) about
# the claims file claims/gherman-2018.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: openneuro:ds002739
paper: doi:10.7554/elife.38293
questions:
- claim: fig2a-peak-time
  asked: 2026-12-31
  question: O5 reads the limit on the peak window as a condition on each subject, with (a) the end or
    (b) the centre of the 60 ms window at least 100 ms before the subject's mean RT. The Figure 2
    legend says that the period ends "on average" at least 100 ms before the mean response times.
    Should O5 also list the limit as a condition on the group, either one limit for all subjects or
    a check on the mean over subjects?
  passage: Figure 2 legend, "the discrimination period ending, on average, at least 100 ms" before
    subjects' mean response times.
  why: Five of the 24 windows the authors deposited end later than 100 ms before the subject's mean
    RT, so a condition on each subject cannot be the rule they used. The group readings do not
    settle it. On the authors' own Az curves O5 a gives a mean peak of 598 ms and their window in 10
    of 24 subjects, one limit for all subjects 553 ms and 8, and no limit 672 ms and 11, against the
    708 ms printed. In the attempt they give 520 and 587 ms, so the claim is not reproduced under
    any of them. The y_CONF claims, in EEG and fMRI, take their window from this rule.
E
ls questions schemas | head -40; python tools/entry.py check entries/gherman-2018 2>&1 | tail; grep -n seed_sensitive -B2 -A6 schemas/attempt.schema.json | head -30; grep -n "seed_sensitive" docs/protocol.md; date -u
```

```
True
0
Traceback (most recent call last):
  File "/tmp/claude-1001/w/record.py", line 71, in <module>
    assert len(F)==12
           ^^^^^^^^^^
AssertionError
questions:
README.md
adams-2017.yaml
aimon-2019.yaml
allen-2026.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
ammann-2025.yaml
arsenault-2019.yaml
asari-2009.yaml
ashworth-2025.yaml
atanas-2023.yaml
athalye-2023.yaml
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/len(F)==12/len(F)==13/; s/finding 12)/finding 13)/' $TMPDIR/w/record.py; sed -n '184,196p;211,217p' $TMPDIR/w/dev_behaviour_eeg.ipynb.txt | cut -c1-900
python $TMPDIR/w/record.py $TMPDIR/w && python tools/entry.py check entries/gherman-2018 2>&1 | tail -5; git status --short | head; date -u
```

```
##### c008 tags=['finding-eeg-files-misassigned'] 39.2s
run 1: sizes 792268492 792268492 ; identical 1 MB pieces: 5 of 5
run 2: sizes 792685917 792685917 ; identical 1 MB pieces: 5 of 5
file sub-01 run 1: z at lag 0 with the events of sub-01 -0.9, of sub-02 11.7, highest of the other 22 2.0
file sub-01 run 2: z at lag 0 with the events of sub-01 -0.9, of sub-02 12.5, highest of the other 22 1.9

##### c009 tags=['finding-eeg-subject-1-missing'] 0.0s
run 1: strongest answers to sub-01's stimuli: [('sub-05', 12.3, 'own', 13.1), ('sub-19', 2.1, 'own', 12.1), ('sub-09', 1.9, 'own', 12.0)]
run 2: strongest answers to sub-01's stimuli: [('sub-21', 1.6, 'own', 6.6), ('sub-18', 0.8, 'own', 10.6), ('sub-07', 0.7, 'own', 12.7)]
sub-01 and sub-05, run 1: stimulus onsets differ by 0.03 s, SD 0.032 s (the same trial timing)
agreement of y with the authors' deposited y: sub-05 1.00; sub-02, from the files named sub-01, 0.85

##### c010 tags=['finding-tconf-constant'] 0.0s
##### c012 tags=['finding-eeg-clock-jumps'] 24.2s
sub-05 run 2: after trial 126, EEG interval 17.4 s, fMRI interval 37.4 s; z before 12.3, after 5.5
sub-14 run 1: after trial 108, EEG interval 37.7 s, fMRI interval 47.7 s; z before 13.1, after 7.4
sub-14 run 2: after trial 98, EEG interval 8.4 s, fMRI interval 18.4 s; z before 12.3, after 9.3
sub-15 run 2: after trial 134, EEG interval 8.4 s, fMRI interval 18.4 s; z before 12.5, after 4.5

##### c012b tags=['finding-eeg-rank'] 15.1s
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/(r 0\.82)/(r 0.85)/; s/at r 0\.99)/at r 1.00)/' attempts/gherman-2018-01.yaml; grep -c "r 0.85)\|r 1.00)" attempts/gherman-2018-01.yaml; grep -n "r 0.82\|r$" attempts/gherman-2018-01.yaml | head
ls -la questions/gherman-2018.yaml; date -u
python tools/entry.py all entries/gherman-2018 > $TMPDIR/w/final_run.txt 2>&1; echo exit $?; tail -25 $TMPDIR/w/final_run.txt; date -u
```

```
2
44:  - claim: link-dryad-behaviour
47:    output: claim:link-dryad-behaviour
131:      asks for three, but about six would be expected by chance, so the evidence is weak. The same decoder
156:      decoders. The deposited curves give 0.541 and 0.577. The margin comes from windows near or after
225:      to 0.881 with every fold refitted. Over all trials R is 0.933. The deposited values give 0.891 over
260:  - claim: fig2d-correct-above-error
263:    output: claim:fig2d-correct-above-error
470:      - The model is fitted ten times per subject and seed and the median is the outcome (O14). The paper
480:      - The model is fitted ten times per subject and seed and the median is the outcome (O14). The paper
506:      - The model is fitted ten times per subject and seed and the median is the outcome (O14). The paper
-rw-r--r-- 1 runner runner 1561 Dec 31 19:39 questions/gherman-2018.yaml
Thu Dec 31 19:40:11 UTC 2026
exit 0
Installed kernelspec registry-gherman-2018 in executed/gherman-2018/.venv/share/jupyter/kernels/registry-gherman-2018
0 error(s)
pass  behaviour_eeg.ipynb  (2412 s)
pass  fmri.ipynb  (2686 s)
Thu Dec 31 21:05:33 UTC 2026
[This command modified 1 file you've previously read: attempts/gherman-2018-01.yaml. Call Read before editing.]
```

**Agent**

Both notebooks passed, in 40 and 45 minutes. Next I'm comparing their outputs with the dev outputs the prose was written from.

**Agent calls Bash**

```bash
ls executed/gherman-2018 | head -20
cat > $TMPDIR/w/cmp.py <<'E'
import json,sys,re,glob
w=sys.argv[1]
for n in ('behaviour_eeg','fmri'):
    f=[p for p in glob.glob(f'executed/gherman-2018/**/{n}.ipynb',recursive=True) if 'handover' not in p and '.venv' not in p]; print(f)
    nb=json.load(open(f[0])); dev=open(f'{w}/dev_{n}.ipynb.txt').read()
    parts={m.group(1):m.group(2) for m in re.finditer(r'^##### (\S+) tags=[^\n]*\n(.*?)(?=^##### |\Z)',dev,re.S|re.M)}
    for c in nb['cells']:
        if c['cell_type']!='code': continue
        o=''.join(''.join(x.get('text',[])) for x in c['outputs'] if x['output_type']=='stream')
        err=[x for x in c['outputs'] if x['output_type']=='error']
        a=[l.strip() for l in o.splitlines() if l.strip()]; b=set(l.strip() for l in parts.get(c['id'],'').splitlines() if l.strip())
        d=[l for l in a if l not in b]
        if err or d: print('==',c['id'],'ERR' if err else '',len(d),'of',len(a)); [print('   ',l[:200]) for l in d[:8]]
E
python $TMPDIR/w/cmp.py $TMPDIR/w; date -u
```

```
behaviour_eeg.ipynb
fmri.ipynb
result.json
['executed/gherman-2018/behaviour_eeg.ipynb']
== c002  1 of 1
    EEG of 23 subjects decoded, 1163 s since the start
== c072  1 of 9
    2402 s since the start
== c077  1 of 20
    2403 s since the start
['executed/gherman-2018/fmri.ipynb']
== c003  1 of 1
    24 subjects, 157 maps each, 2410 s since the start
== c008  1 of 2
    179 group maps, 2569 s since the start
== c010  2 of 21
    cba, missed trials apart 11/12 +++++++++++.        13     6429 5.3 4.5 4.1 3.8 4.0 3.4 3.0 4.0 4.1 3.7 4.2 3.4            0.77
    aaa, missed trials apart 12/12 ++++++++++++         9     8071 5.4 4.6 4.0 3.9 3.7 4.2 3.4 3.9 3.9 4.5 4.4 3.5            0.74
== c011  1 of 21
    cba, missed trials apart   3/5 +++..         2     1207 5.1 3.8 3.1 3.1 2.7
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la --time-sort=yes --time-style=full-iso $TMPDIR/w/*.pkl entries/gherman-2018/*.py $TMPDIR/w/run_fmri.py 2>/dev/null | awk '{print $7,$9}' | cut -c1-90 | head -40; cat $TMPDIR/w/run_fmri.py | head -60; cat executed/gherman-2018/result.json; grep -n "stamp\|def entry_hash\|result.json\|fresh\|source_hash\|def hash" tools/entry.py | head -50
```

```
import sys,os,pickle,time,resource
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"): os.environ[k]="1"
sys.path.insert(0,os.path.abspath('entries/gherman-2018'))
import json,warnings; warnings.filterwarnings("ignore")
W=os.environ['TMPDIR']+'/w/'
nb=json.load(open('entries/gherman-2018/fmri.ipynb')); src={c['id']:''.join(c['source']) for c in nb['cells']}
exec(src['c001'],globals()); exec(src['c002'],globals())
s3=src['c003']; exec(s3[:s3.index('with get_context')],globals())
real=E.subject_eeg
def fake(files_,tr_,s,names_,*a,**k):
    d=pickle.load(open(W+f'eeg{s}.pkl','rb')); assert d['subject']==s; return d
E.subject_eeg=fake
def job(s):
    if os.path.exists(W+f'sub{s}.pkl') and len(sys.argv)<2: return s,0,0
    t=time.time(); r=one(s)[1]; pickle.dump(r,open(W+f'sub{s}.pkl','wb'),protocol=5); return s,round(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6
ss=[int(a) for a in sys.argv[1:]] or sorted(E.SUBJECTS)
with get_context('fork').Pool(4,maxtasksperchild=1) as p:
    for r in p.imap_unordered(job,ss,chunksize=1): print(r,flush=True)
{
 "entry": "gherman-2018",
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "missed" entries/gherman-2018/conffmri.py | head -20; executed/gherman-2018/.venv/bin/python - <<'E' 2>/dev/null || python - <<'E2'
import json
E
import json
E2
grep -rn "result.json\|entry.py" .github/workflows/*.yml | head -30; python - <<'E'
import json
for x in ('c003',):
    d=json.load(open('entries/gherman-2018/fmri.ipynb'))
    s=''.join(next(c for c in d['cells'] if c['id']==x)['source']); print(s[:4500])
E
date -u
```

```
191:    c["dots"] = convolved(g["dot_stim_alltrials"].onset.values, 0.1)          # valid and missed trials
195:    for k, every, valid in (("missed_dot", g["dot_stim_alltrials"].onset.values, dot), ("missed_rat", allp, prompt)):
215:    """Regressor names of each GLM (Methods, GLM analysis; claims M6). full_m, a variant: missed trials have regressors of
221:            "full_m": dec + rat + ["missed_dot", "missed_rat"]}[name] + ["rest"]
474:                names = [k for k in model(name, ycol, "box_" + b) if k in c]            # a run without missed trials has no missed_*
.github/workflows/check.yml:52:        run: python tools/entry.py check entries/*/
.github/workflows/check.yml:162:          echo "hash=$(python tools/entry.py hash "entries/${{ matrix.entry }}")" >> "$GITHUB_OUTPUT"
.github/workflows/check.yml:172:          # With no run of the entry as it is, the newest clean run of it: `entry.py run` keeps its outputs only when
.github/workflows/check.yml:176:      # `entry.py run`, repeated after a wait when a data server was unavailable (tools/run_entry.py).
.github/workflows/check.yml:178:        run: python tools/run_entry.py "entries/${{ matrix.entry }}" --max-minutes 120 --timeout 7200
.github/workflows/check.yml:196:            executed/${{ matrix.entry }}/result.json
.github/workflows/check.yml:229:            cp "$dir/result.json" "out/$entry/" 2>/dev/null || true
def one(s):
    """EEG amplitudes, registration and every GLM of one subject. Subject 1 has no EEG: its maps use the authors'
    deposited amplitudes and enter only the variants said to have 24 subjects."""
    d = dep[s]
    if s in E.NO_EEG:
        eeg = dict(fit={k: dict(y=d.YConf, oos_a=d.YConf_outofsample, oos_b=d.YConf_outofsample, centre=int(d.PeakAZtime)) for k in [("a", "samples", w) for w in "abcd"]},
                   other=dict(y=d.YConf), alpha=d.PrestimAlpha)
    else:
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 183,212p entries/gherman-2018/conffmri.py; sed -n 462,482p entries/gherman-2018/conffmri.py; stat -c '%y %n' $TMPDIR/w/sub*.pkl entries/gherman-2018/*.py entries/gherman-2018/fmri.ipynb | cut -c12-100 | sort | head -40; sed -n '/^def handover/,/^def /p;/^def reusable/,/^def run/p' tools/entry.py | head -110; ls .github/workflows; grep -rln "handover" .github tools | head
```

```
mod(k, dot, a, "valid_dot")
        if k == "y":
            mod("y_rat", prompt, a, "valid_rat")
    mod("rdec", dot, tr.rating.values, "valid_dot")
    mod("rrat", prompt, tr.rating.values, "valid_rat")
    mod("rt", resp, tr.RT.values / 1000, "resp")
    c["accuracy"] = convolved(dot, 0.1, tr.accuracy.values)
    c["valid_dot"], c["valid_rat"], c["resp"] = (convolved(o, 0.1) for o in (dot, prompt, resp))
    c["dots"] = convolved(g["dot_stim_alltrials"].onset.values, 0.1)          # valid and missed trials
    allp = g["rating_stim_alltrials"].onset.values
    c["prompts"] = convolved(allp, 0.1)
    # for the variant "full_m": stimuli and prompts that belong to no valid trial (without a choice there is no prompt)
    for k, every, valid in (("missed_dot", g["dot_stim_alltrials"].onset.values, dot), ("missed_rat", allp, prompt)):
        alone = every[np.abs(every[:, None] - valid[None]).min(1) > 0.1]
        if len(alone):
            c[k] = convolved(alone, 0.1)
    fr = g["rating_firstresp_alltrials"]
    last = fr.onset.values + fr.duration.fillna(0).values
    start = allp[np.clip(np.searchsorted(allp, fr.onset.values, "right") - 1, 0, None)]
    c["box_a"] = convolved(start, last - start)                               # O11a: prompt to last press
[... 119 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/missed.py <<'E'
import sys,os,pickle
sys.path.insert(0,os.path.abspath('entries/gherman-2018'))
W=os.environ['TMPDIR']+'/w/'
import json,numpy as np
nb=json.load(open('entries/gherman-2018/fmri.ipynb'))
d=pickle.load(open(W+'sub2.pkl','rb')); print(type(d), list(d)[:8])
ks=[k for k in d['maps'] if k[0]=='full_m']; print(ks)
E
executed/gherman-2018/.venv/bin/python $TMPDIR/w/missed.py; ls -la executed/gherman-2018/ ; date -u
```

```
<class 'dict'> ['centre', 'amps', 'reg', 'maps', 'tcs', 'ppi']
[('full_m', 'y', 'y', 'cba'), ('full_m', 'y', 'rdec', 'cba'), ('full_m', 'y', 'rrat', 'cba'), ('full_m', 'y', 'y', 'aaa'), ('full_m', 'y', 'rdec', 'aaa'), ('full_m', 'y', 'rrat', 'aaa'), ('full_m', 'y_w_s', 'y_w_s', 'cba'), ('full_m', 'y_dep_s', 'y_dep_s', 'cba')]
total 3516
drwxr-xr-x 3 runner runner    4096 Dec 31 21:05 .
drwxr-xr-x 3 runner runner    4096 Dec 31 17:28 ..
-rw-r--r-- 1 runner runner     463 Dec 31 21:05 .clean-run.json
drwxr-xr-x 5 runner runner    4096 Dec 31 19:40 .venv
-rw-r--r-- 1 runner runner  464147 Dec 31 20:20 behaviour_eeg.ipynb
-rw-r--r-- 1 runner runner 3111115 Dec 31 21:05 fmri.ipynb
-rw-r--r-- 1 runner runner     254 Dec 31 21:05 result.json
Thu Dec 31 21:06:03 UTC 2026
```

**Agent calls Bash**

```bash
grep -n "entry.py\|run_entry\|revise\|executed" .github/workflows/attempt.yml | head -60; grep -n "handover\|executed\|clean-run\|hash" tools/agent_run.py | head -50; sed -n 595,615p tools/entry.py; grep -n -i "markdown\|text only\|re-run\|rerun" docs/protocol.md | head -20
```

```
28:        options: [author, author-answers, verifier-1, author-revise-1, verifier-2, author-revise-2, verifier-3, author-revise-3, reconcile, recorder]
24:of `tools/entry.py handover` (run the entry and the handover first); for round
25:2, the executed notebooks, helpers, entry README, claims file, attempt record
335:    executed = ROOT / "executed" / entry_dir.name
338:        source = executed / "handover"
340:            raise SystemExit(f"error: no {source}; run `tools/entry.py run` and `handover` first")
348:        shutil.copy(executed / n["path"], dest / n["path"])

def file_hash(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


def entry_hash(entry_dir: Path) -> str:
    """A hash of everything a run of the entry's notebooks reads from the repository: every file of the entry (its
    notebooks, helpers, lock and entry.yaml, which names the Python and the dataset versions), the packages `run`
    adds, and RUN_VERSION. Two runs from the same hash execute the same code on the same data versions."""
    import hashlib
    h = hashlib.sha256(f"run {RUN_VERSION}; harness {' '.join(HARNESS)}; python {python_of(entry_dir)}\n".encode())
    for path in sorted(p for p in entry_dir.rglob("*") if p.is_file()):
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/w/fix3.py <<'E'
import sys,re,json; sys.path.insert(0,sys.argv[1])
from nb1 import *
import yaml, rt
P=D+'fmri.ipynb'; nb=load(P)
rep(nb,'c017',"With missed trials apart, or without subjects 6 and 11, 3 are found, which would be partial.","Without subjects 6 and 11, 3 are found, which would be partial, and with missed trials apart only 1, which would not be reproduced.")
rep(nb,'c023',"(973 voxels, Z 2.7","(963 voxels, Z 2.7"); save(nb,P)
p='attempts/gherman-2018-01.yaml'; d=yaml.safe_load(open(p))
O={o['claim']:o for o in d['outcomes']}; V={r['claim']:r for r in d['verifications'][0]['results']}
def sw(o,k,a,b): assert o[k].count(a)==1,(a,o[k]); o[k]=o[k].replace(a,b)
sw(O['ratings-positive-rating-phase'],'notes',"With missed trials apart, or without subjects 6 and 11, 3 are found.","Without subjects 6 and 11, 3 are found, and with missed trials apart (variant) only 1.")
sw(V['ratings-positive-rating-phase'],'response',"own regressors finds 3.","own regressors finds 1.")
sw(O['fig5-vmpfc'],'notes',"973 voxels","963 voxels"); sw(V['fig5-vmpfc'],'response',"973 voxels","963 voxels")
open(p,'w').write(rt.dump(d))
# audit
allout={}
for n in ('behaviour_eeg','fmri'):
    ex=load(f'executed/gherman-2018/{n}.ipynb'); co=load(D+n+'.ipynb')
    a=[src(c) for c in ex['cells'] if c['cell_type']=='code']; b=[src(c) for c in co['cells'] if c['cell_type']=='code']
    print(n,'code cells identical to the executed copy:',a==b,len(b))
    out=''
    for c in ex['cells']:
        if c['cell_type']=='code': out+='\n'.join(''.join(x.get('text',[])) or ''.join(x.get('data',{}).get('text/plain',[])) for x in c['outputs'])+'\n'
    allout[n]=out
def nums(t): return re.findall(r'(?<![\w.])-?\d*\.\d+(?:e-?\d+)?',t)
def pool(o): return [abs(float(x)) for x in re.findall(r'\d*\.\d+(?:[eE][-+]?\d+)?|\d+(?:e-\d+)?',o)]
def bad(t,pl):
    r=[]
    for x in nums(t):
        v=abs(float(x)); m=x.lstrip('-')
        if 'e' in m: dec=len(m.split('e')[0].split('.')[-1])-int(m.split('e')[1])
        else: dec=len(m.split('.')[-1])
        if not any(abs(q-v)<=0.5001*10**-dec for q in pl): r.append(x)
    return r
for n in allout:
    pl=pool(allout[n]); co=load(D+n+'.ipynb')
    for c in co['cells']:
        if c['cell_type']=='markdown':
            b=bad(src(c),pl)
            if b: print(n,c['id'],b)
for o in d['outcomes']:
    b=bad(o['notes'],pool(allout[o['notebook'][:-6]]))
    if b: print('notes',o['claim'],b)
E
python $TMPDIR/w/fix3.py $TMPDIR/w; python tools/entry.py check entries/gherman-2018 2>&1 | tail -4; date -u
```

```
behaviour_eeg code cells identical to the executed copy: True 42
fmri code cells identical to the executed copy: True 27
behaviour_eeg c000 ['10.7554', '10.7554', '10.18112', '10.5061']
behaviour_eeg c016 ['3.95']
behaviour_eeg c037 ['70.8']
behaviour_eeg c052 ['0.093']
behaviour_eeg c079 ['3.95']
fmri c000 ['10.7554', '10.7554', '10.18112', '10.5061']
fmri c006 ['0.004']
fmri c034 ['3.57', '1.83']
fmri c037 ['3.57', '1.83']
fmri c048 ['3.57']
notes link-design ['3.95']
notes fig2a-peak-time ['70.8']
notes regressor-vif ['3.57', '0.357', '1.83']
0 error(s)
Thu Dec 31 21:06:41 UTC 2026
```

**Agent calls Bash**

```bash
sed -i 's/runtime_minutes: 45/runtime_minutes: 40/; s/runtime_minutes: 42/runtime_minutes: 45/' entries/gherman-2018/entry.yaml; grep -n runtime entries/gherman-2018/entry.yaml
sed -i 's/about 45 minutes, with 35 GB/about 40 minutes, with 35 GB/; s/(16 claims, about 42$/(16 claims, about 45/' entries/gherman-2018/README.md; grep -n "about 4[0-9]" entries/gherman-2018/README.md
grep -n "questions" tools/*.py .github/workflows/check.yml | head -8
python - <<'E'
import yaml
d=yaml.safe_load(open('attempts/gherman-2018-01.yaml')); O={o['claim']:o['outcome'] for o in d['outcomes']}
print([(r['claim'],r['outcome'],O[r['claim']]) for r in d['verifications'][0]['results'] if r['outcome']!=O[r['claim']]], len(d['verifications'][0]['results']), len(d['findings']))
q=yaml.safe_load(open('questions/gherman-2018.yaml')); print(q['dataset'],len(q['questions']))
E
python tools/entry.py check entries/gherman-2018 2>&1 | tail -3; git diff --quiet -- claims && echo claims unchanged; git status --short -- entries attempts questions claims; date -u
```

```
15:  runtime_minutes: 40
18:  runtime_minutes: 45
68:  about 40 minutes, with 35 GB of EEG streamed).
69:- `fmri.ipynb`: registration, first-level and group models of the BOLD data (16 claims, about 45
tools/agent_run.py:205:               "questions": paper_records.questions_file(key).relative_to(ROOT).as_posix(),
tools/build_site.py:292:    """A kind of record (claims, questions) with the datasets each is about: a paper's own file,
tools/build_site.py:605:    (papers/manifest.yaml), each claims file's last check, and each attempt's open questions."""
tools/build_site.py:608:    checks, questions, items, paper_checks, paper_questions = {}, {}, {}, {}, {}
tools/build_site.py:610:    paper_key = lambda path: path.stem if path.parent.name in ("claims", "questions") else path.parent.name
tools/build_site.py:622:    for path, keys in record_files("questions"):
tools/build_site.py:624:        q = q.get("questions", []) if isinstance(q, dict) else q
tools/build_site.py:627:            questions[key] = n_open
[('fig2a-topography', 'partially_reproduced', 'reproduced'), ('component-autocorrelation', 'reproduced', 'not_reproduced'), ('fig2g-repeat-same-direction', 'partially_reproduced', 'not_reproduced')] 46 13
openneuro:ds002739 1
0 error(s)
claims unchanged
 M attempts/gherman-2018-01.yaml
 M entries/gherman-2018/README.md
 M entries/gherman-2018/behaviour_eeg.ipynb
 M entries/gherman-2018/confeeg.py
[... 5 more lines not kept]
```

**Agent**

The round 1 revision is finished: three outcomes changed, and the totals are now 29 reproduced, 5 partially reproduced and 12 not reproduced. The full `tools/entry.py all` run passed in 40 and 45 minutes, and the entry check gives 0 errors. Nothing is committed.

## Outcomes that changed
The verifier had agreed with all 46 of my earlier outcomes. These three moved because I corrected the EEG decoder:

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig2a-topography` | partially reproduced | reproduced | 3 centroparietal sites, which meets the criterion. About 6 are expected by chance, so the evidence is weak. |
| `component-autocorrelation` | reproduced | not reproduced | R² is 0.0248 and the tolerance starts at 0.025, a miss of 0.0002. |
| `fig2g-repeat-same-direction` | partially reproduced | not reproduced | The ANOVA now has p = 0.063 (it was 0.002). |

## What I corrected
- **Invalid decoder readings (verifier's point B1):** every fold of the averaged-window decoders is now properly refitted. The main decoder matches a full refit to within 0.0002 in Az.
- **An error the report did not name:** the EEG channels are linearly dependent, and this added noise that moved some subjects' peaks. I fixed it, so all decoder-based EEG numbers changed, and I added it as a finding about the data.
- **Registration:** the seed was being ignored by the library. It is now fixed.

## What I added
- **Ratings claims:** the outcome of the four reported-confidence claims under all 12 model readings.
- **Peak window:** two group-level readings of the rule. Neither gives the paper's 708 ms.
- **Missed trials:** models with missed trials in their own regressors. At the authors' windows the VMPFC effect is strong (Z 3.9) only when missed trials count as lowest confidence, and otherwise near the threshold (Z 2.7).
- **`vmpfc-not-in-ratings`:** unrounded Z (2.538 against a threshold of 2.57). The outcome stays reproduced, but the text says it is not evidence of an absence.
- **Other checks:** registration overlays, brain coverage, results without subjects 6 and 11, and a 24-subject version of the rating model.
- **Records:** the verification round for all 46 claims, and a question for a reader about the peak-window rule in `questions/gherman-2018.yaml`.

## Not done
- **Executed copies slightly behind:** after the final run I corrected two sentences in `fmri.ipynb`, the runtimes, and the README's stated times. The code cells are identical to those executed, but the local copies in `executed/` still show the old sentences. Another full run would have passed the 22:10 limit, so the entry needs a fresh run before the round 2 handover.
- **Other registration seeds:** not run, because of time. Results at the edge of a threshold (`vmpfc-not-in-ratings`, `fig6-ppi`) could differ under another seed.
- **When the main fMRI reading was chosen:** no output can show this, so I deleted the statement about it.

## End of run

86 turns, 218 minutes, $10.04 at API prices, result: success.
