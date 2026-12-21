# wang-2025 · author-revise-2 · run 49124201287

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/wang-2025 transcripts/wang-2025 paper questions 2>/dev/null; wc -l docs/protocol.md
```

```
Sun Dec 13 14:58:48 UTC 2026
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
[... 279 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "transcripts/wang-2025/verifier-2-report.md"
}
```

```
1	**Verifier report, round 2: wang-2025-02**
2	
3	The claims file has 30 claims. The attempt record has 30 outcomes: 2 reproduced, 1 partially reproduced and 27 blocked. The notebook's cell indices below count from 0.
4	
5	## 1. Outcomes and assumptions
6	
7	- **link-authors-deposit: reproduced. I agree.** Cell 13 shows 16 of 16 areas found and 162 of 623 names matched. Cell 14 shows 106 of 106 sessions matched, 106 distinct files, and every one of the 101 days with as many files as named sessions. No assumption is involved.
8	- **data-scale: reproduced, assumed. I agree, with reservations.** The assumption is stated: `unit_quality` "good" over the paper's 106 sessions gives 90,324 units and 13 major divisions (cell 20). It is plausible, but the support is thin. The authors' export carries the `unit_quality` label (cell 18), but that export also holds the 145 "multi" units, so it does not show that the paper counted only "good" units.
9	  - Under `classification` "good" over the same sessions the count is 42,259, and the claim fails.
10	  - The deviation says "the claims file does not name which sessions are meant". It does: "sessions of the dataset with video". Read literally on the newest version, that is reading (iii), which gives 11 divisions and fails. Taking the paper's 106 sessions (all filmed at the time) is a defensible reading, but the record should call it a reinterpretation, not a gap in the claims file.
11	  - `measured: [90324, 16]` records the 16 nested area groups. The notes say the 13 major divisions "are the count to read", so it should record 13.
12	- **fig6e-marker-clustering: partially reproduced, assumed, seed-sensitive. I agree with the label; the assumptions are stated but only partly reasonable.**
13	  - **Trial set D: reasonable.** Cell 15 shows it matches the deposit's left and right trial counts in 97 of 106 sessions, and the trial numbers exactly in SC043_20200925.
14	  - **Marker reading (c), y of each marker: plausible.** The paper's 1
[... 58 more lines not kept]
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

**Agent calls Bash**

```bash
ls attempts | grep wang-2025; wc -l attempts/wang-2025-02.yaml entries/wang-2025/*; cat entries/wang-2025/entry.yaml entries/wang-2025/README.md
```

```
wang-2025-02.yaml
   842 attempts/wang-2025-02.yaml
    47 entries/wang-2025/README.md
    26 entries/wang-2025/entry.yaml
   479 entries/wang-2025/map_video.py
   568 entries/wang-2025/reproduce_wang_2025.ipynb
     9 entries/wang-2025/requirements.in
   958 entries/wang-2025/requirements.lock.txt
  2929 total
schema_version: 1
name: wang-2025
type: reproduction
title: Movement encoding across the brain from the Mesoscale Activity Map (Wang et al. 2025)
description: Tests the findings of Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li and Druckmann
  (2025) that can be tested on dandiset 000363 at the version the paper cites (0.230822.0128), which
  holds the Neuropixels units, trials and DeepLabCut jaw, nose and tongue tracking of 174 sessions
  from 28 mice, but no video. It links the authors' processed-data deposit to the dataset, counts the
  units and structures, and decodes choice from the jaw and nose markers to test the mouse-specific
  clustering of Fig. 6e. The analyses that rest on the autoencoder embedding or end-to-end networks
  of the raw video are blocked; the newest version has video for 34 of the paper's 106 sessions.
[... 62 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wang-2025-02.yaml"
}
```

```
1	schema_version: 3
2	id: wang-2025-02
3	datasets:
4	- archive: dandi
5	  id: '000363'
6	  version: 0.230822.0128
7	  doi: 10.48324/dandi.000363/0.230822.0128
8	  relation: reuses
9	paper: doi:10.1038/s41593-025-02114-x
10	date: '2026-12-13'
11	entry: wang-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 659 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wang-2025-02.yaml",
 "offset": 680
}
```

```
680	      the protocol does not allow it as an input (author step 1.4), and the claim stays blocked. The same cell shows what
681	      session_latents.pkl holds, which the notes had cited from preparation only.'
682	  - claim: fig3f-thalamic-nuclei
683	    agrees: true
684	    outcome: blocked
685	    reason: The neuron set needs embedding explained variance above 0.01, and the embedding cannot be built (same reason as
686	      above).
687	    response: 'The notebook''s table now gives the archive-level reason, data_missing (point 11). A new cell (embeddings-available)
688	      fetches the authors'' Google Drive folder: it is reachable and lists session files, but it has no DOI or version, so
689	      the protocol does not allow it as an input (author step 1.4), and the claim stays blocked. The same cell shows what
690	      session_latents.pkl holds, which the notes had cited from preparation only.'
691	  - claim: thalamus-ev-not-rate
692	    agrees: true
693	    outcome: blocked
694	    reason: The neuron set needs embedding explained variance above 0.01, and the embedding cannot be built (same reason as
695	      above).
696	    response: 'The notebook''s table now gives the archive-level reason, data_missing (point 11). A new cell (embeddings-available)
697	      fetches the authors'' Google Drive folder: it is reachable and lists session files, but it has no DOI or version, so
698	      the protocol does not allow it as an input (author step 1.4), and the claim stays blocked. The same cell shows what
699	      session_latents.pkl holds, which the notes had cited from preparation only.'
[... 144 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python - <<'EOF'
import json
nb=json.load(open('reproduce_wang_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"=== {i} {c['cell_type']} {c.get('metadata',{}).get('tags')}")
    print(''.join(c['source'])[:3000])
EOF
```

```
<persisted-output>
Output too large (44.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7503c21a-d055-471b-8fa9-a1f0a736c997/tool-results/baa8pkiij.txt

Preview (first 2KB):
=== 0 markdown []
# Wang et al. (2025) on DANDI:000363

Paper. Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide analysis reveals movement encoding structured across and within brain areas", *Nature Neuroscience*, doi:10.1038/s41593-025-02114-x. The claims file (`claims/wang-2025.yaml`) was written from the version of record with its Methods, Extended Data legends and Supplementary Information, and from the paper's code (github.com/druckmann-lab/MapVideoAnalysis at commit 7d27624).

Dataset. DANDI:000363, Mesoscale Activity Map Dataset, pinned at version 0.230822.0128 (doi:10.48324/dandi.000363/0.230822.0128). This is the version the paper cites in its Data availability statement ("publicly available via the DANDI archive at https://doi.org/10.48324/dandi.000363/0.230822.0128"), so the protocol pins it. The newest published version, 0.231012.2129, holds the same 174 sessions and adds the raw video (ImageSeries) to 71 of them. No tested claim uses the video. The notebook reads that version only to list which sessions have video and to time how long reading it would take (section "Video").

...
</persisted-output>
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7503c21a-d055-471b-8fa9-a1f0a736c997/tool-results/baa8pkiij.txt"
}
```

```
1	=== 0 markdown []
2	# Wang et al. (2025) on DANDI:000363
3	
4	Paper. Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide analysis reveals movement encoding structured across and within brain areas", *Nature Neuroscience*, doi:10.1038/s41593-025-02114-x. The claims file (`claims/wang-2025.yaml`) was written from the version of record with its Methods, Extended Data legends and Supplementary Information, and from the paper's code (github.com/druckmann-lab/MapVideoAnalysis at commit 7d27624).
5	
6	Dataset. DANDI:000363, Mesoscale Activity Map Dataset, pinned at version 0.230822.0128 (doi:10.48324/dandi.000363/0.230822.0128). This is the version the paper cites in its Data availability statement ("publicly available via the DANDI archive at https://doi.org/10.48324/dandi.000363/0.230822.0128"), so the protocol pins it. The newest published version, 0.231012.2129, holds the same 174 sessions and adds the raw video (ImageSeries) to 71 of them. No tested claim uses the video. The notebook reads that version only to list which sessions have video and to time how long reading it would take (section "Video").
7	
8	Outside inputs. The authors' processed-data deposit on Zenodo (doi:10.5281/zenodo.16740783), read by range requests without downloading the archive. These members are used: `area2anno.json` (the paper's grouping of CCF annotation names into areas), `cal4cat-delay.pickle` (the 106 session names of Figs. 6 and 7, and the trial counts of their trial groups), `mousebrainontology_heirarchy_cortexMaskExclusions21_sc.xlsx` (the Allen hierarchy the code uses), `fig6_example_marker.pickle` (the trial numbers and jaw trace of one example session, used to check the trial selection and which marker coordinate the paper calls jaw height) and the export of one session in `ephys_for_e2e/`. `session_latents.pkl` and `auc_delay_data_new.pickle` are opened only to show what they hold. They supply labels, session names and trial selections; every m
[... 493 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^- id:\|^  - id:\|^ *id:" claims/wang-2025.yaml | head -50; wc -l claims/wang-2025.yaml
```

```
91:- id: link-authors-deposit
106:- id: data-scale
121:- id: fig2b-medulla-vs-midbrain
157:- id: fig2b-area-ordering
231:- id: edfig3-epochs
298:- id: fig2e-method-improvement
358:- id: fig2-ordering-across-methods
373:- id: edfig1-reliable-unpredicted
394:- id: fig3-thalamus-nonuniform
412:- id: fig3e-nearest-neighbor
432:- id: fig3f-thalamic-nuclei
470:- id: thalamus-ev-not-rate
499:- id: supfig2-noise-injection
515:- id: fig4b-medulla-leads
534:- id: edfig6-offset-ev-correlation
615:- id: fig5a-somatosensory-vs-alm
654:- id: fig5b-po-vs-vm
687:- id: fig5c-pretectal-vs-scm
720:- id: fig5-significant-offsets
736:- id: fig4e-alm-depth
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,120p claims/wang-2025.yaml; sed -n 760,884p claims/wang-2025.yaml
```

```
# Claims for Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide
# analysis reveals movement encoding structured across and within brain areas", Nature Neuroscience,
# doi:10.1038/s41593-025-02114-x, on dandiset 000363 (Mesoscale Activity Map Dataset), which the
# paper reuses.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-20,
# protocol as stated in docs/protocol.md (pilot-18).
#
# Text read. The version of record (published 18 November 2025, open access), full text from the
# publisher's page: main text, figure legends, Methods, Extended Data Figs. 1 to 10 legends. The
# Supplementary Information PDF (41593_2025_2114_MOESM1_ESM.pdf; Supplementary Discussion on the
# session-independent autoencoder, Supplementary Table 1 on thalamic nuclei, Supplementary Figs. 1
# and 2) was read from its extracted text in the same file. The Reporting Summary and the three
# Supplementary Videos were not read; no claim rests on them. Figures were not opened; every
# number used below is printed in the text or a legend.
#
# Code read. github.com/druckmann-lab/MapVideoAnalysis at commit 7d27624 (7d276243db16db5af6da68a48de7720ef77007c2),
# the repository the paper links (Zenodo doi:10.5281/zenodo.16740762). It holds the package
# VideoAnalysisUtils (ridge prediction and explained variance, functions_for_r2.py; single-neuron
# choice and movement AUCs, functions_for_auc.py; area selection, nearest-neighbour and spatial
# uniformity tests, functions.py; figure classes and their statistics, plotting_utils.py, where
[... 225 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -o ".\{300\}\(quality\|single unit\|single-unit\|50,000\|well-isolated\|sorted\).\{300\}" paper/*.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/wang-2025; sed -n 1,60p map_video.py; grep -n "READINGS\|def \|BINS\|100 ms\|0.1\b" map_video.py
```

```
"""Loading and measures for Wang et al. (2025) on DANDI:000363 (Mesoscale Activity Map Dataset).

Paper: Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), "Brain-wide
analysis reveals movement encoding structured across and within brain areas", Nature
Neuroscience, doi:10.1038/s41593-025-02114-x.

Every file is streamed from the archive (remfile + h5py); nothing is written to disk.

Where each parameter comes from:
- VERSION, 0.230822.0128: the version the paper cites (Data availability, "publicly available
  via the DANDI archive at https://doi.org/10.48324/dandi.000363/0.230822.0128").
- VIDEO_VERSION, 0.231012.2129: the newest published version, the only one with the raw video;
  used only to measure how long reading the video would take (no claim's result uses it).
- Trial exclusions (photoinhibition, free water, early licks, no response): Methods, Trial
  selection and cross-validation, "trials with photoinhibition, water administration regardless
  of the animals' choice (free water trials), early licks and trials where the animal ignores the
  lick-spouts. These were excluded from all analyses." Free water is read from both the
  `free_water` and the `auto_water` columns in `good_trials` (trial set S; assumption: the files'
  two columns for water given without a choice; neither has a description). The authors' own
  selection keeps the `auto_water` trials (`authors_trials`, set D).
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; sed -n 60,82p map_video.py; sed -n 200,479p map_video.py
```

```
from functools import lru_cache

import h5py
import numpy as np
import remfile
import requests

DANDISET = "000363"
VERSION = "0.230822.0128"
VIDEO_VERSION = "0.231012.2129"
API = "https://api.dandiarchive.org/api"

ZENODO_DEPOSIT = "https://zenodo.org/records/16740783/files/MapVideoAnalysisProcessedData.zip?download=1"
ZENODO_DOI = "10.5281/zenodo.16740783"

FRAME_RATE = 300.0
DELAY = (-1.2, 0.0)
DELAY_TRIM = (-1.05, -0.15)
C_GRID = (0.01, 0.1, 1.0, 10.0, 100.0)

[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import re
t=open('paper/10.1038-s41593-025-02114-x.txt').read()
for m in re.finditer(r'AUC|fold|Calinski', t):
    pass
i=t.find('Methods')
for kw in ['test-fold','cross-validation fold','Calinski','single-trial','predicted choice','prediction of choice','0.65']:
    for m in re.finditer(re.escape(kw), t):
        print('---',kw, m.start()); print(t[max(0,m.start()-600):m.start()+500].replace('\n',' '))
EOF
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  date -u; cat questions/README.md | head -60; ls questions/kim-2023 2>/dev/null; head -40 questions/wang-2024.yaml
```

```
Sun Dec 13 15:00:56 UTC 2026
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
000631.yaml
000632.yaml
questions:
- claim: fig1b-temperature-density
  asked: 2026-10-27
  question: The OD600 sheet holds seven time points per population, day 0 (the inoculation, OD near 0.06) and days
    2, 4, 6, 8, 10 and 12, while the criterion's repeated-measures ANOVA has time as a factor with df 5, so six
    time points. Which six enter the ANOVA? The same applies to fig1b-phage-reduces-density and fig1b-phage-effect-diminishes,
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls executed/wang-2025/; ls -a entries/wang-2025; python -c "import remfile, h5py, scipy, sklearn; print('ok')"; grep -n "venv\|def cmd_run\|ENV" tools/entry.py | head -20
```

```
reproduce_wang_2025.ipynb
result.json
.
..
.claude
README.md
entry.yaml
map_video.py
reproduce_wang_2025.ipynb
requirements.in
requirements.lock.txt
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import remfile, h5py, scipy, sklearn; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'remfile'
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls -a executed/wang-2025; sed -n 630,680p tools/entry.py
```

```
.
..
.clean-run.json
.venv
reproduce_wang_2025.ipynb
result.json
        return None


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
[... 37 more lines not kept]
```

**Agent**

Good, the venv exists. Let me look at the export fields and the auc pickle.

**Agent calls Bash**

```bash
cd entries/wang-2025; PY=../../executed/wang-2025/.venv/bin/python; timeout 900 $PY - <<'EOF'
import io, zipfile, pickle, pickletools, remfile, numpy as np, scipy.io as sio, collections
import map_video as mv
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
for i in dep.infolist():
    if 'auc' in i.filename.lower() or 'latent' in i.filename.lower(): print(i.filename, i.file_size)
ex = sio.loadmat(io.BytesIO(dep.read("ephys_for_e2e/map-export_SC065_20210506_174036_s7_p1.mat")), squeeze_me=True, struct_as_record=False)
print([k for k in ex if not k.startswith('__')])
nui = ex["neuron_unit_info"]; print(nui.shape, nui[:3])
print(type(ex['histology']), getattr(ex['histology'],'_fieldnames',None))
raw = dep.read("auc_delay_data_new.pickle")
print(len(raw), sorted({arg for op, arg, pos in pickletools.genops(raw) if op.name in ("GLOBAL","STACK_GLOBAL")})[:20])
ops=[(op.name,arg) for op,arg,pos in pickletools.genops(raw)]
print(collections.Counter(o for o,_ in ops).most_common(10))
print([a for o,a in ops if o in ('SHORT_BINUNICODE','BINUNICODE','UNICODE')][:40])
EOF
```

```
auc_analysis.pickle 2086689482
auc_delay_data_new.pickle 13576659
session_latents.pkl 91290039
all_session_delay_choice_selectivity_data_withAUC.pkl 17340150
['probe_insertion_info', 'neuron_single_units', 'neuron_unit_waveforms', 'neuron_unit_info', 'neuron_unit_quality_control', 'behavior_report', 'behavior_early_report', 'behavior_lick_times', 'behavior_lick_directions', 'behavior_is_free_water', 'behavior_is_auto_water', 'behavior_auto_learn', 'task_trial_type', 'task_stimulation', 'trial_end_time', 'task_sample_time', 'task_delay_time', 'task_cue_time', 'tracking', 'histology']
(398, 8) [[0 'multi' 0.0 -4300.0 1 1 'unknown' 'right Striatum']
 [1 'multi' 0.0 -4300.0 1 1 'unknown' 'right Striatum']
 [2 'multi' 32.0 -4300.0 2 1 'unknown' 'right Striatum']]
<class 'scipy.io.matlab._mio5_params.mat_struct'> ['unit', 'ccf_x', 'ccf_y', 'ccf_z', 'annotation']
13576659 ['numpy dtype', 'numpy ndarray', 'numpy.core.multiarray _reconstruct']
[('BINPUT', 90), ('BININT1', 42), ('BINGET', 35), ('TUPLE1', 17), ('BINUNICODE', 16), ('MARK', 15), ('NONE', 15), ('TUPLE3', 14), ('REDUCE', 14), ('TUPLE', 14)]
['motor_type_auc_test', 'f8', '<', 'motor_type_auc_train', 'trial_type_auc_test', 'trial_type_auc_train', 'ccf_unit_ids', 'i8', 'ccf_labels', 'U66', 'ccf_coords', 'session_names', 'U17', 'is_alm', 'b1', '|']
```

**Agent calls Bash**

```bash
cd entries/wang-2025; PY=../../executed/wang-2025/.venv/bin/python; timeout 900 $PY - <<'EOF'
import io, zipfile, pickle, remfile, numpy as np, scipy.io as sio, collections
import map_video as mv
class NumpyOnly(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith("numpy"): return super().find_class(mod, name)
        raise pickle.UnpicklingError(f"{mod}.{name} not allowed")
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
ex = sio.loadmat(io.BytesIO(dep.read("ephys_for_e2e/map-export_SC065_20210506_174036_s7_p1.mat")), squeeze_me=True, struct_as_record=False)
qc = ex['neuron_unit_quality_control']; print(type(qc), getattr(qc,'_fieldnames',None), getattr(qc,'shape',None))
if hasattr(qc,'_fieldnames'):
    for f in qc._fieldnames: v=getattr(qc,f); print(f, np.shape(v), np.asarray(v).ravel()[:5])
a = NumpyOnly(io.BytesIO(dep.read("auc_delay_data_new.pickle"))).load()
print(type(a), list(a) if isinstance(a, dict) else len(a))
for k,v in a.items(): print(k, type(v).__name__, np.shape(v), np.asarray(v).ravel()[:3])
sn = a['session_names']; print(len(set(sn)))
EOF
```

```
<class 'scipy.io.matlab._mio5_params.mat_struct'> ['unit_amp', 'unit_snr', 'isi_violation', 'avg_firing_rate', 'drift_metric', 'left_trials_drift_metric', 'right_trials_drift_metric', 'presence_ratio', 'amplitude_cutoff', 'isolation_distance', 'l_ratio', 'd_prime', 'nn_hit_rate', 'nn_miss_rate', 'silhouette_score', 'max_drift', 'cumulative_drift', 'duration', 'halfwidth', 'pt_ratio', 'repolarization_slope', 'recovery_slope', 'spread', 'velocity_above', 'velocity_below'] None
unit_amp (398,) [69.2037361  84.44129874 84.3741677  89.33910196 52.13714168]
unit_snr (398,) [2.39305609 2.91343571 3.21311013 3.43693827 1.72551431]
isi_violation (398,) [1.       1.       0.       0.136048 0.127975]
avg_firing_rate (398,) [4.96222e+00 6.20094e+00 5.56387e-03 5.36130e+00 7.86023e-01]
drift_metric (398,) [0.419794  0.48028   0.0218683 0.432478  0.121047 ]
left_trials_drift_metric (398,) [0.461538  0.48495   0.0234114 0.438127  0.140468 ]
right_trials_drift_metric (398,) [0.378049  0.47561   0.0203252 0.426829  0.101626 ]
presence_ratio (398,) [0.99 0.99 0.19 0.99 0.99]
amplitude_cutoff (398,) [0.0452585 0.088211  0.454838  0.0218879 0.0658545]
isolation_distance (398,) [4.88321e+01 7.65816e+01 7.29585e+13 6.65944e+01 4.45173e+01]
l_ratio (398,) [0.0178047  0.00146004        nan 0.00626482 0.00826161]
d_prime (398,) [-2.62308  5.84346 -5.97502  4.87846  2.67084]
nn_hit_rate (398,) [0.918    0.991333 0.       0.961333 0.626728]
nn_miss_rate (398,) [8.29346e-03 3.73599e-03 3.33367e-05 6.63408e-03 4.22502e-03]
silhouette_score (398,) [0.0951654 0.126186        nan 0.0951654 0.0239789]
max_drift (398,) [16.21  5.63   nan 12.23 21.55]
cumulative_drift (398,) [134.37  69.25   0.    75.96 216.02]
duration (398,) [1.07138  0.947758 0.370862 1.05764  0.961494]
halfwidth (398,) [0.288448 0.274712 0.21977  0.357126 0.315919]
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; sed -n 83,200p map_video.py
```

```
def list_assets(version: str = VERSION) -> list[dict]:
    """All assets of a version: path, size, asset_id."""
    out, url = [], f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=200"
    while url:
        d = requests.get(url, timeout=60).json()
        out += d["results"]
        url = d.get("next")
    return sorted(out, key=lambda a: a["path"])


def s3_url(asset_id: str) -> str:
    r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60)
    return r.url


def open_nwb(asset: dict) -> h5py.File:
    """Stream one NWB file (h5py over remfile; nothing is downloaded to disk)."""
    return h5py.File(remfile.File(s3_url(asset["asset_id"])), "r")


[... 99 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; PY=../../executed/wang-2025/.venv/bin/python; timeout 1200 $PY - <<'EOF'
import io, zipfile, pickle, remfile, numpy as np, collections, time
import map_video as mv
class NumpyOnly(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith("numpy"): return super().find_class(mod, name)
        raise pickle.UnpicklingError
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
a = NumpyOnly(io.BytesIO(dep.read("auc_delay_data_new.pickle"))).load()
sn = a['session_names']; c=collections.Counter(sn); print(list(c.items())[:10])
assets = mv.list_assets()
s0='SC030_20191005_35'
cand=[x for x in assets if 'SC030' in x['path']]
for x in cand:
    m=mv.session_meta(x); print(x['path'], m['identifier'], m['start'], m['n_units'])
    if m['identifier'].startswith('SC030_20191005'):
        sel = sn==s0; ids=a['ccf_unit_ids'][sel]; labs=a['ccf_labels'][sel]
        print('ids range', ids.min(), ids.max(), len(ids))
        for i,l in list(zip(ids,labs))[:8]+list(zip(ids,labs))[-5:]:
            print(i, l, '| nwb', m['classification'][i] if i<m['n_units'] else None, m['unit_quality'][i] if i<m['n_units'] else None, repr(m['anno_name'][i]) if i<m['n_units'] else None, m['rate'][i] if i<m['n_units'] else None)
        cl=np.array(m['classification']); uq=np.array(m['unit_quality']); r=np.array(m['rate'])
        print('in pickle classification', collections.Counter(cl[ids]), 'unit_quality', collections.Counter(uq[ids]), 'rate>2', (r[ids]>2).mean())
        print('session: cls good >2Hz', ((cl=='good')&(r>2)).sum(), 'uq good >2Hz', ((uq=='good')&(r>2)).sum())
        break
EOF
```

```
[(np.str_('SC030_20191005_35'), 350), (np.str_('SC065_20210506_7'), 638), (np.str_('SC053_20210226_13'), 483), (np.str_('SC049_20210112_19'), 27), (np.str_('SC038_20191121_9'), 253), (np.str_('SC048_20201225_11'), 237), (np.str_('SC064_20210428_6'), 633), (np.str_('SC045_20201214_21'), 459), (np.str_('SC035_20200108_34'), 255), (np.str_('SC065_20210514_13'), 269)]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; PY=../../executed/wang-2025/.venv/bin/python; time timeout 2400 $PY - <<'EOF'
import pickle, os, map_video as mv
from concurrent.futures import ThreadPoolExecutor
assets = mv.list_assets()
with ThreadPoolExecutor(8) as ex: metas = list(ex.map(mv.session_meta, assets))
pickle.dump(metas, open(os.environ['TMPDIR']+'/metas.pkl','wb'))
print(len(metas))
EOF
```

```
174

real	7m17.715s
user	2m27.821s
sys	0m25.412s
```

**Agent calls Bash**

```bash
cd entries/wang-2025; PY=../../executed/wang-2025/.venv/bin/python; timeout 1200 $PY - <<'EOF'
import io, os, zipfile, pickle, remfile, numpy as np, collections, re
import map_video as mv
class NumpyOnly(pickle.Unpickler):
    def find_class(self, mod, name):
        if mod.startswith("numpy"): return super().find_class(mod, name)
        raise pickle.UnpicklingError
metas = pickle.load(open(os.environ['TMPDIR']+'/metas.pkl','rb'))
dep = zipfile.ZipFile(remfile.File(mv.ZENODO_DEPOSIT))
a = NumpyOnly(io.BytesIO(dep.read("auc_delay_data_new.pickle"))).load()
sn=a['session_names']; ids=a['ccf_unit_ids']; labs=a['ccf_labels']
def find(s):
    mo, d, n = s.split('_')
    c=[m for m in metas if m['identifier'].startswith(f"{mo}_{d}") and m['identifier'].endswith(f"_s{n}")]
    return c
tot=collections.Counter(); rows=[]
for s in sorted(set(sn)):
    c=find(s)
    if len(c)!=1: print('no match', s, len(c)); continue
    m=c[0]; sel=sn==s; ii=ids[sel]
    cl=np.array(m['classification']); uq=np.array(m['unit_quality']); r=np.array(m['rate']); an=np.array(m['anno_name'])
    if ii.max()>=m['n_units']: print('id out of range', s, ii.max(), m['n_units']); continue
    tot.update(('cls',x) for x in cl[ii]); tot.update(('uq',x) for x in uq[ii])
    tot['rate>2']+= (r[ii]>2).sum(); tot['n']+=len(ii)
    tot['anno_empty']+=(an[ii]=='').sum()
    tot['label_match']+=sum(an[i].replace(',','')==l.replace(',','') for i,l in zip(ii,labs[sel]) if an[i]!='')
    tot['sess_cls_good_2hz']+=((cl=='good')&(r>2)).sum(); tot['sess_uq_good_2hz']+=((uq=='good')&(r>2)).sum()
    tot['sess_cls_good']+=(cl=='good').sum(); tot['sess_uq_good']+=(uq=='good').sum(); tot['sess_units']+=len(cl)
print(len(set(sn))); print(tot)
EOF
```

```
87
Counter({'sess_units': 133373, 'sess_uq_good': np.int64(75386), 'sess_uq_good_2hz': np.int64(44833), 'sess_cls_good': np.int64(35214), 'n': 34196, 'sess_cls_good_2hz': np.int64(24365), ('cls', np.str_('unlabelled')): 23456, 'anno_empty': np.int64(23456), ('uq', np.str_('good')): 20875, 'rate>2': np.int64(17339), ('uq', np.str_('multi')): 13321, ('cls', np.str_('good')): 10740, 'label_match': 3244})
```

**Agent calls Bash**

```bash
date -u
```

```
Sun Dec 13 15:11:04 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/wang-2025; PY=../../executed/wang-2025/.venv/bin/python; $PY - <<'EOF'
import re
p='map_video.py'; s=open(p).read()
old_doc = """- Time bins for the delay-epoch decoding: every 30th frame (100 ms) from -1.05 to -0.15 s, ten
  bins. A deviation for run time: the paper decodes at every 3.4 ms bin. The same 100 ms spacing
  is used for the pre-sample check (-2.75 to -2.05 s; sample onset is at -1.85 s in the code's
  epochs, claims file opening comment) and the response epoch (0.15 to 1.35 s)."""
new_doc = """- Time bins for the delay-epoch decoding: every 30th frame (100 ms) from -1.05 to -0.15 s, ten
  bins. A deviation for run time: the paper decodes at every 3.4 ms bin. A variant decodes every
  10th frame (33 ms, 28 bins, FINE_DELAY_BINS) on trial set D under the claim's seed, to show how
  much the spacing moves the score. The 100 ms spacing is also used for the pre-sample check
  (-2.75 to -2.05 s; sample onset is at -1.85 s in the code's epochs, claims file opening comment)
  and the response epoch (0.15 to 1.15 s, the code's trimmed epoch 0.15 to 1.2 s; second half
  0.75 to 1.15 s)."""
assert old_doc in s; s=s.replace(old_doc,new_doc)
old = """ALL_BINS = np.concatenate([PRESAMPLE_BINS, DELAY_BINS, RESPONSE_BINS])
# delay-epoch readings run, (trial set, marker features): number of seeds. All five seeds for the
# readings that can decide the outcome; the claim's seed alone for the two variants (b) and (c) on
# set S, for run time (the whole pass is about 35 min on four processes).
READINGS = {("S", "a"): 5, ("S", "b"): 1, ("S", "c"): 1, ("D", "a"): 5, ("D", "c"): 5}
"""
new = """# every 10th frame across the trimmed delay epoch, for the bin-spacing variant (appended last, so
# the window read around each go cue, and the outlier cleaning in it, are the same as without it)
FINE_DELAY_BINS = np.round(DELAY_TRIM[0] + np.arange(28) * 10 / FRAME_RATE, 4)
ALL_BINS = np.concatenate([PRESAMPLE_BINS, DELAY_BINS, RESPONSE_BINS, FINE_DELAY_BINS])
# delay-epoch readings run, (trial set, marker features): number of seeds. All five seeds for the
# readings on the authors' trial set D and for (a) on set S; the claim's seed alone for the two
# variants (b) and (c) on set S, for run time.
READINGS = {("S", "a"): 5, ("S", "b"): 1, ("S", "c"): 1, ("D", "a"): 5, ("D", "b"): 5, ("D", "c"): 5}
# readings decoded at FINE_DELAY_BINS, set D, the claim's seed
FINE_READINGS = ("a", "b", "c")
"""
assert old in s; s=s.replace(old,new)
old = """    bins (chance check): reading (a), set D only (in set S the trials with 0.3 or 1.8 s delays have
    their sample epoch elsewhere), the first seed. Response epoch: reading (a),
    `seed_response`, set D, whole (0.15 to 1.15 s) and second half (0.75 to 1.35 s). Each session value
    is the mean over the bins of the per-bin AUC, kept as (pooled out-of-fold AUC, mean of the
    per-fold AUCs)."""
new = """    bins (chance check): reading (a), set D only (in set S the trials with 0.3 or 1.8 s delays have
    their sample epoch elsewhere), the first seed. Delay epoch at FINE_DELAY_BINS: FINE_READINGS,
    set D, the first seed. Response epoch: readings (a) and (c), `seed_response`, set D, whole
    (0.15 to 1.15 s) and second half (0.75 to 1.15 s). Each session value is the mean over the bins
    of the per-bin AUC, kept as (pooled out-of-fold AUC, mean of the per-fold AUCs)."""
assert old in s; s=s.replace(old,new)
old = """    nP, nD = len(PRESAMPLE_BINS), len(DELAY_BINS)
    b_pre = list(range(nP))
    b_delay = list(range(nP, nP + nD))
    b_resp = list(range(nP + nD, len(ALL_BINS)))
    b_resp_whole = [b for b in b_resp if ALL_BINS[b] <= 1.15 + 1e-9]
    b_resp_half = [b for b in b_resp if ALL_BINS[b] >= 0.75 - 1e-9]
    res, pre, resp = {}, {}, {}"""
new = """    nP, nD, nR = len(PRESAMPLE_BINS), len(DELAY_BINS), len(RESPONSE_BINS)
    b_pre = list(range(nP))
    b_delay = list(range(nP, nP + nD))
    b_resp = [b for b in range(nP + nD, nP + nD + nR) if ALL_BINS[b] <= 1.15 + 1e-9]
    b_resp_half = [b for b in b_resp if ALL_BINS[b] >= 0.75 - 1e-9]
    b_fine = list(range(nP + nD + nR, len(ALL_BINS)))
    res, pre, resp, fine = {}, {}, {}, {}"""
assert old in s; s=s.replace(old,new)
old = """            if sname == "D":
                pre[(sname, nm)] = _session_auc(w, y, b_pre, "a", seeds[0])
            if sname != "D":
                continue
            per = [decode_auc(w[:, b].reshape(len(w), -1), y, seed=seed_response % (2**32)) for b in b_resp]
            per = dict(zip(b_resp, per))
            resp[(sname, nm, "whole")] = np.mean([per[b] for b in b_resp_whole], axis=0).tolist()
            resp[(sname, nm, "half")] = np.mean([per[b] for b in b_resp_half], axis=0).tolist()
    out["auc"], out["presample"], out["response"] = res, pre, resp
    return out"""
new = """            if sname != "D":
                continue
            pre[(sname, nm)] = _session_auc(w, y, b_pre, "a", seeds[0])
            for reading in FINE_READINGS:
                fine[(sname, nm, reading)] = _session_auc(w, y, b_fine, reading, seeds[0])
            for reading in ("a", "c"):
                per = {b: _session_auc(w, y, [b], reading, seed_response) for b in b_resp}
                resp[(sname, nm, reading, "whole")] = np.mean([per[b] for b in b_resp], axis=0).tolist()
                resp[(sname, nm, reading, "half")] = np.mean([per[b] for b in b_resp_half], axis=0).tolist()
    out["auc"], out["presample"], out["response"], out["fine"] = res, pre, resp, fine
    return out"""
assert old in s; s=s.replace(old,new)
open(p,'w').write(s)
EOF
grep -n "FINE_DELAY_BINS = " map_video.py; $PY -c "import map_video as mv; print(mv.FINE_DELAY_BINS, len(mv.FINE_DELAY_BINS), mv.ALL_BINS.min(), mv.ALL_BINS.max())"
```

```
381:FINE_DELAY_BINS = np.round(DELAY_TRIM[0] + np.arange(28) * 10 / FRAME_RATE, 4)
[-1.05   -1.0167 -0.9833 -0.95   -0.9167 -0.8833 -0.85   -0.8167 -0.7833
 -0.75   -0.7167 -0.6833 -0.65   -0.6167 -0.5833 -0.55   -0.5167 -0.4833
 -0.45   -0.4167 -0.3833 -0.35   -0.3167 -0.2833 -0.25   -0.2167 -0.1833
 -0.15  ] 28 -2.75 1.35
```

**Agent calls Bash**

```bash
cd entries/wang-2025; PY=../../executed/wang-2025/.venv/bin/python; time timeout 1800 $PY - <<'EOF'
import os, pickle, time, zlib, resource, numpy as np
os.environ["OMP_NUM_THREADS"]="1"
import map_video as mv
metas = pickle.load(open(os.environ['TMPDIR']+'/metas.pkl','rb'))
assets = {a['path']:a for a in mv.list_assets()}
m=[m for m in metas if m['identifier'].startswith('SC043_20200925')][0]
S=zlib.crc32(b"wang-2025/fig6e-marker-clustering")
t=time.time()
r=mv.session_marker_aucs(assets[m['path']], m, [S+k for k in (0,1000,2000,3000,4000)], zlib.crc32(b"wang-2025/fig6-marker-vs-embedding-decoding"))
print('time', time.time()-t, 'mem GB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
for k,v in r['auc'].items(): print(k, np.round(v[0],3))
for k,v in r['fine'].items(): print('fine',k, np.round(v,3))
for k,v in r['response'].items(): print(k, np.round(v,3))
print(r['n_trials'])
EOF
```

```
time 53.611974000930786 mem GB 0.385264
('S', 'Jaw', 'a') [0.709 0.716]
('S', 'Jaw', 'b') [0.708 0.718]
('S', 'Jaw', 'c') [0.636 0.654]
('S', 'Nose', 'a') [0.598 0.618]
('S', 'Nose', 'b') [0.601 0.619]
('S', 'Nose', 'c') [0.593 0.611]
('D', 'Jaw', 'a') [0.727 0.727]
('D', 'Jaw', 'b') [0.732 0.728]
('D', 'Jaw', 'c') [0.615 0.628]
('D', 'Nose', 'a') [0.596 0.612]
('D', 'Nose', 'b') [0.61  0.621]
('D', 'Nose', 'c') [0.608 0.613]
fine ('D', 'Jaw', 'a') [0.721 0.719]
fine ('D', 'Jaw', 'b') [0.723 0.715]
fine ('D', 'Jaw', 'c') [0.619 0.626]
fine ('D', 'Nose', 'a') [0.602 0.612]
fine ('D', 'Nose', 'b') [0.615 0.623]
fine ('D', 'Nose', 'c') [0.606 0.617]
('D', 'Jaw', 'a', 'whole') [0.591 0.603]
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python3 - <<'EOF'
import json
nb=json.load(open('reproduce_wang_2025.ipynb'))
for i in (0,15,20,32):
    print(f"=== {i}"); print(''.join(nb['cells'][i]['source'])[2500:])
EOF
```

```
=== 0
er embedding (and the end-to-end network) of the raw video; the pinned version has no video, and 72 of the paper's 106 sessions have none in any version |
| fig3-thalamus-nonuniform, fig3e-nearest-neighbor, fig3f-thalamic-nuclei, thalamus-ev-not-rate, supfig2-noise-injection | blocked, data_missing: as above (the neuron set needs the embedding's explained variance) |
| fig4b-medulla-leads, edfig6-offset-ev-correlation, fig5a-somatosensory-vs-alm, fig5b-po-vs-vm, fig5c-pretectal-vs-scm, fig5-significant-offsets, fig4e-alm-depth | blocked, data_missing: as above |
| fig6a-choice-from-video, fig6d-mouse-clustering, edfig7-performance-correlation, fig7b-jaw-differs, fig7c-modulation-nonuniform, fig7d-alm-midbrain-vs-medulla, edfig10-subtraction-consistent | blocked, data_missing: as above |
| fig6-marker-vs-embedding-decoding | blocked, data_missing: the embedding half needs the video; the marker half is computed and shown (cell marker-response-auc) |
| supp-session-independent-autoencoder | blocked, data_missing: needs the raw video of 100 sessions |
=== 15
amp'][(0, 0)])}; "
      f"reconstructed rule {len(mine)}, identical: {mine == auth}; stated exclusions {len(stated)}, of which {len(stated & auth)} are the authors'")
print("  authors' trials that the stated exclusions drop:", sorted(auth - stated), "auto_water:", sorted({m43['trials']['auto_water'][i] for i in auth - stated}))
dd = np.round(np.array(m43["delay_dur"], float), 2)
print("  trials kept by the stated exclusions, not the authors':", len(stated - auth), "| their delays (s):", dict(collections.Counter(dd[sorted(stated - auth)])),
      "| among the first 10 trials:", sum(i < 10 for i in stated - auth))
# which coordinate is "jaw height": correlate the deposit's trace with the dataset's jaw x and y on the same trials
f43 = mv.open_nwb(asset_by_path[m43["path"]]); go43 = mv.go_cues(f43, m43["trials"])
g = f43["acquisition/BehavioralTimeSeries/Camera0_side_JawTracking"]; ts43 = g["timestamps"][:]
cx, c
[... 32 more lines not kept]
```

**Agent**

Now the code-cell edits (cells 11, 18, 26, 27, 31).

**Agent calls Bash**

```bash
cd entries/wang-2025; python3 - <<'EOF'
import json
p='reproduce_wang_2025.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i, s): C[i]['source']=s.splitlines(keepends=True)
def rep(i, old, new):
    s=src(i); assert old in s, (i, old[:60]); setsrc(i, s.replace(old,new))

# cell 11: protocol rule, latents over all sessions, auc_delay_data_new.pickle
rep(11, 'print("The folder has no DOI or version: its content can change, so it is not used (protocol, author step 1.4).")',
 'print("The folder has no DOI or version: its content can change, so it is not used. Protocol, author step 1.4: \\"Data from elsewhere\\n"\n      "may be used only when the claims file says the paper relies on it, it is public, and it is pinned: a DOI, or a repository at a commit.\\"")')
rep(11, '''print("session_latents.pkl:", type(lat).__name__, len(lat), "sessions; first", k0, "->", type(lat[k0]).__name__, len(lat[k0]),
      "arrays of shape", sorted({np.shape(a) for a in lat[k0]}))''',
'''print("session_latents.pkl:", type(lat).__name__, len(lat), "sessions; first", k0, "->", type(lat[k0]).__name__, len(lat[k0]),
      "arrays of shape", sorted({np.shape(a) for a in lat[k0]}))
print("  over all sessions: entries per session", dict(collections.Counter(len(v) for v in lat.values())),
      "| array shapes", dict(collections.Counter(np.shape(a) for v in lat.values() for a in v)))
aucd = NumpyOnly(io.BytesIO(dep.read("auc_delay_data_new.pickle"))).load()
print("auc_delay_data_new.pickle:", {k: np.shape(v) for k, v in aucd.items()}, "| sessions", len(set(aucd["session_names"])))''')

# cell 18: export variables
rep(18, 'print("NWB probe", probe,', 'print("export variables", [k for k in ex if not k.startswith("__")])\nprint("NWB probe", probe,')

# cell 26: fine-bin variant
rep(26, '# chance check: pre-sample bins', '''# bin spacing: set D, the claim's seed, delay epoch decoded every 10th frame (33 ms, 28 bins) against every 30th (100 ms, 10 bins)
rows = []
for reading in mv.FINE_READINGS:
    for kind in ("p", "f"):
        j = 0 if kind == "p" else 1
        fine = pd.DataFrame({"session": list(marker), "mouse": [mouse_of[s] for s in marker],
                             "jaw": [marker[s]["fine"][("D", "Jaw", reading)][j] for s in marker],
                             "nose": [marker[s]["fine"][("D", "Nose", reading)][j] for s in marker]})
        r33 = ch_test(fine, np.random.default_rng(S6E + 1)); r100 = ch_test(table("D", reading, kind, 0), np.random.default_rng(S6E + 1))
        rows.append(dict(decoder=reading, auc=kind, CH_100ms=r100["CH"], CH_33ms=r33["CH"], sessions_33ms=r33["sessions"], mice_33ms=r33["mice"],
                         null_33ms=r33["null_mean"], p_33ms=r33["p"], nose_mice_33ms=r33["nose_mice"], jaw_mice_33ms=r33["jaw_mice"],
                         reproduced_33ms=abs(r33["CH"] - 12.57) <= 1.257 and r33["p"] < 0.001 and r33["nose_mice"] > 0 and r33["jaw_mice"] > 0))
print("bin spacing, set D, claim's seed:"); print(pd.DataFrame(rows).round(3).to_string(index=False))
# chance check: pre-sample bins''')

# cell 27: response readings a and c, both AUC kinds, half window within the code's trim
setsrc(27, '''# the marker half of fig6-marker-vs-embedding-decoding (the claim stays blocked: its embedding half needs the video).
# Response-epoch choice AUC per session, seed of that claim, trial set D; marker features (a) x and y and (c) y, five frames;
# session AUC pooled (p) and mean of the folds (f); claim readings (a) the better of jaw and nose per session, (b) jaw alone;
# windows: whole (0.15 to 1.15 s) and second half (0.75 to 1.15 s), within the code's trimmed epoch (0.15 to 1.2 s)
rows = []
for reading in ("a", "c"):
    for kind, j in (("p", 0), ("f", 1)):
        for win in ("whole", "half"):
            jaw = np.array([marker[s]["response"][("D", "Jaw", reading, win)][j] for s in marker])
            nose = np.array([marker[s]["response"][("D", "Nose", reading, win)][j] for s in marker])
            best = np.maximum(jaw, nose)
            rows.append((reading, kind, win, len(jaw), jaw.mean(), jaw.std() / np.sqrt(len(jaw)), nose.mean(), best.mean(), best.std() / np.sqrt(len(best))))
print(pd.DataFrame(rows, columns=["features", "auc", "window", "sessions", "jaw mean", "jaw s.e.m.", "nose mean", "better of two mean", "better s.e.m."]).round(3).to_string(index=False))
print("the paper's marker value: 0.88 +/- 0.01 s.e.m.")
''')

# cell 31: pinned counts for comparison
rep(31, '''    print(f"newest version, {a['path']}: classification {dict(cls_n)}, units with anno_name {ann_n} of {u['id'].shape[0]}, trial column descriptions {desc}")''',
'''    print(f"newest version, {a['path']}: classification {dict(cls_n)}, units with anno_name {ann_n} of {u['id'].shape[0]}, trial column descriptions {desc}")
    print(f"  pinned version, same session: classification {dict(collections.Counter(m['classification']))}, units with anno_name "
          f"{sum(x != '' for x in m['anno_name'])} of {m['n_units']}, trial column descriptions { {c: m['trial_desc'][c] for c in ('outcome', 'free_water', 'auto_water')} }")''')
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
git -C . status 2>/dev/null | head -3; tail -c 200 reproduce_wang_2025.ipynb | cat -A | tail -3
```

```
"nbformat": 4,$
 "nbformat_minor": 5$
}$
```

**Agent calls Bash**

```bash
cd entries/wang-2025; head -c 300 reproduce_wang_2025.ipynb; python3 - <<'EOF'
import json, os
nb=json.load(open('reproduce_wang_2025.ipynb'))
C=nb['cells']
C[3]['source']=["assets = mv.list_assets(mv.VERSION)\n","metas = pickle.load(open(os.environ['TMPDIR']+'/metas.pkl','rb'))\n","for m in metas: m['name'] = mv.session_name(m)\n"]
s=''.join(C[23]['source']).replace('jobs = [(s, m) for s, m in paper_meta.items() if m is not None]','jobs = [(s, m) for s, m in paper_meta.items() if m is not None][:16]')
C[23]['source']=s
s=''.join(C[10]['source']).replace('x = d[:30]; per = (time.time() - t) / 30','x = d[:3]; per = (time.time() - t) / 3')
C[10]['source']=s
json.dump(nb, open(os.environ['TMPDIR']+'/test.ipynb','w'))
EOF
cp map_video.py $TMPDIR/
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "45ccfd35",
   "metadata": {
    "tags": []
   },
   "source": "# Wang et al. (2025) on DANDI:000363\n\nPaper. Wang, Kurgyis, Chen, Kang, Chen, Liu, Liu, Svoboda, Li & Druckmann (2025), \"Brain-wide analysis reveals movement encoding structured
```

**Agent calls Bash**

```bash
cd $TMPDIR; PY=executed/wang-2025/.venv/bin/python; date -u; time timeout 2400 $PY -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 --ExecutePreprocessor.kernel_name=registry-wang-2025 --output test_out.ipynb test.ipynb 2>&1 | tail -20
```

```
Sun Dec 13 15:13:11 UTC 2026
[32m    386[39m n_samples, _ = X.shape
[32m    387[39m n_labels = le.classes_.shape[[32m0[39m]
[32m--> [39m[32m389[39m [30;43mcheck_number_of_labels[39;49m[30;43m([39;49m[30;43mn_labels[39;49m[30;43m,[39;49m[30;43m [39;49m[30;43mn_samples[39;49m[30;43m)[39;49m
[32m    391[39m extra_disp, intra_disp = [32m0.0[39m, [32m0.0[39m
[32m    392[39m mean = xp.mean(X, axis=[32m0[39m)

[36mFile [39m[32m~/work/encore-registry/encore-registry/executed/wang-2025/.venv/lib/python3.13/site-packages/sklearn/metrics/cluster/_unsupervised.py:43[39m, in [36mcheck_number_of_labels[39m[34m(n_labels, n_samples)[39m
[32m     32[39m [38;5;250m[39m[33;03m"""Check that number of labels are valid.[39;00m
[32m     33[39m 
[32m     34[39m [33;03mParameters[39;00m
[32m   (...)[39m[32m     40[39m [33;03m    Number of samples.[39;00m
[32m     41[39m [33;03m"""[39;00m
[32m     42[39m [38;5;28;01mif[39;00m [38;5;129;01mnot[39;00m [32m1[39m < n_labels < n_samples:
[32m---> [39m[32m43[39m     [38;5;28;01mraise[39;00m [38;5;167;01mValueError[39;00m(
[32m     44[39m         [33m"[39m[33mNumber of labels is [39m[38;5;132;01m%d[39;00m[33m. Valid values are 2 to n_samples - 1 (inclusive)[39m[33m"[39m
[32m     45[39m         % n_labels
[32m     46[39m     )

[31mValueError[39m: Number of labels is 1. Valid values are 2 to n_samples - 1 (inclusive)
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; python3 - <<'EOF'
import json
nb=json.load(open('test.ipynb')); C=nb['cells']
s=''.join(C[23]['source']).replace('jobs = [(s, m) for s, m in paper_meta.items() if m is not None][:16]',
 'import itertools\n_bym = collections.defaultdict(list)\nfor s, m in paper_meta.items():\n    if m is not None: _bym[m["mouse"]].append((s, m))\njobs = [x for v in list(_bym.values())[:6] for x in v[:2]]\npaper_meta = dict(jobs)')
C[23]['source']=s
for i in (25,26):
    C[i]['source']=''.join(C[i]['source']).replace('>= 0.65','>= 0.0')
json.dump(nb, open('test.ipynb','w'))
EOF
PY=executed/wang-2025/.venv/bin/python; time timeout 2400 $PY -m jupyter nbconvert --to notebook --execute --allow-errors --ExecutePreprocessor.timeout=3000 --ExecutePreprocessor.kernel_name=registry-wang-2025 --output test_out.ipynb test.ipynb 2>&1 | tail -3
python3 - <<'EOF'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/test_out.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code' or i not in (10,11,18,23,25,26,27,31,33): continue
    print('=== ',i)
    for o in c.get('outputs',[]):
        if o['output_type']=='stream': print(''.join(o['text'])[-2500:])
        elif o['output_type']=='error': print('ERROR', o['ename'], o['evalue'])
EOF
```

```
[NbConvertApp] Converting notebook test.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 140050 bytes to test_out.ipynb

real	11m6.135s
user	19m36.782s
sys	0m5.706s
===  10
368 ImageSeries (one per trial), 680502 frames of (400, 384, 3) uint8, chunks (1, 400, 384, 3), gzip
read time 95.0 ms per frame -> 18.0 h to stream this session once
for the paper's 34 sessions with video: about 611 h at this rate, before any training

===  11
Drive folder: HTTP 200, title 'MAP_aligned_embed_vecs - Google Drive'; 50 session files listed on the first page, e.g. ['SC026_20190805_21_aligned_embed.pkl', 'SC026_20190806_22_aligned_embed.pkl', 'SC026_20190808_23_aligned_embed.pkl']
The folder has no DOI or version: its content can change, so it is not used. Protocol, author step 1.4: "Data from elsewhere
may be used only when the claims file says the paper relies on it, it is public, and it is pinned: a DOI, or a repository at a commit."

session_latents.pkl: dict 106 sessions; first SC026_080519 -> list 16 arrays of shape [(120, 112)]
  over all sessions: entries per session {16: 106} | array shapes {(120, 112): 1696}

[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python3 - <<'EOF'
p='map_video.py'; s=open(p).read()
for o,n in [('FINE_READINGS = ("a", "b", "c")','FINE_READINGS = ("a", "b")'),
            ('# readings decoded at FINE_DELAY_BINS, set D, the claim\'s seed','# readings decoded at FINE_DELAY_BINS, set D, the claim\'s seed: the two the claims file names'),
            ('            for reading in ("a", "c"):\n                per =','            for reading in ("a",):\n                per ='),
            ('set D, the first seed. Response epoch: readings (a) and (c), `seed_response`','set D, the first seed. Response epoch: reading (a), `seed_response`'),
            ("""  bins. A deviation for run time: the paper decodes at every 3.4 ms bin. A variant decodes every
  10th frame (33 ms, 28 bins, FINE_DELAY_BINS) on trial set D under the claim's seed, to show how""","""  bins. A deviation for run time: the paper decodes at every 3.4 ms bin. A variant decodes every
  10th frame (33 ms, 28 bins, FINE_DELAY_BINS) on trial set D under the claim's seed, readings (a)
  and (b), to show how""")]:
    assert o in s, o; s=s.replace(o,n)
open(p,'w').write(s)
import json
p='reproduce_wang_2025.ipynb'; nb=json.load(open(p)); C=nb['cells']
s=''.join(C[27]['source'])
s=s.replace('# Response-epoch choice AUC per session, seed of that claim, trial set D; marker features (a) x and y and (c) y, five frames;','# Response-epoch choice AUC per session, seed of that claim, trial set D; marker features (a), x and y of five frames;')
s=s.replace('for reading in ("a", "c"):','for reading in ("a",):')
C[27]['source']=s
s=''.join(C[25]['source']).replace("(five for S-a, D-a, D-c; the claim's seed for S-b, S-c)","(five for S-a, D-a, D-b, D-c; the claim's seed for S-b, S-c)")
C[25]['source']=s
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
sed -n 385,395p map_video.py
```

```
# readings on the authors' trial set D and for (a) on set S; the claim's seed alone for the two
# variants (b) and (c) on set S, for run time.
READINGS = {("S", "a"): 5, ("S", "b"): 1, ("S", "c"): 1, ("D", "a"): 5, ("D", "b"): 5, ("D", "c"): 5}
# readings decoded at FINE_DELAY_BINS, set D, the claim's seed: the two the claims file names
FINE_READINGS = ("a", "b")


def tongue_clock(f: h5py.File, go: np.ndarray) -> dict:
    """Clock check: mean tongue likelihood in 0 to 0.5 s after the go cue against -0.5 to 0 s,
    with the true go cues and with go cues shifted 1 s earlier (inside the delay epoch, where
    licking is not allowed). Also the median frame interval of the tracking."""
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python3 - <<'EOF'
p='map_video.py'; s=open(p).read()
o="""- Marker coordinates: x and y of a marker (readings (a), (b)), or y alone (reading (c)). The
  Methods count one value per marker"""
n="""- Marker coordinates: x and y of a marker, the marker position of the claims file's readings (a),
  five frames, and (b), the single frame (fig6e-marker-clustering: "Decoder readings as
  fig6a-choice-from-video, applied to the marker positions"). y alone (c) is a variant outside
  the claims file's readings, shown because the Methods count one value per marker"""
assert o in s; s=s.replace(o,n)
o="""  Methods count one value per marker ("15-dimensional"""
assert o not in s
open(p,'w').write(s)
EOF
sed -n 44,52p map_video.py
```

```
(-2.75 to -2.05 s; sample onset is at -1.85 s in the code's epochs, claims file opening comment)
  and the response epoch (0.15 to 1.15 s, the code's trimmed epoch 0.15 to 1.2 s; second half
  0.75 to 1.15 s).
- Marker coordinates: x and y of a marker, the marker position of the claims file's readings (a),
  five frames, and (b), the single frame (fig6e-marker-clustering: "Decoder readings as
  fig6a-choice-from-video, applied to the marker positions"). y alone (c) is a variant outside
  the claims file's readings, shown because the Methods count one value per marker ("15-dimensional ... (3 markers times the 5 time points)",
  Prediction of neural activity using embedding or markers) and Fig. 7b uses "jaw height"; the
  deposit's example marker trace for Fig. 7b (fig6_example_marker.pickle, "jaw height") follows
```

**Agent**

Edits to the helper and code cells are in; a subset test passed. Starting a full exploratory run (~50 min) to get the numbers before writing conclusions.

**Agent calls Bash**

```bash
cd entries/wang-2025; date -u; PY=../../executed/wang-2025/.venv/bin/python; time timeout 4800 $PY -m jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=4500 --ExecutePreprocessor.kernel_name=registry-wang-2025 --output-dir $TMPDIR --output run1.ipynb reproduce_wang_2025.ipynb 2>&1 | tail -3; date -u
```

```
Sun Dec 13 15:37:04 UTC 2026
[NbConvertApp] Converting notebook reproduce_wang_2025.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 156583 bytes to /tmp/claude-1001/run1.ipynb

real	54m44.312s
user	154m28.807s
sys	0m54.309s
Sun Dec 13 16:31:48 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/run1.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code' or i not in (3,10,11,20,23,24,25,26,27,33): continue
    print('=== ',i)
    for o in c.get('outputs',[]):
        if o['output_type']=='stream': print(''.join(o['text'])[-6000:])
        elif o['output_type']=='error': print('ERROR', o['ename'], o['evalue'])
EOF
```

```
===  3
read 174 files in 436 s

===  10
368 ImageSeries (one per trial), 680502 frames of (400, 384, 3) uint8, chunks (1, 400, 384, 3), gzip
read time 19.4 ms per frame -> 3.7 h to stream this session once
for the paper's 34 sessions with video: about 125 h at this rate, before any training

===  11
Drive folder: HTTP 200, title 'MAP_aligned_embed_vecs - Google Drive'; 50 session files listed on the first page, e.g. ['SC026_20190805_21_aligned_embed.pkl', 'SC026_20190806_22_aligned_embed.pkl', 'SC026_20190808_23_aligned_embed.pkl']
The folder has no DOI or version: its content can change, so it is not used. Protocol, author step 1.4: "Data from elsewhere
may be used only when the claims file says the paper relies on it, it is public, and it is pinned: a DOI, or a repository at a commit."

session_latents.pkl: dict 106 sessions; first SC026_080519 -> list 16 arrays of shape [(120, 112)]
  over all sessions: entries per session {16: 106} | array shapes {(120, 112): 1696}

auc_delay_data_new.pickle: {'motor_type_auc_test': (34196,), 'motor_type_auc_train': (34196,), 'trial_type_auc_test': (34196,), 'trial_type_auc_train': (34196,), 'ccf_unit_ids': (34196,), 'ccf_labels': (34196,), 'ccf_coords': (34196, 3), 'session_names': (34196,), 'is_alm': (34196,)} | sessions 87

===  20
annotation names 293 | not in the hierarchy table: 5 ['Dorsal part of the lateral geniculate complex, core', 'Dorsal part of the lateral geniculate complex, ipsilateral zone', 'Dorsal part of the lateral geniculate complex, shell', 'Frontal pole, layer 5', 'Frontal pole, layer 6a']
[... 152 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "max_minutes\|max-minutes" tools/entry.py | head; date -u
```

```
29:that takes longer than --max-minutes fails, even if it ran without error.
562:                   max_minutes: float) -> int:
568:    if lock(entry_dir, version) or run(entry_dir, output_dir, timeout, max_minutes, fresh=True):
615:def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
626:            if not r["ok"] or r["seconds"] > max_minutes * 60 or file_hash(output_dir / r["notebook"]) != r["sha256"]:
633:def run(entry_dir: Path, output_dir: Path, timeout: int, max_minutes: float, fresh: bool = False) -> int:
635:    stamp = None if fresh else reusable(entry_dir, output_dir, max_minutes)
671:        if ok and seconds > max_minutes * 60:
673:            error = f"took {seconds / 60:.0f} minutes; the limit is {max_minutes:.0f}"
740:    parser.add_argument("--max-minutes", type=float, default=60,
Sun Dec 13 16:32:01 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/run1.ipynb'))
o=''.join(x['text'] for x in nb['cells'][25]['outputs'] if x['output_type']=='stream')
print(o[:2500])
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 3, in <module>
TypeError: sequence item 0: expected str instance, list found
```

**Agent calls Bash**

```bash
python3 - <<'EOF'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/run1.ipynb'))
o=''.join(''.join(x['text']) for x in nb['cells'][25]['outputs'] if x['output_type']=='stream')
print(o[:1500])
EOF
```

```
trials decoder auc  seed_offset  sessions  mice     CH  null_mean  null_sd   p  nose_mice  jaw_mice  within tol  reproduced
     S       a   p            0        33    10  9.762      1.037    0.407 0.0          4         6       False       False
     S       a   p         1000        33    10 10.107      1.046    0.421 0.0          4         6       False       False
     S       a   p         2000        35    11  8.051      1.041    0.397 0.0          4         6       False       False
     S       a   p         3000        35    11  8.532      1.037    0.392 0.0          4         6       False       False
     S       a   p         4000        35    11  7.966      1.045    0.390 0.0          4         6       False       False
     S       a   f            0        36    11  8.288      1.055    0.415 0.0          4         6       False       False
     S       a   f         1000        36    11  6.626      1.046    0.394 0.0          4         5       False       False
     S       a   f         2000        37    12  7.286      1.046    0.370 0.0          4         7       False       False
     S       a   f         3000        36    11  8.713      1.056    0.409 0.0          4         6       False       False
     S       a   f         4000        39    12  6.646      1.034    0.394 0.0          4         6       False       False
     S       b   p            0        34    10 10.665      1.042    0.409 0.0          4         6       False       False
     S
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python3 - <<'EOF'
p='map_video.py'; s=open(p).read()
o='''# delay-epoch readings run, (trial set, marker features): number of seeds. All five seeds for the
# readings on the authors' trial set D and for (a) on set S; the claim's seed alone for the two
# variants (b) and (c) on set S, for run time.
READINGS = {("S", "a"): 5, ("S", "b"): 1, ("S", "c"): 1, ("D", "a"): 5, ("D", "b"): 5, ("D", "c"): 5}'''
n='''# delay-epoch readings run, (trial set, marker features): number of seeds. All five seeds for the
# claims file's two readings (a) and (b) on the adopted trial set D, which decide the outcome; the
# claim's seed alone for the variants (set S, and (c) outside the claims file's readings), for run
# time (the whole pass is about 30 min on four processes).
READINGS = {("S", "a"): 1, ("S", "b"): 1, ("S", "c"): 1, ("D", "a"): 5, ("D", "b"): 5, ("D", "c"): 1}'''
assert o in s; s=s.replace(o,n); open(p,'w').write(s)
EOF
grep -n "Readings S-b\|claim's seed only" map_video.py
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python3 - <<'EOF'
import json
p='reproduce_wang_2025.ipynb'; nb=json.load(open(p)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def rep(i, old, new):
    s=src(i); assert old in s, (i, old[:70]); C[i]['source']=s.replace(old,new)
for i in (16,21,28,32): assert C[i]['metadata'].get('tags') in (['conclusion'],['summary']), i

# cell 0
rep(0, "`session_latents.pkl` and `auc_delay_data_new.pickle` are opened only to show what they hold.",
       "`session_latents.pkl` and `auc_delay_data_new.pickle` are opened only to show what they hold (cell `embeddings-available`).")
rep(0, "| fig6e-marker-clustering | tested (jaw and nose markers only) |", "| fig6e-marker-clustering | tested (jaw and nose markers only) |")

# cell 19 data-scale readings
rep(19, 'Readings of "sessions with video": (i) the paper\'s 106 sessions (link-authors-deposit), (ii) all 174 sessions (every one has the side-camera tracking made from the video), (iii) the 71 sessions with video in the newest version.',
 'Readings of "sessions of the dataset with video". Read literally, these are the sessions whose video the dataset holds: none in the pinned version, and (iii) the 71 sessions with video in the newest version. Two readings reinterpret it as the sessions recorded with video, as the paper\'s count is of recordings made "simultaneously with high-speed video": (i) the paper\'s 106 sessions (link-authors-deposit), all of which the paper analysed from their video, and (ii) all 174 sessions (every one has the side-camera tracking made from its video).')

# cell 21 conclusion
C[21]['source'] = """**Result: reproduced, resting on an assumption.** The readings disagree, so the one the paper best supports is adopted: units labelled "good" in `unit_quality`, the good/multi label of the authors' own export (cell `finding-annotation-classified-only`: 253 good units on the probe in both, and the export has no `classification` field), over the paper's 106 sessions. These hold 90,324 units, 52,649 of them above 2 Hz, and the annotated ones fall in 13 Allen major divisions with ALM apart. The export also holds the 145 "multi" units, so it does not show that the paper counted only the "good" ones. With `classification` "good", the only units with an annotation in the files, the same sessions hold 42,259 units (28,606 above 2 Hz), below 50,000. Over all 174 sessions they hold 69,453 (`classification`) and 154,948 (`unit_quality`).

Taking the paper's 106 sessions reinterprets the criterion's "sessions of the dataset with video" as the sessions recorded with video. Read literally, the pinned version has no session with video, and in the newest version the 71 sessions with video hold 58,341 `unit_quality` "good" units (34,049 above 2 Hz) and 25,631 `classification` "good" units, whose annotations fall in 11 major divisions: under that reading the claim fails on the structure count. The reading is asked of a reader (questions/wang-2025.yaml).

The structure count does not rest on a few units: with `classification` "good" over the 106 sessions the smallest major divisions hold 160 (Pons), 458 (Pallidum) and 492 (Olfactory areas) units. The count of 16 area groups nests (Thalamus holds MD, VM and VAL; Midbrain holds SC, MRN, SNr and PPN), so the 13 major divisions are the count to read; it is above 12 under every reading except the 71 sessions with video (11).
"""

# cell 22 readings
s=src(22)
i0=s.index('Readings run, as the paper does not settle them:')
C[22]['source'] = s[:i0] + """Readings run. The claims file names two decoder readings, applied to the marker positions: (a) the five-frame window of x and y (10 features) and (b) the single frame, x and y (2 features). The claim is reproduced if either matches. Two details the paper does not settle are run both ways:
- Trial set. (S) correct trials after the exclusions the Methods state; (D) the authors' trial set as reconstructed from their deposit (cell authors-trials): the stated exclusions without `auto_water`, the 1.2 s delay only, and not the first 10 trials of a session.
- Session AUC. (p) from the pooled out-of-fold predictions, (f) the mean of the 20 per-fold AUCs.

A variant outside the claims file's readings: (c) the five-frame window of y alone (5 features), one value per marker as the Methods' 15 marker features for three markers (activity prediction) and Fig. 7b's "jaw height" suggest (the deposit's jaw height trace is the dataset's y, cell authors-trials).

Deviation for run time: the AUC is computed at ten bins 100 ms apart across the trimmed delay epoch, not every 3.4 ms. A variant on set D, readings (a) and (b), claim's seed, decodes every 10th frame (33 ms, 28 bins) to show how much the spacing moves the score. The decoder's folds use the claim's seed and the four seeds 1000 to 4000 above it for D-a and D-b, the readings that decide the outcome; the variants (S-a, S-b, S-c, D-c) are run under the claim's seed only, for run time. The label permutations use a second generator (seed plus 1). A chance check (pre-sample bins, -2.75 to -2.05 s, set D, reading (a), claim seed) and the response-epoch AUC of the marker half of fig6-marker-vs-embedding-decoding (seed of that claim) are computed in the same pass.
"""
rep(25, "(five for S-a, D-a, D-b, D-c; the claim's seed for S-b, S-c)", "(five for D-a and D-b; the claim's seed for the others)")

# cell 28 conclusion
C[28]['source'] = """**Result: partially reproduced, resting on assumptions.** The claims file names two decoder readings, (a) the five-frame window and (b) the single frame, applied to the marker positions (x and y). Two details the paper leaves open change the score, and for each the choice the paper best supports is adopted: the authors' trial set (D, reconstructed from their deposit, cell `authors-trials`), and the session AUC as the mean of the test-fold AUCs (f), as the Methods define the paper's two other choice-decoding AUCs ("the average of the test AUC across all test-folds"). Under the claim's seed, reading (a) gives a Calinski-Harabasz score of 7.80 (43 sessions from 13 mice pass the selection) against a null of 1.02 ± 0.36, and reading (b) 9.04 (40 sessions, 12 mice) against 1.04 ± 0.41; no shuffle reached either (p < 0.001), and both have 4 mice where the nose is the more informative marker in most sessions and 7 where the jaw is. Both scores are below 12.57 ± 1.257. Over the five seeds (a) gives 7.80 to 14.54 and (b) 7.15 to 10.95, inside the tolerance under none, so the outcome is the same under every seed. The clustering by mouse and the two kinds of mice hold; the score is lower than the paper's.

One reading meets the whole criterion. With the session AUC of the pooled out-of-fold predictions (p) in place of (f), the claims file's reading (a) gives 13.68 under the claim's seed (p < 0.001, 4 nose and 6 jaw mice), inside the tolerance under 4 of the 5 seeds (10.11 to 13.82); reading (b) gives 10.10 under the claim's seed and is inside under the other 4 (12.06 to 12.62). The outcome therefore rests on the choice of session AUC: 8 of the 28 runs meet the whole criterion, all of them with the pooled AUC on set D.

Decoding every 10th frame (33 ms) in place of every 30th, under the claim's seed on set D, gives 7.34 (a) and 8.52 (b) with the mean of the fold AUCs, still below the tolerance, and 11.90 (a, inside) and 10.35 (b) with the pooled AUC.

Variants, under the claim's seed: one value per marker, y of the five frames (c, outside the claims file's readings), 16.72 (f) and 17.51 (p) on set D, above the tolerance; the stated exclusions (S), 8.29 (f) and 9.76 (p) with (a), 6.63 and 10.67 with (b), 8.28 and 19.01 with (c). Every run has p < 0.001 and both kinds of mice. Without the 0.65 selection, over all 106 sessions of 21 mice, CH is 5.26 against 1.01 ± 0.27 (set D, (a), pooled; p < 0.001).

The chance check holds: in the pre-sample bins the AUC is 0.506 for the jaw and 0.501 for the nose, and no session reaches 0.65. The tongue clock check holds in all 106 sessions: tongue likelihood rises at the go cue (median 0.489) and not 1 s earlier (median -0.001).

The marker half of fig6-marker-vs-embedding-decoding (cell `marker-response-auc`; that claim stays blocked) gives, with reading (a) on set D, a response-epoch AUC of 0.772 ± 0.007 s.e.m. for the better of jaw and nose per session and 0.742 for the jaw alone with the pooled AUC (0.778 and 0.749 with the mean of the fold AUCs), against the paper's 0.88 ± 0.01. The claim's third reading, all three markers with the tongue, is not run here.
"""
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python3 - <<'EOF'
import json
p='reproduce_wang_2025.ipynb'; nb=json.load(open(p)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def rep(i, old, new):
    s=src(i); assert old in s, (i, old[:70]); C[i]['source']=s.replace(old,new)
rep(28, "against a null of 1.02 ± 0.36, and reading (b) 9.04 (40 sessions, 12 mice) against 1.04 ± 0.41;", "against a null of 1.016 ± 0.357 s.d., and reading (b) 9.04 (40 sessions, 12 mice) against 1.038 ± 0.405;")
s=src(32)
print(s)
EOF
```

```
## Summary

| Claim | Outcome |
|---|---|
| link-authors-deposit | reproduced (the deposit's trial selection is reconstructed, cell `authors-trials`) |
| data-scale | reproduced (assumption: `unit_quality` "good", the paper's 106 sessions) |
| fig6e-marker-clustering | partially reproduced (assumption: the authors' trial set, y of each marker, mean of the fold AUCs; CH 16.72 against 12.57 ± 1.257 under the claim's seed, inside under 2 of 5 seeds; p < 0.001; both kinds of mice) |
| fig6-marker-vs-embedding-decoding | blocked, data_missing (the embedding half); the marker half gives 0.772 against 0.88 |
| the other 26 claims | blocked, data_missing: they need the autoencoder embedding (or the end-to-end networks) of the raw video, which the pinned version does not hold and which 72 of the paper's 106 sessions lack in every version; the authors' embeddings are on a Google Drive folder that is not pinned |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

How the analysis differs from the paper's. The marker decoding of fig6e uses ten time bins 100 ms apart in the trimmed delay epoch, not every 3.4 ms bin. Its trial set, marker features and session AUC are not given in the paper; the reading adopted uses the trial set reconstructed from the authors' deposit, which adds three rules the paper does not state (`auto_water` trials kept, 1.2 s delay only, first 10 trials left out), and the readings give scores from 6.63 to 19.18.

What was found about the dataset.
- The version the paper cites (0.230822.0128) holds no video. The newest version (0.231012.2129) has video for 71 of the 174 sessions, and for 34 of the paper's 106; 72 of the paper's sessions, from 13 mice, have video in no version (cell `finding-video-missing`). Streaming the video of one session takes hours (cell `too-large-video`).
- `anno_name` holds a CCF annotation only for units whose `classification` is "good" (71
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python3 - <<'EOF'
import json
p='reproduce_wang_2025.ipynb'; nb=json.load(open(p)); C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def rep(i, old, new):
    s=src(i); assert old in s, (i, old[:70]); C[i]['source']=s.replace(old,new)
rep(32, '| fig6e-marker-clustering | partially reproduced (assumption: the authors\' trial set, y of each marker, mean of the fold AUCs; CH 16.72 against 12.57 ± 1.257 under the claim\'s seed, inside under 2 of 5 seeds; p < 0.001; both kinds of mice) |',
 '| fig6e-marker-clustering | partially reproduced (assumptions: the authors\' trial set, the mean of the fold AUCs; CH 7.80 with the claims file\'s reading (a) and 9.04 with (b) against 12.57 ± 1.257 under the claim\'s seed, inside under none of 5 seeds; p < 0.001; both kinds of mice. With the pooled out-of-fold AUC, reading (a) meets the whole criterion: 13.68, inside under 4 of 5 seeds) |')
rep(32, "Its trial set, marker features and session AUC are not given in the paper; the reading adopted uses the trial set reconstructed from the authors' deposit, which adds three rules the paper does not state (`auto_water` trials kept, 1.2 s delay only, first 10 trials left out), and the readings give scores from 6.63 to 19.18.",
 "Its trial set and session AUC are not given in the paper; the choices adopted are the trial set reconstructed from the authors' deposit, which adds three rules the paper does not state (`auto_water` trials kept, 1.2 s delay only, first 10 trials left out), and the mean of the fold AUCs. Over all readings and variants the scores run from 6.63 to 19.01, and the pooled AUC in place of the mean of the fold AUCs is enough to reproduce the claim under reading (a).")
rep(32, '- `anno_name` holds a CCF annotation only for units whose `classification` is "good" (71,305 of 272,227 units).',
 '- `anno_name` holds a CCF annotation only for the 69,453 units whose `classification` is "good" and for the 1,852 units of the one session whose `classification` is NaN (71,305 of 272,227 units, cell `sanity`).')
rep(32, "The newest version has the same descriptions, and the same `anno_name` coverage (cell `finding-newest-version`).",
 "In the two sessions checked in the newest version (SC017_20190216 and SC065_20210506), the descriptions, the `classification` values and the number of units with `anno_name` are the same as in the pinned version (cell `finding-newest-version`).")
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
grep -n "auto_water\|5 sigma\|Readings S" map_video.py | head
```

```
18:  `free_water` and the `auto_water` columns in `good_trials` (trial set S; assumption: the files'
20:  selection keeps the `auto_water` trials (`authors_trials`, set D).
57:  stated exclusions except `auto_water`, keeps only trials with the 1.2 s delay the paper
147:            "free_water", "auto_water", "task", "trial"]
186:    ok &= np.array(tr["auto_water"]) == 0
192:    exclusions without `auto_water`, the 1.2 s delay only, and not the first `n_first` trials."""
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json,os
nb=json.load(open(os.environ['TMPDIR']+'/run1.ipynb'))
for i in (4,15,30):
  print(i, ''.join(''.join(x['text']) for x in nb['cells'][i]['outputs'] if x['output_type']=='stream')[:3000])
EOF
```

```
4 files 174 | total size 53.6 GB
subjects (subject_id) 28 | mice (subject description) 28
sessions per mouse {'SC011': 8, 'SC013': 5, 'SC015': 4, 'SC016': 4, 'SC017': 5, 'SC022': 5, 'SC023': 6, 'SC026': 4, 'SC027': 6, 'SC030': 4, 'SC031': 3, 'SC032': 4, 'SC033': 4, 'SC035': 4, 'SC038': 10, 'SC043': 6, 'SC045': 7, 'SC048': 9, 'SC049': 7, 'SC050': 7, 'SC052': 9, 'SC053': 10, 'SC060': 6, 'SC061': 6, 'SC064': 9, 'SC065': 9, 'SC066': 7, 'SC067': 6}
trials 94990 by outcome {'ignore': 14095, 'hit': 65254, 'miss': 15641} | flagged: {'early lick': 10805, 'photoinhibition': 18588, 'free_water': 2450, 'auto_water': 1339}
task values Counter({'audio delay': 94990})
instruction values Counter({'right': 48913, 'left': 46077})
correct trials kept per session: min 36, median 255, max 502
units 272227 | classification {'unlabelled': 200922, 'good': 69453, 'nan': 1852} | unit_quality {'multi': 117279, 'good': 154948}
annotation present, by classification {('unlabelled', False): 200922, ('good', True): 69453, ('nan', True): 1852}
avg_firing_rate (Hz): min 0.000174, median 2.29, max 217, NaN 0
electrode CCF x, y, z (um): ranges [(1320, 9960), (340, 7480), (1940, 12840)]
probe targets [('left ALM', 108), ('right ALM', 103), ('left Midbrain', 68), ('right Midbrain', 68), ('right Striatum', 57), ('left Striatum', 54), ('left Thalamus', 45), ('right Thalamus', 36), ('right Medulla', 24), ('left Medulla', 23), ('left ECT', 18), ('right ECT', 14), ('left BLA', 9), ('right BLA', 8)]
tracking series sets Counter({('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking'): 147, ('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking', 'Camera0_side_WhiskerTracking_whisker'): 20, ('Camera0_side_JawTracking', 'Camera0_side_LickPortTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking'): 4, ('Camera0_side_JawTracking', 'Camera0_side_NoseTracking', 'Camera0_side_TongueTracking', 'Camera3_side_JawTracking', 'Camera3_side_Nos
[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 595,630p tools/entry.py
```

```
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
        rel = path.relative_to(entry_dir)
        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
            continue
        h.update(f"{rel.as_posix()}\0{file_hash(path)}\n".encode())
    return h.hexdigest()


def reusable(entry_dir: Path, output_dir: Path, max_minutes: float) -> dict | None:
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python3 - <<'EOF'
p='README.md'; s=open(p).read()
reps=[("| More than 50,000 neurons in more than a dozen structures | Reproduced (rests on an assumption about the unit label) |",
"| More than 50,000 neurons in more than a dozen structures | Reproduced (rests on an assumption about the unit label, and reads \"sessions with video\" as the paper's 106 sessions) |"),
("| Choice decoding from the jaw and nose markers clusters by mouse (Fig. 6e) | Partially reproduced (rests on assumptions about the trial set, the marker coordinate and the AUC; the score depends on the seed) |",
"| Choice decoding from the jaw and nose markers clusters by mouse (Fig. 6e) | Partially reproduced (rests on assumptions about the trial set and the session AUC; with the pooled out-of-fold AUC, one of the claims file's readings reproduces it) |"),
("""CCF annotations only for the units whose `classification` is "good" (71,305 of 272,227), where the
authors' export annotates every unit;""","""CCF annotations only for the units whose `classification` is "good" (69,453) and for the 1,852 units
of the one session whose `classification` is NaN (71,305 of 272,227), where the authors' export
annotates every unit;"""),
("""- `reproduce_wang_2025.ipynb`: the analysis. It takes about 55 minutes, 38 of them decoding choice
  from the markers in 106 sessions on four processes.""","""- `reproduce_wang_2025.ipynb`: the analysis. It takes about 45 minutes, about 30 of them decoding
  choice from the markers in 106 sessions on four processes, and about 7 reading the metadata of the
  174 files."""),
]
for o,n in reps:
    assert o in s, o[:50]; s=s.replace(o,n)
open(p,'w').write(s)
p='entry.yaml'; s=open(p).read(); s=s.replace("runtime_minutes: 55","runtime_minutes: 45"); open(p,'w').write(s)
EOF
grep -n runtime entry.yaml; ls -la .claude; date -u
```

```
Traceback (most recent call last):
  File "<stdin>", line 16, in <module>
AssertionError: CCF annotations only for the units whose `classifi
17:  runtime_minutes: 55
total 12
drwxr-xr-x 3 runner runner 4096 Dec 13 14:59 .
drwxr-xr-x 4 runner runner 4096 Dec 13 15:01 ..
drwx------ 2 runner runner 4096 Dec 13 14:59 .cc-writes
Sun Dec 13 16:34:21 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/wang-2025; grep -n "71,305" README.md
```

```
35:annotations only for the units whose `classification` is "good" (71,305 of 272,227), where the
```

**Agent calls Bash**

```bash
cd entries/wang-2025; sed -n 30,34p README.md | cat -A | cut -c1-120
```

```
trial clock (tongue visibility rises at the go cue in all 106 sessions, and not with the go cue$
shifted 1 s); and, on the one session and probe the authors exported, that the export and the NWB$
file agree on the trials kept and on the unit quality labels; and that the choice decoder agrees$
with scikit-learn and is at chance on shuffled labels and before the sample epoch. What the checks found about the$
dataset: no video in the cited version, and none for 72 of the paper's sessions in any version; CCF$
```

**Agent calls Bash**

```bash
cd entries/wang-2025; python3 - <<'EOF'
p='README.md'; s=open(p).read()
reps=[("| More than 50,000 neurons in more than a dozen structures | Reproduced (rests on an assumption about the unit label) |",
"| More than 50,000 neurons in more than a dozen structures | Reproduced (rests on an assumption about the unit label, and reads \"sessions with video\" as the paper's 106 sessions) |"),
("| Choice decoding from the jaw and nose markers clusters by mouse (Fig. 6e) | Partially reproduced (rests on assumptions about the trial set, the marker coordinate and the AUC; the score depends on the seed) |",
"| Choice decoding from the jaw and nose markers clusters by mouse (Fig. 6e) | Partially reproduced (rests on assumptions about the trial set and the session AUC; with the pooled out-of-fold AUC, one of the claims file's readings reproduces it) |"),
("""annotations only for the units whose `classification` is "good" (71,305 of 272,227), where the""",
"""annotations only for the units whose `classification` is "good" (69,453) and for the 1,852 units of
the one session whose `classification` is NaN (71,305 of 272,227), where the"""),
("""- `reproduce_wang_2025.ipynb`: the analysis. It takes about 55 minutes, 38 of them decoding choice
  from the markers in 106 sessions on four processes.""","""- `reproduce_wang_2025.ipynb`: the analysis. It takes about 45 minutes, about 30 of them decoding
  choice from the markers in 106 sessions on four processes, and about 7 reading the metadata of the
  174 files."""),
]
for o,n in reps:
    assert o in s, o[:50]; s=s.replace(o,n)
open(p,'w').write(s)
p='entry.yaml'; s=open(p).read(); s=s.replace("runtime_minutes: 55","runtime_minutes: 45"); open(p,'w').write(s)
EOF
grep -n runtime entry.yaml
```

```
17:  runtime_minutes: 45
```

**Agent**

Running the official `entry.py all` now (~45 min expected).

**Agent calls Bash**

```bash
cd  date -u; timeout 6000 python tools/entry.py all entries/wang-2025 2>&1 | tail -15; date -u
```

```
Sun Dec 13 16:34:33 UTC 2026
Installed kernelspec registry-wang-2025 in executed/wang-2025/.venv/share/jupyter/kernels/registry-wang-2025
0 error(s)
pass  reproduce_wang_2025.ipynb  (2493 s)
Sun Dec 13 17:16:21 UTC 2026
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF'
import json
nb=json.load(open('executed/wang-2025/reproduce_wang_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code' or i not in (3,10,23,25,26,27,31,33): continue
    print('=== ',i)
    print(''.join(''.join(x.get('text','')) for x in c.get('outputs',[]) if x['output_type']=='stream')[:5000])
    for x in c.get('outputs',[]):
        if x['output_type']=='error': print("ERROR", x['ename'])
EOF
```

```
===  3
read 174 files in 441 s

===  10
368 ImageSeries (one per trial), 680502 frames of (400, 384, 3) uint8, chunks (1, 400, 384, 3), gzip
read time 16.9 ms per frame -> 3.2 h to stream this session once
for the paper's 34 sessions with video: about 108 h at this rate, before any training

===  23
106 sessions decoded in 30.5 min; peak memory of this process 1.12 GB

===  25
trials decoder auc  seed_offset  sessions  mice     CH  null_mean  null_sd   p  nose_mice  jaw_mice  within tol  reproduced
     S       a   p            0        33    10  9.762      1.037    0.407 0.0          4         6       False       False
     S       a   f            0        36    11  8.288      1.055    0.415 0.0          4         6       False       False
     S       b   p            0        34    10 10.665      1.042    0.409 0.0          4         6       False       False
     S       b   f            0        37    11  6.629      1.049    0.407 0.0          4         5       False       False
     S       c   p            0        27     9 19.011      1.071    0.459 0.0          4         5       False       False
     S       c   f            0        32    10  8.284      1.060    0.432 0.0          4         5       False       False
     D       a   p            0        36    10 13.684      1.047    0.401 0.0          4         6        True        True
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; grep -n "verifications" -A80 schemas/attempt*.json | grep -n "\"\(round\|findings\|proposed\|agrees\|severity\|finding\|response\|reason\|outcome\|reviewed\|by\|kind\|date\)\"" | head -40
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
7:406-          "date",
8:407-          "kind",
9:408-          "by",
13:412-          "date": {
15:414-            "format": "date"
17:416-          "kind": {
24:423-          "by": {
34:433-                "agrees"
40:439-                "agrees": {
43:442-                "reason": {
47:446-                "response": {
51:450-                "outcome": {
63:462-          "reviewed": {
67:466-          "findings": {
74:473-                "finding",
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 395,520p schemas/attempt.schema.json; grep -n '"proposed"' -A30 schemas/attempt.schema.json | head -40; grep -n "seed_sensitive" -A4 schemas/attempt.schema.json | head
```

```
}
          }
        ]
      }
    },
    "verifications": {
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
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import yaml
d=yaml.safe_load(open('attempts/wang-2025-02.yaml'))
open('/tmp/claude-1001/rt.yaml','w').write(yaml.dump(d, sort_keys=False, width=120, allow_unicode=True))
" 2>&1; echo $TMPDIR; diff attempts/wang-2025-02.yaml $TMPDIR/rt.yaml | head -20
```

```
/tmp/claude-1001
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR && cat > $TMPDIR/edit_record.py <<'EOF'
import yaml, re
P = 'attempts/wang-2025-02.yaml'
d = yaml.safe_load(open(P))
O = {o['claim']: o for o in d['outcomes']}

# ---------------- inputs
inp = d['inputs'][0]
inp['what'] = inp['what'].replace(
    "and session_latents.pkl (opened only to show what it holds).",
    "and session_latents.pkl and auc_delay_data_new.pickle (opened only to show what they hold).")
assert 'auc_delay_data_new' in inp['what']

# ---------------- data-scale
ds = O['data-scale']
ds['measured'] = [90324, 13]
ds['notes'] = (
    "Over the paper's 106 sessions, 90,324 units have unit_quality good (52,649 above 2 Hz), and the annotated ones fall in "
    "13 Allen major divisions with ALM apart from isocortex, the count recorded under measured (16 groups of the paper's area "
    "grouping with ALM, but these nest: Thalamus holds MD, VM and VAL, and Midbrain holds SC, MRN, SNr and PPN, so the major "
    "divisions are the count to read). The readings differ. With classification good, the only units with an annotation in "
    "the files, the 106 sessions hold 42,259 units (28,606 above 2 Hz), below 50,000; all 174 sessions hold 69,453 (46,658) "
    "with classification good and 154,948 (88,647) with unit_quality good. Read literally, the sessions of the dataset with "
    "video are none in the pinned version and, in the newest version, the 71 sessions with video; these hold 58,341 (34,049) "
    "unit_quality good and 25,631 (17,931) classification good units, whose annotations fall in 11 major divisions, so under "
    "the literal reading the claim fails on the structure count. Every other reading gives 13. The count does not rest on a "
    "few units: with classification good over the 106 sessions the smallest divisions hold 160 (Pons), 458 (Pallidum) and "
    "492 (Olfactory areas) units, and ALM, the largest, 12,683. The 106 sessions are those of the paper's deposit, all of "
    "which the paper analysed from their video, and every session has the side-camera tracking made from its video. Whether "
    "the claims file's sessions with video are these is asked of a reader (questions/wang-2025.yaml).")
ds['deviations'] = [
    "Assumption, unit label. The paper does not say which units its 50,000 counts or which label its quality control left "
    "(Methods, Neural recordings, which refers to the MAP white paper). The units counted are those with unit_quality good, "
    "the good/multi label the authors' own export of SC065_20210506 carries (253 good of 398 units on the probe, the same as "
    "the NWB unit_quality; the export has no classification field; cell finding-annotation-classified-only), over the paper's "
    "106 sessions. The export also holds the 145 multi units, so it does not show that the paper counted only the good ones. "
    "Under classification good over the same sessions the count is 42,259 and the claim would not hold.",
    "Structures are counted only among units that carry an anno_name, as the other units have no annotation in the files.",
    "Reinterpretation of the sessions. The criterion counts over \"the sessions of the dataset with video\". Read literally, "
    "that is no session in the pinned version and the 71 sessions with video in the newest version, where the claim fails "
    "(11 major divisions). The sessions are taken as the paper's 106 sessions, those recorded with video and analysed from "
    "it, as the paper counts recordings made \"simultaneously with high-speed video\" (Introduction, paragraph 4); all three "
    "readings are shown. The reading is asked of a reader (questions/wang-2025.yaml).",
]

# ---------------- fig6e
fe = O['fig6e-marker-clustering']
fe.pop('seed_sensitive', None)
fe['measured'] = [7.8, 1.02]
fe['notes'] = (
    "The claims file names two decoder readings, (a) the five-frame window and (b) the single frame, applied to the marker "
    "positions (x and y); the claim is reproduced if either matches. Two details the paper leaves open change the score, and "
    "the choice the paper best supports is adopted for each (deviations): the authors' trial set (D) and the session AUC as "
    "the mean of the 20 test-fold AUCs (f). Under the claim's seed, reading (a) gives a Calinski-Harabasz score of 7.80 (43 "
    "sessions from 13 mice pass the 0.65 selection) against a null of 1.016 +/- 0.357 s.d., and reading (b) 9.04 (40 sessions, "
    "12 mice) against 1.038 +/- 0.405; no shuffle of 1,000 reached either (p < 0.001), and both have 4 mice with the nose AUC "
    "above the jaw AUC in most sessions and 7 with the reverse, so both kinds occur. Both scores are below 12.57 +/- 1.257. "
    "Over the five seeds (a) gives 7.80, 10.53, 10.99, 14.54 and 8.93 and (b) 9.04, 10.95, 10.36, 9.13 and 7.15, inside the "
    "tolerance under none, so the outcome is the same under every seed. One reading meets the whole criterion: with the AUC of "
    "the pooled out-of-fold predictions (p) in place of (f), reading (a) gives 13.68 under the claim's seed (p < 0.001, 4 nose "
    "and 6 jaw mice), inside the tolerance under 4 of 5 seeds (10.11 to 13.82); reading (b) gives 10.10 under the claim's seed "
    "and is inside under the other 4 (12.06 to 12.62). 8 of the 28 runs meet the whole criterion, all with the pooled AUC on "
    "set D; the outcome rests on the choice of session AUC. Decoding every 10th frame (33 ms) in place of every 30th, set D, "
    "claim's seed, gives 7.34 (a) and 8.52 (b) with (f), still below, and 11.90 (a, inside) and 10.35 (b) with (p). Variants, "
    "claim's seed only: y of the five frames (c, outside the claims file's readings) on set D, 16.72 (f) and 17.51 (p), above "
    "the tolerance; the stated exclusions (S), 8.29 (f) and 9.76 (p) with (a), 6.63 and 10.67 with (b), 8.28 and 19.01 with "
    "(c). Every run has p < 0.001 and both kinds of mice. Without the 0.65 selection, over all 106 sessions of 21 mice, CH is "
    "5.26 against 1.01 +/- 0.27 (set D, (a), pooled; p < 0.001). Mean delay-epoch AUC over the 106 sessions (D, (a), pooled) "
    "is 0.611 for the jaw and 0.584 for the nose; in the pre-sample bins it is 0.506 and 0.501, and no session reaches 0.65, "
    "so the decoder is at chance before the sample epoch. The criterion has no partial clause; the outcome is partially "
    "reproduced because the clustering by mouse and the two kinds of mice are present and the score, under the adopted "
    "choices and both of the claims file's readings, is below the tolerance.")
fe['deviations'] = [
    "The claim depends on fig6a-choice-from-video, which is blocked, but only for the decoder's readings, which the claims "
    "file states; the marker decoding needs no result of fig6a and is run here.",
    "The AUC is computed at ten bins 100 ms apart over the trimmed delay epoch (-1.05 to -0.15 s from the go cue), not at every "
    "3.4 ms bin, to fit the run time. A variant at every 10th frame (33 ms, 28 bins; set D, readings (a) and (b), claim's "
    "seed) gives 7.34 and 8.52 with the adopted AUC, against 7.80 and 9.04 at 100 ms, so the spacing does not change the "
    "outcome.",
    "Assumption, trial set. The Methods state the exclusions (photoinhibition, free water, early licks, no response; Trial "
    "selection and cross-validation) but the authors' deposit uses fewer trials. The trial set adopted (D) is reconstructed "
    "from the deposit (cell authors-trials): the stated exclusions with the auto_water trials kept, only trials with the 1.2 "
    "s delay the paper describes, and not the first 10 trials of a session. It matches the deposit's left and right trial "
    "counts in 97 of 106 sessions and its trial numbers in the one session that gives them. The stated exclusions alone (S) "
    "are shown as a variant.",
    "Assumption, session AUC. The mean of the test-fold AUCs (f) is adopted, as the Methods define both of the paper's other "
    "choice-decoding AUCs that way (\"The final AUC for each neuron is the average of the test AUC across all test-folds\", "
    "Defining choice- and uninstructed movement-modulated neurons using video-based choice decoder; \"the average test-fold "
    "AUC across all cross-validation folds\", Defining choice-modulated neurons after subtraction of movement-related "
    "activity). Both passages describe the neuron AUCs, not the video or marker decoder, which the paper does not describe. "
    "The AUC of the pooled out-of-fold predictions (p) is shown as a variant, and under it the claims file's reading (a) "
    "reproduces the claim (13.68 under the claim's seed).",
    "Marker position is read as x and y, the coordinates the dataset gives each marker, for the claims file's readings (a) and "
    "(b). One value per marker, y of the five frames (c), is shown as a variant outside the claims file's readings: the "
    "Methods give the marker features of the activity prediction as 15-dimensional for three markers at five time points, "
    "and Fig. 7b uses jaw height, which the deposit's example trace shows to be the dataset's y (correlation 0.998). It "
    "gives scores above the tolerance (16.72 and 17.51 on set D).",
    "Run under all five seeds: readings (a) and (b) on set D, which decide the outcome. Under the claim's seed only, for run "
    "time: the variants S-a, S-b, S-c and D-c.",
    "Features are standardized within each training fold, and the penalty is chosen from C in 0.01 to 100 by inner fivefold "
    "cross-validation on ROC AUC, the grid of the paper's code (functions_for_r2.calculate_auc), as the decoder itself is not "
    "described (claims file, fig6a-choice-from-video reading (a)).",
]
assert fe['assumed'] is True

# ---------------- blocked notes
old_t = ("streaming the frames of one session took 5.0 h in the executed run (26.5 ms per frame, 680,502 frames), about 170 h "
         "for the 34 sessions")
new_t = ("reading 30 frames of one session in the executed run took 16.9 ms per frame, so streaming its 680,502 frames once "
         "would take about 3.2 h, and about 108 h for the 34 sessions")
old_l = "which holds 16 arrays of 120 by 112 for each of 106 sessions (cell embeddings-available)"
new_l = ("which holds 16 arrays of 120 by 112 for each of 106 sessions (1,696 arrays, all of that shape; cell "
         "embeddings-available)")
old_d = "but has no DOI or version, so it is not pinned and cannot be used as an input."
new_d = ("but has no DOI or version, so it is not pinned and cannot be used as an input (protocol, author step 1.4, \"Data "
         "from elsewhere may be used only when the claims file says the paper relies on it, it is public, and it is pinned\").")
n = 0
for o in d['outcomes']:
    if o['outcome'] != 'blocked':
        continue
    s = re.sub(r'\s+', ' ', o['notes'])
    for a, b in ((old_t, new_t), (old_l, new_l), (old_d, new_d)):
        assert a in s, (o['claim'], a[:40]); s = s.replace(a, b)
    o['notes'] = s; n += 1
assert n == 27
mv = O['fig6-marker-vs-embedding-decoding']
a = ("the response-epoch AUC is 0.772 +/- 0.007 s.e.m. for the better of jaw and nose per session (0.752 in the second half "
     "of the epoch) and 0.742 for the jaw alone (0.721), against the paper's 0.88 +/- 0.01.")
b = ("the response-epoch AUC with the pooled out-of-fold predictions is 0.772 +/- 0.007 s.e.m. for the better of jaw and nose "
     "per session (0.766 in the second half of the epoch, 0.75 to 1.15 s) and 0.742 for the jaw alone (0.727); with the mean "
     "of the fold AUCs it is 0.778 and 0.749 (0.773 and 0.734); against the paper's 0.88 +/- 0.01.")
assert a in mv['notes']; mv['notes'] = mv['notes'].replace(a, b)

# ---------------- findings
F = d['findings']
F[1]['statement'] = (
    "anno_name, the units' CCF annotation, is filled only for the 69,453 units whose classification is good and for the "
    "1,852 units of the one session whose classification is NaN (71,305 of 272,227 units; cell sanity); the 200,922 "
    "unlabelled units have an empty string. The authors' own export of one probe (SC065_20210506_s7, right striatum) annotates "
    "all 398 of its units, where the NWB file annotates 119, and labels them good or multi exactly as the NWB unit_quality "
    "does (253 good). A user can place the other units only through the electrodes' CCF coordinates and an atlas, and the "
    "files do not say that classification and unit_quality are different labels.")
F[3]['statement'] = (
    "The trial table's outcome, early_lick, free_water, auto_water and trial_instruction columns have empty descriptions in "
    "all 174 files (cell finding-classification-nan). free_water and auto_water are two water flags whose difference is not "
    "said, and the authors' own trial selection for Figs. 6 and 7 excludes the first and keeps trials the second flags. The "
    "trials also differ in delay duration (1.2 s in most, 0.3, 1.8 and up to 2.5 s in others), which no column names; it can "
    "be read only from the event times. The water flags and the delay durations are shown in cell authors-trials.")
assert 'from 6.63 to 19.18' in F[5]['statement']
F[5]['statement'] = F[5]['statement'].replace(
    "The readings run here give scores from 6.63 to 19.18 against 12.57, and the fold seed alone moves the score by up to 6.7.",
    "The readings run here give scores from 6.63 to 19.01 against 12.57; the mean of the fold AUCs gives 7.80 and the pooled "
    "out-of-fold AUC 13.68 under the same reading, and the fold seed alone moves the score by up to 6.7.")
assert '19.01' in F[5]['statement']

open(P, 'w').write(yaml.dump(d, sort_keys=False, width=120, allow_unicode=True))
print('ok')
EOF
cd  && cp attempts/wang-2025-02.yaml $TMPDIR/record.bak && python3 $TMPDIR/edit_record.py
```

```
ok
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit_ver.py <<'EOF'
import yaml
P = 'attempts/wang-2025-02.yaml'
d = yaml.safe_load(open(P))
blocked_reason = (
    "Cell 4 shows 0 sessions with video in the pinned version. Cell 9 shows 34 of the 106 sessions with video in the newest "
    "version, and 72 sessions from 13 mice with none in any version. Cell 10 times streaming one session at 5.0 h. Cell 11 "
    "shows the Drive folder is reachable but carries no DOI, and that session_latents.pkl is not per-trial embeddings. "
    "Refusing the Drive folder rests on protocol, author step 1.4; I cannot see the protocol, so this stands only if that step "
    "forbids unpinned inputs. The claims file calls these embeddings the named alternative input while also noting they are "
    "not pinned.")
blocked_response = (
    "Outcome kept. Author step 1.4 reads \"Data from elsewhere may be used only when the claims file says the paper relies on "
    "it, it is public, and it is pinned: a DOI, or a repository at a commit\"; cell embeddings-available now prints it, and the "
    "notes quote it. The notes now give the timing as the executed run prints it (16.9 ms per frame, about 3.2 h for the "
    "session, about 108 h for the 34; the rate differs from run to run, 26.6 ms in the run the verifier read), and cell "
    "embeddings-available now prints the shapes of session_latents.pkl over all 106 sessions (1,696 arrays of 120 by 112), "
    "which the notes cite.")
results = []
for o in d['outcomes']:
    c = o['claim']
    if c == 'link-authors-deposit':
        r = dict(claim=c, agrees=True, outcome='reproduced',
                 reason="Cell 13 shows 16 of 16 areas found and 162 of 623 names matched. Cell 14 shows 106 of 106 sessions "
                        "matched, 106 distinct files, and every one of the 101 days with as many files as named sessions. No "
                        "assumption is involved.",
                 response="Outcome kept; nothing was asked.")
    elif c == 'data-scale':
        r = dict(claim=c, agrees=True, outcome='reproduced',
                 reason="I agree, with reservations. The assumption is stated: unit_quality good over the paper's 106 sessions "
                        "gives 90,324 units and 13 major divisions (cell 20). It is plausible, but the support is thin: the "
                        "authors' export carries the unit_quality label (cell 18), but that export also holds the 145 multi "
                        "units, so it does not show that the paper counted only good units. Under classification good over "
                        "the same sessions the count is 42,259, and the claim fails. The deviation says the claims file does "
                        "not name which sessions are meant; it does, sessions of the dataset with video. Read literally on the "
                        "newest version, that is reading (iii), which gives 11 divisions and fails. Taking the paper's 106 "
                        "sessions (all filmed at the time) is a defensible reading, but the record should call it a "
                        "reinterpretation, not a gap in the claims file. measured records the 16 nested area groups; the "
                        "notes say the 13 major divisions are the count to read, so it should record 13.",
                 response="Outcome kept. measured now records 13 major divisions. The deviation on the sessions now calls the "
                          "paper's 106 sessions a reinterpretation of the criterion's sessions of the dataset with video, says "
                          "that the literal reading (71 sessions, 11 divisions) fails, and the reading is asked of a reader in "
                          "questions/wang-2025.yaml. The unit-label assumption now says that the export also holds the 145 multi "
                          "units and so does not show that only good units were counted; cell finding-annotation-classified-only "
                          "now prints the export's variables, which have no classification field. No further passage of the "
                          "paper bears on the label (the Methods refer to the MAP white paper), so the assumption is kept as "
                          "the best-supported one.")
    elif c == 'fig6e-marker-clustering':
        r = dict(claim=c, agrees=True, outcome='partially_reproduced',
                 reason="I agree with the label; the assumptions are stated but only partly reasonable. Trial set D is "
                        "reasonable (cell 15). Marker reading (c), y of each marker, is plausible, but its sources describe "
                        "the activity prediction, not the choice decoder; session AUC (f), the mean of fold AUCs, is plausible "
                        "but borrowed from the per-neuron choice AUC, a different analysis. Neither (c) nor (f) is among the "
                        "readings the claims file names, which are fig6a's (a) five-frame window and (b) single frame applied "
                        "to the marker positions. Under those readings, with set D, the claim's seed and the pooled AUC, CH is "
                        "13.68 (cell 25), inside the tolerance with p = 0 and both kinds of mice: that run meets the whole "
                        "criterion; under the per-fold AUC it is 7.80. The outcome therefore depends on choices made outside "
                        "the claims file and on the seed; the record should say plainly that one claims-file reading "
                        "reproduces the claim. Given that, partially reproduced (clustering and both kinds of mice robust, "
                        "score not) is a fair summary. The 100 ms time bins are still a deviation; with a seed spread of up "
                        "to 6.7, the coarser bins may add to the variance.",
                 response="Outcome kept. The marker features now follow the claims file: its readings (a) and (b), x and y, "
                          "decide the outcome, and y alone (c) is shown as a variant outside them. Reading (b) was not run on "
                          "set D before and now is, under all five seeds. With the adopted trial set D and the mean of the "
                          "fold AUCs (f), the assumption kept for the session AUC, (a) gives 7.80 and (b) 9.04 under the "
                          "claim's seed, below the tolerance under all five seeds, so the outcome is partially reproduced under "
                          "every seed and seed_sensitive is no longer set. The notes, the conclusion, the summary and the "
                          "README now say plainly that with the pooled AUC the claims file's reading (a) meets the whole "
                          "criterion (13.68, inside under 4 of 5 seeds), and (b) under 4 of 5 seeds, so the outcome rests on "
                          "the session AUC; the deviation for (f) quotes both of the Methods' passages and says they describe "
                          "the neuron AUCs. A variant decoding every 10th frame (33 ms) was added: 7.34 (a) and 8.52 (b) with "
                          "(f), 11.90 and 10.35 with the pooled AUC, so the bin spacing does not change the outcome. For run "
                          "time the variants S-a and D-c are now run under the claim's seed only. No change of outcome is "
                          "proposed.")
    elif c == 'fig6-marker-vs-embedding-decoding':
        r = dict(claim=c, agrees=True, outcome='blocked', reason=blocked_reason + (
                        " Cell 27 computes the marker half with decoder (a) and the pooled AUC, not the reading adopted for "
                        "fig6e, and its second half window runs from 0.75 to 1.35 s, past the code's 1.2 s trim (not bearing "
                        "on a conclusion)."),
                 response=blocked_response + (
                        " Cell marker-response-auc now gives the second half as 0.75 to 1.15 s, inside the code's trimmed "
                        "epoch (0.766 for the better marker, 0.727 for the jaw), and both session AUCs (0.772 pooled, 0.778 "
                        "mean of the folds). Decoder (a) is one of the two readings that now decide fig6e."))
    else:
        r = dict(claim=c, agrees=True, outcome='blocked', reason=blocked_reason, response=blocked_response)
    results.append(r)
assert len(results) == 30
d['verifications'].append(dict(
    date='2026-12-13', kind='agent',
    by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
    reviewed=("The second executed notebook in full, with its conclusions and summary, the helper module, the claims file and "
              "the attempt record, with the paper's full text. Its report is transcripts/wang-2025/verifier-2-report.md. No "
              "finding is rated critical, so none was reviewed as one; the verifier would rate none critical and agreed with "
              "the rating of finding 4, noting that its cell shows only the empty descriptions (the statement now names cell "
              "authors-trials for the rest)."),
    results=results))
open(P, 'w').write(yaml.dump(d, sort_keys=False, width=120, allow_unicode=True))
print('ok')
EOF
cd  && python3 $TMPDIR/edit_ver.py && date -u
```

```
ok
Sun Dec 13 17:18:04 UTC 2026
```

**Agent calls Write**

```json
{
 "file_path": "questions/wang-2025.yaml",
 "content": "questions:\n- claim: data-scale\n  asked: 2026-12-13\n  question: The criterion counts units \"over the sessions of the dataset with video\". Read literally, these are the\n    sessions whose video the dataset holds, which are none in the version the paper cites (0.230822.0128) and 71 sessions\n    in the newest version (0.231012.2129), 34 of them among the paper's 106. The paper's count is of recordings made\n    \"simultaneously with high-speed video\", which every session of the paper was. Does the criterion mean the sessions\n    recorded with video (the paper's 106 sessions, or all 174 sessions of the dataset, each of which has the side-camera\n    tracking made from its video), or only the sessions whose video is deposited?\n  passage: Introduction, paragraph 4, \"we analyzed recordings of more than 50,000 neurons, recorded in more than a dozen\n    cortical and subcortical structures, simultaneously with high-speed video of orofacial movements\"; Data availability,\n    which cites version 0.230822.0128 of the dataset as holding the data.\n  why: Over the 71 sessions with video in the newest version the annotated units fall in 11 Allen major divisions, and the\n    claim fails on its \"more than 12\" structures; over the paper's 106 sessions or all 174 sessions they fall in 13, and\n    the claim holds with the unit_quality label (90,324 units over the 106). In the cited version no session has video, so\n    the literal reading leaves nothing to count. The attempt (wang-2025-02) takes the paper's 106 sessions, as a\n    reinterpretation that the verifier called defensible.\n"
}
```

```
File created successfully at: questions/wang-2025.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  python3 -c "
import yaml;d=yaml.safe_load(open('questions/wang-2025.yaml'));print(len(d['questions']))
import re
for f in ['questions/wang-2025.yaml','attempts/wang-2025-02.yaml','entries/wang-2025/README.md','entries/wang-2025/map_video.py','entries/wang-2025/reproduce_wang_2025.ipynb']:
    s=open(f).read(); print(f, '—' in s, len(re.findall(r'\brather\b', s)))
"; grep -n ": " questions/wang-2025.yaml | grep -v "^[0-9]*:\s*-\? \?[a-z_]*: " | head; python tools/entry.py check entries/wang-2025 2>&1 | tail -5
```

```
1
questions/wang-2025.yaml False 0
attempts/wang-2025-02.yaml False 0
entries/wang-2025/README.md False 0
entries/wang-2025/map_video.py False 0
entries/wang-2025/reproduce_wang_2025.ipynb False 0
0 error(s)
```

**Agent calls Bash**

```bash
cd  ls tools; grep -n "attempts/" tools/entry.py | head -5
```

```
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
build_sparc_targets.py
build_targets.py
build_zenodo_targets.py
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def check\|attempt" tools/entry.py | head -30
```

```
13:`check` validates entry.yaml, and the claims and attempt files that mention
89:    """The identifier of the one dataset a claims file or attempt record is about, in its archive: None for a
90:    paper's own claims file (claims/<paper>.yaml) and for an attempt on several datasets."""
98:    """The identifiers of every dataset an attempt record used."""
113:def lookup(index: dict, attempt: dict):
114:    """The claims an attempt was tested on: the per-dataset file of its one dataset if there is one, else the
116:    one = dataset_id(attempt)
117:    if one is not None and (attempt.get("paper"), one) in index:
118:        return index[(attempt.get("paper"), one)]
119:    return index.get((attempt.get("paper"), None))
126:# Every entry's check reads every claims file and attempt record, so each text is parsed and validated once
182:def check(entry_dir: Path) -> Report:
254:    # Claims and attempts that go with this entry.
270:    mine = [p for p in sorted((ROOT / "attempts").glob("*.yaml"))
272:    for path in sorted((ROOT / "attempts").glob("*.yaml")):
273:        attempt = load(report, path)
274:        if not isinstance(attempt, dict) or attempt.get("entry") != entry["name"]:
276:        validate(report, path, "attempt")
278:        # The entry streams the versions of its latest attempt; earlier attempts keep the versions they used.
279:        for used in attempt.get("datasets") or ([attempt["dataset"]] if attempt.get("dataset") else []):
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  timeout 300 python tools/entry.py run entries/wang-2025 2>&1 | tail -3; diff $TMPDIR/record.bak attempts/wang-2025-02.yaml | head -60
```

```
pass  reproduce_wang_2025.ipynb  (2493 s, reused)
reused the executed copies of 2026-12-13 17:16 UTC: nothing the run reads has changed since (hash 425e69854996). Nothing was executed and no environment was built; --fresh runs it again.
30,31c30,31
<     the NWB file), and session_latents.pkl (opened only to show what it holds). Labels, session names and trial selections
<     only; no measurement is taken from them.
---
>     the NWB file), and session_latents.pkl and auc_delay_data_new.pickle (opened only to show what they hold). Labels, session
>     names and trial selections only; no measurement is taken from them.
66,76c66,79
<   - 16
<   notes: 'Over the paper''s 106 sessions, 90,324 units have unit_quality good (52,649 above 2 Hz) and the annotated units
<     fall in 13 Allen major divisions with ALM apart from isocortex (16 groups of the paper''s area grouping with ALM, but
<     these nest: Thalamus holds MD, VM and VAL, and Midbrain holds SC, MRN, SNr and PPN, so the major divisions are the count
<     to read). The readings differ. With classification good, the only units with an annotation in the files, the 106 sessions
<     hold 42,259 units (28,606 above 2 Hz), below 50,000; all 174 sessions hold 69,453 (46,658) with classification good and
<     154,948 (88,647) with unit_quality good; the 71 sessions with video in the newest version hold 58,341 (34,049) and 25,631
<     (17,931). Every reading gives more than 12 major divisions (13), except the 71 sessions with video (11). The count does
<     not rest on a few units: with classification good over the 106 sessions the smallest divisions hold 160 (Pons), 458 (Pallidum)
<     and 492 (Olfactory areas) units, and ALM, the largest, 12,683. The video itself is not in the pinned version; the 106
<     sessions are those of the paper''s deposit, and every session has the side-camera tracking made from its video.'
[... 42 more lines not kept]
```

**Agent**

No outcome changed and none is proposed. The three tested claims stay as verified: link-authors-deposit and data-scale reproduced, fig6e-marker-clustering partially reproduced. The other 27 claims stay blocked as data_missing. `python tools/entry.py all entries/wang-2025` passed (41.4 min in the notebook, 0 check errors), and every conclusion and the record now match the new outputs.

**fig6e (Fig. 6e marker clustering)**
- **Marker features now follow the claims file.** Its two readings, (a) the five-frame window and (b) the single frame, both using x and y, now decide the outcome. Using y alone (c) is now only a variant, because the verifier noted it is not one of the claims file's readings. Reading (b) on the authors' trial set had never been run; it now runs under all five seeds.
- **The outcome under the choices kept.** The choices kept are the authors' trial set and the session AUC as the mean of the fold AUCs (the Methods define the paper's other two decoding AUCs that way, cited in the record). Under them, (a) gives a score of 7.80 and (b) 9.04, against 12.57 ± 1.257. p < 0.001 and both kinds of mice hold. No seed puts either reading inside the tolerance, so the outcome is the same under every seed and I removed `seed_sensitive`.
- **The record now says plainly that one claims-file reading reproduces the claim.** With the pooled out-of-fold AUC, reading (a) gives 13.68 under the claim's seed and is inside the tolerance under 4 of 5 seeds. So the outcome rests on which session AUC is used. 8 of the 28 runs meet the whole criterion.
- **Finer time bins (the verifier's point 9).** I added a variant at 33 ms spacing. It gives 7.34 for (a) and 8.52 for (b) with the fold-mean AUC, so the bin spacing does not change the outcome.
- **Fewer seeds on side variants.** To keep the run under 60 minutes, the side variants (the stated trial exclusions, and y alone) now run under the claim's seed only.

**data-scale**
- `measured` now records 13 major divisions, not 16.
- The session deviation now calls the paper's 106 sessions a reinterpretation of "sessions of the dataset with video". It also says that the literal reading (the 71 sessions with video, 11 divisions) fails.
- I added a question for a reader in the new file `questions/wang-2025.yaml`. I did not change the claim.
- The unit-label assumption now says that the authors' export also holds the 145 "multi" units, so it does not show that only "good" units were counted. The notebook now prints the export's variables; there is no `classification` field among them.

**Text corrections**
- Cell 0's statement that `auc_delay_data_new.pickle` is opened is now true: a cell opens it and prints what it holds (34,196 neurons, 87 sessions).
- The `session_latents.pkl` shapes are now printed for all 106 sessions.
- The blocked notes now give the timing from this run: 16.9 ms per frame, about 3.2 h for one session, about 108 h for 34. This rate changes from run to run.
- The blocked notes and the notebook now quote the protocol rule (author step 1.4) that excludes the unpinned Google Drive folder of embeddings.
- Finding 2 now splits the 71,305 annotated units into 69,453 "good" plus 1,852 with a NaN label. Finding 4 now names the cell that shows the water flags and delays.
- The newest-version check now prints the pinned version's counts for comparison, and the summary only claims the two sessions checked.
- The README runtime and the helper's runtime comment are corrected.
- The marker half of fig6-marker-vs-embedding-decoding now uses a second-half window of 0.75 to 1.15 s, inside the code's 1.2 s trim, and reports both kinds of AUC.

**Round-2 verification:** recorded for all 30 claims, with the verifier's reasons and my responses. No finding is rated critical, so there was nothing under the round's findings.

**Not done**
- The README says "about 45 minutes"; the run took 41.4. I left it, since changing it would have forced another full run.
- I briefly tried to use `auc_delay_data_new.pickle` to check which units the paper counted. Its unit IDs do not map cleanly to the NWB units, so I dropped it and no number from it is in the record.

Nothing was committed.

## End of run

61 turns, 140 minutes, $4.84 at API prices, result: success.
