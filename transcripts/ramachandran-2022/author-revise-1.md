# ramachandran-2022 · author-revise-1 · run 48466632138

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/ramachandran-2022 transcripts/ramachandran-2022 questions | head -50; wc -l docs/protocol.md
```

```
Thu Dec 10 03:54:57 UTC 2026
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
[... 62 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "transcripts/ramachandran-2022/verifier-1-report.md"
}
```

```
1	**A. Outcomes** (23 claims in the claims file)
2	
3	| claim id | outcome | reason |
4	|---|---|---|
5	| fig3a-psth-shape | not_reproduced | At 5, 10 and 20 ms bins the baseline-subtracted average never drops to or below baseline within 0.5 s (cell 21: at 10 ms the minimum is 0.005 after a 0.15 peak, then about 0.01 to 0.024 up to 0.5 s). So there is no quiet period and no return to baseline as the criterion defines them. 39.5% of units have the shape at 10 ms. |
6	| fig3b-ultrasound-increase-vs-sham | reproduced | Main analysis (cell 25): all five SRF means are above 0 and above sham (−0.092), with corrected p < 0.05 under both B1 and B2. Only 100 Hz has p < 1e-13. |
7	| fig3b-sham-no-increase | reproduced | Sham mean is −0.092 and median −0.058. Outliers with a decrease come from 3 sessions under O1 and 4 under O2 (cell 27). F1 flags 54% of sham units as changed, F2 flags 1.8%. |
8	| fig3b-10hz-highest | not_reproduced | 10 Hz has the highest mean (0.299), but 10 vs 75 Hz has p = 0.47 uncorrected. 10 vs 125 Hz has corrected p = 0.52 (B1) and 0.049 (B2) (cell 29). Neither branch of the criterion holds. |
9	| fig3b-75hz-least | not_reproduced | The lowest SRF mean is 50 Hz (0.032), not 75 Hz (0.178). 75 Hz differs from 50 Hz and not from 10 Hz (cell 31). In the all-sessions variant 75 Hz is not lowest either (cell 19). |
10	| fig3b-control | blocked (data_missing) | No session is labelled control (cell 10). Archive metadata gives `variableMeasured` = Units for all 118 assets and no control label. |
11	| control-vs-sham-firing | blocked (data_missing) | Same reason. |
12	| fig3c-increase-duration | reproduced | Median duration over sessions with an elevated first bin is 10 min (E1, 22 sessions) or 20 min (E2, 29). Both fall within 9 to 22 min, and 10 (E1) or 15 (E2) sessions stay elevated to the end (cell 33). Under E2, sham also has an elevated first bin in 9/22 sessions (median 25 min), so E2 is not specific. |
13	| fig4a-correlation-vs-sham | not_reproduced | In 
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep ramach; cat attempts/ramachandran-2022-02.yaml; cat entries/ramachandran-2022/entry.yaml; ls executed/ramachandran-2022/ transcripts/ramachandran-2022/; cat questions/ramachandran-2022.yaml 2>/dev/null
```

```
Exit code 1
ramachandran-2022-02.yaml
ramachandran-2025-01.yaml
schema_version: 3
id: ramachandran-2022-02
datasets:
- archive: dandi
  id: '000173'
  version: 0.220927.0404
  doi: 10.48324/dandi.000173/0.220927.0404
  relation: primary
paper: doi:10.1088/1741-2552/ac889f
date: '2026-12-10'
entry: ramachandran-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
cd attempts; wc -l ramachandran-2022-02.yaml; grep -n "claim:\|outcome:\|assumed\|seed_sens" ramachandran-2022-02.yaml | head -80; sed -n '/^findings:/,$p' ramachandran-2022-02.yaml | tail -40; cd ..; ls executed/ramachandran-2022/ transcripts/ramachandran-2022/ questions/ | grep -i rama
```

```
440 ramachandran-2022-02.yaml
24:- claim: fig3a-psth-shape
25:  outcome: not_reproduced
27:  output: claim:fig3a-psth-shape
35:    recovered from the spikes, as the dataset holds none of them (assumed; see the notebook's layout section and
41:  assumed: true
42:- claim: fig3b-ultrasound-increase-vs-sham
43:  outcome: reproduced
45:  output: claim:fig3b-ultrasound-increase-vs-sham
53:    recovered from the spikes, as the dataset holds none of them (assumed; see the notebook's layout section and
58:    the first file in path order (assumed; pooling every copy is shown as a variant).
65:  assumed: true
66:- claim: fig3b-sham-no-increase
67:  outcome: reproduced
69:  output: claim:fig3b-sham-no-increase
76:    recovered from the spikes, as the dataset holds none of them (assumed; see the notebook's layout section and
81:    the first file in path order (assumed; pooling every copy is shown as a variant).
85:  assumed: true
86:- claim: fig3b-10hz-highest
87:  outcome: not_reproduced
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; wc -l tfus.py README.md; python -c "
import json
nb=json.load(open('reproduce_ramachandran_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(i,c['cell_type'],c.get('metadata',{}).get('tags'),len(src.splitlines()),'|',src.splitlines()[0][:100] if src else '')
"; ls -la ../../executed/ramachandran-2022/
```

```
482 tfus.py
   12 README.md
  494 total
0 markdown None 37 | # Reproducing Ramachandran, Niu, Yu & He (2022) from dandiset 000173
1 code None 17 | import collections, time, resource, warnings
2 code ['version-compare'] 10 | # The two published versions list the same assets (paths and sizes).
3 markdown None 3 | ## Data check
4 code ['sanity'] 21 | f0 = files[0]
5 markdown None 3 | ### Findings about the files
6 code ['finding-duplicate-assets'] 7 | # Every recording is deposited two or three times under different asset paths, with identical spike 
7 code ['finding-no-timing-or-depth'] 5 | # The files hold no stimulus times, no ultrasound times, no electrode table and no trial or epoch ta
8 code ['finding-sham-shared'] 8 | # The same sham recording is in every file of an animal, sorted separately: spikes fall on exactly t
9 code ['finding-path-dates'] 8 | # The asset paths carry a session date that is not the file's session_start_time: one of the two cop
10 code ['finding-condition-counts'] 5 | # The dataset's condition counts differ from the paper's, and it holds no control session.
11 markdown None 9 | ## Session layout and stimulus times
12 code None 25 | by_subject = collections.defaultdict(list)
13 markdown None 3 | ### Clock check
14 code None 33 | def phase_counts(t, t0, t1, phase, w=0.05):
15 markdown None 5 | ### Per-session measures
16 code None 45 | t1 = time.time()
[... 65 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/ramachandran-2022/tfus.py"
}
```

```
1	"""Loading and measures for Ramachandran, Niu, Yu & He (2022) on dandiset 000173.
2	
3	The dandiset holds, per NWB file, only a units table of spike times. It has no stimulus
4	times, no ultrasound times, no electrode positions and no condition labels other than the
5	file's identifier ("BH249_100sham"). This module recovers what the analysis needs from the
6	spike times themselves, and says so at each step:
7	
8	- Copies. Each recording is deposited two or three times under different asset paths
9	  (identical spike times). `distinct_recordings` keeps one asset per recording.
10	- Session layout. Each file holds the file's own ultrasound session followed by the
11	  animal's sham session, which is also held, sorted separately, in the animal's other
12	  files (`shared_region`). Within a session the 30 min before and the 60 min after
13	  ultrasound were recorded as separate blocks and joined, so the peripheral stimulus
14	  train (one pulse every 5 s, Methods, Setup and Experimental Design) changes phase where
15	  they join (`phase_change_points`). That join is taken as the end of ultrasound.
16	- Stimulus times. The EMG artifact times the paper used (Methods, Setup and Experimental
17	  Design: "the artifact from the electrical stimulus onset was recorded and detected") are
18	  not in the dandiset. Within each block the stimulus is taken as strictly periodic, as the
19	  paper reports ("observed exactly 5 seconds apart"), and its phase is set at the onset of
20	  the population response (`stimulus_times`). This is an assumption; a shift of the
[... 463 more lines not kept]
```

**Agent**

Now the notebook source.

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; python -c "
import json
nb=json.load(open('reproduce_ramachandran_2022.ipynb'))
for i,c in enumerate(nb['cells'][:20]):
    print('=====',i,c.get('metadata',{}).get('tags'))
    print(''.join(c['source']))
"
```

```
===== 0 None
# Reproducing Ramachandran, Niu, Yu & He (2022) from dandiset 000173

**Paper.** S. Ramachandran, X. Niu, K. Yu, B. He, "Transcranial ultrasound neuromodulation induces neuronal correlation change in the rat somatosensory cortex", *Journal of Neural Engineering* 19 (2022), doi:10.1088/1741-2552/ac889f.

**Text read.** The claims file (`claims/ramachandran-2022.yaml`) was written from the author manuscript served by PubMed Central (PMC9514023): main text, Methods, figure legends; no supplement. The paper links no code.

**Dataset.** DANDI:000173, "Neural Spiking Data in Primary Somatosensory Cortex before and after Transcranial Focused Ultrasound Stimulation in Rats", pinned at version **0.220927.0404** (doi:10.48324/dandi.000173/0.220927.0404). The paper cites no version (its Data availability statement says only that the data will be made public). The archive has two published versions, 0.220820.1811 and 0.220927.0404; their asset lists have the same 118 paths and sizes (checked in the cell `version-compare` below), so the most recent published version is pinned, as docs/protocol.md asks when the paper cites none.

**What the files hold.** Each NWB file holds only a units table of spike times. There are no stimulus times, no ultrasound times, no electrode positions and no condition labels other than the file identifier (`BH249_100sham`). This notebook recovers the session layout and the stimulus times from the spikes (see the helper `tfus.py` and the sections below); every result rests on that recovery, which is stated as an assumption.

| claim | tested here | reason if blocked |
|---|---|---|
| fig3a-psth-shape | yes | |
| fig3b-ultrasound-increase-vs-sham | yes | |
| fig3b-sham-no-increase | yes | |
| fig3b-10hz-highest | yes | |
| fig3b-75hz-least | yes | |
| fig3b-control | no | no control sessions in the dataset (data_missing) |
| control-vs-sham-firing | no | no control sessions (data_missing) |
[... 280 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2022; python -c "
import json
nb=json.load(open('reproduce_ramachandran_2022.ipynb'))
for i,c in enumerate(nb['cells'][20:],20):
    print('=====',i,c.get('metadata',{}).get('tags'))
    print(''.join(c['source']))
"
```

```
<persisted-output>
Output too large (33.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8e2ccff6-ce11-4ddd-a028-aad6c696f5e6/tool-results/bt8uo5ok0.txt

Preview (first 2KB):
===== 20 None
## fig3a-psth-shape

> After peripheral electrical stimulation, S1HL neurons fire a burst, then fall quiet, then fire a second lower but longer wave of activity before returning to baseline.

Criterion: the PSTH of each unit over the before window of all sessions, averaged over units, baseline from the 0.5 s before; bins of 5, 10 and 20 ms. Operationalised here: the run of bins above baseline that holds the largest bin is the first peak; at least one bin at or below baseline follows it; the positive run after it with the largest sum is the second wave, and must have a lower peak and more bins than the first, and be followed by a bin at or below baseline within 0.5 s.
===== 21 ['claim:fig3a-psth-shape']
def runs(pos):
    out, i = [], 0
    while i < len(pos):
        if pos[i]:
            j = i
            while j + 1 < len(pos) and pos[j + 1]:
                j += 1
            out.append((i, j)); i = j + 1
        else:
[... 25 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/8e2ccff6-ce11-4ddd-a028-aad6c696f5e6/tool-results/bt8uo5ok0.txt"
}
```

```
1	===== 20 None
2	## fig3a-psth-shape
3	
4	> After peripheral electrical stimulation, S1HL neurons fire a burst, then fall quiet, then fire a second lower but longer wave of activity before returning to baseline.
5	
6	Criterion: the PSTH of each unit over the before window of all sessions, averaged over units, baseline from the 0.5 s before; bins of 5, 10 and 20 ms. Operationalised here: the run of bins above baseline that holds the largest bin is the first peak; at least one bin at or below baseline follows it; the positive run after it with the largest sum is the second wave, and must have a lower peak and more bins than the first, and be followed by a bin at or below baseline within 0.5 s.
7	===== 21 ['claim:fig3a-psth-shape']
8	def runs(pos):
9	    out, i = [], 0
10	    while i < len(pos):
11	        if pos[i]:
12	            j = i
13	            while j + 1 < len(pos) and pos[j + 1]:
14	                j += 1
15	            out.append((i, j)); i = j + 1
16	        else:
17	            i += 1
18	    return out
19	def shape(h, bw):
20	    n = int(round(0.5 / bw))
[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat executed/ramachandran-2022/result.json executed/ramachandran-2022/.clean-run.json; python -c "
import json
nb=json.load(open('executed/ramachandran-2022/reproduce_ramachandran_2022.ipynb'))
for i in [1,12,14,16,17,73]:
    c=nb['cells'][i]
    print('=====',i)
    for o in c.get('outputs',[]):
        print(''.join(o.get('text',''))[:9000])
"
```

```
{
 "entry": "ramachandran-2022",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_ramachandran_2022.ipynb",
   "ok": true,
   "seconds": 125,
   "error": null
  }
 ]
}
{
 "entry": "ramachandran-2022",
 "hash": "52c8e3109fe5353cc99e5233793e64925208d13d3b6d8e808aef9b72a8c5220c",
 "finished": 1796873381,
 "results": [
  {
   "notebook": "reproduce_ramachandran_2022.ipynb",
   "ok": true,
[... 174 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls schemas; grep -n "verifications" -A60 schemas/attempt*.json | head -150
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
cd  sed -n 460,520p schemas/attempt.schema.json; grep -l "verifications:" attempts/*.yaml | head -3; f=$(grep -l "round: 1" attempts/*.yaml | head -1); echo $f; grep -n "^verifications" -A30 $f | head -50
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
cd  grep -n "^verifications" -A25 attempts/allen-2026-01.yaml | head -40; grep -n "fig4fh\|fig3a-psth\|fig3c-inc\|fig4a-correlation-vs-sham\|fig4ce" claims/ramachandran-2022.yaml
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
619-      vs chronic p = 0.030, the acute-OA pairs 0.64 and 0.17. The deposit has 26 squid, while the paper's ANOVA
620-      has df 26 (29 squid), so F differs (3.80 vs 4.47).
621-    response: No change.
622-  - claim: fig1c-ammonia-excretion
623-    agrees: true
624-    outcome: reproduced
625-    reason: F(2,18) = 6.382 and p = 0.008038 match exactly. Tukey p 0.52, 0.009, 0.038. Reductions 51.8% and
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/ramachandran-2022.yaml"
}
```

```
1	# Claims for Ramachandran, Niu, Yu & He (2022) on dandiset 000173.
2	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
3	# protocol as stated in docs/protocol.md.
4	# Source: the author manuscript as served by PubMed Central (PMC9514023), full text flattened from
5	# JATS: Abstract, Introduction, Methods, Results, Discussion, Conclusions and figure legends. No
6	# PDF was supplied, so the figures themselves (the neuron and pair counts printed under each
7	# violin in Figures 3B, 4A and 5B to 5D, the layer depths of Figure 1B, the bars of Figure 4B)
8	# were not read. The paper cites no supplement. It links no analysis code ("custom code in
9	# MATLAB (R2019a)", Methods, Electrophysiological Preprocessing and Analysis), so no code was read.
10	# Its Data availability statement says only that the data will be made public; the dandiset
11	# description names this paper.
12	#
13	# Data the paper used, as it reports them (Methods, Setup and Experimental Design). Thirty adult
14	# male Wistar rats under isoflurane (2% during recording). A 32-channel single-shank
15	# three-column probe (A1x32-Poly3-10mm-50-177) in S1HL, inserted at 30 degrees. Peripheral
16	# electrical stimulation (TENS, 65 us pulses, 5 to 11 mA) of the right hind limb once every 5 s;
17	# stimulus onsets taken from the artifact on needle EMG electrodes. Each session is 30 min of
18	# peripheral stimulation (about 360 trials), 5 min of ultrasound, then 60 min of peripheral
19	# stimulation (about 720 trials). Ultrasound f0 0.5 MHz, PRF 3 kHz, tone burst 200 us, total duty
20	# cycle 36%, 114 kPa peak-to-peak through the skull, delivered at an SRF of 10, 50, 75, 100 or
[... 414 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls executed/ramachandran-2022/.venv/bin | head; sed -n 1,80p tools/entry.py | head -80; grep -n "def cmd_\|argparse\|add_parser" tools/entry.py | head -30
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
activate.ps1
activate.xsh
activate_this.py
deactivate.bat
debugpy
"""Lock, check and run one entry. This is the whole local workflow for a deposit.

    python tools/entry.py lock  entries/<name>   # pin the environment
    python tools/entry.py check entries/<name>   # validate metadata and conventions
    python tools/entry.py check entries/*/       # the same for every entry, in one process
    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
    python tools/entry.py all   entries/<name>   # check, then run
    python tools/entry.py handover entries/<name> # the verifier's package, from the executed copies

`lock` compiles the entry's requirements.in (direct dependencies only) into
[... 73 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/ramachandran-2022/tfus.py",
 "old_string": "    # STTC before and after, and in 5- and 10-min bins\n    out[\"sttc_before\"] = sttc_matrix(units, off - BIN10, off)\n    out[\"sttc_after\"] = sttc_matrix(units, off, off + BIN10)",
 "new_string": "    # STTC before and after, and in 5- and 10-min bins; the 10-min windows are clipped to the\n    # session's two blocks, so a short block gives a shorter window, never one from another block\n    out[\"sttc_before\"] = sttc_matrix(units, max(off - BIN10, lo), off)\n    out[\"sttc_after\"] = sttc_matrix(units, off, min(off + BIN10, hi))"
}
```

```
The file entries/ramachandran-2022/tfus.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dev; cat > $TMPDIR/dev/base.py <<'EOF'
import json, pickle, sys, os
os.chdir("entries/ramachandran-2022")
sys.path.insert(0, ".")
nb = json.load(open("reproduce_ramachandran_2022.ipynb"))
ns = {}
import matplotlib; matplotlib.use("Agg")
for i in [1, 12, 14, 16, 17]:
    src = "".join(nb["cells"][i]["source"])
    exec(compile(src, f"cell{i}", "exec"), ns)
keep = {k: ns[k] for k in ["recs", "files", "copies", "layouts", "lay_df", "chk", "sessions_all", "units_df", "pairs_df"]}
pickle.dump(keep, open(os.environ["TMPDIR"] + "/dev/state.pkl", "wb"))
EOF
cd entries/ramachandran-2022 && time ../../executed/ramachandran-2022/.venv/bin/python $TMPDIR/dev/base.py 2>&1 | tail -5
```

```
ultrasound sessions kept by SRF: Counter({'100': 12, '50': 8, '10': 8, '125': 7, '75': 6}) | of the files' labels: Counter({'100': 16, '50': 13, '125': 10, '10': 10, '75': 10})
units: 1200 | units with no elicited value: 0
pairs: 14966 | pairs with an undefined STTC (a unit silent in a window): 144
elicited spikes before: range -0.692 to 20.567 | change: range -3.008 to 5.575
STTC before: range -0.478 to 0.977 | change: range -0.909 to 0.833

real	3m16.044s
user	1m24.467s
sys	0m3.468s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/exp1.py <<'EOF'
import pickle, os, sys, collections
import numpy as np, pandas as pd
sys.path.insert(0, "."); import tfus
from scipy import stats
S = pickle.load(open(os.environ["TMPDIR"] + "/dev/state.pkl", "rb")); globals().update(S)
pd.set_option("display.width", 250)
sessions = [s for s in sessions_all if s["full"]]
def pick(sess):
    us = [s for s in sess if s["kind"] == "us"]
    sh_main, seen = [], set()
    for s in sorted([s for s in sess if s["kind"] == "sham"], key=lambda s: s["file"]):
        if s["subject"] not in seen: sh_main.append(s); seen.add(s["subject"])
    return us, sh_main
us_s, sham_main = pick(sessions)
main = us_s + sham_main
ck = chk.set_index(["identifier", "kind"])
def g(s, rule):
    r = ck.loc[(s["identifier"], s["kind"])]
    ph = r.pre_at_pre > r.pre_at_post and r.post_at_post > r.post_at_pre
    return ph and r.resp > (1.5 if rule == "G2" else 1.0) * r.shifted
for rule in ("G1", "G2"):
    bad = [(s["identifier"], s["kind"], s["condition"]) for s in main if not g(s, rule)]
    print(rule, len(bad), bad)
COND = ["10", "50", "75", "100", "125", "sham"]; SRF = COND[:5]
for rule in (None, "G1", "G2"):
    # selection that re-picks sham after gating
    sess = [s for s in sessions if rule is None or g(s, rule)]
    u, sh = pick(sess)
    ids = {s["sid"] for s in u + sh}
    U = units_df[units_df.sid.isin(ids)]; P = pairs_df[pairs_df.sid.isin(ids)]
    print("\n==", rule, collections.Counter(s["condition"] for s in u + sh))
    gF = {c: U.loc[U.condition == c, "change"].to_numpy() for c in COND}
    gC = {c: P.loc[P.condition == c, "change"].dropna().to_numpy() for c in COND}
    print("firing means", {c: round(v.mean(), 3) for c, v in gF.items()})
    print("corr means", {c: round(v.mean(), 4) for c, v in gC.items()})
    def pr(gg, a, b): return stats.mannwhitneyu(gg[a], gg[b]).pvalue
    print("F: srf vs sham p*21", {c: f"{min(1,21*pr(gF,c,'sham')):.2g}" for c in SRF})
    print("F: 10v125 p", f"{pr(gF,'10','125'):.3g}", "10v75", f"{pr(gF,'10','75'):.3g}")
    print("F: 75 vs", {c: f"{pr(gF,'75',c):.3g}" for c in ["sham","10","50","100","125"]})
    print("C: srf vs sham p", {c: f"{pr(gC,c,'sham'):.3g}" for c in SRF})
    print("C: 100 vs", {c: f"{pr(gC,'100',c):.3g}" for c in ["10","50","75","125","sham"]})
    print("C: 50 vs", {c: f"{pr(gC,'50',c):.3g}" for c in ["sham","75","100","125","10"]})
    print("C: |mean|", {c: round(abs(gC[c].mean()),4) for c in SRF}, "mean|.|", {c: round(np.abs(gC[c]).mean(),4) for c in SRF})
EOF
../../executed/ramachandran-2022/.venv/bin/python $TMPDIR/dev/exp1.py
```

```
G1 4 [('BH243_100sham', 'us', '100'), ('BH272_75sham', 'us', '75'), ('BH301_100sham', 'us', '100'), ('BH270_75sham', 'sham', 'sham')]
G2 19 [('BH243_100sham', 'us', '100'), ('BH247_100sham', 'us', '100'), ('BH249_125sham', 'us', '125'), ('BH249_100sham', 'us', '100'), ('BH249_50sham', 'us', '50'), ('BH250_100sham', 'us', '100'), ('BH250_125sham', 'us', '125'), ('BH250_50sham', 'us', '50'), ('BH256_10sham', 'us', '10'), ('BH272_75sham', 'us', '75'), ('BH275_75sham', 'us', '75'), ('BH280_100sham', 'us', '100'), ('BH297_10sham', 'us', '10'), ('BH301_100sham', 'us', '100'), ('BH249_125sham', 'sham', 'sham'), ('BH250_100sham', 'sham', 'sham'), ('BH269_10sham', 'sham', 'sham'), ('BH270_75sham', 'sham', 'sham'), ('BH277_100sham', 'sham', 'sham')]

== None Counter({'sham': 22, '100': 12, '50': 8, '10': 8, '125': 7, '75': 6})
firing means {'10': np.float64(0.299), '50': np.float64(0.032), '75': np.float64(0.178), '100': np.float64(0.198), '125': np.float64(0.138), 'sham': np.float64(-0.092)}
corr means {'10': np.float64(-0.0131), '50': np.float64(-0.0161), '75': np.float64(0.0065), '100': np.float64(0.0297), '125': np.float64(0.0228), 'sham': np.float64(0.0004)}
F: srf vs sham p*21 {'10': '6.2e-10', '50': '0.0022', '75': '4.4e-10', '100': '8.1e-14', '125': '3.2e-09'}
F: 10v125 p 0.0247 10v75 0.468
F: 75 vs {'sham': '2.1e-11', '10': '0.468', '50': '0.000785', '100': '0.253', '125': '0.129'}
C: srf vs sham p {'10': '0.00205', '50': '5.93e-13', '75': '0.553', '100': '5.63e-40', '125': '2.6e-16'}
C: 100 vs {'10': '1.03e-14', '50': '1.45e-42', '75': '9.11e-16', '125': '0.0416', 'sham': '5.63e-40'}
C: 50 vs {'sham': '5.93e-13', '75': '2.21e-10', '100': '1.45e-42', '125': '4.47e-26', '10': '0.549'}
C: |mean| {'10': np.float64(0.0131), '50': np.float64(0.0161), '75': np.float64(0.0065), '100': np.float64(0.0297), '125': np.float64(0.0228)} mean|.| {'10': np.float64(0.0799), '50': np.float64(0.0691), '75': np.float64(0.0483), '100': np.float64(0.0997), '125': np.float64(0.0827)}

== 
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Thu Dec 10 04:00:24 UTC 2026
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit1.py <<'PYEOF'
import json
p = "reproduce_ramachandran_2022.ipynb"
nb = json.load(open(p))
C = nb["cells"]
def setsrc(i, s):
    C[i]["source"] = s.strip("\n").splitlines(keepends=True)
def rep(i, a, b):
    s = "".join(C[i]["source"]); assert a in s, (i, a[:60]); setsrc(i, s.replace(a, b))

# cell 12: time between the end of ultrasound and the sham start
rep(12, 'print("sham end of ultrasound minus sham start (min):"',
 '''gap = (lay_df.sham_start_min - lay_df.us_end_min)
print("ultrasound session, minutes from the end of ultrasound to the sham start (the paper's protocol gives 60): median", gap.median(),
      "| files with more than 65 min:", lay_df.loc[gap > 65, ["identifier", "us_end_min", "sham_start_min"]].assign(minutes=gap[gap > 65].round(1)).values.tolist())
print("sham end of ultrasound minus sham start (min):"''')

# cell 13/14: lock check G1, G2
rep(13, "there is no second clock to compare with.",
 "there is no second clock to compare with.\n\nA session passes the lock check (G1) when the response after the recovered stimulus is larger than in the window half a period later and, on each side of the join, the response is larger at that side's own phase. Its recovered stimulus times and join are then consistent with a time-locked response; a session that fails is left out of the main analysis, since its elicited spikes would be measured at the wrong times. G2 adds the stricter condition that the response is at least 1.5 times the half-period window (suggested by the verifier); as that window holds the spontaneous firing, G2 also drops locked sessions with a high spontaneous rate. Both are choices of this attempt, and the group claims are shown under each (cell `variant-selection`).")
rep(14, 'chk = pd.DataFrame(chk)\n',
 '''chk = pd.DataFrame(chk)
chk["ratio"] = chk.resp / chk.shifted
chk["G1"] = (chk.resp > chk.shifted) & (chk.pre_at_pre > chk.pre_at_post) & (chk.post_at_post > chk.post_at_pre)
chk["G2"] = chk.G1 & (chk.resp > 1.5 * chk.shifted)
print("lock check G1 passed by", int(chk.G1.sum()), "of", len(chk), "sessions; failed by", chk.loc[~chk.G1, ["identifier", "kind"]].values.tolist())
print("G2 passed by", int(chk.G2.sum()), "of", len(chk))
''')

# cell 15 text
rep(15, "For every session with an end of ultrasound:", "For every session with an end of ultrasound (the main analysis keeps those that pass the lock check G1 and have 120 trials and 10 min on each side):")

# cell 16: selection with the lock gate
rep(16, '''sessions_all = sessions
for i, s in enumerate(sessions_all):
    s["sid"] = i; s["full"] = is_full(s)
sessions = [s for s in sessions_all if s["full"]]''',
'''sessions_all = sessions
lock = {(r.identifier, r.kind): (bool(r.G1), bool(r.G2)) for r in chk.itertuples()}
for i, s in enumerate(sessions_all):
    s["sid"] = i; s["full"] = is_full(s); s["G1"], s["G2"] = lock[(s["identifier"], s["kind"])]
print("sessions with 120 trials and 10 min on each side that fail the lock check G1 (left out):",
      [(s["identifier"], s["kind"]) for s in sessions_all if s["full"] and not s["G1"]])
sessions = [s for s in sessions_all if s["full"] and s["G1"]]''')
rep(16, 'us_v, sham_main_v, _ = pick(sessions_all)', 'us_v, sham_main_v, _ = pick([s for s in sessions_all if s["G1"]])')
rep(16, 'excluded = [(r["identifier"], k) for r in recs for k in ("us", "sham")\n            if not any(s["file"] == r["path"] and s["kind"] == k for s in sessions)]\nprint("all sessions left out (no end of ultrasound found, or short):"',
        'excluded = [(r["identifier"], k) for r in recs for k in ("us", "sham")\n            if not any(s["file"] == r["path"] and s["kind"] == k for s in sessions)]\nprint("all sessions left out (no end of ultrasound found, short, or failing the lock check):"')

# cell 17: selections and NaN SDs
rep(17, 'units_df, pairs_df = pd.DataFrame(urows), pd.DataFrame(prows)\n',
'''units_df, pairs_df = pd.DataFrame(urows), pd.DataFrame(prows)
def selection(full=True, gate="G1"):
    """sids of the ultrasound sessions and of one sham session per rat, under a session selection."""
    u, sh, _ = pick([s for s in sessions_all if (s["full"] or not full) and (gate is None or s[gate])])
    return {s["sid"] for s in u + sh}
''')
rep(17, 'READINGS = [f"{r}_{b}" for r in ("S1", "S2", "S3") for b in ("10", "5")]',
'''READINGS = [f"{r}_{b}" for r in ("S1", "S2", "S3") for b in ("10", "5")]
# A pair's baseline SD needs two baseline bins; a pre-ultrasound block shorter than 20 min holds one 10-min bin
for b, w in (("10", 3), ("5", 6)):
    few = [(s["identifier"], s["kind"], sum(m is not None for m in s["sttc" + b][:w])) for s in main_sessions()
           if sum(m is not None for m in s["sttc" + b][:w]) < 2]
    print(f"main sessions with fewer than two {b}-min baseline bins (no S1 or S2 SD, so no significant pair under S1_{b}, S2_{b}):", few)''')

# cell 18/19: variant over selections
setsrc(18, '''### Variants: session selection

The main analysis keeps sessions that pass the lock check G1 and have the paper's 120 trials and 10 min of recording on each side. The variants are: every session with an end of ultrasound that passes G1 (windows as long as the blocks allow; the STTC windows are clipped to the session's blocks); the full-length sessions without the lock check; and the full-length sessions under the stricter G2. For each, the table gives the numbers each group claim's criterion is judged on, under B1 (x21) and B2 (the claim's own tests).''')
setsrc(19, '''def mw(g, a, b):
    return stats.mannwhitneyu(g[a][np.isfinite(g[a])], g[b][np.isfinite(g[b])]).pvalue
def group_checks(ids):
    Ux, Px = units_df[units_df.sid.isin(ids)], pairs_df[pairs_df.sid.isin(ids)]
    gf = {c: Ux.loc[Ux.condition == c, "change"].to_numpy(float) for c in COND}
    gc = {c: Px.loc[Px.condition == c, "change"].to_numpy(float) for c in COND}
    mf, mc = {c: np.nanmean(v) for c, v in gf.items()}, {c: np.nanmean(v) for c, v in gc.items()}
    rows = []
    for fam_name in ("B1", "B2"):
        F = lambda k: 21 if fam_name == "B1" else k
        r = dict(family=fam_name)
        r["3b_increase_srfs"] = sum(mf[c] > 0 and mf[c] > mf["sham"] and mw(gf, c, "sham") * F(5) < 0.05 for c in SRF)
        r["3b_10hz"] = f"{max(mf, key=mf.get)} top; p125 {min(1, mw(gf, '10', '125') * F(2)):.2g}; p75 {min(1, mw(gf, '10', '75') * F(2)):.2g}"
        lowest = min(SRF, key=lambda c: mf[c])
        sig75 = {c: mw(gf, "75", c) * F(5) < 0.05 for c in ("sham", "10", "50", "100", "125")}
        r["3b_75hz"] = f"lowest {lowest}; differs from " + ",".join(c for c, v in sig75.items() if v)
        r["4a_vs_sham"] = f"{sum(mw(gc, c, 'sham') * F(5) < 0.05 for c in ('50', '75', '100', '125'))} of 4; 10 Hz p {min(1, mw(gc, '10', 'sham') * F(5)):.2g}"
        r["4a_100hz"] = sum(mc["100"] > mc[c] and mw(gc, "100", c) * F(6) < 0.05 for c in ("10", "50", "75", "125", "sham"))
        r["4a_50hz"] = f"{sum(mc['50'] < mc[c] and mw(gc, '50', c) * F(6) < 0.05 for c in ('sham', '75', '100', '125'))} of 4; 10 Hz p {min(1, mw(gc, '50', '10') * F(6)):.2g}"
        r["4a_signs"] = sum(np.sign(mc[c]) == s for c, s in zip(SRF, (-1, -1, 1, 1, 1)))
        r["75_least"] = f"firing {lowest}; corr (a) {min(SRF, key=lambda c: abs(mc[c]))}, (b) {min(SRF, key=lambda c: np.nanmean(np.abs(gc[c])))}"
        rows.append(r)
    return rows, mf
SELECTIONS = {"main (full, G1)": selection(), "all lengths, G1": selection(full=False), "full, no lock check": selection(gate=None),
              "full, G2": selection(gate="G2")}
out = []
for name, ids in SELECTIONS.items():
    rows, mf = group_checks(ids)
    n = collections.Counter(s["condition"] for s in sessions_all if s["sid"] in ids)
    print(f"{name}: sessions {dict((c, n[c]) for c in COND)}; firing means", {c: round(v, 3) for c, v in mf.items()})
    out += [dict(selection=name, **r) for r in rows]
print(pd.DataFrame(out).to_string(index=False))''')
C[19]["metadata"]["tags"] = ["variant-selection"]
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
PYEOF
cd entries/ramachandran-2022 && python $TMPDIR/dev/edit1.py && git diff --stat 2>/dev/null; head -c 300 reproduce_ramachandran_2022.ipynb
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "b8ceb072",
   "metadata": {},
   "source": [
    "# Reproducing Ramachandran, Niu, Yu & He (2022) from dandiset 000173\n",
    "\n",
    "**Paper.** S. Ramachandran, X. Niu, K. Yu, B. He, \"Transcranial ultrasound neuromodulation induces neuron
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit2.py <<'PYEOF'
import json
p = "reproduce_ramachandran_2022.ipynb"
nb = json.load(open(p))
C = nb["cells"]
def setsrc(i, s):
    C[i]["source"] = s.strip("\n").splitlines(keepends=True)
def rep(i, a, b):
    s = "".join(C[i]["source"]); assert a in s, (i, a[:60]); setsrc(i, s.replace(a, b))

# fig3a: the trough against the baseline SD, and the shape per session
rep(21, 'by_cond = {}', '''def trough(h, bw):
    """Lowest baseline-subtracted bin after the run above baseline that holds the largest bin, and the SD of the baseline bins."""
    n = int(round(0.5 / bw)); x = h[n:] - h[:n].mean()
    e = int(np.argmax(x))
    while e + 1 < len(x) and x[e + 1] > 0:
        e += 1
    return (x[e + 1:].min() if e + 1 < len(x) else np.nan), h[:n].std(ddof=1)
for bw in (0.005, 0.01, 0.02):
    lo_, sd_ = trough(np.vstack([s["psth_before"][bw] for s in main_sessions()]).mean(0), bw)
    print(f"bin {bw*1000:.0f} ms: lowest bin after the first peak {lo_:.4f} spikes per trial above baseline; baseline SD {sd_:.4f}; {lo_ / sd_:.1f} baseline SDs")
srow = []
for s in main_sessions():
    h = s["psth_before"][0.01].mean(0)
    lo_, sd_ = trough(h, 0.01)
    srow.append(dict(identifier=s["identifier"], kind=s["kind"], condition=s["condition"], units=s["n_units"], shape=shape(h, 0.01)[0],
                     trough=round(lo_, 4), baseline_sd=round(sd_, 4), trough_in_sd=round(lo_ / sd_, 1)))
srow = pd.DataFrame(srow)
print("\\nper session, 10 ms bins: sessions whose average has the shape", int(srow["shape"].sum()), "of", len(srow),
      "| trough at or below baseline in", int((srow.trough <= 0).sum()), "| trough in baseline SDs: median", srow.trough_in_sd.median())
print(srow.to_string(index=False))
by_cond = {}''')

# fig3b: session-level variant
rep(24, 'print(per_session.groupby("condition").mean_change.describe().reindex(COND).round(4))',
'''print(per_session.groupby("condition").mean_change.describe().reindex(COND).round(4))
sm_sham = per_session[per_session.condition == "sham"].mean_change
print("session-level variant (one mean per session), rank-sum of each SRF against sham, uncorrected p:",
      {c: f"{stats.mannwhitneyu(per_session[per_session.condition == c].mean_change, sm_sham).pvalue:.3g}" for c in SRF})''')

# fig3c: stop at the first missing bin; per-session table
setsrc(38, '''def durations(series_list, rule):
    rows = []
    for name, y in series_list:
        pre, post = y[:6], y[6:]
        miss = ~np.isfinite(post)
        post = post[:int(np.argmax(miss))] if miss.any() else post     # the series ends at the first bin outside the block
        if np.isfinite(pre).sum() < 3 or len(post) == 0:
            rows.append(dict(name=name, usable=False)); continue
        thr = np.nanmean(pre) + (np.nanstd(pre, ddof=1) if rule == "E1" else 0)
        up = post > thr
        if not up[0]:
            rows.append(dict(name=name, usable=True, first=False, bins=len(post))); continue
        k = int(np.argmin(up)) if not up.all() else len(up)
        rows.append(dict(name=name, usable=True, first=True, duration=5 * k, to_end=bool(up.all()), bins=len(post)))
    return pd.DataFrame(rows)
series = [(f"{s['identifier']}", np.nanmean(s["el5"], axis=0)) for s in us_s]
block = {s["identifier"]: round((s["post_block"][1] - s["offset"]) / 60, 1) for s in us_s}
per = {}
for rule in ("E1", "E2"):
    d = durations(series, rule)
    per[rule] = d
    f = d[d["first"].fillna(False).astype(bool)] if "first" in d else d.iloc[:0]
    print(f"{rule}: sessions usable {int(d.usable.sum())} of {len(d)}; elevated first bin {len(f)}; "
          f"median duration {f.duration.median()} min; to the end {int(f.to_end.astype(bool).sum())}; "
          f"durations: {sorted(f.duration.tolist())}")
    print("   median over the sessions that end before the last bin:", f[~f.to_end.astype(bool)].duration.median(),
          "| sessions lasting to the end whose post block is shorter than 55 min:", int((f.to_end.astype(bool) & (f.name.map(block) < 55)).sum()))
sham_series = [(s["identifier"], np.nanmean(s["el5"], axis=0)) for s in sham_main]
for rule in ("E1", "E2"):
    f = durations(sham_series, rule); f = f[f["first"].fillna(False).astype(bool)]
    print(f"reference, sham sessions under {rule}: elevated first bin {len(f)} of {len(sham_series)}; median {f.duration.median()}; to the end {int(f.to_end.astype(bool).sum())}")
tab = per["E1"][["name", "first", "duration", "to_end", "bins"]].merge(per["E2"][["name", "first", "duration", "to_end"]], on="name", suffixes=("_E1", "_E2"))
tab.insert(1, "post_block_min", tab.name.map(block))
print("\\nper ultrasound session (bins: post-ultrasound 5-min bins available):")
print(tab.to_string(index=False))''')

# fig4a-correlation-vs-sham: session-level test and leave one session out
rep(43, '''        print(label, fam_name); print(t[["a", "b", "n_a", "n_b", "mean_a", "mean_b", "p", "p_corr", "significant"]].to_string(index=False))''',
'''        print(label, fam_name); print(t[["a", "b", "n_a", "n_b", "mean_a", "mean_b", "p", "p_corr", "significant"]].to_string(index=False))
ident = {s["sid"]: s["identifier"] for s in sessions_all}
sm_sham = ps[ps.condition == "sham"].change
print("\\nsession-level variant (one mean pair change per session), rank-sum against sham, uncorrected p:",
      {c: f"{stats.mannwhitneyu(ps[ps.condition == c].change, sm_sham).pvalue:.3g}" for c in SRF})
loo = []
for sid in sorted(P[P.condition == "10"].sid.unique()):
    g = dict(gC); g["10"] = P[(P.condition == "10") & (P.sid != sid)].change.to_numpy(float)
    p_ = mw(g, "10", "sham")
    loo.append(dict(left_out=ident[sid], pairs_left=int(np.isfinite(g["10"]).sum()), p=p_, B1=min(1, 21 * p_), B2=min(1, 5 * p_)))
loo = pd.DataFrame(loo)
print("10 Hz against sham leaving out one 10 Hz session at a time (pairs pooled):")
print(loo.to_string(index=False))
print("leave-one-out B1 corrected p: range", f"{loo.B1.min():.3g}", "to", f"{loo.B1.max():.3g}", "| at or above 0.05 in", int((loo.B1 >= 0.05).sum()), "of", len(loo))''')

# fig4ce: stop at the first missing bin; per-session cases of the main reading
rep(61, '''    post = post[np.isfinite(post)]''', '''    miss = ~np.isfinite(post)
    post = post[:int(np.argmax(miss))] if miss.any() else post     # the series ends at the first bin outside the block''')
rep(61, '''print("main reading S1_10, 5-min bins, E1:"); print(dur[(dur.reading == "S1_10") & (dur.bins == 5) & (dur.rule == "E1")].to_string(index=False))''',
'''print("main reading S1_10, 5-min bins, E1:"); print(dur[(dur.reading == "S1_10") & (dur.bins == 5) & (dur.rule == "E1")].to_string(index=False))
cases = []
for s in us_s:
    for sign, y in case_series(s, "S1_10", 5):
        d = case_duration(sign, y, 5, "E1")
        cases.append(dict(identifier=s["identifier"], condition=s["condition"], sign=sign,
                          post_block_min=round((s["post_block"][1] - s["offset"]) / 60, 1),
                          last=None if d is None else d["last"], duration=None if d is None else d["duration"]))
cases = pd.DataFrame(cases)
print("\\ncases of reading S1_10, 5-min bins, E1, all ultrasound sessions; cases lasting to the end whose post block is shorter than 55 min:",
      int((cases["last"].fillna(False).astype(bool) & (cases.post_block_min < 55)).sum()))
print(cases.to_string(index=False))''')

# fig4fh: both readings of "in those sessions"
rep(64, '''print(hub[hub.hubs > 0].to_string(index=False))''',
'''print("reading of 'in those sessions': R1, at least one 100 Hz and one 50 Hz hub session has hub pairs above half of its significant pairs;"
      " R2, every 100 Hz and 50 Hz hub session does")
for rd in READINGS:
    cnt_ = {c: f"{int(((hub.condition == c) & (hub.hubs > 0) & (hub[rd] > 0.5)).sum())} of {int(((hub.condition == c) & (hub.hubs > 0)).sum())}" for c in ("100", "50")}
    print(f"   {rd}: hub sessions with a share above 0.5, 100 Hz {cnt_['100']}, 50 Hz {cnt_['50']}")
print(hub[hub.hubs > 0].to_string(index=False))''')
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
PYEOF
cd entries/ramachandran-2022 && python $TMPDIR/dev/edit2.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
python - <<'EOF'
import json
p="reproduce_ramachandran_2022.ipynb"; nb=json.load(open(p))
s="".join(nb["cells"][38]["source"])
s=s.replace('f.name.map(block)','f["name"].map(block)').replace('tab.name.map(block)','tab["name"].map(block)')
nb["cells"][38]["source"]=s.splitlines(keepends=True)
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
EOF
ls ../../executed/ramachandran-2022/.venv/bin | grep -i jupyter; time ../../executed/ramachandran-2022/.venv/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 --output-dir $TMPDIR/dev --output run1.ipynb reproduce_ramachandran_2022.ipynb 2>&1 | tail -30
```

```
jupyter
jupyter-dejavu
jupyter-execute
jupyter-kernel
jupyter-kernelspec
jupyter-migrate
jupyter-nbconvert
jupyter-run
jupyter-troubleshoot
jupyter-trust
[NbConvertApp] Converting notebook reproduce_ramachandran_2022.ipynb to notebook
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 233110 bytes to /tmp/claude-1001/dev/run1.ipynb

real	2m56.622s
user	1m35.858s
sys	0m2.723s
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/show.py <<'EOF'
import json, sys
nb=json.load(open(sys.argv[1]))
for i in map(int, sys.argv[2].split(",")):
    c=nb['cells'][i]
    print('=====',i, c.get('metadata',{}).get('tags'))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        if o.get('output_type')=='error': t='\n'.join(o['traceback'])
        print(''.join(t)[:int(sys.argv[3]) if len(sys.argv)>3 else 6000])
EOF
python $TMPDIR/dev/show.py $TMPDIR/dev/run1.ipynb 12,14,16,17,19 2500 | grep -v "^ *[0-9]* *BH"
```

```
===== 12 None
       identifier  T_min  shared_from_min  shared_frac  chance  us_end_min  sham_start_min  sham_us_end_min                                                                                                                                                                      joins_min
===== 14 None
lock check G1 passed by 94 of 99 sessions; failed by [['BH243_100sham', 'us'], ['BH270_75sham', 'sham'], ['BH272_75sham', 'us'], ['BH279_100sham', 'sham'], ['BH301_100sham', 'us']]
G2 passed by 73 of 99
population spikes per trial, 0-0.5 s after the recovered stimulus vs 2.5-3.0 s after (median over sessions): 19.77 vs 2.98 | sessions where the first is larger: 97 of 99
before the join, spikes within 50 ms of the pre phase vs the post phase (median): 5.9 vs 0.84 | larger at pre phase in 96 of 99
after the join, at the post phase vs the pre phase (median): 6.52 vs 0.88 | larger at post phase in 99 of 99
fitted stimulus period (s): median 5.00004 range 4.99984 - 5.00021
       identifier  kind     resp  shifted  pre_at_pre  pre_at_post  post_at_pre  post_at_post  period   ratio     G1     G2
===== 16 None
sessions left out for fewer than 120 trials or 10 min on a side (identifier, kind, trials before, after, block minutes before, after):
   ('BH245_50sham', 'us', 83, 120, 6.9, 59.1)
   ('BH245_100sham', 'us', 107, 120, 8.9, 60.7)
   ('BH248_100sham', 'us', 120, 55, 19.8, 4.6)
   ('BH248_50sham', 'us', 120, 56, 18.2, 4.7)
   ('BH248_50sham', 'sham', 120, 57, 14.2, 4.8)
   ('BH251_50sham', 'us', 120, 17, 31.7, 1.4)
   ('BH253_100sham', 'us', 120, 38, 30.5, 3.2)
   ('BH253_100sham', 'sham', 47, 111, 3.9, 9.2)
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/dev/show.py $TMPDIR/dev/run1.ipynb 21,24,26,29,32,35 7000 | grep -v "baseline-subtracted average"
```

```
===== 21 ['claim:fig3a-psth-shape']
bin 5 ms: average shape holds: False; {'first': (0, 99)}

   units with the shape: 496 of 1114 (44.5%)
bin 10 ms: average shape holds: False; {'first': (0, 49)}
   units with the shape: 450 of 1114 (40.4%)
bin 20 ms: average shape holds: False; {'first': (0, 24)}
   units with the shape: 368 of 1114 (33.0%)
bin 5 ms: lowest bin after the first peak nan spikes per trial above baseline; baseline SD 0.0008; nan baseline SDs
bin 10 ms: lowest bin after the first peak nan spikes per trial above baseline; baseline SD 0.0016; nan baseline SDs
bin 20 ms: lowest bin after the first peak nan spikes per trial above baseline; baseline SD 0.0032; nan baseline SDs

per session, 10 ms bins: sessions whose average has the shape 28 of 60 | trough at or below baseline in 57 | trough in baseline SDs: median -1.3
   identifier kind condition  units  shape  trough  baseline_sd  trough_in_sd
 BH243_50sham   us        50     20  False     NaN       0.0018           NaN
 BH246_50sham   us        50     16   True -0.0147       0.0042          -3.5
BH246_100sham   us       100     28  False -0.0032       0.0026          -1.3
BH247_100sham   us       100     39  False -0.0166       0.0026          -6.4
BH249_125sham   us       125     25   True -0.0176       0.0038          -4.6
BH249_100sham   us       100     37   True -0.0174       0.0034          -5.1
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/dev/show.py $TMPDIR/dev/run1.ipynb 38,41,43,46,49,52,55,58 9000
```

```
===== 38 ['claim:fig3c-increase-duration']
E1: sessions usable 34 of 38; elevated first bin 21; median duration 10.0 min; to the end 9; durations: [5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 10.0, 10.0, 10.0, 15.0, 15.0, 15.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0]
   median over the sessions that end before the last bin: 5.0 | sessions lasting to the end whose post block is shorter than 55 min: 3
E2: sessions usable 34 of 38; elevated first bin 26; median duration 17.5 min; to the end 13; durations: [5.0, 5.0, 5.0, 5.0, 10.0, 10.0, 10.0, 10.0, 10.0, 15.0, 15.0, 15.0, 15.0, 20.0, 20.0, 25.0, 45.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0, 60.0]
   median over the sessions that end before the last bin: 10.0 | sessions lasting to the end whose post block is shorter than 55 min: 4
reference, sham sessions under E1: elevated first bin 4 of 22; median 7.5; to the end 0
reference, sham sessions under E2: elevated first bin 9 of 22; median 25.0; to the end 2

per ultrasound session (bins: post-ultrasound 5-min bins available):
         name  post_block_min first_E1  duration_E1 to_end_E1  bins first_E2  duration_E2 to_end_E2
 BH243_50sham            66.9    False          NaN       NaN  12.0     True         20.0     False
 BH246_50sham            45.1    False          NaN       NaN   9.0    False          NaN       NaN
BH246_100sham            60.8      NaN          NaN       NaN   NaN      NaN          NaN       NaN
BH247_100sham            71.4    False          NaN       NaN  12.0    False          NaN       NaN
BH249_125sham            60.2    False          NaN       NaN  12.0     True         60.0      True
BH249_100sham            61.1    False          NaN       NaN  12.0     True         15.0     False
 BH249_50sham            28.5     True         10.0     False   5.0     True         10.0     False
BH250_100sham            57.2      NaN          NaN       NaN   NaN      NaN          NaN       NaN
BH250_125sham            61.1    False          NaN       N
[... 169 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/dev/show.py $TMPDIR/dev/run1.ipynb 61,64,67,70,73 12000
```

```
===== 61 ['claim:fig4ce-correlation-duration']
reading  bins rule            cases  n  frac_last  median_others  full  partial
  S1_10     5   E1          a 50 Hz 15      0.667           10.0 False    False
  S1_10     5   E1 b all ultrasound 55      0.509           10.0  True     True
  S1_10     5   E2          a 50 Hz 15      0.733           17.5 False    False
  S1_10     5   E2 b all ultrasound 55      0.618           15.0 False     True
  S1_10    10   E1          a 50 Hz 15      0.800           10.0 False    False
  S1_10    10   E1 b all ultrasound 55      0.618           10.0 False     True
  S1_10    10   E2          a 50 Hz 15      0.800           10.0 False    False
  S1_10    10   E2 b all ultrasound 55      0.727           10.0 False    False
   S1_5     5   E1          a 50 Hz 15      0.667           10.0 False    False
   S1_5     5   E1 b all ultrasound 64      0.547           10.0  True     True
   S1_5     5   E2          a 50 Hz 15      0.733           17.5 False    False
   S1_5     5   E2 b all ultrasound 64      0.656           15.0 False    False
   S1_5    10   E1          a 50 Hz 15      0.733           10.0 False    False
   S1_5    10   E1 b all ultrasound 55      0.618           10.0 False     True
   S1_5    10   E2          a 50 Hz 15      0.867           15.0 False    False
   S1_5    10   E2 b all ultrasound 55      0.745           10.0 False    False
  S2_10     5   E1          a 50 Hz 15      0.667           10.0 False    False
  S2_10     5   E1 b all ultrasound 56      0.500           10.0  True     True
[... 150 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit3.py <<'PYEOF'
import json
p = "reproduce_ramachandran_2022.ipynb"
nb = json.load(open(p))
C = nb["cells"]
def setsrc(i, s):
    C[i]["source"] = s.strip("\n").splitlines(keepends=True)
def rep(i, a, b):
    s = "".join(C[i]["source"]); assert a in s, (i, a[:60]); setsrc(i, s.replace(a, b))
rep(21, '''def trough(h, bw):
    """Lowest baseline-subtracted bin after the run above baseline that holds the largest bin, and the SD of the baseline bins."""
    n = int(round(0.5 / bw)); x = h[n:] - h[:n].mean()
    e = int(np.argmax(x))
    while e + 1 < len(x) and x[e + 1] > 0:
        e += 1
    return (x[e + 1:].min() if e + 1 < len(x) else np.nan), h[:n].std(ddof=1)
for bw in (0.005, 0.01, 0.02):
    lo_, sd_ = trough(np.vstack([s["psth_before"][bw] for s in main_sessions()]).mean(0), bw)
    print(f"bin {bw*1000:.0f} ms: lowest bin after the first peak {lo_:.4f} spikes per trial above baseline; baseline SD {sd_:.4f}; {lo_ / sd_:.1f} baseline SDs")''',
'''def trough(h, bw):
    """Lowest baseline-subtracted bin after the largest bin, its start (s), and the SD of the baseline bins."""
    n = int(round(0.5 / bw)); x = h[n:] - h[:n].mean()
    k = int(np.argmax(x))
    j = k + 1 + int(np.argmin(x[k + 1:]))
    return x[j], j * bw, h[:n].std(ddof=1)
for bw in (0.005, 0.01, 0.02):
    lo_, at_, sd_ = trough(np.vstack([s["psth_before"][bw] for s in main_sessions()]).mean(0), bw)
    print(f"bin {bw*1000:.0f} ms: lowest bin after the largest {lo_:.4f} spikes per trial above baseline, at {at_:.3f} s; "
          f"SD of the average's baseline bins {sd_:.4f}; the lowest bin is {lo_ / sd_:.1f} baseline SDs above baseline")''')
rep(21, '''    lo_, sd_ = trough(h, 0.01)
    srow.append(dict(identifier=s["identifier"], kind=s["kind"], condition=s["condition"], units=s["n_units"], shape=shape(h, 0.01)[0],
                     trough=round(lo_, 4), baseline_sd=round(sd_, 4), trough_in_sd=round(lo_ / sd_, 1)))''',
'''    lo_, at_, sd_ = trough(h, 0.01)
    srow.append(dict(identifier=s["identifier"], kind=s["kind"], condition=s["condition"], units=s["n_units"], shape=shape(h, 0.01)[0],
                     trough=round(lo_, 4), trough_at_s=round(at_, 2), baseline_sd=round(sd_, 4), trough_in_sd=round(lo_ / sd_, 1)))''')
rep(21, '''"| trough at or below baseline in", int((srow.trough <= 0).sum()), "| trough in baseline SDs: median", srow.trough_in_sd.median())''',
'''"| lowest bin after the largest at or below baseline in", int((srow.trough <= 0).sum()),
      "| of these, within 0.1 s of the stimulus:", int(((srow.trough <= 0) & (srow.trough_at_s < 0.1)).sum()), "| in baseline SDs: median", srow.trough_in_sd.median())''')
rep(38, '''tab = per["E1"]''', '''for rule in ("E1", "E2"):
    f = per[rule][per[rule]["first"].fillna(False).astype(bool) & (per[rule]["name"].map(block) >= 55)]
    print(f"variant, sessions with a post block of 55 min or more, {rule}: elevated first bin {len(f)}; median {f.duration.median()} min; to the end {int(f.to_end.astype(bool).sum())}")
tab = per["E1"]''')
rep(61, '''print(cases.to_string(index=False))''', '''full_ = cases[cases.post_block_min >= 55].dropna(subset=["last"])
print("variant, cases of sessions with a post block of 55 min or more:", len(full_), "| fraction lasting to the end",
      round(full_["last"].astype(bool).mean(), 3), "| median of the others", full_[~full_["last"].astype(bool)].duration.median(), "min")
print(cases.to_string(index=False))''')
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
PYEOF
python $TMPDIR/dev/edit3.py && echo ok; date -u
```

```
ok
Thu Dec 10 04:05:36 UTC 2026
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/ramachandran-2022/tfus.py",
 "old_string": "    half-maximum rise of the folded population response, less 5 ms (an assumption, module docstring).\"\"\"",
 "new_string": "    half-maximum rise of the folded population response, less 5 ms (an assumption, module docstring).\n    Each block is phased on its own response, so a change of response latency between the blocks\n    before and after ultrasound is absorbed into the stimulus times; with 0.5 s windows this moves\n    only a few ms of activity.\"\"\""
}
```

```
The file entries/ramachandran-2022/tfus.py has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
../../executed/ramachandran-2022/.venv/bin/jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=3000 --output-dir $TMPDIR/dev --output run2.ipynb reproduce_ramachandran_2022.ipynb 2>&1 | tail -2; python $TMPDIR/dev/show.py $TMPDIR/dev/run2.ipynb 12,21,38,61 4000 | grep -v "baseline-subtracted average" | grep -v "^ *[0-9]* *BH"
```

```
[IPKernelApp] WARNING | Kernel is running over TCP without encryption. All communication (including code and outputs) is sent in plain text and is susceptible to eavesdropping. Use IPC transport or launch with kernel manager-provisioned CurveZMQ keys to enable transport encryption.
[NbConvertApp] Writing 235557 bytes to /tmp/claude-1001/dev/run2.ipynb
===== 12 None
       identifier  T_min  shared_from_min  shared_frac  chance  us_end_min  sham_start_min  sham_us_end_min                                                                                                                                                                      joins_min
===== 21 ['claim:fig3a-psth-shape']
bin 5 ms: average shape holds: False; {'first': (0, 99)}

   units with the shape: 496 of 1114 (44.5%)
bin 10 ms: average shape holds: False; {'first': (0, 49)}
   units with the shape: 450 of 1114 (40.4%)
bin 20 ms: average shape holds: False; {'first': (0, 24)}
   units with the shape: 368 of 1114 (33.0%)
bin 5 ms: lowest bin after the largest 0.0022 spikes per trial above baseline, at 0.050 s; SD of the average's baseline bins 0.0008; the lowest bin is 2.7 baseline SDs above baseline
bin 10 ms: lowest bin after the largest 0.0052 spikes per trial above baseline, at 0.050 s; SD of the average's baseline bins 0.0016; the lowest bin is 3.2 baseline SDs above baseline
bin 20 ms: lowest bin after the largest 0.0108 spikes per trial above baseline, at 0.040 s; SD of the average's baseline bins 0.0032; the lowest bin is 3.4 baseline SDs above baseline

per session, 10 ms bins: sessions whose average has the shape 28 of 60 | lowest bin after the largest at or below baseline in 57 | of these, within 0.1 s of the stimulus: 45 | in baseline SDs: median -1.3
   identifier kind condition  units  shape  trough  trough_at_s  baseline_sd  trough_in_sd
<Figure size 1300x300 with 3 Axes>
===== 38 ['claim:fig3c-increase-duration']
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
python $TMPDIR/dev/show.py $TMPDIR/dev/run2.ipynb 61 20000 | grep -A3 "^main reading\|variant, cases"; python $TMPDIR/dev/show.py $TMPDIR/dev/run2.ipynb 12 20000 | grep -v "^ *[0-9]* *BH"
```

```
main reading S1_10, 5-min bins, E1:
reading  bins rule            cases  n  frac_last  median_others  full  partial
  S1_10     5   E1          a 50 Hz 15      0.667           10.0 False    False
  S1_10     5   E1 b all ultrasound 55      0.509           10.0  True     True
--
variant, cases of sessions with a post block of 55 min or more: 45 | fraction lasting to the end 0.444 | median of the others 10.0 min
   identifier condition  sign  post_block_min  last  duration
 BH243_50sham        50     1            66.9  True        60
 BH243_50sham        50    -1            66.9  True        60
===== 12 None
       identifier  T_min  shared_from_min  shared_frac  chance  us_end_min  sham_start_min  sham_us_end_min                                                                                                                                                                      joins_min

ultrasound sessions with an end of ultrasound found: 52 of 59
end of ultrasound, minutes into the file: median 30.5 range 23.0 - 38.1
sham part (shared with another file) found in 55 files; sham start found in 50 ; sham end of ultrasound found in 47
sham start minus shared start (min):  {'count': 48.0, 'mean': 0.11, 'std': 0.85, 'min': -3.6, '25%': -0.12, '50%': 0.25, '75%': 0.5, 'max': 2.3}
ultrasound session, minutes from the end of ultrasound to the sham start (the paper's protocol gives 60): median 60.5 | files with more than 65 min: [['BH243_100sham', 33.3, 122.6, 89.3], ['BH243_50sham', 30.4, 97.3, 66.9], ['BH247_100sham', 30.6, 102.0, 71.4], ['BH266_50sham', 30.1, 97.9, 67.8], ['BH270_75sham', 38.1, 117.7, 79.6], ['BH272_75sham', 25.0, 91.0, 66.0], ['BH275_75sham', 30.0, 107.5, 77.5], ['BH277_100sham', 23.0, 89.9, 66.9]]
sham end of ultrasound minus sham start (min): {'count': 47.0, 'mean': 30.97, 'std': 1.72, 'min': 27.1, '25%': 30.2, '50%': 30.4, '75%': 31.5, 'max': 36.4}
```

**Agent calls Bash**

```bash
python $TMPDIR/dev/show.py $TMPDIR/dev/run2.ipynb 21 20000 | grep "baseline-subtracted" | cut -c1-600; python $TMPDIR/dev/show.py $TMPDIR/dev/run2.ipynb 21 20000 | grep "holds:"
```

```
baseline-subtracted average, spikes per trial per bin, 0-0.5 s: [0.0051, 0.0945, 0.1386, 0.0256, 0.0071, 0.0041, 0.0032, 0.0026, 0.0034, 0.0023, 0.0022, 0.003, 0.0037, 0.0055, 0.0075, 0.0105, 0.0126, 0.0124, 0.0123, 0.0115, 0.0111, 0.0101, 0.0098, 0.0099, 0.0098, 0.0101, 0.0097, 0.0091, 0.0077, 0.0067, 0.0073, 0.0074, 0.0068, 0.0072, 0.0078, 0.0071, 0.0084, 0.0077, 0.0072, 0.0081, 0.0074, 0.0071, 0.0081, 0.0075, 0.0069, 0.007, 0.0075, 0.0069, 0.0069, 0.0066]
   baseline-subtracted average, spikes per trial per bin, 0-0.5 s: [0.0996, 0.1642, 0.0112, 0.0058, 0.0057, 0.0052, 0.0093, 0.0179, 0.025, 0.0238, 0.0211, 0.0198, 0.0199, 0.0189, 0.0144, 0.0147, 0.014, 0.0149, 0.016, 0.0153, 0.0145, 0.0156, 0.0139, 0.0143, 0.0136, 0.0123, 0.009, 0.0111, 0.0089, 0.0106, 0.0112, 0.0118, 0.0106, 0.0101, 0.0107, 0.0108, 0.0132, 0.0114, 0.0115, 0.0125, 0.0132, 0.0122, 0.011, 0.0117, 0.0119, 0.01, 0.0132, 0.0104, 0.0103, 0.0099]
   baseline-subtracted average, spikes per trial per bin, 0-0.5 s: [0.2638, 0.017, 0.0108, 0.0272, 0.0488, 0.0409, 0.0387, 0.0291, 0.0289, 0.0314, 0.0302, 0.0283, 0.0259, 0.0201, 0.0195, 0.023, 0.0207, 0.0215, 0.0246, 0.024, 0.0255, 0.0227, 0.0219, 0.0236, 0.0202]
bin 5 ms: average shape holds: False; {'first': (0, 99)}
bin 10 ms: average shape holds: False; {'first': (0, 49)}
bin 20 ms: average shape holds: False; {'first': (0, 24)}
10 ms bins, average per condition holds: {'10': True, '50': False, '75': False, '100': False, '125': False, 'sham': False}
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit4.py <<'PYEOF'
import json
p = "reproduce_ramachandran_2022.ipynb"
nb = json.load(open(p))
C = nb["cells"]
def setsrc(i, s):
    assert "".join(C[i]["source"]).startswith(("**Result", "## Claims not tested", "## Summary")), i
    C[i]["source"] = s.strip("\n").splitlines(keepends=True)
setsrc(22, """**Result: not reproduced.** The average PSTH over the 1,119 units of the main sessions shows a burst in the first 20 ms (0.16 spikes per trial in the 10-20 ms bin), a trough at 20-60 ms and a second, lower and longer wave peaking at 80-90 ms (0.025), but the trough stays above baseline: its lowest bin is 0.0052 at 50 ms with 10 ms bins, 3.2 SDs of the average's baseline bins (2.7 SDs with 5 ms bins, 3.4 with 20 ms bins), and the average is still 0.0099 above baseline at 0.5 s. So the criterion's bins at or below baseline are not there with 5, 10 or 20 ms bins. The full shape holds for 44.5%, 40.4% and 33.0% of single units (5, 10 and 20 ms bins), for the average of 28 of 60 sessions (10 ms bins), and for the 10 Hz sessions' average. In 45 of the 60 sessions the lowest bin after the burst is at or below baseline within 0.1 s of the stimulus, so single sessions do fall quiet; the criterion is judged on the average over units, where they do not line up.""")
setsrc(27, """**Result: reproduced.** The mean change in elicited spikes is positive at every SRF (0.03 at 50 Hz to 0.30 at 10 Hz) and below zero in sham (-0.17), and every SRF differs from sham after correction under B1 (corrected p from 1.4e-9 at 10 Hz to 2.1e-3 at 50 Hz) and B2. None has p below the paper's 1e-13 (smallest uncorrected p 6.7e-11). Pooling every sham copy, 50 Hz no longer differs (corrected p 0.50 under B1, 0.12 under B2). With one mean per session the SRFs do not differ from sham (uncorrected p 0.11 to 0.50), so the result rests on pooling units as the paper does. In the selection variants (cell `variant-selection`) all five SRFs hold with all session lengths and without the lock check, and four under G2.""")
setsrc(30, """**Result: reproduced.** The sham mean change is -0.17 (median -0.050, 415 units, 22 sessions). Outlier units with a decrease come from 2 sessions in 2 rats under O1 (5 units below -2.85) and from 5 sessions in 5 rats under O2 (24 units below -1.29). O1 marks about 1% of units by construction, so what it tests is the number of sessions they come from. The share of sham units with a firing change is 0.56 under F1 and 0.031 under F2, so whether most do not change depends on the reading; the claims file leaves that part unjudged.""")
setsrc(33, """**Result: not reproduced.** 10 Hz has the highest mean change (0.30, against 0.03 to 0.16 at the other SRFs), but it is not significantly above 125 Hz under B1 (uncorrected p 0.025, corrected 0.52; 0.049 under B2) and not above 75 Hz under either family (uncorrected p 0.17, corrected 1.0 under B1 and 0.34 under B2). The criterion needs both tests.""")
setsrc(36, """**Result: not reproduced.** 75 Hz is not the SRF with the least change: 50 Hz is lowest (0.03) and 75 Hz is third lowest of five (0.15, after 125 Hz at 0.14). 75 Hz differs from sham (corrected p 8.6e-8 under B1) but not from 10 Hz (uncorrected p 0.17), and it differs from 50 Hz under B2 (corrected p 0.042). In the selection variants the lowest SRF is 50 Hz (without the lock check, and under G2) or 100 Hz (all session lengths), never 75 Hz.""")
setsrc(39, """**Result: reproduced.** Of 34 usable ultrasound sessions (of 38), 21 have an elevated first post-ultrasound bin under E1; their median duration is 10 min and 9 stay elevated to the last bin (3 of them in post blocks shorter than 55 min). Under E2, 26 sessions, median 17.5 min, 13 to the last bin. Both medians fall in 9 to 22 min. Keeping only sessions whose post block is 55 min or more, the medians are 15 min (E1, 6 to the end) and 22.5 min (E2, just outside). For reference, 4 of 22 sham sessions have an elevated first bin under E1 (none to the end) and 9 of 22 under E2 (median 25 min), so E2 is not specific to ultrasound.""")
setsrc(44, """**Result: not reproduced.** 50, 100 and 125 Hz differ from sham after correction (corrected p 4.6e-12, 3.5e-41 and 2.5e-13 under B1), but 75 Hz does not (mean 0.0068 against 0.0010, uncorrected p 0.71), and 10 Hz does (corrected p 0.025 under B1, 0.006 under B2). The 10 Hz difference rests on one session: leaving out BH256_10sham gives uncorrected p 0.86, while leaving out any other gives corrected p 0.007 to 0.022 under B1; with one mean per session no SRF differs from sham (uncorrected p 0.059 at 100 Hz to 0.95). The outcome rests on the session selection: with all session lengths (cell `variant-selection`) all four differ and 10 Hz does not under B1 (0.064), which matches the claim; pooling every sham copy (10 Hz corrected p 0.060 under B1) and G2 (10 Hz 1.0) give three of four with 10 Hz not differing, which is the partial outcome.""")
setsrc(47, """**Result: partially reproduced.** 100 Hz has the highest mean (0.040) and median (0.022) pair change, and differs from 10 Hz, 50 Hz, 75 Hz, 125 Hz and sham (corrected p 0.010 or smaller under B1; against 125 Hz uncorrected p 4.8e-4). That is five of the six other groups; control, the sixth, is not in the dataset. Without the lock check (cell `variant-selection`) it differs from four of five, not from 125 Hz.""")
setsrc(50, """**Result: partially reproduced.** 50 Hz has a lower mean change (-0.016) than sham, 75, 100 and 125 Hz and differs from each (corrected p 3.8e-9 or smaller under B1), and does not differ from 10 Hz (uncorrected p 0.55), as reading (a) has it. Four of the five comparisons the claim makes can be run; control is not in the dataset. Under G2 (cell `variant-selection`) only two of the four hold.""")
setsrc(53, """**Result: reproduced.** The mean pair change is negative at 10 Hz (-0.013) and 50 Hz (-0.016) and positive at 75 Hz (0.0068), 100 Hz (0.040) and 125 Hz (0.023); the fraction of positive pairs is 0.48, 0.44, 0.51, 0.61 and 0.57. The 75 Hz mean and median (0.0009) are close to 0, and the per-session means have the stated sign in 3 of 8, 3 of 8, 3 of 5, 8 of 10 and 5 of 7 sessions. Under G2 (cell `variant-selection`) four of the five signs hold.""")
setsrc(56, """**Result: reproduced.** With pairs pooled (P1), every reading S1 to S3 with 10- or 5-min baseline bins gives the stated majority at all five SRFs (for S1 with 10-min bins, fraction positive 0.491 at 10 Hz, 0.370 at 50 Hz, 0.700, 0.761 and 0.681 at 75, 100 and 125 Hz; the 10 Hz majority is narrow). With session means (P2) four or five SRFs hold. Nine main sessions have a single 10-min baseline bin (cell above the variants), so they contribute no significant pair under S1 and S2 with 10-min bins; with 5-min bins none is affected, and those readings also hold at all five SRFs.""")
setsrc(59, """**Result: partially reproduced.** Counting all pair changes (b), more than half of the sessions of each of the six conditions the dataset holds have both signs (fractions 0.86 to 1.00); with significant changes (a), all six hold under S1 or S2 with 5-min baseline bins (0.60 to 1.00). The criterion asks for seven conditions; control is not in the dataset.""")
setsrc(62, """**Result: reproduced.** With the cases taken as all ultrasound sessions (b), 5-min bins and rule E1, the fraction of significant-pair groups lasting to the last bin is 0.509 (S1, 10-min baseline, 55 cases), 0.500 (S2) and 0.523 to 0.547 with 5-min baselines, with a median duration of the others of 10 min; 6 of 48 readings meet the full criterion. With the 50 Hz sessions only (a) the fraction is 0.67 to 0.87, outside even the partial band. Eight of the cases that last to the end under S1, 10-min baseline, are in post blocks shorter than 55 min; leaving out those sessions, 45 cases remain, 0.444 last to the end and the others' median is 10 min, inside the partial band only.""")
setsrc(65, """**Result: reproduced.** Hub units (absolute STTC change above 0.1 with at least 81% of the other units) are found in 3 of 10 100 Hz and 3 of 8 50 Hz sessions, and in 3 of 22 sham sessions; hubs are a median 12.5% of the units of those sessions. Under reading S3, hub pairs are more than half of the significant pairs in 3 of the 3 100 Hz hub sessions and in 1 of the 3 50 Hz hub sessions, so at least one session of each holds (R1, the reading adopted); that every hub session holds (R2) fails at 50 Hz, where the other two are at 0.36 and 0.44 (0.80 for the one that holds). Under S1 and S2 no 50 Hz session holds.""")
setsrc(68, """**Result: partially reproduced.** 75 Hz has the least correlation change of the five SRFs under both readings (|mean| 0.0068; mean |change| 0.049), but not the least firing change, which is at 50 Hz (0.03 against 0.15 at 75 Hz).""")
setsrc(71, """**Result: reproduced.** Under F1, 0.543 to 0.564 of the units in a significant pair have a firing change, against 0.319 to 0.444 of the other units of the same ultrasound sessions, for every reading S1 to S3. Under F2 only 0.012 to 0.018 do, so the outcome rests on F1, a reading the paper does not state; F1 also marks 0.56 of sham units (fig3b-sham-no-increase), so it is a loose threshold and the margin over one half is small.""")
setsrc(72, """## Claims not tested

- fig3b-control, control-vs-sham-firing, fig4a-control-only-100hz: no file or session is labelled as a control, and every file's identifier names an ultrasound SRF and sham (sanity table). The paper's five control sessions in three rats are not identifiable in the dataset. In eight files the time from the end of ultrasound to the start of the sham part is 66 to 89 min where the protocol gives 60 (layout cell): 6 to 29 min of recording that no session accounts for, in BH243_100sham, BH243_50sham, BH247_100sham, BH266_50sham, BH270_75sham, BH272_75sham, BH275_75sham and BH277_100sham. These are far shorter than a 95 min session and carry no label, so they cannot be taken as the control sessions.
- fig5-condition-levels-kept, fig5b-100hz-l3-above-l5, fig5c-50hz-no-layer-difference, fig5d-sham-l5-not-significant: the layer analysis needs each unit's depth along the probe. The files have no electrodes table and the units table has no column but the spike times (cell `finding-no-timing-or-depth`).""")
s = "".join(C[74]["source"])
rows_old = s.split("| fig3a-psth-shape")[0]
new = """## Summary

| claim | outcome | main numbers |
|---|---|---|
| fig3a-psth-shape | not reproduced | burst, trough and second wave present, but the trough of the average stays above baseline (5, 10, 20 ms bins) |
| fig3b-ultrasound-increase-vs-sham | reproduced | all five SRFs above sham, corrected p up to 2.1e-3 (B1) |
| fig3b-sham-no-increase | reproduced | sham mean -0.17; outliers in 2 (O1) or 5 (O2) sessions |
| fig3b-10hz-highest | not reproduced | 10 Hz highest, not significantly above 75 Hz, nor above 125 Hz under B1 |
| fig3b-75hz-least | not reproduced | 50 Hz lowest; 75 Hz third lowest |
| fig3b-control | blocked (data_missing) | no control sessions |
| control-vs-sham-firing | blocked (data_missing) | no control sessions |
| fig3c-increase-duration | reproduced | median 10 min (E1) or 17.5 min (E2); 9 or 13 sessions to the end |
| fig4a-correlation-vs-sham | not reproduced | 75 Hz does not differ, 10 Hz does (one session drives it); reproduced with all session lengths |
| fig4a-control-only-100hz | blocked (data_missing) | no control sessions |
| fig4a-100hz-highest | partially reproduced | above all five groups the dataset holds; control missing |
| fig4a-50hz-lowest | partially reproduced | four of four testable comparisons hold; control missing |
| fig4a-direction-by-srf | reproduced | signs as stated at all five SRFs |
| fig4b-significant-change-ratio | reproduced | five of five SRFs with pooled pairs, every reading |
| fig4-mixed-changes | partially reproduced | six of six conditions; control missing |
| fig4ce-correlation-duration | reproduced | fraction lasting 0.50 to 0.55, others median 10 min (all ultrasound sessions, E1); 0.44 without short post blocks |
| fig4fh-few-neurons-drive-changes | reproduced | hubs in 3 of 10 100 Hz and 3 of 8 50 Hz sessions; one session of each meets the criterion under S3 |
| correlation-75hz-least | partially reproduced | least correlation change at 75 Hz; least firing change at 50 Hz |
| large-correlation-change-with-firing-change | reproduced | under F1 only: 0.54 to 0.56 against 0.32 to 0.44 |
| fig5-condition-levels-kept | blocked (data_missing) | no unit depth |
| fig5b-100hz-l3-above-l5 | blocked (data_missing) | no unit depth |
| fig5c-50hz-no-layer-difference | blocked (data_missing) | no unit depth |
| fig5d-sham-l5-not-significant | blocked (data_missing) | no unit depth |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

**How the analysis differs from the paper's.** The stimulus times are recovered from the spikes (strictly periodic trains phased on the population response), as the EMG artifact times are not in the dataset. The end of ultrasound is taken as the join of the 30 min and 60 min recording blocks, found from the change of stimulus phase, as the files hold no ultrasound times. Each rat's sham recording, deposited in two or three files with separate sortings, is counted once. Sessions without a join near 30 min, with fewer than 120 trials or 10 min on either side, or failing the lock check G1 are left out (main analysis: 38 ultrasound sessions of 59 and the sham sessions of 22 of 30 rats); variants keep every session length, drop the lock check, or use the stricter G2. Control sessions and unit depths are not in the dataset, so seven claims are blocked and three are tested without the control group.
"""
tail = s[s.index("**What was found about the dataset.**"):]
C[74]["source"] = (new + "\n" + tail).splitlines(keepends=True)
json.dump(nb, open(p, "w"), indent=1, ensure_ascii=False); open(p, "a").write("\n")
PYEOF
python $TMPDIR/dev/edit4.py && echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd  && date -u && time python tools/entry.py all entries/ramachandran-2022 2>&1 | tail -15
```

```
Thu Dec 10 04:09:58 UTC 2026
Installed kernelspec registry-ramachandran-2022 in executed/ramachandran-2022/.venv/share/jupyter/kernels/registry-ramachandran-2022
0 error(s)
pass  reproduce_ramachandran_2022.ipynb  (169 s)

real	3m1.701s
user	1m47.753s
sys	0m6.893s
```

**Agent calls Bash**

```bash
cd  for f in $TMPDIR/dev/run2.ipynb executed/ramachandran-2022/reproduce_ramachandran_2022.ipynb; do python $TMPDIR/dev/show.py $f 14,16,17,19,21,24,26,29,32,35,38,41,43,46,49,52,55,58,61,64,67,70 100000 | grep -v "computed in\|total runtime\|read in" | md5sum; done
```

```
21cb3af292b18fc87728deba5f68fe20  -
f90f8675fdd37d2876c6773c1852ed49  -
```

**Agent calls Bash**

```bash
cd  for f in $TMPDIR/dev/run2.ipynb executed/ramachandran-2022/reproduce_ramachandran_2022.ipynb; do python $TMPDIR/dev/show.py $f 14,16,17,19,21,24,26,29,32,35,38,41,43,46,49,52,55,58,61,64,67,70 100000 | grep -v "computed in\|total runtime\|read in" > $TMPDIR/dev/$(basename $(dirname $f)).txt; done; diff $TMPDIR/dev/dev.txt $TMPDIR/dev/ramachandran-2022.txt | head -20
```

```
418d417
< 
480d478
< 
501d498
< 
514a512
>
```

**Agent calls Read**

```json
{
 "file_path": "attempts/ramachandran-2022-02.yaml",
 "offset": 20,
 "limit": 370
}
```

```
20	  runner:
21	    platform: GitHub Actions
22	    url: https://github.com/encorescience/encore-registry/actions/runs/48453599553
23	outcomes:
24	- claim: fig3a-psth-shape
25	  outcome: not_reproduced
26	  notebook: reproduce_ramachandran_2022.ipynb
27	  output: claim:fig3a-psth-shape
28	  notes: The average PSTH over 1,192 units in the 120 trials before ultrasound shows a burst at 0-20 ms (0.15 spikes
29	    per trial in the 10-20 ms bin), a trough at 20-60 ms and a lower, longer second wave peaking near 80-90 ms (0.024),
30	    but the trough stays above baseline (lowest 0.005 with 10 ms bins, 0.002 with 5 ms bins), so the criterion's
31	    bins at or below baseline are absent with 5, 10 and 20 ms bins. The full shape holds for 44%, 40% and 32% of
32	    single units and for the average of the 10 Hz sessions.
33	  deviations:
34	  - The stimulus times, the end of ultrasound and the split of each file into its ultrasound and sham sessions are
35	    recovered from the spikes, as the dataset holds none of them (assumed; see the notebook's layout section and
36	    clock check). Stimuli are taken as strictly periodic within each recording block, phased at the half-maximum
37	    rise of the population response less 5 ms; the paper used EMG artifact times (Methods, Setup and Experimental
38	    Design).
39	  - The shape test is operationalised as stated in the notebook (first positive run holds the largest bin; the largest
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "import ruamel.yaml" 2>&1; head -c 0 /dev/null; python - <<'EOF'
import yaml
d = yaml.safe_load(open("attempts/ramachandran-2022-02.yaml"))
s = yaml.dump(d, sort_keys=False, width=115, allow_unicode=True, default_flow_style=False)
open("/tmp/claude-1001/dev/rt.yaml","w").write(s)
EOF
diff attempts/ramachandran-2022-02.yaml $TMPDIR/dev/rt.yaml | head
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import ruamel.yaml
ModuleNotFoundError: No module named 'ruamel'
30,38c30,37
<     but the trough stays above baseline (lowest 0.005 with 10 ms bins, 0.002 with 5 ms bins), so the criterion's
<     bins at or below baseline are absent with 5, 10 and 20 ms bins. The full shape holds for 44%, 40% and 32% of
<     single units and for the average of the 10 Hz sessions.
<   deviations:
<   - The stimulus times, the end of ultrasound and the split of each file into its ultrasound and sham sessions are
<     recovered from the spikes, as the dataset holds none of them (assumed; see the notebook's layout section and
<     clock check). Stimuli are taken as strictly periodic within each recording block, phased at the half-maximum
<     rise of the population response less 5 ms; the paper used EMG artifact times (Methods, Setup and Experimental
<     Design).
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev/rec.py <<'PYEOF'
import yaml
P = "attempts/ramachandran-2022-02.yaml"
d = yaml.safe_load(open(P))
OLD_SEL = ("Sessions are kept when a join is found within 10 min of the expected time and both sides have the paper's 120 "
           "trials and 10 min of recording (41 ultrasound sessions of 59 and the sham sessions of 22 rats); the variant "
           "with every session that has a join is shown in cell variant-all-sessions.")
NEW_SEL = ("Sessions are kept when a join is found within 10 min of the expected time, both sides have the paper's 120 "
           "trials and 10 min of recording, and the recovered stimulus times pass the lock check G1 (the response after "
           "the stimulus exceeds that half a period later, and each side of the join responds more at its own phase): 38 "
           "ultrasound sessions of 59 and the sham sessions of 22 rats (assumed; the paper fixes 120-trial windows, "
           "Methods, Electrophysiological Preprocessing and Analysis, paragraph 1). The lock check was added after the "
           "first verification and drops four sessions that the earlier selection kept. Variants with every session "
           "length, without the lock check and with the stricter G2 are in cell variant-selection; the STTC windows are "
           "clipped to each session's blocks.")
notes = {
"fig3a-psth-shape": "The average PSTH over the 1,119 units of the main sessions in the 120 trials before ultrasound shows a burst at 0-20 ms (0.16 spikes per trial in the 10-20 ms bin), a trough at 20-60 ms and a lower, longer second wave peaking at 80-90 ms (0.025), but the trough stays above baseline (lowest bin 0.0052 at 50 ms with 10 ms bins, 3.2 SDs of the average's baseline bins; 2.7 SDs with 5 ms and 3.4 with 20 ms bins), and the average is 0.0099 above baseline at 0.5 s. So the criterion's bins at or below baseline are absent with 5, 10 and 20 ms bins. The full shape holds for 44.5%, 40.4% and 33.0% of single units, for the average of 28 of 60 sessions (10 ms bins) and for the average of the 10 Hz sessions; in 45 of 60 sessions the lowest bin after the burst is at or below baseline within 0.1 s.",
"fig3b-ultrasound-increase-vs-sham": "Mean change in elicited spikes 0.30 (10 Hz), 0.03 (50 Hz), 0.15 (75 Hz), 0.16 (100 Hz), 0.14 (125 Hz) against -0.17 in sham; every SRF differs from sham under B1 (corrected p 1.4e-9 at 10 Hz to 2.1e-3 at 50 Hz) and B2. Kruskal-Wallis p = 2.5e-19. No SRF has p below the paper's 1e-13 (smallest uncorrected 6.7e-11). Pooling every sham copy, 50 Hz misses (corrected p 0.50 under B1, 0.12 under B2). With one mean per session no SRF differs from sham (uncorrected p 0.11 to 0.50). All five hold with every session length and without the lock check, four under G2. Units of 8, 8, 5, 10, 7 and 22 sessions (83 to 415 units per group).",
"fig3b-sham-no-increase": "Sham mean change -0.17, median -0.050 (415 units, 22 sessions). Outlier units with a decrease come from 2 sessions in 2 rats under O1 (5 units below -2.85) and 5 sessions in 5 rats under O2 (24 units below -1.29). O1 marks about 1% of units by construction, so what it tests is how many sessions they come from. The fraction of sham units with a firing change is 0.56 under F1 and 0.031 under F2; the majority with no change is not judged, as the claims file says.",
"fig3b-10hz-highest": "10 Hz has the highest mean change (0.30; others 0.03 to 0.16), but it is not significantly above 125 Hz under B1 (uncorrected p 0.025; corrected 0.52 under B1, 0.049 under B2) and not above 75 Hz under either family (p 0.17, corrected 1.0 and 0.34). In every selection variant at least one of the tests fails under both families, and under G2 100 Hz has the highest mean.",
"fig3b-75hz-least": "50 Hz has the least change among SRFs (0.03); 75 Hz is third lowest (0.15; 125 Hz 0.14). 75 Hz differs from sham (corrected p 8.6e-8 under B1) but not from 10 Hz (p 0.17), and it differs from 50 Hz under B2 (corrected p 0.042; 0.18 under B1). In the selection variants the lowest SRF is 50 Hz or 100 Hz, never 75 Hz.",
"fig3c-increase-duration": "Under E1, 21 of 34 usable ultrasound sessions (of 38) have an elevated first post bin; median duration 10 min, 9 stay elevated to the last bin (3 of them in post blocks shorter than 55 min). Under E2, 26 sessions, median 17.5 min, 13 to the last bin. Both in 9 to 22 min. With only sessions whose post block is 55 min or more, the medians are 15 min (E1, 6 to the end) and 22.5 min (E2). For reference 4 of 22 sham sessions have an elevated first bin under E1 (none to the end) and 9 under E2 (median 25 min). Four ultrasound sessions have fewer than three pre-ultrasound bins. A session's series now ends at its first bin outside the block (a standard choice; before the first verification missing bins were dropped wherever they fell).",
"fig4a-correlation-vs-sham": "Pair STTC change against sham; 50, 100 and 125 Hz differ (corrected p 4.6e-12, 3.5e-41, 2.5e-13 under B1), 75 Hz does not (mean 0.0068 against 0.0010, p 0.71), and 10 Hz does (corrected p 0.025 under B1, 0.006 under B2), so neither the full nor the partial criterion holds. The 10 Hz difference rests on one session: leaving out BH256_10sham gives p 0.86, leaving out any other gives corrected p 0.007 to 0.022 under B1. With one mean per session no SRF differs from sham (uncorrected p 0.059 to 0.95). The outcome rests on the session selection: with every session length all four differ and 10 Hz does not under B1 (0.064), which reproduces the claim; pooling every sham copy (10 Hz 0.060 under B1) and G2 give three of four with 10 Hz not differing, the partial outcome.",
"fig4a-100hz-highest": "100 Hz has the highest mean (0.040) and median (0.022) pair change and differs from 10, 50, 75, 125 Hz and sham (corrected p 0.010 or smaller under B1 and B2; against 125 Hz uncorrected p 4.8e-4), five of the six other groups, under readings (a) and (b). Control, the sixth, is missing. Without the lock check it differs from four (not 125 Hz, corrected p 0.87 under B1).",
"fig4a-50hz-lowest": "50 Hz mean change -0.016, lower than sham, 75, 100 and 125 Hz and different from each (corrected p 3.8e-9 or smaller under B1), and not different from 10 Hz (p 0.55), as reading (a) has it. Four of the five comparisons the claim names can be run; the control comparison cannot, so the full criterion cannot be met. Under G2 only two of the four hold.",
"fig4a-direction-by-srf": "Mean pair change -0.013 (10 Hz), -0.016 (50 Hz), 0.0068 (75 Hz), 0.040 (100 Hz), 0.023 (125 Hz); fraction of positive pairs 0.48, 0.44, 0.51, 0.61, 0.57; medians -0.002, -0.009, 0.0009, 0.022, 0.016. The 75 Hz effect is close to 0, and the per-session means have the stated sign in 3 of 8, 3 of 8, 3 of 5, 8 of 10 and 5 of 7 sessions. Under G2 four of the five signs hold.",
"fig4b-significant-change-ratio": "With pairs pooled (P1) every reading S1 to S3 with 10- or 5-min baseline bins gives the stated majority at all five SRFs (S1 with 10-min bins, fraction positive 0.491, 0.370, 0.700, 0.761, 0.681 at 10, 50, 75, 100, 125 Hz; the 10 Hz majority is narrow). With session means (P2) four or five SRFs hold. Over all pairs without the threshold the fractions are 0.48, 0.44, 0.51, 0.61, 0.57. Nine main sessions have a single 10-min baseline bin and so no significant pair under S1 and S2 with 10-min bins; no session is affected with 5-min bins.",
"fig4-mixed-changes": "Counting all pair changes (b), the fraction of sessions with both signs is 1.00, 1.00, 1.00, 1.00, 0.86 and 0.95 (10, 50, 75, 100, 125 Hz, sham); with significant changes (a), all six conditions exceed half under S1 or S2 with 5-min baselines (0.60 to 1.00). The criterion asks for seven conditions and control is not in the dataset.",
"fig4ce-correlation-duration": "With the cases taken as all ultrasound sessions (b), 5-min bins and rule E1, the fraction of significant-pair groups lasting to the last bin is 0.509 (S1, 10-min baseline, 55 cases), 0.500 (S2, 10-min), 0.547 and 0.523 (S1, S2, 5-min), with a median duration of the others of 10 min; 6 of 48 readings meet the full criterion. With the 50 Hz sessions only (a) the fraction is 0.67 to 0.87. Eight of the cases lasting to the end (S1, 10-min) are in post blocks shorter than 55 min; without those sessions 45 cases remain, 0.444 last to the end and the others' median is 10 min, inside the partial band only. A case's series ends at its first bin outside the block (a standard choice, changed after the first verification). Measured values are for the first matching reading the criterion lists, (b) S1 with 10-min baseline, 5-min bins, E1.",
"fig4fh-few-neurons-drive-changes": "Hub units are found in 1 of 8 10 Hz, 3 of 8 50 Hz, 1 of 5 75 Hz, 3 of 10 100 Hz, 4 of 7 125 Hz and 3 of 22 sham sessions, a median 12.5% of the units of those sessions. Under S3, hub pairs are more than half of the significant pairs in 3 of 3 100 Hz hub sessions and 1 of 3 50 Hz hub sessions (BH246_50sham, 0.80; the others 0.36 and 0.44), so the criterion holds under R1 and not under R2; under S1 and S2 in 2 100 Hz sessions and no 50 Hz session, so the outcome rests on reading S3 and on R1.",
"correlation-75hz-least": "75 Hz has the least correlation change among SRFs under both readings (|mean| 0.0068, (a); mean |change| 0.049, (b)), but not the least firing change, which is at 50 Hz (0.03 against 0.15 at 75 Hz), as in fig3b-75hz-least.",
"large-correlation-change-with-firing-change": "Under F1, 0.543 to 0.564 of the units in at least one significant pair have a firing change, against 0.319 to 0.444 of the other units of the same ultrasound sessions, under every reading S1 to S3. Under F2 only 0.012 to 0.018 do, so the outcome rests on F1, which also marks 0.56 of sham units; the threshold is loose and the margin over one half is small.",
}
measured = {"fig3c-increase-duration": 10.0, "fig4ce-correlation-duration": [0.509, 10.0]}
for o in d["outcomes"]:
    c = o["claim"]
    if c in notes:
        o["notes"] = notes[c]
    if c in measured:
        o["measured"] = measured[c]
    if "deviations" in o:
        o["deviations"] = [NEW_SEL if x == OLD_SEL else x for x in o["deviations"]]
        assert OLD_SEL not in o["deviations"]
    if c == "fig4fh-few-neurons-drive-changes":
        o["deviations"].append("The criterion's 'in those sessions' is read as R1, at least one 100 Hz and one 50 Hz hub session with hub pairs above half of its significant pairs, as the paper shows Figures 4F to 4H as characteristic sessions (Results, Correlation Change, paragraph 1); R2, every hub session, is shown and fails at 50 Hz (assumed).")
    if c in ("fig3c-increase-duration", "fig4ce-correlation-duration"):
        o["deviations"].append("A session whose post block is shorter than 60 min counts as lasting to the end when elevated through its last bin; the variant with post blocks of 55 min or more is shown (assumed).")
    if c in ("fig3b-control", "control-vs-sham-firing", "fig4a-control-only-100hz"):
        if c == "fig3b-control":
            o["notes"] += (" In eight files 6 to 29 min of recording lie between the end of an ultrasound session's 60 min block"
                           " and the start of the sham part (66 to 89 min where the protocol gives 60; layout cell); they are"
                           " unlabelled and far shorter than a 95 min session, so they cannot be taken as control sessions.")
d["findings"].append(dict(kind="metadata_insufficient", severity="minor",
    statement=("In eight files (BH243_100sham, BH243_50sham, BH247_100sham, BH266_50sham, BH270_75sham, BH272_75sham, "
               "BH275_75sham, BH277_100sham) 66 to 89 min pass between the end of ultrasound and the start of the sham part, "
               "where the protocol gives 60: 6 to 29 min of recording that nothing in the files labels or explains.")))
open(P, "w").write(yaml.dump(d, sort_keys=False, width=115, allow_unicode=True, default_flow_style=False))
PYEOF
python $TMPDIR/dev/rec.py && grep -c "variant-all-sessions" attempts/ramachandran-2022-02.yaml
```

```
Exit code 1
0
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/dev/ver.py <<'PYEOF'
import yaml
P = "attempts/ramachandran-2022-02.yaml"
d = yaml.safe_load(open(P))
SEL = ("Sessions failing a lock check (G1) are now left out of the main analysis; this drops BH243_100sham, "
       "BH272_75sham and BH301_100sham (ultrasound) and BH270_75sham (sham, replaced by the rat's next copy).")
R = [
("fig3a-psth-shape", "not_reproduced", "At 5, 10 and 20 ms bins the baseline-subtracted average never drops to or below baseline within 0.5 s (at 10 ms the minimum is 0.005 after a 0.15 peak, then about 0.01 to 0.024 up to 0.5 s), so there is no quiet period and no return to baseline as the criterion defines them. 39.5% of units have the shape at 10 ms. It asked for the minimum of the average PSTH relative to the baseline SD and the PSTH per session.",
 "Added both: the lowest bin after the burst is 3.2 baseline SDs above baseline at 10 ms bins (2.7 and 3.4 at 5 and 20 ms), and the per-session table shows the shape in 28 of 60 sessions, with a bin at or below baseline within 0.1 s in 45. No change of outcome; numbers updated for the new selection."),
("fig3b-ultrasound-increase-vs-sham", "reproduced", "All five SRF means are above 0 and above sham, with corrected p < 0.05 under both B1 and B2. Only 100 Hz has p < 1e-13.",
 SEL + " All five SRFs still hold under B1 and B2; none now has p below 1e-13. Added a session-level test (no SRF differs from sham with one mean per session) and the selection variants (five hold with every session length and without the lock check, four under G2). No change of outcome."),
("fig3b-sham-no-increase", "reproduced", "Sham mean is -0.092 and median -0.058. Outliers with a decrease come from 3 sessions under O1 and 4 under O2. F1 flags 54% of sham units as changed, F2 flags 1.8%. One weakness: the O1 rule (below the 1st percentile) always yields about 1% of units, so the outlier test is close to automatic.",
 SEL + " Sham mean -0.17; outliers from 2 sessions (O1) and 5 (O2). The notes and the conclusion now say that O1 marks about 1% of units by construction, so it tests only how many sessions they come from; the rule is the claims file's and is kept. No change of outcome."),
("fig3b-10hz-highest", "not_reproduced", "10 Hz has the highest mean, but 10 vs 75 Hz has p = 0.47 uncorrected. 10 vs 125 Hz has corrected p = 0.52 (B1) and 0.049 (B2). Neither branch of the criterion holds.",
 SEL + " 10 vs 75 Hz now p 0.17, still not significant under either family; the selection variants also fail. No change of outcome."),
("fig3b-75hz-least", "not_reproduced", "The lowest SRF mean is 50 Hz (0.032), not 75 Hz (0.178). 75 Hz differs from 50 Hz and not from 10 Hz. In the all-sessions variant 75 Hz is not lowest either.",
 SEL + " 50 Hz is still lowest and 75 Hz third lowest; no selection variant makes 75 Hz lowest. No change of outcome."),
("fig3b-control", "blocked", "No session is labelled control. Archive metadata gives variableMeasured = Units for all 118 assets and no control label. Several files have 10 to 33 min of unaccounted recording before the shared sham part (BH243_100sham, BH270_75sham, BH275_75sham); these are too short to be whole control sessions and are unlabelled, so blocked stands. The notebook does not discuss these segments.",
 "The layout cell now lists the eight files with more than 65 min between the end of ultrasound and the sham start (6 to 29 min unaccounted), the section on claims not tested discusses them, and they are recorded as a new minor finding. Still blocked."),
("control-vs-sham-firing", "blocked", "Same reason as fig3b-control.", "No change."),
("fig3c-increase-duration", "reproduced", "Median duration over sessions with an elevated first bin is 10 min (E1, 22 sessions) or 20 min (E2, 29); both fall within 9 to 22 min, and 10 (E1) or 15 (E2) sessions stay elevated to the end. Under E2, sham also has an elevated first bin in 9/22 sessions (median 25 min), so E2 is not specific. The durations function drops NaN bins wherever they fall, which shifts later bins earlier in time. It asked for per-session durations with session IDs and post-block lengths.",
 SEL + " A session's series now ends at its first bin outside the block. Added the per-session table with post-block lengths and a variant without post blocks shorter than 55 min (medians 15 min under E1, 22.5 under E2). E1 median 10 min, 9 to the end. No change of outcome."),
("fig4a-correlation-vs-sham", "not_reproduced", "In the main analysis 10 Hz differs from sham (corrected p 0.043 under B1, 0.010 under B2) and 75 Hz does not (p = 0.55), missing both the full and the partial criterion. Excluding sessions with fewer than 120 trials or less than 10 min on a side is the author's choice and decides the outcome: the all-sessions variant would be reproduced. It judged the main analysis the faithful one, because the paper fixes 120-trial windows and the variant was contaminated (STTC windows not clipped to the blocks). The 10 Hz result rests on 549 pairs from 8 sessions at corrected p = 0.043, so it is fragile. It asked for a session-level test and a leave-one-session-out p for 10 Hz.",
 SEL + " The STTC windows are now clipped to each session's blocks, so the every-length variant is clean. Added the session-level test (no SRF differs from sham) and the leave-one-session-out table: the 10 Hz difference (corrected p 0.025 under B1) disappears when BH256_10sham is left out (p 0.86). The every-length variant still matches the claim under B1 (10 Hz 0.064); the main selection is kept as the one the paper's 120-trial windows support, marked assumed. No change of outcome."),
("fig4a-control-only-100hz", "blocked", "No control sessions.", "No change."),
("fig4a-100hz-highest", "partially_reproduced", "100 Hz has a higher mean and median than every testable group and differs from 4 of 5 (not 125 Hz: corrected p 0.87 under B1, 0.25 under B2). Control cannot be tested.",
 SEL + " With the lock check 100 Hz differs from all five testable groups (against 125 Hz corrected p 0.010 under B1); without it, four. Control is still missing, so the outcome stays partially reproduced."),
("fig4a-50hz-lowest", "partially_reproduced", "50 Hz is lower than, and differs from, sham, 75, 100 and 125 Hz, and does not differ from 10 Hz. That is 4 of the 5 required; control cannot be tested.",
 SEL + " Same result; under G2 two of four hold, now shown. No change of outcome."),
("fig4a-direction-by-srf", "reproduced", "The signs of the pooled means are as stated for all 5 SRFs. The effects are tiny (10 Hz median -0.002, 75 Hz median 0.0008), and per-session means have the stated sign in only 3/8, 3/8 and 3/6 sessions at 10, 50 and 75 Hz.",
 SEL + " Signs as stated at all five SRFs; per-session 3 of 8, 3 of 8, 3 of 5. No change of outcome."),
("fig4b-significant-change-ratio", "reproduced", "Under P1, all six S readings give 5 of 5 SRFs with the stated majority. 10 Hz under S1_10 is marginal (0.491). Spurious joins truncate pre-blocks, leaving one 10-min baseline bin, so the SD is NaN and the pair is silently non-significant under S1_10 and S2_10; the number of sessions affected is not reported.",
 SEL + " The notebook now lists the nine main sessions with a single 10-min baseline bin; the 5-min readings, which no session lacks, give the same result. No change of outcome."),
("fig4-mixed-changes", "partially_reproduced", "All six testable conditions hold under reading (b), S1_5 and S2_5. Control is missing, so 6 of 7 conditions are tested.",
 SEL + " Same result. No change of outcome."),
("fig4ce-correlation-duration", "reproduced", "Reading (b), S1_10, 5-min bins, E1: fraction lasting to the end 0.508, median of the others 10 min. Only 6 of 48 combinations meet the full criterion. Under reading (a), the 50 Hz sessions, none reach even the partial range. The same NaN-dropping as in fig3c applies. It asked for per-session durations with session IDs and post-block lengths, to see how 'to the end' depends on truncated blocks.",
 SEL + " A case's series now ends at its first bin outside the block. Added the per-case table with post-block lengths: 8 of the cases lasting to the end are in post blocks shorter than 55 min, and without those sessions the fraction is 0.444, inside the partial band only; this is in the notes and the deviations. Main reading 0.509, median 10 min. No change of outcome."),
("fig4fh-few-neurons-drive-changes", "reproduced", "Under S3 there are hub sessions with more than half of the significant pairs at 100 Hz (4) and at 50 Hz (1). If 'in those sessions' means every hub session, it fails: two of three 50 Hz hub sessions are at 0.44 and 0.36. Sham also has hubs (3/22). The criterion needs one stated reading.",
 SEL + " Both readings are now printed and named: R1 (at least one hub session of each SRF holds) is adopted, since the paper shows Figures 4F to 4H as characteristic sessions, and recorded as an assumption; R2 (every hub session) fails at 50 Hz. Under S3, 3 of 3 100 Hz and 1 of 3 50 Hz hub sessions hold. No change of outcome."),
("correlation-75hz-least", "partially_reproduced", "75 Hz has the least correlation change under both (a) and (b), but the lowest firing change is 50 Hz. Whether the firing ranking survives dropping poorly locked sessions (BH272_75sham shows no locking) was unchecked.",
 SEL + " With BH272_75sham out, 50 Hz is still the lowest firing change and 75 Hz the least correlation change. No change of outcome."),
("large-correlation-change-with-firing-change", "reproduced", "Holds under F1 for all six S readings (0.557 vs 0.454 for S1_10). It fails under F2. F1 is an assumption (claims file), and it flags 54% of sham units, so the threshold is loose and the margin over 0.5 is thin.",
 SEL + " Holds under F1 for all six readings (0.543 to 0.564 against 0.319 to 0.444); the notes now say that F1 marks 0.56 of sham units and the margin is small. No change of outcome."),
("fig5-condition-levels-kept", "blocked", "There is no electrodes table and the units table has only id and spike_times (all 118 files); archive asset metadata lists only Units. No part of the layer claims can be tested.", "No change."),
("fig5b-100hz-l3-above-l5", "blocked", "Same reason as fig5-condition-levels-kept.", "No change."),
("fig5c-50hz-no-layer-difference", "blocked", "Same reason; the variance part (L4 largest) also needs depth.", "No change."),
("fig5d-sham-l5-not-significant", "blocked", "Same reason as fig5-condition-levels-kept.", "No change."),
]
assert [r[0] for r in R] == [o["claim"] for o in d["outcomes"]]
out = {o["claim"]: o["outcome"] for o in d["outcomes"]}
results = []
for c, oc, reason, resp in R:
    assert out[c] == oc, c
    results.append(dict(claim=c, agrees=True, outcome=oc, reason=reason, response=resp))
d["verifications"] = [dict(
    date="2026-12-10", kind="agent",
    by="Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)",
    reviewed=("The first executed notebook with the conclusion cells and the summary removed, the helper module tfus.py "
              "and the claims file, with the paper's full text. The verifier checked the DANDI API metadata of the dandiset "
              "and its 118 assets for the blocked claims and tested sttc_matrix, elicited and stimulus_times on synthetic "
              "inputs. It reported no place where the claims file misreads the paper. Its other points: the STTC windows of "
              "the all-sessions variant crossed into neighbouring blocks (now clipped); there was no quality gate on the "
              "recovered stimulus times (the lock check G1 is now part of the selection, with G2 and no check as variants); "
              "stimulus_times absorbs a latency change after ultrasound, which it judged minor with 0.5 s windows (now said "
              "in the helper's docstring, no change); pooling pairs as independent observations follows the paper but makes "
              "the paper's p bounds not comparable (session-level tests now shown for the firing and correlation group "
              "claims). Its report is transcripts/ramachandran-2022/verifier-1-report.md."),
    results=results)]
open(P, "w").write(yaml.dump(d, sort_keys=False, width=115, allow_unicode=True, default_flow_style=False))
PYEOF
python $TMPDIR/dev/ver.py && python tools/entry.py check entries/ramachandran-2022 2>&1 | tail -5
```

```
0 error(s)
```

**Agent calls Bash**

```bash
cd  cat entries/ramachandran-2022/README.md; grep -n "variant-all\|41 ultrasound" -r entries/ramachandran-2022 attempts/ramachandran-2022-02.yaml | grep -v ipynb_checkpoints | head
```

```
# Ramachandran et al. (2022) on dandiset 000173

Tests the findings of Ramachandran, Niu, Yu and He (2022), "Transcranial ultrasound neuromodulation induces neuronal correlation change in the rat somatosensory cortex" (doi:10.1088/1741-2552/ac889f), on DANDI:000173 at version 0.220927.0404, against the claims in `claims/ramachandran-2022.yaml`.

- `reproduce_ramachandran_2022.ipynb` streams the 118 NWB files, finds the 59 distinct recordings, recovers each file's session layout and the stimulus times from the spikes, and tests each claim.
- `tfus.py` holds the loading, the layout recovery, the elicited-spike measure, the STTC and the group tests, with the source of each parameter.

The files hold spike times only. Each holds an ultrasound session followed by the rat's sham session, which is also in the rat's other files. The 30 min before and the 60 min after ultrasound were recorded as separate blocks and joined, and the join is found from the change of phase of the 5 s stimulus train. Every tested outcome rests on that recovery.

Checks made in the notebook: the two published versions list the same assets; spike times are whole samples at 24414.0625 Hz and sorted within each unit; the population response around the recovered stimulus times is far above that half a period later (median 19.8 against 3.0 spikes per trial); the join separates two stimulus trains (96 and 99 of 99 sessions); the fitted stimulus period is 5 s within 0.2 ms.

Outcomes: 8 reproduced, 4 partially reproduced, 4 not reproduced, 7 blocked (no control sessions and no unit depth in the dataset). A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "entries/ramachandran-2022/README.md",
 "old_string": "the fitted stimulus period is 5 s within 0.2 ms.",
 "new_string": "the fitted stimulus period is 5 s within 0.2 ms. Sessions that fail this lock check (5 of 99; 4 that would otherwise be analysed) are left out, and the group claims are also shown without the check, with a stricter one, and with every session length."
}
```

```
The file entries/ramachandran-2022/README.md has been updated successfully.
```

**Agent calls Bash**

```bash
cd  grep -n "^outcomes\|  outcome:" attempts/ramachandran-2022-02.yaml | awk '{print $NF}' | sort | uniq -c; grep -rn "—\|rather" entries/ramachandran-2022/README.md entries/ramachandran-2022/tfus.py attempts/ramachandran-2022-02.yaml | head; python -c "
import json;nb=json.load(open('entries/ramachandran-2022/reproduce_ramachandran_2022.ipynb'))
import re
for c in nb['cells']:
    s=''.join(c['source'])
    if '—' in s or ' rather' in s: print(s[:80])
"; date -u
```

```
1 23:outcomes:
     14 blocked
      8 not_reproduced
      8 partially_reproduced
     16 reproduced
Thu Dec 10 04:15:02 UTC 2026
```

**Agent calls Bash**

```bash
python tools/entry.py all entries/ramachandran-2022 2>&1 | tail -3 && python $TMPDIR/dev/show.py executed/ramachandran-2022/reproduce_ramachandran_2022.ipynb 14,16,17,19,21,24,26,29,32,35,38,41,43,46,49,52,55,58,61,64,67,70 100000 | grep -v "computed in\|total runtime\|read in" > $TMPDIR/dev/final.txt; diff -B $TMPDIR/dev/dev.txt $TMPDIR/dev/final.txt && echo same
```

```
Installed kernelspec registry-ramachandran-2022 in executed/ramachandran-2022/.venv/share/jupyter/kernels/registry-ramachandran-2022
0 error(s)
pass  reproduce_ramachandran_2022.ipynb  (162 s)
same
```

**Agent**

I've worked through all of the verifier's round-1 points. No outcome changed: the verifier agreed with all 23 in round 1, and they still stand at 8 reproduced, 4 partially reproduced, 4 not reproduced and 7 blocked. The entry was re-run with `python tools/entry.py all entries/ramachandran-2022`: 0 errors, notebook passes in 162 s, and the outputs match my development run. All conclusions, the summary, the record and the README now use the new numbers. Nothing is committed.

**Fixed or added in reply to the verifier**
- **Stimulus-time quality (its point 3):** I added a lock check (G1): the response after the recovered stimulus must exceed the response half a period later, and each side of the join must respond more at its own phase. G1 is now part of the main selection. It drops four sessions the earlier selection kept: BH243_100sham, BH272_75sham and BH301_100sham (ultrasound) and BH270_75sham (sham, replaced by another copy of that rat's sham). A new cell, `variant-selection`, shows every group claim under four selections: the main one, every session length, no lock check, and the stricter check the verifier suggested (G2). The new main selection keeps 38 ultrasound sessions of 59.
- **STTC windows (point 2):** they are now clipped to each session's blocks in `tfus.py`, so the every-length variant no longer reads into neighbouring blocks.
- **fig4a-correlation-vs-sham:** I added a test with one mean per session and a leave-one-session-out table. The 10 Hz difference from sham comes from a single session: leaving out BH256_10sham gives p 0.86. With every session length the claim would be reproduced under B1 (21 comparisons). I kept the main selection because the paper fixes 120-trial windows. The outcome stays not reproduced and is marked as resting on that assumption.
- **fig3c and fig4ce (point 6):** each session's series now ends at its first missing bin instead of dropping missing bins wherever they fall. I added per-session tables with post-block lengths. Leaving out post blocks shorter than 55 min puts fig4ce at 0.444, inside the partial band only; this is stated in its notes and deviations.
- **fig3a:** I added the lowest bin relative to the baseline SD (3.2 SDs above baseline with 10 ms bins) and the shape per session (28 of 60 sessions).
- **fig4fh:** both readings of "in those sessions" are now printed. I adopted the one where at least one session of each frequency qualifies, since the paper shows Figures 4F to 4H as characteristic sessions, and recorded it as an assumption. The stricter reading (every such session) fails at 50 Hz.
- **fig4b (point 5):** the notebook now lists the 9 sessions with only one 10-min baseline bin, which therefore yield no significant pairs under the 10-min readings.
- **Pooling (point 7):** one-mean-per-session tests are now shown for the firing and correlation group claims.
- **fig3b-sham-no-increase (point 9):** the notes now say that rule O1 marks about 1% of units by construction.
- **Unexplained segments:** eight files have 6 to 29 min of recording between the end of an ultrasound session's 60-min block and the start of the sham part. These are now printed, discussed under the blocked control claims, and added as a new minor finding at the end of the findings list.

The `verifications` block for round 1 is in the record, with the verifier's reasons and my responses for each claim. The checks pass.

**Not done, and why**
- **Latency (point 4):** a latency change after ultrasound is still absorbed into the recovered stimulus times. The verifier rated this as not affecting a conclusion, so I only stated it in the helper's docstring.
- **Questions file:** I added no question to `questions/ramachandran-2022.yaml`, because the verifier found no place where the claims file misreads the paper.
- **Severity review:** there are no round-2 entries for the `critical` finding yet; the verifier reviews those in round 2.

## End of run

45 turns, 23 minutes, $3.81 at API prices, result: success.
