# ramachandran-2026 · author-revise-1 · run 49216300151

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; ls; ls entries/ramachandran-2026 transcripts/ramachandran-2026 paper questions 2>/dev/null | head -50
```

```
Mon Dec 14 05:14:38 UTC 2026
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
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/ramachandran-2026/verifier-1-report.md; ls transcripts/ramachandran-2026; ls attempts | grep ramach; ls questions | grep ramach
```

```
**A. Outcomes**

The claims file has 34 claims. The notebook treats all 34 as blocked, and I agree with each block. For every block I also checked the archive through the API: all 268 assets are `.nwb`. Their `variableMeasured` is ElectricalSeries+ElectrodeGroup (5 subjects), Units+ElectrodeGroup (7 subjects) or Units alone (6 subjects). No asset holds waveforms, temperature or simulation output.

| Claim | Outcome | Reason |
|---|---|---|
| fig1-flexible-no-artifact | blocked (data_missing) | No rigid-electrode trace exists. The files whose device is the rigid NeuroNexus A1x32-Poly3 probe hold spike times only (cells 7, 11), and the criterion says the claim is then not testable. The flexible half (cell 24) argues against the claim: 3 of 5 recordings at 1300 kPa have a trial-averaged peak-to-peak of at least twice baseline (2.7 to 5.0), and none of these files has units. |
| fig1m-vibration-peak | blocked (data_missing) | No rigid traces. Flexible recordings at 1300 kPa: the peak ratio is above 10 in none, and above 3 in 1 of 5 (F2) and 2 of 5 (F1, 20 s approximation) (cell 24). |
| fig1n-artifact-linear | blocked (data_missing) | No rigid traces. Cell 27 is a flexible-electrode variant only. |
| figs1c-snr-over-weeks | blocked (data_missing) | No subject has weekly recordings. BH589 was recorded on two dates three months apart; every other raw-trace subject on one day (cell 4). |
| fig2i, fig2jl, fig2m, fig2no | blocked (data_missing) | These are simulation outputs. All assets are NWB recordings, which I confirmed on the archive. |
| fig7a-cell-type-sorting | blocked (data_missing) | Every units table has only `spike_times` (cell 7). No file has both units and raw traces (cells 7, 9). The archive metadata shows no waveform series. |
| fig4-cell-type-pattern, fig4a, figs3a, fig4efh, fig4ae, fig4bf, disc-30hz-delayed-dominant, fig4dh, fig5-dc-1300-factor, fig5-dc-1300-60-highest, fig5-dc-100, fig5-dc-pressure-factor, disc-dc-profile-shift, fig5cg, fig6-prf-factor, fi
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -80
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
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 199,240p docs/protocol.md; sed -n 483,830p docs/protocol.md
```

```
## Author

The workflow puts the paper under `paper/`, as for the reader. Read it to
understand the claims, their data and their figures. The claims file still
decides what is tested: do not change a claim's statement, expected values or
criterion. A method detail the claims file lacks is taken from the paper
(step 6).

**Time.** An author run is stopped five hours after it starts, and whatever
is not recorded by then is lost. The prompt says when the run started and the
time by which to finish. Check the clock (`date -u`) between steps. When that
time comes, stop analysing and finish: record each claim not yet tested as
blocked, `too_large` where the computation is what stopped it, saying how far
it got, then write the attempt record and run the entry's checks. A record
with some claims blocked for time is worth more than a run that is cut off.

### 1. Establish what can be tested

Do this before any analysis.

[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/ramachandran-2026-02.yaml; cat entries/ramachandran-2026/entry.yaml; wc -l entries/ramachandran-2026/nettfus.py; ls executed/ramachandran-2026/
```

```
schema_version: 3
id: ramachandran-2026-02
datasets:
- archive: dandi
  id: "001363"
  version: 0.260826.1943
  doi: 10.48324/dandi.001363/0.260826.1943
  relation: primary
paper: doi:10.1038/s41378-026-01391-1
date: 2026-12-14
entry: ramachandran-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 301 more lines not kept]
```

**Agent**

Read the report and the record. Now reading the notebook and helper.

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; python -c "
import json;nb=json.load(open('reproduce_ramachandran_2026.ipynb'))
for i,c in enumerate(nb['cells']):
  print('=====',i,c['cell_type'],c.get('metadata',{}).get('tags'));print(''.join(c['source']))
"
```

```
<persisted-output>
Output too large (29.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6e54643-af05-4729-91ad-3bb951af592d/tool-results/biwmukm01.txt

Preview (first 2KB):
===== 0 markdown None
# Ramachandran et al. (2026) on dandiset 001363

Paper: Ramachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026), "High pressure
transcranial focused ultrasound stimulation induces parameter-dependent cell-type specific effects",
Microsystems & Nanoengineering, doi:10.1038/s41378-026-01391-1. The claims file
(`claims/ramachandran-2026.yaml`) was written from the version of record (Europe PMC, PMC13402670) and its
supplement (41378_2026_1391_MOESM1_ESM.pdf).

Dataset: [DANDI:001363](https://dandiarchive.org/dandiset/001363/0.260826.1943), version 0.260826.1943
(doi:10.48324/dandi.001363/0.260826.1943). The paper cites the dandiset without a version. This is the only
published version, and the most recent one; the draft has the same 268 assets and was last modified at the
time of publication, so pinning it loses nothing.

This is a repeat attempt, made blind to the earlier one. Files are streamed from the archive; nothing is
written to disk.
[... 19 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6e54643-af05-4729-91ad-3bb951af592d/tool-results/biwmukm01.txt"
}
```

```
1	===== 0 markdown None
2	# Ramachandran et al. (2026) on dandiset 001363
3	
4	Paper: Ramachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026), "High pressure
5	transcranial focused ultrasound stimulation induces parameter-dependent cell-type specific effects",
6	Microsystems & Nanoengineering, doi:10.1038/s41378-026-01391-1. The claims file
7	(`claims/ramachandran-2026.yaml`) was written from the version of record (Europe PMC, PMC13402670) and its
8	supplement (41378_2026_1391_MOESM1_ESM.pdf).
9	
10	Dataset: [DANDI:001363](https://dandiarchive.org/dandiset/001363/0.260826.1943), version 0.260826.1943
11	(doi:10.48324/dandi.001363/0.260826.1943). The paper cites the dandiset without a version. This is the only
12	published version, and the most recent one; the draft has the same 268 assets and was last modified at the
13	time of publication, so pinning it loses nothing.
14	
15	This is a repeat attempt, made blind to the earlier one. Files are streamed from the archive; nothing is
16	written to disk.
17	
18	| Claim | Tested here |
19	|---|---|
20	| fig1-flexible-no-artifact, fig1m-vibration-peak, fig1n-artifact-linear | Blocked: the rigid-electrode recordings are not in the dandiset. The flexible half of the first two is reported. |
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
cat nettfus.py; cat README.md | head -50
```

```
"""Loading and response measures for dandiset 001363 (tFUS in rat S1 recorded with NET electrodes).

Ramachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026), Microsystems &
Nanoengineering, doi:10.1038/s41378-026-01391-1.

Files are streamed from the archive at the pinned version with remfile and h5py; nothing is
written to disk. The dandiset holds three kinds of file (see the notebook's data check):

- raw 32-channel traces at 24414.0625 Hz with a trials table and no units (5 subjects);
- sorted units (spike times only) with a trials table and no traces (7 subjects);
- sorted units (spike times only) with no trials table and no traces (6 subjects).

The stimulation parameters of a recording are written only in its NWB `identifier`, as
`<PRF Hz>_<n>_<input voltage>V` (or `control`). Where the parameters come from:

- PRF is the first field. The second field is the tone-burst duration (TBD) in microseconds in
  some files and the number of 1.5 MHz cycles per pulse in others: `1500_900_10V` gives a duty
  cycle (DC) of 135% if read as microseconds, and 90% as cycles. `parse_identifier` reads it as
  the unit that puts the DC on the set the dataset description names (0.6, 6, 30, 60 and 90%);
  only `1500_600` fits both (90% as microseconds, 60% as cycles), and is resolved by the rest of
[... 277 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,140p claims/ramachandran-2026.yaml
```

```
# Claims for Ramachandran, Gao, Lee, Zolotavin, Bray, Yeh, Wang, Luan, Xie, Yu & He (2026),
# "High pressure transcranial focused ultrasound stimulation induces parameter-dependent
# cell-type specific effects", Microsystems & Nanoengineering, doi:10.1038/s41378-026-01391-1.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-09, protocol as stated in docs/protocol.md (pilot-20).
#
# Text read. The version of record, open access, as served by Europe PMC (PMC13402670, JATS
# flattened to text): Abstract, Introduction, Results, figure legends, Discussion, Conclusion,
# Materials and methods. The supplement (41378_2026_1391_MOESM1_ESM.pdf, from the publisher)
# was read as extracted text; its pages 4, 5 and 7 (Supplementary Figures 2, 3 and 5) were also
# looked at as images, to see what the panels plot. No PDF of the main article was supplied,
# so Figures 1 to 7 were read only from their legends and the Results. The paper links no
# analysis code (it names "custom code" in MATLAB with the FieldTrip toolbox), so no code was
# read.
#
# Data the paper used, as it reports them (Materials and methods). Ten adult male Wistar rats
# (about 300 g), each chronically implanted with a 32-channel flexible nanoelectronic thread
# (NET) electrode in S1 (hemisphere not stated; ML -2.5 mm, AP -2 mm, depth 1 mm; 8 groups of 4
# contacts over 1 mm of shank), recorded under 2% isoflurane at least a week after surgery.
# tFUS from an H276 128-element random array (f0 1.5 MHz), 67 ms ultrasound duration, a
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;nb=json.load(open('executed/ramachandran-2026/reproduce_ramachandran_2026.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']!='code': continue
  print('=====',i,c.get('metadata',{}).get('tags'))
  for o in c.get('outputs',[]):
    if 'text' in o: print(''.join(o['text'])[:6000])
    elif 'data' in o and 'text/plain' in o['data']: print(''.join(o['data']['text/plain'])[:3000])
"
```

```
<persisted-output>
Output too large (31.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6e54643-af05-4729-91ad-3bb951af592d/tool-results/bev7mgep2.txt

Preview (first 2KB):
===== 1 None
Neural Spiking Data in the Rat Somatosensory Cortex Using a Flexible Electrode Responding to Transcranial Focused Ultrasound
version 0.260826.1943 | assets 268 | subjects 18 | bytes 181203344872
description: In this study, we investigate the neuronal response to transcranial focused ultrasound stimulation (tFUS) on the somatosensory cortex using a 128-element array transducer and a chronically implanted ultraflexible nanoelectric thread electrode. This flexible electrode allows us to study higher intensities of tFUS which are impossible with a rigid electrode due to the vibration artifacts that are created. Here we test 5 different levels of in situ ultrasound pressure including 100, 400, 700, 1000, and 1300 kPa. We then tested the effect of varying duty cycle while keeping the pulse repetition frequency (PRF) constant while using the highest peak-peak pressure (1300 kPa), testing duty cycles of 0.6%, 6%, 30%, 60%, and 90% while holding PRF at 1500 Hz. Finally we tested the effect of varying PRF while holding duty cycle constant, testing PRFs of 30, 300, 1500, 3000, and 4500 Hz with a duty cycle of 30%. In each of these, the fundamental frequency of ultrasound was 1500 kHz, and the ultrasound duration was 67 ms, with trials performed every 2 seconds, with a jitter of 10%. Each recording has 505 trials.  If you would use part of this dataset, please cite the following publication.  Sandhya Ramachandran, Huan Gao, Keunhyung Lee, Pavlo Zolotavin, Katherine Bray, Chih-Yu Yeh, Siyi Wang, Lan Luan, Chong Xie, Kai Yu, and Bin He: "High Pressure Transcranial Focused Ultrasound Stimulation Induces Parameter-Dependent Cell-Type Specific Effects,” Microsystems & Nanoengineering, 2026

===== 3 None
survey took 92 s

===== 4 ['sanity']

[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f6e54643-af05-4729-91ad-3bb951af592d/tool-results/bev7mgep2.txt"
}
```

```
1	===== 1 None
2	Neural Spiking Data in the Rat Somatosensory Cortex Using a Flexible Electrode Responding to Transcranial Focused Ultrasound
3	version 0.260826.1943 | assets 268 | subjects 18 | bytes 181203344872
4	description: In this study, we investigate the neuronal response to transcranial focused ultrasound stimulation (tFUS) on the somatosensory cortex using a 128-element array transducer and a chronically implanted ultraflexible nanoelectric thread electrode. This flexible electrode allows us to study higher intensities of tFUS which are impossible with a rigid electrode due to the vibration artifacts that are created. Here we test 5 different levels of in situ ultrasound pressure including 100, 400, 700, 1000, and 1300 kPa. We then tested the effect of varying duty cycle while keeping the pulse repetition frequency (PRF) constant while using the highest peak-peak pressure (1300 kPa), testing duty cycles of 0.6%, 6%, 30%, 60%, and 90% while holding PRF at 1500 Hz. Finally we tested the effect of varying PRF while holding duty cycle constant, testing PRFs of 30, 300, 1500, 3000, and 4500 Hz with a duty cycle of 30%. In each of these, the fundamental frequency of ultrasound was 1500 kHz, and the ultrasound duration was 67 ms, with trials performed every 2 seconds, with a jitter of 10%. Each recording has 505 trials.  If you would use part of this dataset, please cite the following publication.  Sandhya Ramachandran, Huan Gao, Keunhyung Lee, Pavlo Zolotavin, Katherine Bray, Chih-Yu Yeh, Siyi Wang, Lan Luan, Chong Xie, Kai Yu, and Bin He: "High Pressure Transcranial Focused Ultrasound Stimulation Induces Parameter-Dependent Cell-Type Specific Effects,” Microsystems & Nanoengineering, 2026
5	
6	===== 3 None
7	survey took 92 s
8	
9	===== 4 ['sanity']
10	Files by kind:
11	                                 files  subjects  gbytes
12	kind                                                    
13	A: raw traces, trials, no units     55         5   180.6
14	B: units, trial
[... 363 more lines not kept]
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
cd  sed -n 460,520p schemas/attempt.schema.json; grep -l "verifications:" attempts/*.yaml | head -3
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
cd  grep -n "verifications:" -A25 attempts/allen-2026-01.yaml | head -40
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
[... 6 more lines not kept]
```

**Agent**

Now I'll prototype the new checks against the data, starting with the raw-trace clock attributes.

**Agent calls Bash**

```bash
cd  ls -a entries/ramachandran-2026; ls ~/.cache 2>/dev/null | head; python -c "import h5py, remfile, pandas; print('ok')"; ls .venv* executed/ramachandran-2026 2>/dev/null
```

```
Exit code 2
.
..
.claude
README.md
entry.yaml
nettfus.py
reproduce_ramachandran_2026.ipynb
requirements.in
requirements.lock.txt
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import h5py, remfile, pandas; print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'h5py'
executed/ramachandran-2026:
reproduce_ramachandran_2026.ipynb
result.json
```

**Agent calls Bash**

```bash
cd  grep -n "venv\|def cmd_run\|uv " tools/entry.py | head -30; which uv
```

```
609:        if any(part in ("__pycache__", ".ipynb_checkpoints", ".venv") or part.endswith(".pyc") for part in rel.parts):
645:    venv = (output_dir / ".venv").resolve()
646:    python = venv / "bin" / "python"
650:    for cmd in (["uv", "venv", "--quiet", "--clear", "--python", python_of(entry_dir), str(venv)],
653:                [str(python), "-m", "ipykernel", "install", "--prefix", str(venv), "--name", kernel]):
667:            env={**os.environ, "JUPYTER_PATH": str(venv / "share" / "jupyter")})
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
```

**Agent calls Bash**

```bash
cd  uv venv --quiet --python 3.13 $TMPDIR/venv && uv pip install --quiet --python $TMPDIR/venv/bin/python -r entries/ramachandran-2026/requirements.lock.txt && echo done
```

```
done
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/t1.py <<'EOF'
import time, numpy as np, nettfus as nt
assets = nt.list_assets()
A = assets[assets.subject.isin(["BH589","BH625","BH627","BH633","BH643"])]
t=time.time()
for r in A.itertuples():
    f = nt.open_asset(r.asset_id)
    es = f["acquisition/ElectricalSeries"]
    st = es["starting_time"]
    d = es["data"]
    tr = f["intervals/trials/start_time"][:]
    print(r.path.split('/')[1][:40], f["identifier"][()].decode(), "t0", st[()], st.attrs.get("rate"), "conv", d.attrs.get("conversion"), "off", d.attrs.get("offset"), d.dtype, "dur %.1f"%(d.shape[0]/nt.FS_RAW), "trials %.1f-%.1f"%(tr[0], tr[-1]), "ts" in es)
print(time.time()-t)
EOF
$TMPDIR/venv/bin/python $TMPDIR/t1.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t1.py", line 1, in <module>
    import time, numpy as np, nettfus as nt
ModuleNotFoundError: No module named 'nettfus'
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t1.py
```

```
sub-BH643_ecephys.nwb BH643_4500_67_50V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 1019.5 trials 2.8-1001.9 False
sub-BH643_ses-20241220T182204_ecephys.nw BH643_1500_200_40V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 958.6 trials 0.7-958.6 False
sub-BH643_ses-20241220T174647_ecephys.nw BH643_1500_200_50V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 1009.2 trials 4.2-1002.3 False
sub-BH643_ses-20241220T195303_ecephys.nw BH643_4500_67_50V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 1019.5 trials 2.8-1001.9 False
sub-BH643_ses-20241220T180423_ecephys.nw BH643_1500_200_10V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 1019.2 trials 2.0-996.1 False
sub-BH643_ses-20241220T184135_ecephys.nw BH643_1500_200_20V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 1008.6 trials 6.0-1001.5 False
sub-BH643_ses-20241220T192930_ecephys.nw BH643_30_15000_50V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 100.0 trials 8.6-98.3 False
sub-BH643_ses-20241220T185844_ecephys.nw BH643_1500_200_30V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 1224.1 trials 7.0-1009.9 False
sub-BH643_ses-20241220T201136_ecephys.nw BH643_300_1500_50V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 1004.8 trials 2.7-1001.2 False
sub-BH643_ses-20241220T204916_ecephys.nw BH643_1500_40_50V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 1004.5 trials 2.2-1001.5 False
sub-BH643_ses-20241220T203059_ecephys.nw BH643_3000_100_50V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 1000.2 trials 2.6-997.5 False
sub-BH643_ses-20241220T210707_ecephys.nw BH643_1500_400_50V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 1005.5 trials 5.0-1001.1 False
sub-BH643_ses-20241220T212436_ecephys.nw BH643_1500_4_50V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 1002.5 trials 1.9-998.9 False
sub-BH643_ses-20241220T214216_ecephys.nw BH643_1500_600_50V t0 0.0 24414.0625 conv 1.0 off 0.0 float32 dur 1001.9 trials 3.4-997.8 False
sub-BH625_ses-20241206T171750_ecephys.nw BH625_1500_200_40 t0 0.0 24414.0625 conv 1.0 off 0.0 float32
[... 41 more lines not kept]
```

**Agent**

The raw-trace files all have `starting_time` 0, `conversion` 1 and `offset` 0, so the sample indexing was right. Next, the unit-quality check on the rigid-labelled files.

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/t2.py <<'EOF'
import time, numpy as np, pandas as pd, nettfus as nt
from concurrent.futures import ThreadPoolExecutor
assets = nt.list_assets()
B = assets[assets.subject.isin(["BH670","BH671","BH672","BH673","BH674","BH675","BH680","BH677"])]
t=time.time()
with ThreadPoolExecutor(8) as ex:
    L = list(ex.map(lambda a: (a, nt.load_units(a)), B.asset_id))
print("load", time.time()-t)
def coinc(units, onsets, window, delta):
    # spikes of all units in the windows, labelled
    ts, lab = [], []
    for i,u in enumerate(units):
        u=np.sort(u)
        if len(onsets):
            m = np.zeros(len(u),bool)
            for s in onsets:
                a,b=np.searchsorted(u,[s+window[0],s+window[1]]); m[a:b]=True
            u=u[m]
        ts.append(u); lab.append(np.full(len(u),i))
    ts=np.concatenate(ts); lab=np.concatenate(lab); o=np.argsort(ts,kind="stable"); ts=ts[o]; lab=lab[o]
    # for each spike, any spike of another unit within delta: check neighbours
    hit=np.zeros(len(ts),bool); exact=np.zeros(len(ts),bool)
    for k in range(1,20):
        d=ts[k:]-ts[:-k]; diff=lab[k:]!=lab[:-k]
        c=(d<=delta)&diff
        hit[k:]|=c; hit[:-k]|=c
        e=(d==0)&diff; exact[k:]|=e; exact[:-k]|=e
        if not (d<=delta).any(): break
    return len(ts), hit.mean() if len(ts) else np.nan, exact.mean() if len(ts) else np.nan
rows=[]
for a,(units,start,stop) in L:
    p = B.set_index("asset_id").loc[a]
    isi=[np.diff(np.sort(u)) for u in units]
    viol=np.array([np.mean(x<0.001) if len(x) else np.nan for x in isi])
    dup=np.array([np.mean(x==0) if len(x) else np.nan for x in isi])
    tsr = np.sort(np.concatenate(units))
    nall, call, eall = coinc(units, np.array([]), None, 50e-6)
    if len(start):
        nb, cb, eb = coinc(units, start, (-0.5,0), 50e-6)
        nt_, ct, et = coinc(units, start, (0,0.067), 50e-6)
    else: nb=cb=eb=nt_=ct=et=np.nan
    res = np.unique(np.round(np.diff(np.unique(tsr))[:2000]*nt.FS_RAW,3))[:5]
    rows.append(dict(subject=p.subject, path=p.path[-30:], units=len(units), isi_viol_med=np.nanmedian(viol), units_viol_gt1pct=int((viol>0.01).sum()), dup_isi=np.nanmax(dup), coinc_all=call, exact_all=eall, coinc_base=cb, coinc_tl=ct, exact_tl=et, res=res))
df=pd.DataFrame(rows)
pd.set_option("display.width",250); pd.set_option("display.max_rows",400)
print(df.round(4).to_string())
print(time.time()-t)
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t2.py 2>&1 | tail -170
```

```
load 121.01512122154236
    subject                            path  units  isi_viol_med  units_viol_gt1pct  dup_isi  coinc_all  exact_all  coinc_base  coinc_tl  exact_tl                        res
0     BH670  es-20250505T131700_ecephys.nwb     32           0.0                  0      0.0     0.0926     0.0392      0.0974    0.1091    0.0471  [1.0, 2.0, 3.0, 4.0, 5.0]
1     BH670  es-20250505T132800_ecephys.nwb     34           0.0                  0      0.0     0.0946     0.0410      0.0510    0.0656    0.0280  [1.0, 2.0, 3.0, 4.0, 5.0]
2     BH670  es-20250505T133400_ecephys.nwb     28           0.0                  0      0.0     0.0921     0.0402      0.0363    0.1113    0.0465  [1.0, 2.0, 3.0, 4.0, 5.0]
3     BH670  es-20250505T134500_ecephys.nwb     30           0.0                  0      0.0     0.0894     0.0406      0.0703    0.1034    0.0489  [1.0, 2.0, 3.0, 4.0, 5.0]
4     BH670  es-20250505T140600_ecephys.nwb     26           0.0                  0      0.0     0.0687     0.0302      0.0713    0.0650    0.0327  [1.0, 2.0, 3.0, 4.0, 5.0]
5     BH670  es-20250505T141700_ecephys.nwb     33           0.0                  0      0.0     0.1549     0.0767      0.0496    0.1685    0.0765  [1.0, 2.0, 3.0, 4.0, 5.0]
6     BH670  es-20250505T142600_ecephys.nwb     30           0.0                  0      0.0     0.1519     0.0760      0.0617    0.0620    0.0332  [1.0, 2.0, 3.0, 4.0, 5.0]
7     BH670  es-20250505T143500_ecephys.nwb     26           0.0                  0      0.0     0.1092     0.0539      0.1179    0.1156    0.0544  [1.0, 2.0, 3.0, 4.0, 5.0]
8     BH670  es-20250505T144100_ecephys.nwb     28           0.0                  0      0.0     0.1661     0.0839      0.0790    0.1109    0.0562  [1.0, 2.0, 3.0, 4.0, 5.0]
9     BH670  es-20250510T121500_ecephys.nwb     23           0.0                  0      0.0     0.1181     0.0590      0.1083    0.0943    0.0507  [1.0, 2.0, 3.0, 4.0, 5.0]
10    BH670  es-20250510T122700_ecephys.nwb     26           0
[... 133 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/t3.py <<'EOF'
import time, numpy as np, pandas as pd, nettfus as nt
assets = nt.list_assets()
def coincidence(units, delta, shifts=None):
    ts = np.concatenate([np.sort(u) + (0 if shifts is None else shifts[i]) for i, u in enumerate(units)])
    lab = np.concatenate([np.full(len(u), i) for i, u in enumerate(units)])
    o = np.argsort(ts, kind="stable"); ts, lab = ts[o], lab[o]
    hit = np.zeros(len(ts), bool); n = len(units); pair = np.zeros((n, n))
    k = 1
    while k < len(ts):
        d = ts[k:] - ts[:-k]
        close = d <= delta
        if not close.any(): break
        c = close & (lab[k:] != lab[:-k])
        hit[k:] |= c; hit[:-k] |= c
        np.add.at(pair, (lab[:-k][c], lab[k:][c]), 1)
        k += 1
    pair = pair + pair.T
    nsp = np.array([len(u) for u in units])
    share = pair / np.maximum(np.minimum.outer(nsp, nsp), 1)
    np.fill_diagonal(share, 0)
    return hit.mean(), share
for path in ["sub-BH670/sub-BH670_ses-20250512T234700_ecephys.nwb", "sub-BH675/sub-BH675_ses-20250717T214400_ecephys.nwb","sub-BH680/sub-BH680_ses-20250626T172600_ecephys.nwb", "sub-BH673/sub-BH673_ses-20250604T142200_ecephys.nwb"]:
    a = assets.set_index("path").loc[path, "asset_id"]
    units, start, stop = nt.load_units(a)
    isis = np.concatenate([np.diff(np.sort(u)) for u in units])
    mins = [np.diff(np.sort(u)).min() for u in units if len(u)>1]
    print(path, len(units), "min ISI (samples) per unit:", np.round(np.percentile(np.array(mins)*nt.FS_RAW,[0,50,100]),2), "isi<1ms", (isis<0.001).sum(), "<2ms", (isis<0.002).mean().round(4))
    rng = np.random.default_rng(0)
    t=time.time()
    f, sh = coincidence(units, 1.01/nt.FS_RAW)
    fs, shs = coincidence(units, 1.01/nt.FS_RAW, rng.uniform(0.01,0.05,len(units))*rng.choice([-1,1],len(units)))
    print(" coinc", round(f,4), "shifted", round(fs,4), "pairs share>0.5", int((np.triu(sh)>0.5).sum()), "max share", sh.max().round(3), "shifted max", shs.max().round(3), time.time()-t)
    iu = np.dstack(np.unravel_index(np.argsort(-np.triu(sh), axis=None)[:5], sh.shape))[0]
    print(" top pairs", [(i,j,round(sh[i,j],3), len(units[i]), len(units[j])) for i,j in iu])
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t3.py 2>&1
```

```
sub-BH670/sub-BH670_ses-20250512T234700_ecephys.nwb 36 min ISI (samples) per unit: [31. 32. 33.] isi<1ms 0 <2ms 0.02
 coinc 0.1503 shifted 0.0227 pairs share>0.5 0 max share 0.197 shifted max 0.015 0.02296757698059082
 top pairs [(np.int64(3), np.int64(9), np.float64(0.197), 4476, 1795), (np.int64(9), np.int64(30), np.float64(0.153), 1795, 4946), (np.int64(11), np.int64(17), np.float64(0.144), 3139, 4319), (np.int64(19), np.int64(20), np.float64(0.105), 3246, 7011), (np.int64(13), np.int64(17), np.float64(0.096), 5043, 4319)]
sub-BH675/sub-BH675_ses-20250717T214400_ecephys.nwb 64 min ISI (samples) per unit: [31. 32. 42.] isi<1ms 0 <2ms 0.0098
 coinc 0.3734 shifted 0.0366 pairs share>0.5 0 max share 0.451 shifted max 0.011 0.0726473331451416
 top pairs [(np.int64(49), np.int64(59), np.float64(0.451), 4312, 7995), (np.int64(50), np.int64(62), np.float64(0.427), 8340, 4477), (np.int64(53), np.int64(62), np.float64(0.413), 8379, 4477), (np.int64(54), np.int64(59), np.float64(0.4), 5591, 7995), (np.int64(35), np.int64(40), np.float64(0.393), 9503, 5614)]
sub-BH680/sub-BH680_ses-20250626T172600_ecephys.nwb 64 min ISI (samples) per unit: [31. 32. 35.] isi<1ms 0 <2ms 0.1423
 coinc 0.4254 shifted 0.2159 pairs share>0.5 2 max share 0.591 shifted max 0.029 0.18239521980285645
 top pairs [(np.int64(25), np.int64(51), np.float64(0.591), 40618, 40900), (np.int64(24), np.int64(50), np.float64(0.527), 43360, 43111), (np.int64(5), np.int64(13), np.float64(0.145), 44238, 44855), (np.int64(17), np.int64(47), np.float64(0.134), 40810, 45112), (np.int64(5), np.int64(63), np.float64(0.116), 44238, 47870)]
sub-BH673/sub-BH673_ses-20250604T142200_ecephys.nwb 28 min ISI (samples) per unit: [31. 32. 34.] isi<1ms 0 <2ms 0.0131
 coinc 0.1205 shifted 0.0163 pairs share>0.5 0 max share 0.446 shifted max 0.015 0.015257120132446289
 top pairs [(np.int64(21), np.int64(24), np.float64(0.446), 916, 758), (np.int64(2), np.int64(21), np.float64(0.424), 582, 916), (np.int64(0), np.int64(4), np.float64(0
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
date -u
```

```
Mon Dec 14 05:20:27 UTC 2026
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/t4.py <<'EOF'
import time, numpy as np, nettfus as nt
assets = nt.list_assets()
a = assets[assets.path.str.contains("BH627_ses-20250124T201257")].asset_id.iloc[0]
f = nt.open_asset(a)
start = f["intervals/trials/start_time"][:]
d = f["acquisition/ElectricalSeries/data"]
for secs in (20, 100):
    t=time.time()
    i0 = int(start[20]*nt.FS_RAW)
    x = d[i0:i0+int(secs*nt.FS_RAW), :]
    t1=time.time()-t
    r = nt.peak_ratio(*nt.amplitude_spectrum(x.astype(float)))
    print(secs, "read %.1f s, total %.1f s"%(t1, time.time()-t), "ratio", round(r,2))
# chunked whole recording: mean of 20 s spectra
t=time.time()
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t4.py 2>&1
```

```
20 read 1.3 s, total 2.7 s ratio 3.99
100 read 5.9 s, total 14.6 s ratio 4.19
```

**Agent calls Bash**

```bash
cd  free -g; nproc; grep -rn -i "limit" docs/protocol.md | grep -i -E "minute|hour|notebook" | head
```

```
total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           3          14
Swap:              2           0           2
4
450:  notebook limit, over the time left (see "Time" above), or over 12 GB of
```

**Agent calls Bash**

```bash
cd  sed -n 440,470p docs/protocol.md
```

```
2026-11-06 an author run was killed nine times this way, each time on its
  full run, by a helper that read four sequencing libraries at once into
  lists of lines. The runner now ends the largest Python process when
  almost no memory is free: a command that stops with `Terminated` or
  `Killed` was using too much, so read less at once before running it again.
- **Develop on a subset.** Build and debug each analysis on one or two
  sessions, or a few units, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
  notebook limit, over the time left (see "Time" above), or over 12 GB of
  memory, record the claim as blocked, `too_large`, with the estimate, and do
  not run it. To survey the dataset, read each file's
  metadata and array shapes, not its data.

The notebook has these parts, in this order:

1. **Header.** The paper, the dataset and version, the text the claims file
   was written from, and a table of the claims saying which are tested and which blocked.
2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
[... 11 more lines not kept]
```

**Agent**

The verifier's concerns about F1 can be settled by computing the claims file's actual reading (the whole recording) instead of a 20 s stretch. Timing that on one file:

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/t5.py <<'EOF'
import time, resource, numpy as np, nettfus as nt
def whole_spectrum(d, fs=nt.FS_RAW, chunk=2_000_000):
    n, nch = d.shape
    x = np.empty((n, nch), np.float32)
    for i in range(0, n, chunk):
        x[i:i + chunk] = d[i:i + chunk, :]
    amp = np.zeros(n // 2 + 1)
    for c in range(nch):
        y = x[:, c].astype(np.float64); y -= y.mean()
        amp += np.abs(np.fft.rfft(y)) / n * 2
    return np.fft.rfftfreq(n, 1 / fs), amp / nch
assets = nt.list_assets()
a = assets[assets.path.str.contains("BH627_ses-20250124T201257")].asset_id.iloc[0]
f = nt.open_asset(a)
t=time.time()
fr, amp = whole_spectrum(f["acquisition/ElectricalSeries/data"])
print("whole", round(nt.peak_ratio(fr, amp),2), "%.0f s"%(time.time()-t), "maxrss GB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t5.py 2>&1
```

```
whole 3.82 649 s maxrss GB 5.168004
```

**Agent**

The whole recording took 11 minutes for one file, almost all of it in numpy's FFT on a length with large prime factors. Trying scipy's FFT with zero padding to a fast length:

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/t6.py <<'EOF'
import time, resource, numpy as np, nettfus as nt
from scipy import fft as sfft
def whole_spectrum(d, fs=nt.FS_RAW, chunk=2_000_000):
    n, nch = d.shape
    x = np.empty((n, nch), np.float32)
    t=time.time()
    for i in range(0, n, chunk):
        x[i:i + chunk] = d[i:i + chunk, :]
    print("read %.0f s"%(time.time()-t))
    m = sfft.next_fast_len(n, real=True)
    amp = np.zeros(m // 2 + 1)
    for c in range(nch):
        y = x[:, c].astype(np.float64); y -= y.mean()
        amp += np.abs(sfft.rfft(y, m, workers=4)) / n * 2
    return sfft.rfftfreq(m, 1 / fs), amp / nch
assets = nt.list_assets()
a = assets[assets.path.str.contains("BH627_ses-20250124T201257")].asset_id.iloc[0]
f = nt.open_asset(a)
t=time.time()
fr, amp = whole_spectrum(f["acquisition/ElectricalSeries/data"])
print("whole", round(nt.peak_ratio(fr, amp),3), "%.0f s"%(time.time()-t), "maxrss GB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6)
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t6.py 2>&1
```

```
read 59 s
whole 3.683 79 s maxrss GB 5.386472
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; python - <<'EOF'
import re
p='nettfus.py'; s=open(p).read()
s=s.replace('''- Response windows, baseline and PSTH bin: claims file header (Response), from Materials and
  methods, Electrophysiology, paragraph 3, and the Figure 7 legend.
"""''','''- Series (`series_of`): the Methods (Ultrasound setup and experimental design) give the pressure
  series at PRF 1500 Hz, 30% DC (TBD 200 us), and the DC series as TBD 4, 40, 200 and 400 us (DC
  0.6, 6, 30 and 60%); 90% DC, in the dataset description and the files, is in no series here.
  The 1500 Hz, 30% DC, 100 kPa condition was recorded twice in the kind B subjects: as
  `1500_200_10V` with the pressure series, and as `1500_300_10V` (cycles) on the days of the
  100 kPa DC and PRF series, whose files are all written in cycles. Each file is put in the
  series recorded with it: `1500_200_10V` in the pressure series only, `1500_300_10V` in the
  100 kPa DC and PRF series only (an assumption; the notebook prints the dates).
- Response windows, baseline and PSTH bin: claims file header (Response), from Materials and
  methods, Electrophysiology, paragraph 3, and the Figure 7 legend.
"""''')
s=s.replace('''from concurrent.futures import ThreadPoolExecutor

import h5py''','''from concurrent.futures import ThreadPoolExecutor

import h5py''')
s=s.replace('''import requests
''','''import requests
from scipy import fft as sfft
''')
s=s.replace('''DC_SET = (0.6, 6.0, 30.0, 60.0, 90.0)  # dataset description''','''DC_SET = (0.6, 6.0, 30.0, 60.0, 90.0)  # dataset description
DC_SERIES = (0.6, 6.0, 30.0, 60.0)     # Methods: the DC series (TBD 4, 40, 200, 400 us)''')
s=s.replace('''        out["raw_unit"] = _str(es["data"].attrs["unit"])''','''        out["raw_unit"] = _str(es["data"].attrs["unit"])
        out["raw_t0"] = float(es["starting_time"][()])
        out["raw_conversion"] = float(es["data"].attrs.get("conversion", 1.0))
        out["raw_offset"] = float(es["data"].attrs.get("offset", 0.0))''')
old_series = s[s.index('def series_of'):s.index('def load_units')]
new_series='''def series_of(p: dict) -> list[str]:
    """The paper's series (Figure 3A to 3C) a recording belongs to; a sham belongs to none here.
    See the module docstring for the 100 kPa, 1500 Hz, 30% DC files and for 90% DC."""
    if p["sham"]:
        return []
    out = []
    prf, dc, kpa = p["prf"], p["dc"], p["kpa"]
    shared_100 = prf == 1500 and dc == 30 and kpa == 100
    if prf == 1500 and dc == 30 and kpa == kpa and not (shared_100 and p["field2_unit"] != "us"):
        out.append("pressure_1500Hz")
    if prf == 30 and dc == 0.6 and kpa == kpa:
        out.append("pressure_30Hz")
    if shared_100 and p["field2_unit"] == "us":
        return out
    if prf == 1500 and kpa in (1300, 100) and dc in DC_SERIES:
        out.append(f"dc_{int(kpa)}kPa")
    if dc == 30 and kpa in (1300, 100) and prf in (30, 300, 1500, 3000, 4500):
        out.append(f"prf_{int(kpa)}kPa")
    return out


'''
s=s.replace(old_series,new_series)
s=s.replace('''def raw_windows(f: h5py.File, onsets: np.ndarray, window: tuple[float, float]) -> np.ndarray:
    """Raw trace segments (trials x samples x channels, volts) around each onset."""
    d = f["acquisition/ElectricalSeries/data"]
    n = int(round((window[1] - window[0]) * FS_RAW))
    out = []
    for s in onsets:
        i = int(round((s + window[0]) * FS_RAW))
        if i >= 0 and i + n <= d.shape[0]:
            out.append(d[i:i + n, :])
    return np.asarray(out, dtype=np.float64)''','''def raw_windows(f: h5py.File, onsets: np.ndarray, window: tuple[float, float]) -> np.ndarray:
    """Raw trace segments (trials x samples x channels, volts) around each onset, on the
    ElectricalSeries clock (starting_time, rate) and scaled by its conversion and offset."""
    es = f["acquisition/ElectricalSeries"]
    d = es["data"]
    t0, rate = float(es["starting_time"][()]), float(es["starting_time"].attrs["rate"])
    conv, off = float(d.attrs.get("conversion", 1.0)), float(d.attrs.get("offset", 0.0))
    n = int(round((window[1] - window[0]) * rate))
    out = []
    for s in onsets:
        i = int(round((s + window[0] - t0) * rate))
        if i >= 0 and i + n <= d.shape[0]:
            out.append(d[i:i + n, :])
    return np.asarray(out, dtype=np.float64) * conv + off''')
s=s.replace('''def peak_ratio(''','''def whole_spectrum(d, fs: float = FS_RAW, chunk: int = 2_000_000) -> tuple[np.ndarray, np.ndarray]:
    """amplitude_spectrum of a whole recording (samples x channels), one channel at a time. The
    recording is cut to the largest length at most its own for which the FFT is fast (it drops
    well under 0.01% of samples at the end); zero padding would change the bins compared."""
    n, nch = d.shape
    m = n
    while sfft.next_fast_len(m, real=True) != m:
        m -= 1
    x = np.empty((m, nch), np.float32)
    for i in range(0, m, chunk):
        x[i:min(i + chunk, m)] = d[i:min(i + chunk, m), :]
    amp = np.zeros(m // 2 + 1)
    for c in range(nch):
        y = x[:, c].astype(np.float64)
        y -= y.mean()
        amp += np.abs(sfft.rfft(y, workers=4)) / m * 2
    return sfft.rfftfreq(m, 1 / fs), amp / nch


def coincidence(units: list[np.ndarray], delta: float, onsets: np.ndarray | None = None,
                window: tuple[float, float] | None = None,
                shifts: np.ndarray | None = None) -> tuple[float, np.ndarray]:
    """Spikes of different units of one file that fall within `delta` s of each other.

    Returns the fraction of spikes with a spike of another unit within delta, and the matrix of
    shared spikes per unit pair as a fraction of the smaller unit's spike count. With onsets and
    window, only the spikes in [onset + window[0], onset + window[1]) count. `shifts` (s, one per
    unit) moves each unit's train, which keeps its rate and destroys fine synchrony (chance)."""
    trains = []
    for i, u in enumerate(units):
        u = np.sort(u) + (0.0 if shifts is None else shifts[i])
        if onsets is not None:
            keep = np.zeros(len(u), bool)
            for s in onsets:
                a, b = np.searchsorted(u, [s + window[0], s + window[1]])
                keep[a:b] = True
            u = u[keep]
        trains.append(u)
    ts = np.concatenate(trains)
    lab = np.concatenate([np.full(len(u), i) for i, u in enumerate(trains)])
    o = np.argsort(ts, kind="stable")
    ts, lab = ts[o], lab[o]
    hit = np.zeros(len(ts), bool)
    pair = np.zeros((len(units), len(units)))
    k = 1
    while k < len(ts):
        close = ts[k:] - ts[:-k] <= delta
        if not close.any():
            break
        c = close & (lab[k:] != lab[:-k])
        hit[k:] |= c
        hit[:-k] |= c
        np.add.at(pair, (lab[:-k][c], lab[k:][c]), 1)
        k += 1
    pair = pair + pair.T
    nsp = np.array([len(u) for u in trains])
    share = pair / np.maximum(np.minimum.outer(nsp, nsp), 1)
    np.fill_diagonal(share, 0)
    return (float(hit.mean()) if len(ts) else np.nan), share


def peak_ratio(''')
open(p,'w').write(s)
EOF
grep -n "DC_SERIES\|raw_t0\|def whole\|def coinc\|shared_100" nettfus.py
```

```
60:DC_SERIES = (0.6, 6.0, 30.0, 60.0)     # Methods: the DC series (TBD 4, 40, 200, 400 us)
116:        out["raw_t0"] = float(es["starting_time"][()])
169:    shared_100 = prf == 1500 and dc == 30 and kpa == 100
170:    if prf == 1500 and dc == 30 and kpa == kpa and not (shared_100 and p["field2_unit"] != "us"):
174:    if shared_100 and p["field2_unit"] == "us":
176:    if prf == 1500 and kpa in (1300, 100) and dc in DC_SERIES:
275:def whole_spectrum(d, fs: float = FS_RAW, chunk: int = 2_000_000) -> tuple[np.ndarray, np.ndarray]:
294:def coincidence(units: list[np.ndarray], delta: float, onsets: np.ndarray | None = None,
```

**Agent**

Checking the paper passage I cite for the series definitions:

**Agent calls Bash**

```bash
cd  grep -n -i "tone burst\|TBD\|duty cycle of\|sham\|same day\|random order" paper/*.txt | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  awk 'NR>=125 && NR<=141 && length($0)<120' paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; python - <<'EOF'
p='nettfus.py'; s=open(p).read()
old='''- Series (`series_of`): the Methods (Ultrasound setup and experimental design) give the pressure
  series at PRF 1500 Hz, 30% DC (TBD 200 us), and the DC series as TBD 4, 40, 200 and 400 us (DC
  0.6, 6, 30 and 60%); 90% DC, in the dataset description and the files, is in no series here.
  The 1500 Hz, 30% DC, 100 kPa condition was recorded twice in the kind B subjects: as
  `1500_200_10V` with the pressure series, and as `1500_300_10V` (cycles) on the days of the
  100 kPa DC and PRF series, whose files are all written in cycles. Each file is put in the
  series recorded with it: `1500_200_10V` in the pressure series only, `1500_300_10V` in the
  100 kPa DC and PRF series only (an assumption; the notebook prints the dates).'''
new='''- Series (`series_of`): the Methods (Ultrasound setup and experimental design, paragraphs 2 and
  3) give the pressure series at PRF 1500 Hz, 30% DC (TBD 200 us), and the DC series as TBD 4,
  40, 200 and 400 us (DC 0.6, 6, 30 and 60%); 90% DC, in the dataset description and the files,
  is in no series here. They add that "each of these series of 5 recordings were performed on
  the same day". The 1500 Hz, 30% DC, 100 kPa condition was recorded twice in some subjects: as
  `1500_200_10V` with the pressure series, and as `1500_300_10V` (cycles) with the 100 kPa DC
  and PRF series, whose files are all written in cycles. Each file is put in the series
  recorded with it: `1500_200_10V` in the pressure series only, `1500_300_10V` in the 100 kPa DC
  and PRF series only (an assumption; the notebook prints the dates).'''
assert old in s; s=s.replace(old,new); open(p,'w').write(s)
EOF
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; PYTHONPATH=. $TMPDIR/venv/bin/python -c "
import nettfus as nt
for i in ['1500_200_10V','1500_300_10V','1500_200_50V','1500_600_50V','1500_900_10V','1500_600_10V','30_300_10V','4500_67_50V','4500_100_50V','BH589_1500_200_67_50V','30_15000_10V']:
    p=nt.parse_identifier(i); print(i, p['dc'], p['kpa'], nt.series_of(p))
"
```

```
1500_200_10V 30.0 100 ['pressure_1500Hz']
1500_300_10V 30.0 100 ['dc_100kPa', 'prf_100kPa']
1500_200_50V 30.0 1300 ['pressure_1500Hz', 'dc_1300kPa', 'prf_1300kPa']
1500_600_50V 90.0 1300 []
1500_900_10V 90.0 100 []
1500_600_10V 60.0 100 ['dc_100kPa']
30_300_10V 0.6 100 ['pressure_30Hz']
4500_67_50V 30.1 1300 []
4500_100_50V 30.0 1300 ['prf_1300kPa']
BH589_1500_200_67_50V 30.0 1300 ['pressure_1500Hz', 'dc_1300kPa', 'prf_1300kPa']
30_15000_10V 30.0 100 ['prf_100kPa']
```

**Agent**

Series assignment now behaves as intended. Next, the notebook edits.

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/edit_nb.py <<'PYEOF'
import json
p='reproduce_ramachandran_2026.ipynb'
nb=json.load(open(p))
C=nb['cells']
def src(i): return ''.join(C[i]['source'])
def setsrc(i, s): C[i]['source']=s.splitlines(keepends=True)
def code(s, tags=None):
    return {"cell_type":"code","execution_count":None,"metadata":({"tags":tags} if tags else {}),"outputs":[],"source":s.splitlines(keepends=True)}
def md(s): return {"cell_type":"markdown","metadata":{},"source":s.splitlines(keepends=True)}

# cell 2
setsrc(2, src(2).rstrip()+'''
`nt.series_of` puts each file in the paper's series (Methods, Ultrasound setup and experimental design,
paragraphs 2 and 3): 90% DC is in no series, and the 1500 Hz, 30% DC, 100 kPa condition, recorded twice in some
subjects, goes to the series recorded with it (see the helper's docstring; an assumption).
''')
# cell 4: raw clock attributes
setsrc(4, src(4).rstrip()+'''
print("raw traces: starting_time", sorted(raw.raw_t0.unique()), "s, conversion", sorted(raw.raw_conversion.unique()),
      ", offset", sorted(raw.raw_offset.unique()))
''')
# cell 5: dates per series
setsrc(5, src(5).rstrip()+'''
print()
print("Recording dates of each series in kind B (subject: dates):")
for s in ["pressure_1500Hz", "pressure_30Hz", "dc_1300kPa", "dc_100kPa", "prf_1300kPa", "prf_100kPa"]:
    sub = B[B.series.str.contains(s)]
    print(f"  {s}:", "; ".join(f"{k} {','.join(sorted({d[:10] for d in v}))}" for k, v in sub.groupby("subject").session_start))
print("90% DC files (in no series):", int((B.dc == 90).sum()))
''')
# cell 14 markdown: trials
setsrc(14, src(14).replace("""For every file of kind B, the response of each unit is its rate in the time-locked (0 to 67 ms) and delayed
(201 to 268 ms) windows as a percent of its rate in the 0.5 s before the trial start (reading W1 of the claims
file).""","""For every file of kind B, the response of each unit is its rate in the time-locked (0 to 67 ms) and delayed
(201 to 268 ms) windows as a percent of its rate in the 0.5 s before the trial start (reading W1 of the claims
file), over the first 500 trials (reading T1). No kind B file has 505 trials (reading T2); the change from using
all trials of the files with 501 or 502 is printed. The 15 files with fewer than 500 trials use all they have."""))
s15=src(15)
s15=s15.replace("""    R = nt.unit_responses(units, start)
    Rs = nt.unit_responses(units, start + 1.0)""","""    R = nt.unit_responses(units, start[:500])
    Rs = nt.unit_responses(units, start[:500] + 1.0)
    t2_change = (nt.unit_responses(units, start).time_locked - R.time_locked).abs().max() if len(start) > 500 else np.nan""")
s15=s15.replace("""    rows.append(dict(subject=r.subject,""","""    rows.append(dict(path=r.path, subject=r.subject,""")
s15=s15.replace("""spikes_tl=len(ph)))""","""spikes_tl=len(ph), t2_change=t2_change))""")
s15=s15.replace("""    R = R.assign(path=r.path, subject=r.subject,""","""    R = R.assign(path=r.path, subject=r.subject, date=r.session_start[:10],""")
s15=s15.replace("""print(perfile.drop(columns=["series"]).round(2).to_string())""","""print("files with fewer than 500 trials:", int((perfile.trials < 500).sum()), "| with more than 500:", int((perfile.trials > 500).sum()),
      "| largest change of a unit's time-locked response with all trials (T2) in those: %.2f points" % perfile.t2_change.max())
print(perfile.drop(columns=["series", "path", "t2_change"]).round(2).to_string())""")
setsrc(15, s15)

# new cells after 20
units_md = md("""### Units of kinds B and C: one unit per neuron?

The pulse locking above may mean that some sorted spikes are artifacts. Units per file, the shortest
inter-spike interval of each unit, and the spikes that two units of the same file share are checked here.
Two spikes are shared when they fall on the same or the next sample (41 us at 24414 Hz). Chance is the same
count with each unit's train moved by its own random 10 to 50 ms (seed 0), which keeps rates and destroys fine
synchrony. For kind B, the share is also given in the baseline (-0.5 to 0 s) and time-locked windows.""")
units_code = code("""T4 = time.time()
with ThreadPoolExecutor(8) as ex:
    loaded_c = {p: (u, s, e) for p, u, s, e in ex.map(load, list(C_.itertuples()))}
print("units per file, kind B:", B.n_units.value_counts().sort_index().to_dict())
print("units per file, kind C:", C_.n_units.value_counts().sort_index().to_dict())
DELTA = 1.01 / nt.FS_RAW
rng = np.random.default_rng(0)
rows, min_isi = [], []
for r in pd.concat([B, C_]).itertuples():
    units, start, _ = loaded[r.path] if r.path in loaded else loaded_c[r.path]
    min_isi += [np.diff(np.sort(u)).min() for u in units if len(u) > 1]
    shared, share = nt.coincidence(units, DELTA)
    shifts = rng.uniform(0.01, 0.05, len(units)) * rng.choice([-1, 1], len(units))
    shared_ch, share_ch = nt.coincidence(units, DELTA, shifts=shifts)
    row = dict(path=r.path, kind=r.kind[0], subject=r.subject, identifier=r.identifier, kpa=r.kpa, units=len(units), shared=shared,
               shared_chance=shared_ch, max_pair=share.max(), max_pair_chance=share_ch.max(), pairs_over_30pct=int((np.triu(share) > 0.3).sum()))
    if len(start):
        row["shared_base"] = nt.coincidence(units, DELTA, start[:500], nt.BASELINE)[0]
        row["shared_tl"] = nt.coincidence(units, DELTA, start[:500], nt.TIME_LOCKED)[0]
    rows.append(row)
uq = pd.DataFrame(rows).merge(perfile[["path", "vs_tl", "sham", "prf"]], on="path", how="left")
min_isi = np.array(min_isi) * 1e3
print("shortest inter-spike interval of a unit: %.3f ms (min), %.3f ms (median), %.3f ms (max), over %d units; units with one under 1 ms: %d"
      % (min_isi.min(), np.median(min_isi), min_isi.max(), len(min_isi), int((min_isi < 1).sum())))
print()
print("Per subject: fraction of spikes shared with another unit of the file (median over files), against chance:")
print(uq.groupby(["kind", "subject"]).agg(files=("path", "size"), units=("units", "median"), shared=("shared", "median"),
                                          shared_chance=("shared_chance", "median"), max_pair=("max_pair", "max"),
                                          max_pair_chance=("max_pair_chance", "max"), pairs_over_30pct=("pairs_over_30pct", "sum")).round(3).to_string())
print("files with shared spikes above twice chance: %d of %d; largest pair share %.2f (chance at most %.3f)"
      % ((uq.shared > 2 * uq.shared_chance).sum(), len(uq), uq.max_pair.max(), uq.max_pair_chance.max()))
lk = uq[(uq.kind == "B") & ~uq.sham.astype(bool) & (uq.prf >= 300)]
for name, g in (("vector strength above 0.3", lk[lk.vs_tl > 0.3]), ("vector strength at most 0.3", lk[lk.vs_tl <= 0.3])):
    print(f"kind B files at PRF >= 300 Hz, {name} (n={len(g)}): shared in baseline median %.3f, in time-locked window median %.3f; "
          "time-locked above 1.5 times baseline in %d" % (g.shared_base.median(), g.shared_tl.median(), (g.shared_tl > 1.5 * g.shared_base).sum()))
print("Spearman r over those files of (time-locked minus baseline share) on vector strength: %.2f"
      % stats.spearmanr(lk.shared_tl - lk.shared_base, lk.vs_tl).statistic)
print(uq[uq.vs_tl > 0.6][["subject", "identifier", "kpa", "units", "vs_tl", "shared_base", "shared_tl", "shared_chance"]].round(3).to_string())
print(f"took {time.time() - T4:.0f} s")
""", ["finding-shared-spikes"])
C[21:21] = [units_md, units_code]
PYEOF
echo ok
```

```
ok
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat >> $TMPDIR/edit_nb.py <<'PYEOF'
# old 21 -> 23 markdown
setsrc(23, """### All units, without cell types (not a test of any claim)

The claims on Figures 4 to 6 are made per cell type, which this dandiset cannot give (see above). The table
shows what the kind B files give with all units pooled, by series and condition, so that a reader can see the
size of the effects the files hold. It decides no outcome. Units without a baseline spike are left out
(none, see the clock check). Each file is in the series recorded with it (`nt.series_of`), 90% DC is left out,
and the Kruskal-Wallis test is run with the sham under both readings of the claims file: S1, the shams of the
series' own subjects, and S2, all shams. Responses are over the first 500 trials (T1).
""")
setsrc(24, """order = {"pressure_1500Hz": "kpa", "pressure_30Hz": "kpa", "dc_1300kPa": "dc", "dc_100kPa": "dc", "prf_1300kPa": "prf", "prf_100kPa": "prf"}
sham_units = units_df[units_df.sham]
for s, col in order.items():
    sub = units_df[units_df.series.str.contains(s)]
    g = sub.groupby(col).agg(files=("path", "nunique"), units=("unit", "size"), subjects=("subject", "nunique"), time_locked_mean=("time_locked", "mean"),
                             time_locked_median=("time_locked", "median"), delayed_mean=("delayed", "mean"), delayed_median=("delayed", "median"))
    print(f"== {s} (all units)")
    print(g.round(1).to_string())
    for name, sh in (("S1", sham_units[sham_units.subject.isin(sub.subject.unique())]), ("S2", sham_units)):
        groups_tl = [x.time_locked.dropna().values for _, x in sub.groupby(col)] + [sh.time_locked.dropna().values]
        groups_dl = [x.delayed.dropna().values for _, x in sub.groupby(col)] + [sh.delayed.dropna().values]
        print(f"   {name} sham: {len(sh)} units of {sh.subject.nunique()} subjects ({','.join(sorted(sh.subject.unique()))}), time-locked mean "
              f"{sh.time_locked.mean():.1f}, delayed mean {sh.delayed.mean():.1f}; Kruskal-Wallis with it: time-locked p = %.2g, delayed p = %.2g"
              % (stats.kruskal(*groups_tl).pvalue, stats.kruskal(*groups_dl).pvalue))
""")
sham_code = code("""# The sham alone, all units pooled (S2; not a test of disc-sham-no-response, which is per cell type):
# each unit's response against 100% (no change), two-sided Wilcoxon signed-rank test.
for w in ("time_locked", "delayed"):
    x = sham_units[w].dropna()
    print(f"{w}: {len(x)} units, mean {x.mean():.1f}, median {x.median():.1f}, signed-rank against 100: p = {stats.wilcoxon(x - 100).pvalue:.2g}")
print(sham_units.groupby(["subject", "date"]).agg(units=("unit", "size"), time_locked_mean=("time_locked", "mean"), time_locked_median=("time_locked", "median"),
      time_locked_p=("time_locked", lambda x: stats.wilcoxon(x.dropna() - 100).pvalue), delayed_mean=("delayed", "mean"),
      delayed_p=("delayed", lambda x: stats.wilcoxon(x.dropna() - 100).pvalue)).round(3).to_string())
""", ["sham-alone"])
C[25:25] = [sham_code]
# now old 23 -> 26 markdown, old 24 -> 27 code
s=src(26)
s=s.replace("""F2: the 0 to 67 ms windows
  concatenated. F1, the whole recording, is approximated by a 20 s stretch from the 21st trial on (reading the
  whole 3 GB file is not needed for a stationary peak; a deviation). The same ratio""","""F2: the 0 to 67 ms windows
  concatenated. F1: the whole recording (`nt.whole_spectrum`, which drops the last few samples so that the FFT
  length is fast; well under 0.01% of the recording). The same ratio""")
s=s.replace("""- Multi-unit threshold crossings per channel and second in the baseline, time-locked and delayed windows,
  which also check the clock of the raw traces.""","""- Multi-unit threshold crossings per channel and second in the baseline, time-locked and delayed windows,
  which also check the clock of the raw traces. The traces are read on their own clock (`starting_time` 0 s,
  conversion 1 and offset 0 in every kind A file, see the data check), so a sample index is the trial time
  times the rate.""")
setsrc(26, s)
s=src(27)
s=s.replace("""    i0 = int(start[20] * nt.FS_RAW)
    f1 = nt.peak_ratio(*nt.amplitude_spectrum(f["acquisition/ElectricalSeries/data"][i0:i0 + int(20 * nt.FS_RAW), :].astype(float)))
""","""    f1 = nt.peak_ratio(*nt.whole_spectrum(f["acquisition/ElectricalSeries/data"]))
""")
s=s.replace("F1_ratio_20s=f1","F1_ratio=f1").replace("flexres.F1_ratio_20s","flexres.F1_ratio")
setsrc(27, s)
# old 27 -> 30 markdown, old 28 -> 31 code
setsrc(30, """As a variant bearing on fig1n-artifact-linear (which is about rigid recordings and is blocked), the same
measures over the 1500 Hz, 30% DC pressure series of every kind A subject, with the first 50 trials of each file.
Files whose voltage is not one of the five of the Methods (BH589's 15 and 25 V) or not written (BH625's
`1500_200_40`) are left out.
""")
s=src(31)
s=s.replace("""peaked = flexres[flexres.F2_ratio > 1.5].subject.tolist()
ser = A_[A_.subject.isin(peaked) & A_.series.str.contains("pressure_1500Hz")].sort_values(["subject", "kpa"])""",
"""ser = A_[A_.series.str.contains("pressure_1500Hz")].sort_values(["subject", "kpa"])""")
setsrc(31, s)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
PYEOF
cp reproduce_ramachandran_2026.ipynb $TMPDIR/nb_backup.ipynb
$TMPDIR/venv/bin/python $TMPDIR/edit_nb.py && python -c "
import json;nb=json.load(open('reproduce_ramachandran_2026.ipynb'))
for i,c in enumerate(nb['cells']): print(i,c['cell_type'],c['metadata'].get('tags'),''.join(c['source'])[:70].replace(chr(10),' '))"
```

```
0 markdown None # Ramachandran et al. (2026) on dandiset 001363  Paper: Ramachandran, 
1 code None import time import numpy as np import pandas as pd from scipy import s
2 markdown None ## 2. Data check  Every file's metadata and array shapes are read (no 
3 code None assets = nt.list_assets() files = nt.survey(assets, workers=8) params 
4 code ['sanity'] print("Files by kind:") print(files.groupby("kind").agg(files=("path",
5 code ['sanity'] print("Conditions (parsed from identifiers), files of kind B, which ha
6 markdown None ### What the dandiset holds, against the paper  The paper (Materials a
7 code ['finding-no-waveforms'] # The units tables hold spike times only: no waveforms, no channel or 
8 code ['finding-no-trials'] # 84 files of 6 subjects have units but no trials table and no other s
9 code ['finding-raw-no-units'] # Raw traces are deposited for 5 subjects only, and those files have n
10 code ['finding-identifier-units'] # The second field of an identifier is a tone-burst duration in micros
11 code ['finding-device-label'] # Device by subject, against the dandiset's description ("using a flex
12 code ['finding-duplicate-file'] # Two files of subject BH643 hold the same recording. pa, pb = "sub-BH
13 code ['finding-trial-counts'] # Trials per recording: the Methods give 505. withtr = files[files.n_t
14 markdown None ### Clock: do the spike times and the trial times share a clock?  For 
15 code ['clock-check'] T1 = time.time() from concurrent.futures import ThreadPoolExecutor def
16 code ['sanity'] real = perfile[~perfile.sham] print("Mean time-locked response over fi
17 code None # Population PSTH (all units of the 1300 kPa, 1500 Hz PRF, 30% DC reco
18 markdown None Kind A files (raw traces) are checked for the same clock with multi-un
19 code ['finding-pulse-locked-spikes'] # Spikes in the time-locked window lock to the ultrasound pulse train 
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; diff <(head -c 300 $TMPDIR/nb_backup.ipynb) <(head -c 300 reproduce_ramachandran_2026.ipynb); tail -c 100 $TMPDIR/nb_backup.ipynb | od -c | tail -3; tail -c 50 reproduce_ramachandran_2026.ipynb | od -c | tail -3
```

```
0000120   b   f   o   r   m   a   t   _   m   i   n   o   r   "   :    
0000140   5  \n   }  \n
0000144
0000040   o   r   m   a   t   _   m   i   n   o   r   "   :       5  \n
0000060   }  \n
0000062
```

**Agent**

Notebook edits are in. Running the entry in full (expected about 15 to 20 minutes, mostly the whole-recording spectra):

**Agent calls Bash**

```bash
cd  date -u; time python tools/entry.py all entries/ramachandran-2026 2>&1 | tail -30; date -u
```

```
Mon Dec 14 05:35:55 UTC 2026
/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/nbformat/validator.py:434: MissingIDFieldWarning: Cell is missing an id field, this will become a hard error in future nbformat versions. You may want to use `normalize()` on your notebooks before validations (available since nbformat 5.1.4). Previous versions of nbformat are fixing this issue transparently, and will stop doing so in the future.
  _validate(nbdict, ref, version, version_minor, relax_add_props)
Installed kernelspec registry-ramachandran-2026 in executed/ramachandran-2026/.venv/share/jupyter/kernels/registry-ramachandran-2026
0 error(s)
pass  reproduce_ramachandran_2026.ipynb  (1111 s)

real	18m38.451s
user	4m13.182s
sys	1m4.387s
Mon Dec 14 05:54:33 UTC 2026
```

**Agent**

Passed in 18.5 minutes. The new cells lack an `id` field; I'll add ids before the final run. Reading the new outputs:

**Agent calls Bash**

```bash
cd  python -c "
import json;nb=json.load(open('executed/ramachandran-2026/reproduce_ramachandran_2026.ipynb'))
print([c.get('id') for c in json.load(open('$TMPDIR/nb_backup.ipynb'))['cells']][:3])
for i,c in enumerate(nb['cells']):
  if c['cell_type']!='code' or i not in (4,5,15,19,22,24,25,27,31,33): continue
  print('=====',i,c.get('metadata',{}).get('tags'))
  for o in c.get('outputs',[]):
    t = ''.join(o['text']) if 'text' in o else ''.join(o.get('data',{}).get('text/plain',''))
    if i==15: t='\n'.join(l for l in t.splitlines() if not l[:4].strip().isdigit() or ' BH' not in l)
    print(t[-7000:])
"
```

```
['454b3f0b', 'eb87e5cd', 'e39c0eda']
===== 4 ['sanity']
Files by kind:
                                 files  subjects  gbytes
kind                                                    
A: raw traces, trials, no units     55         5   180.6
B: units, trials, no traces        129         7     0.3
C: units, no trials, no traces      84         6     0.3

Per subject:
                                         files                                                   dates                        device   trials  units  shams
kind                            subject                                                                                                                    
A: raw traces, trials, no units BH589        6                                   2024-08-27,2024-11-18  NET probe flexible electrode  500-505    0-0      0
                                BH625       13                                              2024-12-06  NET probe flexible electrode  484-500    0-0      0
                                BH627        9                                              2025-01-24  NET probe flexible electrode  500-500    0-0      0
                                BH633       13                                              2025-01-31  NET probe flexible electrode  500-500    0-0      0
                                BH643       14                                              2024-12-20  NET probe flexible electrode   46-500    0-0      0
B: units, trials, no traces     BH670       28  2025-05-05,2025-05-10,2025-05-12,2025-06-06,2025-06-09   A1x32-Poly3-10mm-50-177-A32  500-501  10-36      1
                                BH671       14                                              2025-05-12   A1x32-Poly3-10mm-50-177-A32  488-500  14-31      1
                                BH672       28                        2025-05-12,2025-06-02,2025-06-03   A1x32-Poly3-10mm-50-177-A32  346-500  12-24      1
[... 261 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/t7.py <<'EOF'
import numpy as np, pandas as pd, nettfus as nt
assets = nt.list_assets()
rng = np.random.default_rng(0)
for subj in ["BH677","BH696","BH675","BH670"]:
    a = assets[assets.subject==subj].iloc[0]
    units,_,_ = nt.load_units(a.asset_id)
    n = np.array([len(u) for u in units])
    f, sh = nt.coincidence(units, 1.01/nt.FS_RAW)
    big = n >= 100
    shb = sh[np.ix_(big,big)]
    iu = np.triu_indices(big.sum(),1)
    print(subj, a.path[-25:], "units", len(units), "spikes per unit min/median/max", n.min(), int(np.median(n)), n.max(), "units<100 spikes", (~big).sum(),
          "| pairs>0.3 among >=100-spike units", (shb[iu]>0.3).sum(), "of", len(iu[0]), "max", shb.max().round(3))
    # identical trains?
    h = {}
    for i,u in enumerate(units):
        h.setdefault(np.sort(u).tobytes(), []).append(i)
    print("   identical trains groups:", [g for g in h.values() if len(g)>1][:5])
    # pairs > 0.9
    ii,jj = np.where(np.triu(sh)>0.9)
    print("   pairs >0.9:", [(i,j,n[i],n[j]) for i,j in zip(ii,jj)][:8])
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t7.py
```

```
BH677 7_ses-20250903T142007.nwb units 96 spikes per unit min/median/max 114 5194 10578 units<100 spikes 0 | pairs>0.3 among >=100-spike units 15 of 4560 max 0.405
   identical trains groups: []
   pairs >0.9: []
BH696 6_ses-20250914T222230.nwb units 96 spikes per unit min/median/max 136 4514 15846 units<100 spikes 0 | pairs>0.3 among >=100-spike units 0 of 4560 max 0.09
   identical trains groups: []
   pairs >0.9: []
BH675 250717T214400_ecephys.nwb units 64 spikes per unit min/median/max 2079 6285 13482 units<100 spikes 0 | pairs>0.3 among >=100-spike units 12 of 2016 max 0.451
   identical trains groups: []
   pairs >0.9: []
BH670 250505T131700_ecephys.nwb units 32 spikes per unit min/median/max 3703 6333 18926 units<100 spikes 0 | pairs>0.3 among >=100-spike units 0 of 496 max 0.197
   identical trains groups: []
   pairs >0.9: []
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/t8.py <<'EOF'
import numpy as np, pandas as pd, nettfus as nt
assets = nt.list_assets()
for subj in ["BH677","BH696","BH695","BH703"]:
    for a in assets[assets.subject==subj].itertuples():
        units,_,_ = nt.load_units(a.asset_id)
        n = np.array([len(u) for u in units])
        f, sh = nt.coincidence(units, 1.01/nt.FS_RAW)
        p3 = (np.triu(sh)>0.3).sum(); p9=(np.triu(sh)>0.9).sum()
        if p3 > 20 or p9:
            ii,jj = np.where(np.triu(sh)>0.9)
            tot = np.sort(np.concatenate(units)); 
            print(subj, a.path[-25:], "units", len(units), "spikes min/med/max", n.min(), int(np.median(n)), n.max(), "shared %.3f"%f, "pairs>0.3", p3, ">0.9", p9, [(i,j,n[i],n[j]) for i,j in zip(ii,jj)][:4], "dur %.0f s"%(tot[-1]-tot[0]))
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t8.py
```

```
BH677 7_ses-20250903T144329.nwb units 96 spikes min/med/max 1 38 16443 shared 0.344 pairs>0.3 498 >0.9 121 [(np.int64(0), np.int64(8), np.int64(10), np.int64(1)), (np.int64(0), np.int64(44), np.int64(10), np.int64(1)), (np.int64(0), np.int64(77), np.int64(10), np.int64(2)), (np.int64(0), np.int64(83), np.int64(10), np.int64(1))] dur 1005 s
BH696 6_ses-20250914T223125.nwb units 96 spikes min/med/max 48 4141 12510 shared 0.092 pairs>0.3 185 >0.9 74 [(np.int64(0), np.int64(19), np.int64(201), np.int64(63)), (np.int64(0), np.int64(22), np.int64(201), np.int64(58)), (np.int64(4), np.int64(10), np.int64(65), np.int64(59)), (np.int64(4), np.int64(13), np.int64(65), np.int64(59))] dur 1013 s
BH696 6_ses-20250914T234024.nwb units 96 spikes min/med/max 149 4398 13941 shared 0.098 pairs>0.3 57 >0.9 15 [(np.int64(4), np.int64(10), np.int64(901), np.int64(897)), (np.int64(4), np.int64(13), np.int64(901), np.int64(903)), (np.int64(4), np.int64(16), np.int64(901), np.int64(897)), (np.int64(4), np.int64(19), np.int64(901), np.int64(911))] dur 1008 s
BH696 6_ses-20250915T200828.nwb units 96 spikes min/med/max 1 663 25903 shared 0.137 pairs>0.3 548 >0.9 241 [(np.int64(0), np.int64(4), np.int64(980), np.int64(620)), (np.int64(0), np.int64(9), np.int64(980), np.int64(961)), (np.int64(0), np.int64(13), np.int64(980), np.int64(959)), (np.int64(0), np.int64(15), np.int64(980), np.int64(980))] dur 1014 s
BH695 5_ses-20250913T195921.nwb units 96 spikes min/med/max 207 5290 18949 shared 0.086 pairs>0.3 1 >0.9 1 [(np.int64(34), np.int64(46), np.int64(401), np.int64(209))] dur 1010 s
BH703 3_ses-20250917T141848.nwb units 96 spikes min/med/max 78 4268 11603 shared 0.209 pairs>0.3 13 >0.9 1 [(np.int64(37), np.int64(43), np.int64(945), np.int64(954))] dur 1024 s
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/t9.py <<'EOF'
import numpy as np, pandas as pd, nettfus as nt
assets = nt.list_assets().set_index("path")
for p,u0 in [("sub-BH696/sub-BH696_ses-20250915T200828.nwb",0),("sub-BH696/sub-BH696_ses-20250914T234024.nwb",4),("sub-BH703/sub-BH703_ses-20250917T141848.nwb",37),("sub-BH677/sub-BH677_ses-20250903T144329.nwb",0)]:
    try: a = assets.loc[p,"asset_id"]
    except KeyError: print("missing", p); continue
    units,_,_ = nt.load_units(a)
    f = nt.open_asset(a); print(p, f["identifier"][()])
    n = np.array([len(u) for u in units])
    f_, sh = nt.coincidence(units, 1.01/nt.FS_RAW)
    grp = np.where((sh[u0]>0.9))[0]
    u = np.sort(units[u0]); isi = np.diff(u)
    print("  unit", u0, n[u0], "spikes; ISI percentiles 5,25,50,75,95 (s):", np.round(np.percentile(isi,[5,25,50,75,95]),3), "| units sharing >90% with it:", len(grp), "counts", n[grp][:10])
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t9.py
```

```
sub-BH696/sub-BH696_ses-20250915T200828.nwb b'BH696_30_300_50v'
  unit 0 980 spikes; ISI percentiles 5,25,50,75,95 (s): [0.033 0.033 1.774 1.988 2.135] | units sharing >90% with it: 12 counts [620 961 959 980 962 962 706 968 975 863]
sub-BH696/sub-BH696_ses-20250914T234024.nwb b'BH696_30_300_30v'
  unit 4 901 spikes; ISI percentiles 5,25,50,75,95 (s): [0.033 0.033 1.788 1.993 2.134] | units sharing >90% with it: 5 counts [897 903 897 911 902]
sub-BH703/sub-BH703_ses-20250917T141848.nwb b'BH703_30_300_50v'
  unit 37 945 spikes; ISI percentiles 5,25,50,75,95 (s): [0.033 0.033 1.789 1.974 2.123] | units sharing >90% with it: 1 counts [954]
sub-BH677/sub-BH677_ses-20250903T144329.nwb b'BH677_30_300_50v'
  unit 0 10 spikes; ISI percentiles 5,25,50,75,95 (s): [7.00000e-03 3.30000e-02 1.88900e+00 3.80300e+00 3.00795e+02] | units sharing >90% with it: 6 counts [1 1 2 1 1 1]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/t10.py <<'EOF'
import time, numpy as np, pandas as pd, nettfus as nt
from concurrent.futures import ThreadPoolExecutor
pd.set_option("display.width",250); pd.set_option("display.max_rows",400)
assets = nt.list_assets()
U = assets[~assets.subject.isin(["BH589","BH625","BH627","BH633","BH643"])]
def ld(a):
    f = nt.open_asset(a.asset_id); ident = f["identifier"][()].decode()
    return a.path, a.subject, ident, nt.load_units(a.asset_id)[0]
t=time.time()
with ThreadPoolExecutor(8) as ex: L = list(ex.map(ld, list(U.itertuples())))
print("load", time.time()-t)
DELTA = 1.01/nt.FS_RAW
rows=[]
for path, subj, ident, units in L:
    p = nt.parse_identifier(ident)
    n = np.array([len(u) for u in units]); big = n >= 100
    _, share = nt.coincidence(units, DELTA)
    share = np.where(np.outer(big, big), share, 0)
    for i in np.where(share.max(1) > 0.9)[0]:
        isi = np.diff(np.sort(units[i])); per = 1/p["prf"] if p["prf"]==p["prf"] else np.nan
        rows.append(dict(subject=subj, identifier=ident, unit=i, spikes=n[i], partners=int((share[i]>0.9).sum()), at_period=np.mean(np.abs(isi-per) < 0.02*per), isi_med=np.median(isi)))
d = pd.DataFrame(rows)
print(len(d), "units")
print(d.groupby(["subject","identifier"]).agg(units=("unit","size"), spikes=("spikes","median"), partners=("partners","max"), at_period=("at_period","median"), isi_med=("isi_med","median")).round(3).to_string())
print(time.time()-t)
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t10.py
```

```
load 271.70244455337524
27 units
                            units  spikes  partners  at_period  isi_med
subject identifier                                                     
BH695   BH695_1500_600_10v      2   305.0         1      0.000    0.719
BH696   BH696_30_300_30v        6   901.5         5      0.471    1.791
        BH696_30_300_50v       17   962.0        12      0.479    1.782
BH703   BH703_30_300_50v        2   949.5         1      0.479    1.789
276.93233132362366
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/edit2.py <<'PYEOF'
import json
p='reproduce_ramachandran_2026.ipynb'
nb=json.load(open(p)); C=nb['cells']
s=''.join(C[22]['source'])
old_loop_head = """    shared, share = nt.coincidence(units, DELTA)
    shifts = rng.uniform(0.01, 0.05, len(units)) * rng.choice([-1, 1], len(units))
    shared_ch, share_ch = nt.coincidence(units, DELTA, shifts=shifts)
"""
new_loop_head = """    shared, share = nt.coincidence(units, DELTA)
    shifts = rng.uniform(0.01, 0.05, len(units)) * rng.choice([-1, 1], len(units))
    shared_ch, share_ch = nt.coincidence(units, DELTA, shifts=shifts)
    big = np.outer(*(2 * [np.array([len(u) for u in units]) >= 100]))   # pairs of units with at least 100 spikes each
    share, share_ch = np.where(big, share, 0), np.where(big, share_ch, 0)
    for i in np.where(share.max(1) > 0.9)[0]:
        isi = np.diff(np.sort(units[i]))
        dup_rows.append(dict(kind=r.kind[0], subject=r.subject, identifier=r.identifier, prf=r.prf, unit=i, spikes=len(units[i]),
                             partners_over_90pct=int((share[i] > 0.9).sum()), isi_at_pulse_period=np.mean(np.abs(isi * r.prf - 1) < 0.02),
                             isi_median_s=np.median(isi)))
"""
assert old_loop_head in s
s=s.replace(old_loop_head,new_loop_head)
s=s.replace("rows, min_isi = [], []","rows, min_isi, dup_rows = [], [], []")
s=s.replace("""print(f"took {time.time() - T4:.0f} s")""","""print()
print("Units (at least 100 spikes) more than 90% of whose spikes another unit of the file (at least 100 spikes) also has; "
      "isi_at_pulse_period is the fraction of their inter-spike intervals within 2% of 1/PRF:")
dups = pd.DataFrame(dup_rows)
print(dups.groupby(["kind", "subject", "identifier"]).agg(units=("unit", "size"), spikes_median=("spikes", "median"), partners_max=("partners_over_90pct", "max"),
      isi_at_pulse_period=("isi_at_pulse_period", "median"), isi_median_s=("isi_median_s", "median")).round(3).to_string())
print(f"took {time.time() - T4:.0f} s")""")
s=s.replace('''print("Per subject: fraction of spikes shared with another unit of the file (median over files), against chance:")''','''print("Per subject: fraction of spikes shared with another unit of the file (median over files), against chance;")
print("max_pair and pairs_over_30pct over pairs of units with at least 100 spikes each, as a fraction of the smaller unit's spikes:")''')
C[22]['source']=s.splitlines(keepends=True)
md=''.join(C[21]['source']).rstrip()+"""
Pair shares are counted between units with at least 100 spikes each, so that a unit of a few spikes does not
give a share of 1 by chance.
"""
C[21]['source']=md.splitlines(keepends=True)
# cell ids for cells lacking them
import secrets
for c in C:
    if 'id' not in c: c['id']=secrets.token_hex(4)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
PYEOF
$TMPDIR/venv/bin/python $TMPDIR/edit2.py && echo ok
```

```
ok
```

**Agent**

Now the conclusion and summary text in the notebook, using the numbers from this run (the record, outside the entry, gets the rest after the final run).

**Agent calls Bash**

```bash
date -u; cd entries/ramachandran-2026; python -c "
import json;nb=json.load(open('reproduce_ramachandran_2026.ipynb'))
for i in (18,29,32,34): print('=====',i); print(''.join(nb['cells'][i]['source']))" | head -80
```

```
Mon Dec 14 06:02:36 UTC 2026
===== 18
Kind A files (raw traces) are checked for the same clock with multi-unit threshold crossings (below -4.5 times
the median absolute deviation over 0.6745, a standard choice) in the raw traces, in the section on
fig1-flexible-no-artifact.
===== 29
**Result: blocked for both claims (no rigid-electrode traces). The flexible half does not show the artifact
absent in every subject.** Under the fig1 criterion's amplitude measure, the trial-averaged peak-to-peak in 0 to
67 ms is at least twice the baseline in 3 of 5 subjects (BH627 5.01, BH633 4.80, BH643 2.72; BH589 1.15, BH625
0.90). Under the fig1m measure, the 1500 Hz ratio is above 3 in 1 of 5 under F2 (BH633 4.94) and in 2 of 5
under F1 on a 20 s stretch (BH627 3.99, BH633 3.26), and above 10 in none. None of the five files has sorted
units. In BH589 and BH625 nothing changes at the trial start: multi-unit crossings are 0.07 and 0.13 per channel
per second in the baseline and the same in 0 to 67 ms, and BH625's noise level is 3.61 uV against about 11 in
the others.
===== 32
### Blocked claims

- **fig1n-artifact-linear**: the rigid recordings are not in the dandiset (see above).
- **figs1c-snr-over-weeks**: no subject has weekly recordings; each kind A subject was recorded on one day,
  except BH589 (two days, three months apart), and kind B and C hold no traces to measure noise from.
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/edit3.py <<'PYEOF'
import json
p='reproduce_ramachandran_2026.ipynb'
nb=json.load(open(p)); C=nb['cells']
def setsrc(i, s): C[i]['source']=s.strip('\n').splitlines(keepends=True)
def get(i): return ''.join(C[i]['source'])
setsrc(18, get(18).rstrip()+""" Every kind A file
has `starting_time` 0 s, conversion 1 and offset 0 (data check), so trial times index the traces directly. The
check settles the clock only where the traces change at the trial start (BH627, BH633 and BH643); in BH589 and
BH625 nothing changes, and their alignment cannot be told from the traces.""")
setsrc(29, """**Result: blocked for both claims (no rigid-electrode traces). The flexible half does not show the artifact
absent in every subject.** Under the fig1 criterion's amplitude measure, the trial-averaged peak-to-peak in 0 to
67 ms is at least twice the baseline in 3 of 5 subjects (BH627 5.01, BH633 4.80, BH643 2.72; BH589 1.15, BH625
0.90). Under the fig1m measure, the 1500 Hz ratio is above 3 in 1 of 5 under F2 (BH633 4.94) and in 3 of 5
under F1, the whole recording (BH627 3.95, BH633 4.33, BH643 3.75; BH589 1.41, BH625 1.37), and above 10 in
none. None of the five files has sorted units. In BH589 and BH625 nothing changes at the trial start: multi-unit
crossings are 0.07 and 0.13 per channel per second in the baseline and 0.07 and 0.14 in 0 to 67 ms, and BH625's
noise level is 3.61 uV against about 11 in the others.""")
s=get(34)
s=s.replace("""No claim could be tested. The differences from the paper's method are only in the flexible half of the first
two claims: a 20 s stretch in place of the whole recording for reading F1, and the first 100 trials.""","""No claim could be tested. The difference from the paper's method in the flexible half of the first two claims
is the use of the first 100 trials. The all-unit tables test no claim.""")
s=s.replace("the 56 raw-trace files of\n  5 subjects","the 55 raw-trace files of\n  5 subjects")
s=s.replace("""  time-locked spikes are pulse artifacts sorted as units; the data alone cannot settle it.""","""  time-locked spikes are pulse artifacts sorted as units; the data alone cannot settle it. In the same files,
  spikes that two units share on the same or the next sample rise in the time-locked window (median 0.112 of
  spikes against 0.064 in the baseline; above 1.5 times the baseline in 18 of 28 files and in none of the 56
  others), as an artifact seen on several channels at once would (`finding-shared-spikes`).
- In 211 of the 213 files with units, units share spikes on the same or the next sample at more than twice the
  chance rate, so many units are the same events seen on more than one channel. In three kind C files at 30 Hz
  PRF (BH696 at 30 and 50 V, BH703 at 50 V), 25 units are the ultrasound pulses: each shares more than 90% of
  its spikes with another unit, about half of their intervals are the 33.3 ms pulse period, and the median
  interval is the 1.8 s between trials. Every unit's shortest interval is at least 1.27 ms, a detector dead time,
  so refractory violations cannot show duplicates (`finding-shared-spikes`).""")
s=s.replace("""  has 2.7 to 5.0 times the peak-to-peak of the baseline, and in 2 of 5 the 1500 Hz peak ratio exceeds 3 under
  F1 (1 of 5 under F2); in BH627 and BH633 the 1500 Hz amplitude grows with pressure (Pearson r 0.79 and 0.88).""","""  has 2.7 to 5.0 times the peak-to-peak of the baseline, and in 3 of 5 the 1500 Hz peak ratio exceeds 3 under
  F1 (1 of 5 under F2). Over the pressure series, the trial-averaged peak-to-peak rises with pressure in BH627,
  BH633 and BH643 (Pearson r 0.84, 0.91 and 0.89) and the 1500 Hz amplitude in BH627 and BH633 (r 0.79 and 0.88).""")
s=s.rstrip()+"""

With all units pooled and no cell types (no claim is tested this way), the 242 units of the six sham recordings
do not differ from baseline (time-locked mean 100.7%, signed-rank p = 0.41; delayed 100.5%, p = 0.83), and the
1500 Hz pressure series rises from 105.2% at 100 kPa to 902.8% at 1300 kPa in the time-locked window
(`sham-alone`, and the table above it)."""
setsrc(34, s)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
PYEOF
$TMPDIR/venv/bin/python $TMPDIR/edit3.py && python -c "
import json;nb=json.load(open('reproduce_ramachandran_2026.ipynb'));print(''.join(nb['cells'][34]['source']))" | sed -n 14,60p
```

```
No claim could be tested. The difference from the paper's method in the flexible half of the first two claims
is the use of the first 100 trials. The all-unit tables test no claim.

What was found about the dataset, each shown in its tagged cell:

- The units tables hold spike times only; without waveforms the RSU/FSU classification on which 22 claims
  rest cannot be made (`finding-no-waveforms`).
- 84 files of 6 subjects have no trial or stimulus times (`finding-no-trials`), and the 55 raw-trace files of
  5 subjects have no units (`finding-raw-no-units`). Only 7 subjects have units that can be aligned to the
  stimulus.
- Stimulation parameters are only in the identifiers, whose second field changes unit between files, and one
  identifier (`BH677_300_15000_10V`) fits no reading (`finding-identifier-units`). The voltage to pressure
  calibration and the sham's parameters are not given.
- The 7 subjects with units and trials name a rigid NeuroNexus probe as their device, while the dandiset
  describes recordings with a flexible electrode (`finding-device-label`).
- One recording of BH643 is deposited twice (`finding-duplicate-file`).
- Most recordings have 500 trials, not the 505 of the Methods; some have 346 to 499, and one 46
  (`finding-trial-counts`).
- In 28 of 84 kind B files at a PRF of 300 Hz or more (all from BH670, BH671 and BH672, mostly at 700 to
  1300 kPa), the spikes of the time-locked window lock to the pulse train (vector strength 0.31 to 0.81, against
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; $TMPDIR/venv/bin/python - <<'EOF'
import json
p='reproduce_ramachandran_2026.ipynb'
nb=json.load(open(p)); c=nb['cells'][34]
s=''.join(c['source'])
old="""  chance rate, so many units are the same events seen on more than one channel."""
new="""  chance rate: many spikes are held by more than one unit, as when one neuron or one artifact is sorted on
  several channels (the units tables name no channel)."""
assert old in s; s=s.replace(old,new); c['source']=s.splitlines(keepends=True)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
grep -n "" README.md | sed -n 20,45p
```

```
20:rest cannot be made. Of the 18 subjects, 5 have raw traces and no units, 7 have units and trial times, and 6
21:have units and no trial or stimulus times.
22:
23:The notebook's data check made these checks: the file kinds and their contents; the trial counts against the
24:505 of the Methods; the interval between trials against the description; the stimulation parameters written
25:in the identifiers; the devices named in the files; a search for duplicate recordings (raw traces compared
26:sample by sample; unit spike trains compared by hash across all 213 files with units); a shared clock for
27:spikes and trials (responses with the true trial starts and none with starts moved by 1 s, and none in the
28:sham); and the phase of spikes within the ultrasound pulse train. For the flexible half of the first two
29:claims, the 1300 kPa NET recordings were checked for a 1500 Hz peak and a trial-averaged deflection.
30:
31:The attempt record, with what was found about the dataset, is
32:[`attempts/ramachandran-2026-02.yaml`](../../attempts/ramachandran-2026-02.yaml).
33:
34:- `reproduce_ramachandran_2026.ipynb`: the data check, the flexible half of the artifact claims, and a table
35:  of all-unit responses by condition that tests no claim. It takes about eight minutes, most of it streaming
36:  file metadata and spike times.
37:- `nettfus.py`: listing and reading the files, the stimulation parameters from the identifiers, unit
38:  responses, pulse-phase locking and the spectral measure. Other notebooks on this dandiset can import it.
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; grep -c -i "hash" reproduce_ramachandran_2026.ipynb nettfus.py
```

```
reproduce_ramachandran_2026.ipynb:0
nettfus.py:0
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; $TMPDIR/venv/bin/python - <<'EOF'
import json
p='reproduce_ramachandran_2026.ipynb'
nb=json.load(open(p)); c=nb['cells'][22]
s=''.join(c['source'])
old="""print()
print("Units (at least 100 spikes)"""
new="""trains = {}
for path, (units, _, _) in {**loaded, **loaded_c}.items():
    for i, u in enumerate(units):
        if len(u):
            trains.setdefault(hashlib.sha1(np.sort(u).tobytes()).hexdigest(), []).append((path, i))
same = [v for v in trains.values() if len(v) > 1]
print("non-empty unit spike trains identical to another, within or across the %d files with units: %d, in %d groups"
      % (len(loaded) + len(loaded_c), sum(len(v) for v in same), len(same)))
print()
print("Units (at least 100 spikes)"""
assert old in s; s=s.replace(old,new)
s="import hashlib\n"+s
c['source']=s.splitlines(keepends=True)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
python - <<'EOF'
p='README.md'; s=open(p).read()
old=s[s.index("The notebook's data check made these checks"):s.index("The attempt record")]
new="""The notebook's data check made these checks: the file kinds and their contents; the trial counts against the
505 of the Methods; the interval between trials against the description; the stimulation parameters written
in the identifiers; the devices named in the files; a search for duplicate recordings (raw traces compared
sample by sample; unit spike trains compared by hash across all 213 files with units); the clock attributes of
the raw traces; a shared clock for spikes and trials (responses with the true trial starts and none with starts
moved by 1 s, and none in the sham); the phase of spikes within the ultrasound pulse train; and the spikes that
units of one file share, against chance. Many spikes are held by more than one unit, and in three files at
30 Hz PRF 25 units are the ultrasound pulses. For the flexible half of the first two claims, the 1300 kPa NET
recordings were checked for a 1500 Hz peak and a trial-averaged deflection, and the pressure series of all
five NET subjects for their growth with pressure.

"""
s=s.replace(old,new)
s=s.replace("""It takes about eight minutes, most of it streaming
  file metadata and spike times.""","""It takes about 20 minutes, most of it streaming
  file metadata, spike times and five whole raw recordings for the spectrum of reading F1.""")
s=s.replace("""unit
  responses, pulse-phase locking and the spectral measure.""","""unit
  responses, pulse-phase locking, spikes shared between units and the spectral measures.""")
open(p,'w').write(s)
EOF
sed -i 's/  runtime_minutes: 8/  runtime_minutes: 20/' entry.yaml; grep runtime entry.yaml; date -u
```

```
runtime_minutes: 20
Mon Dec 14 06:03:12 UTC 2026
```

**Agent**

Running the entry again with the final notebook:

**Agent calls Bash**

```bash
cd  python tools/entry.py all entries/ramachandran-2026 2>&1 | tail -5; date -u
```

```
Installed kernelspec registry-ramachandran-2026 in executed/ramachandran-2026/.venv/share/jupyter/kernels/registry-ramachandran-2026
0 error(s)
pass  reproduce_ramachandran_2026.ipynb  (1066 s)
Mon Dec 14 06:21:09 UTC 2026
```

**Agent calls Bash**

```bash
cd  python -c "
import json;nb=json.load(open('executed/ramachandran-2026/reproduce_ramachandran_2026.ipynb'))
for i,c in enumerate(nb['cells']):
  if c['cell_type']!='code' or i not in (15,22,24,25,27,31,33): continue
  print('=====',i,c.get('metadata',{}).get('tags'))
  for o in c.get('outputs',[]):
    t = ''.join(o['text']) if 'text' in o else ''.join(o.get('data',{}).get('text/plain',''))
    if i==15: t='\n'.join(l for l in t.splitlines() if ' BH' not in l)
    print(t[:4000])
"
```

```
===== 15 ['clock-check']
loaded 129 files in 103 s
trial start to stop (s): {2.2: 129}
units without a baseline spike: 0
interval between trial starts: 0.836 to 4.545 s (description: every 2 s with 10% jitter)
files with fewer than 500 trials: 13 | with more than 500: 2 | largest change of a unit's time-locked response with all trials (T2) in those: 0.96 points
    subject        date    identifier   sham     prf    dc     kpa  trials  trial_len  iti_min  iti_max  units  no_baseline  tl_mean  dl_mean  tl_mean_moved  dl_mean_moved  vs_tl  vs_base  spikes_tl
===== 22 ['finding-shared-spikes']
units per file, kind B: {10: 1, 12: 1, 14: 5, 15: 1, 16: 9, 17: 3, 18: 5, 19: 2, 20: 8, 21: 6, 22: 9, 23: 2, 24: 7, 25: 1, 26: 7, 28: 6, 29: 1, 30: 3, 31: 1, 32: 3, 33: 1, 34: 1, 36: 1, 58: 1, 64: 35, 65: 5, 66: 2, 69: 1, 70: 1}
units per file, kind C: {3: 1, 93: 7, 96: 76}

shortest inter-spike interval of a unit: 1.270 ms (min), 4.014 ms (median), 346969.771 ms (max), over 12688 units; units with one under 1 ms: 0

Per subject: fraction of spikes shared with another unit of the file (median over files), against chance;
max_pair and pairs_over_30pct over pairs of units with at least 100 spikes each, as a fraction of the smaller unit's spikes:
              files  units  shared  shared_chance  max_pair  max_pair_chance  pairs_over_30pct
kind subject                                                                                  
B    BH670       28   23.5   0.114          0.017     0.770            0.027                57
     BH671       14   22.0   0.120          0.014     0.372            0.021                 6
     BH672       28   17.5   0.107          0.010     0.524            0.117                43
[... 130 more lines not kept]
```

**Agent**

One new result needs a look: 16 non-empty unit spike trains are identical to another, in 3 groups. Finding out which files they are in:

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; cat > $TMPDIR/t11.py <<'EOF'
import hashlib, numpy as np, nettfus as nt
from concurrent.futures import ThreadPoolExecutor
assets = nt.list_assets()
U = assets[~assets.subject.isin(["BH589","BH625","BH627","BH633","BH643"])]
def ld(a): return a.path, nt.load_units(a.asset_id)[0]
with ThreadPoolExecutor(8) as ex: L = list(ex.map(ld, list(U.itertuples())))
tr={}
for path, units in L:
    for i,u in enumerate(units):
        if len(u): tr.setdefault(hashlib.sha1(np.sort(u).tobytes()).hexdigest(), []).append((path,i,len(u), float(np.min(u)), float(np.max(u))))
for v in tr.values():
    if len(v)>1: print(len(v), v[:6])
EOF
PYTHONPATH=. $TMPDIR/venv/bin/python $TMPDIR/t11.py
```

```
2 [('sub-BH677/sub-BH677_ses-20250903T144329.nwb', 49, 5, 10.36106332432211, 134.75251904644875), ('sub-BH677/sub-BH677_ses-20250903T144329.nwb', 62, 5, 10.36106332432211, 134.75251904644875)]
3 [('sub-BH677/sub-BH677_ses-20250903T144329.nwb', 83, 1, 126.95129843532399, 126.95129843532399), ('sub-BH677/sub-BH677_ses-20250903T144329.nwb', 86, 1, 126.95129843532399, 126.95129843532399), ('sub-BH677/sub-BH677_ses-20250903T144329.nwb', 89, 1, 126.95129843532399, 126.95129843532399)]
11 [('sub-BH696/sub-BH696_ses-20250915T200828.nwb', 2, 2, 288.98107643155566, 635.9501925124928), ('sub-BH696/sub-BH696_ses-20250915T200828.nwb', 11, 2, 288.98107643155566, 635.9501925124928), ('sub-BH696/sub-BH696_ses-20250915T200828.nwb', 17, 2, 288.98107643155566, 635.9501925124928), ('sub-BH696/sub-BH696_ses-20250915T200828.nwb', 20, 2, 288.98107643155566, 635.9501925124928), ('sub-BH696/sub-BH696_ses-20250915T200828.nwb', 23, 2, 288.98107643155566, 635.9501925124928), ('sub-BH696/sub-BH696_ses-20250915T200828.nwb', 53, 2, 288.98107643155566, 635.9501925124928)]
```

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; $TMPDIR/venv/bin/python - <<'EOF'
import json
p='reproduce_ramachandran_2026.ipynb'
nb=json.load(open(p)); c=nb['cells'][22]
s=''.join(c['source'])
old="""      % (len(loaded) + len(loaded_c), sum(len(v) for v in same), len(same)))
"""
new="""      % (len(loaded) + len(loaded_c), sum(len(v) for v in same), len(same)))
for v in same:
    units = (loaded if v[0][0] in loaded else loaded_c)[v[0][0]][0]
    print("  ", ", ".join(sorted({x[0] for x in v})), "units", [x[1] for x in v], "spikes each:", len(units[v[0][1]]))
"""
assert old in s; s=s.replace(old,new); c['source']=s.splitlines(keepends=True)
c=nb['cells'][34]; s=''.join(c['source'])
old="""  interval is the 1.8 s between trials."""
new="""  interval is the 1.8 s between trials. Two of these files (BH677 and BH696 at 50 V) also hold 16 units of 1
  to 5 spikes each whose trains are identical to another unit's; no spike train is repeated across files."""
assert old in s; s=s.replace(old,new); c['source']=s.splitlines(keepends=True)
json.dump(nb, open(p,'w'), indent=1, ensure_ascii=False); open(p,'a').write('\n')
EOF
cd  python tools/entry.py all entries/ramachandran-2026 2>&1 | tail -3; date -u
```

```
Installed kernelspec registry-ramachandran-2026 in executed/ramachandran-2026/.venv/share/jupyter/kernels/registry-ramachandran-2026
0 error(s)
pass  reproduce_ramachandran_2026.ipynb  (1072 s)
Mon Dec 14 06:42:23 UTC 2026
```

**Agent calls Bash**

```bash
cd  python -c "
import json;nb=json.load(open('executed/ramachandran-2026/reproduce_ramachandran_2026.ipynb'))
c=nb['cells'][22]
for o in c['outputs']:
  t=''.join(o.get('text',''))
  i=t.find('non-empty'); print(t[i:i+900])
c=nb['cells'][27]
print(''.join(c['outputs'][0].get('text',''))[-400:])
"
```

```
non-empty unit spike trains identical to another, within or across the 213 files with units: 16, in 3 groups
   sub-BH677/sub-BH677_ses-20250903T144329.nwb units [49, 62] spikes each: 5
   sub-BH677/sub-BH677_ses-20250903T144329.nwb units [83, 86, 89] spikes each: 1
   sub-BH696/sub-BH696_ses-20250915T200828.nwb units [2, 11, 17, 20, 23, 53, 59, 62, 68, 80, 86] spikes each: 2

Units (at least 100 spikes) more than 90% of whose spikes another unit of the file (at least 100 spikes) also has; isi_at_pulse_period is the fraction of their inter-spike intervals within 2% of 1/PRF:
                                 units  spikes_median  partners_max  isi_at_pulse_period  isi_median_s
kind subject identifier                                                                               
C    BH695   BH695_1500_600_10v      2          305.0             1                0.000         0.719
     BH69
50V          100  1.80-2.20        1.5     11.41      1.35      3.75              1.23        24.01       2.72              3.26         0.30       3.57            0.99

units table in these files: [0, 0, 0, 0, 0]
peak ratio above 3: F2 in 1 of 5, F1 in 3 of 5
peak ratio above 10: F2 in 0 of 5, F1 in 0 of 5
trial-averaged peak-to-peak at least twice baseline: 3 of 5 (67 ms baseline: 3)
took 514 s
```

**Agent**

Final run passed and the outputs match the notebook text. Now the attempt record. Checking how the round-1 verifier was run, for the `by` and `reviewed` fields:

**Agent calls Bash**

```bash
cd  head -c 1500 transcripts/ramachandran-2026/verifier-1.md; echo; grep -n "by:" attempts/*.yaml | grep -i verif | head -3; grep -n "reviewed:" -A3 attempts/allen-2026-01.yaml | head
```

````
# ramachandran-2026 · verifier-1 · run 49214546725

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; ls docs/archives 2>/dev/null
```

```
Exit code 2
total 292
drwxr-xr-x 6 runner runner    4096 Dec 14 04:56 .
drwxr-xr-x 8 runner runner    4096 Dec 14 04:56 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 04:45 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 14 04:45 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 14 04:56 .claude
-rw-r--r-- 1 runner runner       0 Dec 14 04:56 .env
-rw-r--r-- 1 runner runner       0 Dec 14 04:56 .env.development
[... 22 more lines not kept]
````

**Agent**

Now editing the record, claim by claim where numbers changed.

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='attempts/ramachandran-2026-02.yaml'; s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1, old[:60]
    s=s.replace(old,new)
rep("""    0.90), and the
    1500 Hz ratio is above 3 in BH633 under F2 (4.94) and in BH627 and BH633 under F1 (3.99, 3.26). None of
    the five files has sorted units. So the flexible half would fail the criterion in 3 of 5 subjects. In
    BH589 and BH625 nothing changes at the trial start (multi-unit crossings 0.07 and 0.13 per channel per
    second in baseline and in 0 to 67 ms), so whether these two received the stimulus where the trial table
    says cannot be told.""","""    0.90), and the
    1500 Hz ratio is above 3 in BH633 under F2 (4.94) and in BH627, BH633 and BH643 under F1, the whole
    recording (3.95, 4.33, 3.75). None of the five files has sorted units. So the flexible half would fail
    the criterion in 3 of 5 subjects. Every raw-trace file has starting_time 0 s, conversion 1 and offset 0,
    so trial times index the traces directly. In BH589 and BH625 nothing changes at the trial start
    (multi-unit crossings 0.07 and 0.13 per channel per second in baseline, 0.07 and 0.14 in 0 to 67 ms), so
    whether these two received the stimulus where the trial table says cannot be told.""")
rep("""  notes: No rigid-electrode traces are in the dandiset. Flexible half, 1300 kPa, 1500 Hz PRF, the 1500 Hz
    amplitude over the median from 1000 to 2000 Hz - F2 (0 to 67 ms windows of 100 trials) 1.17, 1.17, 2.92,
    4.94 and 1.35 for BH589, BH625, BH627, BH633 and BH643; F1 (a 20 s stretch) 1.31, 1.27, 3.99, 3.26 and
    2.87; 67 ms baseline windows 1.23 to 1.54. Above 3 in 1 of 5 under F2 and 2 of 5 under F1; above 10 in
    none.
  deviations:
  - Reading F1 (the whole recording) is computed on a 20 s stretch from the 21st trial on, which holds about
    ten sonications; the files are 3 GB each.""","""  notes: No rigid-electrode traces are in the dandiset. Flexible half, 1300 kPa, 1500 Hz PRF, the 1500 Hz
    amplitude over the median from 1000 to 2000 Hz - F2 (0 to 67 ms windows of 100 trials) 1.17, 1.17, 2.92,
    4.94 and 1.35 for BH589, BH625, BH627, BH633 and BH643; F1 (the whole recording) 1.41, 1.37, 3.95, 4.33
    and 3.75; 67 ms baseline windows 1.23 to 1.54. Above 3 in 1 of 5 under F2 and 3 of 5 under F1; above 10
    in none.
  deviations:
  - Reading F1 is computed on the whole recording cut at the end to the largest length at most its own for
    which the FFT is fast, which drops well under 0.01% of its samples.""")
rep("""  notes: No rigid-electrode traces are in the dandiset. As a variant on the flexible NET recordings of the
    1500 Hz, 30% DC pressure series, in the two subjects with a 1500 Hz peak at 1300 kPa, the 1500 Hz
    amplitude in 0 to 67 ms rises with pressure (Pearson r 0.79 in BH627 over 4 pressures, 0.88 in BH633
    over 5), and the trial-averaged peak-to-peak gives r 0.84 and 0.91.""","""  notes: No rigid-electrode traces are in the dandiset. As a variant on the flexible NET recordings of the
    1500 Hz, 30% DC pressure series of all 5 subjects (first 50 trials), the trial-averaged peak-to-peak in 0
    to 67 ms rises with pressure in BH627, BH633 and BH643 (Pearson r 0.84 over 4 pressures, 0.91 and 0.89
    over 5), and less in BH589 (0.82 over 3) and BH625 (0.45 over 4); the 1500 Hz amplitude gives r 0.79,
    0.88, 0.60, 0.39 and 0.07.""")
rep("""  notes: Depends on fig7a-cell-type-sorting; the units carry no waveforms. With all units pooled (no cell
    type, not a test of the claim), the 1500 Hz pressure series gives mean time-locked responses of 103.7 to
    902.8% and delayed of 106.4 to 344.6% from 100 to 1300 kPa, against 100.7 and 100.5% in the sham.""","""  notes: Depends on fig7a-cell-type-sorting; the units carry no waveforms. With all units pooled (no cell
    type, not a test of the claim), the 1500 Hz pressure series gives mean time-locked responses of 105.2 to
    902.8% and delayed of 98.0 to 344.6% from 100 to 1300 kPa, against 99.4 and 103.3% in the shams of its
    own 3 subjects (S1) and 100.7 and 100.5% in all 6 shams (S2).""")
rep("""  notes: Depends on fig7a-cell-type-sorting. All units pooled, 1500 Hz pressure series with the sham,
    Kruskal-Wallis on time-locked responses p = 2.6e-61; 100 kPa has 336 units of 7 subjects, 400 to 1300
    kPa 63 to 76 units of 3 subjects (BH670, BH671, BH672).""","""  notes: Depends on fig7a-cell-type-sorting. All units pooled, 1500 Hz pressure series with the sham,
    Kruskal-Wallis on time-locked responses p = 1e-37 (S1) and 6e-53 (S2); each pressure has 63 to 80
    units of 3 subjects (BH670, BH671, BH672).""")
rep("""  notes: Depends on fig7a-cell-type-sorting. All units pooled, 30 Hz pressure series, mean time-locked
    response 99.5 to 121.2% and delayed 98.8 to 135.7% from 100 to 1300 kPa.""","""  notes: Depends on fig7a-cell-type-sorting. All units pooled, 30 Hz pressure series, mean time-locked
    response 99.5 to 121.3% and delayed 98.8 to 135.7% from 100 to 1300 kPa.""")
rep("""  notes: Depends on fig7a-cell-type-sorting. All units pooled (not a test), the 1300 kPa DC series has its
    highest mean time-locked response at 30% DC (902.8%, against 518.8% at 60%).""","""  notes: Depends on fig7a-cell-type-sorting. All units pooled (not a test), the 1300 kPa DC series (0.6, 6,
    30 and 60%) has its highest mean time-locked response at 30% DC (902.8%, against 518.8% at 60%).""")
rep("""  notes: Depends on fig7a-cell-type-sorting. All units pooled (not a test), the 242 units of the 6 sham
    recordings have mean responses of 100.7% (time-locked) and 100.5% (delayed).""","""  notes: Depends on fig7a-cell-type-sorting. All units pooled (not a test), the 242 units of the 6 sham
    recordings have mean responses of 100.7% (time-locked, median 99.9, signed-rank against 100 p = 0.41)
    and 100.5% (delayed, p = 0.83). Per sham recording, only BH672's delayed response differs from 100 (mean
    112.6%, p = 0.003, 16 units); the 5 others have p of 0.19 to 0.69.""")
open(p,'w').write(s)
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 6, in <module>
  File "<stdin>", line 4, in rep
AssertionError:     0.90), and the
    1500 Hz ratio is above 3 in BH633 und
```

**Agent calls Bash**

```bash
cd  python -c "import ruamel.yaml; print(ruamel.yaml.__version__)"; python -c "import yaml; print(yaml.__version__)"; grep -n "yaml" tools/entry.py | head -5
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import ruamel.yaml; print(ruamel.yaml.__version__)
    ^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'ruamel'
6.0.4
13:`check` validates entry.yaml, and the claims and attempt files that mention
17:- every notebook in the directory is listed in entry.yaml, and exists;
41:Requires `uv` on PATH, and `pyyaml`, `jsonschema` and `nbformat` to run this
59:import yaml
90:    paper's own claims file (claims/<paper>.yaml) and for an attempt on several datasets."""
```

**Agent calls Bash**

```bash
cd  grep -n "0.90), and the" attempts/ramachandran-2026-02.yaml
```

```
33:    the baseline window in 3 of 5 (BH627 5.01, BH633 4.80, BH643 2.72; BH589 1.15, BH625 0.90), and the
```

**Agent calls Read**

```json
{
 "file_path": "attempts/ramachandran-2026-02.yaml",
 "offset": 28,
 "limit": 45
}
```

```
28	  output: claim:fig1-flexible-no-artifact
29	  notes: No file holds a rigid-electrode trace. The 55 raw-trace files are all labelled as NET flexible
30	    electrodes, and the files that name a rigid probe hold spike times only. As the criterion says, the
31	    flexible half is reported alone, on the 1300 kPa, 1500 Hz PRF, 30% DC file of each of the 5 subjects with
32	    raw traces (first 100 trials). The trial-averaged peak-to-peak in 0 to 67 ms is at least twice that of
33	    the baseline window in 3 of 5 (BH627 5.01, BH633 4.80, BH643 2.72; BH589 1.15, BH625 0.90), and the
34	    1500 Hz ratio is above 3 in BH633 under F2 (4.94) and in BH627 and BH633 under F1 (3.99, 3.26). None of
35	    the five files has sorted units. So the flexible half would fail the criterion in 3 of 5 subjects. In
36	    BH589 and BH625 nothing changes at the trial start (multi-unit crossings 0.07 and 0.13 per channel per
37	    second in baseline and in 0 to 67 ms), so whether these two received the stimulus where the trial table
38	    says cannot be told.
39	  deviations:
40	  - The flexible half uses the first 100 trials of each file; the paper shows example traces and gives no
41	    measure, and the claims file's measures are applied as written.
42	- claim: fig1m-vibration-peak
43	  outcome: blocked
44	  blocked_by: data_missing
45	  notebook: reproduce_ramachandran_2026.ipynb
46	  output: claim:fig1m-vibration-peak
47	  notes: No rigid-electrode traces are in the dandiset. Flexible half, 1300 kPa, 1500 Hz PRF, the 1500 Hz
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec.py <<'EOF'
import re, textwrap
p='attempts/ramachandran-2026-02.yaml'; s=open(p).read()
def wrap(key, text, indent="  "):
    first = f"{indent}{key}: "
    return textwrap.fill(text, width=110, initial_indent=first, subsequent_indent=indent+"  ", break_on_hyphens=False, break_long_words=False)
def set_field(claim, key, text):
    global s
    i = s.index(f"- claim: {claim}\n")
    j = s.find("\n- claim: ", i+1); j = len(s) if j < 0 else j
    j2 = s.find("\nfindings:", i); j = min(j, j2) if j2 > 0 else j
    block = s[i:j]
    m = re.search(rf"\n  {key}: .*?(?=\n  [a-z_]+:|\Z)", block, re.S)
    new = "\n" + wrap(key, text)
    block = block[:m.start()] + new + block[m.end():] if m else block + new
    s = s[:i] + block + s[j:]
def set_devs(claim, devs):
    global s
    i = s.index(f"- claim: {claim}\n")
    j = s.find("\n- claim: ", i+1); j = len(s) if j < 0 else j
    block = s[i:j]
    m = re.search(r"\n  deviations:\n(  - .*?)(?=\n  [a-z_]+:|\Z)", block, re.S)
    new = "\n  deviations:\n" + "\n".join(textwrap.fill(d, width=110, initial_indent="  - ", subsequent_indent="    ", break_on_hyphens=False) for d in devs)
    block = block[:m.start()] + new + block[m.end():]
    s = s[:i] + block + s[j:]
exec(open(__import__('sys').argv[1]).read())
open(p,'w').write(s)
EOF
cat > $TMPDIR/rec_edits.py <<'EOF'
set_field("fig1-flexible-no-artifact", "notes", "No file holds a rigid-electrode trace. The 55 raw-trace files are all labelled as NET flexible electrodes, and the files that name a rigid probe hold spike times only. As the criterion says, the flexible half is reported alone, on the 1300 kPa, 1500 Hz PRF, 30% DC file of each of the 5 subjects with raw traces (first 100 trials). The trial-averaged peak-to-peak in 0 to 67 ms is at least twice that of the baseline window in 3 of 5 (BH627 5.01, BH633 4.80, BH643 2.72; BH589 1.15, BH625 0.90), and the 1500 Hz ratio is above 3 in BH633 under F2 (4.94) and in BH627, BH633 and BH643 under F1, the whole recording (3.95, 4.33, 3.75). None of the five files has sorted units. So the flexible half would fail the criterion in 3 of 5 subjects. Every raw-trace file has starting_time 0 s, conversion 1 and offset 0, so trial times index the traces directly. In BH589 and BH625 nothing changes at the trial start (multi-unit crossings 0.07 and 0.13 per channel per second in baseline, 0.07 and 0.14 in 0 to 67 ms), so whether these two received the stimulus where the trial table says cannot be told.")
set_field("fig1m-vibration-peak", "notes", "No rigid-electrode traces are in the dandiset. Flexible half, 1300 kPa, 1500 Hz PRF, the 1500 Hz amplitude over the median from 1000 to 2000 Hz - F2 (0 to 67 ms windows of 100 trials) 1.17, 1.17, 2.92, 4.94 and 1.35 for BH589, BH625, BH627, BH633 and BH643; F1 (the whole recording) 1.41, 1.37, 3.95, 4.33 and 3.75; 67 ms baseline windows 1.23 to 1.54. Above 3 in 1 of 5 under F2 and 3 of 5 under F1; above 10 in none.")
set_devs("fig1m-vibration-peak", ["Reading F1 is computed on the whole recording cut at the end to the largest length at most its own for which the FFT is fast, which drops well under 0.01% of its samples."])
set_field("fig1n-artifact-linear", "notes", "No rigid-electrode traces are in the dandiset. As a variant on the flexible NET recordings of the 1500 Hz, 30% DC pressure series of all 5 subjects (first 50 trials), the trial-averaged peak-to-peak in 0 to 67 ms rises with pressure in BH627, BH633 and BH643 (Pearson r 0.84 over 4 pressures, 0.91 and 0.89 over 5), and less in BH589 (0.82 over 3) and BH625 (0.45 over 4); the 1500 Hz amplitude gives r 0.79, 0.88, 0.60, 0.39 and 0.07.")
set_field("fig4-cell-type-pattern", "notes", "Depends on fig7a-cell-type-sorting; the units carry no waveforms. With all units pooled (no cell type, not a test of the claim), the 1500 Hz pressure series gives mean time-locked responses of 105.2 to 902.8% and delayed of 98.0 to 344.6% from 100 to 1300 kPa, against 99.4 and 103.3% in the shams of its own 3 subjects (S1) and 100.7 and 100.5% in all 6 shams (S2).")
set_field("fig4a-rsu-time-locked-pressure", "notes", "Depends on fig7a-cell-type-sorting. All units pooled, 1500 Hz pressure series with the sham, Kruskal-Wallis on time-locked responses p = 1e-37 (S1) and 6e-53 (S2); each pressure has 63 to 80 units of 3 subjects (BH670, BH671, BH672).")
set_field("fig4efh-30hz-high-pressures-only", "notes", "Depends on fig7a-cell-type-sorting. All units pooled, 30 Hz pressure series, mean time-locked response 99.5 to 121.3% and delayed 98.8 to 135.7% from 100 to 1300 kPa.")
set_field("fig5-dc-1300-60-highest", "notes", "Depends on fig7a-cell-type-sorting. All units pooled (not a test), the 1300 kPa DC series (0.6, 6, 30 and 60%) has its highest mean time-locked response at 30% DC (902.8%, against 518.8% at 60%).")
set_field("disc-sham-no-response", "notes", "Depends on fig7a-cell-type-sorting. All units pooled (not a test), the 242 units of the 6 sham recordings have mean responses of 100.7% (time-locked, median 99.9, signed-rank against 100 p = 0.41) and 100.5% (delayed, p = 0.83). Per sham recording, only BH672's delayed response differs from 100 (mean 112.6%, p = 0.003, 16 units); the 5 others have p of 0.19 to 0.69.")
EOF
python $TMPDIR/rec.py $TMPDIR/rec_edits.py && sed -n 20,70p attempts/ramachandran-2026-02.yaml
```

```
runner:
    platform: GitHub Actions
    url: https://github.com/encorescience/encore-registry/actions/runs/49208830870
outcomes:
- claim: fig1-flexible-no-artifact
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_ramachandran_2026.ipynb
  output: claim:fig1-flexible-no-artifact
  notes: No file holds a rigid-electrode trace. The 55 raw-trace files are all labelled as NET flexible
    electrodes, and the files that name a rigid probe hold spike times only. As the criterion says, the
    flexible half is reported alone, on the 1300 kPa, 1500 Hz PRF, 30% DC file of each of the 5 subjects with
    raw traces (first 100 trials). The trial-averaged peak-to-peak in 0 to 67 ms is at least twice that of the
    baseline window in 3 of 5 (BH627 5.01, BH633 4.80, BH643 2.72; BH589 1.15, BH625 0.90), and the 1500 Hz
    ratio is above 3 in BH633 under F2 (4.94) and in BH627, BH633 and BH643 under F1, the whole recording
    (3.95, 4.33, 3.75). None of the five files has sorted units. So the flexible half would fail the criterion
    in 3 of 5 subjects. Every raw-trace file has starting_time 0 s, conversion 1 and offset 0, so trial times
    index the traces directly. In BH589 and BH625 nothing changes at the trial start (multi-unit crossings
    0.07 and 0.13 per channel per second in baseline, 0.07 and 0.14 in 0 to 67 ms), so whether these two
    received the stimulus where the trial table says cannot be told.
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/rec_edits2.py <<'EOF'
set_field("fig1n-artifact-linear", "notes", "No rigid-electrode traces are in the dandiset. As a variant on the flexible NET recordings of the 1500 Hz, 30% DC pressure series of all 5 subjects (first 50 trials), the trial-averaged peak-to-peak in 0 to 67 ms rises with pressure in BH627, BH633 and BH643 (Pearson r 0.84 over 4 pressures, 0.91 and 0.89 over 5); in BH589 r is 0.82 over 3 pressures with no ratio to baseline above 1 (0.85 to 0.98), and in BH625 0.45 over 4. The 1500 Hz amplitude gives r 0.79, 0.88, 0.60, 0.39 and 0.07 in BH627, BH633, BH643, BH589 and BH625.")
EOF
python $TMPDIR/rec.py $TMPDIR/rec_edits2.py; python -c "
import yaml; d=yaml.safe_load(open('attempts/ramachandran-2026-02.yaml')); print([o['claim'] for o in d['outcomes']]); print(len(d['findings']))"
```

```
['fig1-flexible-no-artifact', 'fig1m-vibration-peak', 'fig1n-artifact-linear', 'figs1c-snr-over-weeks', 'fig2i-peak-displacement', 'fig2jl-average-displacement', 'fig2m-relative-displacement', 'fig2no-arf-scales-with-pressure', 'figs2-arf-spike-rate-correlation', 'fig4-cell-type-pattern', 'fig4a-rsu-time-locked-pressure', 'figs3a-rsu-nonlinear-pressure', 'fig4efh-30hz-high-pressures-only', 'fig4ae-prf-dc-factor-time-locked', 'fig4bf-prf-dc-not-factor-delayed', 'disc-30hz-delayed-dominant', 'fig4dh-fsu-delayed-pressure', 'fig5-dc-1300-factor', 'fig5-dc-1300-60-highest', 'fig5-dc-100', 'fig5-dc-pressure-factor', 'disc-dc-profile-shift', 'fig5cg-fsu-no-time-locked-dc', 'fig6-prf-factor', 'fig6-prf-1300-highest', 'fig6-prf-100', 'fig6cg-fsu-no-time-locked-prf', 'disc-prf-rise-then-rsu-decline', 'disc-high-pressure-makes-effective', 'disc-sham-no-response', 'disc-no-cumulative-trend', 'fig7a-cell-type-sorting', 'figs5-temperature', 'figs5d-temperature-time-course']
11
```

**Agent**

Outcome notes are updated. Now adding the new finding and the round-1 `verifications` block.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/append.py <<'EOF'
import textwrap
W=110
def f(key, text, ind):
    return textwrap.fill(text, width=W, initial_indent=f"{ind}{key}: ", subsequent_indent=ind+"  ", break_on_hyphens=False, break_long_words=False)
out=[]
finding = """Many sorted spikes are held by more than one unit of the same file. In 211 of the 213 files with units, the fraction of spikes that another unit of the file has on the same or the next sample (median per subject 0.07 to 0.37) is more than twice the chance level from trains moved by 10 to 50 ms (0.01 to 0.06), and in kind B unit pairs share up to 77% of their spikes. In three files at 30 Hz PRF (BH696_30_300_30v, BH696_30_300_50v and BH703_30_300_50v), 25 units are the ultrasound pulses; each shares more than 90% of its spikes with up to 12 other units, about 48% of their intervals are the 33.3 ms pulse period, and their median interval is the 1.8 s between trials. BH677_30_300_50v and BH696_30_300_50v also hold 16 units of 1 to 5 spikes whose trains are identical to another unit's. In the kind B files whose spikes lock to the pulses, shared spikes rise in the time-locked window (above 1.5 times the baseline share in 18 of 28 files, in none of 56 others). The units tables name no channel, so a neuron sorted on several channels cannot be told apart from an artifact on all of them, and a dead time of at least 1.27 ms in every unit keeps a refractory check from showing either."""
out.append("- kind: other\n  about: data\n" + f("statement", finding, "  ") + "\n  severity: major\n  notebook: reproduce_ramachandran_2026.ipynb\n  output: finding-shared-spikes")
s=open('attempts/ramachandran-2026-02.yaml').read().rstrip('\n')+"\n"+"\n".join(out)+"\n"

R = {}
R_fig1 = "No rigid-electrode trace exists. The files whose device is the rigid NeuroNexus A1x32-Poly3 probe hold spike times only (cells 7, 11), and the criterion says the claim is then not testable. The flexible half (cell 24) argues against the claim: 3 of 5 recordings at 1300 kPa have a trial-averaged peak-to-peak of at least twice baseline (2.7 to 5.0), and none of these files has units."
R_fig1m = "No rigid traces. Flexible recordings at 1300 kPa: the peak ratio is above 10 in none, and above 3 in 1 of 5 (F2) and 2 of 5 (F1, 20 s approximation) (cell 24)."
R_fig1n = "No rigid traces. Cell 27 is a flexible-electrode variant only."
R_s1c = "No subject has weekly recordings. BH589 was recorded on two dates three months apart; every other raw-trace subject on one day (cell 4)."
R_sim = "These are simulation outputs. All assets are NWB recordings, which I confirmed on the archive."
R_7a = "Every units table has only spike_times (cell 7). No file has both units and raw traces (cells 7, 9). The archive metadata shows no waveform series."
R_dep = "Each depends_on fig7a, and each criterion is stated per RSU or FSU (including disc-sham Z1 and disc-no-cumulative). Without cell types no criterion can be applied."
R_s2 = "It needs RSU time-locked means through fig4a."
R_temp = "The archive has no temperature series."
resp = {}
resp["fig1-flexible-no-artifact"] = "No change of outcome. Point 3: the data check now prints starting_time, conversion and offset of every raw-trace file (0 s, 1 and 0 in all), raw_windows reads them, and the notebook says that the multi-unit check settles alignment only for BH627, BH633 and BH643, not for BH589 and BH625. F1 is now the whole recording (see fig1m), which puts BH643 above 3 as well."
resp["fig1m-vibration-peak"] = "No change of outcome. Point 4: reading F1 is now computed on the whole recording of each file (nt.whole_spectrum), cut at the end to a fast FFT length (well under 0.01% of samples), in place of the 20 s stretch. F1 ratios are 1.41, 1.37, 3.95, 4.33 and 3.75; above 3 in 3 of 5, above 10 in none. Notes and the conclusion cell updated."
resp["fig1n-artifact-linear"] = "No change of outcome. Point 6: the variant no longer selects subjects by F2 above 1.5; it runs on the pressure series of all 5 raw-trace subjects, leaving out only files whose voltage is not one of the five of the Methods (BH589 at 15 and 25 V) or not written (BH625_1500_200_40)."
resp["figs1c-snr-over-weeks"] = "No change."
for c in ["fig2i-peak-displacement","fig2jl-average-displacement","fig2m-relative-displacement","fig2no-arf-scales-with-pressure"]:
    resp[c] = "No change."
resp["figs2-arf-spike-rate-correlation"] = "No change."
dep = ["fig4-cell-type-pattern","fig4a-rsu-time-locked-pressure","figs3a-rsu-nonlinear-pressure","fig4efh-30hz-high-pressures-only","fig4ae-prf-dc-factor-time-locked","fig4bf-prf-dc-not-factor-delayed","disc-30hz-delayed-dominant","fig4dh-fsu-delayed-pressure","fig5-dc-1300-factor","fig5-dc-1300-60-highest","fig5-dc-100","fig5-dc-pressure-factor","disc-dc-profile-shift","fig5cg-fsu-no-time-locked-dc","fig6-prf-factor","fig6-prf-1300-highest","fig6-prf-100","fig6cg-fsu-no-time-locked-prf","disc-prf-rise-then-rsu-decline","disc-high-pressure-makes-effective","disc-sham-no-response","disc-no-cumulative-trend"]
desc = "No change of outcome. In the descriptive all-unit table (points 2 and 5), each file is now in the series recorded with it: 1500_200_10V in the pressure series only and 1500_300_10V in the 100 kPa DC and PRF series only, as the Methods say each series was recorded on one day (Ultrasound setup and experimental design, paragraph 3; the notebook prints the dates); 90% DC, which the paper does not test, is left out; the Kruskal-Wallis is shown with both sham readings, S1 (shams of the series' own subjects) and S2 (all shams); responses use the first 500 trials (T1), and the change under all trials (T2) in the two files with more than 500 is at most 0.96 points. The notes give the new descriptive numbers."
for c in dep: resp[c] = desc
resp["disc-sham-no-response"] = desc + " Not checked, sham alone: added cell sham-alone, a signed-rank test of the 242 sham units against 100%; time-locked p = 0.41, delayed p = 0.83, and per recording only BH672's delayed response differs (p = 0.003)."
resp["fig7a-cell-type-sorting"] = "No change of outcome. Point 1 and Not checked, kind B units: added cell finding-shared-spikes. Every unit's shortest inter-spike interval is at least 1.27 ms, a detector dead time, so ISI violations cannot show duplicates. Spikes shared by two units of a file on the same or the next sample are above twice the chance level in 211 of 213 files; in pulse-locked kind B files they rise in the time-locked window (18 of 28 files above 1.5 times baseline, none of 56 others); and in three kind C files at 30 Hz PRF, 25 units are the ultrasound pulses. The unit counts of 64 and 96 per file are printed. Recorded as a new finding (the last one); the notebook ties it to the paper's statement on vibration artifacts in the section on fig1."
resp["figs5-temperature"] = "No change."
resp["figs5d-temperature-time-course"] = "No change."
reasons = {"fig1-flexible-no-artifact": R_fig1, "fig1m-vibration-peak": R_fig1m, "fig1n-artifact-linear": R_fig1n, "figs1c-snr-over-weeks": R_s1c, "figs2-arf-spike-rate-correlation": R_s2, "fig7a-cell-type-sorting": R_7a, "figs5-temperature": R_temp, "figs5d-temperature-time-course": R_temp}
for c in ["fig2i-peak-displacement","fig2jl-average-displacement","fig2m-relative-displacement","fig2no-arf-scales-with-pressure"]: reasons[c]=R_sim
for c in dep: reasons[c]=R_dep
import yaml
order=[o['claim'] for o in yaml.safe_load(open('attempts/ramachandran-2026-02.yaml'))['outcomes']]
v = ["verifications:", "- date: '2026-12-14'", "  kind: agent", "  by: verifier-1 (Claude Code, claude-opus-5-5)",
     f("reviewed", "The first executed notebook with the conclusion cells and the summary removed, the helper module and the claims file, with the paper's full text (round 1). The verifier checked the archive's asset list and metadata for every blocked claim and tested parse_identifier, unit_responses, psth, vector_strength and peak_ratio on synthetic inputs. It had no attempt record. Its report is transcripts/ramachandran-2026/verifier-1-report.md. Point 7 of its report (parse_identifier) found the two identifier readings reasonable and asked for no change.", "  "),
     "  results:"]
for c in order:
    v.append(f"  - claim: {c}\n    agrees: true\n    outcome: blocked")
    v.append(f("reason", reasons[c], "    "))
    v.append(f("response", resp[c], "    "))
s += "\n".join(v) + "\n"
open('attempts/ramachandran-2026-02.yaml','w').write(s)
EOF
python $TMPDIR/append.py && python -c "
import yaml; d=yaml.safe_load(open('attempts/ramachandran-2026-02.yaml')); print(len(d['findings']), len(d['verifications'][0]['results']))" && grep -n ": .*: " attempts/ramachandran-2026-02.yaml | grep -v "^\s*[0-9]*:\s*- \w*:" | head
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import yaml; d=yaml.safe_load(open('attempts/ramachandran-2026-02.yaml')); print(len(d['findings']), len(d['verifications'][0]['results']))
                   ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 333,336p attempts/ramachandran-2026-02.yaml
```

```
reason: No rigid-electrode trace exists. The files whose device is the rigid NeuroNexus A1x32-Poly3 probe
      hold spike times only (cells 7, 11), and the criterion says the claim is then not testable. The flexible
      half (cell 24) argues against the claim: 3 of 5 recordings at 1300 kPa have a trial-averaged
      peak-to-peak of at least twice baseline (2.7 to 5.0), and none of these files has units.
```

**Agent calls Bash**

```bash
cd  grep -n -E "[^ ]: " attempts/ramachandran-2026-02.yaml | grep -v -E "^[0-9]+:\s*(- )?[a-z_]+: " | head
```

```
335:      half (cell 24) argues against the claim: 3 of 5 recordings at 1300 kPa have a trial-averaged
394:      the series recorded with it: 1500_200_10V in the pressure series only and 1500_300_10V in the 100 kPa DC
406:      the series recorded with it: 1500_200_10V in the pressure series only and 1500_300_10V in the 100 kPa DC
418:      the series recorded with it: 1500_200_10V in the pressure series only and 1500_300_10V in the 100 kPa DC
430:      the series recorded with it: 1500_200_10V in the pressure series only and 1500_300_10V in the 100 kPa DC
442:      the series recorded with it: 1500_200_10V in the pressure series only and 1500_300_10V in the 100 kPa DC
454:      the series recorded with it: 1500_200_10V in the pressure series only and 1500_300_10V in the 100 kPa DC
466:      the series recorded with it: 1500_200_10V in the pressure series only and 1500_300_10V in the 100 kPa DC
478:      the series recorded with it: 1500_200_10V in the pressure series only and 1500_300_10V in the 100 kPa DC
490:      the series recorded with it: 1500_200_10V in the pressure series only and 1500_300_10V in the 100 kPa DC
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
p='attempts/ramachandran-2026-02.yaml'; s=open(p).read()
i=s.index("- kind: other\n  about: data\n  statement: Many sorted spikes"); open(p,'w').write(s[:i])
a=open('/tmp/claude-1001/append.py').read() if False else None
EOF
sed -i \
 -e 's/argues against the claim: 3 of 5/argues against the claim; 3 of 5/' \
 -e 's/in the series recorded with it: 1500_200_10V/in the series recorded with it, with 1500_200_10V/' \
 -e 's/Not checked, sham alone: added cell sham-alone/For the sham alone (Not checked), added cell sham-alone/' \
 -e 's/Point 1 and Not checked, kind B units: added cell finding-shared-spikes/For point 1 and the kind B units (Not checked), added cell finding-shared-spikes/' \
 $TMPDIR/append.py
grep -c ": " $TMPDIR/append.py >/dev/null; python $TMPDIR/append.py && python -c "
import yaml; d=yaml.safe_load(open('attempts/ramachandran-2026-02.yaml')); print(len(d['findings']), len(d['verifications'][0]['results']))"; grep -n -E "[^ ]: " attempts/ramachandran-2026-02.yaml | grep -v -E "^[0-9]+:\s*(- )?[a-z_]+: " | head
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import yaml; d=yaml.safe_load(open('attempts/ramachandran-2026-02.yaml')); print(len(d['findings']), len(d['verifications'][0]['results']))
                   ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 82, in compose_node
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 330,340p attempts/ramachandran-2026-02.yaml; grep -n "^- kind" attempts/ramachandran-2026-02.yaml | tail -3; grep -c "^verifications" attempts/ramachandran-2026-02.yaml
```

```
- claim: fig1-flexible-no-artifact
    agrees: true
    outcome: blocked
    reason: No rigid-electrode trace exists. The files whose device is the rigid NeuroNexus A1x32-Poly3 probe
      hold spike times only (cells 7, 11), and the criterion says the claim is then not testable. The flexible
      half (cell 24) argues against the claim; 3 of 5 recordings at 1300 kPa have a trial-averaged
      peak-to-peak of at least twice baseline (2.7 to 5.0), and none of these files has units.
    response: No change of outcome. Point 3: the data check now prints starting_time, conversion and offset of
      every raw-trace file (0 s, 1 and 0 in all), raw_windows reads them, and the notebook says that the
      multi-unit check settles alignment only for BH627, BH633 and BH643, not for BH589 and BH625. F1 is now
      the whole recording (see fig1m), which puts BH643 above 3 as well.
289:- kind: selection_undocumented
297:- kind: data_missing
302:- kind: other
1
```

**Agent calls Bash**

```bash
cd  sed -i -E 's/Point ([0-9]): /For point \1, /' attempts/ramachandran-2026-02.yaml; python -c "
import yaml; d=yaml.safe_load(open('attempts/ramachandran-2026-02.yaml')); print(len(d['findings']), len(d['verifications'][0]['results']))"; grep -n -E "[^ ]: " attempts/ramachandran-2026-02.yaml | grep -v -E "^[0-9]+:\s*(- )?[a-z_]+: " | head
```

```
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import yaml; d=yaml.safe_load(open('attempts/ramachandran-2026-02.yaml')); print(len(d['findings']), len(d['verifications'][0]['results']))
                   ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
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
  File "/opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/yaml/composer.py", line 82, in compose_node
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'EOF'
import re
for n,l in enumerate(open('attempts/ramachandran-2026-02.yaml'),1):
    body = re.sub(r"^\s*(- )?[a-z_]+: ", "", l)
    if ": " in body or body.rstrip().endswith(":") and not re.match(r"^\s*(- )?[a-z_]+:\s*$", l): print(n, l.rstrip())
EOF
```

```
344     reason: No rigid traces. Flexible recordings at 1300 kPa: the peak ratio is above 10 in none, and above 3
```

**Agent calls Bash**

```bash
cd  sed -i 's/Flexible recordings at 1300 kPa: the peak ratio/For flexible recordings at 1300 kPa, the peak ratio/' attempts/ramachandran-2026-02.yaml; python -c "
import yaml; d=yaml.safe_load(open('attempts/ramachandran-2026-02.yaml')); print(len(d['findings']), len(d['verifications'][0]['results']))"; python tools/entry.py check entries/ramachandran-2026 2>&1 | tail -5; date -u
```

```
12 34
0 error(s)
Mon Dec 14 06:44:38 UTC 2026
```

**Agent**

Record validates and `check` passes. Final text checks on everything I touched:

**Agent calls Bash**

```bash
cd  grep -n -i -P "—|\brather\b" attempts/ramachandran-2026-02.yaml entries/ramachandran-2026/README.md entries/ramachandran-2026/nettfus.py entries/ramachandran-2026/reproduce_ramachandran_2026.ipynb entries/ramachandran-2026/entry.yaml | head; ls entries/ramachandran-2026; python tools/entry.py run entries/ramachandran-2026 2>&1 | tail -2
```

```
README.md
__pycache__
entry.yaml
nettfus.py
reproduce_ramachandran_2026.ipynb
requirements.in
requirements.lock.txt
pass  reproduce_ramachandran_2026.ipynb  (1072 s, reused)
reused the executed copies of 2026-12-14 06:42 UTC: nothing the run reads has changed since (hash 632f3a8bff0d). Nothing was executed and no environment was built; --fresh runs it again.
```

**Agent**

My scratch runs left a `__pycache__` in the entry; removing it.

**Agent calls Bash**

```bash
cd entries/ramachandran-2026; ls __pycache__ && rm -r __pycache__; ls -a
```

```
nettfus.cpython-313.pyc
.
..
.claude
README.md
entry.yaml
nettfus.py
reproduce_ramachandran_2026.ipynb
requirements.in
requirements.lock.txt
```

**Agent**

I've worked through every point in the round-1 report. All 34 claims are still blocked (`data_missing`), and the verifier agreed with each block, so no outcome changed. The entry was re-run with `python tools/entry.py all`: the notebook passes in about 18 minutes and `check` reports 0 errors. Nothing is committed.

**Outputs the verifier asked for:**
- **Raw-trace timing:** all 55 raw-trace files have `starting_time` 0, `conversion` 1 and `offset` 0, so the old sample indexing was correct. `raw_windows` now reads these values anyway. The notebook now says the trial alignment can only be confirmed for BH627, BH633 and BH643, not for BH589 and BH625.
- **Are the units real single units (new cell `finding-shared-spikes`):**
  - Every unit's shortest gap between spikes is at least 1.27 ms. That looks like a dead time built into the spike detector, so a check for spikes closer than 1 ms cannot find duplicates.
  - In 211 of 213 unit files, two units of the same file share a spike (same or next sample) more than twice as often as chance.
  - In files where spikes lock to the ultrasound pulses, these shared spikes rise during stimulation (18 of 28 files, against none of the 56 other files).
  - In three 30 Hz files with no trials table (BH696 at 30 V and 50 V, BH703 at 50 V), 25 units are the ultrasound pulses themselves. About half their spike intervals equal the 33.3 ms pulse period, and up to 12 units share the same events.
  - 16 tiny units (1 to 5 spikes) in two of those 30 Hz files are exact copies of other units. No spike train repeats across files.
- **Sham alone (new cell `sham-alone`):** the 242 sham units, all pooled, do not differ from baseline (signed-rank test against 100%: p = 0.41 time-locked, p = 0.83 delayed). Of the six recordings, only BH672's delayed response differs (p = 0.003).

**Corrections:**
- **Point 2, condition grouping:** each 100 kPa, 1500 Hz, 30% duty-cycle file now goes only into the series it was recorded with. This follows the paper's statement that each series was recorded on one day (Methods, "Ultrasound setup and experimental design", paragraph 3). It is recorded as an assumption, and the notebook prints the recording dates per series. The 90% duty cycle, which the paper does not test, is left out. The sham comparison is shown both ways the claims file allows: shams of the same animals only, and all shams pooled.
- **Point 4, spectrum of the whole recording:** this reading now uses the whole recording, not a 20 s stretch. It drops well under 0.01% of samples at the end so the FFT runs fast. The 1500 Hz peak ratio is now above 3 in 3 of 5 flexible-electrode recordings, up from 2, and above 10 in none. Notes and conclusions are updated.
- **Point 5, trials:** responses now use the first 500 trials. Using all trials changes a unit's response by at most 0.96 points.
- **Point 6, subject selection:** the pressure-series check (relevant to fig1n) now runs on all five raw-trace subjects instead of a threshold I had chosen myself.
- **README:** it said unit spike trains were compared across files, but no cell did that. A cell now does.
- **Other fixes:** a wrong file count in the summary (56 changed to 55), the descriptive numbers in the notes, and the runtime in `entry.yaml` (20 minutes).

**Record:** a round-1 `verifications` block is added. Each claim has the verifier's reason (lightly reworded only to remove colons, which break the record format) and my response. One new finding is added at the end, rated `major`, so the existing finding numbers still hold. I did not rate it `critical`: the pulse units sit in files with no trial times, and the wider shared spikes can't be pinned on duplicate units or artifact because the units tables name no channel.

**Not done:**
- I made no change for point 7, which the verifier said needs none.
- I added no question to `questions/`, because the verifier reported no place where the claims file misreads the paper.
- Alignment of the BH589 and BH625 recordings to their trials remains unconfirmed; the traces show no change at trial start to check against.

## End of run

70 turns, 90 minutes, $4.86 at API prices, result: success.
